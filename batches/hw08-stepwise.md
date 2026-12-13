# 第八次作业 · 15 题逐步有据证明

> 每一步下面的【依据】说明这一步凭什么成立，被引用的内容都在括号里写出。
> 引用规则、基础事实 F-01~F-36 及其证明见 `foundations.md`（本批新增 F-30~F-36；§0 本批起可以直接引用域与多项式的定义和常用事实、Cayley–Hamilton 等线性代数事实、Eisenstein 判别法、有理根定理、Lindemann 定理）。作为依据使用的库卡片的证明位置：本批新卡 G-44~G-49 见 `batches/hw08-diff.md`。
> 根式约定（conventions C.9）：$\sqrt[3]2$ 指 $2$ 的实立方根，正实数的 $\sqrt{\ }$ 指正平方根。
> 每题末尾的"参见"只指向引理库中的相关卡片，不作为推理依据。
> (S1)~(S10) 是补充题（经典题，非作业原题），专题分组见 `batches/hw08-diff.md` 开头。

---

## <a id="p-1"></a>(1)
**题：** 设 $F/K$ 是有限扩张。任取 $u\in F$，证明单扩张 $K(u)/K$ 的扩张次数是 $F/K$ 的扩张次数的因子。

1. <a id="p-1-1"></a>$K(u)$ 是 $F$ 的子域，且 $K\subseteq K(u)\subseteq F$，即 $K(u)$ 是 $F/K$ 的中间域。
    - 【依据】[F-30(i)](../foundations.md#f-30)（$K(u)$ 是 $F$ 中含 $K\cup\{u\}$ 的子域）。
2. <a id="p-1-2"></a>$[F:K]$ 有限，所以 $[F:K(u)]$ 与 $[K(u):K]$ 都有限，且 $[F:K]=[F:K(u)]\cdot[K(u):K]$。
    - 【依据】[F-31(ii)](../foundations.md#f-31)（塔定律）；第 1 步。
3. 所以 $[K(u):K]$ 整除 $[F:K]$。
    - 【依据】第 2 步（$[F:K]$ 是两个正整数之积）。
4. <a id="p-1-4"></a>补充：$u$ 在 $K$ 上代数，$[K(u):K]$ 等于 $u$ 的极小多项式的次数。
    - 【依据】[F-33(iv)](../foundations.md#f-33)（有限扩张中的元素都代数）；[F-33(iii)](../foundations.md#f-33)。

∎ 参见 [G-44(i)](hw08-diff.md#g-44)。

---

## <a id="p-2"></a>(2)
**题：** 设 $E$ 是域扩张 $F/K$ 的中间域。如果 $F/K$ 是单扩张，证明 $F/E$ 也是单扩张。

1. <a id="p-2-1"></a>设 $F=K(u)$，$u\in F$。$E(u)$ 是 $F$ 的子域。
    - 【依据】单扩张的定义；[F-30(i)](../foundations.md#f-30)（以 $E$ 为基域：$E(u)$ 是 $F$ 中含 $E\cup\{u\}$ 的子域）。
2. <a id="p-2-2"></a>$E(u)$ 包含 $K$（因为 $K\subseteq E$）与 $u$，所以 $K(u)\subseteq E(u)$。
    - 【依据】[F-30(i)](../foundations.md#f-30)（$K(u)$ 含于每个包含 $K\cup\{u\}$ 的子域）。
3. $F=K(u)\subseteq E(u)\subseteq F$，所以 $F=E(u)$，$F/E$ 是单扩张，而且 $u$ 仍是生成元。
    - 【依据】第 1、2 步；单扩张的定义。

∎ 参见 [G-45(i)](hw08-diff.md#g-45)。

---

## <a id="p-3"></a>(3)
**题：** 设 $F/K$ 是域扩张且扩张次数 $[F:K]$ 为素数。证明：对 $\forall\,u\in F$ 且 $u\notin K$，都有 $F=K(u)$。

记 $p=[F:K]$。

1. $[K(u):K]$ 整除 $p$，所以 $[K(u):K]\in\{1,p\}$。
    - 【依据】[题 (1)](#p-1)；$p$ 是素数。
2. <a id="p-3-2"></a>$u\in K(u)$ 而 $u\notin K$，所以 $K(u)\neq K$，$[K(u):K]\neq1$。
    - 【依据】[F-30(i)](../foundations.md#f-30)；[F-31(iii)](../foundations.md#f-31)（$[K(u):K]=1\iff K(u)=K$）。
3. <a id="p-3-3"></a>所以 $[K(u):K]=p=[F:K]$；由塔定律 $[F:K(u)]=1$，从而 $F=K(u)$。
    - 【依据】第 1、2 步；[F-31(ii)(iii)](../foundations.md#f-31)。
4. <a id="p-3-4"></a>推论：$F/K$ 的中间域只有 $K$ 与 $F$。设 $E$ 是中间域且 $E\neq K$，取 $u\in E\setminus K$，则 $F=K(u)\subseteq E\subseteq F$。
    - 【依据】第 3 步；[F-30(i)](../foundations.md#f-30)（$E$ 是含 $K\cup\{u\}$ 的子域）。

∎ 参见 [G-44(ii)](hw08-diff.md#g-44)。

---

## <a id="p-4"></a>(4)
**题：** 试问：$\sqrt{\sqrt[3]2-i}$ 是有理数域 $\mathbb Q$ 上的代数元吗？如果是，给出其在 $\mathbb Q$ 上的极小多项式。

记 $a=\sqrt[3]2$（实立方根），$\theta=a-i$，$\alpha$ 是 $\theta$ 的任一平方根（$\alpha^2=\theta$）。答案：是代数元，极小多项式为 $x^{12}+3x^8-4x^6+3x^4+12x^2+5$。

**第一步：$[\mathbb Q(a,i):\mathbb Q]=6$**

1. <a id="p-4-1"></a>$x^3-2$ 由 Eisenstein 判别法（$p=2$）在 $\mathbb Q$ 上不可约；它首一、以 $a$ 为根，所以是 $a$ 的极小多项式，$[\mathbb Q(a):\mathbb Q]=3$。
    - 【依据】Eisenstein 判别法（$2\nmid1$；$2\mid0,0,-2$；$4\nmid-2$）；[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)。
2. <a id="p-4-2"></a>$\mathbb Q(a)\subseteq\mathbb R$，所以 $i\notin\mathbb Q(a)$；又 $i^2=-1\in\mathbb Q(a)$，所以 $[\mathbb Q(a)(i):\mathbb Q(a)]=2$。
    - 【依据】[F-30(i)](../foundations.md#f-30)（$\mathbb R$ 是含 $\mathbb Q$ 与 $a$ 的子域）；§0（$i\notin\mathbb R$）；[F-35(ii)](../foundations.md#f-35)。
3. <a id="p-4-3"></a>$[\mathbb Q(a,i):\mathbb Q]=2\cdot3=6$。
    - 【依据】[F-30(ii)](../foundations.md#f-30)（$\mathbb Q(a,i)=\mathbb Q(a)(i)$）；[F-31(ii)](../foundations.md#f-31)；第 1、2 步。

**第二步：$\mathbb Q(\theta)=\mathbb Q(a,i)$**

4. <a id="p-4-4"></a>$\theta=a-i\in\mathbb Q(a,i)$，所以 $\mathbb Q(\theta)\subseteq\mathbb Q(a,i)$。
    - 【依据】[F-30(i)](../foundations.md#f-30)。
5. $(\theta+i)^3=a^3=2$，展开得 $\theta^3+3i\theta^2-3\theta-i=2$，即 $i(3\theta^2-1)=2+3\theta-\theta^3$。
    - 【依据】直接计算（$i^2=-1$，$i^3=-i$）。
6. $\theta^2=a^2-1-2ai$，所以 $3\theta^2-1=(3a^2-4)-6ai$，虚部 $-6a\neq0$，从而 $3\theta^2-1\neq0$。
    - 【依据】直接计算；§0（复数 $x+yi$（$x,y\in\mathbb R$）的表示唯一；$a$ 是正实数）。
7. <a id="p-4-7"></a>$i=\dfrac{2+3\theta-\theta^3}{3\theta^2-1}\in\mathbb Q(\theta)$，$a=\theta+i\in\mathbb Q(\theta)$，所以 $\mathbb Q(a,i)\subseteq\mathbb Q(\theta)$。结合第 4 步，$\mathbb Q(\theta)=\mathbb Q(a,i)$，$[\mathbb Q(\theta):\mathbb Q]=6$。
    - 【依据】第 5、6 步；子域对四则运算封闭；[F-30(i)](../foundations.md#f-30)；第 3 步。

**第三步：$\theta$ 的极小多项式**

8. 第 5 步的等式即 $i(3\theta^2-1)=-(\theta^3-3\theta-2)$，两边平方得 $-(3\theta^2-1)^2=(\theta^3-3\theta-2)^2$，即 $g(\theta)=0$，其中 $g(x)=(x^3-3x-2)^2+(3x^2-1)^2=x^6+3x^4-4x^3+3x^2+12x+5$。
    - 【依据】直接计算（$(x^3-3x-2)^2=x^6-6x^4-4x^3+9x^2+12x+4$，$(3x^2-1)^2=9x^4-6x^2+1$）。
9. <a id="p-4-9"></a>$g$ 首一、以 $\theta$ 为根、次数为 $6=[\mathbb Q(\theta):\mathbb Q]$，所以 $g$ 是 $\theta$ 的极小多项式。
    - 【依据】[F-33(iii)](../foundations.md#f-33)（$\theta$ 的极小多项式次数为 6）；[F-32(v)](../foundations.md#f-32)；第 7、8 步。

**第四步：$\alpha$ 是代数元，次数为 12**

10. 令 $f(x)=g(x^2)=x^{12}+3x^8-4x^6+3x^4+12x^2+5$。$f(\alpha)=g(\theta)=0$，$f\neq0$，所以 $\alpha$ 是 $\mathbb Q$ 上的代数元。
    - 【依据】代入保持运算；代数元的定义。
11. $(-1)^6g(0)=5$。$x^2-5$ 的有理根只可能是 $\pm1,\pm5$，代入都不为零，所以 $5$ 不是有理数的平方。
    - 【依据】有理根定理；直接计算。
12. <a id="p-4-12"></a>$\theta=\alpha^2\in\mathbb Q(\alpha)$，所以 $\mathbb Q(\theta)\subseteq\mathbb Q(\alpha)=\mathbb Q(\theta)(\alpha)$；$\alpha$ 是 $x^2-\theta\in\mathbb Q(\theta)[x]$ 的根，所以 $[\mathbb Q(\alpha):\mathbb Q(\theta)]\in\{1,2\}$，$[\mathbb Q(\alpha):\mathbb Q]\in\{6,12\}$。
    - 【依据】[F-30(i)(iii)](../foundations.md#f-30)；[F-32(ii)](../foundations.md#f-32)、[F-33(iii)](../foundations.md#f-33)（$\alpha$ 在 $\mathbb Q(\theta)$ 上的极小多项式整除 $x^2-\theta$）；[F-31(ii)](../foundations.md#f-31)；第 7 步。
13. <a id="p-4-13"></a>设 $m$ 是 $\alpha$ 在 $\mathbb Q$ 上的极小多项式，则 $m\mid f$。假设 $[\mathbb Q(\alpha):\mathbb Q]=6$，即 $\deg m=6$。
    - 【依据】[F-32(ii)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)；第 10 步。
14. <a id="p-4-14"></a>$f(-x)=f(x)$，所以 $m(-x)\mid f(x)$；$m(-x)$ 首一（$\deg m=6$ 为偶数）、次数为 6、不可约。
    - 【依据】直接计算；[F-36(i)(ii)](../foundations.md#f-36)（代换 $x\mapsto-x$ 保持乘法、次数与不可约性，首项系数乘以 $(-1)^6=1$）。
15. <a id="p-4-15"></a>$m(-x)\neq m(x)$：否则 $m(x)-m(-x)=0$，而它等于 $m$ 的奇次项之和的 2 倍，所以 $m$ 只含偶次项，$m(x)=A(x^2)$，$\deg A=3$；于是 $A(\theta)=m(\alpha)=0$，$g\mid A$，与 $\deg A=3<6$ 矛盾。
    - 【依据】系数比较（$2\neq0$）；代入保持运算；[F-32(ii)](../foundations.md#f-32)；第 9 步。
16. $m(x)$、$m(-x)$ 是两个不同的首一不可约多项式，都整除 $f$，所以 $m(x)m(-x)\mid f$；二者都首一、次数都是 12，所以 $f=m(x)m(-x)$。
    - 【依据】§0 唯一分解（不同的首一不可约多项式同时整除 $f$ 时乘积也整除 $f$）；次数公式；首项系数比较。
17. <a id="p-4-17"></a>令 $x=0$：$5=f(0)=m(0)^2$，$m(0)\in\mathbb Q$，与第 11 步矛盾。所以 $[\mathbb Q(\alpha):\mathbb Q]=12=\deg f$，$f$ 是 $\alpha$ 在 $\mathbb Q$ 上的极小多项式。
    - 【依据】代入保持运算；第 11、12 步；[F-33(iii)](../foundations.md#f-33)；[F-32(v)](../foundations.md#f-32)。
18. 第 10–17 步只用到 $\alpha^2=\theta$，所以对 $\theta$ 的两个平方根，结论相同。
    - 【依据】第 10–17 步。

另证（第 13–17 步，线性代数路线）：$5=(-1)^6g(0)=\det M_\theta$；若 $\alpha\in\mathbb Q(\theta)$，则 $\det M_\theta=(\det M_\alpha)^2$ 是有理数的平方，与第 11 步矛盾。详见 [G-47(iv)](hw08-diff.md#g-47)。

∎ 参见 [G-45(iv)](hw08-diff.md#g-45)、[G-46](hw08-diff.md#g-46)、[G-47](hw08-diff.md#g-47)。

---

## <a id="p-5"></a>(5)
**题：** 设 $F=K(u)$ 是域 $K$ 上的单超越扩张。任取 $v\in F$ 且 $v\notin K$，考虑 $F/K$ 的中间域 $K(v)$。证明：(a) $u$ 是域 $K(v)$ 上的代数元。(b) $v$ 是域 $K$ 上的超越元。(c) $K\subsetneq K(v)\subseteq K(u)$。你能找到无穷多个在有理数域上超越的实数吗？

**(a)**

1. <a id="p-5-1"></a>写 $v=f(u)/g(u)$，$f,g\in K[x]$，$g\neq0$，且 $g(u)\neq0$。
    - 【依据】[F-34(i)(ii)](../foundations.md#f-34)（$u$ 超越）。
2. 令 $P(t)=f(t)-v\,g(t)\in K(v)[t]$，则 $P(u)=f(u)-v\,g(u)=0$。
    - 【依据】代入保持运算；$v\,g(u)=f(u)$。
3. 写 $f=\sum a_kt^k$，$g=\sum b_kt^k$，$P$ 的 $t^k$ 系数为 $a_k-vb_k$。取 $j$ 使 $b_j\neq0$；若 $P=0$，则 $v=a_j/b_j\in K$，矛盾。所以 $P\neq0$。
    - 【依据】系数比较；$g\neq0$；$v\notin K$。
4. 所以 $u$ 是 $K(v)$ 上非零多项式 $P$ 的根，是 $K(v)$ 上的代数元。
    - 【依据】代数元的定义（以 $K(v)$ 为基域）；第 2、3 步。

**(b)**

5. <a id="p-5-5"></a>$v\in K(u)$，所以 $K(v)(u)=K(u)$；由 (a)，$[K(u):K(v)]$ 有限。
    - 【依据】[F-30(iii)](../foundations.md#f-30)；[F-33(iv)](../foundations.md#f-33)（以 $K(v)$ 为基域：代数元生成有限扩张）；第 4 步。
6. <a id="p-5-6"></a>假设 $v$ 在 $K$ 上代数，则 $[K(v):K]$ 有限，由塔定律 $[K(u):K]=[K(u):K(v)]\,[K(v):K]$ 有限，于是 $u$ 在 $K$ 上代数，与 $u$ 超越矛盾。所以 $v$ 是 $K$ 上的超越元。
    - 【依据】[F-33(iv)](../foundations.md#f-33)；[F-31(ii)](../foundations.md#f-31)；第 5 步；单超越扩张的定义。

**(c)**

7. <a id="p-5-7"></a>$K\subseteq K(v)$，且 $v\in K(v)$、$v\notin K$，所以 $K\subsetneq K(v)$。
    - 【依据】[F-30(i)](../foundations.md#f-30)。
8. <a id="p-5-8"></a>$K(u)$ 是含 $K$ 与 $v$ 的子域，所以 $K(v)\subseteq K(u)$。
    - 【依据】[F-30(i)](../foundations.md#f-30)。

**无穷多个超越实数**

9. <a id="p-5-9"></a>$\pi$ 在 $\mathbb Q$ 上超越，所以 $\mathbb Q(\pi)/\mathbb Q$ 是单超越扩张；$\mathbb Q(\pi)\subseteq\mathbb R$。
    - 【依据】Lindemann 定理；[F-30(i)](../foundations.md#f-30)（$\mathbb R$ 是含 $\mathbb Q$ 与 $\pi$ 的子域）。
10. 对 $n\ge1$，$\pi^n\in\mathbb Q(\pi)$，且 $\pi^n\notin\mathbb Q$：否则 $\pi^n=q\in\mathbb Q$，$\pi$ 是非零多项式 $x^n-q$ 的根。由 (b)（取 $K=\mathbb Q$，$u=\pi$，$v=\pi^n$），$\pi^n$ 是超越实数。
    - 【依据】子域对乘法封闭；超越元的定义；第 6 步。
11. $\pi,\pi^2,\pi^3,\dots$ 两两不同：若 $\pi^m=\pi^n$（$m<n$），则 $\pi^m(\pi^{n-m}-1)=0$，$\pi\neq0$，于是 $\pi$ 是 $x^{n-m}-1$ 的根，矛盾。所以答案是肯定的。
    - 【依据】域无零因子；超越元的定义。
12. 同理，$\pi+n$（$n\in\mathbb Z$）属于 $\mathbb Q(\pi)\setminus\mathbb Q$（否则 $\pi=(\pi+n)-n\in\mathbb Q$），是两两不同的超越实数。
    - 【依据】第 6 步；$n\mapsto\pi+n$ 是单射。

∎ 参见 [G-48(i)(ii)(iii)](hw08-diff.md#g-48)、[G-49(iii)](hw08-diff.md#g-49)。

---

## <a id="p-s1"></a>(S1)
**题：**（补充题）设 $F/K$ 是域扩张，$\alpha,\beta\in F$ 在 $K$ 上代数，$[K(\alpha):K]=m$，$[K(\beta):K]=n$。证明：(a) $[K(\alpha,\beta):K]\le mn$，且 $m$、$n$ 都整除 $[K(\alpha,\beta):K]$；(b) 若 $\gcd(m,n)=1$，则 $[K(\alpha,\beta):K]=mn$；(c) 求 $[\mathbb Q(\sqrt2,\sqrt[3]3):\mathbb Q]$。

**(a)**

1. <a id="p-s1-1"></a>设 $q$ 是 $\beta$ 在 $K$ 上的极小多项式，$\deg q=n$。$q\in K(\alpha)[x]$，$q(\beta)=0$，所以 $\beta$ 在 $K(\alpha)$ 上代数，它在 $K(\alpha)$ 上的极小多项式整除 $q$，次数不超过 $n$。
    - 【依据】[F-33(iii)](../foundations.md#f-33)（$\deg q=[K(\beta):K]=n$）；[F-32(ii)](../foundations.md#f-32)（以 $K(\alpha)$ 为基域）；次数公式。
2. <a id="p-s1-2"></a>$K(\alpha,\beta)=K(\alpha)(\beta)$，所以 $[K(\alpha,\beta):K(\alpha)]\le n$。
    - 【依据】[F-30(ii)](../foundations.md#f-30)；[F-33(iii)](../foundations.md#f-33)（以 $K(\alpha)$ 为基域）；第 1 步。
3. <a id="p-s1-3"></a>$[K(\alpha,\beta):K]=[K(\alpha,\beta):K(\alpha)]\cdot m\le mn$。
    - 【依据】[F-31(ii)](../foundations.md#f-31)；第 2 步。
4. <a id="p-s1-4"></a>$K(\alpha)$、$K(\beta)$ 都是有限扩张 $K(\alpha,\beta)/K$ 的中间域，所以 $m$、$n$ 都整除 $N=[K(\alpha,\beta):K]$。
    - 【依据】[F-30(i)](../foundations.md#f-30)；[F-31(ii)](../foundations.md#f-31)；第 3 步（$N$ 有限）。

**(b)**

5. $\gcd(m,n)=1$ 时 $\operatorname{lcm}(m,n)=mn$；由第 4 步 $mn\mid N$；又 $N\le mn$，所以 $N=mn$。
    - 【依据】§0 初等数论（公倍数是 lcm 的倍数；互素时 $\operatorname{lcm}(m,n)=mn$）；第 3、4 步。

**(c)**

6. <a id="p-s1-6"></a>$x^2-2$（Eisenstein，$p=2$）与 $x^3-3$（Eisenstein，$p=3$）在 $\mathbb Q$ 上不可约，分别是 $\sqrt2$、$\sqrt[3]3$ 的极小多项式，所以 $m=2$，$n=3$。
    - 【依据】Eisenstein 判别法；[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)。
7. $\gcd(2,3)=1$，所以 $[\mathbb Q(\sqrt2,\sqrt[3]3):\mathbb Q]=6$。
    - 【依据】第 5、6 步。

∎ 参见 [G-44(iii)](hw08-diff.md#g-44)。

---

## <a id="p-s2"></a>(S2)
**题：**（补充题）设 $u$ 在 $K$ 上代数，且 $[K(u):K]$ 是奇数。证明 $K(u)=K(u^2)$，并举例说明"奇数"不能去掉。

1. <a id="p-s2-1"></a>$u^2\in K(u)$，所以 $K(u^2)\subseteq K(u)$，且 $K(u^2)(u)=K(u)$。
    - 【依据】[F-30(i)(iii)](../foundations.md#f-30)。
2. <a id="p-s2-2"></a>$u$ 是 $x^2-u^2\in K(u^2)[x]$ 的根，所以 $[K(u):K(u^2)]\le2$。
    - 【依据】[F-32(ii)](../foundations.md#f-32)、[F-33(iii)](../foundations.md#f-33)（$u$ 在 $K(u^2)$ 上的极小多项式整除 $x^2-u^2$）；第 1 步。
3. <a id="p-s2-3"></a>$[K(u):K]$ 有限，由塔定律 $[K(u):K]=[K(u):K(u^2)]\cdot[K(u^2):K]$；左边是奇数，所以 $[K(u):K(u^2)]$ 是奇数，只能为 1。
    - 【依据】[F-33(iii)](../foundations.md#f-33)；[F-31(ii)](../foundations.md#f-31)；第 2 步。
4. <a id="p-s2-4"></a>所以 $K(u)=K(u^2)$。
    - 【依据】[F-31(iii)](../foundations.md#f-31)。
5. <a id="p-s2-5"></a>"奇数"不能去掉：$u=\sqrt2$，$x^2-2$ 不可约，$[\mathbb Q(\sqrt2):\mathbb Q]=2$，而 $\mathbb Q(u^2)=\mathbb Q(2)=\mathbb Q\neq\mathbb Q(\sqrt2)$。
    - 【依据】Eisenstein 判别法（$p=2$）；[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)；[F-30(iii)](../foundations.md#f-30)（$2\in\mathbb Q$ ⇒ $\mathbb Q(2)=\mathbb Q$）；[F-31(iii)](../foundations.md#f-31)（次数为 2，不等于 $\mathbb Q$）。

∎ 参见 [G-44(v)](hw08-diff.md#g-44)。

---

## <a id="p-s3"></a>(S3)
**题：**（补充题）设 $F/K$ 是有限扩张，$f\in K[x]$ 不可约，$\deg f=d>1$，且 $\gcd(d,[F:K])=1$。证明 $f$ 在 $F$ 中没有根。由此说明：$x^3-2$ 在 $\mathbb Q$ 的任何二次扩张 $F$（$[F:\mathbb Q]=2$）中都没有根。

1. <a id="p-s3-1"></a>设 $\alpha\in F$ 是 $f$ 的根。令 $f_1=f/c$（$c$ 为 $f$ 的首项系数），则 $f_1$ 首一、不可约、$f_1(\alpha)=0$，所以 $f_1$ 是 $\alpha$ 在 $K$ 上的极小多项式，$[K(\alpha):K]=d$。
    - 【依据】乘以非零常数不改变不可约性与根；[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)。
2. $d=[K(\alpha):K]$ 整除 $[F:K]$。
    - 【依据】[题 (1)](#p-1)。
3. $d\mid d$ 且 $d\mid[F:K]$，所以 $d\mid\gcd(d,[F:K])=1$，与 $d>1$ 矛盾。所以 $f$ 在 $F$ 中没有根。
    - 【依据】§0 初等数论（公因子整除 gcd）。
4. $x^3-2$ 在 $\mathbb Q$ 上不可约（Eisenstein，$p=2$），$d=3$；对 $[F:\mathbb Q]=2$ 有 $\gcd(3,2)=1$，所以 $x^3-2$ 在 $F$ 中没有根。
    - 【依据】Eisenstein 判别法；第 1–3 步。

∎ 参见 [G-44(iv)](hw08-diff.md#g-44)。

---

## <a id="p-s4"></a>(S4)
**题：**（补充题）证明 $[\mathbb Q(\sqrt2,\sqrt3):\mathbb Q]=4$，$\mathbb Q(\sqrt2,\sqrt3)=\mathbb Q(\sqrt2+\sqrt3)$，并求 $\sqrt2+\sqrt3$ 在 $\mathbb Q$ 上的极小多项式。$\sqrt2\cdot\sqrt3$ 是否也生成 $\mathbb Q(\sqrt2,\sqrt3)$？

记 $\theta=\sqrt2+\sqrt3$。

**次数**

1. <a id="p-s4-1"></a>$x^2-2$ 不可约（Eisenstein，$p=2$），$[\mathbb Q(\sqrt2):\mathbb Q]=2$，$1,\sqrt2$ 是 $\mathbb Q(\sqrt2)$ 的 $\mathbb Q$-基。
    - 【依据】Eisenstein 判别法；[F-32(iv)](../foundations.md#f-32)；[F-33(i)(iii)](../foundations.md#f-33)。
2. 设 $\sqrt3\in\mathbb Q(\sqrt2)$，写 $\sqrt3=a+b\sqrt2$（$a,b\in\mathbb Q$）。平方得 $3=(a^2+2b^2)+2ab\sqrt2$，比较系数得 $2ab=0$，$a^2+2b^2=3$。
    - 【依据】第 1 步（基下的坐标唯一）；直接计算。
3. $a=0$ 时 $b$ 是 $2x^2-3$ 的有理根；$b=0$ 时 $a$ 是 $x^2-3$ 的有理根。由有理根定理，前者的有理根只可能是 $\pm1,\pm3,\pm\frac12,\pm\frac32$，后者只可能是 $\pm1,\pm3$，代入都不为零。矛盾，所以 $\sqrt3\notin\mathbb Q(\sqrt2)$。
    - 【依据】有理根定理；直接计算。
4. <a id="p-s4-4"></a>$(\sqrt3)^2=3\in\mathbb Q(\sqrt2)$，所以 $[\mathbb Q(\sqrt2)(\sqrt3):\mathbb Q(\sqrt2)]=2$，$[\mathbb Q(\sqrt2,\sqrt3):\mathbb Q]=4$。
    - 【依据】[F-35(ii)](../foundations.md#f-35)；[F-30(ii)](../foundations.md#f-30)；[F-31(ii)](../foundations.md#f-31)；第 1、3 步。

**本原元**

5. <a id="p-s4-5"></a>$\theta\in\mathbb Q(\sqrt2,\sqrt3)$，所以 $\mathbb Q(\theta)\subseteq\mathbb Q(\sqrt2,\sqrt3)$。
    - 【依据】[F-30(i)](../foundations.md#f-30)。
6. <a id="p-s4-6"></a>$\theta^3=11\sqrt2+9\sqrt3$，所以 $\sqrt2=\frac12(\theta^3-9\theta)$，$\sqrt3=\frac12(11\theta-\theta^3)$，都属于 $\mathbb Q(\theta)$；于是 $\mathbb Q(\sqrt2,\sqrt3)\subseteq\mathbb Q(\theta)$，两者相等。
    - 【依据】直接计算（$(\sqrt2+\sqrt3)^3=2\sqrt2+6\sqrt3+9\sqrt2+3\sqrt3$）；子域对四则运算封闭；[F-30(i)](../foundations.md#f-30)；第 5 步。

**极小多项式**

7. $\theta^2=5+2\sqrt6$，$(\theta^2-5)^2=24$，所以 $\theta^4-10\theta^2+1=0$。
    - 【依据】直接计算。
8. <a id="p-s4-8"></a>$x^4-10x^2+1$ 首一、以 $\theta$ 为根、次数为 $4=[\mathbb Q(\theta):\mathbb Q]$，所以它是 $\theta$ 的极小多项式。
    - 【依据】第 4、6 步；[F-33(iii)](../foundations.md#f-33)；[F-32(v)](../foundations.md#f-32)。

**$\sqrt2\cdot\sqrt3$**

9. <a id="p-s4-9"></a>$\sqrt2\sqrt3=\sqrt6$ 是 $x^2-6$ 的根，$[\mathbb Q(\sqrt6):\mathbb Q]\le2<4$，所以 $\mathbb Q(\sqrt6)\neq\mathbb Q(\sqrt2,\sqrt3)$：$\sqrt2\cdot\sqrt3$ 不生成整个域。
    - 【依据】[F-32(ii)](../foundations.md#f-32)、[F-33(iii)](../foundations.md#f-33)；第 4 步。

∎ 参见 [G-45(iv)](hw08-diff.md#g-45)、[G-46](hw08-diff.md#g-46)。

---

## <a id="p-s5"></a>(S5)
**题：**（补充题）设 $u$ 在 $K$ 上代数。证明 $K(u)=K[u]$。并在 $\mathbb Q(\sqrt[3]2)$ 中把 $(1+\sqrt[3]2)^{-1}$ 与 $(1+\sqrt[3]2+\sqrt[3]4)^{-1}$ 写成 $a+b\sqrt[3]2+c\sqrt[3]4$（$a,b,c\in\mathbb Q$）的形式。

**$K(u)=K[u]$**

1. <a id="p-s5-1"></a>设 $u$ 的极小多项式为 $p$。$K[u]$ 对加法、乘法封闭，含 $K$ 与 $u$；$K[u]\subseteq K(u)$。
    - 【依据】代入保持运算；[F-30(i)](../foundations.md#f-30)（$K(u)$ 对加法与乘法封闭）。
2. <a id="p-s5-2"></a>设 $\beta=f(u)\neq0$。则 $p\nmid f$；$p$ 不可约，所以 $\gcd(p,f)=1$，有 $a,b\in K[x]$ 使 $af+bp=1$，代入 $u$ 得 $a(u)f(u)=1$，$\beta^{-1}=a(u)\in K[u]$。
    - 【依据】[F-32(ii)(iii)](../foundations.md#f-32)；不可约的定义（$p$ 的首一因子只有 1 与 $p$）；$K[x]$ 中的 Bézout；代入保持运算。
3. <a id="p-s5-3"></a>$K[u]$ 是含 $K$ 与 $u$ 的子域，所以 $K(u)\subseteq K[u]$，结合第 1 步得 $K(u)=K[u]$。
    - 【依据】第 1、2 步；[F-30(i)](../foundations.md#f-30)。

**计算**

4. <a id="p-s5-4"></a>记 $a=\sqrt[3]2$。$x^3-2$ 不可约，是 $a$ 的极小多项式；$1,a,a^2$ 是 $\mathbb Q(a)$ 的 $\mathbb Q$-基，所以每个元素唯一地写成 $c_0+c_1a+c_2a^2$。
    - 【依据】Eisenstein 判别法（$p=2$）；[F-32(iv)](../foundations.md#f-32)；[F-33(i)(ii)](../foundations.md#f-33)。
5. $(1+a)(1-a+a^2)=1+a^3=3$，所以 $(1+\sqrt[3]2)^{-1}=\frac13-\frac13\sqrt[3]2+\frac13\sqrt[3]4$。
    - 【依据】直接计算（$a^3=2$）。
6. $(1+a+a^2)(a-1)=a^3-1=1$，所以 $(1+\sqrt[3]2+\sqrt[3]4)^{-1}=-1+\sqrt[3]2$。
    - 【依据】直接计算。
7. 第 5 步也可以用第 2 步的方法得到：$x^3-2=(x+1)(x^2-x+1)-3$，所以 $\frac13(x^2-x+1)\cdot(x+1)-\frac13(x^3-2)=1$，代入 $a$ 得同样的结果。
    - 【依据】带余除法（直接计算）；第 2 步。

∎ 参见 [G-45(iii)](hw08-diff.md#g-45)。

---

## <a id="p-s6"></a>(S6)
**题：**（补充题）求 $\sqrt[3]2+\sqrt3$ 在 $\mathbb Q$ 上的极小多项式。

记 $\theta=\sqrt[3]2+\sqrt3$，$a=\sqrt[3]2$，$s=\sqrt3$。

1. <a id="p-s6-1"></a>$x^3-2$、$x^2-3$ 分别由 Eisenstein 判别法（$p=2$、$p=3$）不可约，所以 $[\mathbb Q(a):\mathbb Q]=3$，$[\mathbb Q(s):\mathbb Q]=2$；$\gcd(3,2)=1$，所以 $[\mathbb Q(a,s):\mathbb Q]=6$。
    - 【依据】Eisenstein 判别法；[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)；[补充题 S1](#p-s1)(b)。
2. <a id="p-s6-2"></a>$\theta\in\mathbb Q(a,s)$，所以 $\mathbb Q(\theta)\subseteq\mathbb Q(a,s)$。
    - 【依据】[F-30(i)](../foundations.md#f-30)。
3. $(\theta-s)^3=a^3=2$，展开得 $\theta^3-3s\theta^2+9\theta-3s=2$，即 $s\,(3\theta^2+3)=\theta^3+9\theta-2$。
    - 【依据】直接计算（$s^2=3$，$s^3=3s$）。
4. <a id="p-s6-4"></a>$\theta$ 是实数，$3\theta^2+3>0$，所以 $s=\dfrac{\theta^3+9\theta-2}{3\theta^2+3}\in\mathbb Q(\theta)$，$a=\theta-s\in\mathbb Q(\theta)$，$\mathbb Q(a,s)\subseteq\mathbb Q(\theta)$。结合第 2 步，$\mathbb Q(\theta)=\mathbb Q(a,s)$，$[\mathbb Q(\theta):\mathbb Q]=6$。
    - 【依据】§0（实数的平方非负）；子域对四则运算封闭；[F-30(i)](../foundations.md#f-30)；第 1 步。
5. 第 3 步两边平方：$(\theta^3+9\theta-2)^2=3(3\theta^2+3)^2=27(\theta^2+1)^2$，展开得 $\theta^6-9\theta^4-4\theta^3+27\theta^2-36\theta-23=0$。
    - 【依据】直接计算（$(x^3+9x-2)^2=x^6+18x^4-4x^3+81x^2-36x+4$，$27(x^2+1)^2=27x^4+54x^2+27$）。
6. <a id="p-s6-6"></a>$x^6-9x^4-4x^3+27x^2-36x-23$ 首一、以 $\theta$ 为根、次数为 $6=[\mathbb Q(\theta):\mathbb Q]$，所以它是 $\theta$ 的极小多项式。
    - 【依据】[F-33(iii)](../foundations.md#f-33)；[F-32(v)](../foundations.md#f-32)；第 4、5 步。

∎ 参见 [G-45(iv)](hw08-diff.md#g-45)、[G-46](hw08-diff.md#g-46)。

---

## <a id="p-s7"></a>(S7)
**题：**（补充题）设 $p$ 为素数，$\zeta=e^{2\pi i/p}$。证明 $\Phi_p(x)=x^{p-1}+x^{p-2}+\dots+x+1$ 在 $\mathbb Q$ 上不可约，从而它是 $\zeta$ 在 $\mathbb Q$ 上的极小多项式，$[\mathbb Q(\zeta):\mathbb Q]=p-1$。

1. $\zeta^p=e^{2\pi i}=1$；$\zeta\neq1$，因为 $2\pi/p\notin2\pi\mathbb Z$。
    - 【依据】§0（$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$；$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$）；$p\ge2$。
2. $(x-1)\Phi_p(x)=x^p-1$，所以 $(\zeta-1)\Phi_p(\zeta)=0$，$\Phi_p(\zeta)=0$。
    - 【依据】直接计算（错位相消）；代入保持运算；域无零因子；第 1 步。
3. <a id="p-s7-3"></a>以 $x+1$ 代 $x$：$x\cdot\Phi_p(x+1)=(x+1)^p-1=\sum_{k=1}^p\binom pkx^k$，两边消去 $x$ 得 $\Phi_p(x+1)=\sum_{k=1}^{p}\binom pkx^{k-1}=x^{p-1}+\binom p{p-1}x^{p-2}+\dots+\binom p2x+\binom p1$。
    - 【依据】[F-36(i)](../foundations.md#f-36)（代换保持乘法）；二项式定理（直接计算）；$K[x]$ 中的消去律（§0）。
4. 对 $1\le k\le p-1$，$p\mid\binom pk$：$k!\,(p-k)!\binom pk=p!$，$p$ 整除右边，而 $k!\,(p-k)!$ 的每个因子都小于 $p$，不被 $p$ 整除。常数项 $\binom p1=p$ 不被 $p^2$ 整除，首项系数 $1$ 不被 $p$ 整除。
    - 【依据】§0 初等数论（Euclid 引理；算术基本定理）。
5. <a id="p-s7-5"></a>由 Eisenstein 判别法，$\Phi_p(x+1)$ 在 $\mathbb Q$ 上不可约，所以 $\Phi_p$ 不可约。
    - 【依据】Eisenstein 判别法；[F-36(ii)](../foundations.md#f-36)。
6. <a id="p-s7-6"></a>$\Phi_p$ 首一、不可约、以 $\zeta$ 为根，所以是 $\zeta$ 的极小多项式，$[\mathbb Q(\zeta):\mathbb Q]=p-1$。
    - 【依据】[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)；第 2、5 步。

∎ 参见 [G-46](hw08-diff.md#g-46)。

---

## <a id="p-s8"></a>(S8)
**题：**（补充题）(a) 证明 $x^4+1$ 在 $\mathbb Q$ 上不可约，并求 $[\mathbb Q(e^{\pi i/4}):\mathbb Q]$。(b) 证明 $x^4+1$ 在 $\mathbb Q(\sqrt2)$、$\mathbb Q(i)$、$\mathbb Q(\sqrt{-2})$ 上都可约（$\sqrt{-2}=\sqrt2\,i$）。(c) 证明 $x^4+4$ 在 $\mathbb Q$ 上可约。

**(a)**

1. <a id="p-s8-1"></a>$(x+1)^4+1=x^4+4x^3+6x^2+4x+2$：$2\nmid1$，$2\mid4,6,4,2$，$4\nmid2$。由 Eisenstein 判别法它不可约，所以 $x^4+1$ 不可约。
    - 【依据】直接计算；Eisenstein 判别法；[F-36(ii)](../foundations.md#f-36)。
2. <a id="p-s8-2"></a>$(e^{\pi i/4})^4=e^{\pi i}=-1$，所以 $e^{\pi i/4}$ 是 $x^4+1$ 的根；$x^4+1$ 首一不可约，是极小多项式，$[\mathbb Q(e^{\pi i/4}):\mathbb Q]=4$。
    - 【依据】§0（Euler 公式：$e^{\pi i}=\cos\pi+i\sin\pi=-1$）；[F-32(iv)](../foundations.md#f-32)；[F-33(iii)](../foundations.md#f-33)。

**(b)**

3. 在 $\mathbb Q(\sqrt2)$ 上：$(x^2+\sqrt2x+1)(x^2-\sqrt2x+1)=(x^2+1)^2-2x^2=x^4+1$。
    - 【依据】直接计算。
4. 在 $\mathbb Q(i)$ 上：$(x^2+i)(x^2-i)=x^4-i^2=x^4+1$。
    - 【依据】直接计算。
5. 在 $\mathbb Q(\sqrt{-2})$ 上（$(\sqrt{-2})^2=-2$）：$(x^2+\sqrt{-2}\,x-1)(x^2-\sqrt{-2}\,x-1)=(x^2-1)^2+2x^2=x^4+1$。
    - 【依据】直接计算。
6. 三个分解中的因子次数都是 2，系数分别在 $\mathbb Q(\sqrt2)$、$\mathbb Q(i)$、$\mathbb Q(\sqrt{-2})$ 中，所以 $x^4+1$ 在这三个域上都可约。
    - 【依据】不可约的定义；第 3–5 步。

**(c)**

7. $(x^2+2x+2)(x^2-2x+2)=(x^2+2)^2-4x^2=x^4+4$，两个因子的次数都是 2，所以 $x^4+4$ 在 $\mathbb Q$ 上可约。
    - 【依据】直接计算；不可约的定义。

**与 [G-47](hw08-diff.md#g-47) 对照**

8. <a id="p-s8-8"></a>$x^4+1=g_1(x^2)$，$g_1=x^2+1$；$x^4+4=g_2(x^2)$，$g_2=x^2+4$。$g_1$、$g_2$ 没有实根，所以在 $\mathbb Q$ 上不可约，分别是 $i$、$2i$ 的极小多项式。$(-1)^2g_1(0)=1$、$(-1)^2g_2(0)=4$ 都是平方，而 $x^4+1$ 不可约、$x^4+4$ 可约，所以 [G-47(ii)](hw08-diff.md#g-47) 的判别只是充分条件。
    - 【依据】§0（实数的平方非负）；[F-35(i)](../foundations.md#f-35)；[F-32(iv)](../foundations.md#f-32)；第 1、7 步；[G-47(ii)](hw08-diff.md#g-47)（只在 $(-1)^ng(0)$ 不是平方时给出结论）。

∎ 参见 [G-46](hw08-diff.md#g-46)、[G-47](hw08-diff.md#g-47)。

---

## <a id="p-s9"></a>(S9)
**题：**（补充题）设 $x$ 在 $K$ 上超越，$n\ge1$。证明 $[K(x):K(x^n)]=n$，且 $t^n-x^n$ 是 $x$ 在 $K(x^n)$ 上的极小多项式。由此说明 $K(x)/K$ 有无穷多个中间域。

1. <a id="p-s9-1"></a>$x^n$ 在 $K$ 上超越。
    - 【依据】[F-34(iv)](../foundations.md#f-34)（$h=t^n$，$\deg h=n\ge1$）。
2. <a id="p-s9-2"></a>$x^n\in K(x)$，所以 $K(x^n)(x)=K(x)$；$x$ 是 $t^n-x^n\in K(x^n)[t]$ 的根，所以 $[K(x):K(x^n)]\le n$。
    - 【依据】[F-30(iii)](../foundations.md#f-30)；[F-32(ii)](../foundations.md#f-32)、[F-33(iii)](../foundations.md#f-33)。
3. <a id="p-s9-3"></a>设 $\sum_{i=0}^{n-1}c_ix^i=0$，$c_i\in K(x^n)$。写 $c_i=a_i(x^n)/b_i(x^n)$，$a_i,b_i\in K[t]$，$b_i\neq0$，且 $b_i(x^n)\neq0$。
    - 【依据】[F-34(i)(ii)](../foundations.md#f-34)（对超越元 $x^n$）；第 1 步。
4. 两边乘以 $\prod_jb_j(x^n)$，得 $\sum_ih_i(x^n)x^i=0$，其中 $h_i=a_i\prod_{j\neq i}b_j\in K[t]$。
    - 【依据】直接计算。
5. <a id="p-s9-5"></a>令 $H(T)=\sum_{i=0}^{n-1}h_i(T^n)T^i\in K[T]$，则 $H(x)=0$，所以 $H=0$。
    - 【依据】代入保持运算；[F-34(i)](../foundations.md#f-34)（$x$ 超越）。
6. 写 $h_i=\sum_kd_{ik}t^k$，则 $H=\sum_{i,k}d_{ik}T^{nk+i}$。不同的 $(k,i)$（$0\le i<n$）给出不同的指数 $nk+i$，所以 $H$ 中 $T^{nk+i}$ 的系数就是 $d_{ik}$。由 $H=0$ 得一切 $d_{ik}=0$，即每个 $h_i=0$。
    - 【依据】系数比较；§0 初等数论（带余除法的唯一性）。
7. $h_i=a_i\prod_{j\neq i}b_j=0$ 且各 $b_j\neq0$，所以 $a_i=0$，$c_i=0$。故 $1,x,\dots,x^{n-1}$ 在 $K(x^n)$ 上线性无关，$[K(x):K(x^n)]\ge n$。
    - 【依据】$K[t]$ 无零因子；§0 线性代数（线性无关的向量个数不超过维数）。
8. <a id="p-s9-8"></a>结合第 2 步，$[K(x):K(x^n)]=n$；$t^n-x^n$ 首一、次数为 $n$、以 $x$ 为根，是 $x$ 在 $K(x^n)$ 上的极小多项式。
    - 【依据】第 2、7 步；[F-33(iii)](../foundations.md#f-33)；[F-32(v)](../foundations.md#f-32)。
9. <a id="p-s9-9"></a>对 $k\ge0$，$[K(x):K(x^{2^k})]=2^k$ 两两不同，所以 $K(x^{2^k})$（$k=0,1,2,\dots$）是 $K(x)/K$ 的两两不同的中间域，有无穷多个。
    - 【依据】第 8 步；[F-30(i)](../foundations.md#f-30)（$K\subseteq K(x^{2^k})\subseteq K(x)$）。

∎ 参见 [G-48(iv)](hw08-diff.md#g-48)。

---

## <a id="p-s10"></a>(S10)
**题：**（补充题）设 $F/K$ 是域扩张。(a) 若 $\alpha,\beta\in F$ 在 $K$ 上代数，证明 $\alpha\pm\beta$、$\alpha\beta$ 以及 $\alpha/\beta$（$\beta\neq0$）都在 $K$ 上代数；从而 $F$ 中在 $K$ 上代数的元素全体构成 $F$ 的子域。(b) 若 $u\in F$ 在 $K$ 上超越，$\alpha\in F$ 在 $K$ 上代数，证明 $u+\alpha$ 在 $K$ 上超越；$\alpha\neq0$ 时 $u\alpha$ 也在 $K$ 上超越。(c) 写出无穷多个两两不同的超越实数（可以引用 $\pi$ 是超越数）。

**(a)**

1. <a id="p-s10-1"></a>$\alpha,\beta$ 代数，所以 $[K(\alpha):K]=m$、$[K(\beta):K]=n$ 有限；由[补充题 S1](#p-s1)(a)，$[K(\alpha,\beta):K]\le mn$ 有限。
    - 【依据】[F-33(iv)](../foundations.md#f-33)；[补充题 S1](#p-s1)。
2. <a id="p-s10-2"></a>$\alpha\pm\beta$、$\alpha\beta$、$\alpha/\beta$（$\beta\neq0$）属于 $K(\alpha,\beta)$，所以都在 $K$ 上代数。
    - 【依据】[F-30(i)](../foundations.md#f-30)（子域对四则运算封闭）；[F-33(iv)](../foundations.md#f-33)（有限扩张中的元素都代数）。
3. 每个 $c\in K$ 是 $x-c$ 的根，所以代数；由第 2 步（取 $\alpha=1$ 得 $1/\beta$），代数元全体含 $K$，对加、减、乘及非零元求逆封闭，是 $F$ 的子域。
    - 【依据】子域的定义；第 2 步。

**(b)**

4. 若 $u+\alpha$ 在 $K$ 上代数，则 $u=(u+\alpha)-\alpha$ 代数，矛盾。所以 $u+\alpha$ 超越。
    - 【依据】第 2 步。
5. 若 $\alpha\neq0$ 且 $u\alpha$ 代数，则 $u=(u\alpha)/\alpha$ 代数，矛盾。所以 $u\alpha$ 超越。
    - 【依据】第 2 步。

**(c)**

6. $\pi$ 在 $\mathbb Q$ 上超越；$\sqrt n$（$n\ge1$）是 $x^2-n$ 的根，在 $\mathbb Q$ 上代数。由 (b)，$\pi+\sqrt n$ 超越，且是实数。
    - 【依据】Lindemann 定理；第 4 步；§0（正实数有正平方根；$\mathbb R$ 是域）。
7. $\sqrt1<\sqrt2<\sqrt3<\cdots$，所以 $\pi+\sqrt n$（$n\ge1$）两两不同，是无穷多个超越实数。
    - 【依据】正实数开平方保持大小顺序（若 $0<a<b$ 而 $\sqrt a\ge\sqrt b$，平方后得 $a\ge b$，矛盾）。

∎ 参见 [G-49](hw08-diff.md#g-49)。
