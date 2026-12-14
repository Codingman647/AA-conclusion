# 第三次作业 · 中层引理 Diff（对 v0.5：G-01~G-38）

> 输入：《抽象代数第三次作业》(2026-10-08)，原题 7 道（多小问）；另补经典题 9 道（S1~S9，题面见下，按专题分组）。只有题目、没有解答，所以先给出严谨证明（见附录），再从中提取引理。
> 自定义排除区：未指定，不排除任何板块。
> 结果：ADD ×5（G-39~G-43）｜PATCH ×2（G-27、常驻反例池）｜SKIP 1 项（(4)(g)）｜专题 5 个（E~I，见 §4）。
> 每张卡和补丁都附有"详细证明"（编号步骤 + 依据）。依据中的 F-xx（本批新增 F-28、F-29；§0 起可直接引用"数系与复数"的基本事实）以及部分 G-xx 的证明见 `foundations.md`；其余 G-xx 的证明见各卡片所在的批次。
> 置换乘积一律从右往左计算（conventions C.8）；从左往右约定下的全部结果见 G-42 的易错点与专题 H 的对照表。

## <a id="supplement"></a>补充题（经典题，非作业原题）

按专题分组：每组先列出属于该专题的原题，再写出补充题的完整题面。本批专题为 E~I，接第二次作业的 A~D。

