# 第六次作业 · 中层引理 Diff（对 v0.1：G-01~G-16）

> 输入：《抽象代数第六次作业》(2026-10-29) 共 15 题，只有题目、没有解答，所以先给出严谨证明（见附录）再提取。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×8（G-17~G-24）｜UPGRADE ×2（G-10、G-11）｜PATCH ×5（G-02、G-03、G-08、G-14、反例池）｜SKIP 6 项（(4)、(10)(a)(b)、(13)、(14)、(15)）。

## 0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| (1) | Cauchy 取 2 阶元 $b$；左正则表示下 $\lambda_b$ 是 $n$ 个不交对换之积，$n$ 奇 ⇒ 奇置换；$\ker(\mathrm{sgn}\circ\lambda)$ 指数 2 | 正则表示中元素的轮换型；含奇置换 ⇒ 指数 2 | ADD G-17 |
| (2) | $G$ 共轭作用于非正规子群集合，每条轨道长 $[G:N_G(H)]$ 是 $p$ 的正幂 | 不动点同余；不动点 = 正规子群 | ADD G-18，PATCH G-14 |
| (3) | ⇒ Lagrange；⇐ 若素数 $q\neq p$ 整除 $\lvert G\rvert$，Cauchy 给出 $q$ 阶元 | Cauchy 需要有限性 | ADD G-19 |
| (4) | $85=5\cdot17$，$5\nmid16$ | — | SKIP（G-11 实例） |
| (5) | $n_7\in\{1,5,25\}\cap(1+7\mathbb Z)=\{1\}$，$n_5\in\{1,7\}\cap(1+5\mathbb Z)=\{1\}$，内直积 | Sylow 全正规 ⇒ 内直积；$p^2$ 阶群交换 | UPGRADE G-11 |
| (6) | $n_2\in\{1,3\}$；$n_2=3$ 时 $N_G(P)$ 指数 3，$24\nmid3!$ | 用 Sylow 计数造出小指数子群 | PATCH G-02 |
| (7) | $gPg^{-1}\le N_G(P)$，$P$ 是 $N_G(P)$ 唯一的 Sylow 子群 | 正规 Sylow ⇔ 唯一 Sylow | ADD G-22，PATCH G-03 |
| (8)(a)(b) | (a) 比较 $p$-部分；(b) $xN$ 的阶同时整除 $\operatorname{ord}(x)$ 与 $[G:N]$ | 商群中阶的整除关系 | ADD G-20 |
| (8)(c) | Frattini：$gPg^{-1}=nPn^{-1}$，$n\in N$ | 共轭必须在 $N$ 内完成 | ADD G-21 |
| (9) | $a$ 为 3 阶、$b$ 为 2 阶，$bab^{-1}=a^{\pm1}$ | $k^2\equiv1\pmod p\Rightarrow k\equiv\pm1$；由关系定出乘法表 | ADD G-23 |
| (10)(a)(b) | 交换坐标 / 重组坐标 | — | SKIP |
| (10)(c) | 投影 $G_1\times G_2\to G_2$ 的核为 $G_1$ | 补子同构于商 | PATCH G-08 |
| (11) | $\operatorname{ord}(a,b)=9\iff\operatorname{ord}b=9$ 且 $\operatorname{ord}a\in\{1,3\}$，共 $3\times6=18$ 个 | 解数相乘再做差分 | ADD G-24 |
| (12) | $\mathbb Z\times0$ 与 $0\times\mathbb Z$ 交平凡，但 $\mathbb Z$ 中任两个非零子群交非零 | 循环群的商仍循环 | UPGRADE G-10 |
| (13) | $\varphi\times\psi$ | — | SKIP |
| (14) | 交换群中 $\mathbb R^+\cap U_2=\{1\}$，$\mathbb R^+U_2=\mathbb R^*$ | 交换群中正规性自动成立 | SKIP（并入 G-08 补丁） |
| (15) | $a+bi\mapsto(a,b)$ | — | SKIP |

---

## 1. ADD

### [ADD] G-17 [证正规] Sylow 2-子群循环 ⇒ 指数 2 正规子群（正则表示奇置换判别）
- **精确命题：** 设 $G$ 为有限群，其 Sylow 2-子群非平凡且循环（等价：存在 $g\in G$，$\operatorname{ord}(g)$ 为偶数且 $\lvert G\rvert/\operatorname{ord}(g)$ 为奇数）。则 $N=\ker(\mathrm{sgn}\circ\lambda)$ 是 $G$ 的指数 2 正规子群，其中 $\lambda:G\to S_{\lvert G\rvert}$ 为左正则表示。
  - 特例：$\lvert G\rvert=2n$，$n$ 奇 ⇒ 存在指数 2 正规子群 $N$，且 $N$ 恰为 $G$ 中全体奇数阶元素（由 G-20），从而 $N\operatorname{char}G$；$n>1$ 时 $G$ 非单。
  - 推论（正规 2-补）：若 Sylow 2-子群循环且阶为 $2^a$，则存在奇数阶正规子群 $O$，$[G:O]=2^a$。
- **考场触发信号：** 题干给出 $\lvert G\rvert=2n$（$n$ 奇）或 $\lvert G\rvert=4k+2$；要求"证明非单"或"证明有指数 2 子群"；已知 Sylow 2-子群为 $\mathbb Z_2$、$\mathbb Z_4$ 等循环群。
- **一句话复现锚点：** 取 Sylow 2-子群的生成元 $g$，$\operatorname{ord}(g)=2^a$。$\lambda_g$ 的轨道是右陪集 $\langle g\rangle x$，所以 $\lambda_g$ 是 $m=\lvert G\rvert/2^a$（奇数）个互不相交的 $2^a$-轮换之积，$\mathrm{sgn}(\lambda_g)=(-1)^{(2^a-1)m}=-1$。于是 $\mathrm{sgn}\circ\lambda:G\to\{\pm1\}$ 满射，其核指数为 2。
- **隐藏胶水与易错点：**
  - ① 必须用**正则表示**（无不动点），才能保证每条轮换的长度恰为 $\operatorname{ord}(g)$；作用在别的集合上时轮换型不受控。
  - ② 一般事实：$H\le S_n$ 含奇置换 ⇒ $H\cap A_n$ 在 $H$ 中指数为 2（因为 $\mathrm{sgn}\vert_H$ 满射）。
  - ③ 推论的归纳：$N$ 的 Sylow 2-子群阶为 $2^{a-1}$，且循环（它含于 $G$ 的某个循环 Sylow 2-子群）。由归纳得 $N$ 的奇阶正规子群 $O$，$O$ 是 $N$ 的正规 Hall 子群，所以 $O\operatorname{char}N$（G-20 推论 2），再由 G-03 得 $O\trianglelefteq G$。漏掉"char"这一步，就只能得到 $O\trianglelefteq N$。
