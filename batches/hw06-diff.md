# 第六次作业 · 中层引理 Diff（对 v0.1：G-01~G-16）

> 输入：《抽象代数第六次作业》(2026-10-29) 共 15 题，只有题目、没有解答，所以先给出严谨证明（见附录）再提取。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×8（G-17~G-24）｜UPGRADE ×2（G-10、G-11）｜PATCH ×5（G-02、G-03、G-08、G-14、反例池）｜SKIP 6 项（(4)、(10)(a)(b)、(13)、(14)、(15)）。
> 每张卡与每个补丁都附有"详细证明"（编号步骤 + 依据）；依据中的 F-xx 与部分 G-xx 的证明见 `foundations.md`。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | Cauchy 取 2 阶元 $b$；左正则表示下 $\lambda_b$ 是 $n$ 个不交对换之积，$n$ 奇 ⇒ 奇置换；$\ker(\mathrm{sgn}\circ\lambda)$ 指数 2 | 正则表示中元素的轮换型；含奇置换 ⇒ 指数 2 | ADD [G-17](#g-17) |
| <a id="tbl-2"></a>(2) | $G$ 共轭作用于非正规子群集合，每条轨道长 $[G:N_G(H)]$ 是 $p$ 的正幂 | 不动点同余；不动点 = 正规子群 | ADD [G-18](#g-18)，PATCH [G-14](../lemma-library.md#g-14) |
| <a id="tbl-3"></a>(3) | ⇒ Lagrange；⇐ 若素数 $q\neq p$ 整除 $\lvert G\rvert$，Cauchy 给出 $q$ 阶元 | Cauchy 需要有限性 | ADD [G-19](#g-19) |
| <a id="tbl-4"></a>(4) | $85=5\cdot17$，$5\nmid16$ | — | SKIP（[G-11](#g-11) 实例） |
| <a id="tbl-5"></a>(5) | $n_7\in\{1,5,25\}\cap(1+7\mathbb Z)=\{1\}$，$n_5\in\{1,7\}\cap(1+5\mathbb Z)=\{1\}$，内直积 | Sylow 全正规 ⇒ 内直积；$p^2$ 阶群交换 | UPGRADE [G-11](#g-11) |
| <a id="tbl-6"></a>(6) | $n_2\in\{1,3\}$；$n_2=3$ 时 $N_G(P)$ 指数 3，$24\nmid3!$ | 用 Sylow 计数造出小指数子群 | PATCH [G-02](hw05-diff.md#g-02) |
| <a id="tbl-7"></a>(7) | $gPg^{-1}\le N_G(P)$，$P$ 是 $N_G(P)$ 唯一的 Sylow 子群 | 正规 Sylow ⇔ 唯一 Sylow | ADD [G-22](#g-22)，PATCH [G-03](../foundations.md#g-03) |
| <a id="tbl-8ab"></a>(8)(a)(b) | (a) 比较 $p$-部分；(b) $xN$ 的阶同时整除 $\operatorname{ord}(x)$ 与 $[G:N]$ | 商群中阶的整除关系 | ADD [G-20](#g-20) |
| <a id="tbl-8c"></a>(8)(c) | Frattini：$gPg^{-1}=nPn^{-1}$，$n\in N$ | 共轭必须在 $N$ 内完成 | ADD [G-21](#g-21) |
| <a id="tbl-9"></a>(9) | $a$ 为 3 阶、$b$ 为 2 阶，$bab^{-1}=a^{\pm1}$ | $k^2\equiv1\pmod p\Rightarrow k\equiv\pm1$；由关系定出乘法表 | ADD [G-23](#g-23) |
| <a id="tbl-10ab"></a>(10)(a)(b) | 交换坐标 / 重组坐标 | — | SKIP |
| <a id="tbl-10c"></a>(10)(c) | 投影 $G_1\times G_2\to G_2$ 的核为 $G_1$ | 补子同构于商 | PATCH [G-08](../foundations.md#g-08) |
| <a id="tbl-11"></a>(11) | $\operatorname{ord}(a,b)=9\iff\operatorname{ord}b=9$ 且 $\operatorname{ord}a\in\{1,3\}$，共 $3\times6=18$ 个 | 解数相乘再做差分 | ADD [G-24](#g-24) |
| <a id="tbl-12"></a>(12) | $\mathbb Z\times0$ 与 $0\times\mathbb Z$ 交平凡，但 $\mathbb Z$ 中任两个非零子群交非零 | 循环群的商仍循环 | UPGRADE [G-10](#g-10) |
| <a id="tbl-13"></a>(13) | $\varphi\times\psi$ | — | SKIP |
| <a id="tbl-14"></a>(14) | 交换群中 $\mathbb R^+\cap U_2=\{1\}$，$\mathbb R^+U_2=\mathbb R^*$ | 交换群中正规性自动成立 | SKIP（并入 [G-08](#patch-g-08) 补丁） |
| <a id="tbl-15"></a>(15) | $a+bi\mapsto(a,b)$ | — | SKIP |

---

## 1. ADD

### <a id="g-17"></a>[ADD] G-17 [证正规] Sylow 2-子群循环 ⇒ 指数 2 正规子群（正则表示奇置换判别）
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-17)

<details><summary>被引用于 11 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (1)](#tbl-1) · [G-03 补丁](#patch-g-03) · [反例池补丁](#patch-pool) · [附录 (1)](#app-1)

**hw06 逐步**：[(1)](hw06-stepwise.md#p-1)

**hw05 Diff**：[拆解表 (S3)](hw05-diff.md#tbl-s3) · [G-17 补丁](hw05-diff.md#patch-g-17) · [反例池补丁](hw05-diff.md#patch-pool) · [附录 (S3)](hw05-diff.md#app-s3)

**hw05 逐步**：[(S3)](hw05-stepwise.md#p-s3)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 为有限群，其 Sylow 2-子群非平凡且循环（等价：存在 $g\in G$，$\operatorname{ord}(g)$ 为偶数且 $\lvert G\rvert/\operatorname{ord}(g)$ 为奇数）。则 $N=\ker(\mathrm{sgn}\circ\lambda)$ 是 $G$ 的指数 2 正规子群，其中 $\lambda:G\to S_{\lvert G\rvert}$ 为左正则表示。
  - 特例：$\lvert G\rvert=2n$，$n$ 奇 ⇒ 存在指数 2 正规子群 $N$，且 $N$ 恰为 $G$ 中全体奇数阶元素（由 [G-20](#g-20)），从而 $N\operatorname{char}G$；$n>1$ 时 $G$ 非单。
  - 推论（正规 2-补）：若 Sylow 2-子群循环且阶为 $2^a$，则存在奇数阶正规子群 $O$，$[G:O]=2^a$。
- **考场触发信号：** 题干给出 $\lvert G\rvert=2n$（$n$ 奇）或 $\lvert G\rvert=4k+2$；要求"证明非单"或"证明有指数 2 子群"；已知 Sylow 2-子群为 $\mathbb Z_2$、$\mathbb Z_4$ 等循环群。
- **一句话复现锚点：** 取 Sylow 2-子群的生成元 $g$，$\operatorname{ord}(g)=2^a$。$\lambda_g$ 的轨道是右陪集 $\langle g\rangle x$，所以 $\lambda_g$ 是 $m=\lvert G\rvert/2^a$（奇数）个互不相交的 $2^a$-轮换之积，$\mathrm{sgn}(\lambda_g)=(-1)^{(2^a-1)m}=-1$。于是 $\mathrm{sgn}\circ\lambda:G\to\{\pm1\}$ 满射，其核指数为 2。

- **详细证明：**

    **主命题**（设 Sylow 2-子群 $P=\langle g\rangle$ 非平凡且循环，$\lvert P\rvert=2^a$，$a\ge1$）

    1. <a id="g-17-1"></a>$\operatorname{ord}g=2^a$，且 $m'=\lvert G\rvert/2^a$ 为奇数。
        - 【依据】[F-01](../foundations.md#f-01)（$\operatorname{ord}g=\lvert\langle g\rangle\rvert=\lvert P\rvert$）；Sylow 子群的定义（$\lvert P\rvert$ 是 $\lvert G\rvert$ 的 2-部分，所以 $\lvert G\rvert/\lvert P\rvert$ 为奇数）。
    2. <a id="g-17-2"></a>对 $G$ 的元素编号，左正则表示 $\lambda:G\to\operatorname{Sym}(G)\cong S_{\lvert G\rvert}$ 是单同态。
        - 【依据】[F-08](../foundations.md#f-08)（左乘作用给出的左正则表示是单同态）；编号给出 $\operatorname{Sym}(G)\cong S_{\lvert G\rvert}$。
    3. <a id="g-17-3"></a>$\mathrm{sgn}(\lambda_g)=(-1)^{(2^a-1)m'}=-1$。
        - 【依据】[F-20](../foundations.md#f-20)（$\operatorname{ord}g=m$ 时 $\lambda_g$ 是 $\lvert G\rvert/m$ 个不交 $m$-轮换之积，符号为 $(-1)^{(m-1)\lvert G\rvert/m}$），取 $m=2^a$；$2^a-1$ 与 $m'$ 都是奇数。
    4. $\varphi=\mathrm{sgn}\circ\lambda:G\to\{\pm1\}$ 是满同态。
        - 【依据】同态的复合是同态；$\varphi(g)=-1$（第 3 步），$\varphi(e)=1$。
    5. $N=\ker\varphi$ 是 $G$ 的正规子群，且 $[G:N]=2$。
        - 【依据】同态的核是正规子群；第一同构定理（$G/N\cong\{\pm1\}$）；商群的阶等于指数。

    **条件等价**

    6. <a id="g-17-6"></a>若 Sylow 2-子群 $P=\langle g\rangle$ 非平凡且循环，则 $\operatorname{ord}g=\lvert P\rvert$ 为偶数，$\lvert G\rvert/\operatorname{ord}g=[G:P]$ 为奇数。
        - 【依据】[F-01](../foundations.md#f-01)；Sylow 子群的定义（$\lvert P\rvert$ 是 $\lvert G\rvert$ 的 2-部分，且 $\lvert P\rvert>1$）。
    7. 反之设 $t=\operatorname{ord}g$ 为偶数且 $\lvert G\rvert/t$ 为奇数。写 $t=2^at'$，$t'$ 奇，则 $a\ge1$，且 $2^a$ 是 $\lvert G\rvert$ 的 2-部分。
        - 【依据】$\lvert G\rvert=2^a\cdot t'\cdot(\lvert G\rvert/t)$，后两个因子都是奇数；$t$ 为偶数所以 $a\ge1$。
    8. <a id="g-17-8"></a>$h=g^{t'}$ 的阶为 $2^a$，所以 $\langle h\rangle$ 是 $2^a$ 阶循环子群，即一个非平凡循环的 Sylow 2-子群。
        - 【依据】$h^k=e\iff t\mid t'k\iff2^a\mid k$（[F-01](../foundations.md#f-01)；两边约去 $t'$）；[F-01](../foundations.md#f-01)（$\lvert\langle h\rangle\rvert=\operatorname{ord}h$）；Sylow 子群的定义。

    **胶水②**

    9. 若 $H\le S_n$ 含奇置换 $\sigma$，则 $\mathrm{sgn}\vert_H:H\to\{\pm1\}$ 是满同态，$H\cap A_n=\ker(\mathrm{sgn}\vert_H)$ 在 $H$ 中指数为 2。
        - 【依据】置换奇偶性定理（$\mathrm{sgn}$ 是同态）；$\mathrm{sgn}(\sigma)=-1$，$\mathrm{sgn}(\mathrm{id})=1$；$A_n=\ker\mathrm{sgn}$（定义）；第一同构定理。

    **特例：$\lvert G\rvert=2n$，$n$ 奇**

    10. <a id="g-17-10"></a>Sylow 2-子群的阶为 2，非平凡且循环，所以由主命题存在指数 2 的正规子群 $N$，$\lvert N\rvert=n$。
        - 【依据】Sylow 第一定理（存在 Sylow 2-子群，阶为 2）；[F-05](../foundations.md#f-05)（素数阶群循环）；第 1–5 步；Lagrange。
    11. <a id="g-17-11"></a>$N$ 中每个元素的阶整除 $n$，因而是奇数。
        - 【依据】[F-01](../foundations.md#f-01)（有限群中元素的阶整除群的阶），用于 $N$。
    12. <a id="g-17-12"></a>$G$ 中任一奇数阶元素都在 $N$ 中。
        - 【依据】[G-20](#g-20) 推论 3（$[G:N]=2$ ⇒ 奇数阶元素都在 $N$ 中）。
    13. $N=\{x\in G:\operatorname{ord}x\text{ 为奇数}\}$。
        - 【依据】第 11、12 步。
    14. <a id="g-17-14"></a>对 $G$ 的任一自同构 $\sigma$，$\sigma(N)=N$，所以 $N\operatorname{char}G$。
        - 【依据】[F-15](../foundations.md#f-15)（同构保持元素的阶），所以 $\sigma$ 把奇数阶元素映成奇数阶元素，$\sigma(N)\subseteq N$；$\sigma$ 是单射，$\sigma(N)$ 与 $N$ 等大；特征子群的定义。
    15. $n>1$ 时 $\{e\}\neq N\neq G$，所以 $G$ 不是单群。
        - 【依据】$\lvert N\rvert=n>1$，$[G:N]=2$；单群的定义。

    **推论（正规 2-补）**：若 Sylow 2-子群循环且阶为 $2^a$（$a\ge0$），则存在奇数阶正规子群 $O$，$[G:O]=2^a$。对 $a$ 归纳。

    16. $a=0$ 时取 $O=G$：$\lvert G\rvert$ 为奇数，$[G:O]=1=2^0$。
        - 【依据】Sylow 子群的定义（2-部分为 1 即 $\lvert G\rvert$ 为奇数）。
    17. 设 $a\ge1$，且结论对 Sylow 2-子群阶为 $2^{a-1}$ 的群成立。由主命题得指数 2 的正规子群 $N$，$\lvert N\rvert=\lvert G\rvert/2$ 的 2-部分为 $2^{a-1}$。
        - 【依据】第 1–5 步；Lagrange。
    18. <a id="g-17-18"></a>$N$ 的任一 Sylow 2-子群 $Q$ 是循环群。
        - 【依据】Sylow 第二定理（$Q$ 作为 $G$ 的 2-子群含于某个 Sylow 2-子群 $P'$，且 $P'=xPx^{-1}$）；[F-02](../foundations.md#f-02)（共轭是同构）与 [F-17](../foundations.md#f-17)（循环群的同态像循环）给出 $P'$ 循环；[F-17](../foundations.md#f-17)（循环群的子群循环）给出 $Q$ 循环。
    19. 由归纳假设，$N$ 有奇数阶正规子群 $O$，$[N:O]=2^{a-1}$。
        - 【依据】第 17、18 步（$N$ 的 Sylow 2-子群循环且阶为 $2^{a-1}$）；归纳假设。
    20. <a id="g-17-20"></a>$O\operatorname{char}N$。
        - 【依据】$\lvert O\rvert$ 为奇数、$[N:O]$ 为 2 的方幂，二者互素；[G-20](#g-20) 推论 2（正规 Hall 子群是唯一的该阶子群，因而是特征子群），用于群 $N$。
    21. <a id="g-17-21"></a>$O\trianglelefteq G$，$\lvert O\rvert$ 为奇数，$[G:O]=[G:N][N:O]=2^a$。
        - 【依据】[G-03](../foundations.md#g-03)（特征子群在正规子群中 ⇒ 在全群中正规），由第 17、20 步；Lagrange（指数相乘）。

- **隐藏胶水与易错点：**
  - ① 轮换长度由轨道长决定：$\lvert\langle g\rangle x\rvert=\operatorname{ord}(g)/\lvert\operatorname{Stab}_{\langle g\rangle}(x)\rvert$，所以"每条轮换长度都等于 $\operatorname{ord}(g)$"$\iff$"$\langle g\rangle$ 在该集合上**自由**作用（稳定化子全平凡）"。左正则表示天然是自由作用，所以最省事；但它不是唯一选择（例如几份正则作用的不交并也行）。只要求"$g$ 没有不动点"是不够的：$(1234)(56)\in S_6$ 的阶为 4、没有不动点，轮换长度却是 4 和 2。用一般作用时要另行验证稳定化子平凡。
  - ② 一般事实：$H\le S_n$ 含奇置换 ⇒ $H\cap A_n$ 在 $H$ 中指数为 2（因为 $\mathrm{sgn}\vert_H$ 满射）。
  - ③ 推论的归纳：$N$ 的 Sylow 2-子群阶为 $2^{a-1}$，且循环（它含于 $G$ 的某个循环 Sylow 2-子群）。由归纳得 $N$ 的奇阶正规子群 $O$，$O$ 是 $N$ 的正规 Hall 子群，所以 $O\operatorname{char}N$（[G-20](#g-20) 推论 2），再由 [G-03](../foundations.md#g-03) 得 $O\trianglelefteq G$。漏掉"char"这一步，就只能得到 $O\trianglelefteq N$。
- **条件边界与典型反例：** 删"Sylow 2-子群循环" → $A_4$：Sylow 2-子群为 $V_4$，而 $A_4$ 没有 6 阶子群，所以没有指数 2 子群。这也是原题删去"$n$ 奇"（$12=2\cdot6$）时的反例。
- **来源溯源：** [题 (1)](hw06-stepwise.md#p-1)。

### <a id="g-18"></a>[ADD] G-18 [计数与同余] 有限 $p$-群作用的不动点同余
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-18)

<details><summary>被引用于 7 处</summary>

**索引**：[G-14 条目](../lemma-library.md#g-14)

**hw06 Diff**：[拆解表 (2)](#tbl-2) · [G-14 补丁](#patch-g-14) · [G-14 补丁 第 2 步](#patch-g-14-2) · [G-14 补丁 第 4 步](#patch-g-14-4) · [附录 (2)](#app-2)

**hw06 逐步**：[(2)](hw06-stepwise.md#p-2)

</details>
<!-- gen:end -->

- **精确命题：** 设有限 $p$-群 $P$ 作用于有限集 $X$，$X^P$ 为不动点集，则 $\lvert X\rvert\equiv\lvert X^P\rvert\pmod p$。特别地，$p\nmid\lvert X\rvert\Rightarrow X^P\neq\varnothing$。常用三种取法：
  1. 有限 $p$-群 $G$ 共轭作用于自身的全体子群：不动点就是正规子群，所以**非正规子群个数 $\equiv0\pmod p$**（等价地，子群总数 $\equiv$ 正规子群个数 $\pmod p$）。
  2. $G$ 共轭作用于正规子群 $N$：不动点为 $N\cap Z(G)$，这就是 [G-13](../foundations.md#g-13)。
  3. $H$ 为有限群 $G$ 的 $p$-子群，$H$ 左乘作用于 $G/H$：不动点集为 $N_G(H)/H$，所以 $[N_G(H):H]\equiv[G:H]\pmod p$。
- **考场触发信号：** 出现"个数是 $p$ 的倍数""模 $p$ 同余""证明存在被 $p$-群固定的元素 / 陪集 / 子群"；或者 $p$-群配上某个有限集合。
- **一句话复现锚点：** $X$ 是轨道的不交并，每条轨道长为 $[P:\operatorname{Stab}]$，整除 $\lvert P\rvert=p^n$；所以轨道长要么是 1（不动点），要么被 $p$ 整除。两边模 $p$ 即得。

- **详细证明：**

    **主命题**

    1. $X=X^P\sqcup O_1\sqcup\cdots\sqcup O_r$，其中 $O_i$ 是长度大于 1 的轨道。
        - 【依据】轨道划分；$x\in X^P\iff$ $x$ 的轨道是 $\{x\}$（不动点的定义）。
    2. 每条轨道的长度 $[P:\operatorname{Stab}(x)]$ 整除 $\lvert P\rvert=p^n$。
        - 【依据】轨道-稳定化子定理；Lagrange。
    3. 每个 $\lvert O_i\rvert$ 是 $p$ 的正幂，被 $p$ 整除。
        - 【依据】第 2 步；算术基本定理（$p^n$ 的正因子只有 $p^j$）；$\lvert O_i\rvert>1$。
    4. $\lvert X\rvert=\lvert X^P\rvert+\sum_i\lvert O_i\rvert\equiv\lvert X^P\rvert\pmod p$。
        - 【依据】第 1、3 步。
    5. 若 $p\nmid\lvert X\rvert$，则 $\lvert X^P\rvert\not\equiv0\pmod p$，特别地 $X^P\neq\varnothing$。
        - 【依据】第 4 步。

    **取法 1**

    6. <a id="g-18-6"></a>有限 $p$-群 $G$ 以共轭作用于其全体子群构成的有限集合；$H$ 是不动点 $\iff N_G(H)=G\iff H\trianglelefteq G$。
        - 【依据】[F-09](../foundations.md#f-09)（共轭是作用；$\operatorname{Stab}(H)=N_G(H)$；$H\trianglelefteq G\iff N_G(H)=G$）；$G$ 有限，所以子群只有有限个。
    7. 子群总数 $\equiv$ 正规子群个数 $\pmod p$，即非正规子群个数 $\equiv0\pmod p$。
        - 【依据】第 4 步（取 $P=G$，$X$ 为全体子群）；第 6 步。

    **取法 2**

    8. 设 $N\trianglelefteq G$，则 $g\cdot x=gxg^{-1}$ 是 $G$ 在集合 $N$ 上的作用。
        - 【依据】$N$ 正规，所以 $gxg^{-1}\in N$；作用公理：$e\cdot x=x$，$(gh)\cdot x=g\cdot(h\cdot x)$（结合律）。
    9. 这个作用的不动点集为 $N\cap Z(G)$。
        - 【依据】$x$ 是不动点 $\iff$ 对一切 $g$ 有 $gxg^{-1}=x\iff x\in Z(G)$（中心的定义）。
    10. $\lvert N\rvert\equiv\lvert N\cap Z(G)\rvert\pmod p$。
        - 【依据】第 4 步（取 $P=G$，$X=N$）；第 9 步。
    11. <a id="g-18-11"></a>若 $N\neq\{e\}$，则 $p\mid\lvert N\rvert$，从而 $p\mid\lvert N\cap Z(G)\rvert$；又 $e\in N\cap Z(G)$，所以 $\lvert N\cap Z(G)\rvert\ge p$，$N\cap Z(G)\neq\{e\}$。这就是 [G-13](../foundations.md#g-13)。
        - 【依据】Lagrange（$\lvert N\rvert$ 整除 $p^n$ 且大于 1）；算术基本定理；第 10 步。

    **取法 3**

    12. <a id="g-18-12"></a>设 $H$ 是有限群 $G$ 的 $p$-子群，$H$ 以左乘作用于 $G/H$：$h\cdot xH=hxH$。
        - 【依据】[F-08](../foundations.md#f-08)（左乘作用于 $G/H$ 定义良好），限制到子群 $H$ 上仍是作用。
    13. $xH$ 是不动点 $\iff$ 对一切 $h\in H$ 有 $hxH=xH\iff x^{-1}Hx\subseteq H$。
        - 【依据】陪集相等的判别（$xH=hxH\iff x^{-1}hx\in H$）。
    14. <a id="g-18-14"></a>$x^{-1}Hx\subseteq H\iff x^{-1}Hx=H\iff x\in N_G(H)$。
        - 【依据】[F-02](../foundations.md#f-02)（$\lvert x^{-1}Hx\rvert=\lvert H\rvert$，有限集包含且等大则相等）；正规化子的定义（$x^{-1}Hx=H$ 两边用 $x$ 共轭即得 $xHx^{-1}=H$）。
    15. <a id="g-18-15"></a>不动点集是 $\{xH:x\in N_G(H)\}$，共 $[N_G(H):H]$ 个。
        - 【依据】第 13、14 步；[F-09](../foundations.md#f-09)（$H\le N_G(H)$，所以这些陪集恰是 $H$ 在 $N_G(H)$ 中的陪集）。
    16. $[N_G(H):H]\equiv[G:H]\pmod p$。
        - 【依据】第 4 步（取 $P=H$，$X=G/H$，$\lvert X\rvert=[G:H]$）；第 15 步。

- **隐藏胶水与易错点：**
  - ① 取法 1 中，$H$ 是不动点 $\iff N_G(H)=G\iff H\trianglelefteq G$。若只作用于非正规子群集合，要先验证它在共轭下封闭：$gHg^{-1}$ 正规会推出 $H$ 正规。
  - ② 取法 3 中，$hgH=gH\ (\forall h\in H)\iff g^{-1}Hg\subseteq H$；要用有限性才能得到 $g^{-1}Hg=H$，即 $g\in N_G(H)$。
  - ③ $X$ 必须有限（否则不能对 $\lvert X\rvert$ 取模）。本证明假设 $P$ 有限，但这一点可以放宽：若 $P$ 是每个元素的阶都为 $p$ 的方幂的（可能无限的）群，作用给出 $\rho:P\to\operatorname{Sym}(X)$，像 $Q=\rho(P)$ 有限，且 $\operatorname{ord}\rho(g)\mid\operatorname{ord}g$，所以 $Q$ 的元素阶都是 $p$ 的方幂，由 [G-19](#g-19) 知 $Q$ 是有限 $p$-群（或平凡）；又 $X^P=X^Q$，对 $Q$ 用本命题即得 $\lvert X\rvert\equiv\lvert X^P\rvert\pmod p$。
- **条件边界与典型反例：** 删"$P$ 为 $p$-群" → $S_3$ 自然作用于 $\{1,2,3\}$，取 $p=2$：$\lvert X\rvert=3$，不动点 0 个，$3\not\equiv0\pmod2$。对应地，$S_3$ 恰有 3 个非正规子群（三个 2 阶子群），不是 2 的倍数。
- **来源溯源：** [题 (2)](hw06-stepwise.md#p-2)。

### <a id="g-19"></a>[ADD] G-19 [算阶与指数] 有限 $p$-群的元素阶刻画
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-19)

<details><summary>被引用于 6 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (3)](#tbl-3) · [G-18 卡](#g-18) · [反例池补丁](#patch-pool) · [附录 (3)](#app-3)

**hw06 逐步**：[(3)](hw06-stepwise.md#p-3)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 为有限群，$\lvert G\rvert>1$，$p$ 为素数。则 $\lvert G\rvert=p^n\ (n\ge1)\iff G$ 中每个元素的阶都是 $p$ 的方幂。推论：有限群中每个非单位元都是 $p$ 阶 ⇒ $\lvert G\rvert=p^n$；$p=2$ 时再由 [G-07](../foundations.md#g-07) 得 $G$ 交换，视为 $\mathbb F_2$-向量空间即得 $G\cong\mathbb Z_2^n$。
- **考场触发信号：** 要证明某个子群 / 商群是 $p$-群，但手里只有元素阶的信息；或者研究对象的每个元素都是"$p$-元素"（注意：只是由 $p$-元素**生成**不够，见易错点）。
- **一句话复现锚点：** ⇒：由 Lagrange，$\operatorname{ord}(x)\mid p^n$。⇐：若有素数 $q\neq p$ 整除 $\lvert G\rvert$，Cauchy 给出 $q$ 阶元，矛盾；所以 $\lvert G\rvert$ 的素因子只有 $p$。

- **详细证明：**

    **主命题**

    1. <a id="g-19-1"></a>（⇒）若 $\lvert G\rvert=p^n$，则任意 $x$ 满足 $\operatorname{ord}x\mid p^n$，所以 $\operatorname{ord}x=p^j$。
        - 【依据】[F-01](../foundations.md#f-01)（有限群中元素的阶整除群的阶）；算术基本定理。
    2. （⇐）设每个元素的阶都是 $p$ 的方幂。若素数 $q$ 整除 $\lvert G\rvert$，则存在 $x$ 使 $\operatorname{ord}x=q$。
        - 【依据】Cauchy 定理（素数整除 $\lvert G\rvert$ ⇒ 有该阶元素）。
    3. $q=p$。
        - 【依据】由假设 $q=\operatorname{ord}x=p^j$，而 $q$ 是素数，由算术基本定理 $j=1$。
    4. $\lvert G\rvert=p^n$，$n\ge1$。
        - 【依据】第 2、3 步：$\lvert G\rvert$ 的素因子只有 $p$；$\lvert G\rvert>1$；算术基本定理。

    **推论**

    5. 若每个非单位元的阶都是 $p$，则每个元素的阶都是 $p$ 的方幂（$1=p^0$），所以 $\lvert G\rvert=p^n$。
        - 【依据】第 2–4 步。
    6. <a id="g-19-6"></a>$p=2$ 时，对一切 $x$ 有 $x^2=e$，所以 $G$ 交换。
        - 【依据】[G-07](../foundations.md#g-07)（平方恒等必交换）。
    7. <a id="g-19-7"></a>$G\cong\mathbb Z_2^n$。
        - 【依据】[F-21](../foundations.md#f-21)（满足 $x^2=e$ 的有限交换群同构于 $\mathbb Z_2^n$）。

- **隐藏胶水与易错点：**
  - ① "⇐"本质上依赖 Cauchy，而 Cauchy 需要有限性。对无限群，教材常直接把"每个元素的阶都是 $p$ 的方幂"取作 $p$-群的定义，此时它与"阶为 $p^n$"不再等价。
  - ② 由 $p$-元素**生成** $\not\Rightarrow$ 每个元素都是 $p$-元素：$S_3=\langle(12),(23)\rangle$，两个生成元都是 2 阶，但 $(12)(23)=(123)$ 是 3 阶元，所以 $S_3$ 不是 2-群。本引理的条件是"**每个**元素的阶都是 $p$ 的方幂"。
- **条件边界与典型反例：** 删"有限" → $\bigoplus_{i\in\mathbb N}\mathbb Z_p$（或 Prüfer 群 $\mathbb Z(p^\infty)$）：每个非零元的阶都是 $p$（或 $p$ 的方幂），但群是无限的，不可能有 $\lvert G\rvert=p^n$。
- **来源溯源：** [题 (3)](hw06-stepwise.md#p-3)。

### <a id="g-20"></a>[ADD] G-20 [商群拉回] 与指数互素的元素必落入正规子群
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-20)

<details><summary>被引用于 22 处</summary>

**索引**：[G-03 条目](../lemma-library.md#g-03) · [反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (8)(a)(b)](#tbl-8ab) · [G-17 卡](#g-17) · [G-17 卡 第 12 步](#g-17-12) · [G-17 卡 第 20 步](#g-17-20) · [G-21 卡](#g-21) · [G-21 卡 第 9 步](#g-21-9) · [G-03 补丁](#patch-g-03) · [G-03 补丁 第 1 步](#patch-g-03-1) · [反例池补丁](#patch-pool) · [附录 (8)](#app-8)

**hw06 逐步**：[(8)](hw06-stepwise.md#p-8)

**hw02 Diff**：[拆解表 (11)](hw02-diff.md#tbl-11) · [拆解表 (S5)](hw02-diff.md#tbl-s5) · [G-20 补丁](hw02-diff.md#patch-g-20) · [反例池补丁](hw02-diff.md#patch-pool) · [专题 D](hw02-diff.md#topic-d) · [附录 (11)](hw02-diff.md#app-11) · [附录 (S5)](hw02-diff.md#app-s5)

**hw02 逐步**：[(11)](hw02-stepwise.md#p-11) · [(S5)](hw02-stepwise.md#p-s5)

</details>
<!-- gen:end -->

- **精确命题：** 设 $N\trianglelefteq G$，$[G:N]$ 有限。若 $x\in G$ 的阶有限且 $\gcd(\operatorname{ord}(x),[G:N])=1$，则 $x\in N$。从而对任一有限子群 $H\le G$，只要 $\gcd(\lvert H\rvert,[G:N])=1$，就有 $H\le N$。推论（$G$ 有限，$\lvert\cdot\rvert_p$ 表示 $p$-部分）：
  1. $p\nmid[G:N]\Rightarrow\mathrm{Syl}_p(N)=\mathrm{Syl}_p(G)$。
  2. 正规 Hall 子群（即 $\gcd(\lvert N\rvert,[G:N])=1$）是 $G$ 中唯一的 $\lvert N\rvert$ 阶子群，所以 $N\operatorname{char}G$。
  3. $[G:N]=2\Rightarrow$ 所有奇数阶元素都在 $N$ 中。
- **考场触发信号：** "证明 $G$ 的 Sylow $p$-子群含于 $N$"；题设出现"$p\nmid[G:N]$"；需要把元素或子群"塞进"某个正规子群；需要证明某个正规子群是特征子群。
- **一句话复现锚点：** 在 $G/N$ 中 $(xN)^{\operatorname{ord}(x)}=N$，所以 $\operatorname{ord}(xN)\mid\operatorname{ord}(x)$；又由 Lagrange，$\operatorname{ord}(xN)\mid[G:N]$。二者互素，故 $xN=N$。

- **详细证明：**

    **元素版**

    1. <a id="g-20-1"></a>$\operatorname{ord}(xN)\mid\operatorname{ord}(x)$。
        - 【依据】[F-12](../foundations.md#f-12)（商群中 $\operatorname{ord}(xN)\mid\operatorname{ord}x$）。
    2. <a id="g-20-2"></a>$\operatorname{ord}(xN)\mid\lvert G/N\rvert=[G:N]$。
        - 【依据】[F-01](../foundations.md#f-01)（有限群中元素的阶整除群的阶），用于有限群 $G/N$。
    3. $\operatorname{ord}(xN)=1$，即 $xN=N$，所以 $x\in N$。
        - 【依据】第 1、2 步与 $\gcd(\operatorname{ord}x,[G:N])=1$；陪集相等的判别（$xN=eN\iff x\in N$）。

    **子群版**

    4. <a id="g-20-4"></a>对 $h\in H$：$\operatorname{ord}h\mid\lvert H\rvert$，所以 $\gcd(\operatorname{ord}h,[G:N])=1$，由第 1–3 步 $h\in N$。故 $H\le N$。
        - 【依据】[F-01](../foundations.md#f-01)（元素的阶整除群的阶），用于 $H$；$\operatorname{ord}h$ 是 $\lvert H\rvert$ 的因子，所以也与 $[G:N]$ 互素。

    **推论 1**（记 $\lvert G\rvert=p^am$，$p\nmid m$）

    5. $\lvert N\rvert$ 的 $p$-部分为 $p^a$。
        - 【依据】Lagrange（$\lvert G\rvert=\lvert N\rvert[G:N]$）；Euclid 引理（$p^a\mid\lvert N\rvert[G:N]$ 且 $p\nmid[G:N]$ ⇒ $p^a\mid\lvert N\rvert$）；若 $p^{a+1}\mid\lvert N\rvert$，由 $\lvert N\rvert\mid\lvert G\rvert$ 得 $p\mid m$，矛盾。
    6. $\mathrm{Syl}_p(N)\subseteq\mathrm{Syl}_p(G)$。
        - 【依据】第 5 步：$Q\in\mathrm{Syl}_p(N)$ 的阶为 $p^a$，正是 $\lvert G\rvert$ 的 $p$-部分；Sylow 子群的定义。
    7. $\mathrm{Syl}_p(G)\subseteq\mathrm{Syl}_p(N)$。
        - 【依据】$P\in\mathrm{Syl}_p(G)$ 满足 $\gcd(\lvert P\rvert,[G:N])=\gcd(p^a,[G:N])=1$，由第 4 步 $P\le N$；$\lvert P\rvert=p^a$ 是 $\lvert N\rvert$ 的 $p$-部分（第 5 步）；Sylow 子群的定义。

    **推论 2**

    8. 设 $\gcd(\lvert N\rvert,[G:N])=1$，$K\le G$ 且 $\lvert K\rvert=\lvert N\rvert$，则 $K=N$。
        - 【依据】$\gcd(\lvert K\rvert,[G:N])=1$，由第 4 步 $K\le N$；有限集包含且等大则相等。
    9. <a id="g-20-9"></a>$N$ 是 $G$ 中唯一的 $\lvert N\rvert$ 阶子群，所以 $N\operatorname{char}G$。
        - 【依据】第 8 步；[F-15](../foundations.md#f-15)（唯一的 $k$ 阶子群是特征子群）。

    **推论 3**

    10. $[G:N]=2$ 时，奇数阶元素 $x$ 满足 $\gcd(\operatorname{ord}x,2)=1$，所以 $x\in N$。
        - 【依据】第 1–3 步。

- **隐藏胶水与易错点：**
  - ① 推论 1 要证双向包含。"$\subseteq$"只是阶数比较：$p\nmid[G:N]$ ⇒ $\lvert N\rvert_p=\lvert G\rvert_p$，这一方向不需要 $N$ 正规。"$\supseteq$"才要用本引理把 $P\in\mathrm{Syl}_p(G)$ 塞进 $N$。
  - ② 子群版本逐元素套用即可：$h\in H\Rightarrow\operatorname{ord}(h)\mid\lvert H\rvert$。
  - ③ 推论 2：任一 $\lvert N\rvert$ 阶子群 $K$ 满足 $\gcd(\lvert K\rvert,[G:N])=1$，所以 $K\le N$，从而 $K=N$；而自同构保持子群的阶，故 $N$ 特征。
- **条件边界与典型反例：**
  - 删"$N\trianglelefteq G$" → $S_3$，$N=\langle(12)\rangle$（指数 3），$x=(13)$：$\gcd(2,3)=1$ 但 $x\notin N$。此时 $\mathrm{Syl}_2(N)=\{N\}\subsetneq\mathrm{Syl}_2(S_3)$。
  - 删"互素" → $V_4=\langle a\rangle\times\langle b\rangle$，$N=\langle a\rangle$，$x=b$：$\gcd(2,2)=2$，$b\notin N$。
- **来源溯源：** [题 (8)(a)(b)](hw06-stepwise.md#p-8)。

### <a id="g-21"></a>[ADD] G-21 [证正规] Frattini 论证
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-21)

<details><summary>被引用于 8 处</summary>

**索引**：[G-22 条目](../lemma-library.md#g-22) · [反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (8)(c)](#tbl-8c) · [G-22 卡](#g-22) · [G-22 卡 第 7 步](#g-22-7) · [反例池补丁](#patch-pool) · [附录 (8)](#app-8)

**hw06 逐步**：[(8)](hw06-stepwise.md#p-8)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 有限，$N\trianglelefteq G$，$P\in\mathrm{Syl}_p(N)$，则 $G=N\,N_G(P)$，且 $[G:N]=[N_G(P):N_N(P)]$。特例（题 8(c)）：$p\nmid[G:N]$ 且 $P\in\mathrm{Syl}_p(G)$ 时，由 [G-20](#g-20) 有 $P\in\mathrm{Syl}_p(N)$，故 $G=N\,N_G(P)$。
- **考场触发信号：** 已经有一个正规子群 $N$，又出现了它某个 Sylow 子群的正规化子；需要把 $G$ 写成"正规部分 · 正规化子"；需要证明 $N_G(P)$ 足够大，或证明某子群自正规化（见 [G-22](#g-22)）。
- **一句话复现锚点：** 任取 $g\in G$。$gPg^{-1}\le gNg^{-1}=N$ 且与 $P$ 同阶，所以 $gPg^{-1}\in\mathrm{Syl}_p(N)$。**在 $N$ 内**用 Sylow 共轭，得 $n\in N$ 使 $gPg^{-1}=nPn^{-1}$，于是 $n^{-1}g\in N_G(P)$，$g=n\cdot(n^{-1}g)\in N\,N_G(P)$。

- **详细证明：**

    **主命题**

    1. 任取 $g\in G$，则 $gPg^{-1}\le gNg^{-1}=N$。
        - 【依据】$P\le N$；$N\trianglelefteq G$。
    2. <a id="g-21-2"></a>$gPg^{-1}\in\mathrm{Syl}_p(N)$。
        - 【依据】[F-02](../foundations.md#f-02)（共轭保持子群的阶）；Sylow 子群的定义（$\lvert P\rvert$ 等于 $\lvert N\rvert$ 的 $p$-部分）。
    3. 存在 $n\in N$ 使 $gPg^{-1}=nPn^{-1}$。
        - 【依据】Sylow 第二定理（在群 $N$ 中，任意两个 Sylow $p$-子群共轭）。
    4. $n^{-1}g\in N_G(P)$。
        - 【依据】$(n^{-1}g)P(n^{-1}g)^{-1}=n^{-1}(gPg^{-1})n=n^{-1}(nPn^{-1})n=P$；正规化子的定义。
    5. $g=n\cdot(n^{-1}g)\in N\,N_G(P)$，所以 $G=N\,N_G(P)$。
        - 【依据】第 4 步；$N\,N_G(P)\subseteq G$（$G$ 对乘法封闭）。

    **指数等式**

    6. <a id="g-21-6"></a>$N\cap N_G(P)=N_N(P)$，且 $N_N(P)\le N_G(P)$。
        - 【依据】正规化子的定义（$N_N(P)=\{n\in N:nPn^{-1}=P\}$）；[F-09](../foundations.md#f-09)（$N_N(P)$ 是 $N$ 的子群）。
    7. <a id="g-21-7"></a>$\lvert G\rvert=\lvert N\,N_G(P)\rvert=\lvert N\rvert\,\lvert N_G(P)\rvert/\lvert N_N(P)\rvert$。
        - 【依据】第 5、6 步；[G-08(b)](../foundations.md#g-08)（$\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert$）。
    8. $[G:N]=\lvert N_G(P)\rvert/\lvert N_N(P)\rvert=[N_G(P):N_N(P)]$。
        - 【依据】第 7 步两边除以 $\lvert N\rvert$；Lagrange。

    **特例**

    9. <a id="g-21-9"></a>若 $p\nmid[G:N]$ 且 $P\in\mathrm{Syl}_p(G)$，则 $P\in\mathrm{Syl}_p(N)$，由第 1–5 步 $G=N\,N_G(P)$。
        - 【依据】[G-20](#g-20) 推论 1（$p\nmid[G:N]$ ⇒ $\mathrm{Syl}_p(N)=\mathrm{Syl}_p(G)$）；第 1–5 步。

- **隐藏胶水与易错点：**
  - ① 共轭元 $n$ 必须取自 $N$（用的是 $N$ 的 Sylow 第二定理）。如果在 $G$ 中共轭，结论就变成平凡的。
  - ② $N$ 正规保证 $N\,N_G(P)$ 是子群，且 $N\,N_G(P)=N_G(P)\,N$。
  - ③ 指数等式由 [G-08](../foundations.md#g-08) 的乘积公式读出：$N\cap N_G(P)=N_N(P)$。
- **条件边界与典型反例：**
  - 删"$N\trianglelefteq G$" → $S_3$，$N=P=\langle(12)\rangle$：$N_G(P)=P$，$N\,N_G(P)=P\neq S_3$。
  - 删"$P$ 是 $N$ 的 Sylow 子群"（只假设是 $p$-子群）→ $A_4$，$N=V_4$，$P=\langle(12)(34)\rangle$：$N_{A_4}(P)=V_4$，$N\,N_G(P)=V_4\neq A_4$。
  - 同一条件的 8 阶例子 → $D_4$，$N=\langle r^2,s\rangle$（指数 2，正规，4 阶），$P=\langle s\rangle$（2 阶，不是 $N$ 的 Sylow 2-子群）：$N_G(P)=C_G(s)=\{e,r^2,s,r^2s\}=N$，所以 $N\,N_G(P)=N\neq D_4$。这个例子与 [G-03](../foundations.md#g-03)、[G-22](#g-22) 共用 $D_4$。
- **来源溯源：** [题 (8)(c)](hw06-stepwise.md#p-8)。

### <a id="g-22"></a>[ADD] G-22 [证正规] Sylow 正规化子自正规化
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-22)

<details><summary>被引用于 8 处</summary>

**索引**：[G-03 条目](../lemma-library.md#g-03) · [反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (7)](#tbl-7) · [G-21 卡](#g-21) · [G-03 补丁](#patch-g-03) · [反例池补丁](#patch-pool) · [附录 (7)](#app-7)

**hw06 逐步**：[(7)](hw06-stepwise.md#p-7)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 有限，$P\in\mathrm{Syl}_p(G)$，则 $N_G(N_G(P))=N_G(P)$。更一般地，若 $N_G(P)\le H\le G$，则 $N_G(H)=H$。推论（题 7）：$N_G(P)\trianglelefteq G\Rightarrow N_G(P)=G\Rightarrow P\trianglelefteq G$；含 $N_G(P)$ 的正规子群只能是 $G$ 本身。
- **考场触发信号：** 题干出现"$N_G(P)$ 正规"或"$N_G(P)\le H$"；需要证明某子群自正规化，或者"$H\trianglelefteq G\Rightarrow H=G$"。
- **一句话复现锚点：** 记 $M=N_G(P)$。若 $g\in N_G(M)$，则 $gPg^{-1}\le gMg^{-1}=M$；而 $P\trianglelefteq M$ 且 $P\in\mathrm{Syl}_p(M)$，所以 $P$ 是 $M$ 唯一的 Sylow $p$-子群，于是 $gPg^{-1}=P$，$g\in M$。一般形：令 $K=N_G(H)$，则 $H\trianglelefteq K$ 且 $P\in\mathrm{Syl}_p(H)$，对 $K$ 用 [G-21](#g-21) 得 $K=H\,N_K(P)\le H\,N_G(P)=H$。

- **详细证明：**

    **主命题**（记 $M=N_G(P)$）

    1. <a id="g-22-1"></a>$M$ 是子群，$P\trianglelefteq M$，且 $P\in\mathrm{Syl}_p(M)$。
        - 【依据】[F-09](../foundations.md#f-09)（$N_G(H)$ 是子群，$H\trianglelefteq N_G(H)$）；[F-10](../foundations.md#f-10)（$P\le M\le G$ ⇒ $P\in\mathrm{Syl}_p(M)$）。
    2. <a id="g-22-2"></a>$P$ 是 $M$ 唯一的 Sylow $p$-子群。
        - 【依据】[F-11](../foundations.md#f-11)（Sylow 子群正规 $\iff$ 唯一），在群 $M$ 中使用。
    3. <a id="g-22-3"></a>设 $g\in N_G(M)$，则 $gPg^{-1}\le gMg^{-1}=M$，且 $gPg^{-1}\in\mathrm{Syl}_p(M)$。
        - 【依据】$N_G(M)$ 的定义；[F-02](../foundations.md#f-02)（共轭保持子群的阶）；第 1 步。
    4. $gPg^{-1}=P$，所以 $g\in M$，即 $N_G(M)\subseteq M$。
        - 【依据】第 2、3 步；正规化子的定义。
    5. <a id="g-22-5"></a>$N_G(M)=M$。
        - 【依据】第 4 步；[F-09](../foundations.md#f-09)（$H\le N_G(H)$），取 $H=M$。

    **一般形**

    6. <a id="g-22-6"></a>设 $N_G(P)\le H\le G$，$K=N_G(H)$，则 $H\trianglelefteq K$，且 $P\in\mathrm{Syl}_p(H)$。
        - 【依据】[F-09](../foundations.md#f-09)（$H\trianglelefteq N_G(H)$）；$P\le N_G(P)\le H$ 与 [F-10](../foundations.md#f-10)（$P\le H\le G$ ⇒ $P\in\mathrm{Syl}_p(H)$）。
    7. <a id="g-22-7"></a>$K=H\,N_K(P)$。
        - 【依据】[G-21](#g-21)（Frattini：$H\trianglelefteq K$、$P\in\mathrm{Syl}_p(H)$ ⇒ $K=H\,N_K(P)$）。
    8. <a id="g-22-8"></a>$N_K(P)\le N_G(P)\le H$，所以 $K\subseteq H$；又 $H\le K$，故 $N_G(H)=H$。
        - 【依据】正规化子的定义（$N_K(P)=K\cap N_G(P)$）；第 7 步；[F-09](../foundations.md#f-09)（$H\le N_G(H)$）。

    **推论**

    9. <a id="g-22-9"></a>若 $N_G(P)\trianglelefteq G$，则 $G=N_G(N_G(P))=N_G(P)$，于是 $P\trianglelefteq G$。
        - 【依据】[F-09](../foundations.md#f-09)（$H\trianglelefteq G\iff N_G(H)=G$），先用于 $H=N_G(P)$，再用于 $H=P$；第 5 步。
    10. <a id="g-22-10"></a>若 $H\trianglelefteq G$ 且 $N_G(P)\le H$，则 $G=N_G(H)=H$。
        - 【依据】[F-09](../foundations.md#f-09)（$H\trianglelefteq G\iff N_G(H)=G$）；第 8 步。

    **另证主命题（[G-03](../foundations.md#g-03) 路线）**（记 $M=N_G(P)$，$K=N_G(M)$）

    11. <a id="g-22-11"></a>$P\in\mathrm{Syl}_p(M)$，$P\trianglelefteq M$，且 $M\trianglelefteq K$。
        - 【依据】第 1 步；[F-09](../foundations.md#f-09)（$H\trianglelefteq N_G(H)$），取 $H=M$。
    12. <a id="g-22-12"></a>$P$ 是 $M$ 中唯一的 $\lvert P\rvert$ 阶子群，所以 $P\operatorname{char}M$。
        - 【依据】[F-11](../foundations.md#f-11)（Sylow 子群正规 $\iff$ 唯一），在 $M$ 中使用；Sylow 子群的定义（$M$ 的 $\lvert P\rvert$ 阶子群都是 $M$ 的 Sylow $p$-子群）；[F-15](../foundations.md#f-15)（唯一的 $k$ 阶子群是特征子群）。
    13. <a id="g-22-13"></a>$P\trianglelefteq K$。
        - 【依据】[G-03](../foundations.md#g-03)（特征子群在正规子群中 ⇒ 在全群中正规），由第 11、12 步。
    14. <a id="g-22-14"></a>$K\le N_G(P)=M$；又 $M\le K$，所以 $N_G(N_G(P))=N_G(P)$。
        - 【依据】第 13 步与正规化子的定义（$K$ 中每个元素都正规化 $P$）；[F-09](../foundations.md#f-09)（$H\le N_G(H)$），取 $H=M$。

- **隐藏胶水与易错点：**
  - ① "正规 Sylow ⇒ 唯一 Sylow"来自所有 Sylow 子群彼此共轭。
  - ② 自正规化也可以走 [G-03](../foundations.md#g-03)（第 11–14 步）：$P\operatorname{char}M$，而 $M$ 在 $N_G(M)$ 中正规，所以 $P\trianglelefteq N_G(M)$，即 $N_G(M)\le N_G(P)=M$。推论是它的特例（$M\trianglelefteq G$ 时直接得 $P\trianglelefteq G$）。由此得到一个可复用的套路：要证 $M$ 自正规化，就在 $M$ 中找一个特征子群 $P$，使 $N_G(P)=M$。
  - ③ 一般形中要先验证 $P$ 仍是 $H$ 的 Sylow 子群：$P\le H\le G$ 且 $\lvert P\rvert=\lvert G\rvert_p$。
- **条件边界与典型反例：** 删"$P$ 为 Sylow 子群"（只假设是 $p$-子群）→ $D_4$，$P=\langle s\rangle$：$N_G(P)=\langle r^2,s\rangle$ 指数为 2，故正规；但 $P\ntrianglelefteq D_4$，且 $N_G(N_G(P))=D_4\neq N_G(P)$。
- **来源溯源：** [题 (7)](hw06-stepwise.md#p-7)；一般形与[题 (8)(c)](hw06-stepwise.md#p-8) 联动。

### <a id="g-23"></a>[ADD] G-23 [小阶群分类] $2p$ 阶群只有两种
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-23)

<details><summary>被引用于 5 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (9)](#tbl-9) · [反例池补丁](#patch-pool) · [附录 (9)](#app-9)

**hw06 逐步**：[(9)](hw06-stepwise.md#p-9)

</details>
<!-- gen:end -->

- **精确命题：** 设 $p$ 为奇素数，$\lvert G\rvert=2p$，则 $G\cong\mathbb Z_{2p}$ 或 $G\cong D_p$（$2p$ 阶二面体群）。取 $p=3$ 就是"6 阶群 $\cong\mathbb Z_6$ 或 $S_3$"。
- **考场触发信号：** 群的阶为 $6,10,14,22,\dots$；结论形如"同构于 $\mathbb Z_{2p}$ 或 $D_p$"；需要列出全部 $2p$ 阶群来做分类或找反例。
- **一句话复现锚点：** 由 Cauchy 取 $\operatorname{ord}(a)=p$、$\operatorname{ord}(b)=2$。$\langle a\rangle$ 指数为 2 故正规，设 $bab^{-1}=a^k$。由 $b^2=e$ 得 $a=b^2ab^{-2}=a^{k^2}$，所以 $p\mid k^2-1=(k-1)(k+1)$，$k\equiv\pm1$。
  - $k\equiv1$：$ab=ba$，由 [G-09](../foundations.md#g-09)，$\operatorname{ord}(ab)=2p$，$G$ 循环。
  - $k\equiv-1$：$ba=a^{-1}b$，$G=\{a^ib^j\}$ 与 $D_p$ 的乘法表相同。

- **详细证明：**

    1. 存在 $a,b\in G$，$\operatorname{ord}a=p$，$\operatorname{ord}b=2$。
        - 【依据】Cauchy 定理，$p\mid2p$，$2\mid2p$。
    2. <a id="g-23-2"></a>$A=\langle a\rangle=\{e,a,\dots,a^{p-1}\}$，$\lvert A\rvert=p$，$[G:A]=2$，$A\trianglelefteq G$。
        - 【依据】[F-01](../foundations.md#f-01)（$\langle a\rangle$ 的元素恰为 $a^0,\dots,a^{p-1}$ 且互异）；Lagrange；[F-03](../foundations.md#f-03)（指数为 2 的子群必正规）。
    3. <a id="g-23-3"></a>$b\notin A$，且 $G=A\sqcup Ab=\{a^ib^j:0\le i<p,\ j\in\{0,1\}\}$，这 $2p$ 个元素互不相同。
        - 【依据】若 $b\in A$，由 [F-01](../foundations.md#f-01)（元素的阶整除群的阶，用于 $A$）得 $2\mid p$，与 $p$ 奇矛盾；陪集划分（右陪集各含 $p$ 个元素，共 2 个）；右乘 $b$ 是双射。
    4. <a id="g-23-4"></a>$bab^{-1}=a^k$，某个 $1\le k<p$。
        - 【依据】$A$ 正规；[F-02](../foundations.md#f-02)（共轭保持阶，所以 $bab^{-1}\neq e$）。
    5. <a id="g-23-5"></a>$a=b^2ab^{-2}=a^{k^2}$，所以 $p\mid k^2-1=(k-1)(k+1)$。
        - 【依据】$b^2=e$；$b(bab^{-1})b^{-1}=ba^kb^{-1}=(bab^{-1})^k=a^{k^2}$（[F-02](../foundations.md#f-02)：共轭是同态）；[F-01](../foundations.md#f-01)（$a^{k^2}=a\iff k^2\equiv1\pmod p$）。
    6. $k\equiv1$ 或 $k\equiv-1\pmod p$。
        - 【依据】Euclid 引理（素数整除乘积则整除其中一个因子）。

    **情形 $k\equiv1$**

    7. <a id="g-23-7"></a>$bab^{-1}=a$，即 $ab=ba$。
        - 【依据】[F-01](../foundations.md#f-01)（$a^k=a^1$）；等式两边右乘 $b$。
    8. <a id="g-23-8"></a>$\operatorname{ord}(ab)=2p$，$G=\langle ab\rangle\cong\mathbb Z_{2p}$。
        - 【依据】[G-09](../foundations.md#g-09)（交换且阶互素的两元，乘积的阶等于阶之积），$\gcd(p,2)=1$；[F-01](../foundations.md#f-01)（$\lvert\langle ab\rangle\rvert=2p=\lvert G\rvert$）；[F-14](../foundations.md#f-14)（$n$ 阶循环群同构于 $\mathbb Z_n$）。

    **情形 $k\equiv-1$**

    9. <a id="g-23-9"></a>$ba=a^{-1}b$，进而对 $k\ge0$ 有 $ba^k=a^{-k}b$。
        - 【依据】$bab^{-1}=a^{p-1}=a^{-1}$（[F-01](../foundations.md#f-01)），两边右乘 $b$；对 $k$ 归纳：$ba^{k+1}=(ba^k)a=a^{-k}ba=a^{-(k+1)}b$。
    10. 对 $0\le i,k<p$、$j,l\in\{0,1\}$：$(a^ib^j)(a^kb^l)=a^{i+(-1)^jk}b^{j+l}$。
        - 【依据】$j=0$ 时由指数律；$j=1$ 时 $a^i(ba^k)b^l=a^ia^{-k}bb^l$（第 9 步）。
    11. $D_p=\{r^is^j\}$ 中有同样的乘法规则 $(r^is^j)(r^ks^l)=r^{i+(-1)^jk}s^{j+l}$。
        - 【依据】二面体群 $D_p$ 的定义（$\operatorname{ord}r=p$，$\operatorname{ord}s=2$，$srs^{-1}=r^{-1}$，$2p$ 个元素 $r^is^j$ 互异）；第 9、10 步的推导只用到这些关系。
    12. <a id="g-23-12"></a>$f:G\to D_p$，$f(a^ib^j)=r^is^j$ 是保持乘法的双射，所以 $G\cong D_p$。
        - 【依据】第 3 步与 $D_p$ 的定义（两边元素都唯一写成这种形式，所以 $f$ 定义良好且为双射）；第 10、11 步（乘法规则相同，指数分别按模 $p$、模 2 化简，且 $a$ 与 $r$、$b$ 与 $s$ 的化简方式相同：[F-01](../foundations.md#f-01)，$\operatorname{ord}a=\operatorname{ord}r=p$，$\operatorname{ord}b=\operatorname{ord}s=2$）；同构的定义。
    13. 所以 $G\cong\mathbb Z_{2p}$ 或 $G\cong D_p$。
        - 【依据】第 6 步只有两种情形；第 8、12 步。

- **隐藏胶水与易错点：**
  - ① 要说明 $G=\{a^ib^j:0\le i<p,\ j\in\{0,1\}\}$，且这 $2p$ 个元素互异：$b\notin\langle a\rangle$，因为奇数阶群中没有 2 阶元。
  - ② "乘法表相同"需要写出 $a^ib^j\cdot a^kb^l=a^{i+(-1)^jk}b^{j+l}$，由此 $a^ib^j\mapsto r^is^j$ 是同构。
  - ③ $k^2\equiv1\Rightarrow k\equiv\pm1$ 用到 $p$ 是素数（$\mathbb Z_p$ 无零因子）。
- **条件边界与典型反例：**
  - 删"$p$ 为素数"，取 $2\cdot9=18$ → $\mathbb Z_3\times\mathbb Z_6$ 与 $\mathbb Z_3\times S_3$ 都既不是 $\mathbb Z_{18}$ 也不是 $D_9$。
  - $k^2\equiv1$ 的多余根：模 $15$ 有 $k=4$，得 $\mathbb Z_{15}\rtimes_4\mathbb Z_2\cong\mathbb Z_3\times D_5$（30 阶），既不是 $\mathbb Z_{30}$ 也不是 $D_{15}$。
- **来源溯源：** [题 (9)](hw06-stepwise.md#p-9)。

### <a id="g-24"></a>[ADD] G-24 [算阶与指数] 直积中 $p^k$ 阶元计数（解数相乘 + 差分）
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-24)

<details><summary>被引用于 17 处</summary>

**索引**：[G-41 条目](../lemma-library.md#g-41) · [反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (11)](#tbl-11) · [反例池补丁](#patch-pool) · [附录 (11)](#app-11)

**hw06 逐步**：[(11)](hw06-stepwise.md#p-11)

**hw05 Diff**：[G-33 卡 第 8 步](hw05-diff.md#g-33-8)

**hw02 Diff**：[专题 B](hw02-diff.md#topic-b)

**hw03 Diff**：[G-41 卡](hw03-diff.md#g-41) · [G-41 卡 第 5 步](hw03-diff.md#g-41-5) · [专题 G](hw03-diff.md#topic-g)

**hw06r Diff**：[G-65 卡 第 14 步](hw06r-diff.md#g-65-14) · [专题 Z](hw06r-diff.md#topic-z)

**hw06r 逐步**：[(1) 第 7 步](hw06r-stepwise.md#p-1-7) · [(S3) 第 5 步](hw06r-stepwise.md#p-s3-5) · [(S6) 第 3 步](hw06r-stepwise.md#p-s6-3) · [(S6) 第 5 步](hw06r-stepwise.md#p-s6-5)

</details>
<!-- gen:end -->

- **精确命题：** 记 $S_G(m)=\#\{x\in G:x^m=e\}$，则：
  1. $S_{\mathbb Z_n}(m)=\gcd(m,n)$；
  2. $S_{G_1\times G_2}(m)=S_{G_1}(m)\,S_{G_2}(m)$（对任意群成立）；
  3. 对素数幂 $p^k$（$k\ge1$），若 $S_G(p^k)$ 有限（例如 $G$ 有限；$G$ 本身可以无限），则 $p^k$ 阶元的个数为 $S_G(p^k)-S_G(p^{k-1})$。

  合并得：$\mathbb Z_{n_1}\times\cdots\times\mathbb Z_{n_r}$ 中 $p^k$ 阶元的个数为 $\prod_i\gcd(p^k,n_i)-\prod_i\gcd(p^{k-1},n_i)$。
- **考场触发信号：** "求 $\mathbb Z_m\oplus\mathbb Z_n$ 中所有 $d$ 阶元 / 它们的个数"；"有多少个 $d$ 阶循环子群"（再除以 $\varphi(d)$）。
- **一句话复现锚点：** $mx\equiv0\pmod n\iff\frac{n}{\gcd(m,n)}\mid x$，解集为 $\langle n/\gcd(m,n)\rangle$，共 $\gcd(m,n)$ 个；直积逐分量计数；$x^{p^k}=e\iff\operatorname{ord}(x)\in\{1,p,\dots,p^k\}$，减去阶整除 $p^{k-1}$ 的部分，剩下的阶恰为 $p^k$。例：$\mathbb Z_6\oplus\mathbb Z_9$ 中 9 阶元有 $3\cdot9-3\cdot3=18$ 个。

- **详细证明：**

    **公式 1**

    1. 记 $d=\gcd(m,n)$。对 $x\in\mathbb Z_n$：$mx\equiv0\pmod n\iff\frac nd\mid x$。
        - 【依据】$n\mid mx\iff\frac nd\mid\frac md x$（两边约去 $d$）$\iff\frac nd\mid x$（Euclid 引理，$\gcd(\frac nd,\frac md)=1$）。
    2. $\{0,1,\dots,n-1\}$ 中 $\frac nd$ 的倍数恰为 $0,\frac nd,\dots,(d-1)\frac nd$，共 $d$ 个，所以 $S_{\mathbb Z_n}(m)=\gcd(m,n)$。
        - 【依据】第 1 步；直接计数。

    **公式 2**

    3. $(x,y)^m=(x^m,y^m)$，所以 $(x,y)^m=e\iff x^m=e$ 且 $y^m=e$。
        - 【依据】外直积的逐分量运算，对 $m$ 归纳。
    4. $S_{G_1\times G_2}(m)=S_{G_1}(m)\,S_{G_2}(m)$。
        - 【依据】第 3 步：满足条件的 $(x,y)$ 恰好构成两个解集的笛卡尔积。

    **公式 3**

    5. <a id="g-24-5"></a>$x^{p^k}=e\iff\operatorname{ord}x\mid p^k\iff\operatorname{ord}x\in\{1,p,\dots,p^k\}$。
        - 【依据】[F-01](../foundations.md#f-01)（$x^m=e\iff\operatorname{ord}x\mid m$）；算术基本定理。
    6. 阶恰为 $p^k$ 的元素，就是满足 $x^{p^k}=e$ 而不满足 $x^{p^{k-1}}=e$ 的元素，个数为 $S_G(p^k)-S_G(p^{k-1})$。
        - 【依据】第 5 步分别用于 $k$ 与 $k-1$；后一个解集含于前一个（$x^{p^{k-1}}=e\Rightarrow x^{p^k}=e$），所以 $S_G(p^k)$ 有限时 $S_G(p^{k-1})$ 也有限，有限集的差集元素个数等于个数之差。

    **合并公式**

    7. 在 $\mathbb Z_{n_1}\times\cdots\times\mathbb Z_{n_r}$ 中，$S(p^k)=\prod_i\gcd(p^k,n_i)$，$S(p^{k-1})=\prod_i\gcd(p^{k-1},n_i)$，相减即得 $p^k$ 阶元的个数。
        - 【依据】公式 2（对因子个数 $r$ 归纳）；公式 1；公式 3。

- **隐藏胶水与易错点：**
  - ① 列举时用 [G-10](#g-10)：$\operatorname{ord}(a,b)=\operatorname{lcm}$。它等于 $p^k$ ⟺ 至少一个分量的阶恰为 $p^k$，其余分量的阶整除 $p^k$；并不是"每个分量的阶都是 $p^k$"。
  - ② 一般的 $d$ 不能只做一次差分，需要对 $d$ 的因子做容斥（Möbius 反演）。
  - ③ 求 $d$ 阶**循环子群**的个数时，要除以 $\varphi(d)$。
  - ④ 公式 3 的数值相减只需要解集 $\{x:x^{p^k}=e\}$ 有限（较小的解集随之有限），不需要 $G$ 有限：无限群 $\mathbb Z\times\mathbb Z_p$ 中 $S(p)=p$、$S(1)=1$，恰有 $p-1$ 个 $p$ 阶元。解集无限时改用集合差：$\{x:\operatorname{ord}x=p^k\}=\{x:x^{p^k}=e\}\setminus\{x:x^{p^{k-1}}=e\}$。例：$\bigoplus_{\mathbb N}\mathbb Z_p$ 中 $S(p)=S(p^2)=\aleph_0$，但 $p^2$ 阶元个数为 0，不能写成 $\aleph_0-\aleph_0$。
- **条件边界与典型反例：**
  - 删"素数幂" → $\mathbb Z_6$ 中取 $d=6$：$S(6)-S(3)=6-3=3$，但 6 阶元只有 $\varphi(6)=2$ 个（多算了 2 阶元 $3$）；正确算法是 $S(6)-S(3)-S(2)+S(1)=2$。
  - 公式 1 删"循环" → $V_4$ 中 $S(2)=4\neq\gcd(2,4)=2$。
- **来源溯源：** [题 (11)](hw06-stepwise.md#p-11)。

---

## 2. UPGRADE

### <a id="g-10"></a>[UPGRADE] G-10（替换旧 G-10）[证循环] 直积元素阶公式与"直积循环"完整判据
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-10)

<details><summary>被引用于 24 处</summary>

**索引**：[G-65 条目](../lemma-library.md#g-65)

**hw06 Diff**：[拆解表 (12)](#tbl-12) · [G-24 卡](#g-24) · [G-11 卡 第 8 步](#g-11-8) · [G-11 卡 第 17 步](#g-11-17) · [附录 (4)](#app-4) · [附录 (11)](#app-11) · [附录 (12)](#app-12)

**hw06 逐步**：[(11) 第 1 步](hw06-stepwise.md#p-11-1) · [(12)](hw06-stepwise.md#p-12)

**hw06r Diff**：[G-65 卡 第 3 步](hw06r-diff.md#g-65-3) · [G-65 卡 第 13 步](hw06r-diff.md#g-65-13) · [G-65 卡 第 15 步](hw06r-diff.md#g-65-15) · [专题 Z](hw06r-diff.md#topic-z)

**hw06r 逐步**：[(1) 第 5 步](hw06r-stepwise.md#p-1-5) · [(S1) 第 6 步](hw06r-stepwise.md#p-s1-6) · [(S1) 第 7 步](hw06r-stepwise.md#p-s1-7) · [(S2) 第 1 步](hw06r-stepwise.md#p-s2-1) · [(S2) 第 2 步](hw06r-stepwise.md#p-s2-2) · [(S2) 第 3 步](hw06r-stepwise.md#p-s2-3) · [(S2) 第 4 步](hw06r-stepwise.md#p-s2-4) · [(S2) 第 6 步](hw06r-stepwise.md#p-s2-6) · [(S3) 第 7 步](hw06r-stepwise.md#p-s3-7) · [(S6) 第 2 步](hw06r-stepwise.md#p-s6-2)

</details>
<!-- gen:end -->

- **精确命题：**
  - (i) 在 $G_1\times G_2$ 中，若 $\operatorname{ord}(g_1)$、$\operatorname{ord}(g_2)$ 都有限，则 $\operatorname{ord}(g_1,g_2)=\operatorname{lcm}(\operatorname{ord}g_1,\operatorname{ord}g_2)$；若其中之一无限，则 $(g_1,g_2)$ 的阶无限。
  - (ii) 设 $G_1,G_2$ 都非平凡，则 $G_1\times G_2$ 循环 $\iff G_1,G_2$ 都是**有限**循环群且 $\gcd(\lvert G_1\rvert,\lvert G_2\rvert)=1$。
  - 特例：$\mathbb Z_m\times\mathbb Z_n\cong\mathbb Z_{mn}\iff\gcd(m,n)=1$；$\mathbb Z\oplus\mathbb Z$ 与 $\mathbb Z\oplus\mathbb Z_n\ (n>1)$ 都不循环。
- **考场触发信号：** "证明某个直积（不）循环"；"$\mathbb Z_m\oplus\mathbb Z_n$ 同构于什么"；"求直积中元素的阶"；直积中出现 $\mathbb Z$。
- **一句话复现锚点：**
  - (i) $(g_1,g_2)^k=e\iff\operatorname{ord}g_1\mid k$ 且 $\operatorname{ord}g_2\mid k$。
  - (ii)⇒：$G_1\cong(G_1\times G_2)/(\{e\}\times G_2)$，而循环群的商仍循环，所以两个因子都循环。若 $G_1\times G_2\cong\mathbb Z$，则 $G_1\times\{e\}$ 与 $\{e\}\times G_2$ 是两个交平凡的非零子群，但在 $\mathbb Z$ 中 $0\neq mn\in m\mathbb Z\cap n\mathbb Z$，矛盾。有限时若 $d=\gcd>1$，由 (i) 每个元素的阶都不超过 $\operatorname{lcm}=\lvert G_1\rvert\lvert G_2\rvert/d<\lvert G\rvert$。
  - (ii)⇐：两个生成元组成的对，其阶为 $\operatorname{lcm}$，等于两阶之积。

- **详细证明：**

    **(i)**

    1. $(g_1,g_2)^k=(g_1^k,g_2^k)$。
        - 【依据】外直积的逐分量运算，对 $k$ 归纳。
    2. <a id="g-10-2"></a>两个阶都有限时，$(g_1,g_2)^k=(e,e)\iff\operatorname{ord}g_1\mid k$ 且 $\operatorname{ord}g_2\mid k\iff\operatorname{lcm}\mid k$，所以 $\operatorname{ord}(g_1,g_2)=\operatorname{lcm}(\operatorname{ord}g_1,\operatorname{ord}g_2)$。
        - 【依据】第 1 步；[F-01](../foundations.md#f-01)（$x^k=e\iff\operatorname{ord}x\mid k$）；初等数论（公倍数恰为 $\operatorname{lcm}$ 的倍数）；阶的定义。
    3. 若某个 $\operatorname{ord}g_i$ 无限，则对一切正整数 $k$，$g_i^k\neq e$，于是 $(g_1,g_2)^k$ 的第 $i$ 个分量不是 $e$，$(g_1,g_2)$ 的阶无限。
        - 【依据】阶的定义；第 1 步。

    **(ii) ⇒**（设 $G_1,G_2$ 非平凡，$G_1\times G_2$ 循环）

    4. <a id="g-10-4"></a>坐标投影 $\pi_1(x,y)=x$、$\pi_2(x,y)=y$ 是满同态，所以 $G_1=\pi_1(G_1\times G_2)$、$G_2=\pi_2(G_1\times G_2)$ 都循环。
        - 【依据】外直积的逐分量运算；[F-17](../foundations.md#f-17)（循环群的同态像循环）。
    5. <a id="g-10-5"></a>若 $G_1\times G_2$ 无限，取同构 $\psi:G_1\times G_2\to\mathbb Z$，则 $\psi(G_1\times\{e\})=m\mathbb Z$、$\psi(\{e\}\times G_2)=n\mathbb Z$，且 $m,n\neq0$。
        - 【依据】[F-18](../foundations.md#f-18)（无限循环群同构于 $\mathbb Z$；$\mathbb Z$ 的子群都是 $m\mathbb Z$）；[F-15](../foundations.md#f-15)（同构把子群映成同阶子群），$G_1,G_2$ 非平凡，所以像也非平凡。
    6. <a id="g-10-6"></a>但 $(G_1\times\{e\})\cap(\{e\}\times G_2)=\{(e,e)\}$，而 $m\mathbb Z\cap n\mathbb Z\neq\{0\}$，矛盾。所以 $G_1\times G_2$ 有限，$G_1$、$G_2$ 都有限。
        - 【依据】逐分量比较；[F-18](../foundations.md#f-18)（$m,n\neq0$ 时 $m\mathbb Z\cap n\mathbb Z\neq\{0\}$）；$\psi$ 是双射，所以 $\psi(A\cap B)=\psi(A)\cap\psi(B)$。
    7. <a id="g-10-7"></a>有限时若 $d=\gcd(\lvert G_1\rvert,\lvert G_2\rvert)>1$，则每个 $(x,y)$ 的阶整除 $\operatorname{lcm}(\lvert G_1\rvert,\lvert G_2\rvert)=\lvert G_1\rvert\lvert G_2\rvert/d<\lvert G_1\times G_2\rvert$，没有元素生成全群，矛盾。所以 $\gcd=1$。
        - 【依据】第 2 步；[F-01](../foundations.md#f-01)（$\operatorname{ord}x\mid\lvert G_1\rvert$，$\operatorname{ord}y\mid\lvert G_2\rvert$；$\lvert\langle z\rangle\rvert=\operatorname{ord}z$）；初等数论（$\operatorname{lcm}\cdot\gcd=$ 两数之积）。

    **(ii) ⇐**

    8. <a id="g-10-8"></a>设 $G_1=\langle g_1\rangle$、$G_2=\langle g_2\rangle$ 有限且阶互素，则 $\operatorname{ord}(g_1,g_2)=\lvert G_1\rvert\lvert G_2\rvert$，所以 $G_1\times G_2=\langle(g_1,g_2)\rangle$。
        - 【依据】第 2 步；[F-01](../foundations.md#f-01)（$\operatorname{ord}g_i=\lvert G_i\rvert$；$\lvert\langle z\rangle\rvert=\operatorname{ord}z$）；初等数论（互素时 $\operatorname{lcm}$ 等于乘积）；有限集包含且等大则相等。

    **特例**

    9. <a id="g-10-9"></a>$\mathbb Z_m\times\mathbb Z_n\cong\mathbb Z_{mn}\iff\gcd(m,n)=1$。
        - 【依据】$m,n\ge2$ 时用第 4–8 步（$\mathbb Z_m,\mathbb Z_n$ 是有限循环群）与 [F-14](../foundations.md#f-14)（$mn$ 阶循环群同构于 $\mathbb Z_{mn}$）；$m$ 或 $n$ 为 1 时 $\gcd=1$，直积同构于另一个因子，两边都成立。
    10. $\mathbb Z\oplus\mathbb Z$ 与 $\mathbb Z\oplus\mathbb Z_n\ (n>1)$ 都不循环。
        - 【依据】第 5、6 步（循环直积的两个非平凡因子必须有限），而 $\mathbb Z$ 无限。

- **隐藏胶水与易错点：**
  - ① "循环群的同态像仍循环"（生成元映到生成元）是证明"不循环"的通用武器：只要找到一个不循环的商，例如 $\mathbb Z\oplus\mathbb Z\twoheadrightarrow\mathbb Z_2\oplus\mathbb Z_2$。
  - ② 无限情形不能比较阶数，要用"$\mathbb Z$ 的两个非零子群交非零"，或用"$\mathbb Z$ 无挠"排除 $\mathbb Z\times$（有限群）。
  - ③ 方向 ⇒ 中"各因子循环"对任意群成立，"阶互素"只对有限因子有意义。
- **条件边界与典型反例：**
  - 删"阶互素" → $V_4=\mathbb Z_2\times\mathbb Z_2$ 不循环。
  - 删"有限" → $\mathbb Z\times\mathbb Z_2$：两个因子都循环，但有非零挠元 $(0,1)$，而 $\mathbb Z$ 无挠，所以不循环。
  - 删"有限" → $\mathbb Z\oplus\mathbb Z$（题 12）：它本身无挠，挠元论证不适用。改用第 5、6 步（$\mathbb Z\times0$ 与 $0\times\mathbb Z$ 是两个交平凡的非零子群，而 $\mathbb Z$ 中任两个非零子群交非零），或用非循环的商 $\mathbb Z\oplus\mathbb Z\twoheadrightarrow\mathbb Z_2\oplus\mathbb Z_2$，或直接反设一个生成元推出矛盾（[附录题 12](#app-12)）。
- **来源溯源：** 旧 [G-10](#g-10) + [题 (11)](hw06-stepwise.md#p-11)[(12)](hw06-stepwise.md#p-12)。

### <a id="g-11"></a>[UPGRADE] G-11（替换旧 G-11）[证交换/证循环] Sylow 全正规 ⇒ Sylow 内直积；阶型判据
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-11)

<details><summary>被引用于 11 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (4)](#tbl-4) · [拆解表 (5)](#tbl-5) · [反例池补丁](#patch-pool) · [SKIP](#skip) · [附录 (4)](#app-4) · [附录 (5)](#app-5)

**hw06 逐步**：[(4)](hw06-stepwise.md#p-4) · [(5)](hw06-stepwise.md#p-5)

**hw06r Diff**：[G-66 卡 第 9 步](hw06r-diff.md#g-66-9)

**hw06r 逐步**：[(2) 第 7 步](hw06r-stepwise.md#p-2-7)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 有限，$\lvert G\rvert=p_1^{a_1}\cdots p_k^{a_k}$。若对每个 $i$ 都有 $n_{p_i}=1$（即各 Sylow 子群 $P_i$ 都正规），则 $G=P_1\times\cdots\times P_k$（内直积）。从而 $G$ 交换 $\iff$ 各 $P_i$ 交换，$G$ 循环 $\iff$ 各 $P_i$ 循环。常用阶型（Sylow 算术直接迫使 $n_p=1$）：
  1. $\lvert G\rvert=pq$，$p<q$，$p\nmid q-1$ ⇒ $G\cong\mathbb Z_{pq}$（即旧 [G-11](#g-11)）；
  2. $\lvert G\rvert=p^2q$（$p\neq q$ 为素数），$p\nmid q-1$ 且 $q\nmid p^2-1$ ⇒ $G$ 交换，$G\cong\mathbb Z_{p^2q}$ 或 $\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_q$。
- **考场触发信号：** "证明 $N$ 阶群必循环 / 必交换"，且 $N$ 只含少数几个素因子。做法是逐个素数列出 $n_p$ 的候选，再用"$n_p\mid m$ 且 $n_p\equiv1\pmod p$"排除。实例：$85=5\cdot17$，$175=5^2\cdot7$，$45=3^2\cdot5$。
- **一句话复现锚点：** 对 $j$ 归纳。$M_j=P_1\cdots P_j$ 是正规子群之积，所以正规；各 $\lvert P_i\rvert$ 两两互素 ⇒ $M_{j-1}\cap P_j=\{e\}$ ⇒ $\lvert M_j\rvert=\lvert M_{j-1}\rvert\lvert P_j\rvert$。$j=k$ 时 $M_k=G$，逐层用 [G-08](../foundations.md#g-08) 得到内直积。阶型 2：$n_q\in\{1,p,p^2\}$，而 $n_q=p$ 或 $p^2$ 都推出 $q\mid p^2-1$；$n_p\in\{1,q\}$，而 $n_p=q$ 推出 $p\mid q-1$。$P_p$ 为 $p^2$ 阶，故交换（[G-04](../foundations.md#g-04)）；$P_q$ 循环。

- **详细证明：**

    **主命题**（记 $P_i\in\mathrm{Syl}_{p_i}(G)$，$\lvert P_i\rvert=p_i^{a_i}$，$M_j=P_1\cdots P_j$）

    1. <a id="g-11-1"></a>每个 $P_i\trianglelefteq G$。
        - 【依据】[F-11](../foundations.md#f-11)（$n_p=1\iff$ Sylow $p$-子群正规）。
    2. $M_1=P_1\trianglelefteq G$，$\lvert M_1\rvert=p_1^{a_1}$。
        - 【依据】第 1 步。
    3. <a id="g-11-3"></a>设 $j\ge2$，$M_{j-1}\trianglelefteq G$ 且 $\lvert M_{j-1}\rvert=\prod_{i<j}p_i^{a_i}$，则 $M_j=M_{j-1}P_j\trianglelefteq G$。
        - 【依据】[F-16](../foundations.md#f-16)（两个正规子群之积是正规子群）。
    4. <a id="g-11-4"></a>$M_{j-1}\cap P_j=\{e\}$，$\lvert M_j\rvert=\lvert M_{j-1}\rvert\,\lvert P_j\rvert=\prod_{i\le j}p_i^{a_i}$。
        - 【依据】[F-04](../foundations.md#f-04)（阶互素的有限子群交平凡）；[G-08(b)](../foundations.md#g-08)（$\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert$）。
    5. <a id="g-11-5"></a>$M_k=G$，且每个 $M_j\cong M_{j-1}\times P_j$，逐层展开得 $G\cong P_1\times\cdots\times P_k$。
        - 【依据】第 4 步（$\lvert M_k\rvert=\lvert G\rvert$）；[G-08(a)](../foundations.md#g-08)（两个交平凡、乘积为全群的正规子群给出 $H\times K\cong G$），用于群 $M_j$ 及其子群 $M_{j-1}$、$P_j$（它们在 $G$ 中正规，所以在 $M_j$ 中也正规）；直积的因子换成同构的群，直积仍同构（逐分量的同构 $\varphi\times\psi$）；直积的结合律（$(A\times B)\times C\cong A\times(B\times C)$，逐分量验证）。

    **交换 / 循环等价**

    6. $G$ 交换 $\iff$ 各 $P_i$ 交换。
        - 【依据】（⇐）第 5 步：逐分量运算的直积中各分量交换则整体交换，同构保持交换性（$\varphi(x)\varphi(y)=\varphi(xy)$）；（⇒）交换群的子群交换。
    7. <a id="g-11-7"></a>若 $G$ 循环，则各 $P_i$ 循环。
        - 【依据】[F-17](../foundations.md#f-17)（循环群的子群循环）。
    8. <a id="g-11-8"></a>若各 $P_i$ 循环，则 $G$ 循环。
        - 【依据】[G-10(ii)](#g-10)（两个有限循环群阶互素 ⇒ 直积循环），对 $k$ 归纳使用（$P_1\times\cdots\times P_{j-1}$ 的阶与 $\lvert P_j\rvert$ 互素）；第 5 步；[F-17](../foundations.md#f-17)（循环群的同构像循环）。

    **阶型 1：$\lvert G\rvert=pq$，$p<q$，$p\nmid q-1$**

    9. $n_q\mid p$ 且 $n_q\equiv1\pmod q$；$n_q\in\{1,p\}$，而 $1<p<q$ 使 $p\not\equiv1\pmod q$，所以 $n_q=1$。
        - 【依据】Sylow 第三定理（$n_p\mid m$ 且 $n_p\equiv1\pmod p$）；直接计算。
    10. $n_p\mid q$ 且 $n_p\equiv1\pmod p$；$n_p\in\{1,q\}$，而 $p\nmid q-1$ 即 $q\not\equiv1\pmod p$，所以 $n_p=1$。
        - 【依据】Sylow 第三定理；题设。
    11. <a id="g-11-11"></a>两个 Sylow 子群的阶都是素数，因而循环，所以 $G$ 循环，$G\cong\mathbb Z_{pq}$。
        - 【依据】[F-05](../foundations.md#f-05)（素数阶群循环）；第 1–8 步；[F-14](../foundations.md#f-14)（$n$ 阶循环群同构于 $\mathbb Z_n$）。

    **阶型 2：$\lvert G\rvert=p^2q$，$p\nmid q-1$，$q\nmid p^2-1$**

    12. $n_q\mid p^2$ 且 $n_q\equiv1\pmod q$，所以 $n_q\in\{1,p,p^2\}$。若 $n_q=p$，则 $q\mid p-1$，从而 $q\mid p^2-1$；若 $n_q=p^2$，则 $q\mid p^2-1$。两者都与题设矛盾，所以 $n_q=1$。
        - 【依据】Sylow 第三定理；算术基本定理（$p^2$ 的正因子为 $1,p,p^2$）；$p^2-1=(p-1)(p+1)$。
    13. $n_p\mid q$ 且 $n_p\equiv1\pmod p$，所以 $n_p\in\{1,q\}$；$n_p=q$ 意味着 $p\mid q-1$，与题设矛盾，所以 $n_p=1$。
        - 【依据】Sylow 第三定理；题设。
    14. <a id="g-11-14"></a>$P_p$（$p^2$ 阶）交换，$P_q$（$q$ 阶）循环因而交换，所以 $G$ 交换。
        - 【依据】[G-04(b)](../foundations.md#g-04)（$p^2$ 阶群交换）；[F-05](../foundations.md#f-05)（素数阶群循环）；循环群交换（指数律）；第 1–6 步。
    15. <a id="g-11-15"></a>若 $P_p$ 有 $p^2$ 阶元，则 $P_p\cong\mathbb Z_{p^2}$。
        - 【依据】[F-01](../foundations.md#f-01)（$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；[F-14](../foundations.md#f-14)（$n$ 阶循环群同构于 $\mathbb Z_n$）。
    16. <a id="g-11-16"></a>否则 $P_p$ 的非单位元都是 $p$ 阶。取 $x\neq e$ 与 $y\notin\langle x\rangle$，则 $\langle x\rangle\cap\langle y\rangle=\{e\}$，$\lvert\langle x\rangle\langle y\rangle\rvert=p^2$，所以 $P_p=\langle x\rangle\langle y\rangle\cong\mathbb Z_p\times\mathbb Z_p$。
        - 【依据】[F-01](../foundations.md#f-01)（元素的阶整除 $p^2$，不是 $p^2$ 就是 $1$ 或 $p$）；$\langle x\rangle\cap\langle y\rangle$ 是 $p$ 阶群 $\langle y\rangle$ 的子群，由 Lagrange 只能是 $\{e\}$ 或 $\langle y\rangle$，后者会给出 $y\in\langle x\rangle$；[G-08(b)](../foundations.md#g-08)；$P_p$ 交换，其子群都正规；[G-08(a)](../foundations.md#g-08)；[F-14](../foundations.md#f-14)。
    17. <a id="g-11-17"></a>$G\cong\mathbb Z_{p^2}\times\mathbb Z_q\cong\mathbb Z_{p^2q}$，或 $G\cong\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_q$。
        - 【依据】第 5、15、16 步；直积的因子换成同构的群，直积仍同构；[G-10(ii)](#g-10)（$\gcd(p^2,q)=1$ ⇒ $\mathbb Z_{p^2}\times\mathbb Z_q$ 循环）；[F-14](../foundations.md#f-14)。

- **隐藏胶水与易错点：**
  - ① 若干正规子群之积仍是正规子群；阶互素的子群交平凡（Lagrange）。
  - ② 列 $n_p$ 候选时必须穷举 $m$ 的**所有**因子。$p^2q$ 型中 $n_q=p^2$ 这一支最容易漏。$n_q=p$ 只在 $q\mid p-1$ 时可能；$n_q=p^2$ 只要求 $q\mid p^2-1=(p-1)(p+1)$，即 $q\mid p-1$ **或** $q\mid p+1$。其中 $q\mid p+1$ 且 $q\nmid p-1$ 是只有 $n_q=p^2$ 这一支才可能出现的情形（$q=2$、$p$ 为奇素数时 $q$ 同时整除 $p\pm1$，$n_q=p$ 仍然可能：$S_3\times C_3$（18 阶，$p=3$，$q=2$）有 $n_2=3=p$。$q\mid p+1$、$q\nmid p-1$ 的例子： $A_4$ 有 $n_3=4$，$3\mid2+1$；75 阶非交换群 $(\mathbb Z_5\times\mathbb Z_5)\rtimes\mathbb Z_3$ 有 $n_3=25$，$3\mid5+1$），但 $n_q=p^2$ 并不推出 $q\mid p+1$：147 阶群 $\mathbb F_7^2\rtimes C_3$（生成元作用为数乘 $2$，$2^3\equiv1\pmod7$）有 $n_3=49$，而 $3\mid7-1$、$3\nmid7+1$。所以这里应检查的是 $q\nmid p^2-1$ 整体。
  - ③ 阶型 2 只能推出交换，推不出循环。
- **条件边界与典型反例：**
  - 删"Sylow 全正规" → $S_3$：Sylow 子群 $\mathbb Z_2$、$\mathbb Z_3$ 都循环，但 $n_2=3$，$S_3$ 非交换。
  - 阶型 2 删"$q\nmid p^2-1$" → $\lvert G\rvert=18=3^2\cdot2$，$D_9$ 有 $n_2=9$，非交换。
  - 阶型 2 删"$p\nmid q-1$" → $\lvert G\rvert=20=2^2\cdot5$，$D_{10}$ 有 $n_2=5$，非交换。
  - 把"交换"加强为"循环"不成立 → 45 阶群 $\mathbb Z_3\times\mathbb Z_3\times\mathbb Z_5$。
- **来源溯源：** 旧 [G-11](#g-11) + [题 (4)](hw06-stepwise.md#p-4)[(5)](hw06-stepwise.md#p-5)。

---

## 3. PATCH

### <a id="patch-g-02"></a>[PATCH] G-02 指标阶乘判别法
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-02)
<!-- gen:end -->

- **新触发信号（Sylow 版）：** 若 $n_p>1$ 且 $\lvert G\rvert\nmid n_p!$，则 $G$ 非单。取 $H=N_G(P)$，则 $[G:H]=n_p$，[G-02](hw05-diff.md#g-02) 给出的非平凡正规子群 $K$ 满足 $K\le H\subsetneq G$。等价写法：$G$ 共轭作用于 $\mathrm{Syl}_p(G)$，得 $G\to S_{n_p}$；作用传递 ⇒ 像非平凡 ⇒ 核是真子群；$\lvert G\rvert\nmid n_p!$ ⇒ 核非平凡。适用的阶：$24$（$n_2\in\{1,3\}$）、$36$（$n_3\in\{1,4\}$）、$48$（$n_2\in\{1,3\}$）。
- **易漏细节：** 证"非单"要同时验证核**非平凡**（来自 $\lvert G\rvert\nmid n!$）和核是**真子群**（来自 $K\le H\neq G$，即 $n_p>1$）。$n_p=1$ 的分支要另外说明 $P$ 是真的非平凡正规子群，这需要 $p\mid\lvert G\rvert$（否则 $P=\{e\}$）且 $\lvert G\rvert$ 不是 $p$ 的方幂。完整分支（设 $p\mid\lvert G\rvert$）：
  - $n_p=1$，$\lvert G\rvert$ 不是 $p$ 的方幂 ⇒ $P$ 是非平凡真正规子群；
  - $\lvert G\rvert=p^a$，$a\ge2$ ⇒ 由 [G-16](../foundations.md#g-16) 取 $p$ 阶正规子群；
  - $\lvert G\rvert=p$ ⇒ $G\cong\mathbb Z_p$ 是单群（[G-16](../foundations.md#g-16) 只给出 $\{e\}$ 与 $G$），不能断言非单；
  - $n_p>1$ 且 $\lvert G\rvert\nmid n_p!$ ⇒ 用下面的 Sylow 版。
- **更锐利反例：** 条件 $\lvert G\rvert\nmid n_p!$ 不能删 → $A_5$：$n_5=6$，$60\mid720$，而 $A_5$ 是单群。

- **详细证明：**

    **Sylow 版**

    1. <a id="patch-g-02-1"></a>设 $P\in\mathrm{Syl}_p(G)$，$H=N_G(P)$。$G$ 以共轭作用于 $\mathrm{Syl}_p(G)$，只有一条轨道，$P$ 的稳定化子是 $H$，所以 $[G:H]=n_p$。
        - 【依据】[F-10](../foundations.md#f-10)（Sylow 子群的共轭仍是 Sylow 子群，作用定义良好）；Sylow 第二定理（任意两个 Sylow $p$-子群共轭，所以只有一条轨道）；正规化子的定义；轨道-稳定化子定理（轨道长 $=[G:\operatorname{Stab}]$）。
    2. <a id="patch-g-02-2"></a>$K=\bigcap_x xHx^{-1}$ 是 $G$ 的非平凡正规子群，且 $K\le H$。
        - 【依据】[G-02](hw05-diff.md#g-02)（$[G:H]=n$ 且 $\lvert G\rvert\nmid n!$ ⇒ $\bigcap xHx^{-1}$ 是含于 $H$ 的非平凡正规子群），取 $n=n_p$。
    3. $n_p>1$ ⇒ $H\neq G$ ⇒ $K\neq G$，所以 $K$ 是非平凡真正规子群，$G$ 非单。
        - 【依据】第 1 步（$[G:H]=n_p>1$）；$K\le H$；单群的定义。

    **$n_p=1$ 的分支**

    4. <a id="patch-g-02-4"></a>设 $p\mid\lvert G\rvert$。若 $n_p=1$，则 $P\trianglelefteq G$；$P\neq\{e\}$；当 $\lvert G\rvert$ 不是 $p$ 的方幂时 $P\neq G$。所以 $P$ 是非平凡真正规子群。
        - 【依据】[F-11](../foundations.md#f-11)（$n_p=1\iff$ Sylow 子群正规）；Sylow 子群的定义（$\lvert P\rvert$ 是 $\lvert G\rvert$ 的 $p$-部分，$p\mid\lvert G\rvert$ 时大于 1，$\lvert G\rvert$ 不是 $p$ 的方幂时小于 $\lvert G\rvert$）。

    **适用阶**

    5. $24=2^3\cdot3$：$n_2\mid3$ 且 $n_2$ 为奇数，$n_2\in\{1,3\}$；$24\nmid3!=6$。
        - 【依据】Sylow 第三定理（$n_p\mid m$ 且 $n_p\equiv1\pmod p$）；直接计算。
    6. $36=2^2\cdot3^2$：$n_3\mid4$ 且 $n_3\equiv1\pmod3$，$n_3\in\{1,4\}$；$36\nmid4!=24$。
        - 【依据】Sylow 第三定理；直接计算（$2\not\equiv1\pmod3$）。
    7. $48=2^4\cdot3$：$n_2\mid3$ 且 $n_2$ 为奇数，$n_2\in\{1,3\}$；$48\nmid3!=6$。
        - 【依据】Sylow 第三定理；直接计算。
    8. 24、36、48 阶群都不是单群。
        - 【依据】第 5–7 步：$n_p>1$ 时用第 1–3 步，$n_p=1$ 时用第 4 步（这三个阶都不是素数幂）。

- **来源：** [题 (6)](hw06-stepwise.md#p-6)。

### <a id="patch-g-03"></a>[PATCH] G-03 特征子群传递正规性
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-03)
<!-- gen:end -->

- **新增特征子群来源：** 正规 Hall 子群（满足 $\gcd(\lvert N\rvert,[G:N])=1$ 的正规子群）是特征子群（[G-20](#g-20) 推论 2）；更一般地，"$G$ 中唯一的某阶子群"是特征子群。
- **新触发场景：** $P\in\mathrm{Syl}_p(M)$、$P\trianglelefteq M$、$M\trianglelefteq G$ ⇒ $P\trianglelefteq G$。取 $M=N_G(P)$ 就是题 7（见 [G-22](#g-22)）。[G-17](#g-17) 推论中把 $N$ 的奇阶正规子群逐层提升到 $G$，走的也是这条链。

- **详细证明：**

    1. <a id="patch-g-03-1"></a>正规 Hall 子群是 $G$ 中唯一的该阶子群，因而是特征子群。
        - 【依据】[G-20](#g-20) 推论 2。
    2. <a id="patch-g-03-2"></a>若 $H$ 是 $G$ 中唯一的 $k$ 阶子群，则 $H\operatorname{char}G$。
        - 【依据】[F-15](../foundations.md#f-15)（自同构把 $k$ 阶子群映成 $k$ 阶子群，所以唯一的 $k$ 阶子群是特征子群）。
    3. <a id="patch-g-03-3"></a>设 $P\in\mathrm{Syl}_p(M)$、$P\trianglelefteq M$、$M\trianglelefteq G$。则 $P$ 是 $M$ 唯一的 Sylow $p$-子群，即 $M$ 中唯一的 $\lvert P\rvert$ 阶子群。
        - 【依据】[F-11](../foundations.md#f-11)（Sylow 子群正规 $\iff$ 唯一），在 $M$ 中使用；Sylow 子群的定义（$M$ 的 $\lvert P\rvert$ 阶子群都是 Sylow $p$-子群）。
    4. <a id="patch-g-03-4"></a>$P\operatorname{char}M$，从而 $P\trianglelefteq G$。
        - 【依据】第 2、3 步；[G-03](../foundations.md#g-03)（特征子群在正规子群中 ⇒ 在全群中正规）。

- **来源：** [题 (7)](hw06-stepwise.md#p-7)[(8)](hw06-stepwise.md#p-8)。

### <a id="patch-g-08"></a>[PATCH] G-08 内直积识别与子群乘积算阶公式
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-08)
<!-- gen:end -->

- **补充结论：** 内直积 $G=H\times K$ ⇒ $G/H\cong K$，$G/K\cong H$（投影 $hk\mapsto k$ 的核为 $H$）。其实只需一侧正规：若 $H\trianglelefteq G$、$K\le G$、$HK=G$、$H\cap K=\{e\}$，则 $K\to G/H,\ k\mapsto kH$ 是同构（单射来自 $H\cap K=\{e\}$，满射来自 $G=KH$）。
- **新触发信号：** 交换群中验证内直积，只需检查"交平凡 + 乘积为全群"，正规性自动成立。例：$\mathbb R^*=\mathbb R^+\times\{\pm1\}$，同构为 $x\mapsto(\lvert x\rvert,\operatorname{sgn}x)$。
- **易错反例：**
  - ① 反向不成立：$H\trianglelefteq G$ 且 $G/H\cong K\le G$，推不出 $G\cong H\times K$。例：$S_3/A_3\cong\mathbb Z_2$，但 $S_3\not\cong\mathbb Z_3\times\mathbb Z_2$；$\mathbb Z_4/\langle2\rangle\cong\langle2\rangle$，但 $\mathbb Z_4\not\cong\mathbb Z_2\times\mathbb Z_2$。
  - ② 同构的正规子群，商未必同构：在 $\mathbb Z_2\times\mathbb Z_4$ 中 $\langle(1,0)\rangle\cong\langle(0,2)\rangle\cong\mathbb Z_2$，但两个商分别 $\cong\mathbb Z_4$ 与 $\mathbb Z_2\times\mathbb Z_2$。

- **详细证明：**

    1. 设 $H\trianglelefteq G$、$K\le G$、$HK=G$、$H\cap K=\{e\}$。定义 $\theta:K\to G/H$，$\theta(k)=kH$，它是同态。
        - 【依据】商群运算（$kk'H=(kH)(k'H)$）。
    2. <a id="patch-g-08-2"></a>$\theta$ 是满射：任意 $gH$，由 $G=HK=KH$ 写 $g=kh$（$k\in K$，$h\in H$），则 $gH=kH=\theta(k)$。
        - 【依据】[F-16](../foundations.md#f-16)（$H\trianglelefteq G$、$K\le G$ ⇒ $HK=KH$）；陪集相等的判别（$khH=kH$）。
    3. $\theta$ 是单射：$\theta(k)=H\iff k\in H\cap K=\{e\}$。
        - 【依据】陪集相等的判别；同态单射 $\iff$ 核平凡。
    4. $K\cong G/H$。
        - 【依据】第 1–3 步；同构的定义。
    5. 内直积 $G=H\times K$ 时 $H,K$ 都正规，对 $(H,K)$ 与 $(K,H)$ 各用一次第 1–4 步，得 $G/H\cong K$、$G/K\cong H$。
        - 【依据】内直积的定义；交换两者角色时条件仍成立（$KH=HK=G$，$K\cap H=\{e\}$）。
    6. 交换群中每个子群都正规，所以验证内直积只需检查 $H\cap K=\{e\}$ 与 $HK=G$。
        - 【依据】交换群的子群都正规；内直积的定义。

- **来源：** [题 (10)(c)](hw06-stepwise.md#p-10)、(14)。

### <a id="patch-g-14"></a>[PATCH] G-14 有限 $p$-群正规化子严格扩张
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-14)
<!-- gen:end -->

- **更短锚点（免归纳，不用 [G-15](../foundations.md#g-15)）：** 由 [G-18](#g-18) 取法 3，$[N_G(H):H]\equiv[G:H]\equiv0\pmod p$（$H\subsetneq G$ ⇒ $[G:H]$ 是 $p$ 的正幂）。又 $[N_G(H):H]\ge1$，所以它 $\ge p$，即 $H\subsetneq N_G(H)$。同一个同余还给出：有限群中不是 Sylow 子群的 $p$-子群 $H$ 满足 $p\mid[N_G(H):H]$。

- **详细证明：**

    1. 设 $G$ 为有限 $p$-群，$H\subsetneq G$，则 $[G:H]$ 是 $p$ 的正幂。
        - 【依据】Lagrange（$[G:H]$ 整除 $p^n$）；算术基本定理；$H\neq G$ ⇒ $[G:H]>1$。
    2. <a id="patch-g-14-2"></a>$[N_G(H):H]\equiv[G:H]\equiv0\pmod p$。
        - 【依据】[G-18](#g-18) 取法 3（$p$-子群 $H$ 满足 $[N_G(H):H]\equiv[G:H]\pmod p$）；第 1 步。
    3. <a id="patch-g-14-3"></a>$[N_G(H):H]\ge p$，所以 $H\subsetneq N_G(H)$。
        - 【依据】[F-09](../foundations.md#f-09)（$H\le N_G(H)$，指数是正整数）；第 2 步（它被 $p$ 整除）。
    4. <a id="patch-g-14-4"></a>一般有限群中，若 $p$-子群 $H$ 不是 Sylow 子群，则 $p\mid[G:H]$，从而 $p\mid[N_G(H):H]$。
        - 【依据】Sylow 子群的定义（$\lvert H\rvert$ 小于 $\lvert G\rvert$ 的 $p$-部分，所以 $[G:H]$ 被 $p$ 整除）；[G-18](#g-18) 取法 3。

- **来源：** [题 (2)](hw06-stepwise.md#p-2) 的方法迁移。

### <a id="patch-pool"></a>[PATCH] 常驻反例池
- $D_9$（18 阶）：$n_2=9$，说明 $p^2q$ 型必须要求 $q\nmid p^2-1$（[G-11](#g-11)）。
- $D_{10}$（20 阶）：$n_2=5$，说明 $p^2q$ 型必须要求 $p\nmid q-1$（[G-11](#g-11)）。
- $\mathbb Z_3\times\mathbb Z_3\times\mathbb Z_5$（45 阶）：$p^2q$ 型只能推出交换，推不出循环。
- $A_5$：$n_5=6$ 且 $60\mid6!$，是 [G-02](hw05-diff.md#g-02) 的 Sylow 版失效时的单群。
- $\mathbb Z_2\times\mathbb Z_4$：同构的子群，商不同构（[G-08](../foundations.md#g-08)）。
- $\mathbb Z_{15}\rtimes_4\mathbb Z_2\cong\mathbb Z_3\times D_5$（30 阶）：$k^2\equiv1\pmod n$ 有 $\pm1$ 以外的根（[G-23](#g-23)）。
- $\bigoplus_{\mathbb N}\mathbb Z_p$：每个非单位元的阶都是 $p$ 的无限群（[G-19](#g-19)）；$S(p)=S(p^2)=\aleph_0$，[G-24](#g-24) 的差分公式在无限群中失效。
- 既有条目追加用途：
  - $A_4$：没有指数 2 子群（[G-17](#g-17)）；$n_3=4=p^2$ 支（[G-11](#g-11)）；取 $N=V_4$、$P=\langle(12)(34)\rangle$ 时 Frattini 失效（[G-21](#g-21)）。
  - $S_3$：$\langle(12)\rangle$ 不正规，导致 [G-20](#g-20)、[G-21](#g-21) 失效。
  - $D_4$：$\langle s\rangle$ 不是 Sylow 子群，自正规化不成立（[G-22](#g-22)）；$N=\langle r^2,s\rangle$、$P=\langle s\rangle$ 时 Frattini 失效（[G-21](#g-21)）；$p=q=2$ 时两个算术条件都成立而 $D_4$ 非交换，说明 [G-11](#g-11) 的 $p^2q$ 型必须要求 $p\neq q$。

---

## <a id="skip"></a>4. SKIP

- (4)：已由 [G-11](#g-11)（升级版）阶型 1 覆盖，作为实例写进触发信号。
- (10)(a)(b)：定义直接验证（交换坐标 / 重组坐标）；删任何条件都配不出有信息量的反例，无独立价值。
- (13)：$\varphi\times\psi$ 的定义验证，无独立价值。
- (14)：已由 [G-08](../foundations.md#g-08) 覆盖，触发信号并入 [G-08](#patch-g-08) 补丁。
- (15)：$a+bi\mapsto(a,b)$ 的定义验证，无独立价值。

---

## <a id="appendix"></a>附录：15 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw06-stepwise.md`，其中引用的基础事实见 `foundations.md`。

<a id="app-1"></a>**(1)** 设 $\lvert G\rvert=2n$，$n$ 奇。由 Cauchy 定理，存在 $b\in G$，$\operatorname{ord}(b)=2$。令 $\lambda:G\to\operatorname{Sym}(G)\cong S_{2n}$，$\lambda_g(x)=gx$，这是单同态。$\lambda_b$ 没有不动点（$bx=x\Rightarrow b=e$），且 $\lambda_b^2=\mathrm{id}$，所以 $\lambda_b$ 是 $n$ 个不相交对换之积，$\mathrm{sgn}(\lambda_b)=(-1)^n=-1$。于是 $\varphi=\mathrm{sgn}\circ\lambda:G\to\{\pm1\}$ 是满同态，$N=\ker\varphi\trianglelefteq G$。由第一同构定理 $G/N\cong\{\pm1\}$，故 $[G:N]=2$。∎（[G-17](#g-17)）

<a id="app-2"></a>**(2)** 设 $G$ 为有限 $p$-群，$\mathcal S$ 为 $G$ 的全体非正规子群。若 $H\in\mathcal S$，则 $gHg^{-1}$ 也不正规：若 $gHg^{-1}$ 正规，则 $H=g^{-1}(gHg^{-1})g=gHg^{-1}$ 也正规。所以 $G$ 通过共轭作用于 $\mathcal S$。$H$ 的轨道长为 $[G:N_G(H)]$，它整除 $\lvert G\rvert$，是 $p$ 的方幂；又 $H$ 不正规 ⇒ $N_G(H)\neq G$ ⇒ 轨道长 $\ge p$，因而被 $p$ 整除。$\mathcal S$ 是这些轨道的不交并，故 $p\mid\lvert\mathcal S\rvert$。∎（[G-18](#g-18)）

<a id="app-3"></a>**(3)** ⇒：若 $\lvert G\rvert=p^n$，由 Lagrange，任意 $x$ 的阶整除 $p^n$，是 $p$ 的方幂。⇐：设每个元素的阶都是 $p$ 的方幂。若有素数 $q\neq p$ 整除 $\lvert G\rvert$，由 Cauchy 存在 $q$ 阶元，矛盾。故 $\lvert G\rvert$ 的素因子只有 $p$；又 $\lvert G\rvert>1$，得 $\lvert G\rvert=p^n$，$n\ge1$。∎（[G-19](#g-19)）

<a id="app-4"></a>**(4)** $85=5\cdot17$。$n_{17}\mid5$ 且 $n_{17}\equiv1\pmod{17}$ ⇒ $n_{17}=1$。$n_5\mid17$ 且 $n_5\equiv1\pmod5$，而 $17\equiv2\pmod5$ ⇒ $n_5=1$。所以 Sylow 5-子群 $P\cong\mathbb Z_5$ 与 Sylow 17-子群 $Q\cong\mathbb Z_{17}$ 都正规，$P\cap Q=\{e\}$（阶互素），$\lvert PQ\rvert=85$。故 $G=P\times Q\cong\mathbb Z_5\times\mathbb Z_{17}\cong\mathbb Z_{85}$（$\gcd(5,17)=1$）。∎（[G-11](#g-11)、[G-08](../foundations.md#g-08)、[G-10](#g-10)）

<a id="app-5"></a>**(5)** $175=5^2\cdot7$。$n_7\mid25$ 且 $n_7\equiv1\pmod7$：候选 $1,5,25$ 中 $5\equiv5$、$25\equiv4\pmod7$，故 $n_7=1$。$n_5\mid7$ 且 $n_5\equiv1\pmod5$：$7\equiv2\pmod5$，故 $n_5=1$。Sylow 5-子群 $P$（25 阶）与 Sylow 7-子群 $Q$（7 阶）都正规，$P\cap Q=\{e\}$，$\lvert PQ\rvert=175$，所以 $G\cong P\times Q$。$\lvert P\rvert=5^2$ ⇒ $P$ 交换（[G-04](../foundations.md#g-04) 特例），$Q$ 循环，故 $G$ 交换。∎（[G-11](#g-11)）

<a id="app-6"></a>**(6)** $24=2^3\cdot3$，$n_2\mid3$ 且 $n_2$ 为奇数，故 $n_2\in\{1,3\}$。若 $n_2=1$，Sylow 2-子群（8 阶）就是真的非平凡正规子群。若 $n_2=3$，取 $P\in\mathrm{Syl}_2(G)$，$H=N_G(P)$，则 $[G:H]=n_2=3$。$G$ 左乘作用于 $G/H$，得同态 $\rho:G\to S_3$，其核 $K=\bigcap_g gHg^{-1}\le H\subsetneq G$；又 $\lvert G/K\rvert$ 整除 $\lvert S_3\rvert=6<24$，故 $K\neq\{e\}$。于是 $K$ 是真的非平凡正规子群。两种情形下 $G$ 都不是单群。∎（[G-02](#patch-g-02) 补丁）

<a id="app-7"></a>**(7)** 记 $M=N_G(P)\trianglelefteq G$。任取 $g\in G$：$gPg^{-1}\le gMg^{-1}=M$，且 $\lvert gPg^{-1}\rvert=\lvert P\rvert$。$P$ 是 $G$ 的 Sylow 子群，自然也是 $M$ 的 Sylow 子群，所以 $gPg^{-1}$ 与 $P$ 都是 $M$ 的 Sylow $p$-子群。由 Sylow 第二定理，它们在 $M$ 中共轭；而 $P\trianglelefteq M$，$P$ 在 $M$ 中的共轭只有它自己，故 $gPg^{-1}=P$。由 $g$ 的任意性，$P\trianglelefteq G$。∎（[G-22](#g-22)）

<a id="app-8"></a>**(8)** 记 $\lvert G\rvert=p^am$，$p\nmid m$。

(a) $\lvert G\rvert=\lvert N\rvert[G:N]$ 且 $p\nmid[G:N]$，所以 $p^a\mid\lvert N\rvert$；又 $\lvert N\rvert\mid\lvert G\rvert$，故 $\lvert N\rvert$ 的 $p$-部分恰为 $p^a$。所以 $N$ 的 Sylow $p$-子群阶为 $p^a$，它是 $G$ 的 $p^a$ 阶子群，即 $G$ 的 Sylow $p$-子群。

(b) 设 $P\in\mathrm{Syl}_p(G)$，$x\in P$。在 $G/N$ 中 $(xN)^{\operatorname{ord}x}=N$，所以 $\operatorname{ord}(xN)\mid\operatorname{ord}(x)$，是 $p$ 的方幂；又 $\operatorname{ord}(xN)\mid\lvert G/N\rvert=[G:N]$，与 $p$ 互素。故 $xN=N$，即 $x\in N$。从而 $P\le N$；$\lvert P\rvert=p^a$ 恰为 $\lvert N\rvert$ 的 $p$-部分，所以 $P\in\mathrm{Syl}_p(N)$。

(c) 由 (b)，$P\in\mathrm{Syl}_p(N)$。任取 $g\in G$：$gPg^{-1}\le gNg^{-1}=N$ 且与 $P$ 同阶，所以 $gPg^{-1}\in\mathrm{Syl}_p(N)$。由 $N$ 中的 Sylow 第二定理，存在 $n\in N$ 使 $gPg^{-1}=nPn^{-1}$，即 $(n^{-1}g)P(n^{-1}g)^{-1}=P$，$n^{-1}g\in N_G(P)$。于是 $g=n(n^{-1}g)\in N\,N_G(P)$。故 $G=N\,N_G(P)$（$N$ 正规保证右边是子群，反向包含显然）。∎（[G-20](#g-20)、[G-21](#g-21)）

<a id="app-9"></a>**(9)** 设 $\lvert G\rvert=6$。由 Cauchy，存在 $a,b$ 使 $\operatorname{ord}a=3$，$\operatorname{ord}b=2$。$A=\langle a\rangle$ 指数为 2，故 $A\trianglelefteq G$（左、右陪集都是 $A$ 与 $G\setminus A$）。$b\notin A$（$A$ 中没有 2 阶元），故 $G=A\cup Ab=\{e,a,a^2,b,ab,a^2b\}$。$bab^{-1}\in A$ 且阶为 3，故 $bab^{-1}\in\{a,a^2\}$。

- 情形 1：$bab^{-1}=a$。则 $ab=ba$，$G=\langle a,b\rangle$ 交换。$\gcd(2,3)=1$，由 [G-09](../foundations.md#g-09)，$\operatorname{ord}(ab)=6$，所以 $G=\langle ab\rangle\cong\mathbb Z_6$。
- 情形 2：$bab^{-1}=a^2=a^{-1}$，即 $ba=a^{-1}b$。由此 $ba^k=a^{-k}b$，乘法规则 $a^ib^j\cdot a^kb^l=a^{i+(-1)^jk}b^{j+l}$ 被完全确定。在 $S_3$ 中取 $r=(123)$、$s=(12)$，有 $r^3=s^2=e$，$srs^{-1}=r^{-1}$，$S_3=\{r^is^j\}$ 且满足同一乘法规则。所以 $a^ib^j\mapsto r^is^j$ 是保持乘法的双射，$G\cong S_3$。∎（[G-23](#g-23)）

<a id="app-10"></a>**(10)** (a) 令 $\tau(g_1,g_2)=(g_2,g_1)$。$\tau((g_1,g_2)(h_1,h_2))=(g_2h_2,g_1h_1)=\tau(g_1,g_2)\tau(h_1,h_2)$，且 $\tau$ 有逆映射 $(g_2,g_1)\mapsto(g_1,g_2)$，故为同构。

(b) 令 $\sigma((g_1,g_2),g_3)=(g_1,(g_2,g_3))$。两边的乘法都是逐坐标进行，所以 $\sigma$ 保持乘法；它显然是双射。

(c) 内直积 $G=G_1\times G_2$ 意味着 $G_1,G_2\trianglelefteq G$，$G_1\cap G_2=\{e\}$，$G=G_1G_2$。于是每个 $g$ 唯一地写成 $g=g_1g_2$，且 $G_1$ 与 $G_2$ 的元素彼此交换（[G-06](../foundations.md#g-06)）。定义 $\pi_2(g_1g_2)=g_2$：由唯一性良定；由 $g_1g_2h_1h_2=(g_1h_1)(g_2h_2)$ 知是同态；满射；$\ker\pi_2=G_1$。由第一同构定理 $G/G_1\cong G_2$；对称地 $G/G_2\cong G_1$。∎（[G-08](#patch-g-08) 补丁）

<a id="app-11"></a>**(11)** 由 [G-10](#g-10)，$\operatorname{ord}(a,b)=\operatorname{lcm}(\operatorname{ord}a,\operatorname{ord}b)$，其中 $\operatorname{ord}a\mid6$，$\operatorname{ord}b\mid9$。$\operatorname{lcm}=9$ ⟺ $9\mid\operatorname{lcm}$ 且 $\operatorname{lcm}\mid9$ ⟺ $\operatorname{ord}b=9$ 且 $\operatorname{ord}a\in\{1,3\}$（$\operatorname{ord}a$ 提供不了因子 9，又必须整除 9）。$\mathbb Z_6$ 中阶整除 3 的元素是 $0,2,4$；$\mathbb Z_9$ 中 9 阶元是满足 $\gcd(b,9)=1$ 的 $b$，即 $1,2,4,5,7,8$。所以 9 阶元恰为

$$\{(a,b):a\in\{0,2,4\},\ b\in\{1,2,4,5,7,8\}\},$$

共 18 个。校验：[G-24](#g-24) 给出 $\gcd(9,6)\gcd(9,9)-\gcd(3,6)\gcd(3,9)=27-9=18$。∎

<a id="app-12"></a>**(12)** 反设 $\mathbb Z\oplus\mathbb Z=\langle(a,b)\rangle$。则存在整数 $m,n$ 使 $(1,0)=m(a,b)$，$(0,1)=n(a,b)$。由 $ma=1$ 得 $m\neq0$，再由 $mb=0$ 得 $b=0$；但 $nb=1$，矛盾。另法：$\mathbb Z\oplus\mathbb Z\to\mathbb Z_2\oplus\mathbb Z_2$ 是满射，循环群的同态像仍循环，而 $\mathbb Z_2\oplus\mathbb Z_2$ 不循环。∎（[G-10](#g-10)）

<a id="app-13"></a>**(13)** 设 $\varphi:G_1\to G_1'$、$\psi:G_2\to G_2'$ 为同构，令 $\Phi(g_1,g_2)=(\varphi(g_1),\psi(g_2))$。逐分量验证：$\Phi((g_1,g_2)(h_1,h_2))=(\varphi(g_1h_1),\psi(g_2h_2))=\Phi(g_1,g_2)\Phi(h_1,h_2)$；且 $\Phi^{-1}=\varphi^{-1}\times\psi^{-1}$。故 $\Phi$ 是同构。∎

<a id="app-14"></a>**(14)** $\mathbb R^*$ 交换，所以 $\mathbb R^+$ 与 $U_2$ 都是它的正规子群。$\mathbb R^+\cap U_2=\{1\}$（因为 $-1<0$）。任意 $x\in\mathbb R^*$ 可写成 $x=\lvert x\rvert\cdot\operatorname{sgn}(x)$，其中 $\lvert x\rvert\in\mathbb R^+$，$\operatorname{sgn}(x)\in U_2$，所以 $\mathbb R^*=\mathbb R^+U_2$。由 [G-08](../foundations.md#g-08)，$\mathbb R^*=\mathbb R^+\times U_2$（内直积），同构由 $x\mapsto(\lvert x\rvert,\operatorname{sgn}x)$ 给出。∎

<a id="app-15"></a>**(15)** 令 $f(a+bi)=(a,b)$。$f((a+bi)+(c+di))=f((a+c)+(b+d)i)=(a+c,b+d)=f(a+bi)+f(c+di)$；复数的实部与虚部唯一，所以 $f$ 单射；任意 $(a,b)$ 有原像 $a+bi$，所以 $f$ 满射。故 $\mathbb C\cong\mathbb R\oplus\mathbb R$。∎
