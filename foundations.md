# 基础事实库（foundations）

> 用途：给 `batches/hwNN-stepwise.md` 中的逐步证明提供依据。每次引用都在括号里写出被引用的内容。
> 第一部分 F-xx 是不在引理库中的基础小事实；第二部分是逐步证明中用作依据的库引理（逐步版）。

## 0. 引用规则

**可以直接引用、不再证明的内容**（引用时附一句内容）：

- **集合、映射与幺半群**（第一次作业起）：
  - *映射*：映射 $f:A\to B$，像 $f(S)=\{f(s):s\in S\}$；单射（$f(a_1)=f(a_2)\Rightarrow a_1=a_2$）、满射（$f(A)=B$）、双射（既单又满）；复合 $(g\circ f)(a)=g(f(a))$ 满足结合律；恒等映射 $\mathrm{id}_A$，$f\circ\mathrm{id}_A=f=\mathrm{id}_B\circ f$；双射 $f$ 有逆映射 $f^{-1}$（$f^{-1}(b)$ 是 $b$ 的唯一原像），$f^{-1}\circ f=\mathrm{id}_A$，$f\circ f^{-1}=\mathrm{id}_B$；左逆（$g:B\to A$，$g\circ f=\mathrm{id}_A$）、右逆（$h:B\to A$，$f\circ h=\mathrm{id}_B$）；空集到 $B$ 恰有一个映射（空映射，它是单射）。$X$ 到自身的全体映射记作 $\operatorname{Map}(X,X)$，全体双射记作 $\operatorname{Sym}(X)$（在复合下是群）。
  - *有限集计数*：$f$ 单射时 $\lvert f(S)\rvert=\lvert S\rvert$；一般地 $\lvert f(S)\rvert\le\lvert S\rvert$；有限集的子集元素个数不超过原集，真子集的元素个数严格较少（等价地：有限集的子集若与它元素个数相同，则二者相等）；抽屉原理。
  - *选择公理*：对一族非空集合 $\{S_b\}_{b\in B}$，可以同时从每个 $S_b$ 中取出一个元素 $s_b$（即存在映射 $b\mapsto s_b\in S_b$）。$B$ 有限时不需要它。
  - *半群与幺半群*：半群（集合连同一个满足结合律的二元运算）；幺半群（含单位元 $e$ 的半群；单位元唯一：$e=ee'=e'$）。在幺半群中：$x$ 的左逆（$yx=e$）、右逆（$xy=e$）、可逆元（存在 $y$ 使 $xy=yx=e$）；全体可逆元的集合记作 $U(M)$。左消去律（$ax=ay\Rightarrow x=y$）、右消去律（$xa=ya\Rightarrow x=y$）。例：$\operatorname{Map}(X,X)$ 在复合下、$M_n(R)$（$R$ 含幺）在矩阵乘法下、含幺环在乘法下都是幺半群。幺半群语境下的 $U(M)$ 不要求 $e$ 与某个"零元"不同；按环论谈"单位"时仍要求 $1\neq0$（`conventions.md` C.11、C.12）。
