# TARGETED-R2 — WINDOW C

批次：`CMR-D3-LV2-TARGETED-R2-20261202`  
窗口：C  
Outcome：`PARTIAL_CONSUMABLE`  
审计状态：`AWAITING_INDEPENDENT_AUDIT`

归档说明：本文件复用本轮已交付的完整数学证明、假设、指数账本及条件返回；仅将交互图表转换为静态文字和公式，不开启新推导，不宣称独立审计通过。三项定理是本窗口提交的无条件证明候选，依赖任务书冻结的既有接口；最终高导子叶仍未证明。没有运行新代码、数值实验、Lean 或哈希核验，因此无计算证据 ZIP。

## 0. 本轮实质性数学增量

本轮建立新的二进双重差分指数和估计，替代上一轮 B1 的四次 Taylor 截断及经典 Weyl 差分估计。在保持原始 Fejér 权、原始导子分解和全部奇乘子一致性的条件下，提交证明：

$$\boxed{\frac{|T_r(w)|}{r}\ll_\varepsilon r^\varepsilon\frac{r^{25/14}}{H^{19/7}}}$$

适用于 $H\le r\le H^{9/5}$、$r\mid Q$。由此低导子截止从 $a_0=1741/1140$ 推进至 $a_1=2878/1875$，新增已支付范围为

$$\boxed{H^{1741/1140}<r\le H^{2878/1875}.}$$

| 截止 | 指数 |
|---|---:|
| 专家原始截止 | $80/53$ |
| 上一轮 B1 | $1741/1140$ |
| 本轮 C-R2-3 | $2878/1875$ |
| 净推进 | $1103/142500$ |

本轮没有证明全部 SFR-high，也没有证明 D3-LV2。最终八阶矩实际指数收益仍为零。以下为完整证明文本。

## 1. 冻结输入与本轮使用的既有接口

保持任务书定义：

$$F(x)=x_1^3+2x_2^3+4x_3^3,\qquad r=2^j,\qquad Q=2^{\lfloor(8/3)\log_2 H\rfloor},\qquad J=\left\lfloor\frac Q{4H}\right\rfloor.$$

$H=M\asymp N^2$，$w$ 为奇整数。令 $e_r(u)=\exp(2\pi i u/r)$，$\Omega_r(w)$ 为模 $r$ 的全奇三元组且 $F(x)\equiv w^3\pmod r$。本原频率的 $K_r(w;\mathbf m)=r^{-1}\sum_{\mathbf x\in\Omega_r(w)}e_r(\mathbf m\cdot\mathbf x)$，非本原频率置零。

$$\omega_r(m)=\left(1-\frac{Q|m|}{rJ}\right)_+,\qquad T_r(w)=\sum_{\mathbf m\in\mathbb Z^3}K_r(w;\mathbf m)\prod_{i=1}^3\omega_r(m_i).$$

本轮实际消费的算术输入仅为上一轮 B 窗已给出的驻点分支局部常性及点态界，即 B1 证明中的 B3–B5。

固定 $m_1,m_2$，再固定 $m_3\bmod 2^{14}$，写 $m_3=m_{30}+2^{14}\ell$。对于有贡献的驻点分支，原相位可写成

$$f(\ell)=wm_1\left(A+4\sigma\left(s_0+\frac{2^{12}}{m_1}\ell\right)^{3/2}\right)^{2/3}.\tag{1}$$

其中 $A=1+2u_0^3$，$s_0=m_{30}/(4m_1)$，$\sigma\in\{-1,1\}$。各分支振幅有界，并且在冻结的低位剩余类上保持常数。有效分支满足 $m_1,A,s_0,w$ 均为二进单位，相应平方根分支存在。无效分支贡献为零。

已知点态估计为

$$K_r(w;\mathbf m)\ll 1.\tag{2}$$

输入来源：

