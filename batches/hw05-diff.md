# 第五次作业 · 中层引理 Diff（对 v0.3：G-01~G-30）

> 输入：《抽象代数第五次作业》(2026-10-23)，原题 5 道；另补经典题 6 道（S1~S6，题面见下）。只有题目、没有解答，所以先给出严谨证明（见附录），再从中提取引理。
> 自定义排除区：未指定，不排除任何板块。
> 结果：UPGRADE ×1（G-02）｜ADD ×4（G-31~G-34）｜PATCH ×4（G-17、G-28、G-29、常驻反例池）｜SKIP 2 项（S1、S5，作为实例写进对应卡片）。
> 每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。依据中的 F-xx（本批新增 F-25）以及部分 G-xx 的证明见 `foundations.md`；G-25~G-30 的证明见 `batches/hw04-diff.md`。

## <a id="supplement"></a>补充题（经典题，非作业原题）

- **(S1)** 证明 $A_5$ 没有指数为 2、3、4 的子群，即没有 30 阶、20 阶、15 阶子群。
- **(S2)** 证明四元数群 $Q_8$ 不同构于 $S_7$ 的任何子群，即 $Q_8$ 的忠实置换作用至少需要 8 个点。并与 $D_4$ 对比：$D_4$ 同构于 $S_4$ 的子群。
- **(S3)** 证明：每个 $n$ 阶有限群都同构于交错群 $A_{n+2}$ 的某个子群。
- **(S4)**（Poincaré）设 $H,K$ 是群 $G$ 的指数有限的子群。证明：
  - $[G:H\cap K]\le[G:H][G:K]$，且等号成立当且仅当 $G=HK$；
  - 当 $G$ 有限且 $[G:H]$ 与 $[G:K]$ 互素时，等号成立。
