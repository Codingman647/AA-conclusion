# 第七、八次作业之间的参考题 · 中层引理 Diff（对 v0.10：G-01~G-67）

> 输入：第七次作业（11-19）与第八次作业（12-03）之间的一次作业。这次作业没有硬性要求提交，只给了 2 道参考题（环论）：(1) 标为选做题，出自第十四届全国大学生数学竞赛决赛（2023 年 5 月）；(2) 附有提示"有限维线性空间的线性变换是单射当且仅当它是满射"。只有题目、没有解答，所以先给出严谨证明（见附录）再提取。题单没有写日期，按内容（接在第七次作业的环论之后、第八次作业的域扩张之前）排在第七次作业之后，批次记为 hw07r（r 表示参考题）。另补经典题 6 道（S1~S6，题面见下，按专题分组）。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×3（G-68~G-70；G-68、G-69 新开【有限生成理想 / 满自同态】一节，G-70 入【零因子 / 单位 / 有限环】）｜PATCH ×1（常驻反例池）｜SKIP 0 项｜专题 2 个（AB、AC，见 §4）。
> 每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。`foundations.md` 新增 F-46（任意环中生成的理想与理想升链）；§0 的环论定义补充"子集生成的理想、有限生成理想"。其余 G-xx 的证明见各卡片所在的批次。
> 编号说明：本批在第六、七次作业之间的参考题（v0.10）之后并入，记为 v0.11，卡片为 G-68~G-70，专题为 AB、AC。
> 环论约定（`conventions.md` C.11）：环不要求含幺、交换；"理想"指双边理想。原题 (1) 中的"环"按此约定理解，证明不用单位元与交换性。

## <a id="supplement"></a>补充题（经典题，非作业原题）

按专题分组：每组先列出属于该专题的原题，再写出补充题的完整题面。本批专题为 AB、AC，接 hw06r 的 Z、AA。

