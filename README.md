# AA-conclusion

抽象代数中层引理库（胶水引理），按作业批次增量合并。

- `lemma-library.md`：当前已合并的引理库索引，下一批 Diff 时直接把它当作【现有引理库索引】。
- `batches/hwNN-diff.md`：每批作业的完整输出，包括逐题拆解、ADD / UPGRADE / PATCH 卡片、SKIP 清单、专题小结（自第二、三次作业起）和完整证明附录。
- `batches/hwNN-stepwise.md`：每批作业的逐步有据证明，每一步下面写明依据。
- `foundations.md`：逐步证明引用的基础事实 F-xx（各附证明）与库引理的逐步版证明。
- `conventions.md`：生成规范（注意事项），每批都按它生成；原题较少时按其中 D 节补充经典题，编号为 (S1)(S2)…。
- `tools/linkify.py`：给 F-xx、G-xx、题号引用加跳转链接，并在被引用处生成可折叠的"被引用于"列表。每批写完后运行 `python3 tools/linkify.py`，再运行 `python3 tools/linkify.py --check` 检查。适用于 Typora、VS Code 预览与 GitHub。

## 已处理批次

| 批次 | 内容 | 库版本 |
|---|---|---|
| 第六次作业（10-29） | Sylow 定理应用、直积，15 题 | v0.2 / v0.2.1 |
| 第四次作业（10-15） | 群作用、共轭类，5 题 + 补充 5 题 | v0.3 |
| 第五次作业（10-23） | Cayley 定理、作用的应用，5 题 + 补充 6 题 | v0.4 |
| 第二次作业（09-24） | 元素的阶、循环群、正规子群，11 题 + 补充 5 题；专题 A~D | v0.5 |