- [本轮窗口 C 任务书](https://docs.google.com/document/d/1znhvlSJxhRK02UciPNrvkL93tr0DclKR/edit)：冻结定义、Fejér 权、全局消费链、停损要求。
- [上一轮 B 窗证明，B1 §3.2–3.3](https://drive.google.com/file/d/1WyCaUXFUAvOunlPI4TJbhmf98dsTgdD6/view)：驻点局部常性、点态界、四次系数赋值、旧低导子截止。
- [上一轮 C 窗证明](https://drive.google.com/file/d/1WOCewVzihB4Z9bMJw6QDavmfuQ63JeXW/view)：C2，统一奇乘子上确界下逐导子绝对值与带符号累计至多相差对数。
- [Atlas 第二次攻坚转录](https://drive.google.com/file/d/1ZDHpgs_2vannXUD3SAU5R_2LM0OPg7gR/view) 及 [独立终审报告](https://drive.google.com/file/d/13DW78Wg3tRLrhRC4KQM7H-YAkQ5mDVGs/view)：已审计条件返回及 D3-LV2 的开放状态。
- [指定上一轮 A 窗证明](https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view)：背景接口，本轮不调用 A4 三维色散归纳。

本轮不调用 A/B 当前批次的任何新结果。外部通用工具仅用经典 van der Corput 有限移位差分、Cauchy–Schwarz、有限群 Fourier 正交与区间完成、整系数二进 Taylor 展开；其应用条件及关键估计在下文列出。未新增外部文献检索或专家调用。

## 2. 定理 C-R2-1：二进解析相位的双差分完成界

### 2.1 定理陈述

设 $f(X)=\sum_{n\ge0}c_nX^n$ 是定义在 $\mathbb Z_2$ 上的限制解析函数，满足

$$c_n\in\mathbb Z_2,\qquad v_2(c_n)\ge10n\quad(n\ge1),\tag{3}$$

以及

$$v_2(c_4)=44.\tag{4}$$

那么对于任意二次幂 $r=2^j$、任意长度不超过 $L$ 的整数区间 $I$，当 $1\le L\le r^{4/9}$ 时，有一致估计

$$\boxed{\left|\sum_{\ell\in I}e_r(f(\ell))\right|\ll_\varepsilon r^{1/14+\varepsilon}L^{5/7}.}\tag{5}$$

隐常数不依赖于 $f$ 的具体系数、区间位置及 $j$。机制为两次有限差分、二进曲率精确赋值及完整和平方根估计，而非再次四次截断。

### 2.2 双重差分后的统一曲率

对任意非零整数 $a,b$，定义 $\Delta_af(X)=f(X+a)-f(X)$ 及

$$G_{a,b}(X)=\frac{\Delta_a\Delta_b f(X)}{ab}.\tag{6}$$

首先证明 $G_{a,b}(X)\in\mathbb Z_2\langle X\rangle$，其中 $\mathbb Z_2\langle X\rangle$ 为系数趋于零的二进限制幂级数环。每个整数单项式 $X^n$ 满足 $\Delta_a\Delta_bX^n\in ab\mathbb Z[X]$，故各项除以 $ab$ 后仍为整系数多项式。结合 (3) 的系数赋值增长条件，得到收敛性与整性。

当 $n\le3$ 时，$\Delta_a\Delta_bX^n/(ab)$ 至多为一次多项式，其导数为常数，不影响导数差值。当 $n=4$ 时，直接计算

$$\frac{\Delta_a\Delta_b X^4}{ab}=12X^2+12(a+b)X+4a^2+6ab+4b^2.$$

故四次项对导数差值的贡献恰为 $24c_4(X-Y)$。由 (4)，

$$v_2(24c_4)=3+44=47.\tag{7}$$

所有 $n\ge5$ 的系数满足 $v_2(c_n)\ge50$。其对应多项式的导数差值均被 $X-Y$ 整除。因此存在 $Z_{a,b}(X,Y)\in\mathbb Z_2$ 使

$$G_{a,b}'(X)-G_{a,b}'(Y)=(X-Y)(24c_4+2^{50}Z_{a,b}(X,Y)).\tag{8}$$

最低赋值项唯一，不能抵消。因此

$$\boxed{v_2(G_{a,b}'(X)-G_{a,b}'(Y))=47+v_2(X-Y).}\tag{9}$$

对所有不同 $X,Y\in\mathbb Z_2$ 及所有非零整数 $a,b$ 一致成立。除去有限差分步长乘积 $ab$ 后，曲率精确赋值不依赖于步长大小及其二进赋值。

### 2.3 带任意线性扭曲的完整和估计

令 $q=2^k$，$u\in\mathbb Z_2^\times$，$c\in\mathbb Z$。考虑完整和

$$\mathcal C_q(u,c)=\sum_{x\bmod q}e_q(uG_{a,b}(x)+cx).$$

证明

$$\boxed{|\mathcal C_q(u,c)|\ll q^{1/2}.}\tag{10}$$

令 $d=\lfloor k/2\rfloor$，$h=k-d$。将模 $q$ 变量唯一写为 $x=x_0+2^hy$，其中 $x_0\bmod 2^h$，$y\bmod 2^d$。由于 $G_{a,b}$ 具有二进整系数且 $2h\ge k$，Taylor 展开给出

$$G_{a,b}(x_0+2^hy)\equiv G_{a,b}(x_0)+2^hyG_{a,b}'(x_0)\pmod{2^k}.$$

对 $y$ 求和后，只有满足

$$uG_{a,b}'(x_0)+c\equiv0\pmod{2^d}\tag{11}$$

的驻点剩余类能够贡献。如果 $x_0,x_0'$ 都满足 (11)，则 $G_{a,b}'(x_0)-G_{a,b}'(x_0')\equiv0\pmod{2^d}$。利用 (9)，当 $d>47$ 时，$x_0\equiv x_0'\pmod{2^{d-47}}$。故 (11) 在模 $2^h$ 下至多有 $2^{h-d+47}$ 个解。每个解贡献绝对值 $2^d$，故

$$|\mathcal C_q(u,c)|\le 2^{h+47}\ll q^{1/2}.$$

当 $d\le47$ 时，$k$ 被绝对常数限制，由平凡界 $|\mathcal C_q(u,c)|\le q\ll q^{1/2}$ 得到同一结论。因此 (10) 完整成立。允许任意线性扭曲 $c$，所以可以实施区间 Fourier 完成，而不要求特殊区间中心。

### 2.4 双差分不完全和估计

记 $\nu=v_2(ab)$，$ab=2^\nu u$，$u$ 奇。当 $\nu<j$ 时，双差分相位具有精确导子约化

$$e_r(\Delta_a\Delta_b f(x))=e_{r/2^\nu}(uG_{a,b}(x)).\tag{12}$$

令 $q_{a,b}=r/2^\nu$。对任意长度至多 $L$ 的区间 $I'$，应用 (10) 和标准有限 Fourier 完成，得到

$$\boxed{\left|\sum_{x\in I'}e_r(\Delta_a\Delta_b f(x))\right|\ll (q_{a,b}^{1/2}+L/q_{a,b}^{1/2})\log(2r).}\tag{13}$$

第二项支付区间长度超过有效导子的情形。证明不需要假设所有差分对具有相同有效导子。若 $\nu\ge j$，原相位恒为 $1$，区间和至多 $L$；也可将有效导子定义为 $1$ 纳入 (13)。

### 2.5 两次 van der Corput 差分

写 $S=\sum_{x\in I}e_r(f(x))$。选取两个二次幂差分步长 $p_1=2^{k_1}$、$p_2=2^{k_2}$，及两个正整数差分长度 $D_1,D_2$，满足

$$p_1D_1\le L,\qquad p_2D_2\le L.\tag{14}$$

第一次 van der Corput 差分给出

$$|S|^2\ll \frac{L^2}{D_1}+\frac L{D_1}\sum_{1\le h_1<D_1}|C_1(h_1)|,\tag{15}$$

其中 $C_1(h_1)=\sum_{x\in I_{h_1}}e_r(\Delta_{p_1h_1}f(x))$。区间 $I_{h_1}$ 是原区间及平移区间的交集，故仍为整数区间，长度至多 $L$。

平方并使用 Cauchy–Schwarz 得到

$$|S|^4\ll \frac{L^4}{D_1^2}+\frac{L^2}{D_1}\sum_{1\le h_1<D_1}|C_1(h_1)|^2.\tag{16}$$

对每个 $C_1(h_1)$ 再应用第二次差分：

$$|C_1(h_1)|^2\ll \frac{L^2}{D_2}+\frac L{D_2}\sum_{1\le h_2<D_2}|C_2(h_1,h_2)|,\tag{17}$$

其中 $C_2(h_1,h_2)=\sum_{x\in I_{h_1,h_2}}e_r(\Delta_{p_1h_1}\Delta_{p_2h_2}f(x))$。所有交集区间长度仍至多 $L$。因此

$$\boxed{\frac{|S|^4}{L^4}\ll D_1^{-2}+D_2^{-1}+\frac1{LD_1D_2}\sum_{\substack{1\le h_1<D_1\\1\le h_2<D_2}}|C_2(h_1,h_2)|.}\tag{18}$$

前两项是两次差分各自的零移位对角预算，均被完整保留。

### 2.6 差分步长赋值的平均支付

在 (13) 中取 $a=p_1h_1$、$b=p_2h_2$。则

$$v_2(ab)=k_1+k_2+v_2(h_1)+v_2(h_2).$$

因为 $|ab|\le L^2\le r^{8/9}$，故所有非零差分对均有 $v_2(ab)<j$。相应有效导子为

$$q_{a,b}=\frac r{p_1p_2\,2^{v_2(h_1)+v_2(h_2)}}.\tag{19}$$

平方根项直接满足

$$q_{a,b}^{1/2}\le\sqrt{r/(p_1p_2)}.\tag{20}$$

对于倒平方根项，使用

$$\sum_{1\le h<D}2^{v_2(h)/2}\ll D.\tag{21}$$

事实上按 $v_2(h)=k$ 分层，上式左端至多 $D\sum_{k\ge0}2^{-k/2}\ll D$。因此

$$\frac1{D_1D_2}\sum_{h_1,h_2}|C_2(h_1,h_2)|\ll\log(2r)\left(\sqrt{\frac r{p_1p_2}}+L\sqrt{\frac{p_1p_2}r}\right).\tag{22}$$

代入 (18) 得到

$$\boxed{\frac{|S|^4}{L^4}\ll\log(2r)\left(D_1^{-2}+D_2^{-1}+\frac{\sqrt r}{L\sqrt{p_1p_2}}+\sqrt{\frac{p_1p_2}r}\right).}\tag{23}$$

此估计对所有合法的二进差分步长一致。高赋值差分对没有被当成整数径向对删去，也没有被忽略。

### 2.7 精确参数优化

当 $L\le r^{1/4}$ 时，平凡界 $|S|\le L$ 已满足 $L\le r^{1/14}L^{5/7}$。所以只需处理 $r^{1/4}<L\le r^{4/9}$。

定义

$$D=(L^4/r)^{1/7}.\tag{24}$$

选取整数 $D_1\asymp D$、$D_2\asymp D^2$ 及二次幂 $p_1\asymp L/D$、$p_2\asymp L/D^2$，使 (14) 成立。可取相应商以下的最大二次幂，至多损失绝对常数。若 $D$ 有界，平凡估计足够，故不妨设 $D$ 充分大。

现在 $D_1^{-2}\asymp D^{-2}$、$D_2^{-1}\asymp D^{-2}$。完成界第一项为 $\sqrt rD^{3/2}/L^2$。由 $D^7=L^4/r$，恰有

$$\frac{\sqrt rD^{3/2}}{L^2}=D^{-2}.\tag{25}$$

剩余完成项为 $\sqrt{p_1p_2/r}\asymp L/(\sqrt rD^{3/2})$。要使其不超过 $D^{-2}$，只需 $L^2D\le r$。将 (24) 代入，$L^2D=L^{18/7}r^{-1/7}\le r$ 严格等价于 $L\le r^{4/9}$，即定理的尺度前提。

综上，$|S|^4/L^4\ll D^{-2}\log(2r)$。于是

$$|S|\ll LD^{-1/2}(\log(2r))^{1/4}=L(L^4/r)^{-1/14}(\log(2r))^{1/4}=r^{1/14}L^{5/7}(\log(2r))^{1/4}.$$

吸收对数损失即得 (5)。定理 C-R2-1 证毕。

## 3. 定理 C-R2-2：返回真实三次曲面驻点分支

### 3.1 定理陈述

对任意奇 $w$，固定整数 $m_1,m_2$，设 $I$ 为长度至多 $L$ 的任意整数区间。若 $1\le L\le r^{4/9}$，则

$$\boxed{\left|\sum_{m_3\in I}K_r(w;m_1,m_2,m_3)\right|\ll_\varepsilon r^{1/14+\varepsilon}L^{5/7}.}\tag{26}$$

### 3.2 验证真实分支的系数条件

使用已证 B1 的局部常性接口，将 $m_3$ 分成模 $2^{14}$ 的固定剩余类。在每个有效剩余类上，相位为 (1)。记 $\lambda=2^{12}/m_1$，$s=s_0+\lambda X$，则 $v_2(\lambda)=12$。

展开

$$ (A+4\sigma s^{3/2})^{2/3}=A^{2/3}\sum_{k\ge0}\binom{2/3}{k}(4\sigma/A)^k s^{3k/2}.\tag{27}$$

对于内层 $n$ 次 Taylor 系数，为 $s_0^{3k/2-n}\binom{3k/2}{n}\lambda^n$。由于 $v_2\binom{3k/2}{n}\ge-n-v_2(n!)$，且 $v_2(n!)\le n$，得到

$$v_2\left(\binom{3k/2}{n}\lambda^n\right)\ge10n.\tag{28}$$

外层二项式系数 $\binom{2/3}{k}\in\mathbb Z_2$，而 $4^k$ 保证外层级数收敛。故真实相位的 Taylor 系数满足 $v_2(c_n)\ge10n$。

对于四次系数，$k=1$ 项满足

$$v_2(c_{4,1})=v_2\binom{2/3}{1}+2+48+v_2\binom{3/2}{4}=1+2+48-7=44.$$

当 $k\ge2$ 为偶数时，$3k/2$ 是整数，故相应四次二项式系数为二进整数，整个贡献赋值至少为 $48+2k\ge52$。

当 $k\ge3$ 为奇数时，$v_2\binom{3k/2}{4}=-7$，对应贡献赋值至少为 $48+2k-7\ge47$。

因此 $k=1$ 提供唯一最低赋值项，$\boxed{v_2(c_4)=44}$。真实驻点分支完全满足 C-R2-1 的两个系数条件。

### 3.3 分支求和

每个固定低位剩余类内，$m_3$ 对应一个连续的 $\ell$ 区间，其长度至多 $L+1$。局部常振幅由上一轮 B1 的已证接口控制。有效剩余类及驻点分支数量为绝对常数，因此逐分支应用 (5)，得到

$$\left|\sum_{m_3\in I}K_r(w;m_1,m_2,m_3)\right|\ll_\varepsilon r^{1/14+\varepsilon}L^{5/7}.$$

有限小导子由点态界和调整隐常数处理。证毕。

### 3.4 与旧 Weyl 界的定量比较

令 $L=r^\beta$。旧 B1 的单坐标估计为

$$r^\varepsilon(Lr^{-1/40}+L^{7/8}r^{1/40}+L^{1/2}r^{1/8}).$$

三个指数分别为 $\beta-1/40$、$7\beta/8+1/40$、$\beta/2+1/8$，新界指数为 $5\beta/7+1/14$。原交互图表展示在 $1/4\le\beta\le4/9$ 的比较；精确比较公式为

$$\max(\beta-1/40,7\beta/8+1/40,\beta/2+1/8)-(5\beta/7+1/14).$$

例如在 $\beta=7/20$ 时，旧估计主导指数为 $53/160$，新估计指数为 $9/28$，局部净节省为 $11/1120$。

## 4. 定理 C-R2-3：Fejér 专用低导子支付推进

### 4.1 完整定理

在任务书全部冻结参数下，对任意 $H\le r\le H^{9/5}$、$r\mid Q$ 以及任意奇 $w$，有

$$\boxed{\frac{|T_r(w)|}{r}\ll_\varepsilon r^\varepsilon\frac{r^{25/14}}{H^{19/7}}.}\tag{29}$$

令 $r_1=2^{\lfloor(2878/1875)\log_2H\rfloor}$，则

$$\boxed{\sum_{\substack{r\mid Q\\2\le r\le r_1}}\frac{|T_r(w)|}{r}\ll_\varepsilon H^{2/75+\varepsilon}.}\tag{30}$$

### 4.2 Fejér 权完整消费

记实际频率半径 $P_r=rJ/Q$。注意

$$P_r\le r/(4H).\tag{31}$$

当 $P_r\le1$ 时，支撑内不存在非零本原频率，故 $T_r(w)=0$。下设 $P_r>1$。

由于 $r\le H^{9/5}$，有 $H\ge r^{5/9}$，故 $P_r\le r^{4/9}/4$。

Fejér 三角权具有精确层集表示

$$\omega_r(m_3)=\int_0^1\mathbf1_{\{\omega_r(m_3)>u\}}\,du.\tag{32}$$

每个层集都是中心整数区间，长度 $O(P_r)$。由于 (31) 预留常数余量，可以直接消费 C-R2-2。因此对固定 $m_1,m_2$，

$$\begin{aligned}
\left|\sum_{m_3\in\mathbb Z}\omega_r(m_3)K_r(w;\mathbf m)\right|&\le\int_0^1\left|\sum_{\omega_r(m_3)>u}K_r(w;\mathbf m)\right|du\\
&\ll_\varepsilon r^{1/14+\varepsilon}P_r^{5/7}.
\end{aligned}\tag{33}$$

其余两个坐标权均非负且至多为 $1$，有效支撑内共有 $O(P_r^2)$ 个 $(m_1,m_2)$。故

$$|T_r(w)|\ll_\varepsilon P_r^2r^{1/14+\varepsilon}P_r^{5/7}=r^{1/14+\varepsilon}P_r^{19/7}.$$

代入 $P_r\le r/(4H)$，得到

$$\frac{|T_r(w)|}{r}\ll_\varepsilon r^{-13/14+\varepsilon}(r/H)^{19/7}=r^\varepsilon r^{25/14}/H^{19/7}.$$

定理第一部分证毕。这里没有使用 A4 三维色散式，因此不需要调用其最高位模式归纳。全部频率直接包含在单坐标差分估计中；两次差分的零移位对角已经在 (18) 中支付。

### 4.3 新低导子截止

写 $r=H^a$。由 (29)，归一化导子贡献指数为

$$e_{\rm new}(a)=\frac{25}{14}a-\frac{19}{7}.\tag{34}$$

令它等于允许预算 $2/75$，解得

$$a_1=\frac{14}{25}(\frac{19}{7}+\frac2{75})=\frac{38}{25}+\frac{28}{1875}=\boxed{\frac{2878}{1875}}.$$

因此 $25a_1/14-19/7=2/75$ 精确成立。对于 $r\le r_1$，每个导子均满足原 SFR 预算；$r<H$ 时由 $P_r\le1$ 消失。全部导子数至多 $O(\log H)$，故累加得 (30)。定理 C-R2-3 证毕。

## 5. 精确指数账本

### 5.1 无条件新增收益（待独立审计）

$$a_0=1741/1140,\qquad a_1=2878/1875,\qquad \boxed{a_1-a_0=1103/142500>0}.$$

在旧截止 $a_0$ 处，新界的归一化指数为 $e_{\rm new}(a_0)=41/3192$。相对于原预算 $2/75$，严格余量为 $2/75-41/3192=1103/79800$。

| 消费项目 | 精确指数 |
|---|---:|
| 真实相位四次系数赋值 | $44$ |
| 双差分除步长后曲率赋值 | $47$ |
| 完整和导子指数 | $1/2$ |
| 单坐标导子因子 | $1/14$ |
| 单坐标长度指数 | $5/7$ |
| 单坐标适用半径 | $4/9$ |
| 三坐标 Fejér 长度指数 | $19/7$ |
| 归一化导子因子 | $25/14$ |
| 旧低导子截止 | $1741/1140$ |
| 新低导子截止 | $2878/1875$ |
| 截止净推进 | $1103/142500$ |
| 实际八阶矩指数收益 | $0$ |

### 5.2 差分阶段消费账本

| 分支 | 支付方式 | 本窗结论 |
|---|---|---|
| 第一次零移位 | $D_1^{-2}$ | 已给证明 |
| 第二次零移位 | $D_2^{-1}$ | 已给证明 |
| 双差分非零移位 | 完整和平方根界 | 已给证明 |
| 差分步长高赋值 | 二进赋值加权平均 (21) | 已给证明 |
| 有效导子过小 | $Lq_{a,b}^{-1/2}$ | 已给证明 |
| 区间边界 | Fourier 完成 | 已给证明 |
| 驻点分支振幅 | 冻结 B1 局部常性 | 既有接口 |
| Fejér 三角权 | 正层集分解 | 已给证明 |
| 奇乘子一致性 | 曲率赋值不依赖具体奇乘子 | 已给证明 |
| 模近径向 | 未剔除，仍包含于原频率和 | 完整保留 |
| 高导子主控 | 超出新截止后仍未闭合 | 待证 |

## 6. 更新后的唯一剩余 SFR 靶心

利用新截止 $r_1=2^{\lfloor(2878/1875)\log_2H\rfloor}$，原窗口 C 高导子命题现在可以严格替换为以下未证叶（以前述新定理审计通过为前提）：

$$\boxed{\max_{\substack{r\mid Q,\ r>r_1\\w\bmod r\ {\rm odd}}}\frac{|T_r(w)|}{r}\ll_\varepsilon H^{2/75+\varepsilon}.}\tag{C-R2-HIGH}$$

本轮没有通过改变 Fejér 权、放宽奇乘子量词或排除特殊方向获得截止推进；没有重新开启已被 C2 排除的纯跨导子抵消路径。

### 6.1 条件性完整返回

如果 C-R2-HIGH 成立，则由 (30) 及导子数的对数损失，

$$\frac14+\sum_{\substack{r\mid Q\\r\ge2}}\frac{T_r(w)}r\ll_\varepsilon H^{2/75+\varepsilon}.$$

调用冻结的 Fejér 正权返回，

$$R_F(t;H)\ll_\varepsilon H^{1/3+2/75+\varepsilon}=H^{9/25+\varepsilon}.$$

继而依冻结全局返回，

$$\delta_{\rm net}=\frac{1-2(9/25)}{28}=\frac1{100}.$$

得到纯立方临界尺度下的条件性阶段目标 $E_{4,X^3}(A)\ll_\varepsilon M^\varepsilon N^{599/100}$。

完整消费链：C-R2-1（双差分完成界）→ C-R2-2（驻点分支不完全和）→ C-R2-3（低导子支付）；再加未证 C-R2-HIGH → SFR-high → $R_F(t;H)\ll H^{9/25+\varepsilon}$ → $E_{4,X^3}(A)\ll M^\varepsilon N^{5.99}$。此处没有新增全局收益；不推广至一般三次多项式，也不声称 D3-LV2 已证。

## 7. 停损边界、失败路线及定量障碍

本轮证明的主要适用限制为 $L\le r^{4/9}$。在顶导子 $r=Q$ 上，实际 Fejér 半径达到 $L\asymp r^{5/8}$，超过本轮参数优化的适用范围。双差分完成估计中的第二项 $\sqrt{p_1p_2/r}$ 不能在原优化参数下继续被 $D^{-2}$ 吸收。

即使暂时忽略这一限制，将 (29) 非法外推到 $r=H^{8/3}$，所得归一化指数仍为

$$\frac{25}{14}\frac83-\frac{19}{7}=\frac{43}{21},$$

远大于目标 $2/75$。

所以当前方法本质上仍是单坐标抵消工具，无法单独解决顶导子需要的多坐标耦合抵消。双差分机制提升低导子支付范围，并未解决主要的顶导子数学困难。不能将前者记作全局正指数收益，也不能据此宣布 SFR-high 已证。纯跨导子抵消已由既有 C2 排除为统一上确界的幂次改进捷径，本轮未重开；没有新增渐近反例、计算实验或其他失败分支。

## 8. 最终可消费登记

已读取本轮任务书原始 Markdown、Atlas 第二次攻坚转录及独立终审报告。使用了指定上一轮证明中的相关接口，没有重新执行历史审计；此前指定的长篇 A/C 输出只使用了与本轮有关的接口，没有进行全文重新审计。本轮为纸笔证明，不执行 Lean 编译或新增数值实验。所有新定理仍须管理端独立审核后正式入库。

```yaml
batch: CMR-D3-LV2-TARGETED-R2-20261202
window: C
status: PARTIAL_CONSUMABLE
audit_status: AWAITING_INDEPENDENT_AUDIT

submitted_unconditional_theorems:
  - C_R2_1_double_difference_curvature_bound
  - C_R2_2_stationary_branch_incomplete_sum
  - C_R2_3_fejer_low_conductor_extension

proof_inputs:
  - frozen_B1_stationary_branch_local_constancy
  - frozen_B1_pointwise_bound
  - frozen_Fejer_weight_definition
  - frozen_global_return_interface

local_parameters:
  fourth_taylor_coefficient_v2: 44
  normalized_double_difference_curvature_v2: 47
  complete_sum_exponent: 1/2
  incomplete_sum_modulus_exponent: 1/14
  incomplete_sum_length_exponent: 5/7
  maximum_frequency_radius_exponent: 4/9

fejer_bound:
  normalized_conductor_exponent: 25/14
  height_denominator_exponent: 19/7
  applicable_conductor_height_exponent: 9/5

conductor_cutoff:
  previous: 1741/1140
  new: 2878/1875
  gain: 1103/142500

old_cutoff_new_budget:
  normalized_exponent: 41/3192
  strict_budget_margin: 1103/79800

remaining_leaf:
  name: C-R2-HIGH
  lower_conductor_cutoff: 2878/1875
  upper_conductor_cutoff: 8/3
  required_normalized_bound: H^(2/75+epsilon)
  uniform_in_odd_w: true
  proved: false

target_exponent_gain: 0
conditional_target_exponent_gain: 1/100

SFR_high_proved: false
D3_LV2_proved: false
E4_5_99_proved: false

modular_near_radial_retained: true
current_batch_other_windows_read: false
expert_called: false
hash_verification_performed: false
Lean_compiled: false
new_numerical_experiments: false
evidence_zip_required: false
repository_modified: false
project_database_modified: false
independent_audit_passed: false
automatic_next_round: false
```

本轮最终交付：三个相互衔接的无条件数学定理证明候选，核心新增机制为二进解析相位的双差分曲率刚性及完整和平方根控制。支付范围由 $H^{1741/1140}$ 推进至 $H^{2878/1875}$，最终高导子主控仍未闭合，实际全局指数收益维持为零。依补充交付指令仅归档本窗成果，不修改项目数据库或中央调度状态，不自行续轮。

# END TARGETED-R2 WINDOW C
