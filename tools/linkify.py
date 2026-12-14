#!/usr/bin/env python3
"""给文稿中的 F-xx、G-xx 与题号引用加跳转链接，并在被引用处生成"被引用于"列表。

用法（在仓库根目录运行）：
    python3 tools/linkify.py            # 剥掉旧的生成内容后重新生成（幂等）
    python3 tools/linkify.py --check    # 只检查，不改文件

生成的内容：
- 锚点 <a id="..."></a>：放在标题行开头（含"专题小结"与"专题 X"标题）、被引用的步骤开头、拆解表行首列、附录段落开头、索引条目开头。
- 引用链接：[F-22](../foundations.md#f-22)、[G-25(1)](#g-25)、[题 (5)](hw05-stepwise.md#p-5) 等。
  明确指向补丁的引用（"G-30 的 v0.5 补丁""G-05（v0.5 补丁…）""本批 G-30 补丁"，或该引理只有一个补丁时的
  "G-xx 补丁"）链接到对应的补丁卡 patch-g-xx。
- 编号位数不限（G-100、F-100 也能识别），编号右侧必须是非数字。
- 批次编号为 hwNN，参考题批次在后面加一个小写字母（hw06r）；专题字母为 A~Z，之后接两个字母（AA、AB）。

只有生成器自己的锚点命名空间（f-/g-/patch-g-/p-/app-/tbl-/topic(s)/breakdown/skip/appendix/
supplement/pool/patch-pool）会被剥离；其他手写的 <a id="..."></a> 原样保留。
- <!-- gen:start --> ... <!-- gen:end --> 块：放在标题行下方，含"↑ 索引"链接与可折叠的"被引用于"列表。
- lemma-library.md 每个条目下的"*位置*"与"*被引用于*"子条目。
"""
import os
import re
import sys
from collections import OrderedDict, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOUND = 'foundations.md'
LIB = 'lemma-library.md'
# 批次编号：hw06、hw12；作业之间只给了参考题的批次在前一次作业的编号后加一个小写字母（hw06r）
BATCH = r'hw\d{2,}[a-z]?'

# ---------------------------------------------------------------- 文件与批次


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


def batch_order():
    """按 lemma-library.md 版本记录中出现的先后确定批次顺序。"""
    lib = strip(read(LIB))
    lib = lib[lib.find('## 版本记录'):]
    order = []
    for m in re.finditer(r'batches/(' + BATCH + r')-diff\.md', lib):
        if m.group(1) not in order:
            order.append(m.group(1))
    for name in sorted(os.listdir(os.path.join(ROOT, 'batches'))):
        m = re.match(r'(' + BATCH + r')-diff\.md$', name)
        if m and m.group(1) not in order:
            order.append(m.group(1))
    return order


def all_files(order):
    files = [FOUND, LIB]
    for b in order:
        for kind in ('diff', 'stepwise'):
            p = 'batches/%s-%s.md' % (b, kind)
            if os.path.exists(os.path.join(ROOT, p)):
                files.append(p)
    return files


def relpath(src, dst):
    """src 文件中指向 dst 文件的相对路径（同文件返回空串）。"""
    if src == dst:
        return ''
    return os.path.relpath(dst, os.path.dirname(src) or '.').replace(os.sep, '/')


# ---------------------------------------------------------------- 剥离旧的生成内容

GEN_BLOCK = re.compile(r'<!-- gen:start -->\n.*?<!-- gen:end -->\n\n', re.S)
LIB_SUB = re.compile(r'^  - \*(?:位置|被引用于)\*.*\n', re.M)
# 只剥离生成器自己的锚点命名空间（E.4），手写的其他锚点原样保留
GEN_ID = (r'(?:(?:patch-)?[fg]-\d+(?:-\d+)?|p-[a-z0-9]+(?:-\d+)?|app-[a-z0-9]+|tbl-[a-z0-9]+'
          r'|topics|topic-[a-z]{1,2}|breakdown|skip|appendix|supplement|pool|patch-pool)')
