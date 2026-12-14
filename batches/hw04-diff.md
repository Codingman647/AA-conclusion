# 第四次作业 · 中层引理 Diff（对 v0.2.1：G-01~G-24）

> 输入：《抽象代数第四次作业》(2026-10-15)，原题 5 道；另补经典题 5 道（S1~S5，题面见下）。只有题目、没有解答，所以先给出严谨证明（见附录），再从中提取引理。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×6（G-25~G-30）｜PATCH ×1（常驻反例池）｜SKIP 2 项（(2)、(3)）。题 (4) 并入 G-28，S2 并入 G-27。
> 每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。依据中的 F-xx（本批新增 F-22~F-24）以及部分 G-xx 的证明见 `foundations.md`。

## <a id="supplement"></a>补充题（经典题，非作业原题）

- **(S1)** 求交错群 $A_5$ 的全部共轭类及每类的元素个数，并由此证明 $A_5$ 是单群。
- **(S2)** 求 $S_4$ 的全部正规子群；并证明 $A_4$ 没有 6 阶子群。
- **(S3)**（Burnside 引理）设有限群 $G$ 作用于有限集 $X$，记 $X^g=\{x\in X:g.x=x\}$。证明：$G$ 在 $X$ 上的轨道个数等于 $\frac1{\lvert G\rvert}\sum_{g\in G}\lvert X^g\rvert$。由此证明：
  - 有限群 $G$ 的共轭类个数等于 $\#\{(x,y)\in G\times G:xy=yx\}/\lvert G\rvert$；
  - 用两种颜色给正方形的四个顶点着色，在旋转下本质不同的着色共有 6 种。
- **(S4)** 设 $H$ 是有限群 $G$ 的真子群。证明 $\bigcup_{g\in G}gHg^{-1}\neq G$。由此证明：
  - (a) 若有限群 $G$ 传递地作用于集合 $X$，且 $\lvert X\rvert\ge2$，则存在 $g\in G$ 在 $X$ 上没有不动点；
  - (b) 若有限群 $G$ 的所有极大子群彼此共轭，则 $G$ 是循环群。
