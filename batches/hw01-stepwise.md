# 第一次作业 · 17 题逐步有据证明

> 每一步下面的【依据】说明这一步凭什么成立，被引用的内容都在括号里写出。
> 引用规则、基础事实 F-01~F-45 及其证明见 `foundations.md`。本批不新增 F；§0 新增"集合、映射与幺半群"一项（映射、有限集计数、选择公理、半群与幺半群），并在初等数论、线性代数、数系中补充本批用到的事实（剩余类、秩–零度定理、$GL_n$ 与 $SL_n$、$\exp$ 与 $\ln$、$\sqrt2\notin\mathbb Q$ 等）。作为依据使用的库卡片的证明位置：本批新卡 G-59~G-64 与本批补丁见 `batches/hw01-diff.md`；其余卡片见各自所在的批次。
> 本批的输入带有详细解答：原题 (1)~(10) 的证明以所给解答为底稿，改写成逐步有据的格式并逐步核对（未发现数学错误）；题面据解答还原，原题第 (4)、(8) 题的小问改用字母 (a)(b)… 编号。
> 幺半群约定（`conventions.md` C.12）：$(\mathbb Z_n,\cdot)$ 作为幺半群时，可逆元群 $U(\mathbb Z_n)$ 对一切 $n\ge1$ 都有定义，$U(\mathbb Z_1)$ 是平凡群；按环论谈"单位"时仍遵守 C.11。
> 每题末尾的"参见"只指向引理库中的相关卡片，不作为推理依据。
> (S1)~(S7) 是补充题（经典题，非作业原题），专题分组见 `batches/hw01-diff.md` 开头。

---

## <a id="p-1"></a>(1)
**题：** 设 $f:A\to B$，$g:B\to C$ 是映射。证明：(a) 若 $f,g$ 都是单射，则 $g\circ f$ 是单射；(b) 若 $f,g$ 都是满射，则 $g\circ f$ 是满射；(c) 若 $g\circ f$ 是单射，则 $f$ 是单射；(d) 若 $g\circ f$ 是满射，则 $g$ 是满射。

**(a)**

1. 任取 $a_1,a_2\in A$，设 $(g\circ f)(a_1)=(g\circ f)(a_2)$，即 $g(f(a_1))=g(f(a_2))$。
    - 【依据】复合的定义（$(g\circ f)(a)=g(f(a))$）。
2. $f(a_1)=f(a_2)$。
    - 【依据】第 1 步；$g$ 是单射。
3. $a_1=a_2$，所以 $g\circ f$ 是单射。
    - 【依据】第 2 步；$f$ 是单射；单射的定义。

**(b)**

4. 任取 $c\in C$。有 $b\in B$ 使 $g(b)=c$；对这个 $b$，又有 $a\in A$ 使 $f(a)=b$。
    - 【依据】$g$ 是满射；$f$ 是满射。
5. $(g\circ f)(a)=g(f(a))=g(b)=c$。$c$ 任意，所以 $g\circ f$ 是满射。
    - 【依据】复合的定义；第 4 步；满射的定义。

**(c)**

6. 任取 $a_1,a_2\in A$，设 $f(a_1)=f(a_2)$。用 $g$ 作用于两边，得 $(g\circ f)(a_1)=(g\circ f)(a_2)$。
    - 【依据】$g$ 是映射（相等的元素有相等的像）；复合的定义。
7. $a_1=a_2$，所以 $f$ 是单射。
    - 【依据】第 6 步；$g\circ f$ 是单射。

**(d)**

8. 任取 $c\in C$。有 $a\in A$ 使 $g(f(a))=c$。
    - 【依据】$g\circ f$ 是满射；复合的定义。
9. 令 $b=f(a)\in B$，则 $g(b)=c$。$c$ 任意，所以 $g$ 是满射。
    - 【依据】第 8 步；满射的定义。