ANCHOR = re.compile(r'<a id="' + GEN_ID + r'"></a>')
REF_TEXT = r'(?:[FG]-\d{2,}(?:\([0-9a-z]+\))*|题 \((?:S?\d+|[a-z])\)(?:\([a-z]\))*|\((?:S?\d+)\)(?:\([a-z]\))*|补充题 S\d+|S\d+|' + BATCH + r' \(S?\d+\)|附录题 \d+)'
GEN_LINK = re.compile(r'\[(' + REF_TEXT + r')\]\(([\w./-]*\.md)?#[a-z0-9-]+\)')


def strip(s):
    s = GEN_BLOCK.sub('', s)
    s = LIB_SUB.sub('', s)
    s = ANCHOR.sub('', s)
    s = GEN_LINK.sub(r'\1', s)
    return s


# ---------------------------------------------------------------- 行内扫描（跳过数学与代码）


def segments(line):
    """把一行切成 (是否可处理, 文本) 片段；$...$ 与 `...` 内的文本不可处理。"""
    out = []
    buf = ''
    mode = None  # None / '$' / '`'
    i = 0
    while i < len(line):
        c = line[i]
        if mode is None:
            if c == '$' and not line.startswith('$$', i):
                out.append((True, buf)); buf = c; mode = '$'
            elif c == '`':
                out.append((True, buf)); buf = c; mode = '`'
            else:
                buf += c
        else:
            buf += c
            if c == mode and not (c == '$' and i > 0 and line[i - 1] == '\\'):
                out.append((False, buf)); buf = ''; mode = None
        i += 1
    out.append((mode is None, buf))
    return out


RE_FG = re.compile(r'(?<![\w-])([FG])-(\d{2,})(?!\d)((?:\([0-9a-z]+\))*)')
# 紧跟在 G 编号后面的补丁说明："的 v0.5 补丁"、"（v0.5 补丁"、" 补丁"、"（补丁"
RE_PATCH_AFTER = re.compile(r'\s*(?:的\s*(v0\.\d+(?:\.\d+)?)\s*补丁|（(v0\.\d+(?:\.\d+)?)\s*补丁|（?(补丁))')
RE_PROB = re.compile(r'题 ((?:\((?:S?\d+|[a-z])\))+)')
RE_SUPP = re.compile(r'补充题 (S\d+)((?:、S\d+)*)')
RE_HW = re.compile(r'(' + BATCH + r') \((S?\d+)\)')
RE_APP = re.compile(r'附录题 (\d+)')


def find_refs(text):
    """返回 [(start, end, kind, payload, patch)]，kind ∈ F/G/prob/hw/app。

    patch 只对 G 有意义：None（普通引用）、'' （"G-xx 补丁"，未写版本）或版本号如 'v0.5'。
    """
    refs = []
    for m in RE_FG.finditer(text):
        patch = None
        if m.group(1) == 'G':
            pm = RE_PATCH_AFTER.match(text, m.end())
            if pm:
                patch = pm.group(1) or pm.group(2) or ''
        refs.append((m.start(), m.end(), m.group(1), m.group(2), patch))
    for m in RE_PROB.finditer(text):
        # "题 (8)(a)(b)" 是一题的子问，链接到 (8)；"题 (4)(5)" 是两题，各自链接
        base = m.start(1)
        cur = None
        for g in re.finditer(r'\((S?\d+|[a-z])\)', m.group(1)):
            gs, ge = base + g.start(), base + g.end()
            if re.fullmatch(r'S?\d+', g.group(1)):
                if cur:
                    refs.append((cur[0], cur[1], 'prob', cur[2], None))
                cur = [m.start() if cur is None else gs, ge, g.group(1)]
            elif cur:
                cur[1] = ge
        if cur:
            refs.append((cur[0], cur[1], 'prob', cur[2], None))
    for m in RE_SUPP.finditer(text):
        refs.append((m.start(), m.start() + len('补充题 ') + len(m.group(1)), 'prob', m.group(1), None))
        p = m.start() + len('补充题 ') + len(m.group(1))
        for extra in re.findall(r'、(S\d+)', m.group(2)):
            refs.append((p + 1, p + 1 + len(extra), 'prob', extra, None))
            p += 1 + len(extra)
    for m in RE_HW.finditer(text):
        refs.append((m.start(), m.end(), 'hw', (m.group(1), m.group(2)), None))
    for m in RE_APP.finditer(text):
        refs.append((m.start(), m.end(), 'app', m.group(1), None))
    refs.sort()
    # 去掉重叠（保留先出现的）
    out = []
    last = -1
    for r in refs:
        if r[0] >= last:
            out.append(r)
            last = r[1]
    return out


