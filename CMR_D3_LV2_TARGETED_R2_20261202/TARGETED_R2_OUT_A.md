# TARGETED-R2 — WINDOW A

批次：`CMR-D3-LV2-TARGETED-R2-20261202`

Outcome: `PARTIAL_CONSUMABLE`  
审计状态：`AWAITING_INDEPENDENT_AUDIT`  
实际全局指数收益：0；条件全局指数收益：1/100。

本文件复用本轮已经交付的纸笔证明，保留全部实质性数学结果。没有在归档阶段重新推导、审计或运行计算实验。三个正向定理及一个纤维反例均待独立终审，不代表管理端已认证。

## 一、任务范围、冻结定义及来源

本轮仅研究固定低赋值层 $v=2,3$，不研究 $v\ge4$ 的跨模式问题。沿用[窗口 A 任务书](https://docs.google.com/document/d/1AAw9EfuV2W287Oin0T8XUEU3lm-HxqYx/edit)、[上一轮 A 窗证明 A6–A21、A32](https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view)、[Atlas 第二次攻坚转录](https://docs.google.com/document/d/1ZDHpgs_2vannXUD3SAU5R_2LM0OPg7gR/edit)及[终审文件](https://docs.google.com/document/d/13DW78Wg3tRLrhRC4KQM7H-YAkQ5mDVGs/edit)的冻结尺度和精确带符号交集恒等式。

纯立方临界 $M\asymp N^2$，阶段目标 $E_{4,X^3}(A)\ll_\varepsilon M^\varepsilon N^{5.99}$。设

$$F(\mathbf x)=x_1^3+2x_2^3+4x_3^3,\quad r=2^j,\quad e_r(z)=\exp(2\pi iz/r),\quad c_1=1,c_2=2,c_3=4.$$

$w$ 为奇数，$\Omega_r(w)$ 为模 $r$ 的全奇且满足 $F(\mathbf x)=w^3$ 的点。$K_r(w;\mathbf m)=r^{-1}\sum_{\mathbf x\in\Omega_r(w)}e_r(\mathbf m\cdot\mathbf x)$ 若 $\mathbf m$ 本原，否则为零。$j\ge2$ 时仅 $m_1$ 奇有贡献。令

$$R=r^{5/8},\quad L=L_*=\max(1,\lfloor R/8\rfloor),\quad B\subset[-R,R]^3,$$

其中 $B$ 为任意轴平行整数盒。$\mathbf a=8\mathbf b$，$\rho_L(\mathbf b)=\prod_i(1-|b_i|/L)_+$，约化域 $\mathscr T_r=(\mathbb Z/(r/2))\times(\mathbb Z/r)^2$，$\mathbf e=(r/2,0,0)$。

$$\mathcal H_r(w;\mathbf a,\mathbf t)=\sum_{\mathbf m\bmod r}K_r(w;\mathbf m+\mathbf a)\overline{K_r(w;\mathbf m)}e_r(-\mathbf m\cdot\mathbf t),$$

$$W_B(\mathbf a,\mathbf t)=\sum_{\substack{\mathbf m\in B\cap(B-\mathbf a)\\m_1\text{ odd}}}e_r(\mathbf m\cdot\mathbf t),$$

$$U_L(\mathbf t)=\frac2{r^3}\sum_{\substack{\mathbf b\ne0\\|b_i|<L}}\rho_L(\mathbf b)W_B(8\mathbf b,\mathbf t)\mathcal H_r(w;8\mathbf b,\mathbf t).$$

A7 恒等式（冻结输入）：

$$\mathcal H_r=\frac r2\sum_{\mathbf x\in\Omega_r(w)}e_r(\mathbf a\cdot\mathbf x)\big[\mathbf1_{\Omega_r(w)}(\mathbf x-\mathbf t)-\mathbf1_{\Omega_r(w)}(\mathbf x-\mathbf t+\mathbf e)\big].$$

定义 $v=\min(v_2(t_1),1+v_2(t_2),2+v_2(t_3),j)$，$v_2(0)=\infty$。普通模式 $2\le v\le j-2$ 非零贡献要求三个坐标均偶且加权最小赋值恰在两个坐标取得；$T(v,s)$ 表示此类模式中在约化域恰有 $s$ 个非零坐标的集合。对角已支付，最高位在严格较小导子归纳下已支付（A8 仅 $j\ge4$ 或对应偶平移条件）。A4 外因子 $R^3/L_*^3=O(1)$。

Atlas 已审计界仅适用于 $4\le v\le j-2$：

$$\sum_{\mathbf t\in T(v,s)}|U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon R^{3-s}\frac{L(L+2^v)}r(r/2^v)^s.$$

$L_*$ 下截止 $\alpha_2=171/400,\alpha_3=41/100$。本窗唯一靶心为

$$\operatorname{Re}\sum_{s=2}^3\sum_{\substack{v\in\{2,3\}\\v\le j-2,\ v<\alpha_sj}}\sum_{\mathbf t\in T(v,s)}U_{L_*}(\mathbf t)\ll_\varepsilon r^{101/50+\varepsilon}.$$

与 B 窗目标构成 AND。若两者完整获证，关闭 D3-LV2，经已审计条件消费链得到全盒界 $r^{101/100+\varepsilon}\to D_{0.01}\to\mathrm{SFR\text{-}high}\to R_F(t;H)\ll H^{9/25+\varepsilon}\to E_{4,X^3}(A)\ll M^\varepsilon N^{5.99}$。D3-LV2 与 SFR-high 并不等价。本轮没有达到该全局目标。

本轮新机制：利用两个交集右端之间的反号，高位提升精确消失；利用二进立方曲面的驻点符号结构，限制低赋值模式和相关平移公共赋值的耦合。不要求主动坐标 $t_a$ 被 4 整除，不将两个交集预先分别取绝对值。未引用新增外部文献或素数域 Kloosterman 界；使用的已有定理及作用域见上述四份材料。其余工具为奇单位立方双射、二进赋值、有限群正交及区间分部求和。

## 二、定理 A-R2-1：固定低位层的带符号驻点消失

**本窗证明状态：PROVED；独立审计待定。**

设 $v(\mathbf t)\in\{2,3\}$，$u=\min_i v_2(a_i)$，$\mathbf t$ 为普通模式且三个坐标均偶。定义 $h=\min(u,\lfloor j/2\rfloor)$。当 $h\ge7$ 时，若 $\mathcal H_r\ne0$，则平移的三个普通二进赋值只能如下：

| $v$ | $(v_2(t_1),v_2(t_2),v_2(t_3))$ | 双最小坐标 |
|---|---|---|
| 2 | (2,1,2) | 1,2 |
| 2 | (2,1,1) | 1,2 |
| 3 | (3,3,1) | 1,3 |

特别地

$$\boxed{j\ge14,\ u\ge7,\ \mathbf t\in T(v,2),\ v\in\{2,3\}\Longrightarrow\mathcal H_r(w;\mathbf a,\mathbf t)=0.}\tag{A-R2-1}$$

### 证明

**第一步：保留两个右端的反号。** 因为奇单位立方映射为双射，可将曲面参数化为 $\mathbf x=(X_w(y,z),y,z)$，其中 $X_w(y,z)=(w^3-2y^3-4z^3)^{1/3}$。定义 $D_{\mathbf t}(\mathbf x)=F(\mathbf x-\mathbf t)-F(\mathbf x)$。A7 精确写成

$$\mathcal H_r=\frac r2\sum_{\mathbf x\in\Omega_r(w)}e_r(\mathbf a\cdot\mathbf x)\big[\mathbf1_{D_{\mathbf t}(\mathbf x)\equiv0\pmod r}-\mathbf1_{D_{\mathbf t}(\mathbf x)\equiv r/2\pmod r}\big].\tag{1}$$

这里 $j\ge14$，故 $\mathbf e$ 平移保持奇性，并使 $F$ 模 $r$ 改变 $r/2$。两个右端作为一个有符号整体处理。

**第二步：高位提升精确抵消。** 取 $k=j-h$，$2k\ge j$。固定 $y,z\bmod 2^k$，高位提升为 $y'=y+2^kp,z'=z+2^kq$，$p,q\bmod2^h$。由隐函数关系，

$$x_1'-x_1\equiv-2^k(2x_2^2p/x_1^2+4x_3^2q/x_1^2)\pmod r.\tag{2}$$

设 $Y_i=x_i-t_i$，定义

$$d_i(\mathbf x,\mathbf t)=3c_i(Y_i^2-Y_1^2x_i^2/x_1^2),\qquad i=2,3.\tag{3}$$

于是

$$D_{\mathbf t}(\mathbf x')\equiv D_{\mathbf t}(\mathbf x)+2^k(d_2p+d_3q)\pmod r.\tag{4}$$

由于 $h\le u$，相位恒定：

$$e_r(\mathbf a\cdot\mathbf x')=e_r(\mathbf a\cdot\mathbf x).\tag{5}$$

线性映射 $(p,q)\mapsto d_2p+d_3q\pmod{2^h}$ 若不是零映射，其像是非零子群，必包含 $2^{h-1}$，两个相差 $r/2$ 的右端具有完全相同的提升数，结合 (5) 在 (1) 中精确抵消。故非零贡献只可能来自

$$d_2\equiv d_3\equiv0\pmod{2^h}.\tag{6}$$

**第三步：驻点强制共同平方比值。** 令 $\lambda_i=Y_i/x_i\in\mathbb Z_2^\times$。由 (3),(6)，$\lambda_2^2\equiv\lambda_1^2\pmod{2^{h-1}}$，$\lambda_3^2\equiv\lambda_1^2\pmod{2^{h-2}}$。对奇单位 $\alpha,\beta$，若平方模 $2^m$ 相同，则 $\alpha\equiv\pm\beta\pmod{2^{m-1}}$；因为 $(\alpha-\beta)(\alpha+\beta)$ 中一因子赋值恰为 1。令 $p_0=h-3\ge4,\lambda=\lambda_1$，存在 $\sigma_1=1,\sigma_2,\sigma_3\in\{\pm1\}$ 使

$$Y_i\equiv\sigma_i\lambda x_i\pmod{2^{p_0}}.\tag{7}$$

**第四步：利用曲面方程确定尺度因子的赋值。** 令 $S=\{i:\sigma_i=-1\}\subseteq\{2,3\}$。两个交集右端均意味着 $F(\mathbf Y)\equiv F(\mathbf x)\equiv w^3\pmod{2^{p_0}}$，故

$$\lambda^3\left(w^3-2\sum_{i\in S}c_ix_i^3\right)\equiv w^3\pmod{2^{p_0}}.\tag{8}$$

若 $S=\varnothing$，立方映射单射给出 $\lambda\equiv1\pmod{2^{p_0}}$，全部 $t_i\equiv0\pmod{2^{p_0}}$，与 $v=2,3$ 矛盾。故 $S\ne\varnothing$。令 $\kappa=1+\min_{i\in S}v_2(c_i)$，由于系数 2、4 赋值互异且 $x_i$ 奇，$v_2(2\sum_{i\in S}c_ix_i^3)=\kappa$。两个相关单位均奇，(8) 给出 $v_2(\lambda^3-1)=\kappa$。由 $\lambda^3-1=(\lambda-1)(\lambda^2+\lambda+1)$ 第二因子奇，

$$v_2(\lambda-1)=\kappa,\quad v_2(\lambda+1)=1.\tag{9}$$

$\kappa\in\{2,3\}$ 且 $p_0\ge4$，所以赋值可严格确定。由 (7)，$t_i\equiv(1-\sigma_i\lambda)x_i\pmod{2^{p_0}}$，故

$$v_2(t_i)=\begin{cases}\kappa&i\notin S,\\1&i\in S.\end{cases}\tag{10}$$

枚举 $S=\{2\},\{2,3\},\{3\}$ 分别得到 (2,1,2)、(2,1,1)、(3,3,1)，三个坐标均非零。因此 $s=2$ 模式在 $h\ge7$ 恒等消失。证毕。

### 消费结果

由于 $\mathbf a=8\mathbf b$，有

$$\sum_{\substack{\mathbf t\in T(v,2)\\\mathbf b\ne0,\ 16\mid\mathbf b}}\frac2{r^3}\rho_L(\mathbf b)W_B(8\mathbf b,\mathbf t)\mathcal H_r(w;8\mathbf b,\mathbf t)=0,\quad v=2,3.\tag{11}$$

$16\mid\mathbf b$ 表示三个坐标均被 16 整除。预算严格为零；对 $s=3$，$u\ge7$ 时除上述三个赋值向量外其余模式恒等消失。有限小导子 $j<14$ 并入统一常数。

## 三、定理 A-R2-2：低赋值层的大公共赋值平移尾部可以完全支付

**本窗证明状态：PROVED；独立审计待定。**

令 $\mathcal T_{\rm fix}=\bigcup_{v\in\{2,3\},\,s\in\{2,3\},\,v\le j-2}T(v,s)$，定义

$$U_L^{\ge U}(\mathbf t)=\frac2{r^3}\sum_{\substack{\mathbf b\ne0,\ |b_i|<L\\2^U\mid8b_i\ (i=1,2,3)}}\rho_L(\mathbf b)W_B(8\mathbf b,\mathbf t)\mathcal H_r(w;8\mathbf b,\mathbf t).\tag{12}$$

对任意固定 $3/8\le\beta\le5/8$，$U=\lceil\beta j\rceil$，一致于奇 $w$、允许盒 $B$，有

$$\boxed{\sum_{\mathbf t\in\mathcal T_{\rm fix}}|U_L^{\ge U}(\mathbf t)|\ll_\varepsilon r^{5/2-\beta+2(1-2\beta)_++\varepsilon}.}\tag{A-R2-2}$$

特别地 $\beta=62/125=0.496$ 给出

$$\sum_{\mathbf t\in\mathcal T_{\rm fix}}|U_L^{\ge\lceil62j/125\rceil}(\mathbf t)|\ll_\varepsilon r^{101/50+\varepsilon},\tag{13}$$

$U=\lceil j/2\rceil$ 给出

$$\sum_{\mathbf t\in\mathcal T_{\rm fix}}|U_L^{\ge\lceil j/2\rceil}(\mathbf t)|\ll_\varepsilon r^{2+\varepsilon}.\tag{14}$$

后者有 1/50 的严格相关预算余量。允许模近径向，不排除任何整数或模意义共线的频率对。

### 完整证明

**第一步：建立整段平移尾部统一有效的驻点限制。** 置 $h=\min(U,\lfloor j/2\rfloor)$，$p=2^{h-3}$，$d=2^U$。充分大的 $j$ 使 $h\ge7$；有限小导子并入常数。定义

$$\mathcal C_h(\mathbf t)=\{\mathbf x\in\Omega_r(w):d_2(\mathbf x,\mathbf t)\equiv d_3(\mathbf x,\mathbf t)\equiv0\pmod{2^h}\},$$

$$J_{\mathbf t}(\mathbf x)=\mathbf1_{D_{\mathbf t}(\mathbf x)\equiv0\pmod r}-\mathbf1_{D_{\mathbf t}(\mathbf x)\equiv r/2\pmod r}.$$

由 A-R2-1 第二步，对所有 $d\mid\mathbf a$ 均有

$$\mathcal H_r(w;\mathbf a,\mathbf t)=\frac r2\sum_{\mathbf x\in\mathcal C_h(\mathbf t)}J_{\mathbf t}(\mathbf x)e_r(\mathbf a\cdot\mathbf x).\tag{15}$$

$\mathcal C_h$ 只依赖固定阈值 $U$，不依赖尾部中的具体 $\mathbf a$，因此可将驻点限制移入整段平移求和，而不是先逐平移取绝对值。

**第二步：保留盒端点，建立截断区间核。** 写 $8\mathbf b=d\mathbf n$，$T=8L/d$，$q=r/d$。若 $T\le1$ 则没有非零项。假定 $T>1$。令

$$P(z)=\min(T,\|z/q\|^{-1}),\tag{16}$$

零分母取 $T$，$\|\cdot\|$ 表示到最近整数的距离。设 $\ell_1=2,\ell_2=\ell_3=1$，

$$M_i(t_i)=\begin{cases}R&t_i=0,\\\min(R,\|\ell_i t_i/r\|^{-1})&t_i\ne0.\end{cases}\tag{17}$$

定义

$$V_U(\mathbf x,\mathbf t)=\sum_{\substack{\mathbf n\ne0\\|n_i|<T}}\prod_{i=1}^3(1-|n_i|/T)W_B(d\mathbf n,\mathbf t)e_r(d\mathbf n\cdot\mathbf x).$$

则

$$|V_U(\mathbf x,\mathbf t)|\ll\prod_i M_i(t_i)\sum_{\boldsymbol\delta\in\{0,1\}^3}\prod_iP(x_i-\delta_it_i).\tag{18}$$

证明：每个 $n_i$ 分负、零、正三段，去掉全零区块。固定区块后按坐标分解。$t_i\ne0$ 时，交集区间 Fourier 和写为两个端点指数之差除以 $1-e_r(\ell_i t_i)$。固定平移符号区间上，端点不动或随 $dn_i$ 平移。乘以 $e_r(dn_ix_i)$ 后，相位为 $e_r(dn_ix_i)$ 或 $e_r(dn_i(x_i-t_i))$。对单调三角权分部求和给出 $\ll\|\ell_i t_i/r\|^{-1}(P(x_i)+P(x_i-t_i))$。另一方面，各符号区间的交集区间随平移嵌套，Fourier 和总变差不超过被依次删除的整数点数，故为 $O(R)$。三角权只增加同阶总变差。再次分部求和得独立的界 $\ll RP(x_i)$，合并可截断为 $M_i$。若 $t_i=0$，交集点数单调且为 $O(R)$，同样得 $O(RP(x_i))$。合并有限区块即 (18)。保留了原始盒交集，不替换成固定盒。

**第三步：驻点对应有限个低位同余分支。** 对 (15) 中 $J_{\mathbf t}\ne0$ 的点，A-R2-1 给出

$$x_i-t_i\equiv\sigma_i\lambda_S(\mathbf x)x_i\pmod p,\tag{19}$$

其中 $\varnothing\ne S\subseteq\{2,3\}$，$\sigma_i=-1$ 若 $i\in S$，否则为 1，且

$$\lambda_S(\mathbf x)^3\equiv\frac{w^3}{w^3-2\sum_{i\in S}c_ix_i^3}\pmod p.\tag{20}$$

分母奇，$\lambda_S$ 唯一确定模 $p$ 类。固定 $\mathbf x,S$ 后，(19) 限制全部 $t_i\bmod p$。固定 $t_2,t_3$ 后，$F(\mathbf x-\mathbf t)\equiv w^3$ 或 $w^3+r/2\pmod r$ 至多确定一个 $t_1\bmod r/2$，因为两个右端唯一确定奇根 $x_1-t_1\bmod r$，且根恰相差 $r/2$。由此避免再对 $t_1$ 完整 Fourier 权求和。

**第四步：约束剩余类上的 Fourier 权。** 任意模 $p$ 类 $z_0$，

$$\sum_{\substack{t\bmod r\\t\equiv z_0\pmod p}}\min(R,\|t/r\|^{-1})\ll R+(r/p)\log(2r).\tag{21}$$

零分母取 $R$。间距 $p$ 的网格上最近至多两个点贡献 $O(R)$，其余贡献调和和 $(r/p)\sum_{k\le r/p}1/k$。固定 $\mathbf x,S$ 后所有满足交集和驻点的模式权总量至多

$$\sum_{\mathbf t}\prod_iM_i(t_i)\ll R(R+(r/p)\log(2r))^2.\tag{22}$$

$t_1$ 用唯一性和 $M_1\le R$，$t_2,t_3$ 用 (21)。

**第五步：处理混合端点核。** (18) 中 $x_i-\delta_it_i$ 部分取自 $\mathbf x$，部分取自 $\mathbf x-\mathbf t$，不能将混合坐标直接视为原曲面点。定义 $g=\gcd(p,q)$ 及包络

$$\widetilde P(z)=\max_{\substack{u\bmod q\\u\equiv z\pmod g}}P(u).\tag{23}$$

它为模 $g$ 函数。非零 $z\bmod g$ 有 $\widetilde P(z)\le\min(T,q/\|z\|_g)$，$\|z\|_g$ 是到最近 $g$ 倍数的整数距离。因 $T\le q$，

$$\sum_{z\bmod g}\widetilde P(z)\ll q\log(2r).\tag{24}$$

由 (19)，

$$P(x_i-\delta_it_i)\le\widetilde P(Z_i),\tag{25}$$

其中 $Z_i=x_i$ 若 $\delta_i=0$，否则 $Z_i=\sigma_i\lambda_S(\mathbf x)x_i$。证明

$$(x_2,x_3)\mapsto(Z_2,Z_3)\text{ 是模 }g\text{ 奇单位对上的双射}.\tag{26}$$

取两个不同奇单位对，设 $b=\min(v_2(x_2-x'_2),v_2(x_3-x'_3))$。由 (20) 分母之差 $-2\sum_{i\in S}c_i(x_i^3-x_i'^3)$ 每项赋值至少 $b+2$；对奇单位求逆、立方根保持差值赋值，故

$$v_2(\lambda_S(\mathbf x)-\lambda_S(\mathbf x'))\ge b+2.\tag{27}$$

被替换的坐标之差为 $\sigma_i[\lambda_S(\mathbf x)(x_i-x_i')+(\lambda_S(\mathbf x)-\lambda_S(\mathbf x'))x_i']$。实现最小赋值 $b$ 的坐标上，第一项赋值 $b$，第二项至少 $b+2$，不能抵消；未替换坐标保持原差值。因此 $\min_{i=2,3}v_2(Z_i-Z'_i)=b$，为二进最大度量等距映射，在有限奇单位对上单射从而双射。证得 (26)。

对第一坐标用 $P\le T$，利用 $x_2,x_3$ 为自由变量以及 (24),(26)，

$$\sum_{\mathbf x\in\Omega_r(w)}\prod_iP(x_i-\delta_it_i)\ll T(r/g)^2\left(\sum_{z\bmod g}\widetilde P(z)\right)^2\ll Tr^2(q/g)^2\log^2(2r).\tag{28}$$

严格地说 (28) 的右侧使用 (25) 给出的仅依赖 $\mathbf x,S,\boldsymbol\delta$ 的共同上包络，只对满足 (19) 的 $\mathbf t$ 使用，因此可与 (22) 相乘，不要求 $\mathbf t$ 固定或独立于 $\mathbf x$。

**第六步：合并。** 由 (12),(15)，

$$U_L^{\ge U}(\mathbf t)=r^{-2}\sum_{\mathbf x\in\mathcal C_h(\mathbf t)}J_{\mathbf t}(\mathbf x)V_U(\mathbf x,\mathbf t).\tag{29}$$

归一化恰为 $r^{-2}$。取绝对值应用 (18)，先固定 $\mathbf x$ 及三个可能的非空 $S$，用 (22),(25),(28)，得到

$$\boxed{\sum_{\mathbf t\in\mathcal T_{\rm fix}}|U_L^{\ge U}(\mathbf t)|\ll_\varepsilon r^\varepsilon TR(R+r/p)^2(q/g)^2.}\tag{30}$$

全部绝对值在带符号驻点消失及整段相关平移求和之后使用。

**第七步：代入冻结尺度。** $U=\lceil\beta j\rceil$，$T\ll r^{5/8-\beta}$，$p\asymp r^{\min(\beta,1/2)}$，$q\ll r^{1-\beta}$。因 $\beta\ge3/8$，$R+r/p\ll R$。$p,q$ 均二次幂，$q/g=\max(1,q/p)\ll r^{(1-2\beta)_+}$。代入 (30)，

$$\sum_{\mathbf t\in\mathcal T_{\rm fix}}|U_L^{\ge U}(\mathbf t)|\ll_\varepsilon r^\varepsilon r^{5/8-\beta}r^{15/8}r^{2(1-2\beta)_+}=r^{5/2-\beta+2(1-2\beta)_++\varepsilon}.$$

证毕。

## 四、精确指数消费账本

$3/8\le\beta\le1/2$ 时 $\gamma(\beta)=9/2-5\beta$；$1/2\le\beta\le5/8$ 时 $\gamma(\beta)=5/2-\beta$。解 $9/2-5\beta=101/50$，得到 $\beta=62/125$。

| 项目 | 指数 |
|---|---:|
| 冻结盒半径 $R$ | 5/8 |
| 公共赋值截止 $\beta$ | 62/125 |
| 有效平移长度 $T$ | 129/1000 |
| 三个 Fourier 权因子 | 15/8 |
| 混合端点包络损失 | 2/125 |
| 最终尾部相关指数 | 101/50 |
| A4 色散外部因子 | 0 |

核算 $129/1000+15/8+2/125=2020/1000=101/50$。$\beta=1/2$ 时，混合端点损失为零，$1/8+15/8=2$。这是无条件、达到预算的局部结果；截止是相关平移公共赋值 $u$，不是 Atlas 已支付的 Fourier 模式赋值 $v$，不可混用。

## 五、定理 A-R2-3：低位奇异纤维的双梯度分层修复

**本窗证明状态：PROVED；独立审计待定。**

虽然 A17 原始单变量纤维结论不能直接延伸至 $v=2,3$，但可以通过双变量梯度分层，恢复完整交集计数及 Atlas 型单模式核估计。

### 命题

对 $v(\mathbf t)\in\{2,3\}$ 的普通模式，定义两个真实交集

$$\mathcal I_\eta(\mathbf t)=\{\mathbf x\in\Omega_r(w):D_{\mathbf t}(\mathbf x)\equiv\eta r/2\pmod r\},\quad\eta\in\{0,1\}.$$

一致地有

$$|\mathcal I_\eta(\mathbf t)|\ll r\log(2r),\tag{A-R2-3a}$$

$$|\mathcal H_r(w;\mathbf a,\mathbf t)|\ll r^2\log(2r).\tag{A-R2-3b}$$

在冻结 $L=L_*$ 下，对任意中心 $\mathbf c'\bmod r$，定义 $P_L(z)=\min(L,\|8z/r\|^{-1})$，有加权交集估计

$$\sum_{\mathbf x\in\mathcal I_\eta(\mathbf t)}\prod_iP_L(x_i-c_i')\ll_\varepsilon r^{1+\varepsilon}L^2.\tag{A-R2-3c}$$

进而

$$|U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon\frac{L^2}{r}\prod_iM_i(t_i).\tag{A-R2-3d}$$

因此 Atlas 的单模式核估计在固定低位层通过另一种方法重新建立，无须假设 A17 仍然成立。

### 完整证明

**第一步：固定平移反过来限制近驻点的位置。** 设 $d_2(\mathbf x,\mathbf t)\equiv d_3(\mathbf x,\mathbf t)\equiv0\pmod{2^h}$，$h\ge7$。沿用 A-R2-1 推导，存在非空 $S\subseteq\{2,3\}$，使 $x_i-t_i\equiv\sigma_i\lambda x_i\pmod{2^{h-3}}$。令 $\kappa=1+\min_{i\in S}v_2(c_i)\in\{2,3\}$，则 $\lambda=1+2^\kappa z$，$z$ 奇。设 $Q=2^{h-3-\kappa}$。由 $t_i\equiv(1-\sigma_i\lambda)x_i\pmod{2^{h-3}}$，对 $i\notin S$ 得 $x_i\equiv-(t_i/2^\kappa)z^{-1}\pmod Q$；对 $i\in S$ 得 $x_i\equiv(t_i/2)(1+2^{\kappa-1}z)^{-1}\pmod Q$。代入曲面方程，

$$Az^{-3}+B(1+2^{\kappa-1}z)^{-3}\equiv w^3\pmod Q,\tag{31}$$

其中 $A=-\sum_{i\notin S}c_i(t_i/2^\kappa)^3$，$B=\sum_{i\in S}c_i(t_i/2)^3$。由于 $1\notin S$、$t_1/2^\kappa$ 奇，$A$ 奇；同时 $B$ 偶。设 $z,z'$ 是不同奇单位，$b=v_2(z-z')$。第一项变化量赋值恰为 $b$，第二项变化量赋值至少 $b+\kappa$，故 (31) 左侧为二进等距函数：

$$v_2\big(Az^{-3}+B(1+2^{\kappa-1}z)^{-3}-Az'^{-3}-B(1+2^{\kappa-1}z')^{-3}\big)=b.\tag{32}$$

故 (31) 至多一个奇数解模 $Q$。固定 $\mathbf t,S$ 后三个 $x_i\bmod Q$ 均已确定。因 $\kappa\le3$，得到

$$\boxed{\text{固定 }\mathbf t\text{ 和任一真实交集右端，}~d_2,d_3\equiv0\pmod{2^h}\text{ 的点在模 }2^{h-6}\text{ 下至多占三个 }(x_2,x_3)\text{ 剩余类对。}}\tag{33}$$

这是固定 $\mathbf t$ 的近驻点空间定位，而非固定一个自由坐标的纤维估计。

**第二步：按双梯度最小赋值分层。** 置 $h_0=\lfloor j/2\rfloor$，对每个交集点定义梯度深度 $\nu=\min(v_2(d_2),v_2(d_3),h_0)$。当 $\nu<h_0$ 时，至少一个自由坐标方向导数赋值恰为 $\nu$，称为主动坐标 $x_a$，另一坐标为 $x_f$。固定 $x_f$，改变主动坐标的增量 $\Delta$ 满足 $b=v_2(\Delta)\ge\nu+1$ 时，由立方展开及奇单位立方根关系，

$$D_{\mathbf t}(\mathbf x')-D_{\mathbf t}(\mathbf x)\equiv d_a(\mathbf x,\mathbf t)\Delta\pmod{2^{2b}}.\tag{34}$$

因 $b+\nu<2b$，得精确赋值

$$v_2(D_{\mathbf t}(\mathbf x')-D_{\mathbf t}(\mathbf x))=b+\nu.\tag{35}$$

不需要 $t_a\equiv0\pmod4$，只需主动导数赋值确为 $\nu$ 且比较限制在模 $2^{\nu+1}$ 同一剩余类内。此外 $d_2,d_3$ 均为奇单位分母下的整系数二进解析函数，模 $2^{\nu+1}$ 的值由 $x_2,x_3\bmod2^{\nu+1}$ 决定。因此固定模 $2^{\nu+1}$ 剩余类对可以统一选择主动坐标。

**第三步：每个梯度层只有常数个局部参数区块。** 若 $\nu\le6$，全部模 $2^{\nu+1}$ 剩余类对数为绝对常数。若 $7\le\nu<h_0$，由 (33)，交集点只占 $O(1)$ 个模 $2^{\nu-6}$ 剩余类对；进一步细分至模 $2^{\nu+1}$ 时每坐标只增加 $2^7$ 倍类数。因此每个 $\nu<h_0$ 只需处理 $O(1)$ 个模 $2^{\nu+1}$ 参数区块。

固定区块和 $x_f$。若两个 $x_a,x'_a$ 都满足指定交集右端，由 (35)，$v_2(x_a-x'_a)+\nu\ge j$，即 $x'_a\equiv x_a\pmod{2^{j-\nu}}$。故主动坐标至多占一个模 $2^{j-\nu}$ 类，每类有 $2^\nu$ 个模 $r$ 提升，自由坐标至多有 $r/2^{\nu+1}$ 个选择。每层点数

$$O(2^\nu r/2^{\nu+1})=O(r).\tag{36}$$

**第四步：最深奇异层。** 若 $\nu=h_0$，由 (33)，参数对只占 $O(1)$ 个模 $2^{h_0-6}$ 类，点数至多

$$O(r^2/2^{2h_0-12})=O(r).\tag{37}$$

合并 $O(j)$ 层，$|\mathcal I_\eta(\mathbf t)|\ll rj$，证 A-R2-3a，再由 A7 得 A-R2-3b。

**第五步：梯度层上的加权核质量。** 任意模 $2^b$ 类 $a_0$ 及中心 $c$，等距网格调和和估计（因子 8 至多八倍固定重复）给出

$$\sum_{\substack{x\bmod r\\x\equiv a_0\pmod{2^b}}}P_L(x-c)\ll L+(r/2^b)\log(2r).\tag{38}$$

对 $\nu<h_0$ 梯度层，$x_a$ 属于一个模 $2^{j-\nu}$ 的类，$x_f$ 属于一个模 $2^{\nu+1}$ 的类，$x_1$ 唯一确定并用 $P_L\le L$，该层加权质量至多

$$\ll L(L+2^\nu\log(2r))(L+r2^{-\nu}\log(2r)).\tag{39}$$

冻结 $L\asymp r^{5/8}$ 下 $2^\nu\le r^{1/2}\ll L$，(39) 至多 $\ll_\varepsilon r^\varepsilon(L^3+rL^2 2^{-\nu})$。按 $\nu$ 求和并吸收对数，

$$\ll_\varepsilon r^\varepsilon(jL^3+rL^2)\ll_\varepsilon r^{1+\varepsilon}L^2.\tag{40}$$

最深层两个自由变量在模 $2^{h_0-6}$ 常数个类内，加权质量至多 $\ll L(L+(r/2^{h_0-6})\log(2r))^2\ll_\varepsilon r^\varepsilon L^3$，也不超过 (40)。证得 A-R2-3c。

**第六步：返回相关和。** 对原始 $a=8b$ 的全部平移使用 (18) 端点核估计。固定 $\mathbf t$，两个真实交集分别应用 A-R2-3c；八种混合端点对应中心 $c_i'=\delta_i t_i$，均由任意中心界覆盖。A7 归一化 $r^{-2}$ 给出 $|U_L(\mathbf t)|\ll_\varepsilon r^{-2}r^{1+\varepsilon}L^2\prod_iM_i(t_i)$，即 A-R2-3d。证毕。

### 消费边界

固定 $v=2,3$，对 $s$ 个非零坐标作 Fourier 权总和，得

$$\sum_{\mathbf t\in T(v,s)}|U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon R^{3-s}\frac{L^2}{r}r^s.$$

因此

$$\sum_{\mathbf t\in T(v,2)}|U_L(\mathbf t)|\ll_\varepsilon r^{23/8+\varepsilon},\tag{41}$$

$$\sum_{\mathbf t\in T(v,3)}|U_L(\mathbf t)|\ll_\varepsilon r^{13/4+\varepsilon}.\tag{42}$$

| 分支 | 本轮已证指数 | 目标指数 | 尚缺节省 |
|---|---:|---:|---:|
| $v=2,3,s=2$ 全层 | 23/8 | 101/50 | 171/200 |
| $v=2,3,s=3$ 全层 | 13/4 | 101/50 | 123/100 |

低位纤维障碍可以在加权交集质量层面修复，但单模式绝对值估计不能关闭整个低位叶；不得将 A-R2-3 标记为完整 D3-LV2。

## 六、严格反例 A-R2-4：A17 原始 $O(1)$ 纤维结论在两个低位层均失效

**本窗证明状态：RIGOROUS_COUNTEREXAMPLE（仅针对 A17 的低位推广）；独立审计待定。**

取 $c\in\{2,4\}$，$v=1+v_2(c)\in\{2,3\}$，以系数为 $c$ 的坐标为主动坐标 $x_a$，另一个非第一坐标为 $x_f$。选择二进奇单位

$$w^3=7,\quad \lambda^3=\frac{1+c}{1-c}.\tag{43}$$

这些立方根在 $\mathbb Z_2^\times$ 中均唯一存在。取平移

$$t_1=1-\lambda,\quad t_a=1+\lambda,\quad t_f=0.\tag{44}$$

因 $\lambda^3-1=2c/(1-c)$，有 $v_2(1-\lambda)=v$，$v_2(1+\lambda)=1$，所以属于 $T(v,2)$。固定 $x_f=1$，令 $k=\lceil j/2\rceil$，$x_a=1+\Delta$，$2^k\mid\Delta$。由曲面方程唯一确定 $x_1^3=1+c-c(1+\Delta)^3$。因为 $(1-c\Delta)^3\equiv1+c-c(1+\Delta)^3\pmod{2^{2k}}$ 且奇根唯一，$x_1\equiv1-c\Delta\pmod{2^{2k}}$。因此

$$\begin{aligned}F(\mathbf x-\mathbf t)&\equiv(\lambda-c\Delta)^3+c(-\lambda+\Delta)^3+(6-c)\\&\equiv(1-c)\lambda^3+6-c=7\pmod{2^{2k}}.\end{aligned}\tag{45}$$

一次项恰好抵消，二次及以上项被 $2^{2k}$ 整除。因 $2k\ge j$，所有点均在同一真实交集模 $r$。若将 $t_1$ 改为约化域代表元，只可能统一交换两个交集右端，不改变计数。

模 $q_0=2^{j-v}$ 下，满足 $x_a\equiv1\pmod{2^k}$ 的不同剩余类数为

$$2^{j-v-k}=2^{\lfloor j/2\rfloor-v}\asymp r^{1/2}.\tag{46}$$

因此在 $v=2,3$ 两层，A17 原固定主动坐标纤维的统一 $O(1)$ 界均为假。

### 反例作用域及失败路线

不能通过简单低位剩余类细分，把 A17 无损推广至 $v=2,3$；单个主动坐标存在数量级 $r^{1/2}$ 的奇异纤维。必须使用双梯度结构、改换投影、带符号抵消或其他聚合机制。A-R2-3 是绕过这一纤维障碍的替代证明。该反例不是低位相关命题、D3-LV2、SFR-high 或纯立方八阶矩目标的反例。单模式绝对值路线即使修复纤维也仍有 (41)–(42) 的定量障碍（分别缺少 $171/200$、$123/100$ 的指数节省）。

## 七、最终剩余叶的精确缩减

令 $u(\mathbf b)=\min_i v_2(8b_i)$，$\mathcal P=\{(2,1,2),(2,1,1),(3,3,1)\}$，$U_0=\lceil62j/125\rceil$。对充分大的 $j$，窗口 A 原目标剩余情况如下。

| Fourier 模式 | 相关平移公共赋值 | 当前状态 |
|---|---|---|
| $s=2$ | $3\le u\le6$ | 未支付 |
| $s=2$ | $u\ge7$ | 恒等消失 |
| $s=3$ | $3\le u\le6$ | 未支付 |
| $s=3$，赋值向量不属于 $\mathcal P$ | $u\ge7$ | 恒等消失 |
| $s=3$，赋值向量属于 $\mathcal P$ | $7\le u<U_0$ | 未支付 |
| $s=3$ | $u\ge U_0$ | 已支付 |

设

$$\Xi(\mathbf b,\mathbf t)=\frac2{r^3}\rho_L(\mathbf b)W_B(8\mathbf b,\mathbf t)\mathcal H_r(w;8\mathbf b,\mathbf t),$$

求和中 $\mathbf b$ 仍满足冻结全部支撑限制。精确剩余充分命题：

$$\boxed{\operatorname{Re}(\mathcal R_2+\mathcal R_{3,\mathrm{small}}+\mathcal R_{3,\mathrm{crit}})\ll_\varepsilon r^{101/50+\varepsilon}.}\tag{A-R2-REMAIN}$$

其中

$$\mathcal R_2=\sum_{v=2,3}\sum_{\mathbf t\in T(v,2)}\sum_{3\le u(\mathbf b)\le6}\Xi(\mathbf b,\mathbf t),$$

$$\mathcal R_{3,\mathrm{small}}=\sum_{v=2,3}\sum_{\mathbf t\in T(v,3)}\sum_{3\le u(\mathbf b)\le6}\Xi(\mathbf b,\mathbf t),$$

$$\mathcal R_{3,\mathrm{crit}}=\sum_{v=2,3}\sum_{\substack{\mathbf t\in T(v,3)\\(v_2(t_1),v_2(t_2),v_2(t_3))\in\mathcal P}}\sum_{7\le u(\mathbf b)<U_0}\Xi(\mathbf b,\mathbf t).$$

只要求三分支联合带符号单侧上界，不加强为分别绝对值控制。模近径向全部保留。

## 八、实际收益与登记

本轮三条正向定理及一个纤维反例，已支付两类局部区域：严格零贡献（$s=2$ 的 $u\ge7$ 和 $s=3$ 非允许模式的 $u\ge7$）；达到目标指数的非零贡献估计（$u\ge\lceil62j/125\rceil$ 尾部）。A17 原固定纤维的反例及双梯度替代估计也已交付。尚未解决低公共赋值平移的联合带符号抵消，尤其 $3\le u\le6$ 没有得到随 $r$ 增长的充分节省。本轮不能宣称窗口 A 完成，实际全局指数收益仍为 0，条件收益为 1/100。

本轮证明均为纸笔推导，未执行 Lean 编译或新增数值实验，因此没有证据 ZIP，不存在本轮计算实验 stdout 或复现命令。读取指定任务书完整 Markdown 文本、指定 A 窗证明以及 Atlas 转录和审计；未调用专家、未检查哈希、未读取其他窗口未经审核的输出、未修改仓库或数据库。归档仅新增本窗口完整成果文件，不改变数学结论或独立审计状态。

```yaml
batch: CMR-D3-LV2-TARGETED-R2-20261202
window: A
status: PARTIAL_CONSUMABLE
audit_status: AWAITING_INDEPENDENT_AUDIT
target_exponent_gain: 0
conditional_target_exponent_gain: 1/100
scope:
  Fourier_valuation_v: [2, 3]
  frequency_radius_exponent: 5/8
  differencing_step: 8
  differencing_length: L_star
  dispersion_outer_exponent: 0
proved_in_window_pending_audit:
  - A_R2_1_signed_stationary_vanishing
  - A_R2_2_paid_high_shift_valuation_tail
  - A_R2_3_low_bit_gradient_stratification
  - A_R2_4_unbounded_active_fiber_counterexample
exact_zero_regions:
  s2:
    shift_valuation_u: ">= 7"
  s3:
    shift_valuation_u: ">= 7"
    excluded_patterns: "all except (2,1,2), (2,1,1), (3,3,1)"
paid_tail:
  cutoff_u_over_j: 62/125
  correlation_exponent: 101/50
  half_conductor_cutoff_exponent: 2
  half_conductor_budget_margin: 1/50
uniform_low_bit_bounds:
  intersection_count: "O(r log r)"
  complete_correlation: "O(r^2 log r)"
  weighted_intersection: "O_eps(r^(1+eps) L^2)"
  s2_aggregate_exponent: 23/8
  s3_aggregate_exponent: 13/4
counterexample:
  original_A17_uniform_fiber_extension: false
  fiber_growth: "Omega(r^(1/2))"
  D3_LV2_counterexample: false
remaining_leaf: A-R2-REMAIN
remaining_obstructions:
  - s2_shift_valuation_3_to_6
  - s3_shift_valuation_3_to_6
  - s3_critical_patterns_u_below_62j_over_125
window_A_complete: false
D3_LV2_proved: false
D_0_01_proved: false
SFR_high_proved: false
E4_5_99_proved: false
modular_near_radial_retained: true
independent_audit_pending: true
expert_called: false
hash_verified: false
Lean_compiled: false
numerical_experiments_run: false
repository_modified: false
project_database_modified: false
other_window_outputs_read: false
automatic_continuation: false
```

**END TARGETED-R2 WINDOW A**