- **(S5)** 求二面体群 $D_n$（$n\ge3$，阶为 $2n$）的全部共轭类与中心，分 $n$ 为奇数、偶数两种情形讨论。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | $S_4$：按轮换型分类，各类长度由 $n!/\prod k^{m_k}m_k!$ 给出；$A_4$：两个偶类型中，3-轮换类分裂成两类 | 共轭公式 $\sigma(a_1\cdots a_k)\sigma^{-1}=(\sigma(a_1)\cdots\sigma(a_k))$；同型 ⇒ 共轭；类长计数里的 $m_k!$；在 $A_4$ 中分裂与否由 $C_{S_4}(x)\le A_4$ 是否成立决定 | ADD [G-25](#g-25)、[G-26](#g-26) |
| <a id="tbl-2"></a>(2) | 验证作用公理；轨道是共轭类，稳定化子是中心化子 | — | SKIP（基础事实记为 [F-22](../foundations.md#f-22)） |
| <a id="tbl-3"></a>(3) | 验证作用公理；轨道是 $H$ 的共轭子群全体，稳定化子是 $N_G(H)$；$A\trianglelefteq G\iff N_G(A)=G$ | 共轭子群个数等于 $[G:N_G(H)]$，且 $\le[G:H]$ | SKIP（[F-09](../foundations.md#f-09) 已覆盖；个数公式并入 [G-28](#g-28)、[G-30](#g-30)） |
| <a id="tbl-4"></a>(4) | 左乘作用传递，$\operatorname{Stab}(aH)=aHa^{-1}$ | 作用的核为 $\bigcap aHa^{-1}$ | 并入 [G-28](#g-28)（标准模型） |
| <a id="tbl-5"></a>(5) | $h\in G_{g.x}\iff g^{-1}hg\in G_x$ | 传递作用 ≅ 陪集作用；轨道上作用的核为 $\operatorname{core}_G(G_x)$ | ADD [G-28](#g-28) |
| <a id="tbl-s1"></a>(S1) | 先求 $S_5$ 的偶类型，再用分裂判据：只有 5-轮换类分裂，得类长 $1,15,20,12,12$；$1+$部分和中整除 60 的只有 1 和 60 | 分裂判据必须计入 1-轮换；正规子群是共轭类之并 | ADD [G-27](#g-27)（用 [G-25](#g-25)、[G-26](#g-26)） |
| <a id="tbl-s2"></a>(S2) | $S_4$ 的类长为 $1,6,3,8,6$，$1+$部分和中整除 24 的只有 $1,4,12,24$；$A_4$ 中 6 阶子群指数为 2，必正规，但 6 凑不出 | 凑数只是必要条件，候选要另外验证是子群 | 并入 [G-27](#g-27) |
| <a id="tbl-s3"></a>(S3) | 对集合 $\{(g,x):g.x=x\}$ 双重计数 | $\sum_{x\in O}1/\lvert O\rvert=1$ | ADD [G-29](#g-29) |
| <a id="tbl-s4"></a>(S4) | 共轭至多 $[G:H]$ 个，且都含 $e$，所以并集元素个数 $\le[G:H](\lvert H\rvert-1)+1<\lvert G\rvert$ | 计数时要扣掉重复的 $e$；无限群的情形先商掉 core 再化归 | ADD [G-30](#g-30) |
| <a id="tbl-s5"></a>(S5) | 用 $sr^is^{-1}=r^{-i}$、$r^j(r^is)r^{-j}=r^{i+2j}s$ 逐类计算 | 偶数 $n$ 时反射分成两类 | PATCH 常驻反例池（模型群数据） |

---

## 1. ADD

### <a id="g-25"></a>[ADD] G-25 [共轭类计算] $S_n$ 的共轭类由轮换型决定
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-25)

<details><summary>被引用于 48 处</summary>

**索引**：[G-42 条目](../lemma-library.md#g-42) · [反例池](../lemma-library.md#pool)

**hw04 Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (S1)](#tbl-s1) · [G-26 卡 第 11 步](#g-26-11) · [G-26 卡 第 13 步](#g-26-13) · [G-26 卡 第 17 步](#g-26-17) · [G-26 卡 第 18 步](#g-26-18) · [G-27 卡 第 8 步](#g-27-8) · [反例池补丁](#patch-pool) · [附录 (1)](#app-1) · [附录 (S1)](#app-s1)

**hw04 逐步**：[(1) 第 1 步](hw04-stepwise.md#p-1-1) · [(1) 第 3 步](hw04-stepwise.md#p-1-3) · [(1) 第 7 步](hw04-stepwise.md#p-1-7) · [(1) 第 8 步](hw04-stepwise.md#p-1-8) · [(1) 第 9 步](hw04-stepwise.md#p-1-9) · [(1) 第 10 步](hw04-stepwise.md#p-1-10) · [(1)](hw04-stepwise.md#p-1) · [(S1) 第 2 步](hw04-stepwise.md#p-s1-2) · [(S1) 第 5 步](hw04-stepwise.md#p-s1-5) · [(S1)](hw04-stepwise.md#p-s1)

**hw05 逐步**：[(1) 第 6 步](hw05-stepwise.md#p-1-6)

**hw03 Diff**：[拆解表 (4)](hw03-diff.md#tbl-4) · [G-40 卡 第 8 步](hw03-diff.md#g-40-8) · [G-41 卡 第 11 步](hw03-diff.md#g-41-11) · [G-42 卡](hw03-diff.md#g-42) · [G-42 卡 第 5 步](hw03-diff.md#g-42-5) · [G-42 卡 第 11 步](hw03-diff.md#g-42-11) · [G-43 卡 第 2 步](hw03-diff.md#g-43-2) · [G-43 卡 第 3 步](hw03-diff.md#g-43-3) · [G-43 卡 第 5 步](hw03-diff.md#g-43-5) · [G-27 补丁 第 3 步](hw03-diff.md#patch-g-27-3) · [SKIP](hw03-diff.md#skip) · [专题 H](hw03-diff.md#topic-h) · [专题 I](hw03-diff.md#topic-i) · [附录 (4)](hw03-diff.md#app-4)

**hw03 逐步**：[(4) 第 12 步](hw03-stepwise.md#p-4-12) · [(4) 第 13 步](hw03-stepwise.md#p-4-13) · [(4)](hw03-stepwise.md#p-4) · [(6) 第 1 步](hw03-stepwise.md#p-6-1) · [(7) 第 4 步](hw03-stepwise.md#p-7-4) · [(S3) 第 3 步](hw03-stepwise.md#p-s3-3) · [(S5) 第 3 步](hw03-stepwise.md#p-s5-3) · [(S6) 第 1 步](hw03-stepwise.md#p-s6-1) · [(S9) 第 2 步](hw03-stepwise.md#p-s9-2) · [(S9) 第 7 步](hw03-stepwise.md#p-s9-7)

**hw01 Diff**：[专题 Y](hw01-diff.md#topic-y)

</details>
<!-- gen:end -->

- **精确命题：** 置换都写成不交轮换之积，把 1-轮换（不动点）也算进去；各轮换长度组成的多重集称为**轮换型**。记长为 $k$ 的轮换有 $m_k$ 个，$\sum_kkm_k=n$。
  1. （共轭公式）$\sigma\in S_n$，$(a_1\,a_2\,\cdots\,a_k)$ 是 $k$-轮换，则 $\sigma(a_1\,a_2\,\cdots\,a_k)\sigma^{-1}=(\sigma(a_1)\,\sigma(a_2)\,\cdots\,\sigma(a_k))$。所以 $\sigma\pi\sigma^{-1}$ 就是把 $\pi$ 的轮换分解中每个数字 $a$ 换成 $\sigma(a)$，轮换型不变。
  2. $\pi,\pi'\in S_n$ 在 $S_n$ 中共轭 $\iff$ 二者轮换型相同。
  3. 轮换型为 $(m_k)_k$ 的置换共有 $\dfrac{n!}{\prod_kk^{m_k}m_k!}$ 个，它们构成一个共轭类；该类中任一元素 $\pi$ 满足 $\lvert C_{S_n}(\pi)\rvert=\prod_kk^{m_k}m_k!$。
  4. 推论：$n\ge3$ 时 $Z(S_n)=\{e\}$。

  例：$S_4$ 有 5 个共轭类，各类长度为：$e$ 1 个，对换 6 个，双对换 3 个，3-轮换 8 个，4-轮换 6 个。$S_5$ 有 7 个共轭类，长度为 $1,10,15,20,20,30,24$。
- **考场触发信号：** 求 $S_n$ 或 $A_n$ 的共轭类、类长、中心化子；判断两个置换是否共轭；数 $S_n$ 中某一型的元素个数；证明 $Z(S_n)$ 平凡；验证置换群的某个子群是否正规。
- **一句话复现锚点：** $\sigma\pi\sigma^{-1}$ 把 $\sigma(a_i)$ 送到 $\sigma(\pi(a_i))$，即"用 $\sigma$ 给数字改名"。两个置换同型时，把它们的轮换分解上下对齐，$a_i\mapsto b_i$ 就是所需的共轭元。计数方法：把 $1,\dots,n$ 的排列依次填进轮换模板，每个置换恰好被数了 $\prod k^{m_k}m_k!$ 次（每个 $k$-轮换有 $k$ 种起点；同长的 $m_k$ 个轮换有 $m_k!$ 种排列顺序）。

- **详细证明：**

    **(1) 共轭公式**（下标按模 $k$ 理解，记 $c=(a_1\,\cdots\,a_k)$）

    1. 对 $1\le i\le k$：$(\sigma c\sigma^{-1})(\sigma(a_i))=\sigma(c(a_i))=\sigma(a_{i+1})$。
        - 【依据】置换的复合按从右往左计算；轮换的定义（$c(a_i)=a_{i+1}$，$c(a_k)=a_1$）。
    2. 若 $y\notin\{\sigma(a_1),\dots,\sigma(a_k)\}$，则 $\sigma^{-1}(y)\notin\{a_1,\dots,a_k\}$，所以 $(\sigma c\sigma^{-1})(y)=\sigma(\sigma^{-1}(y))=y$。
        - 【依据】$\sigma$ 是双射；轮换 $c$ 不动它的点集 $\{a_1,\dots,a_k\}$ 以外的点。
    3. $\sigma c\sigma^{-1}=(\sigma(a_1)\,\cdots\,\sigma(a_k))$。
        - 【依据】第 1、2 步：两边在每个点上取值相同。
    4. <a id="g-25-4"></a>设 $\pi=c_1c_2\cdots c_r$ 是不交轮换分解，则 $\sigma\pi\sigma^{-1}=(\sigma c_1\sigma^{-1})(\sigma c_2\sigma^{-1})\cdots(\sigma c_r\sigma^{-1})$，右边各因子是长度不变的轮换，且它们的点集（$\sigma$ 作用于 $c_j$ 的点集所得）两两不交。所以这就是 $\sigma\pi\sigma^{-1}$ 的不交轮换分解，轮换型与 $\pi$ 相同。
        - 【依据】[F-02](../foundations.md#f-02)（共轭 $c_\sigma$ 是同态，即在相邻因子之间插入 $\sigma^{-1}\sigma$）；第 3 步；$\sigma$ 是双射，所以两两不交的集合的像仍两两不交；不交轮换分解的唯一性。

    **(2) 同型 ⇔ 共轭**

    5. （⇒）若 $\pi'=\sigma\pi\sigma^{-1}$，则二者轮换型相同。
        - 【依据】第 4 步。
    6. （⇐）设 $\pi,\pi'$ 同型。把二者的不交轮换分解（含 1-轮换）按长度一一配对，写成 $\pi=(a_1\cdots a_{k_1})(a_{k_1+1}\cdots)\cdots$、$\pi'=(b_1\cdots b_{k_1})(b_{k_1+1}\cdots)\cdots$，使同一位置上的轮换长度相同。$a_1,\dots,a_n$ 与 $b_1,\dots,b_n$ 都恰好把 $\{1,\dots,n\}$ 各列一次。
        - 【依据】两个置换同型，所以各长度的轮换个数相同，可以配对；不交轮换分解含 1-轮换时，各轮换的点集（1-轮换 $(a)$ 的点集为 $\{a\}$）划分 $\{1,\dots,n\}$。
    7. 令 $\sigma(a_t)=b_t$（$1\le t\le n$），则 $\sigma\in S_n$，且 $\sigma\pi\sigma^{-1}=\pi'$。
        - 【依据】第 6 步（$\sigma$ 是双射）；第 3、4 步逐个轮换应用：$\sigma(a_{t}\cdots a_{t+k-1})\sigma^{-1}=(b_t\cdots b_{t+k-1})$。

    **(3) 类长与中心化子的阶**

    8. 固定一个"模板"：依长度排好 $m_1$ 个长 1 的槽、$m_2$ 个长 2 的槽……，总长 $n$。对 $1,\dots,n$ 的每个排列 $(x_1,\dots,x_n)$，按模板依次切段，每段写成一个轮换，得到置换 $\Phi(x_1,\dots,x_n)$。所得置换都属于该轮换型，且该型的每个置换都能这样得到。
        - 【依据】轮换型的定义；把一个该型置换的不交轮换分解按长度排列后依次读出各轮换，就得到一个排列。
    9. 对该型的一个固定置换 $\pi$，满足 $\Phi(x)=\pi$ 的排列 $x$ 恰有 $\prod_kk^{m_k}m_k!$ 个：对每个 $k$，要决定把 $\pi$ 的 $m_k$ 个 $k$-轮换按什么顺序放进 $m_k$ 个 $k$-槽（$m_k!$ 种），还要决定每个 $k$-轮换从哪个数字读起（$k$ 种）；不同的选择给出不同的排列。
        - 【依据】不交轮换分解在不计顺序的意义下唯一；$k$-轮换 $(x_1\,x_2\,\cdots\,x_k)=(x_2\,\cdots\,x_k\,x_1)$ 恰有 $k$ 种写法。
    10. 该型置换共有 $n!/\prod_kk^{m_k}m_k!$ 个。
        - 【依据】第 8、9 步：$n!$ 个排列按 $\Phi$ 的取值分组，每组大小相同。
    11. <a id="g-25-11"></a>由 (2)，该型置换的全体就是 $\pi$ 的共轭类，所以 $\lvert C_{S_n}(\pi)\rvert=n!/\lvert\operatorname{cl}(\pi)\rvert=\prod_kk^{m_k}m_k!$。
        - 【依据】第 5–7 步；[F-22](../foundations.md#f-22)（$\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$）；Lagrange。

    **(4) $Z(S_n)=\{e\}$（$n\ge3$）**

    12. 设 $\pi\neq e$，取 $a$ 使 $b=\pi(a)\neq a$，再取 $c\notin\{a,b\}$，令 $\tau=(b\,c)$。则 $(\tau\pi\tau^{-1})(a)=\tau(\pi(a))=c\neq b=\pi(a)$，所以 $\tau\pi\tau^{-1}\neq\pi$，$\pi\notin Z(S_n)$。
        - 【依据】$n\ge3$ 保证 $c$ 存在；$\tau^{-1}(a)=a$（$a\notin\{b,c\}$）；中心的定义。

- **隐藏胶水与易错点：**
  - ① 共轭公式中是 $\sigma\pi\sigma^{-1}$ 用 $\sigma$ 改名；$\sigma^{-1}\pi\sigma$ 则是用 $\sigma^{-1}$ 改名。置换乘积按从右往左计算，与 [F-19](../foundations.md#f-19) 的约定一致。
  - ② 判断 $S_n$ 中的共轭关系时，轮换型要计入 1-轮换。书写时常省略不动点，计数时不能漏掉。
  - ③ 类长公式中的 $m_k!$ 最容易漏：$(12)(34)$ 型有 $4!/(2^2\cdot2!)=3$ 个，漏掉 $2!$ 会算成 6。
  - ④ "同型 ⇔ 共轭"只在整个 $S_n$ 中成立。在子群里（例如 $A_n$），同型元素可以不共轭，见 [G-26](#g-26)。
- **条件边界与典型反例：**
  - 把 (2) 搬到子群中 → $A_4$ 中 $(123)$ 与 $(132)$ 同型，但不共轭（[G-26](#g-26)）。
  - (4) 删"$n\ge3$" → $S_2\cong\mathbb Z_2$ 交换，$Z(S_2)=S_2$。
- **来源溯源：** [题 (1)](hw04-stepwise.md#p-1)；[补充题 S1](hw04-stepwise.md#p-s1)。

### <a id="g-26"></a>[ADD] G-26 [共轭类计算] 指数 2 子群中共轭类的分裂；$A_n$ 的分裂判据
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-26)

<details><summary>被引用于 17 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw04 Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (S1)](#tbl-s1) · [G-25 卡](#g-25) · [G-27 卡 第 5 步](#g-27-5) · [G-27 卡 第 12 步](#g-27-12) · [反例池补丁](#patch-pool) · [附录 (1)](#app-1) · [附录 (S1)](#app-s1)

**hw04 逐步**：[(1) 第 6 步](hw04-stepwise.md#p-1-6) · [(1) 第 7 步](hw04-stepwise.md#p-1-7) · [(1) 第 8 步](hw04-stepwise.md#p-1-8) · [(1)](hw04-stepwise.md#p-1) · [(S1) 第 3 步](hw04-stepwise.md#p-s1-3) · [(S1) 第 4 步](hw04-stepwise.md#p-s1-4) · [(S1) 第 5 步](hw04-stepwise.md#p-s1-5) · [(S1)](hw04-stepwise.md#p-s1)

</details>
<!-- gen:end -->

- **精确命题：** 设 $G$ 有限，$H\le G$，$[G:H]=2$，$x\in H$。则 $x^G\subseteq H$（$x^G$ 表示 $x$ 在 $G$ 中的共轭类，$x^H$ 表示它在 $H$ 中的共轭类），并且：
  - (a) 若 $C_G(x)\not\le H$，则 $x^H=x^G$；
  - (b) 若 $C_G(x)\le H$，则 $x^G=x^H\sqcup(gxg^{-1})^H$（$g\notin H$ 任取），两个 $H$-类各含 $\lvert x^G\rvert/2$ 个元素。

  **$A_n$ 判据**（$n\ge2$，$\pi\in A_n$）：$C_{S_n}(\pi)\le A_n\iff\pi$ 的各轮换长度（计入 1-轮换）两两不同且都是奇数。于是，$S_n$ 中一个含于 $A_n$ 的共轭类在 $A_n$ 中分裂成两个等大的类，当且仅当它的轮换型由两两不同的奇数组成；否则它仍是 $A_n$ 的一个类。

  例：$A_4$ 的类长为 $1,3,4,4$（$(3,1)$ 型分裂）；$A_5$ 的类长为 $1,15,20,12,12$（只有 $(5)$ 型分裂）。
- **考场触发信号：** 求 $A_n$ 的共轭类；判断 $A_n$ 中两个同型置换是否共轭；求指数为 2 的子群中的共轭类；用类长判定 $A_n$ 是否为单群。
- **一句话复现锚点：** $H\trianglelefteq G$（[F-03](../foundations.md#f-03)），所以 $x^G\subseteq H$。若有 $c\in C_G(x)\setminus H$，则每个 $g$ 都可写成 $h$ 或 $hc$，而 $hcx(hc)^{-1}=hxh^{-1}$，类不变。若 $C_G(x)\le H$，则 $C_H(x)=C_G(x)$，$\lvert x^H\rvert=[H:C_G(x)]=\lvert x^G\rvert/2$。$A_n$ 判据：偶长轮换本身就是与 $\pi$ 交换的奇置换；两个等长的奇数长轮换可以用 $k$ 个对换整体对调，这也是奇置换；反之，各轮换长两两不同时，中心化子里只有各轮换的幂之积，全是偶置换。

- **详细证明：**

    **一般情形**

    1. <a id="g-26-1"></a>$H\trianglelefteq G$，所以 $x^G\subseteq H$。
        - 【依据】[F-03](../foundations.md#f-03)（指数为 2 的子群必正规）；正规子群的定义（$gxg^{-1}\in H$）。
    2. <a id="g-26-2"></a>$\lvert x^G\rvert=[G:C_G(x)]$，$\lvert x^H\rvert=[H:C_H(x)]$，其中 $C_H(x)=H\cap C_G(x)$。
        - 【依据】[F-22](../foundations.md#f-22)（共轭作用：$\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$；限制到子群 $H$ 时稳定化子为 $C_H(a)=H\cap C_G(a)$）。

    **情形 (a)：$C_G(x)\not\le H$**

    3. 取 $c\in C_G(x)\setminus H$，则 $G=H\sqcup Hc$。
        - 【依据】$[G:H]=2$；陪集划分（右陪集各含 $\lvert H\rvert$ 个元素，$Hc\neq H$ 因为 $c\notin H$）。
    4. 对 $g=hc\in Hc$：$gxg^{-1}=h(cxc^{-1})h^{-1}=hxh^{-1}\in x^H$；对 $g\in H$ 显然 $gxg^{-1}\in x^H$。所以 $x^G\subseteq x^H$。
        - 【依据】第 3 步；$c\in C_G(x)$（中心化子的定义）。
    5. $x^H\subseteq x^G$，所以 $x^H=x^G$。
        - 【依据】$H\subseteq G$；第 4 步。

    **情形 (b)：$C_G(x)\le H$**

    6. $C_H(x)=C_G(x)$，所以 $\lvert x^H\rvert=[H:C_G(x)]=[G:C_G(x)]/[G:H]=\lvert x^G\rvert/2$。
        - 【依据】第 2 步；Lagrange（$\lvert G\rvert=[G:H]\,\lvert H\rvert$）。
    7. 取 $g\notin H$，则 $G=H\sqcup Hg$；对 $hg\in Hg$：$(hg)x(hg)^{-1}=h(gxg^{-1})h^{-1}\in(gxg^{-1})^H$。所以 $x^G\subseteq x^H\cup(gxg^{-1})^H$。
        - 【依据】陪集划分；共轭类的定义。
    8. <a id="g-26-8"></a>$\lvert(gxg^{-1})^H\rvert=\lvert x^H\rvert$。
        - 【依据】$c_g(hxh^{-1})=(ghg^{-1})(gxg^{-1})(ghg^{-1})^{-1}$，且 $h$ 取遍 $H$ 时 $ghg^{-1}$ 也取遍 $H$（$H$ 正规），所以 $c_g$ 把 $x^H$ 映满 $(gxg^{-1})^H$；[F-02](../foundations.md#f-02)（$c_g$ 是单射）。
    9. $x^G=x^H\sqcup(gxg^{-1})^H$，两部分各有 $\lvert x^G\rvert/2$ 个元素。
        - 【依据】第 6–8 步：两个集合都含于 $x^G$，大小都是 $\lvert x^G\rvert/2$，并集又包含 $x^G$，所以二者不交且并为 $x^G$。

    **$A_n$ 判据**（$n\ge2$，$[S_n:A_n]=2$。设 $\pi=c_1\cdots c_r$ 是含 1-轮换的不交轮换分解，$c_j$ 的点集为 $S_j$，长度为 $k_j$。这里用点集而不用支撑：1-轮换 $(a)$ 的点集为 $\{a\}$，而它的支撑是空集）

    10. <a id="g-26-10"></a>若某个 $k_j$ 为偶数，则 $c_j$ 与 $\pi$ 交换，且 $\mathrm{sgn}(c_j)=(-1)^{k_j-1}=-1$，所以 $c_j\in C_{S_n}(\pi)\setminus A_n$。
        - 【依据】不交轮换可交换，$c_j$ 与自身交换；[F-19](../foundations.md#f-19)（$m$-轮换的符号为 $(-1)^{m-1}$）。
    11. <a id="g-26-11"></a>若 $k_i=k_j=k$（$i\neq j$），写 $c_i=(a_1\,\cdots\,a_k)$、$c_j=(b_1\,\cdots\,b_k)$（$k=1$ 时就是两个不动点 $a_1,b_1$），令 $\tau=(a_1\,b_1)(a_2\,b_2)\cdots(a_k\,b_k)$。则 $\tau c_i\tau^{-1}=c_j$，$\tau c_j\tau^{-1}=c_i$，其余 $c_l$ 都被 $\tau$ 固定，所以 $\tau\pi\tau^{-1}=\pi$；又 $\mathrm{sgn}\tau=(-1)^k$。
        - 【依据】[G-25(1)](#g-25)（共轭公式）；$\tau$ 不动其余轮换点集中的点；置换奇偶性定理（对换的符号为 $-1$）。
    12. （⇒）若各轮换长不是"两两不同且都为奇数"，则要么有偶数长的轮换（第 10 步），要么所有长度都是奇数但有两个相等（第 11 步，此时 $k$ 为奇数，$\tau$ 是奇置换）。两种情形都得到 $C_{S_n}(\pi)\not\le A_n$。
        - 【依据】第 10、11 步；逆否命题。
    13. <a id="g-26-13"></a>（⇐）设各 $k_j$ 两两不同且都是奇数，$\sigma\in C_{S_n}(\pi)$。由 $\sigma\pi\sigma^{-1}=\pi$ 与 [G-25(1)](#g-25)，$\sigma c_j\sigma^{-1}$ 是 $\pi$ 的不交轮换分解中一个长为 $k_j$、点集为 $\sigma(S_j)$ 的轮换；长度两两不同，所以 $\sigma(S_j)=S_j$，$\sigma c_j\sigma^{-1}=c_j$。
        - 【依据】[G-25(1)](#g-25)（共轭保持轮换型，且 $\sigma\pi\sigma^{-1}=\prod_j\sigma c_j\sigma^{-1}$ 就是它的不交轮换分解）；不交轮换分解的唯一性。
    14. <a id="g-26-14"></a>记 $\sigma_j$ 为 $\sigma$ 在 $S_j$ 上的限制（在 $S_j$ 外为恒等），则 $\sigma=\sigma_1\cdots\sigma_r$，且 $\sigma_j$ 在 $S_j$ 上与 $c_j$ 交换，所以 $\sigma_j=c_j^{t_j}$。
        - 【依据】第 13 步（$\sigma$ 保持每个 $S_j$，各 $S_j$ 划分 $\{1,\dots,n\}$）；$\sigma c_j=c_j\sigma$ 限制到 $S_j$ 上仍成立；[F-23](../foundations.md#f-23)（$k$-轮换在其点集上的中心化子由它的幂组成）。
    15. <a id="g-26-15"></a>$\mathrm{sgn}\sigma=\prod_j\mathrm{sgn}(c_j)^{t_j}=1$，所以 $\sigma\in A_n$，即 $C_{S_n}(\pi)\le A_n$。
        - 【依据】置换奇偶性定理（$\mathrm{sgn}$ 是同态）；[F-19](../foundations.md#f-19)（$k_j$ 为奇数时 $\mathrm{sgn}(c_j)=(-1)^{k_j-1}=1$）。
    16. 对 $G=S_n$、$H=A_n$ 用情形 (a)(b) 即得分裂结论。
        - 【依据】第 1–15 步。

    **例**

    17. <a id="g-26-17"></a>$A_4$：偶类型只有 $1^4$、$(2,2)$、$(3,1)$，在 $S_4$ 中的类长分别为 $1,3,8$。$(2,2)$ 含偶数长度，不分裂；$(3,1)$ 是两两不同的奇数，分裂成 $4+4$。所以 $A_4$ 的类长为 $1,3,4,4$。
        - 【依据】[G-25(3)](#g-25)（类长公式）；第 10–16 步。
    18. <a id="g-26-18"></a>$A_5$：偶类型为 $1^5$、$(2,2,1)$、$(3,1,1)$、$(5)$，在 $S_5$ 中的类长分别为 $1,15,20,24$。前两个非平凡类型分别含偶数长度、含两个 1-轮换，不分裂；$(5)$ 分裂成 $12+12$。所以 $A_5$ 的类长为 $1,15,20,12,12$。
        - 【依据】[G-25(3)](#g-25)；第 10–16 步。

- **隐藏胶水与易错点：**
  - ① 判据必须计入 1-轮换。$A_5$ 中 $(123)$ 的型是 $(3,1,1)$，有两个 1-轮换，奇置换 $(45)$ 与它交换，所以 20 个 3-轮换在 $A_5$ 中仍是一个类；而 $A_4$ 中 $(123)$ 的型是 $(3,1)$，所以分裂。
  - ② 分裂后的第二个类可取代表 $gxg^{-1}$，其中 $g$ 是任一奇置换。例如 $(23)(123)(23)^{-1}=(132)$，所以 $A_4$ 中 3-轮换的两个类分别以 $(123)$、$(132)$ 为代表。
  - ③ 情形 (a) 的关键是"每个 $g$ 都能写成 $h$ 或 $hc$"，即 $G=H\,C_G(x)$；单靠比较类长得不出 $x^H=x^G$ 的元素对应。
  - ④ 一般的正规子群 $N\trianglelefteq G$：$x^G$ 是若干个等大 $N$-类的并，个数为 $[G:N\,C_G(x)]$（$G$ 传递地置换这些 $N$-类，$x^N$ 的稳定化子是 $N\,C_G(x)$）。指数为 2 时，这个个数只能是 1 或 2。
- **条件边界与典型反例：**
  - 删"$[G:H]=2$"（只假设 $H$ 正规）→ $G=A_4$，$H=V_4$（指数 3）：$x=(12)(34)$ 的 $A_4$-类是 $V_4\setminus\{e\}$（3 个元素），但 $V_4$ 交换，$x^{V_4}=\{x\}$，所以这个类分裂成 3 个 $H$-类，而不是 2 个。
  - 判据中不计 1-轮换 → $A_5$ 中的 3-轮换（见①）。
- **来源溯源：** [题 (1)](hw04-stepwise.md#p-1)；[补充题 S1](hw04-stepwise.md#p-s1)。

### <a id="g-27"></a>[ADD] G-27 [证单 / 证正规] 正规子群是共轭类之并（类长凑数法）
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-27)

<details><summary>被引用于 26 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw04 Diff**：[拆解表 (S1)](#tbl-s1) · [拆解表 (S2)](#tbl-s2) · [反例池补丁](#patch-pool) · [附录 (S1)](#app-s1) · [附录 (S2)](#app-s2)

**hw04 逐步**：[(S1) 第 7 步](hw04-stepwise.md#p-s1-7) · [(S1)](hw04-stepwise.md#p-s1) · [(S2) 第 2 步](hw04-stepwise.md#p-s2-2) · [(S2) 第 7 步](hw04-stepwise.md#p-s2-7) · [(S2) 第 9 步](hw04-stepwise.md#p-s2-9) · [(S2)](hw04-stepwise.md#p-s2)

**hw05 Diff**：[G-02 卡 第 10 步](hw05-diff.md#g-02-10) · [附录 (S1)](hw05-diff.md#app-s1)

**hw05 逐步**：[(S1) 第 1 步](hw05-stepwise.md#p-s1-1)

**hw02 Diff**：[专题 D](hw02-diff.md#topic-d)

**hw03 Diff**：[拆解表 (7)](hw03-diff.md#tbl-7) · [G-41 卡 第 11 步](hw03-diff.md#g-41-11) · [G-27 补丁](hw03-diff.md#patch-g-27) · [反例池补丁](hw03-diff.md#patch-pool) · [专题 I](hw03-diff.md#topic-i) · [附录 (7)](hw03-diff.md#app-7)

**hw03 逐步**：[(7)](hw03-stepwise.md#p-7) · [(S3)](hw03-stepwise.md#p-s3) · [(S6) 第 1 步](hw03-stepwise.md#p-s6-1)

**hw06r Diff**：[G-66 卡](hw06r-diff.md#g-66)

</details>
<!-- gen:end -->

- **精确命题：** 设 $N\le G$。$N\trianglelefteq G\iff N$ 是 $G$ 的若干个共轭类之并。所以当 $G$ 有限时，正规子群 $N$ 满足：$\lvert N\rvert=1+$（$N$ 中非单位元所在的那些共轭类的长度之和），并且 $\lvert N\rvert$ 整除 $\lvert G\rvert$。常用推论：
  1. $A_5$ 的类长为 $1,15,20,12,12$，"$1+$部分和"中整除 60 的只有 1 和 60，所以 $A_5$ 是单群。
  2. $S_4$ 的类长为 $1,6,3,8,6$，"$1+$部分和"中整除 24 的只有 $1,4,12,24$，由此 $S_4$ 的正规子群恰为 $\{e\}$、$V_4$、$A_4$、$S_4$。
  3. 指数为 2 的子群必正规（[F-03](../foundations.md#f-03)）。所以若 $\lvert G\rvert/2$ 不能写成"$1+$部分和"，则 $G$ 没有指数 2 的子群。例：$A_4$ 的类长为 $1,3,4,4$，凑不出 6，所以 $A_4$ 没有 6 阶子群。
- **考场触发信号：** 证明某个群是单群；求某个群的全部正规子群；证明某阶子群不存在（先说明这样的子群必正规）；题目已给出或易于算出全部类长。
- **一句话复现锚点：** $N\trianglelefteq G\iff$ 对一切 $g$ 有 $gNg^{-1}\subseteq N\iff$ 对每个 $n\in N$ 有 $\operatorname{cl}(n)\subseteq N$。凑数只给出必要条件，凑出的候选还要验证确实是子群。

- **详细证明：**

    **主命题**

    1. <a id="g-27-1"></a>（⇒）若 $N\trianglelefteq G$，则对每个 $n\in N$ 有 $\operatorname{cl}(n)=\{gng^{-1}\}\subseteq N$，从而 $N=\bigcup_{n\in N}\operatorname{cl}(n)$。
        - 【依据】正规子群的定义；[F-22](../foundations.md#f-22)（$n\in\operatorname{cl}(n)$）。
    2. （⇐）若 $N$ 是若干共轭类之并，则对 $n\in N$、$g\in G$：$gng^{-1}\in\operatorname{cl}(n)\subseteq N$。所以对一切 $g$ 有 $gNg^{-1}\subseteq N$，$N\trianglelefteq G$。
        - 【依据】共轭类的定义；正规子群的定义（只验证包含即可）。
    3. <a id="g-27-3"></a>$G$ 有限时，$\lvert N\rvert$ 等于 $N$ 所含各共轭类的长度之和，其中含 $\{e\}$ 这一类。
        - 【依据】[F-22](../foundations.md#f-22)（共轭类两两不交；$e\in Z(G)$，所以 $\operatorname{cl}(e)=\{e\}$）。
    4. $\lvert N\rvert$ 整除 $\lvert G\rvert$。
        - 【依据】Lagrange。

    **推论 1：$A_5$ 单**

    5. <a id="g-27-5"></a>$A_5$ 的类长为 $1,15,20,12,12$。
        - 【依据】[G-26](#g-26)（详细证明第 18 步：$A_5$ 的类长）。
    6. $\{15,20,12,12\}$ 的子集和加 1 的全部可能值为 $1,13,16,21,25,28,33,36,40,45,48,60$，其中整除 60 的只有 $1$ 和 $60$。
        - 【依据】直接计算（共 16 个子集）。
    7. 所以 $A_5$ 的正规子群只有 $\{e\}$ 和 $A_5$，$A_5$ 是单群。
        - 【依据】第 3–6 步；单群的定义。

    **推论 2：$S_4$ 的正规子群**

    8. <a id="g-27-8"></a>$S_4$ 的类长为 $1$（$e$）、$6$（对换）、$3$（双对换）、$8$（3-轮换）、$6$（4-轮换）。$\{6,3,8,6\}$ 的子集和加 1 的全部可能值为 $1,4,7,9,10,12,13,15,16,18,21,24$，其中整除 24 的为 $1,4,12,24$。
        - 【依据】[G-25(3)](#g-25)；直接计算。
    9. <a id="g-27-9"></a>和为 4 只能是 $1+3$，即 $\{e\}\cup\{$双对换$\}=V_4$；和为 12 只能是 $1+3+8$，即 $\{e\}\cup\{$双对换$\}\cup\{$3-轮换$\}$，这恰是全体偶置换 $A_4$。
        - 【依据】直接计算（$3=3$ 与 $11=3+8$ 是唯一的凑法）；置换奇偶性（这三类是偶置换，对换与 4-轮换是奇置换，[F-19](../foundations.md#f-19)）。
    10. $V_4=\{e,(12)(34),(13)(24),(14)(23)\}$ 是子群：每个元素是自身的逆，两个不同的非单位元之积是第三个。$A_4=\ker\mathrm{sgn}$ 是子群。所以 $\{e\},V_4,A_4,S_4$ 都是正规子群，而且由第 3、8、9 步，$S_4$ 没有别的正规子群。
        - 【依据】直接计算（例如 $(12)(34)\cdot(13)(24)=(14)(23)$）；同态的核是子群；第 2 步（它们都是共轭类之并）。

    **推论 3：$A_4$ 没有 6 阶子群**

    11. <a id="g-27-11"></a>若 $K\le A_4$，$\lvert K\rvert=6$，则 $[A_4:K]=2$，$K\trianglelefteq A_4$。
        - 【依据】Lagrange；[F-03](../foundations.md#f-03)（指数为 2 的子群必正规）。
    12. <a id="g-27-12"></a>$A_4$ 的类长为 $1,3,4,4$，$\{3,4,4\}$ 的子集和加 1 只能是 $1,4,5,8,9,12$，不等于 6。与第 3 步矛盾。
        - 【依据】[G-26](#g-26)（详细证明第 17 步：$A_4$ 的类长）；直接计算。

- **隐藏胶水与易错点：**
  - ① 必须把单位元那一类计入（"$1+$"）。
  - ② 凑数只是必要条件：凑出的并集未必是子群，要另外验证（推论 2 中验证了 $V_4$ 与 $A_4$）。
  - ③ 类长要用所讨论的群自己的类长。在 $A_5$ 中，5-轮换分成 $12+12$ 两类；若误用 $S_5$ 中的类长 24，就会漏掉候选。这里结论碰巧不变，但一般不能这样做。
- **条件边界与典型反例：**
  - 删"$N$ 是子群"（只要求是共轭类之并且阶整除 $\lvert G\rvert$）→ $S_5$ 中 $e$、$(2,2,1)$ 型、5-轮换型三类之并共 $1+15+24=40$ 个元素，$40\mid120$，但它不是子群，例如 $(23)(45)\cdot(12)(45)=(132)$ 不在其中。
- **来源溯源：** [补充题 S1](hw04-stepwise.md#p-s1)、[S2](hw04-stepwise.md#p-s2)。

### <a id="g-28"></a>[ADD] G-28 [群作用] 稳定化子沿轨道共轭；传递作用 ≅ 陪集作用；核 = core
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-28)

<details><summary>被引用于 40 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw04 Diff**：[拆解表 (3)](#tbl-3) · [拆解表 (4)](#tbl-4) · [拆解表 (5)](#tbl-5) · [G-30 卡](#g-30) · [G-30 卡 第 1 步](#g-30-1) · [G-30 卡 第 4 步](#g-30-4) · [G-30 卡 第 9 步](#g-30-9) · [G-30 卡 第 10 步](#g-30-10) · [反例池补丁](#patch-pool) · [SKIP](#skip) · [附录 (3)](#app-3) · [附录 (4)](#app-4) · [附录 (5)](#app-5)

**hw04 逐步**：[(2)](hw04-stepwise.md#p-2) · [(3) 第 5 步](hw04-stepwise.md#p-3-5) · [(3)](hw04-stepwise.md#p-3) · [(4) 第 5 步](hw04-stepwise.md#p-4-5) · [(4)](hw04-stepwise.md#p-4) · [(5)](hw04-stepwise.md#p-5) · [(S4) 第 2 步](hw04-stepwise.md#p-s4-2) · [(S4) 第 5 步](hw04-stepwise.md#p-s4-5) · [(S4) 第 6 步](hw04-stepwise.md#p-s4-6)

**hw05 Diff**：[拆解表 (1)](hw05-diff.md#tbl-1) · [G-02 卡 第 2 步](hw05-diff.md#g-02-2) · [G-31 卡 第 2 步](hw05-diff.md#g-31-2) · [G-31 卡 第 5 步](hw05-diff.md#g-31-5) · [G-32 卡 第 5 步](hw05-diff.md#g-32-5) · [G-32 卡 第 7 步](hw05-diff.md#g-32-7) · [G-33 卡 第 1 步](hw05-diff.md#g-33-1) · [G-33 卡 第 2 步](hw05-diff.md#g-33-2) · [G-33 卡 第 4 步](hw05-diff.md#g-33-4) · [G-34 卡 第 3 步](hw05-diff.md#g-34-3) · [G-28 补丁](hw05-diff.md#patch-g-28) · [附录 (1)](hw05-diff.md#app-1)

**hw05 逐步**：[(1) 第 6 步](hw05-stepwise.md#p-1-6) · [(1)](hw05-stepwise.md#p-1) · [(S2) 第 3 步](hw05-stepwise.md#p-s2-3) · [(S2) 第 4 步](hw05-stepwise.md#p-s2-4) · [(S4) 第 3 步](hw05-stepwise.md#p-s4-3)

</details>
<!-- gen:end -->

- **精确命题：** 设群 $G$ 作用于集合 $X$，$x\in X$。记 $\operatorname{core}_G(H)=\bigcap_{g\in G}gHg^{-1}$。
  1. 对任意 $g\in G$，$G_{g.x}=gG_xg^{-1}$。所以同一轨道上各点的稳定化子恰是 $G_x$ 的全体共轭。
  2. 映射 $\varphi:G/G_x\to G.x$，$hG_x\mapsto h.x$ 定义良好且是双射，并与作用相容：$\varphi(g.hG_x)=g.\varphi(hG_x)$。特别地，$\lvert G.x\rvert=[G:G_x]$（对任意群成立，指数可以无限）。所以每个传递作用都与 $G$ 在 $G/G_x$ 上的左乘作用"一样"。
  3. $G$ 在轨道 $G.x$ 上作用的核为 $\operatorname{core}_G(G_x)$，它是含于 $G_x$ 的最大正规子群（含于 $G_x$ 的正规子群都含于它）。$G$ 在整个 $X$ 上作用的核为 $\bigcap_{x\in X}G_x$。

  标准三例（[题 (2)](hw04-stepwise.md#p-2)[(3)](hw04-stepwise.md#p-3)[(4)](hw04-stepwise.md#p-4)）：
  - 共轭作用于元素：轨道 $\operatorname{cl}(a)$，稳定化子 $C_G(a)$；
  - 共轭作用于子群：轨道 $\{gHg^{-1}\}$，稳定化子 $N_G(H)$，$H$ 的共轭子群共 $[G:N_G(H)]$ 个；
  - 左乘作用于 $G/H$：传递，$\operatorname{Stab}(aH)=aHa^{-1}$，核为 $\operatorname{core}_G(H)$。
- **考场触发信号：** 比较同一轨道中两点的稳定化子；把一个传递作用换成陪集作用；求作用的核，或判断作用是否忠实；题中出现 $\bigcap gHg^{-1}$；证明"含于 $H$ 的最大正规子群"。
- **一句话复现锚点：** $h.(g.x)=g.x\iff(g^{-1}hg).x=x\iff g^{-1}hg\in G_x$。陪集双射：$h.x=h'.x\iff h^{-1}h'\in G_x\iff hG_x=h'G_x$。核：$g$ 固定轨道上每一点 $\iff g\in\bigcap_hG_{h.x}=\bigcap_hhG_xh^{-1}$。

- **详细证明：**

    **(1)**

    1. $h\in G_{g.x}\iff h.(g.x)=g.x\iff(g^{-1}hg).x=x$。
        - 【依据】作用公理：两边用 $g^{-1}$ 作用，$g^{-1}.(h.(g.x))=(g^{-1}hg).x$，$g^{-1}.(g.x)=x$；反方向用 $g$ 作用。
    2. $\iff g^{-1}hg\in G_x\iff h\in gG_xg^{-1}$。所以 $G_{g.x}=gG_xg^{-1}$。
        - 【依据】稳定化子的定义；$h=g(g^{-1}hg)g^{-1}$。
    3. 当 $g$ 取遍 $G$ 时，$g.x$ 取遍轨道 $G.x$，所以轨道上各点的稳定化子恰为 $\{gG_xg^{-1}:g\in G\}$。
        - 【依据】轨道的定义；第 2 步。

    **(2)**

    4. $h.x=h'.x\iff(h^{-1}h').x=x\iff h^{-1}h'\in G_x\iff hG_x=h'G_x$。由"⇐"知 $\varphi$ 定义良好，由"⇒"知 $\varphi$ 是单射。
        - 【依据】作用公理（两边用 $h^{-1}$ 作用）；陪集相等的判别（$aH=bH\iff a^{-1}b\in H$）。
    5. $\varphi$ 是满射：轨道中每个点都形如 $h.x=\varphi(hG_x)$。
        - 【依据】轨道的定义。
    6. <a id="g-28-6"></a>$\varphi(g.hG_x)=\varphi(ghG_x)=(gh).x=g.(h.x)=g.\varphi(hG_x)$。
        - 【依据】左乘作用的定义（[F-08(iii)](../foundations.md#f-08)）；作用公理。
    7. $\lvert G.x\rvert=\lvert G/G_x\rvert=[G:G_x]$。
        - 【依据】第 4、5 步（双射）；指数的定义。

    **(3)**

    8. $g$ 在轨道 $G.x$ 上作用平凡 $\iff$ 对一切 $h$ 有 $g\in G_{h.x}\iff g\in\bigcap_hhG_xh^{-1}=\operatorname{core}_G(G_x)$。
        - 【依据】稳定化子的定义；第 2 步。
    9. <a id="g-28-9"></a>轨道 $G.x$ 在 $G$ 作用下封闭，所以 $G$ 作用于 $G.x$，得到同态 $G\to\operatorname{Sym}(G.x)$，其核为 $\operatorname{core}_G(G_x)$；于是 $\operatorname{core}_G(G_x)\trianglelefteq G$，且（取 $h=e$）$\operatorname{core}_G(G_x)\subseteq G_x$。
        - 【依据】作用公理（$g.(h.x)=(gh).x\in G.x$）；[F-08(i)](../foundations.md#f-08)（作用给出到对称群的同态）；同态的核是正规子群；第 8 步。
    10. 若 $M\trianglelefteq G$ 且 $M\subseteq G_x$，则对一切 $h$ 有 $M=hMh^{-1}\subseteq hG_xh^{-1}$，所以 $M\subseteq\operatorname{core}_G(G_x)$。
        - 【依据】正规子群的定义；交集的定义。
    11. $g$ 在 $X$ 上作用平凡 $\iff$ 对一切 $x$ 有 $g.x=x\iff g\in\bigcap_xG_x$。
        - 【依据】核的定义；稳定化子的定义。

    **标准三例**

    12. <a id="g-28-12"></a>共轭作用于元素：轨道为 $\operatorname{cl}(a)$，稳定化子为 $C_G(a)$。
        - 【依据】[F-22](../foundations.md#f-22)。
    13. <a id="g-28-13"></a>共轭作用于子群：稳定化子为 $N_G(H)$，轨道为 $\{gHg^{-1}:g\in G\}$，所以 $H$ 的共轭子群共有 $[G:N_G(H)]$ 个。
        - 【依据】[F-09(iii)](../foundations.md#f-09)（共轭是 $G$ 在全体子群上的作用，$\operatorname{Stab}(H)=N_G(H)$）；第 7 步。
    14. <a id="g-28-14"></a>左乘作用于 $G/H$：$aH=a.H$，所以作用传递；$\operatorname{Stab}(H)=\{g:gH=H\}=H$，由第 2 步 $\operatorname{Stab}(aH)=aHa^{-1}$；由第 8 步，核为 $\bigcap_aaHa^{-1}=\operatorname{core}_G(H)$。
        - 【依据】[F-08(iii)](../foundations.md#f-08)（作用定义良好）；陪集相等的判别（$gH=H\iff g\in H$）；第 2、8 步。

- **隐藏胶水与易错点：**
  - ① (1) 只对同一轨道上的点成立。不同轨道上的点，即使轨道一样长，稳定化子也可能不共轭（见反例）。
  - ② 稳定化子彼此共轭，但一般不相等：$S_3$ 作用于 $\{1,2,3\}$ 时，三个稳定化子 $\langle(23)\rangle$、$\langle(13)\rangle$、$\langle(12)\rangle$ 互不相同。所以轨道上作用的核要取全体共轭的交，而不是单独一个 $G_x$。
  - ③ (2) 中的双射对无限群、无限指数同样成立；"$\lvert G.x\rvert$ 整除 $\lvert G\rvert$"才需要 $G$ 有限。
  - ④ 左乘作用于 $G/H$ 时，$\operatorname{Stab}(aH)=aHa^{-1}$，不是 $H$。只有 $H$ 正规时，所有稳定化子才都等于 $H$，作用的核也才等于 $H$。
- **条件边界与典型反例：**
  - 删"同一轨道"→ $V_4=\{e,a,b,ab\}$ 作用于 $V_4/\langle a\rangle\sqcup V_4/\langle b\rangle$：两条轨道都长 2，稳定化子分别为 $\langle a\rangle$ 与 $\langle b\rangle$；交换群中共轭的子群必相等，所以二者不共轭。
- **来源溯源：** [题 (2)](hw04-stepwise.md#p-2)[(3)](hw04-stepwise.md#p-3)[(4)](hw04-stepwise.md#p-4)[(5)](hw04-stepwise.md#p-5)。

### <a id="g-29"></a>[ADD] G-29 [计数与同余] Burnside 引理（轨道计数）
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-29)

<details><summary>被引用于 14 处</summary>

**索引**：[G-30 条目](../lemma-library.md#g-30) · [反例池](../lemma-library.md#pool)

**hw04 Diff**：[拆解表 (S3)](#tbl-s3) · [G-30 卡 第 12 步](#g-30-12) · [反例池补丁](#patch-pool) · [附录 (S3)](#app-s3)

**hw04 逐步**：[(S3)](hw04-stepwise.md#p-s3)

**hw05 Diff**：[拆解表 (S6)](hw05-diff.md#tbl-s6) · [G-29 补丁](hw05-diff.md#patch-g-29) · [G-29 补丁 第 1 步](hw05-diff.md#patch-g-29-1) · [反例池补丁](hw05-diff.md#patch-pool) · [附录 (S6)](hw05-diff.md#app-s6)

**hw05 逐步**：[(S6) 第 1 步](hw05-stepwise.md#p-s6-1) · [(S6)](hw05-stepwise.md#p-s6)

</details>
<!-- gen:end -->

- **精确命题：** 有限群 $G$ 作用于有限集 $X$，记 $X^g=\{x\in X:g.x=x\}$。则
  $$\#\{\text{轨道}\}=\frac1{\lvert G\rvert}\sum_{g\in G}\lvert X^g\rvert.$$
  推论：
  1. 有限群 $G$ 的共轭类个数 $k(G)=\dfrac1{\lvert G\rvert}\sum_{g\in G}\lvert C_G(g)\rvert=\dfrac{\#\{(x,y)\in G\times G:xy=yx\}}{\lvert G\rvert}$。
  2. 作用传递 $\iff\sum_g\lvert X^g\rvert=\lvert G\rvert$（平均每个元素恰有一个不动点）。

  例：用两种颜色给正方形四个顶点着色，在旋转群 $C_4$ 下本质不同的着色有 $(16+2+4+2)/4=6$ 种。
- **考场触发信号：** "本质不同的着色、项链、等价类有多少个"；数共轭类个数；平均不动点数；需要把 $\sum\lvert X^g\rvert$ 和轨道数联系起来。
- **一句话复现锚点：** 对集合 $F=\{(g,x):g.x=x\}$ 双重计数：按 $g$ 分组得 $\sum_g\lvert X^g\rvert$；按 $x$ 分组得 $\sum_x\lvert G_x\rvert=\sum_x\lvert G\rvert/\lvert G.x\rvert$，而同一条轨道 $O$ 上的点合起来贡献 $\lvert O\rvert\cdot\lvert G\rvert/\lvert O\rvert=\lvert G\rvert$。

- **详细证明：**

    **主命题**

    1. 令 $F=\{(g,x)\in G\times X:g.x=x\}$，则 $\lvert F\rvert=\sum_{g\in G}\lvert X^g\rvert$。
        - 【依据】按第一个坐标分组计数；$X^g$ 的定义。
    2. 又 $\lvert F\rvert=\sum_{x\in X}\lvert G_x\rvert$。
        - 【依据】按第二个坐标分组计数；稳定化子的定义。
    3. 对每个 $x$，$\lvert G_x\rvert=\lvert G\rvert/\lvert G.x\rvert$。
        - 【依据】轨道-稳定化子定理（$\lvert G.x\rvert=[G:G_x]$）；Lagrange。
    4. 设轨道为 $O_1,\dots,O_r$。对每个 $i$：$\sum_{x\in O_i}\lvert G\rvert/\lvert O_i\rvert=\lvert G\rvert$。
        - 【依据】第 3 步；同一轨道上各点的轨道都是 $O_i$。
    5. $\lvert F\rvert=r\lvert G\rvert$，所以 $r=\frac1{\lvert G\rvert}\sum_g\lvert X^g\rvert$。
        - 【依据】轨道划分；第 1、2、4 步。

    **推论 1**

    6. <a id="g-29-6"></a>让 $G$ 以共轭作用于 $X=G$。轨道就是共轭类，所以 $r=k(G)$；$X^g=\{x:gxg^{-1}=x\}=C_G(g)$。
        - 【依据】[F-22](../foundations.md#f-22)（共轭作用的轨道是共轭类）；中心化子的定义（$gxg^{-1}=x\iff gx=xg$）。
    7. $\sum_g\lvert C_G(g)\rvert=\#\{(g,x):gx=xg\}$，代入第 5 步即得公式。
        - 【依据】按第一个坐标分组计数；第 5、6 步。

    **推论 2**

    8. 作用传递 $\iff r=1\iff\sum_g\lvert X^g\rvert=\lvert G\rvert$。
        - 【依据】传递的定义（只有一条轨道）；第 5 步。

    **例**

    9. 记 $\rho$ 为转 $90^\circ$，$C_4=\{e,\rho,\rho^2,\rho^3\}$ 作用于 $2^4=16$ 种着色。顶点集上 $\rho,\rho^3$ 是 4-轮换，$\rho^2$ 是两个 2-轮换之积。一种着色被 $g$ 固定，当且仅当它在 $g$ 的每个轮换上取同一种颜色，所以 $\lvert X^g\rvert=2^{(g\text{ 的轮换个数})}$：$\lvert X^e\rvert=16$，$\lvert X^\rho\rvert=\lvert X^{\rho^3}\rvert=2$，$\lvert X^{\rho^2}\rvert=4$。轨道数为 $(16+2+4+2)/4=6$。
        - 【依据】$g$ 作用于着色的定义（$(g.c)(v)=c(g^{-1}v)$）；一个轮换上的颜色被 $g$ 循环移动，所以不动的充要条件是这个轮换上颜色全相同；第 5 步；直接计算。

- **隐藏胶水与易错点：**
  - ① 求和要跑遍 $G$ 的全部元素（包括单位元），而不是只跑生成元或共轭类代表。若按共轭类求和，每一项要乘以类长（同一类中各元素的不动点个数相同，因为 $X^{hgh^{-1}}=h.X^g$）。
  - ② 置换 $g$ 作用于着色时，不动的着色个数为（颜色数）的"$g$ 的轮换个数"次方，轮换个数要计入 1-轮换。
  - ③ $G$ 与 $X$ 都必须有限，否则平均值没有意义。
  - ④ 推论 1 中，$C_G(g)$ 是作为 $g$ 的不动点集 $X^g\subseteq X=G$ 出现的；它又恰好是 $g$ 的稳定化子。两个角色在共轭作用中重合，双重计数时不要把方向弄混。
- **条件边界与典型反例：**
  - 用单个元素的不动点个数代替平均值 → $S_3$ 作用于 $\{1,2,3\}$：只有 1 条轨道，每个对换恰有 1 个不动点（恰好等于轨道数），但 $\lvert X^e\rvert=3$，3-轮换没有不动点；所以单个元素的不动点数未必等于轨道数，只有平均值 $(3+3\cdot1+2\cdot0)/6=1$ 一定等于轨道数。
- **来源溯源：** [补充题 S3](hw04-stepwise.md#p-s3)。

### <a id="g-30"></a>[ADD] G-30 [群作用] 真子群的共轭不覆盖全群；Jordan 定理
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-30)

<details><summary>被引用于 26 处</summary>

**索引**：[G-53 条目](../lemma-library.md#g-53) · [反例池](../lemma-library.md#pool)

**hw04 Diff**：[拆解表 (3)](#tbl-3) · [拆解表 (S4)](#tbl-s4) · [反例池补丁](#patch-pool) · [SKIP](#skip) · [附录 (S4)](#app-s4)

**hw04 逐步**：[(S4)](hw04-stepwise.md#p-s4)

**hw02 Diff**：[拆解表 (S4)](hw02-diff.md#tbl-s4) · [G-30 补丁](hw02-diff.md#patch-g-30) · [反例池补丁](hw02-diff.md#patch-pool) · [专题 C](hw02-diff.md#topic-c) · [附录 (S4)](hw02-diff.md#app-s4)

**hw02 逐步**：[(S4)](hw02-stepwise.md#p-s4)

**hw07 Diff**：[拆解表 (4)](hw07-diff.md#tbl-4) · [G-53 卡](hw07-diff.md#g-53) · [G-30 补丁 第 1 步](hw07-diff.md#patch-g-30-1) · [G-30 补丁 第 2 步](hw07-diff.md#patch-g-30-2) · [反例池补丁](hw07-diff.md#patch-pool) · [专题 O](hw07-diff.md#topic-o) · [附录 (4)](hw07-diff.md#app-4)

**hw07 逐步**：[(4) 第 7 步](hw07-stepwise.md#p-4-7) · [(4)](hw07-stepwise.md#p-4)

**hw01 Diff**：[SKIP](hw01-diff.md#skip) · [专题 Y](hw01-diff.md#topic-y)

**hw01 逐步**：[(8)](hw01-stepwise.md#p-8)

</details>
<!-- gen:end -->

- **精确命题：**
  - (a) 设 $H$ 是群 $G$ 的真子群，且 $[G:H]=n$ 有限（于是 $n\ge2$）。则 $\bigcup_{g\in G}gHg^{-1}\neq G$。等价说法：若指数有限的子群 $H$ 与 $G$ 的每个共轭类都相交，则 $H=G$。
  - (b)（Jordan）有限群 $G$ 传递地作用于 $X$，$\lvert X\rvert\ge2$ ⇒ 存在 $g\in G$ 在 $X$ 上没有不动点。
  - (c) 若有限群 $G$ 的所有极大子群彼此共轭，则 $G$ 是循环群。

  附：$H$ 的共轭子群共有 $[G:N_G(H)]$ 个，不超过 $[G:H]$（[G-28](#g-28)）。
- **考场触发信号：** "证明存在 $g$ 不与 $H$ 的任何元素共轭"；"$H$ 与每个共轭类都相交，证明 $H=G$"；"传递置换群中存在没有不动点的元素"；"极大子群都共轭"或"只有一个极大子群的共轭类"。
- **一句话复现锚点：** 有限情形直接计数：共轭至多 $n$ 个，每个都有 $\lvert H\rvert$ 个元素，且都含 $e$，所以并集至多有 $n(\lvert H\rvert-1)+1=\lvert G\rvert-n+1<\lvert G\rvert$ 个元素。一般情形先商掉 $K=\operatorname{core}_G(H)$（$G/K$ 有限，见 [G-28](#g-28)），化归到有限群。Jordan：$g$ 有不动点 $\iff g$ 落在某个 $G_y=hG_xh^{-1}$ 中。(c)：若 $G$ 不循环，每个 $\langle g\rangle$ 都是真子群，含于某个极大子群，即含于 $M$ 的某个共轭中，于是 $M$ 的共轭覆盖了 $G$。

- **详细证明：**

    **(a) 有限情形**（$G$ 有限）

    1. <a id="g-30-1"></a>$H$ 的共轭子群共有 $[G:N_G(H)]$ 个，且 $[G:N_G(H)]=[G:H]/[N_G(H):H]\le n$。
        - 【依据】[G-28(2)](#g-28)（共轭作用于子群，轨道长为 $[G:N_G(H)]$）；[F-09](../foundations.md#f-09)（$H\le N_G(H)$）；Lagrange。
    2. <a id="g-30-2"></a>每个共轭 $gHg^{-1}$ 都有 $\lvert H\rvert$ 个元素，且都含 $e$。
        - 【依据】[F-02](../foundations.md#f-02)（共轭保持子群的阶）；子群含单位元。
    3. $\left\lvert\bigcup_ggHg^{-1}\right\rvert\le1+n(\lvert H\rvert-1)=\lvert G\rvert-n+1<\lvert G\rvert$。
        - 【依据】第 1、2 步（各共轭除去公共的 $e$ 后至多 $\lvert H\rvert-1$ 个元素）；Lagrange（$\lvert G\rvert=n\lvert H\rvert$）；$n\ge2$。

    **(a) 一般情形**（$[G:H]=n$ 有限）

    4. <a id="g-30-4"></a>令 $K=\operatorname{core}_G(H)$，则 $K\trianglelefteq G$，$K\le H$，且 $G/K$ 同构于 $\operatorname{Sym}(G/H)$ 的子群，因而有限。
        - 【依据】[G-28(3)](#g-28)（左乘作用于 $G/H$ 的核为 $\operatorname{core}_G(H)$）；[F-08(i)](../foundations.md#f-08)（作用给出同态 $G\to\operatorname{Sym}(G/H)$）；第一同构定理；$\lvert\operatorname{Sym}(G/H)\rvert=n!$。
    5. $H/K$ 是 $G/K$ 的真子群。
        - 【依据】若 $H/K=G/K$，则对任意 $g$ 有 $gK=hK$（某个 $h\in H$），于是 $g\in hK\subseteq H$，$H=G$，矛盾。
    6. 由有限情形，存在 $gK\in G/K$ 不属于任何 $(xK)(H/K)(xK)^{-1}=(xHx^{-1})/K$。
        - 【依据】第 1–3 步，用于有限群 $G/K$ 及其真子群 $H/K$；商群运算。
    7. 这个 $g$ 不属于任何 $xHx^{-1}$。
        - 【依据】若 $g\in xHx^{-1}$，由于 $K=xKx^{-1}\le xHx^{-1}$（$K$ 正规且 $K\le H$），有 $gK\in(xHx^{-1})/K$，与第 6 步矛盾。
    8. 等价说法：若 $H$ 与每个共轭类都相交，则对每个 $g$ 有 $x$ 使 $xgx^{-1}\in H$，即 $g\in x^{-1}Hx$，所以 $\bigcup_xxHx^{-1}=G$；由第 1–7 步，$H$ 不能是指数有限的真子群，所以 $H=G$。
        - 【依据】共轭类的定义；第 1–7 步。

    **(b) Jordan**

    9. <a id="g-30-9"></a>固定 $x\in X$，则 $[G:G_x]=\lvert X\rvert\ge2$，所以 $G_x$ 是真子群。
        - 【依据】[G-28(2)](#g-28)（传递时 $\lvert X\rvert=\lvert G.x\rvert=[G:G_x]$）。
    10. <a id="g-30-10"></a>$g$ 有不动点 $y$ $\iff g\in G_y$；而 $y=h.x$（某个 $h$），$G_y=hG_xh^{-1}$。所以 $g$ 有不动点 $\iff g\in\bigcup_hhG_xh^{-1}$。
        - 【依据】作用传递；[G-28(1)](#g-28)。
    11. 由 (a)，存在 $g\notin\bigcup_hhG_xh^{-1}$，这个 $g$ 在 $X$ 上没有不动点。
        - 【依据】第 1–3 步；第 9、10 步。

    **(b) 另证（Burnside）**

    12. <a id="g-30-12"></a>$\sum_g\lvert X^g\rvert=\lvert G\rvert$；而 $\lvert X^e\rvert=\lvert X\rvert\ge2$。若每个 $g$ 都至少有一个不动点，则 $\sum_g\lvert X^g\rvert\ge\lvert X\rvert+(\lvert G\rvert-1)>\lvert G\rvert$，矛盾。
        - 【依据】[G-29](#g-29) 推论 2（作用传递 $\iff\sum_g\lvert X^g\rvert=\lvert G\rvert$）。

    **(c)**

    13. 设 $G$ 有限，所有极大子群彼此共轭，但 $G$ 不循环。则 $G\neq\{e\}$，所以 $G$ 有真子群（例如 $\{e\}$）；取阶最大的真子群 $M$，它是极大子群。
        - 【依据】平凡群是循环群；$G$ 有限，真子群的阶有最大值；极大子群的定义（不存在严格介于 $M$ 与 $G$ 之间的子群）。
    14. 对任意 $g\in G$，$\langle g\rangle\neq G$，取包含 $\langle g\rangle$ 的真子群中阶最大的一个 $M'$，它是极大子群，于是 $M'=xMx^{-1}$（某个 $x$），$g\in xMx^{-1}$。
        - 【依据】$G$ 不循环；第 13 步的同样论证；题设（极大子群彼此共轭）。
    15. 所以 $\bigcup_xxMx^{-1}=G$，与 (a) 矛盾（$M$ 是真子群，$G$ 有限）。故 $G$ 循环。
        - 【依据】第 14 步；第 1–3 步。

- **隐藏胶水与易错点：**
  - ① 计数的关键是所有共轭都含 $e$，要扣掉重复计算的 $n-1$ 个单位元。只用 $n\lvert H\rvert=\lvert G\rvert$ 得不到严格不等式。
  - ② 共轭子群的个数是 $[G:N_G(H)]$，不是 $[G:H]$；这里只需要"$\le[G:H]$"这个上界。
  - ③ 无限群只要求指数有限。化归时要说明两点：core 的指数有限（因为 $G/K$ 嵌入 $S_n$）；$K\le xHx^{-1}$（所以 $g\in xHx^{-1}$ 能推到商群里）。
  - ④ Jordan 定理只断言"存在"没有不动点的元素，不说是哪一个；去掉"传递"后可以不成立。
- **条件边界与典型反例：**
  - (a) 删"指数有限"→ $GL_2(\mathbb C)$ 中的上三角矩阵子群 $B$（真子群，指数无限）：每个复矩阵都相似于上三角矩阵，所以 $\bigcup_ggBg^{-1}=GL_2(\mathbb C)$。
  - (b) 删"传递"→ $S_2$ 作用于 $\{1,2,3\}$（固定 3）：每个元素都固定 3。
  - (b) 删"$\lvert X\rvert\ge2$"→ $\lvert X\rvert=1$ 时每个元素都有不动点。
  - (c) 删"有限"→ 有理数加法群 $\mathbb Q$ 没有极大子群，条件空真，但 $\mathbb Q$ 不循环。
- **来源溯源：** [补充题 S4](hw04-stepwise.md#p-s4)；[题 (3)](hw04-stepwise.md#p-3)（共轭子群的个数）。

---

## 2. PATCH

### <a id="patch-pool"></a>[PATCH] 常驻反例池
- $S_4$：类长 $1,6,3,8,6$；正规子群恰为 $\{e\},V_4,A_4,S_4$（[G-25](#g-25)、[G-27](#g-27)）。
- $A_4$：类长 $1,3,4,4$，3-轮换在 $A_4$ 中分裂为以 $(123)$、$(132)$ 为代表的两类（[G-26](#g-26)）；$A_4\trianglerighteq V_4$ 是指数 3 的正规子群，$(12)(34)$ 的 $A_4$-类在 $V_4$ 中分裂成 3 个类（[G-26](#g-26) 删"指数 2"）。既有用途：$A_4$ 没有 6 阶子群，现在由 [G-27](#g-27) 推论 3 给出证明。
- $A_5$：类长 $1,15,20,12,12$，是单群（[G-27](#g-27)）。3-轮换的型 $(3,1,1)$ 含两个 1-轮换，所以不分裂（[G-26](#g-26) 易错点①）。
- $S_5$：$e$、$(2,2,1)$ 型、5-轮换三类之并有 40 个元素，$40\mid120$，但不是子群（[G-27](#g-27)）。
- $D_n$（$n\ge3$）的共轭类与中心（证明见 `hw04-stepwise.md` 的 S5）：
  - $n$ 奇：$\{e\}$；$\{r^{\pm i}\}$（$1\le i\le(n-1)/2$）；全部 $n$ 个反射构成一类。共 $(n+3)/2$ 类，$Z(D_n)=\{e\}$。
  - $n$ 偶：$\{e\}$；$\{r^{n/2}\}$；$\{r^{\pm i}\}$（$1\le i<n/2$）；$\{r^{2i}s\}$ 与 $\{r^{2i+1}s\}$ 各 $n/2$ 个元素。共 $(n+6)/2$ 类，$Z(D_n)=\{e,r^{n/2}\}$。
  - 特例 $D_4$：类为 $\{e\},\{r^2\},\{r,r^3\},\{s,r^2s\},\{rs,r^3s\}$。
- $V_4$ 作用于 $V_4/\langle a\rangle\sqcup V_4/\langle b\rangle$：两条轨道一样长，但稳定化子不共轭（[G-28](#g-28)）。
- $S_3$ 作用于 $\{1,2,3\}$：三个稳定化子互不相同，但彼此共轭（[G-28](#g-28)）；对换各有 1 个不动点（恰好等于轨道数 1），但 $e$ 有 3 个、3-轮换没有不动点，所以单个元素的不动点数未必等于轨道数，平均值一定等于（[G-29](#g-29)）。
- $GL_2(\mathbb C)\supset B$（上三角矩阵）：指数无限的真子群，其共轭覆盖全群（[G-30](#g-30)）。
- $\mathbb Q$（加法群）：没有极大子群，也不循环（[G-30(c)](#g-30) 删"有限"）。

---

## <a id="skip"></a>3. SKIP

- (2)：作用公理的直接验证；轨道与稳定化子的描述作为基础事实记入 [F-22](../foundations.md#f-22)。没有独立的胶水。
- (3)：[F-09](../foundations.md#f-09) 已经覆盖（共轭是作用；$\operatorname{Stab}(H)=N_G(H)$；$H\trianglelefteq G\iff N_G(H)=G$）。共轭子群个数为 $[G:N_G(H)]$ 这一点并入 [G-28](#g-28) 的标准三例和 [G-30](#g-30) 第 1 步。

---

## <a id="appendix"></a>附录：10 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw04-stepwise.md`，其中引用的基础事实见 `foundations.md`。

<a id="app-1"></a>**(1)** **$S_4$。** 由 [G-25](#g-25)，两个置换在 $S_4$ 中共轭当且仅当轮换型相同；按轮换型分为 5 类，类长由 $4!/\prod k^{m_k}m_k!$ 给出：
- $\{e\}$；
- 对换 $\{(12),(13),(14),(23),(24),(34)\}$，共 $24/(2\cdot2!)=6$ 个；
- 双对换 $\{(12)(34),(13)(24),(14)(23)\}$，共 $24/(2^2\cdot2!)=3$ 个；
- 3-轮换 $\{(123),(132),(124),(142),(134),(143),(234),(243)\}$，共 $24/3=8$ 个；
- 4-轮换 $\{(1234),(1243),(1324),(1342),(1423),(1432)\}$，共 $24/4=6$ 个。

合计 $1+6+3+8+6=24$。

**$A_4$。** $A_4$ 由 $e$、3 个双对换、8 个 3-轮换组成。$A_4$ 在 $S_4$ 中指数为 2，用 [G-26](#g-26)：
- 双对换 $x=(12)(34)$ 与奇置换 $(12)$ 交换，所以 $C_{S_4}(x)\not\le A_4$，它的 $S_4$-类不分裂，3 个双对换在 $A_4$ 中仍是一类。
- 3-轮换 $(123)$ 的型 $(3,1)$ 由两两不同的奇数组成，所以 $C_{S_4}((123))\le A_4$，8 个 3-轮换分裂成两个 4 元类。用 $V_4$ 中的元素共轭可以具体求出这两类：$(12)(34)$、$(13)(24)$、$(14)(23)$ 分别把 $(123)$ 共轭成 $(142)$、$(134)$、$(243)$；对 $(132)$ 则分别得到 $(124)$、$(143)$、$(234)$。

所以 $A_4$ 的共轭类为：
- $\{e\}$；
- $\{(12)(34),(13)(24),(14)(23)\}$；
- $\{(123),(142),(134),(243)\}$；
- $\{(132),(124),(143),(234)\}$。

合计 $1+3+4+4=12$。∎（[G-25](#g-25)、[G-26](#g-26)）

<a id="app-2"></a>**(2)** $e.a=eae^{-1}=a$，$(gh).a=gh\,a\,h^{-1}g^{-1}=g.(h.a)$，所以这是作用。$a$ 的轨道是 $\{gag^{-1}:g\in G\}$，即 $a$ 的共轭类 $\operatorname{cl}(a)$；稳定化子是 $\{g:gag^{-1}=a\}=\{g:ga=ag\}=C_G(a)$。$G$ 有限时 $\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$；$\operatorname{cl}(a)=\{a\}\iff a\in Z(G)$。∎（[F-22](../foundations.md#f-22)）

<a id="app-3"></a>**(3)** 子群的共轭仍是子群，且 $e.H=H$，$(gk).H=g(kHk^{-1})g^{-1}=g.(k.H)$，所以这是作用。$H$ 的轨道是 $\{gHg^{-1}:g\in G\}$，即 $H$ 的全体共轭子群，共 $[G:N_G(H)]$ 个；稳定化子是 $\{g:gHg^{-1}=H\}=N_G(H)$。$A\trianglelefteq G\iff$ 对一切 $g$ 有 $gAg^{-1}=A\iff A$ 的稳定化子 $N_G(A)=G$。∎（[F-09](../foundations.md#f-09)、[G-28](#g-28)）

<a id="app-4"></a>**(4)** 若 $aH=bH$，则 $a^{-1}b\in H$，而 $(ga)^{-1}(gb)=a^{-1}b\in H$，所以 $gaH=gbH$，作用定义良好。$e.aH=aH$，$(gh).aH=ghaH=g.(h.aH)$，满足作用公理。对任意 $aH$ 有 $aH=a.H$，所以只有一条轨道，即 $G/H$ 本身（作用传递）。$g.aH=aH\iff gaH=aH\iff a^{-1}ga\in H\iff g\in aHa^{-1}$，所以 $\operatorname{Stab}(aH)=aHa^{-1}$。∎（[G-28](#g-28)）

<a id="app-5"></a>**(5)** $h\in G_y\iff h.(g.x)=g.x\iff g^{-1}.(h.(g.x))=x\iff(g^{-1}hg).x=x\iff g^{-1}hg\in G_x\iff h\in gG_xg^{-1}$。所以 $G_y=gG_xg^{-1}$。∎（[G-28](#g-28)）

<a id="app-s1"></a>**(S1)** $S_5$ 中的偶置换类型为 $1^5$、$(2,2,1)$、$(3,1,1)$、$(5)$，类长分别为 $1$、$5!/(2^2\cdot2!)=15$、$5!/(3\cdot2!)=20$、$5!/5=24$（[G-25](#g-25)）。用 [G-26](#g-26) 的判据：
- $(2,2,1)$ 含偶数长度，不分裂；
- $(3,1,1)$ 含两个 1-轮换，不分裂（$(45)$ 是与 $(123)$ 交换的奇置换）；
- $(5)$ 是单个奇数，分裂成以 $(12345)$ 与 $(21345)=(12)(12345)(12)^{-1}$ 为代表的两个 12 元类。

所以 $A_5$ 有 5 个共轭类，长度为 $1,15,20,12,12$。若 $N\trianglelefteq A_5$，则 $N$ 是含 $\{e\}$ 的若干类之并，$\lvert N\rvert\in\{1,13,16,21,25,28,33,36,40,45,48,60\}$，又 $\lvert N\rvert\mid60$，所以 $\lvert N\rvert\in\{1,60\}$。故 $A_5$ 是单群。∎（[G-25](#g-25)、[G-26](#g-26)、[G-27](#g-27)）

<a id="app-s2"></a>**(S2)** $S_4$ 的类长为 $1,6,3,8,6$。正规子群是含 $\{e\}$ 的类之并，阶整除 24。在 $1+$部分和 $\{1,4,7,9,10,12,13,15,16,18,21,24\}$ 中，整除 24 的只有 $1,4,12,24$：
- 4 只能是 $1+3$，对应 $V_4=\{e,(12)(34),(13)(24),(14)(23)\}$，它对乘法封闭，是子群；
- 12 只能是 $1+3+8$，对应全体偶置换 $A_4$，是子群。

所以 $S_4$ 的正规子群恰为 $\{e\},V_4,A_4,S_4$。

若 $K\le A_4$ 且 $\lvert K\rvert=6$，则 $[A_4:K]=2$，$K\trianglelefteq A_4$，从而 $6=1+$（$\{3,4,4\}$ 的某个子集和）。但子集和只能是 $0,3,4,7,8,11$，矛盾。所以 $A_4$ 没有 6 阶子群。∎（[G-27](#g-27)）

<a id="app-s3"></a>**(S3)** 对 $F=\{(g,x):g.x=x\}$ 双重计数：$\lvert F\rvert=\sum_g\lvert X^g\rvert=\sum_x\lvert G_x\rvert=\sum_x\lvert G\rvert/\lvert G.x\rvert$。在每条轨道 $O$ 上 $\sum_{x\in O}1/\lvert O\rvert=1$，所以 $\lvert F\rvert=\lvert G\rvert\cdot(\text{轨道数})$。

取共轭作用：轨道是共轭类，$X^g=C_G(g)$，所以 $k(G)=\frac1{\lvert G\rvert}\sum_g\lvert C_G(g)\rvert=\#\{(x,y):xy=yx\}/\lvert G\rvert$。

正方形着色：旋转群 $C_4=\{e,\rho,\rho^2,\rho^3\}$ 中，$\rho^{\pm1}$ 在顶点上是 4-轮换，$\rho^2$ 是两个对换之积，不动的着色数分别为 $16,2,4,2$。所以轨道数为 $24/4=6$。∎（[G-29](#g-29)）

<a id="app-s4"></a>**(S4)** 设 $\lvert G\rvert=n\lvert H\rvert$，$n=[G:H]\ge2$。$H$ 的共轭子群共 $[G:N_G(H)]\le n$ 个，每个都含 $e$，所以 $\lvert\bigcup gHg^{-1}\rvert\le1+n(\lvert H\rvert-1)=\lvert G\rvert-n+1<\lvert G\rvert$。

(a) 固定 $x\in X$，则 $G_x$ 是真子群（$[G:G_x]=\lvert X\rvert\ge2$），且 $g$ 有不动点 $\iff g$ 属于某个 $G_{h.x}=hG_xh^{-1}$。取 $g\notin\bigcup hG_xh^{-1}$ 即可。

(b) 若 $G$ 不循环，则每个 $\langle g\rangle$ 都是真子群，含于某个极大子群，而所有极大子群都是某个 $M$ 的共轭，于是 $G=\bigcup xMx^{-1}$，与上面的结论矛盾。∎（[G-30](#g-30)）

<a id="app-s5"></a>**(S5)** 由 [F-24](../foundations.md#f-24)：$r^j r^i r^{-j}=r^i$，$(r^js)r^i(r^js)^{-1}=r^{-i}$，所以 $\operatorname{cl}(r^i)=\{r^i,r^{-i}\}$。它只有一个元素 $\iff r^{2i}=e\iff n\mid2i$，即 $i\equiv0$，或 $n$ 为偶数且 $i\equiv n/2\pmod n$。

又 $r^j(r^is)r^{-j}=r^{i+2j}s$，$(r^js)(r^is)(r^js)^{-1}=r^{2j-i}s$，所以 $\operatorname{cl}(r^is)=\{r^ms:m\equiv i+2j\text{ 或 }m\equiv2j-i\pmod n,\ j\in\mathbb Z\}$：
- $n$ 奇：$2$ 在模 $n$ 下可逆，$i+2j$ 取遍全部剩余类，所以全部 $n$ 个反射构成一类。
- $n$ 偶：$i+2j$ 与 $2j-i$ 都恰好取遍与 $i$ 同奇偶的剩余类，所以反射分成 $\{r^{2k}s\}$、$\{r^{2k+1}s\}$ 两类，各 $n/2$ 个元素。

中心是单元素类之并：$n$ 奇时 $Z(D_n)=\{e\}$；$n$ 偶时 $Z(D_n)=\{e,r^{n/2}\}$（反射所在的类至少有 $n/2\ge2$ 个元素）。类的个数：$n$ 奇时 $1+\frac{n-1}2+1=\frac{n+3}2$，$n$ 偶时 $2+\frac{n-2}2+2=\frac{n+6}2$。∎（反例池补丁）
