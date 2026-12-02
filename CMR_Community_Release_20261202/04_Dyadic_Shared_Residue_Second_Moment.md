# 二进三次曲面共享剩余类二阶矩

来源：Revision 12 CP01 Extension B；纸笔已审。独立复用优先 B1 与其证明，非通用素数域命题。B8 需要 CP01 正交二次型，未在此文件完整给出。

## 1. 主定理

设 $r=2^j$, $R=r^{5/8}$, $d=2^U$, $q=r/d$, $S=1+R/d$，$w$ 为任意奇数。记 $F(x)=x_1^3+2x_2^3+4x_3^3$，$\Omega_s(w)=\{x\bmod s:x_i\text{ odd}, F(x)\equiv w^3\bmod s\}$。核权采用 Atlas 的周期距离定义 $D_S(x)=\min(S,\|x/q\|^{-1})$，零点取 $S$；令 $W(x)=\prod_iD_S(x_i)$，$Z_\eta=\sum_{x\in\Omega_q(w),x\equiv\eta\bmod d}W(x)$。

**定理 B1.** 若 $\lceil j/3\rceil\le U\le\lfloor3j/8\rfloor$，则一致于 $w,U$，

$$\sum_\eta Z_\eta^2\ll_\varepsilon r^\varepsilon\left(q^2S^3+qS^6+\frac{q^4S}{d^2}\right).\tag{B1}$$

前两项控制真实对角，第三项独立控制所有真实非对角点对。特别地 $U=\lceil j/3\rceil$ 时得到 $r^{29/12+\varepsilon}$，比旧 $r^{5/2+\varepsilon}$ 节省 $1/12$，距目标 $353/150$ 尚差 $19/300$。非对角部分单独为 $r^{55/24+\varepsilon}$，低于目标 $353/150$。不声称硬靶心已闭合或存在反例。

## 2. 联合计数：真实曲面强制二次法向条件

记 $n=q/d=r/d^2$。上述 $U$ 区间内 $n\mid d$，因而 $q\mid d^2$。取模 $q$ 的唯一中心整数代表 $x_i,y_i\in[-q/2,q/2)$。二阶矩精确展开为

$$\sum_\eta Z_\eta^2=\sum_{x,y\in\Omega_q(w),\ x\equiv y\bmod d}W(x)W(y).\tag{B2}$$

非对角时写 $y=x+dz$，$z\in\mathbb Z^3\setminus\{0\}$，$|z_i|<n$。因 $F(y)-F(x)\equiv0\bmod q$ 且 $q\mid d^2$，展开三次式、除以 $3d$（3 在模 $n$ 可逆）给出必要条件

$$z_1x_1^2+2z_2x_2^2+4z_3x_3^2\equiv0\pmod n.\tag{B3}$$

这里只使用必要条件作上界，无需将其误作充分条件。原点 $x$ 仍满足真实 $F(x)\equiv w^3\bmod q$。

**引理 B2（固定差向量）。** 令 $g=\gcd(n,z_1,z_2,z_3)$。对非零 $z$ 如上，$g<n$，且满足 $F(a)\equiv w^3\bmod n$、三个坐标奇及 (B3) 的 $a\bmod n$ 个数 $\ll ng$。

证明：置 $\lambda_i=a_i/a_1\bmod n$ ($i=2,3$)。对每对奇比值，因 $1+2\lambda_2^3+4\lambda_3^3$ 为奇数，且奇单位群上立方映射为双射，$a_1^3(1+2\lambda_2^3+4\lambda_3^3)\equiv w^3\bmod n$ 唯一确定 $a_1$。因此曲面点与奇比值对一一对应。令 $z'=z/g$, $m=n/g$。必要条件化为

$$z'_1+2z'_2\lambda_2^2+4z'_3\lambda_3^2\equiv0\pmod m.$$

若 $z'_1$ 奇，无解；否则至少一个 $z'_2,z'_3$ 奇。固定另一个比值，对所选变量的平方同余除去系数中的 2 或 4 后，每个右端至多四个奇平方根，恢复模 $m$ 时至多再乘 4。模数 $m\le4$ 直接计数同样成立。奇平方根数界可由 $(u-v)(u+v)\equiv0\bmod 2^k$ 证明：当 $k\ge3$，两个因子中一个恰有赋值 1，故 $u\equiv\pm v\bmod 2^{k-1}$，至多四根。于是模 $m$ 比值对 $O(m)$，提升至模 $n$ 至多 $g^2$ 倍，故为 $O(ng)$。此界保留模近径向、高公共赋值及零坐标，不要求 $z$ 本原。证毕。

