# 第三次作业 · 16 题逐步有据证明

> 每一步下面的【依据】说明这一步凭什么成立，被引用的内容都在括号里写出。
> 引用规则、基础事实 F-01~F-29 及其证明见 `foundations.md`（本批新增 F-28、F-29；§0 的"数系与复数"一项是本批起可直接引用的复数事实）。作为依据使用的库卡片的证明位置：本批新卡 G-39~G-43 与本批补丁见 `batches/hw03-diff.md`；其余卡片见各自所在的批次。
> 置换乘积一律从右往左计算（先作用右边的置换），与 F-19、G-25 一致；从左往右约定下的结果见 `batches/hw03-diff.md` 中 G-42 的易错点。
> 每题末尾的"参见"只指向引理库中的相关卡片，不作为推理依据。
> (S1)~(S9) 是补充题（经典题，非作业原题），专题分组见 `batches/hw03-diff.md` 开头。

---

## <a id="p-1"></a>(1)
**题：** 整数加法群 $\mathbb Z$ 是实数加法群 $\mathbb R$ 的正规子群，来确定商群 $\mathbb R/\mathbb Z$。(a) 验证模为 1 的复数全体在乘法运算下构成群，记作 $S^1$。(b) 验证映射 $f:\mathbb R\to S^1$，$x\mapsto e^{2\pi ix}$ 是群的满同态。(c) 验证 $f$ 的核恰为全体整数，从而商群 $\mathbb R/\mathbb Z\simeq S^1$。

**(a)**

1. $S^1=\{z\in\mathbb C:\lvert z\rvert=1\}\subseteq\mathbb C^*$，且 $1\in S^1$。
    - 【依据】§0 数系与复数（$\lvert z\rvert=0\iff z=0$；$\lvert1\rvert=1$）。
2. 若 $z,w\in S^1$，则 $\lvert zw^{-1}\rvert=\lvert z\rvert/\lvert w\rvert=1$，所以 $zw^{-1}\in S^1$。
    - 【依据】§0（$\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$，因而 $\lvert w^{-1}\rvert=1/\lvert w\rvert$）。
3. $S^1$ 是 $\mathbb C^*$ 的子群，因而在乘法下是群。
    - 【依据】第 1、2 步；子群判别法；$\mathbb C^*$ 是乘法群（§0）。

**(b)**

4. 对 $x\in\mathbb R$，$\lvert e^{2\pi ix}\rvert=1$，所以 $f$ 确实映到 $S^1$。
    - 【依据】§0（$\lvert e^{i\theta}\rvert=1$）。
5. $f(x+y)=e^{2\pi i(x+y)}=e^{2\pi ix}e^{2\pi iy}=f(x)f(y)$，所以 $f$ 是同态。
    - 【依据】§0（$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$）。
6. 任取 $z\in S^1$，写 $z=\lvert z\rvert e^{i\theta}=e^{i\theta}$，则 $z=f(\theta/2\pi)$，所以 $f$ 是满射。
    - 【依据】§0（极坐标：非零复数可写成 $\lvert z\rvert e^{i\theta}$）；$\lvert z\rvert=1$。

**(c)**

7. $x\in\ker f\iff e^{2\pi ix}=1\iff2\pi x\in2\pi\mathbb Z\iff x\in\mathbb Z$，所以 $\ker f=\mathbb Z$。
    - 【依据】§0（$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$）。
8. $\mathbb Z\trianglelefteq\mathbb R$，且 $x+\mathbb Z\mapsto e^{2\pi ix}$ 是同构 $\mathbb R/\mathbb Z\cong S^1$。
    - 【依据】同态的核是正规子群（也可由 $\mathbb R$ 交换直接得到）；第 5–7 步；第一同构定理。

