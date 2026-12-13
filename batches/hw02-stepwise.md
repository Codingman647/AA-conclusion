# 第二次作业 · 16 题逐步有据证明

> 每一步下面的【依据】说明这一步凭什么成立，被引用的内容都在括号里写出。
> 引用规则、基础事实 F-01~F-27 及其证明见 `foundations.md`（本批新增 F-26、F-27）。作为依据使用的库卡片的证明位置：本批新卡 G-35~G-38 与本批补丁见 `batches/hw02-diff.md`；其余卡片见各自所在的批次。
> 每题末尾的"参见"只指向引理库中的相关卡片，不作为推理依据。
> (S1)~(S5) 是补充题（经典题，非作业原题），专题分组见 `batches/hw02-diff.md` 开头。

---

## <a id="p-1"></a>(1)
**题：** 设 $a,b$ 是群 $G$ 中的两个元素。证明：$a$ 和 $a^{-1}$ 有相同的阶，$ab$ 和 $ba$ 有相同的阶。

**$a$ 与 $a^{-1}$**

1. 对任意正整数 $m$，$(a^{-1})^m=(a^m)^{-1}$。
    - 【依据】指数律（$a^{-m}=(a^{-1})^m=(a^m)^{-1}$）。
2. $(a^{-1})^m=e\iff a^m=e$。
    - 【依据】第 1 步；$y^{-1}=e\iff y=e$（两边取逆）。
3. $\operatorname{ord}a^{-1}=\operatorname{ord}a$（含阶无限的情形）。
    - 【依据】第 2 步：两者"使幂等于 $e$ 的正整数"构成同一个集合；集合非空时最小元相同，集合为空时两者的阶都无限（阶的定义）。

**$ab$ 与 $ba$**

4. $ba=a^{-1}(ab)a$。
    - 【依据】结合律：$a^{-1}(ab)a=(a^{-1}a)(ba)=ba$。
