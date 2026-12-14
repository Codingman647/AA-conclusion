# 抽象代数中层引理库（v0.11 映射与群论基础 + 有限交换群 + 环论 + 域扩张初步）

> 使用说明：每条包含精确条件、核心复现锚点及已有反例备注。后续做 Diff 时：若发现更一般形式请 `[UPGRADE]`；若补全缺失的边界反例、隐藏验证细节或新触发场景请 `[PATCH]`；若已覆盖请 `[SKIP]`。
> 本文件即下一批作业的【现有引理库索引】。每批的完整卡片与证明在 `batches/` 目录。标记 *（v0.2 补丁）* 的子条目来自第六次作业，*（v0.3 补丁）* 来自第四次作业，*（v0.4 补丁）* 来自第五次作业，*（v0.5 补丁）* 来自第二次作业，*（v0.6 补丁）* 来自第三次作业，*（v0.7 补丁）* 来自第八次作业，*（v0.8 补丁）* 来自第七次作业（它在第八次作业之后并入），*（v0.9 补丁）* 来自第一次作业（它在第七次作业之后并入），*（v0.10 补丁）* 来自第六、七次作业之间的参考题（hw06r），*（v0.11 补丁）* 来自第七、八次作业之间的参考题（hw07r），*（v0.8.1 修订）* 来自外部审查后的修订。生成规范见 `conventions.md`。
> 约定：①"$p$-群"默认指有限 $p$-群（阶为 $p^n$），涉及无限群时另行注明。②反例标为"反例"或"典型反例"时只表示足以否定删条件后的命题，不声称最小。③压缩索引时必须保留有限性、非平凡性、素数互异等全部条件。④（域论）代数元、超越元、不可约、极小多项式、扩张次数都相对于写明的基域；$\sqrt[3]2$ 指实立方根。⑤环论（自 v0.8 起）：环不要求含幺，环同态不要求保幺，零因子指非零元，"理想"指双边理想，素理想与极大理想都是真理想（`conventions.md` C.11）。⑥幺半群语境（自 v0.9 起）：$(\mathbb Z_n,\cdot)$ 等作为幺半群时，可逆元群对一切 $n\ge1$ 有定义，$U(\mathbb Z_1)$ 是平凡群；按环论谈"单位"时仍要求 $1\neq0$（`conventions.md` C.12）。

