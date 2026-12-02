# TARGETED-R2 — WINDOW B

批次：`CMR-D3-LV2-TARGETED-R2-20261202`

- Window: B
- Outcome: `PARTIAL_CONSUMABLE`
- Audit status: `AWAITING_INDEPENDENT_AUDIT`
- `target_exponent_gain = 0`
- `conditional_target_exponent_gain = 1/100`

归档说明：本文件复用本轮已交付的 B1—B3 定理、证明与消费预算，将原报告中的图形界面换成公式、表格及文字。没有重新开展数学推理、独立审计或计算实验。以下 PROVED 表示研究窗口提交的证明状态，不表示管理端已验收。

本轮得到一个新的无条件可消费估计：双非零坐标模式的双端物理核—二元二次型联合计数定理。该定理不再使用 Atlas 证明中的单曲面主动坐标纤维估计，而是对完成 b 求和后的两个物理端点同时实施区间核定位，并利用两个活跃坐标之间的整数二次型约束。在一个此前未支付的明确模式区域内，相关和估计指数相对于 Atlas 原层界下降 1/4。目前尚未取得全部跨模式抵消所需的估计，不将局部收益记为全局八阶矩收益。

## 一、研究输入与冻结预算

本轮读取的任务和既有资料：

- [窗口 B 完整任务书](https://docs.google.com/document/d/1DmhJHXRIdlGsTHqok-fT2XwiU7jxY2gZ/edit)
- [专家第一次攻坚转录](https://drive.google.com/file/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/view)
- [Atlas 第二次攻坚转录](https://drive.google.com/file/d/1ZDHpgs_2vannXUD3SAU5R_2LM0OPg7gR/view)
- [Atlas 第二次攻坚终审报告](https://drive.google.com/file/d/13DW78Wg3tRLrhRC4KQM7H-YAkQ5mDVGs/view)
- [指定 A 窗既有证明](https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view)
- [指定 C 窗半模卷积恒等式](https://drive.google.com/file/d/1WOCewVzihB4Z9bMJw6QDavmfuQ63JeXW/view)

任务书最初通过 Docs 接口读取时有两个公式未被提取，随后已通过原始 Markdown 文件取得完整公式。

冻结定义：纯立方临界 $M\asymp N^2$，$F(\mathbf x)=x_1^3+2x_2^3+4x_3^3$，$r=2^j$，$e_r(u)=\exp(2\pi iu/r)$。奇数 $w$ 的曲面 $\Omega_r(w)$ 是模 $r$ 的全奇三元组且 $F(\mathbf x)\equiv w^3\pmod r$。本原频率 $K_r(w;\mathbf m)=r^{-1}\sum_{\mathbf x\in\Omega_r(w)}e_r(\mathbf m\cdot\mathbf x)$，非本原频率置零。$j\ge2$ 时仅 $m_1$ 奇有贡献。

$$r=2^j,\qquad R=r^{5/8},\qquad L=L_*=\max(1,\lfloor R/8\rfloor),\qquad P=r/R=r^{3/8}.$$

$B\subset[-R,R]^3$ 为任意轴平行整数盒；$\rho_L(\mathbf b)=\prod_i(1-|b_i|/L)_+$，$\mathbf e=(r/2,0,0)$，约化域 $\mathscr T_r=(\mathbb Z/(r/2))\times(\mathbb Z/r)^2$。

$$H_r(w;\mathbf a,\mathbf t)=\sum_{\mathbf m\bmod r}K_r(w;\mathbf m+\mathbf a)\overline{K_r(w;\mathbf m)}e_r(-\mathbf m\cdot\mathbf t),$$
$$W_B(\mathbf a,\mathbf t)=\sum_{\substack{\mathbf m\in B\cap(B-\mathbf a)\\m_1\text{ 奇}}}e_r(\mathbf m\cdot\mathbf t),$$
$$U_L(\mathbf t)=\frac2{r^3}\sum_{\substack{\mathbf b\ne0\\|b_i|<L}}\rho_L(\mathbf b)W_B(8\mathbf b,\mathbf t)H_r(w;8\mathbf b,\mathbf t).$$

A7 精确恒等式：

$$H_r(w;\mathbf a,\mathbf t)=\frac r2\sum_{\mathbf x\in\Omega_r(w)}e_r(\mathbf a\cdot\mathbf x)[1_{\Omega_r(w)}(\mathbf x-\mathbf t)-1_{\Omega_r(w)}(\mathbf x-\mathbf t+\mathbf e)].$$

A4 外因子 $R^3/L_*^3=O(1)$。普通模式 $2\le v\le j-2$ 必须三个 $t_i$ 均偶，加权最小赋值 $v=\min(v_2(t_1),1+v_2(t_2),2+v_2(t_3),j)$ 恰在两个坐标取得；$v_2(0)=\infty$。$\mathscr T(v,s)$ 表示该层约化域内非零坐标数为 $s=2,3$ 的模式。对角已支付；最高位在严格较小导子归纳下已支付。Atlas 已审计层界（$4\le v\le j-2$）为

$$\sum_{\mathbf t\in\mathscr T(v,s)}|U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon R^{3-s}\frac{L(L+2^v)}r(r/2^v)^s.$$

本窗口唯一完整目标仍是

$$\boxed{\operatorname{Re}\sum_{s=2}^3\sum_{\substack{4\le v\le j-2\\v<\alpha_s j}}\sum_{\mathbf t\in\mathscr T(v,s)}U_L(\mathbf t)\ll_\varepsilon r^{101/50+\varepsilon}.}\tag{B0}$$

其中 $\alpha_2=171/400,\alpha_3=41/100$。不处理 $v=2,3$，不删除模近径向贡献。

## 二、新定理 B1：双非零坐标近物理模式的二次型节省

状态：PROVED（研究窗口自证，AWAITING_INDEPENDENT_AUDIT）。

### 2.1 定理陈述

令 $p=r/8$，$|\xi|_p=\min_{k\in\mathbb Z}|\xi-kp|$。对 $P\le T\le r/32$，定义

$$\mathscr T_{\rm near}(v,2;T)=\{\mathbf t\in\mathscr T(v,2):\max_i|t_i|_p\le T\}.$$

对于 $4\le v\le\lfloor j/3\rfloor$，一致于所有奇数 $w$、所有允许盒 $B$，有

$$\boxed{\sum_{\mathbf t\in\mathscr T_{\rm near}(v,2;T)}|U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon R^4 2^{-2v}(1+T^3/r).}\tag{B1}$$

特别地，取 $T=P=r^{3/8}$，得到

$$\boxed{\sum_{\mathbf t\in\mathscr T_{\rm near}(v,2;P)}|U_L(\mathbf t)|\ll_\varepsilon r^{21/8+\varepsilon}2^{-2v}.}\tag{B2}$$

Atlas 同一赋值区间的完整二坐标层估计为 $r^{23/8+\varepsilon}2^{-2v}$。新旧可用上界指数差为 $23/8-21/8=1/4$，仅限上述子集，并非整个层。

### 2.2 第一步：保留完整平移求和，构造双端核

写 $B=I_1\times I_2\times I_3$。暂补入 $\mathbf b=0$，记

$$\widetilde U_L(\mathbf t)=\frac2{r^3}\sum_{\mathbf b}\rho_L(\mathbf b)W_B(8\mathbf b,\mathbf t)H_r(w;8\mathbf b,\mathbf t).$$

定义三个一维双端核

$$G_i(x,y)=\sum_{\substack{m,n\in I_i\\ n\equiv m\pmod8\\m\text{ 奇，若 }i=1}}\left(1-\frac{|n-m|}{8L}\right)_+e_r(nx-my).\tag{B3}$$

第一坐标中 $n$ 的奇性自动保证。利用 A7，作变量替换 $n=m+8b,y=x-t$，得到

$$\boxed{\widetilde U_L(\mathbf t)=\frac1{r^2}\sum_{\mathbf x\in\Omega_r(w)}\prod_{i=1}^3G_i(x_i,x_i-t_i)[1_{\Omega_r(w)}(\mathbf x-\mathbf t)-1_{\Omega_r(w)}(\mathbf x-\mathbf t+\mathbf e)].}\tag{B4}$$

这里保留全部平移及频率端点，无整数共线或模径向剔除。

令 $D(u)=\min(R,\|8u/r\|^{-1})$，零分母时取 $R$。则

$$\boxed{|G_i(x,y)|\ll D(x)D(y).}\tag{B5}$$

证明：固定模 8 剩余类，写 $m=h+8a,n=h+8b$，$a,b$ 属于长度 $O(R)$ 的整数区间 $J$。使用三角权的精确滑动窗口表示

$$\left(1-\frac{|a-b|}{L}\right)_+=\frac1L\sum_{\ell\in\mathbb Z}1_{[\ell,\ell+L-1]}(a)1_{[\ell,\ell+L-1]}(b).$$

该剩余类双端核等于

$$\frac{e_r(h(x-y))}{L}\sum_\ell\left(\sum_{b\in J_\ell}e_r(8bx)\right)\left(\sum_{a\in J_\ell}e_r(-8ay)\right),$$

其中 $J_\ell=J\cap[\ell,\ell+L-1]$。非空的 $J_\ell$ 只有 $O(R+L)$ 个，每个均为整数区间。几何级数估计给出 $|\sum_{a\in J_\ell}e_r(8au)|\ll D(u)$。因为 $(R+L)/L\ll1$，对至多八个剩余类求和即得 B5。证毕。

关键变化是同时获得两个端点的定位核，而非 Atlas 的单端点 $P_L(x_i-\delta_it_i)$。没有额外 CS 因子。

### 2.3 第二步：模 r/8 折叠及非零活跃差值

固定一层 $v$ 以及两个活跃坐标 $i,k$，剩余坐标为 $h$。记 $c_1=1,c_2=2,c_3=4$，$e_i=i-1$。由于 $s=2$ 且加权最小赋值恰在两个坐标达到，

$$v_2(c_it_i)=v_2(c_kt_k)=v.\tag{B6}$$

将物理坐标折叠至模 $p=2^{j-3}$ 的中心代表元。每个折叠坐标及约化 Fourier 模式的模 $r$ 提升重数均为绝对有界。$v\le j/3$ 保证对充分大的 $j$ 折叠不消除精确赋值。记两个活跃差值的中心代表元为 $d_i,d_k$，则 $0<|d_i|,|d_k|\le T$，且

$$v_2(c_id_i)=v_2(c_kd_k)=v.\tag{B7}$$

可选整数提升使 $x_i-y_i=d_i,x_k-y_k=d_k,x_h=y_h$。具体先取 $x_i,x_k$ 中心代表元，再令 $y_i=x_i-d_i,y_k=x_k-d_k$。若发生边界绕回，因 $T\le p/4$，提升后坐标绝对值与中心代表元绝对值仍相差至多绝对常数倍，故核界仍可用。

A7 中两符号分支折叠后均满足

$$F(\mathbf x)\equiv F(\mathbf y)\equiv w^3\pmod p.\tag{B8}$$

因为 $\mathbf e\equiv0\pmod p$。两符号分支分别纳入上界，不假设抵消。固定 $x_i,x_k$ 后，共享坐标满足

$$c_hx_h^3\equiv w^3-c_ix_i^3-c_kx_k^3\pmod p.$$

奇单位立方映射为双射且 $c_h\in\{1,2,4\}$，故 $x_h\bmod p$ 至多四解。共享坐标无自由长度因子。

### 2.4 第三步：非齐次二元二次型与零右端排除

令 $z_i=x_i+y_i,z_k=x_k+y_k$。使用 $4(x^3-y^3)=(x-y)(3(x+y)^2+(x-y)^2)$，由 B8 得

$$3c_id_iz_i^2+3c_kd_kz_k^2+c_id_i^3+c_kd_k^3\equiv0\pmod{4p}.$$

令 $A_i=c_id_i/2^v,A_k=c_kd_k/2^v,C=(c_id_i^3+c_kd_k^3)/2^v$。$A_i,A_k$ 为非零奇整数。合法端点对均落在整数方程族

$$\boxed{3A_iz_i^2+3A_kz_k^2=2^{j-1-v}n-C,\qquad n\in\mathbb Z.}\tag{B9}$$

必须排除右端为零。两个三次项分别具有二进赋值 $3v-2e_i,3v-2e_k$，因 $i\ne k$ 不会抵消，故 $v_2(C)=2v-2\max(e_i,e_k)\le2v-2<j-1-v$（$3v\le j$）。所以 $C\not\equiv0\pmod{2^{j-1-v}}$，每个 $n$ 都满足

$$\boxed{2^{j-1-v}n-C\ne0.}\tag{B10}$$

即使二次型有理可分裂，也不会出现零右端直线族。

### 2.5 第四步：统一二元二次型整数点估计

辅助引理：设 $a,b,n$ 为非零整数，其绝对值以及未知数 $|X|,|Y|$ 均被固定次幂 $r^C$ 控制，则 $aX^2+bY^2=n$ 在上述高度范围内的整数解数为

$$O_{\varepsilon,C}(r^\varepsilon).\tag{B11}$$

证明：乘以 $a$ 化为 $(aX)^2-DY^2=an$，$D=-ab$。若 $D$ 为非零整数平方，分解 $(aX-\sqrt D\,Y)(aX+\sqrt D\,Y)=an$。因为 $an\ne0$，整数除数界给出 B11。

若 $D$ 不是平方，考虑二次数域 $K=\mathbb Q(\sqrt D)$ 的代数整数 $\gamma=aX+\sqrt D\,Y$，范数 $N_{K/\mathbb Q}(\gamma)=an\ne0$。范数 $|an|$ 的整理想数至多 $\tau(|an|)^2=r^{o(1)}$，因为每个有理素数在二次数域中至多有两个不同素理想因子。固定主理想的生成元相差一个单位。虚二次数域单位数绝对有界；实二次数域的两个实嵌入绝对值均被 $r^{O_C(1)}$ 控制，范数非零整数又给出每个嵌入 $r^{-O_C(1)}$ 下界。实二次单位非平凡对数间距有统一正常数下界，故满足高度限制的单位倍数只有 $O_C(\log r)$ 个。总解数 $\ll_C\tau(|an|)^2\log(2r)\ll_{\varepsilon,C}r^\varepsilon$。证毕。

将 B11 用于 B9，B10 保证适用。

### 2.6 第五步：跨模式联合二进区间计数

对两个活跃坐标的两个端点二进分层。记 $X_i\asymp\max(P,|x_i|)$，$Y_i\asymp\max(P,|y_i|)$，$V_i=\max(X_i,Y_i)$，$u_i=\min(X_i,Y_i)$；坐标 $k$ 同理。所有尺度不小于 $P$，每个只有 $O(\log r)$ 种选择。

由 $|x_i-y_i|\le T$：若 $V_i\gg T$，则 $u_i\asymp V_i$；否则 $V_i\ll T$，且 $u_i\ge P$。设 $M_i=\min(T,V_i),M_k=\min(T,V_k)$。差值精确赋值条件给出当前块的差值选择总数

$$\ll M_iM_k2^{-2v}.\tag{B12}$$

系数 $c_i,c_k$ 的固定倍数并入常数。固定差值后 $|z_i|\ll V_i,|z_k|\ll V_k$，B9 的整数右端参数 $n$ 选择数至多

$$\ll 1+\frac{M_iV_i^2+M_kV_k^2}{r}.\tag{B13}$$

分母是 $r$ 而非 $r/2^v$，因为二次型系数也除以 $2^v$。结合 B10、B11、B12、B13 及共享坐标常数解，整个尺度块端点对数为

$$\boxed{\#\mathcal P_{\rm block}\ll_\varepsilon r^\varepsilon M_iM_k2^{-2v}\left(1+\frac{M_iV_i^2+M_kV_k^2}{r}\right).}\tag{B14}$$

这是整个模式块的联合整数计数，不是对每个完整相关和调用 A17。

### 2.7 第六步：双端核尾部与归一化预算

由 B5，$|G_i(x_i,y_i)|\ll r^2/(V_iu_i)$，$|G_k(x_k,y_k)|\ll r^2/(V_ku_k)$，共享坐标 $|G_h(x_h,y_h)|\ll R^2$。乘 B4 外因子 $r^{-2}$，每个端点对权重为

$$\frac{r^2R^2}{V_iu_iV_ku_k}.\tag{B15}$$

记 $D_i=M_i/(V_iu_i),D_k=M_k/(V_ku_k)$。有

$$D_i\ll P^{-1},\tag{B16}$$
$$D_iM_iV_i^2\ll T^3/P.\tag{B17}$$

B17 证明：$V_i\ll T$ 时 $D_iM_iV_i^2=M_i^2V_i/u_i\ll T^3/P$；$V_i\gg T$ 时 $u_i\asymp V_i$，故该量 $\ll T^2\le T^3/P$。坐标 $k$ 同理。

B14 乘 B15 并用 B16、B17，尺度块预算为

$$\begin{aligned}&\ll_\varepsilon r^{2+\varepsilon}R^2 2^{-2v} D_iD_k\left(1+\frac{M_iV_i^2+M_kV_k^2}{r}\right)\\&\ll_\varepsilon r^{2+\varepsilon}R^2 2^{-2v}P^{-2}(1+T^3/r).\end{aligned}$$

因 $r^2R^2P^{-2}=R^4$，求和所有尺度仅损失 $O((\log r)^4)$，故

$$\boxed{\sum_{\mathbf t\in\mathscr T_{\rm near}(v,2;T)}|\widetilde U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon R^4 2^{-2v}(1+T^3/r).}\tag{B18}$$

此处覆盖物理端点全部尺度而非仅主瓣；大端点及绕回已计入。

### 2.8 第七步：扣除临时补入的零平移

$$\widetilde U_L(\mathbf t)-U_L(\mathbf t)=\frac2{r^3}W_B(0,\mathbf t)H_r(w;0,\mathbf t).$$

由已审计 A5 交集估计，$v\ge4$ 时 $|H_r(w;0,\mathbf t)|\ll r^2 2^v$。二坐标模式的 Fourier 核调和和界为 $\sum_{\mathbf t\in\mathscr T(v,2)}|W_B(0,\mathbf t)|\ll_\varepsilon r^\varepsilon R(r/2^v)^2$。于是

$$\begin{aligned}\sum_{\mathbf t\in\mathscr T(v,2)}|\widetilde U_L(\mathbf t)-U_L(\mathbf t)|&\ll_\varepsilon r^\varepsilon\frac{2^v}r R(r/2^v)^2\\&\ll_\varepsilon r^{13/8+\varepsilon}2^{-v}.\end{aligned}\tag{B19}$$

$v\le j/3$ 时严格小于 B18 预算。B1 成立。取 $T=P=r^{3/8}$，$R^4=r^{5/2}$ 且 $1+P^3/r\ll r^{1/8}$，得到 B2。Q.E.D.

## 三、定理 B1 的精确消费范围

令 $\beta=v/j$。$T=P$ 时新指数 $\lambda_{\rm new}(\beta)=21/8-2\beta$；Atlas 完整层旧指数 $\lambda_{\rm Atlas}(\beta)=23/8-2\beta$。令新界不超过 $101/50$，解得 $\beta\ge121/400$。因此新增已支付区域为

$$\boxed{s=2,\quad 121j/400\le v\le j/3,\quad v\ge4,\quad \max_i|t_i|_{r/8}\le r^{3/8}.}\tag{B20}$$

$1/3<171/400$，故严格位于 Atlas 未支付部分内。

| 环节 | 指数或损失 |
|---|---:|
| 双端核滑动窗口外因子 | 0 |
| 模 r/8 折叠重数 | 0 |
| 精确 A7 归一化 | -2 |
| 共享坐标核 | 5/4 |
| 二次型整数点估计 | ε |
| 主尺度模提升值数量 | 1/8 |
| 最终新相关和指数 | 21/8-2β |
| Atlas 原完整层指数 | 23/8-2β |
| 新旧上界指数差 | 1/4 |
| 三维色散外因子 | 0 |
| 目标相关和指数 | 101/50 |

| v/j | Atlas 原界 | B1 新界 | 新界目标余量 |
|---:|---:|---:|---:|
| 0.3025 | 2.2700 | 2.0200 | 0 |
| 0.3100 | 2.2550 | 2.0050 | 0.0150 |
| 0.3200 | 2.2350 | 1.9850 | 0.0350 |
| 1/3 | 2.2083 | 1.9583 | 0.0617 |

B1 允许 $T=r^\tau,\tau\ge3/8$，指数 $5/2-2\beta+\max(0,3\tau-1)=3/2+3\tau-2\beta$。因此可扩大到

$$\boxed{3/8\le\tau\le(13/25+2\beta)/3,\quad121/400\le\beta\le1/3.}\tag{B21}$$

例如 $\beta=1/3$ 时半径指数可升至 $89/225\approx0.395556$。这是同一定理直接消费，不另登记突破。

## 四、新定理 B2：分裂二次型退化的高赋值控制

状态：PROVED（研究窗口自证，AWAITING_INDEPENDENT_AUDIT）。

B1 的 $v\le j/3$ 限制来自零右端排除。下面不再要求该限制，而直接支付零右端产生的分裂二次型。

### 4.1 定理陈述

沿用 B1 全部定义。对于 $4\le v<\alpha_2j$，$\max(P,2^v)\le T\le r/32$，一致地有

$$\boxed{\begin{aligned}&\sum_{\mathbf t\in\mathscr T_{\rm near}(v,2;T)}|U_L(\mathbf t)|\\&\quad\ll_\varepsilon r^\varepsilon\left[R^4 2^{-2v}(1+T^3/r)+\frac{r^{13/4}2^{-2v}}{\max(P,2^{3v}/T^2)}\right].\end{aligned}}\tag{B22}$$

第一项为非零右端二次型预算，第二项完整包含零右端分裂二次型退化。

### 4.2 非零右端部分

对于 B9 中 $2^{j-1-v}n-C\ne0$ 的全部端点对，B1 第四至第六步仍有效。原来的 $v\le j/3$ 仅用于排除零右端；现在单独分离零右端，非零右端不再需要该假设。即使 $P<2^v$，只要尺度块非空，两个活跃差值均非零，便有 $V_i,V_k\gg2^v$，所以 B12 仍成立。全部非零右端贡献为

$$\ll_\varepsilon r^\varepsilon R^4 2^{-2v}(1+T^3/r).\tag{B23}$$

### 4.3 零右端强制平方类结构

现在考虑 $2^{j-1-v}n-C=0$。B9 成为

$$A_i z_i^2+A_k z_k^2=0.\tag{B24}$$

由于 $v\ge4$，两个活跃差值都被 4 整除，物理端点为奇数，$z_i=2x_i-d_i\equiv2\pmod4$，坐标 $k$ 同理；所以二者均非零。由 B24，$-A_i/A_k=(z_k/z_i)^2$，故系数必须异号，绝对值具有同一无平方因子部分。当前尺度块中 $|A_i|\ll M_i2^{-v},|A_k|\ll M_k2^{-v}$。允许系数对总数至多

$$\begin{aligned}&\ll\sum_{d\text{ 无平方因子}}(M_i/(2^vd))^{1/2}(M_k/(2^vd))^{1/2}\\&\ll_\varepsilon r^\varepsilon2^{-v}\sqrt{M_iM_k}.\end{aligned}\tag{B25}$$

固定系数对后 B24 仅有两条过原点的有理直线。固定差值 $d_i,d_k$，任一活跃坐标端点可确定对应中点，再由直线关系确定另一个中点，因此端点对数至多

$$O(\min(u_i,u_k)).\tag{B26}$$

共享坐标仍由曲面方程确定，至多常数个选择。仅用 B25、B26 尚不足够，下面利用三次常数项非零性产生额外尺度约束。

### 4.4 三次常数项迫使至少一个较小端点离开主瓣

由定义

$$C=A_id_i^2+A_kd_k^2=2^{2v}(A_i^3/c_i^2+A_k^3/c_k^2).$$

$A_i,A_k$ 均为奇数，$c_i,c_k$ 为不同二次幂，括号中两个有理数具有不同二进赋值，故其和不为零；分母均整除 16，所以

$$\boxed{|C|\gg2^{2v}.}\tag{B27}$$

另一方面，$z_i^2-d_i^2=4x_iy_i$。结合 B24 得精确恒等式

$$C=-4(A_ix_iy_i+A_kx_ky_k).\tag{B28}$$

由 B27、B28，

$$2^{3v}\ll M_iV_iu_i+M_kV_ku_k.\tag{B29}$$

因此至少有一个坐标 $a\in\{i,k\}$ 满足 $M_aV_au_a\gg2^{3v}$。若 $V_a\ll T$，用 $M_a\le T$ 得 $u_a\gg2^{3v}/T^2$。若 $V_a\gg T$，由 $|x_a-y_a|\le T$，$u_a\asymp V_a\gg T$，而 $T\ge2^v$ 保证 $T\ge2^{3v}/T^2$。综上

$$\boxed{\max(u_i,u_k)\gg\max(P,2^{3v}/T^2).}\tag{B30}$$

这不是单纯模驻点消失条件，而是零右端退化与物理双端区间核之间的实际算术耦合。

### 4.5 退化项的完整权重预算

结合 B25、B26、B15，尺度块零右端贡献至多

$$\begin{aligned}&\ll_\varepsilon r^{2+\varepsilon}R^2 2^{-v}\frac{\sqrt{M_iM_k}\min(u_i,u_k)}{V_iV_ku_iu_k}\\&\ll_\varepsilon r^{2+\varepsilon}R^2 2^{-v}\frac1{\sqrt{V_iV_k}\max(u_i,u_k)}.\end{aligned}$$

两个活跃差值非零且满足 B7，故 $V_i,V_k\gg2^v$。再用 B30，得到

$$\boxed{\ll_\varepsilon\frac{r^{2+\varepsilon}R^2 2^{-2v}}{\max(P,2^{3v}/T^2)}.}\tag{B31}$$

其中 $r^2R^2=r^{13/4}$。对全部尺度块求和仅对数损失。零平移扣除项仍满足 B19，且被 B23 吸收。B23 与 B31 相加即 B22。Q.E.D.

## 五、定理 B2 的新增消费区域

令 $\beta=v/j,T=r^\tau$。B2 的两个指数分别为

$$\lambda_{\rm nd}=3/2+3\tau-2\beta,\qquad \lambda_{\rm split}=13/4-2\beta-\max(3/8,3\beta-2\tau).$$

对于 $41/100\le\beta<171/400$，选择

$$\boxed{\tau=\frac52\beta-\frac{123}{200}.}\tag{B32}$$

此时 $\tau\ge\beta\ge3/8$，且 $3\beta-2\tau=123/100-2\beta\ge3/8$。零右端退化指数恰为

$$\lambda_{\rm split}=13/4-5\beta+2\tau=13/4-123/100=101/50.$$

非退化部分指数为 $\lambda_{\rm nd}=(11/2)\beta-69/200$，在 $\beta<171/400$ 上不超过 $321/160=2.00625<2.02$，至少留有 $101/50-321/160=11/800$ 的严格幂余量。

于是第二个新增已支付区域为

$$\boxed{s=2,\quad41j/100\le v<171j/400,\quad\max_i|t_i|_{r/8}\le r^{-123/200}2^{5v/2}.}\tag{B33}$$

此次支付包含全部分裂平方类及零右端二次型，不需要非退化假设。分裂退化项恰达到预算，不留固定幂余量。

### 5.1 非分裂模式的额外消费

若 $-A_i/A_k\notin\mathbb Q^2$，则 B24 没有允许解，B2 第二项完全不存在。因此对于全部 $121/400\le\beta<171/400$，只要 $\max(P,2^v)\le T\le r^{(13/25+2\beta)/3}$，相应非分裂近物理模式也已支付。为剩余 $1/3<\beta<41/100$ 区间提供严格分支削减：在这一近物理区域中，真正未支付的只剩可能出现零右端的分裂二次型模式，而非整个二坐标模式集。

## 六、新定理 B3：远物理模式的联合端点计数

状态：PROVED（研究窗口自证，AWAITING_INDEPENDENT_AUDIT），覆盖二坐标及三坐标普通模式。

前两个定理处理近物理模式。现在从相反方向支付远物理尾部，不使用二次型非退化假设。

### 6.1 定义及定理

定义折叠后的活跃坐标数 $\sigma(\mathbf t)=\#\{i:t_i\not\equiv0\pmod{r/8}\}$。对 $4\le v<\alpha_sj$ 普通模式，由双最小赋值条件有 $2\le\sigma(\mathbf t)\le s$。定义远模式集合

$$\mathscr T_{\rm far}(v,s,\sigma;T)=\{\mathbf t\in\mathscr T(v,s):\sigma(\mathbf t)=\sigma,\ \max_i|t_i|_{r/8}\ge T\}.$$

对于 $P\le T\le r/16$，统一估计

$$\boxed{\sum_{\mathbf t\in\mathscr T_{\rm far}(v,s,2;T)}|U_L(\mathbf t)|\ll_\varepsilon\frac{r^{13/4+\varepsilon}}{T2^v}.}\tag{B34}$$

以及

$$\boxed{\sum_{\mathbf t\in\mathscr T_{\rm far}(v,3,3;T)}|U_L(\mathbf t)|\ll_\varepsilon\frac{r^{4+\varepsilon}}{T2^{2v}}(P^{-1}+2^{-v}).}\tag{B35}$$

两估计均覆盖模近径向及其他可能的退化端点。

### 6.2 证明：折叠后只有两个活跃坐标

继续使用 B4 精确双端核表示。折叠后两个活跃坐标 $i,k$，共享坐标 $h$。活跃坐标的端点尺度分别记为 $(V_i,u_i),(V_k,u_k)$，$V$ 为较大尺度、$u$ 为较小尺度；共享坐标尺度 $Z\ge P$。两个活跃差值非零且满足二进整除条件，故

$$V_i,V_k\gg\max(P,2^v).\tag{B36}$$

远模式定义给出

$$\max(V_i,V_k)\gg T.\tag{B37}$$

双端核及归一化后的单个端点对权重为

$$\ll\frac{r^4}{V_iu_iV_ku_kZ^2}.\tag{B38}$$

**情形 I：两个较小端点位于同一个曲面点。**

不妨均属于 $\mathbf x$。先选 $x_i,x_k$，共 $O(u_iu_k)$ 种；曲面方程确定共享坐标 $x_h=y_h$，只有常数个可能值。再选择 $\mathbf y$ 中尺度较小的一个活跃坐标，由同余条件合法选择数至多 $O(\min(V_i,V_k)/2^v)$。最后一个坐标由另一曲面方程确定。端点对数至多 $\ll u_iu_k\min(V_i,V_k)/2^v$。乘 B38 得

$$\ll\frac{r^4}{Z^2\max(V_i,V_k)2^v}\ll\frac{r^4}{P^2T2^v}.\tag{B39}$$

**情形 II：两个较小端点位于不同曲面点。**

不妨较小端点为 $x_i,y_k$。由于 $c_i(x_i^3-y_i^3)\equiv0\pmod{2^v}$ 及坐标 $k$ 的对应关系，得到虚拟三元组约束

$$c_ix_i^3+c_ky_k^3+c_hx_h^3\equiv w^3\pmod{2^v}.\tag{B40}$$

固定两个较小端点后，共享坐标只有 $O(1+Z/2^v)$ 个可能选择；另外两个较大端点分别由两个曲面方程确定。端点对数至多 $\ll u_iu_k(1+Z/2^v)$，乘 B38 得

$$\ll\frac{r^4}{V_iV_kZ^2}(1+Z/2^v).$$

由 $Z\ge P$，$Z^{-2}(1+Z/2^v)\le P^{-2}(1+P/2^v)$；再由 B36，$(1+P/2^v)/\min(V_i,V_k)\ll2^{-v}$。应用 B37，再次得到

$$\ll\frac{r^4}{P^2T2^v}.\tag{B41}$$

因 $r^4/P^2=r^{13/4}$，全部尺度块求和即 B34（暂含零平移）。

### 6.3 证明：折叠后有三个活跃坐标

每个坐标均有两个不同的物理端点。仍记大小尺度为 $V_i,u_i$，有 $V_i\gg\max(P,2^v),\max_iV_i\gg T$。双端核归一化权重为

$$\ll\frac{r^4}{\prod_iV_iu_i}.\tag{B42}$$

**情形 I：三个较小端点均位于同一个曲面点。**

先选两个较小端点，由曲面方程确定第三个。最优地，将最大的小端点尺度所对应的坐标留作被确定变量。小端点三元组选择数至多 $\ll\prod_i u_i/\max_i u_i$。给定这个曲面点后，另一个曲面点每个坐标受模 $2^{v-e_i}$ 约束。选两个坐标确定第三个，将最大尺度的坐标留作被确定变量，选择数 $\ll\prod_i V_i/(2^{2v}\max_i V_i)$。乘 B42 得

$$\ll\frac{r^4}{2^{2v}\max_iV_i\max_i u_i}\ll\frac{r^4}{PT2^{2v}}.\tag{B43}$$

**情形 II：较小端点按 2+1 分布在两个曲面点上。**

不妨较小端点为 $x_i,x_k,y_h$。它们必须满足虚拟三元组同余 $c_ix_i^3+c_kx_k^3+c_hy_h^3\equiv w^3\pmod{2^v}$。选择最大的小端点尺度所对应坐标为被确定变量，得到全部小端点三元组数

$$\ll\left(\prod_i u_i\right)\left(\frac1{\max_i u_i}+2^{-v}\right).\tag{B44}$$

固定虚拟三元组，$\mathbf x$ 的较大端点 $x_h$ 由曲面方程直接确定。$\mathbf y$ 的两个较大端点中，先选尺度较小者，再由曲面方程确定另一者，选择数 $O(\min(V_i,V_k)/2^v)$。乘 B42 后尺度块总贡献至多

$$\ll\frac{r^4}{V_h\max(V_i,V_k)2^v}\left(\frac1{\max_i u_i}+2^{-v}\right).$$

分母 $V_h,\max(V_i,V_k)$ 中一个至少为常数倍 $T$，另一个至少为常数倍 $2^v$。所以

$$\ll\frac{r^4}{T2^{2v}}(P^{-1}+2^{-v}).\tag{B45}$$

对所有尺度块求和即可。

### 6.4 零平移扣除

对原始非零坐标数 $s$，由 A 窗交集估计及区间 Fourier 核调和和界，

$$\sum_{\mathbf t\in\mathscr T(v,s)}|\widetilde U_L(\mathbf t)-U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon R^{3-s}r^{s-1}2^{-(s-1)v}.$$

因此 $s=2:\ll_\varepsilon r^{13/8+\varepsilon}2^{-v}$，$s=3:\ll_\varepsilon r^{2+\varepsilon}2^{-2v}$。两项均被相应远模式预算吸收，故 B34、B35 成立。Q.E.D.

## 七、远模式的新消费截止

取 $T=r^\gamma$。B3 给出两折叠活跃坐标远模式指数 $\lambda_{\rm far,2}=13/4-\gamma-\beta$。可支付

$$\boxed{\gamma\ge123/100-\beta.}\tag{B46}$$

三折叠活跃坐标远模式指数 $\lambda_{\rm far,3}=4-\gamma-2\beta-\min(3/8,\beta)$。可支付

$$\boxed{\gamma\ge\max(321/200-2\beta,99/50-3\beta).}\tag{B47}$$

| v/j | 两个折叠活跃坐标 | 三个折叠活跃坐标 |
|---:|---:|---:|
| 1/3 | 0.896667 | 0.980000 |
| 0.35 | 0.880000 | 0.930000 |
| 0.375 | 0.855000 | 0.855000 |
| 0.39 | 0.840000 | 0.825000 |
| 0.40 | 0.830000 | 0.805000 |
| 0.41 | 0.820000 | Atlas 已支付 |

截止指数表示物理平移距离至少达到 $r^\gamma$ 时已支付；若超过折叠域最大距离，则区域为空，不登记虚假收益。

### 7.1 三坐标模式折叠为二坐标的特殊分支

直接从 Atlas 既有定理消费：原始模式三个非零坐标、折叠后只有两个时，第三坐标为 $r/8$ 的非零倍数。其 Atlas 区间核 $M_h(t_h)\ll1$，仅常数种选择。由 Atlas 逐模式估计 (4)，

$$\begin{aligned}&\sum_{\substack{\mathbf t\in\mathscr T(v,3)\\\sigma(\mathbf t)=2}}|U_L(\mathbf t)|\\&\qquad\ll_\varepsilon r^\varepsilon\frac{L(L+2^v)}r(r/2^v)^2\\&\qquad\ll_\varepsilon r^{9/4+\varepsilon}2^{-2v}.\end{aligned}\tag{B48}$$

全部这种特殊分支可在 $\boxed{\beta\ge23/200=0.115}$ 时支付。这是既有估计的直接精细消费，不登记为新的独立解析定理。

## 八、本轮新增支付区域总览

原报告的区域示意图以 B20、B21、B33、B46 为精确集合边界；这里用公式和表格记录，不依赖图形。

| 新定理 | 数学机制 | 支付对象 |
|---|---|---|
| B1 | 双端区间核与非零右端二次型 | 中低赋值近物理模式 |
| B2 | 平方类计数与非零三次常数项 | 高赋值分裂退化近模式 |
| B3 | 双曲面端点联合计数 | 二、三坐标远物理模式 |
| B48 | Atlas 核的精确特殊化 | 三坐标折叠退化模式 |

特别是 B2：分裂零右端不是完全自由直线族，须满足 $\max(u_i,u_k)\gg2^{3v}/T^2$，从而承担双端核衰减成本。这是本轮最值得保留的新增算术接口之一。

## 九、剩余缺口、未闭合路线及新增最小叶

令 $\mathcal P_2$ 表示由 B1、B2、B3 已支付的原始二坐标模式集合，$\mathcal P_3$ 表示由 B3、B48 已支付的原始三坐标模式集合。定义 $\mathcal R_s(v)=\mathscr T(v,s)\setminus\mathcal P_s$。重叠区域按并集处理，不重复扣减。

本轮所有已支付区域的绝对值和满足

$$\boxed{\sum_{s=2}^3\sum_{\substack{4\le v<\alpha_sj}}\sum_{\mathbf t\in\mathscr T(v,s)\cap\mathcal P_s}|U_L(\mathbf t)|\ll_\varepsilon r^{101/50+\varepsilon}.}\tag{B49}$$

因而窗口 B 原始目标等价于更小的剩余叶：

$$\boxed{\operatorname{Re}\sum_{s=2}^3\sum_{\substack{4\le v\le j-2\\v<\alpha_sj}}\sum_{\mathbf t\in\mathcal R_s(v)}U_L(\mathbf t)\ll_\varepsilon r^{101/50+\varepsilon}.}\tag{D3-LV2-B-RES}$$

状态：NOT_PROVED。

仍存在三个实质障碍：

1. 二坐标模式中，近物理与远物理已支付区域之间的中间尺度。
2. $1/3<v/j<41/100$ 内尚未支付的近物理分裂二次型。
3. 三坐标模式的中低赋值主体，其两曲面交集不再直接化为可由除数界支付的二元二次型。

定量停损：Atlas 原完整二坐标层界指数 $23/8-2\beta$、三坐标层界指数 $13/4-3\beta$，分别只能在 $\beta\ge171/400,41/100$ 达标；B1 的近模式指数 $21/8-2\beta$ 仅在 $\beta\ge121/400$ 达标，且非零右端自动排除的证明限于 $\beta\le1/3$；B2 需要同时支付 $\lambda_{\rm nd}$ 与 $\lambda_{\rm split}$，B3 受 B46、B47 的尾部截止约束。上述预算不足以覆盖全部低赋值与中间尺度。未得到完整的跨 t 带符号抵消估计；不能将联合物理计数本身视为带符号抵消，也不能将 B49 误认为 B0 已闭合。

## 十、补充 WeilDispersionKit 工具的使用决议及外部依赖

用户提供的 [WeilDispersionKit.lean](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/WeilDispersionKit.lean) 中五个接口：

- `twisted_incomplete_inv_sum_eq_dft`
- `shifted_grid_geom_sum_le`
- `twisted_incomplete_inv_sum_bound`
- `qResonant_phase_separates`
- `uncentered_crossModulus_cauchy_schwarz`

本轮未取得该补充模块源码，也未将任何上述工具作为已证估计输入；B1—B3 不依赖该模块。没有引入未验证的 Kloosterman 假设，没有使用素数域估计代替模 $2^j$ 估计，也没有将 2/7、1/3、2/5 参数配平视为现成解析界。

实际使用的数学工具均已给出证明或来自冻结已审计接口：滑动窗口恒等式、几何级数、二进奇单位立方映射、二次数域范数与理想计数（B11，非零范数且高度为固定多项式）、整数除数界、二次域单位结构、A7 曲面交集恒等式、A5 交集计数、Atlas 定理 (1) 及逐模式估计 (4)。原专家报告中 Wooley Theorem 7.1 仅为既有小盒返回输入，不是本轮 B1—B3 的新解析输入；其原文链接见第一次攻坚转录：[Wooley, Theorem 7.1](https://www.math.purdue.edu/~twooley/publ/2014icm.pdf#page=15)。

## 十一、全局返回及最终登记

色散外因子仍为 $R^3/L_*^3=O(1)$。新增已支付区域均在平方预算 $r^{101/50+\varepsilon}$ 内。未重新支付已有零平移对角、最高位模式和整数径向条带；临时补入的 $\mathbf b=0$ 已逐项扣除。全部模近径向对均保留。

若后续证明 D3-LV2-B-RES，并取得窗口 A 关于 $v=2,3$ 的完整结论，则通过冻结的条件全局返回链

$$\mathcal D_{1/100}\Longrightarrow R_F(t;H)\ll_\varepsilon H^{9/25+\varepsilon}\Longrightarrow E_{4,X^3}(A)\ll_\varepsilon M^\varepsilon N^{599/100}.$$

其中 D3-LV2 与 SFR-high 不是等价命题。实际全局指数收益 0；继承条件全局收益 1/100。仅纯立方临界尺度及既有固定仿射立方子类（$b^2=3ac$）的返回，不扩展到一般三次多项式。新增无条件局部定理 3 项（B1、B2、B3，均待独立审计）；B1 局部可用上界指数改善 1/4，仅指定近物理子集。

计算证据：本轮 Window B 未实际运行数值实验或数学代码，无源码、stdout 或证据 ZIP。归档文件生成不构成计算实验。没有重新推导、哈希核验、Lean 编译、数据库变更或其他窗口成果审计。

```yaml
batch: CMR-D3-LV2-TARGETED-R2-20261202
window: B
status: PARTIAL_CONSUMABLE
audit_status: AWAITING_INDEPENDENT_AUDIT
target_exponent_gain: 0
conditional_target_exponent_gain: 1/100
new_proved_theorems:
  - B1_double_endpoint_binary_quadratic_bound
  - B2_split_quadratic_degeneracy_control
  - B3_far_mode_joint_endpoint_count
additional_consumption:
  - Atlas_folded_support_two_specialization
local_bound_exponent_improvement:
  B1: 1/4
  scope: restricted_near_physical_modes
D3_LV2_B: NOT_PROVED
D3_LV2: NOT_PROVED
D_0_01: NOT_PROVED
SFR_high: NOT_PROVED
E4_5_99: NOT_PROVED
remaining_gap:
  - D3-LV2-B-RES
  - v_eq_2_or_3_assigned_to_window_A
modular_near_radial_retained: true
signed_cross_mode_cancellation_closed: false
expert_called: false
hash_audit_performed: false
Lean_compiled: false
unreviewed_current_window_outputs_read: false
repository_modified: false
project_database_modified: false
drive_modified_during_research: false
automatic_next_round: false
supplementary_WeilDispersionKit_used: false
numerical_experiments_executed: false
```

最终裁决：`PARTIAL_CONSUMABLE`。三个具有完整提交证明、明确作用域和精确消费预算的局部无条件定理，而非完整 D3-LV2 证明。所有成果统一标记 `AWAITING_INDEPENDENT_AUDIT`。由中央管理窗口独立终审与落库，本轮到此结束，不自行续轮。

# END TARGETED-R2 WINDOW B