def slug(t):
    return re.sub(r'[^a-z0-9]', '', t.lower())


# ---------------------------------------------------------------- 结构识别


class Ctx:
    """一行所在的位置：anchor 为该位置的锚点 id，label 为返回列表中显示的文字。"""

    def __init__(self, section_id=None, section_label=None, sec_key=None):
        self.section_id = section_id
        self.section_label = section_label
        self.sec_key = sec_key          # 该节本身对应的引理，例如 ('F','22') 或 ('G','25')
        self.step = None
        self.step_prefix = None         # 步骤锚点前缀，例如 'p-1'、'g-26'


def file_tag(path, order):
    if path == FOUND:
        return '基础事实'
    if path == LIB:
        return '索引'
    m = re.match(r'batches/(' + BATCH + r')-(diff|stepwise)\.md', path)
    return '%s %s' % (m.group(1), 'Diff' if m.group(2) == 'diff' else '逐步')


def scan(path, text):
    """逐行确定上下文。返回 [(line, ctx_snapshot, flags)]。

    ctx_snapshot = (anchor_id, label, sec_key, is_step)；flags 记录本行需要的结构锚点。
    """
    lines = text.split('\n')
    res = []
    kind = 'found' if path == FOUND else 'lib' if path == LIB else ('diff' if path.endswith('-diff.md') else 'step')
    ctx = Ctx()
    skip_section = False
    in_appendix = False
    lib_entry = None
    for idx, line in enumerate(lines):
        flags = {}
        stripped = line.strip()
        # ---- 标题
        if line.startswith('#'):
            in_appendix = False
            skip_section = False
            ctx = Ctx()
            lib_entry = None
            h = line.lstrip('#').strip()
            hid = None
            if kind == 'found':
                m = re.match(r'([FG])-(\d{2,})(?!\d)', h)
                if m:
                    hid = '%s-%s' % (m.group(1).lower(), m.group(2))
                    ctx = Ctx(hid, '%s-%s%s' % (m.group(1), m.group(2), '' if m.group(1) == 'F' else ' 逐步版'), (m.group(1), m.group(2)))
                    ctx.step_prefix = hid
                    flags['heading'] = ('found', m.group(1), m.group(2))
                elif h.startswith('0.'):
                    ctx = Ctx(None, '引用规则')
            elif kind == 'lib':
                if '常驻反例池' in h:
                    hid = 'pool'
                    ctx = Ctx('pool', '反例池')
                elif '版本记录' in h:
                    skip_section = True
                elif h.startswith('['):
                    ctx = Ctx(None, h)
            elif kind == 'diff':
                m = re.match(r'\[(ADD|UPGRADE|PATCH)\] G-(\d{2,})(?!\d)', h)
                if m:
                    t, n = m.group(1), m.group(2)
                    hid = ('patch-g-%s' if t == 'PATCH' else 'g-%s') % n
                    lab = 'G-%s %s' % (n, '补丁' if t == 'PATCH' else '卡')
                    ctx = Ctx(hid, lab, None if t == 'PATCH' else ('G', n))
                    ctx.step_prefix = hid
                    flags['heading'] = ('card', t, n)
                elif h.startswith('[PATCH] 常驻反例池'):
                    hid = 'patch-pool'
                    ctx = Ctx(hid, '反例池补丁')
                elif h.startswith('0.'):
                    hid = 'breakdown'
                    ctx = Ctx(hid, '拆解表')
                elif 'SKIP' in h:
                    hid = 'skip'
                    ctx = Ctx(hid, 'SKIP')
                elif h.startswith('附录'):
                    hid = 'appendix'
                    ctx = Ctx(hid, '附录')
                    in_appendix = True
                elif h.startswith('补充题'):
                    hid = 'supplement'
                    ctx = Ctx(hid, '补充题')
                elif '专题小结' in h:
                    hid = 'topics'
                    ctx = Ctx(hid, '专题小结')
                elif re.match(r'专题\s*([A-Z]{1,2})(?![A-Za-z])', h):
                    # 专题字母跨批次续编：A~Z 之后接 AA、AB……
                    x = re.match(r'专题\s*([A-Z]{1,2})(?![A-Za-z])', h).group(1)
                    hid = 'topic-' + x.lower()
                    ctx = Ctx(hid, '专题 ' + x)
                elif line.startswith('# '):
                    ctx = Ctx(None, '开头')
            elif kind == 'step':
                m = re.match(r'\((S?\d+)\)', h)
                if m:
                    hid = 'p-%s' % slug(m.group(1))
                    ctx = Ctx(hid, '(%s)' % m.group(1))
                    ctx.step_prefix = hid
            flags['hid'] = hid
            res.append((line, None, flags))
            continue
        if skip_section or line.startswith('>'):
            res.append((line, None, flags))
            continue
        # ---- 索引条目
        if kind == 'lib':
            m = re.match(r'- \*\*G-(\d{2,})(?!\d)', line)
            if m:
                lib_entry = m.group(1)
                flags['lib_entry'] = lib_entry
            elif not line.startswith('  '):
                lib_entry = None
            if lib_entry:
                snap = ('g-' + lib_entry, 'G-%s 条目' % lib_entry, ('G', lib_entry), False)
            else:
                snap = (ctx.section_id, ctx.section_label, None, False)
            res.append((line, snap, flags))
            continue
        # ---- 拆解表
        if kind == 'diff' and line.startswith('| (') and ctx.section_id == 'breakdown':
            cell = line.split('|')[1].strip()
            rid = 'tbl-' + slug(cell)
            flags['table'] = rid
            res.append((line, (rid, '拆解表 %s' % cell, None, False), flags))
            continue
        # ---- 附录段落
        if kind == 'diff' and in_appendix:
            m = re.match(r'\*\*\((S?\d+)\)\*\*', line)
            if m:
                aid = 'app-' + slug(m.group(1))
                ctx = Ctx(aid, '附录 (%s)' % m.group(1))
                ctx.section_id = aid
                flags['app'] = aid
            res.append((line, (ctx.section_id, ctx.section_label, None, False), flags))
            continue
        # ---- 步骤
        if ctx.step_prefix:
            if kind == 'diff':
                m = re.match(r'    (\d+)\. ', line)
                cont = line.startswith('        ') or stripped == ''
            else:
                m = re.match(r'(\d+)\. ', line)
                cont = line.startswith('    ') or stripped == ''
            if m:
                ctx.step = m.group(1)
                flags['step'] = '%s-%s' % (ctx.step_prefix, ctx.step)
            elif not cont:
                ctx.step = None
        if ctx.step:
            snap = ('%s-%s' % (ctx.step_prefix, ctx.step), '%s 第 %s 步' % (ctx.section_label, ctx.step), ctx.sec_key, True)
        else:
            snap = (ctx.section_id, ctx.section_label, ctx.sec_key, False)
        res.append((line, snap, flags))
    return res