- **定义**：群、子群、陪集、正规子群（对一切 $g$ 有 $gHg^{-1}=H$；只验证 $gHg^{-1}\subseteq H$ 对一切 $g$ 成立也够，因为对 $g^{-1}$ 使用它就得到反包含）、商群（运算 $(xN)(yN)=xyN$）、同态与同构（同构 = 保持乘法的双射）、群作用、轨道与稳定化子、正规化子 $N_G(H)=\{g:gHg^{-1}=H\}$、中心与中心化子（第一次作业起，对任意子集 $X\subseteq G$ 同样定义 $gXg^{-1}=\{gxg^{-1}:x\in X\}$、$N_G(X)=\{g:gXg^{-1}=X\}$、$C_G(X)=\{g:gx=xg,\ \forall x\in X\}$；中心 $Z(G)=C_G(G)$，也记作 $C(G)$）、元素的阶（使 $x^n=e$ 的最小正整数 $n$）、Sylow $p$-子群（阶等于 $\lvert G\rvert$ 的 $p$-部分的子群）、外直积（逐分量运算）、内直积（$H,K\trianglelefteq G$，$H\cap K=\{e\}$，$HK=G$）、单群（没有非平凡真正规子群）、特征子群（在 $G$ 的一切自同构下不变的子群，记作 $K\operatorname{char}G$）、交错群 $A_n=\ker\mathrm{sgn}$、二面体群 $D_n$（$n\ge3$，正 $n$ 边形的对称群：由旋转 $r$ 与反射 $s$ 生成，$\operatorname{ord}r=n$，$\operatorname{ord}s=2$，$srs^{-1}=r^{-1}$，$2n$ 个元素 $r^is^j$（$0\le i<n$，$j\in\{0,1\}$）互不相同；$n=p$ 为素数时即 $D_p$）、共轭类 $\operatorname{cl}(a)=\{gag^{-1}:g\in G\}$（也记作 $a^G$；$H\le G$ 时 $a^H=\{hah^{-1}:h\in H\}$）、传递作用（只有一条轨道）、忠实作用（作用的核平凡）、不动点集 $X^g=\{x:g.x=x\}$、$\operatorname{core}_G(H)=\bigcap_{g\in G}gHg^{-1}$、轮换型（置换的不交轮换分解中各轮换长度组成的多重集，计入 1-轮换）、轮换的点集（轮换 $c=(a_1\,\cdots\,a_k)$ 所列的点 $\{a_1,\dots,a_k\}$，也称它的轨道块；$k\ge2$ 时它就是通常的支撑 $\operatorname{supp}c=\{x:c(x)\neq x\}$，而 1-轮换 $(a)$ 的点集为 $\{a\}$、支撑为空集。含 1-轮换的不交轮换分解中，各轮换的点集划分 $\{1,\dots,n\}$）、正则作用（传递且稳定化子平凡）、四元数群 $Q_8=\{\pm1,\pm i,\pm j,\pm k\}$（$-1$ 与一切元素交换，$(-1)^2=1$，$i^2=j^2=k^2=-1$，$ij=k=-ji$，$jk=i=-kj$，$ki=j=-ik$）。
- **定义级常用事实**：子群判别法（非空且对 $xy^{-1}$ 封闭）；子群之交是子群；陪集划分（左陪集两两相等或不交、并起来是 $G$，每个陪集含 $\lvert H\rvert$ 个元素；右陪集同样成立）；陪集相等的判别（$aH=bH\iff a^{-1}b\in H$）；同态的核是正规子群、同态像是子群；同态单射 $\iff$ 核平凡；轨道划分（作用的轨道两两不交、并起来是整个集合）；交换群的子群都正规；消去律；指数律（$x^{m+n}=x^mx^n$，$(x^m)^n=x^{mn}$）；置换的不交轮换分解（每个置换都是不交轮换之积，含 1-轮换时在不计顺序的意义下唯一；不交轮换可交换）。
- **初等数论**：带余除法；Euclid 引理（$a\mid bc$ 且 $\gcd(a,b)=1$ ⇒ $a\mid c$）；算术基本定理（特别地，$p^n$ 的正因子只有 $p^j$，$0\le j\le n$）；$\gcd$、$\operatorname{lcm}$ 的基本性质（公倍数恰为 $\operatorname{lcm}$ 的倍数，$\gcd(m,n)=1\Rightarrow\operatorname{lcm}(m,n)=mn$，$\gcd(cx,cy)=c\gcd(x,y)$（$c\ge1$），$\gcd(k,m)=\gcd(k+qm,m)$）；Bézout（存在整数 $u,v$ 使 $um+vn=\gcd(m,n)$）。（第一次作业起）扩展 Euclid 算法给出 Bézout 系数 $u,v$；$a$ 与 $n$ 的公因数整除 $au+nv$；同余 $a\equiv b\pmod n$（即 $n\mid a-b$）是等价关系，剩余类记作 $[a]=a+n\mathbb Z$，$[a]=[b]\iff n\mid a-b$，每个剩余类恰含 $0,1,\dots,n-1$ 中的一个代表（带余除法）。（剩余类乘法 $[a][b]=[ab]$ 的良定性不在此列，由 [hw01 (4)](batches/hw01-stepwise.md#p-4) 证明。）（hw06r 起）$v_p(m)$ 表示正整数 $m$ 的素因子分解中素数 $p$ 的指数，$m=\prod_pp^{v_p(m)}$，$a\mid b\iff$ 对一切素数 $p$ 有 $v_p(a)\le v_p(b)$；正整数 $a$ 的分拆（把 $a$ 写成不计顺序的若干正整数之和，记作从大到小排列的一列正整数）与分拆数 $P(a)$，逐一列举得 $P(1),\dots,P(6)=1,2,3,5,7,11$。
- **环论**（第七次作业起；域、$K[x]$ 的定义与常用事实另见下面"域与多项式"两项）：
  - *定义*：
    - 环 $(R,+,\cdot)$：$(R,+)$ 是交换群，乘法满足结合律，且对加法满足左、右分配律；**不要求**有乘法单位元。含幺环：有乘法单位元 $1$。交换环：乘法可交换。零环 $\{0\}$。
    - 子环：对减法与乘法封闭的非空子集。左理想：加法子群 $I$，且对一切 $r\in R$ 有 $rI\subseteq I$；右理想同理（$Ir\subseteq I$）；理想（双边理想）：既是左理想又是右理想。"理想"不加说明时指双边理想。平凡理想：$\{0\}$ 与 $R$；真理想：$I\neq R$。
    - 交换含幺环 $R$ 中：主理想 $(a)=aR=\{ar:r\in R\}$；$(a_1,\dots,a_n)=a_1R+\cdots+a_nR$（[F-39](#f-39) 证明它们是含这些元素的最小理想）。
    - （hw07r 起）任意环 $R$ 中，子集 $S$ 生成的理想 $(S)$：含 $S$ 的全体理想之交，它是含 $S$ 的最小理想，$R$ 交换含幺时与上一条的记号一致（[F-46](#f-46)）；理想 $I$ 有限生成：存在有限集 $S$ 使 $I=(S)$；理想升链：理想 $I_1\subseteq I_2\subseteq\cdots$。
    - 理想的和 $I+J=\{x+y:x\in I,\ y\in J\}$；积 $IJ$ 为一切有限和 $\sum_kx_ky_k$（$x_k\in I$，$y_k\in J$）组成的集合。
    - 商环 $R/I$（$I$ 为理想）：加法商群 $R/I$ 上的乘法 $(a+I)(b+I)=ab+I$；自然映射 $\pi:R\to R/I$，$a\mapsto a+I$。
    - 含幺环中：单位（存在 $b$ 使 $ab=ba=1$）与单位群 $U(R)$；零因子（**非零**元 $a$，存在非零 $b$ 使 $ab=0$ 或 $ba=0$；本库约定 $0$ 不算零因子）；幂零元（某个 $a^k=0$，$k\ge1$）；幂等元（$e^2=e$）。
    - 整环：交换含幺环，$1\neq0$，没有零因子。除环（体）：含幺环，$1\neq0$，每个非零元都是单位。域：交换的除环。
    - 单环：$R\neq\{0\}$，且 $R$ 的理想只有 $\{0\}$ 与 $R$。
    - 素理想（$R$ 交换）：$P\neq R$，且 $ab\in P\Rightarrow a\in P$ 或 $b\in P$。极大理想：$M\neq R$，且不存在理想 $J$ 使 $M\subsetneq J\subsetneq R$。
    - 环同态：$f(a+b)=f(a)+f(b)$，$f(ab)=f(a)f(b)$；**不要求** $f(1)=1$，要求时称为保幺的。核 $\ker f=\{a:f(a)=0\}$；单同态、满同态；环同构（保持加法与乘法的双射）。
    - 剩余类环 $\mathbb Z_n=\{0,1,\dots,n-1\}$（$n\ge1$），加法与乘法都取模 $n$ 的余数；整数 $a$ 在 $\mathbb Z_n$ 中表示它模 $n$ 的余数。
    - 矩阵环 $M_n(R)$；矩阵单位 $E_{ij}$（$R$ 含幺，$(i,j)$ 位置为 1、其余为 0）；$aE_{ij}$ 表示 $(i,j)$ 位置为 $a$、其余为 0 的矩阵。
    - 交换群 $A$（加法记号）的自同态环 $\operatorname{End}(A)$：全体群同态 $A\to A$，加法 $(f+g)(x)=f(x)+g(x)$，乘法为复合 $fg=f\circ g$（[F-42](#f-42) 证明它是环）。
    - 多项式环 $R[x]$（$R$ 交换含幺）：系数在 $R$ 中、只有有限个非零系数的形式表达式 $\sum p_ix^i$，按通常的方式相加、相乘（$x^k$ 的系数为 $\sum_{i+j=k}f_ig_j$）；它是交换含幺环。非零多项式的次数 $\deg$；常数项 $p(0)=p_0$。
    - Gauss 整数环 $\mathbb Z[i]=\{a+bi:a,b\in\mathbb Z\}$：$\mathbb C$ 中对减法与乘法封闭、含 1 的子集，因而是交换含幺环。
  - *定义级常用事实*：子环判别法（非空且对减法、乘法封闭 ⇒ 子环，在继承的运算下是环）；理想判别法（非空、对减法封闭，且对一切 $r\in R$ 有 $ra,ar\in I$）；理想都是加法子群；环同态的核是理想、像是子环；环同态单射 $\iff$ 核为 $\{0\}$；环同构的逆映射是环同构，同构保持交换、含幺、整环、域等性质；商环 $R/I$ 的乘法良定，$R/I$ 是环（$R$ 交换时 $R/I$ 交换，$R$ 含幺时 $1+I$ 是 $R/I$ 的单位元），$\pi$ 是满同态，$\ker\pi=I$，且 $a+I=0+I\iff a\in I$；有限和的分配律 $\big(\sum_ia_i\big)\big(\sum_jb_j\big)=\sum_{i,j}a_ib_j$。
  - *具名定理*：环的第一同构定理（环的满同态 $f:R\to S$ ⇒ $a+\ker f\mapsto f(a)$ 是环同构 $R/\ker f\cong S$）。
- **域与多项式的定义**（第八次作业起）：交换环、域、子域（含 $1$、对加减乘及非零元求逆封闭的子集）；域扩张 $F/K$（$K$ 是 $F$ 的子域），$F$ 自然是 $K$ 上的向量空间，扩张次数 $[F:K]=\dim_KF$（可以是 $\infty$），有限扩张（$[F:K]<\infty$）；中间域（满足 $K\subseteq E\subseteq F$ 的子域 $E$）；$K(S)$（$F$ 中包含 $K\cup S$ 的全部子域之交），$K(u_1,\dots,u_n)=K(\{u_1,\dots,u_n\})$，单扩张（$F=K(u)$），本原元（满足 $F=K(u)$ 的 $u$）；$K[u]=\{f(u):f\in K[x]\}$；代数元（存在非零 $f\in K[x]$ 使 $f(u)=0$）与超越元（不是代数元的元素），代数扩张（每个元素都代数），$K=\mathbb Q$ 时称代数数、超越数；多项式环 $K[x]$、次数、首一多项式；不可约多项式（次数 $\ge1$，且不能写成两个次数更低的多项式之积）；有理函数域 $K(x)$（元素为 $f/g$，$f,g\in K[x]$，$g\neq0$）；极小多项式（以 $u$ 为根的首一多项式中次数最小者，存在与唯一见 [F-32](#f-32)），$u$ 在 $K$ 上的次数指 $[K(u):K]$。
- **域与多项式的常用事实**：子域之交是子域；域中两个非零元之积非零（无零因子），所以 $K[x]$ 中 $\deg(fg)=\deg f+\deg g$（$f,g\neq0$），且 $fg=fh$、$f\neq0$ ⇒ $g=h$；多项式带余除法（$g\neq0$ 时有唯一的 $q,r$ 使 $f=qg+r$，$r=0$ 或 $\deg r<\deg g$）；因式定理（$f(a)=0\iff(x-a)\mid f$）；$n$ 次非零多项式在域中至多有 $n$ 个根；$K[x]$ 中的 $\gcd$ 与 Bézout（存在 $a,b\in K[x]$ 使 $af+bg=\gcd(f,g)$）；不可约多项式的 Euclid 引理（$p$ 不可约，$p\mid fg$ ⇒ $p\mid f$ 或 $p\mid g$）；唯一分解（次数 $\ge1$ 的多项式等于一个非零常数乘若干首一不可约多项式，不计顺序唯一），特别地，两个不同的首一不可约多项式互素，同时整除 $f$ 时它们的乘积也整除 $f$；代入保持运算（对含 $K$ 的交换环 $R$ 中的元素 $r$，$f\mapsto f(r)$ 保持加法与乘法，把 $K$ 中的元素映成自身）；系数比较（两个多项式相等当且仅当各次系数相等）。
- **线性代数**：有限维向量空间有基；域 $F$ 上的 $n$ 维向量空间同构于 $F^n$；行列式乘法性 $\det(AB)=\det A\det B$，方阵 $A$ 可逆 $\iff\det A\neq0$。（第八次作业起）$n$ 维空间中任意 $n+1$ 个向量线性相关；有限个向量张成的空间是有限维的，维数不超过向量的个数；有限维空间的子空间也有限维，维数不超过全空间的维数，维数相等时子空间等于全空间；线性无关的向量个数不超过维数；线性映射的复合对应矩阵的乘积；Cayley–Hamilton 定理（$\chi_A(t)=\det(tI-A)$ 满足 $\chi_A(A)=0$）。（第七次作业起）矩阵乘法满足结合律，对加法满足左、右分配律；对任意环 $R$，$M_n(R)$ 在矩阵加法与乘法下是环，$R$ 含幺时以单位矩阵 $I_n$ 为单位元。$R$ 含幺时，矩阵单位满足 $(aE_{ij})(bE_{kl})=\delta_{jk}(ab)E_{il}$，每个矩阵可写成 $A=\sum_{i,j}a_{ij}E_{ij}$，标量矩阵满足 $(rI_n)A=(ra_{ij})$、$A(rI_n)=(a_{ij}r)$。整数矩阵 $M\in M_n(\mathbb Z)$ 给出 $\mathbb Z^n$（列向量）的加法自同态 $v\mapsto Mv$。（第一次作业起）数域（含 $\mathbb Q$ 的 $\mathbb C$ 的子域）；线性映射 $\mathcal A:V\to W$ 的核 $\ker\mathcal A$ 与像 $\operatorname{Im}\mathcal A$ 是子空间；线性映射是加法群同态，所以 $\mathcal A$ 单射 $\iff\ker\mathcal A=\{0\}$；秩–零度定理（$V$ 有限维时 $\dim\ker\mathcal A+\dim\operatorname{Im}\mathcal A=\dim V$）；线性映射由基的像唯一决定，且基的像可以任意指定（线性延拓）；$n$ 阶方阵 $A$ 给出 $F^n$ 上的线性变换 $x\mapsto Ax$，$A\mapsto(x\mapsto Ax)$ 是 $M_n(F)$ 到 $F^n$ 上全体线性变换的双射，把乘积变成复合、把 $I_n$ 变成 $\mathrm{id}$；一般线性群 $GL_n(F)$（$F$ 上 $n$ 阶可逆矩阵在乘法下的群）与特殊线性群 $SL_n(F)=\{A:\det A=1\}$（$\det$ 的核，是子群）；数量矩阵 $\lambda I_n$，$\det(\lambda I_n)=\lambda^n$；三角矩阵的行列式等于对角元之积；Kronecker 记号 $\delta_{rs}$（$r=s$ 时为 1，否则为 0），$E_{ij}$ 的 $(k,l)$ 元为 $\delta_{ki}\delta_{lj}$；$F[x]$ 是以 $1,x,x^2,\dots$ 为基的无限维 $F$-向量空间。
- **数系与复数**：$\mathbb Z\subset\mathbb Q\subset\mathbb R\subset\mathbb C$ 在加法下都是群；$\mathbb Q^*,\mathbb R^*,\mathbb C^*$（非零元）在乘法下都是群（域的公理）。复数的模满足 $\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$，$\lvert z\rvert=0\iff z=0$，$z\bar z=\lvert z\rvert^2$。Euler 公式：$e^{i\theta}=\cos\theta+i\sin\theta$（$\theta\in\mathbb R$），$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$，$\lvert e^{i\theta}\rvert=1$。极坐标：每个非零复数可写成 $z=\lvert z\rvert e^{i\theta}$（$\theta\in\mathbb R$）。$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$。每个正实数 $r$ 有正的 $n$ 次方根 $r^{1/n}$。（第八次作业起）$\mathbb Q\subseteq\mathbb R\subseteq\mathbb C$ 都是域，前者是后者的子域；$\mathbb C$ 中每个元素唯一地写成 $a+bi$（$a,b\in\mathbb R$），$i\notin\mathbb R$；实数的平方非负；$\sqrt[3]2$ 指 $2$ 的实立方根，正实数 $r$ 的 $\sqrt r$ 指正平方根。（第七次作业起）$\mathbb Z$ 是整环，单位只有 $\pm1$；复共轭满足 $\overline{z+w}=\bar z+\bar w$，$\overline{zw}=\bar z\bar w$。（第一次作业起）$\mathbb R^+=\mathbb R_{>0}$、$\mathbb Q_{>0}$ 在乘法下是群；实指数函数 $\exp:\mathbb R\to\mathbb R_{>0}$ 满足 $\exp(x+y)=\exp x\exp y$、$\exp0=1$，严格递增，是到 $\mathbb R_{>0}$ 的双射，逆映射为 $\ln$；$\sqrt2\notin\mathbb Q$；每个有理数可写成 $p/q$（$p\in\mathbb Z$，$q\in\mathbb Z_{>0}$）；$\mathbb Q$、$\mathbb R$ 中 $nx=0$（$n$ 为非零整数）推出 $x=0$。
- **具名定理**：Lagrange 定理（有限群中 $\lvert G\rvert=\lvert H\rvert[G:H]$）；第一同构定理（满同态 $\varphi:G\to H$ ⇒ $G/\ker\varphi\cong H$）；轨道-稳定化子定理（轨道长 $=[G:\operatorname{Stab}]$）；类方程；Cauchy 定理（素数 $p$ 整除 $\lvert G\rvert$ ⇒ $G$ 有 $p$ 阶元）；Sylow 第一定理（Sylow $p$-子群存在）；Sylow 第二定理（任意两个 Sylow $p$-子群共轭；每个 $p$-子群都含于某个 Sylow $p$-子群）；Sylow 第三定理（$\lvert G\rvert=p^am$，$p\nmid m$ ⇒ $n_p\mid m$ 且 $n_p\equiv1\pmod p$）；置换奇偶性定理（$\mathrm{sgn}$ 是同态，对换的符号为 $-1$）；（第八次作业起）Eisenstein 判别法（$f=a_nx^n+\dots+a_0\in\mathbb Z[x]$，$n\ge1$，若有素数 $p$ 使 $p\nmid a_n$，$p\mid a_i$（$0\le i<n$），$p^2\nmid a_0$，则 $f$ 在 $\mathbb Q$ 上不可约）；有理根定理（$f\in\mathbb Z[x]$ 的首项系数为 $a_n$、常数项为 $a_0$，既约分数 $r/s$ 是 $f$ 的根 ⇒ $r\mid a_0$，$s\mid a_n$）；Lindemann 定理（$\pi$ 在 $\mathbb Q$ 上超越）。（hw06r 起）有限交换群基本定理（初等因子形式：阶大于 1 的有限交换群 $G$ 同构于有限个素数幂阶循环群之积 $\mathbb Z_{p_1^{e_1}}\times\cdots\times\mathbb Z_{p_k^{e_k}}$（$p_i$ 为素数，可以重复，$e_i\ge1$），并且多重集 $\{p_1^{e_1},\dots,p_k^{e_k}\}$ 由 $G$ 的同构类唯一确定，称为 $G$ 的初等因子；1 阶群看作空直积。不变因子形式由 [G-65](batches/hw06r-diff.md#g-65) 从这一形式推出）。

**基础事实 F-xx**：上面没有列出、但证明中要用的小事实，下面逐条给出逐步证明。F-k 的证明只引用上面的内容和编号小于 k 的 F，所以没有循环论证。

**书写格式**：每步一行陈述，下面一行【依据】。"直接计算"表示只用到数字或符号运算。

---

## 第一部分：基础事实

### <a id="f-01"></a>F-01 元素的阶
<!-- gen:start -->
<details><summary>被引用于 117 处</summary>

**基础事实**：[F-05 第 1 步](#f-05-1) · [F-05 第 3 步](#f-05-3) · [F-06 第 4 步](#f-06-4) · [F-12 第 2 步](#f-12-2) · [F-14 第 1 步](#f-14-1) · [F-14 第 2 步](#f-14-2) · [F-14 第 4 步](#f-14-4) · [F-18 第 3 步](#f-18-3) · [F-20 第 1 步](#f-20-1) · [F-20 第 2 步](#f-20-2) · [F-24 第 6 步](#f-24-6) · [F-24 第 7 步](#f-24-7) · [F-25 第 1 步](#f-25-1) · [F-26 第 5 步](#f-26-5) · [G-09 逐步版 第 2 步](#g-09-2) · [G-09 逐步版 第 4 步](#g-09-4) · [G-09 逐步版 第 5 步](#g-09-5) · [G-10 逐步版 第 2 步](#g-10-2) · [G-16 逐步版 第 3 步](#g-16-3) · [G-16 逐步版 第 4 步](#g-16-4)

**hw06 Diff**：[G-17 卡 第 1 步](batches/hw06-diff.md#g-17-1) · [G-17 卡 第 6 步](batches/hw06-diff.md#g-17-6) · [G-17 卡 第 8 步](batches/hw06-diff.md#g-17-8) · [G-17 卡 第 11 步](batches/hw06-diff.md#g-17-11) · [G-19 卡 第 1 步](batches/hw06-diff.md#g-19-1) · [G-20 卡 第 2 步](batches/hw06-diff.md#g-20-2) · [G-20 卡 第 4 步](batches/hw06-diff.md#g-20-4) · [G-23 卡 第 2 步](batches/hw06-diff.md#g-23-2) · [G-23 卡 第 3 步](batches/hw06-diff.md#g-23-3) · [G-23 卡 第 5 步](batches/hw06-diff.md#g-23-5) · [G-23 卡 第 7 步](batches/hw06-diff.md#g-23-7) · [G-23 卡 第 8 步](batches/hw06-diff.md#g-23-8) · [G-23 卡 第 9 步](batches/hw06-diff.md#g-23-9) · [G-23 卡 第 12 步](batches/hw06-diff.md#g-23-12) · [G-24 卡 第 5 步](batches/hw06-diff.md#g-24-5) · [G-10 卡 第 2 步](batches/hw06-diff.md#g-10-2) · [G-10 卡 第 7 步](batches/hw06-diff.md#g-10-7) · [G-10 卡 第 8 步](batches/hw06-diff.md#g-10-8) · [G-11 卡 第 15 步](batches/hw06-diff.md#g-11-15) · [G-11 卡 第 16 步](batches/hw06-diff.md#g-11-16)

**hw06 逐步**：[(3) 第 1 步](batches/hw06-stepwise.md#p-3-1) · [(4) 第 6 步](batches/hw06-stepwise.md#p-4-6) · [(4) 第 10 步](batches/hw06-stepwise.md#p-4-10) · [(8) 第 6 步](batches/hw06-stepwise.md#p-8-6) · [(8) 第 8 步](batches/hw06-stepwise.md#p-8-8) · [(9) 第 2 步](batches/hw06-stepwise.md#p-9-2) · [(9) 第 4 步](batches/hw06-stepwise.md#p-9-4) · [(9) 第 9 步](batches/hw06-stepwise.md#p-9-9) · [(9) 第 10 步](batches/hw06-stepwise.md#p-9-10) · [(9) 第 16 步](batches/hw06-stepwise.md#p-9-16) · [(11) 第 2 步](batches/hw06-stepwise.md#p-11-2)

**hw04 逐步**：[(S5) 第 3 步](batches/hw04-stepwise.md#p-s5-3)

**hw05 Diff**：[G-33 卡 第 8 步](batches/hw05-diff.md#g-33-8)

**hw05 逐步**：[(1) 第 3 步](batches/hw05-stepwise.md#p-1-3)

**hw02 Diff**：[G-35 卡 第 6 步](batches/hw02-diff.md#g-35-6) · [G-35 卡 第 8 步](batches/hw02-diff.md#g-35-8) · [G-35 卡 第 9 步](batches/hw02-diff.md#g-35-9) · [G-36 卡 第 1 步](batches/hw02-diff.md#g-36-1) · [G-36 卡 第 2 步](batches/hw02-diff.md#g-36-2) · [G-36 卡 第 3 步](batches/hw02-diff.md#g-36-3) · [G-36 卡 第 4 步](batches/hw02-diff.md#g-36-4) · [G-36 卡 第 5 步](batches/hw02-diff.md#g-36-5) · [G-36 卡 第 7 步](batches/hw02-diff.md#g-36-7) · [G-36 卡 第 9 步](batches/hw02-diff.md#g-36-9) · [G-37 卡 第 3 步](batches/hw02-diff.md#g-37-3) · [G-37 卡 第 7 步](batches/hw02-diff.md#g-37-7) · [G-09 补丁 第 3 步](batches/hw02-diff.md#patch-g-09-3) · [G-12 补丁 第 2 步](batches/hw02-diff.md#patch-g-12-2) · [G-12 补丁 第 3 步](batches/hw02-diff.md#patch-g-12-3) · [G-12 补丁 第 4 步](batches/hw02-diff.md#patch-g-12-4) · [G-20 补丁 第 1 步](batches/hw02-diff.md#patch-g-20-1) · [G-30 补丁 第 4 步](batches/hw02-diff.md#patch-g-30-4) · [专题 A](batches/hw02-diff.md#topic-a)

**hw02 逐步**：[(3) 第 5 步](batches/hw02-stepwise.md#p-3-5) · [(3) 第 6 步](batches/hw02-stepwise.md#p-3-6) · [(4) 第 2 步](batches/hw02-stepwise.md#p-4-2) · [(4) 第 7 步](batches/hw02-stepwise.md#p-4-7) · [(4) 第 8 步](batches/hw02-stepwise.md#p-4-8) · [(4) 第 10 步](batches/hw02-stepwise.md#p-4-10) · [(4) 第 12 步](batches/hw02-stepwise.md#p-4-12) · [(5) 第 7 步](batches/hw02-stepwise.md#p-5-7) · [(10) 第 2 步](batches/hw02-stepwise.md#p-10-2) · [(11) 第 2 步](batches/hw02-stepwise.md#p-11-2) · [(S1) 第 1 步](batches/hw02-stepwise.md#p-s1-1) · [(S1) 第 4 步](batches/hw02-stepwise.md#p-s1-4) · [(S2) 第 4 步](batches/hw02-stepwise.md#p-s2-4) · [(S3) 第 1 步](batches/hw02-stepwise.md#p-s3-1) · [(S3) 第 3 步](batches/hw02-stepwise.md#p-s3-3) · [(S3) 第 5 步](batches/hw02-stepwise.md#p-s3-5) · [(S4) 第 3 步](batches/hw02-stepwise.md#p-s4-3) · [(S5) 第 1 步](batches/hw02-stepwise.md#p-s5-1)

**hw03 Diff**：[G-39 卡 第 13 步](batches/hw03-diff.md#g-39-13) · [G-40 卡 第 9 步](batches/hw03-diff.md#g-40-9) · [G-41 卡 第 4 步](batches/hw03-diff.md#g-41-4) · [G-41 卡 第 6 步](batches/hw03-diff.md#g-41-6) · [G-41 卡 第 7 步](batches/hw03-diff.md#g-41-7) · [G-41 卡 第 12 步](batches/hw03-diff.md#g-41-12)

**hw03 逐步**：[(3) 第 5 步](batches/hw03-stepwise.md#p-3-5) · [(S2) 第 5 步](batches/hw03-stepwise.md#p-s2-5) · [(S2) 第 6 步](batches/hw03-stepwise.md#p-s2-6) · [(S5) 第 5 步](batches/hw03-stepwise.md#p-s5-5) · [(S6) 第 5 步](batches/hw03-stepwise.md#p-s6-5) · [(S6) 第 6 步](batches/hw03-stepwise.md#p-s6-6)

**hw06r Diff**：[G-65 卡 第 15 步](batches/hw06r-diff.md#g-65-15) · [G-66 卡 第 2 步](batches/hw06r-diff.md#g-66-2) · [G-67 卡 第 4 步](batches/hw06r-diff.md#g-67-4) · [G-67 卡 第 6 步](batches/hw06r-diff.md#g-67-6) · [G-67 卡 第 9 步](batches/hw06r-diff.md#g-67-9) · [G-67 卡 第 10 步](batches/hw06r-diff.md#g-67-10) · [G-12 补丁 第 2 步](batches/hw06r-diff.md#patch-g-12-2)

**hw06r 逐步**：[(2) 第 2 步](batches/hw06r-stepwise.md#p-2-2) · [(S2) 第 3 步](batches/hw06r-stepwise.md#p-s2-3) · [(S3) 第 2 步](batches/hw06r-stepwise.md#p-s3-2) · [(S3) 第 9 步](batches/hw06r-stepwise.md#p-s3-9) · [(S5) 第 1 步](batches/hw06r-stepwise.md#p-s5-1) · [(S5) 第 6 步](batches/hw06r-stepwise.md#p-s5-6) · [(S5) 第 7 步](batches/hw06r-stepwise.md#p-s5-7)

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
<details><summary>被引用于 40 处</summary>

**基础事实**：[F-09 第 5 步](#f-09-5) · [F-10 第 5 步](#f-10-5) · [F-24 第 1 步](#f-24-1) · [G-03 逐步版 第 2 步](#g-03-2)

**hw06 Diff**：[G-17 卡 第 18 步](batches/hw06-diff.md#g-17-18) · [G-18 卡 第 14 步](batches/hw06-diff.md#g-18-14) · [G-21 卡 第 2 步](batches/hw06-diff.md#g-21-2) · [G-22 卡 第 3 步](batches/hw06-diff.md#g-22-3) · [G-23 卡 第 4 步](batches/hw06-diff.md#g-23-4) · [G-23 卡 第 5 步](batches/hw06-diff.md#g-23-5)

**hw06 逐步**：[(2) 第 1 步](batches/hw06-stepwise.md#p-2-1) · [(7) 第 5 步](batches/hw06-stepwise.md#p-7-5) · [(8) 第 12 步](batches/hw06-stepwise.md#p-8-12) · [(9) 第 6 步](batches/hw06-stepwise.md#p-9-6)

**hw04 Diff**：[G-25 卡 第 4 步](batches/hw04-diff.md#g-25-4) · [G-26 卡 第 8 步](batches/hw04-diff.md#g-26-8) · [G-30 卡 第 2 步](batches/hw04-diff.md#g-30-2)

**hw04 逐步**：[(3) 第 1 步](batches/hw04-stepwise.md#p-3-1) · [(S4) 第 3 步](batches/hw04-stepwise.md#p-s4-3)

**hw02 Diff**：[G-35 卡 第 2 步](batches/hw02-diff.md#g-35-2) · [G-03 补丁](batches/hw02-diff.md#patch-g-03) · [G-03 补丁 第 4 步](batches/hw02-diff.md#patch-g-03-4) · [G-05 补丁 第 1 步](batches/hw02-diff.md#patch-g-05-1) · [专题 A](batches/hw02-diff.md#topic-a)

**hw02 逐步**：[(1) 第 5 步](batches/hw02-stepwise.md#p-1-5) · [(9) 第 1 步](batches/hw02-stepwise.md#p-9-1)

**hw03 Diff**：[G-40 卡 第 1 步](batches/hw03-diff.md#g-40-1) · [G-42 卡 第 11 步](batches/hw03-diff.md#g-42-11) · [G-43 卡 第 3 步](batches/hw03-diff.md#g-43-3) · [G-43 卡 第 5 步](batches/hw03-diff.md#g-43-5) · [G-27 补丁 第 1 步](batches/hw03-diff.md#patch-g-27-1) · [专题 F](batches/hw03-diff.md#topic-f)

**hw03 逐步**：[(2) 第 1 步](batches/hw03-stepwise.md#p-2-1) · [(S9) 第 3 步](batches/hw03-stepwise.md#p-s9-3)

**hw01 Diff**：[拆解表 (9)](batches/hw01-diff.md#tbl-9) · [SKIP](batches/hw01-diff.md#skip) · [专题 Y](batches/hw01-diff.md#topic-y) · [附录 (9)](batches/hw01-diff.md#app-9)

**hw01 逐步**：[(9) 第 13 步](batches/hw01-stepwise.md#p-9-13) · [(9)](batches/hw01-stepwise.md#p-9)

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
<details><summary>被引用于 9 处</summary>

**hw06 Diff**：[G-23 卡 第 2 步](batches/hw06-diff.md#g-23-2)

**hw06 逐步**：[(9) 第 3 步](batches/hw06-stepwise.md#p-9-3)

**hw04 Diff**：[G-26 卡](batches/hw04-diff.md#g-26) · [G-26 卡 第 1 步](batches/hw04-diff.md#g-26-1) · [G-27 卡](batches/hw04-diff.md#g-27) · [G-27 卡 第 11 步](batches/hw04-diff.md#g-27-11)

**hw04 逐步**：[(S2) 第 8 步](batches/hw04-stepwise.md#p-s2-8)

**hw02 Diff**：[专题 D](batches/hw02-diff.md#topic-d)

**hw01 Diff**：[G-38 补丁 第 1 步](batches/hw01-diff.md#patch-g-38-1)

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
<details><summary>被引用于 11 处</summary>

**基础事实**：[G-09 逐步版 第 4 步](#g-09-4)

**hw06 Diff**：[G-11 卡 第 4 步](batches/hw06-diff.md#g-11-4)

**hw06 逐步**：[(4) 第 7 步](batches/hw06-stepwise.md#p-4-7) · [(5) 第 5 步](batches/hw06-stepwise.md#p-5-5)

**hw02 Diff**：[拆解表 (2)](batches/hw02-diff.md#tbl-2) · [SKIP](batches/hw02-diff.md#skip) · [专题 C](batches/hw02-diff.md#topic-c) · [附录 (2)](batches/hw02-diff.md#app-2)

**hw02 逐步**：[(2)](batches/hw02-stepwise.md#p-2)

**hw06r Diff**：[G-66 卡 第 11 步](batches/hw06r-diff.md#g-66-11)

**hw06r 逐步**：[(2) 第 9 步](batches/hw06r-stepwise.md#p-2-9)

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
<details><summary>被引用于 13 处</summary>

**hw06 逐步**：[(11) 第 7 步](batches/hw06-stepwise.md#p-11-7) · [(11) 第 8 步](batches/hw06-stepwise.md#p-11-8)

**hw05 Diff**：[G-33 卡 第 8 步](batches/hw05-diff.md#g-33-8)

**hw02 Diff**：[G-36 卡 第 1 步](batches/hw02-diff.md#g-36-1) · [专题 B](batches/hw02-diff.md#topic-b)

**hw02 逐步**：[(4) 第 2 步](batches/hw02-stepwise.md#p-4-2)

**hw03 Diff**：[G-41 卡 第 6 步](batches/hw03-diff.md#g-41-6) · [G-41 卡 第 8 步](batches/hw03-diff.md#g-41-8)

**hw03 逐步**：[(3) 第 5 步](batches/hw03-stepwise.md#p-3-5) · [(S4) 第 2 步](batches/hw03-stepwise.md#p-s4-2)

**hw07 Diff**：[G-55 卡 第 4 步](batches/hw07-diff.md#g-55-4)

**hw07 逐步**：[(S5) 第 1 步](batches/hw07-stepwise.md#p-s5-1)

**hw06r 逐步**：[(S2) 第 4 步](batches/hw06r-stepwise.md#p-s2-4)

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
<details><summary>被引用于 23 处</summary>

**基础事实**：[G-02 逐步版 第 1 步](#g-02-1) · [G-01 逐步版 第 1 步](#g-01-1)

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
<details><summary>被引用于 38 处</summary>

**基础事实**：[G-15 逐步版 第 1 步](#g-15-1)

**hw06 Diff**：[G-18 卡 第 6 步](batches/hw06-diff.md#g-18-6) · [G-18 卡 第 15 步](batches/hw06-diff.md#g-18-15) · [G-21 卡 第 6 步](batches/hw06-diff.md#g-21-6) · [G-22 卡 第 1 步](batches/hw06-diff.md#g-22-1) · [G-22 卡 第 5 步](batches/hw06-diff.md#g-22-5) · [G-22 卡 第 6 步](batches/hw06-diff.md#g-22-6) · [G-22 卡 第 8 步](batches/hw06-diff.md#g-22-8) · [G-22 卡 第 9 步](batches/hw06-diff.md#g-22-9) · [G-22 卡 第 10 步](batches/hw06-diff.md#g-22-10) · [G-22 卡 第 11 步](batches/hw06-diff.md#g-22-11) · [G-22 卡 第 14 步](batches/hw06-diff.md#g-22-14) · [G-14 补丁 第 3 步](batches/hw06-diff.md#patch-g-14-3)

**hw06 逐步**：[(2) 第 3 步](batches/hw06-stepwise.md#p-2-3) · [(2) 第 4 步](batches/hw06-stepwise.md#p-2-4) · [(2) 第 6 步](batches/hw06-stepwise.md#p-2-6) · [(6) 第 5 步](batches/hw06-stepwise.md#p-6-5) · [(7) 第 1 步](batches/hw06-stepwise.md#p-7-1)

**hw04 Diff**：[拆解表 (3)](batches/hw04-diff.md#tbl-3) · [G-28 卡 第 13 步](batches/hw04-diff.md#g-28-13) · [G-30 卡 第 1 步](batches/hw04-diff.md#g-30-1) · [SKIP](batches/hw04-diff.md#skip) · [附录 (3)](batches/hw04-diff.md#app-3)

**hw04 逐步**：[(3) 第 6 步](batches/hw04-stepwise.md#p-3-6) · [(3)](batches/hw04-stepwise.md#p-3) · [(S4) 第 2 步](batches/hw04-stepwise.md#p-s4-2)

**hw02 Diff**：[拆解表 (8)](batches/hw02-diff.md#tbl-8) · [G-05 补丁 第 6 步](batches/hw02-diff.md#patch-g-05-6) · [SKIP](batches/hw02-diff.md#skip) · [专题 D](batches/hw02-diff.md#topic-d)

**hw02 逐步**：[(8) 第 3 步](batches/hw02-stepwise.md#p-8-3) · [(8) 第 4 步](batches/hw02-stepwise.md#p-8-4) · [(8) 第 7 步](batches/hw02-stepwise.md#p-8-7)

**hw01 Diff**：[拆解表 (9)](batches/hw01-diff.md#tbl-9) · [SKIP](batches/hw01-diff.md#skip) · [专题 Y](batches/hw01-diff.md#topic-y) · [附录 (9)](batches/hw01-diff.md#app-9)

**hw01 逐步**：[(9)](batches/hw01-stepwise.md#p-9)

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
<details><summary>被引用于 11 处</summary>

**hw06 Diff**：[G-22 卡 第 2 步](batches/hw06-diff.md#g-22-2) · [G-22 卡 第 12 步](batches/hw06-diff.md#g-22-12) · [G-11 卡 第 1 步](batches/hw06-diff.md#g-11-1) · [G-02 补丁 第 4 步](batches/hw06-diff.md#patch-g-02-4) · [G-03 补丁 第 3 步](batches/hw06-diff.md#patch-g-03-3)

**hw06 逐步**：[(4) 第 5 步](batches/hw06-stepwise.md#p-4-5) · [(5) 第 4 步](batches/hw06-stepwise.md#p-5-4) · [(6) 第 3 步](batches/hw06-stepwise.md#p-6-3) · [(7) 第 3 步](batches/hw06-stepwise.md#p-7-3)

**hw06r Diff**：[G-66 卡 第 9 步](batches/hw06r-diff.md#g-66-9)

**hw06r 逐步**：[(2) 第 7 步](batches/hw06r-stepwise.md#p-2-7)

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
<details><summary>被引用于 6 处</summary>

**基础事实**：[F-26](#f-26)

**hw06 Diff**：[G-20 卡 第 1 步](batches/hw06-diff.md#g-20-1)

**hw06 逐步**：[(8) 第 7 步](batches/hw06-stepwise.md#p-8-7)

**hw02 Diff**：[G-20 补丁 第 2 步](batches/hw02-diff.md#patch-g-20-2)

**hw02 逐步**：[(11) 第 1 步](batches/hw02-stepwise.md#p-11-1)

**hw06r Diff**：[G-67 卡 第 8 步](batches/hw06r-diff.md#g-67-8)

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
<details><summary>被引用于 14 处</summary>

**hw06 Diff**：[G-23 卡 第 8 步](batches/hw06-diff.md#g-23-8) · [G-10 卡 第 9 步](batches/hw06-diff.md#g-10-9) · [G-11 卡 第 11 步](batches/hw06-diff.md#g-11-11) · [G-11 卡 第 15 步](batches/hw06-diff.md#g-11-15) · [G-11 卡 第 16 步](batches/hw06-diff.md#g-11-16) · [G-11 卡 第 17 步](batches/hw06-diff.md#g-11-17)

**hw06 逐步**：[(9) 第 9 步](batches/hw06-stepwise.md#p-9-9)

**hw02 Diff**：[G-36 卡 第 1 步](batches/hw02-diff.md#g-36-1) · [G-37 卡 第 4 步](batches/hw02-diff.md#g-37-4) · [专题 B](batches/hw02-diff.md#topic-b)

**hw02 逐步**：[(4) 第 2 步](batches/hw02-stepwise.md#p-4-2)

**hw03 Diff**：[G-41 卡 第 9 步](batches/hw03-diff.md#g-41-9)

**hw03 逐步**：[(S4) 第 5 步](batches/hw03-stepwise.md#p-s4-5)

**hw06r 逐步**：[(S6) 第 2 步](batches/hw06r-stepwise.md#p-s6-2)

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
<details><summary>被引用于 19 处</summary>

**基础事实**：[F-26](#f-26)

**hw06 Diff**：[G-17 卡 第 14 步](batches/hw06-diff.md#g-17-14) · [G-20 卡 第 9 步](batches/hw06-diff.md#g-20-9) · [G-22 卡 第 12 步](batches/hw06-diff.md#g-22-12) · [G-10 卡 第 5 步](batches/hw06-diff.md#g-10-5) · [G-03 补丁 第 2 步](batches/hw06-diff.md#patch-g-03-2)

**hw02 Diff**：[G-36 卡 第 1 步](batches/hw02-diff.md#g-36-1) · [G-03 补丁 第 1 步](batches/hw02-diff.md#patch-g-03-1)

**hw02 逐步**：[(4) 第 2 步](batches/hw02-stepwise.md#p-4-2)

**hw03 Diff**：[G-27 补丁 第 2 步](batches/hw03-diff.md#patch-g-27-2) · [专题 F](batches/hw03-diff.md#topic-f)

**hw01 Diff**：[G-62 卡](batches/hw01-diff.md#g-62) · [G-62 卡 第 3 步](batches/hw01-diff.md#g-62-3) · [G-62 卡 第 7 步](batches/hw01-diff.md#g-62-7) · [专题 W](batches/hw01-diff.md#topic-w)

**hw01 逐步**：[(S5) 第 6 步](batches/hw01-stepwise.md#p-s5-6)

**hw06r Diff**：[G-65 卡 第 15 步](batches/hw06r-diff.md#g-65-15)

**hw06r 逐步**：[(2) 第 13 步](batches/hw06r-stepwise.md#p-2-13) · [(S2) 第 5 步](batches/hw06r-stepwise.md#p-s2-5)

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
<details><summary>被引用于 9 处</summary>

**hw06 Diff**：[G-11 卡 第 3 步](batches/hw06-diff.md#g-11-3) · [G-08 补丁 第 2 步](batches/hw06-diff.md#patch-g-08-2)

**hw05 Diff**：[G-32 卡 第 7 步](batches/hw05-diff.md#g-32-7)

**hw02 Diff**：[拆解表 (7)](batches/hw02-diff.md#tbl-7) · [G-38 卡 第 11 步](batches/hw02-diff.md#g-38-11)

**hw02 逐步**：[(6) 第 5 步](batches/hw02-stepwise.md#p-6-5) · [(7) 第 3 步](batches/hw02-stepwise.md#p-7-3)

**hw06r Diff**：[G-66 卡 第 11 步](batches/hw06r-diff.md#g-66-11)

**hw06r 逐步**：[(2) 第 9 步](batches/hw06r-stepwise.md#p-2-9)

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

**基础事实**：[F-41 第 1 步](#f-41-1)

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

### <a id="f-23"></a>F-23 $k$-轮换在其点集上的中心化子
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
<details><summary>被引用于 9 处</summary>

**hw05 Diff**：[G-33 卡 第 7 步](batches/hw05-diff.md#g-33-7) · [G-29 补丁 第 7 步](batches/hw05-diff.md#patch-g-29-7)

**hw05 逐步**：[(S2) 第 1 步](batches/hw05-stepwise.md#p-s2-1) · [(S6) 第 5 步](batches/hw05-stepwise.md#p-s6-5)

**hw03 Diff**：[G-40 卡 第 9 步](batches/hw03-diff.md#g-40-9)

**hw03 逐步**：[(S5) 第 4 步](batches/hw03-stepwise.md#p-s5-4)

**hw06r Diff**：[G-12 补丁 第 2 步](batches/hw06r-diff.md#patch-g-12-2)

**hw06r 逐步**：[(S3) 第 8 步](batches/hw06r-stepwise.md#p-s3-8) · [(S3) 第 9 步](batches/hw06r-stepwise.md#p-s3-9)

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
<details><summary>被引用于 34 处</summary>

**基础事实**：[F-40 第 1 步](#f-40-1)

**hw02 Diff**：[G-35 卡 第 5 步](batches/hw02-diff.md#g-35-5) · [G-05 补丁 第 5 步](batches/hw02-diff.md#patch-g-05-5) · [专题 A](batches/hw02-diff.md#topic-a)

**hw02 逐步**：[(10) 第 1 步](batches/hw02-stepwise.md#p-10-1)

**hw03 Diff**：[G-39 卡 第 3 步](batches/hw03-diff.md#g-39-3) · [G-39 卡 第 6 步](batches/hw03-diff.md#g-39-6) · [G-40 卡 第 4 步](batches/hw03-diff.md#g-40-4) · [G-41 卡 第 1 步](batches/hw03-diff.md#g-41-1) · [G-41 卡 第 4 步](batches/hw03-diff.md#g-41-4) · [专题 E](batches/hw03-diff.md#topic-e)

**hw03 逐步**：[(3) 第 1 步](batches/hw03-stepwise.md#p-3-1) · [(3) 第 2 步](batches/hw03-stepwise.md#p-3-2) · [(S4) 第 3 步](batches/hw03-stepwise.md#p-s4-3) · [(S4) 第 5 步](batches/hw03-stepwise.md#p-s4-5) · [(S6) 第 5 步](batches/hw03-stepwise.md#p-s6-5)

**hw07 Diff**：[G-50 卡 第 2 步](batches/hw07-diff.md#g-50-2) · [G-50 卡 第 5 步](batches/hw07-diff.md#g-50-5) · [G-51 卡 第 2 步](batches/hw07-diff.md#g-51-2)

**hw07 逐步**：[(1) 第 2 步](batches/hw07-stepwise.md#p-1-2) · [(S1) 第 2 步](batches/hw07-stepwise.md#p-s1-2) · [(S1) 第 5 步](batches/hw07-stepwise.md#p-s1-5)

**hw01 Diff**：[G-62 卡 第 4 步](batches/hw01-diff.md#g-62-4) · [G-62 卡 第 8 步](batches/hw01-diff.md#g-62-8) · [G-50 补丁 第 1 步](batches/hw01-diff.md#patch-g-50-1) · [G-50 补丁 第 2 步](batches/hw01-diff.md#patch-g-50-2) · [G-50 补丁 第 5 步](batches/hw01-diff.md#patch-g-50-5) · [专题 W](batches/hw01-diff.md#topic-w)

**hw01 逐步**：[(5) 第 5 步](batches/hw01-stepwise.md#p-5-5) · [(7) 第 1 步](batches/hw01-stepwise.md#p-7-1) · [(7) 第 5 步](batches/hw01-stepwise.md#p-7-5) · [(7) 第 6 步](batches/hw01-stepwise.md#p-7-6) · [(7) 第 8 步](batches/hw01-stepwise.md#p-7-8) · [(S5) 第 7 步](batches/hw01-stepwise.md#p-s5-7)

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
<details><summary>被引用于 20 处</summary>

**hw02 Diff**：[G-36 卡 第 7 步](batches/hw02-diff.md#g-36-7) · [专题 B](batches/hw02-diff.md#topic-b)

**hw02 逐步**：[(4) 第 4 步](batches/hw02-stepwise.md#p-4-4) · [(4) 第 5 步](batches/hw02-stepwise.md#p-4-5) · [(4) 第 9 步](batches/hw02-stepwise.md#p-4-9) · [(4) 第 10 步](batches/hw02-stepwise.md#p-4-10)

**hw03 逐步**：[(S4) 第 4 步](batches/hw03-stepwise.md#p-s4-4)

**hw07 Diff**：[G-55 卡 第 5 步](batches/hw07-diff.md#g-55-5) · [G-57 卡 第 1 步](batches/hw07-diff.md#g-57-1) · [G-57 卡 第 3 步](batches/hw07-diff.md#g-57-3)

**hw07 逐步**：[(8) 第 4 步](batches/hw07-stepwise.md#p-8-4) · [(8) 第 5 步](batches/hw07-stepwise.md#p-8-5) · [(S5) 第 9 步](batches/hw07-stepwise.md#p-s5-9)

**hw01 Diff**：[G-61 卡 第 9 步](batches/hw01-diff.md#g-61-9) · [G-57 补丁 第 4 步](batches/hw01-diff.md#patch-g-57-4) · [专题 V](batches/hw01-diff.md#topic-v)

**hw01 逐步**：[(4) 第 14 步](batches/hw01-stepwise.md#p-4-14) · [(4) 第 15 步](batches/hw01-stepwise.md#p-4-15)

**hw06r Diff**：[G-61 补丁 第 1 步](batches/hw06r-diff.md#patch-g-61-1)

**hw06r 逐步**：[(S6) 第 1 步](batches/hw06r-stepwise.md#p-s6-1)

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
<details><summary>被引用于 17 处</summary>

**hw03 Diff**：[G-41 卡 第 12 步](batches/hw03-diff.md#g-41-12) · [G-42 卡 第 2 步](batches/hw03-diff.md#g-42-2) · [G-43 卡 第 2 步](batches/hw03-diff.md#g-43-2) · [G-43 卡 第 3 步](batches/hw03-diff.md#g-43-3) · [G-43 卡 第 8 步](batches/hw03-diff.md#g-43-8) · [G-27 补丁 第 3 步](batches/hw03-diff.md#patch-g-27-3) · [专题 H](batches/hw03-diff.md#topic-h)

**hw03 逐步**：[(4) 第 8 步](batches/hw03-stepwise.md#p-4-8) · [(4) 第 9 步](batches/hw03-stepwise.md#p-4-9) · [(4) 第 11 步](batches/hw03-stepwise.md#p-4-11) · [(6) 第 1 步](batches/hw03-stepwise.md#p-6-1) · [(6) 第 3 步](batches/hw03-stepwise.md#p-6-3) · [(7) 第 2 步](batches/hw03-stepwise.md#p-7-2) · [(S6) 第 6 步](batches/hw03-stepwise.md#p-s6-6) · [(S9) 第 1 步](batches/hw03-stepwise.md#p-s9-1) · [(S9) 第 7 步](batches/hw03-stepwise.md#p-s9-7)

**hw06r 逐步**：[(S5) 第 8 步](batches/hw06r-stepwise.md#p-s5-8)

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
5. 记 $S_i$ 为 $c_i$ 的点集（§0；$c_i$ 是 1-轮换时 $S_i$ 为单点集）。对 $x\in S_i$，$\sigma^m(x)=c_i^m(x)$；不属于任何 $S_i$ 的点被 $\sigma^m$ 固定。所以 $\sigma^m=e\iff$ 每个 $c_i^m$ 在 $S_i$ 上是恒等 $\iff$ 每个 $c_i^m=e$。
    - 【依据】第 1、4 步（$c_j^m$ 固定 $S_j$ 以外的点，且把 $S_j$ 映到 $S_j$）；各轮换的点集两两不交。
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

### <a id="f-30"></a>F-30 生成的子域
<!-- gen:start -->
<details><summary>被引用于 53 处</summary>

**基础事实**：[F-33 第 1 步](#f-33-1) · [F-33 第 5 步](#f-33-5) · [F-34 第 2 步](#f-34-2) · [F-34 第 3 步](#f-34-3)

**hw08 Diff**：[拆解表 (2)](batches/hw08-diff.md#tbl-2) · [G-44 卡 第 2 步](batches/hw08-diff.md#g-44-2) · [G-44 卡 第 4 步](batches/hw08-diff.md#g-44-4) · [G-44 卡 第 6 步](batches/hw08-diff.md#g-44-6) · [G-44 卡 第 12 步](batches/hw08-diff.md#g-44-12) · [G-45 卡](batches/hw08-diff.md#g-45) · [G-45 卡 第 1 步](batches/hw08-diff.md#g-45-1) · [G-45 卡 第 2 步](batches/hw08-diff.md#g-45-2) · [G-45 卡 第 3 步](batches/hw08-diff.md#g-45-3) · [G-45 卡 第 6 步](batches/hw08-diff.md#g-45-6) · [G-46 卡 第 4 步](batches/hw08-diff.md#g-46-4) · [G-46 卡 第 5 步](batches/hw08-diff.md#g-46-5) · [G-47 卡 第 2 步](batches/hw08-diff.md#g-47-2) · [G-47 卡 第 3 步](batches/hw08-diff.md#g-47-3) · [G-48 卡 第 4 步](batches/hw08-diff.md#g-48-4) · [G-48 卡 第 6 步](batches/hw08-diff.md#g-48-6) · [G-48 卡 第 7 步](batches/hw08-diff.md#g-48-7) · [G-48 卡 第 11 步](batches/hw08-diff.md#g-48-11) · [G-49 卡 第 2 步](batches/hw08-diff.md#g-49-2) · [SKIP](batches/hw08-diff.md#skip) · [专题 K](batches/hw08-diff.md#topic-k)

**hw08 逐步**：[(1) 第 1 步](batches/hw08-stepwise.md#p-1-1) · [(2) 第 1 步](batches/hw08-stepwise.md#p-2-1) · [(2) 第 2 步](batches/hw08-stepwise.md#p-2-2) · [(3) 第 2 步](batches/hw08-stepwise.md#p-3-2) · [(3) 第 4 步](batches/hw08-stepwise.md#p-3-4) · [(4) 第 2 步](batches/hw08-stepwise.md#p-4-2) · [(4) 第 3 步](batches/hw08-stepwise.md#p-4-3) · [(4) 第 4 步](batches/hw08-stepwise.md#p-4-4) · [(4) 第 7 步](batches/hw08-stepwise.md#p-4-7) · [(4) 第 12 步](batches/hw08-stepwise.md#p-4-12) · [(5) 第 5 步](batches/hw08-stepwise.md#p-5-5) · [(5) 第 7 步](batches/hw08-stepwise.md#p-5-7) · [(5) 第 8 步](batches/hw08-stepwise.md#p-5-8) · [(5) 第 9 步](batches/hw08-stepwise.md#p-5-9) · [(S1) 第 2 步](batches/hw08-stepwise.md#p-s1-2) · [(S1) 第 4 步](batches/hw08-stepwise.md#p-s1-4) · [(S2) 第 1 步](batches/hw08-stepwise.md#p-s2-1) · [(S2) 第 5 步](batches/hw08-stepwise.md#p-s2-5) · [(S4) 第 4 步](batches/hw08-stepwise.md#p-s4-4) · [(S4) 第 5 步](batches/hw08-stepwise.md#p-s4-5) · [(S4) 第 6 步](batches/hw08-stepwise.md#p-s4-6) · [(S5) 第 1 步](batches/hw08-stepwise.md#p-s5-1) · [(S5) 第 3 步](batches/hw08-stepwise.md#p-s5-3) · [(S6) 第 2 步](batches/hw08-stepwise.md#p-s6-2) · [(S6) 第 4 步](batches/hw08-stepwise.md#p-s6-4) · [(S9) 第 2 步](batches/hw08-stepwise.md#p-s9-2) · [(S9) 第 9 步](batches/hw08-stepwise.md#p-s9-9) · [(S10) 第 2 步](batches/hw08-stepwise.md#p-s10-2)

</details>
<!-- gen:end -->


**命题：** 设 $F/K$ 是域扩张，$S,T\subseteq F$。(i) $K(S)$ 是 $F$ 的子域，包含 $K\cup S$；若 $F$ 的子域 $E$ 包含 $K\cup S$，则 $K(S)\subseteq E$。(ii) $K(S)(T)=K(S\cup T)$；特别地 $K(u,v)=K(u)(v)=K(v)(u)$。(iii) 若 $T\subseteq K(S)$，则 $K(S\cup T)=K(S)$；特别地，$v\in K(u)$ 时 $K(v)(u)=K(u)$，$S\subseteq K$ 时 $K(S)=K$。

**证明：**
1. $F$ 本身是包含 $K\cup S$ 的子域，所以参与求交的子域至少有一个；$K(S)$ 是它们的交，因而是子域，并且包含 $K\cup S$。
    - 【依据】$K(S)$ 的定义；子域之交是子域（§0）。
2. 若子域 $E\supseteq K\cup S$，则 $E$ 是参与求交的子域之一，所以 $K(S)\subseteq E$。(i) 得证。
    - 【依据】交集的定义。
3. $K(S)(T)$ 是包含 $K(S)\cup T$ 的子域，而 $K(S)\cup T\supseteq K\cup S\cup T$，所以 $K(S\cup T)\subseteq K(S)(T)$。
    - 【依据】第 1 步（以 $K(S)$ 为基域、$T$ 为添加的集合）；第 2 步（以 $S\cup T$ 代替 $S$）。
4. $K(S\cup T)$ 是包含 $K\cup S$ 的子域，所以包含 $K(S)$；它还包含 $T$。于是它是包含 $K(S)\cup T$ 的子域，所以 $K(S)(T)\subseteq K(S\cup T)$。结合第 3 步得 (ii) 的一般式。
    - 【依据】第 1、2 步（第 2 步用两次：一次以 $K$ 为基域，一次以 $K(S)$ 为基域）。
5. 取 $S=\{u\}$、$T=\{v\}$ 得 $K(u)(v)=K(u,v)$；交换 $u,v$ 的角色得 $K(v)(u)=K(\{v\}\cup\{u\})=K(u,v)$。
    - 【依据】第 3、4 步；$\{u\}\cup\{v\}=\{v\}\cup\{u\}$。
6. 若 $T\subseteq K(S)$，则 $K(S)$ 是包含 $K\cup S\cup T$ 的子域，所以 $K(S\cup T)\subseteq K(S)$；反过来 $K(S\cup T)$ 包含 $K\cup S$，所以 $K(S)\subseteq K(S\cup T)$。取 $S=\{u\}$、$T=\{v\}$，由第 5 步得 $K(v)(u)=K(u,v)=K(u)$。取 $S\subseteq K$ 时，$K$ 是包含 $K\cup S$ 的子域，所以 $K\subseteq K(S)\subseteq K$。
    - 【依据】第 1、2、5 步。

### <a id="f-31"></a>F-31 塔定律
<!-- gen:start -->
<details><summary>被引用于 24 处</summary>

**hw08 Diff**：[拆解表 (3)](batches/hw08-diff.md#tbl-3) · [G-44 卡 第 1 步](batches/hw08-diff.md#g-44-1) · [G-44 卡 第 3 步](batches/hw08-diff.md#g-44-3) · [G-44 卡 第 6 步](batches/hw08-diff.md#g-44-6) · [G-44 卡 第 13 步](batches/hw08-diff.md#g-44-13) · [G-44 卡](batches/hw08-diff.md#g-44) · [G-45 卡 第 6 步](batches/hw08-diff.md#g-45-6) · [G-46 卡 第 4 步](batches/hw08-diff.md#g-46-4) · [G-46 卡 第 5 步](batches/hw08-diff.md#g-46-5) · [G-47 卡 第 3 步](batches/hw08-diff.md#g-47-3) · [G-48 卡 第 5 步](batches/hw08-diff.md#g-48-5) · [专题 J](batches/hw08-diff.md#topic-j)

**hw08 逐步**：[(1) 第 2 步](batches/hw08-stepwise.md#p-1-2) · [(3) 第 2 步](batches/hw08-stepwise.md#p-3-2) · [(3) 第 3 步](batches/hw08-stepwise.md#p-3-3) · [(4) 第 3 步](batches/hw08-stepwise.md#p-4-3) · [(4) 第 12 步](batches/hw08-stepwise.md#p-4-12) · [(5) 第 6 步](batches/hw08-stepwise.md#p-5-6) · [(S1) 第 3 步](batches/hw08-stepwise.md#p-s1-3) · [(S1) 第 4 步](batches/hw08-stepwise.md#p-s1-4) · [(S2) 第 3 步](batches/hw08-stepwise.md#p-s2-3) · [(S2) 第 4 步](batches/hw08-stepwise.md#p-s2-4) · [(S2) 第 5 步](batches/hw08-stepwise.md#p-s2-5) · [(S4) 第 4 步](batches/hw08-stepwise.md#p-s4-4)

</details>
<!-- gen:end -->


**命题：** 设 $K\subseteq E\subseteq F$ 都是域（$E$ 是 $F/K$ 的中间域）。(i) 若 $a_1,\dots,a_m$ 是 $E$ 的 $K$-基，$b_1,\dots,b_n$ 是 $F$ 的 $E$-基，则 $mn$ 个元素 $a_ib_j$ 两两不同，且构成 $F$ 的 $K$-基。(ii) $[F:K]$ 有限 $\iff$ $[F:E]$ 与 $[E:K]$ 都有限；此时 $[F:K]=[F:E]\,[E:K]$，从而 $[E:K]$ 与 $[F:E]$ 都整除 $[F:K]$。(iii) $[F:E]=1\iff F=E$；当 $[F:K]$ 有限时，$[E:K]=[F:K]\iff E=F$。

**证明：**
1. 任取 $x\in F$，写 $x=\sum_jc_jb_j$（$c_j\in E$），再写 $c_j=\sum_ik_{ij}a_i$（$k_{ij}\in K$），得 $x=\sum_{i,j}k_{ij}a_ib_j$。所以 $\{a_ib_j\}$ 在 $K$ 上张成 $F$。
    - 【依据】基的定义；域中的分配律与结合律。
2. 若 $\sum_{i,j}k_{ij}a_ib_j=0$（$k_{ij}\in K$），则 $\sum_j\big(\sum_ik_{ij}a_i\big)b_j=0$，括号中的系数属于 $E$，所以对每个 $j$ 有 $\sum_ik_{ij}a_i=0$，进而一切 $k_{ij}=0$。
    - 【依据】$b_1,\dots,b_n$ 在 $E$ 上线性无关；$a_1,\dots,a_m$ 在 $K$ 上线性无关；$K\subseteq E$。
3. 若有 $(i,j)\neq(i',j')$ 使 $a_ib_j=a_{i'}b_{j'}$，则 $a_ib_j-a_{i'}b_{j'}=0$ 是系数不全为零的关系，与第 2 步矛盾。所以这 $mn$ 个元素两两不同，构成 $F$ 的 $K$-基，$[F:K]=mn$。(i) 得证。
    - 【依据】第 1、2 步；基的定义。
4. 若 $[F:K]=N$ 有限：$E$ 是 $F$ 的 $K$-子空间，所以 $[E:K]\le N$；$F$ 的一组 $K$-基也在 $E$ 上张成 $F$，所以 $[F:E]\le N$。二者都有限。
    - 【依据】§0 线性代数（子空间的维数不超过全空间的维数；有限个向量张成的空间的维数不超过向量的个数）；$K\subseteq E$。
5. 若 $[F:E]$、$[E:K]$ 都有限，分别取基，由 (i) 得 $[F:K]=[F:E][E:K]$，有限。结合第 4 步得 (ii)，整除关系由乘积式直接读出。
    - 【依据】§0 线性代数（有限维向量空间有基）；第 3、4 步。
6. $F=E$ 时 $\{1\}$ 是 $F$ 的 $E$-基，$[F:E]=1$。反之若 $[F:E]=1$，非零元 $1$ 单独构成一组 $E$-基，所以 $F=\{c\cdot1:c\in E\}=E$。
    - 【依据】基的定义（1 维空间中任一非零向量构成基）。
7. $[F:K]$ 有限且 $[E:K]=[F:K]$ 时，由 (ii) 得 $[F:E]=1$，再由第 6 步得 $E=F$；反之显然。
    - 【依据】第 5、6 步。

### <a id="f-32"></a>F-32 极小多项式
<!-- gen:start -->
<details><summary>被引用于 43 处</summary>

**基础事实**：[F-33 第 3 步](#f-33-3) · [F-33 第 4 步](#f-33-4) · [F-35 第 4 步](#f-35-4)

**hw08 Diff**：[G-44 卡 第 5 步](batches/hw08-diff.md#g-44-5) · [G-44 卡 第 9 步](batches/hw08-diff.md#g-44-9) · [G-44 卡 第 10 步](batches/hw08-diff.md#g-44-10) · [G-44 卡 第 12 步](batches/hw08-diff.md#g-44-12) · [G-45 卡 第 5 步](batches/hw08-diff.md#g-45-5) · [G-46 卡 第 1 步](batches/hw08-diff.md#g-46-1) · [G-46 卡 第 2 步](batches/hw08-diff.md#g-46-2) · [G-46 卡 第 4 步](batches/hw08-diff.md#g-46-4) · [G-47 卡 第 3 步](batches/hw08-diff.md#g-47-3) · [G-47 卡 第 4 步](batches/hw08-diff.md#g-47-4) · [G-47 卡 第 7 步](batches/hw08-diff.md#g-47-7) · [G-47 卡 第 8 步](batches/hw08-diff.md#g-47-8) · [G-47 卡 第 14 步](batches/hw08-diff.md#g-47-14) · [G-48 卡 第 4 步](batches/hw08-diff.md#g-48-4) · [G-48 卡 第 7 步](batches/hw08-diff.md#g-48-7) · [G-48 卡 第 10 步](batches/hw08-diff.md#g-48-10) · [专题 L](batches/hw08-diff.md#topic-l)

**hw08 逐步**：[(4) 第 1 步](batches/hw08-stepwise.md#p-4-1) · [(4) 第 9 步](batches/hw08-stepwise.md#p-4-9) · [(4) 第 12 步](batches/hw08-stepwise.md#p-4-12) · [(4) 第 13 步](batches/hw08-stepwise.md#p-4-13) · [(4) 第 15 步](batches/hw08-stepwise.md#p-4-15) · [(4) 第 17 步](batches/hw08-stepwise.md#p-4-17) · [(S1) 第 1 步](batches/hw08-stepwise.md#p-s1-1) · [(S1) 第 6 步](batches/hw08-stepwise.md#p-s1-6) · [(S2) 第 2 步](batches/hw08-stepwise.md#p-s2-2) · [(S2) 第 5 步](batches/hw08-stepwise.md#p-s2-5) · [(S3) 第 1 步](batches/hw08-stepwise.md#p-s3-1) · [(S4) 第 1 步](batches/hw08-stepwise.md#p-s4-1) · [(S4) 第 8 步](batches/hw08-stepwise.md#p-s4-8) · [(S4) 第 9 步](batches/hw08-stepwise.md#p-s4-9) · [(S5) 第 2 步](batches/hw08-stepwise.md#p-s5-2) · [(S5) 第 4 步](batches/hw08-stepwise.md#p-s5-4) · [(S6) 第 1 步](batches/hw08-stepwise.md#p-s6-1) · [(S6) 第 6 步](batches/hw08-stepwise.md#p-s6-6) · [(S7) 第 6 步](batches/hw08-stepwise.md#p-s7-6) · [(S8) 第 2 步](batches/hw08-stepwise.md#p-s8-2) · [(S8) 第 8 步](batches/hw08-stepwise.md#p-s8-8) · [(S9) 第 2 步](batches/hw08-stepwise.md#p-s9-2) · [(S9) 第 8 步](batches/hw08-stepwise.md#p-s9-8)

</details>
<!-- gen:end -->


**命题：** 设 $u\in F$ 在 $K$ 上代数。(i) 以 $u$ 为根的首一多项式中，次数最小者存在且唯一，记为 $p$（$u$ 在 $K$ 上的极小多项式），且 $\deg p\ge1$。(ii) 对 $f\in K[x]$：$f(u)=0\iff p\mid f$。(iii) $p$ 在 $K$ 上不可约。(iv) 若 $f\in K[x]$ 首一、不可约且 $f(u)=0$，则 $f=p$。(v) 若 $f\in K[x]$ 首一、$f(u)=0$ 且 $\deg f=\deg p$，则 $f=p$。

**证明：**
1. 有非零 $f\in K[x]$ 使 $f(u)=0$，除以首项系数得到以 $u$ 为根的首一多项式。在这些首一多项式中取次数最小的一个 $p$。次数为 0 的首一多项式是常数 $1$，而 $1\neq0$，所以 $\deg p\ge1$。
    - 【依据】代数元的定义；代入保持运算（$(cf)(u)=cf(u)$）；自然数的最小数原理。
2. 若 $p,p'$ 都是次数最小的首一多项式，则 $p-p'$ 以 $u$ 为根，且为零或次数小于 $\deg p$；若它非零，除以首项系数就得到次数更小的、以 $u$ 为根的首一多项式，矛盾。所以 $p=p'$。(i) 得证。
    - 【依据】两个同次首一多项式之差的首项抵消；代入保持运算；第 1 步的最小性。
3. 若 $p\mid f$，写 $f=qp$，则 $f(u)=q(u)p(u)=0$。反之若 $f(u)=0$，写 $f=qp+r$（$r=0$ 或 $\deg r<\deg p$），则 $r(u)=f(u)-q(u)p(u)=0$；若 $r\neq0$，除以首项系数与最小性矛盾。所以 $r=0$，$p\mid f$。(ii) 得证。
    - 【依据】代入保持运算；带余除法（§0）；第 1 步。
4. 若 $p=gh$，$\deg g,\deg h<\deg p$，则 $g(u)h(u)=p(u)=0$，所以 $g(u)=0$ 或 $h(u)=0$。而 $g,h$ 都非零、次数都小于 $\deg p$，除以首项系数与最小性矛盾。所以 $p$ 不可约。(iii) 得证。
    - 【依据】代入保持运算；域无零因子；第 1 步；不可约的定义（$\deg p\ge1$ 已由第 1 步给出）。
5. 设 $f$ 首一、不可约且 $f(u)=0$。由第 3 步 $p\mid f$，写 $f=pq$。若 $\deg q\ge1$，则 $\deg p,\deg q<\deg f$，$f$ 可约，矛盾；所以 $q$ 是非零常数，比较首项系数（$f$、$p$ 都首一）得 $q=1$，$f=p$。(iv) 得证。
    - 【依据】第 1、3 步；次数公式；不可约的定义。
6. 设 $f$ 首一、$f(u)=0$、$\deg f=\deg p$。由第 3 步 $f=pq$，$\deg q=0$，比较首项系数得 $q=1$。(v) 得证。
    - 【依据】第 3 步；次数公式。

### <a id="f-33"></a>F-33 单代数扩张：$K(u)=K[u]$，次数等于极小多项式的次数
<!-- gen:start -->
<details><summary>被引用于 56 处</summary>

**基础事实**：[F-35 第 4 步](#f-35-4)

**hw08 Diff**：[G-44 卡 第 2 步](batches/hw08-diff.md#g-44-2) · [G-44 卡 第 5 步](batches/hw08-diff.md#g-44-5) · [G-44 卡 第 9 步](batches/hw08-diff.md#g-44-9) · [G-44 卡 第 10 步](batches/hw08-diff.md#g-44-10) · [G-44 卡 第 12 步](batches/hw08-diff.md#g-44-12) · [G-44 卡 第 13 步](batches/hw08-diff.md#g-44-13) · [G-44 卡](batches/hw08-diff.md#g-44) · [G-45 卡 第 4 步](batches/hw08-diff.md#g-45-4) · [G-45 卡 第 5 步](batches/hw08-diff.md#g-45-5) · [G-46 卡 第 2 步](batches/hw08-diff.md#g-46-2) · [G-46 卡 第 4 步](batches/hw08-diff.md#g-46-4) · [G-46 卡 第 7 步](batches/hw08-diff.md#g-46-7) · [G-46 卡 第 8 步](batches/hw08-diff.md#g-46-8) · [G-47 卡 第 2 步](batches/hw08-diff.md#g-47-2) · [G-47 卡 第 3 步](batches/hw08-diff.md#g-47-3) · [G-47 卡 第 4 步](batches/hw08-diff.md#g-47-4) · [G-47 卡 第 13 步](batches/hw08-diff.md#g-47-13) · [G-48 卡 第 4 步](batches/hw08-diff.md#g-48-4) · [G-48 卡 第 5 步](batches/hw08-diff.md#g-48-5) · [G-48 卡 第 7 步](batches/hw08-diff.md#g-48-7) · [G-48 卡 第 10 步](batches/hw08-diff.md#g-48-10) · [G-48 卡](batches/hw08-diff.md#g-48) · [G-49 卡](batches/hw08-diff.md#g-49) · [G-49 卡 第 1 步](batches/hw08-diff.md#g-49-1) · [G-49 卡 第 2 步](batches/hw08-diff.md#g-49-2) · [专题 J](batches/hw08-diff.md#topic-j) · [专题 K](batches/hw08-diff.md#topic-k) · [专题 M](batches/hw08-diff.md#topic-m)

**hw08 逐步**：[(1) 第 4 步](batches/hw08-stepwise.md#p-1-4) · [(4) 第 1 步](batches/hw08-stepwise.md#p-4-1) · [(4) 第 9 步](batches/hw08-stepwise.md#p-4-9) · [(4) 第 12 步](batches/hw08-stepwise.md#p-4-12) · [(4) 第 13 步](batches/hw08-stepwise.md#p-4-13) · [(4) 第 17 步](batches/hw08-stepwise.md#p-4-17) · [(5) 第 5 步](batches/hw08-stepwise.md#p-5-5) · [(5) 第 6 步](batches/hw08-stepwise.md#p-5-6) · [(S1) 第 1 步](batches/hw08-stepwise.md#p-s1-1) · [(S1) 第 2 步](batches/hw08-stepwise.md#p-s1-2) · [(S1) 第 6 步](batches/hw08-stepwise.md#p-s1-6) · [(S2) 第 2 步](batches/hw08-stepwise.md#p-s2-2) · [(S2) 第 3 步](batches/hw08-stepwise.md#p-s2-3) · [(S2) 第 5 步](batches/hw08-stepwise.md#p-s2-5) · [(S3) 第 1 步](batches/hw08-stepwise.md#p-s3-1) · [(S4) 第 1 步](batches/hw08-stepwise.md#p-s4-1) · [(S4) 第 8 步](batches/hw08-stepwise.md#p-s4-8) · [(S4) 第 9 步](batches/hw08-stepwise.md#p-s4-9) · [(S5) 第 4 步](batches/hw08-stepwise.md#p-s5-4) · [(S6) 第 1 步](batches/hw08-stepwise.md#p-s6-1) · [(S6) 第 6 步](batches/hw08-stepwise.md#p-s6-6) · [(S7) 第 6 步](batches/hw08-stepwise.md#p-s7-6) · [(S8) 第 2 步](batches/hw08-stepwise.md#p-s8-2) · [(S9) 第 2 步](batches/hw08-stepwise.md#p-s9-2) · [(S9) 第 8 步](batches/hw08-stepwise.md#p-s9-8) · [(S10) 第 1 步](batches/hw08-stepwise.md#p-s10-1) · [(S10) 第 2 步](batches/hw08-stepwise.md#p-s10-2)

</details>
<!-- gen:end -->


**命题：** 设 $u\in F$ 在 $K$ 上代数，极小多项式 $p$ 的次数为 $n$。(i) $1,u,\dots,u^{n-1}$ 是 $K[u]$ 的 $K$-基。(ii) $K[u]$ 是域，$K(u)=K[u]$；对非零元 $f(u)$，取 $a,b\in K[x]$ 使 $af+bp=1$，则 $f(u)^{-1}=a(u)$。(iii) $[K(u):K]=n=\deg p$。(iv) 对 $F$ 中任一元素 $u$：$u$ 在 $K$ 上代数 $\iff$ $[K(u):K]$ 有限；若 $[F:K]$ 有限，则 $F$ 中每个元素都在 $K$ 上代数，且次数不超过 $[F:K]$。

**证明：**
1. <a id="f-33-1"></a>$K[u]$ 对加法、乘法封闭，含 $K$ 与 $u$，是 $F$ 的子环；它含于 $K(u)$。
    - 【依据】代入保持运算（$f(u)+g(u)=(f+g)(u)$，$f(u)g(u)=(fg)(u)$）；[F-30(i)](#f-30)（$K(u)$ 是含 $K$ 与 $u$ 的子域，对加法与乘法封闭）。
2. 任取 $f(u)\in K[u]$，写 $f=qp+r$（$r=0$ 或 $\deg r<n$），则 $f(u)=r(u)$ 是 $1,u,\dots,u^{n-1}$ 的 $K$-线性组合。
    - 【依据】带余除法；$p(u)=0$；代入保持运算。
3. <a id="f-33-3"></a>若 $\sum_{i<n}c_iu^i=0$ 且 $c_i$ 不全为零，则 $\sum_{i<n}c_ix^i$ 是次数小于 $n$ 的非零多项式，以 $u$ 为根，于是被 $p$ 整除，与次数公式矛盾。所以 $1,u,\dots,u^{n-1}$ 线性无关；结合第 2 步得 (i)。
    - 【依据】[F-32(ii)](#f-32)（$f(u)=0\iff p\mid f$）；次数公式（$p$ 的非零倍式的次数至少为 $n$）。
4. <a id="f-33-4"></a>设 $\beta=f(u)\neq0$。则 $p\nmid f$。$\gcd(p,f)$ 是 $p$ 的首一因子，而 $p$ 不可约，所以 $\gcd(p,f)$ 只能是 $1$ 或 $p$；后者整除 $f$，不可能。所以 $\gcd(p,f)=1$，有 $a,b\in K[x]$ 使 $af+bp=1$，代入 $u$ 得 $a(u)f(u)=1$，$\beta^{-1}=a(u)\in K[u]$。
    - 【依据】[F-32(ii)(iii)](#f-32)；不可约的定义（$p$ 的首一因子只有 $1$ 与 $p$）；$K[x]$ 中的 Bézout（§0）；代入保持运算。
5. <a id="f-33-5"></a>所以 $K[u]$ 是含 $K$ 与 $u$ 的子域，$K(u)\subseteq K[u]$；结合第 1 步得 $K(u)=K[u]$。由 (i) 得 $[K(u):K]=n$。(ii)(iii) 得证。
    - 【依据】第 1、3、4 步；[F-30(i)](#f-30)（$K(u)$ 含于每个包含 $K$ 与 $u$ 的子域）。
6. (iv)（⇒）由 (iii)。（⇐）若 $[K(u):K]=m$ 有限，则 $1,u,\dots,u^m$ 这 $m+1$ 个向量线性相关：有不全为零的 $c_i\in K$ 使 $\sum c_iu^i=0$，即 $u$ 是非零多项式 $\sum c_ix^i$ 的根，所以 $u$ 代数。
    - 【依据】第 5 步；§0 线性代数（$m$ 维空间中任意 $m+1$ 个向量线性相关）；代数元的定义。
7. 若 $[F:K]=N$ 有限，则对每个 $u\in F$，$K(u)$ 是 $F$ 的 $K$-子空间，$[K(u):K]\le N$；由第 6 步，$u$ 代数，次数不超过 $N$。
    - 【依据】§0 线性代数（子空间的维数不超过全空间的维数）；第 6 步。

### <a id="f-34"></a>F-34 超越元生成的域
<!-- gen:start -->
<details><summary>被引用于 12 处</summary>

**hw08 Diff**：[拆解表 (S9)](batches/hw08-diff.md#tbl-s9) · [G-48 卡 第 1 步](batches/hw08-diff.md#g-48-1) · [G-48 卡 第 7 步](batches/hw08-diff.md#g-48-7) · [G-48 卡 第 8 步](batches/hw08-diff.md#g-48-8) · [G-48 卡 第 9 步](batches/hw08-diff.md#g-48-9) · [G-49 卡 第 6 步](batches/hw08-diff.md#g-49-6) · [专题 K](batches/hw08-diff.md#topic-k) · [专题 M](batches/hw08-diff.md#topic-m)

**hw08 逐步**：[(5) 第 1 步](batches/hw08-stepwise.md#p-5-1) · [(S9) 第 1 步](batches/hw08-stepwise.md#p-s9-1) · [(S9) 第 3 步](batches/hw08-stepwise.md#p-s9-3) · [(S9) 第 5 步](batches/hw08-stepwise.md#p-s9-5)

</details>
<!-- gen:end -->


**命题：** 设 $u\in F$ 在 $K$ 上超越。(i) 若 $f\in K[x]$ 且 $f(u)=0$，则 $f=0$；所以 $g\neq0$ 时 $g(u)\neq0$。(ii) $K(u)=\{f(u)/g(u):f,g\in K[x],\ g\neq0\}$。(iii) 对每个 $N$，$1,u,\dots,u^N$ 在 $K$ 上线性无关，所以 $[K(u):K]=\infty$。(iv) 若 $h\in K[x]$，$\deg h\ge1$，则 $h(u)$ 也在 $K$ 上超越；特别地，$u^n$（$n\ge1$）、$u+c$（$c\in K$）在 $K$ 上超越。

**证明：**
1. 若 $f\neq0$ 且 $f(u)=0$，则 $u$ 代数，矛盾。所以 $f(u)=0$ ⇒ $f=0$。(i) 得证。
    - 【依据】代数元、超越元的定义。
2. <a id="f-34-2"></a>记 $R=\{f(u)/g(u):g\neq0\}$（由第 1 步分母非零）。$R$ 含 $K$（取 $g=1$，$f$ 为常数）与 $u$；由 $\frac{f(u)}{g(u)}\pm\frac{f'(u)}{g'(u)}=\frac{(fg'\pm f'g)(u)}{(gg')(u)}$、$\frac{f(u)}{g(u)}\cdot\frac{f'(u)}{g'(u)}=\frac{(ff')(u)}{(gg')(u)}$，且 $gg'\neq0$，$R$ 对加、减、乘封闭；若 $f'(u)/g'(u)\neq0$，则 $f'\neq0$，它的逆 $g'(u)/f'(u)\in R$。所以 $R$ 是含 $K$ 与 $u$ 的子域，$K(u)\subseteq R$。
    - 【依据】第 1 步；代入保持运算；$K[x]$ 无零因子（§0）；子域的定义；[F-30(i)](#f-30)。
3. <a id="f-34-3"></a>反之，$K(u)$ 含 $K$ 与 $u$，对加、乘、求逆封闭，所以含每个 $f(u)$ 与每个 $g(u)^{-1}$（$g\neq0$），从而 $R\subseteq K(u)$。(ii) 得证。
    - 【依据】[F-30(i)](#f-30)；子域的定义；第 1 步。
4. 若 $\sum_{i\le N}c_iu^i=0$（$c_i\in K$），则 $\sum c_ix^i$ 以 $u$ 为根，由第 1 步它是零多项式，所有 $c_i=0$。所以 $1,u,\dots,u^N$ 线性无关。若 $[K(u):K]=m$ 有限，取 $N=m$ 得到 $m+1$ 个线性无关的向量，矛盾。(iii) 得证。
    - 【依据】第 1 步；系数比较（§0）；§0 线性代数（线性无关的向量个数不超过维数）。
5. 设 $q\in K[y]$ 非零且 $q(h(u))=0$。记 $d=\deg q$，$e=\deg h\ge1$，则 $q(h(x))\in K[x]$ 的次数为 $de$，首项系数为 $q$ 的首项系数乘以 $h$ 的首项系数的 $d$ 次方，非零（$d=0$ 时 $q(h(x))$ 是非零常数）。所以 $q(h(x))$ 是以 $u$ 为根的非零多项式，与第 1 步矛盾。(iv) 得证。
    - 【依据】次数公式（$h^k$ 的次数为 $ke$，首项系数为 $h$ 的首项系数的 $k$ 次方）；代入保持运算（$q(h(x))$ 在 $u$ 处的值为 $q(h(u))$）；第 1 步。

### <a id="f-35"></a>F-35 次数为 2、3 的多项式；二次扩张
<!-- gen:start -->
<details><summary>被引用于 8 处</summary>

**hw08 Diff**：[G-46 卡](batches/hw08-diff.md#g-46) · [G-46 卡 第 4 步](batches/hw08-diff.md#g-46-4) · [G-46 卡 第 5 步](batches/hw08-diff.md#g-46-5) · [专题 J](batches/hw08-diff.md#topic-j) · [专题 L](batches/hw08-diff.md#topic-l)

**hw08 逐步**：[(4) 第 2 步](batches/hw08-stepwise.md#p-4-2) · [(S4) 第 4 步](batches/hw08-stepwise.md#p-s4-4) · [(S8) 第 8 步](batches/hw08-stepwise.md#p-s8-8)

</details>
<!-- gen:end -->


**命题：** (i) 设 $f\in K[x]$，$\deg f\in\{2,3\}$。则 $f$ 在 $K$ 上不可约 $\iff$ $f$ 在 $K$ 中没有根。(ii) 设 $E\subseteq F$ 是域，$\alpha\in F$，$\alpha\notin E$，$\alpha^2\in E$。则 $x^2-\alpha^2$ 是 $\alpha$ 在 $E$ 上的极小多项式，$[E(\alpha):E]=2$。

**证明：**
1. 若 $f$ 有根 $a\in K$，则 $f=(x-a)q$，$\deg q=\deg f-1\ge1$，两个因子的次数都小于 $\deg f$，所以 $f$ 可约。
    - 【依据】因式定理；次数公式。
2. 若 $f=gh$，$\deg g,\deg h<\deg f$，则 $\deg g,\deg h\ge1$ 且 $\deg g+\deg h=\deg f\le3$，所以其中一个（不妨设为 $g$）的次数为 1。写 $g=cx+d$（$c\neq0$），则 $-d/c\in K$ 是 $g$ 的根，从而是 $f$ 的根。结合第 1 步得 (i)。
    - 【依据】次数公式；代入保持运算（$f(a)=g(a)h(a)$）。
3. $\alpha$ 是 $x^2-\alpha^2\in E[x]$ 的根。在 $F$ 中 $x^2-\alpha^2=(x-\alpha)(x+\alpha)$，所以它在 $F$ 中的根只有 $\pm\alpha$；二者都不在 $E$ 中（若 $-\alpha\in E$，则 $\alpha\in E$）。所以 $x^2-\alpha^2$ 在 $E$ 中没有根。
    - 【依据】直接计算；域无零因子（$(c-\alpha)(c+\alpha)=0\Rightarrow c=\pm\alpha$）；子域对取负封闭。
4. <a id="f-35-4"></a>由 (i)，$x^2-\alpha^2$ 在 $E$ 上不可约；它首一且以 $\alpha$ 为根，所以是 $\alpha$ 在 $E$ 上的极小多项式，$[E(\alpha):E]=2$。(ii) 得证。
    - 【依据】第 2、3 步；[F-32(iv)](#f-32)（首一、不可约、以 $\alpha$ 为根 ⇒ 极小多项式）；[F-33(iii)](#f-33)（扩张次数等于极小多项式的次数）。

### <a id="f-36"></a>F-36 线性代换保持不可约性
<!-- gen:start -->
<details><summary>被引用于 10 处</summary>

**hw08 Diff**：[拆解表 (S7)](batches/hw08-diff.md#tbl-s7) · [G-46 卡](batches/hw08-diff.md#g-46) · [G-46 卡 第 7 步](batches/hw08-diff.md#g-46-7) · [G-46 卡 第 8 步](batches/hw08-diff.md#g-46-8) · [G-47 卡 第 5 步](batches/hw08-diff.md#g-47-5) · [专题 L](batches/hw08-diff.md#topic-l)

**hw08 逐步**：[(4) 第 14 步](batches/hw08-stepwise.md#p-4-14) · [(S7) 第 3 步](batches/hw08-stepwise.md#p-s7-3) · [(S7) 第 5 步](batches/hw08-stepwise.md#p-s7-5) · [(S8) 第 1 步](batches/hw08-stepwise.md#p-s8-1)

</details>
<!-- gen:end -->


**命题：** 设 $a,c\in K$，$a\neq0$，令 $\sigma:K[x]\to K[x]$，$\sigma(f)(x)=f(ax+c)$。(i) $\sigma$ 保持加法与乘法，把常数映成自身，保持次数（$\sigma(f)$ 的首项系数为 $f$ 的首项系数乘 $a^{\deg f}$），且是双射，逆映射为 $\tau(f)(x)=f\big(a^{-1}(x-c)\big)$；特别地 $g\mid f\Rightarrow\sigma(g)\mid\sigma(f)$。(ii) $f$ 在 $K$ 上不可约 $\iff$ $\sigma(f)$ 在 $K$ 上不可约。常用特例：$f(x)\mapsto f(x+1)$（配合 Eisenstein 判别法），$f(x)\mapsto f(-x)$。

**证明：**
1. $\sigma$ 就是把 $x$ 代成 $ax+c\in K[x]$，所以保持加法与乘法，并把常数映成自身；若 $f=gq$，则 $\sigma(f)=\sigma(g)\sigma(q)$。
    - 【依据】代入保持运算（§0，取 $R=K[x]$，$r=ax+c$）。
2. 若 $f=\sum_{k\le n}b_kx^k$，$b_n\neq0$，则 $\sigma(f)=\sum_kb_k(ax+c)^k$，其中 $(ax+c)^k$ 的次数为 $k$、首项系数为 $a^k$，所以 $\sigma(f)$ 的次数为 $n$，首项系数为 $b_na^n\neq0$。
    - 【依据】次数公式；$a\neq0$，域无零因子。
3. $\tau$ 同样保持运算、把常数映成自身。$\tau\sigma$ 把 $x$ 映成 $\tau(ax+c)=a\cdot a^{-1}(x-c)+c=x$，$\sigma\tau$ 把 $x$ 映成 $a^{-1}\big((ax+c)-c\big)=x$；保持运算且固定常数与 $x$ 的映射把 $\sum b_kx^k$ 映成自身，所以 $\tau\sigma$ 与 $\sigma\tau$ 都是恒等映射，$\sigma$ 是双射。(i) 得证。
    - 【依据】第 1 步（对 $\tau$ 同理）；直接计算。
4. 若 $f$ 可约：$f=gh$，$\deg g,\deg h<\deg f$，则 $\sigma(f)=\sigma(g)\sigma(h)$，两个因子的次数与 $g,h$ 相同，所以 $\sigma(f)$ 可约。若 $\sigma(f)$ 可约，对 $\tau$ 同样论证得 $f=\tau(\sigma(f))$ 可约。又 $\deg\sigma(f)=\deg f$，"次数 $\ge1$"也保持。(ii) 得证。
    - 【依据】第 1–3 步；不可约的定义。

### <a id="f-37"></a>F-37 环的运算律
<!-- gen:start -->
<details><summary>被引用于 22 处</summary>

**基础事实**：[F-38 第 3 步](#f-38-3) · [F-38 第 6 步](#f-38-6) · [F-39 第 1 步](#f-39-1) · [F-39 第 3 步](#f-39-3)

**hw07 Diff**：[G-52 卡 第 6 步](batches/hw07-diff.md#g-52-6) · [G-53 卡 第 6 步](batches/hw07-diff.md#g-53-6) · [G-55 卡 第 2 步](batches/hw07-diff.md#g-55-2) · [G-55 卡 第 3 步](batches/hw07-diff.md#g-55-3) · [G-56 卡 第 5 步](batches/hw07-diff.md#g-56-5) · [G-58 卡 第 1 步](batches/hw07-diff.md#g-58-1)

**hw07 逐步**：[(9) 第 1 步](batches/hw07-stepwise.md#p-9-1) · [(9) 第 4 步](batches/hw07-stepwise.md#p-9-4) · [(S2) 第 3 步](batches/hw07-stepwise.md#p-s2-3) · [(S3) 第 3 步](batches/hw07-stepwise.md#p-s3-3) · [(S5) 第 7 步](batches/hw07-stepwise.md#p-s5-7) · [(S5) 第 11 步](batches/hw07-stepwise.md#p-s5-11) · [(S6) 第 3 步](batches/hw07-stepwise.md#p-s6-3) · [(S6) 第 4 步](batches/hw07-stepwise.md#p-s6-4) · [(S7) 第 4 步](batches/hw07-stepwise.md#p-s7-4)

**hw07r Diff**：[G-70 卡 第 7 步](batches/hw07r-diff.md#g-70-7)

**hw07r 逐步**：[(2) 第 2 步](batches/hw07r-stepwise.md#p-2-2) · [(S6) 第 6 步](batches/hw07r-stepwise.md#p-s6-6)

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

### <a id="f-38"></a>F-38 单位、零因子与含单位的理想
<!-- gen:start -->
<details><summary>被引用于 26 处</summary>

**hw07 Diff**：[G-54 卡 第 1 步](batches/hw07-diff.md#g-54-1) · [G-54 卡 第 7 步](batches/hw07-diff.md#g-54-7) · [G-54 卡 第 8 步](batches/hw07-diff.md#g-54-8) · [G-56 卡 第 5 步](batches/hw07-diff.md#g-56-5) · [G-57 卡 第 1 步](batches/hw07-diff.md#g-57-1) · [G-58 卡 第 1 步](batches/hw07-diff.md#g-58-1) · [G-58 卡](batches/hw07-diff.md#g-58) · [SKIP](batches/hw07-diff.md#skip) · [专题 P](batches/hw07-diff.md#topic-p) · [专题 S](batches/hw07-diff.md#topic-s)

**hw07 逐步**：[(5) 第 2 步](batches/hw07-stepwise.md#p-5-2) · [(5) 第 7 步](batches/hw07-stepwise.md#p-5-7) · [(8) 第 3 步](batches/hw07-stepwise.md#p-8-3) · [(9) 第 5 步](batches/hw07-stepwise.md#p-9-5) · [(S4) 第 1 步](batches/hw07-stepwise.md#p-s4-1) · [(S4) 第 13 步](batches/hw07-stepwise.md#p-s4-13) · [(S5) 第 10 步](batches/hw07-stepwise.md#p-s5-10) · [(S6) 第 5 步](batches/hw07-stepwise.md#p-s6-5) · [(S7) 第 4 步](batches/hw07-stepwise.md#p-s7-4) · [(S7) 第 5 步](batches/hw07-stepwise.md#p-s7-5)

**hw01 Diff**：[G-60 卡 第 7 步](batches/hw01-diff.md#g-60-7)

**hw01 逐步**：[(S3) 第 8 步](batches/hw01-stepwise.md#p-s3-8)

**hw07r Diff**：[G-70 卡 第 10 步](batches/hw07r-diff.md#g-70-10)

**hw07r 逐步**：[(S4) 第 3 步](batches/hw07r-stepwise.md#p-s4-3) · [(S4) 第 5 步](batches/hw07r-stepwise.md#p-s4-5) · [(S5) 第 1 步](batches/hw07r-stepwise.md#p-s5-1)

</details>
<!-- gen:end -->


**命题：** 设 $R$ 是含幺环，$1\neq0$。(i) 单位的逆元唯一；单位之积、单位的逆都是单位，$U(R)$ 在乘法下是群。(ii) 单位不是零因子。(iii) 若左理想、右理想或理想 $I$ 含有一个单位，则 $I=R$；特别地，$1\in I\Rightarrow I=R$。(iv) 除环没有零因子；域是整环。(v) 整环中消去律成立：$a\neq0$ 且 $ab=ac$ ⇒ $b=c$。

**证明：**
1. 若 $ab=ba=1$ 且 $ab'=b'a=1$，则 $b=b(ab')=(ba)b'=b'$。
    - 【依据】结合律；单位元的定义。
2. 设 $u,v$ 是单位，则 $(uv)(v^{-1}u^{-1})=1=(v^{-1}u^{-1})(uv)$，$u^{-1}$ 以 $u$ 为逆，$1\in U(R)$。所以 $U(R)$ 对乘法与取逆封闭、含单位元，结合律继承自 $R$，是群。
    - 【依据】结合律；单位的定义；第 1 步。
3. <a id="f-38-3"></a>设 $u$ 是单位。$u\neq0$（否则 $1=uu^{-1}=0$）。若 $ub=0$，则 $b=u^{-1}(ub)=u^{-1}0=0$；若 $bu=0$，则 $b=(bu)u^{-1}=0$。所以 $u$ 不是零因子。
    - 【依据】[F-37(i)](#f-37)（$x0=0x=0$）；结合律；零因子的定义。
4. 设左理想 $I$ 含单位 $u$。对任意 $r\in R$，$r=(ru^{-1})u\in I$，所以 $I=R$。右理想同理：$r=u(u^{-1}r)\in I$。理想既是左理想又是右理想。
    - 【依据】左、右理想的定义；结合律。
5. 除环的非零元都是单位，由第 3 步都不是零因子，所以除环没有零因子；域交换、含幺、$1\neq0$、没有零因子，所以是整环。
    - 【依据】除环、域、整环的定义；第 3 步。
6. <a id="f-38-6"></a>整环中若 $ab=ac$，则 $a(b-c)=0$；若 $b-c\neq0$，则 $a$ 是零因子，矛盾。所以 $b=c$。
    - 【依据】[F-37(iii)](#f-37)；零因子与整环的定义。

### <a id="f-39"></a>F-39 交换含幺环中的主理想
<!-- gen:start -->
<details><summary>被引用于 22 处</summary>

**基础事实**：[F-41 第 1 步](#f-41-1) · [F-41 第 2 步](#f-41-2) · [F-43 第 5 步](#f-43-5) · [F-46 第 5 步](#f-46-5)

**hw07 Diff**：[G-53 卡 第 8 步](batches/hw07-diff.md#g-53-8) · [G-54 卡 第 2 步](batches/hw07-diff.md#g-54-2) · [G-56 卡 第 2 步](batches/hw07-diff.md#g-56-2) · [专题 O](batches/hw07-diff.md#topic-o) · [专题 P](batches/hw07-diff.md#topic-p)

**hw07 逐步**：[(7) 第 5 步](batches/hw07-stepwise.md#p-7-5) · [(7) 第 11 步](batches/hw07-stepwise.md#p-7-11) · [(7) 第 12 步](batches/hw07-stepwise.md#p-7-12) · [(S3) 第 7 步](batches/hw07-stepwise.md#p-s3-7) · [(S3) 第 9 步](batches/hw07-stepwise.md#p-s3-9) · [(S4) 第 2 步](batches/hw07-stepwise.md#p-s4-2) · [(S6) 第 1 步](batches/hw07-stepwise.md#p-s6-1) · [(S6) 第 11 步](batches/hw07-stepwise.md#p-s6-11)

**hw07r Diff**：[G-68 卡 第 6 步](batches/hw07r-diff.md#g-68-6) · [G-70 卡 第 8 步](batches/hw07r-diff.md#g-70-8)

**hw07r 逐步**：[(S2) 第 4 步](batches/hw07r-stepwise.md#p-s2-4) · [(S4) 第 1 步](batches/hw07r-stepwise.md#p-s4-1) · [(S4) 第 2 步](batches/hw07r-stepwise.md#p-s4-2)

</details>
<!-- gen:end -->


**命题：** 设 $R$ 是交换含幺环，$a,b,a_1,\dots,a_n\in R$。(i) $(a)=aR$ 是含 $a$ 的理想，且含于每个含 $a$ 的理想；$(a_1,\dots,a_n)=a_1R+\cdots+a_nR$ 是含 $a_1,\dots,a_n$ 的最小理想。(ii) $b\in(a)\iff$ 存在 $r$ 使 $b=ar$（记作 $a\mid b$）；$(b)\subseteq(a)\iff a\mid b$。(iii) 对 $R$ 的理想 $I$：$I=R\iff1\in I$；特别地 $(a)=R\iff a$ 是单位。

**证明：**
1. <a id="f-39-1"></a>$a=a1\in aR$；$ar-as=a(r-s)\in aR$；对 $s\in R$，$s(ar)=a(sr)\in aR$，$(ar)s=a(rs)\in aR$。所以 $aR$ 是含 $a$ 的理想。
    - 【依据】[F-37(iii)](#f-37)；结合律、交换律；理想判别法。
2. 若理想 $I$ 含 $a$，则对一切 $r$ 有 $ar\in I$，所以 $aR\subseteq I$。
    - 【依据】理想的定义。
3. <a id="f-39-3"></a>$a_1R+\cdots+a_nR$ 的元素为 $\sum_ia_ir_i$。两个这样的元素之差、它与 $R$ 中元素之积仍是这种形状，所以它是理想；取 $r_i=1$、其余 $r_j=0$ 得 $a_i$ 属于它；含 $a_1,\dots,a_n$ 的理想含一切 $a_ir_i$ 及其和，所以含 $a_1R+\cdots+a_nR$。
    - 【依据】第 1、2 步的同样论证；[F-37(i)](#f-37)。
4. (ii) 前半是 $(a)=aR$ 的定义；$(b)\subseteq(a)\iff b\in(a)$：⇒ 因为 $b\in(b)$，⇐ 由第 2 步（$(a)$ 是含 $b$ 的理想）。
    - 【依据】第 1、2 步。
5. (iii) $1\in I$ 时，对一切 $r$ 有 $r=r1\in I$，所以 $I=R$；反之显然。$(a)=R\iff1\in aR\iff$ 存在 $r$ 使 $ar=1$（$R$ 交换，所以也有 $ra=1$）$\iff a$ 是单位。
    - 【依据】理想的定义；单位的定义；交换律。

### <a id="f-40"></a>F-40 环同态的基本性质
<!-- gen:start -->
<details><summary>被引用于 23 处</summary>

**基础事实**：[F-41 第 5 步](#f-41-5) · [F-41 第 6 步](#f-41-6) · [F-41 第 7 步](#f-41-7)

**hw07 Diff**：[G-50 卡 第 4 步](batches/hw07-diff.md#g-50-4) · [G-55 卡 第 1 步](batches/hw07-diff.md#g-55-1) · [G-55 卡 第 3 步](batches/hw07-diff.md#g-55-3) · [G-55 卡](batches/hw07-diff.md#g-55) · [G-56 卡 第 1 步](batches/hw07-diff.md#g-56-1) · [G-56 卡](batches/hw07-diff.md#g-56) · [专题 Q](batches/hw07-diff.md#topic-q) · [专题 R](batches/hw07-diff.md#topic-r)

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
1. <a id="f-40-1"></a>(i) $f$ 是加法群 $(R,+)\to(S,+)$ 的同态。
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

### <a id="f-41"></a>F-41 $\mathbb Z$ 与 $\mathbb Z_n$ 的理想
<!-- gen:start -->
<details><summary>被引用于 17 处</summary>

**hw07 Diff**：[G-50 卡 第 3 步](batches/hw07-diff.md#g-50-3) · [G-54 卡 第 6 步](batches/hw07-diff.md#g-54-6) · [G-55 卡 第 4 步](batches/hw07-diff.md#g-55-4) · [G-56 卡 第 6 步](batches/hw07-diff.md#g-56-6) · [G-57 卡 第 3 步](batches/hw07-diff.md#g-57-3) · [G-36 补丁 第 1 步](batches/hw07-diff.md#patch-g-36-1) · [专题 R](batches/hw07-diff.md#topic-r)

**hw07 逐步**：[(8) 第 5 步](batches/hw07-stepwise.md#p-8-5) · [(S1) 第 3 步](batches/hw07-stepwise.md#p-s1-3) · [(S4) 第 9 步](batches/hw07-stepwise.md#p-s4-9) · [(S5) 第 1 步](batches/hw07-stepwise.md#p-s5-1) · [(S5) 第 13 步](batches/hw07-stepwise.md#p-s5-13) · [(S6) 第 6 步](batches/hw07-stepwise.md#p-s6-6) · [(S6) 第 7 步](batches/hw07-stepwise.md#p-s6-7) · [(S6) 第 10 步](batches/hw07-stepwise.md#p-s6-10)

**hw07r Diff**：[G-68 卡 第 7 步](batches/hw07r-diff.md#g-68-7)

**hw07r 逐步**：[(S4) 第 5 步](batches/hw07r-stepwise.md#p-s4-5)

</details>
<!-- gen:end -->


**命题：** (i) $\mathbb Z$ 的理想恰为 $m\mathbb Z=(m)$（$m\ge0$），它们也恰为 $\mathbb Z$ 的加法子群；$m\mathbb Z\subseteq m'\mathbb Z\iff m'\mid m$。(ii) $\pi:\mathbb Z\to\mathbb Z_n$，$k\mapsto k\bmod n$ 是保幺的满同态，$\ker\pi=n\mathbb Z$，所以 $\mathbb Z/n\mathbb Z\cong\mathbb Z_n$（环同构）。(iii) $\mathbb Z_n$（$n\ge1$）的加法子群都是理想；$\mathbb Z_n$ 的理想恰为 $\langle d\rangle=\{0,d,2d,\dots,n-d\}$，$d$ 取遍 $n$ 的正因子，它们互不相同，共 $\tau(n)$ 个，$\lvert\langle d\rangle\rvert=n/d$；对 $0\le a<n$ 有 $a\in\langle d\rangle\iff d\mid a$；对 $d,d'\mid n$ 有 $\langle d\rangle\subseteq\langle d'\rangle\iff d'\mid d$。

**证明：**
1. <a id="f-41-1"></a>$\mathbb Z$ 的加法子群都形如 $m\mathbb Z$（$m\ge0$）。$m\mathbb Z$ 对乘以任意整数封闭，所以是理想；反之理想都是加法子群。又 $m\mathbb Z=(m)$。
    - 【依据】[F-18(i)](#f-18)（$\mathbb Z$ 的子群都形如 $m\mathbb Z$）；理想判别法；[F-39(i)](#f-39)（$(m)=m\mathbb Z$）。
2. <a id="f-41-2"></a>$m\mathbb Z\subseteq m'\mathbb Z\iff m'\mid m$。
    - 【依据】[F-39(ii)](#f-39)（$(b)\subseteq(a)\iff a\mid b$）。
3. (ii) $\pi(k+l)=\pi(k)+\pi(l)$，$\pi(kl)=\pi(k)\pi(l)$，$\pi(1)=1$；对 $0\le a<n$ 有 $\pi(a)=a$，所以 $\pi$ 满；$\ker\pi=\{k:n\mid k\}=n\mathbb Z$。由环的第一同构定理，$\mathbb Z/n\mathbb Z\cong\mathbb Z_n$。
    - 【依据】带余除法与同余的运算（$k\equiv k'$、$l\equiv l'\pmod n$ ⇒ $k+l\equiv k'+l'$，$kl\equiv k'l'$）；$\mathbb Z_n$ 的定义；环的第一同构定理。
4. (iii) 设 $H$ 是 $\mathbb Z_n$ 的加法子群，$x\in H$，$0\le r<n$。则 $rx=\pi(r)\pi(x)=\pi(rx)$ 等于加法群中 $x$ 的 $r$ 倍 $x+\cdots+x$，所以 $rx\in H$；$\mathbb Z_n$ 交换，所以 $xr=rx\in H$。故 $H$ 是理想。
    - 【依据】第 3 步；子群对加法封闭；理想判别法。
5. <a id="f-41-5"></a>设 $I$ 是 $\mathbb Z_n$ 的理想。$\pi^{-1}(I)$ 是 $\mathbb Z$ 中含 $n\mathbb Z$ 的理想，由第 1、2 步，$\pi^{-1}(I)=d\mathbb Z$，其中 $d\mid n$，$d\ge1$（$d=0$ 时 $n\mathbb Z\subseteq\{0\}$，不可能）。又 $I=\pi\big(\pi^{-1}(I)\big)=\pi(d\mathbb Z)$。
    - 【依据】[F-40(iii)](#f-40)（理想的原像是含核的理想）；第 1、2 步；[F-40(vi)](#f-40)（$\pi$ 满）。
6. <a id="f-41-6"></a>对 $d\mid n$：$\pi(d\mathbb Z)$ 是理想；它恰为 $\langle d\rangle=\{0,d,\dots,(n/d-1)d\}$：写 $dk=qn+r$（$0\le r<n$），由 $d\mid n$ 得 $d\mid r$；反之 $[0,n)$ 中 $d$ 的倍数 $r$ 满足 $r=\pi(r)$。所以 $\lvert\langle d\rangle\rvert=n/d$，且对 $0\le a<n$ 有 $a\in\langle d\rangle\iff d\mid a$。
    - 【依据】[F-40(iv)](#f-40)（满同态下理想的像是理想）；带余除法。
7. <a id="f-41-7"></a>$\pi^{-1}(\langle d\rangle)=d\mathbb Z+n\mathbb Z=d\mathbb Z$，所以 $\langle d\rangle$ 决定 $d$，不同的 $d$ 给出不同的理想，共 $\tau(n)$ 个。$\langle d\rangle\subseteq\langle d'\rangle$ ⇒ 取原像得 $d\mathbb Z\subseteq d'\mathbb Z$；反之 $d\mathbb Z\subseteq d'\mathbb Z$ ⇒ 取像得 $\langle d\rangle\subseteq\langle d'\rangle$。再由第 2 步得 $\langle d\rangle\subseteq\langle d'\rangle\iff d'\mid d$。
    - 【依据】[F-40(v)](#f-40)（$\pi^{-1}(\pi(J))=J+\ker\pi$）；$n\mathbb Z\subseteq d\mathbb Z$（$d\mid n$）；第 5、6 步；$\tau(n)$ 的定义。

### <a id="f-42"></a>F-42 交换群的自同态环
<!-- gen:start -->
<details><summary>被引用于 8 处</summary>

**hw07 Diff**：[G-50 卡 第 1 步](batches/hw07-diff.md#g-50-1) · [G-50 卡](batches/hw07-diff.md#g-50) · [专题 N](batches/hw07-diff.md#topic-n)

**hw07 逐步**：[(1) 第 1 步](batches/hw07-stepwise.md#p-1-1) · [(1) 第 6 步](batches/hw07-stepwise.md#p-1-6) · [(S1) 第 1 步](batches/hw07-stepwise.md#p-s1-1) · [(S1) 第 4 步](batches/hw07-stepwise.md#p-s1-4)

**hw01 Diff**：[G-50 补丁 第 4 步](batches/hw01-diff.md#patch-g-50-4)

</details>
<!-- gen:end -->


**命题：** 设 $A$ 是交换群（加法记号）。(i) $\operatorname{End}(A)$ 在逐点加法 $(f+g)(x)=f(x)+g(x)$ 与复合 $fg=f\circ g$ 下是含幺环，零元为零同态，单位元为 $\mathrm{id}_A$。(ii) 设 $A\neq\{0\}$（此时 $\mathrm{id}_A\neq0$）。$\operatorname{End}(A)$ 的单位恰为 $A$ 的自同构：$U\big(\operatorname{End}(A)\big)=\operatorname{Aut}(A)$。（$A=\{0\}$ 时 $\operatorname{End}(A)$ 是零环，$\mathrm{id}_A$ 等于零同态；按 §0 的约定，单位要求 $1\neq0$，所以零环不讨论单位，而 $\operatorname{Aut}(\{0\})$ 是平凡群。）

**证明：**
1. 对 $f,g\in\operatorname{End}(A)$：$(f+g)(x+y)=f(x)+f(y)+g(x)+g(y)=(f+g)(x)+(f+g)(y)$；$-f$ 同理；$(f\circ g)(x+y)=f\big(g(x)+g(y)\big)=f(g(x))+f(g(y))$。所以 $f+g$、$-f$、$f\circ g$ 都属于 $\operatorname{End}(A)$。
    - 【依据】$A$ 交换（交换加项的次序）；同态的定义。
2. $(\operatorname{End}(A),+)$ 是交换群：逐点运算继承 $A$ 的结合律与交换律，零同态是零元，$-f$ 是 $f$ 的负元。
    - 【依据】第 1 步；$A$ 是交换群。
3. 复合满足结合律，$\mathrm{id}_A$ 是乘法单位元。
    - 【依据】映射复合的结合律。
4. 左分配律：$\big(f\circ(g+h)\big)(x)=f\big(g(x)+h(x)\big)=f(g(x))+f(h(x))$；右分配律：$\big((g+h)\circ f\big)(x)=g(f(x))+h(f(x))$。
    - 【依据】$f$ 是同态（左分配律要用）；逐点加法的定义（右分配律）。
5. (ii)（$A\neq\{0\}$，所以 $\mathrm{id}_A\neq0$，单位有定义）$f$ 是单位 $\iff$ 存在 $g\in\operatorname{End}(A)$ 使 $f\circ g=g\circ f=\mathrm{id}_A$ $\iff$ $f$ 是双射（此时逆映射自动是同态）$\iff f\in\operatorname{Aut}(A)$。
    - 【依据】映射有双边逆 $\iff$ 双射；同构的逆映射也保持运算（§0）。

### <a id="f-43"></a>F-43 多项式环：次数与常数项映射
<!-- gen:start -->
<details><summary>被引用于 7 处</summary>

**hw07 Diff**：[G-56 卡 第 3 步](batches/hw07-diff.md#g-56-3) · [专题 R](batches/hw07-diff.md#topic-r)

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
5. <a id="f-43-5"></a>$p\in\ker\varepsilon\iff p_0=0\iff p=x(p_1+p_2x+\cdots)\in xR[x]$；而 $xR[x]=(x)$。
    - 【依据】直接计算；[F-39(i)](#f-39)。

### <a id="f-44"></a>F-44 指数的乘法公式（任意群）
<!-- gen:start -->
<details><summary>被引用于 10 处</summary>

**索引**：[G-31 条目](lemma-library.md#g-31) · [G-32 条目](lemma-library.md#g-32) · [G-34 条目](lemma-library.md#g-34)

**hw05 Diff**：[G-31 卡](batches/hw05-diff.md#g-31) · [G-31 卡 第 6 步](batches/hw05-diff.md#g-31-6) · [G-32 卡 第 8 步](batches/hw05-diff.md#g-32-8) · [G-34 卡 第 7 步](batches/hw05-diff.md#g-34-7) · [G-34 卡](batches/hw05-diff.md#g-34) · [附录 (S4)](batches/hw05-diff.md#app-s4)

**hw05 逐步**：[(S4) 第 7 步](batches/hw05-stepwise.md#p-s4-7)

</details>
<!-- gen:end -->

**命题：** 设 $K\le H\le G$，$G$ 为任意群（可以无限）。则 $[G:K]$ 有限 $\iff[G:H]$ 与 $[H:K]$ 都有限，此时 $[G:K]=[G:H]\,[H:K]$；特别地，$[G:H]$ 与 $[H:K]$ 都整除 $[G:K]$。

**证明：**
1. 从 $H$ 在 $G$ 中的每个左陪集里各取一个代表元，得 $\{g_i\}_{i\in I}$；从 $K$ 在 $H$ 中的每个左陪集里各取一个代表元，得 $\{h_j\}_{j\in J}$。$I$、$J$ 都非空，且 $\lvert I\rvert=[G:H]$，$\lvert J\rvert=[H:K]$。
    - 【依据】陪集划分（左陪集两两相等或不交，并起来是全群）；$H$ 本身是一个陪集，所以 $I\neq\varnothing$，同理 $J\neq\varnothing$。
2. 每个 $x\in G$ 都属于某个 $g_ih_jK$：先取 $i$ 使 $x\in g_iH$，则 $g_i^{-1}x\in H$；再取 $j$ 使 $g_i^{-1}x\in h_jK$，于是 $x\in g_ih_jK$。
    - 【依据】第 1 步（$\{g_iH\}$ 覆盖 $G$，$\{h_jK\}$ 覆盖 $H$）。
3. 若 $g_ih_jK=g_{i'}h_{j'}K$，则 $i=i'$，$j=j'$。
    - 【依据】$g_ih_j\in g_ih_jK\subseteq g_iH$（$h_jK\subseteq H$），同理 $g_ih_j\in g_{i'}h_{j'}K\subseteq g_{i'}H$，所以 $g_iH\cap g_{i'}H\neq\varnothing$，由陪集划分得 $g_iH=g_{i'}H$，即 $i=i'$；再左乘 $g_i^{-1}$ 得 $h_jK=h_{j'}K$，即 $j=j'$。
4. $(i,j)\mapsto g_ih_jK$ 是 $I\times J$ 到 $G/K$（$K$ 在 $G$ 中左陪集的集合）的双射。
    - 【依据】第 2 步（满射：$G/K$ 中每个陪集 $xK$ 含 $x$，而 $x\in g_ih_jK$ 推出 $xK=g_ih_jK$）；第 3 步（单射）。
5. 所以 $[G:K]=\lvert I\times J\rvert$。$I,J$ 都有限时 $[G:K]=\lvert I\rvert\lvert J\rvert=[G:H][H:K]$ 有限；反之 $[G:K]$ 有限时，$I\times J$ 有限且 $I,J$ 都非空，所以 $I,J$ 都有限，且乘法公式成立。
    - 【依据】第 1、4 步；乘法原理（非空集合 $I$、$J$ 中有一个无限时 $I\times J$ 无限）。

### <a id="f-45"></a>F-45 商群的对应定理（群）
<!-- gen:start -->
<details><summary>被引用于 8 处</summary>

**基础事实**：[G-15 逐步版 第 1 步](#g-15-1) · [G-15 逐步版 第 2 步](#g-15-2) · [G-15 逐步版 第 3 步](#g-15-3) · [G-16 逐步版 第 6 步](#g-16-6)

**hw06r Diff**：[G-66 卡 第 5 步](batches/hw06r-diff.md#g-66-5) · [G-66 卡 第 6 步](batches/hw06r-diff.md#g-66-6)

**hw06r 逐步**：[(2) 第 5 步](batches/hw06r-stepwise.md#p-2-5) · [(2) 第 6 步](batches/hw06r-stepwise.md#p-2-6)

</details>
<!-- gen:end -->

**命题：** 设 $N\trianglelefteq G$，$\pi:G\to G/N$，$g\mapsto gN$。(i) 若 $N\le H\le G$，则 $H/N=\{hN:h\in H\}=\pi(H)$ 是 $G/N$ 的子群，且 $\pi^{-1}(H/N)=H$。(ii) $H\mapsto H/N$ 是"$G$ 中含 $N$ 的子群"到"$G/N$ 的子群"的双射，逆为 $\bar L\mapsto\pi^{-1}(\bar L)$；特别地，对含 $N$ 的子群 $H,H'$，$H/N=H'/N\iff H=H'$。(iii) 对 $N\le H\le G$ 与 $g\in G$，$gHg^{-1}$ 也含 $N$，且 $(gN)(H/N)(gN)^{-1}=(gHg^{-1})/N$；所以 $H\trianglelefteq G\iff H/N\trianglelefteq G/N$。(iv) $G$ 有限时 $\lvert H/N\rvert=\lvert H\rvert/\lvert N\rvert$。

**证明：**
1. $\pi$ 是满同态，$\ker\pi=N$。
    - 【依据】商群的运算 $(xN)(yN)=xyN$ 给出 $\pi(xy)=\pi(x)\pi(y)$；$G/N$ 的每个元素都形如 $gN$；陪集相等的判别（$gN=N\iff g\in N$）。
2. (i) $H/N=\pi(H)$ 是 $G/N$ 的子群。
    - 【依据】第 1 步；同态像是子群（§0），用于 $\pi$ 在 $H$ 上的限制。
3. $\pi^{-1}(H/N)=H$：$H\subseteq\pi^{-1}(H/N)$ 显然；反之若 $gN=hN$（$h\in H$），则 $h^{-1}g\in N\subseteq H$，所以 $g\in H$。
    - 【依据】陪集相等的判别；$N\le H$。
4. 设 $\bar L$ 是 $G/N$ 的子群，$H=\pi^{-1}(\bar L)$。则 $H$ 是含 $N$ 的子群，且 $H/N=\pi(H)=\bar L$。
    - 【依据】子群判别法（$e\in H$；$g,g'\in H\Rightarrow\pi(gg'^{-1})=\pi(g)\pi(g')^{-1}\in\bar L$）；$N=\pi^{-1}(\{N\})\subseteq H$；$\pi$ 满，所以 $\pi(\pi^{-1}(\bar L))=\bar L$（第 1 步）。
5. (ii) $H\mapsto H/N$ 是双射，逆为 $\bar L\mapsto\pi^{-1}(\bar L)$。
    - 【依据】第 3 步（$\pi^{-1}(H/N)=H$，所以 $H$ 由 $H/N$ 决定，映射是单射）；第 4 步（满射）。
6. (iii) $N=gNg^{-1}\subseteq gHg^{-1}$，且 $(gN)(hN)(gN)^{-1}=ghg^{-1}N$，所以 $(gN)(H/N)(gN)^{-1}=\{ghg^{-1}N:h\in H\}=(gHg^{-1})/N$。
    - 【依据】$N\trianglelefteq G$；商群的运算（$(gN)^{-1}=g^{-1}N$）。
7. （⇒）若 $H\trianglelefteq G$，则对一切 $gN\in G/N$，$(gN)(H/N)(gN)^{-1}=(gHg^{-1})/N=H/N$，所以 $H/N\trianglelefteq G/N$。（⇐）若 $H/N\trianglelefteq G/N$，则对一切 $g$，$(gHg^{-1})/N=H/N$，而 $gHg^{-1}$ 与 $H$ 都含 $N$，由第 5 步得 $gHg^{-1}=H$，所以 $H\trianglelefteq G$。
    - 【依据】第 5、6 步；正规子群的定义；$G/N$ 的每个元素都形如 $gN$。
8. (iv) $H/N$ 恰为 $N$ 在 $H$ 中的全部左陪集，所以 $\lvert H/N\rvert=[H:N]=\lvert H\rvert/\lvert N\rvert$。
    - 【依据】陪集的定义；Lagrange（用于 $N\le H$）。

### <a id="f-46"></a>F-46 任意环中生成的理想与理想升链
<!-- gen:start -->
<details><summary>被引用于 17 处</summary>

**hw07r Diff**：[G-68 卡](batches/hw07r-diff.md#g-68) · [G-68 卡 第 1 步](batches/hw07r-diff.md#g-68-1) · [G-68 卡 第 2 步](batches/hw07r-diff.md#g-68-2) · [G-68 卡 第 3 步](batches/hw07r-diff.md#g-68-3) · [G-68 卡 第 4 步](batches/hw07r-diff.md#g-68-4) · [G-68 卡 第 5 步](batches/hw07r-diff.md#g-68-5) · [G-68 卡 第 7 步](batches/hw07r-diff.md#g-68-7) · [G-69 卡 第 4 步](batches/hw07r-diff.md#g-69-4)

**hw07r 逐步**：[(1) 第 4 步](batches/hw07r-stepwise.md#p-1-4) · [(1) 第 6 步](batches/hw07r-stepwise.md#p-1-6) · [(S1) 第 1 步](batches/hw07r-stepwise.md#p-s1-1) · [(S1) 第 3 步](batches/hw07r-stepwise.md#p-s1-3) · [(S1) 第 4 步](batches/hw07r-stepwise.md#p-s1-4) · [(S1) 第 7 步](batches/hw07r-stepwise.md#p-s1-7) · [(S2) 第 4 步](batches/hw07r-stepwise.md#p-s2-4) · [(S3) 第 7 步](batches/hw07r-stepwise.md#p-s3-7) · [(S3) 第 8 步](batches/hw07r-stepwise.md#p-s3-8)

</details>
<!-- gen:end -->


**命题：** 设 $R$ 是环（不要求交换、含幺），$S\subseteq R$。(i) 非空一族理想之交是理想。(ii) 记 $(S)$ 为含 $S$ 的全体理想之交，则 $(S)$ 是理想，$S\subseteq(S)$，且对每个含 $S$ 的理想 $J$ 有 $(S)\subseteq J$（$(S)$ 是含 $S$ 的最小理想）；$(\varnothing)=\{0\}$；若 $S\subseteq T$，则 $(S)\subseteq(T)$。(iii) 若 $I_1\subseteq I_2\subseteq\cdots$ 是理想升链，则 $\bigcup_nI_n$ 是理想。(iv) $R$ 交换含幺时，$(\{a_1,\dots,a_n\})=a_1R+\cdots+a_nR$，与 §0 中 $(a_1,\dots,a_n)$ 的记号一致。

**证明：**
1. (i) 设 $\{J_\lambda\}$ 是非空一族理想，$J=\bigcap_\lambda J_\lambda$。$0\in J$；若 $a,b\in J$、$r\in R$，则对每个 $\lambda$ 有 $a-b,\ ra,\ ar\in J_\lambda$，所以它们都属于 $J$。
    - 【依据】理想判别法（非空、对减法封闭，且对一切 $r$ 有 $ra,ar\in I$）；理想都是加法子群（含 0）。
2. (ii) $R$ 本身是含 $S$ 的理想，所以这一族非空，由 (i) $(S)$ 是理想；$S$ 含于族中每个理想，所以 $S\subseteq(S)$；含 $S$ 的理想 $J$ 是族中的一员，所以 $(S)\subseteq J$。
    - 【依据】第 1 步；交集的定义。
3. $\{0\}$ 是含 $\varnothing$ 的理想，且含于每个理想，所以 $(\varnothing)=\{0\}$。若 $S\subseteq T$，则 $(T)$ 是含 $S$ 的理想，由第 2 步 $(S)\subseteq(T)$。
    - 【依据】第 2 步；理想都含 0。
4. (iii) $U=\bigcup_nI_n$ 非空。设 $a\in I_m$、$b\in I_n$，$k=\max(m,n)$，则 $a,b\in I_k$，$a-b\in I_k\subseteq U$；对 $r\in R$，$ra,ar\in I_m\subseteq U$。所以 $U$ 是理想。
    - 【依据】升链的定义（$I_m,I_n\subseteq I_k$）；理想判别法。
5. <a id="f-46-5"></a>(iv) 由 [F-39(i)](#f-39)，$a_1R+\cdots+a_nR$ 是含 $a_1,\dots,a_n$ 的理想，且含于每个含它们的理想；由第 2 步，$(\{a_1,\dots,a_n\})$ 也有这两条性质。二者互相包含，所以相等。
    - 【依据】[F-39(i)](#f-39)；第 2 步。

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

<details><summary>被引用于 30 处</summary>

**索引**：[G-11 条目](lemma-library.md#g-11) · [G-34 条目](lemma-library.md#g-34) · [反例池](lemma-library.md#pool)

**hw06 Diff**：[拆解表 (10)(c)](batches/hw06-diff.md#tbl-10c) · [拆解表 (14)](batches/hw06-diff.md#tbl-14) · [G-21 卡 第 7 步](batches/hw06-diff.md#g-21-7) · [G-21 卡](batches/hw06-diff.md#g-21) · [G-11 卡](batches/hw06-diff.md#g-11) · [G-11 卡 第 4 步](batches/hw06-diff.md#g-11-4) · [G-11 卡 第 5 步](batches/hw06-diff.md#g-11-5) · [G-11 卡 第 16 步](batches/hw06-diff.md#g-11-16) · [反例池补丁](batches/hw06-diff.md#patch-pool) · [SKIP](batches/hw06-diff.md#skip) · [附录 (4)](batches/hw06-diff.md#app-4) · [附录 (10)](batches/hw06-diff.md#app-10) · [附录 (14)](batches/hw06-diff.md#app-14)

**hw06 逐步**：[(5) 第 6 步](batches/hw06-stepwise.md#p-5-6) · [(10)](batches/hw06-stepwise.md#p-10) · [(14) 第 5 步](batches/hw06-stepwise.md#p-14-5) · [(14)](batches/hw06-stepwise.md#p-14)

**hw05 Diff**：[G-34 卡](batches/hw05-diff.md#g-34) · [G-34 卡 第 9 步](batches/hw05-diff.md#g-34-9)

**hw02 Diff**：[G-38 卡](batches/hw02-diff.md#g-38) · [G-38 卡 第 8 步](batches/hw02-diff.md#g-38-8)

**hw03 Diff**：[专题 E](batches/hw03-diff.md#topic-e)

**hw01 Diff**：[G-62 卡](batches/hw01-diff.md#g-62) · [G-38 补丁 第 1 步](batches/hw01-diff.md#patch-g-38-1)

**hw01 逐步**：[(8) 第 10 步](batches/hw01-stepwise.md#p-8-10)

**hw06r Diff**：[G-66 卡 第 11 步](batches/hw06r-diff.md#g-66-11)

**hw06r 逐步**：[(2) 第 9 步](batches/hw06r-stepwise.md#p-2-9)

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

<details><summary>被引用于 19 处</summary>

**索引**：[G-67 条目](lemma-library.md#g-67) · [G-23 条目](lemma-library.md#g-23) · [反例池](lemma-library.md#pool)

**hw06 Diff**：[G-23 卡](batches/hw06-diff.md#g-23) · [G-23 卡 第 8 步](batches/hw06-diff.md#g-23-8) · [附录 (9)](batches/hw06-diff.md#app-9)

**hw06 逐步**：[(4) 第 9 步](batches/hw06-stepwise.md#p-4-9) · [(9) 第 8 步](batches/hw06-stepwise.md#p-9-8)

**hw02 Diff**：[拆解表 (S2)](batches/hw02-diff.md#tbl-s2) · [G-09 补丁 第 5 步](batches/hw02-diff.md#patch-g-09-5) · [反例池补丁](batches/hw02-diff.md#patch-pool) · [专题 A](batches/hw02-diff.md#topic-a) · [附录 (S2)](batches/hw02-diff.md#app-s2)

**hw02 逐步**：[(S2)](batches/hw02-stepwise.md#p-s2)

**hw06r Diff**：[拆解表 (S5)](batches/hw06r-diff.md#tbl-s5) · [G-67 卡 第 3 步](batches/hw06r-diff.md#g-67-3) · [G-67 卡](batches/hw06r-diff.md#g-67) · [专题 AA](batches/hw06r-diff.md#topic-aa)

**hw06r 逐步**：[(S5) 第 4 步](batches/hw06r-stepwise.md#p-s5-4)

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

<details><summary>被引用于 6 处</summary>

**基础事实**：[G-04 逐步版 第 5 步](#g-04-5) · [G-16 逐步版 第 2 步](#g-16-2)

**索引**：[G-16 条目](lemma-library.md#g-16) · [G-18 条目](lemma-library.md#g-18)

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

<details><summary>被引用于 19 处</summary>

**索引**：[G-11 条目](lemma-library.md#g-11) · [G-29 条目](lemma-library.md#g-29) · [G-40 条目](lemma-library.md#g-40)

**hw06 Diff**：[G-11 卡](batches/hw06-diff.md#g-11) · [G-11 卡 第 14 步](batches/hw06-diff.md#g-11-14) · [附录 (5)](batches/hw06-diff.md#app-5)

**hw06 逐步**：[(5) 第 7 步](batches/hw06-stepwise.md#p-5-7)

**hw05 Diff**：[G-29 补丁](batches/hw05-diff.md#patch-g-29) · [G-29 补丁 第 3 步](batches/hw05-diff.md#patch-g-29-3) · [附录 (S6)](batches/hw05-diff.md#app-s6)

**hw05 逐步**：[(S6) 第 3 步](batches/hw05-stepwise.md#p-s6-3)

**hw03 Diff**：[拆解表 (S5)](batches/hw03-diff.md#tbl-s5) · [G-40 卡](batches/hw03-diff.md#g-40) · [G-40 卡 第 5 步](batches/hw03-diff.md#g-40-5) · [专题 F](batches/hw03-diff.md#topic-f) · [附录 (S5)](batches/hw03-diff.md#app-s5)

**hw03 逐步**：[(S5) 第 2 步](batches/hw03-stepwise.md#p-s5-2) · [(S5) 第 5 步](batches/hw03-stepwise.md#p-s5-5)

**hw01 Diff**：[专题 X](batches/hw01-diff.md#topic-x)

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

<details><summary>被引用于 7 处</summary>

**索引**：[G-63 条目](lemma-library.md#g-63)

**hw06 Diff**：[G-19 卡](batches/hw06-diff.md#g-19) · [G-19 卡 第 6 步](batches/hw06-diff.md#g-19-6)

**hw03 Diff**：[G-40 卡 第 9 步](batches/hw03-diff.md#g-40-9)

**hw03 逐步**：[(S5) 第 5 步](batches/hw03-stepwise.md#p-s5-5)

**hw01 Diff**：[G-63 卡](batches/hw01-diff.md#g-63) · [专题 X](batches/hw01-diff.md#topic-x)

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

### <a id="g-01"></a>G-01 最小素因子指标必正规
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-01)

<details><summary>被引用于 1 处</summary>

**hw02 Diff**：[专题 D](batches/hw02-diff.md#topic-d)

</details>
<!-- gen:end -->

> v0.8.1 补写（依据外部审查：此前只有索引中的证明锚点）。

**命题：** 设 $G$ 有限，$H\le G$，$[G:H]=p$，$p$ 是整除 $\lvert G\rvert$ 的最小素数。则 $H\trianglelefteq G$。

**证明：**
1. <a id="g-01-1"></a>$G$ 左乘作用于 $G/H$，得同态 $\rho:G\to\operatorname{Sym}(G/H)\cong S_p$，其核 $K=\bigcap_{x\in G}xHx^{-1}$ 满足 $K\le H$，$K\trianglelefteq G$。
    - 【依据】[F-08(iii)](#f-08)（左乘作用于 $G/H$ 给出同态，核为 $\bigcap xHx^{-1}$，含于 $H$ 且正规）；对 $p$ 个陪集编号得 $\operatorname{Sym}(G/H)\cong S_p$。
2. $G/K\cong\rho(G)\le S_p$，所以 $[G:K]$ 整除 $p!$。
    - 【依据】第一同构定理；同态像是子群；Lagrange（在 $S_p$ 中，$\lvert S_p\rvert=p!$）；Lagrange（$\lvert G/K\rvert=[G:K]$）。
3. 记 $m=[H:K]$，则 $[G:K]=[G:H][H:K]=pm$，且 $[G:K]$ 整除 $\lvert G\rvert$。
    - 【依据】Lagrange（用于 $K\le H\le G$：$\lvert G\rvert/\lvert K\rvert=(\lvert G\rvert/\lvert H\rvert)(\lvert H\rvert/\lvert K\rvert)$，且 $\lvert G\rvert=\lvert K\rvert[G:K]$）。
4. $pm$ 整除 $p!$，所以 $m$ 整除 $(p-1)!$。
    - 【依据】第 2、3 步；两边约去 $p$。
5. 若 $m>1$，取 $m$ 的素因子 $q$。由第 3 步 $q$ 整除 $\lvert G\rvert$，所以 $q\ge p$；由第 4 步 $q$ 整除 $(p-1)!=1\cdot2\cdots(p-1)$，所以 $q$ 整除某个 $i\le p-1$，$q\le p-1$。矛盾。所以 $m=1$。
    - 【依据】整除的传递性（$q\mid m\mid pm\mid\lvert G\rvert$）；$p$ 是 $\lvert G\rvert$ 的最小素因子；Euclid 引理（素数整除乘积则整除某个因子）。
6. $[H:K]=1$，即 $K=H$，所以 $H=K\trianglelefteq G$。
    - 【依据】第 1、5 步；Lagrange（$\lvert H\rvert=\lvert K\rvert$ 且 $K\le H$）。

### <a id="g-15"></a>G-15 商群正规化子拉回胶水
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-15)

<details><summary>被引用于 2 处</summary>

**索引**：[G-14 条目](lemma-library.md#g-14)

**hw06 Diff**：[G-14 补丁](batches/hw06-diff.md#patch-g-14)

</details>
<!-- gen:end -->

> v0.8.1 补写（依据外部审查：此前只有索引中的证明锚点）。

**命题：** 设 $Z\trianglelefteq G$，$Z\le H\le G$。则 $N_{G/Z}(H/Z)=N_G(H)/Z$。

**证明：**
1. <a id="g-15-1"></a>$Z\le H\le N_G(H)\le G$，所以 $N_G(H)/Z$ 是 $G/Z$ 的子群。
    - 【依据】[F-09(i)](#f-09)（$H\le N_G(H)$，$N_G(H)$ 是子群）；[F-45(i)](#f-45)（含 $Z$ 的子群 $M$ 给出子群 $M/Z$）。
2. <a id="g-15-2"></a>对 $g\in G$：$gZ\in N_{G/Z}(H/Z)\iff(gZ)(H/Z)(gZ)^{-1}=H/Z\iff(gHg^{-1})/Z=H/Z\iff gHg^{-1}=H\iff g\in N_G(H)$。
    - 【依据】正规化子的定义（在 $G/Z$ 中与在 $G$ 中）；[F-45(iii)](#f-45)（$gHg^{-1}$ 含 $Z$，且 $(gZ)(H/Z)(gZ)^{-1}=(gHg^{-1})/Z$）；[F-45(ii)](#f-45)（两个含 $Z$ 的子群商相等当且仅当它们相等）。
3. <a id="g-15-3"></a>$N_G(H)/Z=\{gZ:g\in N_G(H)\}$，且 $gZ\in N_G(H)/Z\iff g\in N_G(H)$。
    - 【依据】[F-45(i)](#f-45)（$\pi^{-1}(N_G(H)/Z)=N_G(H)$，用到第 1 步的 $Z\le N_G(H)$）。
4. $N_{G/Z}(H/Z)=N_G(H)/Z$。
    - 【依据】第 2、3 步：$G/Z$ 的每个元素都形如 $gZ$，两边对同样的 $gZ$ 成立。

### <a id="g-16"></a>G-16 有限 $p$-群存在任意 $p^k$ 阶正规子群
<!-- gen:start -->
[↑ 索引](lemma-library.md#g-16)

<details><summary>被引用于 9 处</summary>

**索引**：[G-02 条目](lemma-library.md#g-02) · [G-66 条目](lemma-library.md#g-66)

**hw06 Diff**：[G-02 补丁](batches/hw06-diff.md#patch-g-02)

**hw06r Diff**：[G-66 卡](batches/hw06r-diff.md#g-66) · [G-66 卡 第 8 步](batches/hw06r-diff.md#g-66-8) · [G-66 卡 第 10 步](batches/hw06r-diff.md#g-66-10) · [专题 AA](batches/hw06r-diff.md#topic-aa) · [附录 (2)](batches/hw06r-diff.md#app-2)

**hw06r 逐步**：[(2) 第 8 步](batches/hw06r-stepwise.md#p-2-8)

</details>
<!-- gen:end -->

> v0.8.1 补写（依据外部审查：此前只有索引中的证明锚点，且锚点漏写 $k=0$ 的情形）。

**命题：** 设 $p$ 是素数，$\lvert G\rvert=p^n$（$n\ge0$）。则对每个 $0\le k\le n$，$G$ 有 $p^k$ 阶正规子群。

**证明：**（对 $n$ 归纳；$n=0$ 时只有 $k=0$，由第 1 步得到。）
1. $k=0$：$\{e\}$ 是 $G$ 的正规子群，阶为 $1=p^0$。
    - 【依据】正规子群的定义（$g\{e\}g^{-1}=\{e\}$）。
2. <a id="g-16-2"></a>下设 $1\le k\le n$，于是 $n\ge1$；归纳假设：每个 $p^{n-1}$ 阶群对一切 $0\le k'\le n-1$ 都有 $p^{k'}$ 阶正规子群。由 [G-13](#g-13)，$Z(G)\neq\{e\}$。
    - 【依据】[G-13](#g-13)（$\lvert G\rvert=p^n$，$n\ge1$ ⇒ $Z(G)\neq\{e\}$）。
3. <a id="g-16-3"></a>取 $z\in Z(G)$，$z\neq e$。$\operatorname{ord}z=p^j$，$j\ge1$；令 $x=z^{p^{j-1}}$，则 $\operatorname{ord}x=p$。
    - 【依据】[F-01(iii)](#f-01)（$\operatorname{ord}z$ 整除 $p^n$）；算术基本定理（$p^n$ 的正因子只有 $p^j$）；$z\neq e$ 给出 $j\ge1$；[F-01(i)](#f-01)（$x^p=z^{p^j}=e$，所以 $\operatorname{ord}x\mid p$；$x\neq e$，因为 $0<p^{j-1}<p^j=\operatorname{ord}z$）。
4. <a id="g-16-4"></a>$N=\langle x\rangle$ 是 $p$ 阶子群，且 $N\subseteq Z(G)$，所以 $N\trianglelefteq G$。
    - 【依据】[F-01(ii)](#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；$x$ 与一切元素交换，所以 $x$ 的每个幂也与一切元素交换（指数律）；对 $g\in G$、$y\in N$ 有 $gyg^{-1}=y$，即 $gNg^{-1}=N$。
5. $\lvert G/N\rvert=p^{n-1}$，由归纳假设，$G/N$ 有 $p^{k-1}$ 阶正规子群 $\bar L$（$0\le k-1\le n-1$）。
    - 【依据】Lagrange；归纳假设。
6. <a id="g-16-6"></a>$\bar L=H/N$，其中 $H=\pi^{-1}(\bar L)$ 是含 $N$ 的子群；$H\trianglelefteq G$；$\lvert H\rvert=\lvert\bar L\rvert\,\lvert N\rvert=p^{k-1}\cdot p=p^k$。
    - 【依据】[F-45(ii)](#f-45)（$G/N$ 的子群都形如 $H/N$，$H\supseteq N$）；[F-45(iii)](#f-45)（$H/N\trianglelefteq G/N\Rightarrow H\trianglelefteq G$）；[F-45(iv)](#f-45)（$\lvert H/N\rvert=\lvert H\rvert/\lvert N\rvert$）。
