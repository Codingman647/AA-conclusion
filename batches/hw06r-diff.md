# 第六、七次作业之间的参考题 · 中层引理 Diff（对 v0.9：G-01~G-64）

> 输入：第六次作业（10-29）与第七次作业（11-19）之间的一次作业。这次作业没有硬性要求提交，只给了 2 道参考题（有限 Abel 群，即有限交换群），只有题目、没有解答，所以先给出严谨证明（见附录）再提取。题单没有写日期，按内容（接在 Sylow 定理与直积之后、环论之前）排在第六次作业之后，批次记为 hw06r（r 表示参考题）。另补经典题 6 道（S1~S6，题面见下，按专题分组）。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×3（G-65~G-67，新开【有限交换群】一节）｜PATCH ×3（G-12、G-61、常驻反例池）｜SKIP 0 项｜专题 2 个（Z、AA，见 §4）。
> 每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。本批不新增 F-xx；`foundations.md` §0 的具名定理增加"有限交换群基本定理（初等因子形式）"，初等数论补充 $v_p(m)$ 与分拆数。其余 G-xx 的证明见各卡片所在的批次。
> 编号说明：本批在第一次作业（v0.9）之后并入，记为 v0.10，卡片为 G-65~G-67；专题字母接第一次作业的 T~Y，用 Z、AA（`conventions.md` D.3、E.4 已相应修订）。

## <a id="supplement"></a>补充题（经典题，非作业原题）

按专题分组：每组先列出属于该专题的原题，再写出补充题的完整题面。本批专题为 Z、AA，接第一次作业的 T~Y。