# ---------------------------------------------------------------- 主位置


def locate(order):
    primary = {}           # ('G','25') -> (file, id)
    cards = defaultdict(list)   # G -> [(file, id, '卡片（hw04 ADD）')]
    patches = defaultdict(list)
    fstep = {}
    for b in order:
        p = 'batches/%s-diff.md' % b
        if not os.path.exists(os.path.join(ROOT, p)):
            continue
        for m in re.finditer(r'^### \[(ADD|UPGRADE|PATCH)\] G-(\d{2,})(?!\d)', strip(read(p)), re.M):
            t, n = m.groups()
            if t == 'PATCH':
                patches[n].append((p, 'patch-g-' + n, '补丁（%s）' % b))
            else:
                cards[n].append((p, 'g-' + n, '卡片（%s %s）' % (b, t)))
                primary[('G', n)] = (p, 'g-' + n)
    for m in re.finditer(r'^### ([FG])-(\d{2,})(?!\d)', strip(read(FOUND)), re.M):
        k, n = m.groups()
        if k == 'F':
            primary[('F', n)] = (FOUND, 'f-' + n)
        else:
            fstep[n] = (FOUND, 'g-' + n, '逐步版')
            primary.setdefault(('G', n), (FOUND, 'g-' + n))
    for m in re.finditer(r'^- \*\*G-(\d{2,})(?!\d)', strip(read(LIB)), re.M):
        primary.setdefault(('G', m.group(1)), (LIB, 'g-' + m.group(1)))
    return primary, cards, patches, fstep


