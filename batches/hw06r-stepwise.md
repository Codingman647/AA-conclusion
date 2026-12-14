# 第六、七次作业之间的参考题 · 8 题逐步有据证明

> 每一步下面的【依据】说明这一步凭什么成立，被引用的内容都在括号里写出。
> 引用规则、基础事实 F-01~F-45 及其证明见 `foundations.md`。本批不新增 F；§0 的具名定理增加"有限交换群基本定理（初等因子形式）"，初等数论补充 $v_p(m)$ 与分拆数。作为依据使用的库卡片的证明位置：本批新卡 G-65~G-67 与本批补丁见 `batches/hw06r-diff.md`；其余卡片见各自所在的批次。
> 本批是第六、七次作业之间的一次作业，没有硬性要求提交，原题 (1)(2) 是所给的参考题（只有题目、没有解答）。"Abel 群"即交换群。
> 每题末尾的"参见"只指向引理库中的相关卡片，不作为推理依据。
> (S1)~(S6) 是补充题（经典题，非作业原题），专题分组见 `batches/hw06r-diff.md` 开头。
> 记号：$S_G(m)=\#\{x\in G:x^m=e\}$；$v_p(m)$ 为 $m$ 的素因子分解中 $p$ 的指数。

---

## <a id="p-1"></a>(1)
**题：** 试求 72 阶 Abel 群的同构类，并用两种不同的方式表示。

**第一种方式：初等因子形式**

1. $72=2^3\cdot3^2$。
    - 【依据】直接计算。