- **条件边界与最小反例：** 删"Sylow 2-子群循环" → $A_4$：Sylow 2-子群为 $V_4$，而 $A_4$ 没有 6 阶子群，所以没有指数 2 子群。这也是原题删去"$n$ 奇"（$12=2\cdot6$）时的反例。
- **来源溯源：** 题 (1)。

### [ADD] G-18 [计数与同余] 有限 $p$-群作用的不动点同余
- **精确命题：** 设有限 $p$-群 $P$ 作用于有限集 $X$，$X^P$ 为不动点集，则 $\lvert X\rvert\equiv\lvert X^P\rvert\pmod p$。特别地，$p\nmid\lvert X\rvert\Rightarrow X^P\neq\varnothing$。常用三种取法：
  1. 有限 $p$-群 $G$ 共轭作用于自身的全体子群：不动点就是正规子群，所以**非正规子群个数 $\equiv0\pmod p$**（等价地，子群总数 $\equiv$ 正规子群个数 $\pmod p$）。
  2. $G$ 共轭作用于正规子群 $N$：不动点为 $N\cap Z(G)$，这就是 G-13。
  3. $H$ 为有限群 $G$ 的 $p$-子群，$H$ 左乘作用于 $G/H$：不动点集为 $N_G(H)/H$，所以 $[N_G(H):H]\equiv[G:H]\pmod p$。
- **考场触发信号：** 出现"个数是 $p$ 的倍数""模 $p$ 同余""证明存在被 $p$-群固定的元素 / 陪集 / 子群"；或者 $p$-群配上某个有限集合。
- **一句话复现锚点：** $X$ 是轨道的不交并，每条轨道长为 $[P:\operatorname{Stab}]$，整除 $\lvert P\rvert=p^n$；所以轨道长要么是 1（不动点），要么被 $p$ 整除。两边模 $p$ 即得。
- **隐藏胶水与易错点：**
  - ① 取法 1 中，$H$ 是不动点 $\iff N_G(H)=G\iff H\trianglelefteq G$。若只作用于非正规子群集合，要先验证它在共轭下封闭：$gHg^{-1}$ 正规会推出 $H$ 正规。
  - ② 取法 3 中，$hgH=gH\ (\forall h\in H)\iff g^{-1}Hg\subseteq H$；要用有限性才能得到 $g^{-1}Hg=H$，即 $g\in N_G(H)$。
  - ③ $P$ 与 $X$ 都必须有限。
- **条件边界与最小反例：** 删"$P$ 为 $p$-群" → $S_3$ 自然作用于 $\{1,2,3\}$，取 $p=2$：$\lvert X\rvert=3$，不动点 0 个，$3\not\equiv0\pmod2$。对应地，$S_3$ 恰有 3 个非正规子群（三个 2 阶子群），不是 2 的倍数。
- **来源溯源：** 题 (2)。

### [ADD] G-19 [算阶与指数] 有限 $p$-群的元素阶刻画
- **精确命题：** 设 $G$ 为有限群，$\lvert G\rvert>1$，$p$ 为素数。则 $\lvert G\rvert=p^n\ (n\ge1)\iff G$ 中每个元素的阶都是 $p$ 的方幂。推论：有限群中每个非单位元都是 $p$ 阶 ⇒ $\lvert G\rvert=p^n$；$p=2$ 时再由 G-07 得 $G$ 交换，视为 $\mathbb F_2$-向量空间即得 $G\cong\mathbb Z_2^n$。
- **考场触发信号：** 要证明某个子群 / 商群是 $p$-群，但手里只有元素阶的信息；或者研究对象由"$p$-元素"生成或组成。
- **一句话复现锚点：** ⇒：由 Lagrange，$\operatorname{ord}(x)\mid p^n$。⇐：若有素数 $q\neq p$ 整除 $\lvert G\rvert$，Cauchy 给出 $q$ 阶元，矛盾；所以 $\lvert G\rvert$ 的素因子只有 $p$。
- **隐藏胶水与易错点：** "⇐"本质上依赖 Cauchy，而 Cauchy 需要有限性。对无限群，教材常直接把"每个元素的阶都是 $p$ 的方幂"取作 $p$-群的定义，此时它与"阶为 $p^n$"不再等价。
- **条件边界与最小反例：** 删"有限" → $\bigoplus_{i\in\mathbb N}\mathbb Z_p$（或 Prüfer 群 $\mathbb Z(p^\infty)$）：每个非零元的阶都是 $p$（或 $p$ 的方幂），但群是无限的，不可能有 $\lvert G\rvert=p^n$。
- **来源溯源：** 题 (3)。

### [ADD] G-20 [商群拉回] 与指数互素的元素必落入正规子群
- **精确命题：** 设 $N\trianglelefteq G$，$[G:N]$ 有限。若 $x\in G$ 的阶有限且 $\gcd(\operatorname{ord}(x),[G:N])=1$，则 $x\in N$。从而对任一有限子群 $H\le G$，只要 $\gcd(\lvert H\rvert,[G:N])=1$，就有 $H\le N$。推论（$G$ 有限，$\lvert\cdot\rvert_p$ 表示 $p$-部分）：
  1. $p\nmid[G:N]\Rightarrow\mathrm{Syl}_p(N)=\mathrm{Syl}_p(G)$。
  2. 正规 Hall 子群（即 $\gcd(\lvert N\rvert,[G:N])=1$）是 $G$ 中唯一的 $\lvert N\rvert$ 阶子群，所以 $N\operatorname{char}G$。
  3. $[G:N]=2\Rightarrow$ 所有奇数阶元素都在 $N$ 中。
