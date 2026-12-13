# 第八次作业 · 中层引理 Diff（对 v0.6：G-01~G-43）

> 输入：《抽象代数第八次作业》(2026-12-03)，原题 5 道（(4)(5) 含小问）；另补经典题 10 道（S1~S10，题面见下，按专题分组）。只有题目、没有解答，所以先给出严谨证明（见附录），再从中提取引理。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×6（G-44~G-49，新开域论四节）｜PATCH ×1（常驻反例池）｜SKIP 1 项（(5)(c)）｜专题 4 个（J~M，见 §4）。
> 本批进入域论。每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。依据中的 F-xx（本批新增 F-30~F-36）见 `foundations.md`；§0 本批起可以直接引用域与多项式的定义和常用事实、线性代数的若干事实（含 Cayley–Hamilton）、Eisenstein 判别法、有理根定理、Lindemann 定理（$\pi$ 超越）。
> 根式约定（conventions C.9）：$\sqrt[3]2$ 指实立方根；题 (4) 中的 $\sqrt{\sqrt[3]2-i}$ 指 $\sqrt[3]2-i$ 的任一平方根，结论与选取无关。补充题按 conventions D.1 只选与本章内容匹配、难度与考试相当的经典题。

## <a id="supplement"></a>补充题（经典题，非作业原题）

按专题分组：每组先列出属于该专题的原题，再写出补充题的完整题面。本批专题为 J~M，接第三次作业的 E~I。

