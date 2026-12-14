# 第一次作业 · 中层引理 Diff（对 v0.8.1：G-01~G-58）

> 输入：《抽象代数第一次作业》(2026-09-17)，原题 10 道；另补经典题 7 道（S1~S7，题面见下，按专题分组）。本批输入带有详细解答（《抽象代数第一次作业_详细解答》）：原题的证明以所给解答为底稿，改写成逐步有据的格式并逐题核对（未发现数学错误），再从中提取引理。解答只转述了题面，题面据解答还原；第 (4)、(8) 题的小问改用字母 (a)(b)… 编号。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×6（G-59~G-64，新开【映射 / 单满射 / 单位群】【中心 / 矩阵群】两节）｜PATCH ×4（G-38、G-50、G-57、常驻反例池）｜SKIP 3 项（(8)(a)、(8)(b)、(9)）｜专题 6 个（T~Y，见 §4）。
> 每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。本批不新增 F-xx；`foundations.md` §0 新增"集合、映射与幺半群"一项，并在初等数论、线性代数、数系中补充可直接引用的事实（剩余类、秩–零度定理、$GL_n$ 与 $SL_n$、$\exp$ 与 $\ln$、$\sqrt2\notin\mathbb Q$ 等）。其余 G-xx 的证明见各卡片所在的批次。
> 编号说明：第一次作业在第八次、第七次作业之后并入引理库，所以本批记为 v0.9，卡片为 G-59~G-64，专题为 T~Y。
> 幺半群约定（`conventions.md` C.12，本批新增）：$(\mathbb Z_n,\cdot)$ 作为幺半群时，可逆元群对一切 $n\ge1$ 都有定义，$U(\mathbb Z_1)=\{[0]\}$ 是平凡群；按环论谈"单位"时仍遵守 C.11（要求 $1\neq0$，$\mathbb Z_1$ 是零环，不谈单位）。

## <a id="supplement"></a>补充题（经典题，非作业原题）

按专题分组：每组先列出属于该专题的原题，再写出补充题的完整题面。本批专题为 T~Y，接第七次作业的 N~S。