- **考场触发信号：** "证明 $G$ 的 Sylow $p$-子群含于 $N$"；题设出现"$p\nmid[G:N]$"；需要把元素或子群"塞进"某个正规子群；需要证明某个正规子群是特征子群。
- **一句话复现锚点：** 在 $G/N$ 中 $(xN)^{\operatorname{ord}(x)}=N$，所以 $\operatorname{ord}(xN)\mid\operatorname{ord}(x)$；又由 Lagrange，$\operatorname{ord}(xN)\mid[G:N]$。二者互素，故 $xN=N$。
- **隐藏胶水与易错点：**
  - ① 推论 1 要证双向包含。"$\subseteq$"只是阶数比较：$p\nmid[G:N]$ ⇒ $\lvert N\rvert_p=\lvert G\rvert_p$，这一方向不需要 $N$ 正规。"$\supseteq$"才要用本引理把 $P\in\mathrm{Syl}_p(G)$ 塞进 $N$。
  - ② 子群版本逐元素套用即可：$h\in H\Rightarrow\operatorname{ord}(h)\mid\lvert H\rvert$。
  - ③ 推论 2：任一 $\lvert N\rvert$ 阶子群 $K$ 满足 $\gcd(\lvert K\rvert,[G:N])=1$，所以 $K\le N$，从而 $K=N$；而自同构保持子群的阶，故 $N$ 特征。
- **条件边界与最小反例：**
  - 删"$N\trianglelefteq G$" → $S_3$，$N=\langle(12)\rangle$（指数 3），$x=(13)$：$\gcd(2,3)=1$ 但 $x\notin N$。此时 $\mathrm{Syl}_2(N)=\{N\}\subsetneq\mathrm{Syl}_2(S_3)$。
  - 删"互素" → $V_4=\langle a\rangle\times\langle b\rangle$，$N=\langle a\rangle$，$x=b$：$\gcd(2,2)=2$，$b\notin N$。
- **来源溯源：** 题 (8)(a)(b)。

### [ADD] G-21 [证正规] Frattini 论证
- **精确命题：** 设 $G$ 有限，$N\trianglelefteq G$，$P\in\mathrm{Syl}_p(N)$，则 $G=N\,N_G(P)$，且 $[G:N]=[N_G(P):N_N(P)]$。特例（题 8(c)）：$p\nmid[G:N]$ 且 $P\in\mathrm{Syl}_p(G)$ 时，由 G-20 有 $P\in\mathrm{Syl}_p(N)$，故 $G=N\,N_G(P)$。
- **考场触发信号：** 已经有一个正规子群 $N$，又出现了它某个 Sylow 子群的正规化子；需要把 $G$ 写成"正规部分 · 正规化子"；需要证明 $N_G(P)$ 足够大，或证明某子群自正规化（见 G-22）。
- **一句话复现锚点：** 任取 $g\in G$。$gPg^{-1}\le gNg^{-1}=N$ 且与 $P$ 同阶，所以 $gPg^{-1}\in\mathrm{Syl}_p(N)$。**在 $N$ 内**用 Sylow 共轭，得 $n\in N$ 使 $gPg^{-1}=nPn^{-1}$，于是 $n^{-1}g\in N_G(P)$，$g=n\cdot(n^{-1}g)\in N\,N_G(P)$。
- **隐藏胶水与易错点：**
  - ① 共轭元 $n$ 必须取自 $N$（用的是 $N$ 的 Sylow 第二定理）。如果在 $G$ 中共轭，结论就变成平凡的。
  - ② $N$ 正规保证 $N\,N_G(P)$ 是子群，且 $N\,N_G(P)=N_G(P)\,N$。
  - ③ 指数等式由 G-08 的乘积公式读出：$N\cap N_G(P)=N_N(P)$。
- **条件边界与最小反例：**
  - 删"$N\trianglelefteq G$" → $S_3$，$N=P=\langle(12)\rangle$：$N_G(P)=P$，$N\,N_G(P)=P\neq S_3$。
  - 删"$P$ 是 $N$ 的 Sylow 子群"（只假设是 $p$-子群）→ $A_4$，$N=V_4$，$P=\langle(12)(34)\rangle$：$N_{A_4}(P)=V_4$，$N\,N_G(P)=V_4\neq A_4$。
- **来源溯源：** 题 (8)(c)。

### [ADD] G-22 [证正规] Sylow 正规化子自正规化
- **精确命题：** 设 $G$ 有限，$P\in\mathrm{Syl}_p(G)$，则 $N_G(N_G(P))=N_G(P)$。更一般地，若 $N_G(P)\le H\le G$，则 $N_G(H)=H$。推论（题 7）：$N_G(P)\trianglelefteq G\Rightarrow N_G(P)=G\Rightarrow P\trianglelefteq G$；含 $N_G(P)$ 的正规子群只能是 $G$ 本身。
- **考场触发信号：** 题干出现"$N_G(P)$ 正规"或"$N_G(P)\le H$"；需要证明某子群自正规化，或者"$H\trianglelefteq G\Rightarrow H=G$"。
- **一句话复现锚点：** 记 $M=N_G(P)$。若 $g\in N_G(M)$，则 $gPg^{-1}\le gMg^{-1}=M$；而 $P\trianglelefteq M$ 且 $P\in\mathrm{Syl}_p(M)$，所以 $P$ 是 $M$ 唯一的 Sylow $p$-子群，于是 $gPg^{-1}=P$，$g\in M$。一般形：令 $K=N_G(H)$，则 $H\trianglelefteq K$ 且 $P\in\mathrm{Syl}_p(H)$，对 $K$ 用 G-21 得 $K=H\,N_K(P)\le H\,N_G(P)=H$。
- **隐藏胶水与易错点：**
  - ① "正规 Sylow ⇒ 唯一 Sylow"来自所有 Sylow 子群彼此共轭。
  - ② 推论也可以走 G-03：$P$ 是 $M$ 唯一的 Sylow 子群 ⇒ $P\operatorname{char}M$，又 $M\trianglelefteq G$，所以 $P\trianglelefteq G$。这条路只能得到推论，得不到自正规化。
  - ③ 一般形中要先验证 $P$ 仍是 $H$ 的 Sylow 子群：$P\le H\le G$ 且 $\lvert P\rvert=\lvert G\rvert_p$。
- **条件边界与最小反例：** 删"$P$ 为 Sylow 子群"（只假设是 $p$-子群）→ $D_4$，$P=\langle s\rangle$：$N_G(P)=\langle r^2,s\rangle$ 指数为 2，故正规；但 $P\ntrianglelefteq D_4$，且 $N_G(N_G(P))=D_4\neq N_G(P)$。
- **来源溯源：** 题 (7)；一般形与题 (8)(c) 联动。