def version_batches():
    """版本记录中"- **v0.5**（……`batches/hw02-diff.md`）"给出的版本号 → 批次。"""
    lib = strip(read(LIB))
    lib = lib[lib.find('## 版本记录'):]
    out = {}
    for m in re.finditer(r'^- \*\*(v\d+(?:\.\d+)+)\*\*.*?batches/(' + BATCH + r')-diff\.md', lib, re.M):
        out.setdefault(m.group(1), m.group(2))
    return out


# ---------------------------------------------------------------- 生成


def build(order):
    files = all_files(order)
    texts = {f: strip(read(f)) for f in files}
    scans = {f: scan(f, texts[f]) for f in files}
    primary, cards, patches, fstep = locate(order)
    vbatch = version_batches()

    def batch_of(path):
        m = re.match(r'batches/(' + BATCH + r')-', path)
        return m.group(1) if m else None

    def patch_target(src, n, patch):
        """补丁引用的目标文件；找不到唯一的补丁卡时返回 None（退回主位置）。"""
        files_ = [p for p, _, _ in patches.get(n, [])]
        if not files_:
            return None
        if patch:   # 写明了版本
            b = vbatch.get(patch)
            p = 'batches/%s-diff.md' % b if b else None
            return p if p in files_ else None
        b = batch_of(src)  # 未写版本：优先本批的补丁，否则要求只有一个补丁
        if b and 'batches/%s-diff.md' % b in files_:
            return 'batches/%s-diff.md' % b
        return files_[0] if len(files_) == 1 else None

    def target_of(src, kind, payload, snap, patch=None):
        """返回 (目标文件, id, 计入返回列表的键或 None)。"""
        if kind == 'F':
            return FOUND, 'f-' + payload, ('F', payload)
        if kind == 'G':
            if src == LIB:
                return LIB, 'g-' + payload, ('G', payload)
            if patch is not None:
                pf = patch_target(src, payload, patch)
                if pf:
                    return pf, 'patch-g-' + payload, ('G', payload)
            f, i = primary.get(('G', payload), (LIB, 'g-' + payload))
            return f, i, ('G', payload)
        if kind == 'prob':
            b = batch_of(src)
            if not b:
                return None
            return 'batches/%s-stepwise.md' % b, 'p-' + slug(payload), None
        if kind == 'hw':
            b, n = payload
            return 'batches/%s-stepwise.md' % b, 'p-' + slug(n), None
        if kind == 'app':
            return src, 'app-' + payload, None
        return None

    # pass 1：收集引用
    backlinks = defaultdict(OrderedDict)   # key -> {(src, anchor): label}
    needed_steps = defaultdict(set)
    for f in files:
        for line, snap, flags in scans[f]:
            if snap is None or line.startswith('|---'):
                continue
            for ok, seg in segments(line):
                if not ok:
                    continue
                for (_, _, kind, payload, patch) in find_refs(seg):
                    t = target_of(f, kind, payload, snap, patch)
                    if not t or not t[2] or not snap[0]:
                        continue
                    key = t[2]
                    if snap[2] == key:
                        continue  # 引理自己的那一节（卡片、逐步版或索引条目）
                    if snap[3]:
                        needed_steps[f].add(snap[0])
                    backlinks[key][(f, snap[0])] = '%s|%s' % (file_tag(f, order), snap[1])

    # pass 2：改写
    def linkify_line(f, line, snap):
        out = []
        for ok, seg in segments(line):
            if not ok:
                out.append(seg)
                continue
            refs = find_refs(seg)
            pos = 0
            buf = ''
            for (s, e, kind, payload, patch) in refs:
                t = target_of(f, kind, payload, snap, patch)
                buf += seg[pos:s]
                if t:
                    buf += '[%s](%s#%s)' % (seg[s:e], relpath(f, t[0]), t[1])
                else:
                    buf += seg[s:e]
                pos = e
            buf += seg[pos:]
            out.append(buf)
        return ''.join(out)

    def backlink_html(target_file, key):
        items = backlinks.get(key)
        if not items:
            return None
        groups = OrderedDict()
        for f in files:
            for (src, anchor), lab in items.items():
                if src == f:
                    tag, text = lab.split('|', 1)
                    groups.setdefault(tag, []).append('[%s](%s#%s)' % (text, relpath(target_file, src), anchor))
        return len(items), groups

    def gen_block(f, key, index_link):
        parts = []
        if index_link:
            parts.append('[↑ 索引](%s#%s)' % (relpath(f, LIB), index_link))
        bl = backlink_html(f, key) if key and primary.get(key, (None,))[0] == f else None
        if bl:
            n, groups = bl
            body = '\n\n'.join('**%s**：%s' % (tag, ' · '.join(v)) for tag, v in groups.items())
            if parts:
                parts.append('')
            parts.append('<details><summary>被引用于 %d 处</summary>\n\n%s\n\n</details>' % (n, body))
        if not parts:
            return None
        return '<!-- gen:start -->\n%s\n<!-- gen:end -->\n' % '\n'.join(parts)

    new = {}
    for f in files:
        out = []
        sc = scans[f]
        i = 0
        while i < len(sc):
            line, snap, flags = sc[i]
            if line.startswith('#'):
                hid = flags.get('hid')
                if hid:
                    m = re.match(r'(#+ )(.*)', line)
                    line = '%s<a id="%s"></a>%s' % (m.group(1), hid, m.group(2))
                out.append(line)
                h = flags.get('heading')
                blk = None
                if h and h[0] == 'found':
                    blk = gen_block(f, (h[1], h[2]), ('g-' + h[2]) if h[1] == 'G' else None)
                elif h and h[0] == 'card':
                    blk = gen_block(f, None if h[1] == 'PATCH' else ('G', h[2]), 'g-' + h[2])
                if blk:
                    out.append(blk)
                i += 1
                continue
            if flags.get('lib_entry'):
                # 条目标题中的编号本身不加链接，只在前面放锚点
                n = flags['lib_entry']
                m = re.match(r'- \*\*G-\d{2,}', line)
                line = '- <a id="g-%s"></a>**G-%s' % (n, n) + linkify_line(f, line[m.end():], snap)
            elif snap is not None and not line.startswith('|---'):
                line = linkify_line(f, line, snap)
            if flags.get('table'):
                line = re.sub(r'^\| ', '| <a id="%s"></a>' % flags['table'], line, count=1)
            if flags.get('app'):
                line = '<a id="%s"></a>%s' % (flags['app'], line)
            st = flags.get('step')
            if st and st in needed_steps[f]:
                line = re.sub(r'^(\s*\d+\. )', r'\1<a id="%s"></a>' % st, line, count=1)
            if flags.get('lib_entry'):
                n = flags['lib_entry']
                out.append(line)
                # 收集该条目的子条目
                j = i + 1
                while j < len(sc) and sc[j][0].startswith('  '):
                    sub_line, sub_snap, _ = sc[j]
                    out.append(linkify_line(f, sub_line, sub_snap) if sub_snap else sub_line)
                    j += 1
                hub = [('[%s](%s#%s)' % (lab, relpath(f, p), aid)) for p, aid, lab in cards.get(n, [])]
                hub += [('[%s](%s#%s)' % (lab, relpath(f, p), aid)) for p, aid, lab in patches.get(n, [])]
                if n in fstep:
                    p, aid, lab = fstep[n]
                    hub.append('[%s](%s#%s)' % (lab, relpath(f, p), aid))
                if hub:
                    out.append('  - *位置*：' + ' · '.join(hub))
                if primary.get(('G', n), (None,))[0] == LIB:
                    bl = backlink_html(LIB, ('G', n))
                    if bl:
                        cnt, groups = bl
                        out.append('  - *被引用于*（%d 处）：' % cnt + '；'.join('**%s** %s' % (tag, ' · '.join(v)) for tag, v in groups.items()))
                i = j
                continue
            out.append(line)
            i += 1
        new[f] = '\n'.join(out)
    return new