- **专题 T　映射的单射、满射与逆映射**（原题：[题 (1)](hw01-stepwise.md#p-1)）
  - **(S1)** 设 $f:A\to B$ 是映射，$A\neq\varnothing$。证明：(a) $f$ 是单射当且仅当 $f$ 有左逆（存在 $g:B\to A$ 使 $g\circ f=\mathrm{id}_A$）；(b) $f$ 是满射当且仅当 $f$ 有右逆（存在 $h:B\to A$ 使 $f\circ h=\mathrm{id}_B$）；(c) $f$ 是双射当且仅当 $f$ 既有左逆又有右逆，此时任一左逆与任一右逆相等，都等于 $f^{-1}$；(d) 在 $\mathbb N=\{0,1,2,\dots\}$ 上举出映射 $s,p$，使 $p\circ s=\mathrm{id}_\mathbb N$ 而 $s\circ p\neq\mathrm{id}_\mathbb N$。
- **专题 U　有限性下的"单 ⇔ 满"**（原题：[题 (2)](hw01-stepwise.md#p-2)、[题 (3)](hw01-stepwise.md#p-3)）
  - **(S2)** 设 $k$ 是数域，$n\ge1$，$A,B\in M_n(k)$，$AB=I_n$。证明 $BA=I_n$。并举例说明：在无限维空间 $k[x]$ 上，存在线性变换 $\mathcal D,\mathcal J$ 使 $\mathcal D\mathcal J=\mathrm{id}$，而 $\mathcal J\mathcal D\neq\mathrm{id}$。
  - **(S3)** 设 $S$ 是有限非空集，带有一个满足结合律的二元运算，并且满足左、右消去律（$ax=ay\Rightarrow x=y$，$xa=ya\Rightarrow x=y$）。证明 $S$ 是群；并举例说明"有限"不能删去。
- **专题 V　剩余类的运算与单位群**（原题：[题 (4)](hw01-stepwise.md#p-4)）
  - **(S4)** 设 $n\ge2$，$a,b\in\mathbb Z$，$d=\gcd(a,n)$。证明：方程 $[a]x=[b]$ 在 $\mathbb Z_n$ 中有解当且仅当 $d\mid b$；有解时恰有 $d$ 个解。并求：$\mathbb Z_{26}$ 中的 $[11]^{-1}$；$\mathbb Z_{10}$ 中 $[6]x=[4]$ 的全部解。
- **专题 W　证同构与证不同构；求自同构群**（原题：[题 (5)](hw01-stepwise.md#p-5)、[题 (7)](hw01-stepwise.md#p-7)）
  - **(S5)** 证明：(a) $(\mathbb Q,+)\not\cong(\mathbb Q_{>0},\cdot)$；(b) $(\mathbb R,+)\not\cong(\mathbb R^*,\cdot)$；(c) 从 $(\mathbb Q,+)$ 到 $(\mathbb Z,+)$ 的群同态只有零同态，从而 $(\mathbb Q,+)\not\cong(\mathbb Z,+)$。
- **专题 X　交换性的刻画**（原题：[题 (6)](hw01-stepwise.md#p-6)）
  - **(S6)** 设 $G$ 是群。(a) 证明以下条件等价：(i) $G$ 是交换群；(ii) $x\mapsto x^2$ 是 $G$ 到自身的同态；(iii) 对一切 $a,b\in G$ 有 $(ab)^2=a^2b^2$。(b) 若存在整数 $i$，使 $(ab)^k=a^kb^k$ 对 $k=i,i+1,i+2$ 及一切 $a,b\in G$ 都成立，证明 $G$ 是交换群。
- **专题 Y　子群的运算、中心化子与中心**（原题：[题 (8)](hw01-stepwise.md#p-8)、[题 (9)](hw01-stepwise.md#p-9)、[题 (10)](hw01-stepwise.md#p-10)）
  - **(S7)** 求特殊线性群 $SL_n(\mathbb R)=\{A\in GL_n(\mathbb R):\det A=1\}$ 的中心（$n\ge1$）。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | 单射从"两个像相等"出发，满射从"任取目标中的元素"出发，逐条用定义 | 方向：$g\circ f$ 单 ⇒ 先作用的 $f$ 单；$g\circ f$ 满 ⇒ 后作用的 $g$ 满 | ADD [G-59](#g-59) |
| <a id="tbl-2"></a>(2) | 单 ⇔ 核为零 ⇔ $\dim\operatorname{Im}=\dim V$ ⇔ 满 | 秩–零度；维数相等的子空间等于全空间；$d=0$ 也成立 | ADD [G-60](#g-60) |
| <a id="tbl-3"></a>(3) | 单 ⇒ $\lvert f(A)\rvert=\lvert A\rvert$ ⇒ 满；满而不单 ⇒ $\lvert f(A)\rvert\le\lvert A\rvert-1$ | 有限集的真子集严格更小；$A=\varnothing$ 单列 | 并入 [G-60](#g-60) |
| <a id="tbl-4"></a>(4) | 良定：$ab-a'b'=(a-a')b+a'(b-b')$；可逆 ⇔ Bézout；$U$ 成群 | 先验证良定再谈运算律；$(xy)^{-1}=y^{-1}x^{-1}$；$n=1$ 时代表范围为空 | ADD [G-61](#g-61)；PATCH [G-57](hw07-diff.md#g-57) |
| <a id="tbl-5"></a>(5) | $\exp$：保持运算、严格递增、$\ln$ 给出满射 | 加法单位元 $0$ 对应乘法单位元 $1$ | ADD [G-62](#g-62) |
| <a id="tbl-6"></a>(6) | $(ab)^{-1}=b^{-1}a^{-1}$ 与 $a^{-1}b^{-1}$ 比较，取逆 | 取逆映射在任意群上都是双射（$f\circ f=\mathrm{id}$），交换性只决定同态性 | ADD [G-63](#g-63) |
| <a id="tbl-7"></a>(7) | $f(r)=r\,f(1)$；$\mathbb Q$ 中 $q\,f(p/q)=p\,f(1)$ 再除以 $q$ | $\mathbb Q$ 不循环，要用可除性；群自同构不要求 $f(1)=1$ | PATCH [G-50](hw07-diff.md#g-50) |
| <a id="tbl-8"></a>(8) | (a) 判别法；(b) $a\in A\setminus B$、$b\in B\setminus A$ 看 $ab$；(c) $(AB)^{-1}=BA$；$b_1b_2^{-1}a_2^{-1}\in BA=AB$ | $AB=BA$ 是集合相等，不是逐元交换 | (a)(b) SKIP；(c) PATCH [G-38](hw02-diff.md#g-38) |
| <a id="tbl-9"></a>(9) | $N_G(X)$：$(gh)X(gh)^{-1}=g(hXh^{-1})g^{-1}$；$C_G(X)$：逐元交换；$gAg^{-1}$：判别法 | $X$ 是任意子集即可；$C_G(X)\subseteq N_G(X)$ | SKIP（[F-09](../foundations.md#f-09)、[F-02](../foundations.md#f-02)） |
| <a id="tbl-10"></a>(10) | $M$ 与 $I+E_{ij}$ 交换 ⇒ $ME_{ij}=E_{ij}M$ ⇒ 比较 $(k,l)$ 元 | $E_{ij}$ 不可逆，必须先换成 $I+E_{ij}$ | ADD [G-64](#g-64) |
| <a id="tbl-s1"></a>(S1) | 左逆：把像拉回唯一原像；右逆：从原像集中各取一个；$g=g(fh)=(gf)h=h$ | $A\neq\varnothing$；无限时用选择公理；单侧逆不推出另一侧 | 并入 [G-59](#g-59) |
| <a id="tbl-s2"></a>(S2) | $\mathcal A\mathcal B=\mathrm{id}$ ⇒ $\mathcal B$ 单 ⇒（有限维）双 ⇒ $\mathcal A=\mathcal B^{-1}$ | 无限维反例 $\mathcal D\mathcal J=\mathrm{id}$ | 并入 [G-60](#g-60) |
| <a id="tbl-s3"></a>(S3) | $x\mapsto ax$ 单 ⇒ 满 ⇒ $ae=a$ ⇒ $e$ 是单位元 ⇒ $xy=e$ ⇒ $yx=e$ | 两侧消去都要用；有限性只用于"单 ⇒ 满" | 并入 [G-60](#g-60) |
| <a id="tbl-s4"></a>(S4) | Bézout 给出一个解；解的差满足 $\frac nd\mid x-x_0$ | $\gcd(\frac ad,\frac nd)=1$ | 并入 [G-57](#patch-g-57) 补丁 |
| <a id="tbl-s5"></a>(S5) | 不变量："每个元素能被 2 整除 / 是平方"、2 阶元；$k\mid f(x)$ 对一切 $k$ | 加法记号与乘法记号的对照 | 并入 [G-62](#g-62)、[G-50](#patch-g-50) 补丁 |
| <a id="tbl-s6"></a>(S6) | $abab=aabb$ 消去；连续两个指数 ⇒ $b^k\in Z(G)$ | 连续三个才够：$b=(b^i)^{-1}b^{i+1}$ | 并入 [G-63](#g-63) |
| <a id="tbl-s7"></a>(S7) | $I+E_{ij}\in SL_n$；$M=\lambda I$，$\lambda^n=1$ | 实数 $\lambda^n=1$ 按 $n$ 的奇偶分 | 并入 [G-64](#g-64) |

---

## 1. ADD

### <a id="g-59"></a>[ADD] G-59 [映射] 复合映射的单满射与左、右逆
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-59)

<details><summary>被引用于 17 处</summary>

**索引**：[G-62 条目](../lemma-library.md#g-62) · [反例池](../lemma-library.md#pool)

**hw01 Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (S1)](#tbl-s1) · [G-60 卡 第 5 步](#g-60-5) · [G-61 卡 第 6 步](#g-61-6) · [G-61 卡 第 7 步](#g-61-7) · [G-62 卡](#g-62) · [G-62 卡 第 2 步](#g-62-2) · [G-63 卡 第 2 步](#g-63-2) · [反例池补丁](#patch-pool) · [专题 T](#topic-t) · [专题 U](#topic-u) · [附录 (1)](#app-1) · [附录 (S1)](#app-s1)

**hw01 逐步**：[(1)](hw01-stepwise.md#p-1) · [(S1)](hw01-stepwise.md#p-s1)

</details>
<!-- gen:end -->


- **精确命题：** 设 $f:A\to B$，$g:B\to C$ 是映射。
  - (i)（复合）$f,g$ 都单 ⇒ $g\circ f$ 单；$f,g$ 都满 ⇒ $g\circ f$ 满；$g\circ f$ 单 ⇒ $f$ 单；$g\circ f$ 满 ⇒ $g$ 满。推论：$g\circ f$ 是双射 ⇒ $f$ 单且 $g$ 满（推不出 $f$ 满或 $g$ 单）。
  - (ii)（单侧逆）设 $A\neq\varnothing$。$f$ 单 $\iff$ $f$ 有左逆（$g\circ f=\mathrm{id}_A$）；$f$ 满 $\iff$ $f$ 有右逆（$f\circ h=\mathrm{id}_B$；"⇒"用到选择公理，$B$ 有限时不需要）。两个"⇐"不要求 $A\neq\varnothing$。
  - (iii)（双边逆）$f$ 是双射 $\iff$ $f$ 既有左逆又有右逆；此时任一左逆等于任一右逆，都等于 $f^{-1}$。特例：$f:A\to A$ 满足 $f\circ f=\mathrm{id}_A$ ⇒ $f$ 是双射，$f^{-1}=f$。
- **考场触发信号：** "证明复合映射是单（满）射"；"由 $g\circ f$ 单（满）推出 $f$ 单（$g$ 满）"；"证明某映射是双射"——写出它的逆，或证明它是自身的逆；"$g\circ f=\mathrm{id}$ 能否推出 $f\circ g=\mathrm{id}$"。实例：取逆映射 $x\mapsto x^{-1}$ 满足 $f\circ f=\mathrm{id}$（[题 (6)](hw01-stepwise.md#p-6)）；$f_c\circ f_{1/c}=\mathrm{id}$（[题 (7)](hw01-stepwise.md#p-7)）；$\mathcal A\mathcal B=\mathrm{id}$ 推出 $\mathcal B$ 单（[补充题 S2](hw01-stepwise.md#p-s2)）。
- **一句话复现锚点：** 单射从"两个像相等"出发，满射从"任取目标中的元素"出发；复合中"单看先作用的，满看后作用的"。左逆把像拉回唯一原像（像外的点随便送到某个 $a_0$），右逆在每个原像集里挑一个元素；左右逆都有时 $g=g(fh)=(gf)h=h$。
- **详细证明：**

    **(i)**

    1. 设 $f,g$ 都单，$g(f(a_1))=g(f(a_2))$。由 $g$ 单得 $f(a_1)=f(a_2)$，再由 $f$ 单得 $a_1=a_2$。所以 $g\circ f$ 单。
        - 【依据】复合的定义；单射的定义。
    2. 设 $f,g$ 都满，任取 $c\in C$。有 $b$ 使 $g(b)=c$，有 $a$ 使 $f(a)=b$，于是 $(g\circ f)(a)=c$。所以 $g\circ f$ 满。
        - 【依据】满射的定义；复合的定义。
    3. 设 $g\circ f$ 单，$f(a_1)=f(a_2)$。用 $g$ 作用得 $(g\circ f)(a_1)=(g\circ f)(a_2)$，所以 $a_1=a_2$，$f$ 单。
        - 【依据】$g$ 是映射；$g\circ f$ 单。
    4. 设 $g\circ f$ 满，任取 $c\in C$。有 $a$ 使 $g(f(a))=c$，于是 $b=f(a)$ 是 $c$ 在 $g$ 下的原像，$g$ 满。
        - 【依据】$g\circ f$ 满；满射的定义。
    5. $g\circ f$ 是双射时，由第 3、4 步，$f$ 单、$g$ 满。
        - 【依据】第 3、4 步。

    **(ii)**

    6. （⇐）若 $g\circ f=\mathrm{id}_A$，则 $g\circ f$ 单，所以 $f$ 单；若 $f\circ h=\mathrm{id}_B$，则 $f\circ h$ 满，所以 $f$ 满。
        - 【依据】恒等映射是双射；第 3、4 步。
    7. （单 ⇒ 有左逆）取定 $a_0\in A$。令 $g(b)$ 为 $b$ 的唯一原像（$b\in f(A)$），$g(b)=a_0$（$b\notin f(A)$）。则 $g(f(a))=a$，$g\circ f=\mathrm{id}_A$。
        - 【依据】$A\neq\varnothing$；$f$ 单，所以 $f(A)$ 中每个元素恰有一个原像。
    8. （满 ⇒ 有右逆）每个原像集 $\{a:f(a)=b\}$ 非空，从中各取一个元素 $h(b)$，则 $f(h(b))=b$，$f\circ h=\mathrm{id}_B$。
        - 【依据】满射的定义；§0 选择公理（$B$ 有限时不需要）。

    **(iii)**

    9. 若 $g\circ f=\mathrm{id}_A$，$f\circ h=\mathrm{id}_B$，则 $g=g\circ(f\circ h)=(g\circ f)\circ h=h$。
        - 【依据】复合的结合律；恒等映射的性质。
    10. 既有左逆又有右逆时，由第 6 步 $f$ 既单又满；$f$ 是双射时，$f^{-1}$ 既是左逆又是右逆。由第 9 步，任一左逆、任一右逆都等于 $f^{-1}$。$f\circ f=\mathrm{id}_A$ 时 $f$ 自己既是左逆又是右逆，所以 $f$ 是双射，$f^{-1}=f$。
        - 【依据】第 6、9 步；§0（逆映射满足 $f^{-1}\circ f=\mathrm{id}_A$，$f\circ f^{-1}=\mathrm{id}_B$）。

- **隐藏胶水与易错点：**
  - ① 方向不要记反：$g\circ f$ 单 ⇒ 先作用的 $f$ 单；$g\circ f$ 满 ⇒ 后作用的 $g$ 满。
  - ② $A=\varnothing$、$B\neq\varnothing$ 时，空映射 $\varnothing\to B$ 是单射，但不存在映射 $B\to\varnothing$，所以没有左逆："单 ⇒ 有左逆"要求 $A\neq\varnothing$。
  - ③ "满 ⇒ 有右逆"要从每个原像集中各取一个元素，原像集无限多时用到选择公理；有限集或能写出公式时直接构造。
  - ④ 只有单侧逆时不能推出另一侧：$p\circ s=\mathrm{id}_\mathbb N$，但 $s\circ p\neq\mathrm{id}_\mathbb N$（[补充题 S1](hw01-stepwise.md#p-s1)(d)）。证双射要么同时验证两侧，要么分别证单与满；有限集、有限维时只需一侧（[G-60](#g-60)）。
  - ⑤ 证 $f\circ f=\mathrm{id}$ 同时得到"双射"与"$f^{-1}=f$"，这是证对合映射（$x\mapsto x^{-1}$、$x\mapsto-x$）是双射的最快办法。
- **条件边界与典型反例：**
  - $g\circ f$ 是双射而 $f$ 不满、$g$ 不单：$A=C=\{1\}$，$B=\{1,2\}$，$f(1)=1$，$g$ 为常值映射。
  - 单侧逆：$\mathbb N$ 上 $s(n)=n+1$，$p(n)=\max(n-1,0)$：$p\circ s=\mathrm{id}$，$s\circ p\neq\mathrm{id}$；$s$ 单而不满，$p$ 满而不单。
  - 删"$A\neq\varnothing$"：$A=\varnothing$、$B\neq\varnothing$ 时空映射单而没有左逆。
- **来源溯源：** [题 (1)](hw01-stepwise.md#p-1)；[补充题 S1](hw01-stepwise.md#p-s1)。

### <a id="g-60"></a>[ADD] G-60 [映射 / 有限性] 有限性下"单 ⇔ 满 ⇔ 双"：有限集与有限维空间
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-60)

<details><summary>被引用于 26 处</summary>

**索引**：[G-70 条目](../lemma-library.md#g-70) · [反例池](../lemma-library.md#pool)

**hw01 Diff**：[拆解表 (2)](#tbl-2) · [拆解表 (3)](#tbl-3) · [拆解表 (S2)](#tbl-s2) · [拆解表 (S3)](#tbl-s3) · [G-59 卡](#g-59) · [反例池补丁](#patch-pool) · [专题 U](#topic-u) · [专题 Y](#topic-y) · [附录 (2)](#app-2) · [附录 (3)](#app-3) · [附录 (S2)](#app-s2) · [附录 (S3)](#app-s3)

**hw01 逐步**：[(2)](hw01-stepwise.md#p-2) · [(3)](hw01-stepwise.md#p-3) · [(S2)](hw01-stepwise.md#p-s2) · [(S3)](hw01-stepwise.md#p-s3)

**hw07r Diff**：[G-69 卡](hw07r-diff.md#g-69) · [G-70 卡 第 4 步](hw07r-diff.md#g-70-4) · [G-70 卡 第 6 步](hw07r-diff.md#g-70-6) · [G-70 卡](hw07r-diff.md#g-70) · [专题 AB](hw07r-diff.md#topic-ab) · [专题 AC](hw07r-diff.md#topic-ac)

**hw07r 逐步**：[(2) 第 6 步](hw07r-stepwise.md#p-2-6) · [(S6) 第 5 步](hw07r-stepwise.md#p-s6-5)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i)（有限集）$A,B$ 是有限集，$\lvert A\rvert=\lvert B\rvert$，$f:A\to B$ ⇒（$f$ 单 $\iff$ $f$ 满 $\iff$ $f$ 双）。特别地，有限集到自身的映射单 ⇔ 满 ⇔ 双。
  - (ii)（有限维）$V,W$ 是域 $k$ 上的有限维线性空间，$\dim V=\dim W$，$\mathcal A:V\to W$ 是线性映射 ⇒（$\mathcal A$ 单 $\iff$ 满 $\iff$ 双）。特别地，有限维空间上的线性变换单 ⇔ 满 ⇔ 双。
  - (iii)（推论）(a) $k$ 为域，$A,B\in M_n(k)$，$AB=I_n$ ⇒ $BA=I_n$。(b) 有限非空半群若满足左、右消去律，则是群。(c) 有限整环是域（[G-58](hw07-diff.md#g-58) 的另证）。(d) 群 $G$ 的有限非空子集 $H$ 若对乘法封闭，则 $H\le G$。
- **考场触发信号：** "有限集（有限群、有限环）上的映射证双射，只需证单（或满）"；"有限维空间上的线性变换，单 ⇔ 满"；"$AB=I$ 推出 $BA=I$"；"有限消去半群是群""有限整环是域""有限子集对乘法封闭即子群"；"由消去律推出可逆元存在"。
- **一句话复现锚点：** 有限集：单射不丢元素，像和全集一样大，只能是全集；不单就有两个元素撞到一起，像至少少一个。有限维：秩–零度 $\dim\ker+\dim\operatorname{Im}=\dim V$，核为零 ⇔ 像满维。应用模板："消去律 ⇒ $x\mapsto ax$ 单 ⇒（有限）满 ⇒ $ax=b$ 可解"。
- **详细证明：**

    **(i)**

    1. 设 $f$ 单，则 $\lvert f(A)\rvert=\lvert A\rvert=\lvert B\rvert$；$f(A)\subseteq B$，所以 $f(A)=B$，$f$ 满。
        - 【依据】§0 有限集计数（单射保持元素个数；有限集的子集与它等大时二者相等）。
    2. 设 $f$ 满而不单，取 $a\neq b$ 使 $f(a)=f(b)$，则 $\lvert B\rvert=\lvert f(A)\rvert=\lvert f(A\setminus\{b\})\rvert\le\lvert A\rvert-1<\lvert B\rvert$，矛盾。所以满 ⇒ 单。
        - 【依据】§0 有限集计数（$\lvert f(S)\rvert\le\lvert S\rvert$）；$f(b)=f(a)$ 且 $a\in A\setminus\{b\}$。
    3. 双射即既单又满，三者等价。
        - 【依据】第 1、2 步；双射的定义。

    **(ii)**

    4. $\mathcal A$ 单 $\iff\ker\mathcal A=\{0\}\iff\dim\operatorname{Im}\mathcal A=\dim V=\dim W\iff\operatorname{Im}\mathcal A=W\iff\mathcal A$ 满。
        - 【依据】§0 线性代数（单 $\iff$ 核为零；秩–零度定理；有限维空间中维数相等的子空间等于全空间）。

    **(iii)**

    5. <a id="g-60-5"></a>(a) 记 $\mathcal A,\mathcal B$ 为 $A,B$ 给出的 $k^n$ 上的线性变换，$\mathcal A\circ\mathcal B=\mathrm{id}$。由 [G-59(i)](#g-59)，$\mathcal B$ 单；由 (ii)，$\mathcal B$ 是双射；于是 $\mathcal A=\mathcal A\circ\mathcal B\circ\mathcal B^{-1}=\mathcal B^{-1}$，$\mathcal B\circ\mathcal A=\mathrm{id}$，即 $BA=I_n$。
        - 【依据】§0 线性代数（矩阵与线性变换一一对应，乘积对应复合）；[G-59(i)](#g-59)（$g\circ f$ 单 ⇒ $f$ 单）；第 4 步；复合的结合律。
    6. (b) 取 $a\in S$。$x\mapsto ax$ 单（左消去），由 (i) 是满射，有 $e$ 使 $ae=a$。由 $a(ex)=(ae)x=ax$ 得 $ex=x$；由 $(xe)x=x(ex)=xx$ 得 $xe=x$，所以 $e$ 是单位元。对任意 $x$，$y\mapsto xy$ 满，有 $y$ 使 $xy=e$；由 $(yx)y=y(xy)=y=ey$ 得 $yx=e$。所以 $S$ 是群。
        - 【依据】左、右消去律；结合律；第 1 步。
    7. <a id="g-60-7"></a>(c) 有限整环 $R$ 中，$R\setminus\{0\}$ 非空（$1\neq0$）、对乘法封闭（无零因子）、满足消去律，由 (b) 是群，所以每个非零元可逆，$R$ 是域。
        - 【依据】§0 环论（整环的定义）；[F-38(v)](../foundations.md#f-38)（整环中的消去律）；第 6 步。
    8. (d) 取 $h\in H$。$\lambda_h:H\to H$，$x\mapsto hx$ 是单射（消去律），由 (i) 是满射：有 $x\in H$ 使 $hx=h$，所以 $e=x\in H$；有 $y\in H$ 使 $hy=e$，所以 $h^{-1}=y\in H$。于是 $H$ 含 $e$、对乘法与逆封闭，$H\le G$。
        - 【依据】$H$ 对乘法封闭（$\lambda_h$ 取值于 $H$）；消去律；第 1 步；子群的定义。

- **隐藏胶水与易错点：**
  - ① 有限性（有限维）只用在"单 ⇒ 满"或"满 ⇒ 单"这一步，证明时要指出用在哪里。
  - ② (i) 要求 $\lvert A\rvert=\lvert B\rvert$，(ii) 要求 $\dim V=\dim W$；不相等时至多一个方向可能成立（例如 $\lvert A\rvert<\lvert B\rvert$ 时不可能满）。
  - ③ 线性情形用秩–零度，不用有限集计数（$\mathbb R^n$ 是无限集）。
  - ④ $AB=I_n\Rightarrow BA=I_n$ 是有限维现象；也可以用 $\det A\det B=1$ 证 $B$ 可逆（[补充题 S2](hw01-stepwise.md#p-s2) 另证）。
  - ⑤ (b) 必须两侧消去：右零半群（$xy=y$，$\lvert S\rvert\ge2$）有限、满足结合律与左消去律，但不是群。
  - ⑥ (d) 要求 $H$ 有限：$\mathbb Z_{>0}$ 是 $(\mathbb Z,+)$ 中对加法封闭的子集，但不是子群。
- **条件边界与典型反例：**
  - (i) 删"有限"：$\mathbb N$ 上 $n\mapsto n+1$ 单而不满，$n\mapsto\max(n-1,0)$ 满而不单；$\mathbb Z$ 上 $x\mapsto2x$ 单而不满。
  - (ii) 删"有限维"：$k[x]$（$k$ 为数域）上乘以 $x$ 单而不满，求导 $\mathcal D$ 满而不单；积分 $\mathcal J$ 满足 $\mathcal D\mathcal J=\mathrm{id}$，$\mathcal J\mathcal D\neq\mathrm{id}$。
  - (iii)(b) 删"有限"：$(\mathbb Z_{>0},+)$（没有单位元）、$(\mathbb Z_{>0},\cdot)$（$2$ 不可逆）；删"右消去"：右零半群。(c) 删"有限"：$\mathbb Z$ 是整环而不是域。(d) 删"有限"：$\mathbb Z_{>0}\subseteq(\mathbb Z,+)$。
- **来源溯源：** [题 (2)](hw01-stepwise.md#p-2)、[题 (3)](hw01-stepwise.md#p-3)；[补充题 S2](hw01-stepwise.md#p-s2)、[S3](hw01-stepwise.md#p-s3)。

### <a id="g-61"></a>[ADD] G-61 [单位群] 幺半群的可逆元群：$U(\mathbb Z_n)$、$\operatorname{Sym}(X)$、$GL_n$、$\operatorname{Aut}$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-61)

<details><summary>被引用于 21 处</summary>

**索引**：[G-57 条目](../lemma-library.md#g-57) · [反例池](../lemma-library.md#pool)

**hw01 Diff**：[拆解表 (4)](#tbl-4) · [G-63 卡 第 1 步](#g-63-1) · [G-57 补丁](#patch-g-57) · [反例池补丁](#patch-pool) · [专题 T](#topic-t) · [专题 V](#topic-v) · [附录 (4)](#app-4) · [附录 (S1)](#app-s1) · [附录 (S4)](#app-s4)

**hw01 逐步**：[(4)](hw01-stepwise.md#p-4) · [(S1)](hw01-stepwise.md#p-s1) · [(S4)](hw01-stepwise.md#p-s4)

**hw06r Diff**：[拆解表 (S6)](hw06r-diff.md#tbl-s6) · [G-61 补丁 第 1 步](hw06r-diff.md#patch-g-61-1) · [反例池补丁](hw06r-diff.md#patch-pool) · [专题 Z](hw06r-diff.md#topic-z) · [附录 (S6)](hw06r-diff.md#app-s6)

**hw06r 逐步**：[(S6) 第 1 步](hw06r-stepwise.md#p-s6-1) · [(S6)](hw06r-stepwise.md#p-s6)

</details>
<!-- gen:end -->


- **精确命题：** 设 $M$ 是幺半群，单位元为 $e$。
  - (i) 若 $x$ 既有左逆 $y$（$yx=e$）又有右逆 $z$（$xz=e$），则 $y=z$。所以可逆元的逆唯一，记作 $x^{-1}$。
  - (ii) 全体可逆元 $U(M)$ 在 $M$ 的运算下是群：$e\in U(M)$；$x,y\in U(M)$ ⇒ $xy\in U(M)$，$(xy)^{-1}=y^{-1}x^{-1}$；$x\in U(M)$ ⇒ $x^{-1}\in U(M)$，$(x^{-1})^{-1}=x$。$M$ 交换 ⇒ $U(M)$ 是交换群。
  - (iii)（实例）$U(\operatorname{Map}(X,X),\circ)=\operatorname{Sym}(X)$；$U(M_n(k),\cdot)=GL_n(k)$（$k$ 为域）；$U(\operatorname{End}(A),\circ)=\operatorname{Aut}(A)$（$A$ 为交换群）；$(\mathbb Z_n,\cdot)$（$n\ge1$）是交换幺半群，$[a]$ 可逆 $\iff\gcd(a,n)=1$，$U(\mathbb Z_n)=\{[a]:1\le a\le n,\ \gcd(a,n)=1\}$，$\lvert U(\mathbb Z_n)\rvert=\varphi(n)$；$n\ge2$ 时代表可取 $1\le a<n$，$n=1$ 时 $U(\mathbb Z_1)=\{[0]\}$ 是平凡群（C.12）。
- **考场触发信号：** "证明全体可逆元（可逆矩阵、双射、自同构、与 $n$ 互素的剩余类）构成群"；"$(xy)^{-1}=y^{-1}x^{-1}$"；"含幺半群中左逆等于右逆"；"求 $U(\mathbb Z_n)$ 及其阶"。
- **一句话复现锚点：** $y=y(xz)=(yx)z=z$；$(xy)(y^{-1}x^{-1})=x(yy^{-1})x^{-1}=e$（先穿的后脱）；结合律从 $M$ 继承，单位元、乘法封闭、逆封闭逐条验证。
- **详细证明：**

    **(i)**

    1. $y=ye=y(xz)=(yx)z=ez=z$。
        - 【依据】§0 幺半群（结合律与单位元）。

    **(ii)**

    2. $ee=e$，所以 $e\in U(M)$，$e^{-1}=e$。
        - 【依据】单位元的定义。
    3. 若 $x,y\in U(M)$，则 $(xy)(y^{-1}x^{-1})=x(yy^{-1})x^{-1}=xx^{-1}=e$，同理 $(y^{-1}x^{-1})(xy)=e$。所以 $xy\in U(M)$，由第 1 步 $(xy)^{-1}=y^{-1}x^{-1}$。
        - 【依据】结合律；可逆元的定义；第 1 步。
    4. $xx^{-1}=x^{-1}x=e$ 说明 $x^{-1}$ 可逆，逆为 $x$。
        - 【依据】可逆元的定义（关于 $x$ 与 $x^{-1}$ 对称）。
    5. 结合律从 $M$ 继承，所以 $U(M)$ 是群；$M$ 交换时 $U(M)$ 交换。
        - 【依据】第 2~4 步；群的定义。

    **(iii)**

    6. <a id="g-61-6"></a>在 $\operatorname{Map}(X,X)$ 中，$f$ 可逆 $\iff$ $f$ 有双边逆 $\iff$ $f$ 是双射，所以 $U=\operatorname{Sym}(X)$。
        - 【依据】[G-59(iii)](#g-59)。
    7. <a id="g-61-7"></a>在 $\operatorname{End}(A)$ 中，$f$ 可逆 ⇒ $f$ 是双射同态，即自同构；反之自同构 $f$ 的逆映射也保持加法：$f^{-1}(x+y)=f^{-1}\big(f(f^{-1}x)+f(f^{-1}y)\big)=f^{-1}\big(f(f^{-1}x+f^{-1}y)\big)=f^{-1}x+f^{-1}y$，所以 $f^{-1}\in\operatorname{End}(A)$。
        - 【依据】[G-59(iii)](#g-59)；$f$ 是同态；直接计算。
    8. $M_n(k)$ 中的可逆元按定义就是可逆矩阵，$U(M_n(k))=GL_n(k)$。
        - 【依据】§0 线性代数（$GL_n$ 的定义）。
    9. <a id="g-61-9"></a>$(\mathbb Z_n,\cdot)$：乘法良定（$ab-a'b'=(a-a')b+a'(b-b')$），结合、交换、以 $[1]$ 为单位元；$[a]$ 可逆 $\iff$ 有 $b,q$ 使 $ab-qn=1$ $\iff\gcd(a,n)=1$；每个剩余类恰有一个代表在 $1,\dots,n$ 中，所以 $\lvert U(\mathbb Z_n)\rvert=\#\{1\le a\le n:\gcd(a,n)=1\}=\varphi(n)$。$n\ge2$ 时 $a=n$ 不满足条件，代表可取 $1\le a<n$；$n=1$ 时 $\mathbb Z_1=\{[0]\}$，$U(\mathbb Z_1)=\{[0]\}$。
        - 【依据】§0 初等数论（剩余类；Bézout；公因数整除 $ab-qn$）；[F-27](../foundations.md#f-27)（$\varphi(n)$ 的定义，$\varphi(1)=1$）；第 5 步。

- **隐藏胶水与易错点：**
  - ① 在剩余类上定义运算，先验证良定（与代表元的选取无关），再谈结合律、单位元（[题 (4)(a)](hw01-stepwise.md#p-4)）。
  - ② $(xy)^{-1}=y^{-1}x^{-1}$，顺序要反过来；只有交换时才能写成 $x^{-1}y^{-1}$（[G-63](#g-63)）。
  - ③ (i) 说的是"同时有"左、右逆时二者相等；只有单侧逆的元素不在 $U(M)$ 中：$\operatorname{Map}(\mathbb N,\mathbb N)$ 中 $s(n)=n+1$ 有左逆 $p$，但没有右逆。
  - ④ 代表范围：$n\ge2$ 时写 $1\le a<n$；对一切 $n\ge1$ 统一写 $1\le a\le n$。幺半群语境下 $U(\mathbb Z_1)=\{[0]\}$，$\varphi(1)=1$；按环论（C.11）$\mathbb Z_1$ 是零环，不谈单位（[G-50](hw07-diff.md#g-50)、[G-57](hw07-diff.md#g-57) 的写法）。两种说法不矛盾（C.12）。
  - ⑤ $\operatorname{End}(A)$ 中的"可逆"要求逆元也在 $\operatorname{End}(A)$ 中，即逆映射也是同态；对双射同态这一点自动成立，但要验证一次（第 7 步）。
- **条件边界与典型反例：**
  - 删"有单位元"：$(2\mathbb Z,\cdot)$、$(\mathbb Z_{>0},+)$ 是没有单位元的半群，谈不上可逆元。
  - 单侧逆：$\operatorname{Map}(\mathbb N,\mathbb N)$ 中的 $s$、$p$（$p\circ s=\mathrm{id}$，$s\circ p\neq\mathrm{id}$），二者都不在 $U=\operatorname{Sym}(\mathbb N)$ 中。
  - 非交换时 $(xy)^{-1}\neq x^{-1}y^{-1}$：$GL_2(\mathbb R)$ 中 $x=I_2+E_{12}$、$y=I_2+E_{21}$，$y^{-1}x^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}\neq\begin{pmatrix}2&-1\\-1&1\end{pmatrix}=x^{-1}y^{-1}$。
- **来源溯源：** [题 (4)](hw01-stepwise.md#p-4)；[补充题 S1](hw01-stepwise.md#p-s1)(c)、S4。

### <a id="g-62"></a>[ADD] G-62 [同构判定] 证同构与证不同构：构造双射同态、比较同构不变量
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-62)

<details><summary>被引用于 9 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw01 Diff**：[拆解表 (5)](#tbl-5) · [拆解表 (S5)](#tbl-s5) · [反例池补丁](#patch-pool) · [专题 W](#topic-w) · [附录 (5)](#app-5) · [附录 (S5)](#app-s5)

**hw01 逐步**：[(5)](hw01-stepwise.md#p-5) · [(S5)](hw01-stepwise.md#p-s5)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i)（证同构）构造 $\varphi:G\to G'$，验证保持运算、单射、满射；或者给出映射 $\psi:G'\to G$ 使 $\psi\circ\varphi=\mathrm{id}_G$、$\varphi\circ\psi=\mathrm{id}_{G'}$（[G-59(iii)](#g-59)）。例：$\exp:(\mathbb R,+)\to(\mathbb R_{>0},\cdot)$ 是同构，逆为 $\ln$；对任意 $c\neq0$，$x\mapsto\exp(cx)$ 也是同构。
  - (ii)（同构不变量）若 $G\cong G'$，则二者：基数相同；同为交换或同为非交换；对每个 $m$，$m$ 阶元的个数相同（含阶无限，[F-15](../foundations.md#f-15)）；对每个正整数 $n$，"每个元素都是 $n$ 次幂"（加法记号："每个元素都能被 $n$ 整除"）同时成立或同时不成立。
  - (iii)（经典不同构）$(\mathbb Q,+)\not\cong(\mathbb Q_{>0},\cdot)$：$\mathbb Q$ 中每个元素都能被 2 整除，而 $2\in\mathbb Q_{>0}$ 不是平方。$(\mathbb R,+)\not\cong(\mathbb R^*,\cdot)$：$-1$ 是 2 阶元，$\mathbb R$ 中没有。$(\mathbb Q,+)\not\cong(\mathbb Z,+)$：$\operatorname{Hom}(\mathbb Q,\mathbb Z)=0$（[G-50](#patch-g-50) 的 v0.9 补丁）；或 $1\in\mathbb Z$ 不能被 2 整除。
- **考场触发信号：** "证明两个群同构 / 不同构"；"$(\mathbb R,+)$ 与 $(\mathbb R^+,\cdot)$""$(\mathbb Q,+)$ 与 $(\mathbb Q_{>0},\cdot)$""$(\mathbb R,+)$ 与 $(\mathbb R^*,\cdot)$""$\mathbb Z$ 与 $\mathbb Q$"；"加法群与乘法群之间的同构"。
- **一句话复现锚点：** 证同构：写映射、验运算、验单满（或写出逆）。证不同构：找一个同构必保持而两边不同的性质——先比基数、交换性，再比 2 阶元、"能否开方 / 被 $n$ 整除"。$\exp$ 把加法变成乘法，所以加法群里的"被 2 整除"对应乘法群里的"开平方"。
- **详细证明：**

    **(i)**

    1. $\exp(x+y)=\exp x\exp y$；$\exp$ 严格递增，所以单；对 $t>0$，$\exp(\ln t)=t$，所以满。故 $\exp$ 是同构，逆为 $\ln$。
        - 【依据】§0 数系（$\exp$ 与 $\ln$ 的性质）；同构的定义。
    2. <a id="g-62-2"></a>$c\neq0$ 时 $m_c:x\mapsto cx$ 保持加法，$m_{1/c}$ 是它的双边逆，所以 $m_c\in\operatorname{Aut}(\mathbb R,+)$；$x\mapsto\exp(cx)$ 是 $\exp\circ m_c$，是两个同构的复合，仍是同构。
        - 【依据】分配律；[G-59(iii)](#g-59)；[G-59(i)](#g-59)（单射、满射的复合仍是单射、满射）；同态的复合是同态。

    **(ii)**

    3. <a id="g-62-3"></a>设 $\varphi:G\to G'$ 是同构。$\varphi$ 是双射，基数相同。若 $G$ 交换，则 $\varphi(a)\varphi(b)=\varphi(ab)=\varphi(ba)=\varphi(b)\varphi(a)$，而 $\varphi$ 满，所以 $G'$ 交换。$\varphi$ 保持阶，所以把 $m$ 阶元双射到 $m$ 阶元。
        - 【依据】同构的定义；[F-15(i)](../foundations.md#f-15)（同构保持阶）。
    4. <a id="g-62-4"></a>若 $G$ 中每个元素都是 $n$ 次幂，任取 $g'\in G'$，写 $g'=\varphi(g)$，$g=h^n$，则 $g'=\varphi(h)^n$。
        - 【依据】$\varphi$ 满；[F-26(i)](../foundations.md#f-26)（$\varphi(h^n)=\varphi(h)^n$）。
    5. 同构的逆映射也是同构，所以第 3、4 步的性质在 $G$、$G'$ 之间双向传递。
        - 【依据】直接计算：$\varphi^{-1}(xy)=\varphi^{-1}\big(\varphi(\varphi^{-1}x)\,\varphi(\varphi^{-1}y)\big)=\varphi^{-1}\big(\varphi(\varphi^{-1}x\cdot\varphi^{-1}y)\big)=\varphi^{-1}x\cdot\varphi^{-1}y$。

    **(iii)**

    6. $(\mathbb Q,+)$ 中每个 $x=2\cdot\frac x2$；在 $\mathbb Q_{>0}$ 中若 $2=r^2$，则 $r=\sqrt2\notin\mathbb Q$。由第 4、5 步，二者不同构。
        - 【依据】§0 数系（$\sqrt2\notin\mathbb Q$；正实数的正平方根唯一）。
    7. <a id="g-62-7"></a>$-1\in\mathbb R^*$ 的阶为 2；$\mathbb R$ 中 $2y=0\Rightarrow y=0$，没有 2 阶元。由第 3 步，二者不同构。
        - 【依据】§0 数系；[F-15(i)](../foundations.md#f-15)。
    8. <a id="g-62-8"></a>设 $f:\mathbb Q\to\mathbb Z$ 是同态。对一切正整数 $k$，$f(x)=k\,f(\frac xk)$，所以 $f(x)$ 被一切正整数整除，只能为 $0$。同构必是满射，所以 $(\mathbb Q,+)\not\cong(\mathbb Z,+)$。
        - 【依据】[F-26(i)](../foundations.md#f-26)；取 $k=\lvert f(x)\rvert+1$。

- **隐藏胶水与易错点：**
  - ① 证不同构不能只说"某个具体映射不是同构"；要么用不变量，要么设出任意一个同构推出矛盾。
  - ② 加法群与乘法群对照时要翻译：加法的 $nx$ 对应乘法的 $x^n$，$0$ 对应 $1$，$-x$ 对应 $x^{-1}$。
  - ③ (ii) 中的不变量只是必要条件：都相同也不一定同构。
  - ④ $(\mathbb R,+)\cong(\mathbb R_{>0},\cdot)$ 而 $(\mathbb Q,+)\not\cong(\mathbb Q_{>0},\cdot)$：$\exp$ 不把 $\mathbb Q$ 映到 $\mathbb Q_{>0}$，差别在于能否开方。
- **条件边界与典型反例：**
  - $(\mathbb Q,+)$ 与 $(\mathbb Q_{>0},\cdot)$：都是可数的交换群，都没有非单位元的有限阶元，仍不同构。
  - $(\mathbb R,+)$ 与 $(\mathbb R^*,\cdot)$：基数相同、都交换，但 $\mathbb R^*$ 有 2 阶元 $-1$；对照 $\mathbb R^*\cong\mathbb R_{>0}\times\{\pm1\}$（[G-08](hw06-diff.md#patch-g-08) 的 v0.2 补丁）。
  - $(\mathbb Z,+)$ 与 $(\mathbb Q,+)$：都是可数的交换群，都没有非零的有限阶元，仍不同构。
- **来源溯源：** [题 (5)](hw01-stepwise.md#p-5)；[补充题 S5](hw01-stepwise.md#p-s5)。

### <a id="g-63"></a>[ADD] G-63 [证交换] 交换性的映射刻画：$x\mapsto x^{-1}$、$x\mapsto x^2$ 是同态
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-63)

<details><summary>被引用于 11 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw01 Diff**：[拆解表 (6)](#tbl-6) · [拆解表 (S6)](#tbl-s6) · [G-61 卡](#g-61) · [反例池补丁](#patch-pool) · [SKIP](#skip) · [专题 X](#topic-x) · [附录 (6)](#app-6) · [附录 (S6)](#app-s6)

**hw01 逐步**：[(6)](hw01-stepwise.md#p-6) · [(S6)](hw01-stepwise.md#p-s6)

</details>
<!-- gen:end -->


- **精确命题：** 设 $G$ 是群。
  - (i) 对任意群，$(ab)^{-1}=b^{-1}a^{-1}$；取逆映射 $\iota:x\mapsto x^{-1}$ 满足 $\iota\circ\iota=\mathrm{id}_G$，是双射，$\iota^{-1}=\iota$。
  - (ii) 以下条件等价：$G$ 交换；$\iota$ 是同态（此时 $\iota$ 是自同构）；对一切 $a,b$ 有 $(ab)^{-1}=a^{-1}b^{-1}$；$x\mapsto x^2$ 是同态；对一切 $a,b$ 有 $(ab)^2=a^2b^2$。
  - (iii) 引理：若对某个整数 $k$ 及一切 $a,b$ 有 $(ab)^k=a^kb^k$ 与 $(ab)^{k+1}=a^{k+1}b^{k+1}$，则对一切 $b$ 有 $b^k\in Z(G)$。推论：若存在整数 $i$，使 $(ab)^k=a^kb^k$ 对 $k=i,i+1,i+2$ 及一切 $a,b$ 成立，则 $G$ 交换。
  - (iv)（与 [G-07](../foundations.md#g-07) 的关系）$\iota=\mathrm{id}_G$ $\iff$ 每个元素满足 $x^2=e$；此时 $\iota$ 是同态，由 (ii) $G$ 交换。
- **考场触发信号：** "证明 $x\mapsto x^{-1}$（$x\mapsto x^2$）是同态当且仅当 $G$ 交换"；"$(ab)^2=a^2b^2$ 推交换"；"$(ab)^k=a^kb^k$ 对连续三个 $k$ 成立"；"$\forall x$，$x^2=e$"（[G-07](../foundations.md#g-07)）。
- **一句话复现锚点：** 把同态条件写成元素等式再消去：$b^{-1}a^{-1}=a^{-1}b^{-1}$ 两边取逆；$abab=aabb$ 左消 $a$、右消 $b$。连续两个指数给出 $b^k$ 在中心；连续三个给出 $b^i$、$b^{i+1}$ 都在中心，$b=(b^i)^{-1}b^{i+1}$ 也在中心。
- **详细证明：**

    **(i)**

    1. <a id="g-63-1"></a>$(ab)(b^{-1}a^{-1})=a(bb^{-1})a^{-1}=e=(b^{-1}a^{-1})(ab)$，由逆元唯一，$(ab)^{-1}=b^{-1}a^{-1}$。
        - 【依据】结合律；[G-61(i)](#g-61)（逆元唯一）。
    2. <a id="g-63-2"></a>$\iota(\iota(x))=(x^{-1})^{-1}=x$，所以 $\iota\circ\iota=\mathrm{id}_G$，$\iota$ 是双射且 $\iota^{-1}=\iota$。
        - 【依据】[G-59(iii)](#g-59)（$f\circ f=\mathrm{id}$ ⇒ 双射，$f^{-1}=f$）。

    **(ii)**

    3. "$\iota$ 是同态"即"对一切 $a,b$，$(ab)^{-1}=a^{-1}b^{-1}$"。$G$ 交换时由第 1 步成立；反之，$b^{-1}a^{-1}=a^{-1}b^{-1}$ 两边取逆，由第 1 步得 $ab=ba$。
        - 【依据】同态的定义；第 1 步；$(x^{-1})^{-1}=x$。
    4. "$x\mapsto x^2$ 是同态"即"对一切 $a,b$，$(ab)^2=a^2b^2$"。$G$ 交换时 $(ab)^2=a(ba)b=a^2b^2$；反之 $abab=aabb$，左消去 $a$、右消去 $b$ 得 $ba=ab$。
        - 【依据】同态的定义；结合律；消去律。
    5. $\iota$ 是同态时，由第 2 步它又是双射，所以是自同构。
        - 【依据】第 2 步；同构的定义。

    **(iii)**

    6. $a^{k+1}b^{k+1}=(ab)^{k+1}=(ab)^k(ab)=a^kb^kab$，即 $a^k(ab^k)b=a^k(b^ka)b$；消去得 $ab^k=b^ka$。$a$ 任意，所以 $b^k\in Z(G)$。
        - 【依据】指数律（$x^{k+1}=x^kx$，$k$ 为任意整数）；结合律；消去律；中心的定义。
    7. 对 $k=i$ 与 $k=i+1$ 用第 6 步：$b^i,b^{i+1}\in Z(G)$。$Z(G)=C_G(G)$ 是子群，所以 $b=(b^i)^{-1}b^{i+1}\in Z(G)$。$b$ 任意，$G$ 交换。
        - 【依据】第 6 步；[题 (9)](hw01-stepwise.md#p-9)（$C_G(X)$ 是子群，取 $X=G$）；指数律。

    **(iv)**

    8. $\iota=\mathrm{id}_G\iff$ 对一切 $x$，$x^{-1}=x\iff x^2=e$。恒等映射是同态，由第 3 步 $G$ 交换。
        - 【依据】$x^{-1}=x\iff x^2=e$（两边乘 $x$）；第 3 步。

- **隐藏胶水与易错点：**
  - ① 先写出任意群都成立的 $(ab)^{-1}=b^{-1}a^{-1}$（顺序反过来），再与同态条件比较。
  - ② 取逆映射在任意群上都是双射（$\iota\circ\iota=\mathrm{id}$），交换性只决定它是不是同态；不要把"双射"也归功于交换性。
  - ③ (ii) 的消去对每一对 $a,b$ 单独成立：$(ab)^2=a^2b^2$ 推出这一对 $a,b$ 交换。
  - ④ (iii) 的"连续三个"不能减成两个：$k=0,1$ 时等式对任意群成立；指数为 3 的 27 阶非交换群（例如 $\mathbb Z_3$ 上对角元为 1 的 $3\times3$ 上三角矩阵群，只举不证）中，$k=3,4$ 都成立（$(ab)^3=e=a^3b^3$，$(ab)^4=ab=a^4b^4$）。
- **条件边界与典型反例：**
  - 非交换群：$S_3$ 中（从右往左）$(1\,2)(1\,3)=(1\,3\,2)$，$\iota\big((1\,2)(1\,3)\big)=(1\,2\,3)$，而 $\iota(1\,2)\,\iota(1\,3)=(1\,2)(1\,3)=(1\,3\,2)$，$\iota$ 不是同态；$x\mapsto x^2$ 也不是同态（$(1\,2)^2(1\,3)^2=e\neq(1\,3\,2)^2$，[G-50](hw07-diff.md#g-50) 的反例）。
  - 两个连续指数不够：上面的 27 阶群，$k=3,4$。
- **来源溯源：** [题 (6)](hw01-stepwise.md#p-6)；[补充题 S6](hw01-stepwise.md#p-s6)。

### <a id="g-64"></a>[ADD] G-64 [中心 / 矩阵群] 矩阵群的中心：与全体 $I+E_{ij}$ 交换的矩阵是数量矩阵
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-64)

<details><summary>被引用于 9 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw01 Diff**：[拆解表 (10)](#tbl-10) · [拆解表 (S7)](#tbl-s7) · [反例池补丁](#patch-pool) · [专题 Y](#topic-y) · [附录 (10)](#app-10) · [附录 (S7)](#app-s7)

**hw01 逐步**：[(10)](hw01-stepwise.md#p-10) · [(S7)](hw01-stepwise.md#p-s7)

</details>
<!-- gen:end -->


- **精确命题：** 设 $F$ 是域，$n\ge1$。
  - (i)（核心引理）$n\ge2$ 时，若 $M\in M_n(F)$ 与一切 $I_n+E_{ij}$（$i\neq j$）交换，则 $M=\lambda I_n$（$\lambda\in F$）。等价地：$M$ 与一切 $E_{ij}$（$i\neq j$）交换 ⇒ $M$ 是数量矩阵。
  - (ii) $Z(GL_n(F))=\{\lambda I_n:\lambda\in F,\ \lambda\neq0\}\cong F^*$；$M_n(F)$ 的环中心 $\{M:MA=AM,\ \forall A\in M_n(F)\}=\{\lambda I_n:\lambda\in F\}$。
  - (iii) $Z(SL_n(F))=\{\lambda I_n:\lambda\in F,\ \lambda^n=1\}$。$F=\mathbb R$ 时：$n$ 为奇数为 $\{I_n\}$，$n$ 为偶数为 $\{\pm I_n\}$；$F=\mathbb C$ 时有 $n$ 个元素 $e^{2\pi ik/n}I_n$（$0\le k<n$）。$GL_n(\mathbb Z)$（$M_n(\mathbb Z)$ 的单位群）的中心为 $\{\pm I_n\}$。
- **考场触发信号：** "求 $GL_n$、$SL_n$、$M_n$ 的中心"；"与所有可逆矩阵（所有矩阵）交换的矩阵"；"证明中心由数量矩阵组成"。
- **一句话复现锚点：** $E_{ij}$ 不可逆，换成 $I+E_{ij}$（$E_{ij}^2=0$，逆为 $I-E_{ij}$，行列式为 1）；由 $ME_{ij}=E_{ij}M$ 比较 $(k,l)$ 元 $m_{ki}\delta_{jl}=\delta_{ki}m_{jl}$：取 $l=j$、$k\neq i$ 得非对角元为零，取 $k=i$、$l=j$ 得对角元相等；最后用行列式或系数环的单位定出 $\lambda$。
- **详细证明：**

    **(i)**

    1. $M(I_n+E_{ij})=(I_n+E_{ij})M\iff ME_{ij}=E_{ij}M$。
        - 【依据】分配律；加法消去。
    2. $(ME_{ij})_{kl}=m_{ki}\delta_{jl}$，$(E_{ij}M)_{kl}=\delta_{ki}m_{jl}$。
        - 【依据】矩阵乘法；§0 线性代数（$E_{ij}$ 的 $(s,t)$ 元为 $\delta_{si}\delta_{tj}$）。
    3. 取 $l=j$、$k\neq i$：$m_{ki}=0$。对每个 $i$ 都有 $j\neq i$（$n\ge2$），所以 $M$ 是对角矩阵。
        - 【依据】第 1、2 步。
    4. 取 $k=i$、$l=j$：$m_{ii}=m_{jj}$。$i\neq j$ 任意，所以 $M=\lambda I_n$。
        - 【依据】第 1、2 步。

    **(ii)**

    5. $\lambda\neq0$ 时 $\lambda I_n\in GL_n(F)$，且与一切矩阵交换。反之，$n\ge2$ 时 $I_n+E_{ij}\in GL_n(F)$（逆为 $I_n-E_{ij}$），由 (i)，中心中的 $M=\lambda I_n$，$\det M=\lambda^n\neq0$ 推出 $\lambda\neq0$；$n=1$ 时 $GL_1(F)=F^*$ 交换。$\lambda\mapsto\lambda I_n$ 是保持乘法的双射 $F^*\to Z(GL_n(F))$。
        - 【依据】§0 线性代数（标量矩阵的乘法；$E_{ij}^2=0$；$\det(\lambda I_n)=\lambda^n$；可逆 $\iff\det\neq0$）；第 4 步。
    6. 环中心：$\lambda I_n$ 与一切矩阵交换；反之与一切矩阵交换的 $M$ 特别地与一切 $I_n+E_{ij}$ 交换，由 (i) 是数量矩阵（$n=1$ 时显然）。
        - 【依据】第 4 步；§0 线性代数。

    **(iii)**

    7. $I_n+E_{ij}$（$i\neq j$）是对角元全为 1 的三角矩阵，行列式为 1，属于 $SL_n(F)$；由 (i)，$Z(SL_n(F))$ 中的元素是 $\lambda I_n$，且 $\lambda I_n\in SL_n(F)\iff\lambda^n=1$；反之这样的 $\lambda I_n$ 与一切矩阵交换。$n=1$ 时 $SL_1(F)=\{1\}$。
        - 【依据】§0 线性代数（三角矩阵的行列式；$\det(\lambda I_n)=\lambda^n$）；第 4 步。
    8. $F=\mathbb R$：$\lambda^n=1\Rightarrow\lvert\lambda\rvert=1\Rightarrow\lambda=\pm1$，$n$ 奇时只有 $1$。$F=\mathbb C$：$\lambda^n=1$ 的解为 $e^{2\pi ik/n}$（$0\le k<n$），共 $n$ 个。
        - 【依据】§0 数系（实数的序；极坐标，$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$）。
    9. $GL_n(\mathbb Z)$：$I_n\pm E_{ij}$ 是整数矩阵，所以 $I_n+E_{ij}\in GL_n(\mathbb Z)$；把 $M$ 看作 $M_n(\mathbb Q)$ 中的矩阵，由 (i) $M=\lambda I_n$，$\lambda\in\mathbb Z$；$\lambda I_n$ 在 $M_n(\mathbb Z)$ 中可逆 $\iff\lambda$ 是 $\mathbb Z$ 的单位 $\iff\lambda=\pm1$。
        - 【依据】第 4 步（取 $F=\mathbb Q$）；§0 数系（$\mathbb Z$ 的单位只有 $\pm1$）。

- **隐藏胶水与易错点：**
  - ① $E_{ij}$ 本身不可逆，不在 $GL_n$ 中，不能直接代入"与一切 $B\in GL_n$ 交换"；先用 $I_n+E_{ij}$，再展开消去 $M$。
  - ② $I_n+E_{ij}$ 的行列式为 1，系数是整数，所以同一论证适用于 $SL_n$、$GL_n(\mathbb Z)$ 等更小的群；最后一步用行列式或系数环的单位定出 $\lambda$ 的范围。
  - ③ $n=1$ 要单列：$GL_1(F)=F^*$ 交换，中心是全体。
  - ④ $Z(SL_n(\mathbb R))$ 依赖 $n$ 的奇偶；不要把 $Z(GL_n)$ 的答案照搬过来。
  - ⑤ 记号：原题用 $C(G)$ 表示中心，本库通常写 $Z(G)$（§0 两种记法都可以）。
- **条件边界与典型反例：**
  - 只与一个非数量矩阵交换推不出数量矩阵：$C_{GL_2(\mathbb R)}\big(\operatorname{diag}(1,2)\big)$ 是全体可逆对角矩阵，比中心大。
  - $SL_n$ 的中心不必平凡：$-I_2\in Z(SL_2(\mathbb R))$。
- **来源溯源：** [题 (10)](hw01-stepwise.md#p-10)；[补充题 S7](hw01-stepwise.md#p-s7)。

---

## 2. PATCH

### <a id="patch-g-38"></a>[PATCH] G-38 $AB=BA$ 是集合相等，不是逐元交换
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-38)
<!-- gen:end -->


- **新触发信号：** "证明 $AB\le G\iff AB=BA$"（[题 (8)(c)](hw01-stepwise.md#p-8)，即 [G-38(o)](hw02-diff.md#g-38)）。
- **易漏细节：** ① $AB=BA$ 只是两个集合相等：对 $a\in A$、$b\in B$，只要求 $ba$ 能写成某个 $a'b'$，不要求 $ab=ba$。② 充分性的证明中，要把 $(b_1b_2^{-1})a_2^{-1}\in BA$ 改写成 $a_3b_3$，这是唯一用到 $AB=BA$ 的地方。③ 必要性只用"子群在取逆下不变"：$AB=(AB)^{-1}=B^{-1}A^{-1}=BA$。
- **更锐利反例：** $S_3$ 中 $A=A_3$、$B=\langle(1\,2)\rangle$：$AB=BA=S_3$，但 $(1\,2\,3)(1\,2)=(1\,3)\neq(2\,3)=(1\,2)(1\,2\,3)$。

- **详细证明：**

    1. <a id="patch-g-38-1"></a>$[S_3:A_3]=2$，所以 $A_3\trianglelefteq S_3$，$AB=BA\le S_3$；$\lvert AB\rvert=3\cdot2/1=6$，所以 $AB=BA=S_3$。
        - 【依据】[F-03](../foundations.md#f-03)（指数为 2 的子群正规）；[G-38(i)](hw02-diff.md#g-38)（$B\le N_G(A)$ ⇒ $AB=BA\le G$）；[G-08(b)](../foundations.md#g-08)（$\lvert AB\rvert=\lvert A\rvert\lvert B\rvert/\lvert A\cap B\rvert$）。
    2. 从右往左计算：$(1\,2\,3)(1\,2)=(1\,3)$，$(1\,2)(1\,2\,3)=(2\,3)$。
        - 【依据】直接计算（C.8）。

- **来源：** [题 (8)](hw01-stepwise.md#p-8)。

### <a id="patch-g-50"></a>[PATCH] G-50 可除群的自同态：$\operatorname{End}(\mathbb Q,+)\cong\mathbb Q$，$\operatorname{Aut}(\mathbb Q,+)\cong\mathbb Q^\times$，$\operatorname{Hom}(\mathbb Q,\mathbb Z)=0$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-50)
<!-- gen:end -->


- **新触发信号：** "求 $\operatorname{Aut}(\mathbb Q,+)$"；"$\mathbb Q\to\mathbb Q$（$\mathbb Q\to\mathbb Z$）的全部加法群同态"；"$(\mathbb Q,+)$ 与 $(\mathbb Z,+)$ 不同构"；"$\operatorname{Aut}(\mathbb Z,+)\cong C_2$"（[G-50(ii)](hw07-diff.md#g-50) 已有）。
- **补充结论：**
  - $\mathbb Q$ 的加法自同态恰为 $f_c:x\mapsto cx$（$c=f(1)\in\mathbb Q$），$f\mapsto f(1)$ 是保幺的环同构 $\operatorname{End}(\mathbb Q,+)\cong\mathbb Q$（与 [G-50(ii)](hw07-diff.md#g-50) 的 $\mathbb Z$、$\mathbb Z_n$ 同型）；单位群 $\operatorname{Aut}(\mathbb Q,+)=\{f_c:c\neq0\}\cong(\mathbb Q^\times,\cdot)$。
  - $\operatorname{Hom}(\mathbb Q,\mathbb Z)=0$：$f(x)=k\,f(\frac xk)$ 对一切 $k\ge1$ 成立，所以 $f(x)$ 被一切正整数整除。
- **易漏细节：** ① $\mathbb Q$ 不由 $1$ 生成，"$f$ 由 $f(1)$ 决定"要用可除性：$q\,f(\frac pq)=f(p)=p\,f(1)$，再在目标群中除以 $q$；目标为 $\mathbb Z$ 时不能除，结论变成 $f=0$。② 群自同构不要求 $f(1)=1$；要求同时保持乘法时只剩 $\mathrm{id}$（$\mathbb Q$ 的环自同构只有恒等）。③ 这一论证只对有理数 $x$ 给出 $f(x)=cx$；对 $(\mathbb R,+)$ 的加法自同构，它只能推出 $f$ 在 $\mathbb Q$ 上是 $x\mapsto f(1)x$，不能照搬到全体实数。

- **详细证明：**

    1. <a id="patch-g-50-1"></a>对 $p\in\mathbb Z$，$f(p)=p\,f(1)$。
        - 【依据】[F-26(i)](../foundations.md#f-26)（$f(x^k)=f(x)^k$，加法记号）。
    2. <a id="patch-g-50-2"></a>对 $x=\frac pq$（$q\ge1$），$q\,f(x)=f(qx)=f(p)=p\,f(1)$；在 $\mathbb Q$ 中除以 $q$ 得 $f(x)=f(1)x$。
        - 【依据】[F-26(i)](../foundations.md#f-26)；第 1 步；$\mathbb Q$ 是域。
    3. 反之 $f_c$ 保持加法；$f_c+f_d=f_{c+d}$，$f_c\circ f_d=f_{cd}$，$f_1=\mathrm{id}$；$f_c(1)=c$ 给出单射，第 2 步给出满射。所以 $c\mapsto f_c$ 是保幺的环同构 $\mathbb Q\to\operatorname{End}(\mathbb Q,+)$。
        - 【依据】分配律；直接计算；第 2 步。
    4. <a id="patch-g-50-4"></a>$\operatorname{Aut}(\mathbb Q,+)=U\big(\operatorname{End}(\mathbb Q,+)\big)$ 对应 $\mathbb Q$ 的单位群 $\mathbb Q^\times$。
        - 【依据】[F-42(ii)](../foundations.md#f-42)（$A\neq\{0\}$ 时 $U(\operatorname{End}A)=\operatorname{Aut}A$）；环同构保持单位（§0 环论）。
    5. <a id="patch-g-50-5"></a>设 $f:\mathbb Q\to\mathbb Z$ 是同态，$y=f(x)$。对一切 $k\ge1$，$y=k\,f(\frac xk)$，所以 $k\mid y$；取 $k=\lvert y\rvert+1$ 得 $y=0$。
        - 【依据】[F-26(i)](../foundations.md#f-26)；非零整数的因数的绝对值不超过它本身的绝对值。

- **来源：** [题 (7)](hw01-stepwise.md#p-7)；[补充题 S5](hw01-stepwise.md#p-s5)。

### <a id="patch-g-57"></a>[PATCH] G-57 乘法良定、扩展 Euclid 求逆、线性同余与 $n=1$ 的两种语境
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-57)
<!-- gen:end -->


- **新触发信号：** "验证 $\mathbb Z_n$ 上 $[a][b]=[ab]$ 良定"；"$[a]$ 可逆 ⇔ $\gcd(a,n)=1$"；"求 $[a]^{-1}$"；"解 $[a]x=[b]$"；"$U(\mathbb Z_n)$ 构成群"。
- **补充结论：**
  - 良定：$[a]=[a']$、$[b]=[b']$ ⇒ $ab-a'b'=(a-a')b+a'(b-b')$ 被 $n$ 整除。
  - 求逆：扩展 Euclid 算法给出 $au+nv=1$，$[a]^{-1}=[u]$（模 7：$[3]^{-1}=[5]$；模 26：$[11]^{-1}=[19]$）。
  - 线性同余：$d=\gcd(a,n)$，$[a]x=[b]$ 有解 $\iff d\mid b$；有解时恰有 $d$ 个解 $[x_0+t\frac nd]$（$0\le t<d$）。例：$\mathbb Z_{10}$ 中 $[6]x=[4]$ 的解为 $[4]$、$[9]$。
  - $U(\mathbb Z_n)$ 在乘法下是交换群（[G-61](#g-61)），$n\ge2$ 时就是 [G-57(i)](hw07-diff.md#g-57) 中的单位，$U(\mathbb Z_n)=\{[a]:1\le a<n,\ \gcd(a,n)=1\}$。
- **易漏细节：** ① 两种语境：环论（C.11）中 $\mathbb Z_1$ 是零环，不谈单位，所以 [G-57](hw07-diff.md#g-57) 写 $n\ge2$；幺半群语境（C.12）中 $U(\mathbb Z_1)=\{[0]\}$ 是平凡群，$\varphi(1)=1$。代表范围 $1\le a<n$ 在 $n=1$ 时为空，对一切 $n\ge1$ 统一写 $1\le a\le n$。② $d>1$ 且 $d\mid b$ 时解不唯一；只有 $d=1$ 时 $x=[a]^{-1}[b]$ 唯一。

- **详细证明：**

    1. 良定：$n\mid a-a'$，$n\mid b-b'$ ⇒ $n\mid(a-a')b+a'(b-b')=ab-a'b'$。
        - 【依据】§0 初等数论（$[a]=[b]\iff n\mid a-b$）；直接计算。
    2. 可逆判别：$[a][b]=[1]\iff$ 有 $q$ 使 $ab-qn=1$；此时 $a,n$ 的公因数整除 1；反之由 Bézout 取 $au+nv=1$，$[a][u]=[1]$。
        - 【依据】§0 初等数论（Bézout；扩展 Euclid 算法）。
    3. 线性同余：（⇒）$b=ax_0-qn$ 被 $d$ 整除；（⇐）$au+nv=d$，$b=db'$ ⇒ $[a][ub']=[b]$；解的个数：$[x]$ 是解 $\iff\frac nd\mid\frac ad(x-x_0)\iff\frac nd\mid x-x_0$，模 $n$ 恰有 $d$ 个剩余类。
        - 【依据】§0 初等数论（$\gcd(cx,cy)=c\gcd(x,y)$ 给出 $\gcd(\frac ad,\frac nd)=1$；Euclid 引理；带余除法）。
    4. <a id="patch-g-57-4"></a>$n=1$：$\mathbb Z_1=\{[0]\}$，$[0]=[1]$ 是幺半群的单位元，$U(\mathbb Z_1)=\{[0]\}$，$\varphi(1)=1$。
        - 【依据】§0 初等数论（$1\mid a-b$）；[F-27](../foundations.md#f-27)（$\varphi(1)=1$）；C.12。

- **来源：** [题 (4)](hw01-stepwise.md#p-4)；[补充题 S4](hw01-stepwise.md#p-s4)。

### <a id="patch-pool"></a>[PATCH] 常驻反例池

- $\mathbb N$ 上的 $s(n)=n+1$、$p(n)=\max(n-1,0)$：$p\circ s=\mathrm{id}$ 而 $s\circ p\neq\mathrm{id}$；$s$ 单而不满，$p$ 满而不单；二者都不在 $\operatorname{Sym}(\mathbb N)$ 中（[G-59](#g-59)、[G-60](#g-60)、[G-61](#g-61)）。
- $\{1\}\to\{1,2\}\to\{1\}$：$g\circ f$ 是双射而 $f$ 不满、$g$ 不单（[G-59](#g-59)）。
- $k[x]$（$k$ 为数域）上的求导 $\mathcal D$ 与积分 $\mathcal J$：$\mathcal D\mathcal J=\mathrm{id}$ 而 $\mathcal J\mathcal D\neq\mathrm{id}$，无限维时单、满互不蕴含（[G-60](#g-60)）。
- $(\mathbb Z_{>0},+)$、$(\mathbb Z_{>0},\cdot)$：满足消去律的无限半群（幺半群），不是群；右零半群 $xy=y$（$\lvert S\rvert\ge2$）：有限、只有左消去律，不是群（[G-60](#g-60)）。
- $(\mathbb Q,+)$ 与 $(\mathbb Q_{>0},\cdot)$：都是可数交换群且没有非单位元的有限阶元，仍不同构；$(\mathbb R,+)$ 与 $(\mathbb R^*,\cdot)$：$-1$ 是 2 阶元（[G-62](#g-62)）。
- $S_3$ 中 $A_3\langle(1\,2)\rangle=\langle(1\,2)\rangle A_3=S_3$，而 $(1\,2\,3)(1\,2)\neq(1\,2)(1\,2\,3)$（$AB=BA$ 不是逐元交换，[G-38](#patch-g-38) 补丁）；$x\mapsto x^{-1}$ 不是同态（[G-63](#g-63)）。
- 指数为 3 的 27 阶非交换群：$(ab)^k=a^kb^k$ 对 $k=3,4$ 成立而不交换（只举不证，[G-63](#g-63)）。
- $GL_2(\mathbb R)$ 中 $x=I_2+E_{12}$、$y=I_2+E_{21}$：$(xy)^{-1}\neq x^{-1}y^{-1}$（[G-61](#g-61)）；$\operatorname{diag}(1,2)$ 的中心化子是全体可逆对角矩阵，比中心大；$-I_2\in Z(SL_2(\mathbb R))$（[G-64](#g-64)）。
- $\operatorname{Hom}(\mathbb Q,\mathbb Z)=0$：$\mathbb Q$ 的可除性使到 $\mathbb Z$ 的同态全为零（[G-50](#patch-g-50) 补丁、[G-62](#g-62)）。

---

## <a id="skip"></a>3. SKIP

- [题 (8)(a)](hw01-stepwise.md#p-8)：§0 定义级事实（子群之交是子群），是子群判别法的直接验证。
- [题 (8)(b)](hw01-stepwise.md#p-8)：[G-30](hw02-diff.md#patch-g-30) 的 v0.5 补丁已覆盖（$H\cup K$ 是子群 $\iff$ 一个包含另一个），证明相同。
- [题 (9)](hw01-stepwise.md#p-9)：[F-09](../foundations.md#f-09)（$N_G(H)$ 是子群）与 [F-02](../foundations.md#f-02)（$gHg^{-1}\le G$）已覆盖；对任意子集 $X$ 的推广证明逐字相同（§0 已按子集定义 $N_G(X)$、$C_G(X)$），$C_G(X)\subseteq N_G(X)$ 是定义的直接验证。题中"$C_G(X)$ 是子群"作为工具用于 [G-63](#g-63) 第 7 步（$Z(G)=C_G(G)$ 是子群）。

---

## <a id="topics"></a>4. 专题小结

### <a id="topic-t"></a>专题 T：映射的单射、满射与逆映射

- **方法模板：**
  1. 证单射：设两个像相等，推出原像相等；或者给出左逆。
  2. 证满射：任取目标中的元素，构造原像；或者给出右逆。
  3. 证双射：同时给出两侧的逆（$g\circ f=\mathrm{id}$ 且 $f\circ g=\mathrm{id}$），或者证 $f\circ f=\mathrm{id}$；有限集、有限维时只需证一侧（专题 U）。
  4. 复合：单看先作用的，满看后作用的（$g\circ f$ 单 ⇒ $f$ 单；$g\circ f$ 满 ⇒ $g$ 满）。
- **易错点：**
  - 单侧逆推不出另一侧（$\mathbb N$ 上的 $s,p$）。
  - "单 ⇒ 有左逆"要求 $A\neq\varnothing$；"满 ⇒ 有右逆"在无限时要用选择公理。
  - 由 $g\circ f$ 是双射只能推出 $f$ 单、$g$ 满。
- **对应卡片：** [G-59](#g-59)、[G-61(iii)](#g-61)。
- **例题：** [题 (1)](hw01-stepwise.md#p-1)；[补充题 S1](hw01-stepwise.md#p-s1)；[题 (6)](hw01-stepwise.md#p-6)（$x\mapsto x^{-1}$ 满足 $f\circ f=\mathrm{id}$）、[题 (7)](hw01-stepwise.md#p-7)（$f_c\circ f_{1/c}=\mathrm{id}$）。

### <a id="topic-u"></a>专题 U：有限性下的"单 ⇔ 满"

- **方法模板：**
  1. 有限集：比较 $\lvert f(A)\rvert$ 与 $\lvert A\rvert$（抽屉原理）。
  2. 有限维：秩–零度 $\dim\ker+\dim\operatorname{Im}=\dim V$。
  3. 应用模板"消去律 ⇒ $x\mapsto ax$ 单 ⇒（有限）满 ⇒ $ax=b$ 可解"：有限消去半群是群；有限整环是域；有限非空子集对乘法封闭即子群；$AB=I_n\Rightarrow BA=I_n$。
- **无限时的反例：**

| 情形 | 单而不满 | 满而不单 |
|---|---|---|
| 无限集 $\mathbb N$ | $n\mapsto n+1$ | $n\mapsto\max(n-1,0)$ |
| 无限维 $k[x]$ | 乘以 $x$；积分 $\mathcal J$ | 求导 $\mathcal D$ |
| 加法群 $\mathbb Z$ | $x\mapsto2x$ | — |

- **易错点：**
  - 有限性只用一次，要指出用在哪一步。
  - 两边的元素个数（维数）必须相等。
  - 消去半群的结论要两侧消去（右零半群只有左消去）。
- **对应卡片：** [G-60](#g-60)、[G-58](hw07-diff.md#g-58)、[G-59](#g-59)。
- **例题：** [题 (2)](hw01-stepwise.md#p-2)、[题 (3)](hw01-stepwise.md#p-3)；[补充题 S2](hw01-stepwise.md#p-s2)、[S3](hw01-stepwise.md#p-s3)；[hw07 (9)](hw07-stepwise.md#p-9)（有限交换含幺环中非零元要么是单位、要么是零因子）。

### <a id="topic-v"></a>专题 V：剩余类的运算与单位群

- **方法模板：**
  1. 在剩余类上定义运算，先验证良定：把 $ab-a'b'$ 写成 $n$ 的倍数的组合。
  2. 结合律、交换律、单位元从 $\mathbb Z$ 继承。
  3. 判可逆：$\gcd(a,n)=1$；求逆用扩展 Euclid 算法。
  4. 解 $[a]x=[b]$：$d=\gcd(a,n)$，$d\mid b$ 时恰有 $d$ 个解 $[x_0+t\frac nd]$（$0\le t<d$）。
  5. 全体可逆元成群：幺半群的单位群（[G-61](#g-61)），$\lvert U(\mathbb Z_n)\rvert=\varphi(n)$。
- **易错点：**
  - 不验证良定就使用运算。
  - $(xy)^{-1}=y^{-1}x^{-1}$：交换时顺序无所谓，但一般证明要按这个顺序写。
  - $n=1$：幺半群语境下 $U(\mathbb Z_1)$ 是平凡群；环论语境下不谈单位（C.11、C.12）。代表范围 $1\le a<n$ 只适用于 $n\ge2$。
- **对应卡片：** [G-61](#g-61)、[G-57](#patch-g-57)（v0.9 补丁）、[G-41](hw03-diff.md#g-41)（$\operatorname{Aut}(\mathbb Z_n)\cong U(n)$）、[F-27](../foundations.md#f-27)。
- **例题：** [题 (4)](hw01-stepwise.md#p-4)；[补充题 S4](hw01-stepwise.md#p-s4)；[hw03 (S4)](hw03-stepwise.md#p-s4)（$\operatorname{Aut}(\mathbb Z_n)\cong U(n)$）、[hw07 (8)](hw07-stepwise.md#p-8)（$\mathbb Z_{36}$ 的单位与零因子）。

### <a id="topic-w"></a>专题 W：证同构与证不同构；求自同构群

- **方法模板：**
  1. 证同构：写映射 → 验证保持运算 → 验证单、满（或写出逆映射）。加法群到乘法群常用 $\exp$、$\ln$。
  2. 证不同构：比较不变量（基数、交换性、各阶元个数、2 阶元、"每个元素是平方 / 能被 $n$ 整除"）；或设出任意同构推出矛盾。
  3. 求 $\operatorname{Aut}$：自同构由"生成元"的像决定——$\mathbb Z$、$\mathbb Z_n$ 看 $f(1)$；$\mathbb Q$ 用 $q\,f(\frac pq)=p\,f(1)$；再要求是双射。
- **结果表：**

| 群 | 自同构 | $\operatorname{Aut}$ |
|---|---|---|
| $(\mathbb Z,+)$ | $x\mapsto\pm x$ | $C_2$ |
| $(\mathbb Z_n,+)$（$n\ge2$） | $x\mapsto ax$，$\gcd(a,n)=1$ | $U(n)$ |
| $(\mathbb Q,+)$ | $x\mapsto cx$，$c\neq0$ | $\mathbb Q^\times$ |

- **易错点：**
  - 加法与乘法记号的对照（$nx\leftrightarrow x^n$，$0\leftrightarrow1$，$-x\leftrightarrow x^{-1}$）。
  - 群自同构不要求 $f(1)=1$。
  - "某个映射不是同构"不等于"不同构"。
  - $(\mathbb R,+)$ 的加法自同构不能由 $\mathbb Q$ 的论证直接推出都是 $x\mapsto cx$。
- **对应卡片：** [G-62](#g-62)、[G-50](#patch-g-50)（v0.9 补丁）、[G-41](hw03-diff.md#g-41)、[F-15](../foundations.md#f-15)、[F-26](../foundations.md#f-26)。
- **例题：** [题 (5)](hw01-stepwise.md#p-5)、[题 (7)](hw01-stepwise.md#p-7)；[补充题 S5](hw01-stepwise.md#p-s5)；[hw03 (S1)](hw03-stepwise.md#p-s1)（$\mathbb R^*/\{\pm1\}\cong\mathbb R_{>0}$ 等）。

### <a id="topic-x"></a>专题 X：交换性的刻画

- **方法模板：**
  1. 把"某映射是同态"写成元素等式，再用消去律化成 $ab=ba$。
  2. 常用等价条件：$x\mapsto x^{-1}$ 是同态；$x\mapsto x^2$ 是同态；$(ab)^2=a^2b^2$；$(ab)^{-1}=a^{-1}b^{-1}$。常用充分条件：$x^2=e$ 恒成立（[G-07](../foundations.md#g-07)）；$(ab)^k=a^kb^k$ 对连续三个 $k$ 成立；$G/H$ 循环且 $H\le Z(G)$（[G-04](../foundations.md#g-04)）；$\operatorname{Aut}(G)$ 循环（[G-40](hw03-diff.md#g-40)）。
  3. 指数条件：连续两个指数给出 $b^k\in Z(G)$；连续三个给出 $b^i,b^{i+1}\in Z(G)$，相除得 $b\in Z(G)$。
- **易错点：**
  - 任意群中 $(ab)^{-1}=b^{-1}a^{-1}$，顺序反过来。
  - 取逆映射总是双射，交换性只影响同态性。
  - 连续两个指数不够（指数为 3 的 27 阶非交换群）。
- **对应卡片：** [G-63](#g-63)、[G-07](../foundations.md#g-07)、[G-04](../foundations.md#g-04)、[G-40](hw03-diff.md#g-40)。
- **例题：** [题 (6)](hw01-stepwise.md#p-6)；[补充题 S6](hw01-stepwise.md#p-s6)；[hw03 (S5)](hw03-stepwise.md#p-s5)（$\operatorname{Aut}(G)$ 循环 ⇒ $G$ 交换）。

### <a id="topic-y"></a>专题 Y：子群的运算、中心化子与中心

- **方法模板：**
  1. 证子群：非空且对 $xy^{-1}$ 封闭（或含 $e$、对乘法与逆封闭）；有限非空子集只需对乘法封闭（[G-60(iii)(d)](#g-60)）。
  2. 交是子群；并是子群 $\iff$ 一个包含另一个；积 $AB$ 是子群 $\iff AB=BA$（集合相等）。
  3. $N_G(X)$、$C_G(X)$（$X$ 为任意子集）、$gAg^{-1}$ 都是子群；$C_G(X)\subseteq N_G(X)$；$Z(G)=C_G(G)$。
  4. 求中心：取一批"检验元素"，写出交换条件，比较系数。矩阵群用 $I+E_{ij}$（可逆、行列式为 1）得到数量矩阵，再用行列式或系数环的单位定出 $\lambda$。
- **结果表：**

| 群 | 中心 |
|---|---|
| $GL_n(F)$（$F$ 为域） | $\{\lambda I_n:\lambda\neq0\}$ |
| $SL_n(F)$ | $\{\lambda I_n:\lambda^n=1\}$ |
| $SL_n(\mathbb R)$ | $\{I_n\}$（$n$ 奇），$\{\pm I_n\}$（$n$ 偶） |
| $GL_n(\mathbb Z)$ | $\{\pm I_n\}$ |
| $M_n(F)$（环中心） | $\{\lambda I_n:\lambda\in F\}$ |
| $S_n$（$n\ge3$） | $\{e\}$（[G-25](hw04-diff.md#g-25)） |
| $D_n$（$n\ge3$） | $n$ 奇：$\{e\}$；$n$ 偶：$\{e,r^{n/2}\}$（反例池） |

- **易错点：**
  - $E_{ij}$ 不可逆，不能直接作检验元素。
  - $AB=BA$ 不是逐元交换。
  - 两个真子群盖不住全群，三个可以（$V_4$）。
  - $C_G(X)$ 固定 $X$ 的每个元素，$N_G(X)$ 只保持 $X$ 整体不变。
- **对应卡片：** [G-64](#g-64)、[G-38](#patch-g-38)（v0.9 补丁）、[G-30](hw02-diff.md#patch-g-30)（v0.5 补丁）、[F-09](../foundations.md#f-09)、[F-02](../foundations.md#f-02)、[G-25](hw04-diff.md#g-25)。
- **例题：** [题 (8)](hw01-stepwise.md#p-8)、[题 (9)](hw01-stepwise.md#p-9)、[题 (10)](hw01-stepwise.md#p-10)；[补充题 S7](hw01-stepwise.md#p-s7)；[hw02 (6)](hw02-stepwise.md#p-6)（第二同构定理）、[hw02 (S4)](hw02-stepwise.md#p-s4)（群不是两个真子群之并）、[hw04 (S5)](hw04-stepwise.md#p-s5)（$D_n$ 的共轭类与中心）。

---

## <a id="appendix"></a>附录：17 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw01-stepwise.md`，其中引用的事实见 `foundations.md`。原题 (1)~(10) 的证明以所给解答为底稿。

<a id="app-1"></a>**(1)** (a) 若 $g(f(a_1))=g(f(a_2))$，由 $g$ 单得 $f(a_1)=f(a_2)$，再由 $f$ 单得 $a_1=a_2$。(b) 任取 $c\in C$，有 $b$ 使 $g(b)=c$，有 $a$ 使 $f(a)=b$，于是 $(g\circ f)(a)=c$。(c) 若 $f(a_1)=f(a_2)$，作用 $g$ 得 $(g\circ f)(a_1)=(g\circ f)(a_2)$，由 $g\circ f$ 单得 $a_1=a_2$。(d) 任取 $c\in C$，有 $a$ 使 $g(f(a))=c$，于是 $b=f(a)$ 满足 $g(b)=c$。∎（[G-59](#g-59)）

<a id="app-2"></a>**(2)** 设 $\dim V=d$。线性映射单 $\iff\ker\mathcal A=\{0\}$（若单，$\mathcal A(v)=0=\mathcal A(0)$ 推出 $v=0$；反之 $\mathcal A(u)=\mathcal A(v)\Rightarrow\mathcal A(u-v)=0\Rightarrow u=v$）。由秩–零度定理 $\dim\ker\mathcal A+\dim\operatorname{Im}\mathcal A=d$，所以 $\ker\mathcal A=\{0\}\iff\dim\operatorname{Im}\mathcal A=d\iff\operatorname{Im}\mathcal A=V$（有限维空间中维数等于全空间的子空间就是全空间）。于是单 ⇔ 满，双射即单且满，三者等价；$d=0$ 时论证同样成立。∎（[G-60](#g-60)）

<a id="app-3"></a>**(3)** 记 $\lvert A\rvert=m$，$m=0$ 时空映射既单又满。若 $f$ 单，则 $\lvert f(A)\rvert=m$，而 $f(A)\subseteq A$，有限集的真子集元素个数严格较少，所以 $f(A)=A$。若 $f$ 满而不单，有 $a\neq b$ 使 $f(a)=f(b)$，去掉 $b$ 不减少像集，$f(A)=f(A\setminus\{b\})$，$\lvert f(A)\rvert\le m-1$，与 $f(A)=A$ 矛盾。所以三者等价。∎（[G-60](#g-60)）

<a id="app-4"></a>**(4)** (a) 若 $[a]=[a']$、$[b]=[b']$，则 $ab-a'b'=(a-a')b+a'(b-b')$ 被 $n$ 整除，$[ab]=[a'b']$。(b) 结合律、交换律由整数乘法继承。(c) $[1][a]=[a]=[a][1]$，$(\mathbb Z_n,\cdot)$ 是含幺交换半群。(d) 若 $[a][b]=[1]$，则 $ab-qn=1$，$a,n$ 的公因数整除 1；反之由 Bézout 取 $au+nv=1$，$[a]^{-1}=[u]$（用扩展 Euclid 算法求 $u$；例如模 7 时 $3\cdot5-7\cdot2=1$，$[3]^{-1}=[5]$）。(e) $[1]$ 可逆；$x,y$ 可逆时 $(xy)(y^{-1}x^{-1})=[1]=(y^{-1}x^{-1})(xy)$；$x^{-1}$ 以 $x$ 为逆；结合律继承，所以 $U(\mathbb Z_n)$ 是交换群。$n\ge2$ 时每个剩余类恰有一个代表在 $\{0,\dots,n-1\}$ 中，$[0]$ 不可逆，所以 $U(\mathbb Z_n)=\{[a]:1\le a<n,\ \gcd(a,n)=1\}$，$\lvert U(\mathbb Z_n)\rvert=\varphi(n)$。$n=1$ 时 $\mathbb Z_1=\{[0]\}=\{[1]\}$，在幺半群语境下 $U(\mathbb Z_1)=\{[0]\}$，$\lvert U(\mathbb Z_1)\rvert=1=\varphi(1)$；原题的代表范围 $1\le a<n$ 此时为空，应注明 $n\ge2$，或统一写成 $1\le a\le n$。∎（[G-61](#g-61)、[G-57](#patch-g-57) 的 v0.9 补丁）

<a id="app-5"></a>**(5)** 令 $F(x)=\exp x$，则 $F(x)>0$，$F(x+y)=F(x)F(y)$；$\exp$ 严格递增，所以 $F$ 单；对 $t>0$，$F(\ln t)=t$，所以 $F$ 满。故 $F$ 是同构，逆为 $\ln$；$0$ 对应 $1$，$-x$ 对应 $\exp(x)^{-1}$。∎（[G-62](#g-62)）

<a id="app-6"></a>**(6)** 任意群中 $(ab)^{-1}=b^{-1}a^{-1}$。若 $f$ 是同态，则 $b^{-1}a^{-1}=f(ab)=f(a)f(b)=a^{-1}b^{-1}$，两边取逆得 $ab=ba$。若 $G$ 交换，则 $f(ab)=b^{-1}a^{-1}=a^{-1}b^{-1}=f(a)f(b)$。又 $f(f(a))=a$，$f\circ f=\mathrm{id}_G$，所以 $f$ 在任意群上都是双射且 $f^{-1}=f$；$G$ 交换时 $f$ 是自同构。∎（[G-63](#g-63)）

<a id="app-7"></a>**(7)** 设 $f\in\operatorname{Aut}(\mathbb Z,+)$，$m=f(1)$，则 $f(r)=rm$；$f$ 满，有 $r$ 使 $rm=1$，所以 $m=\pm1$。反之 $f_\pm(r)=\pm r$ 都是以自身为逆的自同构，$\operatorname{Aut}(\mathbb Z,+)=\{f_+,f_-\}\cong C_2$（$f_-\circ f_-=f_+$）。设 $f\in\operatorname{Aut}(\mathbb Q,+)$，$c=f(1)$，则 $f(p)=pc$；对 $x=p/q$（$q>0$），$q\,f(x)=f(p)=pc$，所以 $f(x)=cx$；$f$ 单，所以 $c\neq0$。反之 $f_c(x)=cx$（$c\neq0$）保持加法，$f_{1/c}$ 是它的逆。所以 $\operatorname{Aut}(\mathbb Q,+)=\{f_c:c\in\mathbb Q\setminus\{0\}\}$；$f_c\circ f_d=f_{cd}$，$c\mapsto f_c$ 给出 $\operatorname{Aut}(\mathbb Q,+)\cong(\mathbb Q^\times,\cdot)$。加法群的自同构不要求 $f(1)=1$。∎（[G-50](#patch-g-50) 的 v0.9 补丁）

<a id="app-8"></a>**(8)** (a) $e\in A\cap B$；$x,y\in A\cap B$ 时 $xy^{-1}$ 同时属于 $A$ 与 $B$。(b) 一个包含另一个时并集就是较大的那个子群。反之若两个包含都不成立，取 $a\in A\setminus B$、$b\in B\setminus A$，$ab\in A\cup B$：若 $ab\in A$ 则 $b=a^{-1}(ab)\in A$，若 $ab\in B$ 则 $a=(ab)b^{-1}\in B$，都矛盾。(c) 若 $AB\le G$，则 $AB=(AB)^{-1}=B^{-1}A^{-1}=BA$。若 $AB=BA$，则 $e\in AB$，对 $x=a_1b_1$、$y=a_2b_2$，$(b_1b_2^{-1})a_2^{-1}\in BA=AB$ 可写成 $a_3b_3$，于是 $xy^{-1}=a_1a_3b_3\in AB$。$AB=BA$ 是集合相等，不要求逐元交换：$S_3$ 中 $A_3\langle(1\,2)\rangle=\langle(1\,2)\rangle A_3=S_3$，但 $(1\,2\,3)(1\,2)\neq(1\,2)(1\,2\,3)$。∎（(a)(b) SKIP；[G-38](#patch-g-38) 的 v0.9 补丁）

<a id="app-9"></a>**(9)** $N_G(X)$：$e\in N_G(X)$；$(gh)X(gh)^{-1}=g(hXh^{-1})g^{-1}$ 给出乘法封闭；$gXg^{-1}=X$ 两边用 $g^{-1}$ 共轭得 $g^{-1}Xg=X$。$C_G(X)$：$gxg^{-1}=x\iff gx=xg$；$e\in C_G(X)$；$(gh)x=g(xh)=x(gh)$；由 $gx=xg$ 得 $xg^{-1}=g^{-1}x$。$gAg^{-1}$：$e=geg^{-1}$；$(gag^{-1})(gbg^{-1})^{-1}=g(ab^{-1})g^{-1}$。证明中没有用到 $X$ 是子群；$C_G(X)\subseteq N_G(X)$，$X=\varnothing$ 时二者都是 $G$。∎（SKIP：[F-09](../foundations.md#f-09)、[F-02](../foundations.md#f-02)）

<a id="app-10"></a>**(10)** 结论：$C(GL_n(\mathbb R))=\{\lambda I_n:\lambda\neq0\}$。非零数量矩阵可逆且与一切矩阵交换。反之设 $M$ 在中心中，$n=1$ 时显然，设 $n\ge2$。对 $i\neq j$，$E_{ij}^2=0$，$(I_n+E_{ij})(I_n-E_{ij})=I_n$，所以 $I_n+E_{ij}$ 可逆，$M(I_n+E_{ij})=(I_n+E_{ij})M$ 给出 $ME_{ij}=E_{ij}M$。比较 $(k,l)$ 元：$m_{ki}\delta_{jl}=\delta_{ki}m_{jl}$。取 $l=j$、$k\neq i$ 得 $m_{ki}=0$，所以 $M$ 是对角矩阵；取 $k=i$、$l=j$ 得 $m_{ii}=m_{jj}$，所以 $M=\lambda I_n$，且 $M$ 可逆，$\lambda\neq0$。注意 $E_{ij}$ 本身不可逆，必须先用 $I_n+E_{ij}$。∎（[G-64](#g-64)）

<a id="app-s1"></a>**(S1)** (a) 若 $g\circ f=\mathrm{id}_A$，则 $g\circ f$ 单，所以 $f$ 单。反之取 $a_0\in A$，令 $g$ 把 $f(A)$ 中的点送回唯一原像、其余的点送到 $a_0$，则 $g\circ f=\mathrm{id}_A$。(b) 若 $f\circ h=\mathrm{id}_B$，则 $f\circ h$ 满，所以 $f$ 满。反之从每个原像集中取一个元素 $h(b)$（选择公理），则 $f\circ h=\mathrm{id}_B$。(c) $g=g\circ(f\circ h)=(g\circ f)\circ h=h$；既有左逆又有右逆时 $f$ 既单又满；双射时 $f^{-1}$ 是双边逆。(d) $s(n)=n+1$，$p(n)=\max(n-1,0)$：$p\circ s=\mathrm{id}$，$s(p(0))=1\neq0$。∎（[G-59](#g-59)、[G-61](#g-61)）

<a id="app-s2"></a>**(S2)** 记 $\mathcal A,\mathcal B$ 为 $A,B$ 给出的线性变换，$\mathcal A\mathcal B=\mathrm{id}$。由[题 (1)(c)](hw01-stepwise.md#p-1)，$\mathcal B$ 单；由[题 (2)](hw01-stepwise.md#p-2)，$\mathcal B$ 是双射；于是 $\mathcal A=\mathcal B^{-1}$，$\mathcal B\mathcal A=\mathrm{id}$，即 $BA=I_n$。（另证：$\det A\det B=1$，$B$ 可逆，$A=B^{-1}$。）无限维反例：$k[x]$ 上求导 $\mathcal D$ 与 $\mathcal J:x^m\mapsto\frac{x^{m+1}}{m+1}$，$\mathcal D\mathcal J=\mathrm{id}$，而 $\mathcal J\mathcal D(1)=0$。∎（[G-60](#g-60)）

<a id="app-s3"></a>**(S3)** 取 $a\in S$。$x\mapsto ax$ 单（左消去），由[题 (3)](hw01-stepwise.md#p-3) 是满射，有 $e$ 使 $ae=a$。由 $a(ex)=ax$ 得 $ex=x$；由 $(xe)x=x(ex)=xx$ 得 $xe=x$，$e$ 是单位元。对任意 $x$，有 $y$ 使 $xy=e$；由 $(yx)y=y(xy)=y=ey$ 得 $yx=e$。所以 $S$ 是群。有限性不能删：$(\mathbb Z_{>0},+)$ 没有单位元；$(\mathbb Z_{>0},\cdot)$ 中 $2$ 不可逆。由此也得：有限整环的非零元在乘法下成群，所以有限整环是域。∎（[G-60](#g-60)）

<a id="app-s4"></a>**(S4)** 若 $[a][x_0]=[b]$，则 $b=ax_0-qn$ 被 $d$ 整除。反之 $au+nv=d$、$b=db'$ 给出解 $[ub']$。$[x]$ 是解 $\iff n\mid a(x-x_0)\iff\frac nd\mid\frac ad(x-x_0)\iff\frac nd\mid x-x_0$（$\gcd(\frac ad,\frac nd)=1$），所以解为 $[x_0+t\frac nd]$，$0\le t<d$，恰有 $d$ 个。$26=2\cdot11+4$，$11=2\cdot4+3$，$4=3+1$，回代得 $1=3\cdot26-7\cdot11$，所以 $[11]^{-1}=[-7]=[19]$。$\mathbb Z_{10}$ 中 $d=\gcd(6,10)=2\mid4$；$6\cdot2-10=2$ 给出 $x_0=4$，解为 $[4]$、$[9]$。∎（[G-57](#patch-g-57) 的 v0.9 补丁、[G-61](#g-61)）

<a id="app-s5"></a>**(S5)** (a) 若 $\phi:(\mathbb Q,+)\to(\mathbb Q_{>0},\cdot)$ 是同构，取 $\phi(x)=2$，则 $2=\phi(\frac x2)^2$，$\sqrt2\in\mathbb Q$，矛盾。(b) $-1\in\mathbb R^*$ 是 2 阶元，$(\mathbb R,+)$ 中 $2y=0\Rightarrow y=0$，没有 2 阶元；同构保持阶。(c) 对同态 $f:\mathbb Q\to\mathbb Z$ 与正整数 $k$，$f(x)=k\,f(\frac xk)$，所以 $f(x)$ 被一切正整数整除，$f(x)=0$；零同态不是满射，所以 $(\mathbb Q,+)\not\cong(\mathbb Z,+)$。∎（[G-62](#g-62)、[G-50](#patch-g-50) 的 v0.9 补丁）

<a id="app-s6"></a>**(S6)** (a) "$x\mapsto x^2$ 是同态"就是"$(ab)^2=a^2b^2$"。交换时 $(ab)^2=a(ba)b=a^2b^2$；反之 $abab=aabb$ 消去得 $ba=ab$。(b) 若 $(ab)^k=a^kb^k$、$(ab)^{k+1}=a^{k+1}b^{k+1}$，则 $a^{k+1}b^{k+1}=a^kb^kab$，消去得 $ab^k=b^ka$。对 $k=i$、$i+1$ 得 $ab^i=b^ia$、$ab^{i+1}=b^{i+1}a$，于是 $(ab)b^i=ab^{i+1}=b^{i+1}a=b(ab^i)=(ba)b^i$，消去得 $ab=ba$。∎（[G-63](#g-63)）

<a id="app-s7"></a>**(S7)** 结论：$C(SL_n(\mathbb R))=\{\lambda I_n:\lambda^n=1\}$，$n$ 奇时为 $\{I_n\}$，$n$ 偶时为 $\{\pm I_n\}$。$\lambda^n=1$ 时 $\lambda I_n\in SL_n(\mathbb R)$ 且与一切矩阵交换。反之 $n\ge2$ 时 $I_n+E_{ij}$（$i\neq j$）的行列式为 1，属于 $SL_n(\mathbb R)$，与[题 (10)](hw01-stepwise.md#p-10) 相同的计算给出中心元 $M=\lambda I_n$，$\det M=\lambda^n=1$；实数中 $\lambda^n=1$ 推出 $\lvert\lambda\rvert=1$，$\lambda=\pm1$，$n$ 奇时只有 $\lambda=1$。$n=1$ 时 $SL_1(\mathbb R)=\{1\}$。∎（[G-64](#g-64)）
