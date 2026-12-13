# 第六次作业 · 15 题逐步有据证明

> 每一步下面的【依据】说明这一步凭什么成立，被引用的内容都在括号里写出。
> 引用规则、基础事实 F-01~F-14 及其证明、作为依据使用的库引理（G-04、G-06、G-08、G-09、G-10、G-13）的逐步证明，见 `foundations.md`。
> 每题末尾的"参见"只指向引理库中的相关卡片，不作为推理依据。

---

## <a id="p-1"></a>(1)
**题：** 设 $G$ 是 $2n$ 阶的群，其中 $n$ 是一个奇数。证明：$G$ 存在指数为 2 的正规子群。

1. 存在 $b\in G$，$\operatorname{ord}b=2$。
    - 【依据】Cauchy 定理（素数 $p$ 整除 $\lvert G\rvert$ ⇒ $G$ 有 $p$ 阶元），$2\mid2n$。
2. <a id="p-1-2"></a>左乘给出单同态 $\lambda:G\to\operatorname{Sym}(G)$，$\lambda_g(x)=gx$。
    - 【依据】[F-08](../foundations.md#f-08)（左乘作用给出的左正则表示是单同态）。
3. 把 $G$ 的 $2n$ 个元素编号为 $1,\dots,2n$，得到同构 $\operatorname{Sym}(G)\cong S_{2n}$，于是 $\mathrm{sgn}(\lambda_g)$ 有意义。
    - 【依据】双射 $G\to\{1,\dots,2n\}$ 诱导对称群之间的同构（按编号搬运置换）。
4. $\lambda_b$ 没有不动点。
    - 【依据】若 $\lambda_b(x)=x$，则 $bx=x$，由消去律（右乘 $x^{-1}$）得 $b=e$，与 $\operatorname{ord}b=2$ 矛盾。
5. $\lambda_b^2=\lambda_{b^2}=\lambda_e=\mathrm{id}$。
    - 【依据】$\lambda$ 是同态（第 2 步）；$b^2=e$（第 1 步）。
6. <a id="p-1-6"></a>$\lambda_b$ 是 $n$ 个互不相交的对换之积。
    - 【依据】[F-07](../foundations.md#f-07)（$2n$ 元集上无不动点、平方为恒等的置换是 $n$ 个不交对换之积），由第 4、5 步。
7. $\mathrm{sgn}(\lambda_b)=(-1)^n=-1$。
    - 【依据】置换奇偶性定理（$\mathrm{sgn}$ 是同态，对换的符号为 $-1$）；$n$ 是奇数。
8. $\varphi=\mathrm{sgn}\circ\lambda:G\to\{\pm1\}$ 是同态，且 $\varphi(b)=-1$、$\varphi(e)=1$，所以 $\varphi$ 是满射。
    - 【依据】同态的复合是同态；第 7 步；同态把单位元映为单位元。
9. $N=\ker\varphi\trianglelefteq G$，且 $G/N\cong\{\pm1\}$。
    - 【依据】同态的核是正规子群；第一同构定理（满同态 $\varphi:G\to H$ ⇒ $G/\ker\varphi\cong H$）。
10. $[G:N]=\lvert G/N\rvert=2$。
    - 【依据】第 9 步；商群的元素就是陪集，所以商群的阶等于指数。

∎ 参见 [G-17](hw06-diff.md#g-17)。

---

## <a id="p-2"></a>(2)
**题：** 证明：$p$-群的非正规子群的个数是 $p$ 的倍数。

设 $G$ 是有限 $p$-群，$\lvert G\rvert=p^n$，$\mathcal S$ 是 $G$ 的全体非正规子群构成的集合。

1. <a id="p-2-1"></a>对子群 $H$ 与 $g\in G$，$gHg^{-1}$ 是子群。
    - 【依据】[F-02](../foundations.md#f-02)（共轭把子群映成同阶子群）。
2. 若 $H\in\mathcal S$，则 $gHg^{-1}\in\mathcal S$。
    - 【依据】反设 $K=gHg^{-1}\trianglelefteq G$，则 $H=g^{-1}Kg=K$（$K$ 正规），从而 $H$ 正规，与 $H\in\mathcal S$ 矛盾。
3. <a id="p-2-3"></a>$g\cdot H=gHg^{-1}$ 是 $G$ 在 $\mathcal S$ 上的作用。
    - 【依据】[F-09](../foundations.md#f-09)（共轭是 $G$ 在全体子群集合上的作用）；第 2 步（$\mathcal S$ 在共轭下封闭，所以作用可以限制到 $\mathcal S$ 上）。
4. <a id="p-2-4"></a>$H\in\mathcal S$ 的稳定化子是 $N_G(H)$，轨道长为 $[G:N_G(H)]$。
    - 【依据】[F-09](../foundations.md#f-09)（$\operatorname{Stab}(H)=N_G(H)$）；轨道-稳定化子定理（轨道长 $=[G:\operatorname{Stab}]$）。
5. $[G:N_G(H)]=p^j$，$0\le j\le n$。
    - 【依据】Lagrange（$\lvert G\rvert=\lvert N_G(H)\rvert\,[G:N_G(H)]$，所以指数整除 $p^n$）；算术基本定理（$p^n$ 的正因子只有 $p^j$）。
6. <a id="p-2-6"></a>$j\ge1$，即 $p\mid[G:N_G(H)]$。
    - 【依据】$H$ 不正规，由 [F-09](../foundations.md#f-09)（$H\trianglelefteq G\iff N_G(H)=G$）得 $N_G(H)\neq G$，所以指数大于 1。
7. $\mathcal S$ 是若干条轨道的不交并。
    - 【依据】轨道划分（轨道两两不交、并起来是整个集合）。
8. $\lvert\mathcal S\rvert$ 是若干个 $p$ 的倍数之和，所以 $p\mid\lvert\mathcal S\rvert$。
    - 【依据】第 6、7 步；当 $\mathcal S=\varnothing$ 时和为 $0$，也是 $p$ 的倍数。

∎ 参见 [G-18](hw06-diff.md#g-18)。

---

## <a id="p-3"></a>(3)
**题：** 设 $G$ 是含有不止一个元素的有限群，$p$ 是素数。证明：$G$ 是一个 $p$-群当且仅当 $G$ 中每个元素的阶都是 $p$ 的方幂。

（⇒）设 $\lvert G\rvert=p^n$。

1. <a id="p-3-1"></a>任取 $x\in G$，则 $\operatorname{ord}x\mid p^n$。
    - 【依据】[F-01](../foundations.md#f-01)（有限群中元素的阶整除群的阶）。
2. $\operatorname{ord}x=p^j$。
    - 【依据】算术基本定理（$p^n$ 的正因子只有 $p^j$）。

（⇐）设 $G$ 中每个元素的阶都是 $p$ 的方幂。

3. 设素数 $q$ 整除 $\lvert G\rvert$，则存在 $x\in G$，$\operatorname{ord}x=q$。
    - 【依据】Cauchy 定理（素数整除 $\lvert G\rvert$ ⇒ 有该阶元素）。
4. $q=p$。
    - 【依据】由假设，$q=\operatorname{ord}x=p^j$；$q$ 是素数，由算术基本定理 $j=1$，$q=p$。
5. $\lvert G\rvert$ 的素因子只有 $p$；又 $\lvert G\rvert>1$，所以 $\lvert G\rvert=p^n$，$n\ge1$。
    - 【依据】第 3、4 步；算术基本定理。

∎ 参见 [G-19](hw06-diff.md#g-19)。

---

## <a id="p-4"></a>(4)
**题：** 证明：85 阶群一定是循环群。

1. $85=5\cdot17$，$5$ 与 $17$ 都是素数。
    - 【依据】直接计算。
2. $n_{17}\mid5$ 且 $n_{17}\equiv1\pmod{17}$。
    - 【依据】Sylow 第三定理（$\lvert G\rvert=p^am$，$p\nmid m$ ⇒ $n_p\mid m$ 且 $n_p\equiv1\pmod p$）。
3. $n_{17}\in\{1,5\}$，而 $5\not\equiv1\pmod{17}$，所以 $n_{17}=1$。
    - 【依据】第 2 步；直接计算。
4. $n_5\mid17$ 且 $n_5\equiv1\pmod5$；$n_5\in\{1,17\}$，而 $17\equiv2\pmod5$，所以 $n_5=1$。
    - 【依据】Sylow 第三定理；直接计算。
5. <a id="p-4-5"></a>取 $P\in\mathrm{Syl}_5(G)$、$Q\in\mathrm{Syl}_{17}(G)$，则 $\lvert P\rvert=5$，$\lvert Q\rvert=17$，且 $P,Q\trianglelefteq G$。
    - 【依据】Sylow 第一定理（Sylow $p$-子群存在）；[F-11](../foundations.md#f-11)（$n_p=1\iff$ Sylow $p$-子群正规）。
6. <a id="p-4-6"></a>$P=\langle x\rangle$，$Q=\langle y\rangle$，其中 $\operatorname{ord}x=5$，$\operatorname{ord}y=17$。
    - 【依据】[F-05](../foundations.md#f-05)（素数阶群由任一非单位元生成）；[F-01](../foundations.md#f-01)（$\operatorname{ord}x=\lvert\langle x\rangle\rvert$）。
7. <a id="p-4-7"></a>$P\cap Q=\{e\}$。
    - 【依据】[F-04](../foundations.md#f-04)（阶互素的有限子群交平凡），$\gcd(5,17)=1$。
8. <a id="p-4-8"></a>$xy=yx$。
    - 【依据】[G-06](../foundations.md#g-06)（两个交平凡的正规子群，元素彼此交换），由第 5、7 步。
9. <a id="p-4-9"></a>$\operatorname{ord}(xy)=85$。
    - 【依据】[G-09](../foundations.md#g-09)（交换且阶互素的两个元素，乘积的阶等于阶之积），由第 6、8 步。
10. <a id="p-4-10"></a>$\lvert\langle xy\rangle\rvert=85=\lvert G\rvert$，所以 $G=\langle xy\rangle$ 是循环群。
    - 【依据】[F-01](../foundations.md#f-01)（$\lvert\langle z\rangle\rvert=\operatorname{ord}z$）；有限集的子集与它等大则相等。

∎ 参见 [G-11](hw06-diff.md#g-11)。

---

## <a id="p-5"></a>(5)
**题：** 证明：175 阶群一定是交换群。

1. $175=5^2\cdot7$。
    - 【依据】直接计算。
2. $n_7\mid25$ 且 $n_7\equiv1\pmod7$；$n_7\in\{1,5,25\}$，而 $5\equiv5$、$25\equiv4\pmod7$，所以 $n_7=1$。
    - 【依据】Sylow 第三定理（$n_p\mid m$ 且 $n_p\equiv1\pmod p$）；直接计算。
3. $n_5\mid7$ 且 $n_5\equiv1\pmod5$；$n_5\in\{1,7\}$，而 $7\equiv2\pmod5$，所以 $n_5=1$。
    - 【依据】Sylow 第三定理；直接计算。
4. <a id="p-5-4"></a>取 $P\in\mathrm{Syl}_5(G)$、$Q\in\mathrm{Syl}_7(G)$，则 $\lvert P\rvert=25$，$\lvert Q\rvert=7$，且 $P,Q\trianglelefteq G$。
    - 【依据】Sylow 第一定理；[F-11](../foundations.md#f-11)（$n_p=1\iff$ Sylow $p$-子群正规）。
5. <a id="p-5-5"></a>$P\cap Q=\{e\}$。
    - 【依据】[F-04](../foundations.md#f-04)（阶互素的有限子群交平凡），$\gcd(25,7)=1$。
6. <a id="p-5-6"></a>$\lvert PQ\rvert=25\cdot7/1=175$，所以 $PQ=G$。
    - 【依据】[G-08(b)](../foundations.md#g-08)（$\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert$）；$PQ\subseteq G$ 且两者等大。
7. <a id="p-5-7"></a>$P$ 是交换群。
    - 【依据】[G-04(b)](../foundations.md#g-04)（$p^2$ 阶群交换），$\lvert P\rvert=5^2$。
8. <a id="p-5-8"></a>$Q$ 是交换群。
    - 【依据】[F-05](../foundations.md#f-05)（素数阶群循环），设 $Q=\langle w\rangle$；循环群交换（$w^iw^j=w^{i+j}=w^jw^i$，指数律）。
9. <a id="p-5-9"></a>对 $u\in P$、$v\in Q$：$uv=vu$。
    - 【依据】[G-06](../foundations.md#g-06)（两个交平凡的正规子群，元素彼此交换），由第 4、5 步。
10. 任取 $x,y\in G$，写 $x=u_1v_1$、$y=u_2v_2$（$u_i\in P$，$v_i\in Q$）。则 $xy=u_1v_1u_2v_2=u_1u_2v_1v_2$，$yx=u_2v_2u_1v_1=u_2u_1v_2v_1=u_1u_2v_1v_2$，所以 $xy=yx$。
    - 【依据】第 6 步（$G=PQ$，所以可以这样写）；第 9 步（$v_1u_2=u_2v_1$，$v_2u_1=u_1v_2$）；第 7、8 步（$u_2u_1=u_1u_2$，$v_2v_1=v_1v_2$）。

∎ 参见 [G-11](hw06-diff.md#g-11)。

---

## <a id="p-6"></a>(6)
**题：** 证明：24 阶群一定不是单群。

1. $24=2^3\cdot3$；$n_2\mid3$ 且 $n_2\equiv1\pmod2$，所以 $n_2\in\{1,3\}$。
    - 【依据】Sylow 第三定理（$n_p\mid m$ 且 $n_p\equiv1\pmod p$）；$1$ 和 $3$ 都是奇数。
2. 取 $P\in\mathrm{Syl}_2(G)$，则 $\lvert P\rvert=8$。
    - 【依据】Sylow 第一定理（Sylow 子群存在，阶为 $\lvert G\rvert$ 的 $p$-部分）。

情形 A：$n_2=1$。

3. <a id="p-6-3"></a>$P\trianglelefteq G$，且 $\{e\}\neq P\neq G$，所以 $G$ 不是单群。
    - 【依据】[F-11](../foundations.md#f-11)（$n_p=1\iff$ Sylow 子群正规）；$1<8<24$；单群的定义（没有非平凡真正规子群）。

情形 B：$n_2=3$。

4. <a id="p-6-4"></a>$G$ 以共轭作用于 $\mathrm{Syl}_2(G)$；这个作用只有一条轨道，且 $P$ 的稳定化子是 $N_G(P)$。
    - 【依据】[F-10](../foundations.md#f-10)（Sylow 子群的共轭仍是 Sylow 子群，所以作用定义良好）；Sylow 第二定理（任意两个 Sylow $2$-子群共轭，所以只有一条轨道）；正规化子的定义（$\operatorname{Stab}(P)=\{g:gPg^{-1}=P\}=N_G(P)$）。
5. <a id="p-6-5"></a>令 $H=N_G(P)$，则 $H$ 是子群，$[G:H]=3$，$\lvert H\rvert=8$。
    - 【依据】[F-09](../foundations.md#f-09)（$N_G(P)$ 是子群）；轨道-稳定化子定理（轨道长 $=[G:\operatorname{Stab}]$，而轨道就是整个 $\mathrm{Syl}_2(G)$，共 $n_2=3$ 个元素）；Lagrange（$\lvert H\rvert=24/3$）。
6. <a id="p-6-6"></a>$G$ 左乘作用于 $G/H$（3 个陪集），得到同态 $\rho:G\to\operatorname{Sym}(G/H)\cong S_3$，其核 $K=\bigcap_x xHx^{-1}$ 满足 $K\le H$、$K\trianglelefteq G$。
    - 【依据】[F-08](../foundations.md#f-08)（左乘作用于 $G/H$ 给出同态，核为 $\bigcap xHx^{-1}$，含于 $H$ 且正规）。
7. $K\neq G$。
    - 【依据】$K\le H$ 且 $\lvert H\rvert=8<24$（第 5、6 步）。
8. $G/K\cong\rho(G)\le S_3$，所以 $\lvert G/K\rvert$ 整除 $6$。
    - 【依据】第一同构定理（$G/\ker\rho\cong\rho(G)$）；同态像是子群；Lagrange（在 $S_3$ 中，$\lvert S_3\rvert=6$）。
9. $\lvert K\rvert=24/\lvert G/K\rvert\ge24/6=4>1$，所以 $K\neq\{e\}$。
    - 【依据】Lagrange（$\lvert G\rvert=\lvert K\rvert\cdot\lvert G/K\rvert$）；第 8 步。
10. $K$ 是 $G$ 的非平凡真正规子群，所以 $G$ 不是单群。
    - 【依据】第 6、7、9 步；单群的定义。

∎ 参见 [G-02](hw05-diff.md#g-02)（Sylow 版补丁）。

---

## <a id="p-7"></a>(7)
**题：** 设 $P$ 是有限群 $G$ 的 Sylow $p$-子群。证明：若 $P$ 的正规化子 $N_G(P)$ 是群 $G$ 的正规子群，则 $P$ 一定是群 $G$ 的正规子群。

记 $M=N_G(P)$，已知 $M\trianglelefteq G$。

1. <a id="p-7-1"></a>$M$ 是子群，$P\le M$，且 $P\trianglelefteq M$。
    - 【依据】[F-09](../foundations.md#f-09)（$N_G(H)$ 是子群，且 $H\trianglelefteq N_G(H)$）。
2. <a id="p-7-2"></a>$P\in\mathrm{Syl}_p(M)$。
    - 【依据】[F-10](../foundations.md#f-10)（$P\le M\le G$ 时，$G$ 的 Sylow 子群也是 $M$ 的 Sylow 子群）。
3. <a id="p-7-3"></a>$P$ 是 $M$ 唯一的 Sylow $p$-子群。
    - 【依据】[F-11](../foundations.md#f-11)（在群 $M$ 中：Sylow 子群正规 $\iff$ 它是唯一的），由第 1、2 步。
4. 任取 $g\in G$，则 $gPg^{-1}\le gMg^{-1}=M$。
    - 【依据】$P\le M$；$M\trianglelefteq G$（正规子群的定义）。
5. <a id="p-7-5"></a>$\lvert gPg^{-1}\rvert=\lvert P\rvert$，所以 $gPg^{-1}\in\mathrm{Syl}_p(M)$。
    - 【依据】[F-02](../foundations.md#f-02)（共轭把子群映成同阶子群）；第 2 步（$\lvert P\rvert$ 等于 $\lvert M\rvert$ 的 $p$-部分）；Sylow 子群的定义。
6. $gPg^{-1}=P$。
    - 【依据】第 3、5 步。
7. 由 $g$ 的任意性，$P\trianglelefteq G$。
    - 【依据】正规子群的定义。

∎ 参见 [G-22](hw06-diff.md#g-22)。

---

## <a id="p-8"></a>(8)
**题：** 设 $N$ 是有限群 $G$ 的正规子群，$p$ 是素数且不整除 $N$ 的指数 $[G:N]$。证明：(a) $N$ 的 Sylow $p$-子群同时也是 $G$ 的 Sylow $p$-子群；(b) $G$ 的 Sylow $p$-子群必包含在 $N$ 中，从而也是 $N$ 的 Sylow $p$-子群；(c) 设 $P$ 是 $G$ 的一个 Sylow $p$-子群，则 $G=N\cdot N_G(P)$。

记 $\lvert G\rvert=p^am$，$p\nmid m$。

**(a)**

1. $\lvert G\rvert=\lvert N\rvert\,[G:N]$。
    - 【依据】Lagrange 定理。
2. $p^a\mid\lvert N\rvert$。
    - 【依据】$p^a\mid\lvert N\rvert[G:N]$，且 $\gcd(p^a,[G:N])=1$（因为 $p\nmid[G:N]$）；Euclid 引理（$a\mid bc$ 且 $\gcd(a,c)=1$ ⇒ $a\mid b$）。
3. $\lvert N\rvert$ 的 $p$-部分恰为 $p^a$。
    - 【依据】若 $p^{a+1}\mid\lvert N\rvert$，由 $\lvert N\rvert\mid\lvert G\rvert$（Lagrange）得 $p^{a+1}\mid p^am$，即 $p\mid m$，矛盾；第 2 步。
4. 设 $Q\in\mathrm{Syl}_p(N)$，则 $\lvert Q\rvert=p^a$。
    - 【依据】Sylow 子群的定义；第 3 步。
5. $Q$ 是 $G$ 的 $p^a$ 阶子群，所以 $Q\in\mathrm{Syl}_p(G)$。
    - 【依据】Sylow 子群的定义（$p^a$ 是 $\lvert G\rvert$ 的 $p$-部分）。

**(b)**

6. <a id="p-8-6"></a>设 $P\in\mathrm{Syl}_p(G)$，$x\in P$，则 $\operatorname{ord}x=p^j$。
    - 【依据】[F-01](../foundations.md#f-01)（元素的阶整除群的阶，在 $P$ 中使用：$\operatorname{ord}x\mid p^a$）；算术基本定理。
7. <a id="p-8-7"></a>$\operatorname{ord}(xN)$ 整除 $p^j$，所以 $\operatorname{ord}(xN)=p^i$。
    - 【依据】[F-12](../foundations.md#f-12)（商群中 $\operatorname{ord}(xN)\mid\operatorname{ord}x$）；算术基本定理。
8. <a id="p-8-8"></a>$\operatorname{ord}(xN)$ 整除 $\lvert G/N\rvert=[G:N]$。
    - 【依据】[F-01](../foundations.md#f-01)（有限群中元素的阶整除群的阶），在群 $G/N$ 中使用。
9. $i=0$，即 $xN=N$，所以 $x\in N$。
    - 【依据】第 7、8 步：$p^i\mid[G:N]$ 而 $p\nmid[G:N]$；陪集相等的判别（$xN=eN\iff x\in N$）。
10. $P\le N$；且 $\lvert P\rvert=p^a$ 恰为 $\lvert N\rvert$ 的 $p$-部分，所以 $P\in\mathrm{Syl}_p(N)$。
    - 【依据】第 9 步（$x\in P$ 任意）；第 3 步；Sylow 子群的定义。

**(c)**

11. 任取 $g\in G$，则 $gPg^{-1}\le gNg^{-1}=N$。
    - 【依据】第 10 步（$P\le N$）；$N\trianglelefteq G$。
12. <a id="p-8-12"></a>$gPg^{-1}\in\mathrm{Syl}_p(N)$。
    - 【依据】[F-02](../foundations.md#f-02)（共轭保持子群的阶）；第 10 步（$\lvert P\rvert$ 等于 $\lvert N\rvert$ 的 $p$-部分）；Sylow 子群的定义。
13. 存在 $n\in N$，使 $gPg^{-1}=nPn^{-1}$。
    - 【依据】Sylow 第二定理（在群 $N$ 中，任意两个 Sylow $p$-子群共轭），用于 $P$ 与 $gPg^{-1}$。
14. $(n^{-1}g)P(n^{-1}g)^{-1}=n^{-1}(gPg^{-1})n=n^{-1}(nPn^{-1})n=P$，所以 $n^{-1}g\in N_G(P)$。
    - 【依据】$(n^{-1}g)^{-1}=g^{-1}n$；第 13 步；正规化子的定义。
15. $g=n\cdot(n^{-1}g)\in N\cdot N_G(P)$，所以 $G\subseteq N\cdot N_G(P)$；而 $N\cdot N_G(P)\subseteq G$，故 $G=N\cdot N_G(P)$。
    - 【依据】第 14 步；$N$ 与 $N_G(P)$ 都含于 $G$，$G$ 对乘法封闭。

∎ 参见 [G-20](hw06-diff.md#g-20)、[G-21](hw06-diff.md#g-21)。

---

## <a id="p-9"></a>(9)
**题：** 证明：六阶群要么同构于循环群 $\mathbb Z_6$，要么同构于对称群 $S_3$。

1. 存在 $a,b\in G$，$\operatorname{ord}a=3$，$\operatorname{ord}b=2$。
    - 【依据】Cauchy 定理（素数整除 $\lvert G\rvert$ ⇒ 有该阶元素），$3\mid6$，$2\mid6$。
2. <a id="p-9-2"></a>令 $A=\langle a\rangle$，则 $A=\{e,a,a^2\}$（三者互异），$\lvert A\rvert=3$，$[G:A]=2$。
    - 【依据】[F-01](../foundations.md#f-01)（$\langle a\rangle=\{e,a,\dots,a^{\operatorname{ord}a-1}\}$ 且互异）；Lagrange（$[G:A]=6/3$）。
3. <a id="p-9-3"></a>$A\trianglelefteq G$。
    - 【依据】[F-03](../foundations.md#f-03)（指数为 2 的子群必正规）。
4. <a id="p-9-4"></a>$b\notin A$。
    - 【依据】若 $b\in A$，由 [F-01](../foundations.md#f-01)（元素的阶整除群的阶，在 $A$ 中使用）得 $2\mid3$，矛盾。
5. $G=A\sqcup Ab=\{e,a,a^2,b,ab,a^2b\}$，这六个元素互不相同。
    - 【依据】陪集划分（右陪集两两不交，每个含 $\lvert A\rvert=3$ 个元素，所以恰有 $6/3=2$ 个）；$A$ 是其一；$Ab\neq A$（因为 $b\in Ab$ 而 $b\notin A$，第 4 步）；右乘 $b$ 是双射，所以 $ab,a^2b,b$ 互异。
6. <a id="p-9-6"></a>$bab^{-1}\in\{a,a^2\}$。
    - 【依据】第 3 步（$A$ 正规，所以 $bab^{-1}\in A$）；[F-02](../foundations.md#f-02)（共轭保持元素的阶，所以 $\operatorname{ord}(bab^{-1})=3$）；$A$ 中阶为 3 的元素只有 $a,a^2$（$e$ 的阶为 1）。

情形 1：$bab^{-1}=a$。

7. $ba=ab$。
    - 【依据】等式两边右乘 $b$。
8. <a id="p-9-8"></a>$\operatorname{ord}(ab)=6$。
    - 【依据】[G-09](../foundations.md#g-09)（交换且阶互素的两个元素，乘积的阶等于阶之积），$\gcd(3,2)=1$。
9. <a id="p-9-9"></a>$G=\langle ab\rangle\cong\mathbb Z_6$。
    - 【依据】[F-01](../foundations.md#f-01)（$\lvert\langle ab\rangle\rvert=\operatorname{ord}(ab)=6=\lvert G\rvert$）；[F-14](../foundations.md#f-14)（$n$ 阶循环群同构于 $\mathbb Z_n$）。

情形 2：$bab^{-1}=a^2$。

10. <a id="p-9-10"></a>$a^2=a^{-1}$，所以 $ba=a^{-1}b$。
    - 【依据】[F-01](../foundations.md#f-01)（$a^3=e$，所以 $a^2\cdot a=e$）；第 6 步的等式两边右乘 $b$。
11. 对 $k\ge0$：$ba^k=a^{-k}b$。
    - 【依据】对 $k$ 归纳：$k=0$ 时两边都是 $b$；$ba^{k+1}=(ba^k)a=a^{-k}(ba)=a^{-k}a^{-1}b=a^{-(k+1)}b$（用第 10 步）。
12. 对 $i,k\in\{0,1,2\}$、$j,l\in\{0,1\}$：$(a^ib^j)(a^kb^l)=a^{i+(-1)^jk}b^{j+l}$。
    - 【依据】$j=0$ 时由指数律；$j=1$ 时 $a^i(ba^k)b^l=a^ia^{-k}bb^l$（第 11 步）。
13. 在 $S_3$ 中取 $r=(1\,2\,3)$、$s=(1\,2)$，则 $\operatorname{ord}r=3$，$\operatorname{ord}s=2$，$srs^{-1}=r^{-1}$，且 $S_3=\{r^is^j:0\le i\le2,\ 0\le j\le1\}$，六个元素互异。
    - 【依据】直接计算（置换从右往左合成，$s^{-1}=s$）：$srs^{-1}$ 把 $1\mapsto3$、$3\mapsto2$、$2\mapsto1$，即 $(1\,3\,2)=r^{-1}$；对 $S_3$、$\langle r\rangle$、$s$ 重复第 2、4、5 步的论证（$\lvert S_3\rvert=6$，$\lvert\langle r\rangle\rvert=3$，$s\notin\langle r\rangle$）。
14. 在 $S_3$ 中也有 $(r^is^j)(r^ks^l)=r^{i+(-1)^jk}s^{j+l}$。
    - 【依据】第 10–12 步只用到了 $\operatorname{ord}a=3$、$\operatorname{ord}b=2$ 与 $ba=a^{-1}b$；而 $r,s$ 满足同样的关系（第 13 步：$srs^{-1}=r^{-1}$ 即 $sr=r^{-1}s$）。
15. 定义 $f:G\to S_3$，$f(a^ib^j)=r^is^j$（$0\le i\le2$，$0\le j\le1$），它是双射。
    - 【依据】第 5 步（$G$ 中每个元素唯一地写成 $a^ib^j$，所以 $f$ 定义良好）；第 13 步（$S_3$ 中每个元素唯一地写成 $r^is^j$）。
16. <a id="p-9-16"></a>$f$ 保持乘法：$f\big((a^ib^j)(a^kb^l)\big)=r^{i+(-1)^jk}s^{j+l}=(r^is^j)(r^ks^l)=f(a^ib^j)f(a^kb^l)$。
    - 【依据】第 12、14 步；指数先分别按模 3、模 2 化简，而 $a$ 与 $r$、$b$ 与 $s$ 的化简方式相同（[F-01](../foundations.md#f-01)：$x^i=x^{i'}\iff i\equiv i'\pmod{\operatorname{ord}x}$，且 $\operatorname{ord}a=\operatorname{ord}r=3$，$\operatorname{ord}b=\operatorname{ord}s=2$）。
17. $G\cong S_3$。
    - 【依据】第 15、16 步；同构的定义（保持乘法的双射）。
18. 所以 6 阶群要么同构于 $\mathbb Z_6$，要么同构于 $S_3$。
    - 【依据】第 6 步只有这两种情形；第 9、17 步。

∎ 参见 [G-23](hw06-diff.md#g-23)。

---

## <a id="p-10"></a>(10)
**题：** 设 $G_1,G_2,G_3$ 是群。(a) 证明：有群同构 $G_1\times G_2\cong G_2\times G_1$。(b) 证明：有群同构 $(G_1\times G_2)\times G_3\cong G_1\times(G_2\times G_3)$。(c) 证明：若 $G=G_1\times G_2$ 是内直积，则有群同构 $G/G_1\cong G_2$，$G/G_2\cong G_1$。

**(a)**

1. 定义 $\tau:G_1\times G_2\to G_2\times G_1$，$\tau(g_1,g_2)=(g_2,g_1)$。则 $\tau((g_1,g_2)(h_1,h_2))=\tau(g_1h_1,g_2h_2)=(g_2h_2,g_1h_1)=(g_2,g_1)(h_2,h_1)=\tau(g_1,g_2)\tau(h_1,h_2)$。
    - 【依据】外直积的逐分量运算（在两个直积中各用一次）。
2. $\tau'(g_2,g_1)=(g_1,g_2)$ 满足 $\tau'\circ\tau=\mathrm{id}$、$\tau\circ\tau'=\mathrm{id}$，所以 $\tau$ 是双射。
    - 【依据】直接计算；有双侧逆的映射是双射。
3. $\tau$ 是同构。
    - 【依据】第 1、2 步；同构的定义。

**(b)**

4. 定义 $\sigma((g_1,g_2),g_3)=(g_1,(g_2,g_3))$。则 $\sigma\big(((g_1,g_2),g_3)((h_1,h_2),h_3)\big)=\sigma((g_1h_1,g_2h_2),g_3h_3)=(g_1h_1,(g_2h_2,g_3h_3))=(g_1,(g_2,g_3))\,(h_1,(h_2,h_3))$。
    - 【依据】外直积的逐分量运算（外层、内层各用一次）。
5. $\sigma'(g_1,(g_2,g_3))=((g_1,g_2),g_3)$ 是 $\sigma$ 的双侧逆，所以 $\sigma$ 是双射。
    - 【依据】直接计算；有双侧逆的映射是双射。
6. $\sigma$ 是同构。
    - 【依据】第 4、5 步；同构的定义。

**(c)** 内直积的含义：$G_1,G_2\trianglelefteq G$，$G_1\cap G_2=\{e\}$，$G=G_1G_2$。

7. <a id="p-10-7"></a>每个 $g\in G$ 唯一地写成 $g=g_1g_2$（$g_1\in G_1$，$g_2\in G_2$）。
    - 【依据】$G=G_1G_2$ 给出存在性；[F-13](../foundations.md#f-13)（交平凡时 $hk$ 的表示唯一）给出唯一性。
8. <a id="p-10-8"></a>对 $g_1\in G_1$、$g_2\in G_2$：$g_1g_2=g_2g_1$。
    - 【依据】[G-06](../foundations.md#g-06)（两个交平凡的正规子群，元素彼此交换）。
9. 定义 $\pi_2(g_1g_2)=g_2$、$\pi_1(g_1g_2)=g_1$，它们是定义良好的映射 $G\to G_2$、$G\to G_1$。
    - 【依据】第 7 步（表示唯一）。
10. $(g_1g_2)(h_1h_2)=(g_1h_1)(g_2h_2)$，所以 $\pi_2$ 与 $\pi_1$ 都是同态。
    - 【依据】第 8 步（$g_2h_1=h_1g_2$）；第 7 步（右边就是这个元素的唯一表示，$g_1h_1\in G_1$，$g_2h_2\in G_2$）。
11. $\pi_2$ 是满射（$\pi_2(e\,g_2)=g_2$），且 $\ker\pi_2=\{g_1e:g_1\in G_1\}=G_1$。
    - 【依据】第 9 步；$\pi_2(g_1g_2)=e\iff g_2=e$。
12. $G/G_1\cong G_2$。
    - 【依据】第一同构定理（满同态 $\varphi:G\to H$ ⇒ $G/\ker\varphi\cong H$），用于 $\pi_2$。
13. $\pi_1$ 是满射（$\pi_1(g_1e)=g_1$），且 $\ker\pi_1=\{e\,g_2:g_2\in G_2\}=G_2$。
    - 【依据】第 9 步；$\pi_1(g_1g_2)=e\iff g_1=e$。
14. $G/G_2\cong G_1$。
    - 【依据】第一同构定理，用于 $\pi_1$。

∎ 参见 [G-08](hw06-diff.md#patch-g-08)（v0.2 补丁）。

---

## <a id="p-11"></a>(11)
**题：** 给出群的直积 $\mathbb Z_6\oplus\mathbb Z_9$ 的所有 9 阶元素。

1. <a id="p-11-1"></a>对 $(a,b)\in\mathbb Z_6\oplus\mathbb Z_9$：$\operatorname{ord}(a,b)=\operatorname{lcm}(\operatorname{ord}a,\operatorname{ord}b)$。
    - 【依据】[G-10(i)](hw06-diff.md#g-10)（直积中元素的阶等于各分量阶的最小公倍数）。
2. <a id="p-11-2"></a>$\operatorname{ord}a\mid6$，$\operatorname{ord}b\mid9$。
    - 【依据】[F-01](../foundations.md#f-01)（有限群中元素的阶整除群的阶）。
3. 若 $\operatorname{ord}b\in\{1,3\}$，则 $\operatorname{lcm}(\operatorname{ord}a,\operatorname{ord}b)$ 整除 $6$，不等于 $9$。
    - 【依据】$\operatorname{ord}a\mid6$、$\operatorname{ord}b\mid3\mid6$，所以 $6$ 是公倍数，$\operatorname{lcm}$ 整除 $6$（初等数论：公倍数是 $\operatorname{lcm}$ 的倍数）；$9\nmid6$。
4. 所以 $\operatorname{ord}(a,b)=9$ 时必有 $\operatorname{ord}b=9$。
    - 【依据】第 2 步（$\operatorname{ord}b\in\{1,3,9\}$）；第 3 步。
5. 当 $\operatorname{ord}b=9$ 时：$\operatorname{lcm}(\operatorname{ord}a,9)=9\iff\operatorname{ord}a\mid9\iff\operatorname{ord}a\in\{1,3\}$。
    - 【依据】初等数论（$\operatorname{lcm}(x,9)=9\iff x\mid9$）；第 2 步（$\operatorname{ord}a$ 同时整除 $6$ 和 $9$，即整除 $3$）。
6. $\operatorname{ord}(a,b)=9\iff\operatorname{ord}b=9$ 且 $\operatorname{ord}a\in\{1,3\}$。
    - 【依据】第 1、4、5 步。
7. <a id="p-11-7"></a>在 $\mathbb Z_6$ 中，$a=0,1,2,3,4,5$ 的阶依次为 $1,6,3,2,3,6$，所以 $\operatorname{ord}a\in\{1,3\}\iff a\in\{0,2,4\}$。
    - 【依据】[F-06](../foundations.md#f-06)（$\mathbb Z_n$ 中 $\operatorname{ord}b=n/\gcd(b,n)$）；直接计算 $\gcd(a,6)=6,1,2,3,2,1$。
8. <a id="p-11-8"></a>在 $\mathbb Z_9$ 中，$\operatorname{ord}b=9\iff\gcd(b,9)=1\iff b\in\{1,2,4,5,7,8\}$。
    - 【依据】[F-06](../foundations.md#f-06)（$\operatorname{ord}b=9/\gcd(b,9)$）；直接计算。
9. 全部 9 阶元为 $\{(a,b):a\in\{0,2,4\},\ b\in\{1,2,4,5,7,8\}\}$，共 $3\times6=18$ 个。
    - 【依据】第 6、7、8 步。

∎ 参见 [G-24](hw06-diff.md#g-24)（计数校验：$27-9=18$）。

---

## <a id="p-12"></a>(12)
**题：** 证明：整数加法群的直积 $\mathbb Z\oplus\mathbb Z$ 不是循环群。

1. 反设 $\mathbb Z\oplus\mathbb Z=\langle(a,b)\rangle$，即每个元素都形如 $k(a,b)=(ka,kb)$，$k\in\mathbb Z$。
    - 【依据】循环群的定义（加法记号）；外直积的逐分量运算。
2. 存在 $m\in\mathbb Z$ 使 $(1,0)=(ma,mb)$，即 $ma=1$，$mb=0$。
    - 【依据】第 1 步，用于元素 $(1,0)$。
3. $m\neq0$，从而 $b=0$。
    - 【依据】若 $m=0$ 则 $ma=0\neq1$；$\mathbb Z$ 中没有零因子（$mb=0$ 且 $m\neq0$ ⇒ $b=0$）。
4. 存在 $n\in\mathbb Z$ 使 $(0,1)=(na,nb)$，即 $nb=1$。
    - 【依据】第 1 步，用于元素 $(0,1)$。
5. 由第 3 步 $nb=n\cdot0=0\neq1$，与第 4 步矛盾。所以 $\mathbb Z\oplus\mathbb Z$ 不是循环群。
    - 【依据】第 3、4 步。

∎ 参见 [G-10](hw06-diff.md#g-10)。

---

## <a id="p-13"></a>(13)
**题：** 设有群同构 $G_1\cong G_1'$，$G_2\cong G_2'$。证明：群的直积 $G_1\times G_2$ 与 $G_1'\times G_2'$ 群同构。

1. 取同构 $\varphi:G_1\to G_1'$、$\psi:G_2\to G_2'$，定义 $\Phi(g_1,g_2)=(\varphi(g_1),\psi(g_2))$。
    - 【依据】题设（这样的同构存在）。
2. $\Phi((g_1,g_2)(h_1,h_2))=\Phi(g_1h_1,g_2h_2)=(\varphi(g_1)\varphi(h_1),\psi(g_2)\psi(h_2))=\Phi(g_1,g_2)\Phi(h_1,h_2)$。
    - 【依据】外直积的逐分量运算；$\varphi,\psi$ 是同态。
3. $\Phi'(x,y)=(\varphi^{-1}(x),\psi^{-1}(y))$ 是 $\Phi$ 的双侧逆，所以 $\Phi$ 是双射。
    - 【依据】$\varphi,\psi$ 是双射，有逆映射；直接计算 $\Phi'\circ\Phi=\mathrm{id}$、$\Phi\circ\Phi'=\mathrm{id}$。
4. $\Phi$ 是同构。
    - 【依据】第 2、3 步；同构的定义。

---

## <a id="p-14"></a>(14)
**题：** 设 $\mathbb R^*$ 是非零实数乘法群，$\mathbb R^+$ 是正实数乘法群。证明：$\mathbb R^*$ 是 $\mathbb R^+$ 与二次单位根群 $U_2=\{\pm1\}$ 的直积。

1. $\mathbb R^+$ 与 $U_2$ 都是 $\mathbb R^*$ 的子群。
    - 【依据】子群判别法（非空且对 $xy^{-1}$ 封闭）：两个正数之商为正数；$U_2$ 中 $(\pm1)(\pm1)^{-1}\in\{\pm1\}$。
2. $\mathbb R^+,U_2\trianglelefteq\mathbb R^*$。
    - 【依据】$\mathbb R^*$ 是交换群，交换群的子群都正规。
3. $\mathbb R^+\cap U_2=\{1\}$。
    - 【依据】$-1<0$，所以 $-1\notin\mathbb R^+$。
4. 任意 $x\in\mathbb R^*$ 可写成 $x=\lvert x\rvert\cdot\operatorname{sgn}(x)$，其中 $\lvert x\rvert\in\mathbb R^+$，$\operatorname{sgn}(x)\in U_2$；所以 $\mathbb R^*=\mathbb R^+U_2$。
    - 【依据】$x\neq0$ 时 $\lvert x\rvert>0$；$\operatorname{sgn}(x)=x/\lvert x\rvert\in\{\pm1\}$。
5. <a id="p-14-5"></a>$\mathbb R^*$ 是 $\mathbb R^+$ 与 $U_2$ 的内直积，且 $\Phi:\mathbb R^+\times U_2\to\mathbb R^*$，$\Phi(r,u)=ru$ 是同构，逆映射为 $x\mapsto(\lvert x\rvert,\operatorname{sgn}x)$。
    - 【依据】第 2–4 步；内直积的定义；[G-08(a)](../foundations.md#g-08)（交平凡、乘积为全群的两个正规子群 $H,K$ 给出同构 $H\times K\cong G$）。

∎ 参见 [G-08](hw06-diff.md#patch-g-08)（v0.2 补丁）。

---

## <a id="p-15"></a>(15)
**题：** 证明：复数加法群 $\mathbb C$ 同构于群的直积 $\mathbb R\oplus\mathbb R$，其中 $\mathbb R$ 是实数加法群。

1. 定义 $f:\mathbb C\to\mathbb R\oplus\mathbb R$，$f(a+bi)=(a,b)$，它定义良好。
    - 【依据】每个复数唯一地写成 $a+bi$（$a,b\in\mathbb R$），即实部与虚部唯一。
2. $f((a+bi)+(c+di))=f((a+c)+(b+d)i)=(a+c,b+d)=(a,b)+(c,d)$。
    - 【依据】复数加法的定义；外直积的逐分量运算。
3. $f$ 是单射。
    - 【依据】$f(a+bi)=f(c+di)$ ⇒ $(a,b)=(c,d)$ ⇒ $a=c$，$b=d$（有序对相等的定义）⇒ $a+bi=c+di$。
4. $f$ 是满射。
    - 【依据】任意 $(a,b)\in\mathbb R\oplus\mathbb R$ 是 $a+bi$ 的像。
5. $f$ 是同构，$\mathbb C\cong\mathbb R\oplus\mathbb R$。
    - 【依据】第 2–4 步；同构的定义。