- **专题 Z　有限交换群的分类与同构判定**（原题：[题 (1)](hw06r-stepwise.md#p-1)）
  - **(S1)** (a) 设 $p$ 是素数，写出 $p^4$ 阶交换群的全部同构类。(b) 求 $2^5\cdot3^4\cdot7$ 阶交换群的同构类个数。(c) 证明：正整数 $n$ 满足"每个 $n$ 阶交换群都是循环群"，当且仅当 $n$ 没有平方因子（即不存在素数 $p$ 使 $p^2\mid n$）。
  - **(S2)** 判断下列各对群是否同构，并说明理由：(a) $\mathbb Z_6\times\mathbb Z_{20}$ 与 $\mathbb Z_{12}\times\mathbb Z_{10}$；(b) $\mathbb Z_6\times\mathbb Z_{12}$ 与 $\mathbb Z_2\times\mathbb Z_{36}$；(c) $\mathbb Z_4\times\mathbb Z_{18}$ 与 $\mathbb Z_2\times\mathbb Z_{36}$。
  - **(S6)** 确定乘法群 $U(\mathbb Z_9)$、$U(\mathbb Z_8)$、$U(\mathbb Z_{15})$ 的同构类型（写成初等因子形式）。
- **专题 AA　有限交换群的子群与循环性**（原题：[题 (2)](hw06r-stepwise.md#p-2)）
  - **(S3)** 设 $G$ 是有限交换群。证明以下三条等价：(i) $G$ 是循环群；(ii) 对每个素数 $p$，方程 $x^p=e$ 在 $G$ 中至多有 $p$ 个解；(iii) 对每个素数 $p$，$G$ 至多有一个 $p$ 阶子群。并举例说明 (iii) ⇒ (i) 对非交换群不成立。
  - **(S4)** 设 $F$ 是域，$G$ 是乘法群 $F^*=F\setminus\{0\}$ 的有限子群。证明 $G$ 是循环群；特别地，$p$ 为素数时 $U(\mathbb Z_p)$ 是循环群。
  - **(S5)** 设 $G$ 是有限交换群，$m=\max\{\operatorname{ord}x:x\in G\}$。证明：(a) 对一切 $x\in G$ 有 $\operatorname{ord}x\mid m$；(b) $G$ 循环 $\iff m=\lvert G\rvert$；(c) 举例说明 (a) 对非交换群不成立。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | $72=2^3\cdot3^2$；2 的指数取 3 的分拆（3、2+1、1+1+1），3 的指数取 2 的分拆（2、1+1），共 $3\times2=6$ 类；各素数的指数从大到小排好，同一名次相乘得不变因子 | 初等因子与不变因子的互化只用 $\mathbb Z_{ab}\cong\mathbb Z_a\times\mathbb Z_b$（$\gcd(a,b)=1$）；6 类两两不同构要用唯一性 | ADD [G-65](#g-65) |
| <a id="tbl-2"></a>(2) | 对 $\lvert G\rvert$ 归纳：取素数 $p\mid d$，Cauchy 给出 $p$ 阶子群 $N$，在 $G/N$ 中取 $d/p$ 阶子群，用对应定理拉回 | 交换 ⇒ $N$ 正规且 $G/N$ 仍交换（归纳假设才能用）；拉回后 $\lvert H\rvert=\lvert H/N\rvert\lvert N\rvert$ | ADD [G-66](#g-66) |
| <a id="tbl-s1"></a>(S1) | 各素数的分拆独立选取，个数相乘；无平方因子 ⇔ 每个分拆数都是 1 | 计数要用唯一性；有平方因子时 $\mathbb Z_p\times\mathbb Z_{n/p}$ 不循环 | 并入 [G-65](#g-65) |
| <a id="tbl-s2"></a>(S2) | 拆成素数幂阶循环群再比较；证同构用 $\mathbb Z_{ab}\cong\mathbb Z_a\times\mathbb Z_b$ 拆合，证不同构比较元素阶的最大值 | $\mathbb Z_4\times\mathbb Z_{18}$ 不是不变因子形式（$4\nmid18$）；只能合并互素的因子 | 并入 [G-65](#g-65) |
| <a id="tbl-s3"></a>(S3) | (i)⇒(iii) 循环群每个阶至多一个子群；(iii)⇒(ii) 非单位的解都在唯一的 $p$ 阶子群里；(ii)⇒(i) $S_G(p)=p^{r_p}\le p$ 迫使每个素数只有一个初等因子 | 交换时只需检验素数；非交换反例 $Q_8$ | ADD [G-67](#g-67)；PATCH [G-12](../lemma-library.md#g-12) |
| <a id="tbl-s4"></a>(S4) | $G$ 交换；全体元素满足 $x^m=1$，而它在域中至多 $m$ 个根，所以 $\lvert G\rvert\le m$ | 乘法交换 + 多项式根数的上界，缺一不可（除环 $\mathbb H$ 中的 $Q_8$） | 并入 [G-67](#g-67)；PATCH [G-12](../lemma-library.md#g-12) |
| <a id="tbl-s5"></a>(S5) | 若 $\operatorname{ord}x\nmid m$，取素数 $p$ 使 $v_p(\operatorname{ord}x)>v_p(m)$，拼出阶为 $p^s m'>m$ 的元素 | 交换 + 阶互素 ⇒ 阶相乘（[G-09](../foundations.md#g-09)） | 并入 [G-67](#g-67) |
| <a id="tbl-s6"></a>(S6) | $\lvert U(\mathbb Z_n)\rvert=\varphi(n)$；数 $x^2=1$ 的解得 $r_2$，再在分拆中挑出恰有 $r_2$ 个部分的那一个 | $S_G(p)$ 是同构不变量；阶无平方因子时直接循环 | PATCH [G-61](hw01-diff.md#g-61) |

---

## 1. ADD

### <a id="g-65"></a>[ADD] G-65 [有限交换群] 两种标准形：初等因子与不变因子的互化、同构判定与同构类计数
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-65)

<details><summary>被引用于 21 处</summary>

**索引**：[G-61 条目](../lemma-library.md#g-61) · [反例池](../lemma-library.md#pool)

**hw06r Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (S1)](#tbl-s1) · [拆解表 (S2)](#tbl-s2) · [G-67 卡 第 14 步](#g-67-14) · [G-67 卡](#g-67) · [G-61 补丁](#patch-g-61) · [G-61 补丁 第 2 步](#patch-g-61-2) · [G-61 补丁 第 3 步](#patch-g-61-3) · [G-61 补丁 第 4 步](#patch-g-61-4) · [反例池补丁](#patch-pool) · [专题 Z](#topic-z) · [附录 (1)](#app-1) · [附录 (S1)](#app-s1) · [附录 (S2)](#app-s2) · [附录 (S6)](#app-s6)

**hw06r 逐步**：[(1)](hw06r-stepwise.md#p-1) · [(S1)](hw06r-stepwise.md#p-s1) · [(S2)](hw06r-stepwise.md#p-s2) · [(S6)](hw06r-stepwise.md#p-s6)

</details>
<!-- gen:end -->


- **精确命题：** 设 $G$ 是有限交换群，$\lvert G\rvert=n$。由有限交换群基本定理（§0），$G$ 有唯一确定的初等因子。对素数 $p$，记 $r_p$ 为初等因子中 $p$ 的方幂的个数，它们的指数从大到小为 $e_{p,1}\ge e_{p,2}\ge\cdots\ge e_{p,r_p}\ge1$，并约定 $j>r_p$ 时 $e_{p,j}=0$。
  - (i)（不变因子）设 $n>1$，$t=\max_pr_p$。则 $t\ge1$；令 $d_i=\prod_pp^{e_{p,t+1-i}}$（$1\le i\le t$），则 $1<d_1\mid d_2\mid\cdots\mid d_t$，$d_1d_2\cdots d_t=n$，且 $G\cong\mathbb Z_{d_1}\times\cdots\times\mathbb Z_{d_t}$。满足 $1<d_1'\mid d_2'\mid\cdots\mid d_{t'}'$ 与 $G\cong\mathbb Z_{d_1'}\times\cdots\times\mathbb Z_{d_{t'}'}$ 的整数列只有这一列（不变因子唯一）。反过来，把每个 $d_i$ 作素因子分解，$\mathbb Z_{d_i}\cong\prod_{p\mid d_i}\mathbb Z_{p^{v_p(d_i)}}$，全部这些 $p^{v_p(d_i)}$ 合起来就是初等因子。
  - (ii)（同构判定）两个有限交换群同构 $\iff$ 初等因子相同 $\iff$ 不变因子相同。
  - (iii)（计数）$n=p_1^{a_1}\cdots p_s^{a_s}$（$p_i$ 为互异素数，$a_i\ge1$）时，$G$ 的初等因子中 $p_i$ 的各指数组成 $a_i$ 的一个分拆；$n$ 阶交换群恰有 $P(a_1)\cdots P(a_s)$ 个同构类（$P$ 为分拆数，$P(1),\dots,P(6)=1,2,3,5,7,11$）。推论：$n$ 阶交换群都循环 $\iff$ $n$ 没有平方因子。
  - (iv)（不变量）对素数 $p$，$S_G(p)=\#\{x\in G:x^p=e\}=p^{r_p}$，$G$ 中 $p$ 阶元有 $p^{r_p}-1$ 个。$n>1$ 时，$G$ 中元素阶的最大值是 $d_t$，并且每个元素的阶都整除 $d_t$。
  - 实例（$n=72=2^3\cdot3^2$，6 类）：

| 2 的分拆 | 3 的分拆 | 初等因子形式 | 不变因子形式 |
|---|---|---|---|
| 3 | 2 | $\mathbb Z_8\times\mathbb Z_9$ | $\mathbb Z_{72}$ |
| 3 | 1+1 | $\mathbb Z_8\times\mathbb Z_3\times\mathbb Z_3$ | $\mathbb Z_3\times\mathbb Z_{24}$ |
| 2+1 | 2 | $\mathbb Z_2\times\mathbb Z_4\times\mathbb Z_9$ | $\mathbb Z_2\times\mathbb Z_{36}$ |
| 2+1 | 1+1 | $\mathbb Z_2\times\mathbb Z_4\times\mathbb Z_3\times\mathbb Z_3$ | $\mathbb Z_6\times\mathbb Z_{12}$ |
| 1+1+1 | 2 | $\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_9$ | $\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_{18}$ |
| 1+1+1 | 1+1 | $\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_3\times\mathbb Z_3$ | $\mathbb Z_2\times\mathbb Z_6\times\mathbb Z_6$ |

- **考场触发信号：** "求 $n$ 阶交换群（Abel 群）的全部同构类""用两种方式表示""写成 $\mathbb Z_{d_1}\times\cdots\times\mathbb Z_{d_t}$，$d_1\mid d_2\mid\cdots\mid d_t$"；"判断两个循环群的直积是否同构"；"$n$ 阶交换群有几个"；"什么样的 $n$ 使 $n$ 阶交换群都循环"；"求 $U(\mathbb Z_n)$ 的类型"。
- **一句话复现锚点：** 初等因子 = 每个素数的指数各取一个分拆；不变因子 = 把每个素数的指数从大到小排好，"第一名相乘"得 $d_t$，"第二名相乘"得 $d_{t-1}$……；两种形式的互化只用 $\mathbb Z_{ab}\cong\mathbb Z_a\times\mathbb Z_b$（$\gcd(a,b)=1$），判不同构比较 $S_G(p)=p^{r_p}$ 与最大元素阶 $d_t$。

- **详细证明：**

    **(i) 存在**

    1. $G\cong\prod_p\prod_{j=1}^{r_p}\mathbb Z_{p^{e_{p,j}}}$，比较阶得 $n=\prod_pp^{e_{p,1}+\cdots+e_{p,r_p}}$；所以只有 $p\mid n$ 时 $r_p\ge1$，且 $n>1$ 时有某个 $r_p\ge1$，$t\ge1$。
        - 【依据】§0 具名定理（有限交换群基本定理：存在初等因子分解）；外直积的定义（$\lvert G_1\times G_2\rvert=\lvert G_1\rvert\lvert G_2\rvert$）；§0 初等数论（算术基本定理）。
    2. 对每个 $p$，$e_{p,t+1-i}\le e_{p,t-i}$（$1\le i<t$），即 $v_p(d_i)\le v_p(d_{i+1})$，所以 $d_i\mid d_{i+1}$；取使 $r_p=t$ 的素数 $p$，则 $e_{p,t}\ge1$，$p\mid d_1$，$d_1>1$；$d_1\cdots d_t=\prod_pp^{\sum_je_{p,j}}=n$。
        - 【依据】$e_{p,j}$ 关于 $j$ 单调不增（含补上的 0）；§0 初等数论（$a\mid b\iff$ 对每个素数 $p$ 有 $v_p(a)\le v_p(b)$）；第 1 步。
    3. <a id="g-65-3"></a>对任意 $d>1$，$\mathbb Z_d\cong\prod_{p\mid d}\mathbb Z_{p^{v_p(d)}}$。
        - 【依据】[G-10](hw06-diff.md#g-10) 特例（$\gcd(a,b)=1$ ⇒ $\mathbb Z_a\times\mathbb Z_b\cong\mathbb Z_{ab}$），对 $d$ 的不同素因子个数归纳：前几个素数幂之积与下一个素数幂互素。
    4. 由第 3 步，$\prod_i\mathbb Z_{d_i}\cong\prod_i\prod_{p\mid d_i}\mathbb Z_{p^{e_{p,t+1-i}}}$。右边的因子取遍全部 $\mathbb Z_{p^{e_{p,j}}}$（$1\le j\le r_p$），各出现一次；调整顺序后就是第 1 步中 $G$ 的分解，所以 $G\cong\mathbb Z_{d_1}\times\cdots\times\mathbb Z_{d_t}$。
        - 【依据】第 3 步；[hw06 (13)](hw06-stepwise.md#p-13)（各因子分别同构 ⇒ 直积同构）；[hw06 (10)](hw06-stepwise.md#p-10)(a)(b)（直积的因子可以交换、重新组合）；同构的复合与逆仍是同构。

    **(i) 唯一**

    5. 设另有 $1<d_1'\mid\cdots\mid d_{t'}'$ 使 $G\cong\prod_i\mathbb Z_{d_i'}$。与第 3、4 步相同，$G\cong\prod_i\prod_{p\mid d_i'}\mathbb Z_{p^{v_p(d_i')}}$；由初等因子的唯一性，对每个素数 $p$，多重集 $\{v_p(d_i'):v_p(d_i')\ge1\}$ 等于 $\{e_{p,1},\dots,e_{p,r_p}\}$。
        - 【依据】第 3、4 步；§0 具名定理（初等因子唯一）。
    6. 由 $d_i'\mid d_{i+1}'$，$v_p(d_1')\le\cdots\le v_p(d_{t'}')$，非零的恰是最后 $r_p$ 项；从 $d_{t'}'$ 往前读，它们依次是 $e_{p,1}\ge e_{p,2}\ge\cdots$。所以 $r_p\le t'$，且 $v_p(d_{t'+1-j}')=e_{p,j}$（$1\le j\le t'$，$j>r_p$ 时两边都是 0）。
        - 【依据】§0 初等数论（$a\mid b$ ⇒ $v_p(a)\le v_p(b)$）；第 5 步。
    7. $t'=t$：取 $d_1'$ 的一个素因子 $q$，它整除每个 $d_i'$，所以 $r_q=t'$；又对一切 $p$ 有 $r_p\le t'$，所以 $t'=\max_pr_p=t$。
        - 【依据】$d_1'>1$；$d_1'\mid d_i'$；第 5、6 步。
    8. $d_i'=\prod_pp^{v_p(d_i')}=\prod_pp^{e_{p,t+1-i}}=d_i$。
        - 【依据】第 6、7 步；算术基本定理。

    **(i) 由不变因子求初等因子**

    9. 由第 3、4 步，$\prod_i\mathbb Z_{d_i}$ 同构于以全部 $p^{v_p(d_i)}>1$ 为阶的循环群之积；由初等因子的唯一性，这些就是 $G$ 的初等因子。
        - 【依据】第 3、4 步；§0 具名定理（初等因子唯一）。

    **(ii)**

    10. 若 $G\cong H$，把 $H$ 的初等因子分解与这个同构复合，得到 $G$ 的一个初等因子分解，由唯一性二者的初等因子相同；反之初等因子相同时 $G$、$H$ 同构于同一个直积，从而同构。初等因子按 (i) 的公式决定不变因子，又由第 9 步被不变因子决定，所以"初等因子相同"与"不变因子相同"等价。
        - 【依据】同构的复合与逆是同构；§0 具名定理（初等因子唯一）；第 1~9 步。

    **(iii)**

    11. $\lvert G\rvert=n$ 时，由第 1 步与算术基本定理，$\sum_je_{p_i,j}=a_i$，即 $(e_{p_i,1},\dots,e_{p_i,r_{p_i}})$ 是 $a_i$ 的一个分拆，其他素数不出现。反之对每组分拆 $\lambda^{(1)},\dots,\lambda^{(s)}$，$\prod_i\prod_j\mathbb Z_{p_i^{\lambda^{(i)}_j}}$ 是以它们为初等因子的 $n$ 阶交换群。
        - 【依据】第 1 步；§0 初等数论（算术基本定理）；循环群交换，交换群的直积交换（逐分量运算）；外直积的阶。
    12. 由 (ii)，$n$ 阶交换群的同构类与"每个 $p_i$ 取 $a_i$ 的一个分拆"的选法一一对应，共 $P(a_1)\cdots P(a_s)$ 个。
        - 【依据】第 10、11 步；乘法原理。
    13. <a id="g-65-13"></a>推论：若 $n$ 无平方因子，则每个 $a_i=1$，$P(1)=1$，只有一个同构类，而 $\mathbb Z_n$ 属于它，所以每个 $n$ 阶交换群都同构于 $\mathbb Z_n$，是循环群（$n=1$ 时只有平凡群）。若有素数 $p$ 使 $p^2\mid n$，则 $\mathbb Z_p\times\mathbb Z_{n/p}$ 是 $n$ 阶交换群，两个因子都非平凡且 $p\mid\gcd(p,n/p)$，所以它不循环。
        - 【依据】第 12 步；[G-10(ii)](hw06-diff.md#g-10)（非平凡的 $G_1\times G_2$ 循环 ⇔ 都是有限循环群且阶互素）；同构保持循环性。

    **(iv)**

    14. <a id="g-65-14"></a>同构 $\varphi$ 把 $x^p=e$ 的解一一映成 $y^p=e$ 的解，所以 $S_G(p)$ 可以在 $\prod_q\prod_j\mathbb Z_{q^{e_{q,j}}}$ 中计算：$S_G(p)=\prod_q\prod_j\gcd(p,q^{e_{q,j}})=p^{r_p}$（只有 $q=p$ 的因子贡献 $p$）。$p$ 阶元个数为 $S_G(p)-S_G(1)=p^{r_p}-1$。
        - 【依据】$\varphi(x)^p=\varphi(x^p)$，$\varphi$ 是双射；[G-24(1)(2)](hw06-diff.md#g-24)（$S_{\mathbb Z_k}(m)=\gcd(m,k)$，直积中解数相乘）；[G-24(3)](hw06-diff.md#g-24)（$p$ 阶元个数为 $S_G(p)-S_G(1)$）。
    15. <a id="g-65-15"></a>在 $\prod_i\mathbb Z_{d_i}$ 中 $\operatorname{ord}(x_1,\dots,x_t)=\operatorname{lcm}(\operatorname{ord}x_i)$，而 $\operatorname{ord}x_i\mid d_i\mid d_t$，所以每个元素的阶整除 $d_t$；$(0,\dots,0,1)$ 的阶为 $d_t$。同构保持元素的阶，所以 $G$ 中元素阶的最大值为 $d_t$，且每个元素的阶整除 $d_t$。
        - 【依据】[G-10(i)](hw06-diff.md#g-10)（直积中元素的阶是各分量阶的 lcm，多个因子时逐次使用）；[F-01(iii)](../foundations.md#f-01)（有限群中元素的阶整除群的阶）；§0 初等数论（公倍数是 lcm 的倍数）；[F-15(i)](../foundations.md#f-15)（同构保持阶）。

- **隐藏胶水与易错点：**
  - ① 不变因子形式必须满足 $d_1>1$ 与整除链 $d_1\mid d_2\mid\cdots\mid d_t$：$\mathbb Z_4\times\mathbb Z_{18}$ 不是不变因子形式（$4\nmid18$），它的不变因子形式是 $\mathbb Z_2\times\mathbb Z_{36}$。
  - ② 只能合并、拆分阶互素的因子：$\mathbb Z_2\times\mathbb Z_2\not\cong\mathbb Z_4$；$\mathbb Z_{12}\cong\mathbb Z_4\times\mathbb Z_3$，但 $\mathbb Z_{12}\not\cong\mathbb Z_2\times\mathbb Z_6$。
  - ③ 计数与"两两不同构"都要用唯一性；考场上也可以直接比较不变量（$S_G(p)$、最大元素阶）说明列出的各类互不同构。
  - ④ 不同素数的分拆独立选取，个数相乘；同一个素数的分拆不计顺序（$\mathbb Z_2\times\mathbb Z_4$ 与 $\mathbb Z_4\times\mathbb Z_2$ 是同一类）。
  - ⑤ 两种形式的项数一般不同：初等因子有 $\sum_pr_p$ 个，不变因子有 $t=\max_pr_p$ 个。$n$ 是素数幂时两种形式只差排列顺序。
  - ⑥ 只看 $S_G(p)$ 有时区分不了：$\mathbb Z_4\times\mathbb Z_4$ 与 $\mathbb Z_2\times\mathbb Z_8$ 都有 $S(2)=4$，要再比较最大元素阶（4 与 8）。
- **条件边界与典型反例：**
  - 删"交换"：$D_4$、$Q_8$ 是 8 阶非交换群，不同构于任何循环群的直积（循环群的直积交换），(iii) 的计数只数交换群。
  - 删"有限"：$(\mathbb Q,+)$ 不同构于有限个循环群的直积。
  - 看似不同而同构：$\mathbb Z_6\times\mathbb Z_{20}\cong\mathbb Z_{12}\times\mathbb Z_{10}\cong\mathbb Z_2\times\mathbb Z_{60}$；$\mathbb Z_4\times\mathbb Z_{18}\cong\mathbb Z_2\times\mathbb Z_{36}$。看似相近而不同构：$\mathbb Z_6\times\mathbb Z_{12}\not\cong\mathbb Z_2\times\mathbb Z_{36}$。
- **来源溯源：** [题 (1)](hw06r-stepwise.md#p-1)；[补充题 S1](hw06r-stepwise.md#p-s1)、[S2](hw06r-stepwise.md#p-s2)、[S6](hw06r-stepwise.md#p-s6)。

### <a id="g-66"></a>[ADD] G-66 [有限交换群] Lagrange 定理的逆命题对有限交换群成立
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-66)

<details><summary>被引用于 6 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw06r Diff**：[拆解表 (2)](#tbl-2) · [反例池补丁](#patch-pool) · [专题 AA](#topic-aa) · [附录 (2)](#app-2)

**hw06r 逐步**：[(2)](hw06r-stepwise.md#p-2)

</details>
<!-- gen:end -->


- **精确命题：** 设 $G$ 是有限交换群，$d$ 是 $\lvert G\rvert$ 的正因子，则 $G$ 有 $d$ 阶子群。
  - 推论：(a) $G$ 有指数为 $d$ 的子群；(b) $G$ 有 $d$ 阶商群。
  - 对比：一般有限群 $G$ 中，对每个素数幂 $p^k\mid\lvert G\rvert$ 都有 $p^k$ 阶子群（Sylow 第一定理 + [G-16](../foundations.md#g-16)，不要求交换）；对不是素数幂的 $d$ 则未必（$A_4$ 没有 6 阶子群）。
- **考场触发信号：** "证明有限交换群对 $\lvert G\rvert$ 的每个正因子 $d$ 都有 $d$ 阶子群"；"Lagrange 定理的逆命题何时成立"；"证明有限交换群有指数为 $d$ 的子群 / $d$ 阶商群"。
- **一句话复现锚点：** 对 $\lvert G\rvert$ 归纳：取素数 $p\mid d$，Cauchy 给出 $p$ 阶子群 $N$（交换 ⇒ 正规），在 $\lvert G\rvert/p$ 阶的交换群 $G/N$ 中取 $d/p$ 阶子群，用对应定理拉回，阶为 $\frac dp\cdot p=d$。

- **详细证明：**

    **主命题**（对 $\lvert G\rvert$ 作强归纳：设结论对阶小于 $\lvert G\rvert$ 的一切有限交换群成立）

    1. 若 $d=1$，取 $\{e\}$（这也包括 $\lvert G\rvert=1$）。下设 $d>1$。
        - 【依据】$\{e\}$ 是 1 阶子群。
    2. <a id="g-66-2"></a>取 $d$ 的素因子 $p$。$p\mid d\mid\lvert G\rvert$，由 Cauchy 定理有 $p$ 阶元 $a$；$N=\langle a\rangle$ 是 $p$ 阶子群。
        - 【依据】§0 初等数论（$d>1$ 有素因子）；Cauchy 定理（素数 $p$ 整除 $\lvert G\rvert$ ⇒ 有 $p$ 阶元）；[F-01(ii)](../foundations.md#f-01)（$\lvert\langle a\rangle\rvert=\operatorname{ord}a$）。
    3. $N\trianglelefteq G$，$G/N$ 是交换群，$\lvert G/N\rvert=\lvert G\rvert/p<\lvert G\rvert$。
        - 【依据】交换群的子群都正规；$(xN)(yN)=xyN=yxN=(yN)(xN)$；Lagrange 定理（$\lvert G/N\rvert=[G:N]=\lvert G\rvert/\lvert N\rvert$）。
    4. $\frac dp$ 整除 $\frac{\lvert G\rvert}p$，由归纳假设，$G/N$ 有 $\frac dp$ 阶子群 $\bar H$。
        - 【依据】$d\mid\lvert G\rvert$；第 3 步；归纳假设。
    5. <a id="g-66-5"></a>令 $H=\pi^{-1}(\bar H)$（$\pi:G\to G/N$ 为自然映射），则 $N\le H\le G$ 且 $H/N=\bar H$。
        - 【依据】[F-45(ii)](../foundations.md#f-45)（含 $N$ 的子群与 $G/N$ 的子群一一对应，逆为 $\bar L\mapsto\pi^{-1}(\bar L)$）。
    6. <a id="g-66-6"></a>$\lvert H\rvert=\lvert H/N\rvert\cdot\lvert N\rvert=\frac dp\cdot p=d$。
        - 【依据】[F-45(iv)](../foundations.md#f-45)（$\lvert H/N\rvert=\lvert H\rvert/\lvert N\rvert$）；第 2、5 步。

    **推论**

    7. (a)(b) 对 $\lvert G\rvert/d$ 用主命题得子群 $K$，$\lvert K\rvert=\lvert G\rvert/d$，则 $[G:K]=d$；$K$ 正规，$\lvert G/K\rvert=d$。
        - 【依据】第 1~6 步；Lagrange 定理；交换群的子群都正规。
    8. <a id="g-66-8"></a>对比：$G$ 为任意有限群，$p^k\mid\lvert G\rvert$（$k\ge1$）时，取 Sylow $p$-子群 $P$，$\lvert P\rvert=p^a$，$a\ge k$；由 [G-16](../foundations.md#g-16)，$P$ 有 $p^k$ 阶子群，它也是 $G$ 的子群。
        - 【依据】Sylow 第一定理；Sylow 子群的定义（$\lvert P\rvert$ 是 $\lvert G\rvert$ 的 $p$-部分）；[G-16](../foundations.md#g-16)（$p^a$ 阶群对 $0\le k\le a$ 有 $p^k$ 阶正规子群）。

    **另证**（Sylow 分解 + [G-16](../foundations.md#g-16)）

    9. <a id="g-66-9"></a>$G$ 交换，每个 Sylow 子群都正规，$n_p=1$；所以 $G$ 是各 Sylow 子群 $P_1,\dots,P_s$ 的内直积，$\lvert P_i\rvert=p_i^{a_i}$，$\lvert G\rvert=\prod p_i^{a_i}$。
        - 【依据】交换群的子群都正规；[F-11](../foundations.md#f-11)（Sylow 子群正规 ⇔ $n_p=1$）；[G-11](hw06-diff.md#g-11)（Sylow 全正规 ⇒ 内直积）。
    10. <a id="g-66-10"></a>写 $d=\prod p_i^{c_i}$，$0\le c_i\le a_i$；由 [G-16](../foundations.md#g-16) 取 $H_i\le P_i$，$\lvert H_i\rvert=p_i^{c_i}$。
        - 【依据】$d\mid\lvert G\rvert$ 与算术基本定理；[G-16](../foundations.md#g-16)。
    11. <a id="g-66-11"></a>$H=H_1H_2\cdots H_s$ 是子群，且 $\lvert H\rvert=\prod p_i^{c_i}=d$。
        - 【依据】[F-16(i)](../foundations.md#f-16)（交换群中子群都正规，正规子群与子群之积是子群）；对 $j$ 归纳：$\lvert H_1\cdots H_j\rvert=\prod_{i\le j}p_i^{c_i}$ 与 $\lvert H_{j+1}\rvert$ 互素，由 [F-04](../foundations.md#f-04) 交平凡，再由 [G-08(b)](../foundations.md#g-08)（$\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert$）。

- **隐藏胶水与易错点：**
  - ① 归纳要用"商群仍交换"：只有在交换群这一类中归纳才能闭合；一般群中 $\langle a\rangle$ 未必正规，商群也不一定存在。
  - ② 对应定理拉回后阶要乘 $\lvert N\rvert$：$\lvert H\rvert=\lvert H/N\rvert\lvert N\rvert$。
  - ③ 只有存在，没有唯一：$V_4$ 有 3 个 2 阶子群；"每个阶恰有一个子群"刻画的是循环群（[G-36](hw02-diff.md#g-36)、[G-12](#patch-g-12) 补丁）。
  - ④ 素数幂阶的子群不需要交换（第 8 步），交换用在把不同素数的部分拼起来。
  - ⑤ 另一条路线用基本定理：在每个循环因子 $\mathbb Z_{p^e}$ 中取 $p^c$ 阶子群（[G-36](hw02-diff.md#g-36)），各因子的子群之积就是所求（[题 (2)](hw06r-stepwise.md#p-2) 另证二）。
- **条件边界与典型反例：**
  - 删"交换"：$A_4$（12 阶，没有 6 阶子群，[G-27](hw04-diff.md#g-27)）。
  - 交换只是充分条件：$S_3$ 非交换，对 6 的每个因子都有子群（阶为 1、2、3、6）；有限 $p$-群不必交换也成立（[G-16](../foundations.md#g-16)）。
- **来源溯源：** [题 (2)](hw06r-stepwise.md#p-2)。

### <a id="g-67"></a>[ADD] G-67 [有限交换群 / 证循环] 方次数与循环判据；域的乘法群的有限子群循环
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-67)

<details><summary>被引用于 17 处</summary>

**索引**：[G-61 条目](../lemma-library.md#g-61) · [G-12 条目](../lemma-library.md#g-12) · [反例池](../lemma-library.md#pool)

**hw06r Diff**：[拆解表 (S3)](#tbl-s3) · [拆解表 (S4)](#tbl-s4) · [拆解表 (S5)](#tbl-s5) · [G-12 补丁](#patch-g-12) · [G-12 补丁 第 3 步](#patch-g-12-3) · [G-61 补丁](#patch-g-61) · [反例池补丁](#patch-pool) · [专题 AA](#topic-aa) · [附录 (S3)](#app-s3) · [附录 (S4)](#app-s4) · [附录 (S5)](#app-s5)

**hw06r 逐步**：[(S3)](hw06r-stepwise.md#p-s3) · [(S4)](hw06r-stepwise.md#p-s4) · [(S5)](hw06r-stepwise.md#p-s5)

</details>
<!-- gen:end -->


- **精确命题：** 设 $G$ 是有限交换群，$m=\max\{\operatorname{ord}x:x\in G\}$。
  - (i)（方次数）对一切 $x\in G$ 有 $\operatorname{ord}x\mid m$，即 $x^m=e$；$m$ 等于全体元素阶的最小公倍数。
  - (ii)（循环判据）以下等价：(a) $G$ 循环；(b) $m=\lvert G\rvert$；(c) 对每个素数 $p$，$x^p=e$ 在 $G$ 中至多有 $p$ 个解；(d) 对每个素数 $p$，$G$ 至多有一个 $p$ 阶子群。
  - (iii)（推论）域 $F$ 的乘法群 $F^*$ 的有限子群都是循环群；特别地，有限域的乘法群循环，$p$ 为素数时 $U(\mathbb Z_p)=\mathbb Z_p\setminus\{0\}$ 循环。
- **考场触发信号：** "有限交换群中存在一个元素，其阶是一切元素阶的倍数"；"证明有限交换群循环"且已知每个素数阶的子群唯一或 $x^p=e$ 的解不多；"域的乘法群的有限子群""有限域的乘法群""$U(\mathbb Z_p)$ 循环（原根存在）"。
- **一句话复现锚点：** 若 $\operatorname{ord}x\nmid m$，取素数 $p$ 使 $p$ 在 $\operatorname{ord}x$ 中的指数更大，把 $x$ 的阶削成 $p^s$、把最大阶元的阶中的 $p$ 削掉，二者交换且阶互素，乘积的阶 $p^sm'>m$，矛盾；域中全体元素是 $x^m-1$ 的根，所以 $\lvert G\rvert\le m$。

- **详细证明：**

    **(i)**

    1. 取 $a$ 使 $\operatorname{ord}a=m$。设有 $x$，$k=\operatorname{ord}x$，$k\nmid m$。则有素数 $p$ 使 $s=v_p(k)>j=v_p(m)$；写 $k=p^sk'$，$m=p^jm'$，$p\nmid k'$，$p\nmid m'$。
        - 【依据】$G$ 有限，元素的阶有最大值；§0 初等数论（$k\mid m\iff$ 对一切素数 $p$ 有 $v_p(k)\le v_p(m)$）。
    2. <a id="g-67-2"></a>$b=x^{k'}$ 的阶为 $k/\gcd(k,k')=p^s$；$c=a^{p^j}$ 的阶为 $m/\gcd(m,p^j)=m'$。
        - 【依据】[G-36(i)](hw02-diff.md#g-36)（$n$ 阶循环群中 $\operatorname{ord}g^r=n/\gcd(n,r)$），分别用于 $\langle x\rangle$、$\langle a\rangle$。
    3. <a id="g-67-3"></a>$bc=cb$，$\gcd(p^s,m')=1$，所以 $\operatorname{ord}(bc)=p^sm'>p^jm'=m$，与 $m$ 最大矛盾。所以每个 $\operatorname{ord}x\mid m$；$m$ 本身是某个元素的阶，所以 $m$ 是全体元素阶的最小公倍数。
        - 【依据】$G$ 交换；[G-09](../foundations.md#g-09)（交换、阶互素 ⇒ 阶相乘）；§0 初等数论（公倍数中被所有元素整除的最小者）。

    **(ii)**

    4. <a id="g-67-4"></a>(a)⇒(b)：生成元的阶为 $\lvert G\rvert$，而每个元素的阶不超过 $\lvert G\rvert$，所以 $m=\lvert G\rvert$。(b)⇒(a)：$\operatorname{ord}a=\lvert G\rvert$ 时 $\lvert\langle a\rangle\rvert=\lvert G\rvert$，$\langle a\rangle=G$。
        - 【依据】[F-01(ii)(iii)](../foundations.md#f-01)（$\lvert\langle a\rangle\rvert=\operatorname{ord}a$，$\operatorname{ord}a\mid\lvert G\rvert$）；有限集的子集与它等大时二者相等。
    5. <a id="g-67-5"></a>(a)⇒(d)：循环群对每个正整数至多有一个该阶的子群。
        - 【依据】[G-36(ii)](hw02-diff.md#g-36)（$n$ 阶循环群对 $d\mid n$ 恰有一个 $d$ 阶子群，没有其他阶的子群）。
    6. <a id="g-67-6"></a>(d)⇒(c)：$x^p=e$ 且 $x\neq e$ 时 $\operatorname{ord}x=p$，$\langle x\rangle$ 是 $p$ 阶子群；由 (d) 这些子群都等于同一个 $P$，所以解全在 $P$ 中（$e\in P$），至多 $p$ 个；没有 $p$ 阶子群时只有解 $e$。
        - 【依据】[F-01(i)](../foundations.md#f-01)（$x^p=e\iff\operatorname{ord}x\mid p$）；$p$ 是素数。
    7. (c)⇒(b)：设 $m<\lvert G\rvert$，$N=\langle a\rangle$。$G/N$ 非平凡，取素数 $p\mid\lvert G/N\rvert$，由 Cauchy 定理有 $yN$ 阶为 $p$，即 $y\notin N$，$y^p\in N$。
        - 【依据】Lagrange 定理（$\lvert G/N\rvert=\lvert G\rvert/m>1$）；$N$ 正规（交换）；Cauchy 定理（用于 $G/N$）。
    8. <a id="g-67-8"></a>$p\mid m$：$p=\operatorname{ord}(yN)$ 整除 $\operatorname{ord}y$，而 $\operatorname{ord}y\mid m$。
        - 【依据】[F-12](../foundations.md#f-12)（$\operatorname{ord}(yN)\mid\operatorname{ord}y$）；第 3 步。
    9. <a id="g-67-9"></a>写 $y^p=a^k$。由 $y^m=e$ 得 $a^{km/p}=(y^p)^{m/p}=e$，所以 $m\mid km/p$，即 $p\mid k$；写 $k=pk'$。
        - 【依据】第 3 步（$y^m=e$）；第 8 步（$m/p$ 是整数）；[F-01(i)](../foundations.md#f-01)。
    10. <a id="g-67-10"></a>$z=ya^{-k'}$ 满足 $z^p=y^pa^{-pk'}=e$，且 $z\notin N$（否则 $y=za^{k'}\in N$）；所以 $\operatorname{ord}z=p$，$\langle z\rangle\neq\langle w\rangle$，其中 $w=a^{m/p}\in N$ 的阶为 $p$。
        - 【依据】$G$ 交换（$(ya^{-k'})^p=y^pa^{-pk'}$）；[F-01(i)](../foundations.md#f-01)；[G-36(i)](hw02-diff.md#g-36)（$\operatorname{ord}a^{m/p}=p$）；$\langle w\rangle\subseteq N$ 而 $z\notin N$。
    11. 两个不同的 $p$ 阶子群 $\langle z\rangle$、$\langle w\rangle$ 交于 $\{e\}$，它们的并有 $2p-1>p$ 个元素，都满足 $x^p=e$，与 (c) 矛盾。所以 $m=\lvert G\rvert$。（同一论证也直接给出 (d)⇒(b)。）
        - 【依据】$p$ 阶群的子群只有平凡的两个（Lagrange），两个不同的 $p$ 阶子群之交是两者的真子群，只能是 $\{e\}$；$p\ge2$。

    **(iii)**

    12. $G\le F^*$ 有限时 $G$ 交换。设 $m$ 为 $G$ 中元素阶的最大值，由 (i)，$G$ 的元素都是 $x^m-1\in F[x]$ 的根；这个非零多项式的次数为 $m$，在域中至多有 $m$ 个根，所以 $\lvert G\rvert\le m$。又 $m\le\lvert G\rvert$，所以 $m=\lvert G\rvert$，由 (ii) $G$ 循环。
        - 【依据】域的乘法交换；第 3 步；§0 域与多项式的常用事实（$n$ 次非零多项式在域中至多 $n$ 个根）；第 4 步。
    13. <a id="g-67-13"></a>有限域 $F$ 的 $F^*$ 是有限群，所以循环；$p$ 为素数时 $\mathbb Z_p$ 是域，$U(\mathbb Z_p)=\mathbb Z_p\setminus\{0\}$ 循环。
        - 【依据】第 12 步；[G-57](hw07-diff.md#g-57)（$\mathbb Z_n$ 是域 $\iff n$ 是素数）。

    **另证**

    14. <a id="g-67-14"></a>(c)⇒(a)（用基本定理）：由 [G-65(iv)](#g-65)，$S_G(p)=p^{r_p}\le p$，所以每个素数 $p\mid\lvert G\rvert$ 只有一个初等因子 $p^{a_p}$，$G\cong\prod_p\mathbb Z_{p^{a_p}}\cong\mathbb Z_{\lvert G\rvert}$。
        - 【依据】[G-65(iv)](#g-65)；[G-65](#g-65) 第 3 步（$\mathbb Z_d\cong\prod_p\mathbb Z_{p^{v_p(d)}}$）。
    15. <a id="g-67-15"></a>(iii)（用 [G-12](../lemma-library.md#g-12)）：对 $d\mid\lvert G\rvert$，$x^d=1$ 在 $F$ 中至多 $d$ 个根，所以由方程根数判据 $G$ 循环（见 [G-12](#patch-g-12) 补丁）。
        - 【依据】§0 域与多项式的常用事实；[G-12](../lemma-library.md#g-12)（$\lvert G\rvert=n$ 循环 $\iff$ 对每个 $d\mid n$，$x^d=e$ 至多 $d$ 个解）。

- **隐藏胶水与易错点：**
  - ① (i) 的关键是"交换 + 阶互素 ⇒ 阶相乘"（[G-09](../foundations.md#g-09)）：先把 $x$ 的阶削成纯 $p$ 方幂，再把最大阶元的阶中的 $p$ 削掉，然后相乘。
  - ② 交换群中只需检验素数（(c)(d)）；非交换时 $Q_8$ 只有一个 2 阶子群、没有奇素数阶子群，却不循环。
  - ③ (iii) 同时用到乘法交换与"$m$ 次多项式在域中至多 $m$ 个根"；把域换成除环两者都失效（$\mathbb H$ 中 $x^2+1$ 有无穷多个根，$Q_8\le\mathbb H^*$ 不循环）。
  - ④ 方次数 $m$ 整除 $\lvert G\rvert$，但一般 $m<\lvert G\rvert$；$m=\lvert G\rvert$ 恰是循环。用基本定理看，$m$ 就是最大的不变因子 $d_t$（[G-65(iv)](#g-65)）。
  - ⑤ (iii) 只对有限子群成立：$F^*$ 本身无限时不必循环（$\mathbb Q^*$）。
- **条件边界与典型反例：**
  - (i) 删"交换"：$S_3$ 中元素的阶为 1、2、3，最大阶为 3，而 $2\nmid3$。删"有限"：$\mathbb Q/\mathbb Z$ 的元素阶都有限，但没有最大值。
  - (ii) 删"交换"：$Q_8$。
  - (iii) 把域换成除环：$Q_8\le\mathbb H^*$；删"有限"：$\mathbb Q^*$ 不循环。
- **来源溯源：** [补充题 S3](hw06r-stepwise.md#p-s3)、[S4](hw06r-stepwise.md#p-s4)、[S5](hw06r-stepwise.md#p-s5)。

---

## 2. PATCH

### <a id="patch-g-12"></a>[PATCH] G-12 交换群中只需检验素数；域的乘法群的有限子群
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-12)
<!-- gen:end -->


- **新触发信号：** "域 $F$ 的乘法群的有限子群是循环群"（$x^d=1$ 在域中至多 $d$ 个根，正好是 [G-12](../lemma-library.md#g-12) 的条件，[补充题 S4](hw06r-stepwise.md#p-s4)）；"有限交换群对每个素数 $p$ 至多有一个 $p$ 阶子群 ⇒ 循环"（[补充题 S3](hw06r-stepwise.md#p-s3)）。
- **更锐利反例：** [G-12](../lemma-library.md#g-12) 的子群版（v0.5 补丁）指出只对素数 $d$ 要求子群唯一不够（$Q_8$）；加上"交换"后只检验素数就够了（[G-67(ii)](#g-67)）。所以 $Q_8$ 这个反例本质上依赖非交换。
- **易漏细节：** ① [G-12](../lemma-library.md#g-12) 不要求 $G$ 交换，但要对 $\lvert G\rvert$ 的**每个**正因子 $d$ 检验；② 用于 $F^*$ 时，"至多 $d$ 个根"要求 $F$ 是域（交换、无零因子）。

- **详细证明：**

    1. <a id="patch-g-12-1"></a>设 $G\le F^*$ 有限，$\lvert G\rvert=n$，$d\mid n$。$G$ 中 $x^d=1$ 的解都是 $x^d-1\in F[x]$ 的根，这个非零多项式的次数为 $d$，所以至多有 $d$ 个解；由 [G-12](../lemma-library.md#g-12)，$G$ 循环。
        - 【依据】§0 域与多项式的常用事实（$n$ 次非零多项式在域中至多 $n$ 个根）；[G-12](../lemma-library.md#g-12)（对每个 $d\mid n$，$x^d=e$ 至多 $d$ 个解 ⇒ 循环）。
    2. <a id="patch-g-12-2"></a>$Q_8$ 中唯一的 2 阶元是 $-1$，所以 2 阶子群只有 $\{\pm1\}$；对奇素数 $p$，$p\nmid8$，没有 $p$ 阶子群；元素的阶只有 1、2、4，没有 8 阶元，所以 $Q_8$ 不循环。
        - 【依据】[F-25(i)](../foundations.md#f-25)（$-1$ 是唯一的 2 阶元，$\pm i,\pm j,\pm k$ 的阶为 4）；Lagrange 定理；循环群的生成元的阶等于群的阶（[F-01(ii)](../foundations.md#f-01)）。
    3. <a id="patch-g-12-3"></a>所以"对每个素数 $p$ 至多一个 $p$ 阶子群 ⇒ 循环"在非交换群中不成立，而在交换群中成立。
        - 【依据】第 2 步；[G-67(ii)](#g-67)（(d)⇒(a)）。

- **来源：** [补充题 S3](hw06r-stepwise.md#p-s3)、[S4](hw06r-stepwise.md#p-s4)。

### <a id="patch-g-61"></a>[PATCH] G-61 $U(\mathbb Z_n)$ 的同构类型：$U(\mathbb Z_9)\cong\mathbb Z_6$，$U(\mathbb Z_8)\cong\mathbb Z_2\times\mathbb Z_2$，$U(\mathbb Z_{15})\cong\mathbb Z_2\times\mathbb Z_4$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-61)
<!-- gen:end -->


- **新触发信号：** "求 $U(\mathbb Z_n)$ 的同构类型""$U(\mathbb Z_n)$ 是否循环"。
- **补充结论：**
  - 方法：$U(\mathbb Z_n)$ 是 $\varphi(n)$ 阶交换群（$n\ge2$）；对 $\varphi(n)$ 的每个素因子 $p$ 数出 $x^p=1$ 的解，得 $r_p$（[G-65(iv)](#g-65)：解数为 $p^{r_p}$），在 $p$ 的指数的分拆中挑出恰有 $r_p$ 个部分的；若不唯一再比较最大元素阶。
  - $U(\mathbb Z_9)\cong\mathbb Z_6$（$6$ 无平方因子，或直接看 $[2]$ 的阶为 6）；$U(\mathbb Z_8)=\{1,3,5,7\}\cong\mathbb Z_2\times\mathbb Z_2$（非单位元都是 2 阶）；$U(\mathbb Z_{15})\cong\mathbb Z_2\times\mathbb Z_4$（$x^2=1$ 的解为 $1,4,11,14$）；$p$ 为素数时 $U(\mathbb Z_p)\cong\mathbb Z_{p-1}$（[G-67(iii)](#g-67)）。
- **易漏细节：** ① $U(\mathbb Z_n)$ 的运算是模 $n$ 乘法，写成 $\mathbb Z_2\times\mathbb Z_4$ 只是同构类型，不是加法；② 8 阶交换群的三类 $\mathbb Z_8$、$\mathbb Z_2\times\mathbb Z_4$、$\mathbb Z_2^3$ 恰好被 $x^2=1$ 的解数 $2,4,8$ 区分；③ 平方要逐个算准（模 15：$4^2=16\equiv1$，$11^2=121\equiv1$）。

- **详细证明：**

    1. <a id="patch-g-61-1"></a>$n\ge2$ 时 $U(\mathbb Z_n)$ 是交换群，阶为 $\varphi(n)$：$\varphi(9)=6$，$\varphi(8)=4$，$\varphi(15)=8$。
        - 【依据】[G-61](hw01-diff.md#g-61)（$U(\mathbb Z_n)$ 是交换群，$\lvert U(\mathbb Z_n)\rvert=\varphi(n)$）；[F-27](../foundations.md#f-27)（Euler 函数的计算）。
    2. <a id="patch-g-61-2"></a>$6=2\cdot3$ 无平方因子，所以 $U(\mathbb Z_9)\cong\mathbb Z_6$。（直接验证：模 9 时 $2^1,\dots,2^6$ 依次为 $2,4,8,7,5,1$，$[2]$ 的阶为 6。）
        - 【依据】[G-65(iii)](#g-65)（$n$ 无平方因子时 $n$ 阶交换群都循环）；第 1 步；直接计算。
    3. <a id="patch-g-61-3"></a>模 8：$3^2=9\equiv1$，$5^2=25\equiv1$，$7^2=49\equiv1$，所以 $x^2=1$ 有 4 个解，$r_2=2$；4 的分拆中恰有 2 个部分的只有 $1+1$，所以 $U(\mathbb Z_8)\cong\mathbb Z_2\times\mathbb Z_2$。
        - 【依据】直接计算；[G-65(iii)(iv)](#g-65)（初等因子的指数组成 $2$ 的分拆，$S(2)=2^{r_2}$）。
    4. <a id="patch-g-61-4"></a>模 15：$U(\mathbb Z_{15})=\{1,2,4,7,8,11,13,14\}$，平方依次为 $1,4,1,4,4,1,4,1$，所以 $x^2=1$ 恰有 4 个解 $1,4,11,14$，$r_2=2$；3 的分拆中恰有 2 个部分的只有 $2+1$，所以 $U(\mathbb Z_{15})\cong\mathbb Z_2\times\mathbb Z_4$。
        - 【依据】直接计算；[G-65(iii)(iv)](#g-65)。

- **来源：** [补充题 S6](hw06r-stepwise.md#p-s6)。

### <a id="patch-pool"></a>[PATCH] 常驻反例池

- $\mathbb Z_4\times\mathbb Z_{18}\cong\mathbb Z_2\times\mathbb Z_{36}$（形式不同而同构；$4\nmid18$，前者不是不变因子形式）；$\mathbb Z_6\times\mathbb Z_{12}\not\cong\mathbb Z_2\times\mathbb Z_{36}$（同为 72 阶，最大元素阶分别为 12 与 36）；$\mathbb Z_4\times\mathbb Z_4$ 与 $\mathbb Z_2\times\mathbb Z_8$（$x^2=e$ 的解数都是 4，要再比较最大元素阶）（[G-65](#g-65)）。
- $A_4$：Lagrange 逆命题的反例，说明 [G-66](#g-66) 的"交换"不能删；$S_3$：非交换而对 6 的每个因子都有子群，交换只是充分条件（[G-66](#g-66)）；$V_4$：交换群中同阶子群可以不唯一（[G-66](#g-66)）。
- $S_3$：最大元素阶为 3，而 2 阶元的阶不整除 3（[G-67(i)](#g-67) 需要交换）；$\mathbb Q/\mathbb Z$：元素阶都有限但没有最大值（[G-67(i)](#g-67) 需要有限）。
- $Q_8$：对每个素数 $p$ 至多一个 $p$ 阶子群，却不循环（[G-67(ii)](#g-67) 需要交换，[G-12](#patch-g-12) 补丁）；$Q_8\le\mathbb H^*$：除环乘法群的有限子群不必循环（[G-67(iii)](#g-67) 需要域）；$\mathbb Q^*$：域的乘法群的无限子群不必循环（[G-67(iii)](#g-67)）。
- $U(\mathbb Z_8)\cong\mathbb Z_2\times\mathbb Z_2$、$U(\mathbb Z_{15})\cong\mathbb Z_2\times\mathbb Z_4$：不循环的 $U(\mathbb Z_n)$（[G-61](#patch-g-61) 补丁）。

---

## <a id="skip"></a>3. SKIP

- 无。两道参考题与六道补充题都产出了新卡片或补丁。

---

## <a id="topics"></a>4. 专题小结

### <a id="topic-z"></a>专题 Z：有限交换群的分类与同构判定

- **方法模板：**
  1. 分解 $n=p_1^{a_1}\cdots p_s^{a_s}$。
  2. 每个素数 $p_i$ 取 $a_i$ 的一个分拆，写出初等因子形式；同构类共 $P(a_1)\cdots P(a_s)$ 个。
  3. 化为不变因子：把每个素数的指数从大到小排好，"第一名相乘"得 $d_t$，"第二名相乘"得 $d_{t-1}$……，最后检查 $d_1>1$、$d_1\mid d_2\mid\cdots\mid d_t$。
  4. 判同构：都化成初等因子比较。证同构可以直接用 $\mathbb Z_{ab}\cong\mathbb Z_a\times\mathbb Z_b$（$\gcd(a,b)=1$）拆开再重组；证不同构找不变量：$x^p=e$ 的解数 $p^{r_p}$、最大元素阶 $d_t$、给定阶元素的个数。
  5. 定具体群（如 $U(\mathbb Z_n)$）的类型：先算阶，再数 $x^p=e$ 的解得 $r_p$，在分拆中挑出恰有 $r_p$ 个部分的；不唯一时再比较最大元素阶。
- **易错点：**
  - 不变因子形式要满足整除链（$\mathbb Z_4\times\mathbb Z_{18}$ 不是）。
  - 只能合并、拆分阶互素的因子（$\mathbb Z_2\times\mathbb Z_2\not\cong\mathbb Z_4$）。
  - 列出的各类两两不同构要用唯一性（或用不变量逐对区分）。
  - 只看 $x^p=e$ 的解数可能区分不了（$\mathbb Z_4\times\mathbb Z_4$ 与 $\mathbb Z_2\times\mathbb Z_8$）。
  - 计数只针对**交换**群（8 阶的 $D_4$、$Q_8$ 不在其中）。
- **对应卡片：** [G-65](#g-65)、[G-10](hw06-diff.md#g-10)、[G-24](hw06-diff.md#g-24)、[G-61](hw01-diff.md#g-61)。
- **例题：** [题 (1)](hw06r-stepwise.md#p-1)；[补充题 S1](hw06r-stepwise.md#p-s1)、[S2](hw06r-stepwise.md#p-s2)、[S6](hw06r-stepwise.md#p-s6)；[hw06 (11)](hw06-stepwise.md#p-11)（$\mathbb Z_6\oplus\mathbb Z_9$ 中的 9 阶元）、[hw06 (10)](hw06-stepwise.md#p-10)、[hw06 (13)](hw06-stepwise.md#p-13)（直积因子的交换、重组与逐分量同构）。

### <a id="topic-aa"></a>专题 AA：有限交换群的子群与循环性

- **方法模板：**
  1. 找 $d$ 阶子群（$G$ 有限交换）：对 $\lvert G\rvert$ 归纳（Cauchy 取 $p$ 阶子群 $N$ → 在 $G/N$ 中取 $d/p$ 阶子群 → 对应定理拉回）；或先作 Sylow 分解，在各 Sylow 子群中用 [G-16](../foundations.md#g-16) 取子群再相乘；或在每个循环因子中取子群。
  2. 证有限交换群循环：证最大元素阶等于 $\lvert G\rvert$；或对每个素数 $p$ 证 $x^p=e$ 至多 $p$ 个解 / 至多一个 $p$ 阶子群。
  3. 域的乘法群的有限子群：元素都满足 $x^m=1$（$m$ 为方次数），而它在域中至多 $m$ 个根，所以 $\lvert G\rvert\le m$。
  4. 方次数：若某个元素的阶不整除最大阶，按素数拆开，用"交换 + 阶互素 ⇒ 阶相乘"拼出更大的阶。
- **易错点：**
  - 非交换时三条结论都可能失效：$A_4$（没有 6 阶子群）、$Q_8$（每个素数阶子群唯一却不循环）、$S_3$（元素的阶不都整除最大阶）。
  - 交换群中 $d$ 阶子群存在但不唯一（$V_4$）。
  - 域的乘法群本身无限时不必循环（$\mathbb Q^*$）；除环中的有限子群不必循环（$Q_8\le\mathbb H^*$）。
  - 归纳拉回时 $\lvert H\rvert=\lvert H/N\rvert\lvert N\rvert$。
- **对应卡片：** [G-66](#g-66)、[G-67](#g-67)、[G-12](../lemma-library.md#g-12)、[G-16](../foundations.md#g-16)、[G-36](hw02-diff.md#g-36)、[G-09](../foundations.md#g-09)。
- **例题：** [题 (2)](hw06r-stepwise.md#p-2)；[补充题 S3](hw06r-stepwise.md#p-s3)、[S4](hw06r-stepwise.md#p-s4)、[S5](hw06r-stepwise.md#p-s5)；[hw02 (S3)](hw02-stepwise.md#p-s3)（每个阶至多一个子群 ⇒ 循环，不要求交换）；[hw06 (3)](hw06-stepwise.md#p-3)（$p$-群的元素阶刻画）。

---

## <a id="appendix"></a>附录：8 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw06r-stepwise.md`，其中引用的事实见 `foundations.md`。

<a id="app-1"></a>**(1)** $72=2^3\cdot3^2$。由有限交换群基本定理，72 阶交换群 $G$ 的初等因子中，2 的方幂的指数组成 3 的一个分拆（$3$、$2+1$、$1+1+1$），3 的方幂的指数组成 2 的一个分拆（$2$、$1+1$），两者独立选取，且初等因子相同才同构，所以恰有 $3\times2=6$ 个同构类。第一种表示（初等因子形式）：$\mathbb Z_8\times\mathbb Z_9$，$\mathbb Z_8\times\mathbb Z_3\times\mathbb Z_3$，$\mathbb Z_2\times\mathbb Z_4\times\mathbb Z_9$，$\mathbb Z_2\times\mathbb Z_4\times\mathbb Z_3\times\mathbb Z_3$，$\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_9$，$\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_3\times\mathbb Z_3$。第二种表示（不变因子形式，$d_1\mid d_2\mid\cdots$）：把每个素数的指数从大到小排好、同一名次相乘，并用 $\mathbb Z_a\times\mathbb Z_b\cong\mathbb Z_{ab}$（$\gcd(a,b)=1$）合并，依次得 $\mathbb Z_{72}$，$\mathbb Z_3\times\mathbb Z_{24}$，$\mathbb Z_2\times\mathbb Z_{36}$，$\mathbb Z_6\times\mathbb Z_{12}$，$\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_{18}$，$\mathbb Z_2\times\mathbb Z_6\times\mathbb Z_6$。这 6 个群两两不同构，也可以直接用不变量验证：$x^2=e$ 的解数依次为 $2,2,4,4,8,8$，$x^3=e$ 的解数依次为 $3,9,3,9,3,9$，六对数两两不同。∎（[G-65](#g-65)）

<a id="app-2"></a>**(2)** 对 $\lvert G\rvert$ 作强归纳。$d=1$ 时取 $\{e\}$。设 $d>1$，取 $d$ 的素因子 $p$，则 $p\mid\lvert G\rvert$，由 Cauchy 定理有 $p$ 阶元 $a$，$N=\langle a\rangle$ 是 $p$ 阶子群。$G$ 交换，所以 $N\trianglelefteq G$，$G/N$ 是 $\lvert G\rvert/p$ 阶交换群，且 $\frac dp\mid\frac{\lvert G\rvert}p$。由归纳假设，$G/N$ 有 $\frac dp$ 阶子群 $\bar H$；由对应定理，$H=\pi^{-1}(\bar H)$ 是含 $N$ 的子群，$H/N=\bar H$，$\lvert H\rvert=\lvert H/N\rvert\lvert N\rvert=\frac dp\cdot p=d$。另证一：$G$ 是各 Sylow 子群 $P_i$（$\lvert P_i\rvert=p_i^{a_i}$）的内直积，$d=\prod p_i^{c_i}$（$c_i\le a_i$），由有限 $p$-群有各阶子群（[G-16](../foundations.md#g-16)）取 $H_i\le P_i$，$\lvert H_i\rvert=p_i^{c_i}$，则 $H_1\cdots H_s$ 是 $d$ 阶子群。另证二：由基本定理 $G\cong\prod_k\mathbb Z_{q_k^{e_k}}$，对每个素数 $p$ 把 $v_p(d)$ 拆成不超过各 $e_k$（$q_k=p$）的非负整数 $c_k$ 之和，在 $\mathbb Z_{q_k^{e_k}}$ 中取 $q_k^{c_k}$ 阶子群，它们的直积是 $d$ 阶子群。∎（[G-66](#g-66)）

<a id="app-s1"></a>**(S1)** (a) 4 的分拆为 $4$、$3+1$、$2+2$、$2+1+1$、$1+1+1+1$，所以 $p^4$ 阶交换群恰有 5 类：$\mathbb Z_{p^4}$，$\mathbb Z_p\times\mathbb Z_{p^3}$，$\mathbb Z_{p^2}\times\mathbb Z_{p^2}$，$\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_{p^2}$，$\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_p$（两种形式只差排列）。(b) $P(5)=7$（$5$、$4+1$、$3+2$、$3+1+1$、$2+2+1$、$2+1+1+1$、$1+1+1+1+1$），$P(4)=5$，$P(1)=1$，共 $7\cdot5\cdot1=35$ 类。(c) 若 $n$ 无平方因子，每个素数的指数为 1，只有一种分拆，只有一个同构类，而 $\mathbb Z_n$ 就是其中之一，所以每个 $n$ 阶交换群都同构于 $\mathbb Z_n$。若 $p^2\mid n$，则 $\mathbb Z_p\times\mathbb Z_{n/p}$ 是 $n$ 阶交换群，两个因子非平凡且 $p\mid\gcd(p,n/p)$，由直积循环判据它不循环。∎（[G-65](#g-65)）

<a id="app-s2"></a>**(S2)** (a) $\mathbb Z_6\cong\mathbb Z_2\times\mathbb Z_3$，$\mathbb Z_{20}\cong\mathbb Z_4\times\mathbb Z_5$，$\mathbb Z_{12}\cong\mathbb Z_4\times\mathbb Z_3$，$\mathbb Z_{10}\cong\mathbb Z_2\times\mathbb Z_5$，两边都同构于 $\mathbb Z_2\times\mathbb Z_3\times\mathbb Z_4\times\mathbb Z_5$，所以同构（不变因子形式为 $\mathbb Z_2\times\mathbb Z_{60}$）。(b) 不同构：$\mathbb Z_6\times\mathbb Z_{12}$ 中元素 $(x,y)$ 的阶为 $\operatorname{lcm}(\operatorname{ord}x,\operatorname{ord}y)$，整除 $\operatorname{lcm}(6,12)=12$；而 $\mathbb Z_2\times\mathbb Z_{36}$ 中 $(0,1)$ 的阶为 36；同构保持元素的阶。（初等因子分别为 $2,4,3,3$ 与 $2,4,9$。）(c) 同构：$\mathbb Z_{18}\cong\mathbb Z_2\times\mathbb Z_9$，$\mathbb Z_{36}\cong\mathbb Z_4\times\mathbb Z_9$，所以 $\mathbb Z_4\times\mathbb Z_{18}\cong\mathbb Z_4\times\mathbb Z_2\times\mathbb Z_9\cong\mathbb Z_2\times(\mathbb Z_4\times\mathbb Z_9)\cong\mathbb Z_2\times\mathbb Z_{36}$。∎（[G-65](#g-65)）

<a id="app-s3"></a>**(S3)** (i)⇒(iii)：循环群对每个正整数至多有一个该阶的子群。(iii)⇒(ii)：若 $x^p=e$、$x\neq e$，则 $\langle x\rangle$ 是 $p$ 阶子群，按 (iii) 都等于同一个 $P$，所以全部解都在 $P$ 中，至多 $p$ 个；没有 $p$ 阶子群时只有解 $e$。(ii)⇒(i)：由基本定理，$x^p=e$ 的解数为 $p^{r_p}$（$r_p$ 为 $p$ 的初等因子个数），$p^{r_p}\le p$ 给出 $r_p\le1$，所以 $G\cong\prod_{p\mid\lvert G\rvert}\mathbb Z_{p^{a_p}}\cong\mathbb Z_{\lvert G\rvert}$。非交换反例：$Q_8$ 唯一的 2 阶元是 $-1$，只有一个 2 阶子群，没有奇素数阶子群，但元素阶至多为 4，不循环。∎（[G-67](#g-67)、[G-12](#patch-g-12) 补丁）

<a id="app-s4"></a>**(S4)** $F$ 的乘法交换，所以 $G$ 是有限交换群。对每个素数 $p$，$G$ 中 $x^p=1$ 的解都是非零多项式 $x^p-1\in F[x]$ 的根，在域中至多 $p$ 个，由[补充题 S3](hw06r-stepwise.md#p-s3) 的 (ii)⇒(i)，$G$ 循环。另证一：对每个 $d\mid\lvert G\rvert$，$x^d=1$ 在 $F$ 中至多 $d$ 个根，由方程根数循环判据 $G$ 循环。另证二：设 $m$ 是 $G$ 中元素阶的最大值，由[补充题 S5](hw06r-stepwise.md#p-s5) 的 (a)，$G$ 的元素都是 $x^m-1$ 的根，所以 $\lvert G\rvert\le m\le\lvert G\rvert$，再由[补充题 S5](hw06r-stepwise.md#p-s5) 的 (b)，$G$ 循环。$p$ 为素数时 $\mathbb Z_p$ 是域，$U(\mathbb Z_p)=\mathbb Z_p\setminus\{0\}$ 循环。∎（[G-67](#g-67)、[G-12](#patch-g-12) 补丁）

<a id="app-s5"></a>**(S5)** (a) 取 $\operatorname{ord}a=m$。若有 $x$ 使 $k=\operatorname{ord}x\nmid m$，取素数 $p$ 使 $s=v_p(k)>j=v_p(m)$，写 $k=p^sk'$、$m=p^jm'$（$p\nmid k'm'$）。$b=x^{k'}$ 的阶为 $p^s$，$c=a^{p^j}$ 的阶为 $m'$，二者交换且阶互素，所以 $\operatorname{ord}(bc)=p^sm'>m$，矛盾。(b) 循环时生成元的阶为 $\lvert G\rvert$，而元素的阶都不超过 $\lvert G\rvert$；反之 $\operatorname{ord}a=\lvert G\rvert$ 时 $\langle a\rangle=G$。(c) $S_3$ 中元素的阶为 1、2、3，最大值为 3，而 $(1\,2)$ 的阶 2 不整除 3。∎（[G-67](#g-67)）

<a id="app-s6"></a>**(S6)** $U(\mathbb Z_n)$ 是 $\varphi(n)$ 阶交换群。$\varphi(9)=6$ 无平方因子，所以 $U(\mathbb Z_9)\cong\mathbb Z_6$（$[2]$ 的阶为 6）。$U(\mathbb Z_8)=\{1,3,5,7\}$，$3^2\equiv5^2\equiv7^2\equiv1\pmod8$，$x^2=1$ 有 4 个解，2 的初等因子有 2 个，指数组成 2 的分拆 $1+1$，所以 $U(\mathbb Z_8)\cong\mathbb Z_2\times\mathbb Z_2$。$U(\mathbb Z_{15})=\{1,2,4,7,8,11,13,14\}$，模 15 的平方依次为 $1,4,1,4,4,1,4,1$，$x^2=1$ 恰有 4 个解，2 的初等因子有 2 个，指数组成 3 的分拆 $2+1$，所以 $U(\mathbb Z_{15})\cong\mathbb Z_2\times\mathbb Z_4$（例如 $[2]$ 的阶为 4）。∎（[G-61](#patch-g-61) 的 v0.10 补丁、[G-65](#g-65)）