### [ADD] G-23 [小阶群分类] $2p$ 阶群只有两种
- **精确命题：** 设 $p$ 为奇素数，$\lvert G\rvert=2p$，则 $G\cong\mathbb Z_{2p}$ 或 $G\cong D_p$（$2p$ 阶二面体群）。取 $p=3$ 就是"6 阶群 $\cong\mathbb Z_6$ 或 $S_3$"。
- **考场触发信号：** 群的阶为 $6,10,14,22,\dots$；结论形如"同构于 $\mathbb Z_{2p}$ 或 $D_p$"；需要列出全部 $2p$ 阶群来做分类或找反例。
- **一句话复现锚点：** 由 Cauchy 取 $\operatorname{ord}(a)=p$、$\operatorname{ord}(b)=2$。$\langle a\rangle$ 指数为 2 故正规，设 $bab^{-1}=a^k$。由 $b^2=e$ 得 $a=b^2ab^{-2}=a^{k^2}$，所以 $p\mid k^2-1=(k-1)(k+1)$，$k\equiv\pm1$。
  - $k\equiv1$：$ab=ba$，由 G-09，$\operatorname{ord}(ab)=2p$，$G$ 循环。
  - $k\equiv-1$：$ba=a^{-1}b$，$G=\{a^ib^j\}$ 与 $D_p$ 的乘法表相同。
- **隐藏胶水与易错点：**
  - ① 要说明 $G=\{a^ib^j:0\le i<p,\ j\in\{0,1\}\}$，且这 $2p$ 个元素互异：$b\notin\langle a\rangle$，因为奇数阶群中没有 2 阶元。
  - ② "乘法表相同"需要写出 $a^ib^j\cdot a^kb^l=a^{i+(-1)^jk}b^{j+l}$，由此 $a^ib^j\mapsto r^is^j$ 是同构。
  - ③ $k^2\equiv1\Rightarrow k\equiv\pm1$ 用到 $p$ 是素数（$\mathbb Z_p$ 无零因子）。
- **条件边界与最小反例：**
  - 删"$p$ 为素数"，取 $2\cdot9=18$ → $\mathbb Z_3\times\mathbb Z_6$ 与 $\mathbb Z_3\times S_3$ 都既不是 $\mathbb Z_{18}$ 也不是 $D_9$。
  - $k^2\equiv1$ 的多余根：模 $15$ 有 $k=4$，得 $\mathbb Z_{15}\rtimes_4\mathbb Z_2\cong\mathbb Z_3\times D_5$（30 阶），既不是 $\mathbb Z_{30}$ 也不是 $D_{15}$。
- **来源溯源：** 题 (9)。

### [ADD] G-24 [算阶与指数] 直积中 $p^k$ 阶元计数（解数相乘 + 差分）
- **精确命题：** 记 $S_G(m)=\#\{x\in G:x^m=e\}$，则：
  1. $S_{\mathbb Z_n}(m)=\gcd(m,n)$；
  2. $S_{G_1\times G_2}(m)=S_{G_1}(m)\,S_{G_2}(m)$（对任意群成立）；
  3. 对素数幂 $p^k$（$k\ge1$），任意有限群中 $p^k$ 阶元的个数为 $S_G(p^k)-S_G(p^{k-1})$。

  合并得：$\mathbb Z_{n_1}\times\cdots\times\mathbb Z_{n_r}$ 中 $p^k$ 阶元的个数为 $\prod_i\gcd(p^k,n_i)-\prod_i\gcd(p^{k-1},n_i)$。
- **考场触发信号：** "求 $\mathbb Z_m\oplus\mathbb Z_n$ 中所有 $d$ 阶元 / 它们的个数"；"有多少个 $d$ 阶循环子群"（再除以 $\varphi(d)$）。
- **一句话复现锚点：** $mx\equiv0\pmod n\iff\frac{n}{\gcd(m,n)}\mid x$，解集为 $\langle n/\gcd(m,n)\rangle$，共 $\gcd(m,n)$ 个；直积逐分量计数；$x^{p^k}=e\iff\operatorname{ord}(x)\in\{1,p,\dots,p^k\}$，减去阶整除 $p^{k-1}$ 的部分，剩下的阶恰为 $p^k$。例：$\mathbb Z_6\oplus\mathbb Z_9$ 中 9 阶元有 $3\cdot9-3\cdot3=18$ 个。
- **隐藏胶水与易错点：**
  - ① 列举时用 G-10：$\operatorname{ord}(a,b)=\operatorname{lcm}$。它等于 $p^k$ ⟺ 至少一个分量的阶恰为 $p^k$，其余分量的阶整除 $p^k$；并不是"每个分量的阶都是 $p^k$"。
  - ② 一般的 $d$ 不能只做一次差分，需要对 $d$ 的因子做容斥（Möbius 反演）。
  - ③ 求 $d$ 阶**循环子群**的个数时，要除以 $\varphi(d)$。
- **条件边界与最小反例：**
  - 删"素数幂" → $\mathbb Z_6$ 中取 $d=6$：$S(6)-S(3)=6-3=3$，但 6 阶元只有 $\varphi(6)=2$ 个（多算了 2 阶元 $3$）；正确算法是 $S(6)-S(3)-S(2)+S(1)=2$。
  - 公式 1 删"循环" → $V_4$ 中 $S(2)=4\neq\gcd(2,4)=2$。
- **来源溯源：** 题 (11)。

---

## 2. UPGRADE

### [UPGRADE] G-10（替换旧 G-10）[证循环] 直积元素阶公式与"直积循环"完整判据
- **精确命题：**
  - (i) 在 $G_1\times G_2$ 中，若 $\operatorname{ord}(g_1)$、$\operatorname{ord}(g_2)$ 都有限，则 $\operatorname{ord}(g_1,g_2)=\operatorname{lcm}(\operatorname{ord}g_1,\operatorname{ord}g_2)$；若其中之一无限，则 $(g_1,g_2)$ 的阶无限。
  - (ii) 设 $G_1,G_2$ 都非平凡，则 $G_1\times G_2$ 循环 $\iff G_1,G_2$ 都是**有限**循环群且 $\gcd(\lvert G_1\rvert,\lvert G_2\rvert)=1$。
  - 特例：$\mathbb Z_m\times\mathbb Z_n\cong\mathbb Z_{mn}\iff\gcd(m,n)=1$；$\mathbb Z\oplus\mathbb Z$ 与 $\mathbb Z\oplus\mathbb Z_n\ (n>1)$ 都不循环。