2. 设 $G$ 是 72 阶交换群。$G\cong\mathbb Z_{2^{f_1}}\times\cdots\times\mathbb Z_{2^{f_k}}\times\mathbb Z_{3^{g_1}}\times\cdots\times\mathbb Z_{3^{g_l}}$，其中 $f_1\ge\cdots\ge f_k\ge1$，$g_1\ge\cdots\ge g_l\ge1$，这些方幂由 $G$ 的同构类唯一确定，且 $f_1+\cdots+f_k=3$，$g_1+\cdots+g_l=2$。
    - 【依据】§0 具名定理（有限交换群基本定理：素数幂阶循环群之积，初等因子唯一）；[hw06 (10)](hw06-stepwise.md#p-10)(a)(b)（直积的因子可以交换顺序、重新组合）；外直积的阶等于各因子阶之积；§0 初等数论（算术基本定理：比较 72 的素因子分解，不会出现 2、3 以外的素数）。
3. $(f_1,\dots,f_k)$ 是 3 的分拆：$(3)$、$(2,1)$、$(1,1,1)$；$(g_1,\dots,g_l)$ 是 2 的分拆：$(2)$、$(1,1)$。
    - 【依据】§0 初等数论（分拆的定义）；逐一列举。
4. 反之，每组分拆对应的直积都是 72 阶交换群；两组不同的分拆给出的群初等因子不同，所以不同构。于是 72 阶交换群恰有 $3\times2=6$ 个同构类：① $\mathbb Z_8\times\mathbb Z_9$；② $\mathbb Z_8\times\mathbb Z_3\times\mathbb Z_3$；③ $\mathbb Z_2\times\mathbb Z_4\times\mathbb Z_9$；④ $\mathbb Z_2\times\mathbb Z_4\times\mathbb Z_3\times\mathbb Z_3$；⑤ $\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_9$；⑥ $\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_3\times\mathbb Z_3$。
    - 【依据】循环群交换，交换群的外直积交换（逐分量运算）；外直积的阶；§0 具名定理（初等因子唯一：若两个直积同构，则它们的初等因子相同）；第 2、3 步；乘法原理。

**第二种方式：不变因子形式**（$\mathbb Z_{d_1}\times\cdots\times\mathbb Z_{d_t}$，$d_1>1$，$d_1\mid d_2\mid\cdots\mid d_t$）

5. <a id="p-1-5"></a>用 $\gcd(a,b)=1$ ⇒ $\mathbb Z_a\times\mathbb Z_b\cong\mathbb Z_{ab}$ 重组：
    - ① $\mathbb Z_8\times\mathbb Z_9\cong\mathbb Z_{72}$；
    - ② $\mathbb Z_8\times\mathbb Z_3\times\mathbb Z_3\cong\mathbb Z_3\times(\mathbb Z_8\times\mathbb Z_3)\cong\mathbb Z_3\times\mathbb Z_{24}$；
    - ③ $\mathbb Z_2\times\mathbb Z_4\times\mathbb Z_9\cong\mathbb Z_2\times(\mathbb Z_4\times\mathbb Z_9)\cong\mathbb Z_2\times\mathbb Z_{36}$；
    - ④ $\mathbb Z_2\times\mathbb Z_4\times\mathbb Z_3\times\mathbb Z_3\cong(\mathbb Z_2\times\mathbb Z_3)\times(\mathbb Z_4\times\mathbb Z_3)\cong\mathbb Z_6\times\mathbb Z_{12}$；
    - ⑤ $\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_9\cong\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_{18}$；
    - ⑥ $\mathbb Z_2^3\times\mathbb Z_3^2\cong\mathbb Z_2\times(\mathbb Z_2\times\mathbb Z_3)\times(\mathbb Z_2\times\mathbb Z_3)\cong\mathbb Z_2\times\mathbb Z_6\times\mathbb Z_6$。
    - 【依据】[G-10](hw06-diff.md#g-10) 特例（$\mathbb Z_m\times\mathbb Z_n\cong\mathbb Z_{mn}\iff\gcd(m,n)=1$）；[hw06 (10)](hw06-stepwise.md#p-10)(a)(b)（交换、重组因子）；[hw06 (13)](hw06-stepwise.md#p-13)（各因子分别同构 ⇒ 直积同构）；同构的复合是同构。
6. 各行满足整除链：$72$；$3\mid24$；$2\mid36$；$6\mid12$；$2\mid2\mid18$；$2\mid6\mid6$，且首项大于 1。这就是第二种表示。规律：把每个素数的指数从大到小排好，同一名次相乘，例如 ④ 中 2 的指数为 $(2,1)$、3 的指数为 $(1,1)$，得 $d_2=2^2\cdot3=12$，$d_1=2\cdot3=6$。
    - 【依据】直接计算；第 5 步逐行核对。

**用不变量直接验证 6 类两两不同构**

7. <a id="p-1-7"></a>由 $S_{\mathbb Z_n}(m)=\gcd(m,n)$ 与 $S_{G_1\times G_2}(m)=S_{G_1}(m)S_{G_2}(m)$，① 到 ⑥ 的 $S(2)$ 依次为 $2,2,4,4,8,8$，$S(3)$ 依次为 $3,9,3,9,3,9$；六对 $(S(2),S(3))$ 两两不同。同构 $\varphi$ 把 $x^m=e$ 的解一一映成解，所以 $S(m)$ 是同构不变量，六个群两两不同构。
    - 【依据】[G-24(1)(2)](hw06-diff.md#g-24)；直接计算；$\varphi(x)^m=\varphi(x^m)$，$\varphi$ 是双射。

∎ 参见 [G-65](hw06r-diff.md#g-65)。

---

## <a id="p-2"></a>(2)
**题：** 设 $G$ 是有限 Abel 群。证明：对 $\lvert G\rvert$ 的每个正因子 $d$，$G$ 中都存在 $d$ 阶子群。

对 $\lvert G\rvert$ 作强归纳：设结论对阶小于 $\lvert G\rvert$ 的一切有限交换群成立。

1. 若 $d=1$，$\{e\}$ 是 1 阶子群（这也包括 $\lvert G\rvert=1$）。下设 $d>1$。
    - 【依据】子群的定义。
2. <a id="p-2-2"></a>取 $d$ 的一个素因子 $p$。$p\mid d\mid\lvert G\rvert$，所以 $G$ 有 $p$ 阶元 $a$；$N=\langle a\rangle$ 是 $p$ 阶子群。
    - 【依据】§0 初等数论（大于 1 的整数有素因子）；Cauchy 定理（素数 $p$ 整除 $\lvert G\rvert$ ⇒ 有 $p$ 阶元）；[F-01(ii)](../foundations.md#f-01)（$\lvert\langle a\rangle\rvert=\operatorname{ord}a$）。
3. $N\trianglelefteq G$，$G/N$ 是交换群，$\lvert G/N\rvert=\lvert G\rvert/p<\lvert G\rvert$。
    - 【依据】交换群的子群都正规；$(xN)(yN)=xyN=yxN=(yN)(xN)$；Lagrange 定理。
4. $\frac dp$ 是 $\frac{\lvert G\rvert}p$ 的正因子，由归纳假设，$G/N$ 有 $\frac dp$ 阶子群 $\bar H$。
    - 【依据】$d\mid\lvert G\rvert$；第 3 步；归纳假设。
5. <a id="p-2-5"></a>记 $\pi:G\to G/N$ 为自然映射，$H=\pi^{-1}(\bar H)$。则 $N\le H\le G$，$H/N=\bar H$。
    - 【依据】[F-45(i)(ii)](../foundations.md#f-45)（含 $N$ 的子群与 $G/N$ 的子群一一对应，逆为 $\bar L\mapsto\pi^{-1}(\bar L)$）。
6. <a id="p-2-6"></a>$\lvert H\rvert=\lvert H/N\rvert\cdot\lvert N\rvert=\frac dp\cdot p=d$。
    - 【依据】[F-45(iv)](../foundations.md#f-45)（$\lvert H/N\rvert=\lvert H\rvert/\lvert N\rvert$）；第 2、4、5 步。

**另证一**（Sylow 分解）

7. <a id="p-2-7"></a>$G$ 交换，每个 Sylow 子群都正规，所以 $n_p=1$；$G$ 是它的各 Sylow 子群 $P_1,\dots,P_s$ 的内直积，$\lvert P_i\rvert=p_i^{a_i}$，$\lvert G\rvert=\prod_ip_i^{a_i}$（$p_i$ 为 $\lvert G\rvert$ 的互异素因子）。
    - 【依据】交换群的子群都正规；[F-11](../foundations.md#f-11)（Sylow 子群正规 ⇔ $n_p=1$）；[G-11](hw06-diff.md#g-11)（Sylow 全正规 ⇒ 各 Sylow 子群的内直积）。
8. <a id="p-2-8"></a>$d=\prod_ip_i^{c_i}$，$0\le c_i\le a_i$。取 $H_i\le P_i$，$\lvert H_i\rvert=p_i^{c_i}$。
    - 【依据】$d\mid\lvert G\rvert$，算术基本定理；[G-16](../foundations.md#g-16)（$p^a$ 阶群对 $0\le k\le a$ 有 $p^k$ 阶子群）。
9. <a id="p-2-9"></a>令 $K_j=H_1\cdots H_j$。对 $j$ 归纳：$K_j\le G$，$\lvert K_j\rvert=\prod_{i\le j}p_i^{c_i}$。$j=1$ 成立；若对 $j$ 成立，$K_j$ 与 $H_{j+1}$ 的阶互素，交平凡，所以 $K_{j+1}=K_jH_{j+1}\le G$，$\lvert K_{j+1}\rvert=\lvert K_j\rvert\lvert H_{j+1}\rvert$。
    - 【依据】[F-16(i)](../foundations.md#f-16)（正规子群与子群之积是子群；交换群中子群都正规）；[F-04](../foundations.md#f-04)（阶互素的子群交平凡）；[G-08(b)](../foundations.md#g-08)（$\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert$）。
10. $H=K_s$ 是 $d$ 阶子群。
    - 【依据】第 8、9 步。

**另证二**（基本定理）

11. 设 $\psi:G\to\prod_{k=1}^r\mathbb Z_{q_k^{e_k}}$ 是同构（$q_k$ 为素数，$e_k\ge1$）。对每个素数 $p$，$v_p(d)\le v_p(\lvert G\rvert)=\sum_{q_k=p}e_k$，所以可以取整数 $0\le c_k\le e_k$，使 $\sum_{q_k=p}c_k=v_p(d)$（按 $k$ 的顺序依次取尽可能大的 $c_k$）。
    - 【依据】§0 具名定理（有限交换群基本定理）；外直积的阶；算术基本定理；$d\mid\lvert G\rvert$。
12. <a id="p-2-12"></a>$\mathbb Z_{q_k^{e_k}}$ 有 $q_k^{c_k}$ 阶子群 $C_k$；$C_1\times\cdots\times C_r$ 是 $\prod\mathbb Z_{q_k^{e_k}}$ 的子群，阶为 $\prod_kq_k^{c_k}=\prod_pp^{v_p(d)}=d$。
    - 【依据】[G-36(ii)](hw02-diff.md#g-36)（$n$ 阶循环群对 $n$ 的每个正因子有子群）；子群判别法（逐分量）；外直积的阶；第 11 步。
13. <a id="p-2-13"></a>$\psi^{-1}(C_1\times\cdots\times C_r)$ 是 $G$ 的 $d$ 阶子群。
    - 【依据】[F-15(ii)](../foundations.md#f-15)（同构把子群映成同阶子群），用于 $\psi^{-1}$。

∎ 参见 [G-66](hw06r-diff.md#g-66)。

---

## <a id="p-s1"></a>(S1)
**题：**（补充题）(a) 设 $p$ 是素数，写出 $p^4$ 阶交换群的全部同构类。(b) 求 $2^5\cdot3^4\cdot7$ 阶交换群的同构类个数。(c) 证明：正整数 $n$ 满足"每个 $n$ 阶交换群都是循环群"，当且仅当 $n$ 没有平方因子。

**(a)**

1. $p^4$ 阶交换群的初等因子都是 $p$ 的方幂，指数组成 4 的一个分拆；反之每个分拆给出一个 $p^4$ 阶交换群，不同的分拆给出不同构的群。
    - 【依据】§0 具名定理（有限交换群基本定理，初等因子唯一）；外直积的阶；算术基本定理（$p^4$ 的素因子只有 $p$）。
2. 4 的分拆为 $4$、$3+1$、$2+2$、$2+1+1$、$1+1+1+1$，所以恰有 5 类：$\mathbb Z_{p^4}$，$\mathbb Z_p\times\mathbb Z_{p^3}$，$\mathbb Z_{p^2}\times\mathbb Z_{p^2}$，$\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_{p^2}$，$\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_p\times\mathbb Z_p$。只有一个素数时，不变因子就是初等因子从小到大排列，两种形式相同。
    - 【依据】逐一列举；第 1 步；不变因子的整除链对同一素数的方幂就是指数递增。

**(b)**

3. $2^5\cdot3^4\cdot7$ 阶交换群的初等因子中，2、3、7 的指数分别组成 5、4、1 的分拆，三者独立选取，不同的选法给出不同构的群。
    - 【依据】与第 1 步相同（算术基本定理比较各素数的指数）。
4. 5 的分拆有 7 个（$5$、$4+1$、$3+2$、$3+1+1$、$2+2+1$、$2+1+1+1$、$1+1+1+1+1$），4 的分拆有 5 个（第 2 步），1 的分拆有 1 个，所以共有 $7\cdot5\cdot1=35$ 个同构类。
    - 【依据】逐一列举；第 3 步；乘法原理。

**(c)**

5. （⇐）设 $n$ 无平方因子。$n=1$ 时只有平凡群，它是循环群。$n>1$ 时 $n=p_1\cdots p_s$（$p_i$ 互异），每个 $p_i$ 的指数为 1，只有分拆 $(1)$，所以 $n$ 阶交换群 $G\cong\mathbb Z_{p_1}\times\cdots\times\mathbb Z_{p_s}$。
    - 【依据】算术基本定理；与第 1 步相同的论证。
6. <a id="p-s1-6"></a>$\mathbb Z_{p_1}\times\cdots\times\mathbb Z_{p_s}\cong\mathbb Z_n$，所以 $G$ 是循环群。
    - 【依据】[G-10](hw06-diff.md#g-10) 特例（$\gcd(a,b)=1$ ⇒ $\mathbb Z_a\times\mathbb Z_b\cong\mathbb Z_{ab}$），逐次合并（$p_1\cdots p_j$ 与 $p_{j+1}$ 互素）。
7. <a id="p-s1-7"></a>（⇒）设有素数 $p$ 使 $p^2\mid n$。$\mathbb Z_p\times\mathbb Z_{n/p}$ 是 $n$ 阶交换群，两个因子都非平凡（$n/p\ge p\ge2$），且 $p\mid n/p$，$\gcd(p,n/p)=p>1$，所以它不是循环群。
    - 【依据】外直积的阶；循环群交换、交换群的直积交换；[G-10(ii)](hw06-diff.md#g-10)（非平凡的 $G_1\times G_2$ 循环 ⇔ 两者都是有限循环群且阶互素）。

∎ 参见 [G-65](hw06r-diff.md#g-65)。

---

## <a id="p-s2"></a>(S2)
**题：**（补充题）判断下列各对群是否同构，并说明理由：(a) $\mathbb Z_6\times\mathbb Z_{20}$ 与 $\mathbb Z_{12}\times\mathbb Z_{10}$；(b) $\mathbb Z_6\times\mathbb Z_{12}$ 与 $\mathbb Z_2\times\mathbb Z_{36}$；(c) $\mathbb Z_4\times\mathbb Z_{18}$ 与 $\mathbb Z_2\times\mathbb Z_{36}$。

**(a) 同构**

1. <a id="p-s2-1"></a>$\mathbb Z_6\cong\mathbb Z_2\times\mathbb Z_3$，$\mathbb Z_{20}\cong\mathbb Z_4\times\mathbb Z_5$，$\mathbb Z_{12}\cong\mathbb Z_4\times\mathbb Z_3$，$\mathbb Z_{10}\cong\mathbb Z_2\times\mathbb Z_5$。
    - 【依据】[G-10](hw06-diff.md#g-10) 特例（$\gcd(m,n)=1$ ⇒ $\mathbb Z_m\times\mathbb Z_n\cong\mathbb Z_{mn}$）。
2. <a id="p-s2-2"></a>两个群都同构于 $\mathbb Z_2\times\mathbb Z_3\times\mathbb Z_4\times\mathbb Z_5$，所以彼此同构；不变因子形式为 $(\mathbb Z_2)\times(\mathbb Z_3\times\mathbb Z_4\times\mathbb Z_5)\cong\mathbb Z_2\times\mathbb Z_{60}$。
    - 【依据】第 1 步；[hw06 (13)](hw06-stepwise.md#p-13)（各因子分别同构 ⇒ 直积同构）；[hw06 (10)](hw06-stepwise.md#p-10)(a)(b)（交换、重组因子）；[G-10](hw06-diff.md#g-10) 特例；同构的复合与逆是同构。

**(b) 不同构**

3. <a id="p-s2-3"></a>$\mathbb Z_6\times\mathbb Z_{12}$ 中 $(x,y)$ 的阶为 $\operatorname{lcm}(\operatorname{ord}x,\operatorname{ord}y)$，而 $\operatorname{ord}x\mid6$、$\operatorname{ord}y\mid12$，所以每个元素的阶整除 12。
    - 【依据】[G-10(i)](hw06-diff.md#g-10)（直积中元素的阶为各分量阶的 lcm）；[F-01(iii)](../foundations.md#f-01)（有限群中元素的阶整除群的阶）；§0 初等数论（公倍数是 lcm 的倍数）。
4. <a id="p-s2-4"></a>$\mathbb Z_2\times\mathbb Z_{36}$ 中 $(0,1)$ 的阶为 $\operatorname{lcm}(1,36)=36$。
    - 【依据】[G-10(i)](hw06-diff.md#g-10)；[F-06](../foundations.md#f-06)（$\mathbb Z_n$ 中 1 的阶为 $n$）。
5. <a id="p-s2-5"></a>同构保持元素的阶，所以二者不同构。（用初等因子看：前者为 $2,4,3,3$，后者为 $2,4,9$。）
    - 【依据】[F-15(i)](../foundations.md#f-15)；第 3、4 步。

**(c) 同构**

6. <a id="p-s2-6"></a>$\mathbb Z_{18}\cong\mathbb Z_2\times\mathbb Z_9$，$\mathbb Z_{36}\cong\mathbb Z_4\times\mathbb Z_9$，所以 $\mathbb Z_4\times\mathbb Z_{18}\cong\mathbb Z_4\times\mathbb Z_2\times\mathbb Z_9\cong\mathbb Z_2\times(\mathbb Z_4\times\mathbb Z_9)\cong\mathbb Z_2\times\mathbb Z_{36}$。
    - 【依据】[G-10](hw06-diff.md#g-10) 特例；[hw06 (10)](hw06-stepwise.md#p-10)(a)(b)；[hw06 (13)](hw06-stepwise.md#p-13)。
7. 注意 $\mathbb Z_4\times\mathbb Z_{18}$ 不是不变因子形式（$4\nmid18$），$\mathbb Z_2\times\mathbb Z_{36}$ 才是（$2\mid36$）。
    - 【依据】直接计算。

∎ 参见 [G-65](hw06r-diff.md#g-65)。

---

## <a id="p-s3"></a>(S3)
**题：**（补充题）设 $G$ 是有限交换群。证明以下三条等价：(i) $G$ 是循环群；(ii) 对每个素数 $p$，方程 $x^p=e$ 在 $G$ 中至多有 $p$ 个解；(iii) 对每个素数 $p$，$G$ 至多有一个 $p$ 阶子群。并举例说明 (iii) ⇒ (i) 对非交换群不成立。

**(i) ⇒ (iii)**

1. <a id="p-s3-1"></a>循环群对每个正整数 $k$ 至多有一个 $k$ 阶子群，特别地对每个素数 $p$ 至多有一个 $p$ 阶子群。
    - 【依据】[G-36(ii)](hw02-diff.md#g-36)（$n$ 阶循环群对 $d\mid n$ 恰有一个 $d$ 阶子群，没有其他阶的子群）。

**(iii) ⇒ (ii)**

2. <a id="p-s3-2"></a>若 $x^p=e$ 且 $x\neq e$，则 $\operatorname{ord}x=p$，$\langle x\rangle$ 是 $p$ 阶子群。
    - 【依据】[F-01(i)(ii)](../foundations.md#f-01)（$x^p=e\iff\operatorname{ord}x\mid p$；$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）；$p$ 是素数。
3. 由 (iii)，所有这样的 $\langle x\rangle$ 都等于同一个 $p$ 阶子群 $P$，所以 $x^p=e$ 的全部解都在 $P$ 中（$e\in P$），至多 $p$ 个；若 $G$ 没有 $p$ 阶子群，则只有解 $e$。
    - 【依据】第 2 步；(iii)。

**(ii) ⇒ (i)**

4. $\lvert G\rvert=1$ 时 $G$ 循环。设 $\lvert G\rvert>1$，取同构 $\psi:G\to\prod_{k=1}^r\mathbb Z_{q_k^{e_k}}$（$q_k$ 为素数，$e_k\ge1$）。对素数 $p$，记 $r_p$ 为满足 $q_k=p$ 的 $k$ 的个数。
    - 【依据】§0 具名定理（有限交换群基本定理）。
5. <a id="p-s3-5"></a>$S_G(p)=\prod_k\gcd(p,q_k^{e_k})=p^{r_p}$。
    - 【依据】$\psi$ 把 $x^p=e$ 的解一一映成解（$\psi(x)^p=\psi(x^p)$）；[G-24(1)(2)](hw06-diff.md#g-24)（$S_{\mathbb Z_n}(m)=\gcd(m,n)$，直积中解数相乘）；$\gcd(p,q^e)=p$ 当 $q=p$，否则为 1。
6. 由 (ii)，$p^{r_p}\le p$，所以对每个素数 $p$ 有 $r_p\le1$：各 $q_k$ 两两不同。
    - 【依据】第 5 步。
7. <a id="p-s3-7"></a>各 $q_k^{e_k}$ 两两互素，所以 $\prod_k\mathbb Z_{q_k^{e_k}}\cong\mathbb Z_{\lvert G\rvert}$，$G$ 循环。
    - 【依据】[G-10](hw06-diff.md#g-10) 特例，逐次合并；第 4 步；同构保持循环性。

**非交换的反例**

8. <a id="p-s3-8"></a>$Q_8$ 中唯一的 2 阶元是 $-1$，所以 2 阶子群只有 $\{\pm1\}$；奇素数 $p\nmid8$，没有 $p$ 阶子群。所以 $Q_8$ 满足 (iii)。
    - 【依据】[F-25(i)](../foundations.md#f-25)；Lagrange 定理。
9. <a id="p-s3-9"></a>$Q_8$ 中元素的阶为 1、2、4，没有 8 阶元，所以不循环。
    - 【依据】[F-25(i)](../foundations.md#f-25)；循环群的生成元的阶等于群的阶（[F-01(ii)](../foundations.md#f-01)）。

∎ 参见 [G-67](hw06r-diff.md#g-67)、[G-12](hw06r-diff.md#patch-g-12) 补丁。

---

## <a id="p-s4"></a>(S4)
**题：**（补充题）设 $F$ 是域，$G$ 是乘法群 $F^*=F\setminus\{0\}$ 的有限子群。证明 $G$ 是循环群；特别地，$p$ 为素数时 $U(\mathbb Z_p)$ 是循环群。

1. $G$ 是有限交换群。
    - 【依据】域的乘法交换；$G$ 有限。
2. 对每个素数 $p$，$G$ 中 $x^p=1$ 的解都是 $x^p-1\in F[x]$ 在 $F$ 中的根；这个多项式非零、次数为 $p$，所以至多有 $p$ 个解。
    - 【依据】§0 域与多项式的常用事实（$n$ 次非零多项式在域中至多有 $n$ 个根）。
3. 由[补充题 S3](#p-s3)（(ii) ⇒ (i)），$G$ 是循环群。
    - 【依据】第 1、2 步；[补充题 S3](#p-s3)。
4. <a id="p-s4-4"></a>另证：对 $\lvert G\rvert$ 的每个正因子 $d$，$x^d=1$ 在 $F$ 中至多 $d$ 个根，所以在 $G$ 中至多 $d$ 个解；由方程根数循环判据，$G$ 循环。
    - 【依据】§0 域与多项式的常用事实；[G-12](../lemma-library.md#g-12)（$\lvert G\rvert=n$ 循环 $\iff$ 对每个 $d\mid n$，$x^d=e$ 至多 $d$ 个解）。
5. <a id="p-s4-5"></a>$p$ 为素数时 $\mathbb Z_p$ 是域，其单位恰为非零元，$U(\mathbb Z_p)=\mathbb Z_p\setminus\{0\}$ 是有限群，所以循环。
    - 【依据】[G-57](hw07-diff.md#g-57)（$\mathbb Z_n$ 是域 $\iff n$ 是素数）；域的定义（非零元都是单位）；第 1~3 步。

∎ 参见 [G-67](hw06r-diff.md#g-67)、[G-12](hw06r-diff.md#patch-g-12) 补丁。

---

## <a id="p-s5"></a>(S5)
**题：**（补充题）设 $G$ 是有限交换群，$m=\max\{\operatorname{ord}x:x\in G\}$。证明：(a) 对一切 $x\in G$ 有 $\operatorname{ord}x\mid m$；(b) $G$ 循环 $\iff m=\lvert G\rvert$；(c) 举例说明 (a) 对非交换群不成立。

**(a)**

1. <a id="p-s5-1"></a>$G$ 有限，元素的阶都有限且有最大值；取 $a$ 使 $\operatorname{ord}a=m$。
    - 【依据】[F-01(iii)](../foundations.md#f-01)。
2. 设有 $x$，$k=\operatorname{ord}x$，$k\nmid m$。则有素数 $p$ 使 $s=v_p(k)>j=v_p(m)$。写 $k=p^sk'$，$m=p^jm'$，$p\nmid k'$，$p\nmid m'$。
    - 【依据】§0 初等数论（算术基本定理：$k\mid m\iff$ 对一切素数 $p$ 有 $v_p(k)\le v_p(m)$）。
3. <a id="p-s5-3"></a>$b=x^{k'}$ 的阶为 $k/\gcd(k,k')=p^s$；$c=a^{p^j}$ 的阶为 $m/\gcd(m,p^j)=m'$。
    - 【依据】[G-36(i)](hw02-diff.md#g-36)（$n$ 阶循环群中 $\operatorname{ord}g^r=n/\gcd(n,r)$），分别用于 $\langle x\rangle$ 与 $\langle a\rangle$；$\gcd(p^sk',k')=k'$，$\gcd(p^jm',p^j)=p^j$。
4. <a id="p-s5-4"></a>$bc=cb$，$\gcd(p^s,m')=1$，所以 $\operatorname{ord}(bc)=p^sm'$。
    - 【依据】$G$ 交换；$p\nmid m'$；[G-09](../foundations.md#g-09)（交换且阶互素 ⇒ 乘积的阶为两阶之积）。
5. $p^sm'>p^jm'=m$，与 $m$ 是最大阶矛盾。所以 $\operatorname{ord}x\mid m$ 对一切 $x$ 成立。
    - 【依据】$s>j$；第 1、4 步。

**(b)**

6. <a id="p-s5-6"></a>若 $G=\langle g\rangle$，则 $\operatorname{ord}g=\lvert G\rvert$；每个元素的阶整除 $\lvert G\rvert$，所以 $m=\lvert G\rvert$。
    - 【依据】[F-01(ii)(iii)](../foundations.md#f-01)。
7. <a id="p-s5-7"></a>若 $m=\lvert G\rvert$，则 $\lvert\langle a\rangle\rvert=\lvert G\rvert$，$\langle a\rangle=G$，$G$ 循环。
    - 【依据】[F-01(ii)](../foundations.md#f-01)；§0 有限集计数（有限集的子集与它等大时二者相等）。

**(c)**

8. <a id="p-s5-8"></a>$S_3$ 中元素的阶为 1、2、3，最大值为 3，而 $(1\,2)$ 的阶 2 不整除 3。
    - 【依据】$S_3$ 的元素为 $e$、3 个对换、2 个 3-轮换；[F-28](../foundations.md#f-28)（轮换的阶等于长度）。

∎ 参见 [G-67](hw06r-diff.md#g-67)。

---

## <a id="p-s6"></a>(S6)
**题：**（补充题）确定乘法群 $U(\mathbb Z_9)$、$U(\mathbb Z_8)$、$U(\mathbb Z_{15})$ 的同构类型（写成初等因子形式）。

1. <a id="p-s6-1"></a>$n\ge2$ 时 $U(\mathbb Z_n)$ 是 $\varphi(n)$ 阶交换群；$\varphi(9)=6$，$\varphi(8)=4$，$\varphi(15)=8$。
    - 【依据】[G-61](hw01-diff.md#g-61)（$U(\mathbb Z_n)$ 是交换群，阶为 $\varphi(n)$）；[F-27](../foundations.md#f-27)（Euler 函数）。

**$U(\mathbb Z_9)$**

2. <a id="p-s6-2"></a>$6=2\cdot3$ 无平方因子，所以 $U(\mathbb Z_9)$ 循环，$U(\mathbb Z_9)\cong\mathbb Z_6\cong\mathbb Z_2\times\mathbb Z_3$。直接验证：模 9 时 $2^1,\dots,2^6$ 依次为 $2,4,8,7,5,1$，$[2]$ 的阶为 6。
    - 【依据】[补充题 S1](#p-s1)(c)；[F-14](../foundations.md#f-14)（$n$ 阶循环群同构于 $\mathbb Z_n$）；[G-10](hw06-diff.md#g-10) 特例；直接计算。

**$U(\mathbb Z_8)$**

3. <a id="p-s6-3"></a>4 阶交换群的初等因子是 2 的方幂，指数组成 2 的分拆：$(2)$ 对应 $\mathbb Z_4$，$S(2)=\gcd(2,4)=2$；$(1,1)$ 对应 $\mathbb Z_2\times\mathbb Z_2$，$S(2)=4$。
    - 【依据】§0 具名定理（有限交换群基本定理）；[G-24(1)(2)](hw06-diff.md#g-24)。
4. $U(\mathbb Z_8)=\{1,3,5,7\}$，$3^2=9\equiv1$，$5^2=25\equiv1$，$7^2=49\equiv1\pmod8$，所以 $x^2=1$ 有 4 个解，$U(\mathbb Z_8)\cong\mathbb Z_2\times\mathbb Z_2$。
    - 【依据】直接计算；第 3 步；$S(2)$ 是同构不变量（同构把解一一映成解）。

**$U(\mathbb Z_{15})$**

5. <a id="p-s6-5"></a>8 阶交换群按 3 的分拆有三类：$\mathbb Z_8$（$S(2)=2$）、$\mathbb Z_2\times\mathbb Z_4$（$S(2)=4$）、$\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2$（$S(2)=8$）。
    - 【依据】§0 具名定理；[G-24(1)(2)](hw06-diff.md#g-24)；3 的分拆为 $3$、$2+1$、$1+1+1$。
6. $U(\mathbb Z_{15})=\{1,2,4,7,8,11,13,14\}$，模 15 的平方依次为 $1,4,1,4,4,1,4,1$，所以 $x^2=1$ 恰有 4 个解 $1,4,11,14$，$U(\mathbb Z_{15})\cong\mathbb Z_2\times\mathbb Z_4$。（例如 $[2]$ 的阶为 4：$2,4,8,16\equiv1$。）
    - 【依据】直接计算（$\gcd(a,15)=1$ 的 $1\le a\le15$）；第 5 步；$S(2)$ 是同构不变量。

∎ 参见 [G-61](hw06r-diff.md#patch-g-61) 补丁、[G-65](hw06r-diff.md#g-65)。
