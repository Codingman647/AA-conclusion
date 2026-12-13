# 第七次作业 · 16 题逐步有据证明

> 每一步下面的【依据】说明这一步凭什么成立，被引用的内容都在括号里写出。
> 引用规则、基础事实 F-01~F-43 及其证明见 `foundations.md`（本批新增 F-37~F-43；§0 新增"环论"一项（第七次作业在第八次作业之后并入，所以编号接在 F-36 之后）：环、理想、商环、整环、除环、域、素理想与极大理想等定义，以及环的第一同构定理）。作为依据使用的库卡片的证明位置：本批新卡 G-50~G-58 与本批补丁见 `batches/hw07-diff.md`；其余卡片见各自所在的批次。
> 环论约定（`conventions.md` C.11）：环不要求含幺；环同态不要求 $f(1)=1$（要求时称为保幺）；零因子指非零元；"理想"指双边理想；素理想、极大理想都是真理想。
> 每题末尾的"参见"只指向引理库中的相关卡片，不作为推理依据。
> (S1)~(S7) 是补充题（经典题，非作业原题），专题分组见 `batches/hw07-diff.md` 开头。

---

## <a id="p-1"></a>(1)
**题：** 计算整数加法群 $(\mathbb Z,+)$ 的所有群同态构成的自同态环。