- **考场触发信号：** "证明某个直积（不）循环"；"$\mathbb Z_m\oplus\mathbb Z_n$ 同构于什么"；"求直积中元素的阶"；直积中出现 $\mathbb Z$。
- **一句话复现锚点：**
  - (i) $(g_1,g_2)^k=e\iff\operatorname{ord}g_1\mid k$ 且 $\operatorname{ord}g_2\mid k$。
  - (ii)⇒：$G_1\cong(G_1\times G_2)/(\{e\}\times G_2)$，而循环群的商仍循环，所以两个因子都循环。若 $G_1\times G_2\cong\mathbb Z$，则 $G_1\times\{e\}$ 与 $\{e\}\times G_2$ 是两个交平凡的非零子群，但在 $\mathbb Z$ 中 $0\neq mn\in m\mathbb Z\cap n\mathbb Z$，矛盾。有限时若 $d=\gcd>1$，由 (i) 每个元素的阶都不超过 $\operatorname{lcm}=\lvert G_1\rvert\lvert G_2\rvert/d<\lvert G\rvert$。
  - (ii)⇐：两个生成元组成的对，其阶为 $\operatorname{lcm}$，等于两阶之积。
- **隐藏胶水与易错点：**
  - ① "循环群的同态像仍循环"（生成元映到生成元）是证明"不循环"的通用武器：只要找到一个不循环的商，例如 $\mathbb Z\oplus\mathbb Z\twoheadrightarrow\mathbb Z_2\oplus\mathbb Z_2$。
  - ② 无限情形不能比较阶数，要用"$\mathbb Z$ 的两个非零子群交非零"，或用"$\mathbb Z$ 无挠"排除 $\mathbb Z\times$（有限群）。
  - ③ 方向 ⇒ 中"各因子循环"对任意群成立，"阶互素"只对有限因子有意义。
- **条件边界与最小反例：**
  - 删"阶互素" → $V_4=\mathbb Z_2\times\mathbb Z_2$ 不循环。
  - 删"有限" → $\mathbb Z\times\mathbb Z_2$：两个因子都循环，但有非零挠元 $(0,1)$，而 $\mathbb Z$ 无挠；$\mathbb Z\oplus\mathbb Z$（题 12）同理不循环。
- **来源溯源：** 旧 G-10 + 题 (11)(12)。

### [UPGRADE] G-11（替换旧 G-11）[证交换/证循环] Sylow 全正规 ⇒ Sylow 内直积；阶型判据
- **精确命题：** 设 $G$ 有限，$\lvert G\rvert=p_1^{a_1}\cdots p_k^{a_k}$。若对每个 $i$ 都有 $n_{p_i}=1$（即各 Sylow 子群 $P_i$ 都正规），则 $G=P_1\times\cdots\times P_k$（内直积）。从而 $G$ 交换 $\iff$ 各 $P_i$ 交换，$G$ 循环 $\iff$ 各 $P_i$ 循环。常用阶型（Sylow 算术直接迫使 $n_p=1$）：
  1. $\lvert G\rvert=pq$，$p<q$，$p\nmid q-1$ ⇒ $G\cong\mathbb Z_{pq}$（即旧 G-11）；
  2. $\lvert G\rvert=p^2q$（$p\neq q$ 为素数），$p\nmid q-1$ 且 $q\nmid p^2-1$ ⇒ $G$ 交换，$G\cong\mathbb Z_{p^2q}$ 或 $\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_q$。
- **考场触发信号：** "证明 $N$ 阶群必循环 / 必交换"，且 $N$ 只含少数几个素因子。做法是逐个素数列出 $n_p$ 的候选，再用"$n_p\mid m$ 且 $n_p\equiv1\pmod p$"排除。实例：$85=5\cdot17$，$175=5^2\cdot7$，$45=3^2\cdot5$。
- **一句话复现锚点：** 对 $j$ 归纳。$M_j=P_1\cdots P_j$ 是正规子群之积，所以正规；各 $\lvert P_i\rvert$ 两两互素 ⇒ $M_{j-1}\cap P_j=\{e\}$ ⇒ $\lvert M_j\rvert=\lvert M_{j-1}\rvert\lvert P_j\rvert$。$j=k$ 时 $M_k=G$，逐层用 G-08 得到内直积。阶型 2：$n_q\in\{1,p,p^2\}$，而 $n_q=p$ 或 $p^2$ 都推出 $q\mid p^2-1$；$n_p\in\{1,q\}$，而 $n_p=q$ 推出 $p\mid q-1$。$P_p$ 为 $p^2$ 阶，故交换（G-04）；$P_q$ 循环。
- **隐藏胶水与易错点：**
  - ① 若干正规子群之积仍是正规子群；阶互素的子群交平凡（Lagrange）。
  - ② 列 $n_p$ 候选时必须穷举 $m$ 的**所有**因子。$p^2q$ 型中 $n_q=p^2$ 这一支最容易漏，它额外对应 $q\mid p+1$：例如 $A_4$ 有 $n_3=4$；75 阶非交换群 $(\mathbb Z_5\times\mathbb Z_5)\rtimes\mathbb Z_3$ 有 $n_3=25$。
  - ③ 阶型 2 只能推出交换，推不出循环。
- **条件边界与最小反例：**
  - 删"Sylow 全正规" → $S_3$：Sylow 子群 $\mathbb Z_2$、$\mathbb Z_3$ 都循环，但 $n_2=3$，$S_3$ 非交换。
  - 阶型 2 删"$q\nmid p^2-1$" → $\lvert G\rvert=18=3^2\cdot2$，$D_9$ 有 $n_2=9$，非交换。
  - 阶型 2 删"$p\nmid q-1$" → $\lvert G\rvert=20=2^2\cdot5$，$D_{10}$ 有 $n_2=5$，非交换。
  - 把"交换"加强为"循环"不成立 → 45 阶群 $\mathbb Z_3\times\mathbb Z_3\times\mathbb Z_5$。
- **来源溯源：** 旧 G-11 + 题 (4)(5)。

---

## 3. PATCH