- **专题 J　扩张次数与塔定律**（原题：[题 (1)](hw08-stepwise.md#p-1)[(3)](hw08-stepwise.md#p-3)）
  - **(S1)** 设 $F/K$ 是域扩张，$\alpha,\beta\in F$ 在 $K$ 上代数，$[K(\alpha):K]=m$，$[K(\beta):K]=n$。证明：(a) $[K(\alpha,\beta):K]\le mn$，且 $m$、$n$ 都整除 $[K(\alpha,\beta):K]$；(b) 若 $\gcd(m,n)=1$，则 $[K(\alpha,\beta):K]=mn$；(c) 求 $[\mathbb Q(\sqrt2,\sqrt[3]3):\mathbb Q]$。
  - **(S2)** 设 $u$ 在 $K$ 上代数，且 $[K(u):K]$ 是奇数。证明 $K(u)=K(u^2)$，并举例说明"奇数"不能去掉。
  - **(S3)** 设 $F/K$ 是有限扩张，$f\in K[x]$ 不可约，$\deg f=d>1$，且 $\gcd(d,[F:K])=1$。证明 $f$ 在 $F$ 中没有根。由此说明：$x^3-2$ 在 $\mathbb Q$ 的任何二次扩张 $F$（$[F:\mathbb Q]=2$）中都没有根。
- **专题 K　单扩张与生成元**（原题：[题 (2)](hw08-stepwise.md#p-2)）
  - **(S4)** 证明 $[\mathbb Q(\sqrt2,\sqrt3):\mathbb Q]=4$，$\mathbb Q(\sqrt2,\sqrt3)=\mathbb Q(\sqrt2+\sqrt3)$，并求 $\sqrt2+\sqrt3$ 在 $\mathbb Q$ 上的极小多项式。$\sqrt2\cdot\sqrt3$ 是否也生成 $\mathbb Q(\sqrt2,\sqrt3)$？
  - **(S5)** 设 $u$ 在 $K$ 上代数。证明 $K(u)=K[u]$。并在 $\mathbb Q(\sqrt[3]2)$ 中把 $(1+\sqrt[3]2)^{-1}$ 与 $(1+\sqrt[3]2+\sqrt[3]4)^{-1}$ 写成 $a+b\sqrt[3]2+c\sqrt[3]4$（$a,b,c\in\mathbb Q$）的形式。
- **专题 L　极小多项式与不可约性**（原题：[题 (4)](hw08-stepwise.md#p-4)）
  - **(S6)** 求 $\sqrt[3]2+\sqrt3$ 在 $\mathbb Q$ 上的极小多项式。
  - **(S7)** 设 $p$ 为素数，$\zeta=e^{2\pi i/p}$。证明 $\Phi_p(x)=x^{p-1}+x^{p-2}+\dots+x+1$ 在 $\mathbb Q$ 上不可约，从而它是 $\zeta$ 在 $\mathbb Q$ 上的极小多项式，$[\mathbb Q(\zeta):\mathbb Q]=p-1$。
  - **(S8)** (a) 证明 $x^4+1$ 在 $\mathbb Q$ 上不可约，并求 $[\mathbb Q(e^{\pi i/4}):\mathbb Q]$。(b) 证明 $x^4+1$ 在 $\mathbb Q(\sqrt2)$、$\mathbb Q(i)$、$\mathbb Q(\sqrt{-2})$ 上都可约（$\sqrt{-2}=\sqrt2\,i$）。(c) 证明 $x^4+4$ 在 $\mathbb Q$ 上可约。
- **专题 M　超越元与单超越扩张**（原题：[题 (5)](hw08-stepwise.md#p-5)）
  - **(S9)** 设 $x$ 在 $K$ 上超越，$n\ge1$。证明 $[K(x):K(x^n)]=n$，且 $t^n-x^n$ 是 $x$ 在 $K(x^n)$ 上的极小多项式。由此说明 $K(x)/K$ 有无穷多个中间域。
  - **(S10)** 设 $F/K$ 是域扩张。(a) 若 $\alpha,\beta\in F$ 在 $K$ 上代数，证明 $\alpha\pm\beta$、$\alpha\beta$ 以及 $\alpha/\beta$（$\beta\neq0$）都在 $K$ 上代数；从而 $F$ 中在 $K$ 上代数的元素全体构成 $F$ 的子域。(b) 若 $u\in F$ 在 $K$ 上超越，$\alpha\in F$ 在 $K$ 上代数，证明 $u+\alpha$ 在 $K$ 上超越；$\alpha\neq0$ 时 $u\alpha$ 也在 $K$ 上超越。(c) 写出无穷多个两两不同的超越实数（可以引用 $\pi$ 是超越数）。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | 塔定律 $[F:K]=[F:K(u)]\,[K(u):K]$ | $K(u)$ 是中间域；有限扩张中的元素自动是代数元 | ADD [G-44](#g-44) |
| <a id="tbl-2"></a>(2) | $K(u)\subseteq E(u)\subseteq F=K(u)$ | $K(S)$ 是含 $K\cup S$ 的最小子域（[F-30](../foundations.md#f-30)） | ADD [G-45](#g-45) |
| <a id="tbl-3"></a>(3) | 由 (1)，$[K(u):K]\in\{1,p\}$；$u\notin K$ 排除 1；次数相等推出域相等 | $[F:K(u)]=1\Rightarrow F=K(u)$（[F-31](../foundations.md#f-31)） | 并入 [G-44](#g-44) |
| <a id="tbl-4"></a>(4) | $\theta=\sqrt[3]2-i$ 生成 $\mathbb Q(\sqrt[3]2,i)$，次数 6，得 $g$；$\alpha^2=\theta$，$f=g(x^2)$；次数只能是 6 或 12，用 $m(x)m(-x)$ 比较常数项 $5$ | 解出 $i$ 时分母非零；$\theta$ 不是 $\mathbb Q(\theta)$ 中的平方 | ADD [G-46](#g-46)、[G-47](#g-47)；并入 [G-45](#g-45) |
| <a id="tbl-5"></a>(5) | $v=f(u)/g(u)$，$u$ 是 $f(t)-vg(t)$ 的根；塔定律反证 $v$ 超越；Lindemann 定理 | 多项式非零要用 $v\notin K$；$K(u)=K(v)(u)$ | ADD [G-48](#g-48)、[G-49](#g-49)；(c) SKIP |
| <a id="tbl-s1"></a>(S1) | $K(\alpha,\beta)=K(\alpha)(\beta)$，$\beta$ 在 $K(\alpha)$ 上次数 $\le n$；$m,n$ 都整除总次数 | 互素时 $\operatorname{lcm}=mn$，夹逼 | 并入 [G-44](#g-44) |
| <a id="tbl-s2"></a>(S2) | $[K(u):K(u^2)]\le2$ 整除奇数 | $K(u)=K(u^2)(u)$ | 并入 [G-44](#g-44) |
| <a id="tbl-s3"></a>(S3) | 有根 ⇒ $d\mid[F:K]$ | 不可约多项式除以首项系数就是极小多项式 | 并入 [G-44](#g-44) |
| <a id="tbl-s4"></a>(S4) | 由 $\theta^3$ 解出 $\sqrt2$、$\sqrt3$；次数 4 | $\sqrt3\notin\mathbb Q(\sqrt2)$ 要比较基下的系数 | 并入 [G-45](#g-45)、[G-46](#g-46) |
| <a id="tbl-s5"></a>(S5) | $K(u)=K[u]$；$(1+a)(1-a+a^2)=3$ | Bézout 求逆；$1,a,a^2$ 是基保证表示唯一 | 并入 [G-45](#g-45) |
| <a id="tbl-s6"></a>(S6) | 解出 $\sqrt3=\frac{\theta^3+9\theta-2}{3\theta^2+3}$；次数 6 | 先证生成再定次数 | 并入 [G-46](#g-46) |
| <a id="tbl-s7"></a>(S7) | $\Phi_p(x+1)$ 满足 Eisenstein 条件 | 代换保持不可约性（[F-36](../foundations.md#f-36)） | 并入 [G-46](#g-46) |
| <a id="tbl-s8"></a>(S8) | $(x+1)^4+1$ 用 Eisenstein；三种分解；$x^4+4$ 的分解 | 不可约性依赖基域；[G-47](#g-47) 只是充分条件 | 并入 [G-46](#g-46)、[G-47](#g-47)；PATCH 反例池 |
| <a id="tbl-s9"></a>(S9) | 上界由 $t^n-x^n$；下界通分后按指数模 $n$ 的余数分开 | $x^n$ 仍超越（[F-34](../foundations.md#f-34)） | 并入 [G-48](#g-48) |
| <a id="tbl-s10"></a>(S10) | $K(\alpha,\beta)$ 有限 ⇒ 其中元素代数；反证 | 不必求 $\alpha+\beta$ 的极小多项式 | 并入 [G-49](#g-49) |

---

## 1. ADD

### <a id="g-44"></a>[ADD] G-44 [扩张次数] 塔定律的整除推论：子扩张的次数整除总次数；素数次扩张；互素次数相乘
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-44)

<details><summary>被引用于 20 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw08 Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (3)](#tbl-3) · [拆解表 (S1)](#tbl-s1) · [拆解表 (S2)](#tbl-s2) · [拆解表 (S3)](#tbl-s3) · [G-46 卡 第 6 步](#g-46-6) · [G-49 卡 第 1 步](#g-49-1) · [反例池补丁](#patch-pool) · [专题 J](#topic-j) · [附录 (1)](#app-1) · [附录 (3)](#app-3) · [附录 (S1)](#app-s1) · [附录 (S2)](#app-s2) · [附录 (S3)](#app-s3)

**hw08 逐步**：[(1)](hw08-stepwise.md#p-1) · [(3)](hw08-stepwise.md#p-3) · [(S1)](hw08-stepwise.md#p-s1) · [(S2)](hw08-stepwise.md#p-s2) · [(S3)](hw08-stepwise.md#p-s3)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i) 设 $F/K$ 是有限扩张，$E$ 是中间域，则 $[E:K]$ 与 $[F:E]$ 都整除 $[F:K]$。特别地，每个 $u\in F$ 都在 $K$ 上代数，且 $[K(u):K]$（即 $u$ 的极小多项式的次数）整除 $[F:K]$。
  - (ii) 若 $[F:K]=p$ 是素数，则 $F/K$ 的中间域只有 $K$ 与 $F$；对每个 $u\in F\setminus K$ 都有 $F=K(u)$，特别地 $F/K$ 是单扩张。
  - (iii) 设 $\alpha,\beta\in F$ 在 $K$ 上代数，$[K(\alpha):K]=m$，$[K(\beta):K]=n$。则 $\beta$ 在 $K(\alpha)$ 上的次数不超过 $n$，$[K(\alpha,\beta):K]\le mn$，且 $\operatorname{lcm}(m,n)$ 整除 $[K(\alpha,\beta):K]$；若 $\gcd(m,n)=1$，则 $[K(\alpha,\beta):K]=mn$。例：$[\mathbb Q(\sqrt2,\sqrt[3]3):\mathbb Q]=6$。
  - (iv) 设 $F/K$ 是有限扩张，$f\in K[x]$ 不可约，$\deg f=d>1$，$\gcd(d,[F:K])=1$，则 $f$ 在 $F$ 中没有根。例：$x^3-2$ 在 $\mathbb Q$ 的任何二次扩张中没有根。
  - (v) 若 $u$ 在 $K$ 上代数且 $[K(u):K]$ 是奇数，则 $K(u)=K(u^2)$。
- **考场触发信号：** "证明单扩张 $K(u)/K$ 的扩张次数是 $[F:K]$ 的因子"；"$[F:K]$ 为素数，证明 $F=K(u)$ / 没有真中间域"；"求 $[K(\alpha,\beta):K]$"；"证明某个不可约多项式在某个扩张中没有根"；"证明 $K(u)=K(u^2)$"。实例：[题 (1)](hw08-stepwise.md#p-1)[(3)](hw08-stepwise.md#p-3)，[补充题 S1](hw08-stepwise.md#p-s1)、[S2](hw08-stepwise.md#p-s2)、[S3](hw08-stepwise.md#p-s3)；[题 (5)(b)](hw08-stepwise.md#p-5) 的反证也是同一思路。
- **一句话复现锚点：** 塔定律 $[F:K]=[F:E][E:K]$；求次数用"整除给下界、生成元给上界"夹逼；证 $E=F$ 只需 $[F:E]=1$。

- **详细证明：**

    **(i)**

    1. <a id="g-44-1"></a>$K\subseteq E\subseteq F$ 且 $[F:K]$ 有限，所以 $[E:K]$、$[F:E]$ 都有限，$[F:K]=[F:E]\,[E:K]$，二者都整除 $[F:K]$。
        - 【依据】[F-31(ii)](../foundations.md#f-31)（塔定律）。
    2. <a id="g-44-2"></a>对 $u\in F$：$u$ 在 $K$ 上代数；$K(u)$ 是中间域；$[K(u):K]$ 等于 $u$ 的极小多项式的次数，并整除 $[F:K]$。
        - 【依据】[F-33(iv)](../foundations.md#f-33)（有限扩张中的元素都代数）；[F-30(i)](../foundations.md#f-30)（$K(u)\subseteq F$）；[F-33(iii)](../foundations.md#f-33)；第 1 步。

    **(ii)**

    3. <a id="g-44-3"></a>设 $E$ 是中间域。由第 1 步 $[E:K]\mid p$，所以 $[E:K]=1$ 或 $p$：前者给出 $E=K$；后者给出 $[F:E]=1$，即 $E=F$。
        - 【依据】第 1 步；$p$ 是素数；[F-31(ii)(iii)](../foundations.md#f-31)（$[F:E]=1\iff F=E$）。
    4. <a id="g-44-4"></a>设 $u\in F\setminus K$。$K(u)$ 是中间域，且 $u\in K(u)$、$u\notin K$，所以 $K(u)\neq K$；由第 3 步 $K(u)=F$。
        - 【依据】[F-30(i)](../foundations.md#f-30)；第 3 步。

    **(iii)**

    5. <a id="g-44-5"></a>设 $q$ 是 $\beta$ 在 $K$ 上的极小多项式，$\deg q=n$。$q\in K[x]\subseteq K(\alpha)[x]$ 且 $q(\beta)=0$，所以 $\beta$ 在 $K(\alpha)$ 上代数，它在 $K(\alpha)$ 上的极小多项式整除 $q$，于是 $[K(\alpha)(\beta):K(\alpha)]\le n$。
        - 【依据】[F-32(ii)](../foundations.md#f-32)（以 $K(\alpha)$ 为基域）；[F-33(iii)](../foundations.md#f-33)；次数公式。
    6. <a id="g-44-6"></a>$K(\alpha,\beta)=K(\alpha)(\beta)$，所以 $[K(\alpha,\beta):K]=[K(\alpha)(\beta):K(\alpha)]\cdot m\le nm$。
        - 【依据】[F-30(ii)](../foundations.md#f-30)；[F-31(ii)](../foundations.md#f-31)（塔定律）；第 5 步。
    7. $K(\alpha)$、$K(\beta)$ 都是有限扩张 $K(\alpha,\beta)/K$ 的中间域，所以 $m$、$n$ 都整除 $N=[K(\alpha,\beta):K]$，从而 $\operatorname{lcm}(m,n)\mid N$。
        - 【依据】第 6 步（$N$ 有限）；第 1 步；§0 初等数论（公倍数是 lcm 的倍数）。
    8. 若 $\gcd(m,n)=1$，则 $\operatorname{lcm}(m,n)=mn$，于是 $mn\mid N$ 且 $N\le mn$，所以 $N=mn$。
        - 【依据】§0 初等数论（$\gcd(m,n)=1\Rightarrow\operatorname{lcm}(m,n)=mn$）；第 6、7 步。
    9. <a id="g-44-9"></a>例：$x^2-2$、$x^3-3$ 分别由 Eisenstein 判别法（$p=2$、$p=3$）在 $\mathbb Q$ 上不可约，是 $\sqrt2$、$\sqrt[3]3$ 的极小多项式，次数为 2、3；$\gcd(2,3)=1$，所以 $[\mathbb Q(\sqrt2,\sqrt[3]3):\mathbb Q]=6$。
        - 【依据】Eisenstein 判别法；[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)；第 8 步。

    **(iv)**

    10. <a id="g-44-10"></a>设 $\alpha\in F$ 是 $f$ 的根。$f$ 除以首项系数后首一、不可约、以 $\alpha$ 为根，是 $\alpha$ 的极小多项式，所以 $[K(\alpha):K]=d$；由第 2 步 $d\mid[F:K]$。又 $d\mid d$，所以 $d\mid\gcd(d,[F:K])=1$，与 $d>1$ 矛盾。
        - 【依据】[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)；第 2 步；§0 初等数论（公因子整除 gcd）。
    11. 例：$x^3-2$ 由 Eisenstein 判别法（$p=2$）不可约，$\gcd(3,2)=1$，所以它在任何满足 $[F:\mathbb Q]=2$ 的 $F$ 中没有根。
        - 【依据】Eisenstein 判别法；第 10 步。

    **(v)**

    12. <a id="g-44-12"></a>$u^2\in K(u)$，所以 $K(u^2)\subseteq K(u)$，且 $K(u^2)(u)=K(u)$；$u$ 是 $x^2-u^2\in K(u^2)[x]$ 的根，所以 $[K(u):K(u^2)]\le2$。
        - 【依据】[F-30(i)(iii)](../foundations.md#f-30)（$u^2\in K(u)$ ⇒ $K(u^2)(u)=K(u)$）；[F-32(ii)](../foundations.md#f-32)、[F-33(iii)](../foundations.md#f-33)（$u$ 在 $K(u^2)$ 上的极小多项式整除 $x^2-u^2$）。
    13. <a id="g-44-13"></a>由塔定律，$[K(u):K(u^2)]$ 整除奇数 $[K(u):K]$，所以不等于 2，只能为 1，$K(u)=K(u^2)$。
        - 【依据】[F-31(ii)(iii)](../foundations.md#f-31)；[F-33(iii)](../foundations.md#f-33)（$[K(u):K]$ 有限）；第 12 步。

- **隐藏胶水与易错点：**
  - ① 塔定律要求一条链 $K\subseteq E\subseteq F$。$K(\alpha)$ 与 $K(\beta)$ 互不包含时，不能把 $m$、$n$ 直接相乘，要先写成 $K(\alpha,\beta)=K(\alpha)(\beta)$。
  - ② $\beta$ 在 $K(\alpha)$ 上的次数只是"$\le n$"：极小多项式在更大的域上可能变得可约（[G-47](#g-47) 的十二次多项式在 $\mathbb Q(i)$ 上分解成两个六次因子）。所以 (iii) 一般只给出上界，要配合"整除"才能定出次数。
  - ③ 证 $F=K(u)$ 只需次数相等（[F-31(iii)](../foundations.md#f-31)），不必把 $F$ 的元素写成 $u$ 的多项式。
  - ④ (ii) 中 $u\notin K$ 是为了排除 $[K(u):K]=1$；漏掉这一句，结论不成立（$u\in K$ 时 $K(u)=K$）。
  - ⑤ (i) 要求 $F/K$ 有限，对无限扩张谈"整除"没有意义。[题 (1)](hw08-stepwise.md#p-1) 中 $u$ 是代数元这一点也来自有限性（[F-33(iv)](../foundations.md#f-33)），不必另设。
- **条件边界与典型反例：**
  - (iii) 删"互素"：$\mathbb Q(\sqrt2,\sqrt8)=\mathbb Q(\sqrt2)$，$m=n=2$，次数为 $2<4$；$\mathbb Q(\sqrt[3]2,\omega\sqrt[3]2)$（$\omega=e^{2\pi i/3}$），$m=n=3$，次数为 $6<9$。但删去"互素"后只是**未必**取到 $mn$，不是一定取不到：$\mathbb Q(\sqrt2,\sqrt3)$ 中 $m=n=2$，$\gcd=2$，次数仍为 $4=mn$（[补充题 S4](hw08-stepwise.md#p-s4)）。
  - (ii) 删"素数"：$[\mathbb Q(\sqrt2,\sqrt3):\mathbb Q]=4$，有真中间域 $\mathbb Q(\sqrt2)$，而 $\sqrt2\notin\mathbb Q$ 不生成全域。
  - (iv) 删"互素"：$x^2-2$ 在二次扩张 $\mathbb Q(\sqrt2)$ 中有根。
  - (v) 删"奇数"：$u=\sqrt2$，$\mathbb Q(u^2)=\mathbb Q\neq\mathbb Q(\sqrt2)$。但偶数次时 $K(u)=K(u^2)$ 只是**未必**成立：$u=1+\sqrt2$ 在 $\mathbb Q$ 上是 2 次的，而 $u^2=3+2\sqrt2$，$u=(u^2-1)/2$，所以 $\mathbb Q(u)=\mathbb Q(u^2)$。
- **来源溯源：** [题 (1)](hw08-stepwise.md#p-1)[(3)](hw08-stepwise.md#p-3)；[补充题 S1](hw08-stepwise.md#p-s1)、[S2](hw08-stepwise.md#p-s2)、[S3](hw08-stepwise.md#p-s3)。

### <a id="g-45"></a>[ADD] G-45 [单扩张] 生成元的操作：上移到中间域、逐个添加、化成多项式、找本原元
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-45)

<details><summary>被引用于 22 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw08 Diff**：[拆解表 (2)](#tbl-2) · [拆解表 (4)](#tbl-4) · [拆解表 (S4)](#tbl-s4) · [拆解表 (S5)](#tbl-s5) · [G-46 卡](#g-46) · [G-46 卡 第 4 步](#g-46-4) · [G-46 卡 第 5 步](#g-46-5) · [G-46 卡 第 6 步](#g-46-6) · [反例池补丁](#patch-pool) · [专题 K](#topic-k) · [专题 L](#topic-l) · [附录 (2)](#app-2) · [附录 (4)](#app-4) · [附录 (S4)](#app-s4) · [附录 (S5)](#app-s5) · [附录 (S6)](#app-s6)

**hw08 逐步**：[(2)](hw08-stepwise.md#p-2) · [(4)](hw08-stepwise.md#p-4) · [(S4)](hw08-stepwise.md#p-s4) · [(S5)](hw08-stepwise.md#p-s5) · [(S6)](hw08-stepwise.md#p-s6)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i)（上移）设 $F=K(S)$，$E$ 是 $F/K$ 的中间域，则 $F=E(S)$。特别地，$F=K(u)$ 是单扩张时 $F=E(u)$：$F/E$ 也是单扩张，原来的生成元 $u$ 仍是生成元。
  - (ii)（逐个添加）$K(\alpha,\beta)=K(\alpha)(\beta)=K(\beta)(\alpha)$；若 $\beta\in K(\alpha)$，则 $K(\alpha,\beta)=K(\alpha)$。
  - (iii)（化成多项式）设 $u$ 在 $K$ 上代数，极小多项式 $p$ 的次数为 $n$。则 $K(u)=K[u]$，每个元素唯一地写成 $c_0+c_1u+\dots+c_{n-1}u^{n-1}$（$c_i\in K$）；非零元 $f(u)$ 的逆为 $a(u)$，其中 $a,b\in K[x]$ 满足 $af+bp=1$。例：在 $\mathbb Q(\sqrt[3]2)$ 中 $(1+\sqrt[3]2)^{-1}=\frac13-\frac13\sqrt[3]2+\frac13\sqrt[3]4$，$(1+\sqrt[3]2+\sqrt[3]4)^{-1}=-1+\sqrt[3]2$。
  - (iv)（证 $K(\alpha,\beta)=K(\theta)$）设 $\theta\in K(\alpha,\beta)$，则 $K(\theta)\subseteq K(\alpha,\beta)$；以下任一条成立时等号成立：(a) $\alpha,\beta\in K(\theta)$（把 $\alpha,\beta$ 写成 $\theta$ 的有理式）；(b) $[K(\alpha,\beta):K]$ 有限且 $[K(\theta):K]=[K(\alpha,\beta):K]$。例：$\mathbb Q(\sqrt2+\sqrt3)=\mathbb Q(\sqrt2,\sqrt3)$；$\mathbb Q(\sqrt[3]2-i)=\mathbb Q(\sqrt[3]2,i)$；$\mathbb Q(\sqrt[3]2+\sqrt3)=\mathbb Q(\sqrt[3]2,\sqrt3)$。
- **考场触发信号：** "$E$ 是 $F/K$ 的中间域，$F/K$ 是单扩张，证明 $F/E$ 也是单扩张"；"把 $\frac1{1+\sqrt[3]2}$ 化成 $a+b\sqrt[3]2+c\sqrt[3]4$"；"证明 $\mathbb Q(\sqrt2,\sqrt3)=\mathbb Q(\sqrt2+\sqrt3)$"；"证明 $K(u)=K[u]$"；求极小多项式时先证"$\theta$ 生成整个域"（与 [G-46](#g-46) 配合）。实例：[题 (2)](hw08-stepwise.md#p-2)，[补充题 S4](hw08-stepwise.md#p-s4)、[S5](hw08-stepwise.md#p-s5)，[题 (4)](hw08-stepwise.md#p-4) 与[补充题 S6](hw08-stepwise.md#p-s6) 的第一步。
- **一句话复现锚点：** $K(S)$ 是含 $K\cup S$ 的最小子域（[F-30](../foundations.md#f-30)）：证"$\subseteq$"只要验证生成元落在右边。代数元生成的域就是多项式环 $K[u]$，求逆用 Bézout 或凑因式。

- **详细证明：**

    **(i)**

    1. <a id="g-45-1"></a>$E(S)$ 是 $F$ 的子域，含 $E\supseteq K$ 与 $S$，所以 $K(S)\subseteq E(S)$。
        - 【依据】[F-30(i)](../foundations.md#f-30)（$K(S)$ 含于每个包含 $K\cup S$ 的子域）；$K\subseteq E$。
    2. <a id="g-45-2"></a>$F=K(S)\subseteq E(S)\subseteq F$，所以 $F=E(S)$。取 $S=\{u\}$ 得 $F=E(u)$。
        - 【依据】第 1 步；$E(S)$ 是 $F$ 的子域（[F-30(i)](../foundations.md#f-30)，以 $E$ 为基域）。

    **(ii)**

    3. <a id="g-45-3"></a>$K(\alpha,\beta)=K(\alpha)(\beta)=K(\beta)(\alpha)$；若 $\beta\in K(\alpha)$，则 $K(\alpha,\beta)=K(\alpha)$。
        - 【依据】[F-30(ii)(iii)](../foundations.md#f-30)。

    **(iii)**

    4. <a id="g-45-4"></a>$K(u)=K[u]$；$1,u,\dots,u^{n-1}$ 是 $K$-基，所以表示唯一；$f(u)\neq0$ 时 $f(u)^{-1}=a(u)$（$af+bp=1$）。
        - 【依据】[F-33(i)(ii)](../foundations.md#f-33)。
    5. <a id="g-45-5"></a>例：记 $a=\sqrt[3]2$。$x^3-2$ 由 Eisenstein 判别法（$p=2$）不可约，是 $a$ 的极小多项式，$1,a,a^2$ 是基。$(1+a)(1-a+a^2)=1+a^3=3$，所以 $(1+a)^{-1}=\frac13(1-a+a^2)$；$(1+a+a^2)(a-1)=a^3-1=1$，所以 $(1+a+a^2)^{-1}=a-1$。
        - 【依据】Eisenstein 判别法；[F-32(iv)](../foundations.md#f-32)；[F-33(i)](../foundations.md#f-33)；直接计算（$a^3=2$）。

    **(iv)**

    6. <a id="g-45-6"></a>$K(\alpha,\beta)$ 是含 $K$ 与 $\theta$ 的子域，所以 $K(\theta)\subseteq K(\alpha,\beta)$。若 (a)，则 $K(\theta)$ 是含 $K\cup\{\alpha,\beta\}$ 的子域，所以 $K(\alpha,\beta)\subseteq K(\theta)$。若 (b)，则 $K(\theta)$ 是有限扩张 $K(\alpha,\beta)/K$ 的中间域，次数与全域相同，所以等于全域。
        - 【依据】[F-30(i)](../foundations.md#f-30)；[F-31(iii)](../foundations.md#f-31)（有限时，次数相同的中间域等于全域）。
    7. 例 1：$\theta=\sqrt2+\sqrt3$，$\theta^3=11\sqrt2+9\sqrt3$，所以 $\sqrt2=\frac12(\theta^3-9\theta)$，$\sqrt3=\frac12(11\theta-\theta^3)$，由 (a) 得 $\mathbb Q(\theta)=\mathbb Q(\sqrt2,\sqrt3)$。
        - 【依据】直接计算（$(\sqrt2+\sqrt3)^3=2\sqrt2+6\sqrt3+9\sqrt2+3\sqrt3$）；子域对四则运算封闭；第 6 步。
    8. 例 2：$\theta=\sqrt[3]2-i$。由 $(\theta+i)^3=2$ 展开得 $\theta^3+3i\theta^2-3\theta-i=2$，即 $i(3\theta^2-1)=2+3\theta-\theta^3$。$\theta^2=\sqrt[3]4-1-2\sqrt[3]2\,i$，所以 $3\theta^2-1$ 的虚部为 $-6\sqrt[3]2\neq0$，$3\theta^2-1\neq0$。于是 $i=\frac{2+3\theta-\theta^3}{3\theta^2-1}\in\mathbb Q(\theta)$，$\sqrt[3]2=\theta+i\in\mathbb Q(\theta)$，由 (a) 得 $\mathbb Q(\theta)=\mathbb Q(\sqrt[3]2,i)$。
        - 【依据】直接计算（$i^2=-1$，$i^3=-i$）；§0 数系与复数（$x+yi$ 的表示唯一）；子域对四则运算封闭；第 6 步。
    9. 例 3：$\theta=\sqrt[3]2+\sqrt3$。由 $(\theta-\sqrt3)^3=2$ 展开得 $\theta^3-3\sqrt3\,\theta^2+9\theta-3\sqrt3=2$，即 $\sqrt3\,(3\theta^2+3)=\theta^3+9\theta-2$。$\theta$ 是实数，$3\theta^2+3>0$，所以 $\sqrt3=\frac{\theta^3+9\theta-2}{3\theta^2+3}\in\mathbb Q(\theta)$，$\sqrt[3]2=\theta-\sqrt3\in\mathbb Q(\theta)$，由 (a) 得 $\mathbb Q(\theta)=\mathbb Q(\sqrt[3]2,\sqrt3)$。
        - 【依据】直接计算（$(\sqrt3)^2=3$，$(\sqrt3)^3=3\sqrt3$）；§0（实数的平方非负）；第 6 步。

- **隐藏胶水与易错点：**
  - ① (i) 是把生成元"上移"到更大的基域；反方向（由 $F/E$ 单推出 $E/K$ 单）不是本卡的内容。
  - ② 只写"$\theta\in K(\alpha,\beta)$"只得到一个包含；另一个包含要么把 $\alpha,\beta$ 解成 $\theta$ 的有理式，要么比较次数。
  - ③ 解出 $i=\frac{2+3\theta-\theta^3}{3\theta^2-1}$ 时要验证分母不为零。
  - ④ 写成 $a+b\sqrt[3]2+c\sqrt[3]4$ 的结果唯一，是因为 $1,\sqrt[3]2,\sqrt[3]4$ 是基（需要 $x^3-2$ 不可约）；比较系数也以此为前提。
  - ⑤ $K(u)=K[u]$ 只对代数元成立：$u$ 超越时 $u^{-1}\notin K[u]$。
- **条件边界与典型反例：**
  - (iii) 删"代数"：$u$ 在 $K$ 上超越时 $K[u]\subsetneq K(u)$（$u^{-1}\notin K[u]$）。
  - (iv) 不是每个 $\theta\in K(\alpha,\beta)$ 都是本原元：$\sqrt2\cdot\sqrt3=\sqrt6$ 只生成 2 次扩张 $\mathbb Q(\sqrt6)\subsetneq\mathbb Q(\sqrt2,\sqrt3)$。
- **来源溯源：** [题 (2)](hw08-stepwise.md#p-2)；[补充题 S4](hw08-stepwise.md#p-s4)、[S5](hw08-stepwise.md#p-s5)；[题 (4)](hw08-stepwise.md#p-4)、[补充题 S6](hw08-stepwise.md#p-s6) 的第一步。

### <a id="g-46"></a>[ADD] G-46 [极小多项式] 求极小多项式：先消去根号得到零化多项式，再用"不可约"或"次数相等"确认
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-46)

<details><summary>被引用于 20 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw08 Diff**：[拆解表 (4)](#tbl-4) · [拆解表 (S4)](#tbl-s4) · [拆解表 (S6)](#tbl-s6) · [拆解表 (S7)](#tbl-s7) · [拆解表 (S8)](#tbl-s8) · [G-45 卡](#g-45) · [G-47 卡 第 12 步](#g-47-12) · [反例池补丁](#patch-pool) · [专题 L](#topic-l) · [附录 (4)](#app-4) · [附录 (S4)](#app-s4) · [附录 (S6)](#app-s6) · [附录 (S7)](#app-s7) · [附录 (S8)](#app-s8)

**hw08 逐步**：[(4)](hw08-stepwise.md#p-4) · [(S4)](hw08-stepwise.md#p-s4) · [(S6)](hw08-stepwise.md#p-s6) · [(S7)](hw08-stepwise.md#p-s7) · [(S8)](hw08-stepwise.md#p-s8)

</details>
<!-- gen:end -->


- **精确命题：** 设 $u$ 在 $K$ 上代数，$f\in K[x]$ 首一且 $f(u)=0$。以下三条等价：(a) $f$ 是 $u$ 在 $K$ 上的极小多项式；(b) $f$ 在 $K$ 上不可约；(c) $\deg f=[K(u):K]$。一般情形下，零化多项式只是极小多项式的倍式。
  - 路线一（证不可约）：Eisenstein 判别法，必要时先做代换 $x\mapsto x+c$（[F-36](../foundations.md#f-36)）；次数为 2、3 时看有没有根（[F-35](../foundations.md#f-35)，配合有理根定理）；$g(x^2)$ 型看常数项（[G-47](#g-47)）。
  - 路线二（证次数相等）：用 [G-45(iv)](#g-45) 证明 $K(u)$ 等于某个已知次数的域，再用塔定律算出 $[K(u):K]$。
  - 特例（在 $\mathbb Q$ 上）：
    - $\sqrt[3]2$：$x^3-2$（路线一）；
    - $\sqrt2+\sqrt3$：$x^4-10x^2+1$（路线二，次数 4）；
    - $\sqrt[3]2-i$：$x^6+3x^4-4x^3+3x^2+12x+5$（路线二，次数 6）；
    - $\sqrt[3]2+\sqrt3$：$x^6-9x^4-4x^3+27x^2-36x-23$（路线二，次数 6）；
    - $e^{2\pi i/p}$（$p$ 为素数）：$\Phi_p(x)=x^{p-1}+\dots+x+1$（路线一，代换 $x\mapsto x+1$ 后用 Eisenstein）；
    - $e^{\pi i/4}$：$x^4+1$（路线一，代换 $x\mapsto x+1$ 后用 Eisenstein）。
- **考场触发信号：** "求某元素在 $\mathbb Q$ 上的极小多项式"；"证明某多项式是某元素的极小多项式"；"求 $[\mathbb Q(u):\mathbb Q]$"；"判断某多项式在 $\mathbb Q$ 上是否不可约"。实例：[题 (4)](hw08-stepwise.md#p-4)，[补充题 S4](hw08-stepwise.md#p-s4)、[S6](hw08-stepwise.md#p-s6)、[S7](hw08-stepwise.md#p-s7)、[S8](hw08-stepwise.md#p-s8)。
- **一句话复现锚点：** 零化多项式 +（不可约 或 次数对上）= 极小多项式。消根号：把一个根号（或 $i$）孤立到一边再乘方。

- **详细证明：**

    **主命题**

    1. <a id="g-46-1"></a>(a)⇒(b)：极小多项式不可约。(b)⇒(a)：首一、不可约、以 $u$ 为根的多项式就是极小多项式。
        - 【依据】[F-32(iii)(iv)](../foundations.md#f-32)。
    2. <a id="g-46-2"></a>(a)⇒(c)：$[K(u):K]$ 等于极小多项式的次数。(c)⇒(a)：极小多项式 $p$ 的次数为 $[K(u):K]=\deg f$，由 [F-32(v)](../foundations.md#f-32) 得 $f=p$。一般情形下 $p\mid f$。
        - 【依据】[F-33(iii)](../foundations.md#f-33)；[F-32(ii)(v)](../foundations.md#f-32)。

    **特例**

    3. $\sqrt[3]2$：$x^3-2$ 首一、以 $\sqrt[3]2$ 为根，由 Eisenstein 判别法（$p=2$）不可约。
        - 【依据】Eisenstein 判别法；第 1 步。
    4. <a id="g-46-4"></a>$\theta=\sqrt2+\sqrt3$：$\theta^2=5+2\sqrt6$，$(\theta^2-5)^2=24$，所以 $\theta^4-10\theta^2+1=0$。下面算 $[\mathbb Q(\sqrt2,\sqrt3):\mathbb Q]=4$：$x^2-2$ 由 Eisenstein 判别法不可约，$[\mathbb Q(\sqrt2):\mathbb Q]=2$，$1,\sqrt2$ 是基；若 $\sqrt3=a+b\sqrt2$（$a,b\in\mathbb Q$），平方后比较系数得 $2ab=0$、$a^2+2b^2=3$，而 $a=0$ 时 $b$ 是 $2x^2-3$ 的有理根、$b=0$ 时 $a$ 是 $x^2-3$ 的有理根，由有理根定理都不存在；所以 $\sqrt3\notin\mathbb Q(\sqrt2)$，$[\mathbb Q(\sqrt2,\sqrt3):\mathbb Q(\sqrt2)]=2$，总次数为 4。又 $\mathbb Q(\theta)=\mathbb Q(\sqrt2,\sqrt3)$，所以 $\deg(x^4-10x^2+1)=[\mathbb Q(\theta):\mathbb Q]$，它是极小多项式。
        - 【依据】直接计算；Eisenstein 判别法；[F-32(iv)](../foundations.md#f-32)；[F-33(i)(iii)](../foundations.md#f-33)；有理根定理（$2x^2-3$ 的候选根 $\pm1,\pm3,\pm\frac12,\pm\frac32$、$x^2-3$ 的候选根 $\pm1,\pm3$ 代入都不为零）；[F-35(ii)](../foundations.md#f-35)；[F-30(ii)](../foundations.md#f-30)；[F-31(ii)](../foundations.md#f-31)；[G-45(iv)](#g-45) 例 1；第 2 步。
    5. <a id="g-46-5"></a>$\theta=\sqrt[3]2-i$：由 $i(3\theta^2-1)=2+3\theta-\theta^3=-(\theta^3-3\theta-2)$ 两边平方得 $-(3\theta^2-1)^2=(\theta^3-3\theta-2)^2$，即 $g(\theta)=0$，其中 $g=(x^3-3x-2)^2+(3x^2-1)^2=x^6+3x^4-4x^3+3x^2+12x+5$。$[\mathbb Q(\sqrt[3]2):\mathbb Q]=3$（第 3 步）；$\mathbb Q(\sqrt[3]2)\subseteq\mathbb R$ 不含 $i$，$i^2=-1$，所以 $[\mathbb Q(\sqrt[3]2,i):\mathbb Q]=6$。又 $\mathbb Q(\theta)=\mathbb Q(\sqrt[3]2,i)$，所以 $g$ 是极小多项式。
        - 【依据】[G-45(iv)](#g-45) 例 2（所用等式与 $\mathbb Q(\theta)=\mathbb Q(\sqrt[3]2,i)$）；直接计算（$(x^3-3x-2)^2=x^6-6x^4-4x^3+9x^2+12x+4$，$(3x^2-1)^2=9x^4-6x^2+1$）；[F-30(i)](../foundations.md#f-30)（$\mathbb R$ 是含 $\mathbb Q$ 与 $\sqrt[3]2$ 的子域）；§0（$i\notin\mathbb R$）；[F-35(ii)](../foundations.md#f-35)；[F-31(ii)](../foundations.md#f-31)；第 2 步。
    6. <a id="g-46-6"></a>$\theta=\sqrt[3]2+\sqrt3$：由 $\sqrt3\,(3\theta^2+3)=\theta^3+9\theta-2$ 两边平方得 $(\theta^3+9\theta-2)^2-27(\theta^2+1)^2=0$，展开即 $\theta^6-9\theta^4-4\theta^3+27\theta^2-36\theta-23=0$。$\sqrt[3]2$、$\sqrt3$ 的次数为 3、2（$x^2-3$ 由 Eisenstein 判别法（$p=3$）不可约），互素，所以 $[\mathbb Q(\sqrt[3]2,\sqrt3):\mathbb Q]=6$；又 $\mathbb Q(\theta)=\mathbb Q(\sqrt[3]2,\sqrt3)$，所以这个 6 次首一多项式是极小多项式。
        - 【依据】[G-45(iv)](#g-45) 例 3；直接计算（$(x^3+9x-2)^2=x^6+18x^4-4x^3+81x^2-36x+4$，$27(x^2+1)^2=27x^4+54x^2+27$）；Eisenstein 判别法；[G-44(iii)](#g-44)；第 2 步。
    7. <a id="g-46-7"></a>$\zeta=e^{2\pi i/p}$：$\zeta^p=e^{2\pi i}=1$，$\zeta\neq1$，由 $x^p-1=(x-1)\Phi_p(x)$ 得 $(\zeta-1)\Phi_p(\zeta)=0$，$\Phi_p(\zeta)=0$。以 $x+1$ 代 $x$ 并消去因子 $x$，得 $\Phi_p(x+1)=\sum_{k=1}^{p}\binom pkx^{k-1}$：首项系数 $1$；其余系数 $\binom pk$（$1\le k\le p-1$）都被 $p$ 整除；常数项 $\binom p1=p$ 不被 $p^2$ 整除。由 Eisenstein 判别法与 [F-36](../foundations.md#f-36)，$\Phi_p$ 不可约，是 $\zeta$ 的极小多项式，$[\mathbb Q(\zeta):\mathbb Q]=p-1$。
        - 【依据】§0（$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$；$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$）；直接计算（等比求和，二项式定理）；域无零因子；$K[x]$ 中的消去律；§0 初等数论（$k!(p-k)!\binom pk=p!$，$p$ 不整除 $k!(p-k)!$，由 Euclid 引理 $p\mid\binom pk$）；Eisenstein 判别法；[F-36(i)(ii)](../foundations.md#f-36)；第 1 步；[F-33(iii)](../foundations.md#f-33)。
    8. <a id="g-46-8"></a>$e^{\pi i/4}$：$(e^{\pi i/4})^4=e^{\pi i}=-1$，所以它是 $x^4+1$ 的根。$(x+1)^4+1=x^4+4x^3+6x^2+4x+2$ 对 $p=2$ 满足 Eisenstein 条件，所以 $x^4+1$ 不可约，是极小多项式，$[\mathbb Q(e^{\pi i/4}):\mathbb Q]=4$。
        - 【依据】§0（Euler 公式：$e^{\pi i}=\cos\pi+i\sin\pi=-1$）；直接计算；Eisenstein 判别法；[F-36(ii)](../foundations.md#f-36)；第 1 步；[F-33(iii)](../foundations.md#f-33)。

- **隐藏胶水与易错点：**
  - ① 消去根号得到的多项式可能可约：对 $\sqrt2+\sqrt8$ 按"移项、平方"得 $x^4-20x^2+36=(x^2-2)(x^2-18)$，真正的极小多项式是 $x^2-18$（因为 $\sqrt2+\sqrt8=3\sqrt2$）。所以必须再验证 (b) 或 (c)。
  - ② 平方会引入新的根，零化多项式有 $u$ 以外的根是正常的；这不影响"$f(u)=0$"。
  - ③ Eisenstein 判别法只是充分条件：$x^4+1$、$\Phi_p$ 直接看不满足条件，要先做代换 $x\mapsto x+1$；代换后的不可约性靠 [F-36](../foundations.md#f-36) 搬回原多项式。
  - ④ 极小多项式依赖基域：$x^4+1$ 在 $\mathbb Q$ 上不可约，在 $\mathbb Q(\sqrt2)$ 上可约；$g$ 在 $\mathbb Q(i)$ 上分解为 $\big((x+i)^3-2\big)\big((x-i)^3-2\big)$。
  - ⑤ 路线二中的扩张次数要独立算出（用塔定律与生成元），不能用待证的多项式反过来算。
- **条件边界与典型反例：**
  - 删"不可约 / 次数相等"的验证：$\sqrt2+\sqrt8$ 的零化多项式 $x^4-20x^2+36$ 可约。
  - 删"首一"：$2x^3-4$ 不可约且以 $\sqrt[3]2$ 为根，但不是极小多项式（差一个常数因子）。
  - Eisenstein 判别法不能直接用：$x^4+1$ 没有满足条件的素数，但它不可约。
- **来源溯源：** [题 (4)](hw08-stepwise.md#p-4)；[补充题 S4](hw08-stepwise.md#p-s4)、[S6](hw08-stepwise.md#p-s6)、[S7](hw08-stepwise.md#p-s7)、[S8](hw08-stepwise.md#p-s8)。

### <a id="g-47"></a>[ADD] G-47 [不可约性] 平方根型元素：$g(x^2)$ 的不可约判别
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-47)

<details><summary>被引用于 13 处</summary>

**索引**：[G-46 条目](../lemma-library.md#g-46) · [反例池](../lemma-library.md#pool)

**hw08 Diff**：[拆解表 (4)](#tbl-4) · [拆解表 (S8)](#tbl-s8) · [G-44 卡](#g-44) · [G-46 卡](#g-46) · [反例池补丁](#patch-pool) · [专题 L](#topic-l) · [附录 (4)](#app-4) · [附录 (S8)](#app-s8)

**hw08 逐步**：[(4)](hw08-stepwise.md#p-4) · [(S8)](hw08-stepwise.md#p-s8) · [(S8) 第 8 步](hw08-stepwise.md#p-s8-8)

</details>
<!-- gen:end -->


- **精确命题：** 设域 $K$ 中 $1+1\neq0$（例如 $K\subseteq\mathbb C$）。设 $\theta$ 在 $K$ 上代数，极小多项式为 $g$，$\deg g=n$；$\alpha$ 与 $\theta$ 在同一个扩域中，$\alpha^2=\theta$。令 $f(x)=g(x^2)$，它首一、次数为 $2n$、以 $\alpha$ 为根。
  - (i) $K(\theta)\subseteq K(\alpha)$，$[K(\alpha):K]\in\{n,2n\}$；$[K(\alpha):K]=2n\iff\alpha\notin K(\theta)\iff f$ 在 $K$ 上不可约，此时 $f$ 是 $\alpha$ 的极小多项式。
  - (ii)（常数项判别）若 $\theta\neq0$ 且 $[K(\alpha):K]=n$，则 $f(x)=(-1)^nm(x)m(-x)$，其中 $m$ 是 $\alpha$ 的极小多项式，从而 $(-1)^ng(0)=m(0)^2$ 是 $K$ 中的平方。所以：**若 $(-1)^ng(0)$ 不是 $K$ 中元素的平方，则 $f=g(x^2)$ 在 $K$ 上不可约，是 $\alpha$ 的极小多项式，$[K(\alpha):K]=2n$。**
  - (iii) 例（[题 (4)](hw08-stepwise.md#p-4)）：$K=\mathbb Q$，$\theta=\sqrt[3]2-i$，$g=x^6+3x^4-4x^3+3x^2+12x+5$，$n=6$，$(-1)^6g(0)=5$ 不是有理数的平方。所以 $\sqrt{\sqrt[3]2-i}$ 是代数数，极小多项式为 $x^{12}+3x^8-4x^6+3x^4+12x^2+5$，次数 12。
  - (iv)（另证 (ii) 的判别，线性代数路线）对 $\beta\in K(\theta)$，记 $M_\beta$ 为 $K$-线性映射 $y\mapsto\beta y$（$K(\theta)\to K(\theta)$）在基 $1,\theta,\dots,\theta^{n-1}$ 下的矩阵。则 $\det M_\theta=(-1)^ng(0)$；若 $\alpha\in K(\theta)$，则 $\det M_\theta=(\det M_\alpha)^2$ 是 $K$ 中的平方。
- **考场触发信号：** "$\sqrt{\text{某代数数}}$ 是不是代数数？求极小多项式"；"证明 $g(x^2)$ 不可约"；"$\theta$ 在 $K(\theta)$ 中是不是平方"；"$[K(\sqrt\theta):K]$ 是 $n$ 还是 $2n$"。实例：[题 (4)](hw08-stepwise.md#p-4)；[补充题 S8](hw08-stepwise.md#p-s8) 说明判别法只是充分条件。
- **一句话复现锚点：** $[K(\alpha):K]$ 只能是 $n$ 或 $2n$。若是 $n$（且 $\theta\neq0$、$1+1\neq0$），则 $\alpha$ 与 $-\alpha$ 的极小多项式 $m(x)$、$(-1)^nm(-x)$ 不同，乘起来恰为 $g(x^2)$；比较常数项，$(-1)^ng(0)$ 必须是平方。

- **详细证明：**

    **(i)**

    1. $f(\alpha)=g(\alpha^2)=g(\theta)=0$；$g$ 首一、次数 $n$，所以 $f$ 首一、次数 $2n$。
        - 【依据】代入保持运算；次数公式。
    2. <a id="g-47-2"></a>$\theta=\alpha^2\in K(\alpha)$，所以 $K(\theta)\subseteq K(\alpha)$，$K(\alpha)=K(\theta)(\alpha)$；$[K(\theta):K]=n$。
        - 【依据】[F-30(i)(iii)](../foundations.md#f-30)；[F-33(iii)](../foundations.md#f-33)。
    3. <a id="g-47-3"></a>$\alpha$ 是 $x^2-\theta\in K(\theta)[x]$ 的根，所以 $[K(\theta)(\alpha):K(\theta)]\in\{1,2\}$；它等于 1 当且仅当 $K(\theta)(\alpha)=K(\theta)$，即 $\alpha\in K(\theta)$。由塔定律，$[K(\alpha):K]=n$ 或 $2n$，后者当且仅当 $\alpha\notin K(\theta)$。
        - 【依据】[F-32(ii)](../foundations.md#f-32)、[F-33(iii)](../foundations.md#f-33)（$\alpha$ 在 $K(\theta)$ 上的极小多项式整除 $x^2-\theta$，次数至少为 1）；[F-31(ii)(iii)](../foundations.md#f-31)；[F-30(i)(iii)](../foundations.md#f-30)；第 2 步。
    4. <a id="g-47-4"></a>设 $m$ 是 $\alpha$ 在 $K$ 上的极小多项式，则 $m\mid f$，$\deg m=[K(\alpha):K]$。若 $\deg m=2n$，则 $f=m$ 不可约；若 $f$ 不可约，则 $f=m$，$\deg m=2n$。结合第 3 步得 (i)。
        - 【依据】[F-32(ii)(iii)(iv)(v)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)；第 1、3 步。

    **(ii)**

    5. <a id="g-47-5"></a>$f(-x)=g\big((-x)^2\big)=g(x^2)=f(x)$。设 $\deg m=n$。由 $m\mid f$ 得 $m(-x)\mid f(-x)=f(x)$。令 $m^*(x)=(-1)^nm(-x)$，则 $m^*$ 首一、次数为 $n$、不可约，且 $m^*\mid f$。
        - 【依据】直接计算；[F-36(i)(ii)](../foundations.md#f-36)（$a=-1$，$c=0$：代换保持乘法、次数与不可约性，首项系数乘以 $(-1)^n$）；第 4 步；乘以非零常数不改变不可约性与整除关系。
    6. 断言 $m^*\neq m$。把 $m$ 的偶次项与奇次项分开，写 $m(x)=A(x^2)+xB(x^2)$，则 $m(-x)=A(x^2)-xB(x^2)$。
        - 【依据】直接计算（$(-x)^{2k}=x^{2k}$，$(-x)^{2k+1}=-x^{2k+1}$）。
    7. <a id="g-47-7"></a>情形 $n$ 为偶数：若 $m^*=m$，即 $m(-x)=m(x)$，则 $2xB(x^2)=0$，由 $1+1\neq0$ 得 $B=0$，$m(x)=A(x^2)$，$\deg A=n/2$。于是 $A(\theta)=A(\alpha^2)=m(\alpha)=0$，而 $A\neq0$、$\deg A<n$，与 $g$ 是 $\theta$ 的极小多项式矛盾。
        - 【依据】系数比较；$K[x]$ 无零因子（$2\neq0$）；代入保持运算；[F-32(ii)](../foundations.md#f-32)（以 $\theta$ 为根的非零多项式被 $g$ 整除，次数至少为 $n$）。
    8. <a id="g-47-8"></a>情形 $n$ 为奇数：若 $m^*=m$，即 $m(-x)=-m(x)$，则 $2A(x^2)=0$，$A=0$，$m(x)=xB(x^2)$，$B\neq0$，$\deg B=(n-1)/2<n$。于是 $\alpha\,B(\theta)=m(\alpha)=0$；$\theta\neq0$ 推出 $\alpha\neq0$，所以 $B(\theta)=0$，与 [F-32(ii)](../foundations.md#f-32) 矛盾（$\deg B=0$ 时 $B(\theta)$ 是非零常数，同样矛盾）。
        - 【依据】同第 7 步；域无零因子。
    9. $m$、$m^*$ 是两个不同的首一不可约多项式，都整除 $f$，所以 $mm^*\mid f$。$mm^*$ 首一、次数为 $2n=\deg f$，所以 $f=mm^*=(-1)^nm(x)m(-x)$。
        - 【依据】§0 唯一分解（不同的首一不可约多项式同时整除 $f$ 时，乘积也整除 $f$）；次数公式；首项系数比较。
    10. 令 $x=0$：$g(0)=f(0)=(-1)^nm(0)\cdot m(0)$，所以 $(-1)^ng(0)=m(0)^2$，$m(0)\in K$。
        - 【依据】代入保持运算。
    11. 若 $(-1)^ng(0)$ 不是 $K$ 中的平方：首先 $g(0)\neq0$（$0=0^2$ 是平方），所以 $\theta\neq0$（否则 $g(0)=g(\theta)=0$）；若 $[K(\alpha):K]=n$，第 10 步给出矛盾。由第 3 步 $[K(\alpha):K]=2n$，再由 (i)，$f$ 不可约，是 $\alpha$ 的极小多项式。
        - 【依据】第 3、4、10 步。

    **(iii)**

    12. <a id="g-47-12"></a>$g$ 是 $\theta=\sqrt[3]2-i$ 的极小多项式，$n=6$，$g(0)=5$。$x^2-5$ 的有理根只可能是 $\pm1,\pm5$，代入都不为零，所以 $5$ 不是有理数的平方。由第 11 步，$g(x^2)=x^{12}+3x^8-4x^6+3x^4+12x^2+5$ 是 $\alpha$ 的极小多项式。$f$ 只依赖于 $\alpha^2=\theta$，所以结论对 $\theta$ 的两个平方根都成立。
        - 【依据】[G-46](#g-46)（特例 $\sqrt[3]2-i$）；有理根定理；第 11 步；直接计算。

    **(iv)**

    13. <a id="g-47-13"></a>对 $\beta,\gamma\in K(\theta)$、$c\in K$：$M_{\beta\gamma}=M_\beta M_\gamma$，$M_{\beta+\gamma}=M_\beta+M_\gamma$，$M_c=cI$；若 $M_\beta=0$，则 $\beta=\beta\cdot1=0$。所以对 $h\in K[x]$ 有 $M_{h(\beta)}=h(M_\beta)$。
        - 【依据】[F-33(i)](../foundations.md#f-33)（$1,\theta,\dots,\theta^{n-1}$ 是基）；§0 线性代数（线性映射的复合对应矩阵的乘积）；乘法的结合律与分配律。
    14. <a id="g-47-14"></a>记 $\chi(t)=\det(tI-M_\theta)$，它首一、次数为 $n$。由 Cayley–Hamilton 定理 $\chi(M_\theta)=0$，即 $M_{\chi(\theta)}=0$，所以 $\chi(\theta)=0$；由 [F-32(v)](../foundations.md#f-32) 得 $\chi=g$。于是 $\det M_\theta=(-1)^n\det(-M_\theta)=(-1)^n\chi(0)=(-1)^ng(0)$。
        - 【依据】Cayley–Hamilton 定理；第 13 步；[F-32(v)](../foundations.md#f-32)；行列式的多线性（$\det(-M)=(-1)^n\det M$）。
    15. 若 $\alpha\in K(\theta)$，则 $M_\theta=M_{\alpha^2}=M_\alpha^2$，$\det M_\theta=(\det M_\alpha)^2$，而 $\det M_\alpha\in K$。所以 $(-1)^ng(0)$ 不是平方时 $\alpha\notin K(\theta)$，由 (i) 得 $f$ 不可约。这一路线不需要 $\theta\neq0$ 与 $1+1\neq0$。
        - 【依据】第 13、14 步；行列式乘法性；第 3、4 步。

- **隐藏胶水与易错点：**
  - ① 符号 $(-1)^n$ 不能丢：$g=x-4$（$\theta=4$，$n=1$）时 $g(0)=-4$ 不是平方，但 $x^2-4=(x-2)(x+2)$ 可约；正确的量是 $(-1)^1g(0)=4$，是平方。
  - ② (ii) 只是充分条件：$(-1)^ng(0)$ 是平方时，$g(x^2)$ 可能可约（$x^4+4$），也可能不可约（$x^4+1$），见[补充题 S8](hw08-stepwise.md#p-s8)。
  - ③ 第 5 步用到 $f$ 是偶多项式，第 7、8 步用到 $1+1\neq0$；特征为 2 时 $m(-x)=m(x)$ 恒成立，主证明失效，要改用 (iv)。
  - ④ 不可约性依赖基域：同一个十二次多项式在 $\mathbb Q(i)$ 上分解为 $\big((x^2+i)^3-2\big)\big((x^2-i)^3-2\big)$。
  - ⑤ [题 (4)](hw08-stepwise.md#p-4) 中 $\sqrt[3]2$ 取实根（C.9）；$\sqrt{\ }$ 取哪个平方根不影响结果，因为 $f$ 只依赖于 $\alpha^2$。
- **条件边界与典型反例：**
  - $x^4+4=(x^2+2x+2)(x^2-2x+2)$：$g=x^2+4$，$(-1)^2g(0)=4$ 是平方，$g(x^2)$ 可约。
  - $x^4+1$：$g=x^2+1$，$(-1)^2g(0)=1$ 是平方，但 $g(x^2)$ 不可约（判别法的逆命题不成立）。
  - $x^2-4$：丢掉 $(-1)^n$ 会误判。
- **来源溯源：** [题 (4)](hw08-stepwise.md#p-4)；[补充题 S8](hw08-stepwise.md#p-s8)。

### <a id="g-48"></a>[ADD] G-48 [超越元] 单超越扩张 $K(u)$ 的中间域 $K(v)$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-48)

<details><summary>被引用于 12 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw08 Diff**：[拆解表 (5)](#tbl-5) · [拆解表 (S9)](#tbl-s9) · [G-49 卡](#g-49) · [G-49 卡 第 5 步](#g-49-5) · [反例池补丁](#patch-pool) · [SKIP](#skip) · [专题 M](#topic-m) · [附录 (5)](#app-5) · [附录 (S9)](#app-s9)

**hw08 逐步**：[(5)](hw08-stepwise.md#p-5) · [(S9)](hw08-stepwise.md#p-s9)

</details>
<!-- gen:end -->


- **精确命题：** 设 $F=K(u)$，$u$ 在 $K$ 上超越，$v\in F\setminus K$，写 $v=f(u)/g(u)$（$f,g\in K[x]$，$g\neq0$）。
  - (i) $P(t)=f(t)-v\,g(t)\in K(v)[t]$ 不是零多项式，且 $P(u)=0$；所以 $u$ 在 $K(v)$ 上代数，$[K(u):K(v)]\le\max(\deg f,\deg g)$。（[题 (5)(a)](hw08-stepwise.md#p-5)）
  - (ii) $v$ 在 $K$ 上超越，$K(v)/K$ 也是单超越扩张。（[题 (5)(b)](hw08-stepwise.md#p-5)）
  - (iii) $K\subsetneq K(v)\subseteq K(u)$，且 $[K(u):K(v)]$ 有限。（[题 (5)(c)](hw08-stepwise.md#p-5)）
  - (iv) 对 $n\ge1$：$[K(u):K(u^n)]=n$，$t^n-u^n$ 是 $u$ 在 $K(u^n)$ 上的极小多项式。所以 $K(u)\supsetneq K(u^2)\supsetneq K(u^4)\supsetneq\cdots$，$K(u)/K$ 有无穷多个中间域。（[补充题 S9](hw08-stepwise.md#p-s9)）
- **考场触发信号：** "$u$ 在 $K$ 上超越，$v\in K(u)\setminus K$"；"证明 $u$ 在 $K(v)$ 上代数 / $v$ 在 $K$ 上超越"；"求 $[K(x):K(x^n)]$"；"单超越扩张有多少中间域"。实例：[题 (5)](hw08-stepwise.md#p-5)，[补充题 S9](hw08-stepwise.md#p-s9)。
- **一句话复现锚点：** 把 $v=f(u)/g(u)$ 改写成"$u$ 是 $f(t)-vg(t)$ 的根"，系数全为零会迫使 $v\in K$；$v$ 若代数，则 $K\subseteq K(v)\subseteq K(u)$ 两段都有限，塔定律推出 $u$ 代数。

- **详细证明：**

    **(i)**

    1. <a id="g-48-1"></a>$v$ 可写成 $f(u)/g(u)$，$g\neq0$，且 $g(u)\neq0$。
        - 【依据】[F-34(i)(ii)](../foundations.md#f-34)。
    2. $P(u)=f(u)-v\,g(u)=f(u)-f(u)=0$。
        - 【依据】代入保持运算；$v\,g(u)=f(u)$。
    3. 写 $f=\sum a_kt^k$，$g=\sum b_kt^k$，则 $P$ 的 $t^k$ 系数为 $a_k-vb_k$。$g\neq0$，取 $b_j\neq0$；若 $P=0$，则 $a_j-vb_j=0$，$v=a_j/b_j\in K$，矛盾。所以 $P\neq0$，$u$ 在 $K(v)$ 上代数。
        - 【依据】系数比较；$v\notin K$；代数元的定义（以 $K(v)$ 为基域）。
    4. <a id="g-48-4"></a>$\deg P\le\max(\deg f,\deg g)$；$u$ 在 $K(v)$ 上的极小多项式整除 $P$；$K(v)(u)=K(u)$。所以 $[K(u):K(v)]\le\max(\deg f,\deg g)$。
        - 【依据】[F-32(ii)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)；[F-30(iii)](../foundations.md#f-30)（$v\in K(u)$）。

    **(ii)**

    5. <a id="g-48-5"></a>若 $v$ 在 $K$ 上代数，则 $[K(v):K]$ 有限；由第 4 步 $[K(u):K(v)]$ 有限；由塔定律 $[K(u):K]$ 有限，于是 $u$ 在 $K$ 上代数，矛盾。所以 $v$ 超越，$K(v)/K$ 是由一个超越元生成的单扩张。
        - 【依据】[F-33(iv)](../foundations.md#f-33)（代数 $\iff$ 生成有限扩张）；第 4 步；[F-31(ii)](../foundations.md#f-31)。

    **(iii)**

    6. <a id="g-48-6"></a>$K\subseteq K(v)$，$v\in K(v)$ 而 $v\notin K$，所以 $K\neq K(v)$；$K(u)$ 是含 $K$ 与 $v$ 的子域，所以 $K(v)\subseteq K(u)$；有限性见第 4 步。
        - 【依据】[F-30(i)](../foundations.md#f-30)；第 4 步。

    **(iv)**

    7. <a id="g-48-7"></a>$u^n$ 在 $K$ 上超越；$u$ 是 $t^n-u^n\in K(u^n)[t]$ 的根；$K(u^n)(u)=K(u)$。所以 $[K(u):K(u^n)]\le n$。
        - 【依据】[F-34(iv)](../foundations.md#f-34)；[F-30(iii)](../foundations.md#f-30)；[F-32(ii)](../foundations.md#f-32)、[F-33(iii)](../foundations.md#f-33)。
    8. <a id="g-48-8"></a>设 $\sum_{i=0}^{n-1}c_iu^i=0$，$c_i\in K(u^n)$。写 $c_i=a_i(u^n)/b_i(u^n)$，$a_i,b_i\in K[t]$，$b_i\neq0$。两边乘以 $\prod_jb_j(u^n)\neq0$，得 $\sum_ih_i(u^n)u^i=0$，其中 $h_i=a_i\prod_{j\neq i}b_j\in K[t]$。
        - 【依据】[F-34(i)(ii)](../foundations.md#f-34)（对超越元 $u^n$）；直接计算。
    9. <a id="g-48-9"></a>令 $H(T)=\sum_{i=0}^{n-1}h_i(T^n)T^i\in K[T]$，则 $H(u)=0$，所以 $H=0$。$h_i(T^n)T^i$ 只含次数模 $n$ 余 $i$ 的项，不同的 $i$ 之间不会合并同类项，所以每个 $h_i=0$；由 $b_j\neq0$ 得 $a_i=0$，$c_i=0$。所以 $1,u,\dots,u^{n-1}$ 在 $K(u^n)$ 上线性无关，$[K(u):K(u^n)]\ge n$。
        - 【依据】[F-34(i)](../foundations.md#f-34)（$u$ 超越）；系数比较；带余除法的唯一性（$nk+i$ 由 $(k,i)$ 唯一决定，$0\le i<n$）；$K[t]$ 无零因子；§0 线性代数（线性无关的向量个数不超过维数）。
    10. <a id="g-48-10"></a>结合第 7 步，$[K(u):K(u^n)]=n$；$t^n-u^n$ 首一、次数 $n$、以 $u$ 为根，是极小多项式。
        - 【依据】第 7、9 步；[F-32(v)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)。
    11. <a id="g-48-11"></a>$[K(u):K(u^{2^k})]=2^k$（$k=0,1,2,\dots$）两两不同，所以这些中间域两两不同；$u^{2^{k+1}}\in K(u^{2^k})$，所以 $K(u^{2^{k+1}})\subsetneq K(u^{2^k})$。$K(u)/K$ 有无穷多个中间域。
        - 【依据】第 10 步；[F-30(i)](../foundations.md#f-30)。

- **隐藏胶水与易错点：**
  - ① 写出 $f(t)-vg(t)$ 后必须证明它不是零多项式，这正是 $v\notin K$ 起作用的地方。
  - ② (i) 只给出上界：$v$ 的表示 $f/g$ 不唯一，例如 $u=u^2/u$ 给出 $\max(\deg f,\deg g)=2$，而 $[K(u):K(u)]=1$。本卡只对 $v=u^n$ 算出了精确次数。
  - ③ (ii) 的反证用到 $K(u)=K(v)(u)$（因为 $v\in K(u)$）、塔定律以及"代数 $\iff$ 生成有限扩张"（[F-33(iv)](../foundations.md#f-33)）。
  - ④ (iii) 的第二个包含可以取等号，也可以是真包含：$v=u+1$ 时 $K(v)=K(u)$；$v=u^2$ 时 $K(v)\subsetneq K(u)$。
  - ⑤ 在 $K(u^n)$ 上做线性无关的论证时，系数是 $K(u^n)$ 中的分式，要先通分化成多项式。
- **条件边界与典型反例：**
  - 删"$v\notin K$"：$v\in K$ 时 $K(v)=K$，$u$ 在其上超越。
  - 删"$u$ 超越"：$u=\sqrt2$，$v=\sqrt2+1$ 是代数数，(ii) 不成立。
  - 删"$F=K(u)$ 是单扩张"：在二元有理函数域 $K(x,y)$ 中取 $v=x$，$y$ 在 $K(v)$ 上不是代数元。
- **来源溯源：** [题 (5)](hw08-stepwise.md#p-5)；[补充题 S9](hw08-stepwise.md#p-s9)。

### <a id="g-49"></a>[ADD] G-49 [代数元 / 超越元] 代数元对四则运算封闭；由一个超越元造出无穷多个
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-49)

<details><summary>被引用于 9 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw08 Diff**：[拆解表 (5)](#tbl-5) · [拆解表 (S10)](#tbl-s10) · [反例池补丁](#patch-pool) · [专题 M](#topic-m) · [附录 (5)](#app-5) · [附录 (S10)](#app-s10)

**hw08 逐步**：[(5)](hw08-stepwise.md#p-5) · [(S10)](hw08-stepwise.md#p-s10)

</details>
<!-- gen:end -->


- **精确命题：** 设 $F/K$ 是域扩张。
  - (i) 若 $\alpha,\beta\in F$ 在 $K$ 上代数，则 $\alpha\pm\beta$、$\alpha\beta$、$\alpha/\beta$（$\beta\neq0$）都在 $K$ 上代数；$F$ 中在 $K$ 上代数的元素全体是 $F$ 的含 $K$ 的子域。（[补充题 S10](hw08-stepwise.md#p-s10)(a)）
  - (ii) 若 $u\in F$ 在 $K$ 上超越，$\alpha\in F$ 在 $K$ 上代数，则 $u+\alpha$ 超越；$\alpha\neq0$ 时 $u\alpha$ 超越。若 $u$ 超越，则 $K(u)\setminus K$ 中每个元素都超越。（[补充题 S10](hw08-stepwise.md#p-s10)(b)，[G-48(ii)](#g-48)）
  - (iii)（无穷多个超越实数）$\pi$ 在 $\mathbb Q$ 上超越（Lindemann 定理），所以 $\pi+n$（$n\in\mathbb Z$）、$\pi^n$（$n\ge1$）、$\pi+\sqrt n$（$n\ge1$）都是超越实数，每一族内两两不同。（[题 (5)](hw08-stepwise.md#p-5) 最后一问，[补充题 S10](hw08-stepwise.md#p-s10)(c)）
- **考场触发信号：** "证明 $\alpha+\beta$ 是代数数"（不要求极小多项式）；"代数数全体构成域"；"能否找到无穷多个超越数"；"证明 $\pi+\sqrt2$ 超越"。实例：[题 (5)](hw08-stepwise.md#p-5) 最后一问，[补充题 S10](hw08-stepwise.md#p-s10)。
- **一句话复现锚点：** 代数 $\iff$ 生成有限扩张（[F-33(iv)](../foundations.md#f-33)）：$K(\alpha,\beta)$ 有限，其中每个元素都代数。超越元与非零代数元做四则运算仍超越，否则可以把 $u$ 解出来。

- **详细证明：**

    **(i)**

    1. <a id="g-49-1"></a>$[K(\alpha):K]$、$[K(\beta):K]$ 有限，所以 $[K(\alpha,\beta):K]\le[K(\alpha):K]\,[K(\beta):K]$ 有限。
        - 【依据】[F-33(iv)](../foundations.md#f-33)；[G-44(iii)](#g-44)。
    2. <a id="g-49-2"></a>$\alpha\pm\beta$、$\alpha\beta$、$\alpha/\beta$ 都属于 $K(\alpha,\beta)$，所以都在 $K$ 上代数。
        - 【依据】[F-30(i)](../foundations.md#f-30)（子域对四则运算封闭）；[F-33(iv)](../foundations.md#f-33)（有限扩张中的元素都代数）。
    3. 每个 $c\in K$ 是 $x-c$ 的根，所以代数；由第 2 步（取 $\alpha=1$ 得 $1/\beta$），代数元全体含 $K$，对加、减、乘及非零元求逆封闭，是 $F$ 的子域。
        - 【依据】子域的定义；第 2 步。

    **(ii)**

    4. 若 $u+\alpha$ 代数，则 $u=(u+\alpha)-\alpha$ 代数，矛盾；若 $\alpha\neq0$ 且 $u\alpha$ 代数，则 $u=(u\alpha)/\alpha$ 代数，矛盾。
        - 【依据】第 2 步。
    5. <a id="g-49-5"></a>$u$ 超越时，$K(u)\setminus K$ 中的元素都超越。
        - 【依据】[G-48(ii)](#g-48)。

    **(iii)**

    6. <a id="g-49-6"></a>$\pi$ 是超越实数。$n\in\mathbb Z$ 代数，所以 $\pi+n$ 超越；$\sqrt n$ 是 $x^2-n$ 的根，代数，所以 $\pi+\sqrt n$ 超越；$\pi^n$ 由 [F-34(iv)](../foundations.md#f-34)（取 $h=x^n$）超越。它们都是实数。
        - 【依据】Lindemann 定理；第 4 步；[F-34(iv)](../foundations.md#f-34)；§0（$\mathbb R$ 是域，正实数有正平方根）。
    7. 两两不同：$n\mapsto\pi+n$ 是单射；$n<n'$ 时 $\sqrt n<\sqrt{n'}$；若 $\pi^m=\pi^n$（$m<n$），则 $\pi^m(\pi^{n-m}-1)=0$，$\pi\neq0$，于是 $\pi$ 是 $x^{n-m}-1$ 的根，与 $\pi$ 超越矛盾。
        - 【依据】直接计算；正实数开平方保持大小顺序；域无零因子；超越元的定义。

- **隐藏胶水与易错点：**
  - ① (i) 不需要（往往也很难）求出 $\alpha+\beta$ 的极小多项式，有限性已经足够。
  - ② 两个超越元的和、积可以是代数元：$\pi+(1-\pi)=1$，$\pi\cdot\pi^{-1}=1$。所以 (ii) 要求另一个是代数元。
  - ③ 超越性依赖基域：$\pi$ 在 $\mathbb Q(\pi)$ 上是代数元（$x-\pi$ 的根）。说"超越数"时默认基域为 $\mathbb Q$。
  - ④ "$\pi$ 是超越数"是具名定理（Lindemann），直接引用，不要求证明；本题要做的只是由一个超越数造出无穷多个。
  - ⑤ 用 [G-48(ii)](#g-48) 时要先确认 $v\notin\mathbb Q$：例如 $\pi^n\notin\mathbb Q$（否则 $\pi$ 是 $x^n-q$ 的根）。
- **条件边界与典型反例：**
  - $\pi+(1-\pi)=1$：超越数与超越数之和可以是代数数。
  - 删"$u$ 超越"：$\sqrt2\in\mathbb Q(\sqrt2)\setminus\mathbb Q$ 是代数数（[G-48(ii)](#g-48) 不适用）。
- **来源溯源：** [题 (5)](hw08-stepwise.md#p-5) 最后一问；[补充题 S10](hw08-stepwise.md#p-s10)。

---

## 2. PATCH

### <a id="patch-pool"></a>[PATCH] 常驻反例池
- $\mathbb Q(\sqrt2,\sqrt8)=\mathbb Q(\sqrt2)$；$\mathbb Q(\sqrt[3]2,\omega\sqrt[3]2)$ 的次数为 $6<9$：次数不互素时 $mn$ 只是上界（[G-44(iii)](#g-44)）。
- $\mathbb Q\subsetneq\mathbb Q(\sqrt2)\subsetneq\mathbb Q(\sqrt2,\sqrt3)$：4 次扩张有真中间域，"素数次"不能删（[G-44(ii)](#g-44)）。
- $\mathbb Q\big((\sqrt2)^2\big)=\mathbb Q\neq\mathbb Q(\sqrt2)$：次数为偶数时 $K(u)=K(u^2)$ 未必成立（[G-44(v)](#g-44)；$u=1+\sqrt2$ 时仍有 $\mathbb Q(u)=\mathbb Q(u^2)$）。
- $\sqrt6=\sqrt2\sqrt3$ 不是 $\mathbb Q(\sqrt2,\sqrt3)$ 的本原元，而 $\sqrt2+\sqrt3$ 是（[G-45(iv)](#g-45)）。
- $u$ 超越时 $K[u]\subsetneq K(u)$（$u^{-1}\notin K[u]$，[G-45(iii)](#g-45)）。
- $\sqrt2+\sqrt8$：消去根号得 $x^4-20x^2+36=(x^2-2)(x^2-18)$，不是极小多项式（[G-46](#g-46)）。
- $x^4+1$：在 $\mathbb Q$ 上不可约，在 $\mathbb Q(\sqrt2)$、$\mathbb Q(i)$、$\mathbb Q(\sqrt{-2})$ 上可约；$(-1)^2g(0)=1$ 是平方而 $g(x^2)$ 不可约（[G-46](#g-46)、[G-47](#g-47)）。
- $x^4+4=(x^2+2x+2)(x^2-2x+2)$：$(-1)^ng(0)$ 是平方时 $g(x^2)$ 可以可约（[G-47](#g-47)）。
- $x^2-4$：丢掉 $(-1)^n$ 会把 $g(0)=-4$ 误判为"不是平方"（[G-47](#g-47)）。
- $x^{12}+3x^8-4x^6+3x^4+12x^2+5$：在 $\mathbb Q$ 上不可约，在 $\mathbb Q(i)$ 上等于 $\big((x^2+i)^3-2\big)\big((x^2-i)^3-2\big)$，不可约性依赖基域（[G-47](#g-47)）。
- $u=u^2/u$：$v=f(u)/g(u)$ 的表示不唯一，$[K(u):K(v)]\le\max(\deg f,\deg g)$ 不能写成等号（[G-48](#g-48)）。
- $\pi+(1-\pi)=1$：两个超越数之和可以是代数数（[G-49](#g-49)）。

---

## <a id="skip"></a>3. SKIP

- [题 (5)(c)](hw08-stepwise.md#p-5)：$K\subsetneq K(v)$ 来自 $v\notin K$，$K(v)\subseteq K(u)$ 来自 $v\in K(u)$ 与 [F-30(i)](../foundations.md#f-30)，只是定义的直接验证；已作为 [G-48(iii)](#g-48) 写进卡片。

---

## <a id="topics"></a>4. 专题小结

### <a id="topic-j"></a>专题 J：扩张次数与塔定律

- **方法模板：**
  1. 写出域的链 $K\subseteq E\subseteq F$ 与塔定律 $[F:K]=[F:E][E:K]$。
  2. 求 $[K(\alpha,\beta):K]$：上界用 $K(\alpha,\beta)=K(\alpha)(\beta)$ 且 $\beta$ 在 $K(\alpha)$ 上的次数 $\le n$；下界用 $m$、$n$ 都整除总次数。互素时直接得 $mn$。
  3. 证 $E=F$：只需 $[F:E]=1$，或在 $F/K$ 有限时比较 $[E:K]=[F:K]$。
  4. 证"无根""不能生成"：设有根 $\alpha$，则 $[K(\alpha):K]$ 整除 $[F:K]$，再与互素或素数条件矛盾。
  5. 次数至多为 2 的小扩张（$K(u^2)\subseteq K(u)$）配合奇偶性。
- **易错点：** 塔定律只能沿一条链使用；$\beta$ 在更大的域上的次数只有上界；要用 $u\notin K$ 排除次数 1；无限扩张不谈整除。
- **对应卡片：** [G-44](#g-44)、[F-31](../foundations.md#f-31)、[F-33](../foundations.md#f-33)、[F-35](../foundations.md#f-35)。
- **例题：** [题 (1)](hw08-stepwise.md#p-1)[(3)](hw08-stepwise.md#p-3)；[补充题 S1](hw08-stepwise.md#p-s1)、[S2](hw08-stepwise.md#p-s2)、[S3](hw08-stepwise.md#p-s3)。

### <a id="topic-k"></a>专题 K：单扩张与生成元

- **方法模板：**
  1. 证域相等就是证两个包含；每个包含只需检查对方的生成元是否落在这一边（[F-30(i)](../foundations.md#f-30)）。
  2. 上移：$F=K(u)$ ⇒ 对任意中间域 $E$，$F=E(u)$。
  3. 找本原元 $\theta$：展开 $\theta$ 的幂，或从定义关系（如 $(\theta+i)^3=2$）出发，解出原来的生成元；或者比较次数。
  4. 在 $K(u)$（$u$ 代数）中求逆：凑因式（$1+a^3=(1+a)(1-a+a^2)$），或用 Bézout $af+bp=1$。
- **易错点：** 只证一个包含；解有理式时忘记验证分母非零；$K[u]=K(u)$ 只对代数元成立；$\sqrt2\sqrt3$ 不是本原元。
- **对应卡片：** [G-45](#g-45)、[F-30](../foundations.md#f-30)、[F-33](../foundations.md#f-33)、[F-34](../foundations.md#f-34)。
- **例题：** [题 (2)](hw08-stepwise.md#p-2)；[补充题 S4](hw08-stepwise.md#p-s4)、[S5](hw08-stepwise.md#p-s5)；[题 (4)](hw08-stepwise.md#p-4) 的第一步。

### <a id="topic-l"></a>专题 L：极小多项式与不可约性

- **方法模板：**
  1. 消去根号：孤立一个根号（或 $i$）再乘方，得到首一零化多项式 $f$。
  2. 确认 $f$ 是极小多项式（[G-46](#g-46)）：路线一证不可约；路线二证 $\deg f=[K(u):K]$（先用 [G-45(iv)](#g-45) 证 $u$ 生成已知次数的域）。
  3. 不可约判别工具：Eisenstein（可先代换 $x\mapsto x+1$）；次数为 2、3 时看有无根（有理根定理）；$g(x^2)$ 型看 $(-1)^ng(0)$ 是否为平方（[G-47](#g-47)）。
  4. 对 $\sqrt\theta$ 型元素：次数只能是 $n$ 或 $2n$，关键在于 $\theta$ 是不是 $K(\theta)$ 中的平方。
- **常见极小多项式表（基域 $\mathbb Q$）：**

| 元素 | 极小多项式 | 次数 | 确认方式 |
|---|---|---|---|
| $\sqrt[3]2$ | $x^3-2$ | 3 | Eisenstein |
| $\sqrt2+\sqrt3$ | $x^4-10x^2+1$ | 4 | 生成 $\mathbb Q(\sqrt2,\sqrt3)$ |
| $\sqrt[3]2-i$ | $x^6+3x^4-4x^3+3x^2+12x+5$ | 6 | 生成 $\mathbb Q(\sqrt[3]2,i)$ |
| $\sqrt[3]2+\sqrt3$ | $x^6-9x^4-4x^3+27x^2-36x-23$ | 6 | 生成 $\mathbb Q(\sqrt[3]2,\sqrt3)$ |
| $\sqrt{\sqrt[3]2-i}$ | $x^{12}+3x^8-4x^6+3x^4+12x^2+5$ | 12 | [G-47](#g-47)，常数项 5 |
| $e^{2\pi i/p}$ | $x^{p-1}+\dots+x+1$ | $p-1$ | $x\mapsto x+1$ 后 Eisenstein |
| $e^{\pi i/4}$ | $x^4+1$ | 4 | $x\mapsto x+1$ 后 Eisenstein |
| $\sqrt2+\sqrt8=3\sqrt2$ | $x^2-18$ | 2 | 不是 $x^4-20x^2+36$ |

- **易错点：** 零化多项式可能可约（$\sqrt2+\sqrt8$）；Eisenstein 只是充分条件；代换后要用 [F-36](../foundations.md#f-36) 搬回；$(-1)^n$ 不能丢；换了基域，可约性可能改变。
- **对应卡片：** [G-46](#g-46)、[G-47](#g-47)、[F-32](../foundations.md#f-32)、[F-35](../foundations.md#f-35)、[F-36](../foundations.md#f-36)。
- **例题：** [题 (4)](hw08-stepwise.md#p-4)；[补充题 S6](hw08-stepwise.md#p-s6)、[S7](hw08-stepwise.md#p-s7)、[S8](hw08-stepwise.md#p-s8)；[补充题 S4](hw08-stepwise.md#p-s4)。

### <a id="topic-m"></a>专题 M：超越元与单超越扩张

- **方法模板：**
  1. 把 $K(u)$ 中的元素写成 $f(u)/g(u)$（[F-34](../foundations.md#f-34)）。
  2. 证 $u$ 在 $K(v)$ 上代数：写出 $f(t)-vg(t)$，并证明它不是零多项式。
  3. 证某元素超越：反证，"若代数，则 $K(u)/K$ 有限，于是 $u$ 代数"（塔定律），或"若代数，则可以解出 $u$"（[G-49](#g-49)）。
  4. 算 $[K(u):K(u^n)]$：上界来自 $t^n-u^n$，下界来自"通分后按指数模 $n$ 的余数分开"。
  5. 造超越数：从 Lindemann 定理的 $\pi$ 出发，加上或乘以非零代数数，或取 $\mathbb Q(\pi)\setminus\mathbb Q$ 中的元素。
- **易错点：** 忘证 $f(t)-vg(t)\neq0$；把 $\le\max(\deg f,\deg g)$ 写成等号；两个超越数之和可以是代数数；超越性依赖基域。
- **对应卡片：** [G-48](#g-48)、[G-49](#g-49)、[F-33](../foundations.md#f-33)、[F-34](../foundations.md#f-34)。
- **例题：** [题 (5)](hw08-stepwise.md#p-5)；[补充题 S9](hw08-stepwise.md#p-s9)、[S10](hw08-stepwise.md#p-s10)。

---

## <a id="appendix"></a>附录：15 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw08-stepwise.md`，其中引用的基础事实见 `foundations.md`。

<a id="app-1"></a>**(1)** $K(u)$ 是 $F/K$ 的中间域。$F/K$ 有限，由塔定律 $[F:K]=[F:K(u)]\,[K(u):K]$，两个因子都有限，所以 $[K(u):K]$ 整除 $[F:K]$。（顺带：$u$ 自动是代数元，$[K(u):K]$ 等于它的极小多项式的次数。）∎（[G-44](#g-44)）

<a id="app-2"></a>**(2)** 设 $F=K(u)$。$E(u)$ 是 $F$ 的子域，含 $E\supseteq K$ 与 $u$，所以 $K(u)\subseteq E(u)\subseteq F=K(u)$，即 $F=E(u)$，$F/E$ 是单扩张。∎（[G-45](#g-45)）

<a id="app-3"></a>**(3)** 由[题 (1)](hw08-stepwise.md#p-1)，$[K(u):K]$ 整除素数 $p=[F:K]$；$u\notin K$ 说明 $K(u)\neq K$，次数不是 1，所以 $[K(u):K]=p$，$[F:K(u)]=1$，$F=K(u)$。推论：$F/K$ 没有真中间域。∎（[G-44](#g-44)）

<a id="app-4"></a>**(4)** 是代数元。记 $a=\sqrt[3]2$，$\theta=a-i$，$\alpha^2=\theta$。$x^3-2$ 由 Eisenstein 判别法不可约，$[\mathbb Q(a):\mathbb Q]=3$；$\mathbb Q(a)\subseteq\mathbb R$ 不含 $i$，所以 $[\mathbb Q(a,i):\mathbb Q]=6$。由 $(\theta+i)^3=2$ 得 $i(3\theta^2-1)=2+3\theta-\theta^3$，而 $3\theta^2-1$ 的虚部为 $-6a\neq0$，所以 $i$ 与 $a=\theta+i$ 都属于 $\mathbb Q(\theta)$，$\mathbb Q(\theta)=\mathbb Q(a,i)$ 的次数为 6。把上式平方得 $g(\theta)=0$，$g(x)=x^6+3x^4-4x^3+3x^2+12x+5$，次数为 6，所以 $g$ 是 $\theta$ 的极小多项式。$\alpha$ 是 $f(x)=g(x^2)=x^{12}+3x^8-4x^6+3x^4+12x^2+5$ 的根，所以是代数元，且 $[\mathbb Q(\alpha):\mathbb Q]\in\{6,12\}$。若为 6，设 $m$ 为 $\alpha$ 的极小多项式，则 $m(x)$ 与 $m(-x)$ 是整除偶多项式 $f$ 的两个不同的首一不可约多项式（若相同，则 $m$ 只含偶次项，$m=A(x^2)$，$A(\theta)=0$ 而 $\deg A=3<6$），于是 $f=m(x)m(-x)$；令 $x=0$ 得 $5=m(0)^2$，与 $5$ 不是有理数的平方矛盾。所以次数为 12，极小多项式为 $f$；它只依赖于 $\alpha^2$，与平方根的选取无关。另证：$5=\det M_\theta$，若 $\alpha\in\mathbb Q(\theta)$ 则它等于 $(\det M_\alpha)^2$（[G-47(iv)](#g-47)）。∎（[G-45](#g-45)、[G-46](#g-46)、[G-47](#g-47)）

<a id="app-5"></a>**(5)** (a) 写 $v=f(u)/g(u)$，$g\neq0$。$u$ 是 $P(t)=f(t)-vg(t)\in K(v)[t]$ 的根；若 $P=0$，取 $b_j\neq0$ 得 $v=a_j/b_j\in K$，矛盾。所以 $u$ 在 $K(v)$ 上代数。(b) 若 $v$ 在 $K$ 上代数，则 $[K(v):K]$ 与 $[K(u):K(v)]$ 都有限（$K(u)=K(v)(u)$），由塔定律 $u$ 在 $K$ 上代数，矛盾。(c) $v\in K(v)\setminus K$ 给出 $K\subsetneq K(v)$；$v\in K(u)$ 给出 $K(v)\subseteq K(u)$。最后一问：能。$\pi$ 是超越数（Lindemann 定理），取 $K=\mathbb Q$、$u=\pi$，由 (b)，$\mathbb Q(\pi)\setminus\mathbb Q$ 中的数都超越，例如 $\pi,\pi^2,\pi^3,\dots$（$\pi^n\notin\mathbb Q$，否则 $\pi$ 是 $x^n-q$ 的根；它们两两不同，否则 $\pi$ 是某个 $x^k-1$ 的根），以及 $\pi+n$（$n\in\mathbb Z$）。∎（[G-48](#g-48)、[G-49](#g-49)）

<a id="app-s1"></a>**(S1)** $\beta$ 的极小多项式 $q$ 也在 $K(\alpha)[x]$ 中，所以 $\beta$ 在 $K(\alpha)$ 上的次数不超过 $n$；$K(\alpha,\beta)=K(\alpha)(\beta)$，由塔定律 $[K(\alpha,\beta):K]\le mn$。$K(\alpha)$、$K(\beta)$ 是中间域，所以 $m$、$n$ 都整除总次数；互素时 $mn$ 整除总次数，又总次数 $\le mn$，所以等于 $mn$。$\sqrt2$、$\sqrt[3]3$ 的次数为 2、3（Eisenstein），故 $[\mathbb Q(\sqrt2,\sqrt[3]3):\mathbb Q]=6$。∎（[G-44](#g-44)）

<a id="app-s2"></a>**(S2)** $K(u^2)\subseteq K(u)=K(u^2)(u)$，$u$ 是 $x^2-u^2$ 的根，所以 $[K(u):K(u^2)]\le2$；它整除奇数 $[K(u):K]$，所以等于 1，$K(u)=K(u^2)$。反例：$u=\sqrt2$，$\mathbb Q(u^2)=\mathbb Q\neq\mathbb Q(\sqrt2)$。∎（[G-44](#g-44)）

<a id="app-s3"></a>**(S3)** 若 $\alpha\in F$ 是 $f$ 的根，则 $[K(\alpha):K]=d$ 整除 $[F:K]$，从而 $d\mid\gcd(d,[F:K])=1$，与 $d>1$ 矛盾。$x^3-2$ 不可约（Eisenstein），$\gcd(3,2)=1$，所以它在 $\mathbb Q$ 的二次扩张中没有根。∎（[G-44](#g-44)）

<a id="app-s4"></a>**(S4)** $[\mathbb Q(\sqrt2):\mathbb Q]=2$。若 $\sqrt3=a+b\sqrt2$，平方后比较系数得 $ab=0$、$a^2+2b^2=3$，没有有理解，所以 $\sqrt3\notin\mathbb Q(\sqrt2)$，$[\mathbb Q(\sqrt2,\sqrt3):\mathbb Q]=4$。$\theta=\sqrt2+\sqrt3$ 满足 $\theta^3=11\sqrt2+9\sqrt3$，所以 $\sqrt2=\frac12(\theta^3-9\theta)$、$\sqrt3=\frac12(11\theta-\theta^3)$，$\mathbb Q(\theta)=\mathbb Q(\sqrt2,\sqrt3)$。$(\theta^2-5)^2=24$ 给出 $\theta^4-10\theta^2+1=0$，次数为 4，所以 $x^4-10x^2+1$ 是极小多项式。$\sqrt2\sqrt3=\sqrt6$ 的次数不超过 2，不生成全域。∎（[G-45](#g-45)、[G-46](#g-46)）

<a id="app-s5"></a>**(S5)** $K[u]\subseteq K(u)$。对 $f(u)\neq0$，极小多项式 $p\nmid f$，$p$ 不可约，所以 $\gcd(p,f)=1$，由 Bézout 有 $af+bp=1$，$f(u)^{-1}=a(u)\in K[u]$。所以 $K[u]$ 是域，$K(u)=K[u]$。在 $\mathbb Q(\sqrt[3]2)$ 中（$a=\sqrt[3]2$，$1,a,a^2$ 是基）：$(1+a)(1-a+a^2)=3$，$(1+a)^{-1}=\frac13-\frac13\sqrt[3]2+\frac13\sqrt[3]4$；$(1+a+a^2)(a-1)=1$，$(1+a+a^2)^{-1}=-1+\sqrt[3]2$。∎（[G-45](#g-45)）

<a id="app-s6"></a>**(S6)** $[\mathbb Q(\sqrt[3]2,\sqrt3):\mathbb Q]=6$（次数 3 与 2 互素）。$\theta=\sqrt[3]2+\sqrt3$ 满足 $(\theta-\sqrt3)^3=2$，即 $\sqrt3\,(3\theta^2+3)=\theta^3+9\theta-2$；$\theta$ 是实数，$3\theta^2+3\neq0$，所以 $\sqrt3$、$\sqrt[3]2$ 都属于 $\mathbb Q(\theta)$，$[\mathbb Q(\theta):\mathbb Q]=6$。平方得 $\theta^6-9\theta^4-4\theta^3+27\theta^2-36\theta-23=0$，这个 6 次首一多项式就是极小多项式。∎（[G-45](#g-45)、[G-46](#g-46)）

<a id="app-s7"></a>**(S7)** $\zeta^p=1\neq\zeta$，由 $x^p-1=(x-1)\Phi_p(x)$ 得 $\Phi_p(\zeta)=0$。$\Phi_p(x+1)=\sum_{k=1}^p\binom pkx^{k-1}$，除首项外的系数都被 $p$ 整除，常数项 $p$ 不被 $p^2$ 整除，由 Eisenstein 判别法不可约，从而 $\Phi_p$ 不可约，是 $\zeta$ 的极小多项式，$[\mathbb Q(\zeta):\mathbb Q]=p-1$。∎（[G-46](#g-46)）

<a id="app-s8"></a>**(S8)** (a) $(x+1)^4+1=x^4+4x^3+6x^2+4x+2$ 满足 $p=2$ 的 Eisenstein 条件，所以 $x^4+1$ 不可约；$e^{\pi i/4}$ 是它的根，$[\mathbb Q(e^{\pi i/4}):\mathbb Q]=4$。(b) $x^4+1=(x^2+\sqrt2x+1)(x^2-\sqrt2x+1)=(x^2+i)(x^2-i)=(x^2+\sqrt{-2}\,x-1)(x^2-\sqrt{-2}\,x-1)$。(c) $x^4+4=(x^2+2x+2)(x^2-2x+2)$。$x^4+1$ 与 $x^4+4$ 都是 $g(x^2)$ 型，$(-1)^2g(0)$ 都是平方，一个不可约、一个可约。∎（[G-46](#g-46)、[G-47](#g-47)）

<a id="app-s9"></a>**(S9)** $x^n$ 超越，$x$ 是 $t^n-x^n\in K(x^n)[t]$ 的根，所以 $[K(x):K(x^n)]\le n$。若 $\sum_{i<n}c_ix^i=0$（$c_i\in K(x^n)$），通分得 $\sum h_i(x^n)x^i=0$，$h_i\in K[t]$；由于 $x$ 超越，多项式 $\sum h_i(T^n)T^i$ 为零，而不同 $i$ 的项的次数模 $n$ 的余数不同，所以每个 $h_i=0$，$c_i=0$。故次数为 $n$，$t^n-x^n$ 是极小多项式；$K(x^{2^k})$（$k\ge0$）是两两不同的中间域。∎（[G-48](#g-48)）

<a id="app-s10"></a>**(S10)** (a) $K(\alpha,\beta)/K$ 有限（[补充题 S1](hw08-stepwise.md#p-s1)），其中的元素都代数，而 $\alpha\pm\beta$、$\alpha\beta$、$\alpha/\beta$ 都在其中；代数元全体含 $K$ 且对四则运算封闭，是子域。(b) 若 $u+\alpha$ 代数，则 $u=(u+\alpha)-\alpha$ 代数；若 $u\alpha$ 代数，则 $u=(u\alpha)/\alpha$ 代数，都矛盾。(c) $\pi$ 超越，$\sqrt n$ 代数，所以 $\pi+\sqrt n$（$n\ge1$）是两两不同的超越实数。∎（[G-49](#g-49)）
