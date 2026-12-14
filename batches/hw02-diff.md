# 第二次作业 · 中层引理 Diff（对 v0.4：G-01~G-34）

> 输入：《抽象代数第二次作业》(2026-09-24)，原题 11 道；另补经典题 5 道（S1~S5，题面见下，按专题分组）。只有题目、没有解答，所以先给出严谨证明（见附录），再从中提取引理。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×4（G-35~G-38）｜PATCH ×7（G-03、G-05、G-09、G-12、G-20、G-30、常驻反例池）｜SKIP 2 项（(2)、(8)(b)）｜专题 4 个（A~D，见 §4）。
> 每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。依据中的 F-xx（本批新增 F-26、F-27）以及部分 G-xx 的证明见 `foundations.md`；其余 G-xx 的证明见各卡片所在的批次。

## <a id="supplement"></a>补充题（经典题，非作业原题）

按专题分组：每组先列出属于该专题的原题，再写出补充题的完整题面。专题字母跨批次续编，本批为 A~D。

- **专题 A　元素的阶**（原题：[题 (1)](hw02-stepwise.md#p-1)[(10)](hw02-stepwise.md#p-10)）
  - **(S1)** 证明：有限群中阶大于 2 的元素个数为偶数；由此推出：偶数阶群必有 2 阶元（不用 Cauchy 定理）。
  - **(S2)** 设 $a\in G$，$\operatorname{ord}a=mn$，$\gcd(m,n)=1$。证明：存在唯一的一对 $b,c\in G$，使 $a=bc=cb$，$\operatorname{ord}b=m$，$\operatorname{ord}c=n$；并且 $b,c$ 都是 $a$ 的幂。
- **专题 B　循环群计数**（原题：[题 (4)](hw02-stepwise.md#p-4)）
  - **(S3)** 设 $G$ 是 $n$ 阶群，且对 $n$ 的每个正因子 $d$，$G$ 至多有一个 $d$ 阶子群。证明 $G$ 是循环群。
- **专题 C　子群结构与有限性**（原题：[题 (2)](hw02-stepwise.md#p-2)[(3)](hw02-stepwise.md#p-3)[(5)](hw02-stepwise.md#p-5)）
  - **(S4)** 证明：群 $G$ 不能是两个真子群的并；并举例说明 $G$ 可以是三个真子群的并。
- **专题 D　证明子群正规**（原题：[题 (6)](hw02-stepwise.md#p-6)[(7)](hw02-stepwise.md#p-7)[(8)](hw02-stepwise.md#p-8)[(9)](hw02-stepwise.md#p-9)[(11)](hw02-stepwise.md#p-11)）
  - **(S5)** 设 $N\trianglelefteq G$，$[G:N]=n$ 有限。证明：对一切 $g\in G$ 有 $g^n\in N$。并举例说明 $N$ 不正规时结论可能不成立。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | $(a^{-1})^m=(a^m)^{-1}$；$ba=a^{-1}(ab)a$，共轭保持阶 | 同阶要比较"使幂为 $e$ 的正整数"整个集合（含阶无限）；$ab$ 与 $ba$ 共轭 | ADD [G-35](#g-35) |
| <a id="tbl-2"></a>(2) | $\lvert H\cap K\rvert$ 整除 $\gcd(\lvert H\rvert,\lvert K\rvert)=1$ | — | SKIP（[F-04](../foundations.md#f-04) 已覆盖） |
| <a id="tbl-3"></a>(3) | 任取 $a\neq e$ 得 $\langle a\rangle=G$；无限阶有 $\langle a^2\rangle$，合数阶有 $\langle a^s\rangle$ | "平凡子群"指 $\{e\}$ 与 $G$；一元群要单列 | ADD [G-37](#g-37) |
| <a id="tbl-4"></a>(4) | $\operatorname{ord}g^k=n/\gcd(n,k)$；$d$ 阶子群唯一；用 $\varphi$、$\tau$ 计数 | $d$ 阶子群被 $\{x:x^d=e\}$ 夹死；$\varphi$ 的积性 | ADD [G-36](#g-36) |
| <a id="tbl-5"></a>(5) | $\mu_\infty$ 无限而没有无限阶元；有无限阶元时 $\langle g^m\rangle$ 两两不同，否则 $G=\bigcup_x\langle x\rangle$ | 必须分两种情形；有限个有限集之并有限 | 并入 [G-37](#g-37) |
| <a id="tbl-6"></a>(6) | $b(A\cap B)b^{-1}\subseteq A\cap B$；$AB=BA$；$A\trianglelefteq AB$ | 只需 $B\le N_G(A)$；$AB$ 是子群 ⇔ $AB=BA$；第二同构定理 | ADD [G-38](#g-38) |
| <a id="tbl-7"></a>(7) | 交：逐元共轭；积：[F-16(ii)](../foundations.md#f-16) | — | 并入 [G-38](#g-38) |
| <a id="tbl-8"></a>(8) | (a) $(ncn^{-1})a(ncn^{-1})^{-1}=a$；(b) 定义 | $C_G(A)$ 是 $N_G(A)\to\operatorname{Aut}(A)$ 的核 | (a) PATCH [G-05](../lemma-library.md#g-05)；(b) SKIP（[F-09(ii)](../foundations.md#f-09)） |
| <a id="tbl-9"></a>(9) | $gNg^{-1}$ 仍是 $r$ 阶子群 | 唯一性 ⇒ 特征 ⇒ 正规；$G$ 可以无限 | PATCH [G-03](../foundations.md#g-03) |
| <a id="tbl-10"></a>(10) | $f(a)^n=f(a^n)=e'$ | 一般同态只给出整除 | 并入 [G-35](#g-35) |
| <a id="tbl-11"></a>(11) | $\operatorname{ord}(aN)$ 同时整除 $\operatorname{ord}a$ 与 $[G:N]$ | 与 [G-20](hw06-diff.md#g-20) 主命题一致 | PATCH [G-20](hw06-diff.md#g-20) |
| <a id="tbl-s1"></a>(S1) | $x\leftrightarrow x^{-1}$ 配对，不动点为 $x^2=e$ 的解 | $G$ 有限才能做减法 | 并入 [G-35](#g-35) |
| <a id="tbl-s2"></a>(S2) | $um+vn=1$，$b=a^{vn}$，$c=a^{um}$ | 唯一性要用 $b',c'$ 交换 | PATCH [G-09](../foundations.md#g-09) |
| <a id="tbl-s3"></a>(S3) | $\psi(d)\le\varphi(d)$，$\sum\psi(d)=\sum\varphi(d)=n$ | 同阶元全在唯一的 $d$ 阶子群里 | PATCH [G-12](../lemma-library.md#g-12) |
| <a id="tbl-s4"></a>(S4) | $h\in H\setminus K$，$k\in K\setminus H$ ⇒ $hk\notin H\cup K$ | 先排除 $H\subseteq K$ | PATCH [G-30](hw04-diff.md#g-30) |
| <a id="tbl-s5"></a>(S5) | $(gN)^n=N$ | 需要 $N$ 正规；一般子群改用 $g^{n!}$ | 并入 [G-20](#patch-g-20) 补丁 |

---

## 1. ADD

### <a id="g-35"></a>[ADD] G-35 [证循环 / 阶] 元素阶的不变性与同态像
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-35)

<details><summary>被引用于 14 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw02 Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (10)](#tbl-10) · [拆解表 (S1)](#tbl-s1) · [反例池补丁](#patch-pool) · [专题 A](#topic-a) · [附录 (1)](#app-1) · [附录 (10)](#app-10) · [附录 (S1)](#app-s1)

**hw02 逐步**：[(1)](hw02-stepwise.md#p-1) · [(10)](hw02-stepwise.md#p-10) · [(S1)](hw02-stepwise.md#p-s1)

**hw03 Diff**：[G-41 卡](hw03-diff.md#g-41) · [专题 G](hw03-diff.md#topic-g)

</details>
<!-- gen:end -->


- **精确命题：** 设 $G$ 是群。
  - (i)（保持阶的变换）对 $a,b,g\in G$：$\operatorname{ord}a^{-1}=\operatorname{ord}a$；$\operatorname{ord}(gag^{-1})=\operatorname{ord}a$；$ba=a^{-1}(ab)a$，所以 $\operatorname{ord}(ab)=\operatorname{ord}(ba)$。更一般地，$a_1a_2\cdots a_k$ 与它的每个循环移位 $a_j\cdots a_ka_1\cdots a_{j-1}$ 共轭，因而同阶。以上都含阶无限的情形。
  - (ii)（同态像）设 $f:G\to G'$ 是同态。若 $\operatorname{ord}a$ 有限，则 $\operatorname{ord}f(a)$ 有限且整除 $\operatorname{ord}a$；若 $f$ 是单射，则 $\operatorname{ord}f(a)=\operatorname{ord}a$。推论：若 $G'$ 有限且 $\gcd(\operatorname{ord}a,\lvert G'\rvert)=1$，则 $f(a)=e'$；若 $G$ 由这样的元素生成，则 $f$ 是平凡同态。
  - (iii)（配对计数）若 $G$ 有限，则阶大于 2 的元素个数为偶数；若 $\lvert G\rvert$ 还是偶数，则 $\#\{x:x^2=e\}$ 为偶数，从而 $G$ 有 2 阶元。
- **考场触发信号：** "证明 $a$ 与 $a^{-1}$、$ab$ 与 $ba$、$abc$ 与 $bca$ 同阶"；"同态像或商群中元素的阶"；"证明 $G\to G'$ 只有平凡同态"；"偶数阶群有 2 阶元（不用 Cauchy）"；"有限群中阶大于 2 的元素个数的奇偶性"。
- **一句话复现锚点：** 两元同阶 ⇔ "使幂等于单位元的正整数"集合相同。取逆、共轭、自同构、单同态都保持幂，且只把 $e$ 对应到 $e$，所以保持阶；$ba=a^{-1}(ab)a$。一般同态只给出 $f(a)^n=e'$，所以只能推出整除。配对 $x\leftrightarrow x^{-1}$ 的不动点恰是 $x^2=e$ 的解。

- **详细证明：**

    **(i)**

    1. 对正整数 $m$，$(a^{-1})^m=(a^m)^{-1}$，所以 $(a^{-1})^m=e\iff a^m=e$，从而 $\operatorname{ord}a^{-1}=\operatorname{ord}a$。
        - 【依据】指数律；阶的定义（两个"使幂等于 $e$ 的正整数"集合相同；集合为空时两者的阶都无限）。
    2. <a id="g-35-2"></a>$\operatorname{ord}(gag^{-1})=\operatorname{ord}a$。
        - 【依据】[F-02](../foundations.md#f-02)（共轭是自同构，保持阶，含阶无限的情形）。
    3. $ba=a^{-1}(ab)a$，所以 $\operatorname{ord}(ba)=\operatorname{ord}(ab)$。
        - 【依据】结合律；第 2 步（取 $g=a^{-1}$）。
    4. 记 $w=a_1\cdots a_k$，$u=a_1\cdots a_{j-1}$，则 $u^{-1}wu=a_j\cdots a_k\,a_1\cdots a_{j-1}$，所以循环移位与 $w$ 同阶。
        - 【依据】结合律（$u^{-1}u=e$ 消去 $w$ 的前段，$u$ 接到末尾）；第 2 步。

    **(ii)**

    5. <a id="g-35-5"></a>设 $\operatorname{ord}a=n$，则 $\operatorname{ord}f(a)$ 有限且整除 $n$；$f$ 是单射时两者相等。
        - 【依据】[F-26](../foundations.md#f-26)（(ii) 像的阶整除原阶；(iii) 单同态保持阶）。
    6. <a id="g-35-6"></a>若 $G'$ 有限且 $\gcd(n,\lvert G'\rvert)=1$，则 $\operatorname{ord}f(a)$ 同时整除 $n$ 与 $\lvert G'\rvert$，只能为 1，即 $f(a)=e'$。
        - 【依据】第 5 步；[F-01(iii)](../foundations.md#f-01)（在 $G'$ 中，元素的阶整除群的阶）。
    7. 若 $G=\langle S\rangle$，且 $S$ 的每个元素都满足第 6 步的条件，则 $S\subseteq\ker f$。$\ker f$ 是子群，所以 $G=\langle S\rangle\le\ker f$，$f$ 是平凡同态。
        - 【依据】第 6 步；同态的核是子群；$\langle S\rangle$ 是含 $S$ 的最小子群（生成子群的定义）。

    **(iii)**

    8. <a id="g-35-8"></a>设 $G$ 有限，$X=\{x:\operatorname{ord}x>2\}$。$\iota(x)=x^{-1}$ 把 $X$ 映到 $X$，$\iota^2=\mathrm{id}$，且在 $X$ 上没有不动点。群 $\{\mathrm{id},\iota\}$ 作用于 $X$，每条轨道 $\{x,x^{-1}\}$ 恰有 2 个元素，所以 $\lvert X\rvert$ 是偶数。
        - 【依据】第 1 步；$x^{-1}=x\iff x^2=e\iff\operatorname{ord}x\le2$（[F-01(i)](../foundations.md#f-01)）；轨道划分。
    9. <a id="g-35-9"></a>若 $\lvert G\rvert$ 为偶数，则 $\#\{x:x^2=e\}=\lvert G\rvert-\lvert X\rvert$ 是偶数；它至少为 1（含 $e$），所以至少为 2，$G$ 有 2 阶元。
        - 【依据】第 8 步；$G$ 有限，可以做减法；[F-01(i)](../foundations.md#f-01)。

- **隐藏胶水与易错点：**
  - ① 证"同阶"要同时处理阶无限的情形：比较的是"使幂等于单位元的正整数"整个集合，而不只是最小元。
  - ② $ab$ 与 $ba$ 同阶，但一般 $ab\neq ba$：$S_3$ 中 $(12)(13)=(132)$，$(13)(12)=(123)$。
  - ③ 循环移位保证同阶，任意重排不行：$S_3$ 中取 $a=(12)$、$b=(23)$、$c=(123)$，则 $abc=(132)$ 是 3 阶元，而 $acb=e$。
  - ④ 非单的同态只能推出"整除"。由此得常用判据：$G$ 由阶与 $\lvert G'\rvert$ 互素的元素生成时，$G\to G'$ 只有平凡同态。例如 $S_3$ 由 2 阶元生成，所以 $S_3\to\mathbb Z_3$ 只有平凡同态。
  - ⑤ (iii) 要求 $G$ 有限：无限群中不能做基数减法（C.7）。
- **条件边界与典型反例：**
  - (ii) 删"单"：$\mathbb Z_4\to\mathbb Z_2$（$k\mapsto k\bmod2$）把 4 阶元 $1$ 映成 2 阶元；$\mathbb Z\to\mathbb Z_n$ 把无限阶元映成有限阶元。
  - $\operatorname{ord}(ab)$ 不由 $\operatorname{ord}a$、$\operatorname{ord}b$ 决定：$S_3$ 中两个 2 阶元 $(12)$、$(13)$ 之积 $(132)$ 是 3 阶元；无限二面体群 $D_\infty$（例如 $\operatorname{Sym}(\mathbb Z)$ 中由 $x\mapsto-x$ 与 $x\mapsto1-x$ 生成的子群）中，两个 2 阶元之积 $x\mapsto x+1$ 是无限阶元。
  - (i) 的"循环移位"换成任意重排：见易错点③。
- **来源溯源：** [题 (1)](hw02-stepwise.md#p-1)、[题 (10)](hw02-stepwise.md#p-10)；[补充题 S1](hw02-stepwise.md#p-s1)。

### <a id="g-36"></a>[ADD] G-36 [证循环 / 计数] 循环群的子群格与计数
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-36)

<details><summary>被引用于 38 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw02 Diff**：[拆解表 (4)](#tbl-4) · [G-37 卡 第 3 步](#g-37-3) · [G-37 卡 第 4 步](#g-37-4) · [G-37 卡 第 6 步](#g-37-6) · [G-09 补丁 第 2 步](#patch-g-09-2) · [G-12 补丁](#patch-g-12) · [G-12 补丁 第 1 步](#patch-g-12-1) · [G-12 补丁 第 2 步](#patch-g-12-2) · [G-12 补丁 第 3 步](#patch-g-12-3) · [反例池补丁](#patch-pool) · [专题 A](#topic-a) · [专题 B](#topic-b) · [附录 (4)](#app-4)

**hw02 逐步**：[(4)](hw02-stepwise.md#p-4) · [(S2) 第 3 步](hw02-stepwise.md#p-s2-3) · [(S3) 第 2 步](hw02-stepwise.md#p-s3-2) · [(S3) 第 4 步](hw02-stepwise.md#p-s3-4) · [(S3)](hw02-stepwise.md#p-s3)

**hw03 Diff**：[G-41 卡 第 7 步](hw03-diff.md#g-41-7) · [G-41 卡 第 9 步](hw03-diff.md#g-41-9) · [G-41 卡 第 11 步](hw03-diff.md#g-41-11) · [专题 G](hw03-diff.md#topic-g)

**hw03 逐步**：[(S4) 第 5 步](hw03-stepwise.md#p-s4-5) · [(S6) 第 3 步](hw03-stepwise.md#p-s6-3)

**hw07 Diff**：[拆解表 (8)](hw07-diff.md#tbl-8) · [G-57 卡](hw07-diff.md#g-57) · [G-36 补丁](hw07-diff.md#patch-g-36) · [G-36 补丁 第 2 步](hw07-diff.md#patch-g-36-2) · [附录 (8)](hw07-diff.md#app-8)

**hw06r Diff**：[G-66 卡](hw06r-diff.md#g-66) · [G-67 卡 第 2 步](hw06r-diff.md#g-67-2) · [G-67 卡 第 5 步](hw06r-diff.md#g-67-5) · [G-67 卡 第 10 步](hw06r-diff.md#g-67-10) · [专题 AA](hw06r-diff.md#topic-aa)

**hw06r 逐步**：[(2) 第 12 步](hw06r-stepwise.md#p-2-12) · [(S3) 第 1 步](hw06r-stepwise.md#p-s3-1) · [(S5) 第 3 步](hw06r-stepwise.md#p-s5-3)

</details>
<!-- gen:end -->


- **精确命题：** 设 $G=\langle g\rangle$。
  - (i)（幂的阶）若 $\lvert G\rvert=n$ 有限，则对一切整数 $k$：$\operatorname{ord}(g^k)=n/\gcd(n,k)$，$\langle g^k\rangle=\langle g^{\gcd(n,k)}\rangle$；$g^k$ 生成 $G\iff\gcd(n,k)=1$。
  - (ii)（子群格）若 $\lvert G\rvert=n$，则对 $n$ 的每个正因子 $d$，$G$ 恰有一个 $d$ 阶子群，即 $\langle g^{n/d}\rangle=\{x\in G:x^d=e\}$；$G$ 没有其他阶的子群。并且 $\langle g^{n/d}\rangle\le\langle g^{n/d'}\rangle\iff d\mid d'$。
  - (iii)（计数）若 $\lvert G\rvert=n$，则对 $d\mid n$，$d$ 阶元恰有 $\varphi(d)$ 个；生成元恰有 $\varphi(n)$ 个；子群恰有 $\tau(n)$ 个；$\sum_{d\mid n}\varphi(d)=n$。
  - (iv)（无限情形）若 $G$ 无限，则 $G$ 的子群恰为 $\langle g^m\rangle$（$m\ge0$），两两不同；$m\ge1$ 时 $[G:\langle g^m\rangle]=m$；生成元只有 $g$ 与 $g^{-1}$。
- **考场触发信号：** "$n$ 阶循环群有几个 $d$ 阶元、几个子群、几个生成元"；"求 $g^k$ 的阶或 $\langle g^k\rangle$ 的阶"；"循环群的子群由阶唯一确定"；"$\sum_{d\mid n}\varphi(d)=n$"；"判断 $\langle g^a\rangle$ 与 $\langle g^b\rangle$ 的包含关系"。
- **一句话复现锚点：** 同构到 $\mathbb Z_n$ 后 $\operatorname{ord}k=n/\gcd(k,n)$。$d$ 阶子群的元素都满足 $x^d=e$，而 $x^d=e$ 的解恰为 $\langle g^{n/d}\rangle$ 这 $d$ 个元素，所以 $d$ 阶子群被"夹死"。$d$ 阶元恰是这个 $d$ 阶循环子群的生成元。

- **详细证明：**

    **(i)**

    1. <a id="g-36-1"></a>$\operatorname{ord}(g^k)=n/\gcd(n,k)$。
        - 【依据】[F-14](../foundations.md#f-14)（$k\mapsto g^k$ 是 $\mathbb Z_n\to G$ 的同构）；[F-15(i)](../foundations.md#f-15)（同构保持阶）；[F-06](../foundations.md#f-06)（$\mathbb Z_n$ 中 $\operatorname{ord}b=n/\gcd(b,n)$）；$g^k=g^{k\bmod n}$（[F-01](../foundations.md#f-01)），$\gcd(k,n)=\gcd(k\bmod n,n)$（初等数论）。
    2. <a id="g-36-2"></a>记 $c=\gcd(n,k)$。由 $c\mid k$ 得 $g^k\in\langle g^c\rangle$，所以 $\langle g^k\rangle\le\langle g^c\rangle$；两者的阶都是 $n/c$，所以相等。
        - 【依据】第 1 步（$\gcd(n,c)=c$）；[F-01(ii)](../foundations.md#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；有限集的子集与它等大则相等。
    3. <a id="g-36-3"></a>$g^k$ 生成 $G\iff\operatorname{ord}g^k=n\iff\gcd(n,k)=1$。
        - 【依据】第 1 步；[F-01(ii)](../foundations.md#f-01)。

    **(ii)**

    4. <a id="g-36-4"></a>对 $d\mid n$：$(g^k)^d=e\iff n\mid kd\iff\frac nd\mid k$，所以 $X_d=\{x:x^d=e\}=\langle g^{n/d}\rangle$；又 $\operatorname{ord}g^{n/d}=d$，所以 $\lvert X_d\rvert=d$。
        - 【依据】[F-01(i)](../foundations.md#f-01)（$x^m=e\iff\operatorname{ord}x\mid m$）；$n=\frac nd\cdot d$，两边约去 $d$；第 1 步；[F-01(ii)](../foundations.md#f-01)。
    5. <a id="g-36-5"></a>若 $H\le G$，$\lvert H\rvert=d$，则 $d\mid n$，且 $H$ 的元素都满足 $x^d=e$，所以 $H\subseteq X_d$，从而 $H=X_d$。所以每个 $d\mid n$ 恰有一个 $d$ 阶子群，其他阶的子群不存在。
        - 【依据】Lagrange；[F-01(iii)](../foundations.md#f-01)（在 $H$ 中使用）；第 4 步；有限集的子集与它等大则相等。
    6. 若 $d\mid d'$，则 $x^d=e\Rightarrow x^{d'}=e$，所以 $X_d\le X_{d'}$；反之若 $X_d\le X_{d'}$，则 $d\mid d'$。
        - 【依据】第 4 步；Lagrange（在 $X_{d'}$ 中使用）。

    **(iii)**

    7. <a id="g-36-7"></a>设 $x$ 是 $d$ 阶元，则 $\langle x\rangle$ 是 $d$ 阶子群，由第 5 步等于 $X_d$。所以 $d$ 阶元恰是 $d$ 阶循环群 $X_d$ 的生成元；对 $X_d$ 用第 3 步，共 $\varphi(d)$ 个。
        - 【依据】[F-01(ii)](../foundations.md#f-01)；第 3、5 步；$\varphi$ 的定义（[F-27](../foundations.md#f-27) 的计数约定）。
    8. 生成元即 $n$ 阶元，共 $\varphi(n)$ 个；子群与 $n$ 的正因子一一对应，共 $\tau(n)$ 个。
        - 【依据】第 5、7 步。
    9. <a id="g-36-9"></a>按阶分类计数：$n=\sum_{d\mid n}\#\{d\text{ 阶元}\}=\sum_{d\mid n}\varphi(d)$。
        - 【依据】[F-01(iii)](../foundations.md#f-01)（每个元素的阶整除 $n$）；第 7 步。

    **(iv)**

    10. <a id="g-36-10"></a>$G$ 无限时，$\psi:\mathbb Z\to G$，$k\mapsto g^k$ 是同构；$\mathbb Z$ 的子群恰为 $m\mathbb Z$（$m\ge0$），两两不同，所以 $G$ 的子群恰为 $\langle g^m\rangle$（$m\ge0$），两两不同。
        - 【依据】[F-18](../foundations.md#f-18)（(i) $\mathbb Z$ 的子群形如 $m\mathbb Z$；(ii) 无限循环群同构于 $\mathbb Z$）；$m\ge1$ 时 $m$ 是 $m\mathbb Z$ 中最小的正数，$0\mathbb Z=\{0\}$。
    11. $m\ge1$ 时，$r+m\mathbb Z$（$0\le r<m$）两两不同且覆盖 $\mathbb Z$，所以 $[\mathbb Z:m\mathbb Z]=m$，$[G:\langle g^m\rangle]=m$。
        - 【依据】带余除法；同构 $\psi$ 把 $m\mathbb Z$ 的陪集一一对应到 $\langle g^m\rangle$ 的陪集。
    12. $\langle g^k\rangle=G\iff k\mathbb Z=\mathbb Z\iff k=\pm1$，所以生成元只有 $g^{\pm1}$。
        - 【依据】第 10 步；$k\mathbb Z=\mathbb Z\iff1\in k\mathbb Z$。

- **隐藏胶水与易错点：**
  - ① "$d$ 阶元有 $\varphi(d)$ 个"只对 $d\mid n$ 成立；$d\nmid n$ 时为 0（Lagrange）。
  - ② 第 5 步的关键是两件事："$d$ 阶子群的元素都满足 $x^d=e$"，以及"$x^d=e$ 恰有 $d$ 个解"。后者正是 [G-12](../lemma-library.md#g-12) 判据的来源。
  - ③ 求 $\langle g^k\rangle$ 的阶要先约到 $\gcd(n,k)$，不能用 $n/k$。
  - ④ [题 (4)](hw02-stepwise.md#p-4) 实例：$2025=3^4\cdot5^2$；45 阶元有 $\varphi(45)=24$ 个，子群有 $\tau(2025)=15$ 个，生成元有 $\varphi(2025)=1080$ 个，$\langle g^{520}\rangle=\langle g^5\rangle$ 的阶为 405。
  - ⑤ 无限循环群只有两个生成元；它的每个非平凡子群都是指数有限的无限循环群。
- **条件边界与典型反例：**
  - 删"循环"：$V_4$ 有 3 个 2 阶子群、3 个 2 阶元（而 $\varphi(2)=1$）。
  - 删"有限"：$\mathbb Z$ 对任何 $d\ge2$ 都没有 $d$ 阶子群，子群有无限多个。
- **来源溯源：** [题 (4)](hw02-stepwise.md#p-4)；[补充题 S2](hw02-stepwise.md#p-s2)、[S3](hw02-stepwise.md#p-s3) 用到 (i)、(iii)。

### <a id="g-37"></a>[ADD] G-37 [子群结构] 子群个数与群的有限性
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-37)

<details><summary>被引用于 9 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw02 Diff**：[拆解表 (3)](#tbl-3) · [拆解表 (5)](#tbl-5) · [反例池补丁](#patch-pool) · [专题 C](#topic-c) · [附录 (3)](#app-3) · [附录 (5)](#app-5)

**hw02 逐步**：[(3)](hw02-stepwise.md#p-3) · [(5)](hw02-stepwise.md#p-5)

</details>
<!-- gen:end -->


- **精确命题：** 设 $G$ 是群。
  - (i) $G$ 除 $\{e\}$ 与 $G$ 本身外没有子群 $\iff$ $G=\{e\}$ 或 $G\cong\mathbb Z_p$（$p$ 为素数）。
  - (ii) $G$ 只有有限个子群 $\iff$ $G$ 有限。等价地，无限群有无限多个子群。
  - (iii) 无限群不一定有无限阶元：全体复单位根构成的群 $\mu_\infty\le\mathbb C^*$ 是无限群，但它的每个元素的阶都有限。
- **考场触发信号：** "没有非平凡子群的群"；"只有两个子群的群"；"无限群是否一定有无限多个子群、是否一定有无限阶元"；"子群个数有限的群"。
- **一句话复现锚点：** 任取 $a\neq e$ 就生成全群，所以是循环群；无限循环群有 $\langle a^2\rangle$，合数阶循环群有 $\langle a^s\rangle$。有限性：有无限阶元则 $\langle g^m\rangle$ 两两不同；否则 $G=\bigcup_x\langle x\rangle$，子群有限多时这是有限个有限集之并。

- **详细证明：**

    **(i)**

    1. （⇐）$\{e\}$ 的子群只有它自己；$\lvert G\rvert=p$ 时，子群的阶整除 $p$，只能是 1 或 $p$。
        - 【依据】Lagrange；有限集的子集与它等大则相等。
    2. （⇒）设 $G\neq\{e\}$，取 $a\neq e$，则 $\langle a\rangle\neq\{e\}$，所以 $G=\langle a\rangle$。
        - 【依据】$a\in\langle a\rangle$；题设（子群只有 $\{e\}$ 与 $G$）。
    3. <a id="g-37-3"></a>若 $a$ 的阶无限，则 $\langle a^2\rangle$ 与 $\langle a^0\rangle=\{e\}$、$\langle a^1\rangle=G$ 都不同，是非平凡真子群，矛盾。所以 $\lvert G\rvert=n$ 有限，$n\ge2$。
        - 【依据】[G-36(iv)](#g-36)（无限循环群的子群 $\langle a^m\rangle$（$m\ge0$）两两不同）；[F-01(ii)](../foundations.md#f-01)。
    4. <a id="g-37-4"></a>若 $n$ 是合数，取 $d\mid n$，$1<d<n$，则 $G$ 有 $d$ 阶子群，它非平凡且是真子群，矛盾。所以 $n$ 是素数，$G\cong\mathbb Z_n$。
        - 【依据】[G-36(ii)](#g-36)（每个 $d\mid n$ 都有 $d$ 阶子群）；[F-14](../foundations.md#f-14)。

    **(ii)**

    5. （⇐）有限集只有有限个子集。
        - 【依据】有限集的幂集有限。
    6. <a id="g-37-6"></a>（⇒）设 $G$ 无限。若 $G$ 有无限阶元 $g$，则 $\langle g^m\rangle$（$m\ge1$）是无限多个两两不同的子群。
        - 【依据】[G-36(iv)](#g-36)，用于无限循环群 $\langle g\rangle$。
    7. <a id="g-37-7"></a>若 $G$ 的元素都是有限阶的，则 $G=\bigcup_{x\in G}\langle x\rangle$，且每个 $\langle x\rangle$ 有限。若 $G$ 只有有限个子群，$G$ 就是有限个有限集之并，是有限集，矛盾。
        - 【依据】[F-01(ii)](../foundations.md#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；$x\in\langle x\rangle$；有限个有限集之并是有限集。

    **(iii)**

    8. $\mu_\infty=\{z\in\mathbb C^*:\exists n\ge1,\ z^n=1\}$ 是 $\mathbb C^*$ 的子群，每个元素的阶有限；$\zeta_n=e^{2\pi i/n}$（$n\ge1$）属于 $\mu_\infty$ 且两两不同，所以 $\mu_\infty$ 是无限群。
        - 【依据】子群判别法（$z^m=w^n=1\Rightarrow(zw^{-1})^{mn}=1$，$\mathbb C^*$ 交换）；§0 数系与复数（$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$；$m\neq n$ 时 $0<\lvert\frac1m-\frac1n\rvert<1$）。

- **隐藏胶水与易错点：**
  - ① "平凡子群"指 $\{e\}$ 与 $G$；(i) 中 $G=\{e\}$ 的情形不能漏。
  - ② (ii) 的证明必须分"有无限阶元""没有无限阶元"两种情形；后一种的关键是 $G=\bigcup_{x\in G}\langle x\rangle$（每个元素都在它生成的循环子群里）。
  - ③ 无限阶元给出无穷降链 $\langle g\rangle\supsetneq\langle g^2\rangle\supsetneq\langle g^4\rangle\supsetneq\cdots$；有限阶元只给出有限个子群。
  - ④ 讨论无限群时不能做基数减法（C.7）。
- **条件边界与典型反例：**
  - (iii) 的其他例子：$\mathbb Q/\mathbb Z$；$\bigoplus_{\mathbb N}\mathbb Z_2$；Prüfer 群 $\mathbb Z(p^\infty)$。
  - "每个真子群都有限"推不出"群有限"：$\mathbb Z(p^\infty)$ 是无限群，但每个真子群都是有限循环群。
- **来源溯源：** [题 (3)](hw02-stepwise.md#p-3)、[题 (5)](hw02-stepwise.md#p-5)。

### <a id="g-38"></a>[ADD] G-38 [证正规 / 子群运算] 第二同构定理（正规化子版）
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-38)

<details><summary>被引用于 16 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw02 Diff**：[拆解表 (6)](#tbl-6) · [拆解表 (7)](#tbl-7) · [反例池补丁](#patch-pool) · [专题 D](#topic-d) · [附录 (6)](#app-6) · [附录 (7)](#app-7)

**hw02 逐步**：[(6)](hw02-stepwise.md#p-6) · [(7)](hw02-stepwise.md#p-7)

**hw01 Diff**：[拆解表 (8)](hw01-diff.md#tbl-8) · [G-38 补丁](hw01-diff.md#patch-g-38) · [G-38 补丁 第 1 步](hw01-diff.md#patch-g-38-1) · [反例池补丁](hw01-diff.md#patch-pool) · [专题 Y](hw01-diff.md#topic-y) · [附录 (8)](hw01-diff.md#app-8)

**hw01 逐步**：[(8)](hw01-stepwise.md#p-8)

</details>
<!-- gen:end -->


- **精确命题：** 设 $A,B\le G$。
  - (o) $AB$ 是子群 $\iff AB=BA$。
  - (i) 若 $B\le N_G(A)$（特别地，$A\trianglelefteq G$ 时对任意 $B$ 成立），则 $AB=BA\le G$，$A\trianglelefteq AB$，$A\cap B\trianglelefteq B$，且 $b(A\cap B)\mapsto bA$ 给出同构 $B/(A\cap B)\cong AB/A$。
  - (ii) 若 $A,B$ 有限，则 $\lvert AB\rvert=\lvert A\rvert\lvert B\rvert/\lvert A\cap B\rvert$（不要求 $AB$ 是子群，见 [G-08](../foundations.md#g-08)）。在 (i) 的条件下，若 $[G:A]$ 有限，则 $[B:A\cap B]=[AB:A]\le[G:A]$。
  - 推论：(a) $A\trianglelefteq G$ 且 $A\le H\le G$ ⇒ $A\trianglelefteq H$（正规性向下遗传到中间子群）。(b) $A,B\trianglelefteq G$ ⇒ $A\cap B\trianglelefteq G$，$AB\trianglelefteq G$。
- **考场触发信号：** "$A\trianglelefteq G$，证明 $A\cap B\trianglelefteq B$、$AB\le G$、$A\trianglelefteq AB$"；"两个正规子群的交与积"；"求 $AB/A$"；"计算 $\lvert AB\rvert$"；"$[B:A\cap B]\le[G:A]$"；题设给出 $B$ 正规化 $A$。
- **一句话复现锚点：** $b\in N_G(A)$ 使 $bA=Ab$，于是 $AB=BA$。$B\to AB/A$，$b\mapsto bA$ 是满同态（$(ab)A=a(Ab)=bA$），核为 $\{b:bA=A\}=A\cap B$。

- **详细证明：**

    **(o)**

    1. 若 $AB\le G$，则 $AB=(AB)^{-1}=B^{-1}A^{-1}=BA$。
        - 【依据】子群对逆封闭（$H^{-1}=H$）；$(ab)^{-1}=b^{-1}a^{-1}$。
    2. 若 $AB=BA$，则 $(AB)(AB)^{-1}=A(BB^{-1})A^{-1}=ABA=A(AB)=(AA)B=AB$，所以 $AB\le G$。
        - 【依据】子群判别法（非空，且对 $xy^{-1}$ 封闭）；$BB^{-1}=B$，$A^{-1}=A$，$AA=A$；$BA=AB$。

    **(i)**

    3. 对 $b\in B$，$bAb^{-1}=A$，即 $bA=Ab$；所以 $BA=\bigcup_{b\in B}bA=\bigcup_{b\in B}Ab=AB$，从而 $AB\le G$。
        - 【依据】$B\le N_G(A)$；第 2 步。
    4. $A\le AB$；对 $x=ab\in AB$，$xAx^{-1}=a(bAb^{-1})a^{-1}=aAa^{-1}=A$，所以 $A\trianglelefteq AB$。
        - 【依据】$e\in B$；$b\in N_G(A)$；$A$ 是子群。
    5. 对 $b\in B$，$b(A\cap B)b^{-1}\subseteq bAb^{-1}\cap bBb^{-1}=A\cap B$，所以 $A\cap B\trianglelefteq B$。
        - 【依据】$b\in N_G(A)$；$B$ 是子群；正规子群的定义（只验证包含即可）。
    6. 令 $\pi:B\to AB/A$，$\pi(b)=bA$。由第 4 步，$AB/A$ 是商群，$\pi$ 是同态。它是满射：$(ab)A=a(bA)=a(Ab)=(aA)b=Ab=bA$。$\ker\pi=\{b\in B:bA=A\}=A\cap B$。
        - 【依据】商群运算；第 3 步（$bA=Ab$）；$aA=A$（$a\in A$）；陪集相等的判别（$bA=A\iff b\in A$）。
    7. $B/(A\cap B)\cong AB/A$。
        - 【依据】第 6 步；第一同构定理。

    **(ii)**

    8. <a id="g-38-8"></a>$\lvert AB\rvert=\lvert A\rvert\lvert B\rvert/\lvert A\cap B\rvert$。
        - 【依据】[G-08(b)](../foundations.md#g-08)（子群乘积算阶公式，对乘积集合成立）。
    9. $[B:A\cap B]=\lvert B/(A\cap B)\rvert=\lvert AB/A\rvert=[AB:A]$；$AB/A$ 中的元素是 $G$ 中 $A$ 的陪集，所以 $[AB:A]\le[G:A]$。
        - 【依据】第 7 步；$AB/A\subseteq G/A$。

    **推论**

    10. (a) 对 $H$ 用第 5 步（取 $B=H$）：$A\cap H=A\trianglelefteq H$。
        - 【依据】$A\trianglelefteq G$ 蕴含 $H\le G=N_G(A)$；第 5 步。
    11. <a id="g-38-11"></a>(b) 对 $g\in G$，$g(A\cap B)g^{-1}\subseteq gAg^{-1}\cap gBg^{-1}=A\cap B$；由 (i)，$AB\le G$，且 $g(ab)g^{-1}=(gag^{-1})(gbg^{-1})\in AB$。
        - 【依据】$A,B\trianglelefteq G$；第 3 步；[F-16(ii)](../foundations.md#f-16)。

- **隐藏胶水与易错点：**
  - ① $AB$ 一般只是集合；它是子群当且仅当 $AB=BA$。只要其中一个子群正规化另一个，就有 $AB=BA$。
  - ② $B\le N_G(A)$ 是 $A\cap B\trianglelefteq B$ 的充分条件，不是必要条件：$G=S_3$，$A=\langle(12)\rangle$，$B=\langle(13)\rangle$ 时 $A\cap B=\{e\}\trianglelefteq B$，但 $(13)(12)(13)^{-1}=(23)\notin A$，$B$ 不正规化 $A$。另一方面， $A\cap B$ 在 $G$ 中一般不正规：$G=S_3$，$A=S_3$，$B=\langle(12)\rangle$，$A\cap B=B$ 不是 $S_3$ 的正规子群。
  - ③ 正规性可以向下遗传到中间子群（推论 (a)），但不能"跨层"传递（[G-03](../foundations.md#g-03) 的 $D_4$ 反例）。
  - ④ 第二同构定理的同构是 $B/(A\cap B)\cong AB/A$，分母是被正规化的那个子群 $A$。
  - ⑤ [题 (6)](hw02-stepwise.md#p-6)(ii) 中 $A\le AB$ 来自 $e\in B$。
- **条件边界与典型反例：**
  - 删"$B$ 正规化 $A$"：$S_3$ 中 $A=\langle(12)\rangle$、$B=\langle(13)\rangle$，$AB$ 有 4 个元素，不是子群（4 不整除 6），此时 $AB\neq BA$。
  - $A\trianglelefteq H\trianglelefteq G$ 推不出 $A\trianglelefteq G$：$D_4$ 中 $\langle s\rangle\trianglelefteq\langle r^2,s\rangle\trianglelefteq D_4$（[G-03](../foundations.md#g-03)）。
  - 删"$A$ 正规"：$G=B=S_3$，$A=\langle(12)\rangle$，$A\cap B=A$ 不是 $B$ 的正规子群。
- **来源溯源：** [题 (6)](hw02-stepwise.md#p-6)、[题 (7)](hw02-stepwise.md#p-7)。

---

## 2. PATCH

### <a id="patch-g-03"></a>[PATCH] G-03 唯一性 ⇒ 特征 ⇒ 正规
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-03)
<!-- gen:end -->


- **新触发信号：** "$N$ 是 $G$ 唯一的 $r$ 阶子群，证明 $N\trianglelefteq G$"；"唯一的指数为 $n$ 的子群"；"唯一的同构于 $K$ 的子群"；"唯一的 Sylow $p$-子群"。
- **补充结论：**
  - 设性质 $\mathcal P$ 是"阶为 $r$""指数为 $n$"或"同构于某个固定的群 $K$"之一。若 $G$ 中满足 $\mathcal P$ 的子群只有 $N$，则 $N\operatorname{char}G$，从而 $N\trianglelefteq G$。这里 $G$ 可以是无限群，$r$ 是任意正整数。
  - 这正是 [G-03](../foundations.md#g-03) 取 $H=G$ 的情形：$N\operatorname{char}G\trianglelefteq G$ ⇒ $N\trianglelefteq G$。若还有 $G\trianglelefteq L$，则 $N\trianglelefteq L$。
- **易漏细节：**
  - ① [题 (9)](hw02-stepwise.md#p-9) 只用到"共轭保持子群的阶"（[F-02](../foundations.md#f-02)），不需要 $G$ 有限。
  - ② "唯一"不能放宽为"所有 $r$ 阶子群彼此共轭"：$S_3$ 的三个 2 阶子群彼此共轭，但都不正规。

- **详细证明：**

    1. <a id="patch-g-03-1"></a>设 $\sigma\in\operatorname{Aut}(G)$，则 $\sigma(N)$ 是子群，$\lvert\sigma(N)\rvert=\lvert N\rvert$，且 $\sigma\vert_N:N\to\sigma(N)$ 是同构。
        - 【依据】[F-15(ii)](../foundations.md#f-15)（同构把子群映成同阶子群）；$\sigma$ 是保持乘法的单射。
    2. 若 $[G:N]=n$ 有限，则 $xN\mapsto\sigma(x)\sigma(N)$ 是 $G/N$ 到 $G/\sigma(N)$ 的双射，所以 $[G:\sigma(N)]=n$。
        - 【依据】陪集相等的判别：$xN=yN\iff x^{-1}y\in N\iff\sigma(x)^{-1}\sigma(y)\in\sigma(N)$（$\sigma$ 是同构），这给出良定与单射；$\sigma$ 是满射，所以每个陪集 $z\sigma(N)$ 都有原像。
    3. 所以 $\sigma(N)$ 也满足 $\mathcal P$；由唯一性 $\sigma(N)=N$，$N\operatorname{char}G$。
        - 【依据】第 1、2 步；特征子群的定义。
    4. <a id="patch-g-03-4"></a>取 $\sigma=c_g$（$c_g(x)=gxg^{-1}$），得 $gNg^{-1}=N$，即 $N\trianglelefteq G$。
        - 【依据】[F-02](../foundations.md#f-02)（$c_g\in\operatorname{Aut}(G)$）；第 3 步。
    5. <a id="patch-g-03-5"></a>若 $G\trianglelefteq L$，则 $N\trianglelefteq L$。
        - 【依据】第 3 步；[G-03](../foundations.md#g-03)（特征子群传递正规性）。

- **来源：** [题 (9)](hw02-stepwise.md#p-9)。

### <a id="patch-g-05"></a>[PATCH] G-05 补全证明：$C_G(H)\trianglelefteq N_G(H)$ 与 $N/C$ 嵌入
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-05)
<!-- gen:end -->


- **新触发信号：** "证明 $C_G(A)\trianglelefteq N_G(A)$"；"$N_G(A)/C_G(A)$ 同构于 $\operatorname{Aut}(A)$ 的子群"；"$H$ 是 $p$ 阶正规子群，$p$ 为 $\lvert G\rvert$ 的最小素因子，证明 $H\le Z(G)$"。
- **补充结论（[G-05](../lemma-library.md#g-05) 的完整陈述）：** 设 $H\le G$。
  - (a) $\theta:N_G(H)\to\operatorname{Aut}(H)$，$\theta(g)=c_g\vert_H$ 是同态，$\ker\theta=C_G(H)$。所以 $C_G(H)\trianglelefteq N_G(H)$，$N_G(H)/C_G(H)$ 同构于 $\operatorname{Aut}(H)$ 的子群。$H\trianglelefteq G$ 时 $N_G(H)=G$，得 $C_G(H)\trianglelefteq G$，$G/C_G(H)\hookrightarrow\operatorname{Aut}(H)$。取 $H=G$ 得 $G/Z(G)\hookrightarrow\operatorname{Aut}(G)$，像为全体共轭映射 $c_g$ 组成的子群。
  - (b) $G$ 有限，$H\trianglelefteq G$，$\lvert H\rvert=p$ 是 $\lvert G\rvert$ 的最小素因子 ⇒ $H\le Z(G)$。
- **易漏细节：**
  - ① $c_g\vert_H$ 只有在 $g\in N_G(H)$ 时才是 $H$ 的自同构；$g\notin N_G(H)$ 时 $c_g$ 把 $H$ 映到别的子群。
  - ② 不借助同态、直接验证 $C_G(A)\trianglelefteq N_G(A)$ 时，要用 $n^{-1}an\in A$（$n\in N_G(A)$），见[题 (8)](hw02-stepwise.md#p-8) 的逐步证明。
  - ③ (b) 只需要 $\lvert\operatorname{Aut}(H)\rvert\le p-1$，不必算出 $\operatorname{Aut}(\mathbb Z_p)$。
- **更锐利反例：** $C_G(H)$ 不必是 $G$ 的正规子群：$G=S_3$，$H=\langle(12)\rangle$，$C_G(H)=H$ 不正规（此时 $N_G(H)=H$）。(b) 删"最小素因子"：$S_3$ 中 $A_3$ 是 3 阶正规子群，但 $Z(S_3)=\{e\}$。

- **详细证明：**

    **(a)**

    1. <a id="patch-g-05-1"></a>对 $g\in N_G(H)$，$c_g$ 是 $G$ 的自同构，且 $c_g(H)=gHg^{-1}=H$，所以 $c_g\vert_H\in\operatorname{Aut}(H)$。
        - 【依据】[F-02](../foundations.md#f-02)（$c_g$ 是自同构）；正规化子的定义；限制到 $H$ 上仍是保持乘法的单射，且像为 $H$。
    2. $c_{gh}=c_g\circ c_h$，所以 $\theta(gh)=\theta(g)\theta(h)$，$\theta$ 是同态。
        - 【依据】直接计算：$(gh)x(gh)^{-1}=g(hxh^{-1})g^{-1}$。
    3. $\ker\theta=\{g\in N_G(H):gxg^{-1}=x,\ \forall x\in H\}=C_G(H)$。
        - 【依据】中心化子的定义；$C_G(H)\subseteq N_G(H)$（与 $H$ 中元素逐个交换的 $g$ 满足 $gHg^{-1}=H$）。
    4. $C_G(H)\trianglelefteq N_G(H)$，且 $N_G(H)/C_G(H)\cong\theta(N_G(H))\le\operatorname{Aut}(H)$。
        - 【依据】同态的核是正规子群；第一同构定理；同态像是子群。

    **(b)**

    5. <a id="patch-g-05-5"></a>$H$ 是 $p$ 阶群，由某个 $h\neq e$ 生成。$\sigma\in\operatorname{Aut}(H)$ 由 $\sigma(h)$ 决定（$\sigma(h^k)=\sigma(h)^k$），而 $\sigma(h)\neq e$，只有 $p-1$ 种可能，所以 $\lvert\operatorname{Aut}(H)\rvert\le p-1$。
        - 【依据】[F-05](../foundations.md#f-05)（素数阶群由任一非单位元生成）；[F-26(i)](../foundations.md#f-26)（同态保持幂）；$\sigma$ 是单射。
    6. <a id="patch-g-05-6"></a>$N_G(H)=G$，所以 $G/C_G(H)$ 同构于 $\operatorname{Aut}(H)$ 的子群，$\lvert G/C_G(H)\rvert$ 整除 $\lvert\operatorname{Aut}(H)\rvert$，从而 $\le p-1$。
        - 【依据】[F-09(ii)](../foundations.md#f-09)；第 4 步；Lagrange（在 $\operatorname{Aut}(H)$ 中）；第 5 步。
    7. $\lvert G/C_G(H)\rvert$ 又整除 $\lvert G\rvert$；$\lvert G\rvert$ 的大于 1 的因子都有不小于 $p$ 的素因子，因而都 $\ge p$。所以 $\lvert G/C_G(H)\rvert=1$，$C_G(H)=G$，即 $H\le Z(G)$。
        - 【依据】Lagrange；$p$ 是 $\lvert G\rvert$ 的最小素因子；第 6 步；中心的定义。

- **来源：** [题 (8)(a)](hw02-stepwise.md#p-8)；(b) 是 v0.1 原有内容，这次补全证明（v0.2.1 的留待项）。

### <a id="patch-g-09"></a>[PATCH] G-09 逆命题：互素阶分解
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-09)
<!-- gen:end -->


- **新触发场景（逆命题）：** 设 $\operatorname{ord}a=mn$，$\gcd(m,n)=1$，则存在唯一的一对 $b,c$，使 $a=bc=cb$，$\operatorname{ord}b=m$，$\operatorname{ord}c=n$。具体做法：取 $um+vn=1$，令 $b=a^{vn}$，$c=a^{um}$；二者都是 $a$ 的幂。反复使用，得到素数幂分解：若 $\operatorname{ord}a=p_1^{e_1}\cdots p_r^{e_r}$（$p_i$ 互不相同），则 $a$ 可以唯一地写成两两交换的 $a_{p_1}\cdots a_{p_r}$，$\operatorname{ord}a_{p_i}=p_i^{e_i}$，且各 $a_{p_i}$ 都是 $a$ 的幂。
- **易漏细节：**
  - ① 唯一性只在"$b,c$ 交换"的前提下成立；证明唯一性时要先用交换性把 $(b'c')^{vn}$ 拆开。
  - ② $b,c$ 是 $a$ 的幂，所以与一切和 $a$ 交换的元素都交换。
- **更锐利反例：** 删"互素"：$\mathbb Z_4$ 的生成元 $1$ 不能写成两个交换的 2 阶元之和（两个 2 阶元之和再乘以 2 等于 0，而 $2\cdot1\neq0$）。

- **详细证明：**

    1. 取整数 $u,v$ 使 $um+vn=1$，则 $\gcd(m,v)=\gcd(n,u)=1$。
        - 【依据】初等数论（Bézout）；公因数整除 $um+vn=1$。
    2. <a id="patch-g-09-2"></a>令 $b=a^{vn}$，$c=a^{um}$，则 $bc=cb=a$；$\operatorname{ord}b=mn/\gcd(vn,mn)=mn/(n\gcd(v,m))=m$，同理 $\operatorname{ord}c=n$。
        - 【依据】指数律；[G-36(i)](#g-36)（在 $\langle a\rangle$ 中 $\operatorname{ord}a^k=mn/\gcd(mn,k)$）；初等数论（$\gcd(cx,cy)=c\gcd(x,y)$）；第 1 步。
    3. <a id="patch-g-09-3"></a>若 $a=b'c'=c'b'$，$\operatorname{ord}b'=m$，$\operatorname{ord}c'=n$，则 $b=a^{vn}=b'^{vn}c'^{vn}=b'^{vn}=b'^{1-um}=b'$；同理 $c=c'$。
        - 【依据】$b',c'$ 交换，所以 $(b'c')^k=b'^kc'^k$；$c'^n=e$，$b'^m=e$（[F-01(i)](../foundations.md#f-01)）；第 1 步；指数律。
    4. 存在性（$r$ 个素因子）：对 $r$ 归纳。$r=1$ 时取 $a_{p_1}=a$。$r\ge2$ 时，$p_1^{e_1}$ 与 $m'=\prod_{i\ge2}p_i^{e_i}$ 互素，由第 2 步得 $a=a_{p_1}a'$，二者交换，都是 $a$ 的幂，$\operatorname{ord}a_{p_1}=p_1^{e_1}$，$\operatorname{ord}a'=m'$。对 $a'$ 用归纳假设，得到的各分量都是 $a'$ 的幂，因而是 $a$ 的幂，两两交换。
        - 【依据】算术基本定理（不同素数的方幂互素）；第 2 步；同一元素的幂两两交换。
    5. <a id="patch-g-09-5"></a>唯一性：设 $a=x_1\cdots x_r$，$x_i$ 两两交换，$\operatorname{ord}x_i=p_i^{e_i}$。令 $y=x_2\cdots x_r$，则 $y$ 与 $x_1$ 交换，且 $\operatorname{ord}y=m'$。由第 3 步，$x_1=a_{p_1}$，$y=a'$；再对 $y$ 用归纳假设。
        - 【依据】[G-09](../foundations.md#g-09)（交换且阶互素的元素之积，阶相乘），对 $x_2,\dots,x_r$ 反复使用；第 3 步。

- **来源：** [补充题 S2](hw02-stepwise.md#p-s2)。

### <a id="patch-g-12"></a>[PATCH] G-12 子群版循环判据
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-12)
<!-- gen:end -->


- **新触发信号：** "$G$ 对每个 $d\mid n$ 至多有一个 $d$ 阶子群，证明 $G$ 循环"；"有限群的子群由阶唯一决定"。
- **补充结论：** 设 $\lvert G\rvert=n$，则以下三条等价：$G$ 循环；对每个 $d\mid n$，$G$ 至多有一个 $d$ 阶子群；对每个 $d\mid n$，$G$ 恰有一个 $d$ 阶子群。原判据"$x^d=e$ 至多 $d$ 个解"可以推出子群版的条件。
- **易漏细节：**
  - ① 计数时要用"同阶元全在同一个子群里，且恰为它的生成元"，所以 $\psi(d)\in\{0,\varphi(d)\}$。
  - ② 两个和 $\sum_{d\mid n}\psi(d)$ 与 $\sum_{d\mid n}\varphi(d)$ 都等于 $n$，前者来自按阶分类计数，后者来自 [G-36(iii)](#g-36)。
- **更锐利反例：** 只对素数 $d$ 要求唯一是不够的：$Q_8$ 只有一个 2 阶子群 $\{\pm1\}$，但有三个 4 阶子群 $\langle i\rangle,\langle j\rangle,\langle k\rangle$，不是循环群。

- **详细证明：**

    1. <a id="patch-g-12-1"></a>若 $G$ 循环，则每个 $d\mid n$ 恰有一个 $d$ 阶子群。
        - 【依据】[G-36(ii)](#g-36)。
    2. <a id="patch-g-12-2"></a>反之设每个 $d\mid n$ 至多一个 $d$ 阶子群，记 $\psi(d)$ 为 $d$ 阶元个数。若 $\psi(d)\ge1$，则所有 $d$ 阶元生成同一个 $d$ 阶循环子群，且恰为它的生成元，所以 $\psi(d)=\varphi(d)$。故总有 $\psi(d)\le\varphi(d)$。
        - 【依据】[F-01(ii)](../foundations.md#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；唯一性假设；[G-36(iii)](#g-36)（$d$ 阶循环群的生成元有 $\varphi(d)$ 个）。
    3. <a id="patch-g-12-3"></a>$\sum_{d\mid n}\psi(d)=n=\sum_{d\mid n}\varphi(d)$，所以对每个 $d\mid n$ 有 $\psi(d)=\varphi(d)$；特别地 $\psi(n)=\varphi(n)\ge1$，$G$ 有 $n$ 阶元，是循环群。
        - 【依据】[F-01(iii)](../foundations.md#f-01)（每个元素的阶整除 $n$）；[G-36(iii)](#g-36)；第 2 步；[F-01(ii)](../foundations.md#f-01)。
    4. <a id="patch-g-12-4"></a>原判据 ⇒ 子群版：若 $H\neq K$ 都是 $d$ 阶子群，则 $H\cup K$ 的元素都满足 $x^d=e$，且多于 $d$ 个，与"至多 $d$ 个解"矛盾。
        - 【依据】[F-01(iii)](../foundations.md#f-01)（分别在 $H$、$K$ 中使用）；$H\neq K$ 且 $\lvert H\rvert=\lvert K\rvert$，所以 $\lvert H\cup K\rvert>d$。

- **来源：** [补充题 S3](hw02-stepwise.md#p-s3)。

### <a id="patch-g-20"></a>[PATCH] G-20 新触发信号与伴随结论 $g^{[G:N]}\in N$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-20)
<!-- gen:end -->


- **新触发信号：** [题 (11)](hw02-stepwise.md#p-11) 的原文："$N$ 是指数有限的正规子群，$a$ 是有限阶元素，且 $\operatorname{ord}a$ 与 $\lvert G/N\rvert$ 互素，证明 $a\in N$"。它与 [G-20](hw06-diff.md#g-20) 的主命题完全一致。
- **补充结论（伴随结论）：**
  - $N\trianglelefteq G$，$[G:N]=n$ 有限 ⇒ 对一切 $g\in G$，$g^n\in N$（$g$ 的阶可以无限）。
  - 统一形式：$\operatorname{ord}(gN)$ 整除 $[G:N]$；$\operatorname{ord}g$ 有限时还整除 $\operatorname{ord}g$。所以 $g^{\gcd(\operatorname{ord}g,[G:N])}\in N$；$\gcd=1$ 时即 [G-20](hw06-diff.md#g-20)。
  - 对一般子群 $H$（$[G:H]=n$ 有限，不要求正规）：$g^{n!}\in H$。
- **易漏细节：**
  - ① "$g^{[G:N]}\in N$"必须要求 $N$ 正规，它用的是商群 $G/N$ 中的 Lagrange 定理。
  - ② 对非正规子群，先换成含于 $H$ 的正规子群 $\operatorname{core}_G(H)$，其指数整除 $n!$（[G-02(a)](hw05-diff.md#g-02)）。
- **更锐利反例：** 删"正规"：$S_3$ 中 $H=\langle(12)\rangle$，$[G:H]=3$，$g=(13)$，$g^3=(13)\notin H$（但 $g^{3!}=e\in H$）。

- **详细证明：**

    1. <a id="patch-g-20-1"></a>$G/N$ 是 $n$ 阶群，所以 $\operatorname{ord}(gN)\mid n$，$g^nN=(gN)^n=N$，即 $g^n\in N$。
        - 【依据】[F-01(iii)](../foundations.md#f-01) 与 [F-01(i)](../foundations.md#f-01)，在 $G/N$ 中使用；商群运算；陪集相等的判别。
    2. <a id="patch-g-20-2"></a>若 $m=\operatorname{ord}g$ 有限，则 $\operatorname{ord}(gN)\mid m$，所以 $\operatorname{ord}(gN)\mid\gcd(m,n)$，$g^{\gcd(m,n)}\in N$。$\gcd(m,n)=1$ 时 $g\in N$。
        - 【依据】[F-12](../foundations.md#f-12)（商群中 $\operatorname{ord}(xN)$ 整除 $\operatorname{ord}x$）；第 1 步；初等数论（公因数整除 $\gcd$）。
    3. <a id="patch-g-20-3"></a>对任意 $H\le G$，$[G:H]=n$：$K=\operatorname{core}_G(H)\trianglelefteq G$，$K\le H$，$[G:K]$ 整除 $n!$。对 $K$ 用第 1 步，$g^{[G:K]}\in K$，所以 $g^{n!}=\big(g^{[G:K]}\big)^{n!/[G:K]}\in K\subseteq H$。
        - 【依据】[G-02(a)](hw05-diff.md#g-02)（$\operatorname{core}_G(H)$ 是含于 $H$ 的正规子群，指数整除 $n!$）；第 1 步；$K$ 对乘法封闭。

- **来源：** [题 (11)](hw02-stepwise.md#p-11)；[补充题 S5](hw02-stepwise.md#p-s5)。

### <a id="patch-g-30"></a>[PATCH] G-30 两个真子群覆盖不了全群
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-30)
<!-- gen:end -->


- **新触发信号：** "证明群不能是两个真子群的并"；"$H\cup K$ 何时是子群"。
- **补充结论：**
  - 任何群都不是两个真子群之并（不要求有限）。
  - 等价说法：$H\cup K$ 是子群 $\iff H\subseteq K$ 或 $K\subseteq H$。
  - 三个真子群可以覆盖全群：$V_4$ 是它的三个 2 阶子群之并。
  - 与 [G-30](hw04-diff.md#g-30) 主命题对照：主命题说，一个指数有限的真子群的全部共轭覆盖不了 $G$；这里不要求是共轭，但只允许两个子群。
- **易漏细节：** ① 要先排除 $H\subseteq K$，才能同时取到 $h\in H\setminus K$、$k\in K\setminus H$。② 证 $H\cup K$ 是子群 ⇒ 一个含另一个时，把第一条结论用于群 $H\cup K$。

- **详细证明：**

    1. 设 $H,K$ 是真子群，$G=H\cup K$。若 $H\subseteq K$，则 $G=K$，矛盾；所以有 $h\in H\setminus K$，同理有 $k\in K\setminus H$。
        - 【依据】真子群的定义。
    2. $hk\in H$ 推出 $k=h^{-1}(hk)\in H$，$hk\in K$ 推出 $h=(hk)k^{-1}\in K$，都矛盾。所以 $G\neq H\cup K$。
        - 【依据】子群对乘法与逆封闭。
    3. 若 $L=H\cup K$ 是子群，则 $H,K\le L$；由第 1、2 步（对群 $L$ 使用），$H,K$ 不能都是 $L$ 的真子群，所以 $H=L$ 或 $K=L$，即 $K\subseteq H$ 或 $H\subseteq K$。反方向显然。
        - 【依据】第 1、2 步。
    4. <a id="patch-g-30-4"></a>$V_4=\mathbb Z_2\times\mathbb Z_2$ 的三个非零元都是 2 阶元，它们生成的三个 2 阶子群都是真子群，并起来是 $V_4$。
        - 【依据】外直积的定义（逐分量运算）；[F-01(ii)](../foundations.md#f-01)。

- **来源：** [补充题 S4](hw02-stepwise.md#p-s4)。

### <a id="patch-pool"></a>[PATCH] 常驻反例池
- $D_\infty$（如 $\operatorname{Sym}(\mathbb Z)$ 中由 $x\mapsto-x$ 与 $x\mapsto1-x$ 生成的子群）：两个 2 阶元之积是无限阶元（[G-35](#g-35)）。
- $S_3$ 中 $a=(12)$、$b=(23)$、$c=(123)$：$abc=(132)$ 是 3 阶元而 $acb=e$，只有循环移位保证同阶（[G-35](#g-35)）。
- $\mathbb Z_4\to\mathbb Z_2$：同态使元素的阶严格变小（[G-35(ii)](#g-35)）。
- $\mu_\infty$、$\mathbb Q/\mathbb Z$、$\bigoplus_{\mathbb N}\mathbb Z_2$：没有无限阶元的无限群（[G-37](#g-37)）。
- $\mathbb Z(p^\infty)$：无限群，但每个真子群都有限（[G-37](#g-37)）。
- $V_4$：有 3 个 2 阶子群，循环群"每个阶恰一个子群"的性质失效（[G-36](#g-36)）；是三个真子群之并（[G-30](#patch-g-30) 补丁）。
- $Q_8$：只有一个 2 阶子群，但有三个 4 阶子群，不循环（[G-12](#patch-g-12) 补丁）。
- $S_3$ 中 $\langle(12)\rangle\langle(13)\rangle$：4 个元素，不是子群（[G-38](#g-38)）。
- $S_3$ 中 $H=\langle(12)\rangle$：$C_{S_3}(H)=H$ 不正规（[G-05](#patch-g-05) 补丁）；$[S_3:H]=3$ 而 $(13)^3\notin H$（[G-20](#patch-g-20) 补丁）；三个 2 阶子群彼此共轭但都不正规（[G-03](#patch-g-03) 补丁）。
- $S_3\trianglerighteq A_3$：3 阶正规子群而不在中心，[G-05(b)](../lemma-library.md#g-05) 不能删"最小素因子"（[G-05](#patch-g-05) 补丁）。
- $\mathbb Z_4$：生成元不能写成两个交换的 2 阶元之积，[G-09](../foundations.md#g-09) 逆命题不能删"互素"（[G-09](#patch-g-09) 补丁）。

---

## <a id="skip"></a>3. SKIP

- [题 (2)](hw02-stepwise.md#p-2)：[F-04](../foundations.md#f-04) 已覆盖（阶互素的子群交平凡），是 Lagrange 定理的直接推论，没有单独成卡的价值。
- [题 (8)(b)](hw02-stepwise.md#p-8)：[F-09(ii)](../foundations.md#f-09) 已覆盖（$H\trianglelefteq G\iff N_G(H)=G$），是定义的直接验证。

---

## <a id="topics"></a>4. 专题小结

### <a id="topic-a"></a>专题 A：元素的阶——求阶与证同阶

- **方法模板：**
  1. 证"$x$ 与 $y$ 同阶"：找一个保持幂、只把 $e$ 对应到 $e$ 的双射把 $x$ 送到 $y$（取逆、共轭、自同构、单同态），或者直接证明 $x^m=e\iff y^m=e$。$ab$ 与 $ba$、$abc$ 与 $bca$ 都是共轭：$ba=a^{-1}(ab)a$。
  2. 求同态像的阶：$\operatorname{ord}f(a)$ 整除 $\operatorname{ord}a$；若 $G'$ 有限，还整除 $\lvert G'\rvert$。两者互素时 $f(a)=e'$。
  3. 求幂的阶：$\operatorname{ord}(a^k)=\operatorname{ord}a/\gcd(\operatorname{ord}a,k)$。
  4. 交换且阶互素的元素相乘，可以保证阶相乘（[G-09](../foundations.md#g-09)）。反过来，若 $\operatorname{ord}a=mn$、$\gcd(m,n)=1$，则 $a$ 唯一地写成 $a=bc$，其中 $b,c$ 交换，$\operatorname{ord}b=m$，$\operatorname{ord}c=n$，而且 $b,c$ 都是 $a$ 的幂；唯一性是在预先指定各分量的阶之后才成立的。反复使用得到唯一的素数幂分解：$a=a_1\cdots a_r$，$a_i$ 两两交换，$\operatorname{ord}a_i$ 依次为 $\operatorname{ord}a$ 的各个素数幂因子。
  5. 数奇偶：用 $x\leftrightarrow x^{-1}$ 配对，不动点恰为 $x^2=e$ 的解。
- **易错点：**
  - 阶无限的情形要单独说明。
  - 一般同态只给出"整除"，不给出"相等"。
  - $\operatorname{ord}(ab)$ 与 $\operatorname{ord}a$、$\operatorname{ord}b$ 一般没有关系（$S_3$、$D_\infty$）；"交换且阶互素"可以保证阶相乘，但只是充分条件，不是必要条件：$S_6$ 中 $a=(12)(34)(56)$、$b=(123)$，按从右往左计算 $ab=(243)(56)\neq(134)(56)=ba$，但 $\operatorname{ord}(ab)=6=\operatorname{ord}a\cdot\operatorname{ord}b$。
- **对应卡片：** [G-35](#g-35)、[G-36(i)](#g-36)、[G-09](../foundations.md#g-09)、[F-01](../foundations.md#f-01)、[F-02](../foundations.md#f-02)、[F-26](../foundations.md#f-26)。
- **例题：** [题 (1)](hw02-stepwise.md#p-1)[(10)](hw02-stepwise.md#p-10)；[补充题 S1](hw02-stepwise.md#p-s1)、[S2](hw02-stepwise.md#p-s2)；[hw06 (3)](hw06-stepwise.md#p-3)（$p$-群的元素阶刻画）。

### <a id="topic-b"></a>专题 B：循环群计数

- **方法模板**（$G=\langle g\rangle$，$\lvert G\rvert=n$）：
  1. 把 $n$ 分解为 $\prod p_i^{a_i}$。
  2. 按下表计算：

| 求什么 | 公式 |
|---|---|
| $g^k$ 的阶，即 $\lvert\langle g^k\rangle\rvert$ | $n/\gcd(n,k)$ |
| $d$ 阶元个数（$d\mid n$） | $\varphi(d)$；$d\nmid n$ 时为 0 |
| 生成元个数 | $\varphi(n)$ |
| $d$ 阶子群 | 恰有一个：$\langle g^{n/d}\rangle=\{x:x^d=e\}$ |
| 子群个数 | $\tau(n)=\prod(a_i+1)$ |

  3. $\varphi$ 用 $\varphi(p^a)=p^{a-1}(p-1)$ 与积性来算。
  4. 判定一个有限群是否循环：$x^d=e$ 的解至多 $d$ 个（[G-12](../lemma-library.md#g-12)），或每个 $d\mid n$ 至多一个 $d$ 阶子群（[G-12](#patch-g-12) 补丁）。
- **易错点：**
  - 求 $\langle g^k\rangle$ 的阶要用 $\gcd(n,k)$，不能用 $n/k$：$\lvert\langle g^{520}\rangle\rvert=2025/5=405$。
  - 非循环群中同阶子群可以不止一个（$V_4$），$d$ 阶元的个数也不再是 $\varphi(d)$。
  - 直积中按阶计数用 [G-24](hw06-diff.md#g-24) 的公式。
- **对应卡片：** [G-36](#g-36)、[G-12](../lemma-library.md#g-12)、[G-24](hw06-diff.md#g-24)、[F-06](../foundations.md#f-06)、[F-14](../foundations.md#f-14)、[F-27](../foundations.md#f-27)。
- **例题：** [题 (4)](hw02-stepwise.md#p-4)；[补充题 S3](hw02-stepwise.md#p-s3)；[hw06 (4)](hw06-stepwise.md#p-4)（85 阶群循环）、[hw06 (11)](hw06-stepwise.md#p-11)（$\mathbb Z_6\oplus\mathbb Z_9$ 的 9 阶元）。

### <a id="topic-c"></a>专题 C：子群结构与有限性

- **方法模板：**
  1. 从 Lagrange 定理出发：子群的阶、元素的阶都整除群的阶；阶互素的子群交平凡（[F-04](../foundations.md#f-04)）。
  2. "没有非平凡子群"一类题：任取 $a\neq e$，得 $\langle a\rangle=G$，再排除无限阶与合数阶（[G-37(i)](#g-37)）。
  3. 无限群的问题分两种情形：有无限阶元时用 $\langle g\rangle\cong\mathbb Z$；元素全是有限阶时用 $G=\bigcup_x\langle x\rangle$（[G-37(ii)](#g-37)）。
  4. 子群的并：两个真子群盖不住全群；$H\cup K$ 是子群当且仅当一个包含另一个（[G-30](#patch-g-30) 补丁）。
- **无限群反例清单**（只举不证）：

| 现象 | 例子 |
|---|---|
| 无限群，但没有无限阶元 | $\mu_\infty$、$\mathbb Q/\mathbb Z$、$\bigoplus_{\mathbb N}\mathbb Z_2$ |
| 无限群，但每个真子群都有限 | $\mathbb Z(p^\infty)$ |
| 两个 2 阶元之积为无限阶 | $D_\infty$ |
| 没有极大子群 | $\mathbb Q$ |

- **易错点：**
  - "平凡子群"指 $\{e\}$ 与 $G$，[题 (3)](hw02-stepwise.md#p-3) 的结论包括一元群。
  - 无限群中不能做基数减法（C.7）。
- **对应卡片：** [G-37](#g-37)、[G-30](hw04-diff.md#g-30)、[F-04](../foundations.md#f-04)、[F-18](../foundations.md#f-18)。
- **例题：** [题 (2)](hw02-stepwise.md#p-2)[(3)](hw02-stepwise.md#p-3)[(5)](hw02-stepwise.md#p-5)；[补充题 S4](hw02-stepwise.md#p-s4)；[hw06 (12)](hw06-stepwise.md#p-12)（$\mathbb Z\oplus\mathbb Z$ 不循环）。

### <a id="topic-d"></a>专题 D：证明子群正规

- **方法清单：**

| 方法 | 适用场景 | 卡片 / 事实 |
|---|---|---|
| 按定义验证 $gHg^{-1}\subseteq H$ | 子群的元素容易写出 | [F-09](../foundations.md#f-09) |
| 证明 $N_G(H)=G$ | 已知正规化子 | [F-09(ii)](../foundations.md#f-09) |
| 指数为 2 | $[G:H]=2$ | [F-03](../foundations.md#f-03) |
| 写成同态的核 | 能找到同态 $\varphi$ 使 $H=\ker\varphi$ | 同态的核是正规子群（§0） |
| 唯一性、特征子群 | 唯一的某阶或某指数子群；正规子群的特征子群 | [G-03](#patch-g-03) 补丁 |
| 交与积 | $A,B\trianglelefteq G$ ⇒ $A\cap B$、$AB$ 正规；$B\le N_G(A)$（如 $A\trianglelefteq G$）⇒ $A\cap B\trianglelefteq B$（充分而不必要） | [G-38](#g-38) |
| 共轭类之并 | 类结构已知的有限群 | [G-27](hw04-diff.md#g-27) |
| 最小素因子指数 | 有限群中 $[G:H]=p$ 是 $\lvert G\rvert$ 的最小素因子 | [G-01](../foundations.md#g-01) |
| 指数阶乘判别 | $\lvert G\rvert\nmid n!$ | [G-02](hw05-diff.md#g-02) |
| N/C 定理 | $C_G(A)\trianglelefteq N_G(A)$ | [G-05](#patch-g-05) 补丁 |

- **正规子群的常用推论：** 与 $[G:N]$ 互素的有限阶元素落入 $N$；$g^{[G:N]}\in N$（[G-20](hw06-diff.md#g-20) 及其补丁）。
- **易错点：**
  - 正规性可以向下遗传到中间子群（[G-38](#g-38) 推论），但不能跨层传递（[G-03](../foundations.md#g-03) 的 $D_4$ 反例）。
  - $AB$ 未必是子群；它是子群当且仅当 $AB=BA$。
  - 证"非单"时，找到的正规子群要同时非平凡、且是真子群（C.4）。
- **例题：** [题 (6)](hw02-stepwise.md#p-6)[(7)](hw02-stepwise.md#p-7)[(8)](hw02-stepwise.md#p-8)[(9)](hw02-stepwise.md#p-9)[(11)](hw02-stepwise.md#p-11)；[补充题 S5](hw02-stepwise.md#p-s5)；[hw04 (S2)](hw04-stepwise.md#p-s2)（$S_4$ 的正规子群）；[hw06 (1)](hw06-stepwise.md#p-1)（$n$ 为奇数时，$2n$ 阶群有指数 2 的正规子群；删去"$n$ 奇"看 $A_4$：12 阶，没有指数 2 的子群）、[hw06 (7)](hw06-stepwise.md#p-7)（$N_G(P)\trianglelefteq G\Rightarrow P\trianglelefteq G$）。

---

## <a id="appendix"></a>附录：16 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw02-stepwise.md`，其中引用的基础事实见 `foundations.md`。

<a id="app-1"></a>**(1)** 对正整数 $m$，$(a^{-1})^m=(a^m)^{-1}$，所以 $(a^{-1})^m=e\iff a^m=e$。两者"使幂等于 $e$ 的正整数"集合相同，所以同阶（含阶无限的情形）。又 $ba=a^{-1}(ab)a$ 与 $ab$ 共轭，而共轭是自同构，保持阶，所以 $\operatorname{ord}(ab)=\operatorname{ord}(ba)$。∎（[G-35](#g-35)）

<a id="app-2"></a>**(2)** $H\cap K$ 是 $H$ 与 $K$ 的公共子群。由 Lagrange 定理，$\lvert H\cap K\rvert$ 整除 $\gcd(\lvert H\rvert,\lvert K\rvert)=1$，所以 $H\cap K=\{e_G\}$。∎（[F-04](../foundations.md#f-04)）

<a id="app-3"></a>**(3)** （⇐）$\{e\}$ 只有一个子群；素数阶群的子群的阶只能是 1 或 $p$（Lagrange）。（⇒）设 $G\neq\{e\}$ 没有非平凡子群。任取 $a\neq e$，则 $\langle a\rangle\neq\{e\}$，所以 $\langle a\rangle=G$。若 $a$ 的阶无限，则 $\langle a^2\rangle$ 不是 $\{e\}$，也不含 $a$，是非平凡子群，矛盾；所以 $\lvert G\rvert=n$ 有限。若 $n=st$，$1<s,t<n$，则 $\langle a^s\rangle$ 是 $t$ 阶子群，矛盾。所以 $n$ 是素数。∎（[G-37](#g-37)）

<a id="app-4"></a>**(4)** $2025=3^4\cdot5^2$，$G\cong\mathbb Z_{2025}$，$\operatorname{ord}g^k=2025/\gcd(k,2025)$。
- (a) 45 阶元即满足 $\gcd(k,2025)=45$ 的 $g^k$。写 $k=45j$（$0\le j<45$），条件化为 $\gcd(j,45)=1$，共 $\varphi(45)=6\cdot4=24$ 个。
- (b) 对每个 $d\mid2025$ 恰有一个 $d$ 阶子群 $\langle g^{2025/d}\rangle=\{x:x^d=e\}$，所以子群个数为 $\tau(2025)=5\cdot3=15$。
- (c) 生成元即满足 $\gcd(k,2025)=1$ 的 $g^k$，共 $\varphi(2025)=54\cdot20=1080$ 个。
- (d) $\gcd(520,2025)=5$，所以 $\lvert\langle g^{520}\rangle\rvert=2025/5=405$。

∎（[G-36](#g-36)）

<a id="app-5"></a>**(5)** 不一定含无限阶元：全体复单位根 $\mu_\infty$ 是 $\mathbb C^*$ 的子群，每个元素的阶都有限；而 $e^{2\pi i/n}$（$n\ge1$）两两不同，所以它是无限群。$\mathbb Q/\mathbb Z$、$\bigoplus_{\mathbb N}\mathbb Z_2$ 也是这样的例子。

一定有无限多个子群：若 $G$ 有无限阶元 $g$，则 $\langle g\rangle\cong\mathbb Z$，$\langle g^m\rangle$（$m\ge1$）两两不同。否则每个 $\langle x\rangle$ 都有限，而 $G=\bigcup_{x\in G}\langle x\rangle$；若子群只有有限个，$G$ 就是有限个有限集之并，与 $G$ 无限矛盾。∎（[G-37](#g-37)）

<a id="app-6"></a>**(6)** (i) $A\cap B\le B$。对 $b\in B$、$x\in A\cap B$，$bxb^{-1}\in A$（$A$ 正规），且 $bxb^{-1}\in B$，所以 $A\cap B\trianglelefteq B$；$A\subseteq B$ 时 $A\cap B=A$。(ii) $A$ 正规，所以对 $b\in B$ 有 $bA=Ab$，于是 $BA=AB$，从而 $AB$ 对乘法与逆封闭：$(AB)(AB)=A(BA)B=AB$，$(AB)^{-1}=BA=AB$，故 $AB\le G$。又 $A\subseteq AB$，且 $AB$ 中元素的共轭保持 $A$，所以 $A\trianglelefteq AB$。∎（[G-38](#g-38)）

<a id="app-7"></a>**(7)** 对 $g\in G$，$g(A\cap B)g^{-1}\subseteq gAg^{-1}\cap gBg^{-1}=A\cap B$。由[题 (6)](hw02-stepwise.md#p-6)，$AB\le G$；又 $g(ab)g^{-1}=(gag^{-1})(gbg^{-1})\in AB$。所以二者都是正规子群。∎（[G-38](#g-38)）

<a id="app-8"></a>**(8)** (a) $C_G(A)$ 是子群，且含于 $N_G(A)$。对 $n\in N_G(A)$、$c\in C_G(A)$、$a\in A$，记 $a'=n^{-1}an\in A$，则 $(ncn^{-1})a(ncn^{-1})^{-1}=nca'c^{-1}n^{-1}=na'n^{-1}=a$，所以 $ncn^{-1}\in C_G(A)$。（另证：$g\mapsto c_g\vert_A$ 是 $N_G(A)\to\operatorname{Aut}(A)$ 的同态，核为 $C_G(A)$。）(b) 由定义，$A\trianglelefteq G\iff$ 一切 $g$ 都满足 $gAg^{-1}=A\iff N_G(A)=G$。∎（[G-05](#patch-g-05) 补丁）

<a id="app-9"></a>**(9)** 对任意 $g\in G$，$gNg^{-1}$ 是 $r$ 阶子群（共轭是自同构）；由唯一性 $gNg^{-1}=N$。∎（[G-03](#patch-g-03) 补丁）

<a id="app-10"></a>**(10)** 设 $\operatorname{ord}a=n$，则 $f(a)^n=f(a^n)=f(e)=e'$，所以 $f(a)$ 的阶有限且整除 $n$。∎（[G-35](#g-35)）

<a id="app-11"></a>**(11)** $\operatorname{ord}(aN)$ 整除 $\operatorname{ord}a$（商映射是同态），又整除 $\lvert G/N\rvert$（Lagrange），二者互素，所以 $aN=N$，$a\in N$。∎（[G-20](hw06-diff.md#g-20)）

<a id="app-s1"></a>**(S1)** 记 $X=\{x:\operatorname{ord}x>2\}$。由[题 (1)](hw02-stepwise.md#p-1)，$x\in X\Rightarrow x^{-1}\in X$，且 $x^{-1}\neq x$（否则 $x^2=e$）。所以 $X$ 分成若干对 $\{x,x^{-1}\}$，$\lvert X\rvert$ 是偶数。若 $\lvert G\rvert$ 为偶数，则 $G\setminus X=\{x:x^2=e\}$ 也有偶数个元素；它含 $e$，所以还含某个 $x\neq e$，这就是 2 阶元。∎（[G-35](#g-35)）

<a id="app-s2"></a>**(S2)** 取 $um+vn=1$，令 $b=a^{vn}$、$c=a^{um}$，则 $bc=cb=a$。由 $\gcd(m,v)=\gcd(n,u)=1$，$\operatorname{ord}b=mn/\gcd(vn,mn)=m$，$\operatorname{ord}c=n$。若另有 $a=b'c'=c'b'$，$\operatorname{ord}b'=m$，$\operatorname{ord}c'=n$，则 $a^{vn}=b'^{vn}c'^{vn}=b'^{1-um}=b'$，所以 $b'=b$；同理 $c'=c$。∎（[G-09](#patch-g-09) 补丁）

<a id="app-s3"></a>**(S3)** 记 $\psi(d)$ 为 $d$ 阶元个数。若 $\psi(d)>0$，则所有 $d$ 阶元都生成同一个 $d$ 阶子群，且是它的生成元，所以 $\psi(d)=\varphi(d)$；故总有 $\psi(d)\le\varphi(d)$。而 $\sum_{d\mid n}\psi(d)=n=\sum_{d\mid n}\varphi(d)$，所以 $\psi(n)=\varphi(n)\ge1$，$G$ 有 $n$ 阶元，是循环群。∎（[G-12](#patch-g-12) 补丁）

<a id="app-s4"></a>**(S4)** 设 $G=H\cup K$，$H,K$ 为真子群。不能有 $H\subseteq K$（否则 $G=K$），所以有 $h\in H\setminus K$；同理有 $k\in K\setminus H$。若 $hk\in H$，则 $k\in H$；若 $hk\in K$，则 $h\in K$，都矛盾。三个子群的例子：$V_4=\mathbb Z_2\times\mathbb Z_2$ 是三个 2 阶子群 $\langle(1,0)\rangle$、$\langle(0,1)\rangle$、$\langle(1,1)\rangle$ 之并。∎（[G-30](#patch-g-30) 补丁）

<a id="app-s5"></a>**(S5)** $G/N$ 是 $n$ 阶群，所以 $(gN)^n=N$，即 $g^n\in N$。$N$ 不正规时结论不成立：$S_3$ 中 $H=\langle(12)\rangle$ 的指数为 3，而 $(13)^3=(13)\notin H$。∎（[G-20](#patch-g-20) 补丁）