### [PATCH] G-02 指标阶乘判别法
- **新触发信号（Sylow 版）：** 若 $n_p>1$ 且 $\lvert G\rvert\nmid n_p!$，则 $G$ 非单。取 $H=N_G(P)$，则 $[G:H]=n_p$，G-02 给出的非平凡正规子群 $K$ 满足 $K\le H\subsetneq G$。等价写法：$G$ 共轭作用于 $\mathrm{Syl}_p(G)$，得 $G\to S_{n_p}$；作用传递 ⇒ 像非平凡 ⇒ 核是真子群；$\lvert G\rvert\nmid n_p!$ ⇒ 核非平凡。适用的阶：$24$（$n_2\in\{1,3\}$）、$36$（$n_3\in\{1,4\}$）、$48$（$n_2\in\{1,3\}$）。
- **易漏细节：** 证"非单"要同时验证核**非平凡**（来自 $\lvert G\rvert\nmid n!$）和核是**真子群**（来自 $K\le H\neq G$，即 $n_p>1$）。$n_p=1$ 的分支要另外说明 $P$ 是真的非平凡正规子群，这需要 $\lvert G\rvert$ 不是 $p$ 的方幂；若是 $p$ 的方幂，改用 G-16。
- **更锐利反例：** 条件 $\lvert G\rvert\nmid n_p!$ 不能删 → $A_5$：$n_5=6$，$60\mid720$，而 $A_5$ 是单群。
- **来源：** 题 (6)。

### [PATCH] G-03 特征子群传递正规性
- **新增特征子群来源：** 正规 Hall 子群（满足 $\gcd(\lvert N\rvert,[G:N])=1$ 的正规子群）是特征子群（G-20 推论 2）；更一般地，"$G$ 中唯一的某阶子群"是特征子群。
- **新触发场景：** $P\in\mathrm{Syl}_p(M)$、$P\trianglelefteq M$、$M\trianglelefteq G$ ⇒ $P\trianglelefteq G$。取 $M=N_G(P)$ 就是题 7（见 G-22）。G-17 推论中把 $N$ 的奇阶正规子群逐层提升到 $G$，走的也是这条链。
- **来源：** 题 (7)(8)。

### [PATCH] G-08 内直积识别与子群乘积算阶公式
- **补充结论：** 内直积 $G=H\times K$ ⇒ $G/H\cong K$，$G/K\cong H$（投影 $hk\mapsto k$ 的核为 $H$）。其实只需一侧正规：若 $H\trianglelefteq G$、$K\le G$、$HK=G$、$H\cap K=\{e\}$，则 $K\to G/H,\ k\mapsto kH$ 是同构（单射来自 $H\cap K=\{e\}$，满射来自 $G=KH$）。
- **新触发信号：** 交换群中验证内直积，只需检查"交平凡 + 乘积为全群"，正规性自动成立。例：$\mathbb R^*=\mathbb R^+\times\{\pm1\}$，同构为 $x\mapsto(\lvert x\rvert,\operatorname{sgn}x)$。
- **易错反例：**
  - ① 反向不成立：$H\trianglelefteq G$ 且 $G/H\cong K\le G$，推不出 $G\cong H\times K$。例：$S_3/A_3\cong\mathbb Z_2$，但 $S_3\not\cong\mathbb Z_3\times\mathbb Z_2$；$\mathbb Z_4/\langle2\rangle\cong\langle2\rangle$，但 $\mathbb Z_4\not\cong\mathbb Z_2\times\mathbb Z_2$。
  - ② 同构的正规子群，商未必同构：在 $\mathbb Z_2\times\mathbb Z_4$ 中 $\langle(1,0)\rangle\cong\langle(0,2)\rangle\cong\mathbb Z_2$，但两个商分别 $\cong\mathbb Z_4$ 与 $\mathbb Z_2\times\mathbb Z_2$。
- **来源：** 题 (10)(c)、(14)。

### [PATCH] G-14 有限 $p$-群正规化子严格扩张
- **更短锚点（免归纳，不用 G-15）：** 由 G-18 取法 3，$[N_G(H):H]\equiv[G:H]\equiv0\pmod p$（$H\subsetneq G$ ⇒ $[G:H]$ 是 $p$ 的正幂）。又 $[N_G(H):H]\ge1$，所以它 $\ge p$，即 $H\subsetneq N_G(H)$。同一个同余还给出：有限群中不是 Sylow 子群的 $p$-子群 $H$ 满足 $p\mid[N_G(H):H]$。
- **来源：** 题 (2) 的方法迁移。

### [PATCH] 常驻反例池
- $D_9$（18 阶）：$n_2=9$，说明 $p^2q$ 型必须要求 $q\nmid p^2-1$（G-11）。
- $D_{10}$（20 阶）：$n_2=5$，说明 $p^2q$ 型必须要求 $p\nmid q-1$（G-11）。
- $\mathbb Z_3\times\mathbb Z_3\times\mathbb Z_5$（45 阶）：$p^2q$ 型只能推出交换，推不出循环。
- $A_5$：$n_5=6$ 且 $60\mid6!$，是 G-02 的 Sylow 版失效时的单群。
- $\mathbb Z_2\times\mathbb Z_4$：同构的子群，商不同构（G-08）。
- $\mathbb Z_{15}\rtimes_4\mathbb Z_2\cong\mathbb Z_3\times D_5$（30 阶）：$k^2\equiv1\pmod n$ 有 $\pm1$ 以外的根（G-23）。
- $\bigoplus_{\mathbb N}\mathbb Z_p$：元素全为 $p$ 阶的无限群（G-19）。
- 既有条目追加用途：
  - $A_4$：没有指数 2 子群（G-17）；$n_3=4=p^2$ 支（G-11）；取 $N=V_4$、$P=\langle(12)(34)\rangle$ 时 Frattini 失效（G-21）。
  - $S_3$：$\langle(12)\rangle$ 不正规，导致 G-20、G-21 失效。
  - $D_4$：$\langle s\rangle$ 不是 Sylow 子群，自正规化不成立（G-22）。

---

## 4. SKIP

- (4)：已由 G-11（升级版）阶型 1 覆盖，作为实例写进触发信号。
- (10)(a)(b)：定义直接验证（交换坐标 / 重组坐标）；删任何条件都配不出有信息量的反例，无独立价值。
- (13)：$\varphi\times\psi$ 的定义验证，无独立价值。
- (14)：已由 G-08 覆盖，触发信号并入 G-08 补丁。
- (15)：$a+bi\mapsto(a,b)$ 的定义验证，无独立价值。

---

## 附录：15 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw06-stepwise.md`，其中引用的基础事实见 `foundations.md`。

**(1)** 设 $\lvert G\rvert=2n$，$n$ 奇。由 Cauchy 定理，存在 $b\in G$，$\operatorname{ord}(b)=2$。令 $\lambda:G\to\operatorname{Sym}(G)\cong S_{2n}$，$\lambda_g(x)=gx$，这是单同态。$\lambda_b$ 没有不动点（$bx=x\Rightarrow b=e$），且 $\lambda_b^2=\mathrm{id}$，所以 $\lambda_b$ 是 $n$ 个不相交对换之积，$\mathrm{sgn}(\lambda_b)=(-1)^n=-1$。于是 $\varphi=\mathrm{sgn}\circ\lambda:G\to\{\pm1\}$ 是满同态，$N=\ker\varphi\trianglelefteq G$。由第一同构定理 $G/N\cong\{\pm1\}$，故 $[G:N]=2$。∎（G-17）

