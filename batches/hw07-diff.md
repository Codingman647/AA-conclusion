# 第七次作业 · 中层引理 Diff（对 v0.7：G-01~G-49）

> 输入：《抽象代数第七次作业》(2026-11-19)，原题 9 道（多小问，全部是环论）；另补经典题 7 道（S1~S7，题面见下，按专题分组）。只有题目、没有解答，所以先给出严谨证明（见附录），再从中提取引理。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×9（G-50~G-58，新开环论四节）｜PATCH ×4（G-30、G-36、G-41、常驻反例池）｜SKIP 1 项（(5)(a)）｜专题 6 个（N~S，见 §4）。
> 每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。依据中的 F-xx（本批新增 F-37~F-43；§0 新增"环论"一项）以及部分 G-xx 的证明见 `foundations.md`；其余 G-xx 的证明见各卡片所在的批次。
> 本批是第一批环论。环论约定见 `conventions.md` C.11：环不要求含幺；环同态不要求保幺（$f(1)=1$）；零因子指非零元；"理想"指双边理想；素理想、极大理想都是真理想。
> 编号说明：第七次作业在第八次作业（v0.7，G-44~G-49、F-30~F-36、专题 J~M）之后并入引理库，所以本批记为 v0.8，卡片为 G-50~G-58，基础事实为 F-37~F-43，专题为 N~S。

## <a id="supplement"></a>补充题（经典题，非作业原题）

按专题分组：每组先列出属于该专题的原题，再写出补充题的完整题面。本批专题为 N~S，接第八次作业的 J~M。