1. <a id="p-1-1"></a>$\operatorname{End}(\mathbb Z)$ 在逐点加法与复合下是含幺环，单位元为 $\mathrm{id}$。
    - 【依据】[F-42(i)](../foundations.md#f-42)（交换群的自同态环是含幺环）；$(\mathbb Z,+)$ 是交换群。
2. <a id="p-1-2"></a>对 $f\in\operatorname{End}(\mathbb Z)$ 与 $k\in\mathbb Z$，$f(k)=f(k\cdot1)=kf(1)$，所以 $f$ 由 $f(1)$ 决定。
    - 【依据】[F-26(i)](../foundations.md#f-26)（同态保持整数次幂；写成加法记号即 $f(k\cdot1)=kf(1)$）。
3. 对 $m\in\mathbb Z$，$\mu_m:k\mapsto mk$ 是 $(\mathbb Z,+)$ 的自同态，且 $\mu_m(1)=m$。
    - 【依据】$\mathbb Z$ 的分配律 $m(k+l)=mk+ml$。
4. $\Phi:\operatorname{End}(\mathbb Z)\to\mathbb Z$，$f\mapsto f(1)$ 是双射，逆映射为 $m\mapsto\mu_m$；所以 $\operatorname{End}(\mathbb Z)=\{\mu_m:m\in\mathbb Z\}$。
    - 【依据】第 2 步（$f=\mu_{f(1)}$，所以 $\Phi$ 单）；第 3 步（$\Phi$ 满）。
5. $\Phi(f+g)=f(1)+g(1)=\Phi(f)+\Phi(g)$；$\Phi(f\circ g)=f\big(g(1)\big)=g(1)f(1)=\Phi(f)\Phi(g)$；$\Phi(\mathrm{id})=1$。
    - 【依据】逐点加法的定义；第 2 步（取 $k=g(1)$）；$\mathbb Z$ 的乘法交换。
6. <a id="p-1-6"></a>所以 $\Phi$ 是保幺的环同构，$\operatorname{End}(\mathbb Z)\cong\mathbb Z$。特别地，$\operatorname{End}(\mathbb Z)$ 是交换环，并且是整环；它的单位群 $\operatorname{Aut}(\mathbb Z)=\{\mu_1,\mu_{-1}\}=\{\pm\mathrm{id}\}$。
    - 【依据】第 4、5 步；同构保持交换、整环（§0）；[F-42(ii)](../foundations.md#f-42)（单位恰为自同构）；[F-40(vii)](../foundations.md#f-40)（对 $\Phi$、$\Phi^{-1}$ 使用：保幺同态把单位映成单位）；§0（$\mathbb Z$ 的单位只有 $\pm1$）。

**结论：** $\operatorname{End}(\mathbb Z,+)=\{k\mapsto mk:m\in\mathbb Z\}$，且 $f\mapsto f(1)$ 是环同构 $\operatorname{End}(\mathbb Z)\cong\mathbb Z$。

∎ 参见 [G-50](hw07-diff.md#g-50)。

---

## <a id="p-2"></a>(2)
**题：** 设 $i,j,k$ 是三个抽象的数学符号。令 $\mathbb H=\{a_0+a_1i+a_2j+a_3k:a_0,a_1,a_2,a_3\in\mathbb R\}$。对任意的 $a=a_0+a_1i+a_2j+a_3k$，$b=b_0+b_1i+b_2j+b_3k\in\mathbb H$，定义 $a+b=(a_0+b_0)+(a_1+b_1)i+(a_2+b_2)j+(a_3+b_3)k$，$a\cdot b=(a_0b_0-a_1b_1-a_2b_2-a_3b_3)+(a_0b_1+a_1b_0+a_2b_3-a_3b_2)i+(a_0b_2+a_2b_0+a_3b_1-a_1b_3)j+(a_0b_3+a_3b_0+a_1b_2-a_2b_1)k$。给出元素 $i,j,k$ 间的乘法运算表，并证明 $(\mathbb H,+,\cdot)$ 是一个非交换的除环，称为四元数除环。（注记：非交换的除环也称为"体"(skew-field)。四元数除环是爱尔兰数学家哈密尔顿于 1843 年发现的，是复数系的一种推广。）

记 $e_0=1,e_1=i,e_2=j,e_3=k$；实数 $c$ 等同于 $c+0i+0j+0k$。

**乘法表**（第 $x$ 行第 $y$ 列为 $xy$）

| $\cdot$ | $1$ | $i$ | $j$ | $k$ |
|---|---|---|---|---|
| $1$ | $1$ | $i$ | $j$ | $k$ |
| $i$ | $i$ | $-1$ | $k$ | $-j$ |
| $j$ | $j$ | $-k$ | $-1$ | $i$ |
| $k$ | $k$ | $j$ | $-i$ | $-1$ |

1. 上表成立，即 $i^2=j^2=k^2=-1$，$ij=k=-ji$，$jk=i=-kj$，$ki=j=-ik$，且 $1$ 与 $i,j,k$ 相乘不变。
    - 【依据】直接计算：把 $a,b$ 取为基元代入乘法公式。例如 $a=i$、$b=j$（$a_1=b_2=1$，其余为 0）：实部 $0$，$i$ 的系数 $a_2b_3-a_3b_2=0$，$j$ 的系数 $a_3b_1-a_1b_3=0$，$k$ 的系数 $a_1b_2-a_2b_1=1$，所以 $ij=k$；交换 $a,b$ 后 $k$ 的系数为 $-1$，所以 $ji=-k$；$a=b=i$ 时实部为 $-a_1b_1=-1$，其余为 0，所以 $i^2=-1$。其余各项同样计算。

**环公理**

2. $(\mathbb H,+)$ 是交换群：加法逐分量进行，$a\mapsto(a_0,a_1,a_2,a_3)$ 是 $(\mathbb H,+)$ 到 $(\mathbb R^4,+)$ 的同构；零元为 $0$，$-a=-a_0-a_1i-a_2j-a_3k$。
    - 【依据】加法的定义；$(\mathbb R,+)$ 是交换群（§0），外直积逐分量运算。
3. 乘法是实双线性的：对 $a=\sum_sa_se_s$、$b=\sum_tb_te_t$ 有 $ab=\sum_{s,t}a_sb_t\,(e_se_t)$，其中 $e_se_t$ 取第 1 步表中的值。
    - 【依据】直接计算：把右边按表展开，合并 $1,i,j,k$ 的系数，恰为题设的四个分量。例如实部来自 $e_0e_0=1$ 与 $e_1e_1=e_2e_2=e_3e_3=-1$，得 $a_0b_0-a_1b_1-a_2b_2-a_3b_3$；$k$ 的系数来自 $e_0e_3=e_3e_0=k$、$e_1e_2=k$、$e_2e_1=-k$，得 $a_0b_3+a_3b_0+a_1b_2-a_2b_1$。
4. 由第 3 步：左、右分配律成立；对实数 $c$，$ca=ac$ 就是 $a$ 的各分量乘以 $c$，且 $(ca)b=c(ab)=a(cb)$；$1$ 是乘法单位元。
    - 【依据】第 3 步的表达式对 $a$、$b$ 分别逐分量线性；直接计算（乘法公式中取 $a=c$ 或 $b=c$）；表的第一行、第一列。
5. 记 $Q=\{\pm1,\pm i,\pm j,\pm k\}\subseteq\mathbb H$。$Q$ 对乘法封闭，且对 $\varepsilon,\delta\in\{\pm1\}$、$x,y\in\{1,i,j,k\}$ 有 $(\varepsilon x)(\delta y)=\varepsilon\delta\,(xy)$；$Q$ 中的乘法满足 $-1$ 与一切元素交换、$(-1)^2=1$、$i^2=j^2=k^2=-1$、$ij=k=-ji$、$jk=i=-kj$、$ki=j=-ik$。
    - 【依据】第 1 步；第 4 步（实数 $\pm1$ 可以提出）。
6. 这些关系就是 §0 中 $Q_8$ 的定义关系，而且它们确定了 $Q$ 中全部 64 个乘积；在群 $Q_8$ 中，这 64 个乘积由同样的公式 $(\varepsilon x)(\delta y)=\varepsilon\delta\,(xy)$ 给出。所以 $\mathbb H$ 的乘法限制在 $Q$ 上与 $Q_8$ 的乘法相同，从而满足结合律：对一切 $s,t,u$ 有 $(e_se_t)e_u=e_s(e_te_u)$。
    - 【依据】§0（$Q_8$ 的定义：它是群，$-1$ 与一切元素交换，所以 $(\varepsilon x)(\delta y)=\varepsilon\delta(xy)$）；群的结合律；第 5 步。
7. 对一切 $a,b,c\in\mathbb H$，$(ab)c=a(bc)$。
    - 【依据】第 3 步用两次，并用第 4 步把实系数提出：$(ab)c=\sum_{s,t,u}a_sb_tc_u\,(e_se_t)e_u$，$a(bc)=\sum_{s,t,u}a_sb_tc_u\,e_s(e_te_u)$；第 6 步。
8. 所以 $(\mathbb H,+,\cdot)$ 是含幺环，且 $1\neq0$。
    - 【依据】第 2、4、7 步；环的定义。

**非交换**

9. $ij=k$，$ji=-k$，而 $k\neq-k$（$k$ 的系数 $1\neq-1$），所以 $ij\neq ji$，$\mathbb H$ 不是交换环。
    - 【依据】第 1 步；两个四元数相等当且仅当四个分量分别相等。

**除环**

10. 对 $a=a_0+a_1i+a_2j+a_3k$，令 $\bar a=a_0-a_1i-a_2j-a_3k$，$N(a)=a_0^2+a_1^2+a_2^2+a_3^2\in\mathbb R$。则 $a\bar a=\bar aa=N(a)$。
    - 【依据】直接计算（乘法公式中取 $b=\bar a$）：实部为 $a_0^2+a_1^2+a_2^2+a_3^2$；$i$ 的系数为 $-a_0a_1+a_1a_0-a_2a_3+a_3a_2=0$，$j$、$k$ 的系数同样为 0。$\bar aa$ 同理。
11. 若 $a\neq0$，则 $N(a)>0$。令 $a'=N(a)^{-1}\bar a$，则 $aa'=N(a)^{-1}(a\bar a)=1$，$a'a=N(a)^{-1}(\bar aa)=1$。所以 $a$ 是单位，$a^{-1}=\bar a/N(a)$。
    - 【依据】实数的平方和为 0 当且仅当各项为 0；第 4 步（实数可以提出）；第 10 步。
12. $\mathbb H$ 是含幺环、$1\neq0$、每个非零元都是单位，所以是除环；由第 9 步，它是非交换的除环（不是域）。
    - 【依据】第 8、9、11 步；除环的定义。

另证（环公理）：$a\mapsto\begin{pmatrix}a_0+a_1\mathrm i&a_2+a_3\mathrm i\\-a_2+a_3\mathrm i&a_0-a_1\mathrm i\end{pmatrix}$ 把 $\mathbb H$ 单射地映入 $M_2(\mathbb C)$，并把加法、乘法变成矩阵的加法、乘法；这一点的证明不用 $\mathbb H$ 的结合律（[补充题 S2](#p-s2) 第 7–11 步）。于是结合律、分配律从矩阵环继承。

∎ 参见 [G-52](hw07-diff.md#g-52)、[G-51](hw07-diff.md#g-51)。

---

## <a id="p-3"></a>(3)
**题：** 证明：集合 $R:=\Big\{\begin{pmatrix}a&b\\-b&a\end{pmatrix}:a,b\in\mathbb R\Big\}$ 在矩阵的加法和乘法运算下构成环，并证明它与复数环 $\mathbb C$ 环同构。

记 $M(a,b)=\begin{pmatrix}a&b\\-b&a\end{pmatrix}$。

1. $R\subseteq M_2(\mathbb R)$ 非空：$M(0,0)=0$，$M(1,0)=I_2$。
    - 【依据】$R$ 的定义。
2. $M(a,b)-M(c,d)=M(a-c,\ b-d)\in R$。
    - 【依据】直接计算（矩阵逐元素相减；$-b+d=-(b-d)$）。
3. $M(a,b)M(c,d)=M(ac-bd,\ ad+bc)\in R$。
    - 【依据】直接计算（矩阵乘法）：$(1,1)$ 元 $ac-bd$，$(1,2)$ 元 $ad+bc$，$(2,1)$ 元 $-bc-ad$，$(2,2)$ 元 $-bd+ac$。
4. $R$ 是 $M_2(\mathbb R)$ 的子环，因而在矩阵的加法和乘法下构成环；它含单位元 $I_2$；交换 $(a,b)$ 与 $(c,d)$ 时第 3 步的结果不变，所以 $R$ 是交换环。
    - 【依据】第 1–3 步；子环判别法；$M_2(\mathbb R)$ 是环（§0 线性代数）。
5. 令 $\varphi:\mathbb C\to R$，$a+bi\mapsto M(a,b)$（$a,b\in\mathbb R$）。$\varphi$ 是双射：复数 $a+bi$ 的实部、虚部唯一确定，矩阵 $M(a,b)$ 的第一行确定 $a,b$；每个 $M(a,b)$ 都是 $\varphi(a+bi)$。
    - 【依据】复数的表示唯一（§0 数系与复数）；矩阵相等即对应元素相等；$R$ 的定义。
6. $\varphi(z+w)=\varphi(z)+\varphi(w)$；对 $z=a+bi$、$w=c+di$，$zw=(ac-bd)+(ad+bc)i$，所以 $\varphi(zw)=M(ac-bd,ad+bc)=\varphi(z)\varphi(w)$；$\varphi(1)=I_2$。
    - 【依据】直接计算（$i^2=-1$）；第 3 步。
7. $\varphi$ 是保幺的环同构，$\mathbb C\cong R$。特别地，$R$ 是域；在这个同构下 $\lvert z\rvert^2=a^2+b^2=\det\varphi(z)$，$\varphi(\bar z)=\varphi(z)^{T}$。
    - 【依据】第 5、6 步；同构保持域的性质（§0）；直接计算。

∎ 参见 [G-51](hw07-diff.md#g-51)。

---

## <a id="p-4"></a>(4)
**题：** (a) 证明：环 $R$ 的任意多个理想的交仍是 $R$ 的理想。(b) 设 $I,J$ 是环 $R$ 的理想，则 $I\cup J$ 是 $R$ 的理想当且仅当 $I\subseteq J$ 或者 $J\subseteq I$。(c) 设 $I_1\subseteq I_2\subseteq\cdots\subseteq I_n\subseteq\cdots$ 是环 $R$ 中一列理想。证明：它们的并 $\bigcup_{k=1}^\infty I_k$ 也是环 $R$ 的理想。

**(a)** 设 $\{I_\lambda\}_{\lambda\in\Lambda}$（$\Lambda\neq\varnothing$）是 $R$ 的一族理想，$I=\bigcap_\lambda I_\lambda$。

1. $0\in I$。
    - 【依据】每个 $I_\lambda$ 是加法子群，含 0。
2. 若 $x,y\in I$，则对每个 $\lambda$ 有 $x-y\in I_\lambda$，所以 $x-y\in I$。
    - 【依据】$I_\lambda$ 对减法封闭；交的定义。
3. 若 $x\in I$，$r\in R$，则对每个 $\lambda$ 有 $rx,xr\in I_\lambda$，所以 $rx,xr\in I$。
    - 【依据】$I_\lambda$ 是理想；交的定义。
4. $I$ 是 $R$ 的理想。（同样的论证对左理想、右理想也成立。）
    - 【依据】第 1–3 步；理想判别法。

**(b)**

5. （⇐）若 $I\subseteq J$，则 $I\cup J=J$ 是理想；$J\subseteq I$ 时同理。
    - 【依据】集合运算。
6. （⇒）设 $I\cup J$ 是理想，但 $I\not\subseteq J$ 且 $J\not\subseteq I$。取 $x\in I\setminus J$，$y\in J\setminus I$，则 $x+y\in I\cup J$。
    - 【依据】理想对加法封闭。
7. <a id="p-4-7"></a>若 $x+y\in I$，则 $y=(x+y)-x\in I$；若 $x+y\in J$，则 $x=(x+y)-y\in J$。两者都与 $x,y$ 的取法矛盾，所以 $I\subseteq J$ 或 $J\subseteq I$。
    - 【依据】$I$、$J$ 对减法封闭；第 6 步。这正是 [G-30](hw02-diff.md#patch-g-30) 的 v0.5 补丁（$H\cup K$ 是子群 $\iff$ 一个包含另一个）用于加法群 $(R,+)$。

**(c)** 设 $U=\bigcup_{k\ge1}I_k$。

8. $0\in I_1\subseteq U$。
    - 【依据】$I_1$ 是加法子群。
9. 若 $x,y\in U$，设 $x\in I_a$、$y\in I_b$，令 $c=\max(a,b)$，则 $x,y\in I_c$，所以 $x-y\in I_c\subseteq U$。
    - 【依据】$I_a\subseteq I_c$、$I_b\subseteq I_c$（理想升链）；$I_c$ 对减法封闭。
10. 若 $x\in I_a$，$r\in R$，则 $rx,xr\in I_a\subseteq U$。
    - 【依据】$I_a$ 是理想。
11. $U$ 是 $R$ 的理想。
    - 【依据】第 8–10 步；理想判别法。

第 9 步用到"链"：任意两个 $I_a,I_b$ 都含于同一个 $I_c$。没有这个条件时，并一般不是理想（见 (b)）。

∎ 参见 [G-53](hw07-diff.md#g-53)、[G-30](hw04-diff.md#g-30)。

---

## <a id="p-5"></a>(5)
**题：** 没有非平凡理想的环叫做单环。(a) 证明：实数环 $\mathbb R$ 是单环。(b) 证明：全矩阵环 $M_n(\mathbb R)$ 是单环。（提示：设 $A=(a_{ij})$，则 $E_{ii}AE_{jj}=a_{ij}E_{ij}$。可证明包含任一非零矩阵 $A$ 的理想就是整个 $M_n(\mathbb R)$。）

**(a)**

1. $\mathbb R$ 是交换含幺环，$1\neq0$，每个非零实数都有乘法逆元。
    - 【依据】§0（$\mathbb R$ 是域）。
2. <a id="p-5-2"></a>设 $I$ 是 $\mathbb R$ 的理想，$I\neq\{0\}$。取 $a\in I$，$a\neq0$，则 $a$ 是单位，所以 $I=\mathbb R$。
    - 【依据】第 1 步；[F-38(iii)](../foundations.md#f-38)（含单位的理想等于全环）。
3. $\mathbb R\neq\{0\}$，且 $\mathbb R$ 的理想只有 $\{0\}$ 与 $\mathbb R$，所以 $\mathbb R$ 是单环。
    - 【依据】第 2 步；单环的定义。

**(b)** 设 $\mathcal I$ 是 $M_n(\mathbb R)$ 的理想，$\mathcal I\neq\{0\}$；取 $A=(a_{st})\in\mathcal I$，$A\neq0$，并取 $(i,j)$ 使 $a_{ij}\neq0$。

4. 对任意 $p,q$：$E_{pi}AE_{jq}=a_{ij}E_{pq}$。特别地，$E_{ii}AE_{jj}=a_{ij}E_{ij}$（题中提示）。
    - 【依据】§0 线性代数（$A=\sum_{s,t}a_{st}E_{st}$，$(aE_{pi})(bE_{st})=\delta_{is}(ab)E_{pt}$）；分配律：$E_{pi}AE_{jq}=\sum_{s,t}a_{st}E_{pi}E_{st}E_{jq}$，只有 $s=i$、$t=j$ 的项非零。
5. 对一切 $p,q$，$a_{ij}E_{pq}\in\mathcal I$。
    - 【依据】第 4 步；$\mathcal I$ 是双边理想（左乘 $E_{pi}$、右乘 $E_{jq}$ 仍在 $\mathcal I$ 中）。
6. $E_{pq}=(a_{ij}^{-1}I_n)(a_{ij}E_{pq})\in\mathcal I$。
    - 【依据】$a_{ij}\neq0$ 在 $\mathbb R$ 中可逆；§0（标量矩阵 $(rI_n)A=(ra_{st})$）；$\mathcal I$ 是理想。
7. <a id="p-5-7"></a>$I_n=E_{11}+E_{22}+\cdots+E_{nn}\in\mathcal I$，所以 $\mathcal I=M_n(\mathbb R)$。
    - 【依据】第 6 步；$\mathcal I$ 对加法封闭；[F-38(iii)](../foundations.md#f-38)（$1\in\mathcal I\Rightarrow\mathcal I$ 为全环；$M_n(\mathbb R)$ 中 $I_n\neq0$）。
8. $M_n(\mathbb R)\neq\{0\}$，且它的理想只有 $\{0\}$ 与它本身，所以 $M_n(\mathbb R)$ 是单环。
    - 【依据】第 7 步；单环的定义。

∎ 参见 [G-54](hw07-diff.md#g-54)。

---

## <a id="p-6"></a>(6)
**题：** 求剩余类环 $(\mathbb Z_{12},+,\cdot)$ 到 $(\mathbb Z_{18},+,\cdot)$ 的所有环同态，并确定每个环同态的核。

1. <a id="p-6-1"></a>环同态 $f:\mathbb Z_{12}\to\mathbb Z_{18}$ 首先是加法群同态，所以 $f(k)=kb$（$b=f(1)$），且在 $\mathbb Z_{18}$ 中 $12b=0$，即 $18\mid12b$，等价于 $3\mid b$：$b\in\{0,3,6,9,12,15\}$。反之这 6 个 $b$ 都给出良定的加法群同态 $f_b(k)=kb$。
    - 【依据】[G-41(ii)(iii)](hw03-diff.md#g-41)（$\mathbb Z_m\to\mathbb Z_n$ 的同态为 $k\mapsto kb$，$mb=0$；$b$ 取遍 $\langle n/\gcd(m,n)\rangle$）；$\gcd(12,18)=6$，$18/6=3$。
2. <a id="p-6-2"></a>若 $f$ 是环同态，则 $b=f(1)=f(1\cdot1)=b^2$。
    - 【依据】[F-40(ii)](../foundations.md#f-40)（$f(1)$ 是幂等元）。
3. 在 $\mathbb Z_{18}$ 中：$0^2=0$，$3^2=9$，$6^2=0$，$9^2=9$，$12^2=0$，$15^2=9$。满足 $b^2=b$ 的只有 $b=0$ 与 $b=9$。
    - 【依据】直接计算（$36=2\cdot18$，$81=4\cdot18+9$，$144=8\cdot18$，$225=12\cdot18+9$）。
4. 反之 $b\in\{0,9\}$ 时 $f_b$ 是环同态：它保持加法；对 $k,l\in\mathbb Z_{12}$，$f_b(kl)=klb=klb^2=(kb)(lb)=f_b(k)f_b(l)$。
    - 【依据】第 1 步（$f_b$ 良定，$f_b(kl)$ 可以用 $kl$ 的任一整数代表计算）；$b^2=b$；$\mathbb Z_{18}$ 交换。
5. 所以恰有 2 个环同态：零同态 $f_0$（$\ker f_0=\mathbb Z_{12}$，像为 $\{0\}$）；$f_9:k\mapsto9k$（$\ker f_9=\{k:18\mid9k\}=\{k:2\mid k\}=\{0,2,4,6,8,10\}=\langle2\rangle$，像为 $\{0,9\}$）。
    - 【依据】第 2–4 步；$18\mid9k\iff2\mid k$。
6. <a id="p-6-6"></a>这两个同态都不保幺：$f_0(1)=0$，$f_9(1)=9\neq1$。事实上不存在保幺的环同态 $\mathbb Z_{12}\to\mathbb Z_{18}$：否则 $0=f(12\cdot1)=12f(1)=12\neq0$。
    - 【依据】[F-40(i)](../foundations.md#f-40)（$f(ma)=mf(a)$）；$\mathbb Z_{18}$ 中 $12\neq0$。
7. 检验：$\lvert\ker f_9\rvert\cdot\lvert\operatorname{im}f_9\rvert=6\cdot2=12=\lvert\mathbb Z_{12}\rvert$；$\operatorname{im}f_9=\{0,9\}$ 是以 $9$ 为单位元的环（$9\cdot9=9$，$9+9=0$），$\mathbb Z_{12}/\langle2\rangle\cong\{0,9\}\cong\mathbb Z_2$。
    - 【依据】环的第一同构定理（对 $f_9:\mathbb Z_{12}\to\operatorname{im}f_9$）；Lagrange（加法群）；直接计算。

∎ 参见 [G-55](hw07-diff.md#g-55)、[G-41](hw03-diff.md#g-41)。

---

## <a id="p-7"></a>(7)
**题：** 设 $f:R\to S$ 为（含幺交换）环的满同态，记 $\operatorname{Ker}(f)$ 为 $f$ 的核。如果 $J$ 是 $R$ 中包含 $\operatorname{Ker}(f)$ 的理想，证明：(a) 若 $J$ 是 $R$ 的主理想，则 $f(J)$ 是 $S$ 的主理想。(b) $J$ 是 $R$ 的素理想当且仅当 $f(J)$ 是 $S$ 的素理想。(c) $J$ 是 $R$ 的极大理想当且仅当 $f(J)$ 是 $S$ 的极大理想。你能给出 (a) 的逆命题的一个反例吗？

记 $K=\ker f$，$K\subseteq J$。

**准备**

1. <a id="p-7-1"></a>$f(1)=1$。
    - 【依据】[F-40(ii)](../foundations.md#f-40)（满同态保幺）。
2. <a id="p-7-2"></a>$f(J)$ 是 $S$ 的理想，且 $f^{-1}\big(f(J)\big)=J$。
    - 【依据】[F-40(iv)](../foundations.md#f-40)（满同态下理想的像是理想）；[F-40(v)](../foundations.md#f-40)（$K\subseteq J\Rightarrow f^{-1}(f(J))=J$）。
3. $J=R\iff f(J)=S$。
    - 【依据】⇒：$f(R)=S$（$f$ 满）；⇐：由第 2 步，$J=f^{-1}\big(f(J)\big)=f^{-1}(S)=R$。
4. <a id="p-7-4"></a>对 $S$ 的理想 $L$：$f^{-1}(L)$ 是 $R$ 中含 $K$ 的理想，且 $f\big(f^{-1}(L)\big)=L$。
    - 【依据】[F-40(iii)](../foundations.md#f-40)；[F-40(vi)](../foundations.md#f-40)。

**(a)**

5. <a id="p-7-5"></a>设 $J=(a)=aR$。则 $f(J)=\{f(a)f(r):r\in R\}=f(a)f(R)=f(a)S=\big(f(a)\big)$，是 $S$ 的主理想。（这一步不需要 $K\subseteq J$。）
    - 【依据】[F-39(i)](../foundations.md#f-39)（$(a)=aR$）；$f$ 保持乘法；$f$ 满。

**(b)**

6. （⇒）设 $J$ 是素理想。由第 3 步，$f(J)\neq S$。设 $u,v\in S$，$uv\in f(J)$。取 $x,y\in R$ 使 $f(x)=u$，$f(y)=v$，则 $f(xy)=uv\in f(J)$，所以 $xy\in f^{-1}\big(f(J)\big)=J$，于是 $x\in J$ 或 $y\in J$，即 $u\in f(J)$ 或 $v\in f(J)$。所以 $f(J)$ 是素理想。
    - 【依据】第 2、3 步；$f$ 满；素理想的定义。
7. （⇐）设 $f(J)$ 是素理想。由第 3 步，$J\neq R$。若 $xy\in J$，则 $f(x)f(y)=f(xy)\in f(J)$，所以 $f(x)\in f(J)$ 或 $f(y)\in f(J)$，即 $x\in f^{-1}\big(f(J)\big)=J$ 或 $y\in J$。所以 $J$ 是素理想。
    - 【依据】第 2、3 步；素理想的定义。

**(c)**

8. （⇒）设 $J$ 是极大理想。由第 3 步，$f(J)\neq S$。设 $L$ 是 $S$ 的理想，$f(J)\subseteq L$。则 $J=f^{-1}\big(f(J)\big)\subseteq f^{-1}(L)$，而 $f^{-1}(L)$ 是理想，所以 $f^{-1}(L)=J$ 或 $R$，从而 $L=f\big(f^{-1}(L)\big)=f(J)$ 或 $S$。所以 $f(J)$ 是极大理想。
    - 【依据】第 2–4 步；极大理想的定义。
9. （⇐）设 $f(J)$ 是极大理想。由第 3 步，$J\neq R$。设 $J'$ 是 $R$ 的理想，$J\subseteq J'$。则 $K\subseteq J'$；$f(J')$ 是理想且 $f(J)\subseteq f(J')$，所以 $f(J')=f(J)$ 或 $S$，从而 $J'=f^{-1}\big(f(J')\big)=J$ 或 $R$。所以 $J$ 是极大理想。
    - 【依据】第 2、3 步（对 $J'$ 使用：$K\subseteq J'$，所以 $f^{-1}(f(J'))=J'$）；极大理想的定义。

**(a) 的逆命题的反例**（逆命题：若 $f(J)$ 是 $S$ 的主理想，则 $J$ 是 $R$ 的主理想）

10. <a id="p-7-10"></a>取 $R=\mathbb Z[x]$，$S=\mathbb Z$，$f=\varepsilon:p\mapsto p(0)$。它是满同态，$K=\ker\varepsilon=(x)$。
    - 【依据】[F-43(ii)](../foundations.md#f-43)。
11. <a id="p-7-11"></a>取 $J=(2,x)=\{2u+xv:u,v\in\mathbb Z[x]\}$，则 $K=(x)\subseteq J$，且 $f(J)=\{2u(0):u\in\mathbb Z[x]\}=2\mathbb Z=(2)$ 是主理想。
    - 【依据】[F-39(i)](../foundations.md#f-39)；$\varepsilon(2u+xv)=2u(0)$；$u$ 取常数多项式时 $u(0)$ 取遍 $\mathbb Z$。
12. <a id="p-7-12"></a>$J$ 不是主理想。设 $J=(g)$。由 $2\in(g)$，有 $2=gh$，所以 $g$ 是常数 $c\in\mathbb Z$，且 $c\mid2$；由 $x\in(g)$，有 $x=cq$，比较 $x$ 的系数得 $c\mid1$，所以 $c=\pm1$，从而 $1\in J$。但 $J$ 中元素的常数项 $2u(0)$ 都是偶数，矛盾。
    - 【依据】[F-43(i)](../foundations.md#f-43)（$\mathbb Z$ 是整环；乘积是非零常数时两个因子都是常数）；[F-39(ii)](../foundations.md#f-39)；第 11 步。
13. 所以 $J=(2,x)$ 包含 $\ker f$，$f(J)$ 是主理想而 $J$ 不是：(a) 的逆命题不成立。
    - 【依据】第 10–12 步。

∎ 参见 [G-56](hw07-diff.md#g-56)。

---

## <a id="p-8"></a>(8)
**题：** 求剩余类环 $\mathbb Z_{36}$ 的所有零因子、单位、素理想和极大理想。

**单位与零因子**

1. 若 $\gcd(a,36)=1$，则 $a$ 是 $\mathbb Z_{36}$ 的单位。
    - 【依据】Bézout（有整数 $u,v$ 使 $ua+36v=1$，于是在 $\mathbb Z_{36}$ 中 $ua=1$）；$\mathbb Z_{36}$ 交换。
2. 若 $a\neq0$ 且 $g=\gcd(a,36)>1$，则 $a\cdot\frac{36}g=\frac ag\cdot36=0$，而 $1\le\frac{36}g<36$，即 $\frac{36}g\neq0$，所以 $a$ 是零因子。
    - 【依据】直接计算；零因子的定义。
3. <a id="p-8-3"></a>单位不是零因子，所以非零元恰好分成两类：$\gcd(a,36)=1$ 的是单位而不是零因子，$\gcd(a,36)>1$ 的是零因子而不是单位。
    - 【依据】[F-38(ii)](../foundations.md#f-38)；第 1、2 步。
4. <a id="p-8-4"></a>$36=2^2\cdot3^2$，$\gcd(a,36)=1\iff2\nmid a$ 且 $3\nmid a$。所以单位为 $1,5,7,11,13,17,19,23,25,29,31,35$，共 $12=\varphi(36)$ 个；零因子为其余 23 个非零元：$2,3,4,6,8,9,10,12,14,15,16,18,20,21,22,24,26,27,28,30,32,33,34$。
    - 【依据】算术基本定理；第 3 步；[F-27(iii)](../foundations.md#f-27)（$\varphi(36)=2\cdot1\cdot3\cdot2=12$）；直接计数（$35-12=23$）。

**理想**

5. <a id="p-8-5"></a>$\mathbb Z_{36}$ 的理想恰为 $\langle d\rangle$，$d\in\{1,2,3,4,6,9,12,18,36\}$，共 9 个；对 $0\le a<36$ 有 $a\in\langle d\rangle\iff d\mid a$；$\langle d\rangle\subseteq\langle d'\rangle\iff d'\mid d$；$\lvert\langle d\rangle\rvert=36/d$。
    - 【依据】[F-41(iii)](../foundations.md#f-41)；[F-27(iii)](../foundations.md#f-27)（$\tau(36)=3\cdot3=9$）。

**素理想**

6. $\langle1\rangle=\mathbb Z_{36}$ 不是真理想，所以既不是素理想，也不是极大理想。
    - 【依据】素理想、极大理想的定义。
7. $p\in\{2,3\}$ 时 $\langle p\rangle$ 是素理想：$1\notin\langle p\rangle$，所以 $\langle p\rangle\neq\mathbb Z_{36}$；若 $ab\in\langle p\rangle$（$0\le a,b<36$），写 $ab=36q+r$（$0\le r<36$），则 $p\mid r$，又 $p\mid36$，所以 $p\mid ab$，从而 $p\mid a$ 或 $p\mid b$，即 $a\in\langle p\rangle$ 或 $b\in\langle p\rangle$。
    - 【依据】第 5 步；带余除法；Euclid 引理（$p$ 为素数）。
8. $d\in\{4,6,9,12,18,36\}$ 时 $\langle d\rangle$ 不是素理想：取 $d$ 的一个素因子 $p$，令 $t=d/p$，则 $1<t<d$，$1<p<d$。在 $\mathbb Z_{36}$ 中 $pt=d\in\langle d\rangle$（$d=36$ 时 $pt=0\in\langle36\rangle=\{0\}$），而 $d\nmid p$、$d\nmid t$，所以 $p,t\notin\langle d\rangle$。
    - 【依据】这些 $d$ 都是合数；第 5 步（$a\in\langle d\rangle\iff d\mid a$）。
9. 所以 $\mathbb Z_{36}$ 的素理想恰为 $\langle2\rangle=\{0,2,4,\dots,34\}$（18 个元素）与 $\langle3\rangle=\{0,3,6,\dots,33\}$（12 个元素）。
    - 【依据】第 5–8 步。

**极大理想**

10. $\langle p\rangle$（$p=2,3$）是极大理想：若理想 $\langle d'\rangle\supseteq\langle p\rangle$，则 $d'\mid p$，$d'=1$ 或 $p$，即 $\langle d'\rangle=\mathbb Z_{36}$ 或 $\langle p\rangle$；而 $\langle p\rangle\neq\mathbb Z_{36}$。
    - 【依据】第 5、7 步；$p$ 是素数。
11. 其余真理想 $\langle d\rangle$（$d\in\{4,6,9,12,18,36\}$）不是极大理想：取 $d$ 的素因子 $p$，则 $\langle d\rangle\subsetneq\langle p\rangle\subsetneq\mathbb Z_{36}$。
    - 【依据】第 5 步（$p\mid d\Rightarrow\langle d\rangle\subseteq\langle p\rangle$；$d\nmid p\Rightarrow\langle p\rangle\not\subseteq\langle d\rangle$）；第 7 步。
12. 所以 $\mathbb Z_{36}$ 的极大理想也恰为 $\langle2\rangle$ 与 $\langle3\rangle$。
    - 【依据】第 6、10、11 步。

另证（素理想、极大理想）：$\pi:\mathbb Z\to\mathbb Z_{36}$ 是满同态，核为 $36\mathbb Z$。由[题 (7)(b)(c)](#p-7)，$\mathbb Z_{36}$ 的素（极大）理想恰为 $\pi(P)$，$P$ 取遍 $\mathbb Z$ 中含 $36\mathbb Z$ 的素（极大）理想，即 $2\mathbb Z$、$3\mathbb Z$（[补充题 S6](#p-s6)(b)），它们的像为 $\langle2\rangle$、$\langle3\rangle$。

∎ 参见 [G-57](hw07-diff.md#g-57)、[G-56](hw07-diff.md#g-56)。

---

## <a id="p-9"></a>(9)
**题：** 设 $R$ 是含幺交换环，证明：若 $R$ 是有限环，则 $R$ 中非零元要么是单位，要么是零因子。

1. <a id="p-9-1"></a>若 $R=\{0\}$，$R$ 没有非零元，命题自然成立。以下设 $R\neq\{0\}$，即 $1\neq0$。
    - 【依据】[F-37(v)](../foundations.md#f-37)。
2. 设 $a\in R$，$a\neq0$，令 $\lambda_a:R\to R$，$x\mapsto ax$。
    - 【依据】定义。
3. 情形 A：$\lambda_a$ 是单射。$R$ 有限，所以 $\lambda_a$ 也是满射，有 $b$ 使 $ab=1$；$R$ 交换，所以 $ba=1$，$a$ 是单位。
    - 【依据】有限集到自身的单射是满射；交换律；单位的定义。
4. <a id="p-9-4"></a>情形 B：$\lambda_a$ 不是单射。有 $x\neq y$ 使 $ax=ay$，于是 $a(x-y)=0$ 且 $x-y\neq0$，所以 $a$ 是零因子。
    - 【依据】[F-37(iii)](../foundations.md#f-37)；零因子的定义。
5. <a id="p-9-5"></a>两种情形必居其一，所以非零元要么是单位、要么是零因子；单位不是零因子，所以两者恰居其一。
    - 【依据】第 3、4 步；[F-38(ii)](../foundations.md#f-38)。
6. 有限性不能去掉：在 $\mathbb Z$ 中，$2$ 既不是单位（$2b=1$ 没有整数解），也不是零因子（$\mathbb Z$ 是整环）。
    - 【依据】§0（$\mathbb Z$ 是整环，单位只有 $\pm1$）。

∎ 参见 [G-58](hw07-diff.md#g-58)。

---

## <a id="p-s1"></a>(S1)
**题：** (a) 证明 $\operatorname{End}(\mathbb Z_n)\cong\mathbb Z_n$（环同构），并由此说明 $\operatorname{End}(\mathbb Z_n)$ 的单位群为 $\operatorname{Aut}(\mathbb Z_n)\cong U(n)$。(b) 证明 $\operatorname{End}(\mathbb Z\oplus\mathbb Z)\cong M_2(\mathbb Z)$（环同构），从而自同态环可以不交换。

**(a)**

1. <a id="p-s1-1"></a>$\operatorname{End}(\mathbb Z_n)$ 是含幺环。
    - 【依据】[F-42(i)](../foundations.md#f-42)。
2. <a id="p-s1-2"></a>每个 $f\in\operatorname{End}(\mathbb Z_n)$ 满足 $f(k)=kf(1)$；反之对每个 $b\in\mathbb Z_n$，$\mu_b:k\mapsto kb$ 是良定的自同态。
    - 【依据】[F-26(i)](../foundations.md#f-26)；[G-41(ii)](hw03-diff.md#g-41)（$\mathbb Z_n\to G$ 的同态与满足 $nx=0$ 的 $x$ 一一对应；在 $\mathbb Z_n$ 中 $nb=0$ 对一切 $b$ 成立）。
3. <a id="p-s1-3"></a>$\Phi:f\mapsto f(1)$ 是 $\operatorname{End}(\mathbb Z_n)\to\mathbb Z_n$ 的双射；$\Phi(f+g)=\Phi(f)+\Phi(g)$；$\Phi(f\circ g)=f\big(g(1)\big)=g(1)f(1)=\Phi(f)\Phi(g)$；$\Phi(\mathrm{id})=1$。所以 $\Phi$ 是保幺的环同构。
    - 【依据】第 2 步（取 $k=g(1)$；$\mathbb Z_n$ 中 $b$ 的 $c$ 倍就是乘积 $c\cdot b$，见 [F-41](../foundations.md#f-41) 第 4 步）；$\mathbb Z_n$ 交换。
4. <a id="p-s1-4"></a>设 $n\ge2$（$n=1$ 时 $\mathbb Z_1$ 是零环，按 C.11 不讨论单位，而 $\operatorname{Aut}(\mathbb Z_1)$ 平凡）。环同构把单位一一映成单位，所以 $\Phi$ 限制为单位群的同构 $U\big(\operatorname{End}(\mathbb Z_n)\big)=\operatorname{Aut}(\mathbb Z_n)\cong U(\mathbb Z_n)=\{a:\gcd(a,n)=1\}=U(n)$。
    - 【依据】[F-42(ii)](../foundations.md#f-42)；[F-40(vii)](../foundations.md#f-40)（对 $\Phi$、$\Phi^{-1}$ 使用）；$\Phi$ 保持乘法；[补充题 S7](#p-s7)(c)（$a$ 是单位 $\iff\gcd(a,n)=1$），也见 [G-41(iv)](hw03-diff.md#g-41)。

**(b)** 把 $\mathbb Z\oplus\mathbb Z$ 的元素写成列向量，$e_1=(1,0)^T$，$e_2=(0,1)^T$。

5. <a id="p-s1-5"></a>对 $f\in\operatorname{End}(\mathbb Z^2)$，令 $M(f)$ 是以 $f(e_1)$、$f(e_2)$ 为两列的整数矩阵，则对一切 $v$ 有 $f(v)=M(f)v$。
    - 【依据】$v=xe_1+ye_2$，$f(v)=xf(e_1)+yf(e_2)$（[F-26(i)](../foundations.md#f-26)，$f$ 是加法同态）；矩阵乘向量的定义。
6. 反之每个 $M\in M_2(\mathbb Z)$ 给出自同态 $v\mapsto Mv$，它在 $e_1,e_2$ 上的值是 $M$ 的两列。所以 $f\mapsto M(f)$ 是双射。
    - 【依据】§0 线性代数（$v\mapsto Mv$ 是加法自同态）；第 5 步。
7. $M(f+g)=M(f)+M(g)$；$(f\circ g)(v)=M(f)\big(M(g)v\big)=\big(M(f)M(g)\big)v$，所以 $M(f\circ g)=M(f)M(g)$；$M(\mathrm{id})=I_2$。所以 $\operatorname{End}(\mathbb Z\oplus\mathbb Z)\cong M_2(\mathbb Z)$。
    - 【依据】第 5、6 步（矩阵由它在 $e_1,e_2$ 上的值决定）；矩阵乘法的结合律。
8. $M_2(\mathbb Z)$ 不交换：$E_{12}E_{21}=E_{11}\neq E_{22}=E_{21}E_{12}$。所以 $\operatorname{End}(\mathbb Z\oplus\mathbb Z)$ 不交换。
    - 【依据】§0（矩阵单位的乘法）；同构保持交换性。

∎ 参见 [G-50](hw07-diff.md#g-50)。

---

## <a id="p-s2"></a>(S2)
**题：** 对 $a=a_0+a_1i+a_2j+a_3k\in\mathbb H$，令 $\bar a=a_0-a_1i-a_2j-a_3k$，$N(a)=a_0^2+a_1^2+a_2^2+a_3^2$。证明：(a) $a\bar a=\bar aa=N(a)$，$\overline{ab}=\bar b\bar a$，$N(ab)=N(a)N(b)$，并由此写出 Euler 四平方恒等式；(b) 映射 $\phi:a\mapsto\begin{pmatrix}a_0+a_1\mathrm i&a_2+a_3\mathrm i\\-a_2+a_3\mathrm i&a_0-a_1\mathrm i\end{pmatrix}$（$\mathrm i$ 为复数单位）是 $\mathbb H$ 到 $M_2(\mathbb C)$ 的单的环同态，且 $N(a)=\det\phi(a)$；(c) 方程 $x^2=-1$ 在 $\mathbb H$ 中的解恰为 $b_1i+b_2j+b_3k$（$b_1^2+b_2^2+b_3^2=1$），因而有无穷多个。

**(a)**

1. $a\bar a=\bar aa=N(a)$。
    - 【依据】[题 (2)](#p-2) 第 10 步。
2. 共轭 $a\mapsto\bar a$ 保持加法，且对实数 $c$ 有 $\overline{ca}=c\bar a$。
    - 【依据】直接计算（逐分量）。
3. <a id="p-s2-3"></a>对基元 $x,y\in\{1,i,j,k\}$ 有 $\overline{xy}=\bar y\bar x$：$x$ 或 $y$ 为 1 时显然；$x=y\neq1$ 时 $\overline{x^2}=\overline{-1}=-1=(-x)(-x)$；$x\neq y$ 都不为 1 时，由乘法表 $xy=\pm w$（$w$ 是第三个基元）且 $yx=-xy$，所以 $\overline{xy}=-xy=yx=(-y)(-x)=\bar y\bar x$。
    - 【依据】[题 (2)](#p-2) 第 1 步的乘法表；[F-37(ii)](../foundations.md#f-37)（$(-y)(-x)=yx$）。
4. 对一切 $a,b$，$\overline{ab}=\sum_{s,t}a_sb_t\overline{e_se_t}=\sum_{s,t}a_sb_t\,\bar e_t\bar e_s=\bar b\bar a$。
    - 【依据】[题 (2)](#p-2) 第 3、4 步（双线性，实数可以提出）；第 2、3 步。
5. $N(ab)=(ab)\overline{ab}=a\,(b\bar b)\,\bar a=a\,N(b)\,\bar a=N(b)\,(a\bar a)=N(a)N(b)$。
    - 【依据】第 1、4 步；结合律（[题 (2)](#p-2) 第 7 步）；实数与一切四元数交换且可以提出（[题 (2)](#p-2) 第 4 步）。
6. 第 5 步按分量写出，就是 Euler 四平方恒等式：$(a_0^2+a_1^2+a_2^2+a_3^2)(b_0^2+b_1^2+b_2^2+b_3^2)=(a_0b_0-a_1b_1-a_2b_2-a_3b_3)^2+(a_0b_1+a_1b_0+a_2b_3-a_3b_2)^2+(a_0b_2+a_2b_0+a_3b_1-a_1b_3)^2+(a_0b_3+a_3b_0+a_1b_2-a_2b_1)^2$。
    - 【依据】第 5 步；$N$ 的定义；$ab$ 的分量由[题 (2)](#p-2) 的乘法公式给出。

**(b)** 记 $\phi(a)=\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}$，$z=a_0+a_1\mathrm i$，$w=a_2+a_3\mathrm i\in\mathbb C$。

7. $\phi$ 保持加法，对实数 $c$ 有 $\phi(ca)=c\phi(a)$，且 $\phi$ 是单射（由 $z,w$ 可读出 $a_0,a_1,a_2,a_3$）。
    - 【依据】直接计算；复数的实部、虚部唯一（§0）。
8. $\phi(1)=I_2$，$\phi(i)=\begin{pmatrix}\mathrm i&0\\0&-\mathrm i\end{pmatrix}$，$\phi(j)=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$，$\phi(k)=\begin{pmatrix}0&\mathrm i\\\mathrm i&0\end{pmatrix}$。它们满足与 $1,i,j,k$ 相同的乘法表：$\phi(i)^2=\phi(j)^2=\phi(k)^2=-I_2$，$\phi(i)\phi(j)=\phi(k)=-\phi(j)\phi(i)$，$\phi(j)\phi(k)=\phi(i)=-\phi(k)\phi(j)$，$\phi(k)\phi(i)=\phi(j)=-\phi(i)\phi(k)$。所以对一切 $s,t$ 有 $\phi(e_se_t)=\phi(e_s)\phi(e_t)$。
    - 【依据】直接计算（$2\times2$ 矩阵乘法，$\mathrm i^2=-1$）；[题 (2)](#p-2) 第 1 步；第 7 步（$\phi(-e_w)=-\phi(e_w)$）。
9. 对一切 $a,b\in\mathbb H$，$\phi(ab)=\phi(a)\phi(b)$。
    - 【依据】[题 (2)](#p-2) 第 3 步（$ab=\sum_{s,t}a_sb_te_se_t$）；第 7 步（$\phi$ 实线性）；矩阵乘法的分配律与实数可以提出：$\phi(a)\phi(b)=\sum_{s,t}a_sb_t\phi(e_s)\phi(e_t)$；第 8 步。
10. 所以 $\phi$ 是单的环同态，$\mathbb H\cong\phi(\mathbb H)=\Big\{\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}:z,w\in\mathbb C\Big\}$；且 $\det\phi(a)=z\bar z+w\bar w=\lvert z\rvert^2+\lvert w\rvert^2=N(a)$。
    - 【依据】第 7–9 步；[题 (2)](#p-2) 第 8 步（$\mathbb H$ 是环）；§0（$z\bar z=\lvert z\rvert^2$）；直接计算。
11. 第 7–9 步没有用到 $\mathbb H$ 的结合律。$\phi(\mathbb H)$ 对减法、乘法封闭，是 $M_2(\mathbb C)$ 的子环；$\phi$ 是保持运算的单射，所以 $\mathbb H$ 的结合律、分配律可以从矩阵环搬回来，例如 $\phi\big((ab)c\big)=\phi(a)\phi(b)\phi(c)=\phi\big(a(bc)\big)$，由单射得 $(ab)c=a(bc)$。这是[题 (2)](#p-2) 中环公理的另证；同样，$N(ab)=\det\big(\phi(a)\phi(b)\big)=N(a)N(b)$ 是 (a) 的另证。
    - 【依据】第 7–10 步；子环判别法；矩阵乘法的结合律；行列式乘法性（§0）。

**(c)**

12. 写 $x=x_0+x_1i+x_2j+x_3k$，则 $x^2=(x_0^2-x_1^2-x_2^2-x_3^2)+2x_0x_1i+2x_0x_2j+2x_0x_3k$。
    - 【依据】直接计算（乘法公式中取 $a=b=x$：$i$ 的系数为 $x_0x_1+x_1x_0+x_2x_3-x_3x_2=2x_0x_1$，$j$、$k$ 同理）。
13. $x^2=-1\iff x_0x_1=x_0x_2=x_0x_3=0$ 且 $x_0^2-(x_1^2+x_2^2+x_3^2)=-1$。
    - 【依据】第 12 步；四元数相等即各分量相等。
14. 若 $x_0\neq0$，则 $x_1=x_2=x_3=0$，$x_0^2=-1$，与 $x_0$ 是实数矛盾。所以 $x_0=0$，$x_1^2+x_2^2+x_3^2=1$；反之这样的 $x$ 都满足 $x^2=-1$。
    - 【依据】第 13 步；实数的平方非负。
15. 这样的 $x$ 有无穷多个，例如 $x_\theta=\cos\theta\,i+\sin\theta\,j$（$0\le\theta<2\pi$）两两不同。所以二次方程 $x^2+1=0$ 在 $\mathbb H$ 中有无穷多个根。
    - 【依据】第 14 步（$\cos^2\theta+\sin^2\theta=1$）；不同的 $\theta\in[0,2\pi)$ 给出不同的 $e^{\mathrm i\theta}=\cos\theta+\mathrm i\sin\theta$（§0：$e^{\mathrm i\theta}=1\iff\theta\in2\pi\mathbb Z$）。

∎ 参见 [G-52](hw07-diff.md#g-52)、[G-51](hw07-diff.md#g-51)。

---

## <a id="p-s3"></a>(S3)
**题：** 设 $I,J$ 是环 $R$ 的理想，$I+J=\{x+y:x\in I,\ y\in J\}$，$IJ$ 为一切有限和 $\sum_kx_ky_k$（$x_k\in I$，$y_k\in J$）组成的集合。证明：(a) $I+J$ 与 $IJ$ 都是 $R$ 的理想，$I+J$ 是包含 $I\cup J$ 的最小理想，且 $IJ\subseteq I\cap J$；(b) 若 $R$ 是交换含幺环且 $I+J=R$，则 $IJ=I\cap J$；(c) 在 $\mathbb Z$ 中，对正整数 $m,n$ 有 $(m)+(n)=(\gcd(m,n))$，$(m)\cap(n)=(\operatorname{lcm}(m,n))$，$(m)(n)=(mn)$；并举例说明 $IJ\neq I\cap J$ 可能发生。

**(a)**

1. $0=0+0\in I+J$；$(x+y)-(x'+y')=(x-x')+(y-y')\in I+J$；对 $r\in R$，$r(x+y)=rx+ry\in I+J$，$(x+y)r=xr+yr\in I+J$。所以 $I+J$ 是理想。
    - 【依据】加法交换、结合；$I$、$J$ 是理想；分配律；理想判别法。
2. $x=x+0$、$y=0+y$，所以 $I\cup J\subseteq I+J$；若理想 $L\supseteq I\cup J$，则 $L$ 含一切 $x+y$，所以 $I+J\subseteq L$。
    - 【依据】理想对加法封闭。
3. <a id="p-s3-3"></a>$IJ$ 含 $0=0\cdot0$；两个有限和之差仍是这种有限和（$-(xy)=(-x)y$，$-x\in I$）；$r\sum_kx_ky_k=\sum_k(rx_k)y_k$，$\big(\sum_kx_ky_k\big)r=\sum_kx_k(y_kr)$，且 $rx_k\in I$，$y_kr\in J$。所以 $IJ$ 是理想。
    - 【依据】[F-37(i)(ii)](../foundations.md#f-37)；分配律、结合律；理想判别法。
4. 对 $x\in I$、$y\in J$：$xy\in I$（$I$ 是右理想）且 $xy\in J$（$J$ 是左理想），所以 $xy\in I\cap J$；$I\cap J$ 是理想，对加法封闭，所以 $IJ\subseteq I\cap J$。
    - 【依据】理想的定义；[题 (4)(a)](#p-4)（理想之交是理想）。

**(b)**

5. 由 $I+J=R$，有 $x_0\in I$、$y_0\in J$ 使 $x_0+y_0=1$。对 $z\in I\cap J$：$z=z\cdot1=zx_0+zy_0=x_0z+zy_0$，其中 $x_0z\in IJ$（$x_0\in I$，$z\in J$），$zy_0\in IJ$（$z\in I$，$y_0\in J$）。所以 $z\in IJ$，$I\cap J\subseteq IJ$。
    - 【依据】分配律；交换律；$IJ$ 的定义且对加法封闭（第 3 步）。
6. 与第 4 步合起来，$IJ=I\cap J$。
    - 【依据】第 4、5 步。

**(c)**

7. <a id="p-s3-7"></a>$(m)+(n)=\{um+vn:u,v\in\mathbb Z\}$。每个 $um+vn$ 都被 $g=\gcd(m,n)$ 整除，所以 $(m)+(n)\subseteq(g)$；由 Bézout，$g\in(m)+(n)$，而 $(m)+(n)$ 是理想，所以 $(g)\subseteq(m)+(n)$。故 $(m)+(n)=(g)$。
    - 【依据】[F-39(i)](../foundations.md#f-39)（$(m)=m\mathbb Z$）；第 1 步；Bézout；[F-39(ii)](../foundations.md#f-39)。
8. $(m)\cap(n)$ 是 $m,n$ 的公倍数之集，恰为 $\operatorname{lcm}(m,n)$ 的倍数之集，即 $(\operatorname{lcm}(m,n))$。
    - 【依据】§0 初等数论（公倍数恰为 $\operatorname{lcm}$ 的倍数）。
9. <a id="p-s3-9"></a>$(m)(n)$ 的元素 $\sum_k(mu_k)(nv_k)=mn\sum_ku_kv_k\in(mn)$；反之 $mn=m\cdot n\in(m)(n)$，而 $(m)(n)$ 是理想，所以 $(mn)\subseteq(m)(n)$。故 $(m)(n)=(mn)$。
    - 【依据】第 3 步；[F-39(i)(ii)](../foundations.md#f-39)。
10. 取 $I=J=(2)$：$IJ=(4)$，$I\cap J=(2)$，而 $2\notin(4)$，所以 $IJ\neq I\cap J$；这里 $I+J=(2)\neq\mathbb Z$，(b) 的条件不满足。$\gcd(m,n)=1$ 时 $(m)+(n)=\mathbb Z$，且 $(m)(n)=(mn)=(\operatorname{lcm}(m,n))=(m)\cap(n)$，与 (b) 一致。
    - 【依据】第 7–9 步；§0（$\gcd(m,n)=1\Rightarrow\operatorname{lcm}(m,n)=mn$）。

∎ 参见 [G-53](hw07-diff.md#g-53)。

---

## <a id="p-s4"></a>(S4)
**题：** (a) 设 $R$ 是交换含幺环，$1\neq0$。证明：$R$ 是域当且仅当 $R$ 的理想只有 $\{0\}$ 与 $R$。(b) 设 $R$ 是含幺环，$n\ge1$。证明 $M_n(R)$ 的理想恰为 $M_n(I)$（全部元素属于 $I$ 的矩阵），$I$ 取遍 $R$ 的理想，且不同的 $I$ 给出不同的理想；由此求 $M_n(\mathbb Z)$ 的全部理想。(c) 证明 $L=\{A\in M_2(\mathbb R):A$ 的第二列为 $0\}$ 是 $M_2(\mathbb R)$ 的非平凡左理想，但不是右理想；并说明 (a) 中"交换"不能删去。

**(a)**

1. <a id="p-s4-1"></a>（⇒）设 $R$ 是域。若理想 $I\neq\{0\}$，取 $a\in I$，$a\neq0$，$a$ 是单位，所以 $I=R$。
    - 【依据】域的定义；[F-38(iii)](../foundations.md#f-38)。
2. <a id="p-s4-2"></a>（⇐）设 $R$ 的理想只有 $\{0\}$ 与 $R$。对 $a\neq0$，$(a)=aR$ 含 $a\neq0$，所以 $(a)=R$，$a$ 是单位。$R$ 交换、$1\neq0$、非零元都是单位，所以是域。
    - 【依据】[F-39(i)(iii)](../foundations.md#f-39)（$(a)=R\iff a$ 是单位）；域的定义。

**(b)**

3. 对 $A=(a_{st})$ 与任意 $p,i,j,q$：$E_{pi}AE_{jq}=a_{ij}E_{pq}$。
    - 【依据】§0 线性代数（$A=\sum_{s,t}a_{st}E_{st}$，$(aE_{ij})(bE_{kl})=\delta_{jk}(ab)E_{il}$）；分配律。
4. 设 $I$ 是 $R$ 的理想。$M_n(I)$ 对减法封闭；对 $B\in M_n(R)$、$A\in M_n(I)$，$(BA)_{ij}=\sum_kb_{ik}a_{kj}\in I$，$(AB)_{ij}=\sum_ka_{ik}b_{kj}\in I$。所以 $M_n(I)$ 是 $M_n(R)$ 的理想。
    - 【依据】$I$ 是理想（左、右乘 $R$ 中元素仍在 $I$ 中，对加法封闭）；矩阵乘法的定义；理想判别法。
5. 设 $\mathcal A$ 是 $M_n(R)$ 的理想，令 $I=\{a\in R:aE_{11}\in\mathcal A\}$。$I$ 是 $R$ 的理想：$aE_{11}-bE_{11}=(a-b)E_{11}$；$(rI_n)(aE_{11})=(ra)E_{11}$，$(aE_{11})(rI_n)=(ar)E_{11}$。
    - 【依据】$\mathcal A$ 是理想；§0（标量矩阵的乘法）；理想判别法。
6. $\mathcal A\subseteq M_n(I)$：对 $A\in\mathcal A$ 与任意 $i,j$，$a_{ij}E_{11}=E_{1i}AE_{j1}\in\mathcal A$，所以 $a_{ij}\in I$。
    - 【依据】第 3 步（$p=q=1$）；$\mathcal A$ 是理想。
7. $M_n(I)\subseteq\mathcal A$：对 $A\in M_n(I)$，$a_{ij}E_{11}\in\mathcal A$，所以 $a_{ij}E_{ij}=E_{i1}(a_{ij}E_{11})E_{1j}\in\mathcal A$，从而 $A=\sum_{i,j}a_{ij}E_{ij}\in\mathcal A$。
    - 【依据】§0（矩阵单位的乘法）；$\mathcal A$ 是理想，对加法封闭。
8. 所以 $\mathcal A=M_n(I)$。若 $M_n(I)=M_n(I')$，比较 $(1,1)$ 元得 $I=I'$。所以 $I\mapsto M_n(I)$ 是 $R$ 的理想到 $M_n(R)$ 的理想的双射。
    - 【依据】第 4–7 步；$aE_{11}\in M_n(I)\iff a\in I$。
9. <a id="p-s4-9"></a>$\mathbb Z$ 的理想为 $m\mathbb Z$（$m\ge0$），所以 $M_n(\mathbb Z)$ 的理想恰为 $M_n(m\mathbb Z)$（$m\ge0$），两两不同。特别地，$M_n(2\mathbb Z)$ 是非平凡理想，$M_n(\mathbb Z)$ 不是单环。
    - 【依据】[F-41(i)](../foundations.md#f-41)；第 8 步。
10. 取 $R=\mathbb R$：$\mathbb R$ 的理想只有 $\{0\}$ 与 $\mathbb R$，所以 $M_n(\mathbb R)$ 的理想只有 $M_n(\{0\})=\{0\}$ 与 $M_n(\mathbb R)$。这是[题 (5)(b)](#p-5) 的另证。
    - 【依据】[题 (5)(a)](#p-5)；第 8 步。

**(c)**

11. $L=\Big\{\begin{pmatrix}a&0\\c&0\end{pmatrix}:a,c\in\mathbb R\Big\}$ 是加法子群；对 $B\in M_2(\mathbb R)$、$A\in L$，$BA$ 的第二列等于 $B$ 乘以 $A$ 的第二列，即 0，所以 $BA\in L$，$L$ 是左理想。$E_{11}\in L$，所以 $L\neq\{0\}$；$I_2\notin L$，所以 $L\neq M_2(\mathbb R)$。
    - 【依据】矩阵乘法按列进行（$BA$ 的第 $j$ 列等于 $B$ 乘以 $A$ 的第 $j$ 列）；左理想的定义。
12. $L$ 不是右理想：$E_{11}\in L$，$E_{11}E_{12}=E_{12}\notin L$。
    - 【依据】§0（矩阵单位的乘法）。
13. <a id="p-s4-13"></a>$M_2(\mathbb R)$ 是含幺环，$I_2\neq0$，它的（双边）理想只有 $\{0\}$ 与它本身，但它不是除环：$E_{11}\neq0$，$E_{11}E_{22}=0$，$E_{11}$ 是零因子，不是单位。所以对非交换环，"理想只有平凡的"推不出"除环"，(a) 中"交换"不能删去。
    - 【依据】[题 (5)(b)](#p-5)；§0（矩阵单位的乘法）；[F-38(ii)](../foundations.md#f-38)（单位不是零因子）。

∎ 参见 [G-54](hw07-diff.md#g-54)。

---

## <a id="p-s5"></a>(S5)
**题：** (a) 证明：$\mathbb Z_m$ 到 $\mathbb Z_n$ 的环同态恰为 $f_e:k\mapsto ke$，其中 $e\in\mathbb Z_n$ 满足 $e^2=e$ 且 $me=0$；$\ker f_e$ 是 $\mathbb Z_m$ 中由 $n/\gcd(n,e)$ 生成的理想；保幺的环同态存在当且仅当 $n\mid m$。(b) 求 $\mathbb Z_6$ 到 $\mathbb Z_6$ 的全部环同态及其核。(c) 证明 $\mathbb Z$ 到 $\mathbb Z_n$ 的环同态与 $\mathbb Z_n$ 的幂等元一一对应；若 $n\ge2$ 恰有 $r$ 个不同的素因子，则共有 $2^r$ 个。(d) 求 $\mathbb Z[i]$ 到 $\mathbb Z_5$ 的全部环同态。

**(a)**

1. <a id="p-s5-1"></a>环同态 $f:\mathbb Z_m\to\mathbb Z_n$ 是加法群同态，所以 $f=f_e$，$e=f(1)$，$me=0$；反之 $me=0$ 时 $f_e$ 是良定的加法群同态，且 $\ker f_e$ 是由 $o_e=\operatorname{ord}e=n/\gcd(n,e)$ 生成的子群（它是理想，[F-41(iii)](../foundations.md#f-41)）。
    - 【依据】[G-41(ii)(iii)](hw03-diff.md#g-41)；[F-06](../foundations.md#f-06)（$\mathbb Z_n$ 中 $\operatorname{ord}e=n/\gcd(e,n)$）；[F-41(iii)](../foundations.md#f-41)（$\mathbb Z_m$ 的加法子群都是理想）。
2. <a id="p-s5-2"></a>若 $f$ 是环同态，则 $e=f(1)=e^2$。
    - 【依据】[F-40(ii)](../foundations.md#f-40)。
3. 反之若 $e^2=e$、$me=0$，则 $f_e(kl)=kle=kle^2=(ke)(le)=f_e(k)f_e(l)$，$f_e$ 是环同态。
    - 【依据】第 1 步；$\mathbb Z_n$ 交换；结合律。
4. $f_e$ 保幺 $\iff e=1$。$e=1$ 满足 $e^2=e$，而 $m\cdot1=0$ 在 $\mathbb Z_n$ 中成立 $\iff n\mid m$。所以保幺的环同态存在 $\iff n\mid m$，且此时唯一，即 $k\mapsto k\bmod n$。
    - 【依据】第 1–3 步。

**(b)**

5. $m=n=6$，$6e=0$ 对一切 $e$ 成立。$\mathbb Z_6$ 中 $e=0,1,2,3,4,5$ 的平方依次为 $0,1,4,3,4,1$，所以幂等元为 $0,1,3,4$。
    - 【依据】第 1–3 步；直接计算。
6. 共 4 个环同态：$f_0=0$（核 $\mathbb Z_6$）；$f_1=\mathrm{id}$（核 $\{0\}$）；$f_3:k\mapsto3k$（核 $\{k:6\mid3k\}=\{0,2,4\}=\langle2\rangle$，像 $\{0,3\}$）；$f_4:k\mapsto4k$（核 $\{k:6\mid4k\}=\{0,3\}=\langle3\rangle$，像 $\{0,2,4\}$）。
    - 【依据】第 1 步（核由 $\operatorname{ord}e$ 生成：$\operatorname{ord}3=2$，$\operatorname{ord}4=3$）；直接计算。

**(c)**

7. <a id="p-s5-7"></a>环同态 $f:\mathbb Z\to\mathbb Z_n$ 满足 $f(k)=kf(1)$，且 $e=f(1)$ 幂等；反之对幂等元 $e$，$k\mapsto ke$ 保持加法，且 $(ke)(le)=kle^2=kle$，是环同态。所以环同态与幂等元一一对应。
    - 【依据】[F-40(i)(ii)](../foundations.md#f-40)；加法群的指数律；[F-37(iv)](../foundations.md#f-37)（$(ke)(le)=(kl)e^2$）。
8. 设 $n=p_1^{a_1}\cdots p_r^{a_r}$（$p_i$ 为互不相同的素数，$a_i\ge1$）。$e$ 是幂等元 $\iff n\mid e(e-1)\iff$ 对每个 $i$，$p_i^{a_i}\mid e$ 或 $p_i^{a_i}\mid e-1$。
    - 【依据】$e^2=e$ 在 $\mathbb Z_n$ 中 $\iff n\mid e^2-e$；$\gcd(e,e-1)=1$，所以 $p_i$ 不能同时整除 $e$ 与 $e-1$，$p_i^{a_i}\mid e(e-1)$ 时 $p_i^{a_i}$ 整除其中一个（算术基本定理）；反之各 $p_i^{a_i}$ 两两互素，都整除 $e(e-1)$ 时乘积 $n$ 也整除它（§0：公倍数是 $\operatorname{lcm}$ 的倍数）。
9. <a id="p-s5-9"></a>由中国剩余定理，$e\bmod n\mapsto(e\bmod p_1^{a_1},\dots,e\bmod p_r^{a_r})$ 是双射。由第 8 步，幂等元恰好对应每个分量取 $0$ 或 $1$ 的那些元素，共 $2^r$ 个。
    - 【依据】[F-27](../foundations.md#f-27) 第 3、4 步（中国剩余定理；对因子个数归纳）；第 8 步。

**(d)**

10. <a id="p-s5-10"></a>设 $f:\mathbb Z[i]\to\mathbb Z_5$ 是环同态，$e=f(1)$。$e^2=e$，即 $e(e-1)=0$。$\mathbb Z_5$ 的非零元都与 5 互素，都是单位，从而都不是零因子，所以 $e=0$ 或 $e=1$。
    - 【依据】[F-40(ii)](../foundations.md#f-40)；[补充题 S7](#p-s7)(c)（$\gcd(a,5)=1\Rightarrow a$ 是单位）；[F-38(ii)](../foundations.md#f-38)。
11. <a id="p-s5-11"></a>$e=0$ 时，$f(z)=f(z)e=0$ 对一切 $z$ 成立，$f$ 是零同态。
    - 【依据】[F-40(ii)](../foundations.md#f-40)（$f(a)=f(a)e$）；[F-37(i)](../foundations.md#f-37)。
12. <a id="p-s5-12"></a>$e=1$ 时，记 $t=f(i)$，则 $t^2=f(i^2)=f(-1)=-1=4$，所以 $t\in\{2,3\}$；且 $f(a+bi)=a+bt$（$a,b\in\mathbb Z$）。
    - 【依据】[F-40(i)](../foundations.md#f-40)（$f(a\cdot1)=ae=a$，$f(-1)=-f(1)$）；$f(bi)=f\big((b\cdot1)i\big)=f(b\cdot1)f(i)=bt$；$\mathbb Z_5$ 中 $0,1,2,3,4$ 的平方为 $0,1,4,4,1$。
13. <a id="p-s5-13"></a>反之对 $t\in\{2,3\}$，$f_t(a+bi)=(a+bt)\bmod5$ 是环同态：它保持加法；$(a+bi)(c+di)=(ac-bd)+(ad+bc)i\mapsto ac-bd+(ad+bc)t$，而 $(a+bt)(c+dt)=ac+(ad+bc)t+bdt^2=ac-bd+(ad+bc)t$。
    - 【依据】$\mathbb Z[i]$ 中元素写成 $a+bi$ 的方式唯一；直接计算；$t^2=-1$；[F-41(ii)](../foundations.md#f-41)（$\mathbb Z\to\mathbb Z_5$ 保持运算）。
14. 所以 $\mathbb Z[i]\to\mathbb Z_5$ 的环同态共 3 个：零同态，$f_2$，$f_3$；后两个保幺且是满射。
    - 【依据】第 10–13 步。

∎ 参见 [G-55](hw07-diff.md#g-55)。

---

## <a id="p-s6"></a>(S6)
**题：** 设 $R$ 是交换含幺环，$I$ 是 $R$ 的理想。证明：(a) $R/I$ 是整环当且仅当 $I$ 是素理想；$R/I$ 是域当且仅当 $I$ 是极大理想；因此极大理想都是素理想。(b) 求 $\mathbb Z$ 的全部素理想和极大理想。(c) 在 $\mathbb Z[x]$ 中，$(x)$ 是素理想但不是极大理想；$(2,x)$ 是极大理想但不是主理想。

**(a)**

1. <a id="p-s6-1"></a>自然映射 $\pi:R\to R/I$ 是满同态，$\ker\pi=I$；$R/I$ 是交换含幺环，单位元为 $1+I$；$R/I=\{0\}\iff1\in I\iff I=R$。
    - 【依据】§0（商环）；[F-39(iii)](../foundations.md#f-39)；$a+I=0+I\iff a\in I$。
2. 对 $f=\pi$、$J=I$ 用[题 (7)](#p-7)：$\ker\pi=I\subseteq I$，$\pi(I)=\{0+I\}$。所以 $I$ 是素理想 $\iff\{0\}$ 是 $R/I$ 的素理想；$I$ 是极大理想 $\iff\{0\}$ 是 $R/I$ 的极大理想。
    - 【依据】[题 (7)(b)(c)](#p-7)（满同态 $\pi$，$J=I\supseteq\ker\pi$）。
3. <a id="p-s6-3"></a>对交换含幺环 $T$：$\{0\}$ 是素理想 $\iff T\neq\{0\}$ 且（$xy=0\Rightarrow x=0$ 或 $y=0$）$\iff T$ 是整环。
    - 【依据】素理想、整环、零因子的定义；[F-37(v)](../foundations.md#f-37)（$T\neq\{0\}\iff1\neq0$）。
4. <a id="p-s6-4"></a>对交换含幺环 $T$：$\{0\}$ 是极大理想 $\iff T\neq\{0\}$ 且 $T$ 的理想只有 $\{0\}$ 与 $T$ $\iff T$ 是域。
    - 【依据】极大理想的定义；[F-37(v)](../foundations.md#f-37)；[补充题 S4](#p-s4)(a)。
5. <a id="p-s6-5"></a>取 $T=R/I$，由第 2–4 步得两个等价；域是整环，所以极大理想都是素理想。
    - 【依据】第 2–4 步；[F-38(iv)](../foundations.md#f-38)。

**(b)**

6. <a id="p-s6-6"></a>$\mathbb Z$ 的理想为 $n\mathbb Z$（$n\ge0$）。$n=1$ 时 $1\mathbb Z=\mathbb Z$ 不是真理想。$n=0$ 时 $\mathbb Z/0\mathbb Z\cong\mathbb Z$ 是整环、不是域（$2$ 不可逆），所以 $(0)$ 是素理想、不是极大理想。
    - 【依据】[F-41(i)](../foundations.md#f-41)；第 5 步；§0（$\mathbb Z$ 是整环，单位只有 $\pm1$）；$\pi:\mathbb Z\to\mathbb Z/0\mathbb Z$ 的核为 $\{0\}$，是同构。
7. <a id="p-s6-7"></a>$n\ge2$ 时 $\mathbb Z/n\mathbb Z\cong\mathbb Z_n$。若 $n=p$ 是素数，$\mathbb Z_p$ 的非零元 $a$ 与 $p$ 互素，由 Bézout 可逆，$\mathbb Z_p$ 是域；若 $n=st$（$1<s,t<n$），则 $s\cdot t=0$ 而 $s,t\neq0$，$\mathbb Z_n$ 不是整环。所以 $n\mathbb Z$ 是素理想 $\iff$ 是极大理想 $\iff n$ 是素数。
    - 【依据】[F-41(ii)](../foundations.md#f-41)；Bézout；同构保持整环、域（§0）；第 5 步。
8. 所以 $\mathbb Z$ 的素理想为 $(0)$ 与 $(p)$（$p$ 为素数），极大理想为 $(p)$（$p$ 为素数）。
    - 【依据】第 6、7 步。

**(c)**

9. <a id="p-s6-9"></a>$\varepsilon:\mathbb Z[x]\to\mathbb Z$，$p\mapsto p(0)$ 是满同态，核为 $(x)$，所以 $\mathbb Z[x]/(x)\cong\mathbb Z$ 是整环、不是域。由 (a)，$(x)$ 是素理想、不是极大理想（具体地，$(x)\subsetneq(2,x)\subsetneq\mathbb Z[x]$：$2\notin(x)$，$1\notin(2,x)$）。
    - 【依据】[F-43(ii)](../foundations.md#f-43)；环的第一同构定理；第 5、6 步；[题 (7)](#p-7) 第 11、12 步。
10. <a id="p-s6-10"></a>$\psi:\mathbb Z[x]\to\mathbb Z_2$，$p\mapsto p(0)\bmod2$ 是满同态（两个满同态的复合）。
    - 【依据】[F-43(ii)](../foundations.md#f-43)；[F-41(ii)](../foundations.md#f-41)。
11. <a id="p-s6-11"></a>$\ker\psi=(2,x)$：$2u+xv$ 的常数项 $2u(0)$ 是偶数；反之若 $p(0)=2c$，则 $p=2c+\big(p-p(0)\big)$，而 $p-p(0)\in\ker\varepsilon=(x)$，所以 $p\in(2,x)$。
    - 【依据】[F-39(i)](../foundations.md#f-39)；[F-43(ii)](../foundations.md#f-43)。
12. $\mathbb Z[x]/(2,x)\cong\mathbb Z_2$ 是域，由 (a)，$(2,x)$ 是极大理想。
    - 【依据】第 10、11 步；环的第一同构定理；第 7 步（$\mathbb Z_2$ 是域）；第 5 步。
13. $(2,x)$ 不是主理想。
    - 【依据】[题 (7)](#p-7) 第 12 步。

∎ 参见 [G-56](hw07-diff.md#g-56)。

---

## <a id="p-s7"></a>(S7)
**题：** (a) 证明：有限整环是域。(b) 设 $R$ 是有限交换含幺环，证明 $R$ 的素理想都是极大理想。(c) 设 $n\ge2$。证明：在 $\mathbb Z_n$ 中，$a$ 是单位 $\iff\gcd(a,n)=1$；非零元 $a$ 是零因子 $\iff\gcd(a,n)>1$；$a$ 是幂零元 $\iff n$ 的每个素因子都整除 $a$。并求 $\mathbb Z_{36}$ 的全部幂零元。

**(a)**

1. 设 $D$ 是有限整环。由[题 (9)](#p-9)，$D$ 的非零元要么是单位、要么是零因子；$D$ 没有零因子，所以非零元都是单位。$D$ 交换、$1\neq0$，所以是域。
    - 【依据】[题 (9)](#p-9)；整环、域的定义。

**(b)**

2. 设 $P$ 是 $R$ 的素理想。$R/P$ 是整环，且 $\lvert R/P\rvert\le\lvert R\rvert$ 有限，所以 $R/P$ 是域，$P$ 是极大理想。
    - 【依据】[补充题 S6](#p-s6)(a)；$\pi:R\to R/P$ 是满射；第 1 步。

**(c)**

3. 若 $\gcd(a,n)=1$，由 Bézout 有整数 $u$ 使 $ua\equiv1\pmod n$，所以 $a$ 是单位。
    - 【依据】Bézout；$\mathbb Z_n$ 交换。
4. <a id="p-s7-4"></a>若 $a\neq0$ 且 $g=\gcd(a,n)>1$，则 $a\cdot\frac ng=\frac ag\cdot n=0$，而 $0<\frac ng<n$，所以 $a$ 是零因子，从而不是单位；$a=0$ 也不是单位（$0\cdot u=0\neq1$）。
    - 【依据】直接计算；[F-38(ii)](../foundations.md#f-38)；[F-37(i)](../foundations.md#f-37)。
5. <a id="p-s7-5"></a>所以 $a$ 是单位 $\iff\gcd(a,n)=1$；非零元 $a$ 是零因子 $\iff\gcd(a,n)>1$（$\gcd(a,n)=1$ 时 $a$ 是单位，不是零因子）。
    - 【依据】第 3、4 步；[F-38(ii)](../foundations.md#f-38)。
6. 若 $a^k=0$，即 $n\mid a^k$，则 $n$ 的每个素因子 $p$ 整除 $a^k$，从而整除 $a$。
    - 【依据】Euclid 引理（反复使用）。
7. 反之设 $n=p_1^{a_1}\cdots p_r^{a_r}$，且每个 $p_i\mid a$。令 $K=\max_ia_i$，则 $p_1^K\cdots p_r^K\mid a^K$，而 $n\mid p_1^K\cdots p_r^K$，所以 $a^K=0$。
    - 【依据】整除的传递性；直接计算。
8. $36=2^2\cdot3^2$，所以 $\mathbb Z_{36}$ 的幂零元恰为 $6$ 的倍数：$0,6,12,18,24,30$，且它们的平方都是 $0$。
    - 【依据】第 6、7 步（$K=2$）。

∎ 参见 [G-57](hw07-diff.md#g-57)、[G-58](hw07-diff.md#g-58)。