∎ 参见 [G-39](hw03-diff.md#g-39)。

---

## <a id="p-2"></a>(2)
**题：** 对群 $G$ 中任意元素 $a$，考虑共轭映射 $f_a:G\to G$，$x\mapsto axa^{-1}$（易知这是群 $G$ 的自同构，称为群 $G$ 的内自同构）。(a) 记 $I(G)$ 为所有 $f_a$（$a\in G$）构成的集合。证明 $I(G)$ 在映射合成下成为群，称为群 $G$ 的内自同构群，即 $I(G)\le\operatorname{Aut}(G)$。(b) 证明存在群同构 $G/C(G)\simeq I(G)$，其中 $C(G)$ 是群 $G$ 的中心。（提示：构造群的满同态 $\varphi:G\to I(G)$ 使得 $\ker(\varphi)=C(G)$。）

**(a)**

1. <a id="p-2-1"></a>每个 $f_a$ 都是 $G$ 的自同构，所以 $I(G)\subseteq\operatorname{Aut}(G)$；$\operatorname{Aut}(G)$ 在映射合成下是群。
    - 【依据】[F-02](../foundations.md#f-02)（$c_g$ 是自同构）；同构的合成、逆仍是同构，恒等映射是单位元（定义直接验证）。
2. $f_a\circ f_b=f_{ab}$。
    - 【依据】直接计算：$f_a(f_b(x))=a(bxb^{-1})a^{-1}=(ab)x(ab)^{-1}$，用到结合律与 $(ab)^{-1}=b^{-1}a^{-1}$。
3. $f_e=\mathrm{id}$，$f_a^{-1}=f_{a^{-1}}$。
    - 【依据】第 2 步：$f_a\circ f_{a^{-1}}=f_e=f_{a^{-1}}\circ f_a$。
4. $I(G)$ 非空，且 $f_a\circ f_b^{-1}=f_{ab^{-1}}\in I(G)$。所以 $I(G)\le\operatorname{Aut}(G)$，它在映射合成下是群。
    - 【依据】第 1–3 步；子群判别法。

**(b)**

5. 令 $\varphi:G\to I(G)$，$\varphi(a)=f_a$。则 $\varphi(ab)=\varphi(a)\circ\varphi(b)$，$\varphi$ 是同态；按 $I(G)$ 的定义，$\varphi$ 是满射。
    - 【依据】第 2 步；$I(G)=\{f_a:a\in G\}$。
6. $a\in\ker\varphi\iff f_a=\mathrm{id}\iff$ 对一切 $x$ 有 $axa^{-1}=x\iff$ 对一切 $x$ 有 $ax=xa\iff a\in C(G)$。
    - 【依据】核的定义（$\operatorname{Aut}(G)$ 的单位元是 $\mathrm{id}$）；$axa^{-1}=x$ 两边右乘 $a$；中心的定义。
7. $C(G)\trianglelefteq G$，且 $G/C(G)\cong I(G)$。
    - 【依据】同态的核是正规子群；第 5、6 步；第一同构定理。

∎ 参见 [G-40](hw03-diff.md#g-40)。

---

## <a id="p-3"></a>(3)
**题：** 求剩余类加法群 $\mathbb Z_{12}$ 到 $\mathbb Z_{18}$ 的所有群同态，并确定每个群同态的核。

1. <a id="p-3-1"></a>设 $f:\mathbb Z_{12}\to\mathbb Z_{18}$ 是同态，记 $b=f(1)$。则对 $k\in\mathbb Z_{12}$ 有 $f(k)=kb$，所以 $f$ 由 $b$ 决定。
    - 【依据】[F-26(i)](../foundations.md#f-26)（同态保持幂；加法记号下 $f(k\cdot1)=k\,f(1)$）。
2. <a id="p-3-2"></a>$12b=f(12\cdot1)=f(0)=0$，即 $18\mid12b$，即 $3\mid2b$，即 $3\mid b$。
    - 【依据】[F-26(i)](../foundations.md#f-26)（$f(0)=0$）；$\mathbb Z_{12}$ 中 $12\cdot1=0$；$18\mid12b\iff3\mid2b$（两边约去 6）；Euclid 引理（$\gcd(3,2)=1$）。
3. 反之，若 $3\mid b$，则 $f_b(k)=kb\bmod18$ 是良定的同态：$k\equiv k'\pmod{12}$ 时 $(k-k')b=\frac{k-k'}{12}\cdot12b$ 被 18 整除；且 $f_b(k+k')=f_b(k)+f_b(k')$。
    - 【依据】第 2 步（$18\mid12b$）；直接计算。
4. 所以 $\mathbb Z_{12}\to\mathbb Z_{18}$ 的同态恰有 6 个：$f_b(k)=kb$，$b\in\{0,3,6,9,12,15\}$。
    - 【依据】第 1–3 步。
5. <a id="p-3-5"></a>$\ker f_b=\{k\in\mathbb Z_{12}:kb=0\}=\{k:o_b\mid k\}=\langle o_b\rangle$，其中 $o_b=\operatorname{ord}b=18/\gcd(18,b)$；像为 $\langle b\rangle$，阶为 $o_b$。
    - 【依据】[F-01(i)](../foundations.md#f-01)（$kb=0\iff\operatorname{ord}b\mid k$）；[F-06](../foundations.md#f-06)（$\mathbb Z_{18}$ 中 $\operatorname{ord}b=18/\gcd(b,18)$）；$o_b\mid12$（由 $12b=0$ 与 [F-01(i)](../foundations.md#f-01)），所以 $\{k\in\mathbb Z_{12}:o_b\mid k\}$ 就是 $\mathbb Z_{12}$ 中由 $o_b$ 生成的子群。
6. 逐个列出（$\gcd(18,b)$ 依次为 $18,3,6,9,6,3$）：
    - 【依据】第 5 步；直接计算。

| $b=f(1)$ | $\operatorname{ord}b$ | $\ker f_b$ | $\operatorname{im}f_b$ |
|---|---|---|---|
| 0 | 1 | $\mathbb Z_{12}$（零同态） | $\{0\}$ |
| 3 | 6 | $\langle6\rangle=\{0,6\}$ | $\langle3\rangle$，6 阶 |
| 6 | 3 | $\langle3\rangle=\{0,3,6,9\}$ | $\langle6\rangle$，3 阶 |
| 9 | 2 | $\langle2\rangle=\{0,2,4,6,8,10\}$ | $\langle9\rangle$，2 阶 |
| 12 | 3 | $\langle3\rangle=\{0,3,6,9\}$ | $\langle6\rangle$，3 阶 |
| 15 | 6 | $\langle6\rangle=\{0,6\}$ | $\langle3\rangle$，6 阶 |

7. 检验：每一行都有 $\lvert\ker f_b\rvert\cdot\lvert\operatorname{im}f_b\rvert=12$。
    - 【依据】第一同构定理；Lagrange。

∎ 参见 [G-41](hw03-diff.md#g-41)。

---

## <a id="p-4"></a>(4)
**题：** 设 $\sigma=(49678)(264)(187)(35)$，$\tau=(14)(234)$。(a) 将 $\sigma$ 写成互不相交的轮换的乘积；(b) 将 $\sigma$ 写成对换的乘积；(c) 将 $\tau$ 写成相邻对换的乘积；(d) $\sigma$ 是几阶元？(e) 给出 $\sigma$ 的逆元；(f) 判断 $\sigma$ 的奇偶性；(g) 计算 $\tau\sigma\tau^{-1}$ 与 $\tau^{-1}\sigma\tau$。

记 $c_1=(4\,9\,6\,7\,8)$，$c_2=(2\,6\,4)$，$c_3=(1\,8\,7)$，$c_4=(3\,5)$，$\sigma=c_1c_2c_3c_4$，作用顺序为 $c_4,c_3,c_2,c_1$；记 $s_k=(k\ \ k{+}1)$。

**(a)**

1. $\sigma(1)=4$，$\sigma(4)=2$，$\sigma(2)=7$，$\sigma(7)=1$：依次为 $1\mapsto1\mapsto8\mapsto8\mapsto4$，$4\mapsto4\mapsto4\mapsto2\mapsto2$，$2\mapsto2\mapsto2\mapsto6\mapsto7$，$7\mapsto7\mapsto1\mapsto1\mapsto1$。
    - 【依据】置换的复合从右往左逐点计算（依次作用 $c_4,c_3,c_2,c_1$）；轮换的定义。
2. $\sigma(3)=5$，$\sigma(5)=3$，$\sigma(6)=9$，$\sigma(9)=6$，$\sigma(8)=8$：依次为 $3\mapsto5\mapsto5\mapsto5\mapsto5$，$5\mapsto3\mapsto3\mapsto3\mapsto3$，$6\mapsto6\mapsto6\mapsto4\mapsto9$，$9\mapsto9\mapsto9\mapsto9\mapsto6$，$8\mapsto8\mapsto7\mapsto7\mapsto8$。
    - 【依据】同第 1 步。
3. $\sigma=(1\,4\,2\,7)(3\,5)(6\,9)$。
    - 【依据】第 1、2 步；§0（不交轮换分解）。

**(b)**

4. <a id="p-4-4"></a>$\sigma=(1\,7)(1\,2)(1\,4)(3\,5)(6\,9)$，是 5 个对换之积。
    - 【依据】[F-19](../foundations.md#f-19)（$(a_1\,\cdots\,a_m)=(a_1\,a_m)(a_1\,a_{m-1})\cdots(a_1\,a_2)$，用于 $(1\,4\,2\,7)$）；第 3 步。

**(c)**

5. $\tau=(1\,4\,2\,3)$：$1\mapsto1\mapsto4$，$4\mapsto2\mapsto2$，$2\mapsto3\mapsto3$，$3\mapsto4\mapsto1$（先作用 $(2\,3\,4)$，再作用 $(1\,4)$）。
    - 【依据】从右往左逐点计算。
6. <a id="p-4-6"></a>$(1\,4)=s_3s_2s_1s_2s_3$，$(2\,3\,4)=s_2s_3$，所以 $\tau=s_3s_2s_1s_2s_3\,s_2s_3=(34)(23)(12)(23)(34)(23)(34)$，共 7 个相邻对换。
    - 【依据】[F-29(iii)](../foundations.md#f-29)（$(i\,j)=s_{j-1}\cdots s_{i+1}s_is_{i+1}\cdots s_{j-1}$）；逐点计算（$s_2s_3$ 把 $2\mapsto3$、$3\mapsto4$、$4\mapsto2$）。
7. <a id="p-4-7"></a>更短的写法：$\tau=s_3s_2s_1s_3s_2=(34)(23)(12)(34)(23)$，共 5 个；$\tau$ 的一行记法为 $[4,3,1,2]$，逆序数为 5，所以 5 个是最少的。
    - 【依据】逐点验证（右式把 $1\mapsto4$、$2\mapsto3$、$3\mapsto1$、$4\mapsto2$，与第 5 步一致）；[G-42(iv)](hw03-diff.md#g-42)（最少相邻对换个数等于逆序数）；逆序对为 $(1,2),(1,3),(1,4),(2,3),(2,4)$。

**(d)**

8. <a id="p-4-8"></a>$\operatorname{ord}\sigma=\operatorname{lcm}(4,2,2)=4$。
    - 【依据】[F-28(ii)](../foundations.md#f-28)（不交轮换之积的阶等于各轮换长的最小公倍数）；第 3 步。

**(e)**

9. <a id="p-4-9"></a>$\sigma^{-1}=(1\,7\,2\,4)(3\,5)(6\,9)$。
    - 【依据】[F-28](../foundations.md#f-28)（逆就是把每个轮换倒过来写：$(1\,4\,2\,7)^{-1}=(7\,2\,4\,1)=(1\,7\,2\,4)$；对换的逆是它自己）；第 3 步。

**(f)**

10. <a id="p-4-10"></a>$\mathrm{sgn}\,\sigma=(-1)^3(-1)(-1)=-1$，$\sigma$ 是奇置换。核对：由题设的分解，$\mathrm{sgn}\,\sigma=(+1)(+1)(+1)(-1)=-1$。
    - 【依据】[F-19](../foundations.md#f-19)（$m$-轮换的符号为 $(-1)^{m-1}$）；置换奇偶性定理（$\mathrm{sgn}$ 是同态）；第 3 步。

**(g)**

11. <a id="p-4-11"></a>$\tau(1)=4$，$\tau(4)=2$，$\tau(2)=3$，$\tau(3)=1$，其余点不动；$\tau^{-1}=(1\,3\,2\,4)$，即 $\tau^{-1}(1)=3$，$\tau^{-1}(3)=2$，$\tau^{-1}(2)=4$，$\tau^{-1}(4)=1$。
    - 【依据】第 5 步；[F-28](../foundations.md#f-28)（逆即倒写）。
12. <a id="p-4-12"></a>$\tau\sigma\tau^{-1}=(\tau(1)\,\tau(4)\,\tau(2)\,\tau(7))(\tau(3)\,\tau(5))(\tau(6)\,\tau(9))=(4\,2\,3\,7)(1\,5)(6\,9)$。
    - 【依据】[G-25(1)](hw04-diff.md#g-25)（$\pi(a_1\cdots a_k)\pi^{-1}=(\pi(a_1)\cdots\pi(a_k))$；共轭是同态，所以可逐个轮换计算）；第 3、11 步。
13. <a id="p-4-13"></a>$\tau^{-1}\sigma\tau=\tau^{-1}\sigma(\tau^{-1})^{-1}=(3\,1\,4\,7)(2\,5)(6\,9)=(1\,4\,7\,3)(2\,5)(6\,9)$。
    - 【依据】[G-25(1)](hw04-diff.md#g-25)，取 $\pi=\tau^{-1}$；第 11 步。

∎ 参见 [G-42](hw03-diff.md#g-42)、[G-25](hw04-diff.md#g-25)。

---

## <a id="p-5"></a>(5)
**题：** 证明 $(12),(13),\dots,(1n)$ 构成对称群 $S_n$ 的一个生成元集，并把 $S_3$ 中所有的置换用 $(12),(13)$ 表示出来。（提示：$(i\,j)=(1\,i)(1\,j)(1\,i)$，其中 $i\neq j$，$i\neq1$，$j\neq1$。）

1. <a id="p-5-1"></a>$S_n$ 的每个元素都是对换之积。
    - 【依据】[F-29(i)](../foundations.md#f-29)。
2. <a id="p-5-2"></a>对互不相同的 $1,i,j$：$(i\,j)=(1\,i)(1\,j)(1\,i)\in\langle(12),\dots,(1n)\rangle$；含 1 的对换 $(1\,i)$ 本身就在生成元集中。
    - 【依据】[F-29(ii)](../foundations.md#f-29)。
3. 所以 $S_n=\langle(12),(13),\dots,(1n)\rangle$。
    - 【依据】第 1、2 步；生成子群对乘法封闭。
4. <a id="p-5-4"></a>$S_3=\{e,(12),(13),(23),(123),(132)\}$，其中 $e=(12)(12)$，$(23)=(12)(13)(12)$，$(123)=(13)(12)$，$(132)=(12)(13)$。
    - 【依据】$\lvert S_3\rvert=3!=6$；[F-29(ii)](../foundations.md#f-29)（取 $i=2$，$j=3$）；[F-19](../foundations.md#f-19)（$(1\,2\,3)=(1\,3)(1\,2)$）；逐点计算（$(12)(13)$ 把 $1\mapsto3$、$3\mapsto2$、$2\mapsto1$）。

∎ 参见 [G-43](hw03-diff.md#g-43)。

---

## <a id="p-6"></a>(6)
**题：** 证明 $(12),(12\cdots n)$ 构成对称群 $S_n$ 的一个生成元集，并把 $S_3$ 中所有的置换用 $(12),(123)$ 表示出来。

记 $c=(1\,2\,\cdots\,n)$，$t=(1\,2)$，$H=\langle t,c\rangle$（$n\ge2$）。

1. <a id="p-6-1"></a>对 $0\le k\le n-2$：$c^ktc^{-k}=(c^k(1)\ \ c^k(2))=(1{+}k\ \ 2{+}k)$。
    - 【依据】[G-25(1)](hw04-diff.md#g-25)（共轭公式）；[F-28(i)](../foundations.md#f-28)（$c^k(i)=i+k$，这里 $i+k\le n$）。
2. <a id="p-6-2"></a>所以 $H$ 含全部相邻对换 $s_1,\dots,s_{n-1}$，从而 $H=S_n$。
    - 【依据】第 1 步；$H$ 对乘法与逆封闭；[F-29](../foundations.md#f-29)（相邻对换生成 $S_n$）。
3. <a id="p-6-3"></a>$S_3$：$e=t^2$，$(12)=t$，$(123)=c$，$(132)=c^2$，$(13)=(123)(12)=ct$，$(23)=(12)(123)=tc$。
    - 【依据】逐点计算（从右往左）：$ct$ 把 $1\mapsto2\mapsto3$、$3\mapsto3\mapsto1$、$2\mapsto1\mapsto2$，所以 $ct=(1\,3)$；$tc$ 把 $1\mapsto2\mapsto1$、$2\mapsto3\mapsto3$、$3\mapsto1\mapsto2$，所以 $tc=(2\,3)$；[F-28(i)](../foundations.md#f-28)（$c^2$ 把 $1\mapsto3\mapsto2\mapsto1$）。

∎ 参见 [G-43](hw03-diff.md#g-43)。

---

## <a id="p-7"></a>(7)
**题：** 写出交错群 $A_4$ 中所有的置换，问其中有几个 2 阶元？验证它们生成 $A_4$ 的正规子群，因此 $A_4$ 不是单群。

1. $A_4=\{e,(12)(34),(13)(24),(14)(23),(123),(132),(124),(142),(134),(143),(234),(243)\}$。
    - 【依据】[hw04 (1)](hw04-stepwise.md#p-1)（$A_4$ 由型为 $1^4$、$(2,2)$、$(3,1)$ 的置换组成，共 $1+3+8=12$ 个）。
2. <a id="p-7-2"></a>2 阶元恰为 3 个双对换 $(12)(34)$、$(13)(24)$、$(14)(23)$。
    - 【依据】[F-28(ii)](../foundations.md#f-28)（阶 = 各轮换长的 lcm）：$e$ 的阶为 1，双对换的阶为 2，3-轮换的阶为 3。
3. 它们与 $e$ 一起组成 $V_4=\{e,(12)(34),(13)(24),(14)(23)\}$；$V_4$ 是子群，任两个双对换之积是第三个，所以这 3 个元素生成的子群恰为 $V_4$。
    - 【依据】[hw04 (S2)](hw04-stepwise.md#p-s2)（$V_4$ 是 $S_4$ 的子群）；生成子群是含生成元的最小子群，而 $V_4$ 的每个元素都是 $e$ 或某个生成元。
4. <a id="p-7-4"></a>对任意 $\pi\in A_4$，$\pi$ 把双对换共轭成双对换，所以 $\pi V_4\pi^{-1}\subseteq V_4$，$V_4\trianglelefteq A_4$。
    - 【依据】[G-25(1)](hw04-diff.md#g-25)（共轭保持轮换型）；第 2 步（$A_4$ 中的双对换恰为这 3 个）；正规子群的定义（只验证包含即可）。
5. $V_4\neq\{e\}$，且 $V_4\neq A_4$（$4\notin\{1,12\}$）。所以 $V_4$ 是 $A_4$ 的非平凡真正规子群，$A_4$ 不是单群。
    - 【依据】第 3、4 步；单群的定义。

∎ 参见 [G-27](hw03-diff.md#patch-g-27)（v0.6 补丁）。

---

## <a id="p-s1"></a>(S1)
**题：**（补充题）用第一同构定理证明：$\mathbb C^*/S^1\cong\mathbb R_{>0}$；$\mathbb C^*/\mathbb R_{>0}\cong S^1$；$\mathbb R^*/\{\pm1\}\cong\mathbb R_{>0}$；$GL_n(\mathbb R)/SL_n(\mathbb R)\cong\mathbb R^*$。（$\mathbb R_{>0}$ 是正实数乘法群。）

1. $z\mapsto\lvert z\rvert$ 是 $\mathbb C^*\to\mathbb R_{>0}$ 的同态；它是满射（正实数 $r$ 的像是 $r$）；核为 $\{z:\lvert z\rvert=1\}=S^1$。所以 $\mathbb C^*/S^1\cong\mathbb R_{>0}$。
    - 【依据】§0（$\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$；$z\neq0$ 时 $\lvert z\rvert>0$）；第一同构定理。
2. $z\mapsto z/\lvert z\rvert$ 是 $\mathbb C^*\to S^1$ 的同态（$\frac{zw}{\lvert zw\rvert}=\frac z{\lvert z\rvert}\cdot\frac w{\lvert w\rvert}$）；它是满射（$u\in S^1$ 的像是 $u$）；核为 $\{z:z=\lvert z\rvert\}=\mathbb R_{>0}$。所以 $\mathbb C^*/\mathbb R_{>0}\cong S^1$。
    - 【依据】§0（$\lvert z/\lvert z\rvert\rvert=1$）；$z=\lvert z\rvert$ 当且仅当 $z$ 是正实数；第一同构定理。
3. $x\mapsto\lvert x\rvert$ 是 $\mathbb R^*\to\mathbb R_{>0}$ 的满同态，核为 $\{\pm1\}$。所以 $\mathbb R^*/\{\pm1\}\cong\mathbb R_{>0}$。
    - 【依据】$\lvert xy\rvert=\lvert x\rvert\lvert y\rvert$；第一同构定理。
4. $\det:GL_n(\mathbb R)\to\mathbb R^*$ 是同态；它是满射（$\det\operatorname{diag}(a,1,\dots,1)=a$）；核为 $SL_n(\mathbb R)$。所以 $GL_n(\mathbb R)/SL_n(\mathbb R)\cong\mathbb R^*$。
    - 【依据】§0 线性代数（$\det(AB)=\det A\det B$；可逆 $\iff\det\neq0$）；$SL_n(\mathbb R)=\{A:\det A=1\}$ 的定义；第一同构定理。

∎ 参见 [G-39](hw03-diff.md#g-39)。

---

## <a id="p-s2"></a>(S2)
**题：**（补充题）证明：(a) $\mathbb R/\mathbb Z$ 中有限阶元素恰为 $x+\mathbb Z$（$x\in\mathbb Q$），它们构成子群 $\mathbb Q/\mathbb Z$，且 $\mathbb Q/\mathbb Z$ 同构于全体复单位根之群 $\mu_\infty$；(b) 对每个正整数 $n$，$\mathbb R/\mathbb Z$ 恰有一个 $n$ 阶子群；(c) $\mathbb C^*/\mu_n\cong\mathbb C^*$，其中 $\mu_n=\{z\in\mathbb C:z^n=1\}$。

**(a)**

1. $x+\mathbb Z$ 的阶有限 $\iff$ 有正整数 $m$ 使 $mx\in\mathbb Z\iff x\in\mathbb Q$。
    - 【依据】商群中 $m(x+\mathbb Z)=mx+\mathbb Z$；陪集相等的判别（$mx+\mathbb Z=\mathbb Z\iff mx\in\mathbb Z$）；有理数的定义。
2. $\mathbb Q/\mathbb Z=\{x+\mathbb Z:x\in\mathbb Q\}$ 是 $\mathbb R/\mathbb Z$ 的子群。
    - 【依据】$\mathbb Q$ 是 $\mathbb R$ 的子群；商映射 $\mathbb R\to\mathbb R/\mathbb Z$ 是同态，同态像是子群。
3. [题 (1)](#p-1) 中的 $f(x)=e^{2\pi ix}$ 限制到 $\mathbb Q$ 上，像恰为 $\mu_\infty$：$x=a/m$ 时 $f(x)^m=e^{2\pi ia}=1$；反之若 $z^m=1$，则 $\lvert z\rvert^m=1$，$\lvert z\rvert=1$，写 $z=e^{i\theta}$，由 $e^{im\theta}=1$ 得 $m\theta\in2\pi\mathbb Z$，所以 $\theta/2\pi\in\mathbb Q$，$z=f(\theta/2\pi)$。
    - 【依据】§0 数系与复数（极坐标；$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$；$e^{i\theta}=1\iff\theta\in2\pi\mathbb Z$；正实数 $\lvert z\rvert$ 满足 $\lvert z\rvert^m=1$ 时 $\lvert z\rvert=1$）。
4. 这个限制的核为 $\mathbb Q\cap\mathbb Z=\mathbb Z$，所以 $\mathbb Q/\mathbb Z\cong\mu_\infty$。
    - 【依据】[题 (1)](#p-1) 第 7 步（$\ker f=\mathbb Z$）；第一同构定理。

**(b)**

5. <a id="p-s2-5"></a>$H_n=\{x+\mathbb Z:nx\in\mathbb Z\}=\{\frac kn+\mathbb Z:0\le k<n\}$，这 $n$ 个陪集两两不同；$H_n=\langle\frac1n+\mathbb Z\rangle$ 是 $n$ 阶子群。
    - 【依据】陪集相等的判别（$\frac kn+\mathbb Z=\frac{k'}n+\mathbb Z\iff n\mid k-k'$）；带余除法；[F-01](../foundations.md#f-01)（$\frac1n+\mathbb Z$ 的阶为 $n$，$\lvert\langle x\rangle\rvert=\operatorname{ord}x$）。
6. <a id="p-s2-6"></a>若 $H$ 是 $n$ 阶子群，则 $H$ 的每个元素 $x+\mathbb Z$ 满足 $n(x+\mathbb Z)=\mathbb Z$，即 $nx\in\mathbb Z$，所以 $H\subseteq H_n$；两者都有 $n$ 个元素，故 $H=H_n$。
    - 【依据】[F-01(iii)](../foundations.md#f-01)（在 $H$ 中：元素的阶整除 $n$）；第 5 步；有限集的子集与它等大则相等。

**(c)**

7. $p_n(z)=z^n$ 是 $\mathbb C^*\to\mathbb C^*$ 的同态，核为 $\mu_n$。
    - 【依据】$\mathbb C^*$ 交换，所以 $(zw)^n=z^nw^n$；核的定义。
8. $p_n$ 是满射：$w=re^{i\theta}$（$r>0$）时，$z=r^{1/n}e^{i\theta/n}$ 满足 $z^n=w$。
    - 【依据】§0（极坐标；正实数有正的 $n$ 次方根；$e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}$）。
9. $\mathbb C^*/\mu_n\cong\mathbb C^*$。
    - 【依据】第 7、8 步；第一同构定理。

∎ 参见 [G-39](hw03-diff.md#g-39)。

---

## <a id="p-s3"></a>(S3)
**题：**（补充题）证明 $V_4=\{e,(12)(34),(13)(24),(14)(23)\}$ 是 $S_4$ 的正规子群，且 $S_4/V_4\cong S_3$。

1. $V_4\trianglelefteq S_4$。
    - 【依据】[hw04 (S2)](hw04-stepwise.md#p-s2)（$S_4$ 的正规子群恰为 $\{e\},V_4,A_4,S_4$）。
2. <a id="p-s3-2"></a>$S_4$ 以共轭作用于三元集 $X=V_4\setminus\{e\}$，给出同态 $\rho:S_4\to\operatorname{Sym}(X)\cong S_3$。
    - 【依据】第 1 步（共轭保持 $V_4$，又固定 $e$，所以保持 $X$）；[F-22(i)](../foundations.md#f-22)（共轭是作用，限制到不变子集上仍是作用）；[F-08(i)](../foundations.md#f-08)（作用给出到对称群的同态）。
3. <a id="p-s3-3"></a>$V_4\le\ker\rho$；而 $(123)\notin\ker\rho$：$(123)(12)(34)(123)^{-1}=(2\,3)(1\,4)\neq(12)(34)$。
    - 【依据】$V_4$ 交换（任两个双对换之积是第三个，直接验证）；[G-25(1)](hw04-diff.md#g-25)（共轭公式）。
4. $\ker\rho$ 是含 $V_4$ 的正规子群，且不含 $(123)\in A_4$，所以 $\ker\rho\notin\{A_4,S_4\}$，只能 $\ker\rho=V_4$。
    - 【依据】同态的核是正规子群；第 1、3 步；[hw04 (S2)](hw04-stepwise.md#p-s2)。
5. $\lvert\rho(S_4)\rvert=24/4=6=\lvert\operatorname{Sym}(X)\rvert$，所以 $\rho$ 是满射，$S_4/V_4\cong S_3$。
    - 【依据】第一同构定理；Lagrange。

∎ 参见 [G-39](hw03-diff.md#g-39)、[G-27](hw04-diff.md#g-27)。

---

## <a id="p-s4"></a>(S4)
**题：**（补充题）证明 $\operatorname{Aut}(\mathbb Z_n)\cong U(n)$，其中 $U(n)=\{a\in\mathbb Z_n:\gcd(a,n)=1\}$ 在模 $n$ 乘法下成群，从而 $\lvert\operatorname{Aut}(\mathbb Z_n)\rvert=\varphi(n)$；并求 $\operatorname{Aut}(\mathbb Z)$。

1. $U(n)$ 在模 $n$ 乘法下是群。
    - 【依据】算术基本定理（$a,b$ 都与 $n$ 互素 ⇒ $ab$ 与 $n$ 互素，所以封闭）；整数乘法的结合律，单位元为 1；Bézout（$ua+vn=1$ ⇒ $ua\equiv1\pmod n$，且 $u$ 与 $n$ 互素）。
2. <a id="p-s4-2"></a>对 $a\in\mathbb Z_n$，$\mu_a(k)=ak$ 是 $\mathbb Z_n$ 的自同态；它是自同构 $\iff\gcd(a,n)=1$。
    - 【依据】分配律（模 $n$ 良定）；$\mu_a$ 的像是 $\langle a\rangle$，满射 $\iff a$ 生成 $\mathbb Z_n\iff\gcd(a,n)=1$（[F-06](../foundations.md#f-06)）；有限集到自身的满射是双射。
3. <a id="p-s4-3"></a>每个 $\sigma\in\operatorname{Aut}(\mathbb Z_n)$ 都等于 $\mu_{\sigma(1)}$。
    - 【依据】[F-26(i)](../foundations.md#f-26)（$\sigma(k\cdot1)=k\,\sigma(1)$）。
4. <a id="p-s4-4"></a>$\Phi:U(n)\to\operatorname{Aut}(\mathbb Z_n)$，$a\mapsto\mu_a$ 是同构：$\mu_a\circ\mu_b=\mu_{ab}$；$\mu_a(1)=a$ 给出单射；第 2、3 步给出满射。所以 $\lvert\operatorname{Aut}(\mathbb Z_n)\rvert=\lvert U(n)\rvert=\varphi(n)$。
    - 【依据】直接计算；第 2、3 步；$\varphi$ 的定义（[F-27](../foundations.md#f-27) 的计数约定）。
5. <a id="p-s4-5"></a>$\sigma\in\operatorname{Aut}(\mathbb Z)$ 由 $\sigma(1)$ 决定，且 $\sigma(1)$ 必须生成 $\mathbb Z$，只能是 $\pm1$；$\mathrm{id}$ 与 $-\mathrm{id}$ 都是自同构。所以 $\operatorname{Aut}(\mathbb Z)=\{\mathrm{id},-\mathrm{id}\}\cong\mathbb Z_2$。
    - 【依据】[F-26(i)](../foundations.md#f-26)；[G-36(iv)](hw02-diff.md#g-36)（无限循环群的生成元只有 $g^{\pm1}$）；$-\mathrm{id}$ 是保持加法的双射；[F-05](../foundations.md#f-05)（2 阶群循环）与 [F-14](../foundations.md#f-14)。

∎ 参见 [G-41](hw03-diff.md#g-41)。

---

## <a id="p-s5"></a>(S5)
**题：**（补充题）证明：若 $\operatorname{Aut}(G)$ 是循环群，则 $G$ 是交换群。并求 $\operatorname{Inn}(S_n)$（$n\ge3$）、$\operatorname{Inn}(D_4)$、$\operatorname{Inn}(Q_8)$。（$\operatorname{Inn}(G)$ 即[题 (2)](#p-2) 中的 $I(G)$。）

1. <a id="p-s5-1"></a>$\operatorname{Inn}(G)\le\operatorname{Aut}(G)$，而循环群的子群是循环群，所以 $\operatorname{Inn}(G)$ 循环。
    - 【依据】[题 (2)(a)](#p-2)；[F-17(i)](../foundations.md#f-17)。
2. <a id="p-s5-2"></a>$G/Z(G)\cong\operatorname{Inn}(G)$，所以 $G/Z(G)$ 循环，$G$ 交换。
    - 【依据】[题 (2)(b)](#p-2)；[F-17(ii)](../foundations.md#f-17)（循环群在同态（这里是同构的逆）下的像循环）；[G-04](../foundations.md#g-04)（$G/Z(G)$ 循环 ⇒ $G$ 交换）。
3. <a id="p-s5-3"></a>$n\ge3$ 时 $Z(S_n)=\{e\}$，所以 $\operatorname{Inn}(S_n)\cong S_n$。
    - 【依据】[G-25](hw04-diff.md#g-25)（$n\ge3$ 时 $Z(S_n)=\{e\}$）；[题 (2)(b)](#p-2)。
4. <a id="p-s5-4"></a>$Z(D_4)=\{e,r^2\}$，$Z(Q_8)=\{\pm1\}$，所以 $\operatorname{Inn}(D_4)$、$\operatorname{Inn}(Q_8)$ 都是 4 阶群。
    - 【依据】[F-24(iv)](../foundations.md#f-24)（$n$ 偶时 $Z(D_n)=\{e,r^{n/2}\}$）；[F-25(iii)](../foundations.md#f-25)；[题 (2)(b)](#p-2)；Lagrange。
5. <a id="p-s5-5"></a>这两个 4 阶群都不循环（否则由第 2 步的论证，$D_4$、$Q_8$ 交换；但 $srs^{-1}=r^{-1}\neq r$，$ij=k\neq-k=ji$），所以它们的非单位元都是 2 阶元，从而都同构于 $\mathbb Z_2\times\mathbb Z_2=V_4$。
    - 【依据】[G-04](../foundations.md#g-04)；[F-01](../foundations.md#f-01)（4 阶群中元素的阶为 1、2、4，阶为 4 则循环）；[G-07](../foundations.md#g-07)（$x^2=e$ 恒成立 ⇒ 交换）；[F-21](../foundations.md#f-21)（满足 $x^2=e$ 的有限交换群同构于 $\mathbb Z_2^n$）。

∎ 参见 [G-40](hw03-diff.md#g-40)。

---

## <a id="p-s6"></a>(S6)
**题：**（补充题）求 $S_3$ 到 $\mathbb Z_6$ 的全部群同态，以及 $\mathbb Z_6$ 到 $S_3$ 的全部群同态。

**$S_3\to\mathbb Z_6$**

1. <a id="p-s6-1"></a>$S_3$ 的共轭类长为 1、3、2（单位元、3 个对换、2 个 3-轮换）；"1 + 若干类长"中整除 6 的只有 $1$、$1+2=3$、$1+3+2=6$，对应 $\{e\}$、$A_3$、$S_3$，它们都是子群。所以 $S_3$ 的正规子群恰为 $\{e\}$、$A_3$、$S_3$。
    - 【依据】[G-25](hw04-diff.md#g-25)（共轭类由轮换型决定）；[G-27](hw04-diff.md#g-27)（正规子群是共轭类之并，阶整除群阶）；$A_3=\langle(123)\rangle$ 是子群。
2. 设 $f:S_3\to\mathbb Z_6$ 是同态，则 $\ker f\in\{\{e\},A_3,S_3\}$；且 $\ker f\neq\{e\}$，否则 $S_3$ 同构于交换群 $\mathbb Z_6$ 的子群，与 $(12)(13)\neq(13)(12)$ 矛盾。
    - 【依据】同态的核是正规子群；第 1 步；同态单射 $\iff$ 核平凡；交换群的子群交换。
3. <a id="p-s6-3"></a>$\ker f=S_3$ 时 $f$ 是零同态。$\ker f=A_3$ 时，$f(S_3)\cong S_3/A_3$ 是 2 阶子群，只能是 $\{0,3\}$；$f$ 在 $A_3$ 上取 0，在另一个陪集（奇置换）上取 3。
    - 【依据】第一同构定理；[G-36(ii)](hw02-diff.md#g-36)（$\mathbb Z_6$ 恰有一个 2 阶子群 $\langle3\rangle$）；$f$ 在 $\ker f$ 的每个陪集上取常值。
4. 这个映射确实是同态：它是 $\mathrm{sgn}:S_3\to\{\pm1\}$ 与同构 $\{\pm1\}\to\{0,3\}$（$1\mapsto0$，$-1\mapsto3$）的合成。所以 $S_3\to\mathbb Z_6$ 恰有 2 个同态。
    - 【依据】置换奇偶性定理（$\mathrm{sgn}$ 是同态）；同态的合成是同态；第 2、3 步。

**$\mathbb Z_6\to S_3$**

5. <a id="p-s6-5"></a>同态 $f:\mathbb Z_6\to S_3$ 由 $x=f(1)$ 决定，且 $x^6=e$；反之每个满足 $x^6=e$ 的 $x$ 都给出同态 $k\mapsto x^k$。
    - 【依据】[F-26(i)](../foundations.md#f-26)；良定性：$k\equiv k'\pmod6$ ⇒ $x^k=x^{k'}$（[F-01(i)](../foundations.md#f-01)，因为 $\operatorname{ord}x\mid6$）；指数律给出同态性。
6. <a id="p-s6-6"></a>$S_3$ 中元素的阶为 1、2、3，都整除 6，所以 6 个元素都可以作 $x$，$\mathbb Z_6\to S_3$ 恰有 6 个同态。核：$x=e$ 时为 $\mathbb Z_6$；$x$ 为对换（3 个）时为 $\langle2\rangle$；$x$ 为 3-轮换（2 个）时为 $\langle3\rangle$。
    - 【依据】[F-28(ii)](../foundations.md#f-28)（对换的阶为 2，3-轮换的阶为 3）；第 5 步；核 $=\{k:x^k=e\}=\{k:\operatorname{ord}x\mid k\}$（[F-01(i)](../foundations.md#f-01)）。

∎ 参见 [G-41](hw03-diff.md#g-41)。

---

## <a id="p-s7"></a>(S7)
**题：**（补充题）对 $\sigma\in S_n$，称满足 $i<j$ 且 $\sigma(i)>\sigma(j)$ 的数对 $(i,j)$ 为 $\sigma$ 的逆序，逆序的个数记为 $\operatorname{inv}\sigma$。证明：(a) $\mathrm{sgn}\,\sigma=(-1)^{\operatorname{inv}\sigma}$；(b) 把 $\sigma$ 写成相邻对换之积，最少需要 $\operatorname{inv}\sigma$ 个。

记 $s_k=(k\ \ k{+}1)$。

1. 对任意 $\pi\in S_n$ 与 $1\le k<n$：$\operatorname{inv}(s_k\pi)=\operatorname{inv}\pi\pm1$。
    - 【依据】$s_k\pi$ 只是把 $\pi$ 的取值 $k$ 与 $k+1$ 互换：取值为 $k$、$k+1$ 的那一对位置，逆序状态改变；其余位置对中，$k$ 与 $k+1$ 跟任何别的值比较，大小关系都相同，所以逆序状态不变。
2. 若 $\operatorname{inv}\sigma>0$，则有某个 $k$ 使值 $k+1$ 出现在值 $k$ 之前（$\sigma^{-1}(k+1)<\sigma^{-1}(k)$），此时 $\operatorname{inv}(s_k\sigma)=\operatorname{inv}\sigma-1$。
    - 【依据】若不存在这样的 $k$，则 $\sigma^{-1}(1)<\sigma^{-1}(2)<\cdots<\sigma^{-1}(n)$，$\sigma^{-1}=e$，$\sigma=e$，与 $\operatorname{inv}\sigma>0$ 矛盾；第 1 步（这一对位置原来是逆序，交换后不是）。
3. 反复使用第 2 步，经 $m=\operatorname{inv}\sigma$ 步得 $s_{k_m}\cdots s_{k_1}\sigma$ 的逆序数为 0，即等于 $e$。所以 $\sigma=s_{k_1}\cdots s_{k_m}$，$\mathrm{sgn}\,\sigma=(-1)^{\operatorname{inv}\sigma}$。
    - 【依据】逆序数为 0 的置换满足 $\sigma(1)<\cdots<\sigma(n)$，只能是 $e$；$s_k^{-1}=s_k$；置换奇偶性定理（$\mathrm{sgn}$ 是同态，对换的符号为 $-1$）。
4. 若 $\sigma=s_{j_1}\cdots s_{j_t}$，则从 $e$（逆序数 0）出发依次左乘 $s_{j_t},\dots,s_{j_1}$，每次逆序数至多加 1，所以 $\operatorname{inv}\sigma\le t$。
    - 【依据】第 1 步。
5. 所以写成相邻对换之积最少需要 $\operatorname{inv}\sigma$ 个。
    - 【依据】第 3、4 步。

∎ 参见 [G-42](hw03-diff.md#g-42)。

---

## <a id="p-s8"></a>(S8)
**题：**（补充题）设 $n\ge3$。证明 $A_n$ 由全体 3-轮换生成，进而由 $(1\,2\,i)$（$3\le i\le n$）生成。

1. <a id="p-s8-1"></a>3-轮换是偶置换，所以 3-轮换生成的子群含于 $A_n$。
    - 【依据】[F-19](../foundations.md#f-19)（3-轮换的符号为 $+1$）；$A_n=\ker\mathrm{sgn}$ 是子群。
2. <a id="p-s8-2"></a>$A_n$ 的每个元素都是偶数个对换之积。
    - 【依据】[F-29(i)](../foundations.md#f-29)；置换奇偶性定理（对换个数的奇偶性由 $\mathrm{sgn}$ 决定）。
3. 两个对换之积总是 3-轮换之积：相同时为 $e$；恰有一个公共点时写成 $(a\,b)(a\,c)=(a\,c\,b)$；不交时 $(a\,b)(c\,d)=(a\,c\,b)(a\,c\,d)$。
    - 【依据】逐点计算（从右往左）。
4. 所以 $A_n$ 由全体 3-轮换生成。
    - 【依据】第 1–3 步（把偶数个对换两两分组）。
5. 记 $H=\langle(1\,2\,i):3\le i\le n\rangle$。$H$ 含 $(1\,i\,2)=(1\,2\,i)^{-1}$；对 $a,b\notin\{1,2\}$，$(1\,a\,b)=(1\,2\,b)(1\,2\,a)^{-1}\in H$。所以 $H$ 含全部形如 $(1\,a\,b)$ 的 3-轮换。
    - 【依据】逐点计算：$(1\,2\,b)(1\,a\,2)$ 把 $1\mapsto a\mapsto a$，$a\mapsto2\mapsto b$，$b\mapsto b\mapsto1$，$2\mapsto1\mapsto2$。
6. 不含 1 的 3-轮换：$(a\,b\,c)=(1\,a\,b)(1\,b\,c)\in H$。所以 $H$ 含全部 3-轮换，$H=A_n$。
    - 【依据】逐点计算：$(1\,a\,b)(1\,b\,c)$ 把 $a\mapsto a\mapsto b$，$b\mapsto c\mapsto c$，$c\mapsto1\mapsto a$，$1\mapsto b\mapsto1$；第 4、5 步；含 1 的 3-轮换都能轮换成 $(1\,a\,b)$ 的形式。

∎ 参见 [G-43](hw03-diff.md#g-43)。

---

## <a id="p-s9"></a>(S9)
**题：**（补充题）设 $n\ge2$，$1\le a<b\le n$，$c=(1\,2\,\cdots\,n)$。证明：$(a\,b)$ 与 $c$ 生成 $S_n$ 当且仅当 $\gcd(b-a,n)=1$。并说明 $(1\,3)$ 与 $(1\,2\,3\,4)$ 只生成 $S_4$ 的一个 8 阶子群。

记 $d=b-a$，$1\le d\le n-1$；点的标号按模 $n$ 理解，取 $1,\dots,n$ 中的代表。

**（⇐）** 设 $\gcd(d,n)=1$。

1. <a id="p-s9-1"></a>$c^d=(a\ \ a{+}d\ \ a{+}2d\ \cdots\ a{+}(n{-}1)d)$ 是 $n$-轮换。
    - 【依据】[F-28(i)](../foundations.md#f-28)（$c^d(x)=x+d$）；$a,a+d,\dots,a+(n-1)d$ 模 $n$ 两两不同（$n\mid(i-j)d$ 时，由 Euclid 引理 $n\mid i-j$）。
2. <a id="p-s9-2"></a>令 $\beta(a+(k-1)d)=k$（$1\le k\le n$），则 $\beta\in S_n$，$\beta c^d\beta^{-1}=(1\,2\,\cdots\,n)$，$\beta(a\,b)\beta^{-1}=(\beta(a)\ \beta(a+d))=(1\,2)$。
    - 【依据】第 1 步（$\beta$ 是双射）；[G-25(1)](hw04-diff.md#g-25)（共轭公式）。
3. <a id="p-s9-3"></a>$\langle(a\,b),c^d\rangle=\beta^{-1}\langle(1\,2),(1\,2\,\cdots\,n)\rangle\beta=S_n$；又 $c^d\in\langle c\rangle$，所以 $\langle(a\,b),c\rangle=S_n$。
    - 【依据】[题 (6)](#p-6)（$(12)$ 与 $(12\cdots n)$ 生成 $S_n$）；[F-02](../foundations.md#f-02)（共轭是自同构，把生成子群映成相应生成元生成的子群）。

**（⇒）** 设 $g=\gcd(d,n)\ge2$。

4. 按模 $g$ 的余数把 $\{1,\dots,n\}$ 分成 $g$ 块。$c$ 把余数为 $r$ 的块映到余数为 $r+1$ 的块；$(a\,b)$ 把每块映到自身。
    - 【依据】$c(x)=x+1$（$x<n$），$c(n)=1\equiv n+1\pmod g$（因为 $g\mid n$）；$a\equiv b\pmod g$（因为 $g\mid d$）。
5. 所以 $\langle(a\,b),c\rangle$ 中每个元素都把每一块整个映成某一块。
    - 【依据】第 4 步；这一性质对乘积封闭，对逆也封闭（这样的置换诱导块之间的双射，它的逆诱导逆双射）。
6. $(1\,2)$ 没有这一性质：$1$ 与 $1+g$ 同块（$1+g\le n$），而 $(1\,2)$ 把它们分别送到 $2$ 与 $1+g$，二者不同块。所以 $(1\,2)\notin\langle(a\,b),c\rangle$，后者不是 $S_n$。
    - 【依据】$g\mid n$ 且 $g\le d<n$，所以 $g\le n/2$，$1+g\le n$；$g\ge2$，所以 $1+g\notin\{1,2\}$；$2-(1+g)=1-g$ 不被 $g$ 整除。

**例**

7. <a id="p-s9-7"></a>$n=4$，$(a,b)=(1,3)$：$d=2$，$\gcd(2,4)=2$，所以 $\langle(1\,3),(1\,2\,3\,4)\rangle\neq S_4$。记 $r=(1\,2\,3\,4)$，$s=(1\,3)$，则 $srs^{-1}=r^{-1}$，$K=\{r^is^j:0\le i<4,\ j\in\{0,1\}\}$ 对乘法与逆封闭，所以 $\langle r,s\rangle=K$；$s\notin\langle r\rangle$，所以 $K$ 的 8 个元素两两不同。
    - 【依据】第 4–6 步；[G-25(1)](hw04-diff.md#g-25)（$srs^{-1}=(3\,2\,1\,4)=(1\,4\,3\,2)=r^{-1}$）；$sr^i=r^{-i}s$（与 [F-24](../foundations.md#f-24) 第 1 步同理）；$\langle r\rangle=\{e,(1234),(13)(24),(1432)\}$（[F-28](../foundations.md#f-28)）不含对换 $s$。

∎ 参见 [G-43](hw03-diff.md#g-43)。