∎ 参见 [G-59](hw01-diff.md#g-59)。

---

## <a id="p-2"></a>(2)
**题：** 设 $V$ 是数域 $k$ 上的有限维线性空间，$\mathcal A:V\to V$ 是线性变换。证明：$\mathcal A$ 是单射 $\iff$ $\mathcal A$ 是满射 $\iff$ $\mathcal A$ 是双射。

记 $d=\dim V<\infty$。

1. $\mathcal A$ 是单射 $\iff\ker\mathcal A=\{0\}$。
    - 【依据】§0 线性代数（线性映射是加法群同态，同态单射 $\iff$ 核平凡）。直接看：若 $\mathcal A$ 单，则 $\mathcal A(v)=0=\mathcal A(0)$ 推出 $v=0$；若 $\ker\mathcal A=\{0\}$，则 $\mathcal A(u)=\mathcal A(v)\Rightarrow\mathcal A(u-v)=0\Rightarrow u=v$。
2. $\ker\mathcal A=\{0\}\iff\dim\ker\mathcal A=0$。
    - 【依据】维数的定义（零空间的基是空集；维数为 0 的空间没有非零向量）。
3. $\dim\ker\mathcal A=0\iff\dim\operatorname{Im}\mathcal A=d$。
    - 【依据】§0 线性代数（秩–零度定理：$\dim\ker\mathcal A+\dim\operatorname{Im}\mathcal A=d$）。
4. $\dim\operatorname{Im}\mathcal A=d\iff\operatorname{Im}\mathcal A=V$。
    - 【依据】§0 线性代数（$\operatorname{Im}\mathcal A$ 是 $V$ 的子空间；有限维空间的子空间维数等于全空间的维数时二者相等）；反方向显然。
5. $\operatorname{Im}\mathcal A=V\iff\mathcal A$ 是满射。
    - 【依据】满射的定义。
6. 由第 1~5 步，$\mathcal A$ 单 $\iff$ $\mathcal A$ 满；双射就是既单又满，所以三者等价。$d=0$ 时 $V=\{0\}$，以上各步照样成立。
    - 【依据】第 1~5 步；双射的定义。

∎ 参见 [G-60](hw01-diff.md#g-60)。

---

## <a id="p-3"></a>(3)
**题：** 设 $A$ 是有限集，$f:A\to A$ 是映射。证明：$f$ 是单射 $\iff$ $f$ 是满射 $\iff$ $f$ 是双射。

记 $m=\lvert A\rvert$。

1. $m=0$ 时 $A=\varnothing$，唯一的映射是空映射，它既单又满，结论成立。下设 $m\ge1$。
    - 【依据】§0 集合与映射（空集到自身恰有一个映射，它是单射）；空映射的像是 $\varnothing=A$。

**单射 ⇒ 满射**

2. 若 $f$ 是单射，则 $\lvert f(A)\rvert=\lvert A\rvert=m$。
    - 【依据】§0 有限集计数（$f$ 单射时 $\lvert f(S)\rvert=\lvert S\rvert$）。
3. $f(A)\subseteq A$ 且二者元素个数相同，所以 $f(A)=A$，$f$ 是满射。
    - 【依据】§0 有限集计数（有限集的子集与它元素个数相同时二者相等）；满射的定义。

**满射 ⇒ 单射**

4. 设 $f$ 是满射但不是单射，则有 $a\neq b$ 使 $f(a)=f(b)$。于是 $f(A)=f(A\setminus\{b\})$。
    - 【依据】单射的定义（取否定）；$b$ 的像 $f(b)=f(a)$ 仍由 $a\in A\setminus\{b\}$ 给出，去掉 $b$ 不减少像集。
5. $\lvert f(A)\rvert=\lvert f(A\setminus\{b\})\rvert\le\lvert A\setminus\{b\}\rvert=m-1<m$；但 $f$ 满射给出 $\lvert f(A)\rvert=\lvert A\rvert=m$，矛盾。所以 $f$ 是单射。
    - 【依据】第 4 步；§0 有限集计数（$\lvert f(S)\rvert\le\lvert S\rvert$）；满射的定义。
6. 三者等价。
    - 【依据】第 2~5 步；双射的定义。

∎ 参见 [G-60](hw01-diff.md#g-60)。

---

## <a id="p-4"></a>(4)
**题：** 固定正整数 $n$，$\mathbb Z_n=\{[a]:a\in\mathbb Z\}$，其中 $[a]$ 是 $a$ 模 $n$ 的剩余类。在 $\mathbb Z_n$ 上定义 $[a][b]=[ab]$。证明：(a) 这个乘法是良定的；(b) 它满足结合律与交换律；(c) $[1]$ 是单位元，从而 $(\mathbb Z_n,\cdot)$ 是含幺交换半群；(d) $[a]$ 可逆当且仅当 $\gcd(a,n)=1$；(e) $\mathbb Z_n$ 的全体可逆元 $U(\mathbb Z_n)$ 在乘法下构成交换群，且 $U(\mathbb Z_n)=\{[a]:1\le a<n,\ \gcd(a,n)=1\}$，$\lvert U(\mathbb Z_n)\rvert=\varphi(n)$。（原题的代表范围写作 $1\le a<n$；$n=1$ 的情形见 (e) 末尾。）

**(a) 良定**

1. 设 $[a]=[a']$，$[b]=[b']$，则 $n\mid a-a'$，$n\mid b-b'$。
    - 【依据】§0 初等数论（$[a]=[b]\iff n\mid a-b$）。
2. $ab-a'b'=(a-a')b+a'(b-b')$，右边两项都被 $n$ 整除，所以 $n\mid ab-a'b'$，$[ab]=[a'b']$。乘积不依赖代表元的选取；又 $ab\in\mathbb Z$，所以乘积仍在 $\mathbb Z_n$ 中。
    - 【依据】直接计算；整除对整系数线性组合封闭；§0 初等数论。

**(b) 结合律与交换律**

3. $([a][b])[c]=[ab][c]=[(ab)c]=[a(bc)]=[a][bc]=[a]([b][c])$；$[a][b]=[ab]=[ba]=[b][a]$。
    - 【依据】乘法的定义（第 2 步保证良定）；整数乘法的结合律与交换律。

**(c) 单位元**

4. $[1][a]=[a]=[a][1]$，所以 $[1]$ 是单位元，$(\mathbb Z_n,\cdot)$ 是含幺交换半群（交换幺半群）。
    - 【依据】乘法的定义；第 3 步；§0 幺半群的定义。

**(d) 可逆元判别**

5. （⇒）若 $[a]$ 可逆，则有 $b\in\mathbb Z$ 使 $[a][b]=[1]$，即 $n\mid ab-1$，所以有 $q\in\mathbb Z$ 使 $ab-qn=1$。
    - 【依据】可逆元的定义；乘法的定义；§0 初等数论。
6. $a$ 与 $n$ 的任一公因数都整除 $ab-qn=1$，所以 $\gcd(a,n)=1$。
    - 【依据】第 5 步；§0 初等数论（$a$ 与 $n$ 的公因数整除 $au+nv$）。
7. （⇐）若 $\gcd(a,n)=1$，则有 $u,v\in\mathbb Z$ 使 $au+nv=1$。于是 $[a][u]=[au]=[1-nv]=[1]$，又 $[u][a]=[a][u]$，所以 $[a]$ 可逆，$[a]^{-1}=[u]$。
    - 【依据】Bézout；§0 初等数论（$n\mid(1-nv)-1$）；第 3 步（交换律）。
8. 求逆：用扩展 Euclid 算法求出 $au+nv=1$ 中的 $u$，即得 $[a]^{-1}=[u]$。例：模 7 时 $3\cdot5-7\cdot2=1$，所以 $[3]^{-1}=[5]$。
    - 【依据】§0 初等数论（扩展 Euclid 算法给出 Bézout 系数）；第 7 步；直接计算。

**(e) 可逆元构成群**

9. $[1][1]=[1]$，所以 $[1]\in U(\mathbb Z_n)$，$U(\mathbb Z_n)$ 非空且含单位元。
    - 【依据】第 4 步；可逆元的定义。
10. 若 $x,y\in U(\mathbb Z_n)$，则 $(xy)(y^{-1}x^{-1})=x(yy^{-1})x^{-1}=[1]$，同样 $(y^{-1}x^{-1})(xy)=[1]$。所以 $xy\in U(\mathbb Z_n)$，$(xy)^{-1}=y^{-1}x^{-1}$。
    - 【依据】结合律（第 3 步）；单位元（第 4 步）；可逆元的定义。
11. 若 $x\in U(\mathbb Z_n)$，则 $xx^{-1}=x^{-1}x=[1]$ 说明 $x^{-1}$ 也可逆，其逆为 $x$，所以 $x^{-1}\in U(\mathbb Z_n)$。
    - 【依据】可逆元的定义（条件关于 $x$ 与 $x^{-1}$ 对称）。
12. $U(\mathbb Z_n)$ 在乘法下是群，而且是交换群。
    - 【依据】第 9~11 步；结合律与交换律从 $\mathbb Z_n$ 继承（第 3 步）；群的定义。
13. 设 $n\ge2$。每个剩余类恰有一个代表 $a\in\{0,1,\dots,n-1\}$；$\gcd(0,n)=n\neq1$，所以 $[0]$ 不可逆。由第 5~7 步，$U(\mathbb Z_n)=\{[a]:1\le a<n,\ \gcd(a,n)=1\}$。
    - 【依据】§0 初等数论（每个剩余类恰含 $0,\dots,n-1$ 中的一个代表）；第 6、7 步（判别法对任一代表都成立）。
14. <a id="p-4-14"></a>$\lvert U(\mathbb Z_n)\rvert=\#\{1\le a<n:\gcd(a,n)=1\}=\varphi(n)$。
    - 【依据】第 13 步（不同的代表给出不同的剩余类）；[F-27](../foundations.md#f-27)（$\varphi(n)=\#\{1\le k\le n:\gcd(k,n)=1\}$；$n\ge2$ 时 $\gcd(n,n)=n\neq1$，$k=n$ 不计入）。

**$n=1$ 的说明**

15. <a id="p-4-15"></a>$n=1$ 时所有整数模 1 同余，$\mathbb Z_1=\{[0]\}=\{[1]\}$。唯一的元素是单位元，并以自身为逆，所以在幺半群 $(\mathbb Z_1,\cdot)$ 中 $U(\mathbb Z_1)=\{[0]\}$，$\lvert U(\mathbb Z_1)\rvert=1=\varphi(1)$。第 1~12 步对 $n=1$ 都成立；只有原题的代表范围 $1\le a<n$ 此时为空，所以第 13 步的写法要求 $n\ge2$。若要对一切 $n\ge1$ 统一表述，写成 $U(\mathbb Z_n)=\{[a]:1\le a\le n,\ \gcd(a,n)=1\}$（$n\ge2$ 时 $a=n$ 不满足条件，两种写法一致）。
    - 【依据】§0 初等数论（$1\mid a-b$）；第 4 步；[F-27](../foundations.md#f-27)（$\varphi(1)=1$）；`conventions.md` C.12（幺半群语境下 $U(\mathbb Z_1)$ 是平凡群；按环论谈"单位"时 $\mathbb Z_1$ 是零环，按 C.11 不讨论单位）。

∎ 参见 [G-61](hw01-diff.md#g-61)、[G-57](hw01-diff.md#patch-g-57)（v0.9 补丁）。

---

## <a id="p-5"></a>(5)
**题：** 证明 $(\mathbb R,+)\cong(\mathbb R^+,\cdot)$，其中 $\mathbb R^+=\{x\in\mathbb R:x>0\}$。

1. 令 $F:\mathbb R\to\mathbb R^+$，$F(x)=\exp x$。由于 $\exp x>0$，$F$ 确实取值于 $\mathbb R^+$。
    - 【依据】§0 数系（$\exp:\mathbb R\to\mathbb R_{>0}$）。
2. 对任意 $x,y\in\mathbb R$，$F(x+y)=\exp(x+y)=\exp x\exp y=F(x)F(y)$，所以 $F$ 是群同态。
    - 【依据】§0 数系（$\exp(x+y)=\exp x\exp y$）；同态的定义。
3. 若 $F(x)=F(y)$，则 $x=y$：否则不妨 $x<y$，由严格递增得 $\exp x<\exp y$，矛盾。所以 $F$ 是单射。
    - 【依据】§0 数系（$\exp$ 严格递增）。
4. 任取 $t>0$，令 $x=\ln t\in\mathbb R$，则 $F(x)=t$。所以 $F$ 是满射。
    - 【依据】§0 数系（$\ln$ 是 $\exp$ 的逆映射）。
5. <a id="p-5-5"></a>$F$ 是同构，逆映射为 $t\mapsto\ln t$。加法单位元 $0$ 对应乘法单位元 $1$，$-x$ 对应 $\exp(x)^{-1}$。
    - 【依据】第 2~4 步；同构的定义；[F-26(i)](../foundations.md#f-26)（同态把单位元映为单位元，把逆元映为逆元）。

∎ 参见 [G-62](hw01-diff.md#g-62)。

---

## <a id="p-6"></a>(6)
**题：** 设 $G$ 是群，$f:G\to G$，$f(a)=a^{-1}$。证明：$f$ 是同态当且仅当 $G$ 是交换群；并说明此时 $f$ 是同构。

1. 对任意 $a,b\in G$，$(ab)^{-1}=b^{-1}a^{-1}$。
    - 【依据】$(ab)(b^{-1}a^{-1})=a(bb^{-1})a^{-1}=e=(b^{-1}a^{-1})(ab)$（结合律）；逆元唯一。

**（⇒）**

2. 若 $f$ 是同态，则对任意 $a,b\in G$，$b^{-1}a^{-1}=(ab)^{-1}=f(ab)=f(a)f(b)=a^{-1}b^{-1}$。
    - 【依据】第 1 步；同态的定义。
3. 对两端取逆：$ab=(b^{-1}a^{-1})^{-1}=(a^{-1}b^{-1})^{-1}=ba$。$a,b$ 任意，所以 $G$ 是交换群。
    - 【依据】第 1 步（用于 $b^{-1},a^{-1}$ 与 $a^{-1},b^{-1}$）；$(x^{-1})^{-1}=x$。

**（⇐）**

4. 若 $G$ 交换，则 $f(ab)=(ab)^{-1}=b^{-1}a^{-1}=a^{-1}b^{-1}=f(a)f(b)$，所以 $f$ 是同态。
    - 【依据】第 1 步；交换律。

**同构**

5. 对任意 $a\in G$，$f(f(a))=(a^{-1})^{-1}=a$，即 $f\circ f=\mathrm{id}_G$。所以 $f$ 在任意群上都是双射，且 $f^{-1}=f$。
    - 【依据】$(a^{-1})^{-1}=a$；[题 (1)(c)](#p-1)（$f\circ f$ 单 ⇒ $f$ 单）；[题 (1)(d)](#p-1)（$f\circ f$ 满 ⇒ $f$ 满）。
6. $G$ 交换时 $f$ 是双射同态，即 $G$ 的自同构。
    - 【依据】第 4、5 步；同构的定义。

∎ 参见 [G-63](hw01-diff.md#g-63)。

---

## <a id="p-7"></a>(7)
**题：** 确定 $\operatorname{Aut}(\mathbb Z,+)$ 与 $\operatorname{Aut}(\mathbb Q,+)$ 中所有元素的形式。

**$\operatorname{Aut}(\mathbb Z,+)$**

1. <a id="p-7-1"></a>设 $f\in\operatorname{Aut}(\mathbb Z,+)$，记 $m=f(1)$。则对一切 $r\in\mathbb Z$，$f(r)=rm$。
    - 【依据】[F-26(i)](../foundations.md#f-26)（$f(x^k)=f(x)^k$ 对一切整数 $k$ 成立；加法记号下即 $f(r\cdot1)=r\,f(1)$）。
2. $f$ 是满射，所以有 $r\in\mathbb Z$ 使 $rm=1$；$\mathbb Z$ 的单位只有 $\pm1$，所以 $m=\pm1$。
    - 【依据】第 1 步；§0 数系（$\mathbb Z$ 是整环，单位只有 $\pm1$）。
3. 反过来，$f_+(r)=r$ 与 $f_-(r)=-r$ 都保持加法，且 $f_\pm\circ f_\pm=\mathrm{id}_\mathbb Z$，所以都是双射，都是自同构。因此 $\operatorname{Aut}(\mathbb Z,+)=\{f_+,f_-\}$，$f_\pm(r)=\pm r$。
    - 【依据】直接计算（$-(r+s)=(-r)+(-s)$）；[题 (1)(c)(d)](#p-1)（$f\circ f=\mathrm{id}$ 推出 $f$ 单且满）；第 1、2 步。
4. 在复合下 $f_-\circ f_-=f_+$，$f_+$ 是单位元，所以 $f_+\mapsto0$、$f_-\mapsto1$ 是同构 $\operatorname{Aut}(\mathbb Z,+)\cong\mathbb Z_2=C_2$。
    - 【依据】第 3 步；直接验证两个群的乘法表相同。

**$\operatorname{Aut}(\mathbb Q,+)$**

5. <a id="p-7-5"></a>设 $f\in\operatorname{Aut}(\mathbb Q,+)$，记 $c=f(1)\in\mathbb Q$。对一切 $p\in\mathbb Z$，$f(p)=pc$。
    - 【依据】[F-26(i)](../foundations.md#f-26)（同第 1 步）。
6. <a id="p-7-6"></a>任取 $x\in\mathbb Q$，写成 $x=p/q$（$p\in\mathbb Z$，$q\in\mathbb Z_{>0}$）。由 $qx=p$，得 $q\,f(x)=f(qx)=f(p)=pc$，这里 $q\,f(x)$ 指 $q$ 个 $f(x)$ 相加。
    - 【依据】§0 数系（有理数可写成 $p/q$）；[F-26(i)](../foundations.md#f-26)（$f(qx)=q\,f(x)$）；第 5 步。
7. 在 $\mathbb Q$ 中两边除以 $q\neq0$，得 $f(x)=\frac pq\,c=cx$。所以自同构由 $c=f(1)$ 完全决定。
    - 【依据】第 6 步；$\mathbb Q$ 是域。
8. <a id="p-7-8"></a>$c\neq0$：否则 $f(1)=0=f(0)$，与 $f$ 单射、$1\neq0$ 矛盾。
    - 【依据】[F-26(i)](../foundations.md#f-26)（$f(0)=0$）；$f$ 是单射。
9. 反过来，任取 $c\in\mathbb Q\setminus\{0\}$，令 $f_c(x)=cx$。则 $f_c(x+y)=cx+cy=f_c(x)+f_c(y)$，且 $f_{1/c}\circ f_c=f_c\circ f_{1/c}=\mathrm{id}_\mathbb Q$，所以 $f_c$ 是自同构。因此 $\operatorname{Aut}(\mathbb Q,+)=\{f_c:x\mapsto cx\mid c\in\mathbb Q\setminus\{0\}\}$。
    - 【依据】分配律；[题 (1)(c)(d)](#p-1)（有左逆与右逆的映射既单又满）；第 5~8 步。
10. $f_c\circ f_d=f_{cd}$，且 $c\mapsto f_c$ 是双射（单射：$f_c(1)=c$；满射：第 7~9 步），所以 $c\mapsto f_c$ 是同构 $(\mathbb Q^\times,\cdot)\cong\operatorname{Aut}(\mathbb Q,+)$，$\mathbb Q^\times=\mathbb Q\setminus\{0\}$。
    - 【依据】直接计算（$c(dx)=(cd)x$）；第 9 步；同构的定义。

注：这里讨论的是加法群的自同构，只要求保持加法，不要求保持乘法，所以不要求 $f(1)=1$；保持乘法的（环）自同构只有 $f_1=\mathrm{id}$。

∎ 参见 [G-50](hw01-diff.md#patch-g-50)（v0.9 补丁）、[G-41](hw03-diff.md#g-41)。

---

## <a id="p-8"></a>(8)
**题：** 设 $A,B$ 是群 $G$ 的子群，$AB=\{ab:a\in A,\ b\in B\}$。证明：(a) $A\cap B$ 是 $G$ 的子群；(b) $A\cup B$ 是 $G$ 的子群当且仅当 $A\subseteq B$ 或 $B\subseteq A$；(c) $AB$ 是 $G$ 的子群当且仅当 $AB=BA$。（原题三个小问的编号重复，这里依次记为 (a)(b)(c)。）

**(a)**

1. $e\in A$ 且 $e\in B$，所以 $A\cap B\neq\varnothing$。
    - 【依据】子群含单位元。
2. 任取 $x,y\in A\cap B$。$x,y$ 同时属于 $A$ 和 $B$，所以 $xy^{-1}\in A$ 且 $xy^{-1}\in B$，即 $xy^{-1}\in A\cap B$。所以 $A\cap B\le G$。
    - 【依据】$A,B$ 是子群；子群判别法（非空且对 $xy^{-1}$ 封闭）。

**(b)**

3. （⇐）若 $A\subseteq B$，则 $A\cup B=B$ 是子群；若 $B\subseteq A$，则 $A\cup B=A$ 是子群。
    - 【依据】集合运算。
4. （⇒）设 $A\cup B\le G$，且两个包含关系都不成立。取 $a\in A\setminus B$、$b\in B\setminus A$，则 $ab\in A\cup B$。
    - 【依据】$A\cup B$ 对乘法封闭。
5. 若 $ab\in A$，则 $b=a^{-1}(ab)\in A$，矛盾；若 $ab\in B$，则 $a=(ab)b^{-1}\in B$，也矛盾。所以两个包含关系中至少有一个成立。
    - 【依据】第 4 步；$A$、$B$ 对乘法与逆封闭；结合律。

**(c)**

6. 对子群 $H$，$H^{-1}=\{h^{-1}:h\in H\}=H$。
    - 【依据】子群对逆封闭；$h=(h^{-1})^{-1}$。
7. （⇒）若 $AB\le G$，则 $AB=(AB)^{-1}=\{(ab)^{-1}:a\in A,\ b\in B\}=\{b^{-1}a^{-1}\}=B^{-1}A^{-1}=BA$。
    - 【依据】第 6 步（分别用于 $AB$、$A$、$B$）；[题 (6)](#p-6) 第 1 步（$(ab)^{-1}=b^{-1}a^{-1}$）。
8. （⇐）设 $AB=BA$。$e=ee\in AB$。任取 $x=a_1b_1$、$y=a_2b_2\in AB$，则 $xy^{-1}=a_1\big((b_1b_2^{-1})a_2^{-1}\big)$。
    - 【依据】$(a_2b_2)^{-1}=b_2^{-1}a_2^{-1}$；结合律。
9. $(b_1b_2^{-1})a_2^{-1}\in BA=AB$，所以有 $a_3\in A$、$b_3\in B$ 使它等于 $a_3b_3$；于是 $xy^{-1}=(a_1a_3)b_3\in AB$。由子群判别法，$AB\le G$。
    - 【依据】$b_1b_2^{-1}\in B$，$a_2^{-1}\in A$；$AB=BA$；子群判别法。
10. <a id="p-8-10"></a>注：$AB=BA$ 是两个集合相等，并不要求每一对 $a\in A$、$b\in B$ 都满足 $ab=ba$。例：$S_3$ 中 $A=A_3$、$B=\langle(1\,2)\rangle$，$\lvert AB\rvert=3\cdot2/1=6$，所以 $AB=S_3$ 是子群，从而 $BA=AB=S_3$；但按从右往左计算，$(1\,2\,3)(1\,2)=(1\,3)\neq(2\,3)=(1\,2)(1\,2\,3)$。
    - 【依据】[G-08(b)](../foundations.md#g-08)（$\lvert AB\rvert=\lvert A\rvert\lvert B\rvert/\lvert A\cap B\rvert$）；第 7 步；直接计算（置换乘积从右往左，C.8）。

∎ 参见 [G-30](hw02-diff.md#patch-g-30)（v0.5 补丁）、[G-38](hw01-diff.md#patch-g-38)（v0.9 补丁）。

---

## <a id="p-9"></a>(9)
**题：** 设 $G$ 是群，$X\subseteq G$ 是任一子集，$A\le G$，$g\in G$。记 $gXg^{-1}=\{gxg^{-1}:x\in X\}$，$N_G(X)=\{g\in G:gXg^{-1}=X\}$，$C_G(X)=\{g\in G:gxg^{-1}=x,\ \forall x\in X\}$。证明 $N_G(X)$、$C_G(X)$ 与 $gAg^{-1}$ 都是 $G$ 的子群。

**$N_G(X)$**

1. $eXe^{-1}=X$，所以 $e\in N_G(X)$。
    - 【依据】$exe^{-1}=x$。
2. 对 $g,h\in G$，$(gh)X(gh)^{-1}=g(hXh^{-1})g^{-1}$。
    - 【依据】逐元素：$(gh)x(gh)^{-1}=g(hxh^{-1})g^{-1}$（$(gh)^{-1}=h^{-1}g^{-1}$；结合律）。
3. 若 $g,h\in N_G(X)$，则 $(gh)X(gh)^{-1}=gXg^{-1}=X$，所以 $gh\in N_G(X)$。
    - 【依据】第 2 步；$hXh^{-1}=X$，$gXg^{-1}=X$。
4. 若 $gXg^{-1}=X$，则用 $g^{-1}$ 共轭两边：$g^{-1}X(g^{-1})^{-1}=g^{-1}(gXg^{-1})g=X$，所以 $g^{-1}\in N_G(X)$。
    - 【依据】第 2 步（取 $g^{-1}$ 与 $g$）；$g^{-1}g=e$。
5. $N_G(X)\le G$。
    - 【依据】第 1、3、4 步；子群的定义（含 $e$，对乘法与逆封闭）。

**$C_G(X)$**

6. $gxg^{-1}=x\iff gx=xg$，所以 $C_G(X)=\{g\in G:gx=xg,\ \forall x\in X\}$。
    - 【依据】两边右乘 $g$（或 $g^{-1}$）。
7. $e$ 与一切元素交换，所以 $e\in C_G(X)$。
    - 【依据】单位元的定义。
8. 若 $g,h\in C_G(X)$，则对任意 $x\in X$，$(gh)x=g(hx)=g(xh)=(gx)h=(xg)h=x(gh)$，所以 $gh\in C_G(X)$。
    - 【依据】结合律；$g,h$ 都与 $x$ 交换。
9. 若 $g\in C_G(X)$，则由 $gx=xg$ 两边先左乘 $g^{-1}$、再右乘 $g^{-1}$，得 $xg^{-1}=g^{-1}x$，所以 $g^{-1}\in C_G(X)$。
    - 【依据】结合律；$g^{-1}g=gg^{-1}=e$。
10. $C_G(X)\le G$。
    - 【依据】第 7~9 步；子群的定义。

**$gAg^{-1}$**

11. $e\in A$，所以 $e=geg^{-1}\in gAg^{-1}$。
    - 【依据】子群含单位元。
12. 任取 $x=gag^{-1}$、$y=gbg^{-1}$（$a,b\in A$），则 $xy^{-1}=(gag^{-1})(gb^{-1}g^{-1})=g(ab^{-1})g^{-1}$，而 $ab^{-1}\in A$，所以 $xy^{-1}\in gAg^{-1}$。
    - 【依据】$(gbg^{-1})^{-1}=gb^{-1}g^{-1}$；结合律；$A$ 是子群。
13. <a id="p-9-13"></a>$gAg^{-1}\le G$。（另证：$c_g:x\mapsto gxg^{-1}$ 是自同构，子群的像是子群。）
    - 【依据】第 11、12 步；子群判别法；[F-02](../foundations.md#f-02)（共轭是自同构，$gHg^{-1}\le G$）。

**两者的关系**

14. $C_G(X)\subseteq N_G(X)$：若 $g$ 固定 $X$ 的每个元素，则 $gXg^{-1}=X$。以上证明没有用到 $X$ 是子群；$X=\varnothing$ 时 $N_G(\varnothing)=C_G(\varnothing)=G$。
    - 【依据】定义；$g\varnothing g^{-1}=\varnothing$；$C_G(\varnothing)$ 的条件对一切 $g$ 成立。

∎ 参见 [F-09](../foundations.md#f-09)、[F-02](../foundations.md#f-02)（本题 SKIP）。

---

## <a id="p-10"></a>(10)
**题：** 求一般线性群 $GL_n(\mathbb R)$ 的中心 $C(GL_n(\mathbb R))$（$n\ge1$）。

**结论：** $C(GL_n(\mathbb R))=\{\lambda I_n:\lambda\in\mathbb R,\ \lambda\neq0\}$。

**（⊇）**

1. 若 $\lambda\neq0$，则 $\lambda I_n$ 可逆，逆为 $\lambda^{-1}I_n$；对任意 $B\in GL_n(\mathbb R)$，$(\lambda I_n)B=\lambda B=B(\lambda I_n)$。所以 $\lambda I_n\in C(GL_n(\mathbb R))$。
    - 【依据】§0 线性代数（标量矩阵的乘法 $(rI_n)A=(ra_{ij})$、$A(rI_n)=(a_{ij}r)$）；$\mathbb R$ 的乘法可交换。

**（⊆）**

2. $n=1$ 时 $GL_1(\mathbb R)=\mathbb R^*$ 是交换群，中心是整个群，即 $\{\lambda I_1:\lambda\neq0\}$。下设 $n\ge2$，取 $M=(m_{kl})\in C(GL_n(\mathbb R))$。
    - 【依据】交换群的中心是全群。
3. 对任意 $i\neq j$，$E_{ij}^2=0$，所以 $(I_n+E_{ij})(I_n-E_{ij})=I_n=(I_n-E_{ij})(I_n+E_{ij})$，$I_n+E_{ij}\in GL_n(\mathbb R)$。
    - 【依据】§0 线性代数（$E_{ij}E_{kl}=\delta_{jk}E_{il}$，$i\neq j$ 时 $E_{ij}E_{ij}=0$）；分配律。
4. $M(I_n+E_{ij})=(I_n+E_{ij})M$，展开后两边消去 $M$，得 $ME_{ij}=E_{ij}M$。
    - 【依据】中心的定义；第 3 步；分配律；加法消去。
5. $(ME_{ij})_{kl}=m_{ki}\delta_{jl}$，$(E_{ij}M)_{kl}=\delta_{ki}m_{jl}$。
    - 【依据】矩阵乘法；§0 线性代数（$E_{ij}$ 的 $(s,t)$ 元为 $\delta_{si}\delta_{tj}$）；直接计算。
6. 在第 4 步的等式中取 $l=j$、$k\neq i$，得 $m_{ki}=0$。对每个 $i$ 都能取到 $j\neq i$（$n\ge2$），所以 $M$ 的非对角元都为零，$M$ 是对角矩阵。
    - 【依据】第 4、5 步；$\delta_{jj}=1$，$\delta_{ki}=0$。
7. 取 $k=i$、$l=j$，得 $m_{ii}=m_{jj}$。$i\neq j$ 任意，所以所有对角元等于同一个 $\lambda\in\mathbb R$，$M=\lambda I_n$。
    - 【依据】第 4~6 步。
8. $M$ 可逆，$\det M=\lambda^n\neq0$，所以 $\lambda\neq0$。
    - 【依据】§0 线性代数（$\det(\lambda I_n)=\lambda^n$；方阵可逆 $\iff\det\neq0$）。
9. 两个方向合起来，结论得证。
    - 【依据】第 1~8 步。

关键点：$E_{ij}$ 本身不可逆，不能直接由中心的定义断言它与 $M$ 交换；先用可逆矩阵 $I_n+E_{ij}$，再消去 $M$，才得到 $ME_{ij}=E_{ij}M$。

∎ 参见 [G-64](hw01-diff.md#g-64)。

---

## <a id="p-s1"></a>(S1)
**题：**（补充题）设 $f:A\to B$ 是映射，$A\neq\varnothing$。证明：(a) $f$ 是单射当且仅当 $f$ 有左逆（存在 $g:B\to A$ 使 $g\circ f=\mathrm{id}_A$）；(b) $f$ 是满射当且仅当 $f$ 有右逆（存在 $h:B\to A$ 使 $f\circ h=\mathrm{id}_B$）；(c) $f$ 是双射当且仅当 $f$ 既有左逆又有右逆，此时任一左逆与任一右逆相等，都等于 $f^{-1}$；(d) 在 $\mathbb N=\{0,1,2,\dots\}$ 上举出映射 $s,p$，使 $p\circ s=\mathrm{id}_\mathbb N$ 而 $s\circ p\neq\mathrm{id}_\mathbb N$。

**(a)**

1. （⇐）若 $g\circ f=\mathrm{id}_A$，则 $g\circ f$ 是单射，所以 $f$ 是单射。
    - 【依据】$\mathrm{id}_A$ 是单射；[题 (1)(c)](#p-1)。
2. （⇒）设 $f$ 是单射。取定 $a_0\in A$，定义 $g:B\to A$：$b\in f(A)$ 时 $g(b)$ 为 $b$ 的唯一原像；$b\notin f(A)$ 时 $g(b)=a_0$。
    - 【依据】$A\neq\varnothing$；$f$ 是单射，所以 $f(A)$ 中每个元素恰有一个原像。
3. 对任意 $a\in A$，$f(a)$ 的唯一原像是 $a$，所以 $g(f(a))=a$，$g\circ f=\mathrm{id}_A$。
    - 【依据】第 2 步。

**(b)**

4. （⇐）若 $f\circ h=\mathrm{id}_B$，则 $f\circ h$ 是满射，所以 $f$ 是满射。
    - 【依据】$\mathrm{id}_B$ 是满射；[题 (1)(d)](#p-1)。
5. （⇒）设 $f$ 是满射。对每个 $b\in B$，原像集 $\{a\in A:f(a)=b\}$ 非空；从每个原像集中取一个元素 $h(b)$，得到 $h:B\to A$，且 $f(h(b))=b$，即 $f\circ h=\mathrm{id}_B$。
    - 【依据】满射的定义；§0 选择公理（$B$ 有限时不需要）。

**(c)**

6. 若 $g\circ f=\mathrm{id}_A$，$f\circ h=\mathrm{id}_B$，则 $g=g\circ\mathrm{id}_B=g\circ(f\circ h)=(g\circ f)\circ h=\mathrm{id}_A\circ h=h$。
    - 【依据】复合的结合律；恒等映射的性质（§0）。
7. （⇐）既有左逆又有右逆时，由第 1、4 步，$f$ 既单又满，是双射。（⇒）$f$ 是双射时，$f^{-1}$ 既是左逆又是右逆。由第 6 步，任一左逆、任一右逆都等于 $f^{-1}$。
    - 【依据】第 1、4、6 步；§0（逆映射满足 $f^{-1}\circ f=\mathrm{id}_A$，$f\circ f^{-1}=\mathrm{id}_B$）。

**(d)**

8. 令 $s(n)=n+1$；$p(n)=n-1$（$n\ge1$），$p(0)=0$。则 $p(s(n))=p(n+1)=n$，所以 $p\circ s=\mathrm{id}_\mathbb N$；而 $s(p(0))=s(0)=1\neq0$，所以 $s\circ p\neq\mathrm{id}_\mathbb N$。这里 $s$ 单而不满（$0\notin s(\mathbb N)$），$p$ 满而不单（$p(0)=p(1)$）。
    - 【依据】直接计算。

∎ 参见 [G-59](hw01-diff.md#g-59)、[G-61](hw01-diff.md#g-61)。

---

## <a id="p-s2"></a>(S2)
**题：**（补充题）设 $k$ 是数域，$n\ge1$，$A,B\in M_n(k)$，$AB=I_n$。证明 $BA=I_n$。并举例说明：在无限维空间 $k[x]$ 上，存在线性变换 $\mathcal D,\mathcal J$ 使 $\mathcal D\mathcal J=\mathrm{id}$，而 $\mathcal J\mathcal D\neq\mathrm{id}$。

1. 令 $\mathcal A(v)=Av$，$\mathcal B(v)=Bv$（$v\in k^n$）。则 $\mathcal A\circ\mathcal B=\mathrm{id}_{k^n}$。
    - 【依据】§0 线性代数（$A\mapsto(x\mapsto Ax)$ 把乘积变成复合，把 $I_n$ 变成 $\mathrm{id}$）。
2. $\mathcal B$ 是单射。
    - 【依据】第 1 步；[题 (1)(c)](#p-1)（$\mathcal A\circ\mathcal B$ 单 ⇒ $\mathcal B$ 单）。
3. $\mathcal B$ 是双射。
    - 【依据】第 2 步；[题 (2)](#p-2)（有限维空间上的线性变换单 ⇒ 双）。
4. $\mathcal A=\mathcal A\circ(\mathcal B\circ\mathcal B^{-1})=(\mathcal A\circ\mathcal B)\circ\mathcal B^{-1}=\mathcal B^{-1}$，所以 $\mathcal B\circ\mathcal A=\mathrm{id}_{k^n}$，即 $BA=I_n$。
    - 【依据】复合的结合律；第 1、3 步；§0 线性代数（矩阵与线性变换一一对应，乘积对应复合）。
5. 另证：$\det A\det B=\det I_n=1$，所以 $\det B\neq0$，$B$ 可逆，$A=A(BB^{-1})=(AB)B^{-1}=B^{-1}$，从而 $BA=I_n$。
    - 【依据】§0 线性代数（行列式乘法性；方阵可逆 $\iff\det\neq0$；矩阵乘法结合律）。

**无限维反例**

6. 在 $k[x]$ 上令 $\mathcal D$ 为求导，$\mathcal J$ 为 $x^m\mapsto\frac{x^{m+1}}{m+1}$（$m\ge0$）的线性延拓；$k\supseteq\mathbb Q$，所以 $\frac1{m+1}\in k$。$\mathcal D\mathcal J(x^m)=x^m$，所以 $\mathcal D\mathcal J=\mathrm{id}$；而 $\mathcal J\mathcal D(1)=\mathcal J(0)=0\neq1$，所以 $\mathcal J\mathcal D\neq\mathrm{id}$。
    - 【依据】§0 线性代数（$k[x]$ 以 $1,x,x^2,\dots$ 为基；线性映射由基的像决定，可以线性延拓）；直接计算。
7. 这里 $\mathcal D$ 满而不单（$\mathcal D(1)=0$），$\mathcal J$ 单而不满（$1\notin\operatorname{Im}\mathcal J$），所以[题 (2)](#p-2) 中的"有限维"不能删去。
    - 【依据】第 6 步；$\mathcal J$ 把次数为 $m$ 的多项式映成次数为 $m+1$ 的多项式，像中没有非零常数。

∎ 参见 [G-60](hw01-diff.md#g-60)。

---

## <a id="p-s3"></a>(S3)
**题：**（补充题）设 $S$ 是有限非空集，带有一个满足结合律的二元运算，并且满足左、右消去律（$ax=ay\Rightarrow x=y$，$xa=ya\Rightarrow x=y$）。证明 $S$ 是群；并举例说明"有限"不能删去。

1. 取定 $a\in S$。$\lambda_a:S\to S$，$x\mapsto ax$ 是单射，从而是满射，所以有 $e\in S$ 使 $ae=a$。
    - 【依据】左消去律；[题 (3)](#p-3)（有限集到自身的单射是满射）；$S\neq\varnothing$。
2. 对任意 $x\in S$，$a(ex)=(ae)x=ax$，所以 $ex=x$。
    - 【依据】结合律；第 1 步；左消去律。
3. 对任意 $x\in S$，$(xe)x=x(ex)=xx$，所以 $xe=x$。于是 $e$ 是单位元。
    - 【依据】结合律；第 2 步；右消去律。
4. 对任意 $x\in S$，同第 1 步，$\lambda_x$ 是满射，所以有 $y$ 使 $xy=e$。
    - 【依据】左消去律；[题 (3)](#p-3)。
5. $(yx)y=y(xy)=ye=y=ey$，所以 $yx=e$，$x$ 可逆。
    - 【依据】结合律；第 3、4 步；右消去律。
6. $S$ 是群。
    - 【依据】结合律；第 3、5 步；群的定义。
7. 有限性不能删：$(\mathbb Z_{>0},+)$ 满足结合律与两侧消去律，但没有单位元（$n+e=n$ 只有 $e=0\notin\mathbb Z_{>0}$）；$(\mathbb Z_{>0},\cdot)$ 是满足消去律的幺半群，但 $2$ 不可逆（$2b=1$ 没有正整数解）。
    - 【依据】直接验证。
8. <a id="p-s3-8"></a>推论：有限整环 $R$ 中，$R\setminus\{0\}$ 非空（$1\neq0$），对乘法封闭且满足消去律，所以是群，$R$ 是域。
    - 【依据】§0 环论（整环：$1\neq0$，没有零因子，所以非零元之积非零）；[F-38(v)](../foundations.md#f-38)（整环中的消去律）；第 6 步；域的定义。

∎ 参见 [G-60](hw01-diff.md#g-60)。

---

## <a id="p-s4"></a>(S4)
**题：**（补充题）设 $n\ge2$，$a,b\in\mathbb Z$，$d=\gcd(a,n)$。证明：方程 $[a]x=[b]$ 在 $\mathbb Z_n$ 中有解当且仅当 $d\mid b$；有解时恰有 $d$ 个解。并求：$\mathbb Z_{26}$ 中的 $[11]^{-1}$；$\mathbb Z_{10}$ 中 $[6]x=[4]$ 的全部解。

1. （⇒）若 $[a][x_0]=[b]$，则 $n\mid ax_0-b$，有 $q$ 使 $b=ax_0-qn$。$d\mid a$，$d\mid n$，所以 $d\mid b$。
    - 【依据】§0 初等数论（$[u]=[v]\iff n\mid u-v$；公因数整除整系数线性组合）。
2. （⇐）设 $b=db'$。由 Bézout，有 $u,v$ 使 $au+nv=d$，于是 $a(ub')+n(vb')=b$，即 $[a][ub']=[b]$。
    - 【依据】Bézout；§0 初等数论。
3. 设 $[x_0]$ 是一个解。则 $[x]$ 是解 $\iff n\mid a(x-x_0)\iff\frac nd\mid\frac ad(x-x_0)$。
    - 【依据】$[a][x]=[b]=[a][x_0]\iff n\mid ax-ax_0$；两边同除以 $d$（$d\mid a$，$d\mid n$）。
4. $\gcd(\frac ad,\frac nd)=1$，所以 $\frac nd\mid\frac ad(x-x_0)\iff\frac nd\mid x-x_0$。
    - 【依据】§0 初等数论（$\gcd(cx,cy)=c\gcd(x,y)$，取 $c=d$ 得 $d=d\gcd(\frac ad,\frac nd)$）；Euclid 引理。
5. 所以解集为 $\{[x_0+t\frac nd]:t\in\mathbb Z\}$。$t=0,1,\dots,d-1$ 给出两两不同的剩余类（$0<\lvert t-t'\rvert<d$ 时 $0<\lvert t-t'\rvert\frac nd<n$，差不被 $n$ 整除）；任一 $t$ 写成 $t=qd+r$（$0\le r<d$）后，$[x_0+t\frac nd]=[x_0+r\frac nd+qn]=[x_0+r\frac nd]$。所以恰有 $d$ 个解。
    - 【依据】第 3、4 步；带余除法；§0 初等数论。
6. $\gcd(11,26)=1$，$[11]$ 可逆。辗转相除：$26=2\cdot11+4$，$11=2\cdot4+3$，$4=1\cdot3+1$。回代：$1=4-3=4-(11-2\cdot4)=3\cdot4-11=3(26-2\cdot11)-11=3\cdot26-7\cdot11$。所以 $[11]^{-1}=[-7]=[19]$。验算：$11\cdot19=209=8\cdot26+1$。
    - 【依据】扩展 Euclid 算法；[题 (4)(d)](#p-4)；直接计算。
7. $\mathbb Z_{10}$ 中 $[6]x=[4]$：$d=\gcd(6,10)=2\mid4$，有 2 个解。$6\cdot2-10\cdot1=2$，取 $u=2$、$b'=2$，$x_0=ub'=4$；解为 $[4]$ 与 $[4+5]=[9]$。验算：$6\cdot4=24=2\cdot10+4$，$6\cdot9=54=5\cdot10+4$。
    - 【依据】第 2、5 步；直接计算。

∎ 参见 [G-57](hw01-diff.md#patch-g-57)（v0.9 补丁）、[G-61](hw01-diff.md#g-61)。

---

## <a id="p-s5"></a>(S5)
**题：**（补充题）证明：(a) $(\mathbb Q,+)\not\cong(\mathbb Q_{>0},\cdot)$；(b) $(\mathbb R,+)\not\cong(\mathbb R^*,\cdot)$；(c) 从 $(\mathbb Q,+)$ 到 $(\mathbb Z,+)$ 的群同态只有零同态，从而 $(\mathbb Q,+)\not\cong(\mathbb Z,+)$。

**(a)**

1. 设 $\phi:(\mathbb Q,+)\to(\mathbb Q_{>0},\cdot)$ 是同构，则有 $x\in\mathbb Q$ 使 $\phi(x)=2$。
    - 【依据】$\phi$ 是满射。
2. $x=\frac x2+\frac x2$，所以 $2=\phi(x)=\phi(\frac x2)^2$。$r=\phi(\frac x2)$ 是正有理数，且 $r^2=2$。
    - 【依据】$\phi$ 是同态；$\frac x2\in\mathbb Q$。
3. 正实数中满足 $r^2=2$ 的只有 $\sqrt2$，而 $\sqrt2\notin\mathbb Q$，矛盾。所以不存在同构。
    - 【依据】§0 数系（$\sqrt2$ 指正平方根；$\sqrt2\notin\mathbb Q$）；$t\mapsto t^2$ 在正实数上严格递增。

**(b)**

4. $-1\in\mathbb R^*$ 是 2 阶元：$(-1)^2=1$，$-1\neq1$。
    - 【依据】阶的定义。
5. $(\mathbb R,+)$ 没有 2 阶元：$y+y=0\Rightarrow y=0$。
    - 【依据】§0 数系（$\mathbb R$ 中 $ny=0$，$n\neq0$ ⇒ $y=0$）。
6. <a id="p-s5-6"></a>同构保持元素的阶，所以 $(\mathbb R,+)\not\cong(\mathbb R^*,\cdot)$。
    - 【依据】[F-15(i)](../foundations.md#f-15)（同构保持阶）；第 4、5 步。

**(c)**

7. <a id="p-s5-7"></a>设 $f:\mathbb Q\to\mathbb Z$ 是同态，$x\in\mathbb Q$，$y=f(x)$。对每个正整数 $k$，$y=f(k\cdot\frac xk)=k\,f(\frac xk)$，所以 $k\mid y$。
    - 【依据】[F-26(i)](../foundations.md#f-26)（$f(kz)=k\,f(z)$）；$\frac xk\in\mathbb Q$。
8. 取 $k=\lvert y\rvert+1$：$k\mid y$ 而 $\lvert y\rvert<k$，只能 $y=0$。$x$ 任意，所以 $f=0$。
    - 【依据】第 7 步；非零整数的因数的绝对值不超过它本身的绝对值。
9. 同构是满射，而零同态不是满射（$\mathbb Z\neq\{0\}$），所以 $(\mathbb Q,+)\not\cong(\mathbb Z,+)$。
    - 【依据】第 8 步；同构的定义。

∎ 参见 [G-62](hw01-diff.md#g-62)、[G-50](hw01-diff.md#patch-g-50)（v0.9 补丁）。

---

## <a id="p-s6"></a>(S6)
**题：**（补充题）设 $G$ 是群。(a) 证明以下条件等价：(i) $G$ 是交换群；(ii) $x\mapsto x^2$ 是 $G$ 到自身的同态；(iii) 对一切 $a,b\in G$ 有 $(ab)^2=a^2b^2$。(b) 若存在整数 $i$，使 $(ab)^k=a^kb^k$ 对 $k=i,i+1,i+2$ 及一切 $a,b\in G$ 都成立，证明 $G$ 是交换群。

**(a)**

1. (ii) $\iff$ (iii)。
    - 【依据】同态的定义（$x\mapsto x^2$ 保持乘法即 $(ab)^2=a^2b^2$）。
2. (i) ⇒ (iii)：$(ab)^2=a(ba)b=a(ab)b=a^2b^2$。
    - 【依据】结合律；交换律。
3. (iii) ⇒ (i)：$abab=aabb$，左消去 $a$、右消去 $b$，得 $ba=ab$。
    - 【依据】结合律；消去律。

**(b)**

4. 若对某个整数 $k$ 及一切 $a,b$ 有 $(ab)^k=a^kb^k$ 与 $(ab)^{k+1}=a^{k+1}b^{k+1}$，则 $ab^k=b^ka$。证明：$a^{k+1}b^{k+1}=(ab)^{k+1}=(ab)^k(ab)=a^kb^kab$，即 $a^k(ab^k)b=a^k(b^ka)b$；消去 $a^k$ 与 $b$ 得 $ab^k=b^ka$。
    - 【依据】指数律（$x^{k+1}=x^kx$，$k$ 为任意整数）；结合律；消去律。
5. 对 $k=i$ 与 $k=i+1$ 分别用第 4 步：$ab^i=b^ia$，$ab^{i+1}=b^{i+1}a$。
    - 【依据】题设（$k=i,i+1,i+2$ 都成立）；第 4 步。
6. $(ab)b^i=ab^{i+1}=b^{i+1}a=b(b^ia)=b(ab^i)=(ba)b^i$，右消去 $b^i$ 得 $ab=ba$。$a,b$ 任意，所以 $G$ 交换。
    - 【依据】第 5 步；结合律；指数律；消去律。

∎ 参见 [G-63](hw01-diff.md#g-63)。

---

## <a id="p-s7"></a>(S7)
**题：**（补充题）求特殊线性群 $SL_n(\mathbb R)=\{A\in GL_n(\mathbb R):\det A=1\}$ 的中心（$n\ge1$）。

**结论：** $C(SL_n(\mathbb R))=\{\lambda I_n:\lambda\in\mathbb R,\ \lambda^n=1\}$，即 $n$ 为奇数时为 $\{I_n\}$，$n$ 为偶数时为 $\{\pm I_n\}$。

1. （⊇）若 $\lambda^n=1$，则 $\det(\lambda I_n)=\lambda^n=1$，$\lambda I_n\in SL_n(\mathbb R)$；它与一切矩阵交换，所以属于中心。
    - 【依据】§0 线性代数（$\det(\lambda I_n)=\lambda^n$；标量矩阵的乘法）。
2. （⊆）$n=1$ 时 $SL_1(\mathbb R)=\{1\}=\{I_1\}$，结论成立。设 $n\ge2$，$M\in C(SL_n(\mathbb R))$。对 $i\neq j$，$I_n+E_{ij}$ 是对角元全为 1 的三角矩阵，$\det(I_n+E_{ij})=1$，所以 $I_n+E_{ij}\in SL_n(\mathbb R)$。
    - 【依据】§0 线性代数（三角矩阵的行列式等于对角元之积）。
3. $M$ 与每个 $I_n+E_{ij}$（$i\neq j$）交换，所以 $M=\lambda I_n$。
    - 【依据】[题 (10)](#p-10) 第 4~7 步（只用到 $M$ 与一切 $I_n+E_{ij}$ 交换）。
4. $1=\det M=\lambda^n$。
    - 【依据】$M\in SL_n(\mathbb R)$；§0 线性代数（$\det(\lambda I_n)=\lambda^n$）。
5. 实数 $\lambda$ 满足 $\lambda^n=1$ 时，$\lvert\lambda\rvert^n=1$，所以 $\lvert\lambda\rvert=1$（$0\le t<1\Rightarrow t^n<1$，$t>1\Rightarrow t^n>1$），$\lambda=\pm1$。$n$ 为奇数时 $(-1)^n=-1\neq1$，只有 $\lambda=1$；$n$ 为偶数时 $\lambda=\pm1$ 都满足。
    - 【依据】直接计算；实数的序。

∎ 参见 [G-64](hw01-diff.md#g-64)。