**(2)** 设 $G$ 为有限 $p$-群，$\mathcal S$ 为 $G$ 的全体非正规子群。若 $H\in\mathcal S$，则 $gHg^{-1}$ 也不正规：若 $gHg^{-1}$ 正规，则 $H=g^{-1}(gHg^{-1})g=gHg^{-1}$ 也正规。所以 $G$ 通过共轭作用于 $\mathcal S$。$H$ 的轨道长为 $[G:N_G(H)]$，它整除 $\lvert G\rvert$，是 $p$ 的方幂；又 $H$ 不正规 ⇒ $N_G(H)\neq G$ ⇒ 轨道长 $\ge p$，因而被 $p$ 整除。$\mathcal S$ 是这些轨道的不交并，故 $p\mid\lvert\mathcal S\rvert$。∎（G-18）

**(3)** ⇒：若 $\lvert G\rvert=p^n$，由 Lagrange，任意 $x$ 的阶整除 $p^n$，是 $p$ 的方幂。⇐：设每个元素的阶都是 $p$ 的方幂。若有素数 $q\neq p$ 整除 $\lvert G\rvert$，由 Cauchy 存在 $q$ 阶元，矛盾。故 $\lvert G\rvert$ 的素因子只有 $p$；又 $\lvert G\rvert>1$，得 $\lvert G\rvert=p^n$，$n\ge1$。∎（G-19）

**(4)** $85=5\cdot17$。$n_{17}\mid5$ 且 $n_{17}\equiv1\pmod{17}$ ⇒ $n_{17}=1$。$n_5\mid17$ 且 $n_5\equiv1\pmod5$，而 $17\equiv2\pmod5$ ⇒ $n_5=1$。所以 Sylow 5-子群 $P\cong\mathbb Z_5$ 与 Sylow 17-子群 $Q\cong\mathbb Z_{17}$ 都正规，$P\cap Q=\{e\}$（阶互素），$\lvert PQ\rvert=85$。故 $G=P\times Q\cong\mathbb Z_5\times\mathbb Z_{17}\cong\mathbb Z_{85}$（$\gcd(5,17)=1$）。∎（G-11、G-08、G-10）

**(5)** $175=5^2\cdot7$。$n_7\mid25$ 且 $n_7\equiv1\pmod7$：候选 $1,5,25$ 中 $5\equiv5$、$25\equiv4\pmod7$，故 $n_7=1$。$n_5\mid7$ 且 $n_5\equiv1\pmod5$：$7\equiv2\pmod5$，故 $n_5=1$。Sylow 5-子群 $P$（25 阶）与 Sylow 7-子群 $Q$（7 阶）都正规，$P\cap Q=\{e\}$，$\lvert PQ\rvert=175$，所以 $G\cong P\times Q$。$\lvert P\rvert=5^2$ ⇒ $P$ 交换（G-04 特例），$Q$ 循环，故 $G$ 交换。∎（G-11）

**(6)** $24=2^3\cdot3$，$n_2\mid3$ 且 $n_2$ 为奇数，故 $n_2\in\{1,3\}$。若 $n_2=1$，Sylow 2-子群（8 阶）就是真的非平凡正规子群。若 $n_2=3$，取 $P\in\mathrm{Syl}_2(G)$，$H=N_G(P)$，则 $[G:H]=n_2=3$。$G$ 左乘作用于 $G/H$，得同态 $\rho:G\to S_3$，其核 $K=\bigcap_g gHg^{-1}\le H\subsetneq G$；又 $\lvert G/K\rvert$ 整除 $\lvert S_3\rvert=6<24$，故 $K\neq\{e\}$。于是 $K$ 是真的非平凡正规子群。两种情形下 $G$ 都不是单群。∎（G-02 补丁）

**(7)** 记 $M=N_G(P)\trianglelefteq G$。任取 $g\in G$：$gPg^{-1}\le gMg^{-1}=M$，且 $\lvert gPg^{-1}\rvert=\lvert P\rvert$。$P$ 是 $G$ 的 Sylow 子群，自然也是 $M$ 的 Sylow 子群，所以 $gPg^{-1}$ 与 $P$ 都是 $M$ 的 Sylow $p$-子群。由 Sylow 第二定理，它们在 $M$ 中共轭；而 $P\trianglelefteq M$，$P$ 在 $M$ 中的共轭只有它自己，故 $gPg^{-1}=P$。由 $g$ 的任意性，$P\trianglelefteq G$。∎（G-22）

**(8)** 记 $\lvert G\rvert=p^am$，$p\nmid m$。

(a) $\lvert G\rvert=\lvert N\rvert[G:N]$ 且 $p\nmid[G:N]$，所以 $p^a\mid\lvert N\rvert$；又 $\lvert N\rvert\mid\lvert G\rvert$，故 $\lvert N\rvert$ 的 $p$-部分恰为 $p^a$。所以 $N$ 的 Sylow $p$-子群阶为 $p^a$，它是 $G$ 的 $p^a$ 阶子群，即 $G$ 的 Sylow $p$-子群。

(b) 设 $P\in\mathrm{Syl}_p(G)$，$x\in P$。在 $G/N$ 中 $(xN)^{\operatorname{ord}x}=N$，所以 $\operatorname{ord}(xN)\mid\operatorname{ord}(x)$，是 $p$ 的方幂；又 $\operatorname{ord}(xN)\mid\lvert G/N\rvert=[G:N]$，与 $p$ 互素。故 $xN=N$，即 $x\in N$。从而 $P\le N$；$\lvert P\rvert=p^a$ 恰为 $\lvert N\rvert$ 的 $p$-部分，所以 $P\in\mathrm{Syl}_p(N)$。

(c) 由 (b)，$P\in\mathrm{Syl}_p(N)$。任取 $g\in G$：$gPg^{-1}\le gNg^{-1}=N$ 且与 $P$ 同阶，所以 $gPg^{-1}\in\mathrm{Syl}_p(N)$。由 $N$ 中的 Sylow 第二定理，存在 $n\in N$ 使 $gPg^{-1}=nPn^{-1}$，即 $(n^{-1}g)P(n^{-1}g)^{-1}=P$，$n^{-1}g\in N_G(P)$。于是 $g=n(n^{-1}g)\in N\,N_G(P)$。故 $G=N\,N_G(P)$（$N$ 正规保证右边是子群，反向包含显然）。∎（G-20、G-21）