- **(S5)** 设 $p$ 是素数，$G\le S_p$ 在 $\{1,\dots,p\}$ 上传递，$N$ 是 $G$ 的非平凡正规子群。证明 $N$ 在 $\{1,\dots,p\}$ 上也传递。
- **(S6)** 证明：若有限群 $G$ 非交换，则 $\#\{(x,y)\in G\times G:xy=yx\}/\lvert G\rvert^2\le5/8$。并说明 $D_4$、$Q_8$ 取到等号。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | 把 $1,i,-1,-i$ 编号为 $1,2,3,4$，则 $\lambda_i=(1234)$、$\lambda_{-1}=(13)(24)$、$\lambda_{-i}=(1432)$，像为 $\langle(1234)\rangle$ | 编号不同，得到的是共轭子群；Cayley 像是正则子群 | PATCH [G-28](hw04-diff.md#g-28) |
| <a id="tbl-2"></a>(2) | 左乘作用于 $G/H$ 得 $G\to S_n$，核为 $\operatorname{core}_G(H)\le H\neq G$，$G$ 单 ⇒ 核平凡 | "真子群"保证核不是 $G$；$G$ 有限是嵌入的结论，而不是假设 | UPGRADE [G-02](#g-02) |
| <a id="tbl-3"></a>(3) | $Z(G)\le C_G(a)$，所以 $\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$ 整除 $[G:Z(G)]$ | 非中心元的类长还能改进到 $\le n/2$ | ADD [G-31](#g-31) |
| <a id="tbl-4"></a>(4) | $H$ 以共轭作用于 $G$，$a$ 的轨道长为 $[H:C_H(a)]$ | $h\mapsto hah^{-1}$ 一般不是单射；$a$ 不必属于 $H$ | 并入 [G-31](#g-31) |
| <a id="tbl-5"></a>(5) | $g.(N.x)=N.(g.x)$，传递 ⇒ 任两个 $N$-轨道之间有双射 | 要用 $gN=Ng$；$N$-轨道个数 $=[G:NG_x]$ | ADD [G-32](#g-32) |
| <a id="tbl-s1"></a>(S1) | $A_5$ 单，若有指数 $n\in\{2,3,4\}$ 的子群，则 $60\mid n!$，矛盾 | — | SKIP（[G-02](#g-02) 升级版的实例） |
| <a id="tbl-s2"></a>(S2) | $Q_8$ 的非平凡子群都含 $-1$，所以忠实作用必有一条正则轨道 | 作用的核是各条轨道的核之交 | ADD [G-33](#g-33) |
| <a id="tbl-s3"></a>(S3) | 奇置换乘上 $(n+1\ n+2)$ | 符号修正保持同态性 | PATCH [G-17](hw06-diff.md#g-17) |
| <a id="tbl-s4"></a>(S4) | $G$ 作用于 $G/H\times G/K$，$(H,K)$ 的稳定化子为 $H\cap K$ | 等号 ⇔ 作用在乘积上传递 ⇔ $G=HK$ | ADD [G-34](#g-34) |
| <a id="tbl-s5"></a>(S5) | $N$-轨道等长且长度整除 $p$；$N\neq\{e\}$ 时作用不平凡 | 需要作用忠实 | SKIP（[G-32](#g-32) 推论的实例） |
| <a id="tbl-s6"></a>(S6) | $k(G)\le\lvert Z\rvert+(\lvert G\rvert-\lvert Z\rvert)/2$，且 $[G:Z]\ge4$ | $G/Z$ 不循环 ⇒ $[G:Z]\ge4$ | PATCH [G-29](hw04-diff.md#g-29) |

---

## 1. UPGRADE

### <a id="g-02"></a>[UPGRADE] G-02（替换旧 G-02）[证正规 / 群作用] 指标阶乘判别法：正规核与单群嵌入 $S_n$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-02)

<details><summary>被引用于 20 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw06 Diff**：[拆解表 (6)](hw06-diff.md#tbl-6) · [G-02 补丁](hw06-diff.md#patch-g-02) · [G-02 补丁 第 2 步](hw06-diff.md#patch-g-02-2) · [反例池补丁](hw06-diff.md#patch-pool) · [附录 (6)](hw06-diff.md#app-6)

**hw06 逐步**：[(6)](hw06-stepwise.md#p-6)

**hw05 Diff**：[拆解表 (2)](#tbl-2) · [拆解表 (S1)](#tbl-s1) · [G-34 卡](#g-34) · [反例池补丁](#patch-pool) · [SKIP](#skip) · [附录 (2)](#app-2) · [附录 (S1)](#app-s1)

**hw05 逐步**：[(2)](hw05-stepwise.md#p-2) · [(S1) 第 2 步](hw05-stepwise.md#p-s1-2) · [(S1)](hw05-stepwise.md#p-s1)

**hw02 Diff**：[G-20 补丁](hw02-diff.md#patch-g-20) · [G-20 补丁 第 3 步](hw02-diff.md#patch-g-20-3) · [专题 D](hw02-diff.md#topic-d)

</details>
<!-- gen:end -->

- **精确命题：** 设 $H\le G$，$[G:H]=n$ 有限。
  - (a)（对任意群成立）左乘作用于 $G/H$ 给出同态 $\rho:G\to\operatorname{Sym}(G/H)\cong S_n$，其核为 $K=\operatorname{core}_G(H)=\bigcap_xxHx^{-1}$。$K\trianglelefteq G$，$K\le H$，且 $K$ 是含于 $H$ 的最大正规子群；$G/K$ 同构于 $S_n$ 的子群，所以 $[G:K]$ 有限且整除 $n!$。
  - (b)（原 [G-02](#g-02)）若 $G$ 有限且 $\lvert G\rvert\nmid n!$，则 $K\neq\{e\}$，即 $H$ 包含 $G$ 的非平凡正规子群。
  - (c)（单群版）若 $G$ 是单群（不要求有限），$H$ 是真子群，则 $\rho$ 是单射，$G$ 同构于 $S_n$ 的子群，从而 $G$ 有限且 $\lvert G\rvert\mid n!$。若 $G$ 还非交换，则 $\rho(G)\le A_n$，$\lvert G\rvert\mid n!/2$。
  - 推论：无限单群没有指数有限的真子群。$A_5$ 没有指数为 2、3、4 的子群（即没有 30、20、15 阶子群）。
  - *v0.2 的 Sylow 版补丁保持不变*：取 $H=N_G(P)$，$n=n_p$，详见 `hw06-diff.md`。
- **考场触发信号：** "单群 $G$ 有指数为 $n$ 的子群"；"证明无限单群没有指数有限的真子群"；"证明某个单群没有某阶子群"；"$\lvert G\rvert\nmid n!$ ⇒ 非单"；"指数有限的子群包含指数有限的正规子群"。
- **一句话复现锚点：** 左乘作用于 $G/H$ 给出 $\rho:G\to S_n$，$\ker\rho=\operatorname{core}_G(H)\le H$，$G/\operatorname{core}\hookrightarrow S_n$。$G$ 单且 $H$ 为真子群 ⇒ 核不是 $G$，只能是 $\{e\}$ ⇒ $G\hookrightarrow S_n$。$G$ 非交换且单 ⇒ $\rho(G)\cap A_n$ 在 $\rho(G)$ 中的指数至多为 2，又不能等于 2 ⇒ $\rho(G)\le A_n$。

- **详细证明：**

    **(a)**

    1. <a id="g-02-1"></a>左乘作用 $g.xH=gxH$ 给出同态 $\rho:G\to\operatorname{Sym}(G/H)$，其核为 $K=\bigcap_xxHx^{-1}$，且 $K\le H$，$K\trianglelefteq G$。
        - 【依据】[F-08(iii)](../foundations.md#f-08)（左乘作用于 $G/H$ 定义良好，核为 $\bigcap xHx^{-1}$，含于 $H$ 且正规）。
    2. <a id="g-02-2"></a>$K$ 是含于 $H$ 的最大正规子群。
        - 【依据】[G-28(3)](hw04-diff.md#g-28)（轨道上作用的核 $\operatorname{core}_G(G_x)$ 是含于 $G_x$ 的最大正规子群），这里 $G_H=H$。
    3. 对 $n$ 个陪集编号，得 $\operatorname{Sym}(G/H)\cong S_n$。$G/K\cong\rho(G)\le S_n$，所以 $\lvert G/K\rvert$ 有限且整除 $n!$。
        - 【依据】编号给出对称群之间的同构；第一同构定理；同态像是子群；Lagrange（在 $S_n$ 中，$\lvert S_n\rvert=n!$）。

    **(b)**

    4. $G$ 有限时 $\lvert G\rvert=\lvert K\rvert\cdot\lvert G/K\rvert$。若 $K=\{e\}$，则 $\lvert G\rvert=\lvert G/K\rvert$ 整除 $n!$，与假设矛盾。所以 $K\neq\{e\}$。
        - 【依据】Lagrange；第 3 步。

    **(c)**

    5. $H$ 是真子群，所以 $K\le H\neq G$，$K\neq G$。$G$ 是单群，$K\trianglelefteq G$，所以 $K=\{e\}$，$\rho$ 是单射。
        - 【依据】第 1 步；单群的定义；同态单射 $\iff$ 核平凡。
    6. $G\cong\rho(G)\le S_n$，所以 $G$ 有限，且 $\lvert G\rvert=\lvert\rho(G)\rvert$ 整除 $n!$。
        - 【依据】第 5 步；Lagrange（在 $S_n$ 中）。
    7. 设 $G$ 还非交换。$L=\rho(G)\cap A_n$ 是 $\mathrm{sgn}\vert_{\rho(G)}:\rho(G)\to\{\pm1\}$ 的核，所以 $L\trianglelefteq\rho(G)$，$[\rho(G):L]\in\{1,2\}$。
        - 【依据】$A_n=\ker\mathrm{sgn}$；同态的核是正规子群；第一同构定理（商同构于 $\{\pm1\}$ 的子群）。
    8. <a id="g-02-8"></a>若 $[\rho(G):L]=2$，则 $L$ 是单群 $\rho(G)\cong G$ 的正规真子群，只能 $L=\{e\}$，于是 $\lvert G\rvert=2$，$G$ 循环因而交换，矛盾。所以 $\rho(G)=L\le A_n$，$\lvert G\rvert$ 整除 $\lvert A_n\rvert=n!/2$。
        - 【依据】第 7 步；单群的定义（同构保持单性）；[F-05](../foundations.md#f-05)（素数阶群循环）；Lagrange。

    **推论**

    9. 若无限单群 $G$ 有指数为有限数 $n$ 的真子群，则由 (c)，$G$ 同构于 $S_n$ 的子群，是有限群，矛盾。
        - 【依据】第 5、6 步。
    10. <a id="g-02-10"></a>$A_5$ 是单群。若它有指数 $n\in\{2,3,4\}$ 的子群，则 $60\mid n!\in\{2,6,24\}$，不可能。由 Lagrange，指数 2、3、4 对应的阶为 30、20、15，所以 $A_5$ 没有这三种阶的子群。
        - 【依据】[G-27](hw04-diff.md#g-27) 推论 1（$A_5$ 是单群）；第 6 步；直接计算；Lagrange。

- **隐藏胶水与易错点：**
  - ① (c) 中"真子群"保证 $K\neq G$。若 $H=G$（$n=1$），结论"$G\hookrightarrow S_1$"显然错误。"单群"才把 $K$ 压成 $\{e\}$。
  - ② 对无限群，先由 (a) 知 $G/K$ 有限；"$G$ 有限"是 (c) 嵌入之后得出的结论，不是假设。
  - ③ (c) 中 $A_n$ 的加强用到"非交换"：$\mathbb Z_2$ 是单群，作用于 $\mathbb Z_2/\{e\}$（$n=2$）时，像为 $S_2\not\le A_2$。
  - ④ (a) 中 $[G:K]$ 整除 $n!$，比直接用"$n$ 个指数为 $n$ 的子群之交"给出的上界 $n^n$（[G-34](#g-34) 推论）更精确。
- **条件边界与典型反例：**
  - (c) 删"单群"→ $\mathbb Z$ 中 $2\mathbb Z$ 是指数 2 的真子群，而 $\mathbb Z$ 是无限群（它不是单群）。
  - (b) 删"$\lvert G\rvert\nmid n!$"→ $A_5$ 中 $A_4$ 的指数为 5，$60\mid120$，此时 $K=\{e\}$。
  - (c) 的 $A_n$ 加强删"非交换"→ $\mathbb Z_2$（见③）。
- **来源溯源：** 旧 [G-02](#g-02) + [题 (2)](hw05-stepwise.md#p-2)；[补充题 S1](hw05-stepwise.md#p-s1)。

---

## 2. ADD

### <a id="g-31"></a>[ADD] G-31 [共轭类计算] 共轭轨道长的整除与上界
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-31)

<details><summary>被引用于 8 处</summary>

**hw05 Diff**：[拆解表 (3)](#tbl-3) · [拆解表 (4)](#tbl-4) · [G-29 补丁 第 6 步](#patch-g-29-6) · [附录 (3)](#app-3) · [附录 (4)](#app-4)

**hw05 逐步**：[(3)](hw05-stepwise.md#p-3) · [(4)](hw05-stepwise.md#p-4) · [(S6) 第 6 步](hw05-stepwise.md#p-s6-6)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 是群，$a\in G$。
  - (i) 设 $H\le G$ 有限（$a$ 不必属于 $H$），则 $\{hah^{-1}:h\in H\}$ 恰有 $[H:C_H(a)]$ 个元素，其中 $C_H(a)=H\cap C_G(a)$。所以这个个数整除 $\lvert H\rvert$。
  - (ii) $Z(G)\le C_G(a)$。若 $[G:Z(G)]$ 有限（$G$ 可以无限），则 $\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$ 整除 $[G:Z(G)]$，特别地 $\lvert\operatorname{cl}(a)\rvert\le[G:Z(G)]$。
  - (iii) 设 $[G:Z(G)]$ 有限（$G$ 可以无限），$a\notin Z(G)$，$p$ 是 $[G:Z(G)]$ 的最小素因子，则 $\lvert\operatorname{cl}(a)\rvert\le[G:Z(G)]/p\le[G:Z(G)]/2$。
  - 推论：$[G:Z(G)]$ 有限的群中，每个共轭类都有限。
- **考场触发信号：** "形如 $hah^{-1}$ 的元素有多少个"；"共轭类大小的上界或整除关系"；题设给出 $[G:Z(G)]$；"证明每个共轭类都有限"。
- **一句话复现锚点：** $hah^{-1}=h'ah'^{-1}\iff h^{-1}h'\in C_H(a)$，所以 $h\mapsto hah^{-1}$ 在 $C_H(a)$ 的每个左陪集上取常值，不同陪集上取值不同。$Z\le C$ ⇒ $gZ\mapsto gC$ 是满射，且由指数的乘法公式 $[G:Z]=[G:C][C:Z]$（任意群，[F-44](../foundations.md#f-44)）得整除。$a\notin Z$ ⇒ $C_G(a)/Z$ 是 $G/Z$ 的非平凡子群，它的阶至少为 $p$。

- **详细证明：**

    **(i)**

    1. <a id="g-31-1"></a>$H$ 以共轭作用于 $G$，所求集合就是 $a$ 的 $H$-轨道 $a^H$，$a$ 的稳定化子为 $C_H(a)=H\cap C_G(a)$。
        - 【依据】[F-22(i)(ii)](../foundations.md#f-22)（共轭作用限制到子群 $H$ 上仍是作用，稳定化子为 $H\cap C_G(a)$）。
    2. <a id="g-31-2"></a>$\lvert a^H\rvert=[H:C_H(a)]$，它整除 $\lvert H\rvert$。
        - 【依据】[G-28(2)](hw04-diff.md#g-28)（$\lvert G.x\rvert=[G:G_x]$），用于 $H$ 的作用；Lagrange。

    **(ii)**

    3. $Z(G)\le C_G(a)$。
        - 【依据】中心的定义（$Z(G)$ 中的元素与一切元素交换，特别是与 $a$ 交换）。
    4. $\psi:G/Z(G)\to G/C_G(a)$，$gZ\mapsto gC_G(a)$ 定义良好且是满射，所以 $[G:C_G(a)]\le[G:Z(G)]$。
        - 【依据】若 $gZ=g'Z$，则 $g^{-1}g'\in Z\subseteq C_G(a)$，所以 $gC_G(a)=g'C_G(a)$（陪集相等的判别）；每个 $gC_G(a)$ 都是 $gZ$ 的像。
    5. <a id="g-31-5"></a>$\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]\le[G:Z(G)]$。
        - 【依据】[G-28(2)](hw04-diff.md#g-28)（对任意群，轨道与 $G/G_x$ 一一对应）；[F-22](../foundations.md#f-22)（共轭作用的稳定化子为 $C_G(a)$）；第 4 步。
    6. <a id="g-31-6"></a>$[G:Z]$ 有限时 $[G:Z]=[G:C_G(a)]\,[C_G(a):Z]$（两个因子都有限），所以 $\lvert\operatorname{cl}(a)\rvert$ 整除 $[G:Z(G)]$。
        - 【依据】[F-44](../foundations.md#f-44)（$K\le H\le G$ 且 $[G:K]$ 有限 ⇒ $[G:K]=[G:H][H:K]$，对任意群成立），取 $K=Z$，$H=C_G(a)$；第 3、5 步。

    **(iii)**

    7. $a\in C_G(a)$ 而 $a\notin Z(G)$，所以 $Z(G)\subsetneq C_G(a)$，$m=[C_G(a):Z(G)]>1$；由第 6 步 $m$ 整除 $[G:Z(G)]$。
        - 【依据】中心化子的定义；第 3、6 步。
    8. $m$ 的任一素因子 $q$ 也整除 $[G:Z(G)]$，所以 $q\ge p$，从而 $m\ge q\ge p$。
        - 【依据】第 7 步；$p$ 是 $[G:Z(G)]$ 的最小素因子；整除的传递性。
    9. $\lvert\operatorname{cl}(a)\rvert=[G:Z(G)]/m\le[G:Z(G)]/p\le[G:Z(G)]/2$。
        - 【依据】第 6–8 步；$p\ge2$。

    **推论**

    10. $[G:Z(G)]$ 有限时，由第 5 步，每个 $\lvert\operatorname{cl}(a)\rvert\le[G:Z(G)]$ 有限。
        - 【依据】第 5 步。

- **隐藏胶水与易错点：**
  - ① $h\mapsto hah^{-1}$ 一般不是单射，所以个数是 $[H:C_H(a)]$，不是 $\lvert H\rvert=m$。$a$ 不必在 $H$ 中，$H$ 只是作用的群。
  - ② "整除"只需要 $[G:Z(G)]$ 有限，不需要 $G$ 有限：指数的乘法公式 $[G:Z]=[G:C][C:Z]$ 对任意群成立（[F-44](../foundations.md#f-44)）。满射 $G/Z\to G/C$ 只给出较弱的"$\le$"。
  - ③ (iii) 的改进来自 $a$ 本身属于 $C_G(a)\setminus Z(G)$。由此可见，[题 (3)](hw05-stepwise.md#p-3) 的上界 $n$ 在 $n>1$ 时永远取不到：中心元的类长为 1，非中心元的类长至多为 $n/2$。
- **条件边界与典型反例：**
  - (iii) 的界可以取到：$S_3$ 中 $[G:Z]=6$，$p=2$，$(12)$ 的类长为 $3=6/2$；$D_4$、$Q_8$ 中 $[G:Z]=4$，非中心元的类长都是 $2=4/2$。
  - (i) 中把个数误当作 $\lvert H\rvert$：$a\in Z(G)$ 时只有 1 个元素。
- **来源溯源：** [题 (3)](hw05-stepwise.md#p-3)[(4)](hw05-stepwise.md#p-4)。

### <a id="g-32"></a>[ADD] G-32 [群作用] 正规子群的轨道是块：传递作用下 $N$-轨道等长
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-32)

<details><summary>被引用于 11 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw05 Diff**：[拆解表 (5)](#tbl-5) · [拆解表 (S5)](#tbl-s5) · [反例池补丁](#patch-pool) · [SKIP](#skip) · [附录 (5)](#app-5) · [附录 (S5)](#app-s5)

**hw05 逐步**：[(5)](hw05-stepwise.md#p-5) · [(S5)](hw05-stepwise.md#p-s5)

**hw03 Diff**：[拆解表 (S9)](hw03-diff.md#tbl-s9) · [专题 I](hw03-diff.md#topic-i)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 传递地作用于 $X$，$N\trianglelefteq G$，记 $\Omega$ 为 $N$-轨道全体。
  - (i) 对 $g\in G$、$x\in X$，$g.(N.x)=N.(g.x)$。所以 $G$ 把 $N$-轨道映成 $N$-轨道，且在 $\Omega$ 上的作用是传递的。
  - (ii) 任意两条 $N$-轨道之间都有双射（由某个 $g$ 给出），所以所有 $N$-轨道一样大；有限时都等于 $[N:N_x]$，其中 $N_x=N\cap G_x$。
  - (iii) $\lvert\Omega\rvert=[G:NG_x]$；$[G:N]$ 有限时（$G$ 可以无限）$\lvert\Omega\rvert$ 整除 $[G:N]$，且 $\lvert X\rvert=\lvert\Omega\rvert\cdot\lvert N.x\rvert$。
  - (iv) 推论：$\lvert X\rvert=p$（素数）时，$N$ 要么平凡作用（$N$ 含于作用的核），要么传递。特别地，若 $G\le S_p$ 传递，$\{e\}\neq N\trianglelefteq G$，则 $N$ 传递。
- **考场触发信号：** 传递作用与正规子群同时出现；"$N$ 的轨道一样大"或"求 $N$-轨道的个数"；素数个点上的传递置换群；块、非本原作用。
- **一句话复现锚点：** $g(n.x)=(gng^{-1}).(g.x)\in N.(g.x)$，反方向用 $g^{-1}$。$G$ 传递 ⇒ 对任两条 $N$-轨道 $N.x$、$N.y$，取 $g$ 使 $g.x=y$，则 $g$ 把 $N.x$ 双射到 $N.y$。$\operatorname{Stab}_G(N.x)=\{g:g.x\in N.x\}=NG_x$。

- **详细证明：**

    **(i)**

    1. 对 $n\in N$：$g.(n.x)=(gng^{-1}).(g.x)\in N.(g.x)$。所以 $g.(N.x)\subseteq N.(g.x)$。
        - 【依据】作用公理（$(gn).x=(gng^{-1}g).x$）；$N\trianglelefteq G$（$gng^{-1}\in N$）。
    2. 对 $g^{-1}$ 和点 $g.x$ 用第 1 步：$g^{-1}.(N.(g.x))\subseteq N.x$，两边用 $g$ 作用得 $N.(g.x)\subseteq g.(N.x)$。所以 $g.(N.x)=N.(g.x)$。
        - 【依据】第 1 步；作用公理（$g.(g^{-1}.y)=y$）。
    3. 于是 $g.O$（逐点作用）把 $\Omega$ 映到 $\Omega$，给出 $G$ 在 $\Omega$ 上的作用；任给 $N.x$、$N.y$，取 $g$ 使 $g.x=y$，则 $g.(N.x)=N.y$，所以这个作用传递。
        - 【依据】第 2 步；作用公理逐点成立；$G$ 在 $X$ 上传递。

    **(ii)**

    4. 第 3 步中的 $g$ 给出双射 $N.x\to N.y$，$z\mapsto g.z$（逆为 $z\mapsto g^{-1}.z$）。所以所有 $N$-轨道一样大。
        - 【依据】作用公理；第 2 步。
    5. <a id="g-32-5"></a>$N$ 作用于 $X$ 时，$x$ 的稳定化子为 $N_x=N\cap G_x$，$\lvert N.x\rvert=[N:N_x]$。
        - 【依据】作用限制到子群上仍是作用；稳定化子的定义；[G-28(2)](hw04-diff.md#g-28)。

    **(iii)**

    6. $g.(N.x)=N.x\iff N.(g.x)=N.x\iff g.x\in N.x\iff$ 存在 $n$ 使 $g.x=n.x\iff$ 存在 $n$ 使 $n^{-1}g\in G_x\iff g\in NG_x$。
        - 【依据】第 2 步；轨道划分（两条 $N$-轨道相交即相等）；作用公理。
    7. <a id="g-32-7"></a>$NG_x$ 是子群，$\lvert\Omega\rvert=[G:NG_x]$。
        - 【依据】[F-16](../foundations.md#f-16)（$N$ 正规时 $NG_x$ 是子群）；第 3、6 步；[G-28(2)](hw04-diff.md#g-28)。
    8. <a id="g-32-8"></a>$[G:N]$ 有限时，$N\le NG_x\le G$，$[G:N]=[G:NG_x]\,[NG_x:N]$，所以 $\lvert\Omega\rvert$ 整除 $[G:N]$。
        - 【依据】[F-44](../foundations.md#f-44)（$K\le H\le G$ 且 $[G:K]$ 有限 ⇒ $[G:K]=[G:H][H:K]$，对任意群成立）；第 7 步（$\lvert\Omega\rvert=[G:NG_x]$）。
    9. $X$ 是 $\lvert\Omega\rvert$ 条一样大的 $N$-轨道的不交并，所以 $\lvert X\rvert=\lvert\Omega\rvert\cdot\lvert N.x\rvert$。
        - 【依据】轨道划分；第 4 步。

    **(iv)**

    10. $\lvert X\rvert=p$ 时，$\lvert N.x\rvert$ 整除 $p$，所以 $\lvert N.x\rvert\in\{1,p\}$。若为 1，则每个点都被 $N$ 固定，$N$ 含于作用的核；若为 $p$，则 $N$ 传递。
        - 【依据】第 9 步；$p$ 是素数。
    11. $G\le S_p$ 作用于 $\{1,\dots,p\}$ 时作用是忠实的（固定每个点的置换只有恒等）。$N\neq\{e\}$，所以 $N$ 不含于核，由第 10 步 $N$ 传递。
        - 【依据】忠实作用的定义；第 10 步。

- **隐藏胶水与易错点：**
  - ① 关键等式 $g(N.x)=N(g.x)$ 用的是 $gN=Ng$（正规性）。只证"$\subseteq$"不够，要用 $g^{-1}$ 得到反包含。
  - ② "等长"靠的是 $G$ 传递；没有传递性时，$N$-轨道可以不等长。
  - ③ 轨道个数公式中出现的是 $NG_x$，不是 $N$ 或 $G_x$。$N$ 平凡作用时 $\lvert\Omega\rvert=\lvert X\rvert$，此时 $NG_x=G_x$，与公式一致。
  - ④ (iv) 要求作用忠实，或者至少 $N$ 不含于核，才能排除平凡作用的情形。
- **条件边界与典型反例：**
  - 删"$N$ 正规"→ $S_3$ 作用于 $\{1,2,3\}$，$N=\langle(12)\rangle$：$N$-轨道为 $\{1,2\}$、$\{3\}$，不等长。
  - 删"传递"→ $G=N=\langle(12)\rangle\le S_3$ 作用于 $\{1,2,3\}$：轨道为 $\{1,2\}$、$\{3\}$。
- **来源溯源：** [题 (5)](hw05-stepwise.md#p-5)；[补充题 S5](hw05-stepwise.md#p-s5)。

### <a id="g-33"></a>[ADD] G-33 [群作用] 忠实作用的判定与最小置换次数
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-33)

<details><summary>被引用于 5 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw05 Diff**：[拆解表 (S2)](#tbl-s2) · [反例池补丁](#patch-pool) · [附录 (S2)](#app-s2)

**hw05 逐步**：[(S2)](hw05-stepwise.md#p-s2)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 作用于 $X$，$X=\bigsqcup_iO_i$ 是轨道分解，$x_i\in O_i$。
  - (i) 作用的核为 $\bigcap_i\operatorname{core}_G(G_{x_i})$，所以作用忠实 $\iff\bigcap_i\operatorname{core}_G(G_{x_i})=\{e\}$。对有限群 $G$ 和正整数 $n$：$G$ 同构于 $S_n$ 的子群 $\iff$ 存在子群 $H_1,\dots,H_r$（$r\ge1$），使 $\sum_i[G:H_i]\le n$ 且 $\bigcap_i\operatorname{core}_G(H_i)=\{e\}$。
  - (ii) 设 $G$ 有限，且存在 $z\neq e$ 含于 $G$ 的每个非平凡子群。则 $G$ 的每个忠实作用都有一条正则轨道（某个 $G_x=\{e\}$），所以 $G$ 同构于 $S_n$ 的子群 $\iff n\ge\lvert G\rvert$。
  - 例：$Q_8$（$z=-1$）不能嵌入 $S_7$；$\mathbb Z_{p^k}$（$z$ 为 $p$ 阶元）不能嵌入 $S_n$（$n<p^k$）。对照：$D_4\hookrightarrow S_4$，$\mathbb Z_6\hookrightarrow S_5$。
- **考场触发信号：** "证明 $G$ 不同构于 $S_n$ 的任何子群"；"求最小的 $n$ 使 $G\hookrightarrow S_n$"；"忠实作用至少需要多少个点"。
- **一句话复现锚点：** 核 = 各条轨道的核之交 = $\bigcap\operatorname{core}(G_{x_i})$。若每个稳定化子都非平凡，则 $z$ 落在每个 $G_x$ 中，固定每一点，作用不忠实；所以必有 $G_x=\{e\}$，这条轨道有 $\lvert G\rvert$ 个点。

- **详细证明：**

    **(i)**

    1. <a id="g-33-1"></a>$g$ 属于作用的核 $\iff g$ 在每条轨道 $O_i$ 上都平凡作用 $\iff g\in\bigcap_i\operatorname{core}_G(G_{x_i})$。
        - 【依据】轨道划分；[G-28(3)](hw04-diff.md#g-28)（$G$ 在轨道 $G.x$ 上作用的核为 $\operatorname{core}_G(G_x)$）。
    2. <a id="g-33-2"></a>（⇒）若 $\rho:G\hookrightarrow S_n$，则 $G$ 在 $\{1,\dots,n\}$ 上的作用 $g.k=\rho(g)(k)$ 是忠实的。取轨道代表 $x_i$，$H_i=G_{x_i}$，则 $\sum_i[G:H_i]=\sum_i\lvert O_i\rvert=n$，且 $\bigcap_i\operatorname{core}_G(H_i)=\ker\rho=\{e\}$。
        - 【依据】同态给出作用（作用公理来自 $\rho$ 是同态）；[G-28(2)](hw04-diff.md#g-28)（$\lvert O_i\rvert=[G:G_{x_i}]$）；轨道划分；第 1 步。
    3. <a id="g-33-3"></a>（⇐）设 $H_1,\dots,H_r$ 满足条件。令 $X=G/H_1\sqcup\cdots\sqcup G/H_r\sqcup F$，其中 $F$ 是 $n-\sum[G:H_i]$ 个点组成的集合，$G$ 在各 $G/H_i$ 上左乘作用、在 $F$ 上平凡作用。则 $\lvert X\rvert=n$，作用的核为 $\bigcap_i\operatorname{core}_G(H_i)\cap G=\{e\}$，所以 $G\hookrightarrow\operatorname{Sym}(X)\cong S_n$。
        - 【依据】[F-08(iii)](../foundations.md#f-08)（左乘作用于 $G/H_i$，核为 $\operatorname{core}_G(H_i)$）；平凡作用的核是 $G$；第 1 步；[F-08(i)](../foundations.md#f-08)（作用给出同态）；同态单射 $\iff$ 核平凡。

    **(ii)**

    4. <a id="g-33-4"></a>设作用忠实。若对一切 $x$ 都有 $G_x\neq\{e\}$，则 $z\in G_x$ 对一切 $x$ 成立，$z$ 属于作用的核，而 $z\neq e$，与忠实矛盾。所以存在 $x$ 使 $G_x=\{e\}$，$\lvert G.x\rvert=[G:\{e\}]=\lvert G\rvert$，$\lvert X\rvert\ge\lvert G\rvert$。
        - 【依据】题设（$z$ 含于每个非平凡子群）；稳定化子是子群；[G-28(2)](hw04-diff.md#g-28)。
    5. <a id="g-33-5"></a>反之，$n\ge\lvert G\rvert$ 时，左正则表示给出 $G\hookrightarrow\operatorname{Sym}(G)\cong S_{\lvert G\rvert}$，再让 $S_{\lvert G\rvert}$ 固定多出的 $n-\lvert G\rvert$ 个点，得到 $S_{\lvert G\rvert}\hookrightarrow S_n$。
        - 【依据】[F-08(ii)](../foundations.md#f-08)（左正则表示是单同态）；把置换延拓为固定新点的置换，这个延拓是单同态。
    6. 所以 $G\hookrightarrow S_n\iff n\ge\lvert G\rvert$。
        - 【依据】第 4 步（$G\hookrightarrow S_n$ 给出 $n$ 个点上的忠实作用）；第 5 步。

    **例**

    7. <a id="g-33-7"></a>$Q_8$ 的每个非平凡子群都含 $-1$，所以由 (ii)，$Q_8\hookrightarrow S_n\iff n\ge8$；特别地，$Q_8$ 不同构于 $S_7$ 的任何子群。
        - 【依据】[F-25(ii)](../foundations.md#f-25)（$Q_8$ 的非平凡子群都含 $-1$）；第 4–6 步。
    8. <a id="g-33-8"></a>$\mathbb Z_{p^k}=\langle g\rangle$（$k\ge1$）中，非平凡子群 $L$ 的阶是 $p$ 的正幂，所以 $L$ 有 $p$ 阶元 $y$；而满足 $y^p=e$ 的元素恰有 $\gcd(p,p^k)=p$ 个，它们构成子群 $\langle g^{p^{k-1}}\rangle$，所以 $z=g^{p^{k-1}}\in\langle y\rangle\le L$。由 (ii)，$\mathbb Z_{p^k}\hookrightarrow S_n\iff n\ge p^k$。
        - 【依据】Lagrange；Cauchy 定理；[G-24](hw06-diff.md#g-24) 公式 1（$S_{\mathbb Z_n}(m)=\gcd(m,n)$）；[F-06](../foundations.md#f-06)（写成加法时 $p^{k-1}\in\mathbb Z_{p^k}$ 的阶为 $p^k/\gcd(p^{k-1},p^k)=p$）；[F-01](../foundations.md#f-01)（$\lvert\langle z\rangle\rvert=\operatorname{ord}z=p$，其元素都满足 $y^p=e$）。所以 $\langle g^{p^{k-1}}\rangle$ 恰好就是方程 $y^p=e$ 的 $p$ 个解；$\langle y\rangle$ 也是由这些解组成的 $p$ 元集，二者相等。最后用第 4–6 步。

- **隐藏胶水与易错点：**
  - ① 核是各轨道核之交，而不是某一个 core。忠实作用的每条轨道单独看都可以不忠实：$\mathbb Z_6=\langle g\rangle\hookrightarrow S_5$，$g\mapsto(12)(345)$，在轨道 $\{1,2\}$ 上的核为 $\langle g^2\rangle$，在 $\{3,4,5\}$ 上的核为 $\langle g^3\rangle$，二者之交才是 $\{e\}$。
  - ② (ii) 的条件不能换成"$z$ 在中心里"：$D_4$ 的中心 $\langle r^2\rangle$ 不含于 $\langle s\rangle$，所以 $D_4$ 能在正方形的 4 个顶点上忠实作用。
  - ③ (ii) 的条件等价于"$G$ 有唯一的极小子群"：若 $z$ 含于每个非平凡子群，则 $\langle z\rangle$ 含于每个非平凡子群，是唯一的极小子群；反之，有限群的每个非平凡子群都包含某个极小子群，若极小子群唯一，取其中任一非单位元为 $z$ 即可。
  - ④ "$G$ 同构于 $S_n$ 的子群"与"$G$ 在 $n$ 元集上有忠实作用"是同一件事（[F-08(i)](../foundations.md#f-08)）。
- **条件边界与典型反例：**
  - 删"$z$ 含于每个非平凡子群"→ $D_4\hookrightarrow S_4$（$4<8$）；$\mathbb Z_6\hookrightarrow S_5$（$5<6$）。
- **来源溯源：** [补充题 S2](hw05-stepwise.md#p-s2)。

### <a id="g-34"></a>[ADD] G-34 [群作用 / 算阶] Poincaré 指数不等式
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-34)

<details><summary>被引用于 6 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw05 Diff**：[拆解表 (S4)](#tbl-s4) · [G-02 卡](#g-02) · [反例池补丁](#patch-pool) · [附录 (S4)](#app-s4)

**hw05 逐步**：[(S4)](hw05-stepwise.md#p-s4)

</details>
<!-- gen:end -->

- **精确命题：** 设 $H,K$ 是群 $G$ 的指数有限的子群（$G$ 可以无限）。
  - (i) $[G:H\cap K]\le[G:H][G:K]$；特别地，$H\cap K$ 的指数也有限。
  - (ii) 等号成立 $\iff G=HK$。
  - (iii) 若 $\gcd([G:H],[G:K])=1$（$G$ 可以无限），则等号成立，且 $G=HK$。
  - 推论：有限个指数有限的子群之交，指数仍有限，且 $[G:\bigcap_iH_i]\le\prod_i[G:H_i]$。
- **考场触发信号：** 求两个子群之交的指数；证明 $G=HK$；两个指数互素；需要说明"有限个有限指数子群之交仍有有限指数"。
- **一句话复现锚点：** $G$ 对角地作用于 $G/H\times G/K$，$(H,K)$ 的稳定化子为 $H\cap K$，轨道长 $[G:H\cap K]\le\lvert G/H\times G/K\rvert$。轨道是整个集合 $\iff$ 对任意 $a,b$ 有 $g$ 使 $gH=aH$、$gK=bK$ $\iff G=HK$。有限情形另证：$\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert\le\lvert G\rvert$（[G-08](../foundations.md#g-08)）。

- **详细证明：**

    **(i)**

    1. <a id="g-34-1"></a>$g.(aH,bK)=(gaH,gbK)$ 是 $G$ 在 $Y=G/H\times G/K$ 上的作用。
        - 【依据】[F-08(iii)](../foundations.md#f-08)（左乘作用于 $G/H$、$G/K$ 都定义良好），逐分量验证作用公理。
    2. $(H,K)$ 的稳定化子是 $\{g:gH=H,\ gK=K\}=H\cap K$。
        - 【依据】陪集相等的判别（$gH=H\iff g\in H$）。
    3. <a id="g-34-3"></a>$[G:H\cap K]=\lvert G.(H,K)\rvert\le\lvert Y\rvert=[G:H][G:K]$。
        - 【依据】[G-28(2)](hw04-diff.md#g-28)（对任意群，轨道与 $G/G_x$ 一一对应）；第 2 步；轨道是 $Y$ 的子集。

    **(ii)**

    4. 等号成立 $\iff G.(H,K)=Y$。
        - 【依据】第 3 步；$Y$ 是有限集，其子集与它等大当且仅当相等。
    5. （⇒）若 $G.(H,K)=Y$，则对任意 $b\in G$，存在 $g$ 使 $(gH,gK)=(H,bK)$，于是 $g\in H$，$b\in gK\subseteq HK$。所以 $G=HK$。
        - 【依据】陪集相等的判别（$gH=H\iff g\in H$；$gK=bK\Rightarrow b\in gK$）。
    6. （⇐）设 $G=HK$。任给 $(aH,bK)$，写 $a^{-1}b=hk$（$h\in H$，$k\in K$），令 $g=ah$。则 $gH=ahH=aH$，$gK=ahK=ahkK=bK$。所以 $(aH,bK)\in G.(H,K)$，$G.(H,K)=Y$。
        - 【依据】$G=HK$；$hH=H$，$hK=hkK$（$k\in K$）；$ahk=b$。

    **(iii)**

    7. <a id="g-34-7"></a>由 (i)，$[G:H\cap K]$ 有限，所以 $[G:H\cap K]=[G:H][H:H\cap K]=[G:K][K:H\cap K]$，$[G:H]$ 与 $[G:K]$ 都整除 $[G:H\cap K]$。
        - 【依据】第 3 步；[F-44](../foundations.md#f-44)（$K\le H\le G$ 且 $[G:K]$ 有限 ⇒ $[G:K]=[G:H][H:K]$，对任意群成立），分别用于 $H\cap K\le H\le G$ 与 $H\cap K\le K\le G$。
    8. 二者互素，所以 $[G:H][G:K]$ 整除 $[G:H\cap K]$；结合 (i) 得等号，再由 (ii) 得 $G=HK$。
        - 【依据】Euclid 引理（$a\mid c$、$b\mid c$、$\gcd(a,b)=1\Rightarrow ab\mid c$）；第 3 步；第 4–6 步。

    **另证 (i)(ii)（$G$ 有限）**

    9. <a id="g-34-9"></a>$[G:H\cap K]=\dfrac{\lvert G\rvert}{\lvert H\cap K\rvert}=[G:H][G:K]\cdot\dfrac{\lvert HK\rvert}{\lvert G\rvert}$，而 $\lvert HK\rvert\le\lvert G\rvert$，等号 $\iff HK=G$。
        - 【依据】[G-08(b)](../foundations.md#g-08)（$\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert$，对子群乘积集合成立，不要求 $HK$ 是子群）；直接计算；$HK\subseteq G$。

    **推论**

    10. 对子群个数 $r$ 归纳：$[G:H_1\cap\cdots\cap H_r]\le[G:H_1\cap\cdots\cap H_{r-1}]\,[G:H_r]\le\prod_i[G:H_i]$。
        - 【依据】第 3 步（每一步的交仍有有限指数，可以继续使用）；归纳假设。

- **隐藏胶水与易错点：**
  - ① $HK$ 一般不是子群，这里只把它当作集合使用（$\lvert HK\rvert$ 公式与 (ii) 都不需要子群性）。$G=HK$ 时它自然是子群。
  - ② (ii) "⇐"中要取 $g=ah$，而不是 $g=a$ 或 $g=b$。
  - ③ (iii) 对任意群成立：第 7 步用的指数乘法公式只要求 $[G:H\cap K]$ 有限（[F-44](../foundations.md#f-44)），不要求 $G$ 有限。
  - ④ 推论给出 $\operatorname{core}_G(H)$（$H$ 的共轭至多 $n$ 个）的指数 $\le n^n$；[G-02(a)](#g-02) 给出的"整除 $n!$"更精确。
- **条件边界与典型反例：**
  - 严格不等号，以及删去 (iii) 的"互素"→ $S_3$ 中 $H=\langle(12)\rangle$、$K=\langle(13)\rangle$：$[G:H\cap K]=6<9=[G:H][G:K]$，$HK$ 只有 4 个元素，不等于 $G$；此时 $[G:H]=[G:K]=3$，不互素。
- **来源溯源：** [补充题 S4](hw05-stepwise.md#p-s4)。

---

## 3. PATCH

### <a id="patch-g-28"></a>[PATCH] G-28 正则作用与 Cayley 像
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-28)
<!-- gen:end -->

- **新触发信号：** "利用 Cayley 定理的证明，确定 $G$ 同构于 $S_n$ 的哪个子群"；"正则置换群"。
- **补充结论：**
  - 作用称为**正则的**，若它传递且稳定化子平凡；等价地，$X\neq\varnothing$，且对任意 $x,y\in X$，恰有一个 $g$ 使 $g.x=y$（$X=\varnothing$ 时后一条件真空成立，但空集上的作用没有轨道，不传递）。
  - 左正则作用是正则的；由 [G-28(2)](hw04-diff.md#g-28)，任一正则作用都与左乘作用于 $G$ 自身"一样"。
  - Cayley 像 $\lambda(G)\le\operatorname{Sym}(G)$ 是正则子群，其中非单位元都没有不动点；$G$ 有限时 $\lambda(G)\le S_{\lvert G\rvert}$，且 $\lambda_g$ 是 $\lvert G\rvert/\operatorname{ord}g$ 个 $\operatorname{ord}g$-轮换之积（[F-20](../foundations.md#f-20)）。
  - 换一种编号，就等于用 $S_n$ 中某个 $\pi$ 去共轭整个像：$\pi\lambda(G)\pi^{-1}$。所以"同构于 $S_n$ 的哪个子群"的答案只在共轭的意义下确定。
- **[题 (1)](hw05-stepwise.md#p-1) 实例：** $U_4=\{1,i,-1,-i\}$ 按 $1,i,-1,-i\mapsto1,2,3,4$ 编号，得
  - $\lambda_i=(1234)$，$\lambda_{-1}=(13)(24)$，$\lambda_{-i}=(1432)$；
  - $U_4\cong\langle(1234)\rangle=\{e,(1234),(13)(24),(1432)\}$。

  换编号得到的是 $\pi\langle(1234)\rangle\pi^{-1}$，它是 $S_4$ 中三个 4 阶循环子群 $\langle(1234)\rangle$、$\langle(1243)\rangle$、$\langle(1324)\rangle$ 之一（三者彼此共轭）；$\pi\in N_{S_4}(\langle(1234)\rangle)$（8 阶）时仍得到 $\langle(1234)\rangle$ 本身。得不到 $V_4$，因为 $V_4$ 不循环。
- **易漏细节：**
  - ① 题目问"同构于哪个子群"，要写出这个子群的全部元素，并说明它是循环子群。
  - ② 右正则表示 $\rho_g(x)=xg^{-1}$ 也给出正则子群；对交换群 $U_4$，$\rho_g=\lambda_{g^{-1}}$，所以两种表示的像相同。

- **详细证明：**

    1. $g\neq e$ 时 $\lambda_g$ 没有不动点；对任意 $x,y$，$g=yx^{-1}$ 是唯一使 $\lambda_g(x)=y$ 的元素。所以左正则作用是正则的。
        - 【依据】消去律（$gx=x\Rightarrow g=e$；$gx=y\iff g=yx^{-1}$）。
    2. 设 $\beta,\beta':G\to\{1,\dots,n\}$ 是两种编号，对应的嵌入为 $\lambda^\beta(g)=\beta\lambda_g\beta^{-1}$、$\lambda^{\beta'}(g)=\beta'\lambda_g\beta'^{-1}$。令 $\pi=\beta'\beta^{-1}\in S_n$，则 $\lambda^{\beta'}(g)=\pi\lambda^\beta(g)\pi^{-1}$，所以两个像在 $S_n$ 中共轭。
        - 【依据】直接计算（$\beta'\lambda_g\beta'^{-1}=(\beta'\beta^{-1})(\beta\lambda_g\beta^{-1})(\beta\beta'^{-1})$）。
    3. 在 $U_4$ 中 $i^k\cdot i^j=i^{j+k}$。按 $i^j\mapsto j+1$（$0\le j\le3$）编号，$\lambda_{i^k}$ 把 $j+1$ 送到 $((j+k)\bmod4)+1$。于是 $\lambda_i=(1234)$，$\lambda_{-1}=(13)(24)$，$\lambda_{-i}=(1432)$，$\lambda_1=e$。
        - 【依据】$U_4=\{i^0,i^1,i^2,i^3\}$，$i^4=1$；直接计算。
    4. <a id="patch-g-28-4"></a>$U_4\cong\lambda(U_4)=\{e,(1234),(13)(24),(1432)\}=\langle(1234)\rangle$。
        - 【依据】[F-08(ii)](../foundations.md#f-08)（左正则表示是单同态）；第 3 步；$(1234)^2=(13)(24)$，$(1234)^3=(1432)$。

- **来源：** [题 (1)](hw05-stepwise.md#p-1)。

### <a id="patch-g-17"></a>[PATCH] G-17 符号修正：任意 $n$ 阶群嵌入 $A_{n+2}$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-17)
<!-- gen:end -->

- **新触发场景：** [G-17](hw06-diff.md#g-17) 研究的是左正则像 $\lambda(G)$ 何时含奇置换。反过来，只要多用两个点，奇置换总能修正成偶置换：对任意 $H\le S_n$，$\psi(\sigma)=\sigma\cdot(n+1\ n+2)^{\varepsilon(\sigma)}$（$\varepsilon(\sigma)=0$ 或 1，按 $\sigma$ 为偶或奇置换取值）是 $H\hookrightarrow A_{n+2}$ 的嵌入。与 Cayley 定理合起来：每个 $n$ 阶群都同构于 $A_{n+2}$ 的子群。
- **更锐利反例：** 不加点时一般做不到：$\lambda(\mathbb Z_2)=\langle(12)\rangle\not\le A_2$；但 $\mathbb Z_2\cong\langle(12)(34)\rangle\le A_4$。

- **详细证明：**

    1. 把 $S_n$ 看成 $S_{n+2}$ 中固定 $n+1$、$n+2$ 的置换构成的子群，记 $t=(n+1\ n+2)$，$\mathrm{sgn}\,\sigma=(-1)^{\varepsilon(\sigma)}$。则 $\varepsilon(\sigma\tau)\equiv\varepsilon(\sigma)+\varepsilon(\tau)\pmod2$。
        - 【依据】置换奇偶性定理（$\mathrm{sgn}$ 是同态）。
    2. $t$ 与每个 $\sigma\in S_n$ 交换，且 $t^2=e$。
        - 【依据】不交轮换可交换（$\sigma$ 不动 $n+1$、$n+2$）；对换的平方为恒等。
    3. $\psi(\sigma)\psi(\tau)=\sigma t^{\varepsilon(\sigma)}\tau t^{\varepsilon(\tau)}=\sigma\tau t^{\varepsilon(\sigma)+\varepsilon(\tau)}=\sigma\tau t^{\varepsilon(\sigma\tau)}=\psi(\sigma\tau)$，所以 $\psi$ 是同态。
        - 【依据】第 1、2 步（$t^2=e$，所以 $t$ 的指数只需按模 2 计算）。
    4. $\psi(\sigma)$ 限制在 $\{1,\dots,n\}$ 上就是 $\sigma$，所以 $\psi$ 是单射。
        - 【依据】$t$ 只移动 $n+1$、$n+2$。
    5. $\mathrm{sgn}\,\psi(\sigma)=\mathrm{sgn}\,\sigma\cdot(-1)^{\varepsilon(\sigma)}=1$，所以 $\psi(S_n)\le A_{n+2}$。
        - 【依据】置换奇偶性定理；对换的符号为 $-1$。
    6. <a id="patch-g-17-6"></a>设 $\lvert G\rvert=n$。左正则表示 $\lambda:G\hookrightarrow S_n$ 与 $\psi$ 复合，得单同态 $G\hookrightarrow A_{n+2}$。
        - 【依据】[F-08(ii)](../foundations.md#f-08)（左正则表示是单同态）；第 3–5 步；单同态的复合是单同态。

- **来源：** [补充题 S3](hw05-stepwise.md#p-s3)。

### <a id="patch-g-29"></a>[PATCH] G-29 交换概率 $\le5/8$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-29)
<!-- gen:end -->

- **新触发场景：** 记交换概率 $P(G)=\#\{(x,y):xy=yx\}/\lvert G\rvert^2=k(G)/\lvert G\rvert$（[G-29](hw04-diff.md#g-29) 推论 1）。若 $G$ 有限且非交换，则 $P(G)\le5/8$；等号成立 $\iff[G:Z(G)]=4$。例如 $D_4$、$Q_8$ 都有 5 个共轭类，$P=5/8$；而 $S_3$ 的 $P=3/6=1/2$。
- **易漏细节：** 需要两个估计：每个非中心元所在的类至少有 2 个元素；$[G:Z(G)]\ge4$。后者来自 [G-04](../foundations.md#g-04)：$G/Z(G)$ 不循环，而 1、2、3 阶群都循环。

- **详细证明：**

    1. <a id="patch-g-29-1"></a>$P(G)=k(G)/\lvert G\rvert$。
        - 【依据】[G-29](hw04-diff.md#g-29) 推论 1（$k(G)=\#\{(x,y):xy=yx\}/\lvert G\rvert$）。
    2. <a id="patch-g-29-2"></a>中心元各自构成单元素类，共 $\lvert Z\rvert$ 个；其余 $\lvert G\rvert-\lvert Z\rvert$ 个元素所在的类至少有 2 个元素。所以 $k(G)\le\lvert Z\rvert+(\lvert G\rvert-\lvert Z\rvert)/2$，等号 $\iff$ 每个非中心类恰有 2 个元素。
        - 【依据】[F-22](../foundations.md#f-22)（$a\in Z(G)\iff\operatorname{cl}(a)=\{a\}$；共轭类划分 $G$）。
    3. <a id="patch-g-29-3"></a>$G$ 非交换，所以 $G/Z(G)$ 不循环；又素数阶群和平凡群都循环，所以 $[G:Z(G)]\notin\{1,2,3\}$，即 $[G:Z(G)]\ge4$。
        - 【依据】[G-04(a)](../foundations.md#g-04)（$G/Z$ 循环 ⇒ $G$ 交换）的逆否命题；[F-05](../foundations.md#f-05)（素数阶群循环）。
    4. $P(G)\le\dfrac12+\dfrac{\lvert Z\rvert}{2\lvert G\rvert}\le\dfrac12+\dfrac18=\dfrac58$。
        - 【依据】第 1–3 步；直接计算。
    5. 若 $P(G)=5/8$，则第 4 步中的不等号全取等号，特别地 $\lvert Z\rvert/\lvert G\rvert=1/4$，即 $[G:Z]=4$。
        - 【依据】第 4 步。
    6. <a id="patch-g-29-6"></a>反之若 $[G:Z]=4$，则非中心元的类长 $\le4/2=2$，又 $\ge2$，所以都等于 2，第 2 步取等号，$P(G)=\frac12+\frac18=\frac58$。
        - 【依据】[G-31(iii)](#g-31)（$a\notin Z$ ⇒ $\lvert\operatorname{cl}(a)\rvert\le[G:Z]/p$，这里 $p=2$）；第 2、4 步。
    7. <a id="patch-g-29-7"></a>$Z(D_4)=\{e,r^2\}$，$Z(Q_8)=\{\pm1\}$，两者的 $[G:Z]$ 都是 4，所以 $P(D_4)=P(Q_8)=5/8$。
        - 【依据】[F-24(iv)](../foundations.md#f-24)（$n$ 偶时 $Z(D_n)=\{e,r^{n/2}\}$）；[F-25(iii)](../foundations.md#f-25)（$Z(Q_8)=\{\pm1\}$）；第 6 步。

- **来源：** [补充题 S6](hw05-stepwise.md#p-s6)。

### <a id="patch-pool"></a>[PATCH] 常驻反例池
- $Q_8$：忠实置换作用至少需要 8 个点（[G-33](#g-33)）；类长 $1,1,2,2,2$，$P(Q_8)=5/8$（[G-29](#patch-g-29) 补丁）。
- $D_4$：$D_4\hookrightarrow S_4$，说明 [G-33(ii)](#g-33) 的条件不能换成"$z$ 在中心里"；$P(D_4)=5/8$（[G-29](#patch-g-29) 补丁）。
- $\mathbb Z_6\hookrightarrow S_5$（$g\mapsto(12)(345)$）：忠实作用的每条轨道单独都不忠实（[G-33](#g-33)）。
- $\mathbb Z_2$：交换单群，$\lambda(\mathbb Z_2)\not\le A_2$（[G-02(c)](#g-02) 的 $A_n$ 加强需要"非交换"；[G-17](#patch-g-17) 补丁）。
- $\mathbb Z\supset2\mathbb Z$：非单的无限群可以有指数有限的真子群（[G-02(c)](#g-02)）。
- $A_5\supset A_4$：指数 5，$60\mid5!$，核平凡（[G-02(b)](#g-02) 删条件）。
- $S_3$ 中 $\langle(12)\rangle$ 与 $\langle(13)\rangle$：Poincaré 不等式取严格不等号（[G-34](#g-34)）；$N=\langle(12)\rangle$ 不正规时 $N$-轨道不等长（[G-32](#g-32)）。

---

## <a id="skip"></a>4. SKIP

- (S1)：已由 [G-02](#g-02)（升级版）的推论覆盖，作为实例写进触发信号。
- (S5)：已由 [G-32(iv)](#g-32) 覆盖，作为实例写进推论。

---

## <a id="appendix"></a>附录：11 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw05-stepwise.md`，其中引用的基础事实见 `foundations.md`。

<a id="app-1"></a>**(1)** Cayley 定理的证明用左正则表示 $\lambda:G\to\operatorname{Sym}(G)$，$\lambda_g(x)=gx$，它是单同态。四次单位根群 $U_4=\{1,i,-1,-i\}$ 中 $i^k\cdot i^j=i^{j+k}$，把 $1,i,-1,-i$ 依次编号为 $1,2,3,4$：
- $\lambda_1=e$；
- $\lambda_i$：$1\mapsto2\mapsto3\mapsto4\mapsto1$，即 $(1234)$；
- $\lambda_{-1}$：$1\leftrightarrow3$，$2\leftrightarrow4$，即 $(13)(24)$；
- $\lambda_{-i}$：$1\mapsto4\mapsto3\mapsto2\mapsto1$，即 $(1432)$。

所以 $U_4$ 同构于 $S_4$ 的循环子群 $\langle(1234)\rangle=\{e,(1234),(13)(24),(1432)\}$。换一种编号，得到的是它在 $S_4$ 中的某个共轭子群，即 $\langle(1234)\rangle$、$\langle(1243)\rangle$、$\langle(1324)\rangle$ 之一（编号置换落在 $N_{S_4}(\langle(1234)\rangle)$ 中时仍是 $\langle(1234)\rangle$）。∎（[G-28](#patch-g-28) 补丁）

<a id="app-2"></a>**(2)** 设 $H$ 是 $G$ 的真子群，$[G:H]=n$。$G$ 左乘作用于 $G/H$，得同态 $\rho:G\to\operatorname{Sym}(G/H)\cong S_n$，其核 $K=\bigcap_xxHx^{-1}\le H$ 是 $G$ 的正规子群。$H\neq G$，所以 $K\neq G$；$G$ 是单群，所以 $K=\{e\}$。于是 $\rho$ 是单射，$G\cong\rho(G)\le S_n$。

若无限单群 $G$ 有指数有限的真子群，则由上述结论 $G$ 同构于某个 $S_n$ 的子群，因而有限，矛盾。∎（[G-02](#g-02)）

<a id="app-3"></a>**(3)** 由 $Z(G)\le C_G(a)$ 与 Lagrange，$n=[G:Z(G)]=[G:C_G(a)]\,[C_G(a):Z(G)]$，所以 $\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$ 整除 $n$，特别地 $\le n$。（更精确地，$a\notin Z(G)$ 时 $\lvert\operatorname{cl}(a)\rvert\le n/2$。）∎（[G-31](#g-31)）

<a id="app-4"></a>**(4)** $H$ 以共轭作用于 $G$（$h.x=hxh^{-1}$），所求集合就是 $a$ 的 $H$-轨道，$a$ 的稳定化子为 $C_H(a)=\{h\in H:ha=ah\}$。由轨道-稳定化子定理，这个集合恰有 $[H:C_H(a)]$ 个元素；由 Lagrange，它整除 $\lvert H\rvert=m$。∎（[G-31](#g-31)）

<a id="app-5"></a>**(5)** 任取 $g\in G$、$x\in X$。对 $n\in N$，$g.(n.x)=(gng^{-1}).(g.x)\in N.(g.x)$，所以 $g.(N.x)\subseteq N.(g.x)$。对 $g^{-1}$ 用同样的论证，得 $g^{-1}.(N.(g.x))\subseteq N.x$，即 $N.(g.x)\subseteq g.(N.x)$。所以 $g.(N.x)=N.(g.x)$。

现在任取两条 $N$-轨道 $N.x$、$N.y$。$G$ 传递，所以有 $g$ 使 $g.x=y$；于是 $z\mapsto g.z$ 是 $N.x\to N.y$ 的双射（逆为 $z\mapsto g^{-1}.z$），两条轨道元素一样多。∎（[G-32](#g-32)）

<a id="app-s1"></a>**(S1)** $A_5$ 是单群（[hw04 (S1)](hw04-stepwise.md#p-s1)）。若它有指数 $n\in\{2,3,4\}$ 的子群，则由 [G-02(c)](#g-02)，$60$ 整除 $n!\in\{2,6,24\}$，不可能。所以 $A_5$ 没有 30、20、15 阶的子群。∎（[G-02](#g-02)、[G-27](hw04-diff.md#g-27)）

<a id="app-s2"></a>**(S2)** $Q_8=\{\pm1,\pm i,\pm j,\pm k\}$ 中 $-1$ 是唯一的 2 阶元。每个非平凡子群的阶是偶数，由 Cauchy 定理含 2 阶元，因而含 $-1$。

设 $Q_8$ 忠实地作用于集合 $X$。若每个点的稳定化子都非平凡，则它们都含 $-1$，$-1$ 固定每一点，作用不忠实，矛盾。所以有点 $x$ 的稳定化子平凡，它的轨道有 8 个点，$\lvert X\rvert\ge8$。因此 $Q_8$ 不同构于 $S_7$ 的子群。

对比：$D_4$ 作为正方形的对称群，忠实地作用于 4 个顶点，所以 $D_4\hookrightarrow S_4$；$D_4$ 的子群 $\langle s\rangle$ 与 $\langle rs\rangle$ 交平凡，没有公共的非单位元。∎（[G-33](#g-33)）

<a id="app-s3"></a>**(S3)** 设 $\lvert G\rvert=n$，左正则表示给出 $G\hookrightarrow S_n$。把 $S_n$ 看成 $S_{n+2}$ 的子群，令 $t=(n+1\ n+2)$，定义 $\psi(\sigma)=\sigma$（$\sigma$ 偶）或 $\sigma t$（$\sigma$ 奇）。$t$ 与 $S_n$ 中的元素交换且 $t^2=e$，$\mathrm{sgn}$ 是同态，所以 $\psi$ 是同态；$\psi(\sigma)$ 在 $\{1,\dots,n\}$ 上就是 $\sigma$，所以 $\psi$ 是单射；$\psi(\sigma)$ 总是偶置换。于是 $G\hookrightarrow S_n\hookrightarrow A_{n+2}$。∎（[G-17](#patch-g-17) 补丁）

<a id="app-s4"></a>**(S4)** $G$ 作用于 $Y=G/H\times G/K$：$g.(aH,bK)=(gaH,gbK)$。$(H,K)$ 的稳定化子为 $H\cap K$，所以 $[G:H\cap K]=\lvert G.(H,K)\rvert\le\lvert Y\rvert=[G:H][G:K]$。

等号成立当且仅当 $G.(H,K)=Y$：
- 若 $G.(H,K)=Y$，则对每个 $b$，有 $g\in H$ 使 $gK=bK$，于是 $b\in HK$，$G=HK$；
- 反之若 $G=HK$，对 $(aH,bK)$ 写 $a^{-1}b=hk$，取 $g=ah$，则 $(gH,gK)=(aH,bK)$。

$[G:H\cap K]$ 有限，由指数的乘法公式（对任意群成立，[F-44](../foundations.md#f-44)），$[G:H]$ 与 $[G:K]$ 都整除 $[G:H\cap K]$；若二者互素，则它们的积整除 $[G:H\cap K]$，结合不等式得等号（题目只要求 $G$ 有限的情形，这里对任意群成立）。∎（[G-34](#g-34)）

<a id="app-s5"></a>**(S5)** $G\le S_p$ 传递，$N\trianglelefteq G$。由 (5)，所有 $N$-轨道一样大，所以轨道长整除 $p$，只能是 1 或 $p$。若为 1，则 $N$ 固定每个点，$N=\{e\}$（$S_p$ 中只有恒等置换固定所有点），矛盾。所以轨道长为 $p$，$N$ 传递。∎（[G-32](#g-32)）

<a id="app-s6"></a>**(S6)** 由 [G-29](hw04-diff.md#g-29)，$P(G)=k(G)/\lvert G\rvert$。中心元各成一类，其余元素所在的类至少有 2 个元素，所以 $k(G)\le\lvert Z\rvert+(\lvert G\rvert-\lvert Z\rvert)/2$。$G$ 非交换，所以 $G/Z$ 不循环（[G-04](../foundations.md#g-04)），$[G:Z]\ge4$。于是 $P(G)\le\frac12+\frac{\lvert Z\rvert}{2\lvert G\rvert}\le\frac58$。

$D_4$ 与 $Q_8$ 的中心都是 2 阶的，$[G:Z]=4$，非中心元的类长都是 2，各有 5 个共轭类，$P=5/8$。∎（[G-29](#patch-g-29) 补丁）