## 3. 两个任意各向异性盒的非对角联合界

取 $X_i,Y_i\ge q/S$，且均 $\le q$。记 $A_i=\min(X_i,Y_i)$、$B_i=\max(X_i,Y_i)$，并令 $A_{(1)}\le A_{(2)}\le A_{(3)}$ 为排序后的三个 $A_i$。设 $P(X,Y)$ 为 (B2) 中额外满足 $x\ne y$、$|x_i|\le X_i$、$|y_i|\le Y_i$ 的点对数。

固定 $z$ 后，$|z_i|\le 2B_i/d$，且每个 $x_i$ 落在 $[-X_i,X_i]\cap([-Y_i,Y_i]-dz_i)$ 与中心代表区间的交中，长度至多 $2A_i$。对每个引理 B2 允许的模 $n$ 剩余类，选择对应 $A_{(1)},A_{(2)}$ 的两个坐标；它们的可能整数值个数 $\ll(1+A_{(1)}/n)(1+A_{(2)}/n)$。这两个坐标确定后，剩余一个坐标的三次同余模 $q$ 至多四个奇解：系数为 1、2 或 4，除去相应的二次幂后，奇立方映射双射，再提升至模 $q$ 至多四种。小模数也直接成立。这一计数始终保留同一 $w$ 的真实曲面同余，而不是独立拟合两个奇乘子。

因此固定 $z$ 的点对数 $\ll ng(1+A_{(1)}/n)(1+A_{(2)}/n)$。在本区间内，$q/(Sn)=d/S\gg1$、$q/(Sd)=n/S\gg1$；后一式在 $U=3j/8$ 端点仅为常数级，足够吸收所有 1。令 $T_i=2B_i/d$，则 $T_i\gg1$。由 dyadic 因子和，

$$\sum_{0\ne z,\ |z_i|\le T_i}\gcd(n,z_1,z_2,z_3)\le\sum_{h\mid n}h\left(\prod_i(1+2\lfloor T_i/h\rfloor)-1\right)\ll \log(2n)\prod_i T_i.$$

最后一步逐项展开：每个非空坐标子集 $I$ 的项为 $O(h^{1-|I|}\prod_{i\in I}T_i)$，$h\ge1$ 且 $T_i\gg1$，故每个 $h$ 的贡献均 $O(\prod T_i)$。减 1 排除全零差；部分零坐标没有排除。将实际 $|z_i|<n$ 的求和扩大至上述盒子只是上界，不把 $g=n$ 的额外向量用于引理 B2。

综上，

$$P(X,Y)\ll \log(2r)\frac{B_1B_2B_3 A_{(1)}A_{(2)}}{d^3n}.\tag{B4}$$

## 4. 六坐标核权恢复（包括远端）

取 $\mathcal X=\{2^k q/S:0\le k\le K\}$，$K$ 为最小非负整数使最大尺度 $\ge q/2$。对充分大 $j$，$S\ge2$，各尺度均 $\le q$。点态有

$$D_S(x)\ll\sum_{X\in\mathcal X}(q/X)\mathbf1_{|x|\le X}.$$

若 $|x|\le q/S$，首项即 $S$；否则取首个覆盖 $|x|$ 的尺度，其系数至少 $q/(2|x|)$。有限小 $j$ 统一吸收。将六个核因子全部展开，某个尺度组合的非对角贡献至多

$$\frac{q^6}{\prod_i X_iY_i}P(X,Y)\ll \log(2r)\frac{q^6}{d^3n A_{(3)}}\ll \log(2r)\frac{q^5 S}{d^3n}=\log(2r)\frac{q^4 S}{d^2}.$$

这里用了 $\prod X_iY_i=\prod A_iB_i$ 与 $A_{(3)}\ge q/S$。所有 $O((\log r)^6)$ 个组合求和得到

$$\sum_{x\ne y,\ x\equiv y\bmod d}W(x)W(y)\ll_\varepsilon r^\varepsilon q^4S/d^2.\tag{B5}$$

这是独立的非对角界，不是以对角项掩盖交盒项，也没有丢掉任意一个核因子。

## 5. 真实对角

Atlas CP01 (10) 及独立审计已证明 $\sum_{x\in\Omega_q(w)}W(x)\ll_\varepsilon r^\varepsilon(q^2+qS^3)$。仅对 $x=y$ 使用 $0\le W(x)\le S^3$，得到

$$\sum_{x\in\Omega_q(w)} W(x)^2\ll_\varepsilon r^\varepsilon(q^2S^3+qS^6).\tag{B6}$$

