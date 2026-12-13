# 基础事实库（foundations）

> 用途：给 `batches/hwNN-stepwise.md` 中的逐步证明提供依据。每次引用都在括号里写出被引用的内容。
> 第一部分 F-xx 是不在引理库中的基础小事实；第二部分是逐步证明中用作依据的库引理（逐步版）。

## 0. 引用规则

**可以直接引用、不再证明的内容**（引用时附一句内容）：

- **定义**：群、子群、陪集、正规子群（对一切 $g$ 有 $gHg^{-1}=H$；只验证 $gHg^{-1}\subseteq H$ 对一切 $g$ 成立也够，因为对 $g^{-1}$ 使用它就得到反包含）、商群（运算 $(xN)(yN)=xyN$）、同态与同构（同构 = 保持乘法的双射）、群作用、轨道与稳定化子、正规化子 $N_G(H)=\{g:gHg^{-1}=H\}$、中心与中心化子、元素的阶（使 $x^n=e$ 的最小正整数 $n$）、Sylow $p$-子群（阶等于 $\lvert G\rvert$ 的 $p$-部分的子群）、外直积（逐分量运算）、内直积（$H,K\trianglelefteq G$，$H\cap K=\{e\}$，$HK=G$）、单群（没有非平凡真正规子群）、特征子群（在 $G$ 的一切自同构下不变的子群，记作 $K\operatorname{char}G$）、交错群 $A_n=\ker\mathrm{sgn}$、二面体群 $D_n$（$n\ge3$，正 $n$ 边形的对称群：由旋转 $r$ 与反射 $s$ 生成，$\operatorname{ord}r=n$，$\operatorname{ord}s=2$，$srs^{-1}=r^{-1}$，$2n$ 个元素 $r^is^j$（$0\le i<n$，$j\in\{0,1\}$）互不相同；$n=p$ 为素数时即 $D_p$）、共轭类 $\operatorname{cl}(a)=\{gag^{-1}:g\in G\}$（也记作 $a^G$；$H\le G$ 时 $a^H=\{hah^{-1}:h\in H\}$）、传递作用（只有一条轨道）、忠实作用（作用的核平凡）、不动点集 $X^g=\{x:g.x=x\}$、$\operatorname{core}_G(H)=\bigcap_{g\in G}gHg^{-1}$、轮换型（置换的不交轮换分解中各轮换长度组成的多重集，计入 1-轮换）、正则作用（传递且稳定化子平凡）、四元数群 $Q_8=\{\pm1,\pm i,\pm j,\pm k\}$（$-1$ 与一切元素交换，$(-1)^2=1$，$i^2=j^2=k^2=-1$，$ij=k=-ji$，$jk=i=-kj$，$ki=j=-ik$）。
- **定义级常用事实**：子群判别法（非空且对 $xy^{-1}$ 封闭）；子群之交是子群；陪集划分（左陪集两两相等或不交、并起来是 $G$，每个陪集含 $\lvert H\rvert$ 个元素；右陪集同样成立）；陪集相等的判别（$aH=bH\iff a^{-1}b\in H$）；同态的核是正规子群、同态像是子群；同态单射 $\iff$ 核平凡；轨道划分（作用的轨道两两不交、并起来是整个集合）；交换群的子群都正规；消去律；指数律（$x^{m+n}=x^mx^n$，$(x^m)^n=x^{mn}$）；置换的不交轮换分解（每个置换都是不交轮换之积，含 1-轮换时在不计顺序的意义下唯一；不交轮换可交换）。
- **初等数论**：带余除法；Euclid 引理（$a\mid bc$ 且 $\gcd(a,b)=1$ ⇒ $a\mid c$）；算术基本定理（特别地，$p^n$ 的正因子只有 $p^j$，$0\le j\le n$）；$\gcd$、$\operatorname{lcm}$ 的基本性质（公倍数恰为 $\operatorname{lcm}$ 的倍数，$\gcd(m,n)=1\Rightarrow\operatorname{lcm}(m,n)=mn$，$\gcd(cx,cy)=c\gcd(x,y)$（$c\ge1$），$\gcd(k,m)=\gcd(k+qm,m)$）；Bézout（存在整数 $u,v$ 使 $um+vn=\gcd(m,n)$）。
- **线性代数**：有限维向量空间有基；域 $F$ 上的 $n$ 维向量空间同构于 $F^n$；行列式乘法性 $\det(AB)=\det A\det B$，方阵 $A$ 可逆 $\iff\det A\neq0$。矩阵乘法满足结合律，对加法满足左、右分配律；对任意环 $R$，$M_n(R)$ 在矩阵加法与乘法下是环，$R$ 含幺时以单位矩阵 $I_n$ 为单位元。$R$ 含幺时，矩阵单位满足 $(aE_{ij})(bE_{kl})=\delta_{jk}(ab)E_{il}$，每个矩阵可写成 $A=\sum_{i,j}a_{ij}E_{ij}$，标量矩阵满足 $(rI_n)A=(ra_{ij})$、$A(rI_n)=(a_{ij}r)$。整数矩阵 $M\in M_n(\mathbb Z)$ 给出 $\mathbb Z^n$（列向量）的加法自同态 $v\mapsto Mv$。
- **数系与复数**：$\mathbb Z\subset\mathbb Q\subset\mathbb R\subset\mathbb C$ 在加法下都是群；$\mathbb Q^*,\mathbb R^*,\mathbb C^*$（非零元）在乘法下都是群（域的公理）。复数的模满足 $\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$，$\lvert z\rvert=0\iff z=0$，$z\bar z=\lvert z\rvert^2$。Euler 公式：$e^{i\theta}=\cos\theta+i\sin\theta$（$\theta\in\mathbb R$），$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$，$\lvert e^{i\theta}\rvert=1$。极坐标：每个非零复数可写成 $z=\lvert z\rvert e^{i\theta}$（$\theta\in\mathbb R$）。$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$。每个正实数 $r$ 有正的 $n$ 次方根 $r^{1/n}$。$\mathbb Z$ 是整环，单位只有 $\pm1$；$\mathbb Q,\mathbb R,\mathbb C$ 是域。复共轭满足 $\overline{z+w}=\bar z+\bar w$，$\overline{zw}=\bar z\bar w$。
- **具名定理**：Lagrange 定理（有限群中 $\lvert G\rvert=\lvert H\rvert[G:H]$）；第一同构定理（满同态 $\varphi:G\to H$ ⇒ $G/\ker\varphi\cong H$）；轨道-稳定化子定理（轨道长 $=[G:\operatorname{Stab}]$）；类方程；Cauchy 定理（素数 $p$ 整除 $\lvert G\rvert$ ⇒ $G$ 有 $p$ 阶元）；Sylow 第一定理（Sylow $p$-子群存在）；Sylow 第二定理（任意两个 Sylow $p$-子群共轭；每个 $p$-子群都含于某个 Sylow $p$-子群）；Sylow 第三定理（$\lvert G\rvert=p^am$，$p\nmid m$ ⇒ $n_p\mid m$ 且 $n_p\equiv1\pmod p$）；置换奇偶性定理（$\mathrm{sgn}$ 是同态，对换的符号为 $-1$）。
- **环论**（自第七次作业起）：
  - *定义*：
    - 环 $(R,+,\cdot)$：$(R,+)$ 是交换群，乘法满足结合律，且对加法满足左、右分配律；**不要求**有乘法单位元。含幺环：有乘法单位元 $1$。交换环：乘法可交换。零环 $\{0\}$。
    - 子环：对减法与乘法封闭的非空子集。左理想：加法子群 $I$，且对一切 $r\in R$ 有 $rI\subseteq I$；右理想同理（$Ir\subseteq I$）；理想（双边理想）：既是左理想又是右理想。"理想"不加说明时指双边理想。平凡理想：$\{0\}$ 与 $R$；真理想：$I\neq R$。
    - 交换含幺环 $R$ 中：主理想 $(a)=aR=\{ar:r\in R\}$；$(a_1,\dots,a_n)=a_1R+\cdots+a_nR$（[F-32](#f-32) 证明它们是含这些元素的最小理想）。
    - 理想的和 $I+J=\{x+y:x\in I,\ y\in J\}$；积 $IJ$ 为一切有限和 $\sum_kx_ky_k$（$x_k\in I$，$y_k\in J$）组成的集合。
    - 商环 $R/I$（$I$ 为理想）：加法商群 $R/I$ 上的乘法 $(a+I)(b+I)=ab+I$；自然映射 $\pi:R\to R/I$，$a\mapsto a+I$。
    - 含幺环中：单位（存在 $b$ 使 $ab=ba=1$）与单位群 $U(R)$；零因子（**非零**元 $a$，存在非零 $b$ 使 $ab=0$ 或 $ba=0$；本库约定 $0$ 不算零因子）；幂零元（某个 $a^k=0$，$k\ge1$）；幂等元（$e^2=e$）。
    - 整环：交换含幺环，$1\neq0$，没有零因子。除环（体）：含幺环，$1\neq0$，每个非零元都是单位。域：交换的除环。
    - 单环：$R\neq\{0\}$，且 $R$ 的理想只有 $\{0\}$ 与 $R$。
    - 素理想（$R$ 交换）：$P\neq R$，且 $ab\in P\Rightarrow a\in P$ 或 $b\in P$。极大理想：$M\neq R$，且不存在理想 $J$ 使 $M\subsetneq J\subsetneq R$。
    - 环同态：$f(a+b)=f(a)+f(b)$，$f(ab)=f(a)f(b)$；**不要求** $f(1)=1$，要求时称为保幺的。核 $\ker f=\{a:f(a)=0\}$；单同态、满同态；环同构（保持加法与乘法的双射）。
    - 剩余类环 $\mathbb Z_n=\{0,1,\dots,n-1\}$（$n\ge1$），加法与乘法都取模 $n$ 的余数；整数 $a$ 在 $\mathbb Z_n$ 中表示它模 $n$ 的余数。
    - 矩阵环 $M_n(R)$；矩阵单位 $E_{ij}$（$R$ 含幺，$(i,j)$ 位置为 1、其余为 0）；$aE_{ij}$ 表示 $(i,j)$ 位置为 $a$、其余为 0 的矩阵。
    - 交换群 $A$（加法记号）的自同态环 $\operatorname{End}(A)$：全体群同态 $A\to A$，加法 $(f+g)(x)=f(x)+g(x)$，乘法为复合 $fg=f\circ g$（[F-35](#f-35) 证明它是环）。
    - 多项式环 $R[x]$（$R$ 交换含幺）：系数在 $R$ 中、只有有限个非零系数的形式表达式 $\sum p_ix^i$，按通常的方式相加、相乘（$x^k$ 的系数为 $\sum_{i+j=k}f_ig_j$）；它是交换含幺环。非零多项式的次数 $\deg$；常数项 $p(0)=p_0$。
    - Gauss 整数环 $\mathbb Z[i]=\{a+bi:a,b\in\mathbb Z\}$：$\mathbb C$ 中对减法与乘法封闭、含 1 的子集，因而是交换含幺环。
  - *定义级常用事实*：子环判别法（非空且对减法、乘法封闭 ⇒ 子环，在继承的运算下是环）；理想判别法（非空、对减法封闭，且对一切 $r\in R$ 有 $ra,ar\in I$）；理想都是加法子群；环同态的核是理想、像是子环；环同态单射 $\iff$ 核为 $\{0\}$；环同构的逆映射是环同构，同构保持交换、含幺、整环、域等性质；商环 $R/I$ 的乘法良定，$R/I$ 是环（$R$ 交换时 $R/I$ 交换，$R$ 含幺时 $1+I$ 是 $R/I$ 的单位元），$\pi$ 是满同态，$\ker\pi=I$，且 $a+I=0+I\iff a\in I$；有限和的分配律 $\big(\sum_ia_i\big)\big(\sum_jb_j\big)=\sum_{i,j}a_ib_j$。
  - *具名定理*：环的第一同构定理（环的满同态 $f:R\to S$ ⇒ $a+\ker f\mapsto f(a)$ 是环同构 $R/\ker f\cong S$）。

**基础事实 F-xx**：上面没有列出、但证明中要用的小事实，下面逐条给出逐步证明。F-k 的证明只引用上面的内容和编号小于 k 的 F，所以没有循环论证。

**书写格式**：每步一行陈述，下面一行【依据】。"直接计算"表示只用到数字或符号运算。

---

## 第一部分：基础事实

### <a id="f-01"></a>F-01 元素的阶
<!-- gen:start -->
<details><summary>被引用于 101 处</summary>

**基础事实**：[F-05 第 1 步](#f-05-1) · [F-05 第 3 步](#f-05-3) · [F-06 第 4 步](#f-06-4) · [F-12 第 2 步](#f-12-2) · [F-14 第 1 步](#f-14-1) · [F-14 第 2 步](#f-14-2) · [F-14 第 4 步](#f-14-4) · [F-18 第 3 步](#f-18-3) · [F-20 第 1 步](#f-20-1) · [F-20 第 2 步](#f-20-2) · [F-24 第 6 步](#f-24-6) · [F-24 第 7 步](#f-24-7) · [F-25 第 1 步](#f-25-1) · [F-26 第 5 步](#f-26-5) · [G-09 逐步版 第 2 步](#g-09-2) · [G-09 逐步版 第 4 步](#g-09-4) · [G-09 逐步版 第 5 步](#g-09-5) · [G-10 逐步版 第 2 步](#g-10-2)

**hw06 Diff**：[G-17 卡 第 1 步](batches/hw06-diff.md#g-17-1) · [G-17 卡 第 6 步](batches/hw06-diff.md#g-17-6) · [G-17 卡 第 8 步](batches/hw06-diff.md#g-17-8) · [G-17 卡 第 11 步](batches/hw06-diff.md#g-17-11) · [G-19 卡 第 1 步](batches/hw06-diff.md#g-19-1) · [G-20 卡 第 2 步](batches/hw06-diff.md#g-20-2) · [G-20 卡 第 4 步](batches/hw06-diff.md#g-20-4) · [G-23 卡 第 2 步](batches/hw06-diff.md#g-23-2) · [G-23 卡 第 3 步](batches/hw06-diff.md#g-23-3) · [G-23 卡 第 5 步](batches/hw06-diff.md#g-23-5) · [G-23 卡 第 7 步](batches/hw06-diff.md#g-23-7) · [G-23 卡 第 8 步](batches/hw06-diff.md#g-23-8) · [G-23 卡 第 9 步](batches/hw06-diff.md#g-23-9) · [G-23 卡 第 12 步](batches/hw06-diff.md#g-23-12) · [G-24 卡 第 5 步](batches/hw06-diff.md#g-24-5) · [G-10 卡 第 2 步](batches/hw06-diff.md#g-10-2) · [G-10 卡 第 7 步](batches/hw06-diff.md#g-10-7) · [G-10 卡 第 8 步](batches/hw06-diff.md#g-10-8) · [G-11 卡 第 15 步](batches/hw06-diff.md#g-11-15) · [G-11 卡 第 16 步](batches/hw06-diff.md#g-11-16)

**hw06 逐步**：[(3) 第 1 步](batches/hw06-stepwise.md#p-3-1) · [(4) 第 6 步](batches/hw06-stepwise.md#p-4-6) · [(4) 第 10 步](batches/hw06-stepwise.md#p-4-10) · [(8) 第 6 步](batches/hw06-stepwise.md#p-8-6) · [(8) 第 8 步](batches/hw06-stepwise.md#p-8-8) · [(9) 第 2 步](batches/hw06-stepwise.md#p-9-2) · [(9) 第 4 步](batches/hw06-stepwise.md#p-9-4) · [(9) 第 9 步](batches/hw06-stepwise.md#p-9-9) · [(9) 第 10 步](batches/hw06-stepwise.md#p-9-10) · [(9) 第 16 步](batches/hw06-stepwise.md#p-9-16) · [(11) 第 2 步](batches/hw06-stepwise.md#p-11-2)

**hw04 逐步**：[(S5) 第 3 步](batches/hw04-stepwise.md#p-s5-3)

**hw05 Diff**：[G-33 卡 第 8 步](batches/hw05-diff.md#g-33-8)

**hw05 逐步**：[(1) 第 3 步](batches/hw05-stepwise.md#p-1-3)

**hw02 Diff**：[G-35 卡 第 6 步](batches/hw02-diff.md#g-35-6) · [G-35 卡 第 8 步](batches/hw02-diff.md#g-35-8) · [G-35 卡 第 9 步](batches/hw02-diff.md#g-35-9) · [G-36 卡 第 1 步](batches/hw02-diff.md#g-36-1) · [G-36 卡 第 2 步](batches/hw02-diff.md#g-36-2) · [G-36 卡 第 3 步](batches/hw02-diff.md#g-36-3) · [G-36 卡 第 4 步](batches/hw02-diff.md#g-36-4) · [G-36 卡 第 5 步](batches/hw02-diff.md#g-36-5) · [G-36 卡 第 7 步](batches/hw02-diff.md#g-36-7) · [G-36 卡 第 9 步](batches/hw02-diff.md#g-36-9) · [G-37 卡 第 3 步](batches/hw02-diff.md#g-37-3) · [G-37 卡 第 7 步](batches/hw02-diff.md#g-37-7) · [G-09 补丁 第 3 步](batches/hw02-diff.md#patch-g-09-3) · [G-12 补丁 第 2 步](batches/hw02-diff.md#patch-g-12-2) · [G-12 补丁 第 3 步](batches/hw02-diff.md#patch-g-12-3) · [G-12 补丁 第 4 步](batches/hw02-diff.md#patch-g-12-4) · [G-20 补丁 第 1 步](batches/hw02-diff.md#patch-g-20-1) · [G-30 补丁 第 4 步](batches/hw02-diff.md#patch-g-30-4) · [专题 A](batches/hw02-diff.md#topic-a)

**hw02 逐步**：[(3) 第 5 步](batches/hw02-stepwise.md#p-3-5) · [(3) 第 6 步](batches/hw02-stepwise.md#p-3-6) · [(4) 第 2 步](batches/hw02-stepwise.md#p-4-2) · [(4) 第 7 步](batches/hw02-stepwise.md#p-4-7) · [(4) 第 8 步](batches/hw02-stepwise.md#p-4-8) · [(4) 第 10 步](batches/hw02-stepwise.md#p-4-10) · [(4) 第 12 步](batches/hw02-stepwise.md#p-4-12) · [(5) 第 7 步](batches/hw02-stepwise.md#p-5-7) · [(10) 第 2 步](batches/hw02-stepwise.md#p-10-2) · [(11) 第 2 步](batches/hw02-stepwise.md#p-11-2) · [(S1) 第 1 步](batches/hw02-stepwise.md#p-s1-1) · [(S1) 第 4 步](batches/hw02-stepwise.md#p-s1-4) · [(S2) 第 4 步](batches/hw02-stepwise.md#p-s2-4) · [(S3) 第 1 步](batches/hw02-stepwise.md#p-s3-1) · [(S3) 第 3 步](batches/hw02-stepwise.md#p-s3-3) · [(S3) 第 5 步](batches/hw02-stepwise.md#p-s3-5) · [(S4) 第 3 步](batches/hw02-stepwise.md#p-s4-3) · [(S5) 第 1 步](batches/hw02-stepwise.md#p-s5-1)

**hw03 Diff**：[G-39 卡 第 13 步](batches/hw03-diff.md#g-39-13) · [G-40 卡 第 9 步](batches/hw03-diff.md#g-40-9) · [G-41 卡 第 4 步](batches/hw03-diff.md#g-41-4) · [G-41 卡 第 6 步](batches/hw03-diff.md#g-41-6) · [G-41 卡 第 7 步](batches/hw03-diff.md#g-41-7) · [G-41 卡 第 12 步](batches/hw03-diff.md#g-41-12)

**hw03 逐步**：[(3) 第 5 步](batches/hw03-stepwise.md#p-3-5) · [(S2) 第 5 步](batches/hw03-stepwise.md#p-s2-5) · [(S2) 第 6 步](batches/hw03-stepwise.md#p-s2-6) · [(S5) 第 5 步](batches/hw03-stepwise.md#p-s5-5) · [(S6) 第 5 步](batches/hw03-stepwise.md#p-s6-5) · [(S6) 第 6 步](batches/hw03-stepwise.md#p-s6-6)

</details>
<!-- gen:end -->

**命题：** 设 $x\in G$ 的阶为有限的 $n$。(i) $x^m=e\iff n\mid m$；进而 $x^i=x^j\iff i\equiv j\pmod n$。(ii) $e,x,\dots,x^{n-1}$ 互不相同，且 $\langle x\rangle=\{e,x,\dots,x^{n-1}\}$，所以 $\lvert\langle x\rangle\rvert=\operatorname{ord}x$。(iii) 若 $G$ 有限，则 $G$ 中每个元素的阶都有限，且 $\operatorname{ord}x\mid\lvert G\rvert$。

**证明：**
1. 设 $x^m=e$，写 $m=qn+r$，$0\le r<n$。
    - 【依据】带余除法。
2. $x^r=x^m(x^n)^{-q}=e$。
    - 【依据】指数律（$x^m=x^{qn}x^r$）；$x^n=e$。
3. $r=0$，即 $n\mid m$。
    - 【依据】阶的定义（$n$ 是使 $x^k=e$ 的最小正整数，而 $0\le r<n$）。
4. 反之若 $n\mid m$，则 $x^m=(x^n)^{m/n}=e$。对 $m=i-j$ 使用 (i) 的前半，得 $x^i=x^j\iff i\equiv j\pmod n$。
    - 【依据】指数律；$x^i=x^j\iff x^{i-j}=e$（两边右乘 $x^{-j}$）。
5. 若 $0\le i<j<n$ 而 $x^i=x^j$，则 $n\mid j-i$，但 $0<j-i<n$，矛盾。所以 $e,x,\dots,x^{n-1}$ 互不相同。
    - 【依据】第 4 步。
6. $\langle x\rangle=\{x^k:k\in\mathbb Z\}$ 中每个 $x^k$ 都等于 $x^r$（$r$ 为 $k$ 除以 $n$ 的余数），所以 $\langle x\rangle=\{e,x,\dots,x^{n-1}\}$，$\lvert\langle x\rangle\rvert=n$。
    - 【依据】循环子群的定义；第 4、5 步。
7. 若 $G$ 有限，则 $x,x^2,x^3,\dots$ 不可能两两不同，故有 $i<j$ 使 $x^i=x^j$，于是 $x^{j-i}=e$，$x$ 的阶有限。
    - 【依据】抽屉原理（$G$ 只有有限个元素）；消去律。
8. $\operatorname{ord}x=\lvert\langle x\rangle\rvert$ 整除 $\lvert G\rvert$。
    - 【依据】第 6 步；Lagrange 定理（子群的阶整除群的阶）。

### <a id="f-02"></a>F-02 共轭是自同构
<!-- gen:start -->
<details><summary>被引用于 34 处</summary>

**基础事实**：[F-09 第 5 步](#f-09-5) · [F-10 第 5 步](#f-10-5) · [F-24 第 1 步](#f-24-1) · [G-03 逐步版 第 2 步](#g-03-2)

**hw06 Diff**：[G-17 卡 第 18 步](batches/hw06-diff.md#g-17-18) · [G-18 卡 第 14 步](batches/hw06-diff.md#g-18-14) · [G-21 卡 第 2 步](batches/hw06-diff.md#g-21-2) · [G-22 卡 第 3 步](batches/hw06-diff.md#g-22-3) · [G-23 卡 第 4 步](batches/hw06-diff.md#g-23-4) · [G-23 卡 第 5 步](batches/hw06-diff.md#g-23-5)

**hw06 逐步**：[(2) 第 1 步](batches/hw06-stepwise.md#p-2-1) · [(7) 第 5 步](batches/hw06-stepwise.md#p-7-5) · [(8) 第 12 步](batches/hw06-stepwise.md#p-8-12) · [(9) 第 6 步](batches/hw06-stepwise.md#p-9-6)

**hw04 Diff**：[G-25 卡 第 4 步](batches/hw04-diff.md#g-25-4) · [G-26 卡 第 8 步](batches/hw04-diff.md#g-26-8) · [G-30 卡 第 2 步](batches/hw04-diff.md#g-30-2)

**hw04 逐步**：[(3) 第 1 步](batches/hw04-stepwise.md#p-3-1) · [(S4) 第 3 步](batches/hw04-stepwise.md#p-s4-3)

**hw02 Diff**：[G-35 卡 第 2 步](batches/hw02-diff.md#g-35-2) · [G-03 补丁](batches/hw02-diff.md#patch-g-03) · [G-03 补丁 第 4 步](batches/hw02-diff.md#patch-g-03-4) · [G-05 补丁 第 1 步](batches/hw02-diff.md#patch-g-05-1) · [专题 A](batches/hw02-diff.md#topic-a)

**hw02 逐步**：[(1) 第 5 步](batches/hw02-stepwise.md#p-1-5) · [(9) 第 1 步](batches/hw02-stepwise.md#p-9-1)

**hw03 Diff**：[G-40 卡 第 1 步](batches/hw03-diff.md#g-40-1) · [G-42 卡 第 11 步](batches/hw03-diff.md#g-42-11) · [G-43 卡 第 3 步](batches/hw03-diff.md#g-43-3) · [G-43 卡 第 5 步](batches/hw03-diff.md#g-43-5) · [G-27 补丁 第 1 步](batches/hw03-diff.md#patch-g-27-1) · [专题 F](batches/hw03-diff.md#topic-f)

**hw03 逐步**：[(2) 第 1 步](batches/hw03-stepwise.md#p-2-1) · [(S9) 第 3 步](batches/hw03-stepwise.md#p-s9-3)

</details>
<!-- gen:end -->

**命题：** 固定 $g\in G$，令 $c_g(x)=gxg^{-1}$。则 $c_g$ 是 $G$ 到自身的同构；$\operatorname{ord}(gxg^{-1})=\operatorname{ord}(x)$；若 $H\le G$，则 $gHg^{-1}\le G$ 且 $\lvert gHg^{-1}\rvert=\lvert H\rvert$。

**证明：**
1. $c_g(xy)=gxyg^{-1}=(gxg^{-1})(gyg^{-1})=c_g(x)c_g(y)$。
    - 【依据】结合律；在 $x$ 与 $y$ 之间插入 $g^{-1}g=e$。
2. $c_{g^{-1}}\circ c_g=\mathrm{id}=c_g\circ c_{g^{-1}}$，所以 $c_g$ 是双射。
    - 【依据】直接计算：$g^{-1}(gxg^{-1})g=x$，$g(g^{-1}xg)g^{-1}=x$。
3. $c_g$ 是同构。
    - 【依据】第 1、2 步；同构的定义。
4. 对任意正整数 $m$：$(gxg^{-1})^m=gx^mg^{-1}$，所以 $(gxg^{-1})^m=e\iff x^m=e$。
    - 【依据】第 1 步反复使用；$c_g$ 是单射且 $c_g(e)=e$。
5. $\operatorname{ord}(gxg^{-1})=\operatorname{ord}(x)$。
    - 【依据】第 4 步：两者"使幂等于 $e$ 的正整数"构成同一个集合；集合非空时最小元相同，集合为空时两者的阶都无限（阶的定义）。
6. $gHg^{-1}=c_g(H)$ 是子群，且 $\lvert gHg^{-1}\rvert=\lvert H\rvert$。
    - 【依据】同态像是子群；$c_g$ 是单射，所以限制在 $H$ 上是 $H\to gHg^{-1}$ 的双射。

### <a id="f-03"></a>F-03 指数为 2 的子群必正规
<!-- gen:start -->
<details><summary>被引用于 8 处</summary>

**hw06 Diff**：[G-23 卡 第 2 步](batches/hw06-diff.md#g-23-2)

**hw06 逐步**：[(9) 第 3 步](batches/hw06-stepwise.md#p-9-3)

**hw04 Diff**：[G-26 卡](batches/hw04-diff.md#g-26) · [G-26 卡 第 1 步](batches/hw04-diff.md#g-26-1) · [G-27 卡](batches/hw04-diff.md#g-27) · [G-27 卡 第 11 步](batches/hw04-diff.md#g-27-11)

**hw04 逐步**：[(S2) 第 8 步](batches/hw04-stepwise.md#p-s2-8)

**hw02 Diff**：[专题 D](batches/hw02-diff.md#topic-d)

</details>
<!-- gen:end -->

**命题：** $H\le G$，$[G:H]=2$ ⇒ $H\trianglelefteq G$。

**证明：**
1. $H$ 的左陪集恰有两个：$H$ 与 $G\setminus H$。
    - 【依据】$[G:H]=2$；陪集划分（左陪集两两相等或不交，并起来是 $G$），而 $H=eH$ 是其中之一。
2. 设 $g\notin H$，则 $gH=G\setminus H$。
    - 【依据】$g=ge\in gH$ 而 $g\notin H$，所以 $gH\neq H$；第 1 步。
3. 对同一个 $g\notin H$：$Hg\cap H=\varnothing$，所以 $Hg\subseteq G\setminus H=gH$。
    - 【依据】$g\in Hg$ 而 $g\notin H$，所以 $Hg\neq H$；陪集划分（右陪集两两相等或不交）；第 2 步。
4. 对 $g\notin H$：$g^{-1}Hg\subseteq H$。
    - 【依据】第 3 步 $Hg\subseteq gH$ 两边左乘 $g^{-1}$。
5. 对 $g\in H$：$g^{-1}Hg\subseteq H$。
    - 【依据】$H$ 对乘法与逆封闭（子群的定义）。
6. $H\trianglelefteq G$。
    - 【依据】第 4、5 步给出对一切 $g$ 有 $g^{-1}Hg\subseteq H$；$g$ 取遍 $G$ 时 $g^{-1}$ 也取遍 $G$；正规子群的定义（只验证包含即可）。

### <a id="f-04"></a>F-04 阶互素的子群交平凡
<!-- gen:start -->
<details><summary>被引用于 9 处</summary>

**基础事实**：[G-09 逐步版 第 4 步](#g-09-4)

**hw06 Diff**：[G-11 卡 第 4 步](batches/hw06-diff.md#g-11-4)

**hw06 逐步**：[(4) 第 7 步](batches/hw06-stepwise.md#p-4-7) · [(5) 第 5 步](batches/hw06-stepwise.md#p-5-5)

**hw02 Diff**：[拆解表 (2)](batches/hw02-diff.md#tbl-2) · [SKIP](batches/hw02-diff.md#skip) · [专题 C](batches/hw02-diff.md#topic-c) · [附录 (2)](batches/hw02-diff.md#app-2)

**hw02 逐步**：[(2)](batches/hw02-stepwise.md#p-2)

</details>
<!-- gen:end -->

**命题：** $H,K\le G$ 有限，$\gcd(\lvert H\rvert,\lvert K\rvert)=1$ ⇒ $H\cap K=\{e\}$。

**证明：**
1. $H\cap K$ 是 $H$ 的子群，也是 $K$ 的子群。
    - 【依据】子群之交是子群。
2. $\lvert H\cap K\rvert$ 同时整除 $\lvert H\rvert$ 与 $\lvert K\rvert$。
    - 【依据】Lagrange 定理（子群的阶整除群的阶），分别在 $H$、$K$ 中使用。
3. $\lvert H\cap K\rvert=1$，即 $H\cap K=\{e\}$。
    - 【依据】第 2 步；$\gcd(\lvert H\rvert,\lvert K\rvert)=1$，公因数只能是 1。

### <a id="f-05"></a>F-05 素数阶群循环
<!-- gen:start -->
<details><summary>被引用于 12 处</summary>

**基础事实**：[G-04 逐步版 第 7 步](#g-04-7)

**hw06 Diff**：[G-17 卡 第 10 步](batches/hw06-diff.md#g-17-10) · [G-11 卡 第 11 步](batches/hw06-diff.md#g-11-11) · [G-11 卡 第 14 步](batches/hw06-diff.md#g-11-14)

**hw06 逐步**：[(4) 第 6 步](batches/hw06-stepwise.md#p-4-6) · [(5) 第 8 步](batches/hw06-stepwise.md#p-5-8)

**hw05 Diff**：[G-02 卡 第 8 步](batches/hw05-diff.md#g-02-8) · [G-29 补丁 第 3 步](batches/hw05-diff.md#patch-g-29-3)

**hw05 逐步**：[(S6) 第 3 步](batches/hw05-stepwise.md#p-s6-3)

**hw02 Diff**：[G-05 补丁 第 5 步](batches/hw02-diff.md#patch-g-05-5)

**hw03 Diff**：[G-41 卡 第 9 步](batches/hw03-diff.md#g-41-9)

**hw03 逐步**：[(S4) 第 5 步](batches/hw03-stepwise.md#p-s4-5)

</details>
<!-- gen:end -->

**命题：** $\lvert G\rvert=p$（素数）⇒ 对任一 $x\neq e$，$G=\langle x\rangle$。

**证明：**
1. <a id="f-05-1"></a>$\operatorname{ord}x\in\{1,p\}$。
    - 【依据】[F-01](#f-01)（有限群中元素的阶整除群的阶）；$p$ 是素数。
2. $\operatorname{ord}x\neq1$，所以 $\operatorname{ord}x=p$。
    - 【依据】$x\neq e$，而阶为 1 意味着 $x^1=e$。
3. <a id="f-05-3"></a>$\lvert\langle x\rangle\rvert=p=\lvert G\rvert$，所以 $\langle x\rangle=G$。
    - 【依据】[F-01](#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；有限集的子集与它等大则相等。

### <a id="f-06"></a>F-06 $\mathbb Z_n$ 中元素的阶
<!-- gen:start -->
<details><summary>被引用于 12 处</summary>

**hw06 逐步**：[(11) 第 7 步](batches/hw06-stepwise.md#p-11-7) · [(11) 第 8 步](batches/hw06-stepwise.md#p-11-8)

**hw05 Diff**：[G-33 卡 第 8 步](batches/hw05-diff.md#g-33-8)

**hw02 Diff**：[G-36 卡 第 1 步](batches/hw02-diff.md#g-36-1) · [专题 B](batches/hw02-diff.md#topic-b)

**hw02 逐步**：[(4) 第 2 步](batches/hw02-stepwise.md#p-4-2)

**hw03 Diff**：[G-41 卡 第 6 步](batches/hw03-diff.md#g-41-6) · [G-41 卡 第 8 步](batches/hw03-diff.md#g-41-8)

**hw03 逐步**：[(3) 第 5 步](batches/hw03-stepwise.md#p-3-5) · [(S4) 第 2 步](batches/hw03-stepwise.md#p-s4-2)

**hw07 Diff**：[G-49 卡 第 4 步](batches/hw07-diff.md#g-49-4)

**hw07 逐步**：[(S5) 第 1 步](batches/hw07-stepwise.md#p-s5-1)

</details>
<!-- gen:end -->

**命题：** 在 $\mathbb Z_n=\{0,1,\dots,n-1\}$（模 $n$ 加法）中，$\operatorname{ord}b=n/\gcd(b,n)$（约定 $\gcd(0,n)=n$）；$b$ 是生成元 $\iff\gcd(b,n)=1$。

**证明：**
1. 记 $d=\gcd(b,n)$，$n=dn'$，$b=db'$，则 $\gcd(n',b')=1$。
    - 【依据】初等数论（除去最大公因数后两数互素）。
2. 对正整数 $k$：$kb\equiv0\pmod n\iff n\mid kb\iff n'\mid kb'\iff n'\mid k$。
    - 【依据】同余的定义；两边约去 $d$；Euclid 引理（$n'\mid kb'$ 且 $\gcd(n',b')=1$ ⇒ $n'\mid k$）。
3. 使 $kb=0$ 的最小正整数 $k$ 是 $n'$，即 $\operatorname{ord}b=n/d$。
    - 【依据】第 2 步；阶的定义（加法记号下是使 $kb=0$ 的最小正整数 $k$）。
4. <a id="f-06-4"></a>$b$ 生成 $\mathbb Z_n\iff\lvert\langle b\rangle\rvert=n\iff\operatorname{ord}b=n\iff d=1$。
    - 【依据】[F-01](#f-01)（$\lvert\langle b\rangle\rvert=\operatorname{ord}b$）；第 3 步。

### <a id="f-07"></a>F-07 无不动点的对合是不交对换之积
<!-- gen:start -->
<details><summary>被引用于 1 处</summary>

**hw06 逐步**：[(1) 第 6 步](batches/hw06-stepwise.md#p-1-6)

</details>
<!-- gen:end -->

**命题：** $X$ 为 $2n$ 元集，$\sigma\in\operatorname{Sym}(X)$，$\sigma^2=\mathrm{id}$ 且 $\sigma$ 没有不动点 ⇒ $\sigma$ 是 $n$ 个互不相交的对换之积。

**证明：**
1. 群 $\langle\sigma\rangle=\{\mathrm{id},\sigma\}$ 作用于 $X$，$x$ 的轨道是 $\{x,\sigma(x)\}$。
    - 【依据】$\sigma^2=\mathrm{id}$；轨道的定义。
2. 每条轨道恰有 2 个元素。
    - 【依据】$\sigma(x)\neq x$（没有不动点）。
3. 轨道把 $X$ 划分成 $2n/2=n$ 块：$\{x_1,\sigma(x_1)\},\dots,\{x_n,\sigma(x_n)\}$。
    - 【依据】轨道划分（轨道两两不交、并起来是 $X$）；第 2 步。
4. 令 $\tau=(x_1\ \sigma(x_1))\cdots(x_n\ \sigma(x_n))$，这些对换两两不交，且 $\tau$ 与 $\sigma$ 在每个点上取值相同，所以 $\sigma=\tau$。
    - 【依据】第 3 步；不交对换各自只移动自己的两个点：对 $y=x_i$ 有 $\tau(y)=\sigma(x_i)=\sigma(y)$，对 $y=\sigma(x_i)$ 有 $\tau(y)=x_i=\sigma^2(x_i)=\sigma(y)$。

### <a id="f-08"></a>F-08 作用与到对称群的同态
<!-- gen:start -->
<details><summary>被引用于 22 处</summary>

**基础事实**：[G-02 逐步版 第 1 步](#g-02-1)

**hw06 Diff**：[G-17 卡 第 2 步](batches/hw06-diff.md#g-17-2) · [G-18 卡 第 12 步](batches/hw06-diff.md#g-18-12)

**hw06 逐步**：[(1) 第 2 步](batches/hw06-stepwise.md#p-1-2) · [(6) 第 6 步](batches/hw06-stepwise.md#p-6-6)

**hw04 Diff**：[G-28 卡 第 6 步](batches/hw04-diff.md#g-28-6) · [G-28 卡 第 9 步](batches/hw04-diff.md#g-28-9) · [G-28 卡 第 14 步](batches/hw04-diff.md#g-28-14) · [G-30 卡 第 4 步](batches/hw04-diff.md#g-30-4)

**hw05 Diff**：[G-02 卡 第 1 步](batches/hw05-diff.md#g-02-1) · [G-33 卡 第 3 步](batches/hw05-diff.md#g-33-3) · [G-33 卡 第 5 步](batches/hw05-diff.md#g-33-5) · [G-33 卡](batches/hw05-diff.md#g-33) · [G-34 卡 第 1 步](batches/hw05-diff.md#g-34-1) · [G-28 补丁 第 4 步](batches/hw05-diff.md#patch-g-28-4) · [G-17 补丁 第 6 步](batches/hw05-diff.md#patch-g-17-6)

**hw05 逐步**：[(1) 第 1 步](batches/hw05-stepwise.md#p-1-1) · [(2) 第 1 步](batches/hw05-stepwise.md#p-2-1) · [(S2) 第 6 步](batches/hw05-stepwise.md#p-s2-6) · [(S3) 第 1 步](batches/hw05-stepwise.md#p-s3-1) · [(S4) 第 1 步](batches/hw05-stepwise.md#p-s4-1)

**hw03 逐步**：[(S3) 第 2 步](batches/hw03-stepwise.md#p-s3-2)

</details>
<!-- gen:end -->

**命题：** (i) 群 $G$ 在集合 $X$ 上的作用给出同态 $\rho:G\to\operatorname{Sym}(X)$，$\rho(g)(x)=g\cdot x$。(ii) 左乘作用于 $G$ 本身给出单同态 $\lambda:G\to\operatorname{Sym}(G)$（左正则表示）。(iii) 设 $H\le G$，左乘作用 $g\cdot xH=gxH$ 定义良好；它给出的同态的核为 $K=\bigcap_{x\in G}xHx^{-1}$，且 $K\le H$，$K\trianglelefteq G$。

**证明：**
1. $\rho(g)$ 是双射，逆为 $\rho(g^{-1})$。
    - 【依据】作用公理：$g\cdot(g^{-1}\cdot x)=(gg^{-1})\cdot x=e\cdot x=x$；另一侧 $g^{-1}\cdot(g\cdot x)=(g^{-1}g)\cdot x=x$。
2. $\rho(gh)=\rho(g)\rho(h)$，所以 $\rho$ 是同态。
    - 【依据】作用公理 $(gh)\cdot x=g\cdot(h\cdot x)$。
3. 左乘 $g\cdot x=gx$ 满足作用公理，于是得到同态 $\lambda$。
    - 【依据】$ex=x$；结合律 $(gh)x=g(hx)$；第 1、2 步。
4. 若 $\lambda(g)=\mathrm{id}$，则 $g=ge=e$，所以 $\ker\lambda=\{e\}$，$\lambda$ 是单射。
    - 【依据】把 $\lambda(g)$ 作用在 $e$ 上；同态单射 $\iff$ 核平凡。
5. 若 $xH=yH$，则 $gxH=gyH$，所以 $g\cdot xH=gxH$ 定义良好；且 $e\cdot xH=xH$，$(gh)\cdot xH=g\cdot(hxH)$，满足作用公理。
    - 【依据】陪集相等的判别（$xH=yH\iff x^{-1}y\in H$），而 $(gx)^{-1}(gy)=x^{-1}y$；结合律。
6. $g\in\ker\iff$ 对一切 $x$ 有 $gxH=xH\iff$ 对一切 $x$ 有 $x^{-1}gx\in H\iff$ 对一切 $x$ 有 $g\in xHx^{-1}$。所以核为 $\bigcap_x xHx^{-1}$。
    - 【依据】陪集相等的判别（取 $a=x$，$b=gx$：$xH=gxH\iff x^{-1}gx\in H$）。
7. 取 $x=e$ 得 $K\subseteq H$；$K$ 是同态的核，所以 $K\trianglelefteq G$。
    - 【依据】第 6 步；同态的核是正规子群。

### <a id="f-09"></a>F-09 正规化子
<!-- gen:start -->
<details><summary>被引用于 32 处</summary>

**hw06 Diff**：[G-18 卡 第 6 步](batches/hw06-diff.md#g-18-6) · [G-18 卡 第 15 步](batches/hw06-diff.md#g-18-15) · [G-21 卡 第 6 步](batches/hw06-diff.md#g-21-6) · [G-22 卡 第 1 步](batches/hw06-diff.md#g-22-1) · [G-22 卡 第 5 步](batches/hw06-diff.md#g-22-5) · [G-22 卡 第 6 步](batches/hw06-diff.md#g-22-6) · [G-22 卡 第 8 步](batches/hw06-diff.md#g-22-8) · [G-22 卡 第 9 步](batches/hw06-diff.md#g-22-9) · [G-22 卡 第 10 步](batches/hw06-diff.md#g-22-10) · [G-22 卡 第 11 步](batches/hw06-diff.md#g-22-11) · [G-22 卡 第 14 步](batches/hw06-diff.md#g-22-14) · [G-14 补丁 第 3 步](batches/hw06-diff.md#patch-g-14-3)

**hw06 逐步**：[(2) 第 3 步](batches/hw06-stepwise.md#p-2-3) · [(2) 第 4 步](batches/hw06-stepwise.md#p-2-4) · [(2) 第 6 步](batches/hw06-stepwise.md#p-2-6) · [(6) 第 5 步](batches/hw06-stepwise.md#p-6-5) · [(7) 第 1 步](batches/hw06-stepwise.md#p-7-1)

**hw04 Diff**：[拆解表 (3)](batches/hw04-diff.md#tbl-3) · [G-28 卡 第 13 步](batches/hw04-diff.md#g-28-13) · [G-30 卡 第 1 步](batches/hw04-diff.md#g-30-1) · [SKIP](batches/hw04-diff.md#skip) · [附录 (3)](batches/hw04-diff.md#app-3)

**hw04 逐步**：[(3) 第 6 步](batches/hw04-stepwise.md#p-3-6) · [(3)](batches/hw04-stepwise.md#p-3) · [(S4) 第 2 步](batches/hw04-stepwise.md#p-s4-2)

**hw02 Diff**：[拆解表 (8)](batches/hw02-diff.md#tbl-8) · [G-05 补丁 第 6 步](batches/hw02-diff.md#patch-g-05-6) · [SKIP](batches/hw02-diff.md#skip) · [专题 D](batches/hw02-diff.md#topic-d)

**hw02 逐步**：[(8) 第 3 步](batches/hw02-stepwise.md#p-8-3) · [(8) 第 4 步](batches/hw02-stepwise.md#p-8-4) · [(8) 第 7 步](batches/hw02-stepwise.md#p-8-7)

</details>
<!-- gen:end -->

**命题：** 设 $H\le G$。(i) $N_G(H)$ 是子群，$H\le N_G(H)$，且 $H\trianglelefteq N_G(H)$。(ii) $H\trianglelefteq G\iff N_G(H)=G$。(iii) $g\cdot K=gKg^{-1}$ 是 $G$ 在其全体子群构成的集合上的作用，且 $\operatorname{Stab}(H)=N_G(H)$。

**证明：**
1. $e\in N_G(H)$；若 $g,k\in N_G(H)$，则 $(gk)H(gk)^{-1}=g(kHk^{-1})g^{-1}=gHg^{-1}=H$，且 $g^{-1}Hg=g^{-1}(gHg^{-1})g=H$。所以 $N_G(H)$ 是子群。
    - 【依据】正规化子的定义；$(gk)^{-1}=k^{-1}g^{-1}$；子群的定义（含 $e$、对乘法与逆封闭）。
2. 对 $h\in H$：$hHh^{-1}\subseteq H$ 且 $h^{-1}Hh\subseteq H$；后者左乘 $h$、右乘 $h^{-1}$ 得 $H\subseteq hHh^{-1}$。所以 $hHh^{-1}=H$，$H\le N_G(H)$。
    - 【依据】$H$ 对乘法与逆封闭。
3. $H\trianglelefteq N_G(H)$。
    - 【依据】第 2 步（$H$ 是 $N_G(H)$ 的子群）；正规化子的定义（$N_G(H)$ 中每个 $g$ 都满足 $gHg^{-1}=H$，这正是"$H$ 在 $N_G(H)$ 中正规"）。
4. $H\trianglelefteq G\iff$ 对一切 $g$ 有 $gHg^{-1}=H\iff N_G(H)=G$。
    - 【依据】正规子群的定义；正规化子的定义。
5. <a id="f-09-5"></a>对子群 $K$，$gKg^{-1}$ 仍是子群；$e\cdot K=K$，$(gk)\cdot K=g(kKk^{-1})g^{-1}=g\cdot(k\cdot K)$。所以这是一个作用。
    - 【依据】[F-02](#f-02)（共轭把子群映成同阶子群）；作用的定义。
6. $\operatorname{Stab}(H)=\{g:gHg^{-1}=H\}=N_G(H)$。
    - 【依据】稳定化子的定义；正规化子的定义。

### <a id="f-10"></a>F-10 Sylow 子群的遗传与共轭
<!-- gen:start -->
<details><summary>被引用于 6 处</summary>

**基础事实**：[F-11 第 3 步](#f-11-3)

**hw06 Diff**：[G-22 卡 第 1 步](batches/hw06-diff.md#g-22-1) · [G-22 卡 第 6 步](batches/hw06-diff.md#g-22-6) · [G-02 补丁 第 1 步](batches/hw06-diff.md#patch-g-02-1)

**hw06 逐步**：[(6) 第 4 步](batches/hw06-stepwise.md#p-6-4) · [(7) 第 2 步](batches/hw06-stepwise.md#p-7-2)

</details>
<!-- gen:end -->

**命题：** $G$ 有限，$P\in\mathrm{Syl}_p(G)$。(i) 若 $P\le H\le G$，则 $P\in\mathrm{Syl}_p(H)$。(ii) 对任意 $g\in G$，$gPg^{-1}\in\mathrm{Syl}_p(G)$。

**证明：**
1. 记 $\lvert G\rvert=p^am$，$p\nmid m$，则 $\lvert P\rvert=p^a$。
    - 【依据】Sylow 子群的定义（阶等于 $\lvert G\rvert$ 的 $p$-部分）。
2. $p^a\mid\lvert H\rvert$，且 $\lvert H\rvert\mid p^am$。
    - 【依据】Lagrange 定理，分别用于 $P\le H$ 与 $H\le G$。
3. $\lvert H\rvert$ 的 $p$-部分恰为 $p^a$。
    - 【依据】若 $p^{a+1}\mid\lvert H\rvert$，则由第 2 步 $p^{a+1}\mid p^am$，即 $p\mid m$，矛盾；整除的传递性。
4. $P\in\mathrm{Syl}_p(H)$。
    - 【依据】第 1、3 步（$P\le H$ 且 $\lvert P\rvert$ 等于 $\lvert H\rvert$ 的 $p$-部分）；Sylow 子群的定义。
5. <a id="f-10-5"></a>$gPg^{-1}$ 是 $G$ 的子群且阶为 $p^a$，所以 $gPg^{-1}\in\mathrm{Syl}_p(G)$。
    - 【依据】[F-02](#f-02)（共轭把子群映成同阶子群）；Sylow 子群的定义。

### <a id="f-11"></a>F-11 Sylow 子群正规 ⇔ 唯一
<!-- gen:start -->
<details><summary>被引用于 9 处</summary>

**hw06 Diff**：[G-22 卡 第 2 步](batches/hw06-diff.md#g-22-2) · [G-22 卡 第 12 步](batches/hw06-diff.md#g-22-12) · [G-11 卡 第 1 步](batches/hw06-diff.md#g-11-1) · [G-02 补丁 第 4 步](batches/hw06-diff.md#patch-g-02-4) · [G-03 补丁 第 3 步](batches/hw06-diff.md#patch-g-03-3)

**hw06 逐步**：[(4) 第 5 步](batches/hw06-stepwise.md#p-4-5) · [(5) 第 4 步](batches/hw06-stepwise.md#p-5-4) · [(6) 第 3 步](batches/hw06-stepwise.md#p-6-3) · [(7) 第 3 步](batches/hw06-stepwise.md#p-7-3)

</details>
<!-- gen:end -->

**命题：** $G$ 有限，$P\in\mathrm{Syl}_p(G)$，则 $P\trianglelefteq G\iff n_p=1$。

**证明：**
1. 设 $P\trianglelefteq G$，任取 $Q\in\mathrm{Syl}_p(G)$，则存在 $g$ 使 $Q=gPg^{-1}$。
    - 【依据】Sylow 第二定理（任意两个 Sylow $p$-子群共轭）。
2. $Q=gPg^{-1}=P$，所以 $\mathrm{Syl}_p(G)=\{P\}$，$n_p=1$。
    - 【依据】$P$ 正规（正规子群的定义）。
3. <a id="f-11-3"></a>反之设 $n_p=1$。对任意 $g$，$gPg^{-1}\in\mathrm{Syl}_p(G)=\{P\}$，所以 $gPg^{-1}=P$，$P\trianglelefteq G$。
    - 【依据】[F-10](#f-10)（Sylow 子群的共轭仍是 Sylow 子群）；正规子群的定义。

### <a id="f-12"></a>F-12 商群中元素的阶
<!-- gen:start -->
<details><summary>被引用于 5 处</summary>

**基础事实**：[F-26](#f-26)

**hw06 Diff**：[G-20 卡 第 1 步](batches/hw06-diff.md#g-20-1)

**hw06 逐步**：[(8) 第 7 步](batches/hw06-stepwise.md#p-8-7)

**hw02 Diff**：[G-20 补丁 第 2 步](batches/hw02-diff.md#patch-g-20-2)

**hw02 逐步**：[(11) 第 1 步](batches/hw02-stepwise.md#p-11-1)

</details>
<!-- gen:end -->

**命题：** $N\trianglelefteq G$，$x$ 的阶为有限的 $n$ ⇒ $\operatorname{ord}(xN)\mid n$。

**证明：**
1. $(xN)^n=x^nN=eN=N$。
    - 【依据】商群运算 $(xN)(yN)=xyN$，对 $n$ 归纳；$x^n=e$。
2. <a id="f-12-2"></a>$\operatorname{ord}(xN)\mid n$。
    - 【依据】[F-01](#f-01)（$y^m=e\iff\operatorname{ord}y\mid m$），在群 $G/N$ 中对 $y=xN$ 使用（$N$ 是 $G/N$ 的单位元）。

### <a id="f-13"></a>F-13 交平凡时乘积表示唯一
<!-- gen:start -->
<details><summary>被引用于 2 处</summary>

**基础事实**：[G-08 逐步版 第 4 步](#g-08-4)

**hw06 逐步**：[(10) 第 7 步](batches/hw06-stepwise.md#p-10-7)

</details>
<!-- gen:end -->

**命题：** $H,K\le G$，$H\cap K=\{e\}$。若 $hk=h'k'$（$h,h'\in H$，$k,k'\in K$），则 $h=h'$，$k=k'$。

**证明：**
1. $h'^{-1}h=k'k^{-1}$。
    - 【依据】$hk=h'k'$ 两边左乘 $h'^{-1}$、右乘 $k^{-1}$。
2. 这个元素属于 $H\cap K=\{e\}$。
    - 【依据】左边属于 $H$，右边属于 $K$（子群对乘法与逆封闭）。
3. $h=h'$，$k=k'$。
    - 【依据】第 2 步：$h'^{-1}h=e$ 且 $k'k^{-1}=e$。

### <a id="f-14"></a>F-14 $n$ 阶循环群同构于 $\mathbb Z_n$
<!-- gen:start -->
<details><summary>被引用于 13 处</summary>

**hw06 Diff**：[G-23 卡 第 8 步](batches/hw06-diff.md#g-23-8) · [G-10 卡 第 9 步](batches/hw06-diff.md#g-10-9) · [G-11 卡 第 11 步](batches/hw06-diff.md#g-11-11) · [G-11 卡 第 15 步](batches/hw06-diff.md#g-11-15) · [G-11 卡 第 16 步](batches/hw06-diff.md#g-11-16) · [G-11 卡 第 17 步](batches/hw06-diff.md#g-11-17)

**hw06 逐步**：[(9) 第 9 步](batches/hw06-stepwise.md#p-9-9)

**hw02 Diff**：[G-36 卡 第 1 步](batches/hw02-diff.md#g-36-1) · [G-37 卡 第 4 步](batches/hw02-diff.md#g-37-4) · [专题 B](batches/hw02-diff.md#topic-b)

**hw02 逐步**：[(4) 第 2 步](batches/hw02-stepwise.md#p-4-2)

**hw03 Diff**：[G-41 卡 第 9 步](batches/hw03-diff.md#g-41-9)

**hw03 逐步**：[(S4) 第 5 步](batches/hw03-stepwise.md#p-s4-5)

</details>
<!-- gen:end -->

**命题：** $G=\langle g\rangle$，$\lvert G\rvert=n$ ⇒ $\psi:\mathbb Z_n\to G$，$\psi(k)=g^k$ 是同构。

**证明：**
1. <a id="f-14-1"></a>$\operatorname{ord}g=n$。
    - 【依据】[F-01](#f-01)（$\lvert\langle g\rangle\rvert=\operatorname{ord}g$）。
2. <a id="f-14-2"></a>$\psi$ 定义良好：$k\equiv k'\pmod n\Rightarrow g^k=g^{k'}$。
    - 【依据】[F-01](#f-01)（$g^i=g^j\iff i\equiv j\pmod{\operatorname{ord}g}$）。
3. $\psi(k+k')=g^{k+k'}=g^kg^{k'}=\psi(k)\psi(k')$。
    - 【依据】指数律；$\mathbb Z_n$ 中的加法是模 $n$ 加法，由第 2 步，取哪个代表元都不影响结果。
4. <a id="f-14-4"></a>$\psi$ 是单射；又 $\lvert\mathbb Z_n\rvert=\lvert G\rvert=n$，所以 $\psi$ 是双射，从而是同构。
    - 【依据】[F-01](#f-01)（$g^k=g^{k'}\Rightarrow k\equiv k'\pmod n$）；有限集之间、两边等大的单射是双射；同构的定义。

### <a id="f-15"></a>F-15 同构保持元素的阶与子群的阶
<!-- gen:start -->
<details><summary>被引用于 11 处</summary>

**基础事实**：[F-26](#f-26)

**hw06 Diff**：[G-17 卡 第 14 步](batches/hw06-diff.md#g-17-14) · [G-20 卡 第 9 步](batches/hw06-diff.md#g-20-9) · [G-22 卡 第 12 步](batches/hw06-diff.md#g-22-12) · [G-10 卡 第 5 步](batches/hw06-diff.md#g-10-5) · [G-03 补丁 第 2 步](batches/hw06-diff.md#patch-g-03-2)

**hw02 Diff**：[G-36 卡 第 1 步](batches/hw02-diff.md#g-36-1) · [G-03 补丁 第 1 步](batches/hw02-diff.md#patch-g-03-1)

**hw02 逐步**：[(4) 第 2 步](batches/hw02-stepwise.md#p-4-2)

**hw03 Diff**：[G-27 补丁 第 2 步](batches/hw03-diff.md#patch-g-27-2) · [专题 F](batches/hw03-diff.md#topic-f)

</details>
<!-- gen:end -->

**命题：** 设 $\varphi:G\to G'$ 是同构。(i) $\operatorname{ord}\varphi(x)=\operatorname{ord}x$（含阶无限的情形）。(ii) 若 $H\le G$，则 $\varphi(H)\le G'$ 且 $\lvert\varphi(H)\rvert=\lvert H\rvert$。(iii) 若 $H$ 是 $G$ 中唯一的 $k$ 阶子群，则 $H\operatorname{char}G$。

**证明：**
1. 对正整数 $m$：$\varphi(x)^m=\varphi(x^m)$。
    - 【依据】$\varphi$ 是同态，对 $m$ 归纳。
2. $\varphi(x)^m=e'\iff x^m=e$。
    - 【依据】第 1 步；$\varphi$ 是单射且 $\varphi(e)=e'$。
3. $\operatorname{ord}\varphi(x)=\operatorname{ord}x$。
    - 【依据】第 2 步：两者"使幂等于单位元的正整数"构成同一个集合，最小元相同；集合为空时两者的阶都无限（阶的定义）。
4. $\varphi(H)$ 是子群，且 $\lvert\varphi(H)\rvert=\lvert H\rvert$。
    - 【依据】同态像是子群；$\varphi$ 是单射。
5. 若 $H$ 是唯一的 $k$ 阶子群，则对 $G$ 的任一自同构 $\sigma$，$\sigma(H)$ 也是 $k$ 阶子群，所以 $\sigma(H)=H$，$H\operatorname{char}G$。
    - 【依据】第 4 步（自同构是 $G\to G$ 的同构）；特征子群的定义。

### <a id="f-16"></a>F-16 正规子群与子群之积
<!-- gen:start -->
<details><summary>被引用于 7 处</summary>

**hw06 Diff**：[G-11 卡 第 3 步](batches/hw06-diff.md#g-11-3) · [G-08 补丁 第 2 步](batches/hw06-diff.md#patch-g-08-2)

**hw05 Diff**：[G-32 卡 第 7 步](batches/hw05-diff.md#g-32-7)

**hw02 Diff**：[拆解表 (7)](batches/hw02-diff.md#tbl-7) · [G-38 卡 第 11 步](batches/hw02-diff.md#g-38-11)

**hw02 逐步**：[(6) 第 5 步](batches/hw02-stepwise.md#p-6-5) · [(7) 第 3 步](batches/hw02-stepwise.md#p-7-3)

</details>
<!-- gen:end -->

**命题：** (i) $N\trianglelefteq G$、$H\le G$ ⇒ $NH=HN$，且 $NH\le G$。(ii) $H,K\trianglelefteq G$ ⇒ $HK\trianglelefteq G$。

**证明：**
1. 对 $h\in H$、$n\in N$：$hn=(hnh^{-1})h\in NH$，所以 $HN\subseteq NH$。
    - 【依据】$hnh^{-1}\in N$（$N$ 正规）。
2. $nh=h(h^{-1}nh)\in HN$，所以 $NH\subseteq HN$。
    - 【依据】$h^{-1}nh\in N$（$N$ 正规）。
3. 对 $n_1h_1,n_2h_2\in NH$：$(n_1h_1)(n_2h_2)^{-1}=n_1(h_1h_2^{-1})n_2^{-1}$。
    - 【依据】$(xy)^{-1}=y^{-1}x^{-1}$。
4. $(h_1h_2^{-1})n_2^{-1}\in HN=NH$，记为 $n_3h_3$，则第 3 步的元素等于 $(n_1n_3)h_3\in NH$。
    - 【依据】第 1、2 步（$HN=NH$）；$N$ 对乘法封闭。
5. $NH\le G$。
    - 【依据】子群判别法（$NH$ 非空且对 $xy^{-1}$ 封闭）；第 3、4 步。
6. 若 $H,K\trianglelefteq G$，则 $HK\le G$，且 $g(hk)g^{-1}=(ghg^{-1})(gkg^{-1})\in HK$，所以 $HK\trianglelefteq G$。
    - 【依据】第 5 步（取 $N=H$，子群取 $K$）；在 $h$ 与 $k$ 之间插入 $g^{-1}g$；$H,K$ 正规；正规子群的定义（只验证包含即可）。

### <a id="f-17"></a>F-17 循环群的子群与同态像都循环
<!-- gen:start -->
<details><summary>被引用于 9 处</summary>

**基础事实**：[F-18 第 1 步](#f-18-1)

**hw06 Diff**：[G-17 卡 第 18 步](batches/hw06-diff.md#g-17-18) · [G-10 卡 第 4 步](batches/hw06-diff.md#g-10-4) · [G-11 卡 第 7 步](batches/hw06-diff.md#g-11-7) · [G-11 卡 第 8 步](batches/hw06-diff.md#g-11-8)

**hw03 Diff**：[G-40 卡 第 5 步](batches/hw03-diff.md#g-40-5) · [G-40 卡 第 6 步](batches/hw03-diff.md#g-40-6)

**hw03 逐步**：[(S5) 第 1 步](batches/hw03-stepwise.md#p-s5-1) · [(S5) 第 2 步](batches/hw03-stepwise.md#p-s5-2)

</details>
<!-- gen:end -->

**命题：** 设 $G=\langle g\rangle$。(i) $G$ 的每个子群都是循环群。(ii) 若 $\varphi:G\to G'$ 是同态，则 $\varphi(G)=\langle\varphi(g)\rangle$；特别地，商群 $G/N=\langle gN\rangle$。

**证明：**
1. 若 $H=\{e\}$，则 $H=\langle e\rangle$ 循环。
    - 【依据】循环群的定义。
2. 若 $H\neq\{e\}$，则有 $k\neq0$ 使 $g^k\in H$，从而 $g^{-k}\in H$；于是集合 $\{m>0:g^m\in H\}$ 非空，取其最小元 $m$。
    - 【依据】$H$ 中元素都是 $g$ 的幂（$G=\langle g\rangle$）；$H$ 对逆封闭；正整数集合的良序性。
3. 任取 $g^k\in H$，写 $k=qm+r$，$0\le r<m$，则 $g^r=g^k(g^m)^{-q}\in H$，所以 $r=0$。
    - 【依据】带余除法；$H$ 对乘法与逆封闭；$m$ 的最小性。
4. $H=\langle g^m\rangle$，循环。
    - 【依据】第 3 步给出 $H\subseteq\langle g^m\rangle$；$g^m\in H$ 给出反包含。
5. $\varphi(G)$ 中每个元素 $\varphi(g^k)=\varphi(g)^k$，所以 $\varphi(G)=\langle\varphi(g)\rangle$。
    - 【依据】同态保持幂（对 $k\ge0$ 归纳，负幂用 $\varphi(x^{-1})=\varphi(x)^{-1}$）。
6. $G/N$ 是满同态 $\pi(x)=xN$ 的像，所以 $G/N=\langle gN\rangle$。
    - 【依据】商群运算 $(xN)(yN)=xyN$ 说明 $\pi$ 是满同态；第 5 步。

### <a id="f-18"></a>F-18 无限循环群与 $\mathbb Z$ 的子群
<!-- gen:start -->
<details><summary>被引用于 6 处</summary>

**基础事实**：[F-34 第 1 步](#f-34-1)

**hw06 Diff**：[G-10 卡 第 5 步](batches/hw06-diff.md#g-10-5) · [G-10 卡 第 6 步](batches/hw06-diff.md#g-10-6)

**hw02 Diff**：[G-36 卡 第 10 步](batches/hw02-diff.md#g-36-10) · [专题 C](batches/hw02-diff.md#topic-c)

**hw02 逐步**：[(5) 第 5 步](batches/hw02-stepwise.md#p-5-5)

</details>
<!-- gen:end -->

**命题：** (i) $\mathbb Z$ 的子群都形如 $m\mathbb Z$（$m\ge0$）。(ii) 无限循环群 $G=\langle g\rangle$ 同构于 $\mathbb Z$。(iii) $m,n\neq0$ 时 $m\mathbb Z\cap n\mathbb Z\neq\{0\}$。

**证明：**
1. <a id="f-18-1"></a>$\mathbb Z=\langle1\rangle$，所以每个子群都是某个 $\langle m\rangle=m\mathbb Z$，且可取 $m\ge0$。
    - 【依据】[F-17](#f-17)（循环群的子群循环）；$\langle m\rangle=\langle-m\rangle$。
2. $\psi:\mathbb Z\to G$，$\psi(k)=g^k$ 是满同态。
    - 【依据】指数律；$G=\langle g\rangle=\{g^k:k\in\mathbb Z\}$。
3. <a id="f-18-3"></a>$\psi$ 是单射：若 $g^k=g^{k'}$ 而 $k\neq k'$，则 $g^{\lvert k-k'\rvert}=e$，$g$ 的阶有限，于是 $\langle g\rangle$ 有限，矛盾。
    - 【依据】[F-01](#f-01)（阶为 $n$ 时 $\lvert\langle g\rangle\rvert=n$）；$G$ 无限。
4. $\psi$ 是同构，$G\cong\mathbb Z$。
    - 【依据】第 2、3 步；同构的定义。
5. $m,n\neq0$ 时 $mn\in m\mathbb Z\cap n\mathbb Z$，且 $mn\neq0$。
    - 【依据】$mn=n\cdot m=m\cdot n$；$\mathbb Z$ 中没有零因子。

### <a id="f-19"></a>F-19 轮换的符号
<!-- gen:start -->
<details><summary>被引用于 16 处</summary>

**基础事实**：[F-20 第 6 步](#f-20-6) · [F-29 第 1 步](#f-29-1)

**hw04 Diff**：[G-25 卡](batches/hw04-diff.md#g-25) · [G-26 卡 第 10 步](batches/hw04-diff.md#g-26-10) · [G-26 卡 第 15 步](batches/hw04-diff.md#g-26-15) · [G-27 卡 第 9 步](batches/hw04-diff.md#g-27-9)

**hw04 逐步**：[(1) 第 5 步](batches/hw04-stepwise.md#p-1-5) · [(S1) 第 1 步](batches/hw04-stepwise.md#p-s1-1)

**hw03 Diff**：[G-42 卡 第 3 步](batches/hw03-diff.md#g-42-3) · [G-43 卡 第 6 步](batches/hw03-diff.md#g-43-6) · [G-43 卡 第 8 步](batches/hw03-diff.md#g-43-8) · [专题 H](batches/hw03-diff.md#topic-h)

**hw03 逐步**：[(4) 第 4 步](batches/hw03-stepwise.md#p-4-4) · [(4) 第 10 步](batches/hw03-stepwise.md#p-4-10) · [(5) 第 4 步](batches/hw03-stepwise.md#p-5-4) · [(S8) 第 1 步](batches/hw03-stepwise.md#p-s8-1)

</details>
<!-- gen:end -->

**命题：** 设 $m\ge2$，$m$-轮换 $(a_1\,a_2\,\cdots\,a_m)=(a_1\,a_m)(a_1\,a_{m-1})\cdots(a_1\,a_2)$（置换从右往左合成），所以 $\mathrm{sgn}(a_1\,\cdots\,a_m)=(-1)^{m-1}$。（$m=1$ 时 $1$-轮换就是恒等置换，即空乘积，符号为 $1=(-1)^0$，公式同样成立。）

**证明：**
1. 右边把 $a_1\mapsto a_2$：从右往左作用，最右的 $(a_1\,a_2)$ 先把 $a_1$ 送到 $a_2$；其后的 $(a_1\,a_j)$（$j\ge3$）都固定 $a_2$，所以最终像为 $a_2$。
    - 【依据】逐点计算（每个 $(a_1\,a_j)$ 作为置换都移动 $a_1$，但追踪的点在第一步之后已经是 $a_2$）。
2. 对 $2\le i\le m-1$，右边把 $a_i\mapsto a_{i+1}$：$(a_1\,a_i)$ 把 $a_i$ 送到 $a_1$，紧接着 $(a_1\,a_{i+1})$ 把 $a_1$ 送到 $a_{i+1}$，其余对换不动这些点。
    - 【依据】逐点计算。
3. 右边把 $a_m\mapsto a_1$（只有最左的 $(a_1\,a_m)$ 移动 $a_m$），其余点都不动。所以两边相等。
    - 【依据】逐点计算；第 1、2 步。
4. $\mathrm{sgn}(a_1\,\cdots\,a_m)=(-1)^{m-1}$。
    - 【依据】置换奇偶性定理（$\mathrm{sgn}$ 是同态，对换的符号为 $-1$）；第 3 步中共 $m-1$ 个对换。

### <a id="f-20"></a>F-20 左正则表示中 $\lambda_g$ 的轮换型
<!-- gen:start -->
<details><summary>被引用于 2 处</summary>

**hw06 Diff**：[G-17 卡 第 3 步](batches/hw06-diff.md#g-17-3)

**hw05 Diff**：[G-28 补丁](batches/hw05-diff.md#patch-g-28)

</details>
<!-- gen:end -->

**命题：** 设 $G$ 有限，$g\in G$，$\operatorname{ord}g=m$。则 $\lambda_g(x)=gx$ 是 $\lvert G\rvert/m$ 个互不相交的 $m$-轮换之积，$\mathrm{sgn}(\lambda_g)=(-1)^{(m-1)\lvert G\rvert/m}$（对 $G$ 的元素编号后计算）。

**证明：**
1. <a id="f-20-1"></a>$\langle g\rangle$ 以左乘作用于 $G$，$x$ 的轨道是 $\langle g\rangle x=\{x,gx,\dots,g^{m-1}x\}$。
    - 【依据】[F-01](#f-01)（$\langle g\rangle=\{e,g,\dots,g^{m-1}\}$）；轨道的定义。
2. <a id="f-20-2"></a>每条轨道恰有 $m$ 个元素。
    - 【依据】$e,g,\dots,g^{m-1}$ 互不相同（[F-01](#f-01)）；右乘 $x$ 是单射（消去律）。
3. 轨道共 $\lvert G\rvert/m$ 条。
    - 【依据】轨道划分；第 2 步。
4. 在轨道 $\{x,gx,\dots,g^{m-1}x\}$ 上，$\lambda_g$ 是 $m$-轮换 $(x\ gx\ \cdots\ g^{m-1}x)$。
    - 【依据】$\lambda_g(g^ix)=g^{i+1}x$；$\lambda_g(g^{m-1}x)=g^mx=x$（$g^m=e$）。
5. $\lambda_g$ 是这 $\lvert G\rvert/m$ 个不交 $m$-轮换之积。
    - 【依据】第 3、4 步；不交轮换各自只移动自己轨道里的点。
6. <a id="f-20-6"></a>$\mathrm{sgn}(\lambda_g)=(-1)^{(m-1)\lvert G\rvert/m}$。
    - 【依据】[F-19](#f-19)（$m$-轮换的符号为 $(-1)^{m-1}$）；置换奇偶性定理（$\mathrm{sgn}$ 是同态）；第 5 步。

### <a id="f-21"></a>F-21 满足 $x^2=e$ 的有限交换群
<!-- gen:start -->
<details><summary>被引用于 3 处</summary>

**hw06 Diff**：[G-19 卡 第 7 步](batches/hw06-diff.md#g-19-7)

**hw03 Diff**：[G-40 卡 第 9 步](batches/hw03-diff.md#g-40-9)

**hw03 逐步**：[(S5) 第 5 步](batches/hw03-stepwise.md#p-s5-5)

</details>
<!-- gen:end -->

**命题：** 设 $G$ 是有限交换群，且对一切 $x\in G$ 有 $x^2=e$，则 $G\cong\mathbb Z_2^n$，其中 $\lvert G\rvert=2^n$。

**证明：**
1. 把 $G$ 写成加法，则对一切 $x$ 有 $2x=0$。规定 $\mathbb F_2=\{0,1\}$ 的数乘 $0\cdot x=0$、$1\cdot x=x$，则 $G$ 是 $\mathbb F_2$-向量空间。
    - 【依据】逐条验证向量空间公理：加法交换来自 $G$ 交换；$(a+b)x=ax+bx$ 只有 $a=b=1$ 时非平凡，此时左边 $=0\cdot x=0$，右边 $=2x=0$；其余公理直接验证。
2. $G$ 是有限维的，所以作为向量空间 $G\cong\mathbb F_2^n$，$\lvert G\rvert=2^n$。
    - 【依据】$G$ 有限，所以有限维；线性代数（有限维向量空间有基；$n$ 维 $F$-空间同构于 $F^n$）。
3. 这个向量空间同构保持加法，所以也是群同构 $G\cong\mathbb Z_2^n$。
    - 【依据】$\mathbb F_2^n$ 的加法就是 $\mathbb Z_2^n$ 的逐分量加法；同构的定义。

### <a id="f-22"></a>F-22 共轭作用于元素
<!-- gen:start -->
<details><summary>被引用于 24 处</summary>

**基础事实**：[F-25 第 5 步](#f-25-5) · [F-25 第 6 步](#f-25-6)

**hw04 Diff**：[拆解表 (2)](batches/hw04-diff.md#tbl-2) · [G-25 卡 第 11 步](batches/hw04-diff.md#g-25-11) · [G-26 卡 第 2 步](batches/hw04-diff.md#g-26-2) · [G-27 卡 第 1 步](batches/hw04-diff.md#g-27-1) · [G-27 卡 第 3 步](batches/hw04-diff.md#g-27-3) · [G-28 卡 第 12 步](batches/hw04-diff.md#g-28-12) · [G-29 卡 第 6 步](batches/hw04-diff.md#g-29-6) · [SKIP](batches/hw04-diff.md#skip) · [附录 (2)](batches/hw04-diff.md#app-2)

**hw04 逐步**：[(1) 第 11 步](batches/hw04-stepwise.md#p-1-11) · [(2)](batches/hw04-stepwise.md#p-2) · [(S3) 第 6 步](batches/hw04-stepwise.md#p-s3-6) · [(S5) 第 8 步](batches/hw04-stepwise.md#p-s5-8)

**hw05 Diff**：[G-31 卡 第 1 步](batches/hw05-diff.md#g-31-1) · [G-31 卡 第 5 步](batches/hw05-diff.md#g-31-5) · [G-29 补丁 第 2 步](batches/hw05-diff.md#patch-g-29-2)

**hw05 逐步**：[(3) 第 1 步](batches/hw05-stepwise.md#p-3-1) · [(3) 第 2 步](batches/hw05-stepwise.md#p-3-2) · [(4) 第 1 步](batches/hw05-stepwise.md#p-4-1) · [(4) 第 3 步](batches/hw05-stepwise.md#p-4-3) · [(S6) 第 2 步](batches/hw05-stepwise.md#p-s6-2)

**hw03 逐步**：[(S3) 第 2 步](batches/hw03-stepwise.md#p-s3-2)

</details>
<!-- gen:end -->

**命题：** (i) $g.a=gag^{-1}$ 是 $G$ 在集合 $G$ 上的作用；对子群 $H\le G$，$h.a=hah^{-1}$（$h\in H$）是 $H$ 在 $G$ 上的作用。(ii) 在 $G$ 的作用下，$a$ 的轨道是共轭类 $\operatorname{cl}(a)$，稳定化子是中心化子 $C_G(a)$；在 $H$ 的作用下，$a$ 的轨道是 $a^H$，稳定化子是 $C_H(a)=H\cap C_G(a)$。(iii) 共轭类两两相等或不交，并起来是 $G$；$a\in\operatorname{cl}(a)$；$a\in Z(G)\iff\operatorname{cl}(a)=\{a\}$。(iv) $G$ 有限时 $\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$，它整除 $\lvert G\rvert$；$H$ 有限时 $\lvert a^H\rvert=[H:C_H(a)]$。

**证明：**
1. $e.a=a$；$(gh).a=(gh)a(gh)^{-1}=g(hah^{-1})g^{-1}=g.(h.a)$。所以这是作用；$g$ 只取 $H$ 中的元素时，两条公理仍然成立。
    - 【依据】$(gh)^{-1}=h^{-1}g^{-1}$；结合律；作用的定义。
2. $a$ 的 $G$-轨道是 $\{gag^{-1}:g\in G\}=\operatorname{cl}(a)$，$H$-轨道是 $a^H$。
    - 【依据】轨道的定义；共轭类的定义。
3. $gag^{-1}=a\iff ga=ag$，所以 $G$-稳定化子是 $C_G(a)$，$H$-稳定化子是 $\{h\in H:ha=ah\}=H\cap C_G(a)$。
    - 【依据】两边右乘 $g$；中心化子的定义。
4. 共轭类就是这个作用的轨道，所以两两相等或不交、并起来是 $G$；$a=eae^{-1}\in\operatorname{cl}(a)$。
    - 【依据】轨道划分；第 2 步。
5. $\operatorname{cl}(a)=\{a\}\iff$ 对一切 $g$ 有 $gag^{-1}=a\iff a\in Z(G)$。
    - 【依据】第 3 步；中心的定义。
6. $G$ 有限时 $\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$，它整除 $\lvert G\rvert$；$H$ 有限时 $\lvert a^H\rvert=[H:C_H(a)]$。
    - 【依据】轨道-稳定化子定理；Lagrange；第 3 步。

### <a id="f-23"></a>F-23 $k$-轮换在其支撑上的中心化子
<!-- gen:start -->
<details><summary>被引用于 2 处</summary>

**索引**：[G-26 条目](lemma-library.md#g-26)

**hw04 Diff**：[G-26 卡 第 14 步](batches/hw04-diff.md#g-26-14)

</details>
<!-- gen:end -->

**命题：** 设 $k\ge1$，$S=\{a_1,\dots,a_k\}$，$c=(a_1\,a_2\,\cdots\,a_k)\in\operatorname{Sym}(S)$（$k=1$ 时 $c=\mathrm{id}$）。若 $\sigma\in\operatorname{Sym}(S)$ 满足 $\sigma c=c\sigma$，则存在整数 $t$ 使 $\sigma=c^t$。

**证明：**
1. 下标按模 $k$ 理解，则 $c(a_i)=a_{i+1}$，进而 $c^t(a_i)=a_{i+t}$。
    - 【依据】轮换的定义；对 $t$ 归纳。
2. $\sigma(a_1)\in S$，写 $\sigma(a_1)=a_{1+t}$。
    - 【依据】$\sigma$ 是 $S$ 上的置换。
3. 对一切 $i$，$\sigma(a_i)=a_{i+t}$。
    - 【依据】对 $i$ 归纳：$i=1$ 即第 2 步；$\sigma(a_{i+1})=\sigma(c(a_i))=c(\sigma(a_i))=c(a_{i+t})=a_{i+1+t}$（$\sigma c=c\sigma$）。
4. $\sigma=c^t$。
    - 【依据】第 1、3 步：两者在 $S$ 的每个点上取值相同。

### <a id="f-24"></a>F-24 $D_n$ 中的共轭公式
<!-- gen:start -->
<details><summary>被引用于 8 处</summary>

**hw04 Diff**：[附录 (S5)](batches/hw04-diff.md#app-s5)

**hw04 逐步**：[(S5) 第 1 步](batches/hw04-stepwise.md#p-s5-1)

**hw05 Diff**：[G-29 补丁 第 7 步](batches/hw05-diff.md#patch-g-29-7)

**hw05 逐步**：[(S2) 第 6 步](batches/hw05-stepwise.md#p-s2-6) · [(S6) 第 5 步](batches/hw05-stepwise.md#p-s6-5)

**hw03 Diff**：[G-40 卡 第 9 步](batches/hw03-diff.md#g-40-9)

**hw03 逐步**：[(S5) 第 4 步](batches/hw03-stepwise.md#p-s5-4) · [(S9) 第 7 步](batches/hw03-stepwise.md#p-s9-7)

</details>
<!-- gen:end -->

**命题：** 在 $D_n$（$n\ge3$）中，对一切整数 $i,j$：(i) $sr^i=r^{-i}s$，$(r^is)^2=e$；(ii) $r^jr^ir^{-j}=r^i$，$(r^js)r^i(r^js)^{-1}=r^{-i}$；(iii) $r^j(r^is)r^{-j}=r^{i+2j}s$，$(r^js)(r^is)(r^js)^{-1}=r^{2j-i}s$；(iv) $n$ 奇时 $Z(D_n)=\{e\}$，$n$ 偶时 $Z(D_n)=\{e,r^{n/2}\}$。

**证明：**
1. <a id="f-24-1"></a>$sr^is^{-1}=(srs^{-1})^i=r^{-i}$，所以 $sr^i=r^{-i}s$。
    - 【依据】[F-02](#f-02)（$c_s$ 是同态，保持整数次幂）；$srs^{-1}=r^{-1}$（$D_n$ 的定义）。
2. $(r^is)^2=r^i(sr^i)s=r^ir^{-i}s^2=e$，所以 $(r^is)^{-1}=r^is$。
    - 【依据】第 1 步；$s^2=e$。
3. $r^jr^ir^{-j}=r^i$；$(r^js)r^i(r^js)^{-1}=r^js\,r^i\,r^js=r^j(sr^{i+j})s=r^jr^{-(i+j)}s^2=r^{-i}$。
    - 【依据】指数律；第 2 步（$(r^js)^{-1}=r^js$）；第 1 步。
4. $r^j(r^is)r^{-j}=r^{i+j}(sr^{-j})=r^{i+j}r^js=r^{i+2j}s$。
    - 【依据】第 1 步（取 $-j$）。
5. $(r^js)(r^is)(r^js)^{-1}=r^j(sr^i)s\cdot r^js=r^jr^{-i}s^2\,r^js=r^{2j-i}s$。
    - 【依据】第 1、2 步；指数律。
6. <a id="f-24-6"></a>反射 $r^is$ 不在中心：$r(r^is)r^{-1}=r^{i+2}s\neq r^is$。
    - 【依据】第 4 步（取 $j=1$）；$n\ge3$，所以 $2\not\equiv0\pmod n$；[F-01](#f-01)（$r^a=r^b\iff a\equiv b\pmod n$），以及 $D_n$ 的 $2n$ 个元素互不相同。
7. <a id="f-24-7"></a>$r^i\in Z(D_n)\iff r^i$ 与 $s$ 交换 $\iff r^{-i}=r^i\iff n\mid2i$。
    - 【依据】第 3 步（$r^i$ 与一切 $r^j$ 交换；与 $r^js$ 交换 $\iff r^{-i}=r^i$）；[F-01](#f-01)。
8. $n$ 奇时 $n\mid2i\iff n\mid i$，所以 $Z(D_n)=\{e\}$；$n$ 偶时 $n\mid2i\iff\frac n2\mid i$，所以 $Z(D_n)=\{e,r^{n/2}\}$。
    - 【依据】第 6、7 步；Euclid 引理（$n$ 奇时 $\gcd(n,2)=1$）。

### <a id="f-25"></a>F-25 四元数群 $Q_8$
<!-- gen:start -->
<details><summary>被引用于 6 处</summary>

**hw05 Diff**：[G-33 卡 第 7 步](batches/hw05-diff.md#g-33-7) · [G-29 补丁 第 7 步](batches/hw05-diff.md#patch-g-29-7)

**hw05 逐步**：[(S2) 第 1 步](batches/hw05-stepwise.md#p-s2-1) · [(S6) 第 5 步](batches/hw05-stepwise.md#p-s6-5)

**hw03 Diff**：[G-40 卡 第 9 步](batches/hw03-diff.md#g-40-9)

**hw03 逐步**：[(S5) 第 4 步](batches/hw03-stepwise.md#p-s5-4)

</details>
<!-- gen:end -->

**命题：** (i) $-1$ 是 $Q_8$ 中唯一的 2 阶元，$\pm i,\pm j,\pm k$ 的阶都是 4。(ii) $Q_8$ 的每个非平凡子群都含 $-1$。(iii) $Z(Q_8)=\{\pm1\}$，$Q_8$ 的共轭类为 $\{1\},\{-1\},\{\pm i\},\{\pm j\},\{\pm k\}$。

**证明：**
1. <a id="f-25-1"></a>$(-1)^2=1$ 而 $-1\neq1$，所以 $\operatorname{ord}(-1)=2$。$(\pm i)^2=(\pm1)^2i^2=-1\neq1$，$(\pm i)^4=(-1)^2=1$，所以 $\operatorname{ord}(\pm i)=4$；$\pm j$、$\pm k$ 同理。
    - 【依据】$Q_8$ 的定义（$-1$ 与一切元素交换）；[F-01](#f-01)（$x^4=e$ 而 $x^2\neq e$ ⇒ $\operatorname{ord}x=4$）。
2. 所以 $-1$ 是唯一的 2 阶元。
    - 【依据】第 1 步列出了全部 8 个元素的阶。
3. 设 $L\le Q_8$ 非平凡，则 $\lvert L\rvert\in\{2,4,8\}$ 是偶数，$L$ 有 2 阶元，这个元素只能是 $-1$。
    - 【依据】Lagrange；Cauchy 定理；第 2 步。
4. $\pm1\in Z(Q_8)$；$ij=k\neq-k=ji$，所以 $\pm i\notin Z(Q_8)$（$(-i)j=-k$，$j(-i)=k$）；同理 $\pm j,\pm k\notin Z(Q_8)$。所以 $Z(Q_8)=\{\pm1\}$。
    - 【依据】$Q_8$ 的定义；$k\neq-k$（8 个元素互不相同）；对 $(j,k)$、$(k,i)$ 作同样的计算。
5. <a id="f-25-5"></a>$j^{-1}=-j$，$jij^{-1}=j\,i\,(-j)=-(ji)j=kj=-i$，所以 $\operatorname{cl}(i)\supseteq\{i,-i\}$。又 $\langle i\rangle\le C(i)\neq Q_8$，$\lvert\langle i\rangle\rvert=4$，所以 $C(i)=\langle i\rangle$，$\lvert\operatorname{cl}(i)\rvert=8/4=2$，$\operatorname{cl}(i)=\{\pm i\}$。
    - 【依据】$Q_8$ 的定义（$j(-j)=-j^2=1$；$ji=-k$；$kj=-i$）；第 4 步（$i\notin Z$，所以 $C(i)\neq Q_8$）；Lagrange（$4\mid\lvert C(i)\rvert\mid8$）；[F-22](#f-22)（$\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$）。
6. <a id="f-25-6"></a>同理 $\operatorname{cl}(j)=\{\pm j\}$，$\operatorname{cl}(k)=\{\pm k\}$；$\pm1$ 各成一类。共 5 个共轭类。
    - 【依据】把第 5 步中的 $(i,j,k)$ 轮换成 $(j,k,i)$、$(k,i,j)$，乘法关系不变；[F-22](#f-22)（中心元各成单元素类）。

### <a id="f-26"></a>F-26 同态保持幂；像的阶整除原阶
<!-- gen:start -->
<details><summary>被引用于 22 处</summary>

**基础事实**：[F-33 第 1 步](#f-33-1)

**hw02 Diff**：[G-35 卡 第 5 步](batches/hw02-diff.md#g-35-5) · [G-05 补丁 第 5 步](batches/hw02-diff.md#patch-g-05-5) · [专题 A](batches/hw02-diff.md#topic-a)

**hw02 逐步**：[(10) 第 1 步](batches/hw02-stepwise.md#p-10-1)

**hw03 Diff**：[G-39 卡 第 3 步](batches/hw03-diff.md#g-39-3) · [G-39 卡 第 6 步](batches/hw03-diff.md#g-39-6) · [G-40 卡 第 4 步](batches/hw03-diff.md#g-40-4) · [G-41 卡 第 1 步](batches/hw03-diff.md#g-41-1) · [G-41 卡 第 4 步](batches/hw03-diff.md#g-41-4) · [专题 E](batches/hw03-diff.md#topic-e)

**hw03 逐步**：[(3) 第 1 步](batches/hw03-stepwise.md#p-3-1) · [(3) 第 2 步](batches/hw03-stepwise.md#p-3-2) · [(S4) 第 3 步](batches/hw03-stepwise.md#p-s4-3) · [(S4) 第 5 步](batches/hw03-stepwise.md#p-s4-5) · [(S6) 第 5 步](batches/hw03-stepwise.md#p-s6-5)

**hw07 Diff**：[G-44 卡 第 2 步](batches/hw07-diff.md#g-44-2) · [G-44 卡 第 5 步](batches/hw07-diff.md#g-44-5) · [G-45 卡 第 2 步](batches/hw07-diff.md#g-45-2)

**hw07 逐步**：[(1) 第 2 步](batches/hw07-stepwise.md#p-1-2) · [(S1) 第 2 步](batches/hw07-stepwise.md#p-s1-2) · [(S1) 第 5 步](batches/hw07-stepwise.md#p-s1-5)

</details>
<!-- gen:end -->


**命题：** 设 $f:G\to G'$ 是群同态。(i) $f(e)=e'$，$f(x^{-1})=f(x)^{-1}$，且对一切整数 $k$ 有 $f(x^k)=f(x)^k$。(ii) 若 $x$ 的阶为有限的 $n$，则 $f(x)$ 的阶有限且整除 $n$。(iii) 若 $f$ 是单射，则 $\operatorname{ord}f(x)=\operatorname{ord}x$（含阶无限的情形）。（[F-12](#f-12) 是 (ii) 取商映射的特例，[F-15(i)](#f-15) 是 (iii) 取同构的特例。）

**证明：**
1. $f(e)=f(ee)=f(e)f(e)$，两边左乘 $f(e)^{-1}$，得 $f(e)=e'$。
    - 【依据】同态的定义；消去律。
2. $f(x)f(x^{-1})=f(xx^{-1})=f(e)=e'$，所以 $f(x^{-1})=f(x)^{-1}$。
    - 【依据】同态的定义；第 1 步；逆元唯一。
3. 对一切整数 $k$ 有 $f(x^k)=f(x)^k$。
    - 【依据】$k\ge0$ 时对 $k$ 归纳：$k=0$ 即第 1 步，$f(x^{k+1})=f(x^k)f(x)=f(x)^kf(x)=f(x)^{k+1}$；$k<0$ 时 $f(x^k)=f\big((x^{-k})^{-1}\big)=f(x^{-k})^{-1}=\big(f(x)^{-k}\big)^{-1}=f(x)^k$（第 2 步；指数律）。
4. 设 $\operatorname{ord}x=n$，则 $f(x)^n=f(x^n)=f(e)=e'$。
    - 【依据】第 1、3 步。
5. <a id="f-26-5"></a>$f(x)$ 的阶有限，且整除 $n$。
    - 【依据】第 4 步（有正整数 $n$ 使 $f(x)^n=e'$，所以阶有限）；[F-01](#f-01)（$y^m=e\iff\operatorname{ord}y\mid m$）。
6. 若 $f$ 是单射，则对正整数 $m$：$f(x)^m=e'\iff f(x^m)=f(e)\iff x^m=e$。所以 $f(x)$ 与 $x$ 的阶相同；两者"使幂等于单位元的正整数"的集合为空时，阶都无限。
    - 【依据】第 1、3 步；单射的定义；阶的定义。

### <a id="f-27"></a>F-27 Euler 函数与因子个数
<!-- gen:start -->
<details><summary>被引用于 13 处</summary>

**hw02 Diff**：[G-36 卡 第 7 步](batches/hw02-diff.md#g-36-7) · [专题 B](batches/hw02-diff.md#topic-b)

**hw02 逐步**：[(4) 第 4 步](batches/hw02-stepwise.md#p-4-4) · [(4) 第 5 步](batches/hw02-stepwise.md#p-4-5) · [(4) 第 9 步](batches/hw02-stepwise.md#p-4-9) · [(4) 第 10 步](batches/hw02-stepwise.md#p-4-10)

**hw03 逐步**：[(S4) 第 4 步](batches/hw03-stepwise.md#p-s4-4)

**hw07 Diff**：[G-49 卡 第 5 步](batches/hw07-diff.md#g-49-5) · [G-51 卡 第 1 步](batches/hw07-diff.md#g-51-1) · [G-51 卡 第 3 步](batches/hw07-diff.md#g-51-3)

**hw07 逐步**：[(8) 第 4 步](batches/hw07-stepwise.md#p-8-4) · [(8) 第 5 步](batches/hw07-stepwise.md#p-8-5) · [(S5) 第 9 步](batches/hw07-stepwise.md#p-s5-9)

</details>
<!-- gen:end -->


**命题：** 对正整数 $n$，记 $\varphi(n)=\#\{1\le k\le n:\gcd(k,n)=1\}$，$\tau(n)$ 为 $n$ 的正因子个数。(i) $p$ 为素数、$a\ge1$ 时，$\varphi(p^a)=p^a-p^{a-1}=p^{a-1}(p-1)$。(ii) $\gcd(m,n)=1\Rightarrow\varphi(mn)=\varphi(m)\varphi(n)$。(iii) 若 $n=p_1^{a_1}\cdots p_r^{a_r}$（$p_i$ 为互不相同的素数，$a_i\ge1$），则 $\varphi(n)=\prod_ip_i^{a_i-1}(p_i-1)$，$\tau(n)=\prod_i(a_i+1)$。（计数时也可以让 $k$ 取遍 $0,1,\dots,n-1$：$\gcd(0,n)=\gcd(n,n)=n$，两种取法的计数相同。）

**证明：**
1. 对 $1\le k\le p^a$：$\gcd(k,p^a)\neq1\iff p\mid k$。
    - 【依据】算术基本定理（$\gcd(k,p^a)$ 是 $p^a$ 的正因子，只能是某个 $p^j$；它不等于 1 当且仅当 $j\ge1$，即 $p\mid k$）。
2. $1\le k\le p^a$ 中 $p$ 的倍数是 $p,2p,\dots,p^{a-1}\cdot p$，共 $p^{a-1}$ 个，所以 $\varphi(p^a)=p^a-p^{a-1}$。
    - 【依据】第 1 步；直接计数。
3. 设 $\gcd(m,n)=1$。映射 $\rho:k\mapsto(k\bmod m,\ k\bmod n)$ 把 $\{0,\dots,mn-1\}$ 映到 $\{0,\dots,m-1\}\times\{0,\dots,n-1\}$，且是单射：若 $\rho(k)=\rho(k')$，则 $m$、$n$ 都整除 $k-k'$，所以 $mn\mid k-k'$；而 $\lvert k-k'\rvert<mn$，故 $k=k'$。
    - 【依据】带余除法；初等数论（公倍数是 $\operatorname{lcm}$ 的倍数，$\gcd(m,n)=1\Rightarrow\operatorname{lcm}(m,n)=mn$）。
4. 两边都有 $mn$ 个元素，所以 $\rho$ 是双射（中国剩余定理）。
    - 【依据】第 3 步；有限集之间、两边等大的单射是双射。
5. $\gcd(k,mn)=1\iff\gcd(k,m)=1$ 且 $\gcd(k,n)=1\iff\gcd(k\bmod m,m)=1$ 且 $\gcd(k\bmod n,n)=1$。
    - 【依据】算术基本定理（$k$ 与 $mn$ 有公共素因子 $\iff$ $k$ 与 $m$ 或 $n$ 有公共素因子）；初等数论（$\gcd(k,m)=\gcd(k+qm,m)$）。
6. $\rho$ 把 $\{k:\gcd(k,mn)=1\}$ 双射到 $\{r:\gcd(r,m)=1\}\times\{s:\gcd(s,n)=1\}$，所以 $\varphi(mn)=\varphi(m)\varphi(n)$。
    - 【依据】第 4、5 步；命题后括注的计数约定（代表元取 $0,\dots,N-1$）。
7. 不同素数的方幂两两互素，对 $r$ 归纳并用第 2、6 步，得 $\varphi(n)=\prod_ip_i^{a_i-1}(p_i-1)$。
    - 【依据】算术基本定理；第 2、6 步。
8. $n$ 的正因子恰为 $p_1^{b_1}\cdots p_r^{b_r}$（$0\le b_i\le a_i$），且不同的指数组给出不同的数，所以 $\tau(n)=\prod_i(a_i+1)$。
    - 【依据】算术基本定理（因子分解的存在与唯一）。

### <a id="f-28"></a>F-28 不交轮换之积的幂、阶与逆
<!-- gen:start -->
<details><summary>被引用于 16 处</summary>

**hw03 Diff**：[G-41 卡 第 12 步](batches/hw03-diff.md#g-41-12) · [G-42 卡 第 2 步](batches/hw03-diff.md#g-42-2) · [G-43 卡 第 2 步](batches/hw03-diff.md#g-43-2) · [G-43 卡 第 3 步](batches/hw03-diff.md#g-43-3) · [G-43 卡 第 8 步](batches/hw03-diff.md#g-43-8) · [G-27 补丁 第 3 步](batches/hw03-diff.md#patch-g-27-3) · [专题 H](batches/hw03-diff.md#topic-h)

**hw03 逐步**：[(4) 第 8 步](batches/hw03-stepwise.md#p-4-8) · [(4) 第 9 步](batches/hw03-stepwise.md#p-4-9) · [(4) 第 11 步](batches/hw03-stepwise.md#p-4-11) · [(6) 第 1 步](batches/hw03-stepwise.md#p-6-1) · [(6) 第 3 步](batches/hw03-stepwise.md#p-6-3) · [(7) 第 2 步](batches/hw03-stepwise.md#p-7-2) · [(S6) 第 6 步](batches/hw03-stepwise.md#p-s6-6) · [(S9) 第 1 步](batches/hw03-stepwise.md#p-s9-1) · [(S9) 第 7 步](batches/hw03-stepwise.md#p-s9-7)

</details>
<!-- gen:end -->


**命题：** (i) 设 $c=(a_1\,a_2\,\cdots\,a_k)$（$k\ge1$），下标按模 $k$ 理解。则对 $m\ge0$ 有 $c^m(a_i)=a_{i+m}$，$c^m$ 固定 $\{a_1,\dots,a_k\}$ 以外的点；$c^m=e\iff k\mid m$，所以 $\operatorname{ord}c=k$；$c^{-1}=(a_k\,a_{k-1}\,\cdots\,a_1)$。(ii) 设 $\sigma=c_1c_2\cdots c_r$，$c_i$ 是两两不交的轮换，长为 $\ell_i$。则对一切整数 $m$，$\sigma^m=c_1^m\cdots c_r^m$；$\sigma^m=e\iff$ 每个 $c_i^m=e$。所以 $\operatorname{ord}\sigma=\operatorname{lcm}(\ell_1,\dots,\ell_r)$，且 $\sigma^{-1}=c_1^{-1}\cdots c_r^{-1}$（把每个轮换倒过来写）。

**证明：**
1. $c(a_i)=a_{i+1}$，对 $m$ 归纳得 $c^m(a_i)=a_{i+m}$；$c$ 固定 $\{a_1,\dots,a_k\}$ 以外的点，所以 $c^m$ 也固定它们。
    - 【依据】轮换的定义（$c(a_k)=a_1$）。
2. $c^m=e\iff$ 对一切 $i$ 有 $a_{i+m}=a_i\iff k\mid m$。所以 $\operatorname{ord}c=k$。
    - 【依据】第 1 步；$a_1,\dots,a_k$ 互不相同；阶的定义。
3. $(a_k\,a_{k-1}\,\cdots\,a_1)$ 把 $a_{i+1}$ 送回 $a_i$，与 $c$ 复合为恒等，所以它是 $c^{-1}$。
    - 【依据】第 1 步；逐点计算。
4. 对一切整数 $m$，$\sigma^m=c_1^m\cdots c_r^m$。
    - 【依据】§0（不交轮换可交换）：$m\ge0$ 时对 $m$ 归纳，把各个 $c_i$ 换到一起；$m<0$ 时先由 $\sigma^{-1}=c_r^{-1}\cdots c_1^{-1}=c_1^{-1}\cdots c_r^{-1}$ 再用同样的论证（$c_i^{-1}$ 与 $c_j^{-1}$ 的支撑同样不交）。
5. 记 $S_i$ 为 $c_i$ 的支撑。对 $x\in S_i$，$\sigma^m(x)=c_i^m(x)$；不属于任何 $S_i$ 的点被 $\sigma^m$ 固定。所以 $\sigma^m=e\iff$ 每个 $c_i^m$ 在 $S_i$ 上是恒等 $\iff$ 每个 $c_i^m=e$。
    - 【依据】第 1、4 步（$c_j^m$ 固定 $S_j$ 以外的点，且把 $S_j$ 映到 $S_j$）；支撑两两不交。
6. $\sigma^m=e\iff$ 每个 $\ell_i\mid m\iff\operatorname{lcm}(\ell_1,\dots,\ell_r)\mid m$，所以 $\operatorname{ord}\sigma=\operatorname{lcm}(\ell_1,\dots,\ell_r)$。
    - 【依据】第 2、5 步；初等数论（公倍数恰为 $\operatorname{lcm}$ 的倍数）。
7. $\sigma^{-1}=c_1^{-1}\cdots c_r^{-1}$，每个 $c_i^{-1}$ 由第 3 步得到。
    - 【依据】第 3、4 步（取 $m=-1$）。

### <a id="f-29"></a>F-29 对换与相邻对换生成 $S_n$
<!-- gen:start -->
<details><summary>被引用于 13 处</summary>

**hw03 Diff**：[G-42 卡 第 10 步](batches/hw03-diff.md#g-42-10) · [G-43 卡 第 1 步](batches/hw03-diff.md#g-43-1) · [G-43 卡 第 6 步](batches/hw03-diff.md#g-43-6) · [G-43 卡 第 8 步](batches/hw03-diff.md#g-43-8) · [G-27 补丁 第 5 步](batches/hw03-diff.md#patch-g-27-5) · [专题 H](batches/hw03-diff.md#topic-h) · [专题 I](batches/hw03-diff.md#topic-i)

**hw03 逐步**：[(4) 第 6 步](batches/hw03-stepwise.md#p-4-6) · [(5) 第 1 步](batches/hw03-stepwise.md#p-5-1) · [(5) 第 2 步](batches/hw03-stepwise.md#p-5-2) · [(5) 第 4 步](batches/hw03-stepwise.md#p-5-4) · [(6) 第 2 步](batches/hw03-stepwise.md#p-6-2) · [(S8) 第 2 步](batches/hw03-stepwise.md#p-s8-2)

</details>
<!-- gen:end -->


**命题：** 设 $n\ge2$，记 $s_k=(k\ \ k{+}1)$（$1\le k<n$）。(i) $S_n$ 的每个元素都是对换之积（恒等置换 $=(1\,2)(1\,2)$）。(ii) 对互不相同的 $1,i,j$：$(i\,j)=(1\,i)(1\,j)(1\,i)$。(iii) 对 $i<j$：$(i\,j)=s_{j-1}s_{j-2}\cdots s_{i+1}\,s_i\,s_{i+1}\cdots s_{j-1}$，共 $2(j-i)-1$ 个相邻对换。所以 $S_n$ 由 $\{(1\,i):2\le i\le n\}$ 生成，也由 $\{s_k:1\le k<n\}$ 生成。

**证明：**
1. <a id="f-29-1"></a>每个置换是不交轮换之积；$m$-轮换（$m\ge2$）是 $m-1$ 个对换之积，1-轮换是恒等。所以每个非恒等置换是对换之积；恒等置换 $=(1\,2)(1\,2)$。
    - 【依据】§0（不交轮换分解）；[F-19](#f-19)（$(a_1\,\cdots\,a_m)=(a_1\,a_m)(a_1\,a_{m-1})\cdots(a_1\,a_2)$）。
2. $(1\,i)(1\,j)(1\,i)$ 把 $1\mapsto i\mapsto i\mapsto1$，$i\mapsto1\mapsto j\mapsto j$，$j\mapsto j\mapsto1\mapsto i$，其余点不动（从右往左依次作用），所以它等于 $(i\,j)$。
    - 【依据】逐点计算；$1,i,j$ 互不相同。
3. 对 $j-i$ 归纳证 (iii)：$j=i+1$ 时 $(i\,j)=s_i$。若 $j-i\ge2$，则 $s_{j-1}(i\ \ j{-}1)s_{j-1}$ 把 $i\mapsto i\mapsto j-1\mapsto j$，$j\mapsto j-1\mapsto i\mapsto i$，$j-1\mapsto j\mapsto j\mapsto j-1$，其余点不动，所以等于 $(i\,j)$；把归纳假设代入 $(i\ \ j{-}1)$，个数为 $2(j-1-i)-1+2=2(j-i)-1$。
    - 【依据】逐点计算（从右往左）；归纳假设。
4. 由第 1 步，$S_n$ 由全体对换生成；由第 2 步，每个对换都属于 $\langle(1\,i):2\le i\le n\rangle$；由第 3 步，每个对换都属于 $\langle s_k:1\le k<n\rangle$。
    - 【依据】第 1–3 步；生成子群对乘法封闭。

### <a id="f-30"></a>F-30 环的运算律
<!-- gen:start -->
<details><summary>被引用于 19 处</summary>

**基础事实**：[F-31 第 3 步](#f-31-3) · [F-31 第 6 步](#f-31-6) · [F-32 第 1 步](#f-32-1) · [F-32 第 3 步](#f-32-3)

**hw07 Diff**：[G-46 卡 第 6 步](batches/hw07-diff.md#g-46-6) · [G-47 卡 第 6 步](batches/hw07-diff.md#g-47-6) · [G-49 卡 第 2 步](batches/hw07-diff.md#g-49-2) · [G-49 卡 第 3 步](batches/hw07-diff.md#g-49-3) · [G-50 卡 第 5 步](batches/hw07-diff.md#g-50-5) · [G-52 卡 第 1 步](batches/hw07-diff.md#g-52-1)

**hw07 逐步**：[(9) 第 1 步](batches/hw07-stepwise.md#p-9-1) · [(9) 第 4 步](batches/hw07-stepwise.md#p-9-4) · [(S2) 第 3 步](batches/hw07-stepwise.md#p-s2-3) · [(S3) 第 3 步](batches/hw07-stepwise.md#p-s3-3) · [(S5) 第 7 步](batches/hw07-stepwise.md#p-s5-7) · [(S5) 第 11 步](batches/hw07-stepwise.md#p-s5-11) · [(S6) 第 3 步](batches/hw07-stepwise.md#p-s6-3) · [(S6) 第 4 步](batches/hw07-stepwise.md#p-s6-4) · [(S7) 第 4 步](batches/hw07-stepwise.md#p-s7-4)

</details>
<!-- gen:end -->


**命题：** 设 $R$ 是环，$a,b,c\in R$，$m,n\in\mathbb Z$（$ma$ 表示加法群中的整数倍）。(i) $0a=a0=0$。(ii) $(-a)b=a(-b)=-(ab)$，$(-a)(-b)=ab$。(iii) $(a-b)c=ac-bc$，$c(a-b)=ca-cb$。(iv) $(ma)(nb)=(mn)(ab)$。(v) 若 $R$ 含幺，则 $1=0\iff R=\{0\}$，且 $ma=(m1)a$。

**证明：**
1. $0a=(0+0)a=0a+0a$，在加法群中消去得 $0a=0$；同理 $a0=0$。
    - 【依据】$0+0=0$；分配律；加法群的消去律。
2. $(-a)b+ab=(-a+a)b=0b=0$，所以 $(-a)b=-(ab)$；同理 $a(-b)=-(ab)$。
    - 【依据】分配律；第 1 步；加法逆元唯一。
3. $(-a)(-b)=-\big(a(-b)\big)=-\big(-(ab)\big)=ab$。
    - 【依据】第 2 步（用两次）；加法群中 $-(-x)=x$。
4. $(a-b)c=ac+(-b)c=ac-bc$，$c(a-b)=ca+c(-b)=ca-cb$。
    - 【依据】分配律；第 2 步。
5. 对 $m\ge0$ 归纳得 $(ma)b=m(ab)$：$m=0$ 时两边都是 0；$\big((m+1)a\big)b=(ma)b+ab=m(ab)+ab$。$m<0$ 时 $(ma)b=\big(-((-m)a)\big)b=-\big((-m)(ab)\big)=m(ab)$。同理 $a(nb)=n(ab)$，所以 $(ma)(nb)=m\big(a(nb)\big)=(mn)(ab)$。
    - 【依据】分配律；第 1、2 步；加法群的指数律（$m(nx)=(mn)x$）。
6. 设 $R$ 含幺。若 $1=0$，则对一切 $a$ 有 $a=a1=a0=0$；反之 $R=\{0\}$ 时 $1=0$。又 $(m1)a=m(1a)=ma$。
    - 【依据】单位元的定义；第 1、5 步。

### <a id="f-31"></a>F-31 单位、零因子与含单位的理想
<!-- gen:start -->
<details><summary>被引用于 20 处</summary>

**hw07 Diff**：[G-48 卡 第 1 步](batches/hw07-diff.md#g-48-1) · [G-48 卡 第 7 步](batches/hw07-diff.md#g-48-7) · [G-48 卡 第 8 步](batches/hw07-diff.md#g-48-8) · [G-50 卡 第 5 步](batches/hw07-diff.md#g-50-5) · [G-51 卡 第 1 步](batches/hw07-diff.md#g-51-1) · [G-52 卡 第 1 步](batches/hw07-diff.md#g-52-1) · [G-52 卡](batches/hw07-diff.md#g-52) · [SKIP](batches/hw07-diff.md#skip) · [专题 L](batches/hw07-diff.md#topic-l) · [专题 O](batches/hw07-diff.md#topic-o)

**hw07 逐步**：[(5) 第 2 步](batches/hw07-stepwise.md#p-5-2) · [(5) 第 7 步](batches/hw07-stepwise.md#p-5-7) · [(8) 第 3 步](batches/hw07-stepwise.md#p-8-3) · [(9) 第 5 步](batches/hw07-stepwise.md#p-9-5) · [(S4) 第 1 步](batches/hw07-stepwise.md#p-s4-1) · [(S4) 第 13 步](batches/hw07-stepwise.md#p-s4-13) · [(S5) 第 10 步](batches/hw07-stepwise.md#p-s5-10) · [(S6) 第 5 步](batches/hw07-stepwise.md#p-s6-5) · [(S7) 第 4 步](batches/hw07-stepwise.md#p-s7-4) · [(S7) 第 5 步](batches/hw07-stepwise.md#p-s7-5)

</details>
<!-- gen:end -->


**命题：** 设 $R$ 是含幺环，$1\neq0$。(i) 单位的逆元唯一；单位之积、单位的逆都是单位，$U(R)$ 在乘法下是群。(ii) 单位不是零因子。(iii) 若左理想、右理想或理想 $I$ 含有一个单位，则 $I=R$；特别地，$1\in I\Rightarrow I=R$。(iv) 除环没有零因子；域是整环。(v) 整环中消去律成立：$a\neq0$ 且 $ab=ac$ ⇒ $b=c$。

**证明：**
1. 若 $ab=ba=1$ 且 $ab'=b'a=1$，则 $b=b(ab')=(ba)b'=b'$。
    - 【依据】结合律；单位元的定义。
2. 设 $u,v$ 是单位，则 $(uv)(v^{-1}u^{-1})=1=(v^{-1}u^{-1})(uv)$，$u^{-1}$ 以 $u$ 为逆，$1\in U(R)$。所以 $U(R)$ 对乘法与取逆封闭、含单位元，结合律继承自 $R$，是群。
    - 【依据】结合律；单位的定义；第 1 步。
3. <a id="f-31-3"></a>设 $u$ 是单位。$u\neq0$（否则 $1=uu^{-1}=0$）。若 $ub=0$，则 $b=u^{-1}(ub)=u^{-1}0=0$；若 $bu=0$，则 $b=(bu)u^{-1}=0$。所以 $u$ 不是零因子。
    - 【依据】[F-30(i)](#f-30)（$x0=0x=0$）；结合律；零因子的定义。
4. 设左理想 $I$ 含单位 $u$。对任意 $r\in R$，$r=(ru^{-1})u\in I$，所以 $I=R$。右理想同理：$r=u(u^{-1}r)\in I$。理想既是左理想又是右理想。
    - 【依据】左、右理想的定义；结合律。
5. 除环的非零元都是单位，由第 3 步都不是零因子，所以除环没有零因子；域交换、含幺、$1\neq0$、没有零因子，所以是整环。
    - 【依据】除环、域、整环的定义；第 3 步。
6. <a id="f-31-6"></a>整环中若 $ab=ac$，则 $a(b-c)=0$；若 $b-c\neq0$，则 $a$ 是零因子，矛盾。所以 $b=c$。
    - 【依据】[F-30(iii)](#f-30)；零因子与整环的定义。

### <a id="f-32"></a>F-32 交换含幺环中的主理想
<!-- gen:start -->
<details><summary>被引用于 16 处</summary>

**基础事实**：[F-34 第 1 步](#f-34-1) · [F-34 第 2 步](#f-34-2) · [F-36 第 5 步](#f-36-5)

**hw07 Diff**：[G-47 卡 第 8 步](batches/hw07-diff.md#g-47-8) · [G-48 卡 第 2 步](batches/hw07-diff.md#g-48-2) · [G-50 卡 第 2 步](batches/hw07-diff.md#g-50-2) · [专题 K](batches/hw07-diff.md#topic-k) · [专题 L](batches/hw07-diff.md#topic-l)

**hw07 逐步**：[(7) 第 5 步](batches/hw07-stepwise.md#p-7-5) · [(7) 第 11 步](batches/hw07-stepwise.md#p-7-11) · [(7) 第 12 步](batches/hw07-stepwise.md#p-7-12) · [(S3) 第 7 步](batches/hw07-stepwise.md#p-s3-7) · [(S3) 第 9 步](batches/hw07-stepwise.md#p-s3-9) · [(S4) 第 2 步](batches/hw07-stepwise.md#p-s4-2) · [(S6) 第 1 步](batches/hw07-stepwise.md#p-s6-1) · [(S6) 第 11 步](batches/hw07-stepwise.md#p-s6-11)

</details>
<!-- gen:end -->


**命题：** 设 $R$ 是交换含幺环，$a,b,a_1,\dots,a_n\in R$。(i) $(a)=aR$ 是含 $a$ 的理想，且含于每个含 $a$ 的理想；$(a_1,\dots,a_n)=a_1R+\cdots+a_nR$ 是含 $a_1,\dots,a_n$ 的最小理想。(ii) $b\in(a)\iff$ 存在 $r$ 使 $b=ar$（记作 $a\mid b$）；$(b)\subseteq(a)\iff a\mid b$。(iii) 对 $R$ 的理想 $I$：$I=R\iff1\in I$；特别地 $(a)=R\iff a$ 是单位。

**证明：**
1. <a id="f-32-1"></a>$a=a1\in aR$；$ar-as=a(r-s)\in aR$；对 $s\in R$，$s(ar)=a(sr)\in aR$，$(ar)s=a(rs)\in aR$。所以 $aR$ 是含 $a$ 的理想。
    - 【依据】[F-30(iii)](#f-30)；结合律、交换律；理想判别法。
2. 若理想 $I$ 含 $a$，则对一切 $r$ 有 $ar\in I$，所以 $aR\subseteq I$。
    - 【依据】理想的定义。
3. <a id="f-32-3"></a>$a_1R+\cdots+a_nR$ 的元素为 $\sum_ia_ir_i$。两个这样的元素之差、它与 $R$ 中元素之积仍是这种形状，所以它是理想；取 $r_i=1$、其余 $r_j=0$ 得 $a_i$ 属于它；含 $a_1,\dots,a_n$ 的理想含一切 $a_ir_i$ 及其和，所以含 $a_1R+\cdots+a_nR$。
    - 【依据】第 1、2 步的同样论证；[F-30(i)](#f-30)。
4. (ii) 前半是 $(a)=aR$ 的定义；$(b)\subseteq(a)\iff b\in(a)$：⇒ 因为 $b\in(b)$，⇐ 由第 2 步（$(a)$ 是含 $b$ 的理想）。
    - 【依据】第 1、2 步。
5. (iii) $1\in I$ 时，对一切 $r$ 有 $r=r1\in I$，所以 $I=R$；反之显然。$(a)=R\iff1\in aR\iff$ 存在 $r$ 使 $ar=1$（$R$ 交换，所以也有 $ra=1$）$\iff a$ 是单位。
    - 【依据】理想的定义；单位的定义；交换律。

### <a id="f-33"></a>F-33 环同态的基本性质
<!-- gen:start -->
<details><summary>被引用于 23 处</summary>

**基础事实**：[F-34 第 5 步](#f-34-5) · [F-34 第 6 步](#f-34-6) · [F-34 第 7 步](#f-34-7)

**hw07 Diff**：[G-44 卡 第 4 步](batches/hw07-diff.md#g-44-4) · [G-49 卡 第 1 步](batches/hw07-diff.md#g-49-1) · [G-49 卡 第 3 步](batches/hw07-diff.md#g-49-3) · [G-49 卡](batches/hw07-diff.md#g-49) · [G-50 卡 第 1 步](batches/hw07-diff.md#g-50-1) · [G-50 卡](batches/hw07-diff.md#g-50) · [专题 M](batches/hw07-diff.md#topic-m) · [专题 N](batches/hw07-diff.md#topic-n)

**hw07 逐步**：[(1) 第 6 步](batches/hw07-stepwise.md#p-1-6) · [(6) 第 2 步](batches/hw07-stepwise.md#p-6-2) · [(6) 第 6 步](batches/hw07-stepwise.md#p-6-6) · [(7) 第 1 步](batches/hw07-stepwise.md#p-7-1) · [(7) 第 2 步](batches/hw07-stepwise.md#p-7-2) · [(7) 第 4 步](batches/hw07-stepwise.md#p-7-4) · [(S1) 第 4 步](batches/hw07-stepwise.md#p-s1-4) · [(S5) 第 2 步](batches/hw07-stepwise.md#p-s5-2) · [(S5) 第 7 步](batches/hw07-stepwise.md#p-s5-7) · [(S5) 第 10 步](batches/hw07-stepwise.md#p-s5-10) · [(S5) 第 11 步](batches/hw07-stepwise.md#p-s5-11) · [(S5) 第 12 步](batches/hw07-stepwise.md#p-s5-12)

</details>
<!-- gen:end -->


**命题：** 设 $f:R\to S$ 是环同态，$K=\ker f$。
(i) $f(0)=0$，$f(-a)=-f(a)$，$f(ma)=mf(a)$（$m\in\mathbb Z$）。
(ii) 若 $R$ 含幺，则 $e=f(1)$ 是 $S$ 的幂等元，且对一切 $a$ 有 $f(a)=ef(a)=f(a)e$。若 $f$ 还是满射，则 $S$ 含幺且 $f(1)=1_S$；$R$ 交换、$f$ 满射时 $S$ 交换。
(iii) 若 $L$ 是 $S$ 的理想，则 $f^{-1}(L)$ 是 $R$ 的理想，且 $K\subseteq f^{-1}(L)$。
(iv) 若 $f$ 是满射，$I$ 是 $R$ 的理想，则 $f(I)$ 是 $S$ 的理想。
(v) 对 $R$ 的加法子群 $I$（特别地，理想）：$f^{-1}\big(f(I)\big)=I+K$；当 $K\subseteq I$ 时 $f^{-1}\big(f(I)\big)=I$。
(vi) 若 $f$ 是满射，则对 $S$ 的任意子集 $L$ 有 $f\big(f^{-1}(L)\big)=L$。
(vii) 若 $R$、$S$ 含幺且 $f$ 保幺，则 $f$ 把单位映成单位。

**证明：**
1. <a id="f-33-1"></a>(i) $f$ 是加法群 $(R,+)\to(S,+)$ 的同态。
    - 【依据】[F-26(i)](#f-26)（写成加法记号：$f(0)=0$，$f(-a)=-f(a)$，$f(ma)=mf(a)$）。
2. (ii) $e^2=f(1)f(1)=f(1\cdot1)=e$；$f(a)=f(1a)=ef(a)$，$f(a)=f(a1)=f(a)e$。
    - 【依据】$f$ 保持乘法。
3. 设 $f$ 满。任取 $s\in S$，写 $s=f(a)$，则 $es=s=se$，所以 $e$ 是 $S$ 的单位元；$R$ 交换时 $f(a)f(b)=f(ab)=f(ba)=f(b)f(a)$。
    - 【依据】第 2 步；满射的定义。
4. (iii) $0\in f^{-1}(L)$；$a,b\in f^{-1}(L)$ ⇒ $f(a-b)=f(a)-f(b)\in L$；$r\in R$ ⇒ $f(ra)=f(r)f(a)\in L$，$f(ar)=f(a)f(r)\in L$。所以 $f^{-1}(L)$ 是理想；$K=f^{-1}(\{0\})\subseteq f^{-1}(L)$。
    - 【依据】第 1 步；$L$ 是理想（含 0）；理想判别法。
5. (iv) $0=f(0)\in f(I)$；$f(x)-f(y)=f(x-y)\in f(I)$；对 $s\in S$ 取 $r$ 使 $f(r)=s$，则 $sf(x)=f(rx)\in f(I)$，$f(x)s=f(xr)\in f(I)$。
    - 【依据】第 1 步；$f$ 满；$I$ 是理想；理想判别法。
6. (v) 若 $f(a)=f(x)$（$x\in I$），则 $f(a-x)=0$，$a=x+(a-x)\in I+K$；反之 $a=x+k$（$x\in I$，$k\in K$）时 $f(a)=f(x)\in f(I)$。$K\subseteq I$ 时 $I+K=I$（$I$ 对加法封闭，且 $x=x+0$）。
    - 【依据】第 1 步；核的定义；加法子群对加法封闭。
7. (vi) $f\big(f^{-1}(L)\big)\subseteq L$ 总成立；$f$ 满时 $L$ 中每个 $s$ 有原像 $a$，$a\in f^{-1}(L)$ 且 $s=f(a)$。
    - 【依据】像与原像的定义。
8. (vii) $uv=vu=1$ ⇒ $f(u)f(v)=f(v)f(u)=f(1)=1$。
    - 【依据】$f$ 保持乘法；$f$ 保幺。

### <a id="f-34"></a>F-34 $\mathbb Z$ 与 $\mathbb Z_n$ 的理想
<!-- gen:start -->
<details><summary>被引用于 15 处</summary>

**hw07 Diff**：[G-44 卡 第 3 步](batches/hw07-diff.md#g-44-3) · [G-48 卡 第 6 步](batches/hw07-diff.md#g-48-6) · [G-49 卡 第 4 步](batches/hw07-diff.md#g-49-4) · [G-50 卡 第 6 步](batches/hw07-diff.md#g-50-6) · [G-51 卡 第 3 步](batches/hw07-diff.md#g-51-3) · [G-36 补丁 第 1 步](batches/hw07-diff.md#patch-g-36-1) · [专题 N](batches/hw07-diff.md#topic-n)

**hw07 逐步**：[(8) 第 5 步](batches/hw07-stepwise.md#p-8-5) · [(S1) 第 3 步](batches/hw07-stepwise.md#p-s1-3) · [(S4) 第 9 步](batches/hw07-stepwise.md#p-s4-9) · [(S5) 第 1 步](batches/hw07-stepwise.md#p-s5-1) · [(S5) 第 13 步](batches/hw07-stepwise.md#p-s5-13) · [(S6) 第 6 步](batches/hw07-stepwise.md#p-s6-6) · [(S6) 第 7 步](batches/hw07-stepwise.md#p-s6-7) · [(S6) 第 10 步](batches/hw07-stepwise.md#p-s6-10)

</details>
<!-- gen:end -->


**命题：** (i) $\mathbb Z$ 的理想恰为 $m\mathbb Z=(m)$（$m\ge0$），它们也恰为 $\mathbb Z$ 的加法子群；$m\mathbb Z\subseteq m'\mathbb Z\iff m'\mid m$。(ii) $\pi:\mathbb Z\to\mathbb Z_n$，$k\mapsto k\bmod n$ 是保幺的满同态，$\ker\pi=n\mathbb Z$，所以 $\mathbb Z/n\mathbb Z\cong\mathbb Z_n$（环同构）。(iii) $\mathbb Z_n$（$n\ge1$）的加法子群都是理想；$\mathbb Z_n$ 的理想恰为 $\langle d\rangle=\{0,d,2d,\dots,n-d\}$，$d$ 取遍 $n$ 的正因子，它们互不相同，共 $\tau(n)$ 个，$\lvert\langle d\rangle\rvert=n/d$；对 $0\le a<n$ 有 $a\in\langle d\rangle\iff d\mid a$；对 $d,d'\mid n$ 有 $\langle d\rangle\subseteq\langle d'\rangle\iff d'\mid d$。

**证明：**
1. <a id="f-34-1"></a>$\mathbb Z$ 的加法子群都形如 $m\mathbb Z$（$m\ge0$）。$m\mathbb Z$ 对乘以任意整数封闭，所以是理想；反之理想都是加法子群。又 $m\mathbb Z=(m)$。
    - 【依据】[F-18(i)](#f-18)（$\mathbb Z$ 的子群都形如 $m\mathbb Z$）；理想判别法；[F-32(i)](#f-32)（$(m)=m\mathbb Z$）。
2. <a id="f-34-2"></a>$m\mathbb Z\subseteq m'\mathbb Z\iff m'\mid m$。
    - 【依据】[F-32(ii)](#f-32)（$(b)\subseteq(a)\iff a\mid b$）。
3. (ii) $\pi(k+l)=\pi(k)+\pi(l)$，$\pi(kl)=\pi(k)\pi(l)$，$\pi(1)=1$；对 $0\le a<n$ 有 $\pi(a)=a$，所以 $\pi$ 满；$\ker\pi=\{k:n\mid k\}=n\mathbb Z$。由环的第一同构定理，$\mathbb Z/n\mathbb Z\cong\mathbb Z_n$。
    - 【依据】带余除法与同余的运算（$k\equiv k'$、$l\equiv l'\pmod n$ ⇒ $k+l\equiv k'+l'$，$kl\equiv k'l'$）；$\mathbb Z_n$ 的定义；环的第一同构定理。
4. (iii) 设 $H$ 是 $\mathbb Z_n$ 的加法子群，$x\in H$，$0\le r<n$。则 $rx=\pi(r)\pi(x)=\pi(rx)$ 等于加法群中 $x$ 的 $r$ 倍 $x+\cdots+x$，所以 $rx\in H$；$\mathbb Z_n$ 交换，所以 $xr=rx\in H$。故 $H$ 是理想。
    - 【依据】第 3 步；子群对加法封闭；理想判别法。
5. <a id="f-34-5"></a>设 $I$ 是 $\mathbb Z_n$ 的理想。$\pi^{-1}(I)$ 是 $\mathbb Z$ 中含 $n\mathbb Z$ 的理想，由第 1、2 步，$\pi^{-1}(I)=d\mathbb Z$，其中 $d\mid n$，$d\ge1$（$d=0$ 时 $n\mathbb Z\subseteq\{0\}$，不可能）。又 $I=\pi\big(\pi^{-1}(I)\big)=\pi(d\mathbb Z)$。
    - 【依据】[F-33(iii)](#f-33)（理想的原像是含核的理想）；第 1、2 步；[F-33(vi)](#f-33)（$\pi$ 满）。
6. <a id="f-34-6"></a>对 $d\mid n$：$\pi(d\mathbb Z)$ 是理想；它恰为 $\langle d\rangle=\{0,d,\dots,(n/d-1)d\}$：写 $dk=qn+r$（$0\le r<n$），由 $d\mid n$ 得 $d\mid r$；反之 $[0,n)$ 中 $d$ 的倍数 $r$ 满足 $r=\pi(r)$。所以 $\lvert\langle d\rangle\rvert=n/d$，且对 $0\le a<n$ 有 $a\in\langle d\rangle\iff d\mid a$。
    - 【依据】[F-33(iv)](#f-33)（满同态下理想的像是理想）；带余除法。
7. <a id="f-34-7"></a>$\pi^{-1}(\langle d\rangle)=d\mathbb Z+n\mathbb Z=d\mathbb Z$，所以 $\langle d\rangle$ 决定 $d$，不同的 $d$ 给出不同的理想，共 $\tau(n)$ 个。$\langle d\rangle\subseteq\langle d'\rangle$ ⇒ 取原像得 $d\mathbb Z\subseteq d'\mathbb Z$；反之 $d\mathbb Z\subseteq d'\mathbb Z$ ⇒ 取像得 $\langle d\rangle\subseteq\langle d'\rangle$。再由第 2 步得 $\langle d\rangle\subseteq\langle d'\rangle\iff d'\mid d$。
    - 【依据】[F-33(v)](#f-33)（$\pi^{-1}(\pi(J))=J+\ker\pi$）；$n\mathbb Z\subseteq d\mathbb Z$（$d\mid n$）；第 5、6 步；$\tau(n)$ 的定义。

### <a id="f-35"></a>F-35 交换群的自同态环
<!-- gen:start -->
<details><summary>被引用于 7 处</summary>

**hw07 Diff**：[G-44 卡 第 1 步](batches/hw07-diff.md#g-44-1) · [G-44 卡](batches/hw07-diff.md#g-44) · [专题 J](batches/hw07-diff.md#topic-j)

**hw07 逐步**：[(1) 第 1 步](batches/hw07-stepwise.md#p-1-1) · [(1) 第 6 步](batches/hw07-stepwise.md#p-1-6) · [(S1) 第 1 步](batches/hw07-stepwise.md#p-s1-1) · [(S1) 第 4 步](batches/hw07-stepwise.md#p-s1-4)

</details>
<!-- gen:end -->


**命题：** 设 $A$ 是交换群（加法记号）。(i) $\operatorname{End}(A)$ 在逐点加法 $(f+g)(x)=f(x)+g(x)$ 与复合 $fg=f\circ g$ 下是含幺环，零元为零同态，单位元为 $\mathrm{id}_A$。(ii) $\operatorname{End}(A)$ 的单位恰为 $A$ 的自同构：$U\big(\operatorname{End}(A)\big)=\operatorname{Aut}(A)$。

**证明：**
1. 对 $f,g\in\operatorname{End}(A)$：$(f+g)(x+y)=f(x)+f(y)+g(x)+g(y)=(f+g)(x)+(f+g)(y)$；$-f$ 同理；$(f\circ g)(x+y)=f\big(g(x)+g(y)\big)=f(g(x))+f(g(y))$。所以 $f+g$、$-f$、$f\circ g$ 都属于 $\operatorname{End}(A)$。
    - 【依据】$A$ 交换（交换加项的次序）；同态的定义。
2. $(\operatorname{End}(A),+)$ 是交换群：逐点运算继承 $A$ 的结合律与交换律，零同态是零元，$-f$ 是 $f$ 的负元。
    - 【依据】第 1 步；$A$ 是交换群。
3. 复合满足结合律，$\mathrm{id}_A$ 是乘法单位元。
    - 【依据】映射复合的结合律。
4. 左分配律：$\big(f\circ(g+h)\big)(x)=f\big(g(x)+h(x)\big)=f(g(x))+f(h(x))$；右分配律：$\big((g+h)\circ f\big)(x)=g(f(x))+h(f(x))$。
    - 【依据】$f$ 是同态（左分配律要用）；逐点加法的定义（右分配律）。
5. (ii) $f$ 是单位 $\iff$ 存在 $g\in\operatorname{End}(A)$ 使 $f\circ g=g\circ f=\mathrm{id}_A$ $\iff$ $f$ 是双射（此时逆映射自动是同态）$\iff f\in\operatorname{Aut}(A)$。
    - 【依据】映射有双边逆 $\iff$ 双射；同构的逆映射也保持运算（§0）。

### <a id="f-36"></a>F-36 多项式环：次数与常数项映射
<!-- gen:start -->
<details><summary>被引用于 7 处</summary>

**hw07 Diff**：[G-50 卡 第 3 步](batches/hw07-diff.md#g-50-3) · [专题 N](batches/hw07-diff.md#topic-n)

**hw07 逐步**：[(7) 第 10 步](batches/hw07-stepwise.md#p-7-10) · [(7) 第 12 步](batches/hw07-stepwise.md#p-7-12) · [(S6) 第 9 步](batches/hw07-stepwise.md#p-s6-9) · [(S6) 第 10 步](batches/hw07-stepwise.md#p-s6-10) · [(S6) 第 11 步](batches/hw07-stepwise.md#p-s6-11)

</details>
<!-- gen:end -->


**命题：** 设 $R$ 是交换含幺环。(i) 若 $R$ 是整环，则对非零的 $f,g\in R[x]$ 有 $fg\neq0$ 且 $\deg(fg)=\deg f+\deg g$；所以 $R[x]$ 是整环，且 $fg$ 是非零常数时 $f$、$g$ 都是常数。(ii) 常数项映射 $\varepsilon:R[x]\to R$，$p\mapsto p(0)$ 是保幺的满同态，$\ker\varepsilon=(x)=xR[x]$。

**证明：**
1. 设 $f=\sum_{i\le m}f_ix^i$，$g=\sum_{j\le n}g_jx^j$，$f_m\neq0$，$g_n\neq0$。$fg$ 中 $x^{m+n}$ 的系数为 $f_mg_n$，次数高于 $m+n$ 的系数都是 0。
    - 【依据】多项式乘法的定义（$x^k$ 的系数为 $\sum_{i+j=k}f_ig_j$）。
2. $R$ 是整环，所以 $f_mg_n\neq0$，从而 $fg\neq0$，$\deg(fg)=m+n$。$R[x]$ 交换、含幺、$1\neq0$、没有零因子，是整环。
    - 【依据】整环的定义；第 1 步。
3. 若 $fg$ 是非零常数，则 $m+n=0$，$m=n=0$。
    - 【依据】第 2 步；次数非负。
4. (ii) 和、积的常数项分别是常数项之和、之积；$\varepsilon(1)=1$；对 $c\in R$，$\varepsilon(c)=c$，所以 $\varepsilon$ 满。
    - 【依据】多项式加法与乘法的定义（积的常数项为 $f_0g_0$）。
5. <a id="f-36-5"></a>$p\in\ker\varepsilon\iff p_0=0\iff p=x(p_1+p_2x+\cdots)\in xR[x]$；而 $xR[x]=(x)$。
    - 【依据】直接计算；[F-32(i)](#f-32)。

---

## 第二部分：库引理逐步版（用作依据的 G 编号）

### <a id="g-06"></a>G-06 正规且交平凡推逐元交换
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-06)

<details><summary>被引用于 6 处</summary>

**基础事实**：[G-08 逐步版 第 2 步](#g-08-2)

**索引**：[G-08 条目](lemma-library.md#g-08)

**hw06 Diff**：[附录 (10)](batches/hw06-diff.md#app-10)

**hw06 逐步**：[(4) 第 8 步](batches/hw06-stepwise.md#p-4-8) · [(5) 第 9 步](batches/hw06-stepwise.md#p-5-9) · [(10) 第 8 步](batches/hw06-stepwise.md#p-10-8)

</details>
<!-- gen:end -->

**命题：** $H,K\trianglelefteq G$，$H\cap K=\{e\}$ ⇒ 对一切 $h\in H$、$k\in K$，$hk=kh$。

**证明：**
1. 令 $c=hkh^{-1}k^{-1}$，则 $c=(hkh^{-1})k^{-1}\in K$。
    - 【依据】$hkh^{-1}\in K$（$K$ 正规）；$K$ 对乘法封闭。
2. 又 $c=h(kh^{-1}k^{-1})\in H$。
    - 【依据】$kh^{-1}k^{-1}\in H$（$H$ 正规）；$H$ 对乘法封闭。
3. $c\in H\cap K=\{e\}$，所以 $hkh^{-1}k^{-1}=e$，即 $hk=kh$。
    - 【依据】第 1、2 步；等式两边右乘 $kh$。

### <a id="g-08"></a>G-08 内直积识别与子群乘积算阶公式
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-08)

<details><summary>被引用于 25 处</summary>

**索引**：[G-11 条目](lemma-library.md#g-11) · [G-34 条目](lemma-library.md#g-34) · [反例池](lemma-library.md#pool)

**hw06 Diff**：[拆解表 (10)(c)](batches/hw06-diff.md#tbl-10c) · [拆解表 (14)](batches/hw06-diff.md#tbl-14) · [G-21 卡 第 7 步](batches/hw06-diff.md#g-21-7) · [G-21 卡](batches/hw06-diff.md#g-21) · [G-11 卡](batches/hw06-diff.md#g-11) · [G-11 卡 第 4 步](batches/hw06-diff.md#g-11-4) · [G-11 卡 第 5 步](batches/hw06-diff.md#g-11-5) · [G-11 卡 第 16 步](batches/hw06-diff.md#g-11-16) · [反例池补丁](batches/hw06-diff.md#patch-pool) · [SKIP](batches/hw06-diff.md#skip) · [附录 (4)](batches/hw06-diff.md#app-4) · [附录 (10)](batches/hw06-diff.md#app-10) · [附录 (14)](batches/hw06-diff.md#app-14)

**hw06 逐步**：[(5) 第 6 步](batches/hw06-stepwise.md#p-5-6) · [(10)](batches/hw06-stepwise.md#p-10) · [(14) 第 5 步](batches/hw06-stepwise.md#p-14-5) · [(14)](batches/hw06-stepwise.md#p-14)

**hw05 Diff**：[G-34 卡](batches/hw05-diff.md#g-34) · [G-34 卡 第 9 步](batches/hw05-diff.md#g-34-9)

**hw02 Diff**：[G-38 卡](batches/hw02-diff.md#g-38) · [G-38 卡 第 8 步](batches/hw02-diff.md#g-38-8)

**hw03 Diff**：[专题 E](batches/hw03-diff.md#topic-e)

</details>
<!-- gen:end -->

**命题：** (a) $H,K\trianglelefteq G$，$H\cap K=\{e\}$，$HK=G$ ⇒ $\Phi:H\times K\to G$，$\Phi(h,k)=hk$ 是同构。(b) 对有限子群 $H,K$，集合 $HK=\{hk\}$ 满足 $\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert$。

**证明：**
1. $\Phi((h,k)(h',k'))=\Phi(hh',kk')=hh'kk'$。
    - 【依据】外直积的逐分量运算。
2. <a id="g-08-2"></a>$\Phi(h,k)\Phi(h',k')=hkh'k'=hh'kk'$，所以 $\Phi$ 是同态。
    - 【依据】[G-06](#g-06)（交平凡的正规子群，元素彼此交换：$kh'=h'k$）；第 1 步。
3. $\Phi$ 是满射。
    - 【依据】$HK=G$。
4. <a id="g-08-4"></a>$\Phi$ 是单射。
    - 【依据】[F-13](#f-13)（交平凡时 $hk$ 的表示唯一）。
5. $\Phi$ 是同构。这就证明了 (a)。
    - 【依据】第 2–4 步；同构的定义。
6. 对 (b)，考虑满射 $\mu:H\times K\to HK$，$\mu(h,k)=hk$。对 $t\in H\cap K$ 有 $\mu(ht,t^{-1}k)=hk$。
    - 【依据】$HK$ 的定义；结合律与 $tt^{-1}=e$；$ht\in H$，$t^{-1}k\in K$。
7. 反之若 $h'k'=hk$，令 $t=h^{-1}h'$，则 $t=kk'^{-1}\in H\cap K$，且 $h'=ht$，$k'=t^{-1}k$。
    - 【依据】$h'k'=hk$ 两边左乘 $h^{-1}$、右乘 $k'^{-1}$ 得 $h^{-1}h'=kk'^{-1}$，左边在 $H$、右边在 $K$；再由 $t=kk'^{-1}$ 得 $k'=t^{-1}k$。
8. 所以 $hk$ 的原像恰为 $\{(ht,t^{-1}k):t\in H\cap K\}$，共 $\lvert H\cap K\rvert$ 个。
    - 【依据】第 6、7 步；不同的 $t$ 给出不同的 $ht$（消去律）。
9. $\lvert H\rvert\lvert K\rvert=\lvert HK\rvert\cdot\lvert H\cap K\rvert$。
    - 【依据】第 8 步：$H\times K$ 按 $\mu$ 的原像分成 $\lvert HK\rvert$ 块，每块 $\lvert H\cap K\rvert$ 个元素。

### <a id="g-09"></a>G-09 交换互素元素乘积阶引理
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-09)

<details><summary>被引用于 13 处</summary>

**索引**：[G-23 条目](lemma-library.md#g-23) · [反例池](lemma-library.md#pool)

**hw06 Diff**：[G-23 卡](batches/hw06-diff.md#g-23) · [G-23 卡 第 8 步](batches/hw06-diff.md#g-23-8) · [附录 (9)](batches/hw06-diff.md#app-9)

**hw06 逐步**：[(4) 第 9 步](batches/hw06-stepwise.md#p-4-9) · [(9) 第 8 步](batches/hw06-stepwise.md#p-9-8)

**hw02 Diff**：[拆解表 (S2)](batches/hw02-diff.md#tbl-s2) · [G-09 补丁 第 5 步](batches/hw02-diff.md#patch-g-09-5) · [反例池补丁](batches/hw02-diff.md#patch-pool) · [专题 A](batches/hw02-diff.md#topic-a) · [附录 (S2)](batches/hw02-diff.md#app-s2)

**hw02 逐步**：[(S2)](batches/hw02-stepwise.md#p-s2)

</details>
<!-- gen:end -->

**命题：** $ab=ba$，$\operatorname{ord}a=m$、$\operatorname{ord}b=n$ 有限且 $\gcd(m,n)=1$ ⇒ $\operatorname{ord}(ab)=mn$。

**证明：**
1. 对任意正整数 $k$：$(ab)^k=a^kb^k$。
    - 【依据】对 $k$ 归纳：$(ab)^{k+1}=a^kb^k\,ab=a^k(b^ka)b=a^{k+1}b^{k+1}$，其中 $b^ka=ab^k$ 由 $ba=ab$ 反复使用得到。
2. <a id="g-09-2"></a>$(ab)^{mn}=(a^m)^n(b^n)^m=e$，所以 $s:=\operatorname{ord}(ab)$ 有限且 $s\mid mn$。
    - 【依据】第 1 步；指数律；[F-01](#f-01)（$y^t=e\iff\operatorname{ord}y\mid t$）。
3. $a^s=b^{-s}$，它属于 $\langle a\rangle\cap\langle b\rangle$。
    - 【依据】第 1 步给出 $a^sb^s=(ab)^s=e$，两边右乘 $b^{-s}$。
4. <a id="g-09-4"></a>$\langle a\rangle\cap\langle b\rangle=\{e\}$。
    - 【依据】[F-01](#f-01)（$\lvert\langle a\rangle\rvert=m$，$\lvert\langle b\rangle\rvert=n$）；[F-04](#f-04)（阶互素的有限子群交平凡）。
5. <a id="g-09-5"></a>$a^s=e$ 且 $b^s=e$，所以 $m\mid s$ 且 $n\mid s$。
    - 【依据】第 3、4 步；[F-01](#f-01)。
6. $mn\mid s$。
    - 【依据】初等数论（$\gcd(m,n)=1$ 时 $\operatorname{lcm}(m,n)=mn$，公倍数是 $\operatorname{lcm}$ 的倍数）。
7. $s=mn$。
    - 【依据】第 2、6 步（$s$ 与 $mn$ 互相整除且都是正数）。

### <a id="g-10"></a>G-10 直积元素阶公式（第 (i) 部分）
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-10)
<!-- gen:end -->

**命题：** $(g_1,g_2)\in G_1\times G_2$，$\operatorname{ord}g_1=m$、$\operatorname{ord}g_2=n$ 有限 ⇒ $\operatorname{ord}(g_1,g_2)=\operatorname{lcm}(m,n)$。

**证明：**
1. $(g_1,g_2)^k=(g_1^k,g_2^k)$。
    - 【依据】外直积的逐分量运算，对 $k$ 归纳。
2. <a id="g-10-2"></a>$(g_1,g_2)^k=(e,e)\iff m\mid k$ 且 $n\mid k\iff\operatorname{lcm}(m,n)\mid k$。
    - 【依据】第 1 步；[F-01](#f-01)（$x^k=e\iff\operatorname{ord}x\mid k$）；初等数论（公倍数恰为 $\operatorname{lcm}$ 的倍数）。
3. 使 $(g_1,g_2)^k=(e,e)$ 的最小正整数 $k$ 是 $\operatorname{lcm}(m,n)$。
    - 【依据】第 2 步；阶的定义。

### <a id="g-13"></a>G-13 非平凡有限 $p$-群的中心非平凡（特例）
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-13)

<details><summary>被引用于 4 处</summary>

**基础事实**：[G-04 逐步版 第 5 步](#g-04-5)

**索引**：[G-18 条目](lemma-library.md#g-18)

**hw06 Diff**：[G-18 卡](batches/hw06-diff.md#g-18) · [G-18 卡 第 11 步](batches/hw06-diff.md#g-18-11)

</details>
<!-- gen:end -->

**命题：** $\lvert G\rvert=p^n$，$n\ge1$ ⇒ $Z(G)\neq\{e\}$。

**证明：**
1. $\lvert G\rvert=\lvert Z(G)\rvert+\sum_i[G:C_G(x_i)]$，其中 $x_i$ 取遍不在中心里的共轭类的代表元。
    - 【依据】类方程。
2. 对每个 $i$：$C_G(x_i)\neq G$。
    - 【依据】$x_i\notin Z(G)$，所以有某个 $g$ 与 $x_i$ 不交换，即 $g\notin C_G(x_i)$。
3. 每个 $[G:C_G(x_i)]$ 是 $p$ 的正幂，被 $p$ 整除。
    - 【依据】Lagrange（$[G:C_G(x_i)]$ 整除 $p^n$）；算术基本定理（$p^n$ 的正因子只有 $p^j$）；第 2 步（指数大于 1）。
4. $p\mid\lvert Z(G)\rvert$。
    - 【依据】第 1、3 步；$p\mid\lvert G\rvert$（因为 $n\ge1$）。
5. $\lvert Z(G)\rvert\ge p>1$，所以 $Z(G)\neq\{e\}$。
    - 【依据】$e\in Z(G)$ 给出 $\lvert Z(G)\rvert\ge1$；第 4 步。

### <a id="g-04"></a>G-04 商掉中心子群变循环推全群交换（含 $p^2$ 特例）
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-04)

<details><summary>被引用于 18 处</summary>

**索引**：[G-11 条目](lemma-library.md#g-11) · [G-29 条目](lemma-library.md#g-29) · [G-40 条目](lemma-library.md#g-40)

**hw06 Diff**：[G-11 卡](batches/hw06-diff.md#g-11) · [G-11 卡 第 14 步](batches/hw06-diff.md#g-11-14) · [附录 (5)](batches/hw06-diff.md#app-5)

**hw06 逐步**：[(5) 第 7 步](batches/hw06-stepwise.md#p-5-7)

**hw05 Diff**：[G-29 补丁](batches/hw05-diff.md#patch-g-29) · [G-29 补丁 第 3 步](batches/hw05-diff.md#patch-g-29-3) · [附录 (S6)](batches/hw05-diff.md#app-s6)

**hw05 逐步**：[(S6) 第 3 步](batches/hw05-stepwise.md#p-s6-3)

**hw03 Diff**：[拆解表 (S5)](batches/hw03-diff.md#tbl-s5) · [G-40 卡](batches/hw03-diff.md#g-40) · [G-40 卡 第 5 步](batches/hw03-diff.md#g-40-5) · [专题 F](batches/hw03-diff.md#topic-f) · [附录 (S5)](batches/hw03-diff.md#app-s5)

**hw03 逐步**：[(S5) 第 2 步](batches/hw03-stepwise.md#p-s5-2) · [(S5) 第 5 步](batches/hw03-stepwise.md#p-s5-5)

</details>
<!-- gen:end -->

**命题：** (a) $H\le Z(G)$ 且 $G/H$ 循环 ⇒ $G$ 交换。(b) $\lvert G\rvert=p^2$（$p$ 素数）⇒ $G$ 交换。

**证明：**
1. $H\trianglelefteq G$，所以 $G/H$ 有意义。
    - 【依据】对 $h\in H\subseteq Z(G)$：$ghg^{-1}=hgg^{-1}=h$；正规子群的定义。
2. 设 $G/H=\langle gH\rangle$。任意 $x\in G$ 可写成 $x=g^ih$，其中 $h\in H$。
    - 【依据】循环群的定义（$xH=(gH)^i=g^iH$，商群运算）；陪集相等的判别（$g^iH=xH\iff(g^i)^{-1}x\in H$）。
3. 任取 $x=g^ih$、$y=g^jh'$（$h,h'\in H$），则 $xy=g^ihg^jh'=g^{i+j}hh'$，$yx=g^jh'g^ih=g^{i+j}h'h=g^{i+j}hh'$。
    - 【依据】$h,h'\in Z(G)$ 与一切元素交换；指数律。
4. $xy=yx$，所以 $G$ 交换。这就证明了 (a)。
    - 【依据】第 3 步。
5. <a id="g-04-5"></a>对 (b)：$\lvert Z(G)\rvert\in\{p,p^2\}$。
    - 【依据】[G-13](#g-13)（非平凡有限 $p$-群的中心非平凡）；中心是子群；Lagrange（$\lvert Z(G)\rvert$ 整除 $p^2$）。
6. 若 $\lvert Z(G)\rvert=p^2$，则 $Z(G)=G$，$G$ 交换。
    - 【依据】中心的定义。
7. <a id="g-04-7"></a>若 $\lvert Z(G)\rvert=p$，则 $\lvert G/Z(G)\rvert=p$，$G/Z(G)$ 循环，由 (a) 得 $G$ 交换。
    - 【依据】Lagrange；[F-05](#f-05)（素数阶群循环）；第 1–4 步（取 $H=Z(G)$）。

### <a id="g-07"></a>G-07 平方恒等（$\forall x,\ x^2=e$）必交换
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-07)

<details><summary>被引用于 4 处</summary>

**hw06 Diff**：[G-19 卡](batches/hw06-diff.md#g-19) · [G-19 卡 第 6 步](batches/hw06-diff.md#g-19-6)

**hw03 Diff**：[G-40 卡 第 9 步](batches/hw03-diff.md#g-40-9)

**hw03 逐步**：[(S5) 第 5 步](batches/hw03-stepwise.md#p-s5-5)

</details>
<!-- gen:end -->

**命题：** 若对一切 $x\in G$ 有 $x^2=e$，则 $G$ 交换。

**证明：**
1. 对一切 $x$：$x^{-1}=x$。
    - 【依据】$x^2=e$ 两边左乘 $x^{-1}$。
2. 对一切 $x,y$：$xy=(xy)^{-1}=y^{-1}x^{-1}=yx$。
    - 【依据】第 1 步分别用于 $xy$、$y$、$x$；$(xy)^{-1}=y^{-1}x^{-1}$。

### <a id="g-03"></a>G-03 特征子群传递正规性
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-03)

<details><summary>被引用于 19 处</summary>

**索引**：[G-22 条目](lemma-library.md#g-22) · [G-38 条目](lemma-library.md#g-38) · [反例池](lemma-library.md#pool)

**hw06 Diff**：[拆解表 (7)](batches/hw06-diff.md#tbl-7) · [G-17 卡 第 21 步](batches/hw06-diff.md#g-17-21) · [G-17 卡](batches/hw06-diff.md#g-17) · [G-21 卡](batches/hw06-diff.md#g-21) · [G-22 卡](batches/hw06-diff.md#g-22) · [G-22 卡 第 13 步](batches/hw06-diff.md#g-22-13) · [G-03 补丁 第 4 步](batches/hw06-diff.md#patch-g-03-4)

**hw02 Diff**：[拆解表 (9)](batches/hw02-diff.md#tbl-9) · [G-38 卡](batches/hw02-diff.md#g-38) · [G-03 补丁](batches/hw02-diff.md#patch-g-03) · [G-03 补丁 第 5 步](batches/hw02-diff.md#patch-g-03-5) · [反例池补丁](batches/hw02-diff.md#patch-pool) · [专题 D](batches/hw02-diff.md#topic-d) · [附录 (9)](batches/hw02-diff.md#app-9)

**hw02 逐步**：[(9)](batches/hw02-stepwise.md#p-9)

**hw03 Diff**：[专题 F](batches/hw03-diff.md#topic-f)

</details>
<!-- gen:end -->

**命题：** 若 $K\operatorname{char}H$ 且 $H\trianglelefteq G$，则 $K\trianglelefteq G$。

**证明：**
1. 对 $g\in G$，$c_g(h)=ghg^{-1}$ 把 $H$ 映到 $H$。
    - 【依据】$H\trianglelefteq G$。
2. <a id="g-03-2"></a>$c_g$ 限制在 $H$ 上是 $H$ 的自同构。
    - 【依据】[F-02](#f-02)（共轭是同构，限制到 $H$ 上仍保持乘法且为单射）；第 1 步对 $g^{-1}$ 也成立，$c_{g^{-1}}$ 在 $H$ 上给出它的逆，所以是满射。
3. $gKg^{-1}=c_g(K)=K$。
    - 【依据】第 2 步；$K\operatorname{char}H$（$K$ 在 $H$ 的一切自同构下不变）。
4. $K\trianglelefteq G$。
    - 【依据】第 3 步对一切 $g$ 成立；正规子群的定义。

### <a id="g-02"></a>G-02 指标阶乘判别法
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-02)
<!-- gen:end -->

> 这里是 G-02(b) 的逐步证明；v0.4 升级后的完整卡片（含 (a) 正规核、(c) 单群版）及其详细证明见 `batches/hw05-diff.md`。

**命题：** 设 $G$ 有限，$H\le G$，$[G:H]=n$，且 $\lvert G\rvert\nmid n!$。则 $K=\bigcap_{x\in G}xHx^{-1}$ 是 $G$ 的非平凡正规子群，且 $K\le H$。

**证明：**
1. <a id="g-02-1"></a>$G$ 左乘作用于 $G/H$，得同态 $\rho:G\to\operatorname{Sym}(G/H)\cong S_n$，其核为 $K$，$K\le H$，$K\trianglelefteq G$。
    - 【依据】[F-08](#f-08)（左乘作用于 $G/H$ 给出同态，核为 $\bigcap xHx^{-1}$，含于 $H$ 且正规）；对 $n$ 个陪集编号得 $\operatorname{Sym}(G/H)\cong S_n$。
2. $G/K\cong\rho(G)\le S_n$，所以 $\lvert G/K\rvert$ 整除 $n!$。
    - 【依据】第一同构定理；同态像是子群；Lagrange（在 $S_n$ 中，$\lvert S_n\rvert=n!$）。
3. 若 $K=\{e\}$，则 $\lvert G\rvert=\lvert G/K\rvert$ 整除 $n!$，与假设矛盾；所以 $K\neq\{e\}$。
    - 【依据】第 2 步。