**(9)** 设 $\lvert G\rvert=6$。由 Cauchy，存在 $a,b$ 使 $\operatorname{ord}a=3$，$\operatorname{ord}b=2$。$A=\langle a\rangle$ 指数为 2，故 $A\trianglelefteq G$（左、右陪集都是 $A$ 与 $G\setminus A$）。$b\notin A$（$A$ 中没有 2 阶元），故 $G=A\cup Ab=\{e,a,a^2,b,ab,a^2b\}$。$bab^{-1}\in A$ 且阶为 3，故 $bab^{-1}\in\{a,a^2\}$。

- 情形 1：$bab^{-1}=a$。则 $ab=ba$，$G=\langle a,b\rangle$ 交换。$\gcd(2,3)=1$，由 G-09，$\operatorname{ord}(ab)=6$，所以 $G=\langle ab\rangle\cong\mathbb Z_6$。
- 情形 2：$bab^{-1}=a^2=a^{-1}$，即 $ba=a^{-1}b$。由此 $ba^k=a^{-k}b$，乘法规则 $a^ib^j\cdot a^kb^l=a^{i+(-1)^jk}b^{j+l}$ 被完全确定。在 $S_3$ 中取 $r=(123)$、$s=(12)$，有 $r^3=s^2=e$，$srs^{-1}=r^{-1}$，$S_3=\{r^is^j\}$ 且满足同一乘法规则。所以 $a^ib^j\mapsto r^is^j$ 是保持乘法的双射，$G\cong S_3$。∎（G-23）

**(10)** (a) 令 $\tau(g_1,g_2)=(g_2,g_1)$。$\tau((g_1,g_2)(h_1,h_2))=(g_2h_2,g_1h_1)=\tau(g_1,g_2)\tau(h_1,h_2)$，且 $\tau$ 有逆映射 $(g_2,g_1)\mapsto(g_1,g_2)$，故为同构。

(b) 令 $\sigma((g_1,g_2),g_3)=(g_1,(g_2,g_3))$。两边的乘法都是逐坐标进行，所以 $\sigma$ 保持乘法；它显然是双射。

(c) 内直积 $G=G_1\times G_2$ 意味着 $G_1,G_2\trianglelefteq G$，$G_1\cap G_2=\{e\}$，$G=G_1G_2$。于是每个 $g$ 唯一地写成 $g=g_1g_2$，且 $G_1$ 与 $G_2$ 的元素彼此交换（G-06）。定义 $\pi_2(g_1g_2)=g_2$：由唯一性良定；由 $g_1g_2h_1h_2=(g_1h_1)(g_2h_2)$ 知是同态；满射；$\ker\pi_2=G_1$。由第一同构定理 $G/G_1\cong G_2$；对称地 $G/G_2\cong G_1$。∎（G-08 补丁）

**(11)** 由 G-10，$\operatorname{ord}(a,b)=\operatorname{lcm}(\operatorname{ord}a,\operatorname{ord}b)$，其中 $\operatorname{ord}a\mid6$，$\operatorname{ord}b\mid9$。$\operatorname{lcm}=9$ ⟺ $9\mid\operatorname{lcm}$ 且 $\operatorname{lcm}\mid9$ ⟺ $\operatorname{ord}b=9$ 且 $\operatorname{ord}a\in\{1,3\}$（$\operatorname{ord}a$ 提供不了因子 9，又必须整除 9）。$\mathbb Z_6$ 中阶整除 3 的元素是 $0,2,4$；$\mathbb Z_9$ 中 9 阶元是满足 $\gcd(b,9)=1$ 的 $b$，即 $1,2,4,5,7,8$。所以 9 阶元恰为

$$\{(a,b):a\in\{0,2,4\},\ b\in\{1,2,4,5,7,8\}\},$$

共 18 个。校验：G-24 给出 $\gcd(9,6)\gcd(9,9)-\gcd(3,6)\gcd(3,9)=27-9=18$。∎

**(12)** 反设 $\mathbb Z\oplus\mathbb Z=\langle(a,b)\rangle$。则存在整数 $m,n$ 使 $(1,0)=m(a,b)$，$(0,1)=n(a,b)$。由 $ma=1$ 得 $m\neq0$，再由 $mb=0$ 得 $b=0$；但 $nb=1$，矛盾。另法：$\mathbb Z\oplus\mathbb Z\to\mathbb Z_2\oplus\mathbb Z_2$ 是满射，循环群的同态像仍循环，而 $\mathbb Z_2\oplus\mathbb Z_2$ 不循环。∎（G-10）

**(13)** 设 $\varphi:G_1\to G_1'$、$\psi:G_2\to G_2'$ 为同构，令 $\Phi(g_1,g_2)=(\varphi(g_1),\psi(g_2))$。逐分量验证：$\Phi((g_1,g_2)(h_1,h_2))=(\varphi(g_1h_1),\psi(g_2h_2))=\Phi(g_1,g_2)\Phi(h_1,h_2)$；且 $\Phi^{-1}=\varphi^{-1}\times\psi^{-1}$。故 $\Phi$ 是同构。∎

**(14)** $\mathbb R^*$ 交换，所以 $\mathbb R^+$ 与 $U_2$ 都是它的正规子群。$\mathbb R^+\cap U_2=\{1\}$（因为 $-1<0$）。任意 $x\in\mathbb R^*$ 可写成 $x=\lvert x\rvert\cdot\operatorname{sgn}(x)$，其中 $\lvert x\rvert\in\mathbb R^+$，$\operatorname{sgn}(x)\in U_2$，所以 $\mathbb R^*=\mathbb R^+U_2$。由 G-08，$\mathbb R^*=\mathbb R^+\times U_2$（内直积），同构由 $x\mapsto(\lvert x\rvert,\operatorname{sgn}x)$ 给出。∎

**(15)** 令 $f(a+bi)=(a,b)$。$f((a+bi)+(c+di))=f((a+c)+(b+d)i)=(a+c,b+d)=f(a+bi)+f(c+di)$；复数的实部与虚部唯一，所以 $f$ 单射；任意 $(a,b)$ 有原像 $a+bi$，所以 $f$ 满射。故 $\mathbb C\cong\mathbb R\oplus\mathbb R$。∎