5. <a id="p-1-5"></a>$\operatorname{ord}(ba)=\operatorname{ord}(ab)$（含阶无限的情形）。
    - 【依据】第 4 步；[F-02](../foundations.md#f-02)（$\operatorname{ord}(gxg^{-1})=\operatorname{ord}x$，含阶无限的情形），取 $g=a^{-1}$、$x=ab$。

∎ 参见 [G-35](hw02-diff.md#g-35)。

---

## <a id="p-2"></a>(2)
**题：** 设 $H,K$ 是有限群 $G$ 的子群，且它们的阶互素。证明 $H\cap K=\{e_G\}$。

1. $H\cap K$ 既是 $H$ 的子群，也是 $K$ 的子群。
    - 【依据】子群之交是子群；$H\cap K\subseteq H$，$H\cap K\subseteq K$。
2. $\lvert H\cap K\rvert$ 同时整除 $\lvert H\rvert$ 与 $\lvert K\rvert$。
    - 【依据】Lagrange 定理（$G$ 有限，所以 $H$、$K$ 有限），分别在 $H$、$K$ 中使用。
3. $\lvert H\cap K\rvert=1$，即 $H\cap K=\{e_G\}$。
    - 【依据】第 2 步；$\gcd(\lvert H\rvert,\lvert K\rvert)=1$，公因数只能是 1；$e_G\in H\cap K$。

∎ 参见 [F-04](../foundations.md#f-04)（本题即 [F-04](../foundations.md#f-04)，SKIP）。

---

## <a id="p-3"></a>(3)
**题：** 证明：群 $G$ 没有非平凡子群当且仅当 $G$ 是一元群或素数阶循环群。（这里的平凡子群指 $\{e\}$ 与 $G$ 本身。）

**（⇐）**

1. 若 $G=\{e\}$，则 $G$ 的子群只有 $\{e\}=G$。
    - 【依据】子群含 $e$。
2. 若 $\lvert G\rvert=p$ 为素数，则任一子群 $H$ 的阶整除 $p$，只能是 $1$ 或 $p$，即 $H=\{e\}$ 或 $H=G$。
    - 【依据】Lagrange 定理；有限集的子集与它等大则相等。

**（⇒）** 设 $G$ 没有非平凡子群，且 $G\neq\{e\}$。

3. 取 $a\neq e$，则 $\langle a\rangle\neq\{e\}$，所以 $\langle a\rangle=G$，$G$ 是循环群。
    - 【依据】$a\in\langle a\rangle$；题设（子群只有 $\{e\}$ 与 $G$）。
4. $a$ 的阶有限。否则 $a^2\neq e$，$\langle a^2\rangle\neq\{e\}$；又 $a\notin\langle a^2\rangle$（若 $a=a^{2k}$，则 $a^{2k-1}=e$，而 $2k-1\neq0$），所以 $\langle a^2\rangle\neq G$。于是 $\langle a^2\rangle$ 是非平凡子群，与题设矛盾。
    - 【依据】阶无限时，对一切非零整数 $m$ 有 $a^m\neq e$（$m<0$ 时两边取逆）；消去律；$\langle a^2\rangle=\{a^{2k}:k\in\mathbb Z\}$。
5. <a id="p-3-5"></a>记 $n=\operatorname{ord}a$，则 $\lvert G\rvert=\lvert\langle a\rangle\rvert=n\ge2$。
    - 【依据】第 3、4 步；[F-01(ii)](../foundations.md#f-01)（$\lvert\langle a\rangle\rvert=\operatorname{ord}a$）；$a\neq e$。
6. <a id="p-3-6"></a>若 $n$ 不是素数，写 $n=st$，$1<s,t<n$。则 $(a^s)^t=a^n=e$；对 $0<j<t$ 有 $0<sj<n$，所以 $(a^s)^j=a^{sj}\neq e$。于是 $\operatorname{ord}(a^s)=t$，$\langle a^s\rangle$ 是 $t$ 阶子群，$1<t<n$，与题设矛盾。
    - 【依据】[F-01](../foundations.md#f-01)（$a^m=e\iff n\mid m$；$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）。
7. 所以 $n$ 是素数，$G$ 是素数阶循环群。
    - 【依据】第 5、6 步。

∎ 参见 [G-37](hw02-diff.md#g-37)。

---

## <a id="p-4"></a>(4)
**题：** 注意到 $1^3+2^3+\cdots+9^3=(1+2+\cdots+9)^2=2025$。设 $G=\langle g\rangle$ 是 2025 阶循环群。(a) 问 $G$ 共有几个 45 阶元素？(b) 问 $G$ 共有几个子群？(c) 问 $G$ 共有几个生成元？(d) 求由元素 $g^{520}$ 生成的子群的阶。

记 $n=2025$。

1. $n=45^2=3^4\cdot5^2$。
    - 【依据】直接计算（$45=3^2\cdot5$）。
2. <a id="p-4-2"></a>对任意整数 $k$，$\operatorname{ord}(g^k)=n/\gcd(k,n)$。
    - 【依据】[F-14](../foundations.md#f-14)（$k\mapsto g^k$ 是 $\mathbb Z_n\to G$ 的同构）；[F-15(i)](../foundations.md#f-15)（同构保持元素的阶）；[F-06](../foundations.md#f-06)（$\mathbb Z_n$ 中 $\operatorname{ord}b=n/\gcd(b,n)$）；$g^k=g^{k\bmod n}$（[F-01](../foundations.md#f-01)），且 $\gcd(k,n)=\gcd(k\bmod n,n)$（初等数论）。

**(a)**

3. $g^k$（$0\le k<n$）的阶为 45 $\iff\gcd(k,n)=n/45=45$。
    - 【依据】第 2 步。
4. <a id="p-4-4"></a>$\gcd(k,n)=45$ 要求 $45\mid k$。写 $k=45j$（$0\le j<45$），则 $\gcd(45j,45\cdot45)=45\gcd(j,45)$，所以条件等价于 $\gcd(j,45)=1$，这样的 $j$ 恰有 $\varphi(45)$ 个。
    - 【依据】初等数论（$\gcd(cx,cy)=c\gcd(x,y)$）；[F-27](../foundations.md#f-27) 的计数约定（$j$ 取 $0,\dots,44$）。
5. <a id="p-4-5"></a>$\varphi(45)=\varphi(9)\varphi(5)=6\cdot4=24$。所以 $G$ 有 24 个 45 阶元。
    - 【依据】[F-27](../foundations.md#f-27)（$\varphi(p^a)=p^{a-1}(p-1)$；互素时积性）。

**(b)**

6. $G$ 的每个子群 $H$ 都有限，且 $d=\lvert H\rvert$ 整除 $n$。
    - 【依据】Lagrange 定理。
7. <a id="p-4-7"></a>对 $d\mid n$：$(g^k)^d=e\iff n\mid kd\iff\frac nd\mid k$。所以 $X_d=\{x\in G:x^d=e\}=\{g^{(n/d)j}:j\in\mathbb Z\}=\langle g^{n/d}\rangle$；又 $\operatorname{ord}(g^{n/d})=n/\gcd(n/d,n)=d$，所以 $\lvert X_d\rvert=d$。
    - 【依据】[F-01](../foundations.md#f-01)（$x^m=e\iff\operatorname{ord}x\mid m$；$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；$n=\frac nd\cdot d$，两边约去 $d$；第 2 步；$G=\{g^k:k\in\mathbb Z\}$。
8. <a id="p-4-8"></a>若 $H$ 是 $d$ 阶子群，则 $H$ 的元素都满足 $x^d=e$，所以 $H\subseteq X_d$；两者都有 $d$ 个元素，故 $H=X_d=\langle g^{n/d}\rangle$。反之 $\langle g^{n/d}\rangle$ 确实是 $d$ 阶子群。
    - 【依据】[F-01(iii)](../foundations.md#f-01)（在 $H$ 中使用：元素的阶整除 $\lvert H\rvert=d$）与 [F-01(i)](../foundations.md#f-01)；第 7 步；有限集的子集与它等大则相等。
9. <a id="p-4-9"></a>所以 $G$ 的子群与 $n$ 的正因子一一对应，子群个数为 $\tau(2025)=(4+1)(2+1)=15$。
    - 【依据】第 6–8 步；[F-27](../foundations.md#f-27)（$\tau\big(\prod p_i^{a_i}\big)=\prod(a_i+1)$）；第 1 步。

**(c)**

10. <a id="p-4-10"></a>$g^k$ 生成 $G\iff\operatorname{ord}(g^k)=n\iff\gcd(k,n)=1$，所以生成元恰有 $\varphi(2025)=\varphi(81)\varphi(25)=54\cdot20=1080$ 个。
    - 【依据】[F-01(ii)](../foundations.md#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$，所以 $\langle x\rangle=G\iff\operatorname{ord}x=n$）；第 2 步；[F-27](../foundations.md#f-27)；第 1 步。

**(d)**

11. $520=2^3\cdot5\cdot13$，所以 $\gcd(520,2025)=5$。
    - 【依据】算术基本定理；第 1 步。
12. <a id="p-4-12"></a>$\lvert\langle g^{520}\rangle\rvert=\operatorname{ord}(g^{520})=2025/5=405$。
    - 【依据】[F-01(ii)](../foundations.md#f-01)；第 2、11 步。

∎ 参见 [G-36](hw02-diff.md#g-36)。

---

## <a id="p-5"></a>(5)
**题：** 试问无限群是否一定含无限阶元？无限群是否一定有无限多个子群？

**无限群不一定含无限阶元。**

1. 令 $\mu_\infty=\{z\in\mathbb C^*:\text{存在正整数 }n\text{ 使 }z^n=1\}$（全体单位根）。它是 $\mathbb C^*$ 的子群。
    - 【依据】$1\in\mu_\infty$；若 $z^m=1$、$w^n=1$，则 $(zw^{-1})^{mn}=(z^m)^n\big((w^n)^m\big)^{-1}=1$（$\mathbb C^*$ 交换；指数律）；子群判别法。
2. $\mu_\infty$ 的每个元素的阶都有限。
    - 【依据】$\mu_\infty$ 的定义；阶的定义。
3. 对正整数 $n$，令 $\zeta_n=e^{2\pi i/n}$，则 $\zeta_n\in\mu_\infty$，且 $\zeta_m=\zeta_n\iff m=n$。所以 $\mu_\infty$ 是无限群。
    - 【依据】§0 数系与复数（$\zeta_n^n=e^{2\pi i}=1$；$e^{i\alpha}e^{-i\beta}=e^{i(\alpha-\beta)}$；$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$）：$\zeta_m=\zeta_n\iff\frac1m-\frac1n\in\mathbb Z$，而 $\big\lvert\frac1m-\frac1n\big\rvert<1$，所以只能 $\frac1m=\frac1n$。
4. 所以 $\mu_\infty$ 是没有无限阶元的无限群。同类的例子还有 $\mathbb Q/\mathbb Z$ 与 $\bigoplus_{\mathbb N}\mathbb Z_2$。
    - 【依据】第 1–3 步。

**无限群一定有无限多个子群。** 设 $G$ 是无限群。

5. <a id="p-5-5"></a>若 $G$ 有无限阶元 $g$，则 $\psi:\mathbb Z\to\langle g\rangle$，$k\mapsto g^k$ 是同构，它把 $m\mathbb Z$ 映成 $\langle g^m\rangle$。
    - 【依据】[F-18(ii)](../foundations.md#f-18)（无限循环群同构于 $\mathbb Z$，同构为 $k\mapsto g^k$）。
6. $m\mathbb Z$（$m=1,2,\dots$）两两不同（$m$ 是 $m\mathbb Z$ 中最小的正数），所以 $\langle g^m\rangle$（$m\ge1$）两两不同，$G$ 有无限多个子群。
    - 【依据】第 5 步（同构是双射，把不同的子集映成不同的子集）。
7. <a id="p-5-7"></a>若 $G$ 的元素的阶都有限，则每个 $\langle x\rangle$ 都是有限集，且 $G=\bigcup_{x\in G}\langle x\rangle$。
    - 【依据】[F-01(ii)](../foundations.md#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；$x\in\langle x\rangle$。
8. 若此时 $G$ 只有有限个子群，则第 7 步的并中只有有限个不同的集合，每个都有限，于是 $G$ 有限，矛盾。所以 $G$ 有无限多个子群。
    - 【依据】有限个有限集之并是有限集。

∎ 参见 [G-37](hw02-diff.md#g-37)。

---

## <a id="p-6"></a>(6)
**题：** 设 $A$ 和 $B$ 是群 $G$ 的子群，且 $A$ 是正规子群。证明：(i) $A\cap B$ 是 $B$ 的正规子群；特别地，若 $A\subseteq B$，则 $A$ 是 $B$ 的正规子群。(ii) $AB$ 是 $G$ 的子群，且 $A$ 是 $AB$ 的正规子群。

**(i)**

1. $A\cap B$ 是 $B$ 的子群。
    - 【依据】子群之交是子群；$A\cap B\subseteq B$。
2. 任取 $b\in B$、$x\in A\cap B$：$bxb^{-1}\in A$，且 $bxb^{-1}\in B$。所以 $b(A\cap B)b^{-1}\subseteq A\cap B$。
    - 【依据】$A\trianglelefteq G$；$b,x\in B$，$B$ 对乘法与逆封闭。
3. $A\cap B\trianglelefteq B$。
    - 【依据】第 1、2 步；正规子群的定义（只验证包含即可）。
4. 若 $A\subseteq B$，则 $A\cap B=A$，所以 $A\trianglelefteq B$。
    - 【依据】第 3 步。

**(ii)**

5. <a id="p-6-5"></a>$AB=BA$，且 $AB\le G$。
    - 【依据】[F-16(i)](../foundations.md#f-16)（$N\trianglelefteq G$、$H\le G$ ⇒ $NH=HN\le G$），取 $N=A$、$H=B$。
6. $A\subseteq AB$，所以 $A$ 是 $AB$ 的子群。
    - 【依据】$a=ae$，$e\in B$；第 5 步。
7. 对任意 $g\in AB$，$gAg^{-1}=A$。所以 $A\trianglelefteq AB$。
    - 【依据】$AB\subseteq G$；$A\trianglelefteq G$；正规子群的定义。

∎ 参见 [G-38](hw02-diff.md#g-38)。

---

## <a id="p-7"></a>(7)
**题：** 设 $A$ 和 $B$ 是群 $G$ 的正规子群，证明：$A\cap B$ 和 $AB$ 是 $G$ 的正规子群。

1. $A\cap B\le G$。
    - 【依据】子群之交是子群。
2. 对 $g\in G$、$x\in A\cap B$：$gxg^{-1}\in A$ 且 $gxg^{-1}\in B$。所以 $g(A\cap B)g^{-1}\subseteq A\cap B$，$A\cap B\trianglelefteq G$。
    - 【依据】$A,B\trianglelefteq G$；正规子群的定义（只验证包含即可）。
3. <a id="p-7-3"></a>$AB\trianglelefteq G$。
    - 【依据】[F-16(ii)](../foundations.md#f-16)（$H,K\trianglelefteq G$ ⇒ $HK\trianglelefteq G$）。

∎ 参见 [G-38](hw02-diff.md#g-38)。

---

## <a id="p-8"></a>(8)
**题：** 设 $A$ 是群 $G$ 的子群。证明：(a) $C_G(A)\trianglelefteq N_G(A)$；(b) $A\trianglelefteq G\iff N_G(A)=G$。（$C_G(A)=\{g\in G:ga=ag,\ \forall a\in A\}$，$N_G(A)=\{g\in G:gAg^{-1}=A\}$。）

**(a)**

1. $C_G(A)$ 是子群：$e\in C_G(A)$；若 $g,h\in C_G(A)$，则对 $a\in A$ 有 $(gh)a=g(ah)=(ga)h=a(gh)$；由 $ga=ag$ 两边左乘、右乘 $g^{-1}$，得 $ag^{-1}=g^{-1}a$。
    - 【依据】中心化子的定义；结合律；子群的定义（含 $e$，对乘法与逆封闭）。
2. $C_G(A)\subseteq N_G(A)$：若 $g\in C_G(A)$，则对 $a\in A$ 有 $gag^{-1}=a$，所以 $gAg^{-1}=A$。
    - 【依据】正规化子的定义。
3. <a id="p-8-3"></a>$C_G(A)\le N_G(A)$。
    - 【依据】第 1、2 步；[F-09(i)](../foundations.md#f-09)（$N_G(A)$ 是子群）。
4. <a id="p-8-4"></a>任取 $n\in N_G(A)$、$c\in C_G(A)$、$a\in A$，令 $a'=n^{-1}an$，则 $a'\in A$。
    - 【依据】[F-09(i)](../foundations.md#f-09)（$N_G(A)$ 是子群，所以 $n^{-1}\in N_G(A)$，即 $n^{-1}An=A$）。
5. $(ncn^{-1})\,a\,(ncn^{-1})^{-1}=nc(n^{-1}an)c^{-1}n^{-1}=nca'c^{-1}n^{-1}=na'n^{-1}=a$。
    - 【依据】结合律；$(ncn^{-1})^{-1}=nc^{-1}n^{-1}$；$c$ 与 $a'$ 交换（第 4 步；$c\in C_G(A)$）。
6. 所以 $ncn^{-1}\in C_G(A)$，即 $nC_G(A)n^{-1}\subseteq C_G(A)$，从而 $C_G(A)\trianglelefteq N_G(A)$。
    - 【依据】第 5 步（$a\in A$ 任意）；第 3 步；正规子群的定义（只验证包含即可）。

**(b)**

7. <a id="p-8-7"></a>$A\trianglelefteq G\iff$ 对一切 $g\in G$ 有 $gAg^{-1}=A\iff N_G(A)=G$。
    - 【依据】[F-09(ii)](../foundations.md#f-09)（$H\trianglelefteq G\iff N_G(H)=G$）。

∎ 参见 [G-05](hw02-diff.md#patch-g-05)（v0.5 补丁：$C_G(A)$ 是 $N_G(A)\to\operatorname{Aut}(A)$ 的核）。

---

## <a id="p-9"></a>(9)
**题：** 设 $r$ 是正整数，$N$ 是群 $G$ 唯一的 $r$ 阶子群，证明 $N$ 一定是 $G$ 的正规子群。

1. <a id="p-9-1"></a>任取 $g\in G$，$gNg^{-1}$ 是 $G$ 的子群，且 $\lvert gNg^{-1}\rvert=\lvert N\rvert=r$。
    - 【依据】[F-02](../foundations.md#f-02)（共轭把子群映成同阶子群；对无限群 $G$ 同样成立）。
2. $gNg^{-1}=N$。
    - 【依据】第 1 步；$N$ 是唯一的 $r$ 阶子群。
3. $N\trianglelefteq G$。
    - 【依据】第 2 步（$g$ 任意）；正规子群的定义。

∎ 参见 [G-03](hw02-diff.md#patch-g-03)（v0.5 补丁：唯一性 ⇒ 特征 ⇒ 正规）。

---

## <a id="p-10"></a>(10)
**题：** 设 $f:G\to G'$ 是群同态。如果 $a\in G$ 是有限阶元素，证明 $f(a)\in G'$ 也是有限阶元素，且 $f(a)$ 的阶整除 $a$ 的阶。

记 $n=\operatorname{ord}a$。

1. <a id="p-10-1"></a>$f(a)^n=f(a^n)=f(e)=e'$。
    - 【依据】[F-26(i)](../foundations.md#f-26)（同态保持幂，$f(e)=e'$）。
2. <a id="p-10-2"></a>$f(a)$ 的阶有限，且整除 $n$。
    - 【依据】第 1 步（有正整数 $n$ 使 $f(a)^n=e'$）；[F-01(i)](../foundations.md#f-01)（$y^m=e\iff\operatorname{ord}y\mid m$）。

∎ 参见 [G-35](hw02-diff.md#g-35)。

---

## <a id="p-11"></a>(11)
**题：** 设 $N$ 是群 $G$ 的一个指数有限的正规子群。如果 $a\in G$ 是有限阶元素，且它的阶与商群 $G/N$ 的阶互素，证明 $a\in N$。

记 $m=\operatorname{ord}a$，$k=\lvert G/N\rvert=[G:N]$，$\gcd(m,k)=1$。

1. <a id="p-11-1"></a>$\operatorname{ord}(aN)\mid m$。
    - 【依据】[F-12](../foundations.md#f-12)（商群中 $\operatorname{ord}(xN)$ 整除 $\operatorname{ord}x$）。
2. <a id="p-11-2"></a>$\operatorname{ord}(aN)\mid k$。
    - 【依据】[F-01(iii)](../foundations.md#f-01)（有限群中元素的阶整除群的阶），在 $k$ 阶群 $G/N$ 中使用。
3. $\operatorname{ord}(aN)=1$，即 $aN=N$，所以 $a\in N$。
    - 【依据】第 1、2 步；$\gcd(m,k)=1$；陪集相等的判别（$aN=eN\iff a\in N$）。

∎ 参见 [G-20](hw06-diff.md#g-20)（本题即 [G-20](hw06-diff.md#g-20) 的主命题；v0.5 补丁）。

---

## <a id="p-s1"></a>(S1)
**题：**（补充题）证明：有限群中阶大于 2 的元素个数为偶数；由此推出：偶数阶群必有 2 阶元（不用 Cauchy 定理）。

设 $G$ 有限，$X=\{x\in G:\operatorname{ord}x>2\}$。

1. <a id="p-s1-1"></a>对 $x\in X$：$x^{-1}\in X$，且 $x^{-1}\neq x$。
    - 【依据】[题 (1)](#p-1)（$\operatorname{ord}x^{-1}=\operatorname{ord}x$）；$x^{-1}=x\iff x^2=e\iff\operatorname{ord}x\mid2$（[F-01(i)](../foundations.md#f-01)）。
2. 令 $\iota(x)=x^{-1}$，则 $\iota$ 是 $X$ 上的置换，且 $\iota^2=\mathrm{id}$。群 $\{\mathrm{id},\iota\}$ 作用于 $X$，$x$ 的轨道为 $\{x,x^{-1}\}$，恰有 2 个元素。
    - 【依据】$(x^{-1})^{-1}=x$；第 1 步；轨道的定义。
3. $\lvert X\rvert=2\times$（轨道个数），是偶数。
    - 【依据】轨道划分；第 2 步。
4. <a id="p-s1-4"></a>设 $\lvert G\rvert$ 为偶数。$G\setminus X=\{x\in G:x^2=e\}$ 有 $\lvert G\rvert-\lvert X\rvert$ 个元素，是偶数；它含 $e$，所以至少有 2 个元素，其中有 $x\neq e$ 满足 $x^2=e$，即 $\operatorname{ord}x=2$。
    - 【依据】第 3 步（$G$ 有限，可以做减法）；[F-01(i)](../foundations.md#f-01)（$x^2=e\iff\operatorname{ord}x\in\{1,2\}$）。

∎ 参见 [G-35](hw02-diff.md#g-35)。

---

## <a id="p-s2"></a>(S2)
**题：**（补充题）设 $a\in G$，$\operatorname{ord}a=mn$，$\gcd(m,n)=1$。证明：存在唯一的一对 $b,c\in G$，使 $a=bc=cb$，$\operatorname{ord}b=m$，$\operatorname{ord}c=n$；并且 $b,c$ 都是 $a$ 的幂。

1. 取整数 $u,v$ 使 $um+vn=1$，则 $\gcd(m,v)=\gcd(n,u)=1$。
    - 【依据】初等数论（Bézout）；$m$ 与 $v$ 的公因数整除 $um+vn=1$，$n$ 与 $u$ 同理。
2. 令 $b=a^{vn}$，$c=a^{um}$，则 $bc=cb=a^{vn+um}=a$。
    - 【依据】指数律。
3. <a id="p-s2-3"></a>$\operatorname{ord}b=\dfrac{mn}{\gcd(vn,mn)}=\dfrac{mn}{n\gcd(v,m)}=m$；同理 $\operatorname{ord}c=\dfrac{mn}{m\gcd(u,n)}=n$。
    - 【依据】[G-36(i)](hw02-diff.md#g-36)（$\operatorname{ord}x=N$ ⇒ $\operatorname{ord}x^k=N/\gcd(N,k)$，在 $\langle a\rangle$ 中使用）；初等数论（$\gcd(cx,cy)=c\gcd(x,y)$）；第 1 步。
4. <a id="p-s2-4"></a>唯一性：设 $a=b'c'=c'b'$，$\operatorname{ord}b'=m$，$\operatorname{ord}c'=n$。因为 $b',c'$ 交换，$a^{vn}=b'^{vn}c'^{vn}=b'^{vn}$。
    - 【依据】交换的元素满足 $(b'c')^k=b'^kc'^k$（$k\ge0$ 时对 $k$ 归纳；$k<0$ 时对 $b'^{-1}$、$c'^{-1}$ 用同一等式）；$c'^n=e$（[F-01(i)](../foundations.md#f-01)）。
5. $b'^{vn}=b'^{1-um}=b'(b'^m)^{-u}=b'$，所以 $b'=a^{vn}=b$；同理 $c'=a^{um}=c$。
    - 【依据】第 1 步（$vn=1-um$）；指数律；$b'^m=e$。

∎ 参见 [G-09](hw02-diff.md#patch-g-09)（v0.5 补丁）。

---

## <a id="p-s3"></a>(S3)
**题：**（补充题）设 $G$ 是 $n$ 阶群，且对 $n$ 的每个正因子 $d$，$G$ 至多有一个 $d$ 阶子群。证明 $G$ 是循环群。

记 $\psi(d)$ 为 $G$ 中 $d$ 阶元的个数。

1. <a id="p-s3-1"></a>若 $\psi(d)\ge1$，取 $d$ 阶元 $x$，则 $\langle x\rangle$ 是 $d$ 阶子群；任一 $d$ 阶元 $y$ 生成的 $\langle y\rangle$ 也是 $d$ 阶子群，所以 $\langle y\rangle=\langle x\rangle$，$y\in\langle x\rangle$。
    - 【依据】[F-01(ii)](../foundations.md#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；题设（至多一个 $d$ 阶子群）。
2. <a id="p-s3-2"></a>$\langle x\rangle$ 中的 $d$ 阶元恰有 $\varphi(d)$ 个。所以 $\psi(d)\in\{0,\varphi(d)\}$，总有 $\psi(d)\le\varphi(d)$。
    - 【依据】第 1 步；[G-36(iii)](hw02-diff.md#g-36)（$d$ 阶循环群中 $d$ 阶元，即生成元，恰有 $\varphi(d)$ 个）。
3. <a id="p-s3-3"></a>$\sum_{d\mid n}\psi(d)=n$。
    - 【依据】[F-01(iii)](../foundations.md#f-01)（每个元素的阶有限且整除 $n$）；按阶分类计数。
4. <a id="p-s3-4"></a>$\sum_{d\mid n}\varphi(d)=n$。
    - 【依据】[G-36(iii)](hw02-diff.md#g-36)（在 $n$ 阶循环群中按阶计数，得 $\sum_{d\mid n}\varphi(d)=n$）。
5. <a id="p-s3-5"></a>对每个 $d\mid n$ 有 $\psi(d)=\varphi(d)$。特别地 $\psi(n)=\varphi(n)\ge1$，$G$ 有 $n$ 阶元 $x$，$G=\langle x\rangle$ 是循环群。
    - 【依据】第 2–4 步（每一项 $\psi(d)\le\varphi(d)$，而两个总和相等）；$\gcd(1,n)=1$；[F-01(ii)](../foundations.md#f-01)。

∎ 参见 [G-12](hw02-diff.md#patch-g-12)（v0.5 补丁）、[G-36](hw02-diff.md#g-36)。

---

## <a id="p-s4"></a>(S4)
**题：**（补充题）证明：群 $G$ 不能是两个真子群的并；并举例说明 $G$ 可以是三个真子群的并。

1. 设 $H,K$ 是 $G$ 的真子群，反设 $G=H\cup K$。若 $H\subseteq K$，则 $G=K$，矛盾；所以有 $h\in H\setminus K$。同理有 $k\in K\setminus H$。
    - 【依据】真子群的定义。
2. 若 $hk\in H$，则 $k=h^{-1}(hk)\in H$，矛盾；若 $hk\in K$，则 $h=(hk)k^{-1}\in K$，矛盾。所以 $hk\notin H\cup K=G$，矛盾。故 $G\neq H\cup K$。
    - 【依据】子群对乘法与逆封闭。
3. <a id="p-s4-3"></a>例：$V_4=\mathbb Z_2\times\mathbb Z_2$ 的三个非零元 $(1,0)$、$(0,1)$、$(1,1)$ 的阶都是 2。它们生成的三个 2 阶子群都是真子群，并起来是整个 $V_4$。
    - 【依据】外直积的定义（逐分量运算，$2(x,y)=(0,0)$）；[F-01(ii)](../foundations.md#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；每个元素属于它生成的子群。

∎ 参见 [G-30](hw02-diff.md#patch-g-30)（v0.5 补丁）。

---

## <a id="p-s5"></a>(S5)
**题：**（补充题）设 $N\trianglelefteq G$，$[G:N]=n$ 有限。证明：对一切 $g\in G$ 有 $g^n\in N$。并举例说明 $N$ 不正规时结论可能不成立。

1. <a id="p-s5-1"></a>$G/N$ 是 $n$ 阶群，所以 $(gN)^n=N$。
    - 【依据】[F-01(iii)](../foundations.md#f-01)（有限群中元素的阶整除群的阶）与 [F-01(i)](../foundations.md#f-01)，在 $G/N$ 中使用。
2. $(gN)^n=g^nN$，所以 $g^nN=N$，$g^n\in N$。
    - 【依据】商群运算 $(xN)(yN)=xyN$（对 $n$ 归纳）；陪集相等的判别。
3. 反例：$G=S_3$，$H=\langle(12)\rangle=\{e,(12)\}$，$[G:H]=3$；取 $g=(13)$，则 $g^3=g\notin H$。
    - 【依据】Lagrange（$6/2=3$）；$(13)^2=e$；$(13)\neq e,(12)$。

∎ 参见 [G-20](hw02-diff.md#patch-g-20)（v0.5 补丁）。