- **专题 N　构造环与识别环同构**（原题：[题 (1)](hw07-stepwise.md#p-1)[(2)](hw07-stepwise.md#p-2)[(3)](hw07-stepwise.md#p-3)）
  - **(S1)** (a) 证明 $\operatorname{End}(\mathbb Z_n)\cong\mathbb Z_n$（环同构），并由此说明 $\operatorname{End}(\mathbb Z_n)$ 的单位群为 $\operatorname{Aut}(\mathbb Z_n)\cong U(n)$。(b) 证明 $\operatorname{End}(\mathbb Z\oplus\mathbb Z)\cong M_2(\mathbb Z)$（环同构），从而自同态环可以不交换。
  - **(S2)** 对 $a=a_0+a_1i+a_2j+a_3k\in\mathbb H$，令 $\bar a=a_0-a_1i-a_2j-a_3k$，$N(a)=a_0^2+a_1^2+a_2^2+a_3^2$。证明：(a) $a\bar a=\bar aa=N(a)$，$\overline{ab}=\bar b\bar a$，$N(ab)=N(a)N(b)$，并由此写出 Euler 四平方恒等式；(b) 映射 $\phi:a\mapsto\begin{pmatrix}a_0+a_1\mathrm i&a_2+a_3\mathrm i\\-a_2+a_3\mathrm i&a_0-a_1\mathrm i\end{pmatrix}$（$\mathrm i$ 为复数单位）是 $\mathbb H$ 到 $M_2(\mathbb C)$ 的单的环同态，且 $N(a)=\det\phi(a)$；(c) 方程 $x^2=-1$ 在 $\mathbb H$ 中的解恰为 $b_1i+b_2j+b_3k$（$b_1^2+b_2^2+b_3^2=1$），因而有无穷多个。
- **专题 O　理想的判别与运算**（原题：[题 (4)](hw07-stepwise.md#p-4)）
  - **(S3)** 设 $I,J$ 是环 $R$ 的理想，$I+J=\{x+y:x\in I,\ y\in J\}$，$IJ$ 为一切有限和 $\sum_kx_ky_k$（$x_k\in I$，$y_k\in J$）组成的集合。证明：(a) $I+J$ 与 $IJ$ 都是 $R$ 的理想，$I+J$ 是包含 $I\cup J$ 的最小理想，且 $IJ\subseteq I\cap J$；(b) 若 $R$ 是交换含幺环且 $I+J=R$，则 $IJ=I\cap J$；(c) 在 $\mathbb Z$ 中，对正整数 $m,n$ 有 $(m)+(n)=(\gcd(m,n))$，$(m)\cap(n)=(\operatorname{lcm}(m,n))$，$(m)(n)=(mn)$；并举例说明 $IJ\neq I\cap J$ 可能发生。
- **专题 P　单环**（原题：[题 (5)](hw07-stepwise.md#p-5)）
  - **(S4)** (a) 设 $R$ 是交换含幺环，$1\neq0$。证明：$R$ 是域当且仅当 $R$ 的理想只有 $\{0\}$ 与 $R$。(b) 设 $R$ 是含幺环，$n\ge1$。证明 $M_n(R)$ 的理想恰为 $M_n(I)$（全部元素属于 $I$ 的矩阵），$I$ 取遍 $R$ 的理想，且不同的 $I$ 给出不同的理想；由此求 $M_n(\mathbb Z)$ 的全部理想。(c) 证明 $L=\{A\in M_2(\mathbb R):A$ 的第二列为 $0\}$ 是 $M_2(\mathbb R)$ 的非平凡左理想，但不是右理想；并说明 (a) 中"交换"不能删去。
- **专题 Q　求全部环同态**（原题：[题 (6)](hw07-stepwise.md#p-6)）
  - **(S5)** (a) 证明：$\mathbb Z_m$ 到 $\mathbb Z_n$ 的环同态恰为 $f_e:k\mapsto ke$，其中 $e\in\mathbb Z_n$ 满足 $e^2=e$ 且 $me=0$；$\ker f_e$ 是 $\mathbb Z_m$ 中由 $n/\gcd(n,e)$ 生成的理想；保幺的环同态存在当且仅当 $n\mid m$。(b) 求 $\mathbb Z_6$ 到 $\mathbb Z_6$ 的全部环同态及其核。(c) 证明 $\mathbb Z$ 到 $\mathbb Z_n$ 的环同态与 $\mathbb Z_n$ 的幂等元一一对应；若 $n\ge2$ 恰有 $r$ 个不同的素因子，则共有 $2^r$ 个。(d) 求 $\mathbb Z[i]$ 到 $\mathbb Z_5$ 的全部环同态。
- **专题 R　理想对应、素理想与极大理想**（原题：[题 (7)](hw07-stepwise.md#p-7)[(8)](hw07-stepwise.md#p-8)）
  - **(S6)** 设 $R$ 是交换含幺环，$I$ 是 $R$ 的理想。证明：(a) $R/I$ 是整环当且仅当 $I$ 是素理想；$R/I$ 是域当且仅当 $I$ 是极大理想；因此极大理想都是素理想。(b) 求 $\mathbb Z$ 的全部素理想和极大理想。(c) 在 $\mathbb Z[x]$ 中，$(x)$ 是素理想但不是极大理想；$(2,x)$ 是极大理想但不是主理想。
- **专题 S　零因子、单位与有限环**（原题：[题 (9)](hw07-stepwise.md#p-9)；[题 (8)](hw07-stepwise.md#p-8) 的前半）
  - **(S7)** (a) 证明：有限整环是域。(b) 设 $R$ 是有限交换含幺环，证明 $R$ 的素理想都是极大理想。(c) 设 $n\ge2$。证明：在 $\mathbb Z_n$ 中，$a$ 是单位 $\iff\gcd(a,n)=1$；非零元 $a$ 是零因子 $\iff\gcd(a,n)>1$；$a$ 是幂零元 $\iff n$ 的每个素因子都整除 $a$。并求 $\mathbb Z_{36}$ 的全部幂零元。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | $f(k)=kf(1)$，所以 $f\mapsto f(1)$ 是双射；它保持加法，把复合变成乘法 | 先确认 $\operatorname{End}(A)$ 是环（左分配律要用"$f$ 是同态"）；复合对应乘法靠 $f(g(1))=g(1)f(1)$ | ADD [G-50](#g-50) |
| <a id="tbl-2"></a>(2) | 乘法表；乘法是表的双线性延拓；基元 $\pm1,\pm i,\pm j,\pm k$ 恰为 $Q_8$ ⇒ 结合律；$a\bar a=N(a)$ ⇒ 逆元 | 结合律不能省；非交换要给出具体的 $ij\neq ji$ | ADD [G-52](#g-52) |
| <a id="tbl-3"></a>(3) | 子环判别；$a+bi\mapsto M(a,b)$ 是双射，保持加法与乘法 | 保乘法要真算：$M(a,b)M(c,d)=M(ac-bd,ad+bc)$ | ADD [G-51](#g-51) |
| <a id="tbl-4"></a>(4) | (a)(c) 理想判别法逐条验证；(b) 取 $x\in I\setminus J$、$y\in J\setminus I$，看 $x+y$ | (c) 任意两个理想含于链中同一个理想；(b) 就是加法群上"两个子群之并" | ADD [G-53](#g-53)；(b) PATCH [G-30](hw04-diff.md#g-30) |
| <a id="tbl-5"></a>(5) | (a) 非零元是单位；(b) $E_{pi}AE_{jq}=a_{ij}E_{pq}$，乘 $a_{ij}^{-1}$，求和得 $I_n$ | 要乘 $a_{ij}^{-1}$，系数环中非零元必须可逆 | ADD [G-54](#g-54)；(a) SKIP |
| <a id="tbl-6"></a>(6) | 先按群同态得 $k\mapsto kb$（$3\mid b$），再要 $b^2=b$：$b=0,9$ | $f(1)$ 必须幂等；本库不要求保幺；核在 $\mathbb Z_{12}$ 中 | ADD [G-55](#g-55)；PATCH [G-41](hw03-diff.md#g-41) |
| <a id="tbl-7"></a>(7) | $K\subseteq J\Rightarrow f^{-1}(f(J))=J$；用满射把 $S$ 中元素提升到 $R$ | "满"与"$J\supseteq\ker f$"缺一不可；逆命题反例 $(2,x)\subseteq\mathbb Z[x]$ | ADD [G-56](#g-56) |
| <a id="tbl-8"></a>(8) | 按 $\gcd(a,36)$ 分出单位与零因子；理想为 $\langle d\rangle$（$d\mid36$）；$\langle d\rangle$ 素（极大）$\iff d$ 为素数 | $\mathbb Z_n$ 的加法子群都是理想；0 不算零因子 | ADD [G-57](#g-57)；PATCH [G-36](hw02-diff.md#g-36) |
| <a id="tbl-9"></a>(9) | $x\mapsto ax$ 单 ⇒ 满 ⇒ $a$ 可逆；不单 ⇒ $a(x-y)=0$ | 有限性只用在"单 ⇒ 满"；单位不是零因子 | ADD [G-58](#g-58) |
| <a id="tbl-s1"></a>(S1) | $f\mapsto f(1)$；$f\mapsto$ 以 $f(e_i)$ 为列的矩阵 | 复合对应矩阵乘法；单位对应自同构 | 并入 [G-50](#g-50) |
| <a id="tbl-s2"></a>(S2) | 共轭在基元上反序，再用双线性；$\phi$ 在基元上保持乘法，再用双线性 | 矩阵实现不依赖 $\mathbb H$ 的结合律，可作[题 (2)](hw07-stepwise.md#p-2) 的另证 | 并入 [G-52](#g-52)、[G-51](#g-51) |
| <a id="tbl-s3"></a>(S3) | 理想判别法；$1=x_0+y_0$ 给出 $z=x_0z+zy_0$ | $IJ$ 是有限和之集；(b) 要交换含幺 | 并入 [G-53](#g-53) |
| <a id="tbl-s4"></a>(S4) | $aR=R$；$I=\{a:aE_{11}\in\mathcal A\}$；左乘按列进行 | 非交换时单环不一定是除环 | 并入 [G-54](#g-54) |
| <a id="tbl-s5"></a>(S5) | $e=f(1)$ 幂等且 $me=0$；中国剩余定理数幂等元；$f(i)^2=-1$ | 目标为整环时 $e\in\{0,1\}$ | 并入 [G-55](#g-55) |
| <a id="tbl-s6"></a>(S6) | 对 $\pi:R\to R/I$ 用[题 (7)](hw07-stepwise.md#p-7)；用 $\varepsilon$、$\psi$ 求商环 | $\{0\}$ 素 $\iff$ 整环；$\{0\}$ 极大 $\iff$ 域 | 并入 [G-56](#g-56) |
| <a id="tbl-s7"></a>(S7) | [题 (9)](hw07-stepwise.md#p-9)；$R/P$ 是有限整环；按 $\gcd$ 与 $\operatorname{rad}(n)$ 分类 | 幂零 ⇒ $n$ 的每个素因子整除 $a$ | 并入 [G-58](#g-58)、[G-57](#g-57) |

---

## 1. ADD

### <a id="g-50"></a>[ADD] G-50 [环的构造 / 自同态环] 交换群的自同态环：$\operatorname{End}(\mathbb Z)\cong\mathbb Z$，$\operatorname{End}(\mathbb Z_n)\cong\mathbb Z_n$，$\operatorname{End}(\mathbb Z^r)\cong M_r(\mathbb Z)$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-50)

<details><summary>被引用于 22 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (S1)](#tbl-s1) · [G-41 补丁](#patch-g-41) · [反例池补丁](#patch-pool) · [专题 N](#topic-n) · [附录 (1)](#app-1) · [附录 (S1)](#app-s1)

**hw07 逐步**：[(1)](hw07-stepwise.md#p-1) · [(S1)](hw07-stepwise.md#p-s1)

**hw01 Diff**：[拆解表 (7)](hw01-diff.md#tbl-7) · [拆解表 (S5)](hw01-diff.md#tbl-s5) · [G-61 卡](hw01-diff.md#g-61) · [G-62 卡](hw01-diff.md#g-62) · [G-63 卡](hw01-diff.md#g-63) · [G-50 补丁](hw01-diff.md#patch-g-50) · [反例池补丁](hw01-diff.md#patch-pool) · [专题 W](hw01-diff.md#topic-w) · [附录 (7)](hw01-diff.md#app-7) · [附录 (S5)](hw01-diff.md#app-s5)

**hw01 逐步**：[(7)](hw01-stepwise.md#p-7) · [(S5)](hw01-stepwise.md#p-s5)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i) 设 $A$ 是交换群。$\operatorname{End}(A)$ 在逐点加法与复合下是含幺环；$A\neq\{0\}$ 时单位群为 $\operatorname{Aut}(A)$（$A=\{0\}$ 时 $\operatorname{End}(A)$ 是零环，按 C.11 不讨论单位）。
  - (ii)（循环群）$A=\mathbb Z$ 或 $\mathbb Z_n$ 时，每个自同态都是"乘以 $f(1)$"：$f(k)=kf(1)$；$\Phi:f\mapsto f(1)$ 是保幺的环同构 $\operatorname{End}(\mathbb Z)\cong\mathbb Z$、$\operatorname{End}(\mathbb Z_n)\cong\mathbb Z_n$。推论：$\operatorname{Aut}(\mathbb Z)=\{\pm\mathrm{id}\}$；$n\ge2$ 时 $\operatorname{Aut}(\mathbb Z_n)\cong U(\mathbb Z_n)=U(n)$（$n=1$ 时 $\mathbb Z_1$ 是零环，$\operatorname{Aut}(\mathbb Z_1)$ 平凡，按 C.11 不写 $U(\mathbb Z_1)$）。
  - (iii)（$\mathbb Z^r$，$r\ge1$）$f\mapsto$ 以 $f(e_1),\dots,f(e_r)$ 为各列的矩阵，是环同构 $\operatorname{End}(\mathbb Z^r)\cong M_r(\mathbb Z)$；$r\ge2$ 时不交换。推论：$\operatorname{Aut}(\mathbb Z^r)$ 对应 $M_r(\mathbb Z)$ 的单位，它们的行列式为 $\pm1$。
- **考场触发信号：** "计算 $\mathbb Z$、$\mathbb Z_n$、$\mathbb Z^r$ 的（全部群同态构成的）自同态环"；"证明 $\operatorname{End}(A)$ 是环，求它的单位"；"自同态环是否交换"。
- **一句话复现锚点：** 自同态由生成元的像决定（[G-41](hw03-diff.md#g-41)）；$f\mapsto f(1)$ 把逐点加法变成加法、把复合变成乘法，关键一行是 $f(g(1))=g(1)f(1)$。

- **详细证明：**

    **(i)**

    1. <a id="g-50-1"></a>$\operatorname{End}(A)$ 是含幺环，$U(\operatorname{End}(A))=\operatorname{Aut}(A)$。
        - 【依据】[F-42](../foundations.md#f-42)。

    **(ii)**

    2. <a id="g-50-2"></a>设 $A=\mathbb Z$ 或 $\mathbb Z_n$，$f\in\operatorname{End}(A)$，则 $f(k)=f(k\cdot1)=kf(1)$；反之对每个 $b\in A$，$\mu_b:k\mapsto kb$ 是良定的自同态（$A=\mathbb Z_n$ 时因为 $nb=0$）。
        - 【依据】[F-26(i)](../foundations.md#f-26)；[G-41(i)(ii)](hw03-diff.md#g-41)。
    3. <a id="g-50-3"></a>$\Phi:f\mapsto f(1)$ 是双射；$\Phi(f+g)=\Phi(f)+\Phi(g)$，$\Phi(f\circ g)=f(g(1))=g(1)f(1)=\Phi(f)\Phi(g)$，$\Phi(\mathrm{id})=1$。
        - 【依据】第 2 步（取 $k=g(1)$；$\mathbb Z_n$ 中 $b$ 的 $c$ 倍等于乘积 $cb$，见 [F-41](../foundations.md#f-41) 第 4 步）；$A$ 的乘法交换。
    4. <a id="g-50-4"></a>环同构把单位一一映成单位，并在单位群上是群同构：$\operatorname{Aut}(\mathbb Z)\leftrightarrow U(\mathbb Z)=\{\pm1\}$，$\operatorname{Aut}(\mathbb Z_n)\leftrightarrow U(\mathbb Z_n)=\{a:\gcd(a,n)=1\}=U(n)$（$n\ge2$，保证 $\mathbb Z_n$ 不是零环）。
        - 【依据】第 1、3 步；[F-40(vii)](../foundations.md#f-40)（对 $\Phi$、$\Phi^{-1}$ 使用）；§0（$\mathbb Z$ 的单位只有 $\pm1$）；[G-57(i)](#g-57)（$\mathbb Z_n$ 的单位）。

    **(iii)**

    5. <a id="g-50-5"></a>记 $e_1,\dots,e_r$ 为 $\mathbb Z^r$ 的标准基（列向量）。对 $f\in\operatorname{End}(\mathbb Z^r)$，令 $M(f)$ 为以 $f(e_1),\dots,f(e_r)$ 为各列的矩阵，则 $f(v)=M(f)v$；反之每个 $M\in M_r(\mathbb Z)$ 给出自同态 $v\mapsto Mv$，它在 $e_i$ 上的值是 $M$ 的第 $i$ 列。所以 $f\mapsto M(f)$ 是双射。
        - 【依据】$v=\sum_ix_ie_i$，$f(v)=\sum_ix_if(e_i)$（[F-26(i)](../foundations.md#f-26)）；§0 线性代数（$v\mapsto Mv$ 是加法自同态）。
    6. $M(f+g)=M(f)+M(g)$，$M(f\circ g)=M(f)M(g)$，$M(\mathrm{id})=I_r$，所以 $\operatorname{End}(\mathbb Z^r)\cong M_r(\mathbb Z)$。$r\ge2$ 时 $E_{12}E_{21}=E_{11}\neq E_{22}=E_{21}E_{12}$，不交换。
        - 【依据】第 5 步（矩阵由它在 $e_i$ 上的值决定）；矩阵乘法的结合律；§0（矩阵单位的乘法）。
    7. 若 $M$ 是 $M_r(\mathbb Z)$ 的单位，则 $\det M\cdot\det M^{-1}=\det I_r=1$，两个整数之积为 1，所以 $\det M=\pm1$。
        - 【依据】行列式乘法性（§0）；§0（$\mathbb Z$ 的单位只有 $\pm1$）。

- **隐藏胶水与易错点：**
  - ① 先确认 $\operatorname{End}(A)$ 是环：左分配律 $f\circ(g+h)=f\circ g+f\circ h$ 要用"$f$ 是同态"，右分配律只用逐点加法（[F-42](../foundations.md#f-42)）；逐点加法封闭要用 $A$ 交换。
  - ② $\operatorname{End}(A)$ 的乘法是复合，$\Phi(f\circ g)=f(g(1))$；它能写成 $g(1)f(1)$，是因为 $f$ 就是"乘以 $f(1)$"。
  - ③ 群同态与环同态要分清：$\mathbb Z\to\mathbb Z$ 的群同态有无穷多个（$k\mapsto mk$），它们组成环 $\operatorname{End}(\mathbb Z)$；而 $\mathbb Z\to\mathbb Z$ 的环同态只有 $0$ 与 $\mathrm{id}$（[G-55(ii)](#g-55)）。
  - ④ 交换群的自同态环一般不交换；$A$ 循环时交换只是特殊情况。
- **条件边界与典型反例：**
  - 删"$A$ 交换"：在 $S_3$ 上，$\mathrm{id}+\mathrm{id}$ 应为 $x\mapsto x^2$，但它不是同态（$(12)^2(13)^2=e$，而 $\big((12)(13)\big)^2=(1\,3\,2)^2\neq e$），逐点运算不封闭。
  - $\operatorname{End}(\mathbb Z\oplus\mathbb Z)\cong M_2(\mathbb Z)$ 不交换。
- **来源溯源：** [题 (1)](hw07-stepwise.md#p-1)；[补充题 S1](hw07-stepwise.md#p-s1)。

### <a id="g-51"></a>[ADD] G-51 [环的构造 / 同构] 子环判别、搬运原理与矩阵实现：$\mathbb C\cong\Big\{\begin{pmatrix}a&b\\-b&a\end{pmatrix}\Big\}$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-51)

<details><summary>被引用于 12 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (3)](#tbl-3) · [拆解表 (S2)](#tbl-s2) · [G-52 卡 第 11 步](#g-52-11) · [反例池补丁](#patch-pool) · [专题 N](#topic-n) · [附录 (2)](#app-2) · [附录 (3)](#app-3) · [附录 (S2)](#app-s2)

**hw07 逐步**：[(2)](hw07-stepwise.md#p-2) · [(3)](hw07-stepwise.md#p-3) · [(S2)](hw07-stepwise.md#p-s2)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i)（子环判别）环 $S$ 的非空子集 $R$ 若对减法、乘法封闭，则 $R$ 在继承的运算下是环；$S$ 交换时 $R$ 交换；$1_S\in R$ 时 $R$ 含幺。
  - (ii)（搬运原理）设 $(R,+)$ 是交换群，$R$ 上另有一个乘法，$S$ 是环，$\phi:R\to S$ 是保持加法的单射，且 $\phi(ab)=\phi(a)\phi(b)$。则 $\phi(R)$ 是 $S$ 的子环，$R$ 在这两个运算下是环，且 $\phi:R\to\phi(R)$ 是环同构。
  - (iii)（复数的矩阵模型）$R_{\mathbb C}=\{M(a,b):a,b\in\mathbb R\}$，$M(a,b)=\begin{pmatrix}a&b\\-b&a\end{pmatrix}$，是 $M_2(\mathbb R)$ 的交换含幺子环；$a+bi\mapsto M(a,b)$ 是环同构 $\mathbb C\cong R_{\mathbb C}$；在这个同构下 $\lvert z\rvert^2=\det$，$\bar z$ 对应转置。
  - (iv)（四元数的矩阵模型）$\mathbb H\cong\Big\{\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}:z,w\in\mathbb C\Big\}\subseteq M_2(\mathbb C)$，$N(a)=\det$（见 [G-52(v)](#g-52)）。
- **考场触发信号：** "证明某个矩阵集合在矩阵的加法和乘法下构成环（域），并与 $\mathbb C$（或别的环）同构"；"直接验证结合律太繁"；"给出某个环的矩阵表示"。
- **一句话复现锚点：** 子环只需验证减法、乘法封闭；同构 = 双射 + 保加法 + 保乘法，乘法要真算：$M(a,b)M(c,d)=M(ac-bd,ad+bc)$ 正是 $(a+bi)(c+di)$。

- **详细证明：**

    **(i)**

    1. $R$ 非空且对减法封闭，所以 $(R,+)$ 是 $(S,+)$ 的子群，是交换群；$R$ 对乘法封闭，而结合律、分配律对 $S$ 中一切元素成立，所以对 $R$ 中元素成立。$S$ 交换则 $R$ 交换；$1_S\in R$ 时它是 $R$ 的单位元。
        - 【依据】子群判别法；子环判别法（§0）。

    **(ii)**

    2. <a id="g-51-2"></a>$\phi(a)-\phi(b)=\phi(a-b)$，$\phi(a)\phi(b)=\phi(ab)$，所以 $\phi(R)$ 对减法、乘法封闭，是 $S$ 的子环。
        - 【依据】[F-26(i)](../foundations.md#f-26)（加法群同态保持负元）；第 1 步。
    3. 对 $a,b,c\in R$：$\phi\big((ab)c\big)=\phi(a)\phi(b)\phi(c)=\phi\big(a(bc)\big)$，$\phi$ 单，所以 $(ab)c=a(bc)$；同样 $\phi\big(a(b+c)\big)=\phi(ab+ac)$ 给出分配律。所以 $R$ 是环，$\phi:R\to\phi(R)$ 是保持运算的双射，即环同构。
        - 【依据】第 2 步；$S$ 中的结合律、分配律；单射的定义。

    **(iii)**

    4. $M(a,b)-M(c,d)=M(a-c,b-d)$，$M(a,b)M(c,d)=M(ac-bd,ad+bc)=M(c,d)M(a,b)$，$I_2=M(1,0)$，所以 $R_{\mathbb C}$ 是交换含幺子环。
        - 【依据】直接计算；第 1 步。
    5. $\varphi(a+bi)=M(a,b)$ 是双射，保持加法；由 $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$ 与第 4 步，保持乘法；所以是环同构。$\det M(a,b)=a^2+b^2=\lvert a+bi\rvert^2$，$M(a,-b)=M(a,b)^T$。
        - 【依据】复数的表示唯一（§0）；直接计算。

    **(iv)**

    6. <a id="g-51-6"></a>见 [G-52(v)](#g-52)。
        - 【依据】[G-52(v)](#g-52)。

- **隐藏胶水与易错点：**
  - ① 子环不必含原环的单位元；要说"含幺子环"，需要单独验证 $I_2\in R$。
  - ② 证同构必须验证保持乘法，只有"保加法 + 双射"不够：$a+bi\mapsto M(b,a)$ 保持加法且是双射，但 $M(0,1)^2=M(-1,0)\neq M(0,1)$，它把 $1=1\cdot1$ 送到非幂等元，不保持乘法。
  - ③ 搬运原理中单射不可少：否则只能在 $\phi(R)$ 中得到等式，搬不回 $R$。
  - ④ 矩阵形状对乘法封闭还不够，同构类型要看结构：见下面的反例。
- **条件边界与典型反例：**
  - $\Big\{\begin{pmatrix}a&b\\b&a\end{pmatrix}\Big\}$ 是交换含幺子环，但 $\begin{pmatrix}1&1\\1&1\end{pmatrix}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}=0$ 有零因子；它同构于 $\mathbb R\times\mathbb R$，不同构于 $\mathbb C$。
  - $\Big\{\begin{pmatrix}a&b\\0&a\end{pmatrix}\Big\}$ 是交换含幺子环，含非零幂零元 $E_{12}$，也不同构于 $\mathbb C$。
  - $2\mathbb Z$ 是 $\mathbb Z$ 的子环，但没有单位元。
- **来源溯源：** [题 (3)](hw07-stepwise.md#p-3)；[补充题 S2](hw07-stepwise.md#p-s2)(b)；[题 (2)](hw07-stepwise.md#p-2) 的另证。

### <a id="g-52"></a>[ADD] G-52 [除环] 四元数除环 $\mathbb H$：乘法表、结合律、共轭与范数、矩阵实现
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-52)

<details><summary>被引用于 12 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (2)](#tbl-2) · [拆解表 (S2)](#tbl-s2) · [G-51 卡](#g-51) · [G-51 卡 第 6 步](#g-51-6) · [反例池补丁](#patch-pool) · [专题 N](#topic-n) · [附录 (2)](#app-2) · [附录 (S2)](#app-s2)

**hw07 逐步**：[(2)](hw07-stepwise.md#p-2) · [(S2)](hw07-stepwise.md#p-s2)

**hw07r 逐步**：[(S6) 第 9 步](hw07r-stepwise.md#p-s6-9)

</details>
<!-- gen:end -->


- **精确命题：** 记 $e_0=1,e_1=i,e_2=j,e_3=k$。
  - (i)（乘法表）$i^2=j^2=k^2=-1$，$ij=k=-ji$，$jk=i=-kj$，$ki=j=-ik$；乘法是实双线性的：$ab=\sum_{s,t}a_sb_t\,e_se_t$；实数与一切元素交换。
  - (ii)（环）$(\mathbb H,+,\cdot)$ 是含幺环：$\pm1,\pm i,\pm j,\pm k$ 在乘法下恰为 $Q_8$，由双线性把结合律推到全体。$\mathbb H$ 不交换（$ij=k\neq-k=ji$）。
  - (iii)（共轭与范数）$\bar a=a_0-a_1i-a_2j-a_3k$，$N(a)=\sum_sa_s^2$：$a\bar a=\bar aa=N(a)$，$\overline{ab}=\bar b\bar a$，$N(ab)=N(a)N(b)$；后者按分量写出即 Euler 四平方恒等式。
  - (iv)（除环）$a\neq0\Rightarrow a^{-1}=\bar a/N(a)$。所以 $\mathbb H$ 是非交换的除环（体），不是域。
  - (v)（矩阵实现）$\phi(a)=\begin{pmatrix}a_0+a_1\mathrm i&a_2+a_3\mathrm i\\-a_2+a_3\mathrm i&a_0-a_1\mathrm i\end{pmatrix}$ 是单的环同态 $\mathbb H\to M_2(\mathbb C)$，$N(a)=\det\phi(a)$；$\phi(ab)=\phi(a)\phi(b)$ 的证明不用 $\mathbb H$ 的结合律，所以给出 (ii) 的另证。
  - (vi)（二次方程的根）$x^2=-1$ 在 $\mathbb H$ 中的解恰为 $b_1i+b_2j+b_3k$（$b_1^2+b_2^2+b_3^2=1$），有无穷多个。
- **考场触发信号：** "给出 $i,j,k$ 的乘法表，证明 $\mathbb H$ 是（非交换的）除环"；"求四元数的逆"；"证明 $N(ab)=N(a)N(b)$ 或四平方和恒等式"；"举一个非交换除环的例子"；"二次方程在除环中可以有多少个根"。
- **一句话复现锚点：** 乘法表就是 $Q_8$ 的乘法，双线性把结合律从 8 个基元推到全体；$a\bar a=N(a)>0$ 给出 $a^{-1}=\bar a/N(a)$；$ij=k\neq-k=ji$ 说明不交换。

- **详细证明：**

    **(i)**

    1. 把基元代入乘法公式得乘法表；把 $\sum_{s,t}a_sb_te_se_t$ 按表展开、合并同类项，恰为题设公式；取 $a$ 或 $b$ 为实数 $c$，得 $ca=ac$ 就是逐分量乘以 $c$。
        - 【依据】直接计算（见[题 (2)](hw07-stepwise.md#p-2) 第 1、3、4 步）。

    **(ii)**

    2. $(\mathbb H,+)\cong(\mathbb R^4,+)$ 是交换群；由双线性，分配律成立，$1$ 是单位元。
        - 【依据】第 1 步。
    3. $Q=\{\pm1,\pm i,\pm j,\pm k\}$ 对乘法封闭，$(\varepsilon x)(\delta y)=\varepsilon\delta(xy)$，且满足 $Q_8$ 的定义关系；所以 $\mathbb H$ 的乘法限制在 $Q$ 上就是 $Q_8$ 的乘法，满足结合律。
        - 【依据】第 1 步；§0（$Q_8$ 是群，$-1$ 与一切元素交换）。
    4. $(ab)c=\sum_{s,t,u}a_sb_tc_u(e_se_t)e_u=\sum_{s,t,u}a_sb_tc_u\,e_s(e_te_u)=a(bc)$，所以 $\mathbb H$ 是含幺环。$ij=k$，$ji=-k\neq k$，不交换。
        - 【依据】第 1 步（双线性用两次，实系数提出）；第 3 步。

    **(iii)**

    5. $a\bar a=\bar aa=N(a)$。
        - 【依据】直接计算：交叉项两两抵消（见[题 (2)](hw07-stepwise.md#p-2) 第 10 步）。
    6. <a id="g-52-6"></a>共轭是实线性的；在基元上 $\overline{xy}=\bar y\bar x$（$x=y\neq1$ 时两边都是 $-1$；$x\neq y$ 都不为 1 时 $\overline{xy}=-xy=yx=(-y)(-x)$）；由双线性得 $\overline{ab}=\bar b\bar a$。
        - 【依据】第 1 步的乘法表；[F-37(ii)](../foundations.md#f-37)。
    7. $N(ab)=ab\,\overline{ab}=a(b\bar b)\bar a=N(b)\,a\bar a=N(a)N(b)$；按分量写出即 Euler 四平方恒等式。
        - 【依据】第 4–6 步；实数与一切元素交换（第 1 步）。

    **(iv)**

    8. $a\neq0\Rightarrow N(a)>0$，且 $a\cdot\big(N(a)^{-1}\bar a\big)=1=\big(N(a)^{-1}\bar a\big)a$。所以非零元都是单位，$\mathbb H$ 是除环；由第 4 步不交换，不是域。
        - 【依据】第 5 步；实数可以提出（第 1 步）；除环的定义。

    **(v)**

    9. $\phi$ 保持加法、实线性、单射。
        - 【依据】直接计算；复数的实部、虚部唯一（§0）。
    10. $\phi(i)=\begin{pmatrix}\mathrm i&0\\0&-\mathrm i\end{pmatrix}$，$\phi(j)=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$，$\phi(k)=\begin{pmatrix}0&\mathrm i\\\mathrm i&0\end{pmatrix}$ 满足同一张乘法表，所以 $\phi(e_se_t)=\phi(e_s)\phi(e_t)$。
        - 【依据】直接计算（$\mathrm i^2=-1$）；第 9 步（$\phi(-e_w)=-\phi(e_w)$）。
    11. <a id="g-52-11"></a>由双线性，$\phi(ab)=\phi(a)\phi(b)$。这一步只用了第 1、9、10 步，没有用 $\mathbb H$ 的结合律；由 [G-51(ii)](#g-51)，$\phi(\mathbb H)$ 是 $M_2(\mathbb C)$ 的子环，$\mathbb H$ 是环，$\phi$ 是到像的环同构。
        - 【依据】第 1、9、10 步；[G-51(ii)](#g-51)（搬运原理）。
    12. 记 $z=a_0+a_1\mathrm i$，$w=a_2+a_3\mathrm i$，则 $\det\phi(a)=z\bar z+w\bar w=N(a)$；由行列式乘法性又得 $N(ab)=N(a)N(b)$。
        - 【依据】直接计算；§0（$z\bar z=\lvert z\rvert^2$；行列式乘法性）；第 11 步。

    **(vi)**

    13. $x=x_0+x_1i+x_2j+x_3k$ 时 $x^2=(x_0^2-x_1^2-x_2^2-x_3^2)+2x_0(x_1i+x_2j+x_3k)$。
        - 【依据】直接计算。
    14. 若 $x^2=-1$ 且 $x_0\neq0$，则 $x_1=x_2=x_3=0$，$x_0^2=-1$，不可能；所以 $x_0=0$，$x_1^2+x_2^2+x_3^2=1$；反之这样的 $x$ 都满足 $x^2=-1$。$\cos\theta\,i+\sin\theta\,j$（$0\le\theta<2\pi$）给出无穷多个解。
        - 【依据】第 13 步；实数的平方非负；§0（Euler 公式，$e^{\mathrm i\theta}=1\iff\theta\in2\pi\mathbb Z$）。

- **隐藏胶水与易错点：**
  - ① 结合律是唯一需要真正论证的环公理："基元构成 $Q_8$ + 双线性"或"矩阵实现"二选一，不能跳过。
  - ② 验证非交换要给出具体的一对：$ij=k$，$ji=-k$，并说明 $k\neq-k$。
  - ③ $\overline{ab}=\bar b\bar a$，次序要反过来；推导 $N(ab)=N(a)N(b)$ 时用到实数 $N(b)$ 与 $a$ 交换。
  - ④ 除环不是域，交换环中的公式不能照搬：$(i+j)^2=-2$，而 $i^2+2ij+j^2=-2+2k$。
  - ⑤ "$n$ 次多项式至多有 $n$ 个根"依赖交换性：$x^2+1$ 在 $\mathbb H$ 中有无穷多个根。
  - ⑥ 记号：矩阵实现里的复数单位 $\mathrm i$ 与四元数 $i$ 不是同一个东西。
- **条件边界与典型反例：**
  - Lipschitz 整四元数 $\{a_0+a_1i+a_2j+a_3k:a_s\in\mathbb Z\}$ 是没有零因子的非交换含幺环，但不是除环（$2$ 没有逆）。
  - $Q_8$ 是群，$\mathbb H$ 是环：$Q_8$ 只是 $\mathbb H$ 的单位群中的一个有限子群。
  - $x^2+1$ 在 $\mathbb H$ 中有无穷多个根（(vi)）。
- **来源溯源：** [题 (2)](hw07-stepwise.md#p-2)；[补充题 S2](hw07-stepwise.md#p-s2)。

### <a id="g-53"></a>[ADD] G-53 [理想] 理想的交、并、升链之并、和与积
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-53)

<details><summary>被引用于 11 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (4)](#tbl-4) · [拆解表 (S3)](#tbl-s3) · [反例池补丁](#patch-pool) · [专题 O](#topic-o) · [附录 (4)](#app-4) · [附录 (S3)](#app-s3)

**hw07 逐步**：[(4)](hw07-stepwise.md#p-4) · [(S3)](hw07-stepwise.md#p-s3)

**hw07r Diff**：[G-68 卡](hw07r-diff.md#g-68) · [专题 AB](hw07r-diff.md#topic-ab)

</details>
<!-- gen:end -->


- **精确命题：** 设 $R$ 是环，$I,J$ 是理想。
  - (i) 任意非空一族理想之交是理想（左、右理想同样）。所以对子集 $S$，含 $S$ 的最小理想（$S$ 生成的理想）存在。
  - (ii) $I\cup J$ 是理想 $\iff I\subseteq J$ 或 $J\subseteq I$；环不是两个真理想之并。
  - (iii) 理想升链 $I_1\subseteq I_2\subseteq\cdots$ 的并是理想。
  - (iv) $I+J$、$IJ$ 是理想；$I+J$ 是含 $I\cup J$ 的最小理想；$IJ\subseteq I\cap J$。
  - (v) $R$ 交换含幺且 $I+J=R$ ⇒ $IJ=I\cap J$。
  - (vi)（$\mathbb Z$ 中）$m,n\ge1$：$(m)+(n)=(\gcd(m,n))$，$(m)\cap(n)=(\operatorname{lcm}(m,n))$，$(m)(n)=(mn)$。
- **考场触发信号：** "证明若干理想之交（理想链之并）是理想"；"$I\cup J$ 何时是理想"；"求 $I+J$、$IJ$、$I\cap J$"；"$IJ=I\cap J$ 的条件"。
- **一句话复现锚点：** 理想判别法三条（含 0、对减法封闭、对左右乘 $R$ 中元素封闭）逐条验证；并的问题取 $x\in I\setminus J$、$y\in J\setminus I$，看 $x+y$；$1=x_0+y_0$ 给出 $z=x_0z+zy_0$。

- **详细证明：**

    **(i)**

    1. 一族理想之交含 0、对减法封闭、对左右乘 $R$ 中元素封闭，所以是理想。含 $S$ 的理想至少有 $R$ 本身，它们的交就是含 $S$ 的最小理想。
        - 【依据】理想判别法；交的定义。

    **(ii)**

    2. 一个包含另一个时，并就是较大的那个，是理想。反之设 $I\cup J$ 是理想而互不包含，取 $x\in I\setminus J$、$y\in J\setminus I$，则 $x+y\in I\cup J$；$x+y\in I$ 推出 $y\in I$，$x+y\in J$ 推出 $x\in J$，都矛盾。
        - 【依据】理想对加法、减法封闭。
    3. 若 $R=I\cup J$，$I,J$ 是真理想，则 $I\cup J=R$ 是理想，由第 2 步 $R=I$ 或 $R=J$，矛盾。
        - 【依据】第 2 步。

    **(iii)**

    4. 并含 0；$x\in I_a$、$y\in I_b$ 时二者都属于 $I_{\max(a,b)}$，所以 $x-y$ 在并中；$rx,xr\in I_a$。
        - 【依据】升链；理想判别法。

    **(iv)**

    5. $(x+y)-(x'+y')=(x-x')+(y-y')$，$r(x+y)=rx+ry$，$(x+y)r=xr+yr$，所以 $I+J$ 是理想；它含 $I\cup J$，而含 $I\cup J$ 的理想含一切 $x+y$。
        - 【依据】分配律；加法交换；理想的定义。
    6. <a id="g-53-6"></a>有限和之差仍是有限和（$-(xy)=(-x)y$），$r\sum_kx_ky_k=\sum_k(rx_k)y_k$，$\big(\sum_kx_ky_k\big)r=\sum_kx_k(y_kr)$，所以 $IJ$ 是理想；每个 $x_ky_k$ 同时属于 $I$（右理想）与 $J$（左理想），所以 $IJ\subseteq I\cap J$。
        - 【依据】[F-37(ii)](../foundations.md#f-37)；结合律、分配律；理想的定义；第 1 步。

    **(v)**

    7. 取 $x_0\in I$、$y_0\in J$ 使 $x_0+y_0=1$。对 $z\in I\cap J$，$z=zx_0+zy_0=x_0z+zy_0\in IJ$。结合第 6 步得 $IJ=I\cap J$。
        - 【依据】交换律、分配律；$IJ$ 的定义。

    **(vi)**

    8. <a id="g-53-8"></a>$(m)+(n)=\{um+vn\}$ 恰为 $\gcd(m,n)$ 的倍数之集（每项被 $\gcd$ 整除，Bézout 给出 $\gcd$ 本身）；$(m)\cap(n)$ 是公倍数之集，即 $\operatorname{lcm}$ 的倍数之集；$(m)(n)$ 的元素都是 $mn$ 的倍数，且含 $mn$。
        - 【依据】[F-39(i)(ii)](../foundations.md#f-39)；Bézout；§0 初等数论（公倍数恰为 $\operatorname{lcm}$ 的倍数）；第 5、6 步。

- **隐藏胶水与易错点：**
  - ① (iii) 的关键是"链"：任意两个理想含于链中同一个理想。两个任意理想之并一般不是理想（(ii)）。
  - ② (ii) 就是 [G-30](hw02-diff.md#patch-g-30) 的 v0.5 补丁"$H\cup K$ 是子群 $\iff$ 一个包含另一个"用于加法群 $(R,+)$：理想首先是加法子群（本批 [G-30](#patch-g-30) 补丁）。
  - ③ $IJ$ 是有限和之集，不只是乘积 $xy$ 之集；只取乘积，一般对加法不封闭。
  - ④ $IJ\subseteq I\cap J$ 用到 $I$ 是右理想、$J$ 是左理想；非交换环中 $IJ$ 与 $JI$ 可以不同。
  - ⑤ (v) 需要含幺（写出 $1=x_0+y_0$）与交换（$zx_0=x_0z$）。(v) 只是充分条件，逆命题不成立：$\mathbb Z_6$ 中 $I=J=(3)$，$IJ=(9)=(3)=I\cap J$，但 $I+J=(3)\neq\mathbb Z_6$。
- **条件边界与典型反例：**
  - $2\mathbb Z\cup3\mathbb Z$ 不是 $\mathbb Z$ 的理想（$2+3=5$）。
  - $IJ\neq I\cap J$：$I=J=(2)\subseteq\mathbb Z$，$IJ=(4)$。删去 $I+J=R$ 后只是**未必**相等：$\mathbb Z_6$ 中 $(3)(3)=(3)=(3)\cap(3)$，而 $(3)+(3)\neq\mathbb Z_6$。
  - 只取乘积不封闭：$\mathbb Z[x]$ 中 $I=J=(2,x)$，$4=2\cdot2$ 与 $x^2=x\cdot x$ 都是乘积，而 $4+x^2$ 不能写成 $I$ 中两个元素之积。
- **来源溯源：** [题 (4)](hw07-stepwise.md#p-4)；[补充题 S3](hw07-stepwise.md#p-s3)。

### <a id="g-54"></a>[ADD] G-54 [单环] 单环判别：交换含幺环是域 ⇔ 只有平凡理想；$M_n(R)$ 的理想为 $M_n(I)$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-54)

<details><summary>被引用于 14 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (5)](#tbl-5) · [拆解表 (S4)](#tbl-s4) · [G-56 卡 第 5 步](#g-56-5) · [反例池补丁](#patch-pool) · [SKIP](#skip) · [专题 P](#topic-p) · [专题 R](#topic-r) · [附录 (5)](#app-5) · [附录 (S4)](#app-s4)

**hw07 逐步**：[(5)](hw07-stepwise.md#p-5) · [(S4)](hw07-stepwise.md#p-s4)

**hw07r Diff**：[G-68 卡 第 7 步](hw07r-diff.md#g-68-7) · [专题 AC](hw07r-diff.md#topic-ac)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i) 除环是单环。设 $R$ 是交换含幺环，$1\neq0$，则 $R$ 是域 $\iff$ $R$ 的理想只有 $\{0\}$ 与 $R$（即 $R$ 是单环）。
  - (ii)（矩阵单位）$R$ 含幺，$A=(a_{st})\in M_n(R)$：$E_{pi}AE_{jq}=a_{ij}E_{pq}$。
  - (iii) $R$ 含幺：$M_n(R)$ 的理想恰为 $M_n(I)$，$I$ 取遍 $R$ 的理想；$I\mapsto M_n(I)$ 是保持包含关系的双射。
  - (iv) 推论：$D$ 是除环（如 $\mathbb R,\mathbb C,\mathbb H$）⇒ $M_n(D)$ 是单环；$M_n(\mathbb Z)$ 的理想为 $M_n(m\mathbb Z)$（$m\ge0$），不是单环。
  - (v) $n\ge2$、$D$ 为除环时，$M_n(D)$ 是单环但不是除环（$E_{11}$ 是零因子），且有非平凡左理想（第 $2,\dots,n$ 列全为 0 的矩阵）。
  - (vi) 含幺环 $R$（$1\neq0$）是除环 $\iff$ $R$ 的左理想只有 $\{0\}$ 与 $R$。所以 (i) 在非交换时要把"理想"换成"左理想"。
- **考场触发信号：** "证明 $\mathbb R$（域）、$M_n(\mathbb R)$ 是单环"；"包含非零矩阵的理想是全体"；"求 $M_n(\mathbb Z)$ 的全部理想"；"证明交换环是域"。
- **一句话复现锚点：** 非零元 ⇒ 用 $E_{pi}(\cdot)E_{jq}$ 把一个非零元素搬到任意位置 ⇒ 乘 $a_{ij}^{-1}$ 得全部 $E_{pq}$ ⇒ 求和得 $I_n$ ⇒ 理想是全体。

- **详细证明：**

    **(i)**

    1. <a id="g-54-1"></a>除环中非零理想含一个单位，所以是全环；除环中 $1\neq0$，不是零环，所以是单环。
        - 【依据】[F-38(iii)](../foundations.md#f-38)；单环的定义。
    2. <a id="g-54-2"></a>交换含幺环 $R$ 只有平凡理想时，对 $a\neq0$ 有 $aR=R$，$a$ 是单位，所以 $R$ 是域；反方向由第 1 步。
        - 【依据】[F-39(i)(iii)](../foundations.md#f-39)。

    **(ii)**

    3. $E_{pi}AE_{jq}=\sum_{s,t}a_{st}E_{pi}E_{st}E_{jq}=a_{ij}E_{pq}$。
        - 【依据】§0 线性代数（$A=\sum_{s,t}a_{st}E_{st}$，$(aE_{ij})(bE_{kl})=\delta_{jk}(ab)E_{il}$）；分配律。

    **(iii)**

    4. $M_n(I)$ 是理想：$(BA)_{ij}=\sum_kb_{ik}a_{kj}\in I$，$(AB)_{ij}=\sum_ka_{ik}b_{kj}\in I$。
        - 【依据】$I$ 是理想；矩阵乘法的定义；理想判别法。
    5. 对理想 $\mathcal A$，令 $I=\{a:aE_{11}\in\mathcal A\}$，则 $I$ 是理想，且 $\mathcal A=M_n(I)$：$A\in\mathcal A\Rightarrow a_{ij}E_{11}=E_{1i}AE_{j1}\in\mathcal A$；$A\in M_n(I)\Rightarrow A=\sum_{i,j}E_{i1}(a_{ij}E_{11})E_{1j}\in\mathcal A$。比较 $(1,1)$ 元知不同的 $I$ 给出不同的 $M_n(I)$；$I\subseteq I'\iff M_n(I)\subseteq M_n(I')$。
        - 【依据】第 3 步；§0（标量矩阵与矩阵单位的乘法）；理想判别法。

    **(iv)**

    6. <a id="g-54-6"></a>除环 $D$ 的理想只有 $\{0\}$ 与 $D$，所以 $M_n(D)$ 的理想只有 $\{0\}$ 与 $M_n(D)$；$\mathbb Z$ 的理想为 $m\mathbb Z$。
        - 【依据】第 1、5 步；[F-41(i)](../foundations.md#f-41)。

    **(v)**

    7. <a id="g-54-7"></a>$E_{11}E_{22}=0$，$E_{11}\neq0$，所以 $E_{11}$ 是零因子，不是单位。$L=\{A:A$ 的第 $2,\dots,n$ 列为 $0\}$ 对左乘封闭（$BA$ 的第 $j$ 列为 $B$ 乘以 $A$ 的第 $j$ 列），$0\neq E_{11}\in L$，$I_n\notin L$。
        - 【依据】§0（矩阵单位的乘法）；[F-38(ii)](../foundations.md#f-38)；矩阵乘法按列进行。

    **(vi)**

    8. <a id="g-54-8"></a>（⇒）除环的非零左理想含单位，是全环。（⇐）对 $a\neq0$，$Ra$ 是含 $a=1a$ 的左理想，所以 $Ra=R$，有 $b$ 使 $ba=1$；$b\neq0$，同理有 $c$ 使 $cb=1$，于是 $c=c(ba)=(cb)a=a$，所以 $ab=1$，$a$ 是单位。
        - 【依据】[F-38(iii)](../foundations.md#f-38)；左理想的定义（$ra-sa=(r-s)a$，$s(ra)=(sr)a$）；结合律。

- **隐藏胶水与易错点：**
  - ① [题 (5)(b)](hw07-stepwise.md#p-5) 的关键一步是乘 $a_{ij}^{-1}$：系数环必须让非零元可逆。系数环为 $\mathbb Z$ 时只能得到 $a_{ij}E_{pq}$，这正是 (iii) 中 $M_n(I)$ 的来源。
  - ② 单环只看双边理想；$M_n(\mathbb R)$ 有非平凡的左理想、右理想。
  - ③ 非交换时"只有平凡理想"推不出"除环"（$M_2(\mathbb R)$）；要用左理想（(vi)）。
  - ④ 单环的定义要求 $R\neq\{0\}$。
  - ⑤ [题 (5)(a)](hw07-stepwise.md#p-5) 只是 (i) 的特例：域的非零理想含单位（SKIP，见 §3）。
- **条件边界与典型反例：**
  - (i) 删"交换"：$M_2(\mathbb R)$ 是单环，但不是除环。
  - (iv) 删"除环"：$M_n(\mathbb Z)$ 有非平凡理想 $M_n(2\mathbb Z)$。
  - $\mathbb Z$ 不是单环（$2\mathbb Z$）；$\mathbb Z_p$ 是单环。
- **来源溯源：** [题 (5)](hw07-stepwise.md#p-5)；[补充题 S4](hw07-stepwise.md#p-s4)。

### <a id="g-55"></a>[ADD] G-55 [环同态计数] 求全部环同态：$f(1)$ 必须是幂等元
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-55)

<details><summary>被引用于 13 处</summary>

**索引**：[G-41 条目](../lemma-library.md#g-41) · [反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (6)](#tbl-6) · [拆解表 (S5)](#tbl-s5) · [G-50 卡](#g-50) · [G-41 补丁](#patch-g-41) · [G-41 补丁 第 1 步](#patch-g-41-1) · [反例池补丁](#patch-pool) · [专题 Q](#topic-q) · [附录 (6)](#app-6) · [附录 (S5)](#app-s5)

**hw07 逐步**：[(6)](hw07-stepwise.md#p-6) · [(S5)](hw07-stepwise.md#p-s5)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i) $R$ 含幺、$f:R\to S$ 是环同态 ⇒ $e=f(1)$ 是幂等元，且 $f(a)=ef(a)=f(a)e$；$f$ 满 ⇒ $f$ 保幺。若 $S$ 是整环，则 $e\in\{0,1\}$，所以非零的环同态 $R\to S$ 都保幺。
  - (ii) 对任意环 $S$，环同态 $\mathbb Z\to S$ 与 $S$ 的幂等元一一对应：$e\leftrightarrow(k\mapsto ke)$。
  - (iii) 环同态 $\mathbb Z_m\to\mathbb Z_n$ 恰为 $f_e(k)=ke$，$e\in\mathbb Z_n$ 满足 $e^2=e$、$me=0$；$\ker f_e$ 是 $\mathbb Z_m$ 中由 $n/\gcd(n,e)$ 生成的理想；保幺的环同态存在 $\iff n\mid m$，且此时唯一。
  - (iv) $n\ge2$ 恰有 $r$ 个不同素因子时，$\mathbb Z_n$ 恰有 $2^r$ 个幂等元（$e$ 模每个 $p_i^{a_i}$ 为 0 或 1）。
  - (v) 例：$\mathbb Z_{12}\to\mathbb Z_{18}$：$e\in\{0,9\}$，核为 $\mathbb Z_{12}$、$\langle2\rangle$；$\mathbb Z_6\to\mathbb Z_6$：$e\in\{0,1,3,4\}$；$\mathbb Z[i]\to\mathbb Z_5$：零同态与 $a+bi\mapsto a+bt$（$t=2,3$）。
- **考场触发信号：** "求 $\mathbb Z_m$ 到 $\mathbb Z_n$ 的所有环同态，并确定每个环同态的核"；"求 $\mathbb Z$（$\mathbb Z[i]$）到某个环的全部环同态"；"环同态是否把 1 映到 1"。
- **一句话复现锚点：** 先按群同态写出 $k\mapsto kb$（$n\mid mb$，[G-41](hw03-diff.md#g-41)），再加一个条件 $b^2=b$。出发环为 $\mathbb Z$、$\mathbb Z_m$（加法群由 1 生成）时，环同态完全由幂等元 $f(1)$ 决定；出发环还有别的生成元时（如 $\mathbb Z[i]$），还要定出其他生成元的像并验证生成关系（$f(i)^2=f(-1)=-f(1)$）：$\mathbb Z[i]\to\mathbb Z_5$ 的 $a+bi\mapsto a+2b$ 与 $a+bi\mapsto a+3b$ 是两个不同的环同态，而 $f(1)$ 都等于 1。

- **详细证明：**

    **(i)**

    1. <a id="g-55-1"></a>$e^2=f(1\cdot1)=e$，$f(a)=f(1a)=ef(a)$，$f(a)=f(a1)=f(a)e$；$f$ 满时 $e$ 是 $S$ 的单位元。
        - 【依据】[F-40(ii)](../foundations.md#f-40)。
    2. <a id="g-55-2"></a>$S$ 是整环时 $e(e-1)=0$，没有零因子，所以 $e=0$ 或 $1$；$e=0$ 时 $f(a)=f(a)e=0$。
        - 【依据】[F-37(i)(iii)](../foundations.md#f-37)；整环的定义。

    **(ii)**

    3. <a id="g-55-3"></a>环同态 $f:\mathbb Z\to S$ 满足 $f(k)=kf(1)$，且 $f(1)$ 幂等；反之 $e$ 幂等时，$k\mapsto ke$ 保持加法，且 $(ke)(le)=(kl)e^2=(kl)e$。
        - 【依据】[F-40(i)(ii)](../foundations.md#f-40)；[F-37(iv)](../foundations.md#f-37)；加法群的指数律。

    **(iii)**

    4. <a id="g-55-4"></a>环同态 $\mathbb Z_m\to\mathbb Z_n$ 首先是群同态 $k\mapsto ke$（$me=0$），核由 $\operatorname{ord}e=n/\gcd(n,e)$ 生成；它是环同态 $\iff e^2=e$（必要性见第 1 步，充分性同第 3 步的计算）。保幺 $\iff e=1$，而 $m\cdot1=0$ 在 $\mathbb Z_n$ 中成立 $\iff n\mid m$。
        - 【依据】[G-41(ii)(iii)](hw03-diff.md#g-41)；[F-06](../foundations.md#f-06)（$\operatorname{ord}e=n/\gcd(e,n)$）；[F-41(iii)](../foundations.md#f-41)（$\mathbb Z_m$ 的子群都是理想）；第 1、3 步。

    **(iv)**

    5. <a id="g-55-5"></a>$e$ 幂等 $\iff n\mid e(e-1)\iff$ 每个 $p_i^{a_i}$ 整除 $e$ 或 $e-1$（$\gcd(e,e-1)=1$）；由中国剩余定理，这样的 $e\bmod n$ 恰有 $2^r$ 个。
        - 【依据】算术基本定理；§0（互素数的公倍数是乘积的倍数）；[F-27](../foundations.md#f-27) 第 3、4 步（中国剩余定理）。

    **(v)**

    6. $\mathbb Z_{12}\to\mathbb Z_{18}$：$12e=0\iff3\mid e$，其中幂等的只有 $0,9$，$\ker f_9=\{k:2\mid k\}=\langle2\rangle$。$\mathbb Z_6$ 中 $e^2$ 依次为 $0,1,4,3,4,1$，幂等元为 $0,1,3,4$。$\mathbb Z[i]\to\mathbb Z_5$：$\mathbb Z_5$ 是整环，$e\in\{0,1\}$；$e=1$ 时 $f(i)^2=f(-1)=-1=4$，$f(i)\in\{2,3\}$，反之 $a+bi\mapsto a+bt$（$t^2=-1$）保持加法与乘法。
        - 【依据】第 1–4 步；直接计算（见[题 (6)](hw07-stepwise.md#p-6)、[补充题 S5](hw07-stepwise.md#p-s5)）。

- **隐藏胶水与易错点：**
  - ① 约定：本库的环同态不要求保幺。若要求保幺，$\mathbb Z_{12}\to\mathbb Z_{18}$ 一个也没有（$\mathbb Z_{18}$ 中 $12\cdot1\neq0$）。答题时先说明采用哪种约定。
  - ② 群同态有 $\gcd(m,n)$ 个，环同态只是其中 $f(1)$ 幂等的那些：$\mathbb Z_{12}\to\mathbb Z_{18}$ 的 6 个群同态中只有 2 个是环同态。
  - ③ 核在出发环 $\mathbb Z_m$ 中，像在 $\mathbb Z_n$ 中；像 $\{0,9\}$ 是以 $9$ 为单位元的环，它的单位元与 $\mathbb Z_{18}$ 的不同。
  - ④ 满同态自动保幺（[F-40(ii)](../foundations.md#f-40)），所以满的环同态 $\mathbb Z_m\to\mathbb Z_n$ 存在 $\iff n\mid m$。
  - ⑤ 目标是整环（例如 $\mathbb Z_p$、$\mathbb Z$）时，$e$ 只能是 0 或 1：$\mathbb Z\to\mathbb Z$ 的环同态只有 $0$ 与 $\mathrm{id}$。
- **条件边界与典型反例：**
  - $\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto3k$ 是群同态，但 $3^2=9\neq3$，不是环同态。
  - $\mathbb Z\to\mathbb Z\times\mathbb Z$，$k\mapsto(k,0)$ 是不保幺的非零环同态（$e=(1,0)$）。
  - $\mathbb Z_6$ 有非平凡幂等元 $3,4$（$\mathbb Z_6\cong\mathbb Z_2\times\mathbb Z_3$）。
- **来源溯源：** [题 (6)](hw07-stepwise.md#p-6)；[补充题 S5](hw07-stepwise.md#p-s5)。

### <a id="g-56"></a>[ADD] G-56 [理想对应] 满同态下的理想对应：主、素、极大理想的保持与商环判别
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-56)

<details><summary>被引用于 13 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (7)](#tbl-7) · [拆解表 (S6)](#tbl-s6) · [G-57 卡](#g-57) · [G-58 卡 第 3 步](#g-58-3) · [反例池补丁](#patch-pool) · [专题 R](#topic-r) · [附录 (7)](#app-7) · [附录 (8)](#app-8) · [附录 (S6)](#app-s6)

**hw07 逐步**：[(7)](hw07-stepwise.md#p-7) · [(8)](hw07-stepwise.md#p-8) · [(S6)](hw07-stepwise.md#p-s6)

</details>
<!-- gen:end -->


- **精确命题：** 设 $f:R\to S$ 是环的满同态，$K=\ker f$。
  - (i)（对应定理）$J\mapsto f(J)$ 是"$R$ 中含 $K$ 的理想"到"$S$ 的理想"的双射，逆为 $L\mapsto f^{-1}(L)$，两个方向都保持包含关系。
  - (ii) $R,S$ 交换含幺时：$f\big((a_1,\dots,a_n)\big)=\big(f(a_1),\dots,f(a_n)\big)$；特别地主理想的像是主理想（不需要 $J\supseteq K$）。逆命题不成立，即使 $J\supseteq K$ 也不成立：这是单向传递，与 (iii) 中素、极大理想的双向对应不同。
  - (iii) $R,S$ 交换（含幺），$J\supseteq K$：$J$ 是素理想 $\iff f(J)$ 是素理想；$J$ 是极大理想 $\iff f(J)$ 是极大理想。
  - (iv)（商环判别）$R$ 交换含幺，$I$ 是理想：$R/I$ 是整环 $\iff I$ 是素理想；$R/I$ 是域 $\iff I$ 是极大理想。所以极大理想都是素理想。
  - (v)（$\mathbb Z$ 与 $\mathbb Z_n$）$\mathbb Z$ 的素理想为 $(0)$ 与 $(p)$，极大理想为 $(p)$（$p$ 为素数）；$\mathbb Z_n$ 的素理想 = 极大理想 = $\langle p\rangle$（$p$ 取遍 $n$ 的素因子）。
- **考场触发信号：** "满同态 $f$，$J\supseteq\ker f$，证明 $J$ 与 $f(J)$ 同为素（极大）理想"（双向）；"证明主理想的像是主理想"（单向）；"$R/I$ 是整环（域）当且仅当……"；"求商环、$\mathbb Z_n$ 的素理想与极大理想"；"给出主理想的原像不是主理想的例子"。
- **一句话复现锚点：** $J\supseteq\ker f$ 保证 $f^{-1}(f(J))=J$，再用满射把 $S$ 中的元素提升到 $R$；商环判别就是对 $\pi:R\to R/I$ 用对应定理，看 $\{0\}$ 是否素（极大）。

- **详细证明：**

    **(i)**

    1. <a id="g-56-1"></a>$f(J)$ 是理想，$f^{-1}(L)$ 是含 $K$ 的理想；$f^{-1}(f(J))=J+K=J$，$f(f^{-1}(L))=L$；两个映射显然保持包含。
        - 【依据】[F-40(iii)](../foundations.md#f-40)–(vi)。

    **(ii)**

    2. <a id="g-56-2"></a>$f\big(\sum_ia_ir_i\big)=\sum_if(a_i)f(r_i)$，而 $f(r_i)$ 取遍 $S$。
        - 【依据】[F-39(i)](../foundations.md#f-39)；$f$ 满。
    3. <a id="g-56-3"></a>逆命题的反例：$\varepsilon:\mathbb Z[x]\to\mathbb Z$，$J=(2,x)\supseteq\ker\varepsilon=(x)$，$\varepsilon(J)=(2)$ 是主理想，而 $J$ 不是主理想。
        - 【依据】[F-43](../foundations.md#f-43)；[题 (7)](hw07-stepwise.md#p-7) 第 10–12 步。

    **(iii)**

    4. $J\neq R\iff f(J)\neq S$。素：$uv\in f(J)$ 时取原像 $x,y$，则 $xy\in f^{-1}(f(J))=J$；反方向 $xy\in J\Rightarrow f(x)f(y)\in f(J)$。极大：由 (i) 的保序双射，夹在 $J$ 与 $R$ 之间的理想对应于夹在 $f(J)$ 与 $S$ 之间的理想。
        - 【依据】第 1 步；素理想、极大理想的定义（详见[题 (7)](hw07-stepwise.md#p-7) 第 3–9 步）。

    **(iv)**

    5. <a id="g-56-5"></a>对 $\pi:R\to R/I$ 与 $J=I$ 用 (iii)：$I$ 素（极大）$\iff\{0\}$ 是 $R/I$ 的素（极大）理想 $\iff R/I$ 是整环（域）；域是整环，所以极大 ⇒ 素。
        - 【依据】第 4 步；[F-37(v)](../foundations.md#f-37)；[G-54(i)](#g-54)（交换含幺环是域 $\iff$ 只有平凡理想）；[F-38(iv)](../foundations.md#f-38)。

    **(v)**

    6. <a id="g-56-6"></a>$\mathbb Z/n\mathbb Z\cong\mathbb Z_n$；$n=0$ 时商环为 $\mathbb Z$（整环、非域），$n=p$ 时为域，$n$ 为合数时有零因子。对 $\pi:\mathbb Z\to\mathbb Z_n$ 用 (i)(iii)：$\mathbb Z_n$ 的素（极大）理想为 $\pi(p\mathbb Z)=\langle p\rangle$，$p\mid n$。
        - 【依据】[F-41(ii)(iii)](../foundations.md#f-41)；第 5 步；Bézout；[补充题 S6](hw07-stepwise.md#p-s6)(b)。

- **隐藏胶水与易错点：**
  - ① "$J\supseteq\ker f$"不能删：否则 $f^{-1}(f(J))=J+\ker f$ 可能比 $J$ 大，素性、极大性都不一定传递。
  - ② "满"不能删：否则 $f(J)$ 不一定是理想。
  - ③ (ii) 不需要 $J\supseteq\ker f$，但它的逆命题不成立。
  - ④ 先验证真理想：$J\neq R\iff f(J)\neq S$ 要用 $f^{-1}(f(J))=J$。
  - ⑤ 满同态自动保幺，$R$ 交换时 $S$ 也交换（[F-40(ii)](../foundations.md#f-40)）。
  - ⑥ 极大 ⇒ 素，反之不然：$(0)\subseteq\mathbb Z$、$(x)\subseteq\mathbb Z[x]$。
- **条件边界与典型反例：**
  - 删"$J\supseteq\ker f$"：$\pi:\mathbb Z\to\mathbb Z_6$，$J=5\mathbb Z$ 是极大理想，而 $\pi(J)=\mathbb Z_6$ 不是真理想；$J=(0)$ 是素理想，而 $\pi(J)=\{0\}$ 不是 $\mathbb Z_6$ 的素理想。
  - 删"满"：包含映射 $\mathbb Z\hookrightarrow\mathbb Q$ 下 $\mathbb Z$ 的像不是 $\mathbb Q$ 的理想。
  - (ii) 的逆：$(2,x)\subseteq\mathbb Z[x]$。
  - 素而不极大：$(x)\subseteq\mathbb Z[x]$（$\mathbb Z[x]/(x)\cong\mathbb Z$）。
- **来源溯源：** [题 (7)](hw07-stepwise.md#p-7)；[题 (8)](hw07-stepwise.md#p-8) 的另证；[补充题 S6](hw07-stepwise.md#p-s6)。

### <a id="g-57"></a>[ADD] G-57 [$\mathbb Z_n$] $\mathbb Z_n$ 的单位、零因子、幂零元、理想、素理想与极大理想
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-57)

<details><summary>被引用于 21 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (8)](#tbl-8) · [拆解表 (S7)](#tbl-s7) · [G-50 卡 第 4 步](#g-50-4) · [反例池补丁](#patch-pool) · [专题 S](#topic-s) · [附录 (8)](#app-8) · [附录 (S7)](#app-s7)

**hw07 逐步**：[(8)](hw07-stepwise.md#p-8) · [(S7)](hw07-stepwise.md#p-s7)

**hw01 Diff**：[拆解表 (4)](hw01-diff.md#tbl-4) · [拆解表 (S4)](hw01-diff.md#tbl-s4) · [G-61 卡](hw01-diff.md#g-61) · [G-57 补丁](hw01-diff.md#patch-g-57) · [专题 V](hw01-diff.md#topic-v) · [附录 (4)](hw01-diff.md#app-4) · [附录 (S4)](hw01-diff.md#app-s4)

**hw01 逐步**：[(4)](hw01-stepwise.md#p-4) · [(S4)](hw01-stepwise.md#p-s4)

**hw06r Diff**：[G-67 卡 第 13 步](hw06r-diff.md#g-67-13)

**hw06r 逐步**：[(S4) 第 5 步](hw06r-stepwise.md#p-s4-5)

</details>
<!-- gen:end -->


- **精确命题：** 设 $n\ge2$，$a$ 取代表 $0\le a<n$。
  - (i) $a$ 是单位 $\iff\gcd(a,n)=1$，共 $\varphi(n)$ 个；非零的 $a$ 是零因子 $\iff\gcd(a,n)>1$，共 $n-1-\varphi(n)$ 个。非零元恰为单位与零因子之一。
  - (ii) $a$ 是幂零元 $\iff n$ 的每个素因子都整除 $a$；幂零元共 $n/\operatorname{rad}(n)$ 个（$\operatorname{rad}(n)$ 为 $n$ 的不同素因子之积）。
  - (iii) 理想恰为 $\langle d\rangle$（$d\mid n$），也恰为全部加法子群；共 $\tau(n)$ 个，$\lvert\langle d\rangle\rvert=n/d$，$\langle d\rangle\subseteq\langle d'\rangle\iff d'\mid d$。
  - (iv) 素理想 = 极大理想 = $\langle p\rangle$，$p$ 取遍 $n$ 的素因子。$\mathbb Z_n$ 是整环 $\iff$ 是域 $\iff n$ 是素数。
  - (v) 例：$\mathbb Z_{36}$ 有单位 12 个、零因子 23 个、幂零元 6 个（6 的倍数）、理想 9 个，素理想 = 极大理想 = $\langle2\rangle,\langle3\rangle$。
- **考场触发信号：** "求 $\mathbb Z_n$ 的所有零因子、单位、幂零元、理想、素理想、极大理想"。
- **一句话复现锚点：** 一切看 $g=\gcd(a,n)$：$g=1$ 用 Bézout 求逆；$g>1$ 时 $a\cdot\frac ng=0$；理想就是加法子群 $\langle d\rangle$；$\langle d\rangle$ 素（极大）$\iff d$ 是素数。

- **详细证明：**

    **(i)**

    1. <a id="g-57-1"></a>$\gcd(a,n)=1$ ⇒ Bézout 给出逆元；$a\neq0$、$g>1$ ⇒ $a\cdot\frac ng=0$ 且 $0<\frac ng<n$，$a$ 是零因子；单位不是零因子，所以两类恰好互补。单位个数为 $\varphi(n)$。
        - 【依据】Bézout；[F-38(ii)](../foundations.md#f-38)；$\varphi$ 的定义（[F-27](../foundations.md#f-27)）。

    **(ii)**

    2. $n\mid a^k$ ⇒ $n$ 的每个素因子整除 $a$；反之 $\operatorname{rad}(n)\mid a$ 时，取 $K$ 为 $n$ 的素因子分解中的最大指数，则 $n\mid a^K$。$[0,n)$ 中 $\operatorname{rad}(n)$ 的倍数有 $n/\operatorname{rad}(n)$ 个。
        - 【依据】Euclid 引理；直接计算。

    **(iii)**

    3. <a id="g-57-3"></a>见 [F-41(iii)](../foundations.md#f-41)。
        - 【依据】[F-41(iii)](../foundations.md#f-41)；[F-27(iii)](../foundations.md#f-27)（$\tau(n)$）。

    **(iv)**

    4. $p\mid n$ 为素数时 $\langle p\rangle$ 是素理想（$p\mid ab\Rightarrow p\mid a$ 或 $p\mid b$），且由 (iii)，含它的理想只有 $\langle1\rangle$ 与 $\langle p\rangle$，所以是极大理想。$d>1$ 为合数时，写 $d=pt$（$p$ 素，$1<t<d$），则 $pt\in\langle d\rangle$、$p,t\notin\langle d\rangle$，且 $\langle d\rangle\subsetneq\langle p\rangle$，既不素也不极大；$\langle1\rangle$ 不是真理想。
        - 【依据】Euclid 引理；第 3 步（详见[题 (8)](hw07-stepwise.md#p-8) 第 6–12 步）。
    5. $\mathbb Z_n$ 是整环 $\iff\{0\}=\langle n\rangle$ 是素理想 $\iff n$ 是素数；此时由 (i)，非零元都是单位，是域。
        - 【依据】整环、素理想的定义（$\{0\}$ 是素理想 $\iff$ 整环，见[补充题 S6](hw07-stepwise.md#p-s6) 第 3 步）；第 1、4 步。

- **隐藏胶水与易错点：**
  - ① 本库约定 0 不是零因子：$\mathbb Z_{36}$ 的零因子是 23 个；若教材把 0 也算作零因子，则是 24 个。
  - ② 理想 $\langle d\rangle$ 只需取 $d\mid n$：一般的 $\langle c\rangle=\langle\gcd(c,n)\rangle$（本批 [G-36](#patch-g-36) 补丁）。
  - ③ $\langle n\rangle=\langle0\rangle=\{0\}$ 也是理想；它是素理想 $\iff n$ 是素数。
  - ④ 幂零元都是 0 或零因子，反之不然：$\mathbb Z_6$ 中 $2$ 是零因子但不幂零。
  - ⑤ 求素理想有两条路：直接用定义（[题 (8)](hw07-stepwise.md#p-8)），或用 $\pi:\mathbb Z\to\mathbb Z_n$ 与对应定理（[G-56](#g-56)）。
- **条件边界与典型反例：**
  - $\mathbb Z_6$：幂等元 $3,4$ 是零因子而不是幂零元；$\mathbb Z_4$：$2$ 是非零幂零元。
  - 无限环中"非零元非单位即零因子"失效：$\mathbb Z$ 中的 $2$（[G-58](#g-58)）。
- **来源溯源：** [题 (8)](hw07-stepwise.md#p-8)；[补充题 S7](hw07-stepwise.md#p-s7)(c)。

### <a id="g-58"></a>[ADD] G-58 [有限环] 有限交换含幺环：非零元要么是单位、要么是零因子；有限整环是域
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-58)

<details><summary>被引用于 14 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07 Diff**：[拆解表 (9)](#tbl-9) · [拆解表 (S7)](#tbl-s7) · [G-57 卡](#g-57) · [反例池补丁](#patch-pool) · [专题 S](#topic-s) · [附录 (9)](#app-9) · [附录 (S7)](#app-s7)

**hw07 逐步**：[(9)](hw07-stepwise.md#p-9) · [(S7)](hw07-stepwise.md#p-s7)

**hw01 Diff**：[G-60 卡](hw01-diff.md#g-60) · [专题 U](hw01-diff.md#topic-u)

**hw07r Diff**：[G-70 卡](hw07r-diff.md#g-70) · [专题 AC](hw07r-diff.md#topic-ac)

</details>
<!-- gen:end -->


- **精确命题：** 设 $R$ 是有限交换含幺环，$1\neq0$。
  - (i) 每个非零元恰为单位与零因子之一；$\lvert U(R)\rvert+\#\{\text{零因子}\}=\lvert R\rvert-1$。
  - (ii) 有限整环是域；特别地 $\mathbb Z_p$（$p$ 为素数）是域。
  - (iii) $R$ 的素理想都是极大理想。
- **考场触发信号：** "有限环中非零元要么是单位、要么是零因子"；"证明有限整环是域"；"有限交换环的素理想都是极大理想"；"由消去律推出可逆"。
- **一句话复现锚点：** 看 $\lambda_a:x\mapsto ax$：单 ⇒（有限）满 ⇒ $ab=1$；不单 ⇒ $a(x-y)=0$。

- **详细证明：**

    **(i)**

    1. <a id="g-58-1"></a>$\lambda_a$ 单 ⇒ 满 ⇒ 有 $b$ 使 $ab=1=ba$；$\lambda_a$ 不单 ⇒ 有 $x\neq y$ 使 $a(x-y)=0$。单位不是零因子，所以恰居其一；计数随之成立。
        - 【依据】有限集到自身的单射是满射；交换律；[F-37(iii)](../foundations.md#f-37)；[F-38(ii)](../foundations.md#f-38)。

    **(ii)**

    2. 整环没有零因子，由 (i)，非零元都是单位。$\mathbb Z_p$ 是有限整环（$p\mid ab\Rightarrow p\mid a$ 或 $p\mid b$）。
        - 【依据】第 1 步；Euclid 引理。

    **(iii)**

    3. <a id="g-58-3"></a>$P$ 是素理想 ⇒ $R/P$ 是有限整环 ⇒ $R/P$ 是域 ⇒ $P$ 是极大理想。
        - 【依据】[G-56(iv)](#g-56)；第 2 步。

- **隐藏胶水与易错点：**
  - ① 有限性只用在"单射 ⇒ 满射"这一步。
  - ② 交换性保证由 $ab=1$ 得到 $ba=1$；非交换时这一步只给出右逆。
  - ③ 零环要单独处理（它没有非零元）。
  - ④ "恰居其一"的另一半是单位不是零因子（[F-38(ii)](../foundations.md#f-38)），容易漏写。
- **条件边界与典型反例：**
  - 删"有限"：$\mathbb Z$ 中的 $2$ 既不是单位也不是零因子；$\mathbb Z$ 是整环但不是域；$\mathbb Z[x]$ 中 $(x)$ 素而不极大。
  - 有限只是充分条件：$\mathbb Q$ 是无限的域。
- **来源溯源：** [题 (9)](hw07-stepwise.md#p-9)；[补充题 S7](hw07-stepwise.md#p-s7)(a)(b)。

---

## 2. PATCH

### <a id="patch-g-30"></a>[PATCH] G-30 两个子群之并：用于理想与子环
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-30)
<!-- gen:end -->


- **新触发信号：** "证明 $I\cup J$ 是理想 $\iff$ 一个包含另一个"；"环不是两个真理想（真子环）之并"。
- **补充结论：**
  - 理想、子环都是加法子群，所以 v0.5 补丁"$H\cup K$ 是子群 $\iff$ 一个包含另一个"直接给出：$I\cup J$ 是理想（子环）$\iff I\subseteq J$ 或 $J\subseteq I$。
  - 环不是两个真理想之并，也不是两个真子环之并。
  - [题 (4)(b)](hw07-stepwise.md#p-4) 实例。
- **易漏细节：** ① "⇐"要说明并就是较大的那个，因而是理想。② 推出"一个包含另一个"只用到加法；乘法条件在这里不起作用。
- **更锐利反例：** 三个真理想可以覆盖全环：在 $\mathbb Z_2\times\mathbb Z_2$ 上规定一切乘积为 0，三个 2 阶加法子群都是理想，它们的并是全环。三个真子环也可以：$\mathbb Z_2\times\mathbb Z_2$（逐分量乘法）是对角线 $\{(0,0),(1,1)\}$ 与两个坐标轴之并。

- **详细证明：**

    1. <a id="patch-g-30-1"></a>若 $I\cup J$ 是理想（子环），则它是加法子群，由 [G-30](hw02-diff.md#patch-g-30) 的 v0.5 补丁，$I\subseteq J$ 或 $J\subseteq I$；反之并为较大者，是理想（子环）。
        - 【依据】§0（理想、子环都是加法子群）；[G-30](hw02-diff.md#patch-g-30)（v0.5 补丁：$H\cup K$ 是子群 $\iff$ 一个包含另一个）。
    2. <a id="patch-g-30-2"></a>若 $R=I\cup J$，$I,J$ 是真理想（真子环），则 $(R,+)$ 是两个真子群之并，与"任何群都不是两个真子群之并"矛盾。
        - 【依据】[G-30](hw02-diff.md#patch-g-30)（v0.5 补丁）。

- **来源：** [题 (4)(b)](hw07-stepwise.md#p-4)。

### <a id="patch-g-36"></a>[PATCH] G-36 循环群的子群格就是 $\mathbb Z_n$ 的理想格
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-36)
<!-- gen:end -->


- **新触发信号：** "求 $\mathbb Z_n$（或 $\mathbb Z$）的全部理想"；"$\mathbb Z_n$ 的理想与子群是什么关系"。
- **补充结论：**
  - $\mathbb Z_n$ 的加法子群都是理想（$rx$ 就是 $x$ 的 $r$ 倍），所以 [G-36](hw02-diff.md#g-36) 的子群格就是 $\mathbb Z_n$ 的理想格：理想恰为 $\langle d\rangle$（$d\mid n$），共 $\tau(n)$ 个，$\lvert\langle d\rangle\rvert=n/d$，$\langle d\rangle\subseteq\langle d'\rangle\iff d'\mid d$；一般地 $\langle c\rangle=\langle\gcd(c,n)\rangle$。$\mathbb Z$ 同理：理想 = 加法子群 = $m\mathbb Z$。
  - [题 (8)](hw07-stepwise.md#p-8) 实例：$\mathbb Z_{36}$ 有 9 个理想。
- **易漏细节：** ① 一般环中加法子群不一定是理想（$\mathbb Z$ 是 $\mathbb Q$ 的加法子群，但不是理想）；$\mathbb Z_n$、$\mathbb Z$ 的特殊之处在于环由 1 生成。② [G-36](hw02-diff.md#g-36) 按阶写成 $\langle g^{n/d}\rangle$（$d$ 阶子群），这里按生成元写成 $\langle d\rangle$（$n/d$ 阶），两种写法不要混淆。

- **详细证明：**

    1. <a id="patch-g-36-1"></a>$\mathbb Z_n$ 的加法子群都是理想；理想恰为 $\langle d\rangle$（$d\mid n$），且有上述性质。
        - 【依据】[F-41(iii)](../foundations.md#f-41)。
    2. <a id="patch-g-36-2"></a>$\langle c\rangle=\langle\gcd(c,n)\rangle$。
        - 【依据】[G-36](hw02-diff.md#g-36)（$\langle g^k\rangle=\langle g^{\gcd(n,k)}\rangle$，取 $g=1$）。

- **来源：** [题 (8)](hw07-stepwise.md#p-8)；[补充题 S7](hw07-stepwise.md#p-s7)。

### <a id="patch-g-41"></a>[PATCH] G-41 群同态与环同态：环同态是 $f(1)$ 幂等的群同态
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-41)
<!-- gen:end -->


- **新触发信号：** "求 $\mathbb Z_m$ 到 $\mathbb Z_n$ 的所有**环**同态"。
- **补充结论：** [G-41(iii)](hw03-diff.md#g-41) 的 $\gcd(m,n)$ 个群同态 $f_b(k)=kb$ 中，环同态恰为满足 $b^2=b$ 的那些（[G-55](#g-55)）。[题 (6)](hw07-stepwise.md#p-6) 实例：$\mathbb Z_{12}\to\mathbb Z_{18}$ 的 6 个群同态（$b=0,3,6,9,12,15$，即 [hw03 (3)](hw03-stepwise.md#p-3) 的结果）中，只有 $b=0,9$ 是环同态。$\mathbb Z\to\mathbb Z$ 的全部群同态组成环 $\operatorname{End}(\mathbb Z)\cong\mathbb Z$（[G-50](#g-50)）。
- **易漏细节：** ① 不要把群同态的个数 $\gcd(m,n)$ 当成环同态的个数。② 验证是环同态时只需再验证 $f(1)^2=f(1)$，因为出发环由 1 生成。

- **详细证明：**

    1. <a id="patch-g-41-1"></a>环同态首先是群同态，所以形如 $f_b$；$f_b$ 是环同态 $\iff b^2=b$。
        - 【依据】[G-55(iii)](#g-55)。
    2. $\mathbb Z_{18}$ 中 $b=0,3,6,9,12,15$ 的平方依次为 $0,9,0,9,0,9$。
        - 【依据】直接计算。

- **来源：** [题 (6)](hw07-stepwise.md#p-6)；[补充题 S5](hw07-stepwise.md#p-s5)。

### <a id="patch-pool"></a>[PATCH] 常驻反例池

- $\mathbb H$：非交换的除环；$x^2+1$ 在其中有无穷多个根（"$n$ 次多项式至多 $n$ 个根"需要交换）；$(i+j)^2\neq i^2+2ij+j^2$（[G-52](#g-52)）。
- Lipschitz 整四元数：没有零因子的非交换含幺环，但不是除环（[G-52](#g-52)）。
- $M_2(\mathbb R)$：单环但不是除环，$E_{11}E_{22}=0$，有非平凡左理想（[G-54](#g-54)）。
- $M_n(\mathbb Z)$：理想为 $M_n(m\mathbb Z)$，不是单环（[G-54](#g-54)）。
- $2\mathbb Z\cup3\mathbb Z$：两个理想之并不是理想；$(2)(2)=(4)\neq(2)=(2)\cap(2)$（[G-53](#g-53)）。
- 零乘法的 $\mathbb Z_2\times\mathbb Z_2$：三个真理想之并是全环（[G-30](#patch-g-30) 补丁）。
- $\mathbb Z[x]\supseteq(2,x)$：不是主理想，但在 $\varepsilon:p\mapsto p(0)$ 下的像 $(2)$ 是主理想；$(x)$ 是素理想而不是极大理想（[G-56](#g-56)）。
- $\pi:\mathbb Z\to\mathbb Z_6$ 与 $J=5\mathbb Z$、$J=(0)$：$J\not\supseteq\ker\pi$ 时极大性、素性都不传递（[G-56](#g-56)）。
- $\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto3k$：群同态但不是环同态；这一方向没有保幺的环同态（[G-55](#g-55)）。
- $\mathbb Z_6$：非平凡幂等元 $3,4$；零因子 $2$ 不是幂零元（[G-55](#g-55)、[G-57](#g-57)）。
- $\mathbb Z$：$2$ 既不是单位也不是零因子（无限环，[G-58](#g-58)）；整环但不是域。
- $\Big\{\begin{pmatrix}a&b\\b&a\end{pmatrix}\Big\}$：形状像 $\mathbb C$ 的矩阵模型，却有零因子（[G-51](#g-51)）。
- $2\mathbb Z$：没有单位元的环，子环不必含幺（[G-51](#g-51)）。
- $S_3$ 上的 $x\mapsto x^2$ 不是同态：非交换群的自同态在逐点运算下不封闭（[G-50](#g-50)）。

---

## <a id="skip"></a>3. SKIP

- [题 (5)(a)](hw07-stepwise.md#p-5)：[F-38(iii)](../foundations.md#f-38)（含单位的理想是全环）的直接推论，作为"域是单环"的实例写进 [G-54(i)](#g-54) 的触发信号，没有独立的胶水。

---

## <a id="topics"></a>4. 专题小结

### <a id="topic-n"></a>专题 N：构造环与识别环同构

- **方法模板：**
  1. 验证一个集合是环：若它在某个已知环里，用子环判别（对减法、乘法封闭）；否则逐条验证环公理。结合律最难，优先找"基元构成已知的群 + 双线性"或"矩阵实现"（搬运原理）。
  2. 识别同构：写出候选映射，验证双射、保持加法、保持乘法（保持乘法要真算）；含幺时看是否保幺。
  3. 自同态环：$\operatorname{End}(\mathbb Z)\cong\mathbb Z$、$\operatorname{End}(\mathbb Z_n)\cong\mathbb Z_n$（$f\mapsto f(1)$）；$\operatorname{End}(\mathbb Z^r)\cong M_r(\mathbb Z)$（$f\mapsto$ 矩阵）。
  4. 除环：写出共轭与范数，$a\bar a=N(a)$ 给出逆元；证明非交换要举出具体的一对。
- **常见环的模型：**

| 环 | 模型 | 说明 |
|---|---|---|
| $\mathbb C$ | $\begin{pmatrix}a&b\\-b&a\end{pmatrix}\subseteq M_2(\mathbb R)$ | $\lvert z\rvert^2=\det$，$\bar z$ 对应转置 |
| $\mathbb H$ | $\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}\subseteq M_2(\mathbb C)$ | $N(a)=\det$；非交换除环 |
| $\operatorname{End}(\mathbb Z)$ | $\mathbb Z$ | $f\mapsto f(1)$；单位群 $\{\pm\mathrm{id}\}$ |
| $\operatorname{End}(\mathbb Z_n)$ | $\mathbb Z_n$ | 单位群 $\operatorname{Aut}(\mathbb Z_n)\cong U(n)$（$n\ge2$） |
| $\operatorname{End}(\mathbb Z^2)$ | $M_2(\mathbb Z)$ | 不交换 |

- **易错点：** 只验证保加法与双射不够；结合律不能跳过；子环不必含原环的 1；形状相似的矩阵环不一定同构（$\begin{pmatrix}a&b\\b&a\end{pmatrix}$ 有零因子）。
- **对应卡片：** [G-50](#g-50)、[G-51](#g-51)、[G-52](#g-52)、[G-41](hw03-diff.md#g-41)、[F-42](../foundations.md#f-42)。
- **例题：** [题 (1)](hw07-stepwise.md#p-1)[(2)](hw07-stepwise.md#p-2)[(3)](hw07-stepwise.md#p-3)；[补充题 S1](hw07-stepwise.md#p-s1)、[S2](hw07-stepwise.md#p-s2)；[hw03 (S4)](hw03-stepwise.md#p-s4)（$\operatorname{Aut}(\mathbb Z_n)\cong U(n)$）。

### <a id="topic-o"></a>专题 O：理想的判别与运算

- **方法模板：**
  1. 证"是理想"：含 0、对减法封闭、对左右乘 $R$ 中元素封闭，三条逐一验证；交、升链之并、和、积都这样验证。
  2. 并：取 $x\in I\setminus J$、$y\in J\setminus I$，看 $x+y$；结论是"一个包含另一个"。
  3. 在 $\mathbb Z$ 中：和对应 $\gcd$，交对应 $\operatorname{lcm}$，积对应乘积。
  4. $IJ\subseteq I\cap J$；交换含幺环中 $I+J=R$ 时取等号。
- **易错点：** 链条件不能删；$IJ$ 是有限和之集；"$R$ 交换含幺且 $I+J=R$" 是 $IJ=I\cap J$ 的充分条件，逆命题一般不成立（$\mathbb Z_6$ 中 $I=J=(3)$：$IJ=(3)=I\cap J$，但 $I+J=(3)\neq\mathbb Z_6$）。
- **对应卡片：** [G-53](#g-53)、[G-30](#patch-g-30)（补丁）、[F-39](../foundations.md#f-39)。
- **例题：** [题 (4)](hw07-stepwise.md#p-4)；[补充题 S3](hw07-stepwise.md#p-s3)；[hw02 (S4)](hw02-stepwise.md#p-s4)（两个子群之并）。

### <a id="topic-p"></a>专题 P：单环

- **方法模板：**
  1. 取理想中的非零元，设法"放大"成单位：域中它本身就是单位；矩阵环（系数环 $R$ 含幺）中用 $E_{pi}AE_{jq}=a_{ij}E_{pq}$ 把一个非零元素搬到任意位置，乘 $a_{ij}^{-1}$，再求和得 $I_n$。
  2. 含单位的理想是全环。
  3. 系数环 $R$ 含幺但不是除环时，$M_n(R)$ 的理想是 $M_n(I)$：先求 $R$ 的理想（[G-54(iii)](#g-54)）。
- **易错点：** 单环只管双边理想；非交换时单环不一定是除环（$M_2(\mathbb R)$）；单环要求 $R\neq\{0\}$；矩阵单位法与"理想为 $M_n(I)$"都要求系数环含幺（本库的环不要求含幺）：加法群为 $\mathbb Z_2$、乘法恒为零的环 $R$ 上，$M_2(R)$ 的乘法也恒为零，任意加法子群都是理想，例如 $\Big\{\begin{pmatrix}a&0\\0&0\end{pmatrix}:a\in R\Big\}$ 是理想，但它有 2 个元素，不等于 $M_2(\{0\})$（1 个元素）或 $M_2(R)$（16 个元素）。
- **对应卡片：** [G-54](#g-54)、[F-38](../foundations.md#f-38)、[F-39](../foundations.md#f-39)。
- **例题：** [题 (5)](hw07-stepwise.md#p-5)；[补充题 S4](hw07-stepwise.md#p-s4)。

### <a id="topic-q"></a>专题 Q：求全部环同态

- **方法模板：**
  1. 出发环由 1 生成（$\mathbb Z$、$\mathbb Z_m$）：环同态由 $e=f(1)$ 决定。
  2. 先列群同态的条件（$\mathbb Z_m$ 出发：$me=0$），再加环的条件 $e^2=e$。
  3. 出发环还有别的生成元（如 $\mathbb Z[i]$）：再看生成元满足的关系（$i^2=-1$ ⇒ $f(i)^2=-e$）。
  4. 核在出发环中：$\ker f_e=\langle n/\gcd(n,e)\rangle$；出发环有限时检验 $\lvert\ker\rvert\cdot\lvert\operatorname{im}\rvert=\lvert R\rvert$。
- **结果表：**

| 问题 | 幂等元 $e$ | 环同态 |
|---|---|---|
| $\mathbb Z_{12}\to\mathbb Z_{18}$ | $0,9$ | $0$（核 $\mathbb Z_{12}$）；$k\mapsto9k$（核 $\langle2\rangle$） |
| $\mathbb Z_6\to\mathbb Z_6$ | $0,1,3,4$ | $0$；$\mathrm{id}$；$k\mapsto3k$（核 $\langle2\rangle$）；$k\mapsto4k$（核 $\langle3\rangle$） |
| $\mathbb Z\to\mathbb Z_n$ | $\mathbb Z_n$ 的全部幂等元 | $2^r$ 个（$r$ 为 $n$ 的不同素因子个数） |
| $\mathbb Z[i]\to\mathbb Z_5$ | $0,1$ | $0$；$a+bi\mapsto a+2b$；$a+bi\mapsto a+3b$ |

- **易错点：** 先说明是否要求保幺；群同态个数 $\gcd(m,n)$ 不是环同态个数；目标为整环时 $e\in\{0,1\}$。
- **对应卡片：** [G-55](#g-55)、[G-41](#patch-g-41)（补丁）、[F-40](../foundations.md#f-40)。
- **例题：** [题 (6)](hw07-stepwise.md#p-6)；[补充题 S5](hw07-stepwise.md#p-s5)；[hw03 (3)](hw03-stepwise.md#p-3)（同一对 $\mathbb Z_{12}\to\mathbb Z_{18}$ 的群同态）。

### <a id="topic-r"></a>专题 R：理想对应、素理想与极大理想

- **适用范围：** 下面的判别（素 ⇔ 商环为整环，极大 ⇔ 商环为域，极大 ⇒ 素）都在交换含幺环中使用，与 [G-56(iii)(iv)](#g-56) 一致。
- **方法模板：**
  1. 满同态 $f$、$J\supseteq\ker f$：用 $f^{-1}(f(J))=J$ 与满射提升元素，逐条搬运定义（真理想、素、极大）。
  2. 判别 $I$ 素（极大）：看 $R/I$ 是不是整环（域）；先找一个核恰为 $I$ 的满同态，确定 $R/I$。
  3. 求 $\mathbb Z_n$（或其他商环）的素理想、极大理想：对 $\pi:\mathbb Z\to\mathbb Z_n$ 用对应定理，转到 $\mathbb Z$ 中含 $n\mathbb Z$ 的素（极大）理想 $p\mathbb Z$。
  4. 证明不是主理想：假设等于 $(g)$，用次数、整除、常数项导出矛盾。
- **易错点：** "满"与"含核"缺一不可；交换含幺环中极大 ⇒ 素，反之不然；主理想的像是主理想，原像不一定是（即使含核）；去掉"含幺"后商环判别与"极大 ⇒ 素"都会失效：加法群为 $\mathbb Z_2$、乘法恒为零的交换环 $R$ 只有 $\{0\}$、$R$ 两个理想，所以 $\{0\}$ 是极大理想，但非零元 $a$ 满足 $a^2=0\in\{0\}$，$\{0\}$ 不是素理想，$R/\{0\}\cong R$ 也不是域。
- **对应卡片：** [G-56](#g-56)、[G-54(i)](#g-54)、[F-40](../foundations.md#f-40)、[F-41](../foundations.md#f-41)、[F-43](../foundations.md#f-43)。
- **例题：** [题 (7)](hw07-stepwise.md#p-7)[(8)](hw07-stepwise.md#p-8)；[补充题 S6](hw07-stepwise.md#p-s6)。

### <a id="topic-s"></a>专题 S：零因子、单位与有限环

- **方法模板：**
  1. 有限交换含幺环（$1\neq0$）中的非零元 $a$：看乘法映射 $\lambda_a:x\mapsto ax$，单 ⇒ 满 ⇒ 可逆，不单 ⇒ 零因子（[G-58](#g-58)）。
  2. $\mathbb Z_n$：按 $\gcd(a,n)$ 分出单位与零因子，按"$n$ 的每个素因子整除 $a$"判幂零。
  3. 有限整环是域；有限交换含幺环的素理想都极大。
- **$\mathbb Z_{36}$ 一览：**

| 项目 | 结果 |
|---|---|
| 单位（12 个） | $1,5,7,11,13,17,19,23,25,29,31,35$ |
| 零因子（23 个） | 其余非零元，即 2 或 3 的非零倍数 |
| 幂零元（6 个） | $0,6,12,18,24,30$ |
| 理想（9 个） | $\langle d\rangle$，$d=1,2,3,4,6,9,12,18,36$ |
| 素理想 = 极大理想 | $\langle2\rangle$、$\langle3\rangle$ |

- **易错点：** 0 不算零因子；单位与零因子不相交；有限性不能删（$\mathbb Z$ 中的 2）。
- **对应卡片：** [G-58](#g-58)、[G-57](#g-57)、[F-38](../foundations.md#f-38)。
- **例题：** [题 (8)](hw07-stepwise.md#p-8)[(9)](hw07-stepwise.md#p-9)；[补充题 S7](hw07-stepwise.md#p-s7)。

---

## <a id="appendix"></a>附录：16 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw07-stepwise.md`，其中引用的基础事实见 `foundations.md`。环同态不要求保幺，零因子指非零元。

<a id="app-1"></a>**(1)** $\operatorname{End}(\mathbb Z)$ 在逐点加法与复合下是含幺环。每个自同态满足 $f(k)=kf(1)$，即 $f$ 就是"乘以 $f(1)$"；反之每个 $k\mapsto mk$ 都是自同态。于是 $\Phi:f\mapsto f(1)$ 是双射，且 $\Phi(f+g)=\Phi(f)+\Phi(g)$，$\Phi(f\circ g)=f(g(1))=g(1)f(1)=\Phi(f)\Phi(g)$，$\Phi(\mathrm{id})=1$。所以 $\operatorname{End}(\mathbb Z)=\{k\mapsto mk:m\in\mathbb Z\}\cong\mathbb Z$；它是交换的整环，单位群为 $\operatorname{Aut}(\mathbb Z)=\{\pm\mathrm{id}\}$。∎（[G-50](#g-50)）

<a id="app-2"></a>**(2)** 代入乘法公式得乘法表：$i^2=j^2=k^2=-1$，$ij=k=-ji$，$jk=i=-kj$，$ki=j=-ik$。加法逐分量进行，$(\mathbb H,+)\cong\mathbb R^4$ 是交换群。乘法公式恰是乘法表的实双线性延拓，所以分配律成立，实数可以提出且与一切元素交换，$1$ 是单位元。$\{\pm1,\pm i,\pm j,\pm k\}$ 在这个乘法下就是 $Q_8$，所以基元满足结合律，再按三个因子的分量展开得 $(ab)c=a(bc)$。于是 $\mathbb H$ 是含幺环；$ij=k\neq-k=ji$，不交换。令 $\bar a=a_0-a_1i-a_2j-a_3k$，直接计算得 $a\bar a=\bar aa=N(a)=a_0^2+a_1^2+a_2^2+a_3^2$；$a\neq0$ 时 $N(a)>0$，$a^{-1}=\bar a/N(a)$。所以 $\mathbb H$ 是非交换的除环。另证：$\phi:\mathbb H\to M_2(\mathbb C)$ 是保持运算的单射（[补充题 S2](hw07-stepwise.md#p-s2)(b)，其证明不用结合律），环公理从矩阵环继承。∎（[G-52](#g-52)、[G-51](#g-51)）

**注记（四元数的应用，只作介绍，不证明）：**
- 历史：1843 年 10 月 16 日，哈密尔顿在都柏林的布鲁姆桥（Broom Bridge）上想到 $i^2=j^2=k^2=ijk=-1$，并把它刻在了桥上。
- 三维旋转：把 $\mathbb R^3$ 等同于纯四元数 $xi+yj+zk$。单位四元数 $q=\cos\frac\theta2+\sin\frac\theta2\,(u_1i+u_2j+u_3k)$（$u_1^2+u_2^2+u_3^2=1$）通过 $v\mapsto qv\bar q$ 给出绕轴 $(u_1,u_2,u_3)$ 转角 $\theta$ 的旋转；$q$ 与 $-q$ 给出同一个旋转（单位四元数群二重覆盖旋转群 $SO(3)$）。
- 控制与工程：航天器、无人机、机器人的姿态表示与姿态控制常用单位四元数：只有四个参数，没有欧拉角的"万向节锁"奇异性，数值误差也只需重新归一化；计算机图形学与动画用四元数的球面线性插值（slerp）做平滑旋转。
- 数学：Frobenius 定理指出，实数域上有限维的结合除代数只有 $\mathbb R$、$\mathbb C$、$\mathbb H$；Euler 四平方恒等式（[补充题 S2](hw07-stepwise.md#p-s2)）是证明 Lagrange 四平方定理（每个正整数都是四个整数的平方和）的关键一步。

<a id="app-3"></a>**(3)** $M(a,b)-M(c,d)=M(a-c,b-d)$，$M(a,b)M(c,d)=M(ac-bd,ad+bc)$，$I_2=M(1,0)\in R$，所以 $R$ 是 $M_2(\mathbb R)$ 的交换含幺子环，在矩阵的加法和乘法下构成环。$\varphi(a+bi)=M(a,b)$ 是双射、保持加法；由 $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$，它也保持乘法，且 $\varphi(1)=I_2$。所以 $\mathbb C\cong R$。∎（[G-51](#g-51)）

<a id="app-4"></a>**(4)** (a) 交集含 0、对减法封闭；若 $x$ 在每个 $I_\lambda$ 中，则 $rx,xr$ 也在每个 $I_\lambda$ 中。所以交是理想。(b) 一个包含另一个时，并就是较大的那个。反之若 $I\cup J$ 是理想而两者互不包含，取 $x\in I\setminus J$、$y\in J\setminus I$：$x+y\in I$ 推出 $y\in I$，$x+y\in J$ 推出 $x\in J$，矛盾。(c) $x\in I_a$、$y\in I_b$ 时二者都在 $I_{\max(a,b)}$ 中，所以 $x-y$ 在并中；$rx,xr\in I_a$。所以升链之并是理想。∎（[G-53](#g-53)、[G-30](#patch-g-30) 补丁）

<a id="app-5"></a>**(5)** (a) $\mathbb R$ 是域，非零理想含非零元，即含单位，所以等于 $\mathbb R$；$\mathbb R$ 只有平凡理想，是单环。(b) 设理想 $\mathcal I$ 含非零矩阵 $A$，$a_{ij}\neq0$。则 $E_{pi}AE_{jq}=a_{ij}E_{pq}\in\mathcal I$，左乘标量矩阵 $a_{ij}^{-1}I_n$ 得一切 $E_{pq}\in\mathcal I$，于是 $I_n=\sum_pE_{pp}\in\mathcal I$，$\mathcal I=M_n(\mathbb R)$。所以 $M_n(\mathbb R)$ 是单环。∎（[G-54](#g-54)）

<a id="app-6"></a>**(6)** 环同态首先是群同态，形如 $k\mapsto kb$，且 $18\mid12b$，即 $b\in\{0,3,6,9,12,15\}$；又要 $b=f(1)=f(1)^2=b^2$。在 $\mathbb Z_{18}$ 中这 6 个数的平方依次为 $0,9,0,9,0,9$，所以 $b=0$ 或 $9$，而这两个确实给出环同态（$klb=klb^2$）。结果：零同态，核为 $\mathbb Z_{12}$；$k\mapsto9k$，核为 $\{k:18\mid9k\}=\{0,2,4,6,8,10\}=\langle2\rangle$，像为 $\{0,9\}$。两者都不保幺；保幺的环同态不存在，因为 $\mathbb Z_{18}$ 中 $12\cdot1\neq0$。∎（[G-55](#g-55)、[G-41](#patch-g-41) 补丁）

<a id="app-7"></a>**(7)** 记 $K=\ker f\subseteq J$。$f(J)$ 是理想，$f^{-1}(f(J))=J+K=J$，从而 $J=R\iff f(J)=S$。(a) $J=aR$ 时 $f(J)=f(a)f(R)=f(a)S$。(b) 若 $J$ 素，$uv\in f(J)$，取原像 $x,y$，则 $xy\in f^{-1}(f(J))=J$，所以 $x$ 或 $y$ 在 $J$ 中，$u$ 或 $v$ 在 $f(J)$ 中；反之若 $f(J)$ 素，$xy\in J$ 时 $f(x)f(y)\in f(J)$，所以 $f(x)$ 或 $f(y)$ 在 $f(J)$ 中，$x$ 或 $y$ 在 $f^{-1}(f(J))=J$ 中。(c) $J'\mapsto f(J')$ 是 $R$ 中含 $K$ 的理想到 $S$ 的理想的保序双射（逆为 $f^{-1}$），所以 $J$ 与 $R$ 之间没有别的理想 $\iff$ $f(J)$ 与 $S$ 之间没有别的理想。反例：$\varepsilon:\mathbb Z[x]\to\mathbb Z$，$p\mapsto p(0)$ 是满同态，核为 $(x)$；$J=(2,x)\supseteq(x)$，$\varepsilon(J)=2\mathbb Z$ 是主理想。但若 $(2,x)=(g)$，由 $g\mid2$ 知 $g$ 是常数，由 $g\mid x$ 知 $g=\pm1$，于是 $1\in(2,x)$，而 $(2,x)$ 中元素的常数项都是偶数，矛盾。所以 $J$ 不是主理想，(a) 的逆命题不成立。∎（[G-56](#g-56)）

<a id="app-8"></a>**(8)** $\gcd(a,36)=1$ 时由 Bézout 得逆元；$a\neq0$、$g=\gcd(a,36)>1$ 时 $a\cdot\frac{36}g=0$，$a$ 是零因子；单位不是零因子。所以单位为 $1,5,7,11,13,17,19,23,25,29,31,35$（12 个），零因子为 $2,3,4,6,8,9,10,12,14,15,16,18,20,21,22,24,26,27,28,30,32,33,34$（23 个）。$\mathbb Z_{36}$ 的理想就是加法子群 $\langle d\rangle$（$d\mid36$）。$\langle2\rangle$、$\langle3\rangle$ 是素理想（$p\mid ab\Rightarrow p\mid a$ 或 $p\mid b$），且含它们的理想只有自己和全环，所以也是极大理想；$d=4,6,9,12,18,36$ 时写 $d=pt$（$p$ 素，$1<t<d$），则 $pt\in\langle d\rangle$、$p,t\notin\langle d\rangle$，且 $\langle d\rangle\subsetneq\langle p\rangle$，既不素也不极大；$\langle1\rangle$ 不是真理想。所以素理想 = 极大理想 = $\langle2\rangle,\langle3\rangle$。另证：对 $\pi:\mathbb Z\to\mathbb Z_{36}$ 用[题 (7)](hw07-stepwise.md#p-7)，转到 $\mathbb Z$ 中含 $36\mathbb Z$ 的素理想 $2\mathbb Z$、$3\mathbb Z$。∎（[G-57](#g-57)、[G-56](#g-56)、[G-36](#patch-g-36) 补丁）

<a id="app-9"></a>**(9)** 设 $a\neq0$。若 $x\mapsto ax$ 是单射，则因 $R$ 有限它也是满射，有 $b$ 使 $ab=1$，$a$ 是单位；否则有 $x\neq y$ 使 $ax=ay$，$a(x-y)=0$，$a$ 是零因子。单位不是零因子，所以恰居其一。有限性不能删：$\mathbb Z$ 中的 $2$。∎（[G-58](#g-58)）

<a id="app-s1"></a>**(S1)** (a) 自同态 $f$ 满足 $f(k)=kf(1)$，且每个 $b$ 给出自同态 $k\mapsto kb$；$f\mapsto f(1)$ 保持加法，且 $f(g(1))=g(1)f(1)$，所以是环同构 $\operatorname{End}(\mathbb Z_n)\cong\mathbb Z_n$。单位对应单位：$\operatorname{Aut}(\mathbb Z_n)\cong U(\mathbb Z_n)=U(n)$。(b) $f\mapsto$（以 $f(e_1),f(e_2)$ 为列的矩阵）是双射，把逐点加法变成矩阵加法，把复合变成矩阵乘法，所以 $\operatorname{End}(\mathbb Z^2)\cong M_2(\mathbb Z)$；$E_{12}E_{21}\neq E_{21}E_{12}$，不交换。∎（[G-50](#g-50)）

<a id="app-s2"></a>**(S2)** (a) 直接计算得 $a\bar a=\bar aa=N(a)$；共轭在基元上满足 $\overline{xy}=\bar y\bar x$，由双线性得 $\overline{ab}=\bar b\bar a$；于是 $N(ab)=ab\bar b\bar a=N(a)N(b)$，按分量写出即 Euler 四平方恒等式。(b) $\phi$ 实线性、单射，$\phi(i),\phi(j),\phi(k)$ 满足同一张乘法表，由双线性得 $\phi(ab)=\phi(a)\phi(b)$；$\det\phi(a)=\lvert z\rvert^2+\lvert w\rvert^2=N(a)$。(c) $x^2=(x_0^2-x_1^2-x_2^2-x_3^2)+2x_0(x_1i+x_2j+x_3k)$；$x^2=-1$ 迫使 $x_0=0$、$x_1^2+x_2^2+x_3^2=1$，解集是单位球面，有无穷多个点。∎（[G-52](#g-52)、[G-51](#g-51)）

<a id="app-s3"></a>**(S3)** (a) 逐条验证理想判别法；$xy$ 同时属于 $I$（$I$ 是右理想）与 $J$（$J$ 是左理想），所以 $IJ\subseteq I\cap J$。(b) 写 $1=x_0+y_0$，则 $z\in I\cap J$ 时 $z=x_0z+zy_0\in IJ$。(c) $(m)+(n)$ 由 $\gcd$ 生成（Bézout），$(m)\cap(n)$ 是公倍数之集 $(\operatorname{lcm})$，$(m)(n)=(mn)$；$I=J=(2)$ 时 $IJ=(4)\neq(2)=I\cap J$。∎（[G-53](#g-53)）

<a id="app-s4"></a>**(S4)** (a) 域中非零元可逆，所以非零理想是全环；反之只有平凡理想时，$a\neq0$ 给出 $aR=R$，$a$ 可逆。(b) $M_n(I)$ 是理想；对理想 $\mathcal A$，取 $I=\{a:aE_{11}\in\mathcal A\}$，由 $E_{1i}AE_{j1}=a_{ij}E_{11}$ 与 $E_{i1}(aE_{11})E_{1j}=aE_{ij}$ 得 $\mathcal A=M_n(I)$。所以 $M_n(\mathbb Z)$ 的理想为 $M_n(m\mathbb Z)$（$m\ge0$）。(c) $BA$ 的第二列为 $B$ 乘以 $A$ 的第二列，所以 $L$ 是左理想；$E_{11}E_{12}=E_{12}\notin L$，不是右理想。$M_2(\mathbb R)$ 是单环，但 $E_{11}$ 是零因子，不是除环，所以 (a) 中"交换"不能删去。∎（[G-54](#g-54)）

<a id="app-s5"></a>**(S5)** (a) 环同态是群同态 $k\mapsto ke$（$me=0$），且 $e=f(1)$ 幂等；反之 $e^2=e$ 时 $(ke)(le)=kle$。保幺要 $e=1$，需要 $n\mid m$。(b) $\mathbb Z_6$ 的幂等元为 $0,1,3,4$，得 4 个同态：$0$、$\mathrm{id}$、$k\mapsto3k$（核 $\{0,2,4\}$）、$k\mapsto4k$（核 $\{0,3\}$）。(c) $\mathbb Z\to\mathbb Z_n$ 的环同态由幂等元 $f(1)$ 决定；$e$ 幂等 $\iff$ 每个 $p_i^{a_i}$ 整除 $e$ 或 $e-1$，由中国剩余定理共 $2^r$ 个。(d) $\mathbb Z_5$ 是整环，$f(1)\in\{0,1\}$；$f(1)=1$ 时 $f(i)^2=-1$，$f(i)\in\{2,3\}$，而 $a+bi\mapsto a+bt$（$t=2,3$）确实是环同态。共 3 个。∎（[G-55](#g-55)）

<a id="app-s6"></a>**(S6)** (a) 对 $\pi:R\to R/I$ 用[题 (7)](hw07-stepwise.md#p-7)：$I$ 素（极大）$\iff\{0\}$ 是 $R/I$ 的素（极大）理想 $\iff R/I$ 是整环（域）。(b) $\mathbb Z/n\mathbb Z\cong\mathbb Z_n$：$n=0$ 得整环而非域，$n=p$ 得域，$n$ 为合数时有零因子。所以素理想为 $(0)$、$(p)$，极大理想为 $(p)$。(c) $\mathbb Z[x]/(x)\cong\mathbb Z$，所以 $(x)$ 素而不极大；$\mathbb Z[x]/(2,x)\cong\mathbb Z_2$，所以 $(2,x)$ 极大；它不是主理想，见[题 (7)](hw07-stepwise.md#p-7)。∎（[G-56](#g-56)）

<a id="app-s7"></a>**(S7)** (a) 由[题 (9)](hw07-stepwise.md#p-9)，有限整环的非零元都是单位。(b) $R/P$ 是有限整环，因而是域。(c) $\gcd(a,n)=1$ 时由 Bézout 可逆；$a\neq0$、$g=\gcd(a,n)>1$ 时 $a\cdot\frac ng=0$。$a^k=0$ 迫使 $n$ 的每个素因子整除 $a$；反之 $\operatorname{rad}(n)\mid a$ 时 $a^K=0$（$K$ 为最大指数）。$\mathbb Z_{36}$ 的幂零元为 $0,6,12,18,24,30$。∎（[G-58](#g-58)、[G-57](#g-57)）