- **专题 AB　理想的有限生成与环的满自同态**（原题：[题 (1)](hw07r-stepwise.md#p-1)）
  - **(S1)** 设 $R$ 是环。证明：$R$ 的每个理想都有限生成，当且仅当 $R$ 的每个理想升链 $I_1\subseteq I_2\subseteq\cdots$ 都在有限步后稳定（即存在 $N$，使 $n\ge N$ 时 $I_n=I_N$）。
  - **(S2)** 设 $K$ 是域。(a) 证明 $K[x]$ 的每个理想都是主理想，从而都有限生成。(b) 证明 $\phi:K[x]\to K[x]$，$f(x)\mapsto f(x^2)$ 是单的环同态，但不是满射。由此说明：在[题 (1)](hw07r-stepwise.md#p-1) 的条件下，单的环自同态未必是满射。
  - **(S3)** 设 $F$ 是域，$R=F^{\mathbb N}$ 为 $F$ 中元素组成的全体序列 $(a_0,a_1,a_2,\dots)$，按分量相加、相乘。(a) 证明左移 $\sigma(a_0,a_1,a_2,\dots)=(a_1,a_2,a_3,\dots)$ 是满的环同态，但不是单射。(b) 由此说明 $R$ 有不是有限生成的理想，并具体写出一个。
- **专题 AC　整环何时是域**（原题：[题 (2)](hw07r-stepwise.md#p-2)）
  - **(S4)** 证明：只有有限个理想的整环是域。并举例说明"整环"不能换成"交换含幺环"。
  - **(S5)** 设 $E/F$ 是域扩张，$[E:F]<\infty$，$R$ 是 $E$ 的子环且 $F\subseteq R$。证明 $R$ 是域。并举例说明 $[E:F]=\infty$ 时结论未必成立。
  - **(S6)** 设 $D$ 是含幺环，$1\neq0$，$D$ 没有零因子；$F\subseteq D$ 是 $D$ 的子环，并且 $F$ 在 $D$ 的运算下是域。若 $D$ 在数乘 $(c,x)\mapsto cx$（$c\in F$）下是有限维的左 $F$-线性空间，证明 $D$ 是除环。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | 核链 $\ker f\subseteq\ker f^2\subseteq\cdots$ 是理想升链；并集有限生成 ⇒ 在第 $N$ 步稳定；$a\in\ker f$ 写成 $f^N(b)$，$b\in\ker f^{N+1}=\ker f^N$，$a=0$ | 升链之并是理想；有限个生成元落在链的同一项；满射用来把 $a$ 拉回成 $f^N(b)$ | ADD [G-68](#g-68)、[G-69](#g-69) |
| <a id="tbl-2"></a>(2) | $1_F=1_R$；$x\mapsto ax$ 是 $F$-线性单射 ⇒（有限维）满 ⇒ $ab=1$ | 整环中非零幂等元只有 1；$F$-线性要用交换 | ADD [G-70](#g-70) |
| <a id="tbl-s1"></a>(S1) | （⇒）同 (1)；（⇐）若 $I$ 不是有限生成的，用选择公理对每个有限子集 $T$ 取 $c(T)\in I\setminus(T)$，递归得严格升链 | $(T)\subseteq I$ 且 $(T)\neq I$；选择公理只用一次，其余是递归定义 | 并入 [G-68](#g-68) |
| <a id="tbl-s2"></a>(S2) | (a) 取 $I$ 中次数最小的非零多项式，带余除法；(b) 代入 $x^2$，比较系数 | 像中只有偶次项 | 并入 [G-68](#g-68)、[G-69](#g-69) |
| <a id="tbl-s3"></a>(S3) | 左移逐分量保持运算；$\ker\sigma^n$ 严格递增；有限支撑序列组成的理想是这条链之并 | [题 (1)](hw07r-stepwise.md#p-1) 的逆否：满而不单 ⇒ 有理想不是有限生成的 | 并入 [G-68](#g-68)、[G-69](#g-69) |
| <a id="tbl-s4"></a>(S4) | $(a)\supseteq(a^2)\supseteq\cdots$ 只有有限个不同 ⇒ $(a^m)=(a^n)$ ⇒ $a^m=a^nr$ ⇒ 消去 $a^m$ | $a^m\neq0$ 要用整环；$m<n$ | 并入 [G-70](#g-70) |
| <a id="tbl-s5"></a>(S5) | $R$ 是含 1 的整环，又是 $E$ 的 $F$-子空间，维数不超过 $[E:F]$ | 子环含 $F$ 从而含 1 | 并入 [G-70](#g-70) |
| <a id="tbl-s6"></a>(S6) | 右乘 $x\mapsto xa$ 是左 $F$-线性单射 ⇒ 满 ⇒ $ca=1$；$c$ 也有左逆 $d$，$d=a$ | 非交换时左乘未必 $F$-线性，改用右乘；左逆的左逆等于自身 | 并入 [G-70](#g-70) |

---

## 1. ADD

### <a id="g-68"></a>[ADD] G-68 [理想 / 有限生成] 理想都有限生成 ⇔ 理想升链稳定；生成元落在链的某一项
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-68)

<details><summary>被引用于 19 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07r Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (S1)](#tbl-s1) · [拆解表 (S2)](#tbl-s2) · [拆解表 (S3)](#tbl-s3) · [G-69 卡](#g-69) · [G-69 卡 第 4 步](#g-69-4) · [G-69 卡 第 5 步](#g-69-5) · [G-69 卡 第 6 步](#g-69-6) · [反例池补丁](#patch-pool) · [专题 AB](#topic-ab) · [附录 (1)](#app-1) · [附录 (S1)](#app-s1) · [附录 (S2)](#app-s2) · [附录 (S3)](#app-s3)

**hw07r 逐步**：[(1)](hw07r-stepwise.md#p-1) · [(S1)](hw07r-stepwise.md#p-s1) · [(S2)](hw07r-stepwise.md#p-s2) · [(S3)](hw07r-stepwise.md#p-s3)

</details>
<!-- gen:end -->


- **精确命题：** 设 $R$ 是环（不要求交换、含幺），$(S)$ 表示含 $S$ 的最小理想（[F-46](../foundations.md#f-46)），$I$ 有限生成指存在有限集 $S$ 使 $I=(S)$。
  - (i)（关键引理）若 $I_1\subseteq I_2\subseteq\cdots$ 是理想升链，且 $I=\bigcup_nI_n$ 有限生成，则存在 $N$ 使 $I=I_N$，从而 $n\ge N$ 时 $I_n=I_N$。
  - (ii)（Noether 条件）$R$ 的每个理想都有限生成 $\iff$ $R$ 的每个理想升链都在有限步后稳定。（"⇐"用选择公理。）
  - (iii)（例）$\mathbb Z$ 与域 $K$ 上的 $K[x]$ 的理想都是主理想，从而有限生成；域、有限环的理想都有限生成。
  - (iv)（反例）$F$ 为域时，$F^{\mathbb N}$（逐分量运算）中有限支撑序列组成的理想 $\bigcup_nI_n$（$I_n=\{a:k\ge n\Rightarrow a_k=0\}$）不是有限生成的。
- **考场触发信号：** "$R$ 的任意理想都有限生成"（Noether 环）；"理想升链 $I_1\subseteq I_2\subseteq\cdots$ 必稳定"；"证明某个理想不是有限生成的"；"主理想整环的理想有限生成"；证明中出现递增的 $\ker f^n$ 或 $\operatorname{Ann}(a^n)$ 之类的链。
- **一句话复现锚点：** 链之并还是理想；它的有限个生成元各自落在链的某一项，取下标最大的那一项，它包含全部生成元，从而包含整个并集，链从这里停住。

- **详细证明：**

    **(i)**

    1. <a id="g-68-1"></a>$I=\bigcup_nI_n$ 是理想。设 $I=(S)$，$S=\{s_1,\dots,s_k\}$，$s_i\in I_{n_i}$；令 $N=\max_in_i$（$k=0$ 时取 $N=1$），则 $S\subseteq I_N$。
        - 【依据】[F-46(iii)](../foundations.md#f-46)（升链之并是理想）；升链的定义（$I_{n_i}\subseteq I_N$）。
    2. <a id="g-68-2"></a>$I_N$ 是含 $S$ 的理想，所以 $I=(S)\subseteq I_N\subseteq I$；对 $n\ge N$，$I_N\subseteq I_n\subseteq I=I_N$。
        - 【依据】[F-46(ii)](../foundations.md#f-46)（$(S)$ 含于每个含 $S$ 的理想）；第 1 步。

    **(ii)**

    3. <a id="g-68-3"></a>（⇒）对任意升链，$\bigcup_nI_n$ 是理想，按假设有限生成，由 (i) 链在第 $N$ 步稳定。
        - 【依据】[F-46(iii)](../foundations.md#f-46)；第 1、2 步。
    4. <a id="g-68-4"></a>（⇐）设理想 $I$ 不是有限生成的。对 $I$ 的每个有限子集 $T$，$(T)\subseteq I$ 且 $(T)\neq I$，所以 $I\setminus(T)\neq\varnothing$；由选择公理取 $c(T)\in I\setminus(T)$。
        - 【依据】[F-46(ii)](../foundations.md#f-46)（$I$ 是含 $T$ 的理想）；$I$ 不是有限生成的；§0 选择公理。
    5. <a id="g-68-5"></a>递归定义 $a_1=c(\varnothing)$，$a_{n+1}=c(\{a_1,\dots,a_n\})$，令 $J_n=(\{a_1,\dots,a_n\})$。则 $J_n\subseteq J_{n+1}$，且 $a_{n+1}\in J_{n+1}\setminus J_n$，所以 $J_1\subsetneq J_2\subsetneq\cdots$ 不稳定，与假设矛盾。
        - 【依据】[F-46(ii)](../foundations.md#f-46)（$S\subseteq T\Rightarrow(S)\subseteq(T)$；$a_{n+1}\in(\{a_1,\dots,a_{n+1}\})$）；$c$ 的取法。

    **(iii)**

    6. <a id="g-68-6"></a>$K[x]$：设 $I\neq\{0\}$，取 $I$ 中次数最小的非零多项式 $p$。对 $f\in I$，$f=qp+r$，$r=0$ 或 $\deg r<\deg p$；$r=f-qp\in I$，由 $p$ 的最小性 $r=0$。所以 $I=pK[x]=(p)$；$I=\{0\}=(0)$。
        - 【依据】§0 域与多项式的常用事实（带余除法）；理想对减法与乘法封闭；[F-39(i)](../foundations.md#f-39)（$(p)=pK[x]$ 是含 $p$ 的最小理想）。
    7. <a id="g-68-7"></a>$\mathbb Z$ 的理想为 $m\mathbb Z=(m)$；域只有理想 $\{0\}=(0)$ 与 $K=(1)$；有限环的理想 $I$ 满足 $I=(I)$，$I$ 是有限集。主理想 $(a)$ 由一个元素生成。
        - 【依据】[F-41(i)](../foundations.md#f-41)；[G-54](hw07-diff.md#g-54)（交换含幺环是域 $\iff$ 理想只有两个）；[F-46(ii)](../foundations.md#f-46)（理想 $I$ 是含 $I$ 的最小理想，$(I)=I$）、(iv)。

    **(iv)**

    8. $I_n$ 是理想（与任意序列逐分量相乘仍在 $n$ 以后为 0），$I_n\subseteq I_{n+1}$；记 $e_n$ 为第 $n$ 个分量为 1、其余为 0 的序列，则 $e_n\in I_{n+1}\setminus I_n$。若 $I=\bigcup_nI_n$ 有限生成，由 (i) 有 $I=I_N$，但 $e_N\in I\setminus I_N$，矛盾。
        - 【依据】理想判别法；逐分量运算；第 1、2 步。

- **隐藏胶水与易错点：**
  - ① 一般环中"由 $S$ 生成的理想"按"含 $S$ 的最小理想"理解（[F-46](../foundations.md#f-46)）；不含幺、不交换时它不一定是 $\sum a_iR$，但证明只用到最小性。
  - ② 关键是"有限"：有限个生成元才能取到下标的最大值；无穷个生成元的下标可以无界。
  - ③ 升链之并是理想要用"链"：两个理想之并一般不是理想（$2\mathbb Z\cup3\mathbb Z$，[G-53](hw07-diff.md#g-53)）。
  - ④（⇐）方向不能写成"不断取元素"了事：要先对一切有限子集 $T$ 同时选好 $c(T)$（选择公理），再递归。
  - ⑤ 子环不继承这一性质：域 $\mathbb Q(x_1,x_2,\dots)$ 只有两个理想，都有限生成，而它的子环 $\mathbb Q[x_1,x_2,\dots]$（无穷多个变元的多项式环）有不是有限生成的理想（只举不证）。
- **条件边界与典型反例：**
  - $F^{\mathbb N}$ 中有限支撑序列组成的理想不是有限生成的，$I_1\subsetneq I_2\subsetneq\cdots$ 不稳定。
  - 多项式环 $\mathbb Q[x_1,x_2,\dots]$ 中 $(x_1)\subsetneq(x_1,x_2)\subsetneq\cdots$ 不稳定（只举不证）。
- **来源溯源：** [题 (1)](hw07r-stepwise.md#p-1)；[补充题 S1](hw07r-stepwise.md#p-s1)、[S2](hw07r-stepwise.md#p-s2)、[S3](hw07r-stepwise.md#p-s3)。

### <a id="g-69"></a>[ADD] G-69 [环同态 / 满自同态] 理想都有限生成的环，其满自同态是同构（核链稳定）
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-69)

<details><summary>被引用于 12 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07r Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (S2)](#tbl-s2) · [拆解表 (S3)](#tbl-s3) · [反例池补丁](#patch-pool) · [专题 AB](#topic-ab) · [附录 (1)](#app-1) · [附录 (S2)](#app-s2) · [附录 (S3)](#app-s3)

**hw07r 逐步**：[(1)](hw07r-stepwise.md#p-1) · [(S2)](hw07r-stepwise.md#p-s2) · [(S3)](hw07r-stepwise.md#p-s3)

</details>
<!-- gen:end -->


- **精确命题：** 设 $R$ 是环（不要求交换、含幺），$f:R\to R$ 是满的环同态。
  - (i)（核链）$\ker f\subseteq\ker f^2\subseteq\cdots$ 是理想升链；若存在 $N$ 使 $\ker f^N=\ker f^{N+1}$，则 $f$ 是单射，从而是环同构。
  - (ii)（竞赛题）若 $R$ 的每个理想都有限生成（等价地，理想升链都稳定，[G-68](#g-68)），则 $R$ 的每个满的环自同态都是环同构。特别地，有限环、域、$\mathbb Z$、$K[x]$ 都满足这一条件。
  - (iii)（方向不能反）$K$ 为域时，$K[x]$ 的理想都有限生成，而 $f(x)\mapsto f(x^2)$ 是单而不满的环同态。
  - (iv)（条件不能删）$F^{\mathbb N}$ 上的左移 $\sigma$ 是满而不单的保幺环同态，$\ker\sigma^n=I_n$ 严格递增。
- **考场触发信号：** "环 $R$ 到自身的满同态一定是同构"；"Noether 环的满自同态是单射"；"任意理想有限生成"与自同态同时出现；要证明"满 ⇒ 单"而手头没有有限性或有限维。
- **一句话复现锚点：** 看核链 $\ker f^n$：它递增，由有限生成在第 $N$ 步停住；对 $a\in\ker f$，用 $f^N$ 满把 $a$ 写成 $f^N(b)$，则 $f^{N+1}(b)=f(a)=0$，$b\in\ker f^{N+1}=\ker f^N$，所以 $a=f^N(b)=0$。

- **详细证明：**

    **(i)**

    1. 对 $n\ge1$，$f^n=f\circ\cdots\circ f$ 是满的环同态，$K_n=\ker f^n$ 是理想；若 $f^n(x)=0$，则 $f^{n+1}(x)=f(0)=0$，所以 $K_n\subseteq K_{n+1}$。
        - 【依据】环同态的复合是环同态；满射的复合是满射（§0 映射）；环同态的核是理想（§0 环论）；$f(0)=0$。
    2. 设 $K_N=K_{N+1}$，$a\in\ker f$。由 $f^N$ 满，有 $b$ 使 $a=f^N(b)$；$f^{N+1}(b)=f(a)=0$，所以 $b\in K_{N+1}=K_N$，$a=f^N(b)=0$。
        - 【依据】第 1 步。
    3. $\ker f=\{0\}$，所以 $f$ 是单射；$f$ 既单又满，是保持加法与乘法的双射，即环同构。
        - 【依据】环同态单射 $\iff$ 核为 $\{0\}$（§0 环论）；环同构的定义。

    **(ii)**

    4. <a id="g-69-4"></a>$\bigcup_nK_n$ 是理想，按假设有限生成，由 [G-68(i)](#g-68) 存在 $N$ 使 $K_N=K_{N+1}$；由 (i)，$f$ 是环同构。有限环、域、$\mathbb Z$、$K[x]$ 的理想都有限生成。
        - 【依据】[F-46(iii)](../foundations.md#f-46)；[G-68(i)](#g-68)、(iii)；第 1~3 步。

    **(iii)**

    5. <a id="g-69-5"></a>$\phi(f)=f(x^2)$ 是把 $x$ 代入为 $x^2$，保持加法与乘法；$\phi\big(\sum a_ix^i\big)=\sum a_ix^{2i}$，它为 0 时各 $a_i=0$，所以 $\phi$ 单；像中多项式的奇数次系数都是 0，而 $x$ 的一次项系数为 1，所以 $x\notin\operatorname{Im}\phi$，$\phi$ 不满。
        - 【依据】§0 域与多项式的常用事实（代入保持运算；系数比较）；[G-68(iii)](#g-68)。

    **(iv)**

    6. <a id="g-69-6"></a>$\sigma$ 逐分量保持加法与乘法，$\sigma(1,1,\dots)=(1,1,\dots)$；$(b_0,b_1,\dots)=\sigma(0,b_0,b_1,\dots)$，所以 $\sigma$ 满；$\sigma(e_0)=0$，$e_0\neq0$，所以 $\sigma$ 不单。$\sigma^n(a)=(a_n,a_{n+1},\dots)$，所以 $\ker\sigma^n=\{a:k\ge n\Rightarrow a_k=0\}=I_n$，$e_n\in I_{n+1}\setminus I_n$，严格递增。
        - 【依据】逐分量运算；直接计算；[G-68(iv)](#g-68) 的记号。

- **隐藏胶水与易错点：**
  - ① 满射只用在一处：把 $a\in\ker f$ 写成 $f^N(b)$。核链递增并在某一步停住，对理想都有限生成的环上的任意自同态都成立，与满不满无关。
  - ② 证明只用核链稳定，不用单位元、交换性，也不用 $f(1)=1$；按 C.11，"环"不要求含幺。
  - ③ 只能"满 ⇒ 单"，不能"单 ⇒ 满"：$K[x]$ 上 $f(x)\mapsto f(x^2)$。对比有限集、有限维空间（[G-60](hw01-diff.md#g-60)）中两个方向都成立。
  - ④ 核链与像链不同：$\operatorname{Im}f^n$ 恒为 $R$，提供信息的是核链。
  - ⑤ 结论是环同构，逆映射自动是环同态（§0：环同构的逆映射是环同构）。
- **条件边界与典型反例：**
  - 删"理想有限生成"：$F^{\mathbb N}$ 上的左移 $\sigma$（满而不单）。
  - 方向不能反：$K[x]$ 上 $f(x)\mapsto f(x^2)$（单而不满）。
- **来源溯源：** [题 (1)](hw07r-stepwise.md#p-1)；[补充题 S2](hw07r-stepwise.md#p-s2)、[S3](hw07r-stepwise.md#p-s3)。

### <a id="g-70"></a>[ADD] G-70 [整环 / 域] 整环何时是域：在子域上有限维、只有有限个理想；有限维无零因子环是除环
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-70)

<details><summary>被引用于 15 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw07r Diff**：[拆解表 (2)](#tbl-2) · [拆解表 (S4)](#tbl-s4) · [拆解表 (S5)](#tbl-s5) · [拆解表 (S6)](#tbl-s6) · [反例池补丁](#patch-pool) · [专题 AC](#topic-ac) · [附录 (2)](#app-2) · [附录 (S4)](#app-s4) · [附录 (S5)](#app-s5) · [附录 (S6)](#app-s6)

**hw07r 逐步**：[(2)](hw07r-stepwise.md#p-2) · [(S4)](hw07r-stepwise.md#p-s4) · [(S5)](hw07r-stepwise.md#p-s5) · [(S6)](hw07r-stepwise.md#p-s6)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i) 设 $R$ 是整环，$F\subseteq R$ 是子环且在 $R$ 的运算下是域。则 $1_F=1_R$；若 $R$ 作为 $F$-线性空间有限维，则 $R$ 是域。
  - (ii)（非交换版）设 $D$ 是含幺环，$1\neq0$，没有零因子；$F\subseteq D$ 是子环且是域。则 $1_F=1_D$；若 $D$ 作为左 $F$-线性空间有限维，则 $D$ 是除环（例：$\mathbb H$ 在 $\mathbb R$ 上 4 维）。
  - (iii) 只有有限个理想的整环是域；特别地，有限整环是域（[G-58](hw07-diff.md#g-58) 的另证）。
  - (iv)（推论）$E/F$ 是有限扩张，$R$ 是 $E$ 的子环且 $F\subseteq R$ ⇒ $R$ 是域。
- **考场触发信号：** "包含域 $F$ 的整环，在 $F$ 上有限维，证明是域"；"有限维代数无零因子 ⇒ 除环"；"整环只有有限个理想"；"有限扩张中包含基域的子环是子域"；"$F[u]$（$u$ 代数）是域"。
- **一句话复现锚点：** 消去律 ⇒ $x\mapsto ax$（非交换时用 $x\mapsto xa$）单 ⇒（有限维）满 ⇒ $ab=1$；理想有限 ⇒ $(a^m)=(a^n)$ ⇒ $a^m=a^nr$ ⇒ 消去 $a^m$ 得 $1=a\cdot a^{n-m-1}r$。

- **详细证明：**

    **(i)**

    1. 记 $e=1_F$，则 $e\neq0$，$e^2=e$，所以 $e(e-1_R)=0$；$R$ 没有零因子，$e-1_R=0$，即 $1_F=1_R$。
        - 【依据】域的定义（$1\neq0$）；分配律；整环的定义（非零元之积非零）。
    2. 数乘 $(c,x)\mapsto cx$ 使 $R$ 成为 $F$-线性空间：$c(x+y)=cx+cy$，$(c+d)x=cx+dx$，$(cd)x=c(dx)$，$1_Fx=x$。
        - 【依据】分配律、结合律；第 1 步。
    3. 设 $a\in R$，$a\neq0$，$L_a(x)=ax$。$L_a(x+y)=L_a(x)+L_a(y)$，$L_a(cx)=(ac)x=(ca)x=cL_a(x)$，所以 $L_a$ 是 $F$-线性的；$ax=0\Rightarrow x=0$，所以 $L_a$ 单。
        - 【依据】分配律、结合律；$R$ 交换；整环没有零因子。
    4. <a id="g-70-4"></a>$R$ 有限维，所以 $L_a$ 满，有 $b$ 使 $ab=1$；$R$ 交换，$ba=1$。所以非零元都可逆，$R$（交换，$1\neq0$）是域。
        - 【依据】[G-60(ii)](hw01-diff.md#g-60)（有限维空间上的线性变换单 ⇔ 满）；域的定义。

    **(ii)**

    5. 与第 1、2 步相同，$1_F=1_D$，$D$ 是左 $F$-线性空间（只用到 $D$ 没有零因子与结合律、分配律）。
        - 【依据】第 1、2 步的论证。
    6. <a id="g-70-6"></a>设 $a\neq0$，$R_a(x)=xa$。$R_a(cx+y)=(cx+y)a=c(xa)+ya$，所以 $R_a$ 是左 $F$-线性的；$xa=0\Rightarrow x=0$，$R_a$ 单；有限维，所以 $R_a$ 满，有 $c$ 使 $ca=1$。
        - 【依据】结合律、分配律；$D$ 没有零因子；[G-60(ii)](hw01-diff.md#g-60)。
    7. <a id="g-70-7"></a>$c\neq0$（否则 $1=0\cdot a=0$），对 $c$ 用第 6 步得 $d$ 使 $dc=1$；$d=d(ca)=(dc)a=a$，所以 $ac=1$。$a$ 可逆，$D$ 是除环。
        - 【依据】[F-37(i)](../foundations.md#f-37)（$0a=0$）；$1\neq0$；结合律；除环的定义。

    **(iii)**

    8. <a id="g-70-8"></a>设 $R$ 是只有有限个理想的整环，$a\neq0$。主理想 $(a),(a^2),\dots$ 只取有限个值，所以有 $m<n$ 使 $(a^m)=(a^n)$，于是 $a^m=a^nr$（$r\in R$）。
        - 【依据】§0 有限集计数（抽屉原理）；[F-39(ii)](../foundations.md#f-39)（$b\in(a)\iff b=ar$）。
    9. $a^m(1-a^{n-m}r)=0$，而 $a^m\neq0$，所以 $1=a\cdot(a^{n-m-1}r)$，$a$ 是单位。$R$ 是域。有限整环只有有限个子集，从而只有有限个理想。
        - 【依据】整环没有零因子（$a\neq0\Rightarrow a^m\neq0$）；$n-m-1\ge0$；交换；域的定义。

    **(iv)**

    10. <a id="g-70-10"></a>$1\in F\subseteq R$；$R$ 交换、没有零因子（$E$ 是域），所以 $R$ 是整环；$R$ 对加法与 $F$ 中元素的乘法封闭，是 $E$ 的 $F$-子空间，$\dim_FR\le[E:F]<\infty$。由 (i)，$R$ 是域。
        - 【依据】子环的定义；[F-38(iv)](../foundations.md#f-38)（域是整环）；§0 线性代数（有限维空间的子空间也有限维）；第 1~4 步。

- **隐藏胶水与易错点：**
  - ① "包含域 $F$"时要先验证 $1_F=1_R$（整环中非零的幂等元只有 1），否则 $R$ 未必是 $F$-线性空间（$1_Fx=x$ 不一定成立）。
  - ② $x\mapsto ax$ 的 $F$-线性要用交换（$a(cx)=c(ax)$）；非交换时改用右乘 $x\mapsto xa$，它总是左 $F$-线性的。
  - ③ 有限维只用在"单 ⇒ 满"这一步（[G-60](hw01-diff.md#g-60)）。
  - ④ 非交换情形得到左逆 $c$ 后，还要用"$c$ 的左逆 $d$ 等于 $a$"推出 $ac=1$。
  - ⑤ (iii) 中消去 $a^m$ 需要整环；"有限个理想"比"有限"弱得多（例如 $\mathbb Q$ 无限，理想只有两个）。
- **条件边界与典型反例：**
  - 删"有限维"：$\mathbb Q[x]$ 含域 $\mathbb Q$，是整环而不是域（$\dim_{\mathbb Q}\mathbb Q[x]=\infty$）；(iv) 中 $\mathbb Q\subseteq\mathbb Q[x]\subseteq\mathbb Q(x)$，$[\mathbb Q(x):\mathbb Q]=\infty$。
  - 删"无零因子"：$F\times F$（2 维，$(1,0)(0,1)=0$）、$M_2(\mathbb R)$（4 维，不是除环）。
  - (iii) 删"整环"：$\mathbb Z_4$（理想只有 $\{0\},\langle2\rangle,\mathbb Z_4$，不是域）；删"有限个理想"：$\mathbb Z$。
- **来源溯源：** [题 (2)](hw07r-stepwise.md#p-2)；[补充题 S4](hw07r-stepwise.md#p-s4)、[S5](hw07r-stepwise.md#p-s5)、[S6](hw07r-stepwise.md#p-s6)。

---

## 2. PATCH

### <a id="patch-pool"></a>[PATCH] 常驻反例池

- $F^{\mathbb N}$（$F$ 为域，逐分量运算）：左移 $\sigma$ 是满而不单的保幺环同态，$\ker\sigma^n$ 严格递增；有限支撑序列组成的理想不是有限生成的（[G-68](#g-68)、[G-69](#g-69)）。
- $K[x]$（$K$ 为域）上 $f(x)\mapsto f(x^2)$：理想都有限生成的环上单而不满的环自同态（[G-69](#g-69)）。
- $\mathbb Q[x_1,x_2,\dots]$：$(x_1)\subsetneq(x_1,x_2)\subsetneq\cdots$ 不稳定，且是域 $\mathbb Q(x_1,x_2,\dots)$ 的子环（理想的有限生成性不传给子环，只举不证，[G-68](#g-68)）。
- $\mathbb Q[x]\subseteq\mathbb Q(x)$：含域 $\mathbb Q$ 的无限维整环，不是域（[G-70](#g-70) 删"有限维"）；$F\times F$、$M_2(\mathbb R)$：有限维而有零因子，不是域（除环）（[G-70](#g-70)）。
- $\mathbb Z_4$：只有 3 个理想的交换含幺环，不是域（[G-70(iii)](#g-70) 需要整环）；$\mathbb Z$：整环，理想无限多，不是域（[G-70](#g-70)）。

---

## <a id="skip"></a>3. SKIP

- 无。两道参考题与六道补充题都产出了新卡片。

---

## <a id="topics"></a>4. 专题小结

### <a id="topic-ab"></a>专题 AB：理想的有限生成与环的满自同态

- **方法模板：**
  1. 证"满 ⇒ 单"：看核链 $\ker f\subseteq\ker f^2\subseteq\cdots$，用有限生成（升链条件）让它在第 $N$ 步停住，再用 $f^N$ 满把 $a\in\ker f$ 拉回。
  2. 用"有限生成"：链之并是理想 → 有限个生成元各在链的某一项 → 取最大下标。
  3. 证某个理想不是有限生成的：把它写成严格升链之并，若有限生成就会等于链的某一项。
  4. 证主理想（从而有限生成）：取次数（绝对值）最小的非零元素，做带余除法。
- **易错点：**
  - 方向不能反：单的自同态未必满（$K[x]$ 上 $f(x)\mapsto f(x^2)$）。
  - 两个理想之并一般不是理想，升链之并才是。
  - "由 $S$ 生成的理想"在一般环中按最小理想理解，不必写成 $\sum a_iR$。
  - 有限环、有限维空间中"单 ⇔ 满"两个方向都成立；Noether 条件只给"满 ⇒ 单"。
- **对应卡片：** [G-68](#g-68)、[G-69](#g-69)、[G-53](hw07-diff.md#g-53)、[G-60](hw01-diff.md#g-60)。
- **例题：** [题 (1)](hw07r-stepwise.md#p-1)；[补充题 S1](hw07r-stepwise.md#p-s1)、[S2](hw07r-stepwise.md#p-s2)、[S3](hw07r-stepwise.md#p-s3)；[hw07 (4)](hw07-stepwise.md#p-4)（理想之交是理想；两个理想之并是理想当且仅当一个包含另一个；理想升链之并是理想）。

### <a id="topic-ac"></a>专题 AC：整环何时是域

- **方法模板：**
  1. 有限：$x\mapsto ax$ 单 ⇒ 满（[G-60(i)](hw01-diff.md#g-60)）。
  2. 在子域 $F$ 上有限维：先证 $1_F=1_R$，再证 $x\mapsto ax$ 是 $F$-线性单射 ⇒ 满（[G-60(ii)](hw01-diff.md#g-60)）；非交换时用右乘 $x\mapsto xa$ 得左逆，再证左逆也是右逆。
  3. 只有有限个理想：$(a^m)=(a^n)$ ⇒ $a^m=a^nr$ ⇒ 消去。
  4. 域扩张中含基域的子环：它是整环，又是有限维子空间，套用 2。
- **易错点：**
  - 不能省略 $1_F=1_R$ 的验证。
  - 左乘的 $F$-线性需要交换（或 $F$ 在中心）；右乘总是左线性的。
  - 有限维、无零因子缺一不可（$\mathbb Q[x]$、$M_2(\mathbb R)$）。
  - "有限个理想 ⇒ 域"要求整环（$\mathbb Z_4$）。
- **对应卡片：** [G-70](#g-70)、[G-60](hw01-diff.md#g-60)、[G-58](hw07-diff.md#g-58)、[G-54](hw07-diff.md#g-54)。
- **例题：** [题 (2)](hw07r-stepwise.md#p-2)；[补充题 S4](hw07r-stepwise.md#p-s4)、[S5](hw07r-stepwise.md#p-s5)、[S6](hw07r-stepwise.md#p-s6)；[hw01 (S3)](hw01-stepwise.md#p-s3)（有限消去半群是群，有限整环是域）；[hw07 (9)](hw07-stepwise.md#p-9)（有限交换含幺环的非零元要么是单位、要么是零因子）。

---

## <a id="appendix"></a>附录：8 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw07r-stepwise.md`，其中引用的事实见 `foundations.md`。

<a id="app-1"></a>**(1)** 设 $f:R\to R$ 是满的环同态。对 $n\ge1$，$f^n$ 是满的环同态，$K_n=\ker f^n$ 是理想；$f^n(x)=0$ 推出 $f^{n+1}(x)=0$，所以 $K_1\subseteq K_2\subseteq\cdots$。升链之并 $K=\bigcup K_n$ 是理想，按假设有限生成：$K=(s_1,\dots,s_k)$（含 $s_1,\dots,s_k$ 的最小理想）。每个 $s_i$ 属于某个 $K_{n_i}$，取 $N=\max n_i$，则 $K_N$ 是含全部 $s_i$ 的理想，所以 $K\subseteq K_N\subseteq K_{N+1}\subseteq K$，$K_N=K_{N+1}$。任取 $a\in\ker f$，由 $f^N$ 满，有 $b$ 使 $a=f^N(b)$；则 $f^{N+1}(b)=f(a)=0$，$b\in K_{N+1}=K_N$，所以 $a=f^N(b)=0$。于是 $\ker f=\{0\}$，$f$ 是单射，从而是保持加法与乘法的双射，即环同构。证明没有用到单位元与交换性。∎（[G-69](#g-69)、[G-68](#g-68)）

<a id="app-2"></a>**(2)** 记 $e=1_F$，则 $e\neq0$ 且 $e^2=e$，$e(e-1_R)=0$，$R$ 无零因子，所以 $e=1_R$；于是数乘 $(c,x)\mapsto cx$ 使 $R$ 成为 $F$-线性空间（$1_Fx=x$），按假设有限维。任取 $a\neq0$，$L_a(x)=ax$ 保持加法，且 $L_a(cx)=acx=c\,ax$（$R$ 交换），是线性变换；$ax=0$ 推出 $x=0$，所以 $L_a$ 是单射。由提示（有限维空间上的线性变换单 ⇔ 满），$L_a$ 是满射，有 $b$ 使 $ab=1=ba$。所以 $R$ 的非零元都可逆，$R$ 是域。∎（[G-70](#g-70)）

<a id="app-s1"></a>**(S1)** （⇒）对理想升链 $I_1\subseteq I_2\subseteq\cdots$，$I=\bigcup I_n$ 是理想，按假设 $I=(S)$，$S$ 有限；$S$ 的元素各在某个 $I_{n_s}$ 中，取 $N=\max n_s$，则 $I=(S)\subseteq I_N\subseteq I$，$n\ge N$ 时 $I_n=I_N$。（⇐）设理想 $I$ 不是有限生成的。对 $I$ 的每个有限子集 $T$，$(T)\subsetneq I$，由选择公理取 $c(T)\in I\setminus(T)$。递归令 $a_1=c(\varnothing)$，$a_{n+1}=c(\{a_1,\dots,a_n\})$，$J_n=(\{a_1,\dots,a_n\})$，则 $J_n\subseteq J_{n+1}$ 且 $a_{n+1}\in J_{n+1}\setminus J_n$，升链 $J_1\subsetneq J_2\subsetneq\cdots$ 不稳定，矛盾。∎（[G-68](#g-68)）

<a id="app-s2"></a>**(S2)** (a) 设 $I\neq\{0\}$，取 $I$ 中次数最小的非零多项式 $p$。对 $f\in I$ 作带余除法 $f=qp+r$，$r=f-qp\in I$，且 $r=0$ 或 $\deg r<\deg p$，由最小性 $r=0$，所以 $I=(p)$；$\{0\}=(0)$。主理想由一个元素生成。(b) $\phi$ 是代入 $x\mapsto x^2$，保持加法与乘法；$\phi(\sum a_ix^i)=\sum a_ix^{2i}=0$ 推出各 $a_i=0$，所以 $\phi$ 单；像中多项式的奇数次系数都是 0，$x\notin\operatorname{Im}\phi$，所以 $\phi$ 不满。由 (a)，$K[x]$ 满足[题 (1)](hw07r-stepwise.md#p-1) 的条件，所以那里的结论不能改成"单 ⇒ 满"。∎（[G-68](#g-68)、[G-69](#g-69)）

<a id="app-s3"></a>**(S3)** (a) $\sigma$ 逐分量保持加法与乘法（且 $\sigma(1,1,\dots)=(1,1,\dots)$）；$(b_0,b_1,\dots)=\sigma(0,b_0,b_1,\dots)$，所以 $\sigma$ 满；$\sigma(1,0,0,\dots)=0$，所以 $\sigma$ 不单。(b) 由[题 (1)](hw07r-stepwise.md#p-1) 的逆否命题，$R$ 有不是有限生成的理想。具体地，令 $I_n=\{a:k\ge n\Rightarrow a_k=0\}$（它恰是 $\ker\sigma^n$），$I=\bigcup I_n$ 为有限支撑序列全体。$I_n$ 是理想，$I_n\subseteq I_{n+1}$；若 $I$ 有限生成，生成元落在同一个 $I_N$ 中，于是 $I=I_N$；但第 $N$ 个分量为 1、其余为 0 的序列 $e_N$ 属于 $I\setminus I_N$，矛盾。∎（[G-68](#g-68)、[G-69](#g-69)）

<a id="app-s4"></a>**(S4)** 设 $R$ 是只有有限个理想的整环，$a\neq0$。主理想 $(a),(a^2),(a^3),\dots$ 只取有限个值，所以有 $m<n$ 使 $(a^m)=(a^n)$，从而 $a^m=a^nr$。于是 $a^m(1-a^{n-m}r)=0$，而 $a^m\neq0$（整环），所以 $1=a\cdot a^{n-m-1}r$，$a$ 是单位，$R$ 是域。"整环"不能换成"交换含幺环"：$\mathbb Z_4$ 只有 $\{0\}$、$\langle2\rangle$、$\mathbb Z_4$ 三个理想，而 $2$ 不可逆。∎（[G-70](#g-70)）

<a id="app-s5"></a>**(S5)** $1\in F\subseteq R$，$R$ 是交换环 $E$ 的子环，$E$ 中非零元之积非零，所以 $R$ 是整环；$R$ 对加法与 $F$ 中元素的乘法封闭，是 $E$ 的 $F$-子空间，$\dim_FR\le[E:F]<\infty$。$F$ 是 $R$ 中的子域，由[题 (2)](hw07r-stepwise.md#p-2)，$R$ 是域。$[E:F]=\infty$ 时未必：$\mathbb Q\subseteq\mathbb Q[x]\subseteq\mathbb Q(x)$（$x$ 在 $\mathbb Q$ 上超越），$\mathbb Q[x]$ 是含 $\mathbb Q$ 的子环，但 $x$ 在 $\mathbb Q[x]$ 中不可逆（$xg$ 的次数至少为 1）。∎（[G-70](#g-70)）

<a id="app-s6"></a>**(S6)** 记 $e=1_F$，$e^2=e\neq0$，$e(e-1)=0$，$D$ 无零因子，所以 $e=1$，$D$ 是左 $F$-线性空间。任取 $a\neq0$，右乘 $R_a(x)=xa$ 满足 $R_a(cx+y)=c(xa)+ya$，是左 $F$-线性变换；$xa=0$ 推出 $x=0$，所以 $R_a$ 单，由有限维，$R_a$ 满，有 $c$ 使 $ca=1$。$c\neq0$（否则 $1=0$），同理有 $d$ 使 $dc=1$，于是 $d=d(ca)=(dc)a=a$，$ac=1$。所以 $a$ 可逆，$D$ 是除环。例如 $\mathbb H$ 是 $\mathbb R$ 上 4 维、无零因子的含幺环。注意左乘 $x\mapsto ax$ 在 $F$ 不在中心时未必是左 $F$-线性的，所以用右乘。∎（[G-70](#g-70)）