# ---------------------------------------------------------------- 检查


def check(order):
    files = all_files(order)
    ids = {}
    ok = True
    for f in files:
        t = read(f)
        found = re.findall(r'<a id="([^"]+)"></a>', t)
        dup = {x for x in found if found.count(x) > 1}
        if dup:
            print('%s: 重复 id %s' % (f, sorted(dup))); ok = False
        ids[f] = set(found)
    nlinks = 0
    for f in files:
        t = read(f)
        for m in re.finditer(r'\]\(([\w./-]*\.md)?#([a-z0-9-]+)\)', t):
            nlinks += 1
            tgt = os.path.normpath(os.path.join(os.path.dirname(f), m.group(1))) if m.group(1) else f
            tgt = tgt.replace(os.sep, '/')
            if tgt not in ids or m.group(2) not in ids[tgt]:
                print('%s: 链接目标不存在 %s#%s' % (f, m.group(1) or '', m.group(2))); ok = False
        bare = 0
        skip = False
        for line in t.split('\n'):
            if line.startswith('#'):
                skip = '版本记录' in line
                continue
            if skip or line.startswith('>') or line.startswith('|---'):
                continue
            plain = re.sub(r'\[[^\]]*\]\([^)]*#[^)]*\)', '', line)
            plain = re.sub(r'^- (<a id="[^"]*"></a>)?\*\*G-\d{2,}', '', plain)  # 索引条目标题
            for okseg, seg in segments(plain):
                if okseg:
                    for r in find_refs(seg):
                        if r[2] in ('F', 'G') or (r[2] in ('prob',) and f.startswith('batches/')) or r[2] in ('hw', 'app'):
                            bare += 1
                            print('%s: 未链接 %r' % (f, seg[r[0]:r[1]]))
        if bare:
            ok = False
        for i, line in enumerate(t.split('\n'), 1):
            if line.replace('$$', '').count('$') % 2:
                print('%s:%d: $ 不成对' % (f, i)); ok = False
    print('文件 %d 个，锚点 %d 个，链接 %d 个：%s' % (len(files), sum(len(v) for v in ids.values()), nlinks, '通过' if ok else '有问题'))
    return ok


def main():
    order = batch_order()
    if '--check' in sys.argv:
        sys.exit(0 if check(order) else 1)
    new = build(order)
    changed = 0
    for f, s in new.items():
        if read(f) != s:
            write(f, s)
            changed += 1
    print('已更新 %d 个文件（批次顺序：%s）' % (changed, ' → '.join(order)))


if __name__ == '__main__':
    main()
