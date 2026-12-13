# 第五次作业 · 11 题逐步有据证明

> 每一步下面的【依据】说明这一步凭什么成立，被引用的内容都在括号里写出。
> 引用规则、基础事实 F-01~F-25 及其证明见 `foundations.md`；v0.8.1 修订时 (S4) 第 7 步改用 F-44（任意群的指数乘法公式）。作为依据使用的库卡片的证明位置：G-25~G-30 见 `batches/hw04-diff.md`；G-02（升级版）、G-31~G-34 以及本批补丁见 `batches/hw05-diff.md`。
> 每题末尾的"参见"只指向引理库中的相关卡片，不作为推理依据。
> (S1)~(S6) 是补充题（经典题，非作业原题）。

---

## <a id="p-1"></a>(1)
**题：** 利用凯莱（Cayley）定理的证明，确定四次单位根群同构于 $S_4$ 的哪个子群。

1. <a id="p-1-1"></a>Cayley 定理的证明用的是左正则表示 $\lambda:G\to\operatorname{Sym}(G)$，$\lambda_g(x)=gx$，它是单同态。
    - 【依据】[F-08(ii)](../foundations.md#f-08)（左乘作用给出的左正则表示是单同态）。
2. 四次单位根群 $U_4=\{1,i,-1,-i\}=\{i^0,i^1,i^2,i^3\}$，$i^4=1$，$i^k\cdot i^j=i^{j+k}$。
    - 【依据】$x^4=1$ 的复根为 $\pm1,\pm i$；$i^2=-1$；指数律。
3. <a id="p-1-3"></a>把 $i^j$ 编号为 $j+1$（即 $1,i,-1,-i\mapsto1,2,3,4$），得到 $\operatorname{Sym}(U_4)\cong S_4$；此时 $\lambda_{i^k}$ 把 $j+1$ 送到 $((j+k)\bmod4)+1$。
    - 【依据】双射 $U_4\to\{1,2,3,4\}$ 诱导对称群之间的同构；第 2 步；$i^{j+k}$ 只依赖于 $j+k$ 模 4 的余数（[F-01](../foundations.md#f-01)）。
4. $\lambda_1=e$；$\lambda_i=(1234)$；$\lambda_{-1}=(13)(24)$；$\lambda_{-i}=(1432)$。
    - 【依据】第 3 步，$k=0,1,2,3$ 逐个直接计算。
5. $U_4\cong\lambda(U_4)=\{e,(1234),(13)(24),(1432)\}=\langle(1234)\rangle$，即 $S_4$ 中由 4-轮换 $(1234)$ 生成的 4 阶循环子群。
    - 【依据】第 1、4 步；$(1234)^2=(13)(24)$，$(1234)^3=(1432)$（直接计算）。
6. <a id="p-1-6"></a>换一种编号，得到的是 $\langle(1234)\rangle$ 在 $S_4$ 中的某个共轭子群 $\pi\langle(1234)\rangle\pi^{-1}$，即 $\langle(1234)\rangle$、$\langle(1243)\rangle$、$\langle(1324)\rangle$ 之一；$\pi\in N_{S_4}(\langle(1234)\rangle)$ 时仍是 $\langle(1234)\rangle$ 本身。
    - 【依据】[G-28](hw05-diff.md#patch-g-28) 补丁（编号改变等于用某个 $\pi\in S_4$ 共轭整个像）；[G-25(1)](hw04-diff.md#g-25)（共轭公式：共轭保持轮换型，把 4 阶循环子群变成 4 阶循环子群）；[G-25(3)](hw04-diff.md#g-25)（$S_4$ 的 4-轮换共 6 个）；每个 4 阶循环子群恰含 2 个 4-轮换（生成元与它的逆），所以 $S_4$ 的 4 阶循环子群恰为上面三个；$\pi$ 正规化 $\langle(1234)\rangle$ 时 $\pi\langle(1234)\rangle\pi^{-1}=\langle(1234)\rangle$（正规化子的定义）。

∎ 参见 [G-28](hw05-diff.md#patch-g-28)（v0.4 补丁）。

---

## <a id="p-2"></a>(2)
**题：** 若单群 $G$ 有一个指数为 $n$ 的真子群，证明 $G$ 与对称群 $S_n$ 的某个子群同构。由此推出，无限单群没有指数有限的真子群。

1. <a id="p-2-1"></a>设 $H$ 是 $G$ 的真子群，$[G:H]=n$。左乘作用于 $G/H$ 给出同态 $\rho:G\to\operatorname{Sym}(G/H)$，其核 $K=\bigcap_{x}xHx^{-1}$ 满足 $K\le H$，$K\trianglelefteq G$。
    - 【依据】[F-08(iii)](../foundations.md#f-08)（左乘作用于 $G/H$ 定义良好，核为 $\bigcap xHx^{-1}$，含于 $H$ 且正规）。
2. 对 $n$ 个陪集编号，得 $\operatorname{Sym}(G/H)\cong S_n$。
    - 【依据】双射 $G/H\to\{1,\dots,n\}$ 诱导对称群之间的同构。
3. $K\neq G$。
    - 【依据】$K\le H$，而 $H\neq G$。
4. $K=\{e\}$。
    - 【依据】$G$ 是单群（只有 $\{e\}$ 与 $G$ 两个正规子群）；第 1、3 步。
5. $\rho$ 是单射，$G\cong\rho(G)$，而 $\rho(G)$ 是 $\operatorname{Sym}(G/H)\cong S_n$ 的子群。
    - 【依据】同态单射 $\iff$ 核平凡；同态像是子群；第 2 步。
6. 设 $G$ 是无限单群，反设它有指数为有限数 $n$ 的真子群。由第 1–5 步，$G$ 同构于 $S_n$ 的子群，所以 $\lvert G\rvert\le n!$ 有限，矛盾。故无限单群没有指数有限的真子群。
    - 【依据】第 5 步；$\lvert S_n\rvert=n!$。

∎ 参见 [G-02](hw05-diff.md#g-02)（v0.4 升级）。

---

## <a id="p-3"></a>(3)
**题：** 设 $G$ 是一个有限群，$C(G)$ 是群的中心，且 $[G:C(G)]=n$。证明 $G$ 的每个共轭类中至多有 $n$ 个元素。

记 $Z=C(G)$，$a\in G$ 任取。

1. <a id="p-3-1"></a>$Z\le C_G(a)\le G$。
    - 【依据】中心的定义（$Z$ 中的元素与一切元素交换，特别是与 $a$）；[F-22](../foundations.md#f-22)（$C_G(a)$ 是稳定化子，因而是子群）。
2. <a id="p-3-2"></a>$\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$。
    - 【依据】[F-22](../foundations.md#f-22)（共轭作用的轨道为 $\operatorname{cl}(a)$，稳定化子为 $C_G(a)$，$\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$）。
3. $n=[G:Z]=[G:C_G(a)]\,[C_G(a):Z]$。
    - 【依据】Lagrange（$\lvert G\rvert/\lvert Z\rvert=(\lvert G\rvert/\lvert C_G(a)\rvert)(\lvert C_G(a)\rvert/\lvert Z\rvert)$）；第 1 步。
4. $\lvert\operatorname{cl}(a)\rvert$ 整除 $n$，所以 $\lvert\operatorname{cl}(a)\rvert\le n$。
    - 【依据】第 2、3 步；$[C_G(a):Z]\ge1$。

∎ 参见 [G-31](hw05-diff.md#g-31)（还有更精确的界：$a\notin Z$ 时 $\lvert\operatorname{cl}(a)\rvert\le n/2$）。

---

## <a id="p-4"></a>(4)
**题：** 设 $G$ 是群，$H$ 是 $G$ 的一个 $m$ 阶子群，$a$ 是 $G$ 中一个取定的元素。证明 $G$ 中所有形如 $hah^{-1}$（$h\in H$）的元素的个数是 $m$ 的因子。

1. <a id="p-4-1"></a>$h.x=hxh^{-1}$（$h\in H$，$x\in G$）是 $H$ 在集合 $G$ 上的作用。
    - 【依据】[F-22(i)](../foundations.md#f-22)（共轭作用限制到子群上仍是作用）。
2. 所求集合 $\{hah^{-1}:h\in H\}$ 就是 $a$ 在这个作用下的轨道 $a^H$。
    - 【依据】轨道的定义。
3. <a id="p-4-3"></a>$a$ 的稳定化子为 $C_H(a)=\{h\in H:ha=ah\}$。
    - 【依据】[F-22(ii)](../foundations.md#f-22)（$H$-作用下的稳定化子为 $H\cap C_G(a)$）。
4. $\lvert a^H\rvert=[H:C_H(a)]$。
    - 【依据】轨道-稳定化子定理（用于有限群 $H$）。
5. $[H:C_H(a)]=m/\lvert C_H(a)\rvert$ 整除 $m$。
    - 【依据】Lagrange（$m=\lvert H\rvert=\lvert C_H(a)\rvert\,[H:C_H(a)]$）。

∎ 参见 [G-31](hw05-diff.md#g-31)。

---

## <a id="p-5"></a>(5)
**题：** 设群 $G$ 作用于集合 $X$，且该作用是可迁作用，$N$ 是群 $G$ 的正规子群。$G$ 在 $X$ 上的作用可限制为 $N$ 在 $X$ 上的作用。证明：$X$ 在 $N$ 的作用下的每个轨道有同样多的元素。

1. 任取 $g\in G$、$x\in X$、$n\in N$，则 $g.(n.x)=(gng^{-1}).(g.x)\in N.(g.x)$。所以 $g.(N.x)\subseteq N.(g.x)$。
    - 【依据】作用公理（$(gn).x=((gng^{-1})g).x=(gng^{-1}).(g.x)$）；$N\trianglelefteq G$（$gng^{-1}\in N$）。
2. 对 $g^{-1}$ 和点 $g.x$ 用第 1 步：$g^{-1}.(N.(g.x))\subseteq N.(g^{-1}.(g.x))=N.x$；两边用 $g$ 作用，得 $N.(g.x)\subseteq g.(N.x)$。
    - 【依据】第 1 步；作用公理（$g.(g^{-1}.y)=y$）。
3. $g.(N.x)=N.(g.x)$。
    - 【依据】第 1、2 步。
4. 任取两条 $N$-轨道 $N.x$、$N.y$。作用可迁，所以有 $g\in G$ 使 $g.x=y$，从而 $g.(N.x)=N.y$。
    - 【依据】可迁的定义；第 3 步。
5. $z\mapsto g.z$ 是 $N.x\to N.y$ 的双射，逆映射为 $z\mapsto g^{-1}.z$。
    - 【依据】第 4 步（像恰为 $N.y$；对 $g^{-1}$ 同样有 $g^{-1}.(N.y)=N.x$）；作用公理。
6. 所以每两条 $N$-轨道的元素一样多。
    - 【依据】第 5 步。

∎ 参见 [G-32](hw05-diff.md#g-32)。

---

## <a id="p-s1"></a>(S1)
**题：**（补充题）证明 $A_5$ 没有指数为 2、3、4 的子群，即没有 30 阶、20 阶、15 阶子群。

1. <a id="p-s1-1"></a>$A_5$ 是单群。
    - 【依据】[G-27](hw04-diff.md#g-27) 推论 1（类长 $1,15,20,12,12$ 凑不出 60 的非平凡真因子）。
2. <a id="p-s1-2"></a>反设 $H\le A_5$，$[A_5:H]=n\in\{2,3,4\}$。则 $H$ 是真子群，$60$ 整除 $n!$。
    - 【依据】[G-02(c)](hw05-diff.md#g-02)（单群 $G$ 有指数为 $n$ 的真子群 ⇒ $\lvert G\rvert\mid n!$）。
3. $n!\in\{2,6,24\}$，都不被 60 整除，矛盾。
    - 【依据】直接计算。
4. 由 Lagrange，指数为 2、3、4 的子群分别是 30、20、15 阶的，所以 $A_5$ 没有这些阶的子群。
    - 【依据】Lagrange（$\lvert H\rvert=60/[A_5:H]$）；第 2、3 步。

∎ 参见 [G-02](hw05-diff.md#g-02)（v0.4 升级）。

---

## <a id="p-s2"></a>(S2)
**题：**（补充题）证明四元数群 $Q_8$ 不同构于 $S_7$ 的任何子群，即 $Q_8$ 的忠实置换作用至少需要 8 个点。并与 $D_4$ 对比：$D_4$ 同构于 $S_4$ 的子群。

1. <a id="p-s2-1"></a>$Q_8$ 的每个非平凡子群都含 $-1$，且 $-1\neq1$。
    - 【依据】[F-25(ii)](../foundations.md#f-25)。
2. 反设 $\rho:Q_8\to S_7$ 是单同态，则 $g.k=\rho(g)(k)$ 是 $Q_8$ 在 $\{1,\dots,7\}$ 上的忠实作用。
    - 【依据】同态给出作用（作用公理由 $\rho$ 是同态得到）；$\ker\rho=\{1\}$，即作用忠实。
3. <a id="p-s2-3"></a>若每个点 $k$ 的稳定化子都非平凡，则 $-1$ 属于每个稳定化子，$-1$ 固定每个点，$-1\in\ker\rho$，矛盾。
    - 【依据】第 1 步（稳定化子是子群）；核等于所有稳定化子之交（[G-28(3)](hw04-diff.md#g-28)）；第 2 步。
4. <a id="p-s2-4"></a>所以有点 $k$ 的稳定化子为 $\{1\}$，它的轨道有 $[Q_8:\{1\}]=8$ 个点，但 $\{1,\dots,7\}$ 只有 7 个点，矛盾。
    - 【依据】[G-28(2)](hw04-diff.md#g-28)（$\lvert G.x\rvert=[G:G_x]$）。
5. 所以 $Q_8$ 不同构于 $S_7$ 的任何子群。
    - 【依据】第 2–4 步。
6. <a id="p-s2-6"></a>对比：$D_4$ 是正方形的对称群，作用于 4 个顶点；只有恒等对称固定全部顶点，所以这个作用忠实，$D_4\hookrightarrow S_4$。$D_4$ 中 $\langle s\rangle\cap\langle rs\rangle=\{e\}$，不存在含于每个非平凡子群的非单位元，所以第 3 步的论证不适用。
    - 【依据】二面体群的定义（正 $n$ 边形的对称群，由其在顶点上的作用决定；$s\neq rs$）；[F-08(i)](../foundations.md#f-08)（忠实作用给出单同态）；[F-24(i)](../foundations.md#f-24)（$(r^is)^2=e$，所以 $\langle s\rangle=\{e,s\}$、$\langle rs\rangle=\{e,rs\}$，二者交平凡）。

∎ 参见 [G-33](hw05-diff.md#g-33)。

---

## <a id="p-s3"></a>(S3)
**题：**（补充题）证明每个 $n$ 阶有限群都同构于交错群 $A_{n+2}$ 的某个子群。

1. <a id="p-s3-1"></a>左正则表示给出单同态 $\lambda:G\to\operatorname{Sym}(G)\cong S_n$。
    - 【依据】[F-08(ii)](../foundations.md#f-08)；对 $G$ 的元素编号。
2. 把 $S_n$ 看成 $S_{n+2}$ 中固定 $n+1$、$n+2$ 的置换构成的子群，令 $t=(n+1\ n+2)$，$\mathrm{sgn}\,\sigma=(-1)^{\varepsilon(\sigma)}$，$\varepsilon(\sigma)\in\{0,1\}$。则 $\varepsilon(\sigma\tau)\equiv\varepsilon(\sigma)+\varepsilon(\tau)\pmod2$。
    - 【依据】置换奇偶性定理（$\mathrm{sgn}$ 是同态）。
3. $t$ 与每个 $\sigma\in S_n$ 交换，且 $t^2=e$。
    - 【依据】不交轮换可交换（$\sigma$ 不动 $n+1$、$n+2$）；对换的平方是恒等置换。
4. 定义 $\psi(\sigma)=\sigma t^{\varepsilon(\sigma)}$，则 $\psi(\sigma)\psi(\tau)=\sigma\tau t^{\varepsilon(\sigma)+\varepsilon(\tau)}=\sigma\tau t^{\varepsilon(\sigma\tau)}=\psi(\sigma\tau)$，所以 $\psi$ 是同态。
    - 【依据】第 2、3 步（$t^2=e$，所以 $t$ 的指数只需模 2）。
5. $\psi$ 是单射：$\psi(\sigma)$ 在 $\{1,\dots,n\}$ 上的限制就是 $\sigma$。
    - 【依据】$t$ 只移动 $n+1$、$n+2$。
6. $\mathrm{sgn}\,\psi(\sigma)=\mathrm{sgn}\,\sigma\cdot(-1)^{\varepsilon(\sigma)}=1$，所以 $\psi(S_n)\le A_{n+2}$。
    - 【依据】置换奇偶性定理；对换的符号为 $-1$；$A_{n+2}=\ker\mathrm{sgn}$。
7. $\psi\circ\lambda:G\to A_{n+2}$ 是单同态，所以 $G$ 同构于 $A_{n+2}$ 的子群 $\psi(\lambda(G))$。
    - 【依据】第 1、4–6 步；单同态的复合是单同态；同态像是子群。

∎ 参见 [G-17](hw05-diff.md#patch-g-17)（v0.4 补丁）。

---

## <a id="p-s4"></a>(S4)
**题：**（补充题，Poincaré）设 $H,K$ 是群 $G$ 的指数有限的子群。证明 $[G:H\cap K]\le[G:H][G:K]$，且等号成立当且仅当 $G=HK$；当 $G$ 有限且 $[G:H]$ 与 $[G:K]$ 互素时，等号成立。

1. <a id="p-s4-1"></a>$g.(aH,bK)=(gaH,gbK)$ 是 $G$ 在 $Y=G/H\times G/K$ 上的作用，$\lvert Y\rvert=[G:H][G:K]$。
    - 【依据】[F-08(iii)](../foundations.md#f-08)（左乘作用于陪集空间定义良好），逐分量验证作用公理；乘法原理。
2. $(H,K)$ 的稳定化子为 $\{g:gH=H,\ gK=K\}=H\cap K$。
    - 【依据】陪集相等的判别（$gH=H\iff g\in H$）。
3. <a id="p-s4-3"></a>$[G:H\cap K]=\lvert G.(H,K)\rvert\le\lvert Y\rvert=[G:H][G:K]$。
    - 【依据】[G-28(2)](hw04-diff.md#g-28)（对任意群 $\lvert G.x\rvert=[G:G_x]$）；第 2 步；轨道是 $Y$ 的子集。
4. 等号成立 $\iff G.(H,K)=Y$。
    - 【依据】第 3 步；有限集的子集与它等大当且仅当相等。
5. （⇒）若 $G.(H,K)=Y$，任取 $b\in G$，有 $g$ 使 $(gH,gK)=(H,bK)$。于是 $g\in H$，$b\in bK=gK\subseteq HK$。所以 $G=HK$。
    - 【依据】陪集相等的判别。
6. （⇐）若 $G=HK$，任取 $(aH,bK)$，写 $a^{-1}b=hk$（$h\in H$，$k\in K$），令 $g=ah$，则 $gH=aH$，$gK=ahK=ahkK=bK$。所以 $G.(H,K)=Y$。
    - 【依据】$hH=H$；$hK=hkK$（$k\in K$）；$ahk=b$。
7. <a id="p-s4-7"></a>$[G:H\cap K]$ 有限，且 $[G:H\cap K]=[G:H][H:H\cap K]=[G:K][K:H\cap K]$，所以 $[G:H]$ 与 $[G:K]$ 都整除 $[G:H\cap K]$。（题目只要求 $G$ 有限，这一步对任意群都成立。）
    - 【依据】第 3 步；[F-44](../foundations.md#f-44)（$K\le H\le G$ 且 $[G:K]$ 有限 ⇒ $[G:K]=[G:H][H:K]$，对任意群成立）。
8. 若二者互素，则 $[G:H][G:K]$ 整除 $[G:H\cap K]$，结合第 3 步得 $[G:H\cap K]=[G:H][G:K]$，再由第 5 步得 $G=HK$。
    - 【依据】Euclid 引理（$a\mid c$、$b\mid c$、$\gcd(a,b)=1$ ⇒ $ab\mid c$）；第 3、4、5 步。

∎ 参见 [G-34](hw05-diff.md#g-34)。

---

## <a id="p-s5"></a>(S5)
**题：**（补充题）设 $p$ 是素数，$G\le S_p$ 在 $\{1,\dots,p\}$ 上传递，$N$ 是 $G$ 的非平凡正规子群。证明 $N$ 在 $\{1,\dots,p\}$ 上也传递。

1. 所有 $N$-轨道的元素一样多，设为 $d$。
    - 【依据】[题 (5)](#p-5)（可迁作用下正规子群的轨道等长）。
2. $p=(N\text{-轨道条数})\cdot d$，所以 $d\in\{1,p\}$。
    - 【依据】轨道划分；第 1 步；$p$ 是素数。
3. 若 $d=1$，则 $N$ 中每个置换固定每个点，只能是恒等置换，$N=\{e\}$，与题设矛盾。
    - 【依据】$N\le S_p$；$S_p$ 中固定所有点的置换只有恒等置换。
4. 所以 $d=p$，$N$ 只有一条轨道，即 $N$ 传递。
    - 【依据】第 2、3 步；传递的定义。

∎ 参见 [G-32](hw05-diff.md#g-32)。

---

## <a id="p-s6"></a>(S6)
**题：**（补充题）证明：若有限群 $G$ 非交换，则 $\#\{(x,y)\in G\times G:xy=yx\}/\lvert G\rvert^2\le5/8$；并说明 $D_4$、$Q_8$ 取到等号。

记 $Z=Z(G)$，$P=\#\{(x,y):xy=yx\}/\lvert G\rvert^2$。

1. <a id="p-s6-1"></a>$P=k(G)/\lvert G\rvert$，其中 $k(G)$ 是共轭类个数。
    - 【依据】[G-29](hw04-diff.md#g-29) 推论 1（$k(G)=\#\{(x,y):xy=yx\}/\lvert G\rvert$）。
2. <a id="p-s6-2"></a>中心元各自构成单元素类，共 $\lvert Z\rvert$ 类；其余 $\lvert G\rvert-\lvert Z\rvert$ 个元素所在的类至少各有 2 个元素，所以 $k(G)\le\lvert Z\rvert+(\lvert G\rvert-\lvert Z\rvert)/2$。
    - 【依据】[F-22](../foundations.md#f-22)（$a\in Z\iff\operatorname{cl}(a)=\{a\}$；共轭类划分 $G$）。
3. <a id="p-s6-3"></a>$G$ 非交换，所以 $G/Z$ 不循环，从而 $[G:Z]\ge4$。
    - 【依据】[G-04(a)](../foundations.md#g-04)（$H\le Z(G)$ 且 $G/H$ 循环 ⇒ $G$ 交换）的逆否命题；1 阶群与素数阶群都循环（[F-05](../foundations.md#f-05)）。
4. $P\le\dfrac{\lvert Z\rvert+(\lvert G\rvert-\lvert Z\rvert)/2}{\lvert G\rvert}=\dfrac12+\dfrac{\lvert Z\rvert}{2\lvert G\rvert}\le\dfrac12+\dfrac18=\dfrac58$。
    - 【依据】第 1–3 步；直接计算。
5. <a id="p-s6-5"></a>$D_4$：$Z(D_4)=\{e,r^2\}$，$[D_4:Z]=4$；$Q_8$：$Z(Q_8)=\{\pm1\}$，$[Q_8:Z]=4$。
    - 【依据】[F-24(iv)](../foundations.md#f-24)（$n$ 偶时 $Z(D_n)=\{e,r^{n/2}\}$）；[F-25(iii)](../foundations.md#f-25)。
6. <a id="p-s6-6"></a>$[G:Z]=4$ 时，非中心元的类长 $\le4/2=2$，又 $\ge2$，所以都等于 2，第 2、4 步全部取等号，$P=5/8$。所以 $D_4$、$Q_8$ 取到等号（两者都有 5 个共轭类）。
    - 【依据】[G-31(iii)](hw05-diff.md#g-31)（$a\notin Z$ ⇒ $\lvert\operatorname{cl}(a)\rvert\le[G:Z]/p$，这里 $p=2$）；第 2、4、5 步。

∎ 参见 [G-29](hw05-diff.md#patch-g-29)（v0.4 补丁）。
