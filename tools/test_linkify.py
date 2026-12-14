#!/usr/bin/env python3
"""tools/linkify.py 的回归测试。

用法（在仓库根目录运行）：
    python3 tools/test_linkify.py

测试在临时目录里的文稿副本上运行，不改动仓库文件。覆盖：
- 仓库中的生成内容是最新的（重新生成不产生差异）；
- 生成前后正文不变（剥掉生成内容后逐字相同）；
- 连续运行两次结果一致（幂等）；
- 手写的锚点不会被剥掉，生成器自己的锚点会被剥掉；
- 三位及以上的编号（G-100、F-100）能整体识别；
- 参考题批次的编号（hw06r）与两个字母的专题（专题 AA）能识别；
- 补丁引用（"G-30 的 v0.5 补丁""G-05（v0.5 补丁…）""G-28 补丁"）链接到对应的补丁卡。
"""
import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import linkify  # noqa: E402

REPO = os.path.dirname(HERE)


class Sandbox(unittest.TestCase):
    """把文稿复制到临时目录，并让 linkify 在那里读写。"""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        for f in (linkify.FOUND, linkify.LIB):
            shutil.copy(os.path.join(REPO, f), self.tmp)
        os.mkdir(os.path.join(self.tmp, 'batches'))
        for f in os.listdir(os.path.join(REPO, 'batches')):
            if f.endswith('.md'):
                shutil.copy(os.path.join(REPO, 'batches', f), os.path.join(self.tmp, 'batches'))
        self.saved_root = linkify.ROOT
        linkify.ROOT = self.tmp
        self.order = linkify.batch_order()
        self.files = linkify.all_files(self.order)

    def tearDown(self):
        linkify.ROOT = self.saved_root
        shutil.rmtree(self.tmp)

    def regenerate(self):
        new = linkify.build(linkify.batch_order())
        for f, s in new.items():
            linkify.write(f, s)
        return new


class TestRepository(Sandbox):
    def test_generated_content_is_current(self):
        new = linkify.build(self.order)
        stale = [f for f in self.files if new[f] != linkify.read(f)]
        self.assertEqual(stale, [], '生成内容不是最新的，请运行 python3 tools/linkify.py')

    def test_text_preserved(self):
        before = {f: linkify.strip(linkify.read(f)) for f in self.files}
        new = self.regenerate()
        for f in self.files:
            self.assertEqual(linkify.strip(new[f]), before[f], f)

    def test_idempotent(self):
        first = self.regenerate()
        second = self.regenerate()
        self.assertEqual(first, second)

    def test_check_passes(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            ok = linkify.check(self.order)
        self.assertTrue(ok, out.getvalue())


class TestAnchors(Sandbox):
    def test_handwritten_anchor_kept(self):
        f = 'batches/hw05-diff.md'
        text = linkify.read(f)
        mark = '<a id="important-example"></a>'
        i = text.index('\n\n') + 2  # 第一段正文之前
        linkify.write(f, text[:i] + mark + '手写的段落。\n\n' + text[i:])
        new = self.regenerate()
        self.assertIn(mark, new[f])
        self.assertIn(mark, linkify.strip(new[f]))

    def test_generated_anchor_stripped(self):
        for aid in ('f-22', 'g-25', 'g-25-3', 'f-24-1', 'patch-g-30', 'patch-g-28-4', 'p-1', 'p-s1',
                    'p-s1-2', 'app-3', 'app-s4', 'tbl-1', 'tbl-8ab', 'topics', 'topic-a', 'breakdown',
                    'skip', 'appendix', 'supplement', 'pool', 'patch-pool', 'g-100', 'f-100-12', 'topic-ab'):
            self.assertEqual(linkify.strip('<a id="%s"></a>x' % aid), 'x', aid)
        for aid in ('important-example', 'note', 'topic-abc', 'my-g-25'):
            s = '<a id="%s"></a>x' % aid
            self.assertEqual(linkify.strip(s), s, aid)


class TestReferences(unittest.TestCase):
    def refs(self, text):
        return [(text[s:e], kind, payload, patch) for s, e, kind, payload, patch in linkify.find_refs(text)]

    def test_three_digit_numbers(self):
        got = self.refs('见 G-100 与 F-100，G-99、G-10(2)、F-09')
        self.assertEqual([(t, k, p) for t, k, p, _ in got], [
            ('G-100', 'G', '100'), ('F-100', 'F', '100'), ('G-99', 'G', '99'),
            ('G-10(2)', 'G', '10'), ('F-09', 'F', '09')])

    def test_number_boundaries(self):
        self.assertEqual(self.refs('xG-10 与 G-1'), [])

    def test_reference_batch_ids(self):
        got = self.refs('见 hw06r (S1)、hw07r (2) 与 hw06 (S5)')
        self.assertEqual([(t, k, p) for t, k, p, _ in got], [
            ('hw06r (S1)', 'hw', ('hw06r', 'S1')), ('hw07r (2)', 'hw', ('hw07r', '2')),
            ('hw06 (S5)', 'hw', ('hw06', 'S5'))])
        self.assertEqual(linkify.file_tag('batches/hw06r-diff.md', []), 'hw06r Diff')
        self.assertEqual(linkify.file_tag('batches/hw07r-stepwise.md', []), 'hw07r 逐步')

    def test_two_letter_topics(self):
        text = '## 4. 专题小结\n\n### 专题 Z：甲\n\n### 专题 AA：乙\n\n### 专题 B：丙\n'
        hids = [flags.get('hid') for _, _, flags in linkify.scan('batches/hw99-diff.md', text) if flags.get('hid')]
        self.assertEqual(hids, ['topics', 'topic-z', 'topic-aa', 'topic-b'])

    def test_patch_specs(self):
        cases = {
            'G-30 的 v0.5 补丁': 'v0.5',
            'G-05（v0.5 补丁：核）': 'v0.5',
            'G-28 补丁（编号）': '',
            'G-41（补丁）': '',
            'G-58 与本批补丁': None,
            'G-25(1)（共轭公式）': None,
            'G-20 及其补丁': None,
        }
        for text, spec in cases.items():
            got = self.refs(text)
            self.assertEqual(got[0][3], spec, text)


class TestPatchLinks(Sandbox):
    def test_patch_targets(self):
        new = self.regenerate()
        # 写明版本：跨批次跳到对应批次的补丁卡
        self.assertIn('[G-30](hw02-diff.md#patch-g-30)（v0.5 补丁', new['batches/hw07-diff.md'])
        self.assertIn('[G-30](hw02-diff.md#patch-g-30) 的 v0.5 补丁', new['batches/hw07-diff.md'])
        # 未写版本：优先本批的补丁
        self.assertIn('[G-30](#patch-g-30) 补丁', new['batches/hw07-diff.md'])
        self.assertIn('[G-28](hw05-diff.md#patch-g-28) 补丁', new['batches/hw05-stepwise.md'])
        # 有两个补丁且都不在本批：退回主位置
        self.assertNotIn('#patch-g-03) 补丁', new['batches/hw03-diff.md'])
        # 索引正文内部的引用仍指向索引条目（生成的"*位置*""*被引用于*"子条目本来就会指向补丁卡）
        lines = [l for l in new[linkify.LIB].split('\n')
                 if '#patch-g-' in l and not l.startswith(('  - *位置*', '  - *被引用于*'))]
        self.assertEqual(lines, [])


if __name__ == '__main__':
    unittest.main()