## [映射 / 单满射 / 单位群]
- <a id="g-59"></a>**G-59 复合映射的单满射与左、右逆**：$f:A\to B$，$g:B\to C$。$f,g$ 都单（满）⇒ $g\circ f$ 单（满）；$g\circ f$ 单 ⇒ $f$ 单；$g\circ f$ 满 ⇒ $g$ 满（$g\circ f$ 是双射只推出 $f$ 单、$g$ 满）。$A\neq\varnothing$ 时：$f$ 单 $\iff$ 有左逆；$f$ 满 $\iff$ 有右逆（"⇒"用选择公理，$B$ 有限时不需要）。$f$ 是双射 $\iff$ 既有左逆又有右逆，此时二者都等于 $f^{-1}$；$f:A\to A$ 满足 $f\circ f=\mathrm{id}_A$ ⇒ $f$ 是双射且 $f^{-1}=f$。
  - *锚点*：复合中"单看先作用的，满看后作用的"；左逆把像拉回唯一原像，右逆在每个原像集中挑一个元素；$g=g(fh)=(gf)h=h$。
  - *反例*：$\mathbb N$ 上 $s(n)=n+1$、$p(n)=\max(n-1,0)$：$p\circ s=\mathrm{id}$ 而 $s\circ p\neq\mathrm{id}$；$\{1\}\to\{1,2\}\to\{1\}$：$g\circ f$ 是双射而 $f$ 不满、$g$ 不单；$A=\varnothing\neq B$ 时空映射单而没有左逆。
  - *位置*：[卡片（hw01 ADD）](batches/hw01-diff.md#g-59)
- <a id="g-60"></a>**G-60 有限性下"单 ⇔ 满 ⇔ 双"**：有限集 $A,B$ 满足 $\lvert A\rvert=\lvert B\rvert$ 时，映射 $f:A\to B$ 单 $\iff$ 满 $\iff$ 双；域上有限维空间 $V,W$ 满足 $\dim V=\dim W$ 时，线性映射 $V\to W$ 单 $\iff$ 满 $\iff$ 双。推论：$k$ 为域，$A,B\in M_n(k)$，$AB=I_n$ ⇒ $BA=I_n$；有限非空半群满足左、右消去律 ⇒ 是群；有限整环是域；群的有限非空子集对乘法封闭 ⇒ 是子群。
  - *锚点*：单射不丢元素，像与全集等大；秩–零度 $\dim\ker+\dim\operatorname{Im}=\dim V$；"消去律 ⇒ $x\mapsto ax$ 单 ⇒（有限）满 ⇒ $ax=b$ 可解"。
  - *反例*：删"有限"看 $\mathbb N$ 上的 $n\mapsto n+1$（单而不满）、$n\mapsto\max(n-1,0)$（满而不单）；删"有限维"看 $k[x]$（$k$ 为数域）上的求导 $\mathcal D$ 与积分 $\mathcal J$（$\mathcal D\mathcal J=\mathrm{id}\neq\mathcal J\mathcal D$）；消去半群删"有限"看 $(\mathbb Z_{>0},+)$、$(\mathbb Z_{>0},\cdot)$，删"右消去"看右零半群 $xy=y$（$\lvert S\rvert\ge2$）；子群判别删"有限"看 $\mathbb Z_{>0}\subseteq(\mathbb Z,+)$。
  - *位置*：[卡片（hw01 ADD）](batches/hw01-diff.md#g-60)
- <a id="g-61"></a>**G-61 幺半群的可逆元群**：幺半群 $M$ 中，同时有左逆 $y$ 与右逆 $z$ 的元素满足 $y=z$，逆唯一；全体可逆元 $U(M)$ 在 $M$ 的运算下是群，$(xy)^{-1}=y^{-1}x^{-1}$，$M$ 交换时 $U(M)$ 交换。实例：$U(\operatorname{Map}(X,X))=\operatorname{Sym}(X)$；$U(M_n(k))=GL_n(k)$（$k$ 为域）；$U(\operatorname{End}A)=\operatorname{Aut}A$（$A$ 为交换群）；$(\mathbb Z_n,\cdot)$（$n\ge1$）是交换幺半群，乘法良定，$[a]$ 可逆 $\iff\gcd(a,n)=1$，$U(\mathbb Z_n)=\{[a]:1\le a\le n,\ \gcd(a,n)=1\}$，$\lvert U(\mathbb Z_n)\rvert=\varphi(n)$（$n\ge2$ 时代表可取 $1\le a<n$；$U(\mathbb Z_1)=\{[0]\}$，C.12）。
  - *锚点*：$y=y(xz)=(yx)z=z$；$(xy)(y^{-1}x^{-1})=x(yy^{-1})x^{-1}=e$（先穿的后脱）；结合律从 $M$ 继承。
  - *反例*：只有单侧逆的元素不在 $U(M)$ 中（$\operatorname{Map}(\mathbb N,\mathbb N)$ 中的 $s$）；非交换时 $(xy)^{-1}\neq x^{-1}y^{-1}$（$GL_2(\mathbb R)$ 中 $I+E_{12}$ 与 $I+E_{21}$）；没有单位元的半群（$(2\mathbb Z,\cdot)$）谈不上可逆元。
  - *（v0.10 补丁）$U(\mathbb Z_n)$ 的类型*：$n\ge2$ 时 $U(\mathbb Z_n)$ 是 $\varphi(n)$ 阶交换群，数出 $x^p=1$ 的解得 $r_p$，再取分拆（**[G-65](#g-65)**）：$U(\mathbb Z_9)\cong\mathbb Z_6$，$U(\mathbb Z_8)\cong\mathbb Z_2\times\mathbb Z_2$，$U(\mathbb Z_{15})\cong\mathbb Z_2\times\mathbb Z_4$；$p$ 为素数时 $U(\mathbb Z_p)\cong\mathbb Z_{p-1}$（**[G-67](#g-67)**）。
  - *位置*：[卡片（hw01 ADD）](batches/hw01-diff.md#g-61) · [补丁（hw06r）](batches/hw06r-diff.md#patch-g-61)

## [证正规 / 群作用]
- <a id="g-01"></a>**G-01 最小素因子指标必正规**：有限群 $G$ 中，若 $[G:H]=p$ 且 $p$ 是整除 $|G|$ 的最小素数，则 $H \trianglelefteq G$。
  - *锚点*：左乘作用在 $G/H$ 得同态 $\varphi: G \to S_p$，核 $K \le H$；$[G:K]$ 同整除 $|G|$ 与 $p!$，结合 $\gcd(|G|,(p-1)!)=1$ 迫使 $[G:K]=p$，故 $K=H$。
  - *位置*：[逐步版](foundations.md#g-01)
- <a id="g-02"></a>**G-02 指标阶乘判别法：正规核与单群嵌入**（v0.4 升级）：$H\le G$，$[G:H]=n$ 有限（$G$ 为任意群）⇒ 左乘作用给出 $\rho:G\to S_n$，$\ker\rho=\operatorname{core}_G(H)$ 是含于 $H$ 的最大正规子群，且 $[G:\operatorname{core}_G(H)]$ 整除 $n!$。$G$ 有限且 $\lvert G\rvert\nmid n!$ ⇒ $H$ 包含 $G$ 的非平凡正规子群。$G$ 单且 $H$ 为真子群 ⇒ $G\hookrightarrow S_n$（从而 $G$ 有限，$\lvert G\rvert\mid n!$）；若 $G$ 还非交换，则 $G\hookrightarrow A_n$，$\lvert G\rvert\mid n!/2$。推论：无限单群没有指数有限的真子群；$A_5$ 没有指数为 2、3、4 的子群。
  - *锚点*：左乘作用在 $G/H$ 上得 $G \to S_n$，核为 $\bigcap xHx^{-1}\le H$；单群加真子群 ⇒ 核平凡；非交换单群的像与 $A_n$ 之交，指数至多为 2 且不能等于 2。
  - *（v0.4）反例*：删"单"看 $\mathbb Z\supset2\mathbb Z$；$A_n$ 加强删"非交换"看 $\mathbb Z_2$（$\lambda(\mathbb Z_2)\not\le A_2$）；删 $\lvert G\rvert\nmid n!$ 看 $A_4\le A_5$（指数 5，核平凡）。
  - *（v0.2 补丁）Sylow 版*：若 $n_p>1$ 且 $|G|\nmid n_p!$，则 $G$ 非单（取 $H=N_G(P)$，$[G:H]=n_p$，核 $K\le H\subsetneq G$）。适用于 $24$、$36$、$48$ 阶。证"非单"要同时验证核非平凡（$|G|\nmid n_p!$）与核为真子群（$n_p>1$）；$n_p=1$ 的分支要 $p\mid|G|$ 且 $|G|$ 不是 $p$ 的方幂。若 $|G|=p^a$：$a\ge2$ 时由 **[G-16](#g-16)** 取 $p$ 阶正规子群；$a=1$ 时 $G\cong\mathbb Z_p$ 是单群。
  - *（v0.2 补丁）反例*：删 $|G|\nmid n_p!$ 看 $A_5$（$n_5=6$，$60\mid720$，单群）。
  - *位置*：[卡片（hw05 UPGRADE）](batches/hw05-diff.md#g-02) · [补丁（hw06）](batches/hw06-diff.md#patch-g-02) · [逐步版](foundations.md#g-02)
- <a id="g-03"></a>**G-03 特征子群传递正规性**：若 $K \operatorname{char} H$ 且 $H \trianglelefteq G$，则 $K \trianglelefteq G$。
  - *锚点*：$G$ 对 $H$ 的共轭作用落入 $\operatorname{Aut}(H)$，特征子群在所有自同构下不变。（常用于唯一 Sylow 子群、$Z(H)$、$H'$。）
  - *反例（正规性一般不传递）*：$D_4$ 中 $\langle s \rangle \trianglelefteq \langle r^2, s \rangle \trianglelefteq D_4$，但 $\langle s \rangle \ntrianglelefteq D_4$。
  - *（v0.2 补丁）新增特征子群来源*：正规 Hall 子群（[G-20](#g-20) 推论 2）；$G$ 中唯一的某阶子群。新场景：$P\in\mathrm{Syl}_p(M)$、$P\trianglelefteq M\trianglelefteq G$ ⇒ $P\trianglelefteq G$（$M=N_G(P)$ 即 [G-22](#g-22) 推论）。
  - *（v0.5 补丁）唯一性 ⇒ 特征 ⇒ 正规*：$G$（可以是无限群）中唯一的 $r$ 阶子群、唯一的指数为 $n$ 的子群、唯一的同构于某个固定群 $K$ 的子群都是特征子群，因而正规（即本条取 $H=G$）。"唯一"不能放宽为"彼此共轭"：$S_3$ 的三个 2 阶子群彼此共轭，但都不正规。
  - *位置*：[补丁（hw06）](batches/hw06-diff.md#patch-g-03) · [补丁（hw02）](batches/hw02-diff.md#patch-g-03) · [逐步版](foundations.md#g-03)
- <a id="g-17"></a>**G-17 Sylow 2-子群循环 ⇒ 指数 2 正规子群**：有限群 $G$ 的 Sylow 2-子群非平凡且循环 ⇒ $\ker(\mathrm{sgn}\circ\lambda)$ 是指数 2 正规子群（$\lambda$ 为左正则表示）。特例：$|G|=2n$，$n$ 奇，此时该子群就是全体奇数阶元，且为特征子群。推论：Sylow 2-子群循环 ⇒ 存在奇数阶正规子群 $O$，$[G:O]=2^a$。
  - *锚点*：Sylow 2-子群的生成元 $g$（阶 $2^a$）在左正则表示下是 $|G|/2^a$（奇数）个 $2^a$-轮换之积，为奇置换，所以 $\mathrm{sgn}\circ\lambda$ 满射。
  - *反例*：删"循环"看 $A_4$（Sylow 2-子群为 $V_4$，无指数 2 子群）。
  - *（v0.4 补丁）符号修正*：任意 $H\le S_n$ 经 $\sigma\mapsto\sigma\,(n+1\ n+2)^{\varepsilon(\sigma)}$（$\varepsilon(\sigma)=0$ 或 1 按 $\sigma$ 为偶或奇置换取值）嵌入 $A_{n+2}$；与 Cayley 定理合起来，每个 $n$ 阶群都同构于 $A_{n+2}$ 的子群。
  - *位置*：[卡片（hw06 ADD）](batches/hw06-diff.md#g-17) · [补丁（hw05）](batches/hw05-diff.md#patch-g-17)
- <a id="g-21"></a>**G-21 Frattini 论证**：有限群 $G$ 中，$N\trianglelefteq G$，$P\in\mathrm{Syl}_p(N)$ ⇒ $G=N\,N_G(P)$，且 $[G:N]=[N_G(P):N_N(P)]$。
  - *锚点*：$gPg^{-1}\in\mathrm{Syl}_p(N)$，在 $N$ 内共轭得 $n\in N$ 使 $gPg^{-1}=nPn^{-1}$，于是 $g=n\cdot(n^{-1}g)\in N\,N_G(P)$。
  - *反例*：删正规看 $S_3$，$N=P=\langle(12)\rangle$；删"$P$ 是 $N$ 的 Sylow"看 $A_4$，$N=V_4$，$P=\langle(12)(34)\rangle$，或更小的 $D_4$，$N=\langle r^2,s\rangle$，$P=\langle s\rangle$（$N_G(P)=N$，$N\,N_G(P)=N\neq D_4$）。
  - *位置*：[卡片（hw06 ADD）](batches/hw06-diff.md#g-21)
- <a id="g-22"></a>**G-22 Sylow 正规化子自正规化**：有限群 $G$ 中 $P\in\mathrm{Syl}_p(G)$ ⇒ $N_G(N_G(P))=N_G(P)$；更一般地，$N_G(P)\le H$ ⇒ $N_G(H)=H$。推论：$N_G(P)\trianglelefteq G\Rightarrow P\trianglelefteq G$。
  - *锚点*：$g\in N_G(M)$（$M=N_G(P)$）⇒ $gPg^{-1}\le M$，而 $P$ 是 $M$ 唯一的 Sylow 子群，所以 $gPg^{-1}=P$。另法（**[G-03](#g-03)**）：$P\operatorname{char}M$ 且 $M\trianglelefteq N_G(M)$ ⇒ $P\trianglelefteq N_G(M)$ ⇒ $N_G(M)\le N_G(P)=M$。一般形对 $N_G(H)$ 用 [G-21](#g-21)。
  - *反例*：删"Sylow"看 $D_4$，$P=\langle s\rangle$，$N_G(P)=\langle r^2,s\rangle\trianglelefteq D_4$，但 $P$ 不正规。
  - *位置*：[卡片（hw06 ADD）](batches/hw06-diff.md#g-22)
- <a id="g-38"></a>**G-38 第二同构定理（正规化子版）**：$A,B\le G$ 时，$AB\le G\iff AB=BA$。若 $B\le N_G(A)$（特别地 $A\trianglelefteq G$），则 $AB=BA\le G$，$A\trianglelefteq AB$，$A\cap B\trianglelefteq B$，$B/(A\cap B)\cong AB/A$；$[G:A]$ 有限时 $[B:A\cap B]=[AB:A]\le[G:A]$。推论：$A\trianglelefteq G$ 且 $A\le H\le G$ ⇒ $A\trianglelefteq H$；$A,B\trianglelefteq G$ ⇒ $A\cap B$、$AB$ 都是 $G$ 的正规子群。
  - *锚点*：$b\in N_G(A)$ 使 $bA=Ab$，于是 $AB=BA$；$B\to AB/A$，$b\mapsto bA$ 是满同态，核为 $A\cap B$。
  - *反例*：删"$B$ 正规化 $A$"看 $S_3$ 中 $\langle(12)\rangle\langle(13)\rangle$（4 个元素，不是子群）；删"$A$ 正规"看 $G=B=S_3$、$A=\langle(12)\rangle$（$A\cap B$ 在 $B$ 中不正规）；正规性不能跨层传递看 [G-03](#g-03) 的 $D_4$。$B\le N_G(A)$ 对 $A\cap B\trianglelefteq B$ 只是充分条件：$S_3$ 中 $A=\langle(12)\rangle$、$B=\langle(13)\rangle$，$A\cap B=\{e\}\trianglelefteq B$，但 $B$ 不正规化 $A$。
  - *（v0.9 补丁）$AB=BA$ 是集合相等*：不要求逐元交换（$S_3$ 中 $A_3\langle(12)\rangle=\langle(12)\rangle A_3=S_3$，而 $(123)(12)=(13)\neq(23)=(12)(123)$）；充分性只在把 $b_1b_2^{-1}a_2^{-1}\in BA$ 改写成 $a_3b_3$ 时用到 $AB=BA$。
  - *位置*：[卡片（hw02 ADD）](batches/hw02-diff.md#g-38) · [补丁（hw01）](batches/hw01-diff.md#patch-g-38)

## [证交换]
- <a id="g-04"></a>**G-04 商掉中心子群变循环推全群交换**：若 $H \le Z(G)$ 且 $G/H$ 循环，则 $G$ 交换。（特例：$|G|=p^2$ 必交换。）
  - *锚点*：设 $G/H=\langle gH \rangle$，任取两元写成 $g^a h_1, g^b h_2$，利用 $h_i \in Z(G)$ 直接交换。
  - *位置*：[逐步版](foundations.md#g-04)
- <a id="g-05"></a>**G-05 $N/C$ 嵌入与最小素数阶正规子群入中心**：$N_G(H)/C_G(H) \hookrightarrow \operatorname{Aut}(H)$；特别地，有限群中若 $H \trianglelefteq G$ 且 $|H|=p$（$|G|$ 的最小素因子），则 $H \le Z(G)$。
  - *锚点*：共轭作用诱导同态；特例中 $G/C_G(H) \hookrightarrow \operatorname{Aut}(\mathbb{Z}_p) \cong \mathbb{Z}_{p-1}$，因 $\gcd(|G|, p-1)=1$ 得 $G=C_G(H)$。
  - *（v0.5 补丁）完整证明*：$\theta:N_G(H)\to\operatorname{Aut}(H)$，$g\mapsto c_g\vert_H$ 是同态，核为 $C_G(H)$，所以 $C_G(H)\trianglelefteq N_G(H)$；取 $H=G$ 得 $G/Z(G)\hookrightarrow\operatorname{Aut}(G)$。特例只需 $\lvert\operatorname{Aut}(\mathbb Z_p)\rvert\le p-1$。反例：$C_{S_3}(\langle(12)\rangle)=\langle(12)\rangle$ 在 $S_3$ 中不正规；删"最小素因子"看 $A_3\trianglelefteq S_3$（$Z(S_3)=\{e\}$）。
  - *位置*：[补丁（hw02）](batches/hw02-diff.md#patch-g-05)
  - *被引用于*（10 处）：**索引** [G-40 条目](#g-40) · [反例池](#pool)；**hw02 Diff** [拆解表 (8)](batches/hw02-diff.md#tbl-8) · [G-05 补丁](batches/hw02-diff.md#patch-g-05) · [反例池补丁](batches/hw02-diff.md#patch-pool) · [专题 D](batches/hw02-diff.md#topic-d) · [附录 (8)](batches/hw02-diff.md#app-8)；**hw02 逐步** [(8)](batches/hw02-stepwise.md#p-8)；**hw03 Diff** [G-40 卡](batches/hw03-diff.md#g-40) · [专题 F](batches/hw03-diff.md#topic-f)
- <a id="g-06"></a>**G-06 正规且交平凡推逐元交换**：若 $H, K \trianglelefteq G$ 且 $H \cap K = \{e\}$，则 $\forall h \in H, k \in K,\; hk=kh$。
  - *锚点*：换位子 $hkh^{-1}k^{-1}$ 分别由 $H, K$ 的正规性同时落入 $H$ 与 $K$，故等于 $e$。
  - *位置*：[逐步版](foundations.md#g-06)
- <a id="g-07"></a>**G-07 平方恒等（$\forall x,\ x^2=e$）必交换**：若 $\forall x \in G,\; x^2 = e$，则 $G$ 交换。
  - *锚点*：$xy = (xy)^{-1} = y^{-1}x^{-1} = yx$。
  - *位置*：[逐步版](foundations.md#g-07)
- <a id="g-63"></a>**G-63 交换性的映射刻画**：任意群中 $(ab)^{-1}=b^{-1}a^{-1}$，取逆映射 $\iota:x\mapsto x^{-1}$ 满足 $\iota\circ\iota=\mathrm{id}$，是双射。以下等价：$G$ 交换；$\iota$ 是同态（此时是自同构）；对一切 $a,b$ 有 $(ab)^{-1}=a^{-1}b^{-1}$；$x\mapsto x^2$ 是同态；对一切 $a,b$ 有 $(ab)^2=a^2b^2$。若对某个整数 $k$ 及一切 $a,b$ 有 $(ab)^k=a^kb^k$ 与 $(ab)^{k+1}=a^{k+1}b^{k+1}$，则一切 $b^k\in Z(G)$；对连续三个整数 $k$ 成立 ⇒ $G$ 交换。$\iota=\mathrm{id}\iff$ 一切 $x^2=e$（[G-07](#g-07)）。
  - *锚点*：把同态条件写成元素等式再消去（$b^{-1}a^{-1}=a^{-1}b^{-1}$ 取逆；$abab=aabb$ 两侧消去）；$b^i,b^{i+1}\in Z(G)$ ⇒ $b=(b^i)^{-1}b^{i+1}\in Z(G)$。
  - *反例*：$S_3$ 中 $\iota$ 与 $x\mapsto x^2$ 都不是同态；两个连续指数不够：指数为 3 的 27 阶非交换群中 $k=3,4$ 都成立（只举不证）。
  - *位置*：[卡片（hw01 ADD）](batches/hw01-diff.md#g-63)

## [中心 / 矩阵群]
- <a id="g-64"></a>**G-64 矩阵群的中心**：$F$ 为域，$n\ge2$ 时与一切 $I_n+E_{ij}$（$i\neq j$）交换的 $M\in M_n(F)$ 是数量矩阵。所以（$n\ge1$）$Z(GL_n(F))=\{\lambda I_n:\lambda\neq0\}\cong F^*$；$M_n(F)$ 的环中心为 $\{\lambda I_n:\lambda\in F\}$；$Z(SL_n(F))=\{\lambda I_n:\lambda^n=1\}$（$F=\mathbb R$ 时 $n$ 奇为 $\{I_n\}$，$n$ 偶为 $\{\pm I_n\}$）；$Z(GL_n(\mathbb Z))=\{\pm I_n\}$。
  - *锚点*：$E_{ij}$ 不可逆，换成 $I+E_{ij}$（逆为 $I-E_{ij}$，行列式为 1）；由 $ME_{ij}=E_{ij}M$ 比较 $(k,l)$ 元 $m_{ki}\delta_{jl}=\delta_{ki}m_{jl}$；最后用行列式或系数环的单位定出 $\lambda$。
  - *反例*：$C_{GL_2(\mathbb R)}\big(\operatorname{diag}(1,2)\big)$ 是全体可逆对角矩阵，比中心大；$-I_2\in Z(SL_2(\mathbb R))$（$SL_n$ 的中心不必平凡）。
  - *位置*：[卡片（hw01 ADD）](batches/hw01-diff.md#g-64)

## [证循环 / 阶与直积胶水]
- <a id="g-08"></a>**G-08 内直积识别与子群乘积算阶公式**：若 $H, K \trianglelefteq G$，且 $H \cap K = \{e\}$、$HK = G$，则 $G \cong H \times K$；对任意有限子群 $H, K \le G$，有 $|HK| = \frac{|H||K|}{|H \cap K|}$。
  - *锚点*：构造 $\Phi(h,k)=hk$，满射靠 $HK=G$，单射靠交平凡，同态性靠 **[G-06](#g-06)** 逐元交换。
  - *（v0.2 补丁）补子同构于商*：$H\trianglelefteq G$、$K\le G$、$HK=G$、$H\cap K=\{e\}$ ⇒ $K\cong G/H$（$k\mapsto kH$）；内直积时 $G/H\cong K$、$G/K\cong H$。交换群中正规性自动成立，如 $\mathbb R^*=\mathbb R^+\times\{\pm1\}$。
  - *（v0.2 补丁）反例*：反向不成立看 $S_3/A_3\cong\mathbb Z_2$、$\mathbb Z_4/\langle2\rangle\cong\mathbb Z_2$；同构子群的商不同构看 $\mathbb Z_2\times\mathbb Z_4$ 中 $\langle(1,0)\rangle$ 与 $\langle(0,2)\rangle$。
  - *位置*：[补丁（hw06）](batches/hw06-diff.md#patch-g-08) · [逐步版](foundations.md#g-08)
- <a id="g-09"></a>**G-09 交换互素元素乘积阶引理**：若 $ab = ba$，$\operatorname{ord}(a)$、$\operatorname{ord}(b)$ 有限且 $\gcd(\operatorname{ord}(a), \operatorname{ord}(b)) = 1$，则 $\operatorname{ord}(ab) = \operatorname{ord}(a)\operatorname{ord}(b)$。
  - *锚点*：设阶分别为 $m,n,k$；由交换性得 $k \mid mn$；由 $a^k = b^{-k} \in \langle a \rangle \cap \langle b \rangle$ 及互素得 $a^k=b^{-k}=e$，故 $m \mid k$ 且 $n \mid k$。
  - *反例*：缺交换看 $S_3$ 中 $(12)$ 与 $(123)$；缺互素看 $V_4$ 中 $(1,0)$ 与 $(0,1)$。"交换且互素"只是充分条件：$S_6$ 中 $(12)(34)(56)$ 与 $(123)$ 不交换，乘积的阶仍为 $6=2\cdot3$。
  - *（v0.5 补丁）逆命题*：$\operatorname{ord}a=mn$、$\gcd(m,n)=1$ ⇒ 存在唯一的一对交换的 $b,c$，使 $a=bc$，$\operatorname{ord}b=m$，$\operatorname{ord}c=n$（取 $um+vn=1$，$b=a^{vn}$，$c=a^{um}$，都是 $a$ 的幂）；反复使用得到有限阶元素的素数幂分解。删"互素"看 $\mathbb Z_4$（生成元不是两个交换的 2 阶元之积）。
  - *位置*：[补丁（hw02）](batches/hw02-diff.md#patch-g-09) · [逐步版](foundations.md#g-09)
- <a id="g-10"></a>**G-10 直积元素阶公式与"直积循环"完整判据**（v0.2 升级）：在 $G_1\times G_2$ 中，$\operatorname{ord}(g_1,g_2)=\operatorname{lcm}(\operatorname{ord}g_1,\operatorname{ord}g_2)$（若有一个分量的阶无限，则该元素的阶无限）。对非平凡的 $G_1,G_2$：$G_1\times G_2$ 循环 $\iff$ 两者都是有限循环群且 $\gcd(|G_1|,|G_2|)=1$。特例：$\mathbb Z_m\times\mathbb Z_n\cong\mathbb Z_{mn}\iff\gcd(m,n)=1$；$\mathbb Z\oplus\mathbb Z$、$\mathbb Z\oplus\mathbb Z_n\ (n>1)$ 都不循环。
  - *锚点*：因子是商，循环群的商仍循环；无限情形用"$\mathbb Z$ 中两个非零子群交非零"（$mn\in m\mathbb Z\cap n\mathbb Z$）；有限情形若 $d=\gcd>1$，则所有元素的阶 $\le|G|/d$。另法：找一个非循环的商，如 $\mathbb Z\oplus\mathbb Z\twoheadrightarrow\mathbb Z_2\oplus\mathbb Z_2$。
  - *反例*：缺互素看 $V_4$；缺有限看 $\mathbb Z\times\mathbb Z_2$、$\mathbb Z\oplus\mathbb Z$。
  - *位置*：[卡片（hw06 UPGRADE）](batches/hw06-diff.md#g-10) · [逐步版](foundations.md#g-10)
- <a id="g-11"></a>**G-11 Sylow 全正规 ⇒ Sylow 内直积；阶型判据**（v0.2 升级）：有限群 $G$ 中若对每个素因子 $p$ 都有 $n_p=1$，则 $G$ 是其各 Sylow 子群的内直积；从而 $G$ 交换（循环）$\iff$ 各 Sylow 子群交换（循环）。阶型：$|G|=pq$（$p<q$，$p\nmid q-1$）⇒ $G\cong\mathbb Z_{pq}$；$|G|=p^2q$（$p\neq q$ 为素数，$p\nmid q-1$，$q\nmid p^2-1$）⇒ $G$ 交换。（$p\neq q$ 不可省：$p=q=2$ 时两个算术条件都成立，但 $D_4$ 非交换。）
  - *锚点*：Sylow 计数迫使各 $n_p=1$；$P_1\cdots P_j$ 是正规子群之积，阶两两互素 ⇒ 交平凡，逐层用 **[G-08](#g-08)**；$p^2$ 阶 Sylow 子群由 **[G-04](#g-04)** 交换。
  - *反例*：缺"全正规"看 $S_3$；$p^2q$ 型缺 $q\nmid p^2-1$ 看 $D_9$（18 阶），缺 $p\nmid q-1$ 看 $D_{10}$（20 阶）；交换不能升级为循环看 $\mathbb Z_3^2\times\mathbb Z_5$（45 阶）。
  - *位置*：[卡片（hw06 UPGRADE）](batches/hw06-diff.md#g-11)
- <a id="g-12"></a>**G-12 方程根数循环判据**：$|G|=n$ 循环 $\iff$ 对每个 $d \mid n$，$x^d=e$ 在 $G$ 中至多有 $d$ 个解。
  - *锚点*：记 $d$ 阶元个数为 $\psi(d)$，若 $\psi(d) \neq 0$ 则单个 $d$ 阶循环子群占满 $d$ 个解，故 $\psi(d)=\varphi(d)$；对比 $\sum_{d \mid n} \psi(d) = n = \sum_{d \mid n} \varphi(d)$ 迫使 $\psi(n)=\varphi(n) \ge 1$。
  - *（v0.5 补丁）子群版*：$\lvert G\rvert=n$ 时，$G$ 循环 $\iff$ 对每个 $d\mid n$，$G$ 至多有一个 $d$ 阶子群 $\iff$ 恰有一个。只对素数 $d$ 要求唯一不够：$Q_8$ 只有一个 2 阶子群，但不循环。
  - *（v0.10 补丁）交换群只需检验素数*：有限**交换**群中，对每个素数 $p$ 至多一个 $p$ 阶子群（或 $x^p=e$ 至多 $p$ 个解）就推出循环（**[G-67](#g-67)**）；非交换时不够（$Q_8$）。新触发：域 $F$ 的乘法群的有限子群循环（$x^d=1$ 在域中至多 $d$ 个根）。
  - *位置*：[补丁（hw02）](batches/hw02-diff.md#patch-g-12) · [补丁（hw06r）](batches/hw06r-diff.md#patch-g-12)
  - *被引用于*（20 处）：**索引** [反例池](#pool)；**hw02 Diff** [拆解表 (S3)](batches/hw02-diff.md#tbl-s3) · [G-36 卡](batches/hw02-diff.md#g-36) · [反例池补丁](batches/hw02-diff.md#patch-pool) · [专题 B](batches/hw02-diff.md#topic-b) · [附录 (S3)](batches/hw02-diff.md#app-s3)；**hw02 逐步** [(S3)](batches/hw02-stepwise.md#p-s3)；**hw06r Diff** [拆解表 (S3)](batches/hw06r-diff.md#tbl-s3) · [拆解表 (S4)](batches/hw06r-diff.md#tbl-s4) · [G-66 卡](batches/hw06r-diff.md#g-66) · [G-67 卡 第 15 步](batches/hw06r-diff.md#g-67-15) · [G-12 补丁](batches/hw06r-diff.md#patch-g-12) · [G-12 补丁 第 1 步](batches/hw06r-diff.md#patch-g-12-1) · [反例池补丁](batches/hw06r-diff.md#patch-pool) · [专题 AA](batches/hw06r-diff.md#topic-aa) · [附录 (S3)](batches/hw06r-diff.md#app-s3) · [附录 (S4)](batches/hw06r-diff.md#app-s4)；**hw06r 逐步** [(S3)](batches/hw06r-stepwise.md#p-s3) · [(S4) 第 4 步](batches/hw06r-stepwise.md#p-s4-4) · [(S4)](batches/hw06r-stepwise.md#p-s4)
- <a id="g-24"></a>**G-24 直积中 $p^k$ 阶元计数**：记 $S_G(m)=\#\{x:x^m=e\}$，则 $S_{\mathbb Z_n}(m)=\gcd(m,n)$，$S_{G_1\times G_2}=S_{G_1}S_{G_2}$；$p$ 为素数、$k\ge1$、$S_G(p^k)$ 有限（例如 $G$ 有限；$G$ 可以无限，如 $\mathbb Z\times\mathbb Z_p$）时，$p^k$ 阶元个数为 $S_G(p^k)-S_G(p^{k-1})$（解集无限时改用集合差，见卡片）。合并得 $\mathbb Z_{n_1}\times\cdots\times\mathbb Z_{n_r}$ 中 $p^k$ 阶元个数为 $\prod\gcd(p^k,n_i)-\prod\gcd(p^{k-1},n_i)$。
  - *锚点*：$mx\equiv0\pmod n$ 的解集为 $\langle n/\gcd(m,n)\rangle$；直积逐分量计数；阶整除 $p^k$ 的元素减去阶整除 $p^{k-1}$ 的元素。
  - *反例*：$d$ 不是素数幂看 $\mathbb Z_6$、$d=6$（$6-3=3\neq\varphi(6)=2$，需要容斥）。
  - *位置*：[卡片（hw06 ADD）](batches/hw06-diff.md#g-24)
- <a id="g-35"></a>**G-35 元素阶的不变性与同态像**：取逆、共轭保持阶；$ba=a^{-1}(ab)a$，所以 $ab$ 与 $ba$ 同阶，$a_1\cdots a_k$ 与它的循环移位同阶（含阶无限）。同态 $f$ 下：$\operatorname{ord}a$ 有限 ⇒ $\operatorname{ord}f(a)\mid\operatorname{ord}a$；$f$ 单 ⇒ 二者相等；$G'$ 有限且 $\gcd(\operatorname{ord}a,\lvert G'\rvert)=1$ ⇒ $f(a)=e'$。$G$ 有限 ⇒ 阶大于 2 的元素有偶数个；再加 $\lvert G\rvert$ 为偶数 ⇒ $G$ 有 2 阶元。
  - *锚点*：同阶 ⇔ "使幂为单位元的正整数"集合相同；保持幂、且只把 $e$ 对应到 $e$ 的变换都保持阶；$x\leftrightarrow x^{-1}$ 配对，不动点为 $x^2=e$ 的解。
  - *反例*：任意重排不保持阶（$S_3$ 中 $a=(12)$、$b=(23)$、$c=(123)$：$abc=(132)$，$acb=e$）；$\operatorname{ord}(ab)$ 不由 $\operatorname{ord}a$、$\operatorname{ord}b$ 决定（$D_\infty$ 中两个 2 阶元之积无限阶）；非单同态使阶变小（$\mathbb Z_4\to\mathbb Z_2$）。
  - *位置*：[卡片（hw02 ADD）](batches/hw02-diff.md#g-35)
- <a id="g-36"></a>**G-36 循环群的子群格与计数**：$G=\langle g\rangle$，$\lvert G\rvert=n$ 时：$\operatorname{ord}g^k=n/\gcd(n,k)$，$\langle g^k\rangle=\langle g^{\gcd(n,k)}\rangle$；对每个 $d\mid n$ 恰有一个 $d$ 阶子群 $\langle g^{n/d}\rangle=\{x:x^d=e\}$，没有其他阶的子群；$d$ 阶元 $\varphi(d)$ 个，生成元 $\varphi(n)$ 个，子群 $\tau(n)$ 个，$\sum_{d\mid n}\varphi(d)=n$。$G$ 无限时：子群恰为 $\langle g^m\rangle$（$m\ge0$），两两不同，$m\ge1$ 时指数为 $m$；生成元只有 $g^{\pm1}$。
  - *锚点*：同构到 $\mathbb Z_n$；$d$ 阶子群含于 $\{x:x^d=e\}$，而后者恰有 $d$ 个元素，所以被"夹死"。
  - *反例*：删"循环"看 $V_4$（3 个 2 阶子群、3 个 2 阶元）；删"有限"看 $\mathbb Z$（没有 $d\ge2$ 阶子群）。
  - *（v0.8 补丁）理想格*：$\mathbb Z_n$（以及 $\mathbb Z$）的加法子群都是理想，所以 $\mathbb Z_n$ 的理想恰为 $\langle d\rangle$（$d\mid n$，$\lvert\langle d\rangle\rvert=n/d$），$\langle c\rangle=\langle\gcd(c,n)\rangle$，$\langle d\rangle\subseteq\langle d'\rangle\iff d'\mid d$。一般环中加法子群不必是理想（$\mathbb Z\subseteq\mathbb Q$）。
  - *位置*：[卡片（hw02 ADD）](batches/hw02-diff.md#g-36) · [补丁（hw07）](batches/hw07-diff.md#patch-g-36)

## [有限交换群]
- <a id="g-65"></a>**G-65 有限交换群的两种标准形与同构类计数**：有限交换群 $G$（$\lvert G\rvert=n$）的初等因子（由基本定理唯一确定的素数幂阶循环因子的阶）中，素数 $p$ 的方幂有 $r_p$ 个，指数从大到小为 $e_{p,1}\ge e_{p,2}\ge\cdots$（不足补 0）。$n>1$ 时令 $t=\max_pr_p$、$d_i=\prod_pp^{e_{p,t+1-i}}$，则 $1<d_1\mid d_2\mid\cdots\mid d_t$，$G\cong\mathbb Z_{d_1}\times\cdots\times\mathbb Z_{d_t}$，满足这两条的整数列唯一（不变因子）。两个有限交换群同构 $\iff$ 初等因子相同 $\iff$ 不变因子相同。$n=p_1^{a_1}\cdots p_s^{a_s}$（$p_i$ 为互异素数，$a_i\ge1$）阶交换群恰有 $P(a_1)\cdots P(a_s)$ 个同构类（$P$ 为分拆数）；$n$ 阶交换群都循环 $\iff$ $n$ 无平方因子。不变量：$x^p=e$ 的解数为 $p^{r_p}$；$n>1$ 时元素阶的最大值为 $d_t$，且每个元素的阶整除 $d_t$。例：72 阶交换群 6 类，不变因子形式为 $\mathbb Z_{72}$、$\mathbb Z_3\times\mathbb Z_{24}$、$\mathbb Z_2\times\mathbb Z_{36}$、$\mathbb Z_6\times\mathbb Z_{12}$、$\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_{18}$、$\mathbb Z_2\times\mathbb Z_6\times\mathbb Z_6$。
  - *锚点*：初等因子 = 每个素数的指数各取一个分拆；不变因子 = 各素数的指数从大到小排好、同一名次相乘；互化只用 $\mathbb Z_{ab}\cong\mathbb Z_a\times\mathbb Z_b$（$\gcd(a,b)=1$，**[G-10](#g-10)**）。
  - *反例*：$\mathbb Z_4\times\mathbb Z_{18}\cong\mathbb Z_2\times\mathbb Z_{36}$（前者不是不变因子形式）；$\mathbb Z_6\times\mathbb Z_{12}\not\cong\mathbb Z_2\times\mathbb Z_{36}$；$\mathbb Z_4\times\mathbb Z_4$ 与 $\mathbb Z_2\times\mathbb Z_8$ 的 $x^2=e$ 解数相同而不同构；$D_4$、$Q_8$ 非交换，不在计数之内。
  - *位置*：[卡片（hw06r ADD）](batches/hw06r-diff.md#g-65)
- <a id="g-66"></a>**G-66 有限交换群满足 Lagrange 逆命题**：$G$ 是有限交换群，$d$ 是 $\lvert G\rvert$ 的正因子 ⇒ $G$ 有 $d$ 阶子群，从而有指数为 $d$ 的子群与 $d$ 阶商群。（任意有限群对素数幂 $p^k\mid\lvert G\rvert$ 都有 $p^k$ 阶子群：Sylow 第一定理 + **[G-16](#g-16)**。）
  - *锚点*：对 $\lvert G\rvert$ 归纳：取素数 $p\mid d$，Cauchy 给出 $p$ 阶子群 $N$，在交换群 $G/N$ 中取 $d/p$ 阶子群，用对应定理拉回；另法：Sylow 分解后在各 Sylow 子群中用 **[G-16](#g-16)**。
  - *反例*：删"交换"看 $A_4$（12 阶，没有 6 阶子群）；交换只是充分条件（$S_3$ 对 6 的每个正因子都有子群）；子群不唯一（$V_4$ 有 3 个 2 阶子群）。
  - *位置*：[卡片（hw06r ADD）](batches/hw06r-diff.md#g-66)
- <a id="g-67"></a>**G-67 有限交换群的方次数与循环判据**：$G$ 是有限交换群，$m$ 为元素阶的最大值 ⇒ 每个元素的阶整除 $m$；$G$ 循环 $\iff m=\lvert G\rvert\iff$ 对每个素数 $p$，$x^p=e$ 至多 $p$ 个解 $\iff$ 对每个素数 $p$ 至多一个 $p$ 阶子群。推论：域 $F$ 的乘法群 $F^*$ 的有限子群循环（有限域的乘法群、$p$ 为素数时的 $U(\mathbb Z_p)$ 都循环）。
  - *锚点*：若 $\operatorname{ord}x\nmid m$，取素数 $p$ 使 $v_p(\operatorname{ord}x)>v_p(m)$，把 $x$ 的阶削成 $p^s$、把最大阶元的阶中的 $p$ 削掉，二者交换且阶互素，乘积的阶 $p^sm'>m$（**[G-09](#g-09)**）；域中 $x^m-1$ 至多 $m$ 个根，所以 $\lvert G\rvert\le m$。
  - *反例*：删"交换"看 $S_3$（最大阶 3，而 $2\nmid3$）与 $Q_8$（每个素数阶的子群唯一而不循环）；删"有限"看 $\mathbb Q/\mathbb Z$（没有最大阶）与 $\mathbb Q^*$（不循环）；把域换成除环看 $Q_8\le\mathbb H^*$。
  - *位置*：[卡片（hw06r ADD）](batches/hw06r-diff.md#g-67)

## [p-群刚性 / 商群拉回]
- <a id="g-13"></a>**G-13 有限 $p$-群非平凡正规子群必撞中心**：有限 $p$-群中，$\{e\} \neq N \trianglelefteq G \implies N \cap Z(G) \neq \{e\}$。（特例：$N=G$ 得非平凡有限 $p$-群 $Z(G) \neq \{e\}$。）
  - *锚点*：$G$ 共轭作用在 $N$ 上，非单点轨道大小均被 $p$ 整除，模 $p$ 得 $p \mid |N \cap Z(G)|$。
  - *位置*：[逐步版](foundations.md#g-13)
- <a id="g-14"></a>**G-14 有限 $p$-群正规化子严格扩张**：有限 $p$-群中，真子群 $H \subsetneq G \implies H \subsetneq N_G(H)$。（推论：极大子群必正规且指标为 $p$。）
  - *锚点*：对 $|G|$ 归纳：若 $Z(G) \not\le H$ 则 $Z(G) \le N_G(H)$ 直接成立；若 $Z(G) \le H$，商掉 $Z(G)$ 套归纳假设再靠 **[G-15](#g-15)** 拉回。
  - *（v0.2 补丁）更短锚点*：由 **[G-18](#g-18)** 取法 3，$[N_G(H):H]\equiv[G:H]\equiv0\pmod p$，故 $[N_G(H):H]\ge p$。同理，有限群中非 Sylow 的 $p$-子群满足 $p\mid[N_G(H):H]$。
  - *位置*：[补丁（hw06）](batches/hw06-diff.md#patch-g-14)
  - *被引用于*（1 处）：**hw06 Diff** [拆解表 (2)](batches/hw06-diff.md#tbl-2)
- <a id="g-15"></a>**G-15 商群正规化子拉回胶水**：若 $Z \trianglelefteq G$ 且 $Z \le H \le G$，则 $N_{G/Z}(H/Z) = N_G(H)/Z$。
  - *锚点*：由 $Z \trianglelefteq G$ 与 $Z \le H$ 得 $Z = gZg^{-1} \le gHg^{-1}$，两个子群均包含 $Z$，由对应定理双射性得 $(gHg^{-1})/Z = H/Z \iff gHg^{-1} = H$。
  - *位置*：[逐步版](foundations.md#g-15)
- <a id="g-16"></a>**G-16 有限 $p$-群存在任意 $p^k$ 阶正规子群**：若 $|G|=p^n$，则对任意 $0 \le k \le n$ 存在 $p^k$ 阶正规子群。
  - *锚点*：对 $n$ 归纳。$k=0$ 直接取 $\{e\}$；$k\ge1$（从而 $n\ge1$）时由 **[G-13](#g-13)** 知 $Z(G)\neq\{e\}$，取其中 $p$ 阶子群 $N$（在中心中，必正规），对 $p^{n-1}$ 阶的 $G/N$ 用归纳假设找 $p^{k-1}$ 阶正规子群，再由对应定理拉回为 $p^k$ 阶正规子群。
  - *位置*：[逐步版](foundations.md#g-16)
- <a id="g-18"></a>**G-18 有限 $p$-群作用的不动点同余**：有限 $p$-群 $P$ 作用于有限集 $X$ ⇒ $|X|\equiv|X^P|\pmod p$。取法：(1) 共轭作用于全体子群 ⇒ 非正规子群个数 $\equiv0\pmod p$；(2) 共轭作用于 $N\trianglelefteq G$ ⇒ **[G-13](#g-13)**；(3) $p$-子群 $H$ 左乘作用于 $G/H$ ⇒ $[N_G(H):H]\equiv[G:H]\pmod p$。
  - *锚点*：轨道长整除 $p^n$，要么为 1，要么被 $p$ 整除；对轨道分解取模 $p$。
  - *反例*：删"$p$-群"看 $S_3$ 作用于 $\{1,2,3\}$、取 $p=2$（$3\not\equiv0$）；$S_3$ 有 3 个非正规子群。
  - *位置*：[卡片（hw06 ADD）](batches/hw06-diff.md#g-18)
- <a id="g-19"></a>**G-19 有限 $p$-群的元素阶刻画**：有限群 $G$（$|G|>1$）满足 $|G|=p^n\iff$ 每个元素的阶都是 $p$ 的方幂。
  - *锚点*：⇒ 由 Lagrange；⇐ 若另有素数 $q\mid|G|$，Cauchy 给出 $q$ 阶元，矛盾。
  - *反例*：删"有限"看 $\bigoplus_{\mathbb N}\mathbb Z_p$、Prüfer 群 $\mathbb Z(p^\infty)$。
  - *位置*：[卡片（hw06 ADD）](batches/hw06-diff.md#g-19)
- <a id="g-20"></a>**G-20 与指数互素的元素必落入正规子群**：$N\trianglelefteq G$，$[G:N]$ 有限，$x$ 的阶有限且 $\gcd(\operatorname{ord}x,[G:N])=1$ ⇒ $x\in N$；子群版：有限子群 $H$ 满足 $\gcd(|H|,[G:N])=1$ ⇒ $H\le N$。推论（$G$ 有限）：$p\nmid[G:N]\Rightarrow\mathrm{Syl}_p(N)=\mathrm{Syl}_p(G)$；正规 Hall 子群是特征子群；$[G:N]=2$ ⇒ 奇数阶元全在 $N$ 中。
  - *锚点*：$\operatorname{ord}(xN)$ 同时整除 $\operatorname{ord}(x)$ 与 $|G/N|=[G:N]$。
  - *反例*：删正规看 $S_3$，$N=\langle(12)\rangle$，$x=(13)$；删互素看 $V_4$，$N=\langle a\rangle$，$x=b$。
  - *（v0.5 补丁）伴随结论*：$N\trianglelefteq G$，$[G:N]=n$ 有限 ⇒ 对一切 $g$ 有 $g^n\in N$；$\operatorname{ord}g$ 有限时 $g^{\gcd(\operatorname{ord}g,n)}\in N$。一般子群 $H$（$[G:H]=n$）有 $g^{n!}\in H$（经由 $\operatorname{core}_G(H)$）。删"正规"看 $S_3$、$H=\langle(12)\rangle$：$(13)^3\notin H$。
  - *位置*：[卡片（hw06 ADD）](batches/hw06-diff.md#g-20) · [补丁（hw02）](batches/hw02-diff.md#patch-g-20)

## [小阶群分类]
- <a id="g-23"></a>**G-23 $2p$ 阶群只有两种**：$p$ 为奇素数，$|G|=2p$ ⇒ $G\cong\mathbb Z_{2p}$ 或 $D_p$（$p=3$：6 阶群 $\cong\mathbb Z_6$ 或 $S_3$）。
  - *锚点*：$\langle a\rangle$（$p$ 阶）指数 2 故正规；$bab^{-1}=a^k$ 且 $b^2=e$ ⇒ $k^2\equiv1\pmod p$ ⇒ $k\equiv\pm1$；$k=1$ 时由 **[G-09](#g-09)** 得循环，$k=-1$ 时乘法表与 $D_p$ 相同。
  - *反例*：删"$p$ 素"看 18 阶 $\mathbb Z_3\times\mathbb Z_6$、$\mathbb Z_3\times S_3$；$k^2\equiv1$ 的多余根看 $\mathbb Z_{15}\rtimes_4\mathbb Z_2\cong\mathbb Z_3\times D_5$。
  - *位置*：[卡片（hw06 ADD）](batches/hw06-diff.md#g-23)

## [共轭类计算 / 群作用计数]
- <a id="g-25"></a>**G-25 $S_n$ 共轭类由轮换型决定**：$\sigma(a_1\cdots a_k)\sigma^{-1}=(\sigma(a_1)\cdots\sigma(a_k))$；$S_n$ 中两个置换共轭 $\iff$ 轮换型（计入 1-轮换）相同；型为 $(m_k)$ 的类长为 $n!/\prod_kk^{m_k}m_k!$，$\lvert C_{S_n}(\pi)\rvert=\prod_kk^{m_k}m_k!$；$n\ge3$ 时 $Z(S_n)=\{e\}$。
  - *锚点*：共轭就是用 $\sigma$ 给数字改名；同型时把两个分解上下对齐即得 $\sigma$；把排列填进轮换模板，每个置换恰被数了 $\prod k^{m_k}m_k!$ 次。
  - *反例*：在子群中同型不必共轭（$A_4$ 中的 $(123)$ 与 $(132)$）；删"$n\ge3$"看 $Z(S_2)=S_2$。
  - *位置*：[卡片（hw04 ADD）](batches/hw04-diff.md#g-25)
- <a id="g-26"></a>**G-26 指数 2 子群中的类分裂；$A_n$ 判据**：$G$ 有限，$[G:H]=2$，$x\in H$：$C_G(x)\not\le H\Rightarrow x^H=x^G$；$C_G(x)\le H\Rightarrow x^G$ 分裂成两个等大的 $H$-类。$A_n$（$n\ge2$）中：$\pi\in A_n$ 的 $S_n$-类分裂 $\iff$ 各轮换长（计入 1-轮换）两两不同且都是奇数。$A_4$ 的类长 $1,3,4,4$；$A_5$ 的类长 $1,15,20,12,12$。
  - *锚点*：有 $c\in C_G(x)\setminus H$ 时 $G=H\sqcup Hc$，且 $(hc)x(hc)^{-1}=hxh^{-1}$；否则 $C_H(x)=C_G(x)$。偶长轮换、两个等长奇轮换的整体对调，都是与 $\pi$ 交换的奇置换；长度两两不同时，中心化子只含各轮换的幂之积（[F-23](foundations.md#f-23)）。
  - *反例*：删"指数 2"看 $A_4\trianglerighteq V_4$，$(12)(34)$ 的类分成 3 个 $V_4$-类；不计 1-轮换看 $A_5$ 中的 3-轮换（不分裂）。
  - *位置*：[卡片（hw04 ADD）](batches/hw04-diff.md#g-26)
- <a id="g-27"></a>**G-27 正规子群是共轭类之并（类长凑数法）**：$N\le G$，则 $N\trianglelefteq G\iff N$ 是若干共轭类之并。$G$ 有限时 $\lvert N\rvert=1+$（若干类长之和），且整除 $\lvert G\rvert$。应用：$A_5$ 是单群；$S_4$ 的正规子群恰为 $\{e\},V_4,A_4,S_4$；$A_4$ 没有 6 阶子群（指数 2 必正规，而 6 凑不出）。
  - *锚点*：$N\trianglelefteq G\iff$ 对每个 $n\in N$ 有 $\operatorname{cl}(n)\subseteq N$；凑出的候选要另外验证是子群。
  - *反例*：删"$N$ 是子群"看 $S_5$：$e$、$(2,2,1)$ 型、5-轮换三类之并有 40 个元素，$40\mid120$，但不是子群。
  - *（v0.6 补丁）生成版*：$S\subseteq G$ 是若干共轭类之并 ⇒ $\langle S\rangle\trianglelefteq G$；$S$ 在一切自同构下不变（如全体 $k$ 阶元）⇒ $\langle S\rangle\operatorname{char}G$。证"非单"时要验证 $\langle S\rangle$ 非平凡且是真子群：$A_4$ 的 2 阶元生成 $V_4$（$A_4$ 非单），而 $S_4$ 的 2 阶元生成 $S_4$ 本身。
  - *位置*：[卡片（hw04 ADD）](batches/hw04-diff.md#g-27) · [补丁（hw03）](batches/hw03-diff.md#patch-g-27)
- <a id="g-28"></a>**G-28 稳定化子沿轨道共轭；传递作用 ≅ 陪集作用；核 = core**：$G_{g.x}=gG_xg^{-1}$；$hG_x\mapsto h.x$ 是 $G/G_x\to G.x$ 的 $G$-等变双射（对任意群成立），$\lvert G.x\rvert=[G:G_x]$；$G$ 在轨道 $G.x$ 上作用的核为 $\operatorname{core}_G(G_x)=\bigcap_ggG_xg^{-1}$，它是含于 $G_x$ 的最大正规子群；整个作用的核为 $\bigcap_xG_x$。标准三例：共轭作用于元素（轨道 $\operatorname{cl}(a)$，稳定化子 $C_G(a)$）；共轭作用于子群（共轭子群共 $[G:N_G(H)]$ 个，稳定化子 $N_G(H)$）；左乘作用于 $G/H$（传递，$\operatorname{Stab}(aH)=aHa^{-1}$，核为 $\operatorname{core}_G(H)$）。
  - *锚点*：$h.(g.x)=g.x\iff g^{-1}hg\in G_x$；$h.x=h'.x\iff hG_x=h'G_x$。
  - *反例*：删"同一轨道"看 $V_4$ 作用于 $V_4/\langle a\rangle\sqcup V_4/\langle b\rangle$（轨道等长，稳定化子不共轭）；同一轨道上稳定化子共轭但不必相等（$S_3$ 作用于 $\{1,2,3\}$）。
  - *（v0.4 补丁）正则作用与 Cayley 像*：正则作用指传递且稳定化子平凡的作用。Cayley 像 $\lambda(G)$ 是 $S_{\lvert G\rvert}$ 的正则子群；换一种编号，得到的是共轭子群。例：$U_4\cong\langle(1234)\rangle\le S_4$。
  - *位置*：[卡片（hw04 ADD）](batches/hw04-diff.md#g-28) · [补丁（hw05）](batches/hw05-diff.md#patch-g-28)
- <a id="g-29"></a>**G-29 Burnside 引理**：有限群 $G$ 作用于有限集 $X$，则轨道数 $=\frac1{\lvert G\rvert}\sum_{g}\lvert X^g\rvert$。推论：共轭类个数 $k(G)=\#\{(x,y):xy=yx\}/\lvert G\rvert$；作用传递 $\iff\sum_g\lvert X^g\rvert=\lvert G\rvert$。
  - *锚点*：对 $\{(g,x):g.x=x\}$ 双重计数，每条轨道合起来贡献 $\lvert G\rvert$。
  - *反例*：单个元素的不动点数未必等于轨道数（$S_3$ 作用于 $\{1,2,3\}$，轨道数为 1：不动点数为 $3,1,1,1,0,0$，对换恰好等于 1，但 $e$ 与 3-轮换不等；只有平均值一定等于轨道数）。
  - *（v0.4 补丁）交换概率*：$G$ 有限且非交换 ⇒ $\#\{(x,y):xy=yx\}/\lvert G\rvert^2\le5/8$，等号 $\iff[G:Z(G)]=4$（例如 $D_4$、$Q_8$）。锚点：$k(G)\le\lvert Z\rvert+(\lvert G\rvert-\lvert Z\rvert)/2$，再加上 $[G:Z]\ge4$（[G-04](#g-04)）。
  - *位置*：[卡片（hw04 ADD）](batches/hw04-diff.md#g-29) · [补丁（hw05）](batches/hw05-diff.md#patch-g-29)
- <a id="g-30"></a>**G-30 真子群的共轭不覆盖全群；Jordan**：$H$ 是指数有限的真子群 ⇒ $\bigcup_ggHg^{-1}\neq G$（等价：指数有限且与每个共轭类都相交的子群只能是 $G$）；有限群传递地作用于 $\lvert X\rvert\ge2$ 的集合 ⇒ 存在没有不动点的元素；有限群的极大子群两两共轭 ⇒ 循环。
  - *锚点*：有限情形 $\lvert\bigcup\rvert\le1+n(\lvert H\rvert-1)<\lvert G\rvert$（所有共轭都含 $e$）；一般情形商掉 $\operatorname{core}_G(H)$（$G/\operatorname{core}\hookrightarrow S_n$）。Jordan：有不动点 $\iff$ 落在某个 $hG_xh^{-1}$ 中；或由 [G-29](#g-29) 推出。
  - *反例*：删"指数有限"看 $GL_2(\mathbb C)$ 被上三角子群 $B$ 的共轭覆盖；Jordan 删"传递"看 $S_2$ 作用于 $\{1,2,3\}$；极大子群那一条删"有限"看 $\mathbb Q$（没有极大子群，也不循环）。
  - *（v0.5 补丁）两个子群的并*：任何群都不是两个真子群之并；$H\cup K$ 是子群 $\iff$ 一个包含另一个。三个真子群可以覆盖全群（$V_4$）。
  - *（v0.8 补丁）理想与子环*：理想、子环都是加法子群，所以 $I\cup J$ 是理想（子环）$\iff$ 一个包含另一个；环不是两个真理想（真子环）之并。三个真理想可以覆盖全环（零乘法的 $\mathbb Z_2\times\mathbb Z_2$）。
  - *位置*：[卡片（hw04 ADD）](batches/hw04-diff.md#g-30) · [补丁（hw02）](batches/hw02-diff.md#patch-g-30) · [补丁（hw07）](batches/hw07-diff.md#patch-g-30)

- <a id="g-31"></a>**G-31 共轭轨道长的整除与上界**：$H\le G$ 有限时，$\#\{hah^{-1}:h\in H\}=[H:C_H(a)]$ 整除 $\lvert H\rvert$（$a$ 不必属于 $H$）；$[G:Z(G)]$ 有限时（$G$ 可以无限）$\lvert\operatorname{cl}(a)\rvert=[G:C_G(a)]$ 整除 $[G:Z(G)]$，从而 $\le[G:Z(G)]$；$[G:Z(G)]$ 有限且 $a\notin Z(G)$ 时，$\lvert\operatorname{cl}(a)\rvert\le[G:Z(G)]/p$，其中 $p$ 是 $[G:Z(G)]$ 的最小素因子。
  - *锚点*：$hah^{-1}=h'ah'^{-1}\iff h^{-1}h'\in C_H(a)$；$Z\le C_G(a)$ 与指数的乘法公式 $[G:Z]=[G:C_G(a)][C_G(a):Z]$（对任意群成立，[F-44](foundations.md#f-44)）；$a\in C_G(a)\setminus Z$ 使 $[C_G(a):Z]\ge p$。
  - *反例*：界可以取到：$S_3$（$(12)$ 的类长 $3=6/2$）；$D_4$、$Q_8$（非中心类长 $2=4/2$）。
  - *位置*：[卡片（hw05 ADD）](batches/hw05-diff.md#g-31)
- <a id="g-32"></a>**G-32 正规子群的轨道是块**：$G$ 传递地作用于 $X$，$N\trianglelefteq G$ ⇒ $g.(N.x)=N.(g.x)$，所有 $N$-轨道等长；$N$-轨道的个数为 $[G:NG_x]$，$[G:N]$ 有限时（$G$ 可以无限，[F-44](foundations.md#f-44)）它整除 $[G:N]$；$\lvert X\rvert=p$（素数）时 $N$ 要么平凡作用、要么传递（$G\le S_p$ 传递且 $N\neq\{e\}$ ⇒ $N$ 传递）。
  - *锚点*：$g.(n.x)=(gng^{-1}).(g.x)$，反方向用 $g^{-1}$；传递性给出任两条 $N$-轨道之间的双射；$\operatorname{Stab}_G(N.x)=NG_x$。
  - *反例*：删"正规"看 $S_3$ 作用于 $\{1,2,3\}$、$N=\langle(12)\rangle$；删"传递"看 $G=N=\langle(12)\rangle$。两者的 $N$-轨道都是 $\{1,2\},\{3\}$。
  - *位置*：[卡片（hw05 ADD）](batches/hw05-diff.md#g-32)
- <a id="g-33"></a>**G-33 忠实作用与最小置换次数**：作用的核 $=\bigcap_i\operatorname{core}_G(G_{x_i})$（$x_i$ 取遍轨道代表）。有限群 $G\hookrightarrow S_n\iff$ 存在子群 $H_1,\dots,H_r$（$r\ge1$），使 $\sum_i[G:H_i]\le n$ 且 $\bigcap_i\operatorname{core}_G(H_i)=\{e\}$。若有限群 $G$ 中有 $z\neq e$ 含于每个非平凡子群（即 $G$ 有唯一的极小子群），则 $G\hookrightarrow S_n\iff n\ge\lvert G\rvert$。例：$Q_8$ 不能嵌入 $S_7$；$\mathbb Z_{p^k}$ 不能嵌入 $S_n$（$n<p^k$）。
  - *锚点*：若所有稳定化子都非平凡，则 $z$ 固定一切点，作用不忠实；所以忠实作用必有一条正则轨道。
  - *反例*：删"$z$ 含于每个非平凡子群"看 $D_4\hookrightarrow S_4$、$\mathbb Z_6\hookrightarrow S_5$。
  - *位置*：[卡片（hw05 ADD）](batches/hw05-diff.md#g-33)
- <a id="g-34"></a>**G-34 Poincaré 指数不等式**：$H,K$ 是指数有限的子群（$G$ 为任意群）⇒ $[G:H\cap K]\le[G:H][G:K]$，等号 $\iff G=HK$；两个指数互素 ⇒ 取等号，且 $G=HK$（$G$ 可以无限，用指数的乘法公式 [F-44](foundations.md#f-44)）。推论：有限个指数有限的子群之交仍有有限指数。
  - *锚点*：$G$ 作用于 $G/H\times G/K$，$(H,K)$ 的稳定化子为 $H\cap K$；轨道是整个集合 $\iff G=HK$。有限群另证：$\lvert HK\rvert=\lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert\le\lvert G\rvert$（[G-08](#g-08)）。
  - *反例*：$S_3$ 中 $\langle(12)\rangle$ 与 $\langle(13)\rangle$：$6<9$，$HK\neq G$。
  - *位置*：[卡片（hw05 ADD）](batches/hw05-diff.md#g-34)

## [子群结构 / 有限性]
- <a id="g-37"></a>**G-37 子群个数与群的有限性**：$G$ 除 $\{e\}$ 与 $G$ 外没有子群 $\iff G=\{e\}$ 或 $G\cong\mathbb Z_p$（$p$ 为素数）；$G$ 只有有限个子群 $\iff G$ 有限；无限群不一定有无限阶元（全体复单位根 $\mu_\infty$）。
  - *锚点*：任取 $a\neq e$ 都生成 $G$；有无限阶元时 $\langle g^m\rangle$ 两两不同，否则 $G=\bigcup_x\langle x\rangle$ 是有限个有限集之并。
  - *反例*：$\mathbb Q/\mathbb Z$、$\bigoplus_{\mathbb N}\mathbb Z_2$ 也没有无限阶元；$\mathbb Z(p^\infty)$ 是无限群，但每个真子群都有限。
  - *位置*：[卡片（hw02 ADD）](batches/hw02-diff.md#g-37)

## [同态 / 商群 / 自同构]
- <a id="g-39"></a>**G-39 同态基本定理的两种用法**：同态 $\varphi:G\to H$ ⇒ $G/\ker\varphi\cong\varphi(G)$，所以证 $G/N\cong H$ 只需一个核恰为 $N$ 的满同态。因子定理：$N\trianglelefteq G$、$N\le\ker\varphi$ ⇒ 有唯一的同态 $\bar\varphi:G/N\to H$，$gN\mapsto\varphi(g)$；$\bar\varphi$ 单 $\iff N=\ker\varphi$；$N\not\le\ker\varphi$ 时不良定。常见商群：$\mathbb R/\mathbb Z\cong S^1$，$\mathbb C^*/S^1\cong\mathbb R_{>0}$，$\mathbb C^*/\mathbb R_{>0}\cong S^1$，$\mathbb R^*/\{\pm1\}\cong\mathbb R_{>0}$，$GL_n(\mathbb R)/SL_n(\mathbb R)\cong\mathbb R^*$，$S_n/A_n\cong\{\pm1\}$（$n\ge2$），$\mathbb C^*/\mu_n\cong\mathbb C^*$，$\mathbb Q/\mathbb Z\cong\mu_\infty$；$\mathbb R/\mathbb Z$ 的有限阶元恰为 $\mathbb Q/\mathbb Z$，对每个 $n\ge1$ 恰有一个 $n$ 阶子群。
  - *锚点*：验证同态、满射、核恰为 $N$ 三件事；从商群出发的映射良定 $\iff N$ 落在核里。
  - *反例*：$\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto k$ 不良定；$\mathbb C^*/\mu_n\cong\mathbb C^*$（无限群可以同构于自己的真商群）。
  - *位置*：[卡片（hw03 ADD）](batches/hw03-diff.md#g-39)
- <a id="g-40"></a>**G-40 内自同构群**：$f_a(x)=axa^{-1}$；$a\mapsto f_a$ 是 $G\to\operatorname{Inn}(G)$ 的满同态，核为 $Z(G)$，所以 $G/Z(G)\cong\operatorname{Inn}(G)$；$\sigma f_a\sigma^{-1}=f_{\sigma(a)}$，所以 $\operatorname{Inn}(G)\trianglelefteq\operatorname{Aut}(G)$。$\operatorname{Inn}(G)$ 循环 ⇒ $G$ 交换（从而 $\operatorname{Inn}(G)$ 平凡）；$\operatorname{Aut}(G)$ 循环 ⇒ $G$ 交换。例：$n\ge3$ 时 $\operatorname{Inn}(S_n)\cong S_n$；$\operatorname{Inn}(D_4)\cong\operatorname{Inn}(Q_8)\cong V_4$。
  - *锚点*：$f_af_b=f_{ab}$，$f_a=\mathrm{id}\iff a\in Z(G)$，再用 [G-04](#g-04)；即 [G-05](#g-05) 取 $H=G$。
  - *反例*：$\operatorname{Inn}\neq\operatorname{Aut}$ 看 $\mathbb Z_3$、$V_4$；$G/Z(G)$ 可以是不循环的交换群（$D_4/Z(D_4)\cong V_4$）。
  - *位置*：[卡片（hw03 ADD）](batches/hw03-diff.md#g-40)
- <a id="g-41"></a>**G-41 求全部同态**：$\operatorname{Hom}(\mathbb Z_m,G)\leftrightarrow\{x\in G:x^m=e\}$（$\varphi\mapsto\varphi(1)$），核为 $\mathbb Z_m$ 中由 $\operatorname{ord}x$ 生成的子群，像为 $\langle x\rangle$；$\operatorname{Hom}(\mathbb Z,G)\leftrightarrow G$。$\operatorname{Hom}(\mathbb Z_m,\mathbb Z_n)$ 恰有 $\gcd(m,n)$ 个（$k\mapsto kb$，$b\in\langle n/\gcd(m,n)\rangle$）；单同态存在 $\iff m\mid n$（共 $\varphi(m)$ 个），满同态存在 $\iff n\mid m$（共 $\varphi(n)$ 个）。$\operatorname{Aut}(\mathbb Z_n)\cong U(n)$，$\operatorname{Aut}(\mathbb Z)\cong\mathbb Z_2$。出发群不循环时，核是正规子群，像同构于商群：先列核，再配像。
  - *锚点*：$\mathbb Z_m=\mathbb Z/m\mathbb Z$，$1\mapsto x$ 良定 $\iff x^m=e$（[G-39](#g-39) 因子定理）；$\mathbb Z_n$ 中 $mx=0$ 的解有 $\gcd(m,n)$ 个（[G-24](#g-24)）。
  - *反例*：只配生成元的阶不够：$S_3\to\mathbb Z_6$，$r=(123)\mapsto2$、$s=(12)\mapsto3$ 违反 $srs^{-1}=r^{-1}$。
  - *（v0.8 补丁）环同态*：$\gcd(m,n)$ 个群同态 $k\mapsto kb$ 中，环同态恰为满足 $b^2=b$ 的那些（[G-55](#g-55)）：$\mathbb Z_{12}\to\mathbb Z_{18}$ 的 6 个群同态中只有 $b=0,9$ 是环同态。
  - *位置*：[卡片（hw03 ADD）](batches/hw03-diff.md#g-41) · [补丁（hw07）](batches/hw07-diff.md#patch-g-41)
- <a id="g-62"></a>**G-62 证同构与证不同构**：证同构：构造保持运算的双射，或给出双边逆（[G-59](#g-59)）；$\exp:(\mathbb R,+)\to(\mathbb R_{>0},\cdot)$ 是同构，逆为 $\ln$。同构不变量：基数；交换性；各阶元的个数（含阶无限）；"每个元素都是 $n$ 次幂"（加法记号："每个元素都能被 $n$ 整除"）。经典不同构：$(\mathbb Q,+)\not\cong(\mathbb Q_{>0},\cdot)$（$2$ 不是正有理数的平方）；$(\mathbb R,+)\not\cong(\mathbb R^*,\cdot)$（$-1$ 是 2 阶元）；$(\mathbb Q,+)\not\cong(\mathbb Z,+)$（$\operatorname{Hom}(\mathbb Q,\mathbb Z)=0$）。
  - *锚点*：加法的 $nx$ 对应乘法的 $x^n$，$0$ 对应 $1$；证不同构就找一个同构必保持而两边不同的性质。
  - *反例*：不变量只是必要条件：$(\mathbb Q,+)$ 与 $(\mathbb Q_{>0},\cdot)$ 都是可数交换群、都没有非单位元的有限阶元，仍不同构。
  - *位置*：[卡片（hw01 ADD）](batches/hw01-diff.md#g-62)

## [置换计算 / 生成元]
- <a id="g-42"></a>**G-42 置换的乘积、阶、逆、奇偶性与相邻对换分解**（乘积从右往左）：不交轮换分解中 $\operatorname{ord}\sigma$ 为各轮换长的 lcm，$\sigma^{-1}$ 为各轮换倒写；$\mathrm{sgn}\,\sigma=(-1)^{n-c(\sigma)}=(-1)^{\text{偶长轮换个数}}$（$c(\sigma)$ 计入 1-轮换）；$\sigma$ 是 $\operatorname{inv}\sigma$ 个相邻对换之积，这是最少个数，$\mathrm{sgn}\,\sigma=(-1)^{\operatorname{inv}\sigma}$；共轭用 [G-25](#g-25) 改名。
  - *锚点*：逐点追踪；不交轮换可交换，幂逐个作用；左乘 $s_k$ 只交换取值 $k$、$k+1$，逆序数恰好变化 1。
  - *反例*：不交才能用 lcm（$(12)(23)=(123)$）；乘法约定会改变结果（$(14)(234)$ 从右往左为 $(1423)$，从左往右为 $(1234)$）。
  - *位置*：[卡片（hw03 ADD）](batches/hw03-diff.md#g-42)
- <a id="g-43"></a>**G-43 $S_n$ 与 $A_n$ 的生成元集**：$S_n$（$n\ge2$）由全体对换、$\{(1\,i)\}$、$\{(i\ i{+}1)\}$、$\{(1\,2),(1\,2\cdots n)\}$ 中任一组生成；$\langle(a\,b),(1\,2\cdots n)\rangle=S_n\iff\gcd(b-a,n)=1$（$n=p$ 为素数时，任一对换与任一 $p$-轮换生成 $S_p$）；$A_n$（$n\ge3$）由 3-轮换生成，也由 $\{(1\,2\,i)\}$ 生成。
  - *锚点*：只需让生成的子群含一组已知的生成元；共轭搬运对换 $\pi(i\,j)\pi^{-1}=(\pi(i)\,\pi(j))$；不互素时模 $\gcd$ 的余数类是被保持的块。
  - *反例*：$\langle(1\,3),(1\,2\,3\,4)\rangle\cong D_4$（8 阶）；3-轮换生成不了 $S_n$（都是偶置换）。
  - *位置*：[卡片（hw03 ADD）](batches/hw03-diff.md#g-43)

## [环的构造 / 同构]
- <a id="g-50"></a>**G-50 交换群的自同态环**：交换群 $A$ 的 $\operatorname{End}(A)$（逐点加法，复合为乘法）是含幺环，$A\neq\{0\}$ 时单位群为 $\operatorname{Aut}(A)$（$A=\{0\}$ 时是零环，不讨论单位）；$f\mapsto f(1)$ 给出环同构 $\operatorname{End}(\mathbb Z)\cong\mathbb Z$、$\operatorname{End}(\mathbb Z_n)\cong\mathbb Z_n$（所以 $\operatorname{Aut}(\mathbb Z)=\{\pm\mathrm{id}\}$，$n\ge2$ 时 $\operatorname{Aut}(\mathbb Z_n)\cong U(n)$）；$f\mapsto$ 以 $f(e_1),\dots,f(e_r)$ 为各列的矩阵给出 $\operatorname{End}(\mathbb Z^r)\cong M_r(\mathbb Z)$（$r\ge1$；$r\ge2$ 时不交换；单位的行列式为 $\pm1$）。
  - *锚点*：自同态就是"乘以 $f(1)$"，$f(g(1))=g(1)f(1)$ 把复合变成乘法。
  - *反例*：$A$ 不交换时逐点运算不封闭（$S_3$ 上 $x\mapsto x^2$ 不是同态）；$\operatorname{End}(\mathbb Z^2)\cong M_2(\mathbb Z)$ 不交换。
  - *（v0.9 补丁）可除群 $\mathbb Q$*：$(\mathbb Q,+)$ 的自同态恰为 $x\mapsto cx$（$c=f(1)$），$\operatorname{End}(\mathbb Q,+)\cong\mathbb Q$，$\operatorname{Aut}(\mathbb Q,+)\cong\mathbb Q^\times$，$\operatorname{Hom}(\mathbb Q,\mathbb Z)=0$。锚点：$q\,f(\frac pq)=p\,f(1)$，再在目标群中除以 $q$（目标为 $\mathbb Z$ 时不能除，只得 $f=0$）；群自同构不要求 $f(1)=1$。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-50) · [补丁（hw01）](batches/hw01-diff.md#patch-g-50)
- <a id="g-51"></a>**G-51 子环判别、搬运原理与矩阵实现**：环的非空子集对减法、乘法封闭 ⇒ 是子环；$(R,+)$ 是交换群且 $R$ 上另有乘法，$\phi:R\to S$（$S$ 为环）是保持加法与乘法的单射 ⇒ $R$ 是环且 $R\cong\phi(R)$。$a+bi\mapsto\begin{pmatrix}a&b\\-b&a\end{pmatrix}$ 是环同构 $\mathbb C\cong\Big\{\begin{pmatrix}a&b\\-b&a\end{pmatrix}:a,b\in\mathbb R\Big\}$（$\lvert z\rvert^2=\det$）；$\mathbb H\cong\Big\{\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}:z,w\in\mathbb C\Big\}$。
  - *锚点*：同构 = 双射 + 保加法 + 保乘法；$M(a,b)M(c,d)=M(ac-bd,ad+bc)$。
  - *反例*：$\Big\{\begin{pmatrix}a&b\\b&a\end{pmatrix}\Big\}\cong\mathbb R\times\mathbb R$ 有零因子；$a+bi\mapsto M(b,a)$ 保加法、是双射，但不保乘法；$2\mathbb Z$ 是不含幺的子环。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-51)
- <a id="g-52"></a>**G-52 四元数除环 $\mathbb H$**：$i^2=j^2=k^2=-1$，$ij=k=-ji$，$jk=i=-kj$，$ki=j=-ik$；乘法是乘法表的实双线性延拓，$\pm1,\pm i,\pm j,\pm k$ 构成 $Q_8$，所以满足结合律，$\mathbb H$ 是非交换的含幺环；$a\bar a=\bar aa=N(a)=\sum_sa_s^2$，$\overline{ab}=\bar b\bar a$，$N(ab)=N(a)N(b)$（Euler 四平方恒等式），$a\neq0\Rightarrow a^{-1}=\bar a/N(a)$，所以 $\mathbb H$ 是非交换的除环；$\mathbb H\hookrightarrow M_2(\mathbb C)$，$N=\det$；$x^2=-1$ 的解恰为 $b_1i+b_2j+b_3k$（$b_1^2+b_2^2+b_3^2=1$），有无穷多个。
  - *锚点*：结合律 = "$Q_8$ + 双线性"（或矩阵实现）；逆元 $\bar a/N(a)$；不交换看 $ij=k\neq-k=ji$。
  - *反例*：Lipschitz 整四元数没有零因子，但不是除环；$(i+j)^2\neq i^2+2ij+j^2$；$x^2+1$ 有无穷多个根。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-52)

## [理想 / 单环]
- <a id="g-53"></a>**G-53 理想的交、并、升链之并、和与积**：非空一族理想之交是理想；$I\cup J$ 是理想 $\iff I\subseteq J$ 或 $J\subseteq I$；理想升链之并是理想；$I+J$ 是含 $I\cup J$ 的最小理想，$IJ$（有限和 $\sum x_ky_k$）是理想且 $IJ\subseteq I\cap J$；$R$ 交换含幺且 $I+J=R$ ⇒ $IJ=I\cap J$；$\mathbb Z$ 中（$m,n\ge1$）$(m)+(n)=(\gcd(m,n))$，$(m)\cap(n)=(\operatorname{lcm}(m,n))$，$(m)(n)=(mn)$。
  - *锚点*：理想判别法逐条验证；并取 $x\in I\setminus J$、$y\in J\setminus I$ 看 $x+y$（[G-30](#g-30) 补丁）；$1=x_0+y_0$ 给出 $z=x_0z+zy_0$。
  - *反例*：$2\mathbb Z\cup3\mathbb Z$ 不是理想；$(2)(2)=(4)\neq(2)=(2)\cap(2)$；$I+J=R$ 只是充分条件（$\mathbb Z_6$ 中 $(3)(3)=(3)=(3)\cap(3)$，而 $(3)+(3)\neq\mathbb Z_6$）；只取乘积 $xy$ 对加法不封闭（$\mathbb Z[x]$ 中 $I=(2,x)$，$4+x^2$ 不是 $I$ 中两元之积）。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-53)
- <a id="g-54"></a>**G-54 单环判别**：除环是单环；交换含幺环（$1\neq0$）是域 $\iff$ 理想只有 $\{0\}$ 与 $R$；含幺环（$1\neq0$）是除环 $\iff$ 左理想只有 $\{0\}$ 与 $R$。$R$ 含幺时 $E_{pi}AE_{jq}=a_{ij}E_{pq}$，$M_n(R)$ 的理想恰为 $M_n(I)$（$I$ 取遍 $R$ 的理想，保序双射）；所以除环 $D$ 上 $M_n(D)$ 是单环（$n\ge2$ 时不是除环），$M_n(\mathbb Z)$ 的理想为 $M_n(m\mathbb Z)$（$m\ge0$）。
  - *锚点*：用矩阵单位把一个非零元素搬到任意位置，乘 $a_{ij}^{-1}$，求和得 $I_n$。
  - *反例*：$M_2(\mathbb R)$ 是单环但不是除环，且有非平凡左理想；$M_n(\mathbb Z)$ 不是单环；删"$R$ 含幺"看零乘法环 $R$（加法群 $\mathbb Z_2$）：$M_2(R)$ 的乘法恒为零，任意加法子群都是理想，不都形如 $M_2(I)$。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-54)

## [环同态 / 理想对应]
- <a id="g-55"></a>**G-55 求全部环同态（$f(1)$ 幂等）**：$R$ 含幺 ⇒ $f(1)$ 是幂等元，$f(a)=f(1)f(a)=f(a)f(1)$；满同态保幺；目标为整环时非零环同态都保幺。环同态 $\mathbb Z\to S$ 与 $S$ 的幂等元一一对应；环同态 $\mathbb Z_m\to\mathbb Z_n$ 恰为 $k\mapsto ke$（$e^2=e$，$me=0$），核由 $n/\gcd(n,e)$ 生成，保幺的环同态存在 $\iff n\mid m$；$n\ge2$ 恰有 $r$ 个不同素因子时 $\mathbb Z_n$ 有 $2^r$ 个幂等元。例：$\mathbb Z_{12}\to\mathbb Z_{18}$ 只有 $0$ 与 $k\mapsto9k$（核 $\langle2\rangle$）。
  - *锚点*：出发环为 $\mathbb Z$、$\mathbb Z_m$ 时，先按群同态写出 $k\mapsto kb$（[G-41](#g-41)），再要求 $b^2=b$，环同态由 $f(1)$ 决定；出发环另有生成元（如 $\mathbb Z[i]$）时还要定出它们的像并验证生成关系（$\mathbb Z[i]\to\mathbb Z_5$ 有两个 $f(1)=1$ 的环同态 $a+bi\mapsto a+2b$、$a+3b$）。
  - *反例*：$\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto3k$ 是群同态而非环同态；$\mathbb Z\to\mathbb Z\times\mathbb Z$，$k\mapsto(k,0)$ 是不保幺的非零环同态。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-55)
- <a id="g-56"></a>**G-56 满同态下的理想对应**：$f:R\to S$ 为环的满同态时，$J\mapsto f(J)$ 是"含 $\ker f$ 的理想"到"$S$ 的理想"的保序双射（逆为 $f^{-1}$）；$R,S$ 交换含幺时主理想的像是主理想（单向：即使 $J\supseteq\ker f$，逆命题也不成立），且对 $J\supseteq\ker f$（双向）：$J$ 素 $\iff f(J)$ 素，$J$ 极大 $\iff f(J)$ 极大。$R$ 交换含幺时 $R/I$ 是整环 $\iff I$ 素，$R/I$ 是域 $\iff I$ 极大（所以极大 ⇒ 素）。$\mathbb Z$ 的素理想为 $(0)$、$(p)$，极大理想为 $(p)$；$\mathbb Z_n$ 的素理想 = 极大理想 = $\langle p\rangle$（$p$ 为 $n$ 的素因子）。
  - *锚点*：$J\supseteq\ker f\Rightarrow f^{-1}(f(J))=J$，再用满射提升元素；商环判别是对 $\pi:R\to R/I$ 看 $\{0\}$。
  - *反例*：$\varepsilon:\mathbb Z[x]\to\mathbb Z$（$p\mapsto p(0)$）下 $(2,x)$ 不是主理想而像 $(2)$ 是；删"$J\supseteq\ker f$"看 $\mathbb Z\to\mathbb Z_6$ 与 $5\mathbb Z$、$(0)$；删"满"看 $\mathbb Z\hookrightarrow\mathbb Q$；$(x)\subseteq\mathbb Z[x]$ 素而不极大；商环判别删"含幺"看零乘法环 $R$（加法群 $\mathbb Z_2$）：$\{0\}$ 极大而不素，$R/\{0\}$ 不是域。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-56)

## [有限生成理想 / 满自同态]
- <a id="g-68"></a>**G-68 理想有限生成 ⇔ 理想升链稳定**：$R$ 为任意环（不要求交换、含幺），$(S)$ 为含 $S$ 的最小理想。理想升链 $I_1\subseteq I_2\subseteq\cdots$ 之并若有限生成，则等于某个 $I_N$；$R$ 的理想都有限生成 $\iff$ $R$ 的理想升链都在有限步后稳定（"⇐"用选择公理）。$\mathbb Z$ 与域 $K$ 上的 $K[x]$ 的理想都是主理想（带余除法），域、有限环的理想都有限生成。
  - *锚点*：链之并是理想；有限个生成元各在链的某一项，取下标最大的那一项，它包含全部生成元，从而包含整个并集。
  - *反例*：$F^{\mathbb N}$（$F$ 为域，逐分量运算）中有限支撑序列组成的理想不是有限生成的；$\mathbb Q[x_1,x_2,\dots]$ 中 $(x_1)\subsetneq(x_1,x_2)\subsetneq\cdots$ 不稳定（只举不证）；两个理想之并一般不是理想（$2\mathbb Z\cup3\mathbb Z$），升链之并才是。
  - *位置*：[卡片（hw07r ADD）](batches/hw07r-diff.md#g-68)
- <a id="g-69"></a>**G-69 理想都有限生成的环，其满自同态是同构**：$R$ 为任意环（不要求交换、含幺），$f:R\to R$ 是满的环同态，则 $\ker f\subseteq\ker f^2\subseteq\cdots$，若某个 $\ker f^N=\ker f^{N+1}$，则 $f$ 单。所以 $R$ 的理想都有限生成时，$R$ 到自身的满的环同态都是环同构（第十四届全国大学生数学竞赛决赛题）。只能"满 ⇒ 单"：$K[x]$（$K$ 为域）的理想都有限生成，而 $f(x)\mapsto f(x^2)$ 单而不满。
  - *锚点*：核链在第 $N$ 步停住；$a\in\ker f$ 用 $f^N$ 满写成 $f^N(b)$，则 $f^{N+1}(b)=0$，$b\in\ker f^{N+1}=\ker f^N$，$a=0$。
  - *反例*：删"理想都有限生成"看 $F^{\mathbb N}$ 上的左移 $\sigma$（满而不单，$\ker\sigma^n$ 严格递增）；单 ⇏ 满看 $K[x]$ 上 $f(x)\mapsto f(x^2)$。
  - *位置*：[卡片（hw07r ADD）](batches/hw07r-diff.md#g-69)

## [零因子 / 单位 / 有限环]
- <a id="g-57"></a>**G-57 $\mathbb Z_n$ 的元素与理想**（$n\ge2$）：$a$ 是单位 $\iff\gcd(a,n)=1$（$\varphi(n)$ 个）；非零的 $a$ 是零因子 $\iff\gcd(a,n)>1$（$n-1-\varphi(n)$ 个）；$a$ 幂零 $\iff n$ 的每个素因子整除 $a$（$n/\operatorname{rad}(n)$ 个）；理想 = 加法子群 = $\langle d\rangle$（$d\mid n$，共 $\tau(n)$ 个，$\lvert\langle d\rangle\rvert=n/d$）；素理想 = 极大理想 = $\langle p\rangle$（$p$ 为 $n$ 的素因子）；$\mathbb Z_n$ 是整环 $\iff$ 是域 $\iff n$ 是素数。例：$\mathbb Z_{36}$ 有 12 个单位、23 个零因子、6 个幂零元、9 个理想，素（极大）理想为 $\langle2\rangle,\langle3\rangle$。
  - *锚点*：一切看 $g=\gcd(a,n)$：$g=1$ 用 Bézout 求逆，$g>1$ 时 $a\cdot\frac ng=0$。
  - *反例*：$\mathbb Z_6$ 中 $2$ 是零因子但不幂零，$3,4$ 是非平凡幂等元；0 算不算零因子取决于约定（本库不算，$\mathbb Z_{36}$ 计入 0 时为 24 个）。
  - *（v0.9 补丁）*：乘法良定（$ab-a'b'=(a-a')b+a'(b-b')$）；扩展 Euclid 求逆（模 26：$[11]^{-1}=[19]$）；$d=\gcd(a,n)$ 时 $[a]x=[b]$ 有解 $\iff d\mid b$，有解时恰有 $d$ 个解；$U(\mathbb Z_n)$ 是交换群（[G-61](#g-61)）。幺半群语境下 $U(\mathbb Z_1)=\{[0]\}$、$\varphi(1)=1$；环论语境下 $\mathbb Z_1$ 是零环，不谈单位（C.11、C.12）。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-57) · [补丁（hw01）](batches/hw01-diff.md#patch-g-57)
- <a id="g-58"></a>**G-58 有限交换含幺环**（$1\neq0$）：非零元恰为单位与零因子之一；有限整环是域（$\mathbb Z_p$ 是域）；素理想都是极大理想。
  - *锚点*：$x\mapsto ax$ 单 ⇒ 满 ⇒ $ab=1$；不单 ⇒ $a(x-y)=0$。
  - *反例*：删"有限"看 $\mathbb Z$（$2$ 既不是单位也不是零因子；整环而非域）与 $(x)\subseteq\mathbb Z[x]$（素而不极大）。
  - *位置*：[卡片（hw07 ADD）](batches/hw07-diff.md#g-58)

- <a id="g-70"></a>**G-70 整环何时是域；有限维无零因子环是除环**：$R$ 是整环，$F\subseteq R$ 是子环且是域 ⇒ $1_F=1_R$；若 $\dim_FR<\infty$，则 $R$ 是域。$D$ 是含幺环，$1\neq0$，没有零因子，$F\subseteq D$ 是子环且是域，$D$ 是有限维左 $F$-线性空间 ⇒ $D$ 是除环（如 $\mathbb H$）。只有有限个理想的整环是域（特别地，有限整环是域）。推论：$E/F$ 是有限扩张，$R$ 是 $E$ 的子环且 $F\subseteq R$ ⇒ $R$ 是域。
  - *锚点*：消去律 ⇒ $x\mapsto ax$（非交换时用 $x\mapsto xa$）单 ⇒（有限维）满 ⇒ $ab=1$（**[G-60](#g-60)**）；理想有限 ⇒ $(a^m)=(a^n)$（$m<n$）⇒ $a^m=a^nr$ ⇒ 消去 $a^m$ 得 $1=a\cdot a^{n-m-1}r$。
  - *反例*：删"有限维"看 $\mathbb Q[x]$（$\mathbb Q\subseteq\mathbb Q[x]\subseteq\mathbb Q(x)$）；删"无零因子"看 $F\times F$、$M_2(\mathbb R)$；"有限个理想"一条删"整环"看 $\mathbb Z_4$，删"有限个"看 $\mathbb Z$。
  - *位置*：[卡片（hw07r ADD）](batches/hw07r-diff.md#g-70)

## [域扩张次数 / 塔定律]
- <a id="g-44"></a>**G-44 塔定律的整除推论**：$F/K$ 是有限扩张，$E$ 是中间域 ⇒ $[E:K]$ 与 $[F:E]$ 都整除 $[F:K]$；特别地，每个 $u\in F$ 都代数，且 $[K(u):K]\mid[F:K]$。$[F:K]=p$ 为素数 ⇒ 中间域只有 $K$ 与 $F$，每个 $u\in F\setminus K$ 都满足 $F=K(u)$。$\alpha,\beta$ 在 $K$ 上代数，$[K(\alpha):K]=m$，$[K(\beta):K]=n$ ⇒ $[K(\alpha,\beta):K]\le mn$ 且被 $\operatorname{lcm}(m,n)$ 整除；$\gcd(m,n)=1$ ⇒ $[K(\alpha,\beta):K]=mn$。$F/K$ 有限，$f\in K[x]$ 不可约，$\deg f=d>1$，$\gcd(d,[F:K])=1$ ⇒ $f$ 在 $F$ 中无根。$u$ 在 $K$ 上代数且 $[K(u):K]$ 为奇数 ⇒ $K(u)=K(u^2)$。
  - *锚点*：塔定律 $[F:K]=[F:E][E:K]$；整除给下界、生成元给上界；证 $E=F$ 只需 $[F:E]=1$。
  - *反例*：$\mathbb Q(\sqrt2,\sqrt8)=\mathbb Q(\sqrt2)$（次数不互素时未必取到 $mn$；也可能取到，如 $\mathbb Q(\sqrt2,\sqrt3)$ 的次数为 $4=2\cdot2$）；$\mathbb Q(\sqrt2)\subsetneq\mathbb Q(\sqrt2,\sqrt3)$（4 次扩张有真中间域）；$\mathbb Q\big((\sqrt2)^2\big)=\mathbb Q\neq\mathbb Q(\sqrt2)$（偶数次时 $K(u)=K(u^2)$ 未必成立；也可能成立，如 $u=1+\sqrt2$，$u=(u^2-1)/2$）。
  - *位置*：[卡片（hw08 ADD）](batches/hw08-diff.md#g-44)

## [单扩张 / 生成元]
- <a id="g-45"></a>**G-45 生成元的操作**：$F=K(S)$，$E$ 是中间域 ⇒ $F=E(S)$（单扩张对中间域仍是单扩张，生成元不变）；$K(\alpha,\beta)=K(\alpha)(\beta)$；$u$ 在 $K$ 上代数，极小多项式 $p$ 的次数为 $n$ ⇒ $K(u)=K[u]$，元素唯一写成 $\sum_{i<n}c_iu^i$，$f(u)\neq0$ 时 $f(u)^{-1}=a(u)$（$af+bp=1$）；$\theta\in K(\alpha,\beta)$ 且（$\alpha,\beta\in K(\theta)$，或 $[K(\theta):K]=[K(\alpha,\beta):K]<\infty$）⇒ $K(\theta)=K(\alpha,\beta)$。例：$\mathbb Q(\sqrt2+\sqrt3)=\mathbb Q(\sqrt2,\sqrt3)$，$\mathbb Q(\sqrt[3]2-i)=\mathbb Q(\sqrt[3]2,i)$，$\mathbb Q(\sqrt[3]2+\sqrt3)=\mathbb Q(\sqrt[3]2,\sqrt3)$。
  - *锚点*：$K(S)$ 是含 $K\cup S$ 的最小子域，证包含只需检查生成元；代数元生成的域等于多项式环，求逆用 Bézout 或凑因式。
  - *反例*：$\sqrt2\sqrt3=\sqrt6$ 不是 $\mathbb Q(\sqrt2,\sqrt3)$ 的本原元；$u$ 超越时 $K[u]\subsetneq K(u)$。
  - *位置*：[卡片（hw08 ADD）](batches/hw08-diff.md#g-45)

## [极小多项式 / 不可约性]
- <a id="g-46"></a>**G-46 求极小多项式**：$u$ 在 $K$ 上代数，$f\in K[x]$ 首一且 $f(u)=0$ ⇒（$f$ 是 $u$ 的极小多项式 $\iff$ $f$ 在 $K$ 上不可约 $\iff$ $\deg f=[K(u):K]$）。路线一证不可约：Eisenstein（可先代换 $x\mapsto x+c$）、次数为 2、3 时看有无根、$g(x^2)$ 型用 [G-47](#g-47)；路线二证次数相等：先证 $K(u)$ 等于已知次数的域。例（基域 $\mathbb Q$）：$\sqrt2+\sqrt3$：$x^4-10x^2+1$；$\sqrt[3]2-i$：$x^6+3x^4-4x^3+3x^2+12x+5$；$\sqrt[3]2+\sqrt3$：$x^6-9x^4-4x^3+27x^2-36x-23$；$e^{2\pi i/p}$（$p$ 素数）：$x^{p-1}+\dots+x+1$；$e^{\pi i/4}$：$x^4+1$。
  - *锚点*：零化多项式 +（不可约 或 次数相等）= 极小多项式；消根号时把一个根号孤立出来再乘方。
  - *反例*：$\sqrt2+\sqrt8$ 的零化多项式 $x^4-20x^2+36$ 可约；$x^4+1$ 在 $\mathbb Q(\sqrt2)$ 上可约（极小多项式依赖基域）。
  - *位置*：[卡片（hw08 ADD）](batches/hw08-diff.md#g-46)
- <a id="g-47"></a>**G-47 $g(x^2)$ 的不可约判别**：$K$ 中 $1+1\neq0$，$\theta$ 在 $K$ 上的极小多项式为 $g$，$\deg g=n$，$\alpha^2=\theta$ ⇒ $[K(\alpha):K]\in\{n,2n\}$，等于 $2n$ $\iff$ $\alpha\notin K(\theta)$ $\iff$ $g(x^2)$ 在 $K$ 上不可约（此时它是 $\alpha$ 的极小多项式）。若 $\theta\neq0$ 且 $[K(\alpha):K]=n$，则 $g(x^2)=(-1)^nm(x)m(-x)$（$m$ 为 $\alpha$ 的极小多项式），从而 $(-1)^ng(0)=m(0)^2$；所以 $(-1)^ng(0)$ 不是 $K$ 中的平方时 $g(x^2)$ 不可约。例：$\sqrt{\sqrt[3]2-i}$ 的极小多项式为 $x^{12}+3x^8-4x^6+3x^4+12x^2+5$（$(-1)^6g(0)=5$）。
  - *锚点*：次数为 $n$ 时（$\theta\neq0$，$1+1\neq0$；$\theta=\alpha=0$、$g=x$ 时 $m(x)=x=(-1)^1m(-x)$，两者相同），$\alpha$、$-\alpha$ 的极小多项式 $m(x)$、$(-1)^nm(-x)$ 不同，乘积恰为 $g(x^2)$，比较常数项。另证：$(-1)^ng(0)=\det M_\theta$，$\alpha\in K(\theta)$ 时它等于 $(\det M_\alpha)^2$。
  - *反例*：$x^4+1$（$(-1)^2g(0)=1$ 是平方，仍不可约）与 $x^4+4$（可约）：判别法只是充分条件；$x^2-4$：符号 $(-1)^n$ 不能丢。
  - *位置*：[卡片（hw08 ADD）](batches/hw08-diff.md#g-47)

## [代数元与超越元]
- <a id="g-48"></a>**G-48 单超越扩张的中间域**：$F=K(u)$，$u$ 在 $K$ 上超越，$v=f(u)/g(u)\in F\setminus K$（$g\neq0$）⇒ $u$ 是非零多项式 $f(t)-vg(t)\in K(v)[t]$ 的根，$[K(u):K(v)]\le\max(\deg f,\deg g)$；$v$ 在 $K$ 上超越；$K\subsetneq K(v)\subseteq K(u)$。对 $n\ge1$，$[K(u):K(u^n)]=n$，$t^n-u^n$ 是 $u$ 在 $K(u^n)$ 上的极小多项式；$K(u)/K$ 有无穷多个中间域。
  - *锚点*：系数 $a_k-vb_k$ 全为零会迫使 $v\in K$；$v$ 若代数，塔定律推出 $u$ 代数；$K(u^n)$ 上的线性无关：通分后按指数模 $n$ 的余数分开。
  - *反例*：$u=u^2/u$（上界不能写成等号）；$v=u+1$ 时 $K(v)=K(u)$；$u=\sqrt2$ 代数时 $v=\sqrt2+1$ 也代数。
  - *位置*：[卡片（hw08 ADD）](batches/hw08-diff.md#g-48)
- <a id="g-49"></a>**G-49 代数元的封闭性与超越元的构造**：$\alpha,\beta\in F$ 在 $K$ 上代数 ⇒ $\alpha\pm\beta$、$\alpha\beta$、$\alpha/\beta$（$\beta\neq0$）代数，$F$ 中的代数元全体是含 $K$ 的子域；$u$ 超越、$\alpha$ 代数 ⇒ $u+\alpha$ 超越，$\alpha\neq0$ 时 $u\alpha$ 超越；$u$ 超越 ⇒ $K(u)\setminus K$ 中的元素都超越。由 Lindemann 定理，$\pi+n$（$n\in\mathbb Z$）、$\pi^n$（$n\ge1$）、$\pi+\sqrt n$（$n\ge1$）是无穷多个超越实数（每一族内两两不同）。
  - *锚点*：代数 $\iff$ 生成有限扩张；$K(\alpha,\beta)$ 有限，其中的元素都代数；若 $u+\alpha$ 代数，则 $u=(u+\alpha)-\alpha$ 代数。
  - *反例*：$\pi+(1-\pi)=1$（两个超越数之和可以是代数数）。
  - *位置*：[卡片（hw08 ADD）](batches/hw08-diff.md#g-49)

## <a id="pool"></a>[常驻反例池（已登记）]
- $S_3$（最小非交换群；$pq$ 阶在 $p \mid q-1$ 时不循环；$\langle(12)\rangle$ 不正规时 [G-20](#g-20)、[G-21](#g-21) 失效；*（v0.3 补丁）* 自然作用的三个稳定化子共轭但互不相同（[G-28](#g-28)），单个元素的不动点数未必等于轨道数（对换的 1 个不动点恰好等于轨道数，$e$ 与 3-轮换不等），平均值一定等于轨道数（[G-29](#g-29)）；*（v0.4 补丁）* $\langle(12)\rangle$ 与 $\langle(13)\rangle$ 使 Poincaré 不等式取严格不等号（[G-34](#g-34)），$N=\langle(12)\rangle$ 不正规时 $N$-轨道不等长（[G-32](#g-32)）；*（v0.5 补丁）* $\langle(12)\rangle\langle(13)\rangle$ 不是子群（[G-38](#g-38)）；$C_{S_3}(\langle(12)\rangle)$ 不正规，$A_3$ 正规而不在中心（[G-05](#g-05)）；三个 2 阶子群彼此共轭但都不正规（[G-03](#g-03)）；$(13)^3\notin\langle(12)\rangle$（[G-20](#g-20)）；$a=(12)$、$b=(23)$、$c=(123)$ 时 $abc=(132)$ 而 $acb=e$（[G-35](#g-35)）；*（v0.6 补丁）* $S_3\to\mathbb Z_6$ 只有 2 个同态，$r\mapsto2$、$s\mapsto3$ 不是同态（[G-41](#g-41)）；*（v0.10 补丁）* 元素阶的最大值为 3 而 $2\nmid3$（[G-67](#g-67) 需要交换）；非交换而对 6 的每个正因子都有子群（[G-66](#g-66) 的"交换"只是充分条件））
- $A_4$（$12$ 阶无 $6$ 阶子群，拉格朗日逆命题反例；$n_3=4$；无指数 2 子群（[G-17](#g-17)）；$N=V_4$、$P=\langle(12)(34)\rangle$ 时 Frattini 失效（[G-21](#g-21)）；*（v0.3 补丁）* 类长 $1,3,4,4$，3-轮换分裂成 $(123)$、$(132)$ 两类（[G-26](#g-26)）；没有 6 阶子群由 [G-27](#g-27) 证明；$V_4$ 是指数 3 的正规子群，$(12)(34)$ 的类在 $V_4$ 中分成 3 类（[G-26](#g-26) 删"指数 2"）；*（v0.6 补丁）* 3 个 2 阶元生成 $V_4$，$A_4$ 非单（[G-27](#g-27)）；*（v0.10 补丁）* 有限交换群满足 Lagrange 逆命题，$A_4$ 说明 [G-66](#g-66) 的"交换"不能删）
- $D_4$（$8$ 阶非交换 $2$-群；正规性不传递；$\langle s\rangle$ 非 Sylow，自正规化失效（[G-22](#g-22)））；$N=\langle r^2,s\rangle$、$P=\langle s\rangle$ 时 Frattini 失效（[G-21](#g-21)）；$p=q=2$ 时说明 [G-11](#g-11) 的 $p^2q$ 型必须要求 $p\neq q$；*（v0.4 补丁）* $D_4\hookrightarrow S_4$，说明 [G-33](#g-33) 的唯一极小子群条件不能删；交换概率 $5/8$（[G-29](#g-29)）；*（v0.6 补丁）* $D_4/Z(D_4)\cong V_4$（[G-40](#g-40)）；$\langle(13),(1234)\rangle\cong D_4$（[G-43](#g-43)））
- $Q_8$（所有子群正规但非交换；非平凡子群全交于中心；*（v0.4 补丁）* 忠实置换作用至少需要 8 个点（[G-33](#g-33)）；类长 $1,1,2,2,2$，交换概率 $5/8$（[G-29](#g-29)）；*（v0.5 补丁）* 只有一个 2 阶子群却不循环（[G-12](#g-12)）；*（v0.10 补丁）* 对每个素数 $p$ 至多一个 $p$ 阶子群而不循环，说明 [G-67](#g-67) 的"交换"不能删；$Q_8\le\mathbb H^*$ 是除环乘法群中不循环的有限子群（[G-67](#g-67)））
- $V_4$（互素条件失效时乘积阶反例；非循环交换群最小例；*（v0.3 补丁）* 作用于 $V_4/\langle a\rangle\sqcup V_4/\langle b\rangle$ 时轨道等长而稳定化子不共轭（[G-28](#g-28)）；*（v0.5 补丁）* 3 个 2 阶子群，循环群"每个阶恰一个子群"失效（[G-36](#g-36)）；是三个真子群之并（[G-30](#g-30)）；*（v0.10 补丁）* 交换群的 $d$ 阶子群存在但可以不唯一（[G-66](#g-66)））
- $A_5$（$n_5=6$ 且 $60\mid6!$：[G-02](#g-02) 的 Sylow 版失效时的单群；*（v0.3 补丁）* 类长 $1,15,20,12,12$，由 [G-27](#g-27) 证明是单群；3-轮换型 $(3,1,1)$ 不分裂（[G-26](#g-26)）；*（v0.4 补丁）* $A_4\le A_5$ 指数为 5，$60\mid5!$，核平凡（[G-02](#g-02) 删 $\lvert G\rvert\nmid n!$）；没有指数 2、3、4 的子群（[G-02](#g-02)））
- $D_9$（18 阶，$n_2=9$）、$D_{10}$（20 阶，$n_2=5$）：$p^2q$ 型两个算术条件各自不可删（[G-11](#g-11)）
- $\mathbb Z_3\times\mathbb Z_3\times\mathbb Z_5$（45 阶：$p^2q$ 型只能推出交换）
- $\mathbb Z_2\times\mathbb Z_4$（同构子群的商不同构，[G-08](#g-08)）
- $\mathbb Z_{15}\rtimes_4\mathbb Z_2\cong\mathbb Z_3\times D_5$（30 阶：$k^2\equiv1\pmod n$ 有 $\pm1$ 以外的根，[G-23](#g-23)）
- $\bigoplus_{\mathbb N}\mathbb Z_p$（每个非单位元的阶都是 $p$ 的无限群，[G-19](#g-19)；$S(p)=S(p^2)=\aleph_0$，[G-24](#g-24) 的差分在无限群中失效）
- *（v0.3 补丁）* $S_4$（类长 $1,6,3,8,6$；正规子群恰为 $\{e\},V_4,A_4,S_4$，[G-25](#g-25)、[G-27](#g-27)；*（v0.6 补丁）* 全部 2 阶元生成 $S_4$ 本身（[G-27](#g-27)）；$S_4/V_4\cong S_3$（[G-39](#g-39)））
- *（v0.3 补丁）* $S_5$（$e$、$(2,2,1)$ 型、5-轮换三类之并有 40 个元素，不是子群，[G-27](#g-27)）
- *（v0.3 补丁）* $D_n$（$n\ge3$）的类结构：$n$ 奇时为 $\{e\}$、$\{r^{\pm i}\}$、全部反射，$Z=\{e\}$；$n$ 偶时为 $\{e\}$、$\{r^{n/2}\}$、$\{r^{\pm i}\}$、$\{r^{2k}s\}$、$\{r^{2k+1}s\}$，$Z=\{e,r^{n/2}\}$（证明见 [hw04 (S5)](batches/hw04-stepwise.md#p-s5)）
- *（v0.3 补丁）* $GL_2(\mathbb C)\supset B$（上三角矩阵子群，指数无限，其共轭覆盖全群，[G-30](#g-30)）
- *（v0.3 补丁）* $\mathbb Q$（加法群，没有极大子群，也不循环，[G-30](#g-30)）
- *（v0.4 补丁）* $\mathbb Z_6\hookrightarrow S_5$（$g\mapsto(12)(345)$：忠实作用的每条轨道单独都不忠实，[G-33](#g-33)）
- *（v0.4 补丁）* $\mathbb Z_2$（交换单群，$\lambda(\mathbb Z_2)\not\le A_2$，[G-02](#g-02) 的 $A_n$ 加强需要"非交换"；[G-17](#g-17) 补丁）
- *（v0.4 补丁）* $\mathbb Z\supset2\mathbb Z$（非单的无限群可以有指数有限的真子群，[G-02](#g-02)）
- *（v0.5 补丁）* $D_\infty$（两个 2 阶元之积为无限阶元，[G-35](#g-35)）
- *（v0.5 补丁）* $\mu_\infty$、$\mathbb Q/\mathbb Z$（没有无限阶元的无限群）；$\mathbb Z(p^\infty)$（无限群，每个真子群都有限）（[G-37](#g-37)）
- *（v0.5 补丁）* $\mathbb Z_4$（$\mathbb Z_4\to\mathbb Z_2$ 使元素的阶变小，[G-35](#g-35)；生成元不能写成两个交换的 2 阶元之积，[G-09](#g-09)）
- *（v0.6 补丁）* $\mathbb Z_3$、$V_4$（内自同构平凡而自同构群不平凡，$\operatorname{Inn}\neq\operatorname{Aut}$，[G-40](#g-40)）
- *（v0.6 补丁）* $\mathbb C^*/\mu_n\cong\mathbb C^*$（群同构于自己的真商群，[G-39](#g-39)）；$\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto k$（不良定，[G-39](#g-39)、[G-41](#g-41)）
- *（v0.6 补丁）* $(1\,2)(2\,3)=(1\,2\,3)$（不交才能用 lcm 求阶，[G-42](#g-42)）
- *（v0.7 补丁）* $\mathbb Q(\sqrt2,\sqrt8)=\mathbb Q(\sqrt2)$；$\mathbb Q(\sqrt[3]2,\omega\sqrt[3]2)$ 的次数为 $6<9$（次数不互素时 $mn$ 只是上界，[G-44](#g-44)）
- *（v0.7 补丁）* $\mathbb Q\subsetneq\mathbb Q(\sqrt2)\subsetneq\mathbb Q(\sqrt2,\sqrt3)$（4 次扩张有真中间域，[G-44](#g-44)）；$\mathbb Q\big((\sqrt2)^2\big)=\mathbb Q$（偶数次时 $K(u)=K(u^2)$ 未必成立，[G-44](#g-44)；$u=1+\sqrt2$ 时成立）
- *（v0.7 补丁）* $\sqrt6=\sqrt2\sqrt3$ 不是 $\mathbb Q(\sqrt2,\sqrt3)$ 的本原元，而 $\sqrt2+\sqrt3$ 是（[G-45](#g-45)）；$u$ 超越时 $K[u]\subsetneq K(u)$（[G-45](#g-45)）
- *（v0.7 补丁）* $\sqrt2+\sqrt8=3\sqrt2$：消去根号得 $x^4-20x^2+36=(x^2-2)(x^2-18)$，不是极小多项式（[G-46](#g-46)）
- *（v0.7 补丁）* $x^4+1$（在 $\mathbb Q$ 上不可约，在 $\mathbb Q(\sqrt2)$、$\mathbb Q(i)$、$\mathbb Q(\sqrt{-2})$ 上可约；$(-1)^2g(0)=1$ 是平方而 $g(x^2)$ 不可约，[G-46](#g-46)、[G-47](#g-47)）；$x^4+4=(x^2+2x+2)(x^2-2x+2)$（[G-47](#g-47)）；$x^2-4$（丢掉 $(-1)^n$ 会误判，[G-47](#g-47)）
- *（v0.7 补丁）* $x^{12}+3x^8-4x^6+3x^4+12x^2+5$：在 $\mathbb Q$ 上不可约，在 $\mathbb Q(i)$ 上等于 $\big((x^2+i)^3-2\big)\big((x^2-i)^3-2\big)$（不可约性依赖基域，[G-47](#g-47)）
- *（v0.7 补丁）* $u=u^2/u$（$v=f(u)/g(u)$ 的表示不唯一，次数上界不能写成等号，[G-48](#g-48)）；$\pi+(1-\pi)=1$（两个超越数之和可以是代数数，[G-49](#g-49)）
- *（v0.8 补丁）* $\mathbb H$（非交换除环；$x^2+1$ 有无穷多个根，$(i+j)^2\neq i^2+2ij+j^2$，[G-52](#g-52)）；Lipschitz 整四元数（没有零因子的非交换环，不是除环，[G-52](#g-52)）
- *（v0.8 补丁）* $M_2(\mathbb R)$（单环但不是除环，有零因子与非平凡左理想，[G-54](#g-54)）；$M_n(\mathbb Z)$（理想为 $M_n(m\mathbb Z)$，不是单环，[G-54](#g-54)）
- *（v0.8 补丁）* $2\mathbb Z\cup3\mathbb Z$（理想之并不是理想）、$(2)(2)=(4)\neq(2)\cap(2)$（[G-53](#g-53)）；零乘法的 $\mathbb Z_2\times\mathbb Z_2$（三个真理想覆盖全环，[G-30](#g-30)）
- *（v0.8 补丁）* $\mathbb Z[x]$（$(2,x)$ 不是主理想，而它在 $p\mapsto p(0)$ 下的像 $(2)$ 是；$(x)$ 素而不极大，[G-56](#g-56)）；$\mathbb Z\to\mathbb Z_6$ 与 $5\mathbb Z$、$(0)$（理想不含核时素性、极大性不传递，[G-56](#g-56)）
- *（v0.8 补丁）* $\mathbb Z_{12}\to\mathbb Z_{18}$，$k\mapsto3k$（群同态而非环同态；这一方向没有保幺的环同态，[G-55](#g-55)）；$\mathbb Z_6$（幂等元 $3,4$；零因子 $2$ 不幂零，[G-55](#g-55)、[G-57](#g-57)）
- *（v0.8 补丁）* $\mathbb Z$（$2$ 既不是单位也不是零因子；整环而非域，[G-58](#g-58)）；$2\mathbb Z$（不含幺的子环）与 $\Big\{\begin{pmatrix}a&b\\b&a\end{pmatrix}\Big\}$（形似 $\mathbb C$ 的矩阵模型却有零因子）（[G-51](#g-51)）；$S_3$ 上的 $x\mapsto x^2$（非交换群的自同态对逐点运算不封闭，[G-50](#g-50)）
- *（v0.8.1 修订）* $S_3\times C_3$（18 阶，$n_2=3=p$：$q=2$ 时 $q$ 同时整除 $p\pm1$，"$q\mid p+1$ 时只剩 $n_q=p^2$ 一支"要加上 $q\nmid p-1$，[G-11](#g-11)）
- *（v0.8.1 修订）* $\mathbb Z\times\mathbb Z_p$（无限群，但 $S(p)=p$ 有限，$p$ 阶元恰有 $p-1$ 个：[G-24](#g-24) 的数值差分只要求解集有限）
- *（v0.8.1 修订）* $S_6$ 中 $(12)(34)(56)$ 与 $(123)$（不交换，乘积的阶仍为 6：[G-09](#g-09) 的条件只是充分条件）；$S_3$ 中 $A=\langle(12)\rangle$、$B=\langle(13)\rangle$（$A\cap B\trianglelefteq B$ 而 $B$ 不正规化 $A$，[G-38](#g-38)）
- *（v0.8.1 修订）* $\mathbb Q(\sqrt2,\sqrt3)$（次数不互素，扩张次数仍为 $mn=4$）；$u=1+\sqrt2$（偶数次，而 $\mathbb Q(u)=\mathbb Q(u^2)$）：[G-44](#g-44) 删条件后结论只是"未必"成立
- *（v0.8.1 修订）* $\theta=\alpha=0$、$g=x$（$m(x)=x=(-1)^1m(-x)$：[G-47](#g-47) 中"$\alpha$ 与 $-\alpha$ 的极小多项式不同"需要 $\theta\neq0$）
- *（v0.8.1 修订）* $\mathbb Z_6$ 中 $(3)(3)=(3)\cap(3)$，而 $(3)+(3)\neq\mathbb Z_6$（[G-53](#g-53) 中 $I+J=R$ 只是充分条件）
- *（v0.8.1 修订）* 零乘法环 $R$（加法群 $\mathbb Z_2$，乘法恒为零）：$\{0\}$ 极大而不素，$R/\{0\}$ 不是域（[G-56](#g-56) 的商环判别需要含幺）；$M_2(R)$ 的任意加法子群都是理想，不都形如 $M_2(I)$（[G-54](#g-54) 需要含幺）
- *（v0.8.1 修订）* $\mathbb Z[i]\to\mathbb Z_5$：$a+bi\mapsto a+2b$ 与 $a+bi\mapsto a+3b$ 的 $f(1)$ 都是 1（出发环不由 1 生成时，环同态不由 $f(1)$ 决定，[G-55](#g-55)）
- *（v0.8.1 修订）* 零环 $\operatorname{End}(\{0\})=\{0\}$、$\mathbb Z_1$（$1=0$，按 C.11 不讨论单位：[G-50](#g-50) 的单位群结论要求 $A\neq\{0\}$、$n\ge2$）
- *（v0.9 补丁）* $\mathbb N$ 上的 $s(n)=n+1$、$p(n)=\max(n-1,0)$（$p\circ s=\mathrm{id}$ 而 $s\circ p\neq\mathrm{id}$；$s$ 单而不满，$p$ 满而不单；二者都不在 $\operatorname{Sym}(\mathbb N)$ 中，[G-59](#g-59)、[G-60](#g-60)、[G-61](#g-61)）；$\{1\}\to\{1,2\}\to\{1\}$（$g\circ f$ 是双射而 $f$ 不满、$g$ 不单，[G-59](#g-59)）
- *（v0.9 补丁）* $k[x]$（$k$ 为数域）上的求导 $\mathcal D$ 与积分 $\mathcal J$（$\mathcal D\mathcal J=\mathrm{id}\neq\mathcal J\mathcal D$：无限维时单、满互不蕴含，[G-60](#g-60)）；$(\mathbb Z_{>0},+)$、$(\mathbb Z_{>0},\cdot)$（满足消去律的无限半群、幺半群，不是群）与右零半群 $xy=y$（$\lvert S\rvert\ge2$，有限、只有左消去律，不是群）（[G-60](#g-60)）
- *（v0.9 补丁）* $(\mathbb Q,+)$ 与 $(\mathbb Q_{>0},\cdot)$（都是可数交换群、都没有非单位元的有限阶元，仍不同构）；$(\mathbb R,+)$ 与 $(\mathbb R^*,\cdot)$（$-1$ 是 2 阶元）；$\operatorname{Hom}(\mathbb Q,\mathbb Z)=0$（[G-62](#g-62)、[G-50](#g-50)）
- *（v0.9 补丁）* $S_3$ 中 $A_3\langle(12)\rangle=\langle(12)\rangle A_3=S_3$，而 $(123)(12)\neq(12)(123)$（$AB=BA$ 不是逐元交换，[G-38](#g-38)）；$S_3$ 上 $x\mapsto x^{-1}$ 不是同态（[G-63](#g-63)）；指数为 3 的 27 阶非交换群（$(ab)^k=a^kb^k$ 对 $k=3,4$ 成立而不交换，只举不证，[G-63](#g-63)）
- *（v0.9 补丁）* $GL_2(\mathbb R)$ 中 $x=I+E_{12}$、$y=I+E_{21}$（$(xy)^{-1}\neq x^{-1}y^{-1}$，[G-61](#g-61)）；$\operatorname{diag}(1,2)$（中心化子是全体可逆对角矩阵，比中心大）与 $-I_2\in Z(SL_2(\mathbb R))$（[G-64](#g-64)）
- *（v0.10 补丁）* $\mathbb Z_4\times\mathbb Z_{18}\cong\mathbb Z_2\times\mathbb Z_{36}$（形式不同而同构，前者不是不变因子形式）；$\mathbb Z_6\times\mathbb Z_{12}\not\cong\mathbb Z_2\times\mathbb Z_{36}$（同为 72 阶，最大元素阶为 12 与 36）；$\mathbb Z_4\times\mathbb Z_4$ 与 $\mathbb Z_2\times\mathbb Z_8$（$x^2=e$ 的解数都是 4，最大元素阶不同）（[G-65](#g-65)）
- *（v0.10 补丁）* $\mathbb Q/\mathbb Z$（元素的阶都有限但没有最大值）；$\mathbb Q^*$（域的乘法群的无限子群，不循环）（[G-67](#g-67)）
- *（v0.10 补丁）* $U(\mathbb Z_8)\cong\mathbb Z_2\times\mathbb Z_2$、$U(\mathbb Z_{15})\cong\mathbb Z_2\times\mathbb Z_4$（不循环的 $U(\mathbb Z_n)$，[G-61](#g-61)）
- *（v0.11 补丁）* $F^{\mathbb N}$（$F$ 为域，逐分量运算：左移满而不单，$\ker\sigma^n$ 严格递增；有限支撑序列组成的理想不是有限生成的，[G-68](#g-68)、[G-69](#g-69)）；$K[x]$（$K$ 为域）上的 $f(x)\mapsto f(x^2)$（理想都有限生成的环上单而不满的环自同态，[G-69](#g-69)）；$\mathbb Q[x_1,x_2,\dots]$（理想升链不稳定；它是域 $\mathbb Q(x_1,x_2,\dots)$ 的子环，有限生成性不传给子环，只举不证，[G-68](#g-68)）
- *（v0.11 补丁）* $\mathbb Q[x]\subseteq\mathbb Q(x)$（含域 $\mathbb Q$ 的无限维整环，不是域）；$F\times F$、$M_2(\mathbb R)$（有限维而有零因子）；$\mathbb Z_4$（只有 3 个理想而不是域）；$\mathbb Z$（理想无限多的整环）（[G-70](#g-70)）

## 版本记录
- **v0.1**：G-01~G-16 + 反例池（初始群论基础版）。
- **v0.2**（第六次作业，详见 `batches/hw06-diff.md`）：新增 8 条（G-17~G-24）；升级 2 条（G-10、G-11）；补丁 5 处（G-02、G-03、G-08、G-14、反例池）。
- **v0.2.1**（依据外部审查，基准 `4886e81`）：补回索引压缩时丢失的条件（G-09、G-11 的 $p\neq q$、G-20、G-24 的有限性与 $k\ge1$）；G-02 补丁区分 $\lvert G\rvert=p$ 与 $p^a$（$a\ge2$）；G-22 增加 G-03 路线的自正规化另证；修正 G-17、G-18、G-10、G-11、G-19 的补充说明与 F-02、F-19 的证明措辞；G-21 增加 $D_4$ 反例；G-07 改名；"最小反例"统一改为"典型反例"。
- **v0.3**（第四次作业 + 补充题 S1~S5，详见 `batches/hw04-diff.md`）：新增 6 条（G-25~G-30，新开【共轭类计算 / 群作用计数】一节）；补丁 1 处（常驻反例池）。`foundations.md` 新增 F-22~F-24，§0 补充轮换分解与群作用的相关定义；新增 `conventions.md`（生成规范）。
- **v0.4**（第五次作业 + 补充题 S1~S6，详见 `batches/hw05-diff.md`）：升级 1 条（G-02：任意群的正规核、单群嵌入 $S_n$ / $A_n$）；新增 4 条（G-31~G-34）；补丁 4 处（G-17、G-28、G-29、常驻反例池）。`foundations.md` 新增 F-25（$Q_8$），F-24 增补 $Z(D_n)$，§0 增加正则作用与 $Q_8$ 的定义。
- **v0.5**（第二次作业 + 补充题 S1~S5，详见 `batches/hw02-diff.md`）：新增 4 条（G-35~G-38，新开【子群结构 / 有限性】一节）；补丁 7 处（G-03、G-05、G-09、G-12、G-20、G-30、常驻反例池），其中 G-05 补全了 v0.2.1 留待的证明。`foundations.md` 新增 F-26、F-27，§0 增补数系与复数、行列式乘法性、Bézout。`conventions.md` 新增 C.8（置换乘法约定）与 D.3（专题）；diff 新增"专题小结"一节（专题 A~D）。
- **v0.6**（第三次作业 + 补充题 S1~S9，详见 `batches/hw03-diff.md`）：新增 5 条（G-39~G-43，新开【同态 / 商群 / 自同构】与【置换计算 / 生成元】两节）；补丁 2 处（G-27、常驻反例池）。`foundations.md` 新增 F-28、F-29；diff 的"专题小结"为专题 E~I，含两种置换乘法约定的对照表。
- **v0.7**（第八次作业 + 补充题 S1~S10，详见 `batches/hw08-diff.md`）：进入域论。新增 6 条（G-44~G-49，新开【域扩张次数 / 塔定律】【单扩张 / 生成元】【极小多项式 / 不可约性】【代数元与超越元】四节）；补丁 1 处（常驻反例池）。`foundations.md` 新增 F-30~F-36，§0 增加域与多项式的定义和常用事实、若干线性代数事实（含 Cayley–Hamilton）、Eisenstein 判别法、有理根定理、Lindemann 定理。`conventions.md` 新增 C.9（根式约定）、C.10（写明基域），D.1 增加补充题的难度要求；diff 的"专题小结"为专题 J~M。
- **v0.8**（第七次作业 + 补充题 S1~S7，详见 `batches/hw07-diff.md`；在第八次作业之后并入，所以编号接在 v0.7 之后）：第一批环论。新增 9 条（G-50~G-58，新开【环的构造 / 同构】【理想 / 单环】【环同态 / 理想对应】【零因子 / 单位 / 有限环】四节，排在域论各节之前）；补丁 4 处（G-30、G-36、G-41、常驻反例池）。`foundations.md` 新增 F-37~F-43，§0 新增"环论"一项（定义、定义级事实、环的第一同构定理），"线性代数"补充矩阵环与矩阵单位，"数系与复数"补充 $\mathbb Z$ 是整环；`conventions.md` 新增 C.11（环论约定）；diff 的"专题小结"为专题 N~S；附录 (2) 后附四元数应用注记。
- **v0.8.1**（依据外部审查，基准 `3ce0c04`；不新增批次）：
  - 落实上次审查遗留的 10 项：G-31、G-34、G-32 的整除与等号结论推广到指数有限的任意群（新增 F-44 指数乘法公式）；Cayley 像换编号的三种可能（含 $\langle(1234)\rangle$ 本身）；Sylow 候选分支补上 $q\nmid p-1$（反例 $S_3\times C_3$）；G-02 触发信号补"真子群"；Burnside 反例改为"未必等于"；G-24 的数值差分改为只要求解集有限；Cayley 轮换计数补"$G$ 有限"；正则作用的等价定义补 $X\neq\varnothing$；1-轮换改用"点集"（§0 新定义，F-23、F-28 同步）；G-16 锚点补 $k=0$。
  - 本次审查的 13 项数学问题：G-44 反例摘要改为"未必"；G-56 区分主理想的单向传递与素、极大理想的双向对应；专题 D 补"$n$ 为奇数"；专题 P 补系数环含幺；专题 R 声明交换含幺；G-38、专题 A、G-53 / 专题 O 中的充分条件不再写成必要条件；专题 G 分开 $\mathbb Z_m$ 与 $\mathbb Z$ 的同态条件；专题 I 补"非平凡"；G-50、F-42 的单位群结论补 $A\neq\{0\}$、$n\ge2$；G-55 复现锚点区分由 1 生成的出发环；G-47 复现锚点补 $\theta\neq0$。另对其余专题做了一遍条件检查，补上专题 D（G-01 需有限群）、专题 G 与 Q（$\lvert\ker\rvert\cdot\lvert\operatorname{im}\rvert$ 需有限）、专题 S（交换含幺、非零元）、专题 E（$n\ge2$）的条件。
  - 补全证明位置：`foundations.md` 第二部分新增 G-01、G-15、G-16 的逐步版；新增 F-45（群的对应定理）。
  - 常驻反例池登记 9 条 *（v0.8.1 修订）*；`conventions.md` 扩充 C.3、C.5 与 E.3~E.5；`tools/linkify.py` 只剥离自己的锚点命名空间、支持三位及以上编号、补丁引用跳转到补丁卡，并新增回归测试 `tools/test_linkify.py`。
- **v0.9**（第一次作业 + 补充题 S1~S7，详见 `batches/hw01-diff.md`；在第八次、第七次作业之后并入，所以编号接在 v0.8.1 之后）：新增 6 条（G-59~G-64）：新开【映射 / 单满射 / 单位群】（G-59~G-61，排在最前）与【中心 / 矩阵群】（G-64）两节，G-62 入【同态 / 商群 / 自同构】，G-63 入【证交换】；补丁 4 处（G-38、G-50、G-57、常驻反例池）。本批输入带有详细解答：证明以解答为底稿改写成逐步有据的格式并核对（未发现数学错误），题面据解答还原。`foundations.md` 不新增 F；§0 新增"集合、映射与幺半群"一项（映射、有限集计数、选择公理、半群与幺半群），初等数论补剩余类与扩展 Euclid 算法，线性代数补秩–零度定理、线性延拓、$GL_n$ 与 $SL_n$、三角矩阵的行列式，数系补 $\exp$ 与 $\ln$、$\sqrt2\notin\mathbb Q$；正规化子、中心化子的定义推广到任意子集。`conventions.md` 新增 C.12（幺半群语境与 $\mathbb Z_1$），A.3 补充输入带解答时的处理；diff 的"专题小结"为专题 T~Y。
- **v0.10**（第六、七次作业之间的参考题 + 补充题 S1~S6，详见 `batches/hw06r-diff.md`）：这次作业没有硬性要求提交，只给了 2 道参考题（有限交换群），按内容排在第六次作业之后，批次记为 hw06r，在第一次作业之后并入。新增 3 条（G-65~G-67，新开【有限交换群】一节）；补丁 3 处（G-12、G-61、常驻反例池）。`foundations.md` 不新增 F；§0 具名定理增加有限交换群基本定理（初等因子形式），初等数论补充 $v_p(m)$ 与分拆数。`tools/linkify.py` 识别参考题批次的编号（hwNN 后加一个小写字母）与两个字母的专题（AA、AB……），回归测试相应增补；`conventions.md` 修订 A.1、D.3、E.3、E.4 并新增 D.4（参考题批次）；diff 的"专题小结"为专题 Z、AA。
- **v0.11**（第七、八次作业之间的参考题 + 补充题 S1~S6，详见 `batches/hw07r-diff.md`）：同样没有硬性要求提交，只给了 2 道参考题（环论：理想都有限生成的环的满自同态、含域的有限维整环），按内容排在第七次作业之后，批次记为 hw07r。新增 3 条（G-68~G-70：G-68、G-69 新开【有限生成理想 / 满自同态】一节，G-70 入【零因子 / 单位 / 有限环】）；补丁 1 处（常驻反例池）。`foundations.md` 新增 F-46（任意环中生成的理想与理想升链），§0 环论定义补充子集生成的理想、有限生成理想；diff 的"专题小结"为专题 AB、AC。