- **专题 E　商群识别**（原题：[题 (1)](hw03-stepwise.md#p-1)）
  - **(S1)** 用第一同构定理证明：$\mathbb C^*/S^1\cong\mathbb R_{>0}$；$\mathbb C^*/\mathbb R_{>0}\cong S^1$；$\mathbb R^*/\{\pm1\}\cong\mathbb R_{>0}$；$GL_n(\mathbb R)/SL_n(\mathbb R)\cong\mathbb R^*$。（$\mathbb R_{>0}$ 是正实数乘法群。）
  - **(S2)** 证明：(a) $\mathbb R/\mathbb Z$ 中有限阶元素恰为 $x+\mathbb Z$（$x\in\mathbb Q$），它们构成子群 $\mathbb Q/\mathbb Z$，且 $\mathbb Q/\mathbb Z$ 同构于全体复单位根之群 $\mu_\infty$；(b) 对每个正整数 $n$，$\mathbb R/\mathbb Z$ 恰有一个 $n$ 阶子群；(c) $\mathbb C^*/\mu_n\cong\mathbb C^*$，其中 $\mu_n=\{z\in\mathbb C:z^n=1\}$。
  - **(S3)** 证明 $V_4=\{e,(12)(34),(13)(24),(14)(23)\}$ 是 $S_4$ 的正规子群，且 $S_4/V_4\cong S_3$。
- **专题 F　自同构**（原题：[题 (2)](hw03-stepwise.md#p-2)）
  - **(S4)** 证明 $\operatorname{Aut}(\mathbb Z_n)\cong U(n)$，其中 $U(n)=\{a\in\mathbb Z_n:\gcd(a,n)=1\}$ 在模 $n$ 乘法下成群，从而 $\lvert\operatorname{Aut}(\mathbb Z_n)\rvert=\varphi(n)$；并求 $\operatorname{Aut}(\mathbb Z)$。
  - **(S5)** 证明：若 $\operatorname{Aut}(G)$ 是循环群，则 $G$ 是交换群。并求 $\operatorname{Inn}(S_n)$（$n\ge3$）、$\operatorname{Inn}(D_4)$、$\operatorname{Inn}(Q_8)$。
- **专题 G　求全部同态**（原题：[题 (3)](hw03-stepwise.md#p-3)）
  - **(S6)** 求 $S_3$ 到 $\mathbb Z_6$ 的全部群同态，以及 $\mathbb Z_6$ 到 $S_3$ 的全部群同态。
- **专题 H　置换计算**（原题：[题 (4)](hw03-stepwise.md#p-4)）
  - **(S7)** 对 $\sigma\in S_n$，称满足 $i<j$ 且 $\sigma(i)>\sigma(j)$ 的数对 $(i,j)$ 为 $\sigma$ 的逆序，逆序的个数记为 $\operatorname{inv}\sigma$。证明：(a) $\mathrm{sgn}\,\sigma=(-1)^{\operatorname{inv}\sigma}$；(b) 把 $\sigma$ 写成相邻对换之积，最少需要 $\operatorname{inv}\sigma$ 个。
- **专题 I　生成元集与由一类元素生成的正规子群**（原题：[题 (5)](hw03-stepwise.md#p-5)[(6)](hw03-stepwise.md#p-6)[(7)](hw03-stepwise.md#p-7)）
  - **(S8)** 设 $n\ge3$。证明 $A_n$ 由全体 3-轮换生成，进而由 $(1\,2\,i)$（$3\le i\le n$）生成。
  - **(S9)** 设 $n\ge2$，$1\le a<b\le n$，$c=(1\,2\,\cdots\,n)$。证明：$(a\,b)$ 与 $c$ 生成 $S_n$ 当且仅当 $\gcd(b-a,n)=1$。并说明 $(1\,3)$ 与 $(1\,2\,3\,4)$ 只生成 $S_4$ 的一个 8 阶子群。

## <a id="breakdown"></a>0. 逐题拆解

| 题 | 证明骨架 | 断链处的隐藏胶水 | 处置 |
|---|---|---|---|
| <a id="tbl-1"></a>(1) | $x\mapsto e^{2\pi ix}$ 是满同态，核为 $\mathbb Z$，第一同构定理 | 满射要用极坐标；核要两个方向都验证 | ADD [G-39](#g-39) |
| <a id="tbl-2"></a>(2) | $a\mapsto f_a$ 是满同态（$f_af_b=f_{ab}$），核为中心 | $I(G)\le\operatorname{Aut}(G)$；$\sigma f_a\sigma^{-1}=f_{\sigma(a)}$ 给出 $I(G)\trianglelefteq\operatorname{Aut}(G)$ | ADD [G-40](#g-40) |
| <a id="tbl-3"></a>(3) | $f$ 由 $b=f(1)$ 决定；良定 ⇔ $18\mid12b$ ⇔ $3\mid b$；核为 $\langle\operatorname{ord}b\rangle$ | 从 $\mathbb Z_m$ 出发要先验证良定（因子定理）；个数为 $\gcd(12,18)=6$ | ADD [G-41](#g-41) |
| <a id="tbl-4"></a>(4) | 逐点追踪得 $\sigma=(1427)(35)(69)$；阶取 lcm；倒写求逆；数偶长轮换定奇偶；$\tau=(1423)$ 按逆序数写成相邻对换 | 乘法约定；只有不交轮换才能用 lcm；最少相邻对换数等于逆序数 | ADD [G-42](#g-42)；(g) SKIP（[G-25](hw04-diff.md#g-25) 已覆盖） |
| <a id="tbl-5"></a>(5) | 对换生成 $S_n$，$(i\,j)=(1\,i)(1\,j)(1\,i)$ | 证"生成"只需包含一组已知生成元 | ADD [G-43](#g-43) |
| <a id="tbl-6"></a>(6) | $c^k(1\,2)c^{-k}=(1{+}k\ \ 2{+}k)$ 给出全部相邻对换 | 用共轭搬运对换 | 并入 [G-43](#g-43) |
| <a id="tbl-7"></a>(7) | $A_4$ 的 2 阶元恰为 3 个双对换，连同 $e$ 组成 $V_4$；生成集共轭封闭 ⇒ 正规 | 证"非单"要验证非平凡且真 | PATCH [G-27](hw04-diff.md#g-27) |
| <a id="tbl-s1"></a>(S1) | $\lvert\cdot\rvert$、$z/\lvert z\rvert$、$\det$ 都是满同态，求核 | 满射要给出原像 | 并入 [G-39](#g-39) |
| <a id="tbl-s2"></a>(S2) | $f$ 限制到 $\mathbb Q$；$n$ 阶子群被 $\{x:nx\in\mathbb Z\}$ 夹死；$z\mapsto z^n$ | 群可以同构于自己的真商群 | 并入 [G-39](#g-39) |
| <a id="tbl-s3"></a>(S3) | 共轭作用于 $V_4\setminus\{e\}$ 得 $S_4\to S_3$，核为 $V_4$ | 用 $S_4$ 的正规子群表确定核 | 并入 [G-39](#g-39) |
| <a id="tbl-s4"></a>(S4) | $\sigma=\mu_{\sigma(1)}$；$\mu_a$ 可逆 ⇔ $\gcd(a,n)=1$ | 自同构由生成元的像决定 | 并入 [G-41](#g-41) |
| <a id="tbl-s5"></a>(S5) | $\operatorname{Inn}(G)\le\operatorname{Aut}(G)$ 循环 ⇒ $G/Z(G)$ 循环 ⇒ $G$ 交换 | [G-04](../foundations.md#g-04) | 并入 [G-40](#g-40) |
| <a id="tbl-s6"></a>(S6) | 核只能是 $\{e\},A_3,S_3$；$\mathbb Z_6\to S_3$ 由满足 $x^6=e$ 的 $x$ 决定 | 出发群不循环时先定核，再定像 | 并入 [G-41](#g-41) |
| <a id="tbl-s7"></a>(S7) | 左乘相邻对换使逆序数变化 $\pm1$ | 冒泡排序 | 并入 [G-42](#g-42) |
| <a id="tbl-s8"></a>(S8) | 两个对换之积是 3-轮换之积；$(1\,a\,b)=(1\,2\,b)(1\,2\,a)^{-1}$ | 偶置换写成对换之积时对换个数为偶数 | 并入 [G-43](#g-43) |
| <a id="tbl-s9"></a>(S9) | 互素时重新编号，化归到[题 (6)](hw03-stepwise.md#p-6)；不互素时模 $\gcd$ 的余数类是被保持的块 | 块系统（[G-32](hw05-diff.md#g-32) 的思想） | 并入 [G-43](#g-43) |

---

## 1. ADD

### <a id="g-39"></a>[ADD] G-39 [同态 / 商群] 同态基本定理的两种用法：识别商群与从商群出发定义同态
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-39)

<details><summary>被引用于 20 处</summary>

**索引**：[G-41 条目](../lemma-library.md#g-41) · [反例池](../lemma-library.md#pool)

**hw03 Diff**：[拆解表 (1)](#tbl-1) · [拆解表 (S1)](#tbl-s1) · [拆解表 (S2)](#tbl-s2) · [拆解表 (S3)](#tbl-s3) · [G-41 卡](#g-41) · [G-41 卡 第 3 步](#g-41-3) · [G-41 卡 第 10 步](#g-41-10) · [反例池补丁](#patch-pool) · [专题 E](#topic-e) · [专题 G](#topic-g) · [附录 (1)](#app-1) · [附录 (S1)](#app-s1) · [附录 (S2)](#app-s2) · [附录 (S3)](#app-s3)

**hw03 逐步**：[(1)](hw03-stepwise.md#p-1) · [(S1)](hw03-stepwise.md#p-s1) · [(S2)](hw03-stepwise.md#p-s2) · [(S3)](hw03-stepwise.md#p-s3)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i)（识别商群）设 $\varphi:G\to H$ 是同态，则 $\ker\varphi\trianglelefteq G$，且 $g\ker\varphi\mapsto\varphi(g)$ 是同构 $G/\ker\varphi\cong\varphi(G)$。所以要证 $G/N\cong H$，只需找一个满同态 $\varphi:G\to H$ 并证明 $\ker\varphi=N$。
  - (ii)（因子定理）设 $N\trianglelefteq G$，$\varphi:G\to H$ 是同态，$N\le\ker\varphi$。则存在唯一的同态 $\bar\varphi:G/N\to H$ 使 $\bar\varphi(gN)=\varphi(g)$；$\bar\varphi$ 是单射 $\iff N=\ker\varphi$。若 $N\not\le\ker\varphi$，则 $gN\mapsto\varphi(g)$ 不是良定的映射。
  - (iii)（常见商群）$\mathbb R/\mathbb Z\cong S^1$（$x\mapsto e^{2\pi ix}$）；$\mathbb C^*/S^1\cong\mathbb R_{>0}$（$z\mapsto\lvert z\rvert$）；$\mathbb C^*/\mathbb R_{>0}\cong S^1$（$z\mapsto z/\lvert z\rvert$）；$\mathbb R^*/\{\pm1\}\cong\mathbb R_{>0}$（$x\mapsto\lvert x\rvert$）；$GL_n(\mathbb R)/SL_n(\mathbb R)\cong\mathbb R^*$（$\det$）；$S_n/A_n\cong\{\pm1\}$（$\mathrm{sgn}$，$n\ge2$）；$\mathbb Z/n\mathbb Z\cong\mathbb Z_n$；$\mathbb C^*/\mu_n\cong\mathbb C^*$（$z\mapsto z^n$）；$\mathbb Q/\mathbb Z\cong\mu_\infty$。
  - 推论：$\mathbb R/\mathbb Z$ 的有限阶元恰为 $x+\mathbb Z$（$x\in\mathbb Q$）；对每个 $n\ge1$，$\mathbb R/\mathbb Z$ 恰有一个 $n$ 阶子群 $\langle\frac1n+\mathbb Z\rangle$。
- **考场触发信号：** "确定商群 $G/N$""证明 $G/N\cong H$"；"$N$ 是某个同态的核"；"从 $G/N$（例如 $\mathbb Z_m=\mathbb Z/m\mathbb Z$）出发定义映射，问是否良定"；"商群中元素的阶与有限子群"。实例：[补充题 S3](hw03-stepwise.md#p-s3) 用共轭作用证明 $S_4/V_4\cong S_3$。
- **一句话复现锚点：** 找 $\varphi:G\twoheadrightarrow H$，验证同态、满射、$\ker\varphi=N$ 三件事，再用第一同构定理。反过来，从 $G/N$ 出发的同态就是在 $N$ 上取值为单位元的同态：$N\le\ker\varphi$ 是良定的充要条件。

- **详细证明：**

    **(i)**

    1. $\ker\varphi\trianglelefteq G$，且 $g\ker\varphi\mapsto\varphi(g)$ 是同构 $G/\ker\varphi\cong\varphi(G)$。
        - 【依据】同态的核是正规子群；同态像是子群；第一同构定理（用于满同态 $\varphi:G\to\varphi(G)$）。
    2. 若 $\varphi:G\to H$ 是满同态且 $\ker\varphi=N$，则 $G/N\cong H$。
        - 【依据】第 1 步。

    **(ii)**

    3. <a id="g-39-3"></a>设 $N\le\ker\varphi$。若 $gN=g'N$，则 $g^{-1}g'\in N\le\ker\varphi$，所以 $\varphi(g)^{-1}\varphi(g')=\varphi(g^{-1}g')=e$，$\varphi(g)=\varphi(g')$。故 $\bar\varphi(gN)=\varphi(g)$ 良定。
        - 【依据】陪集相等的判别；[F-26(i)](../foundations.md#f-26)（同态保持逆）。
    4. $\bar\varphi(gN\cdot g'N)=\bar\varphi(gg'N)=\varphi(gg')=\bar\varphi(gN)\bar\varphi(g'N)$，所以 $\bar\varphi$ 是同态；每个陪集上的值都由 $\varphi$ 规定，所以 $\bar\varphi$ 唯一。
        - 【依据】商群运算；$\varphi$ 是同态。
    5. $\ker\bar\varphi=\{gN:g\in\ker\varphi\}$，它等于 $\{N\}$ 当且仅当 $\ker\varphi\subseteq N$，即（与 $N\le\ker\varphi$ 合起来）$N=\ker\varphi$。所以 $\bar\varphi$ 单 $\iff N=\ker\varphi$。
        - 【依据】核的定义；陪集相等的判别（$gN=N\iff g\in N$）；同态单射 $\iff$ 核平凡。
    6. <a id="g-39-6"></a>若 $N\not\le\ker\varphi$，取 $n\in N$ 使 $\varphi(n)\neq e$，则 $nN=eN$，而 $\varphi(n)\neq\varphi(e)$，所以 $gN\mapsto\varphi(g)$ 不是良定的映射。
        - 【依据】陪集相等的判别；[F-26(i)](../foundations.md#f-26)（$\varphi(e)=e$）。

    **(iii)**

    7. $x\mapsto e^{2\pi ix}$ 是 $\mathbb R\to S^1$ 的同态；它是满射（$S^1$ 中的元素写成 $e^{i\theta}$）；核为 $\mathbb Z$。所以 $\mathbb R/\mathbb Z\cong S^1$。
        - 【依据】§0 数系与复数（$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$；$\lvert e^{i\theta}\rvert=1$；极坐标；$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$）；第 2 步。
    8. $z\mapsto\lvert z\rvert$（$\mathbb C^*\to\mathbb R_{>0}$）、$z\mapsto z/\lvert z\rvert$（$\mathbb C^*\to S^1$）、$x\mapsto\lvert x\rvert$（$\mathbb R^*\to\mathbb R_{>0}$）都是同态；它们分别以正实数 $r$、单位复数 $u$、正实数 $r$ 本身为原像，所以都是满射；核分别为 $S^1$、$\mathbb R_{>0}$、$\{\pm1\}$。
        - 【依据】§0（$\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$）；$z/\lvert z\rvert=1\iff z=\lvert z\rvert\iff z$ 是正实数；第 2 步。
    9. $\det:GL_n(\mathbb R)\to\mathbb R^*$ 是同态，$\det\operatorname{diag}(a,1,\dots,1)=a$ 给出满射，核为 $SL_n(\mathbb R)$。$\mathrm{sgn}:S_n\to\{\pm1\}$（$n\ge2$）是同态，$\mathrm{sgn}(1\,2)=-1$ 给出满射，核为 $A_n$。$\mathbb Z\to\mathbb Z_n$，$k\mapsto k\bmod n$ 是满同态，核为 $n\mathbb Z$。
        - 【依据】§0 线性代数（行列式乘法性；可逆 $\iff\det\neq0$）；置换奇偶性定理；$A_n=\ker\mathrm{sgn}$（定义）；带余除法；第 2 步。
    10. $z\mapsto z^n$ 是 $\mathbb C^*$ 的自同态，核为 $\mu_n$；它是满射：$re^{i\theta}=\big(r^{1/n}e^{i\theta/n}\big)^n$。所以 $\mathbb C^*/\mu_n\cong\mathbb C^*$。
        - 【依据】$\mathbb C^*$ 交换，$(zw)^n=z^nw^n$；§0（极坐标；正实数的 $n$ 次方根；$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$）；第 2 步。
    11. $x\mapsto e^{2\pi ix}$ 限制到 $\mathbb Q$ 上，像恰为 $\mu_\infty$，核为 $\mathbb Z$，所以 $\mathbb Q/\mathbb Z\cong\mu_\infty$。
        - 【依据】$x=a/m$ 时 $(e^{2\pi ix})^m=e^{2\pi ia}=1$；反之 $z^m=1$ 时 $\lvert z\rvert^m=1$，$\lvert z\rvert=1$，写 $z=e^{i\theta}$，由 $e^{im\theta}=1$ 得 $\theta/2\pi\in\mathbb Q$（§0）；核为 $\mathbb Q\cap\mathbb Z$（第 7 步）；第 2 步。

    **推论**

    12. $x+\mathbb Z$ 的阶有限 $\iff$ 有正整数 $m$ 使 $mx\in\mathbb Z\iff x\in\mathbb Q$。
        - 【依据】商群运算（$m(x+\mathbb Z)=mx+\mathbb Z$）；陪集相等的判别。
    13. <a id="g-39-13"></a>$H_n=\{x+\mathbb Z:nx\in\mathbb Z\}=\{\frac kn+\mathbb Z:0\le k<n\}$ 恰有 $n$ 个元素，是 $\frac1n+\mathbb Z$ 生成的 $n$ 阶子群；任一 $n$ 阶子群的元素都满足 $n(x+\mathbb Z)=\mathbb Z$，所以含于 $H_n$，从而等于 $H_n$。
        - 【依据】陪集相等的判别（$\frac kn+\mathbb Z=\frac{k'}n+\mathbb Z\iff n\mid k-k'$）；[F-01](../foundations.md#f-01)（元素的阶整除有限群的阶；$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；有限集的子集与它等大则相等。

- **隐藏胶水与易错点：**
  - ① 三件事缺一不可：同态、满射、核恰为 $N$。只证 $N\subseteq\ker\varphi$ 不够。
  - ② 满射往往要借助外部事实：$e^{2\pi ix}$ 用复数的极坐标，$z\mapsto z^n$ 用开 $n$ 次方，$\det$ 用对角矩阵。
  - ③ 不满时，第一同构定理只给出 $G/\ker\varphi\cong\varphi(G)$：把 $x\mapsto e^{2\pi ix}$ 看成 $\mathbb R\to\mathbb C^*$，得到的是 $\mathbb R/\mathbb Z\cong S^1$，而不是 $\mathbb C^*$。
  - ④ 从 $\mathbb Z_m=\mathbb Z/m\mathbb Z$ 出发"按代表元"定义映射时，先用 (ii) 验证良定：$k\mapsto kb$（$\mathbb Z_m\to\mathbb Z_n$）良定 $\iff n\mid mb$（[G-41](#g-41)）。
  - ⑤ [题 (1)](hw03-stepwise.md#p-1) 中 $\mathbb Z\trianglelefteq\mathbb R$ 可以由 $\mathbb R$ 交换直接得到，也可以由"$\mathbb Z$ 是核"得到。
- **条件边界与典型反例：**
  - (ii) 删"$N\le\ker\varphi$"：$\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto k$ 不是良定的映射（$\mathbb Z_{12}$ 中 $12=0$，而 $\mathbb Z_{18}$ 中 $12\neq0$）。
  - "$G/N\cong G$ ⇒ $N=\{e\}$"对无限群不成立：$\mathbb C^*/\mu_n\cong\mathbb C^*$。
- **来源溯源：** [题 (1)](hw03-stepwise.md#p-1)；[补充题 S1](hw03-stepwise.md#p-s1)、[S2](hw03-stepwise.md#p-s2)、[S3](hw03-stepwise.md#p-s3)。

### <a id="g-40"></a>[ADD] G-40 [证交换 / 自同构] 内自同构群：$G/Z(G)\cong\operatorname{Inn}(G)\trianglelefteq\operatorname{Aut}(G)$
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-40)

<details><summary>被引用于 11 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw03 Diff**：[拆解表 (2)](#tbl-2) · [拆解表 (S5)](#tbl-s5) · [反例池补丁](#patch-pool) · [专题 E](#topic-e) · [专题 F](#topic-f) · [附录 (2)](#app-2) · [附录 (S5)](#app-s5)

**hw03 逐步**：[(2)](hw03-stepwise.md#p-2) · [(S5)](hw03-stepwise.md#p-s5)

**hw01 Diff**：[专题 X](hw01-diff.md#topic-x)

</details>
<!-- gen:end -->


- **精确命题：** 对群 $G$，记 $f_a(x)=axa^{-1}$，$\operatorname{Inn}(G)=\{f_a:a\in G\}$（即[题 (2)](hw03-stepwise.md#p-2) 的 $I(G)$）。
  - (i) $f_a\in\operatorname{Aut}(G)$，$f_af_b=f_{ab}$，$f_a^{-1}=f_{a^{-1}}$；$\operatorname{Inn}(G)\le\operatorname{Aut}(G)$。
  - (ii) $a\mapsto f_a$ 是 $G\to\operatorname{Inn}(G)$ 的满同态，核为 $Z(G)$，所以 $G/Z(G)\cong\operatorname{Inn}(G)$；$G$ 有限时 $\lvert\operatorname{Inn}(G)\rvert=[G:Z(G)]$。这是 [G-05](../lemma-library.md#g-05) 取 $H=G$ 的情形，并说明了像恰为 $\operatorname{Inn}(G)$。
  - (iii) 对 $\sigma\in\operatorname{Aut}(G)$，$\sigma f_a\sigma^{-1}=f_{\sigma(a)}$，所以 $\operatorname{Inn}(G)\trianglelefteq\operatorname{Aut}(G)$。
  - (iv) $\operatorname{Inn}(G)$ 循环 ⇒ $G$ 交换 ⇒ $\operatorname{Inn}(G)=\{\mathrm{id}\}$，所以 $\operatorname{Inn}(G)$ 不可能是非平凡循环群；$\operatorname{Aut}(G)$ 循环 ⇒ $G$ 交换。
  - (v) 例：$G$ 交换 $\iff\operatorname{Inn}(G)=\{\mathrm{id}\}$；$n\ge3$ 时 $\operatorname{Inn}(S_n)\cong S_n$；$\operatorname{Inn}(D_4)\cong\operatorname{Inn}(Q_8)\cong V_4$。
- **考场触发信号：** "内自同构群""证明 $G/C(G)\cong I(G)$"；"$\operatorname{Aut}(G)$（或 $\operatorname{Inn}(G)$）循环，证明 $G$ 交换"；"求 $\lvert\operatorname{Inn}(G)\rvert$"；"证明 $\operatorname{Inn}(G)\trianglelefteq\operatorname{Aut}(G)$"。
- **一句话复现锚点：** $f_af_b=f_{ab}$ 给出满同态 $G\to\operatorname{Inn}(G)$，$f_a=\mathrm{id}\iff a\in Z(G)$；$\sigma f_a\sigma^{-1}(x)=\sigma\big(a\sigma^{-1}(x)a^{-1}\big)=\sigma(a)\,x\,\sigma(a)^{-1}$；$\operatorname{Inn}(G)$ 循环即 $G/Z(G)$ 循环，再用 [G-04](../foundations.md#g-04)。

- **详细证明：**

    **(i)(ii)**

    1. <a id="g-40-1"></a>$f_a\in\operatorname{Aut}(G)$；$f_a\circ f_b=f_{ab}$；$f_e=\mathrm{id}$，$f_a^{-1}=f_{a^{-1}}$；$f_a\circ f_b^{-1}=f_{ab^{-1}}$，所以 $\operatorname{Inn}(G)\le\operatorname{Aut}(G)$。
        - 【依据】[F-02](../foundations.md#f-02)（$c_g$ 是自同构）；直接计算 $a(bxb^{-1})a^{-1}=(ab)x(ab)^{-1}$；子群判别法。
    2. $\varphi(a)=f_a$ 是满同态，$\ker\varphi=\{a:axa^{-1}=x,\ \forall x\}=Z(G)$。
        - 【依据】第 1 步；$\operatorname{Inn}(G)$ 的定义；中心的定义。
    3. $G/Z(G)\cong\operatorname{Inn}(G)$；$G$ 有限时 $\lvert\operatorname{Inn}(G)\rvert=\lvert G\rvert/\lvert Z(G)\rvert$。
        - 【依据】第 2 步；第一同构定理；Lagrange。

    **(iii)**

    4. <a id="g-40-4"></a>对 $\sigma\in\operatorname{Aut}(G)$、$x\in G$：$\sigma f_a\sigma^{-1}(x)=\sigma\big(a\,\sigma^{-1}(x)\,a^{-1}\big)=\sigma(a)\,x\,\sigma(a)^{-1}=f_{\sigma(a)}(x)$。所以 $\sigma\operatorname{Inn}(G)\sigma^{-1}\subseteq\operatorname{Inn}(G)$，$\operatorname{Inn}(G)\trianglelefteq\operatorname{Aut}(G)$。
        - 【依据】$\sigma$ 是同态（[F-26(i)](../foundations.md#f-26)：$\sigma(a^{-1})=\sigma(a)^{-1}$）；$\sigma\sigma^{-1}=\mathrm{id}$；正规子群的定义（只验证包含即可）。

    **(iv)**

    5. <a id="g-40-5"></a>若 $\operatorname{Inn}(G)$ 循环，则 $G/Z(G)$ 循环，所以 $G$ 交换；$G$ 交换时每个 $f_a=\mathrm{id}$。
        - 【依据】第 3 步；[F-17(ii)](../foundations.md#f-17)（循环群在满同态下的像循环，这里用同构 $\operatorname{Inn}(G)\to G/Z(G)$）；[G-04](../foundations.md#g-04)（$G/Z(G)$ 循环 ⇒ $G$ 交换）。
    6. <a id="g-40-6"></a>若 $\operatorname{Aut}(G)$ 循环，则它的子群 $\operatorname{Inn}(G)$ 循环，由第 5 步 $G$ 交换。
        - 【依据】[F-17(i)](../foundations.md#f-17)（循环群的子群循环）；第 5 步。

    **(v)**

    7. $G$ 交换 $\iff Z(G)=G\iff\operatorname{Inn}(G)=\{\mathrm{id}\}$。
        - 【依据】中心的定义；第 3 步。
    8. <a id="g-40-8"></a>$n\ge3$ 时 $Z(S_n)=\{e\}$，所以 $\operatorname{Inn}(S_n)\cong S_n$。
        - 【依据】[G-25](hw04-diff.md#g-25)（$n\ge3$ 时 $Z(S_n)=\{e\}$）；第 3 步。
    9. <a id="g-40-9"></a>$\lvert Z(D_4)\rvert=\lvert Z(Q_8)\rvert=2$，所以 $\operatorname{Inn}(D_4)$、$\operatorname{Inn}(Q_8)$ 都是 4 阶群。它们不循环（否则由第 5 步，$D_4$ 或 $Q_8$ 交换；但 $sr=r^{-1}s\neq rs$，$ij=k\neq-k=ji$），所以没有 4 阶元，非单位元都是 2 阶元，从而都同构于 $\mathbb Z_2\times\mathbb Z_2=V_4$。
        - 【依据】[F-24](../foundations.md#f-24)（(i) $sr^i=r^{-i}s$；(iv) $Z(D_4)=\{e,r^2\}$）；[F-25(iii)](../foundations.md#f-25)（$Z(Q_8)=\{\pm1\}$）；第 3、5 步；[F-01](../foundations.md#f-01)（元素的阶整除 4；有 4 阶元则循环）；[G-07](../foundations.md#g-07)（$x^2=e$ 恒成立 ⇒ 交换）；[F-21](../foundations.md#f-21)（满足 $x^2=e$ 的有限交换群同构于 $\mathbb Z_2^n$）。

- **隐藏胶水与易错点：**
  - ① $a\mapsto f_a$ 是同态，依赖于约定 $f_a(x)=axa^{-1}$；若改用 $x\mapsto a^{-1}xa$，则 $a\mapsto(x\mapsto a^{-1}xa)$ 是反同态，要改为 $a\mapsto f_{a^{-1}}$。
  - ② (iv) 的关键是 $\operatorname{Inn}(G)\cong G/Z(G)$ 与 [G-04](../foundations.md#g-04) 的组合。
  - ③ 交换群的内自同构都是恒等映射，但自同构可以很多：$\operatorname{Aut}(\mathbb Z_n)\cong U(n)$（[G-41](#g-41)）。
  - ④ [题 (2)](hw03-stepwise.md#p-2) 的"提示"即 (ii)：满同态 $\varphi:G\to I(G)$，$\ker\varphi=C(G)$，再用第一同构定理。
- **条件边界与典型反例：**
  - $\operatorname{Inn}(G)\neq\operatorname{Aut}(G)$：$\mathbb Z_3$（$\operatorname{Inn}$ 平凡，$\operatorname{Aut}\cong\mathbb Z_2$）；$V_4$（$\operatorname{Inn}$ 平凡，$\operatorname{Aut}(V_4)\cong S_3$）。
  - $G/Z(G)$ 可以是非循环的交换群：$D_4/Z(D_4)\cong V_4$。
- **来源溯源：** [题 (2)](hw03-stepwise.md#p-2)；[补充题 S5](hw03-stepwise.md#p-s5)。

### <a id="g-41"></a>[ADD] G-41 [同态计数] 求全部同态：循环群出发看生成元的像，一般群先定核
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-41)

<details><summary>被引用于 33 处</summary>

**索引**：[G-55 条目](../lemma-library.md#g-55) · [反例池](../lemma-library.md#pool)

**hw03 Diff**：[拆解表 (3)](#tbl-3) · [拆解表 (S4)](#tbl-s4) · [拆解表 (S6)](#tbl-s6) · [G-39 卡](#g-39) · [G-40 卡](#g-40) · [反例池补丁](#patch-pool) · [专题 F](#topic-f) · [专题 G](#topic-g) · [附录 (3)](#app-3) · [附录 (S4)](#app-s4) · [附录 (S6)](#app-s6)

**hw03 逐步**：[(3)](hw03-stepwise.md#p-3) · [(S4)](hw03-stepwise.md#p-s4) · [(S6)](hw03-stepwise.md#p-s6)

**hw07 Diff**：[拆解表 (6)](hw07-diff.md#tbl-6) · [G-50 卡](hw07-diff.md#g-50) · [G-50 卡 第 2 步](hw07-diff.md#g-50-2) · [G-55 卡](hw07-diff.md#g-55) · [G-55 卡 第 4 步](hw07-diff.md#g-55-4) · [G-41 补丁](hw07-diff.md#patch-g-41) · [专题 N](hw07-diff.md#topic-n) · [专题 Q](hw07-diff.md#topic-q) · [附录 (6)](hw07-diff.md#app-6)

**hw07 逐步**：[(6) 第 1 步](hw07-stepwise.md#p-6-1) · [(6)](hw07-stepwise.md#p-6) · [(S1) 第 2 步](hw07-stepwise.md#p-s1-2) · [(S1) 第 4 步](hw07-stepwise.md#p-s1-4) · [(S5) 第 1 步](hw07-stepwise.md#p-s5-1)

**hw01 Diff**：[专题 V](hw01-diff.md#topic-v) · [专题 W](hw01-diff.md#topic-w)

**hw01 逐步**：[(7)](hw01-stepwise.md#p-7)

</details>
<!-- gen:end -->


- **精确命题：**
  - (i) $\operatorname{Hom}(\mathbb Z,G)\leftrightarrow G$：$\varphi\mapsto\varphi(1)$ 是双射，$x$ 对应 $k\mapsto x^k$。
  - (ii) $\operatorname{Hom}(\mathbb Z_m,G)\leftrightarrow\{x\in G:x^m=e\}$：$\varphi\mapsto\varphi(1)$ 是双射，$x$ 对应 $k\mapsto x^k$；它的核为 $\mathbb Z_m$ 中由 $\operatorname{ord}x$ 生成的子群，像为 $\langle x\rangle$。
  - (iii) $\operatorname{Hom}(\mathbb Z_m,\mathbb Z_n)$ 恰有 $d=\gcd(m,n)$ 个元素：$f_b(k)=kb$，$b$ 取遍 $\langle n/d\rangle=\{0,\frac nd,\dots,(d-1)\frac nd\}$。记 $o_b=\operatorname{ord}b=n/\gcd(n,b)$，则 $\ker f_b=\langle o_b\rangle\le\mathbb Z_m$，$\lvert\ker f_b\rvert=m/o_b$，$\operatorname{im}f_b=\langle b\rangle$。单同态存在 $\iff m\mid n$，此时共 $\varphi(m)$ 个；满同态存在 $\iff n\mid m$，此时共 $\varphi(n)$ 个。
  - (iv) $\operatorname{Aut}(\mathbb Z_n)\cong U(n)$（$a\mapsto\mu_a$，$\mu_a(k)=ak$），$\lvert\operatorname{Aut}(\mathbb Z_n)\rvert=\varphi(n)$；$\operatorname{Aut}(\mathbb Z)=\{\pm\mathrm{id}\}\cong\mathbb Z_2$。
  - (v)（出发群不循环）同态 $\varphi:G\to H$ 的核是 $G$ 的正规子群 $N$，像同构于 $G/N$，是 $H$ 的子群。所以求 $\operatorname{Hom}(G,H)$ 时，先列出 $G$ 的全部正规子群 $N$，再对每个 $N$ 找出 $H$ 中同构于 $G/N$ 的子群及相应的同构。例：$\lvert\operatorname{Hom}(S_3,\mathbb Z_6)\rvert=2$，$\lvert\operatorname{Hom}(\mathbb Z_6,S_3)\rvert=6$。
- **考场触发信号：** "求 $\mathbb Z_m$ 到 $\mathbb Z_n$（或到某个群）的所有同态，并确定每个同态的核"；"有几个同态、单同态、满同态"；"求 $\operatorname{Aut}(\mathbb Z_n)$"；"求非循环群到循环群的同态"。
- **一句话复现锚点：** 循环群出发的同态由生成元的像决定。$\mathbb Z_m=\mathbb Z/m\mathbb Z$，所以 $1\mapsto x$ 良定 $\iff x^m=e$（[G-39(ii)](#g-39) 因子定理）。$\mathbb Z_n$ 中 $mx=0$ 的解恰有 $\gcd(m,n)$ 个（[G-24](hw06-diff.md#g-24) 的 $S_{\mathbb Z_n}(m)$）。

- **详细证明：**

    **(i)(ii)**

    1. <a id="g-41-1"></a>同态 $\varphi$ 满足 $\varphi(k\cdot1)=\varphi(1)^k$，所以由 $\varphi(1)$ 决定。
        - 【依据】[F-26(i)](../foundations.md#f-26)（同态保持整数次幂）。
    2. 对 $x\in G$，$\psi_x:\mathbb Z\to G$，$k\mapsto x^k$ 是同态，核为 $\{k:x^k=e\}$。这给出 (i)。
        - 【依据】指数律；核的定义；第 1 步。
    3. <a id="g-41-3"></a>$\psi_x$ 经 $\mathbb Z_m=\mathbb Z/m\mathbb Z$ 分解 $\iff m\mathbb Z\le\ker\psi_x\iff x^m=e$；分解得到的就是 $\mathbb Z_m\to G$，$k\mapsto x^k$。
        - 【依据】[G-39(ii)](#g-39)（因子定理）；第 2 步。
    4. <a id="g-41-4"></a>第 1–3 步给出 (ii) 的双射。核为 $\{k\in\mathbb Z_m:x^k=e\}=\{k:\operatorname{ord}x\mid k\}$，即由 $\operatorname{ord}x$ 生成的子群；像为 $\langle x\rangle$。
        - 【依据】[F-01(i)](../foundations.md#f-01)（$x^k=e\iff\operatorname{ord}x\mid k$）；$\operatorname{ord}x\mid m$；[F-26(i)](../foundations.md#f-26)。

    **(iii)**

    5. <a id="g-41-5"></a>取 $G=\mathbb Z_n$：同态与满足 $mb=0$ 的 $b\in\mathbb Z_n$ 一一对应，这样的 $b$ 恰为 $\langle n/d\rangle$ 的 $d$ 个元素。
        - 【依据】第 4 步；[G-24](hw06-diff.md#g-24)（$S_{\mathbb Z_n}(m)=\gcd(m,n)$，解集为 $\langle n/\gcd(m,n)\rangle$）。
    6. <a id="g-41-6"></a>$\ker f_b=\langle o_b\rangle\le\mathbb Z_m$，它的阶为 $m/o_b$；$\operatorname{im}f_b=\langle b\rangle$，阶为 $o_b=n/\gcd(n,b)$。
        - 【依据】第 4 步；[F-06](../foundations.md#f-06)（$\mathbb Z_n$ 中 $\operatorname{ord}b=n/\gcd(b,n)$；在 $\mathbb Z_m$ 中 $\operatorname{ord}o_b=m/\gcd(o_b,m)=m/o_b$）；[F-01(ii)](../foundations.md#f-01)。
    7. <a id="g-41-7"></a>$f_b$ 单 $\iff o_b=m$：$\mathbb Z_n$ 中 $m$ 阶元存在 $\iff m\mid n$，个数为 $\varphi(m)$，而且它们都满足 $mb=0$。$f_b$ 满 $\iff o_b=n$：此时 $n=o_b\mid m$；反之 $n\mid m$ 时 $\mathbb Z_n$ 的 $\varphi(n)$ 个生成元都满足 $mb=0$。
        - 【依据】第 6 步；[G-36(iii)](hw02-diff.md#g-36)（$d\mid n$ 时 $d$ 阶元有 $\varphi(d)$ 个）；Lagrange；[F-01(i)](../foundations.md#f-01)。

    **(iv)**

    8. <a id="g-41-8"></a>取 $m=n$：$\mathbb Z_n$ 的自同态恰为 $\mu_a(k)=ak$。$\mu_a$ 是双射 $\iff$ 满射 $\iff\langle a\rangle=\mathbb Z_n\iff\gcd(a,n)=1$；$\mu_a\circ\mu_b=\mu_{ab}$。$U(n)$ 在模 $n$ 乘法下是群，$a\mapsto\mu_a$ 是 $U(n)\to\operatorname{Aut}(\mathbb Z_n)$ 的同构。
        - 【依据】第 4 步；有限集到自身的满射是双射；[F-06](../foundations.md#f-06)（$a$ 生成 $\mathbb Z_n\iff\gcd(a,n)=1$）；直接计算；Bézout（$ua+vn=1$ 给出逆元）；$\varphi$ 的定义。
    9. <a id="g-41-9"></a>$\operatorname{Aut}(\mathbb Z)$：自同态为 $k\mapsto kx$，它是双射 $\iff x$ 生成 $\mathbb Z\iff x=\pm1$。所以 $\operatorname{Aut}(\mathbb Z)=\{\pm\mathrm{id}\}\cong\mathbb Z_2$。
        - 【依据】第 2 步；[G-36(iv)](hw02-diff.md#g-36)（无限循环群只有生成元 $g^{\pm1}$）；[F-05](../foundations.md#f-05)（2 阶群循环）与 [F-14](../foundations.md#f-14)。

    **(v)**

    10. <a id="g-41-10"></a>$\ker\varphi\trianglelefteq G$，$\varphi(G)\cong G/\ker\varphi$ 是 $H$ 的子群。
        - 【依据】[G-39(i)](#g-39)。
    11. <a id="g-41-11"></a>$\operatorname{Hom}(S_3,\mathbb Z_6)$：$S_3$ 的类长为 1、3、2，"1 + 若干类长"中整除 6 的只有 1、3、6，所以正规子群为 $\{e\},A_3,S_3$。核不能是 $\{e\}$（$S_3$ 非交换，不能嵌入交换群）；核为 $A_3$ 时，像是 $\mathbb Z_6$ 唯一的 2 阶子群 $\{0,3\}$，而 $S_3/A_3\to\{0,3\}$ 的同构只有一个；核为 $S_3$ 时是零同态。所以共 2 个。
        - 【依据】[G-25](hw04-diff.md#g-25)（共轭类由轮换型决定）；[G-27](hw04-diff.md#g-27)（正规子群是共轭类之并）；第 10 步；[G-36(ii)](hw02-diff.md#g-36)（每个阶恰一个子群）；2 阶群之间的同构唯一（必须把单位元送到单位元）。
    12. <a id="g-41-12"></a>$\operatorname{Hom}(\mathbb Z_6,S_3)$ 与 $\{x\in S_3:x^6=e\}$ 一一对应；$S_3$ 中元素的阶为 1、2、3，都整除 6，所以共 6 个。
        - 【依据】第 4 步；[F-28(ii)](../foundations.md#f-28)（对换的阶为 2，3-轮换的阶为 3）；[F-01(i)](../foundations.md#f-01)。

- **隐藏胶水与易错点：**
  - ① 定义 $\mathbb Z_m\to H$ 时，"把 1 送到 $x$"良定的条件是 $x^m=e$（即 $\operatorname{ord}x\mid m$）。[G-35(ii)](hw02-diff.md#g-35) 说明这是必要条件；因子定理（[G-39(ii)](#g-39)）说明它也是充分条件。
  - ② $\operatorname{Hom}(\mathbb Z_m,\mathbb Z_n)$ 的个数就是 $\mathbb Z_n$ 中 $mx=0$ 的解数 $\gcd(m,n)$。
  - ③ 核在 $\mathbb Z_m$ 中、像在 $\mathbb Z_n$ 中，不要混淆：[题 (3)](hw03-stepwise.md#p-3) 中 $b=3$ 时，核为 $\{0,6\}\le\mathbb Z_{12}$，像为 $\langle3\rangle\le\mathbb Z_{18}$。
  - ④ [题 (3)](hw03-stepwise.md#p-3) 的结果：$b\in\{0,3,6,9,12,15\}$，核依次为 $\mathbb Z_{12}$、$\langle6\rangle$、$\langle3\rangle$、$\langle2\rangle$、$\langle3\rangle$、$\langle6\rangle$。
  - ⑤ 出发群不循环时，只让生成元的阶相配是不够的，还要满足全部关系。例：$S_3=\langle r,s\rangle$（$r=(123)$，$s=(12)$），想定义 $r\mapsto2$、$s\mapsto3$ 的 $S_3\to\mathbb Z_6$：阶都相配（$\operatorname{ord}2=3$，$\operatorname{ord}3=2$），但关系 $srs^{-1}=r^{-1}$ 要求 $2=-2$，在 $\mathbb Z_6$ 中不成立。
- **条件边界与典型反例：**
  - 不验证良定：$\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto k$ 不是映射。
  - 生成元的阶相配，仍可能不存在同态：见易错点⑤。
- **来源溯源：** [题 (3)](hw03-stepwise.md#p-3)；[补充题 S4](hw03-stepwise.md#p-s4)、[S6](hw03-stepwise.md#p-s6)。

### <a id="g-42"></a>[ADD] G-42 [置换计算] 置换的乘积、阶、逆、奇偶性与相邻对换分解
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-42)

<details><summary>被引用于 10 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw03 Diff**：[拆解表 (4)](#tbl-4) · [拆解表 (S7)](#tbl-s7) · [反例池补丁](#patch-pool) · [专题 H](#topic-h) · [附录 (4)](#app-4) · [附录 (S7)](#app-s7)

**hw03 逐步**：[(4) 第 7 步](hw03-stepwise.md#p-4-7) · [(4)](hw03-stepwise.md#p-4) · [(S7)](hw03-stepwise.md#p-s7)

</details>
<!-- gen:end -->


- **精确命题：** 约定置换乘积从右往左计算。设 $\sigma\in S_n$。
  - (i)（乘积）任意给定的轮换之积（不必不交）都可以通过逐点追踪化成不交轮换之积。
  - (ii)（阶与逆）若 $\sigma=c_1\cdots c_r$ 是不交轮换之积，长为 $\ell_1,\dots,\ell_r$，则 $\operatorname{ord}\sigma=\operatorname{lcm}(\ell_1,\dots,\ell_r)$；$\sigma^{-1}$ 由把每个轮换倒过来写得到。
  - (iii)（奇偶性）设 $\sigma$ 的不交轮换分解（计入 1-轮换）共有 $c(\sigma)$ 个轮换，则 $\mathrm{sgn}\,\sigma=(-1)^{n-c(\sigma)}=(-1)^{\text{偶长轮换的个数}}$。把 $\sigma$ 写成对换之积时，对换个数的奇偶性由 $\mathrm{sgn}\,\sigma$ 决定，但个数本身不唯一。
  - (iv)（相邻对换）记 $s_k=(k\ \ k{+}1)$，$\operatorname{inv}\sigma$ 为逆序数。则 $\sigma$ 是 $\operatorname{inv}\sigma$ 个相邻对换之积，这是最少的个数；$\mathrm{sgn}\,\sigma=(-1)^{\operatorname{inv}\sigma}$。另一种（一般不是最短的）写法：$(i\,j)=s_{j-1}\cdots s_{i+1}s_is_{i+1}\cdots s_{j-1}$（$i<j$），代入对换分解。
  - (v)（共轭）$\pi\sigma\pi^{-1}$ 由把 $\sigma$ 的轮换中每个数字 $x$ 换成 $\pi(x)$ 得到（[G-25(1)](hw04-diff.md#g-25)）。
- **考场触发信号：** "把给定置换写成不交轮换之积、对换之积、相邻对换之积"；"求置换的阶、逆、奇偶性"；"计算 $\tau\sigma\tau^{-1}$ 与 $\tau^{-1}\sigma\tau$"；"最少需要几个相邻对换"。
- **一句话复现锚点：** 从右往左逐点追踪；不交轮换可交换，所以幂逐个作用，阶取 lcm；$m$-轮换的符号是 $(-1)^{m-1}$，乘起来是 $(-1)^{n-c(\sigma)}$；左乘 $s_k$ 只交换取值 $k$、$k+1$，逆序数恰好变化 1。

- **详细证明：**

    **(i)**

    1. 逐点计算每个点在乘积下的像（依次作用最右、次右……最左的因子），得到置换 $\sigma$；再从任一未处理的点出发，反复作用 $\sigma$ 直到回到起点，写下一个轮换。这样得到 $\sigma$ 的不交轮换分解。
        - 【依据】置换的复合（从右往左，C.8）；§0（不交轮换分解存在，且在不计顺序的意义下唯一）。

    **(ii)**

    2. <a id="g-42-2"></a>$\operatorname{ord}\sigma=\operatorname{lcm}(\ell_1,\dots,\ell_r)$，$\sigma^{-1}=c_1^{-1}\cdots c_r^{-1}$，其中 $c_i^{-1}$ 是 $c_i$ 倒过来写。
        - 【依据】[F-28](../foundations.md#f-28)。

    **(iii)**

    3. <a id="g-42-3"></a>计入 1-轮换时 $\sum_i\ell_i=n$，所以 $\mathrm{sgn}\,\sigma=\prod_i(-1)^{\ell_i-1}=(-1)^{n-c(\sigma)}$。
        - 【依据】[F-19](../foundations.md#f-19)（$m$-轮换的符号为 $(-1)^{m-1}$，$m=1$ 时也成立）；置换奇偶性定理（$\mathrm{sgn}$ 是同态）。
    4. $(-1)^{\ell-1}=-1\iff\ell$ 为偶数，所以 $\mathrm{sgn}\,\sigma=(-1)^{\text{偶长轮换的个数}}$。
        - 【依据】第 3 步。
    5. <a id="g-42-5"></a>若 $\sigma=t_1\cdots t_k$（$t_i$ 为对换），则 $\mathrm{sgn}\,\sigma=(-1)^k$，所以 $k$ 的奇偶性确定；但 $k$ 不唯一，例如 $(1\,3)=(1\,2)(2\,3)(1\,2)$。
        - 【依据】置换奇偶性定理（对换的符号为 $-1$）；[G-25(1)](hw04-diff.md#g-25)（$(1\,2)(2\,3)(1\,2)^{-1}=(1\,3)$）。

    **(iv)**

    6. 对任意 $\pi\in S_n$ 与 $1\le k<n$：$\operatorname{inv}(s_k\pi)=\operatorname{inv}\pi\pm1$。
        - 【依据】$s_k\pi$ 只是交换 $\pi$ 的取值 $k$ 与 $k+1$：取值为 $k$、$k+1$ 的那一对位置，逆序状态改变；其余位置对中，$k$、$k+1$ 与其他值比较的结果相同，逆序状态不变。
    7. 若 $\operatorname{inv}\sigma>0$，则有某个 $k$ 使值 $k+1$ 出现在值 $k$ 之前（$\sigma^{-1}(k+1)<\sigma^{-1}(k)$），此时 $\operatorname{inv}(s_k\sigma)=\operatorname{inv}\sigma-1$；逆序数为 0 的置换只有 $e$。
        - 【依据】若不存在这样的 $k$，则 $\sigma^{-1}(1)<\cdots<\sigma^{-1}(n)$，$\sigma^{-1}=e$；逆序数为 0 时 $\sigma(1)<\cdots<\sigma(n)$，$\sigma=e$；第 6 步。
    8. 反复使用第 7 步，经 $m=\operatorname{inv}\sigma$ 步得 $s_{k_m}\cdots s_{k_1}\sigma=e$，所以 $\sigma=s_{k_1}\cdots s_{k_m}$，$\mathrm{sgn}\,\sigma=(-1)^{\operatorname{inv}\sigma}$。
        - 【依据】第 7 步；$s_k^{-1}=s_k$；置换奇偶性定理。
    9. 若 $\sigma=s_{j_1}\cdots s_{j_t}$，则从 $e$（逆序数 0）出发依次左乘 $s_{j_t},\dots,s_{j_1}$，每次逆序数至多加 1，所以 $t\ge\operatorname{inv}\sigma$。故 $\operatorname{inv}\sigma$ 是最少个数。
        - 【依据】第 6、8 步。
    10. <a id="g-42-10"></a>$(i\,j)=s_{j-1}\cdots s_{i+1}s_is_{i+1}\cdots s_{j-1}$。
        - 【依据】[F-29(iii)](../foundations.md#f-29)。

    **(v)**

    11. <a id="g-42-11"></a>$\pi\sigma\pi^{-1}=\prod_i\pi c_i\pi^{-1}$，而 $\pi(a_1\,\cdots\,a_k)\pi^{-1}=(\pi(a_1)\,\cdots\,\pi(a_k))$。
        - 【依据】[F-02](../foundations.md#f-02)（$c_\pi$ 是同态）；[G-25(1)](hw04-diff.md#g-25)（共轭公式）。

- **隐藏胶水与易错点：**
  - ① 乘法约定。本库约定从右往左（先作用右边的置换，与函数复合一致）。若教材约定从左往右，[题 (4)](hw03-stepwise.md#p-4) 的结果变为：(a) $\sigma=(1\,8\,2\,6)(3\,5)(4\,9)$；(b) $\sigma=(1\,8)(1\,2)(1\,6)(3\,5)(4\,9)$（从左往右时 $(a_1\,a_2\,\cdots\,a_m)=(a_1\,a_2)(a_1\,a_3)\cdots(a_1\,a_m)$）；(c) $\tau=(1\,2\,3\,4)=(34)(23)(12)$；(d) 阶仍为 4；(e) $\sigma^{-1}=(1\,6\,2\,8)(3\,5)(4\,9)$；(f) 仍为奇置换；(g) $\tau\sigma\tau^{-1}=(1\,6\,4\,8)(2\,5)(3\,9)$，$\tau^{-1}\sigma\tau=(1\,9)(2\,8\,3\,6)(4\,5)$。
  - ② 只有不交轮换才能用 lcm 求阶：$(1\,2)(2\,3)=(1\,2\,3)$ 的阶是 3，不是 $\operatorname{lcm}(2,2)$。
  - ③ 符号公式中的 $c(\sigma)$ 要计入 1-轮换（不动点）。
  - ④ 相邻对换的写法不唯一。直接展开 $(i\,j)$ 一般不是最短的：[题 (4)(c)](hw03-stepwise.md#p-4) 直接展开得 7 个，按逆序数得 5 个。
  - ⑤ $\tau\sigma\tau^{-1}$ 用 $\tau$ 给数字改名，$\tau^{-1}\sigma\tau$ 用 $\tau^{-1}$ 改名（[G-25](hw04-diff.md#g-25) 易错点①）。
- **条件边界与典型反例：**
  - (ii) 删"不交"：$(1\,2)(2\,3)=(1\,2\,3)$。
  - 换乘法约定：同一个表达式 $(1\,4)(2\,3\,4)$，从右往左是 $(1\,4\,2\,3)$，从左往右是 $(1\,2\,3\,4)$。
- **来源溯源：** [题 (4)](hw03-stepwise.md#p-4)；[补充题 S7](hw03-stepwise.md#p-s7)。

### <a id="g-43"></a>[ADD] G-43 [置换 / 生成元] $S_n$ 与 $A_n$ 的生成元集
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-43)

<details><summary>被引用于 15 处</summary>

**索引**：[反例池](../lemma-library.md#pool)

**hw03 Diff**：[拆解表 (5)](#tbl-5) · [拆解表 (6)](#tbl-6) · [拆解表 (S8)](#tbl-s8) · [拆解表 (S9)](#tbl-s9) · [反例池补丁](#patch-pool) · [专题 I](#topic-i) · [附录 (5)](#app-5) · [附录 (6)](#app-6) · [附录 (S8)](#app-s8) · [附录 (S9)](#app-s9)

**hw03 逐步**：[(5)](hw03-stepwise.md#p-5) · [(6)](hw03-stepwise.md#p-6) · [(S8)](hw03-stepwise.md#p-s8) · [(S9)](hw03-stepwise.md#p-s9)

</details>
<!-- gen:end -->


- **精确命题：** 设 $n\ge2$，$s_k=(k\ \ k{+}1)$，$c=(1\,2\,\cdots\,n)$。
  - (i) $S_n$ 由下列任一组生成：全体对换；$\{(1\,i):2\le i\le n\}$；$\{s_k:1\le k<n\}$；$\{(1\,2),c\}$。
  - (ii) 对 $1\le a<b\le n$：$\langle(a\,b),c\rangle=S_n\iff\gcd(b-a,n)=1$。特别地，$n=p$ 为素数时，任一对换与任一 $p$-轮换生成 $S_p$。
  - (iii) $n\ge3$ 时，$A_n$ 由全体 3-轮换生成，也由 $\{(1\,2\,i):3\le i\le n\}$ 生成。
  - 实例（从右往左）：$S_3=\langle(12),(13)\rangle$，$(23)=(12)(13)(12)$，$(123)=(13)(12)$，$(132)=(12)(13)$；$S_3=\langle(12),(123)\rangle$，$(13)=(123)(12)$，$(23)=(12)(123)$，$(132)=(123)^2$。
- **考场触发信号：** "证明某组置换生成 $S_n$（或 $A_n$）"；"把 $S_3$ 的元素用给定的生成元表示"；"一个对换与一个 $n$-轮换生成什么"；"$A_n$ 由 3-轮换生成"。
- **一句话复现锚点：** 证 $\langle T\rangle=S_n$，只需让 $\langle T\rangle$ 含一组已知的生成元。用共轭搬运对换：$\pi(i\,j)\pi^{-1}=(\pi(i)\ \pi(j))$，所以 $c^k(1\,2)c^{-k}=(1{+}k\ \ 2{+}k)$ 给出全部相邻对换。不互素时，模 $\gcd$ 的余数类是被保持的块。

- **详细证明：**

    **(i)**

    1. <a id="g-43-1"></a>全体对换、$\{(1\,i)\}$、$\{s_k\}$ 都生成 $S_n$。
        - 【依据】[F-29](../foundations.md#f-29)。
    2. <a id="g-43-2"></a>对 $0\le k\le n-2$，$c^k(1\,2)c^{-k}=(1{+}k\ \ 2{+}k)=s_{k+1}$，所以 $\langle(1\,2),c\rangle$ 含全部 $s_k$，等于 $S_n$。
        - 【依据】[G-25(1)](hw04-diff.md#g-25)（共轭公式）；[F-28(i)](../foundations.md#f-28)（$c^k(i)=i+k$）；第 1 步。

    **(ii)**

    3. <a id="g-43-3"></a>设 $d=b-a$，$\gcd(d,n)=1$。$c^d=(a\ \ a{+}d\ \cdots\ a{+}(n{-}1)d)$（标号模 $n$）是 $n$-轮换。令 $\beta(a+(k-1)d)=k$，则 $\beta c^d\beta^{-1}=c$，$\beta(a\,b)\beta^{-1}=(1\,2)$；所以 $\langle(a\,b),c^d\rangle=\beta^{-1}\langle(1\,2),c\rangle\beta=S_n$，从而 $\langle(a\,b),c\rangle=S_n$。
        - 【依据】[F-28(i)](../foundations.md#f-28)；Euclid 引理（$a+id$ 模 $n$ 两两不同）；[G-25(1)](hw04-diff.md#g-25)；[F-02](../foundations.md#f-02)（共轭是自同构，把生成子群映成像的生成子群）；第 2 步；$c^d\in\langle c\rangle$。
    4. 设 $g=\gcd(d,n)\ge2$。按模 $g$ 的余数把 $\{1,\dots,n\}$ 分成 $g$ 块，$c$ 与 $(a\,b)$ 都把块映成块，所以 $\langle(a\,b),c\rangle$ 中每个元素都把块映成块。而 $(1\,2)$ 把同一块中的 $1$、$1+g$ 分别送到不同块中的 $2$、$1+g$。所以 $(1\,2)\notin\langle(a\,b),c\rangle$，后者不是 $S_n$。
        - 【依据】$g\mid n$（所以 $c(n)=1\equiv n+1\pmod g$），$g\mid d$（所以 $a\equiv b$）；"把块映成块"对乘积与逆封闭；$2\le g\le n/2$，所以 $1+g\le n$ 且 $1+g\notin\{1,2\}$。
    5. <a id="g-43-5"></a>设 $n=p$ 为素数，$\gamma$ 是 $p$-轮换，$(x\,y)$ 是对换。取 $\pi$ 使 $\pi\gamma\pi^{-1}=c$，则 $\pi(x\,y)\pi^{-1}=(\pi(x)\,\pi(y))$，两个标号之差在 $1$ 与 $p-1$ 之间，与 $p$ 互素；由第 3 步，$\langle\pi(x\,y)\pi^{-1},c\rangle=S_p$，共轭回去得 $\langle(x\,y),\gamma\rangle=S_p$。
        - 【依据】[G-25(2)](hw04-diff.md#g-25)（同型置换共轭）；[G-25(1)](hw04-diff.md#g-25)；第 3 步；[F-02](../foundations.md#f-02)。

    **(iii)**

    6. <a id="g-43-6"></a>3-轮换是偶置换；偶置换是偶数个对换之积；两个对换之积是 $e$、$(a\,b)(a\,c)=(a\,c\,b)$ 或 $(a\,b)(c\,d)=(a\,c\,b)(a\,c\,d)$（$a,b,c,d$ 互不相同）。所以 $A_n$ 由 3-轮换生成。
        - 【依据】[F-19](../foundations.md#f-19)；[F-29(i)](../foundations.md#f-29)；置换奇偶性定理；逐点计算（从右往左）。
    7. $(1\,i\,2)=(1\,2\,i)^{-1}$；对 $a,b\notin\{1,2\}$，$(1\,a\,b)=(1\,2\,b)(1\,2\,a)^{-1}$；对 $1\notin\{a,b,c\}$，$(a\,b\,c)=(1\,a\,b)(1\,b\,c)$。所以 $\langle(1\,2\,i):3\le i\le n\rangle$ 含全部 3-轮换，等于 $A_n$。
        - 【依据】逐点计算：$(1\,2\,b)(1\,a\,2)$ 把 $1\mapsto a$，$a\mapsto b$，$b\mapsto1$，固定 $2$；$(1\,a\,b)(1\,b\,c)$ 把 $a\mapsto b$，$b\mapsto c$，$c\mapsto a$，固定 $1$；第 6 步。

    **实例**

    8. <a id="g-43-8"></a>$S_3$ 的两组表示如命题所列。
        - 【依据】[F-29(ii)](../foundations.md#f-29)（$(2\,3)=(1\,2)(1\,3)(1\,2)$）；[F-19](../foundations.md#f-19)（$(1\,2\,3)=(1\,3)(1\,2)$）；逐点计算（$(12)(13)=(132)$，$(123)(12)=(13)$，$(12)(123)=(23)$）；[F-28(i)](../foundations.md#f-28)（$(123)^2=(132)$）。

- **隐藏胶水与易错点：**
  - ① 证"生成"的标准套路：$\langle T\rangle\le S_n$ 是显然的，只需证明 $\langle T\rangle$ 含一组已知的生成元。
  - ② 共轭公式 $\pi(i\,j)\pi^{-1}=(\pi(i)\,\pi(j))$ 是按从右往左的约定写的；从左往右约定下应写成 $\pi^{-1}(i\,j)\pi$。
  - ③ 3-轮换都是偶置换，只能生成 $A_n$；生成 $S_n$ 必须含奇置换。
  - ④ 从左往右约定下，$S_3$ 的表达式会对调：$(123)=(12)(13)$，$(132)=(13)(12)$；$(13)=(12)(123)$，$(23)=(123)(12)$。
- **条件边界与典型反例：**
  - (ii) 删"互素"：$\langle(1\,3),(1\,2\,3\,4)\rangle\cong D_4$，只有 8 个元素。
  - 两个不交对换生成的只是 4 阶群：$\langle(1\,2),(3\,4)\rangle$。
- **来源溯源：** [题 (5)](hw03-stepwise.md#p-5)、[题 (6)](hw03-stepwise.md#p-6)；[补充题 S8](hw03-stepwise.md#p-s8)、[S9](hw03-stepwise.md#p-s9)。

---

## 2. PATCH

### <a id="patch-g-27"></a>[PATCH] G-27 由共轭封闭子集生成的子群正规；$A_4$ 不是单群
<!-- gen:start -->
[↑ 索引](../lemma-library.md#g-27)
<!-- gen:end -->


- **新触发信号：** "某一类元素（全体 $k$ 阶元、某种轮换型的全部置换）生成的子群"；"验证它们生成正规子群，因此 $G$ 不是单群"。
- **补充结论：**
  - 若 $S\subseteq G$ 是若干共轭类之并（即对一切 $g$ 有 $gSg^{-1}=S$），则 $\langle S\rangle\trianglelefteq G$。若 $S$ 在 $G$ 的一切自同构下不变（例如"全体 $k$ 阶元"），则 $\langle S\rangle\operatorname{char}G$。
  - 与 [G-27](hw04-diff.md#g-27) 原命题的关系：原命题用"是否为类之并"判断一个已知子群是否正规；这里从类之并出发，生成的子群自动正规，不必先把它求出来。
  - [题 (7)](hw03-stepwise.md#p-7) 实例：$A_4$ 的 2 阶元恰为 3 个双对换，它们生成 $V_4$；$V_4\trianglelefteq A_4$，而 $1<4<12$，所以 $A_4$ 不是单群。
- **易漏细节：**
  - ① 证"非单"必须同时验证 $\langle S\rangle\neq\{e\}$ 与 $\langle S\rangle\neq G$（C.4）。生成的子群可能是全群：$S_4$ 的全部 2 阶元（6 个对换和 3 个双对换）生成 $S_4$。
  - ② 生成的子群一般比 $S\cup\{e\}$ 大；$A_4$ 中恰好 $S\cup\{e\}=V_4$ 已经是子群。
- **更锐利反例：** 删"共轭封闭"：$S=\{(1\,2)\}$ 生成的 $\langle(1\,2)\rangle$ 不是 $S_3$ 的正规子群。

- **详细证明：**

    1. <a id="patch-g-27-1"></a>设对一切 $g$ 有 $gSg^{-1}=S$。$c_g(\langle S\rangle)$ 是含 $c_g(S)=S$ 的子群，所以 $\langle S\rangle\subseteq c_g(\langle S\rangle)$；对 $g^{-1}$ 同样得 $\langle S\rangle\subseteq c_{g^{-1}}(\langle S\rangle)$，两边用 $c_g$ 作用得 $c_g(\langle S\rangle)\subseteq\langle S\rangle$。所以 $g\langle S\rangle g^{-1}=\langle S\rangle$，$\langle S\rangle\trianglelefteq G$。
        - 【依据】[F-02](../foundations.md#f-02)（$c_g$ 是自同构，把子群映成子群）；$\langle S\rangle$ 是含 $S$ 的最小子群；$c_g\circ c_{g^{-1}}=\mathrm{id}$。
    2. <a id="patch-g-27-2"></a>若对一切 $\sigma\in\operatorname{Aut}(G)$ 有 $\sigma(S)=S$，同样得 $\sigma(\langle S\rangle)=\langle S\rangle$，即 $\langle S\rangle\operatorname{char}G$。全体 $k$ 阶元组成的集合满足这一条件。
        - 【依据】第 1 步的论证（把 $c_g$ 换成 $\sigma$）；[F-15(i)](../foundations.md#f-15)（自同构保持元素的阶）。
    3. <a id="patch-g-27-3"></a>$A_4$ 中 2 阶元恰为 3 个双对换；它们组成的集合 $S$ 在 $A_4$ 的共轭下封闭，且 $S\cup\{e\}=V_4$ 是子群，所以 $\langle S\rangle=V_4\trianglelefteq A_4$。
        - 【依据】[F-28(ii)](../foundations.md#f-28)（阶等于各轮换长的 lcm：双对换的阶为 2，3-轮换的阶为 3）；[G-25(1)](hw04-diff.md#g-25)（共轭保持轮换型）；第 1 步；任两个双对换之积是第三个（直接计算）。
    4. $V_4\neq\{e\}$，$V_4\neq A_4$，所以 $A_4$ 不是单群。
        - 【依据】$\lvert V_4\rvert=4$，$\lvert A_4\rvert=12$；单群的定义。
    5. <a id="patch-g-27-5"></a>$S_4$ 的全部对换已经生成 $S_4$，所以 $S_4$ 的全部 2 阶元生成的子群是 $S_4$ 本身。
        - 【依据】[F-29(i)](../foundations.md#f-29)。

- **来源：** [题 (7)](hw03-stepwise.md#p-7)；[补充题 S3](hw03-stepwise.md#p-s3) 用到 $V_4\trianglelefteq S_4$。

### <a id="patch-pool"></a>[PATCH] 常驻反例池
- $\mathbb Z_3$、$V_4$：内自同构都是恒等映射，但 $\operatorname{Aut}(\mathbb Z_3)\cong\mathbb Z_2$、$\operatorname{Aut}(V_4)\cong S_3$，所以 $\operatorname{Inn}\neq\operatorname{Aut}$（[G-40](#g-40)）。
- $D_4/Z(D_4)\cong V_4$：$G/Z(G)$ 可以是不循环的交换群（[G-40](#g-40)）。
- $\mathbb C^*/\mu_n\cong\mathbb C^*$：群可以同构于自己的真商群（[G-39](#g-39)）。
- $\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto k$：从商群出发的映射不良定（[G-39(ii)](#g-39)、[G-41](#g-41)）。
- $S_3\to\mathbb Z_6$，$r\mapsto2$、$s\mapsto3$：生成元的阶相配，但不满足关系，不是同态（[G-41](#g-41)）。
- $(1\,2)(2\,3)=(1\,2\,3)$：不交才能用 lcm 求阶（[G-42](#g-42)）。
- $(1\,4)(2\,3\,4)$：从右往左是 $(1\,4\,2\,3)$，从左往右是 $(1\,2\,3\,4)$，乘法约定会改变结果（[G-42](#g-42)）。
- $\langle(1\,3),(1\,2\,3\,4)\rangle\cong D_4$：对换与 $n$-轮换不一定生成 $S_n$（[G-43](#g-43)）。
- $S_4$ 的全部 2 阶元生成 $S_4$：由一类元素生成的正规子群可能是全群（[G-27](#patch-g-27) 补丁）。

---

## <a id="skip"></a>3. SKIP

- [题 (4)(g)](hw03-stepwise.md#p-4)：[G-25(1)](hw04-diff.md#g-25) 已覆盖（共轭公式 $\pi(a_1\cdots a_k)\pi^{-1}=(\pi(a_1)\cdots\pi(a_k))$）；$\tau^{-1}\sigma\tau$ 用 $\tau^{-1}$ 改名，已写在 [G-25](hw04-diff.md#g-25) 的易错点①。

---

## <a id="topics"></a>4. 专题小结

### <a id="topic-e"></a>专题 E：确定商群 $G/N$

- **方法模板：**
  1. 猜目标群 $H$：看 $N$ 刻画的是"什么等于单位元"——模为 1、行列式为 1、整数部分、偶置换……
  2. 写出候选同态 $\varphi:G\to H$，验证三件事：是同态；是满射（往往要用极坐标、开方、对角矩阵等外部事实）；$\ker\varphi=N$（两个方向）。
  3. 用第一同构定理得 $G/N\cong H$；若不满，只得到 $G/N\cong\varphi(G)$。
  4. 商群中的元素阶、子群问题，转到 $H$ 中去做。例：$\mathbb R/\mathbb Z\cong S^1$ 的有限阶元对应单位根，$n$ 阶子群唯一。
  5. 从商群出发定义映射时，用因子定理检验良定。
- **常见商群表：**

| 商群 | 满同态 | 同构于 |
|---|---|---|
| $\mathbb R/\mathbb Z$ | $x\mapsto e^{2\pi ix}$ | $S^1$ |
| $\mathbb C^*/S^1$ | $z\mapsto\lvert z\rvert$ | $\mathbb R_{>0}$ |
| $\mathbb C^*/\mathbb R_{>0}$ | $z\mapsto z/\lvert z\rvert$ | $S^1$ |
| $\mathbb R^*/\{\pm1\}$ | $x\mapsto\lvert x\rvert$ | $\mathbb R_{>0}$ |
| $GL_n(\mathbb R)/SL_n(\mathbb R)$ | $\det$ | $\mathbb R^*$ |
| $S_n/A_n$（$n\ge2$） | $\mathrm{sgn}$ | $\{\pm1\}$ |
| $\mathbb C^*/\mu_n$ | $z\mapsto z^n$ | $\mathbb C^*$ |
| $\mathbb Q/\mathbb Z$ | $x\mapsto e^{2\pi ix}$ | $\mu_\infty$ |
| $G/Z(G)$ | $a\mapsto f_a$ | $\operatorname{Inn}(G)$ |
| $S_4/V_4$ | 共轭作用于 $V_4\setminus\{e\}$ | $S_3$ |

- **易错点：** 三件事缺一不可；不满时只能得到同构于像；无限群可以同构于自己的真商群。
- **对应卡片：** [G-39](#g-39)、[G-40](#g-40)、[G-08](../foundations.md#g-08)、[F-26](../foundations.md#f-26)。
- **例题：** [题 (1)](hw03-stepwise.md#p-1)；[补充题 S1](hw03-stepwise.md#p-s1)、[S2](hw03-stepwise.md#p-s2)、[S3](hw03-stepwise.md#p-s3)；[hw06 (14)](hw06-stepwise.md#p-14)（$\mathbb R^*$ 是 $\mathbb R^+$ 与 $\{\pm1\}$ 的内直积）。

### <a id="topic-f"></a>专题 F：自同构群

- **方法模板：**
  1. 内自同构：$\operatorname{Inn}(G)\cong G/Z(G)$，先求中心；$\operatorname{Inn}(G)\trianglelefteq\operatorname{Aut}(G)$。
  2. 循环群：自同构由生成元的像决定，像必须是生成元。$\operatorname{Aut}(\mathbb Z_n)\cong U(n)$，$\operatorname{Aut}(\mathbb Z)\cong\mathbb Z_2$。
  3. 一般群：生成元要映到满足同样全部关系的生成元；自同构保持元素的阶，保持"唯一的某阶子群"等不变量（[F-15](../foundations.md#f-15)，[G-03](../foundations.md#g-03) 补丁）。
  4. 由自同构群反推：$\operatorname{Inn}(G)$ 或 $\operatorname{Aut}(G)$ 循环 ⇒ $G$ 交换。
- **易错点：** $f_a(x)=axa^{-1}$ 的写法决定 $a\mapsto f_a$ 是同态；交换群的 $\operatorname{Inn}$ 平凡，但 $\operatorname{Aut}$ 未必平凡。
- **对应卡片：** [G-40](#g-40)、[G-41(iv)](#g-41)、[G-05](../lemma-library.md#g-05)、[G-04](../foundations.md#g-04)、[F-02](../foundations.md#f-02)、[F-15](../foundations.md#f-15)。
- **例题：** [题 (2)](hw03-stepwise.md#p-2)；[补充题 S4](hw03-stepwise.md#p-s4)、[S5](hw03-stepwise.md#p-s5)；[hw04 (S5)](hw04-stepwise.md#p-s5)（$D_n$ 的共轭类与中心）。

### <a id="topic-g"></a>专题 G：求全部同态

- **方法模板（两条路线）：**
  1. 出发群循环：同态对应生成元 $1$ 的像 $x$，像都是 $\langle x\rangle$；有限与无限两种出发群要分开写（[G-41](#g-41)）：

     | 出发群 | 生成元的像 $x$ 的条件 | 核 |
     |---|---|---|
     | $\mathbb Z_m$ | $x^m=e$ | $\mathbb Z_m$ 中由 $\operatorname{ord}x$ 生成的子群 $\langle\operatorname{ord}x\rangle$ |
     | $\mathbb Z$，$x$ 有限阶 | 任意 $x$ | $\operatorname{ord}(x)\mathbb Z$ |
     | $\mathbb Z$，$x$ 无限阶 | 任意 $x$ | $\{0\}$ |

     $\mathbb Z_m\to\mathbb Z_n$ 共 $\gcd(m,n)$ 个；$\operatorname{Hom}(\mathbb Z,G)$ 与 $G$ 一一对应。
  2. 出发群不循环：列出正规子群（核的候选）→ 对每个核 $N$，在目标群中找同构于 $G/N$ 的子群 → 数同构的个数。
  3. 检验（$G$ 有限）：$\lvert\ker\varphi\rvert\cdot\lvert\operatorname{im}\varphi\rvert=\lvert G\rvert$。
- **易错点：** 先验证良定；核在出发群里、像在目标群里；只配生成元的阶是不够的。
- **对应卡片：** [G-41](#g-41)、[G-39](#g-39)、[G-35(ii)](hw02-diff.md#g-35)、[G-24](hw06-diff.md#g-24)、[G-36](hw02-diff.md#g-36)。
- **例题：** [题 (3)](hw03-stepwise.md#p-3)；[补充题 S6](hw03-stepwise.md#p-s6)；[hw02 (10)](hw02-stepwise.md#p-10)。

### <a id="topic-h"></a>专题 H：置换计算

- **方法模板（从右往左）：**
  1. 乘积：逐点追踪，先作用最右边的因子。
  2. 阶：不交轮换长的 lcm。
  3. 逆：每个轮换倒过来写。
  4. 奇偶：$(-1)^{\text{偶长轮换的个数}}$；或数对换个数、数逆序数。
  5. 对换分解：$(a_1\,\cdots\,a_m)=(a_1\,a_m)\cdots(a_1\,a_2)$。
  6. 相邻对换分解：按逆序数冒泡，得到最短的写法。
  7. 共轭：$\tau\sigma\tau^{-1}$ 用 $\tau$ 改名，$\tau^{-1}\sigma\tau$ 用 $\tau^{-1}$ 改名。
- **两种乘法约定的对照表：**

| 项目 | 从右往左（本库约定） | 从左往右 |
|---|---|---|
| [题 (4)(a)](hw03-stepwise.md#p-4)：$\sigma$ | $(1\,4\,2\,7)(3\,5)(6\,9)$ | $(1\,8\,2\,6)(3\,5)(4\,9)$ |
| [题 (4)(b)](hw03-stepwise.md#p-4)：对换分解 | $(1\,7)(1\,2)(1\,4)(3\,5)(6\,9)$ | $(1\,8)(1\,2)(1\,6)(3\,5)(4\,9)$ |
| [题 (4)(c)](hw03-stepwise.md#p-4)：$\tau$ | $(1\,4\,2\,3)=(34)(23)(12)(34)(23)$ | $(1\,2\,3\,4)=(34)(23)(12)$ |
| [题 (4)(d)](hw03-stepwise.md#p-4)：阶 | 4 | 4 |
| [题 (4)(e)](hw03-stepwise.md#p-4)：$\sigma^{-1}$ | $(1\,7\,2\,4)(3\,5)(6\,9)$ | $(1\,6\,2\,8)(3\,5)(4\,9)$ |
| [题 (4)(f)](hw03-stepwise.md#p-4)：奇偶 | 奇 | 奇 |
| [题 (4)(g)](hw03-stepwise.md#p-4)：$\tau\sigma\tau^{-1}$ | $(4\,2\,3\,7)(1\,5)(6\,9)$ | $(1\,6\,4\,8)(2\,5)(3\,9)$ |
| [题 (4)(g)](hw03-stepwise.md#p-4)：$\tau^{-1}\sigma\tau$ | $(1\,4\,7\,3)(2\,5)(6\,9)$ | $(1\,9)(2\,8\,3\,6)(4\,5)$ |
| [题 (5)](hw03-stepwise.md#p-5)：$(123)$、$(132)$ | $(13)(12)$、$(12)(13)$ | $(12)(13)$、$(13)(12)$ |
| [题 (6)](hw03-stepwise.md#p-6)：$(13)$、$(23)$ | $(123)(12)$、$(12)(123)$ | $(12)(123)$、$(123)(12)$ |

- **易错点：** 先确认教材的乘法约定；只有不交轮换才能用 lcm；符号公式要计入不动点。
- **对应卡片：** [G-42](#g-42)、[G-25](hw04-diff.md#g-25)、[F-19](../foundations.md#f-19)、[F-28](../foundations.md#f-28)、[F-29](../foundations.md#f-29)。
- **例题：** [题 (4)](hw03-stepwise.md#p-4)；[补充题 S7](hw03-stepwise.md#p-s7)；[hw04 (1)](hw04-stepwise.md#p-1)（$S_4$、$A_4$ 的共轭类）。

### <a id="topic-i"></a>专题 I：生成元集与由一类元素生成的正规子群

- **方法模板：**
  1. 证 $\langle T\rangle=S_n$：逐级化归到已知的生成元——全体对换 ← $(1\,i)$ ← 相邻对换 ← $(1\,2)$ 与 $(1\,2\cdots n)$。工具是共轭搬运：$\pi(i\,j)\pi^{-1}=(\pi(i)\,\pi(j))$。
  2. 证"不生成"：找一个被所有生成元保持的结构（块系统、奇偶性、不动点集），再找一个不保持它的置换。
  3. $A_n$ 的生成元只能是偶置换：3-轮换，或 $(1\,2\,i)$。
  4. 由一类元素生成的子群：生成集共轭封闭 ⇒ 生成的子群正规；再验证它非平凡且是真子群，得到"非单"。
- **易错点：** 共轭公式依赖乘法约定；生成的子群可能是全群；3-轮换生成不了 $S_n$。
- **对应卡片：** [G-43](#g-43)、[G-27](hw04-diff.md#g-27)、[G-25](hw04-diff.md#g-25)、[G-32](hw05-diff.md#g-32)、[F-29](../foundations.md#f-29)。
- **例题：** [题 (5)](hw03-stepwise.md#p-5)[(6)](hw03-stepwise.md#p-6)[(7)](hw03-stepwise.md#p-7)；[补充题 S8](hw03-stepwise.md#p-s8)、[S9](hw03-stepwise.md#p-s9)；[hw04 (S2)](hw04-stepwise.md#p-s2)（$S_4$ 的正规子群）；[hw05 (S5)](hw05-stepwise.md#p-s5)（素数次传递置换群的非平凡正规子群传递；平凡子群 $\{e\}$ 显然不传递）。

---

## <a id="appendix"></a>附录：16 题完整证明

> 每一步都标注依据的逐步版见 `batches/hw03-stepwise.md`，其中引用的基础事实见 `foundations.md`。置换乘积从右往左计算。

<a id="app-1"></a>**(1)** (a) $S^1\subseteq\mathbb C^*$ 含 1，且 $z,w\in S^1$ 时 $\lvert zw^{-1}\rvert=\lvert z\rvert/\lvert w\rvert=1$，所以 $S^1$ 是 $\mathbb C^*$ 的子群，在乘法下成群。(b) $\lvert e^{2\pi ix}\rvert=1$；$e^{2\pi i(x+y)}=e^{2\pi ix}e^{2\pi iy}$，所以 $f$ 是同态；$z\in S^1$ 可写成 $e^{i\theta}$，$z=f(\theta/2\pi)$，所以 $f$ 是满射。(c) $e^{2\pi ix}=1\iff x\in\mathbb Z$，所以 $\ker f=\mathbb Z$。由第一同构定理，$\mathbb R/\mathbb Z\cong S^1$。∎（[G-39](#g-39)）

<a id="app-2"></a>**(2)** (a) 每个 $f_a$ 都是自同构；$f_a\circ f_b=f_{ab}$，$f_e=\mathrm{id}$，$f_a^{-1}=f_{a^{-1}}$，所以 $I(G)$ 在合成与取逆下封闭，是 $\operatorname{Aut}(G)$ 的子群。(b) $\varphi(a)=f_a$ 是 $G\to I(G)$ 的满同态；$f_a=\mathrm{id}\iff$ 对一切 $x$ 有 $ax=xa\iff a\in C(G)$。由第一同构定理，$G/C(G)\cong I(G)$。∎（[G-40](#g-40)）

<a id="app-3"></a>**(3)** 同态 $f$ 由 $b=f(1)$ 决定，$f(k)=kb$。由 $12\cdot1=0$ 得 $12b=0$，即 $18\mid12b$，即 $3\mid b$；反之 $3\mid b$ 时 $k\mapsto kb$ 良定且是同态。所以同态恰有 6 个，$b\in\{0,3,6,9,12,15\}$。$\ker f_b=\{k:\operatorname{ord}b\mid k\}$，$\operatorname{ord}b=18/\gcd(18,b)$：
- $b=0$：核为 $\mathbb Z_{12}$；
- $b=3,15$：$\operatorname{ord}b=6$，核为 $\{0,6\}$；
- $b=6,12$：$\operatorname{ord}b=3$，核为 $\{0,3,6,9\}$；
- $b=9$：$\operatorname{ord}b=2$，核为 $\{0,2,4,6,8,10\}$。

∎（[G-41](#g-41)）

<a id="app-4"></a>**(4)** 按从右往左逐点追踪，$\sigma$ 把 $1\mapsto4\mapsto2\mapsto7\mapsto1$，$3\leftrightarrow5$，$6\leftrightarrow9$，固定 8。
- (a) $\sigma=(1\,4\,2\,7)(3\,5)(6\,9)$。
- (b) $\sigma=(1\,7)(1\,2)(1\,4)(3\,5)(6\,9)$。
- (c) $\tau=(1\,4)(2\,3\,4)=(1\,4\,2\,3)$。直接展开得 $\tau=(34)(23)(12)(23)(34)\cdot(23)(34)$；$\tau$ 的逆序数为 5，最短的写法是 $\tau=(34)(23)(12)(34)(23)$。
- (d) $\operatorname{ord}\sigma=\operatorname{lcm}(4,2,2)=4$。
- (e) $\sigma^{-1}=(1\,7\,2\,4)(3\,5)(6\,9)$。
- (f) 有一个偶长轮换（4-轮换）和两个对换，共 3 个偶长轮换，$\mathrm{sgn}\,\sigma=-1$，$\sigma$ 是奇置换。
- (g) $\tau\sigma\tau^{-1}=(4\,2\,3\,7)(1\,5)(6\,9)$；$\tau^{-1}=(1\,3\,2\,4)$，$\tau^{-1}\sigma\tau=(3\,1\,4\,7)(2\,5)(6\,9)=(1\,4\,7\,3)(2\,5)(6\,9)$。

若采用从左往右的约定，结果见 [G-42](#g-42) 的易错点①。∎（[G-42](#g-42)、[G-25](hw04-diff.md#g-25)）

<a id="app-5"></a>**(5)** 每个置换是对换之积；含 1 的对换在生成元集中，不含 1 的对换 $(i\,j)=(1\,i)(1\,j)(1\,i)$。所以 $(12),\dots,(1n)$ 生成 $S_n$。$S_3$ 中：$e=(12)(12)$，$(23)=(12)(13)(12)$，$(123)=(13)(12)$，$(132)=(12)(13)$。∎（[G-43](#g-43)）

<a id="app-6"></a>**(6)** 记 $c=(1\,2\,\cdots\,n)$。$c^k(1\,2)c^{-k}=(1{+}k\ \ 2{+}k)$，所以 $\langle(12),c\rangle$ 含全部相邻对换，等于 $S_n$。$S_3$ 中：$e=(12)^2$，$(132)=(123)^2$，$(13)=(123)(12)$，$(23)=(12)(123)$。∎（[G-43](#g-43)）

<a id="app-7"></a>**(7)** $A_4=\{e,(12)(34),(13)(24),(14)(23),(123),(132),(124),(142),(134),(143),(234),(243)\}$，其中 2 阶元恰为 3 个双对换。它们连同 $e$ 组成 $V_4$，$V_4$ 是子群，所以它们生成 $V_4$。共轭保持轮换型，所以这 3 个元素组成的集合在 $A_4$ 的共轭下封闭，$V_4\trianglelefteq A_4$。$V_4$ 既不是 $\{e\}$ 也不是 $A_4$，所以 $A_4$ 不是单群。∎（[G-27](#patch-g-27) 补丁）

<a id="app-s1"></a>**(S1)** $z\mapsto\lvert z\rvert$、$z\mapsto z/\lvert z\rvert$、$x\mapsto\lvert x\rvert$、$\det$ 都是满同态，核分别为 $S^1$、$\mathbb R_{>0}$、$\{\pm1\}$、$SL_n(\mathbb R)$。由第一同构定理得四个同构。∎（[G-39](#g-39)）

<a id="app-s2"></a>**(S2)** (a) $x+\mathbb Z$ 的阶有限 $\iff$ 有 $m\ge1$ 使 $mx\in\mathbb Z\iff x\in\mathbb Q$。$x\mapsto e^{2\pi ix}$ 限制到 $\mathbb Q$ 上，像恰为 $\mu_\infty$，核为 $\mathbb Z$，所以 $\mathbb Q/\mathbb Z\cong\mu_\infty$。(b) $n$ 阶子群的元素都满足 $nx\in\mathbb Z$，而这样的陪集恰有 $n$ 个，构成 $\langle\frac1n+\mathbb Z\rangle$；所以 $n$ 阶子群唯一。(c) $z\mapsto z^n$ 是 $\mathbb C^*$ 的满同态（开 $n$ 次方），核为 $\mu_n$，所以 $\mathbb C^*/\mu_n\cong\mathbb C^*$。∎（[G-39](#g-39)）

<a id="app-s3"></a>**(S3)** $V_4$ 是 $S_4$ 的正规子群（[hw04 (S2)](hw04-stepwise.md#p-s2)）。$S_4$ 以共轭作用于三元集 $V_4\setminus\{e\}$，得同态 $\rho:S_4\to S_3$。$V_4$ 交换，所以 $V_4\le\ker\rho$；$(123)$ 把 $(12)(34)$ 共轭成 $(14)(23)$，所以 $(123)\notin\ker\rho$。$\ker\rho$ 是含 $V_4$ 的正规子群，又不是 $A_4$、$S_4$，所以 $\ker\rho=V_4$。$\lvert\rho(S_4)\rvert=24/4=6$，$\rho$ 是满射，$S_4/V_4\cong S_3$。∎（[G-39](#g-39)）

<a id="app-s4"></a>**(S4)** $\mathbb Z_n$ 的自同态恰为 $\mu_a(k)=ak$；$\mu_a$ 是双射 $\iff a$ 是生成元 $\iff\gcd(a,n)=1$；$\mu_a\mu_b=\mu_{ab}$。所以 $a\mapsto\mu_a$ 是 $U(n)\cong\operatorname{Aut}(\mathbb Z_n)$，$\lvert\operatorname{Aut}(\mathbb Z_n)\rvert=\varphi(n)$。$\mathbb Z$ 的生成元只有 $\pm1$，所以 $\operatorname{Aut}(\mathbb Z)=\{\pm\mathrm{id}\}\cong\mathbb Z_2$。∎（[G-41](#g-41)）

<a id="app-s5"></a>**(S5)** $\operatorname{Inn}(G)\le\operatorname{Aut}(G)$；若 $\operatorname{Aut}(G)$ 循环，则 $\operatorname{Inn}(G)\cong G/Z(G)$ 循环，由 [G-04](../foundations.md#g-04)，$G$ 交换。$n\ge3$ 时 $Z(S_n)=\{e\}$，$\operatorname{Inn}(S_n)\cong S_n$。$Z(D_4)$、$Z(Q_8)$ 都是 2 阶的，$\operatorname{Inn}(D_4)$、$\operatorname{Inn}(Q_8)$ 是 4 阶群；它们不循环（否则 $D_4$、$Q_8$ 交换），所以都同构于 $V_4$。∎（[G-40](#g-40)）

<a id="app-s6"></a>**(S6)** $S_3$ 的正规子群为 $\{e\},A_3,S_3$。$S_3\to\mathbb Z_6$ 的核不能是 $\{e\}$（$S_3$ 非交换）；核为 $A_3$ 时像是 $\{0,3\}$，同态是"偶置换 $\mapsto0$，奇置换 $\mapsto3$"；再加上零同态，共 2 个。$\mathbb Z_6\to S_3$ 的同态与满足 $x^6=e$ 的 $x\in S_3$ 一一对应，而 $S_3$ 的 6 个元素都满足，所以共 6 个。∎（[G-41](#g-41)）

<a id="app-s7"></a>**(S7)** 左乘 $s_k$ 只交换取值 $k$ 与 $k+1$，逆序数恰好变化 1。若 $\operatorname{inv}\sigma>0$，总能找到使逆序数减 1 的 $s_k$，所以 $\sigma$ 是 $\operatorname{inv}\sigma$ 个相邻对换之积，$\mathrm{sgn}\,\sigma=(-1)^{\operatorname{inv}\sigma}$。反之，$t$ 个相邻对换之积的逆序数至多为 $t$，所以 $\operatorname{inv}\sigma$ 是最少个数。∎（[G-42](#g-42)）

<a id="app-s8"></a>**(S8)** 3-轮换是偶置换。偶置换是偶数个对换之积，而两个对换之积为 $e$、$(a\,b)(a\,c)=(a\,c\,b)$ 或 $(a\,b)(c\,d)=(a\,c\,b)(a\,c\,d)$，所以 $A_n$ 由 3-轮换生成。又 $(1\,i\,2)=(1\,2\,i)^{-1}$，$(1\,a\,b)=(1\,2\,b)(1\,2\,a)^{-1}$，$(a\,b\,c)=(1\,a\,b)(1\,b\,c)$，所以 $(1\,2\,i)$ 已经生成全部 3-轮换。∎（[G-43](#g-43)）

<a id="app-s9"></a>**(S9)** 记 $d=b-a$。若 $\gcd(d,n)=1$，$c^d$ 是 $n$-轮换，且在它的轮换中 $a$ 后面紧跟 $b$；重新编号把 $c^d$ 变成 $(1\,2\cdots n)$、把 $(a\,b)$ 变成 $(1\,2)$，由[题 (6)](hw03-stepwise.md#p-6) 得 $\langle(a\,b),c\rangle\supseteq\langle(a\,b),c^d\rangle=S_n$。若 $g=\gcd(d,n)\ge2$，模 $g$ 的余数类被 $c$ 与 $(a\,b)$ 保持为块，因而被它们生成的群保持，而 $(1\,2)$ 不保持，所以生成的不是 $S_n$。$n=4$、$(1\,3)$ 时 $\gcd(2,4)=2$；$r=(1234)$、$s=(13)$ 满足 $srs^{-1}=r^{-1}$，生成的群为 $\{r^is^j\}$，共 8 个元素，即 $D_4$。∎（[G-43](#g-43)）