没有使用 $\max_\eta Z_\eta$；(B6) 是点态核权上界，不是最大纤维乘总质量。结合 (B5)、(B6) 即得 (B1)。

## 6. 指数账本及精确消费

设 $\beta=U/j$，$q=r^{1-\beta}$、$d=r^\beta$、$S\asymp r^{5/8-\beta}$。三项指数依次为 $31/8-5\beta$、$19/4-7\beta$、$37/8-7\beta$（后一项亦即 $4(1-\beta)+(5/8-\beta)-2\beta$）。在 $\beta=1/3$，依次为 $53/24,29/12,55/24$。取整仅改变常数。

乘以 Atlas (8) 的 $d^5/r^2$，三项指数分别为 $15/8$、$11/4-2\beta$、$21/8-2\beta$。故

$$\mathcal Q_\gamma\ll_\varepsilon r^\varepsilon(R^3+r^{11/4}d^{-2}).\tag{B7}$$

利用 Atlas 已审计的补零平移、扣回对角及 Fourier 系数绝对和接口（不研究或改善该范数），得到

$$|C_f(U)|\ll_\varepsilon r^\varepsilon\mathcal A(f)(R^3+r^{11/4}d^{-2}).\tag{B8}$$

取 $U_B=\lceil73j/200\rceil$，$11/4-2(73/200)=101/50$；充分大 $j$ 时处于定理区间。对于 Atlas 三个固定特殊赋值向量的联合指示 $f_{\rm crit}$，既有 $\mathcal A(f_{\rm crit})\le3$，从而 $|C_{f_{\rm crit}}(U_B)|\ll_\varepsilon r^{101/50+\varepsilon}$。与旧截止 $U_*=\lceil37j/100\rceil$ 的尾界相减，新支付区域是

$$\boxed{\lceil73j/200\rceil\le u(b)<\lceil37j/100\rceil}.$$

层数 $j/200+O(1)$；与 CP01 既有区域联合后截止为 $U_B$，上端仍 $\lceil62j/125\rceil$。仅支付原三特殊模式上的联合带符号尾和；不宣称逐 $t$ 绝对值支付或任意物理截取免除 $\mathcal A(f)$。B49 与其他残余不变；全局 SFR-high-R2 仍未闭合。实际全局收益 0，CP01 的条件收益 1/100 不变。


## 审计摘录
## B: ACCEPT B1 and B8

B2–B3: for j/3<=U<=3j/8, n=q/d divides d and q divides d^2. Center representatives y=x+dz, |z_i|<n, z!=0. Cubic subtraction gives necessary normal congruence mod n, not equivalence. After dividing gcd g<n and x1^2, if z1' odd no solutions; else a coefficient z2' or z3' odd. For fixed other ratio, square congruence has O(1) roots including fixed powers 2 or 4 and small moduli. Odd cube map gives unique x1 for each ratio pair. At most O(n g) residue triples.

B4: on anisotropic boxes A_i=min(X_i,Y_i), B_i=max(X_i,Y_i), fixed z allowed x_i interval O(A_i). Choose two smallest A coordinates modulo n, third coordinate determined up to <=4 by original mod-q cubic equation. Since A_i>=q/S, A_i/n>=d/S>>1, T_i=2B_i/d>>1 on stated range. Summing gcd by divisors and expanding nonempty coordinate subsets bounds by O(log(2n) prod T_i); exclusion of z=0 essential. Obtains O(log r) prod B_i A_(1) A_(2)/(d^3 n). No dropped partial-coordinate coincidences or modular near-radial pairs. B5: six dyadic kernel decompositions recover all weights and yield q^4 S/d^2 after cancelling products A_i B_i; log losses only. B6: actual diagonal, pointwise W<=S^3 and CP01 total mass bound yield q^2 S^3+q S^6. No max-fiber shortcut used. All bounds uniform odd w.

Exponents at beta=1/3: 53/24,29/12,55/24; old bound 5/2, gain 1/12; target 353/150, gap 19/300. Only the *bound on* true diagonal remains above target; no lower bound or barrier proved. Multiplying by d^5/r^2 gives 15/8,11/4-2beta,21/8-2beta. B8 follows from CP01 orthogonal quadratic form, subtract b=0, retain A(f). Thus |C_f(U)| <=_eps r^eps A(f)(R^3+r^(11/4)d^(-2)) for ceil(j/3)<=U<=floor(3j/8). With U_B=ceil(73j/200), for sufficiently large j this range holds, 11/4-2(73/200)=101/50. B's original consumption for three critical vectors is accepted. Finite small j absorbed in frozen-scale statements. No assertion of 1/3 cutoff.

