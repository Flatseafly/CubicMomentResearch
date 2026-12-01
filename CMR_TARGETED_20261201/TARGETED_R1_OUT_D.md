TARGETED-R1 — WINDOW D

批次：`CMR-EXP-FINAL-TARGETED-R1-20261201`

## 1. 本轮研究结果及源码核验

本轮严格保留冻结目标

\[
\boxed{
L_F(Z;H)\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^{199/75}
}
\]

其中

\[
H=\lceil Cn^{101/300}\rceil,\qquad
\frac{199}{75}=2.653333\ldots
\]

不缩短秩跨度，不恢复原稿的 \(2.92\) 反链靶心，不假设真实整数弦自动构成反链。

本轮取得的实质进展集中在三个算术接口：

- **本原步长比值压缩**：将不同物理步长之间的混合二次型表示问题，转换为具有统一高度预算的二次域范数计数。
- **跨切片重复步长消除**：不要求四个物理步长全部相同，只要其中任意两个相同，就可以控制该类碰撞。
- **弦对三矩刚性**：联合利用一次、二次和三次端点增量，通过新的整数乘积恒等式限制混合弦对纤维。

### 1.1 只读来源核验

已通过 Google Drive 读取[专家 4 原稿](https://docs.google.com/document/d/1Jin4u_wiX6FZWIhapthlHRp8CeGNwldu/edit)的文本内容。部分嵌入数学公式在文本提取中存在缺失，因此所有关键参数、证明阈值及作用域均采用本启动提示词中的冻结定义，而不是原稿未审计指数。

三个指定 Lean 源码均成功通过 GitHub 读取，实际返回的 blob SHA 与指定值完全一致。

| 源码 | 实际 blob SHA | 核验 |
|---|---|---|
| OscillatoryIntegralSmoothingKit.lean | `75efc09418bbb0fc19a43936b02ae235d8209a52` | 一致 |
| PolynomialEnergyKit.lean | `4965bfb1a72329ea4d84b6fb451707696581b6bc` | 一致 |
| QuadraticStructuralDecompKit.lean | `db48a7953ff2c932157eb66dd33fc5e5d276465c` | 一致 |

实际读取的关键接口包括：

| 工具 | 源码接口 | 本轮处理 |
|---|---|---|
| [振荡积分与乘积近邻](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/OscillatoryIntegralSmoothingKit.lean) | `bilinear_closePair_mass_le` | 不直接用于真实秩弦 |
| [多项式能量](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/PolynomialEnergyKit.lean) | `eisenstein_norm_pairs_card_le` | 不推广成任意二次型 |
| [二次结构分解](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/QuadraticStructuralDecompKit.lean) | `heavy_divisor_fiber_peeling`、`shiftedInterval_quadSum_inj_linear_and_sq` | 发展混合系数版本 |

源码读取不等于新定理已经完成 Lean 形式化；本轮不作此类声明。未修改网盘或仓库文件，未读取同批其他研究窗口的输出，未调用专家。

## 2. 统一记号与局部消费预算

固定任意合法跨度 \(1\le h\le \min(n-1,H)\)，记

\[
\begin{aligned}
I_h&=\{1,\ldots,n-h\},\\
u_i&=z_{i+h}-z_i,\\
v_i&=z_{i+h}+z_i,\\
D_i&=4\bigl(F(z_{i+h})-F(z_i)\bigr).
\end{aligned}
\]

则

\[
D_i=u_i(3v_i^2+u_i^2+4\kappa)>0.
\]

令

\[
\mathcal C_h=
\{(i,j,k,l)\in I_h^4:D_i+D_j=D_k+D_l\}.
\]

由于乘以 4 不改变加性碰撞计数，

\[
|\mathcal C_h|=\|w_h*w_h\|_2^2.
\]

以下所有估计均针对原来的同一真实整数集合 \(Z\) 和同一跨度 \(h\)，不对抽取的弦重新编号。

记核心预算

\[
\boxed{
\beta=\frac{199}{75}-2=\frac{49}{75}.
}
\]

因此，凡能将固定弦对的候选另一弦对数量控制为

\[
(M')^\varepsilon n^\beta,
\]

便可直接消费 HRPC-S1 的局部指数预算。

基础高度账本为

\[
u_i\le M',\qquad
v_i\le 2M',\qquad
D_i\ll_\kappa (M')^3.
\]

由 \(u_i\mid D_i\)，以及固定 \(u_i,D_i\) 后正整数 \(v_i\) 至多有一个，又因 \(v_i\) 严格递增，得到

\[
\rho:=\max_d\#\{i:D_i=d\}
\ll_{\kappa,\varepsilon}(M')^\varepsilon.
\tag{2.1}
\]

特别地，对于任意整数 \(t\) 和任意符号 \(\sigma\in\{1,-1\}\)，

\[
\#\{(i,j):D_i+\sigma D_j=t\}
\le n\rho.
\tag{2.2}
\]

这只是后续新工具的基础入口，不将其作为本轮新增突破。

---

## 3. 新定理 D1：变系数混合二次型统一范数界

### 3.1 定理陈述

设正整数 \(A,B\)、整数 \(K\) 满足

\[
A,B,|K|\le X^{O(1)},\qquad X\ge2.
\]

考虑有界整数方程

\[
Ax^2+\sigma By^2=K,
\qquad |x|,|y|\le X^{O(1)},
\tag{3.1}
\]

其中 \(\sigma\in\{1,-1\}\)。

若 \(K\ne0\)，则

\[
\boxed{
\#\{(x,y)\text{ 满足 }(3.1)\}
\ll_\varepsilon X^\varepsilon.
}
\tag{D1}
\]

隐含常数允许依赖固定的高度次数，但**不依赖二次型系数 \(A,B\) 或对应二次域判别式**。

这一点正是混合 \(u\) 切片所需的统一性。

### 3.2 完整证明

将式 (3.1) 乘以 \(A\)，得

\[
(Ax)^2+\sigma AB y^2=AK.
\]

写

\[
AB=c^2D,
\]

其中 \(D\) 为正平方自由整数。

**情形一：\(\sigma=1\)。**

在虚二次域

\[
\mathbb K=\mathbb Q(\sqrt{-D})
\]

的最大整数环中，定义

\[
\alpha=Ax+cy\sqrt{-D}.
\]

则

\[
N_{\mathbb K/\mathbb Q}(\alpha)=AK.
\]

如果存在解，则 \(AK>0\)。

每个 \(\alpha\) 确定一个范数为 \(AK\) 的主整数理想。利用最大整数环中的理想唯一分解，范数为给定正整数 \(m\) 的整数理想数量至多为

\[
\prod_{p^e\parallel m}(e+1)=\tau(m).
\]

事实上，对每个有理素数，分裂情形最多产生 \(e+1\) 种理想指数分配；惰性或分歧情形不会产生更多。

每个主理想的生成元至多相差一个单位，而虚二次域的单位数量至多为 6。因此

\[
\#\{(x,y)\}\le6\tau(AK)
\ll_\varepsilon X^\varepsilon.
\]

这里使用的是二次域整数理想理论，而非错误地将一般二次型等同于 Eisenstein 范数。二次型与二次域范数的标准对应可参见相关数域资料。

**情形二：\(\sigma=-1\)，且 \(D=1\)。**

直接因式分解：

\[
(Ax-cy)(Ax+cy)=AK\ne0.
\]

固定一个有符号因子后，另一因子确定，从而 \(x,y\) 至多有一组解。

故解数

\[
\ll\tau(|AK|)\ll_\varepsilon X^\varepsilon.
\]

**情形三：\(\sigma=-1\)，且 \(D>1\)。**

在实二次域

\[
\mathbb K=\mathbb Q(\sqrt D)
\]

中令

\[
\alpha=Ax+cy\sqrt D.
\]

仍有

\[
N(\alpha)=AK\ne0.
\]

理想数量至多为 \(\tau(|AK|)\)。

对于同一主理想的不同生成元，其商为整数环单位。设两个实嵌入为 \(\sigma_1,\sigma_2\)，由高度条件，

\[
|\sigma_1(\alpha)|,\ |\sigma_2(\alpha)|
\le X^{O(1)}.
\]

又因为范数是非零整数，

\[
|\sigma_1(\alpha)|\ge X^{-O(1)}.
\]

任意绝对值大于 1 的实二次单位，其绝对值至少为黄金比例

\[
\varphi=\frac{1+\sqrt5}{2}.
\]

这是由单位的整数迹和范数 \(\pm1\) 直接推出的。

因此，同一主理想在上述高度窗口内的生成元数量至多为

\[
O(\log X).
\]

合计

\[
\#\{(x,y)\}
\ll \tau(|AK|)\log X
\ll_\varepsilon X^\varepsilon.
\]

三种情形全部闭合。证毕。

### 3.3 退化限制

当 \(\sigma=-1\)、\(K=0\) 时，不能使用 D1。例如

\[
x^2-4y^2=0
\]

具有线性数量的整数解。

本轮后续证明单独处理这个零范数分支，不将它隐藏在除数界中。

---

## 4. 新定理 D2：本原步长比值压缩与混合切片消减

这是本轮第一个直接可消费的新接口。

### 4.1 定义

对任意两条真实弦 \(i,j\)，令

\[
g_{ij}=\gcd(u_i,u_j),
\]

以及本原步长比值坐标

\[
p_{ij}=\frac{u_i}{g_{ij}},
\qquad
q_{ij}=\frac{u_j}{g_{ij}}.
\]

于是

\[
\gcd(p_{ij},q_{ij})=1.
\]

设 \(\mathcal R\subset\mathbb Z_{>0}^2\) 为任意本原比值集合。

定义 \(\mathcal C_h(\mathcal R)\) 为 \(\mathcal C_h\) 中至少存在一对位置，其对应本原比值属于 \(\mathcal R\) 的碰撞。

这里允许该对位置来自等式同侧或异侧。

### 4.2 定理陈述

\[
\boxed{
|\mathcal C_h(\mathcal R)|
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^2(1+|\mathcal R|).
}
\tag{D2}
\]

特别地，只要

\[
|\mathcal R|\le n^{49/75},
\]

该类碰撞即无条件满足 HRPC-S1 的局部预算。

### 4.3 完整证明

固定被检验的两个位置。六种位置选择最终只造成常数倍损失。

根据两个位置的符号关系，所需控制的方程统一写为

\[
D_i+\sigma D_j=s.
\tag{4.1}
\]

固定补充的另外两条弦以后，\(s\) 已确定。

写

\[
u_i=gp,\qquad u_j=gq,
\qquad (p,q)\in\mathcal R.
\]

则

\[
\begin{aligned}
s={}&3g(pv_i^2+\sigma qv_j^2)\\
&+g^3(p^3+\sigma q^3)
+4\kappa g(p+\sigma q).
\end{aligned}
\tag{4.2}
\]

首先考虑 \(s\ne0\)。

由式 (4.2)，

\[
g\mid s.
\]

因此对于固定 \((p,q)\)，候选 \(g\) 数量至多为

\[
\tau(|s|)\ll_{\kappa,\varepsilon}(M')^\varepsilon.
\]

固定 \(g,p,q,s\) 后，

\[
pv_i^2+\sigma qv_j^2
=
\frac{s/g-g^2(p^3+\sigma q^3)
-4\kappa(p+\sigma q)}{3}.
\tag{4.3}
\]

记右端为 \(K\)。

若右端不是整数，则不存在解。若 \(K\ne0\)，由 D1，

\[
\#\{(v_i,v_j)\}\ll_\varepsilon(M')^\varepsilon.
\]

而 \(v_i\) 的严格递增保证每组 \((v_i,v_j)\) 唯一确定指标对。

所以，在 \(s\ne0,K\ne0\) 的范围内，

\[
\#\{(i,j)\}
\ll_{\kappa,\varepsilon}
(M')^\varepsilon|\mathcal R|.
\]

再乘补充弦对的至多 \(n^2\) 种选择，得到所需上界。

剩下两个退化分支。

**退化 A：\(s=0\)。**

由于所有 \(D_i>0\)，只有异侧差分可能发生。

由式 (2.1)，

\[
\#\{(i,j):D_i=D_j\}\le n\rho.
\]

因此相关四元碰撞数至多为

\[
(n\rho)^2
\ll_{\kappa,\varepsilon}(M')^\varepsilon n^2.
\]

**退化 B：\(s\ne0,K=0\)。**

只能发生于 \(\sigma=-1\)。此时式 (4.3) 给出

\[
pv_i^2=qv_j^2,
\]

也就是

\[
u_i v_i^2=u_jv_j^2.
\tag{4.4}
\]

定义真实弦辅助乘积

\[
B_i=u_i v_i^2.
\]

由于 \(u_i\mid B_i\)，固定 \(B_i\) 后至多有 \(\tau(B_i)\) 种 \(u_i\)，并且每个 \(u_i\) 至多对应一个正整数 \(v_i\)。

故

\[
\max_b\#\{i:B_i=b\}
\ll_\varepsilon(M')^\varepsilon.
\]

满足式 (4.4) 的所有弦对总数至多为

\[
(M')^\varepsilon n.
\]

每一弦对确定一个差值 \(s=D_i-D_j\)，其补充弦对由式 (2.2) 至多有

\[
(M')^\varepsilon n
\]

种。

故该退化分支总计

\[
\ll_{\kappa,\varepsilon}(M')^\varepsilon n^2.
\]

合并全部分支与六种位置选择，D2 得证。

### 4.4 推论 D2-A：全部重复步长碰撞消除

取

\[
\mathcal R=\{(1,1)\}.
\]

立即得到

\[
\boxed{
\#\{(i,j,k,l)\in\mathcal C_h:
|\{u_i,u_j,u_k,u_l\}|<4\}
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^2.
}
\tag{D2-A}
\]

注意，这比已有的同 \(u\) 四阶能量估计更强。

它允许例如

\[
u_i=u_k,\qquad
u_j\ne u_l,\qquad
u_j,u_l\ne u_i.
\]

也就是说，真正的三切片、异侧混合碰撞也被消除。

剩余指数裕量为

\[
\frac{199}{75}-2=\frac{49}{75}.
\]

### 4.5 推论 D2-B：本原乘积低复杂度区域消除

取

\[
R=\lfloor n^{49/75}\rfloor,
\]

以及

\[
\mathcal R_R=
\{(p,q)\in\mathbb Z_{>0}^2:
(p,q)=1,\ pq\le R\}.
\]

有

\[
|\mathcal R_R|
\le\sum_{p\le R}\left\lfloor\frac Rp\right\rfloor
\ll R\log(2R).
\]

因此

\[
\boxed{
\#\left\{\mathbf i\in\mathcal C_h:
\exists a<b,\ 
\frac{u_{i_a}u_{i_b}}
{\gcd(u_{i_a},u_{i_b})^2}\le R
\right\}
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^{199/75}.
}
\tag{D2-B}
\]

这里的对数可以吸收进任意小的高度幂。

对于物理步长处于同一二进尺度 \(u_i,u_j\asymp U\) 的情形，该推论尤其排除了

\[
\gcd(u_i,u_j)\gg U n^{-49/150}
\]

的区域，具体常数由二进区间端点决定。

因此，本轮剩余混合碰撞中，所有六对物理步长均必须具有足够大的本原比值复杂度。

该结论对全部高度成立，不需要 \(M'\asymp n^2\)。

---

## 5. 新定理 D3：真实秩弦对的三矩整数刚性

本轮第二个核心接口并不按照 \(u\) 切片求和，而是直接处理两条不同物理步长的弦。

### 5.1 定义弦对增量

对弦对 \((i,j)\)，定义

\[
S_{ij}=u_i+u_j,
\]

\[
T_{ij}=u_iv_i+u_jv_j,
\]

\[
s_{ij}=D_i+D_j.
\]

其中

\[
T_{ij}
=
z_{i+h}^2-z_i^2+
z_{j+h}^2-z_j^2.
\]

因此 \(S_{ij},T_{ij},s_{ij}\) 分别记录真实弦对的一次、二次和标准化三次增量。

### 5.2 定理陈述

对于任意固定整数 \(s,S,T\)，有

\[
\boxed{
\#\{(i,j)\in I_h^2:
(s_{ij},S_{ij},T_{ij})=(s,S,T)\}
\ll_{\kappa,\varepsilon}(M')^\varepsilon.
}
\tag{D3}
\]

重要的是：

- 允许 \(u_i\ne u_j\)；
- 允许两条弦相交、重叠或接触；
- 不要求反链；
- 不要求临界高度；
- 不要求额外缩短 \(h\)。

### 5.3 核心恒等式

简记

\[
u=u_i,\quad w=u_j,\quad
v=v_i,\quad t=v_j.
\]

则

\[
S=u+w,\qquad T=uv+wt.
\]

利用加权平方恒等式，

\[
S(uv^2+wt^2)-T^2
=uw(v-t)^2,
\]

及

\[
u^3+w^3=S^3-3uwS,
\]

可得

\[
\boxed{
S(s-S^3-4\kappa S)
=
3T^2+
3uw\bigl((v-t)^2-S^2\bigr).
}
\tag{5.1}
\]

进一步因式分解：

\[
\boxed{
uw(v-t-S)(v-t+S)
=
\frac{S(s-S^3-4\kappa S)}3-T^2.
}
\tag{5.2}
\]

这是本轮的混合弦对乘积接口。

它同时保留：

- 不同物理步长 \(u,w\)；
- 两条弦的中心距离 \(v-t\)；
- 原始一次、二次、三次端点增量；
- 真实秩弦发生接触时的特殊结构。

### 5.4 完整证明

令

\[
K=
\frac{S(s-S^3-4\kappa S)}3-T^2.
\]

如果 \(K\notin\mathbb Z\)，则不存在解。

考虑 \(K\ne0\)。

由式 (5.2)，

\[
u\mid K,\qquad w\mid K.
\]

而高度预算给出

\[
|K|\ll_\kappa(M')^4.
\]

因此候选 \((u,w)\) 数量至多为

\[
\tau(|K|)^2
\ll_{\kappa,\varepsilon}(M')^\varepsilon.
\]

固定 \(u,w\) 后，

\[
(v-t)^2=S^2+\frac K{uw}.
\]

故 \(v-t\) 至多有两个可能值。

再利用

\[
uv+wt=T,
\]

由于 \(u+w=S>0\)，唯一确定 \(v,t\)。

最后，\(v_i\) 的严格递增唯一确定 \(i,j\)。

因此非零乘积分支满足 D3。

现在处理 \(K=0\)。

由于 \(u,w>0\)，此时

\[
|v-t|=u+w.
\]

不妨 \(i<j\)，由 \(v_i<v_j\)，

\[
v_j-v_i=u_i+u_j.
\]

代入端点表达式，得到

\[
2(z_j-z_{i+h})=0.
\]

真实整数集合严格递增，故

\[
j=i+h.
\]

于是两条弦必须在端点处接力：

\[
s=D_i+D_{i+h}
=4(F(z_{i+2h})-F(z_i)).
\]

对于固定 \(s>0\)，再次利用基础差值因式分解，可能的端点对数量至多为

\[
(M')^\varepsilon.
\]

这里不需要 \(2h\le H\)：我们只使用单个非零三次差值的表示重数界，不调用跨度 \(2h\) 的能量估计。

交换 \(i,j\) 只造成因子 2。

故零乘积退化同样闭合，D3 得证。

### 5.5 为什么这是实际秩耦合，而非普通乘积近邻

如果仅考虑任意整数点 \((u,v)\)，式 (5.2) 的零乘积分支意味着

\[
|v-t|=u+w,
\]

但没有进一步的指标信息。

在真实秩弦上，这一条件却强制

\[
|i-j|=h,
\]

从而发生准确的端点望远镜消减。

因此 D3 的退化控制真实使用了弦的秩接力结构，没有将一般乘积近邻估计伪装成 HRPC 算术耦合。

---

## 6. D3 的第一项直接消费：联合增量近邻消减

对于碰撞

\[
D_i+D_j=D_k+D_l,
\]

记

\[
\Delta S=S_{ij}-S_{kl},
\qquad
\Delta T=T_{ij}-T_{kl}.
\]

### 定理 D4

对任意实数 \(R\ge1\)，

\[
\boxed{
\#\left\{(i,j,k,l)\in\mathcal C_h:
(1+|\Delta S|)(1+|\Delta T|)\le R
\right\}
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^2R.
}
\tag{D4}
\]

### 证明

固定左侧弦对 \((i,j)\)，从而固定

\[
s=S_{ij}^{(3)}:=D_i+D_j,\qquad
S_{ij},T_{ij}.
\]

满足

\[
(1+|\Delta S|)(1+|\Delta T|)\le R
\]

的整数差值对数量至多为

\[
4\sum_{a\le R}\left\lfloor\frac Ra\right\rfloor
\ll R\log(2R).
\]

每个差值对确定右侧的三矩 \((s,S_{kl},T_{kl})\)。

由 D3，候选右侧弦对数量至多为

\[
(M')^\varepsilon.
\]

对左侧的至多 \(n^2\) 个弦对求和，即得

\[
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^2R\log(2R).
\]

由于实际的增量范围受多项式高度限制，可吸收相关对数损失。若 \(R\) 超过全部增量范围，则直接取实际范围上限即可。

证毕。

### 指数消费

取

\[
R=n^{49/75},
\]

则

\[
2+\frac{49}{75}=\frac{199}{75}.
\]

因此，下列区域全部关闭：

\[
\boxed{
(1+|\Delta S|)(1+|\Delta T|)
\le n^{49/75}.
}
\]

特别地，同时满足

\[
S_{ij}=S_{kl},\qquad
T_{ij}=T_{kl}
\]

的全部混合碰撞，无条件只有

\[
(M')^\varepsilon n^2
\]

个。

这包括四个物理步长两两不同的情形。

---

## 7. D3 的第二项直接消费：混合中心窗无进位估计

这一结果提供了一个超出单纯同 \(u\) 切片界的新局部闭合区域。

### 7.1 定理 D5

固定原始跨度 \(h\)，取任意指标子集

\[
I\subseteq I_h,\qquad |I|=m.
\]

假设在该子集上

\[
1\le u_i\le U,\qquad
V\le v_i\le V+W,
\]

其中 \(V\ge2z_0\)、\(W\ge0\)。

定义

\[
\begin{aligned}
B_1&=
1+\frac{UW}{V}
+\frac{UW^2}{V^2}
+\frac{U^3}{V^2},\\
B_2&=
1+\frac{U(W^2+U^2+|\kappa|)}{V}.
\end{aligned}
\]

令 \(w_I\) 为该指标子集上的真实弦重数。

则

\[
\boxed{
\|w_I*w_I\|_2^2
\ll_{\kappa,\varepsilon}
(M')^\varepsilon m^2B_1B_2.
}
\tag{D5}
\]

该定理允许任意多个不同 \(u\) 切片参与碰撞。

### 7.2 指数预算先验核算

若

\[
U\ll n^\alpha,\qquad
W\ll n^\omega,\qquad
V\gg n^\nu,\qquad m\le n,
\]

定义

\[
\begin{aligned}
b_1&=\max\left\{
0,\alpha+\omega-\nu,
\alpha+2\omega-2\nu,
3\alpha-2\nu
\right\},\\
b_2&=\max\left\{
0,\alpha+2\omega-\nu,
3\alpha-\nu,\alpha-\nu
\right\}.
\end{aligned}
\]

只要

\[
\boxed{
b_1+b_2\le\frac{49}{75},
}
\tag{7.1}
\]

则该中心窗满足 HRPC-S1 的局部预算。

### 7.3 完整证明

写

\[
v_i=V+t_i,\qquad 0\le t_i\le W.
\]

对于任意弦对 \((i,j)\)，定义

\[
S=u_i+u_j,
\]

\[
B=u_it_i+u_jt_j,
\]

\[
C_2=u_it_i^2+u_jt_j^2,
\]

\[
C_3=u_i^3+u_j^3.
\]

于是

\[
T=VS+B
\]

及

\[
s=(3V^2+4\kappa)S+6VB+3C_2+C_3.
\tag{7.2}
\]

所有辅助量满足

\[
0\le B\le2UW,\qquad
0\le C_2\le2UW^2,\qquad
0\le C_3\le2U^3.
\]

现固定某个非空弦对和纤维 \(s\)，在其中选取任意一条参考弦对。

对于同一纤维中的另一条弦对，由式 (7.2)，

\[
(3V^2+4\kappa)\Delta S
+6V\Delta B
+3\Delta C_2+\Delta C_3=0.
\]

因为 \(V\ge2z_0\)，有

\[
3V^2+4\kappa\gg V^2.
\]

故

\[
|\Delta S|
\ll
\frac{UW}{V}
+\frac{UW^2}{V^2}
+\frac{U^3}{V^2}.
\]

因此候选整数 \(S\) 的数量至多为 \(O(B_1)\)。

另一方面，由 \(T=VS+B\)，可将式 (7.2) 改写为

\[
s=6VT-3V^2S+4\kappa S+3C_2+C_3.
\]

所以

\[
2V\Delta T-V^2\Delta S
=
-\frac{4\kappa}3\Delta S
-\Delta C_2-\frac13\Delta C_3.
\]

由于

\[
|\Delta S|\le2U,
\]

得到

\[
|2V\Delta T-V^2\Delta S|
\ll U(W^2+U^2+|\kappa|).
\]

固定一个候选 \(S\) 后，整数 \(T\) 的数量至多为

\[
O\left(
1+\frac{U(W^2+U^2+|\kappa|)}V
\right)
=O(B_2).
\]

由 D3，每个候选 \((s,S,T)\) 的弦对表示重数至多为

\[
(M')^\varepsilon.
\]

因此固定 \(s\) 的表示重数满足

\[
r_I(s)\ll_{\kappa,\varepsilon}
(M')^\varepsilon B_1B_2.
\]

又有

\[
\sum_s r_I(s)=m^2.
\]

故

\[
\sum_s r_I(s)^2
\le \bigl(\max_s r_I(s)\bigr)m^2
\ll_{\kappa,\varepsilon}
(M')^\varepsilon m^2 B_1B_2.
\]

证毕。

### 7.4 新闭合指数实例

取真实尺度

\[
U\asymp n^{2/5},\qquad
W\asymp n^{319/300},\qquad
V\asymp n^2.
\]

保留冻结跨度

\[
h\asymp n^{101/300}.
\]

指数账本如下：

| 项目 | 指数 |
|---|---:|
| \(UW/V\) | \(-161/300\) |
| \(UW^2/V^2\) | \(-221/150\) |
| \(U^3/V^2\) | \(-14/5\) |
| \(UW^2/V\) | \(79/150\) |
| \(U^3/V\) | \(-4/5\) |
| \(B_1\) | \(0\) |
| \(B_2\) | \(79/150\) |

于是 D5 给出

\[
\boxed{
\|w_I*w_I\|_2^2
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^{379/150}.
}
\]

而

\[
\frac{379}{150}
<
\frac{199}{75},
\]

精确余量为

\[
\boxed{\frac{19}{150}}.
\]

上述中心窗的局部能量指数比较

| 项目 | 指数 |
|---|---:|
| 平凡能量界 | 3.0000 |
| 既有切片界（步长多样性约 n^0.4） | 2.8000 |
| 冻结 HRPC-S1 | 2.6533 |
| D5 混合弦对界 | 2.5267 |

横条以指数 2 为基线。此比较仅针对上述中心窗，不是全高度一般集合的能量上界。

### 7.5 该尺度确实可以来自同一真实整数集合

不能仅摆放抽象的 \(U,V,W\) 参数，因此给出显式实现。

令

\[
L=\left\lceil n^{19/300}\right\rceil,
\]

并取

\[
z_i=n^2+iL+
\left\lfloor\frac{Li^2}{n}\right\rfloor,
\qquad 0\le i<n.
\tag{7.3}
\]

这是严格递增整数集合，且

\[
M'\asymp n^2.
\]

对于所有冻结跨度

\[
1\le h\le\lceil8n^{101/300}\rceil,
\]

均有

\[
u_i\ll hL\ll n^{2/5},
\]

以及

\[
2n^2\le v_i\le2n^2+O(nL).
\]

故

\[
W\ll n^{319/300}.
\]

因此 D5 同时控制该集合的全部合法 \(h\)，得到

\[
L_F(Z;H)
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^{379/150}.
\]

在 \(h\asymp n^{101/300}\) 时，\(u_i\) 的总体变化范围为 \(\asymp hL\)，而相邻 \(u_i\) 的变化量有绝对常数上界。

因而不同物理步长数量满足

\[
|\mathcal U|\asymp hL\asymp n^{2/5}.
\]

既有切片估计给出的指数为

\[
2+2\cdot\frac25=\frac{14}{5}=2.8,
\]

不能消费冻结阈值。

即便使用该真实短窗的望远镜预算，也只有

\[
\frac{hW}{U}
\asymp
n^{101/300+319/300-120/300}=n.
\]

因此这一实例确实展示了 D5 相对于上述两类既有估计的新增混合切片控制能力。

### 7.6 禁止无预算缩短中心窗：完整分割账本

若将原始指标集合分割为 \(J\) 个中心窗 \(I_\nu\)，记

\[
m_\nu=|I_\nu|,\qquad
B_\nu=B_{1,\nu}B_{2,\nu},
\]

则 Minkowski 不等式给出

\[
\begin{aligned}
\|w_h*w_h\|_2^2
&\ll (M')^\varepsilon
\left(
\sum_{\nu=1}^J
m_\nu^{1/2}B_\nu^{1/4}
\right)^4\\
&\le (M')^\varepsilon
n^2\left(
\sum_{\nu=1}^J B_\nu^{1/2}
\right)^2.
\end{aligned}
\tag{7.4}
\]

若统一有 \(B_\nu\ll n^b\)，且 \(J\ll n^\gamma\)，则总体指数至多为

\[
2+b+2\gamma.
\]

完整消费条件为

\[
\boxed{
b+2\gamma\le\frac{49}{75}.
}
\]

例如上述新闭合窗口具有

\[
b=\frac{79}{150},
\]

因此最多可以预算

\[
\gamma\le\frac{19}{300}.
\]

不能将任意真实集合免费分割成这些短中心窗。这正是 D5 尚未升级为 HRPC-S1 全局证明的原因之一。

---

## 8. 新定理 D6：秩近接碰撞整体消除

### 定理

对于任意整数 \(R\ge1\)，

\[
\boxed{
\#\{\mathbf i\in\mathcal C_h:
\exists a<b,\ |i_a-i_b|\le R\}
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^2R.
}
\tag{D6}
\]

### 证明

固定六种位置对之一。

满足秩距离不超过 \(R\) 的有序指标对至多有

\[
n(2R+1)
\]

个。

固定该指标对后，剩余两条弦满足一个固定的二元和或差方程。

由式 (2.2)，补充弦对数量至多为

\[
(M')^\varepsilon n.
\]

六种位置对求并，得到所需结果。证毕。

取

\[
R=\lfloor n^{49/75}\rfloor,
\]

即可消费 HRPC-S1 的预算。

特别地，仅消除原始秩跨度内发生交叠的弦时，指数为

\[
2+\frac{101}{300}
=\frac{701}{300}
<\frac{199}{75}.
\]

更重要的是，

\[
\frac{49}{75}-\frac{101}{300}
=\frac{19}{60}>0.
\]

所以可以无条件将剩余四条弦之间的秩间隔提高到原跨度的一个严格正幂次以上。

当 \(n\) 足够大时，剩余四条弦的物理端点区间必然两两分离。

---

## 9. 精确反例与实际整数实验

### 9.1 反例一：四个不同步长、物理区间分离、混合碰撞仍存在

取

\[
\kappa=0,\qquad h=1,
\]

以及真实整数集合

\[
Z=\{11,12,14,16,20,29,36,40\}.
\]

四条彼此不相邻、物理端点区间不交叠的真实秩弦为：

| 弦端点 | \(u\) | \(v\) | 三次差 \(d\) |
|---|---:|---:|---:|
| \((11,12)\) | 1 | 23 | 397 |
| \((36,40)\) | 4 | 76 | 17,344 |
| \((14,16)\) | 2 | 30 | 1,352 |
| \((20,29)\) | 9 | 49 | 16,389 |

精确有

\[
\boxed{
397+17344=1352+16389=17741.
}
\]

四个物理步长

\[
1,4,2,9
\]

两两不同。

同时两侧的一次、二次增量分别为

\[
(S_L,T_L)=(5,327),
\]

\[
(S_R,T_R)=(11,501).
\]

因此

\[
S_L\ne S_R,\qquad T_L\ne T_R.
\]

这严格否定以下无条件主张：

> 四个不同物理步长的分离秩弦碰撞，自动迫使一次、二次增量分别相等。

D3 必须作为三矩纤维界使用，不能被错误提升为所有三次弦碰撞自动三矩匹配。

这一有限反例不是 HRPC-S1 的渐近反例。

### 9.2 反例二：混合异侧二次型的零范数不能忽略

取

\[
Z=\{16,24,39,41\},\quad \kappa=0,\quad h=1.
\]

其中两条真实弦具有

\[
(u_1,v_1)=(8,40),
\]

\[
(u_3,v_3)=(2,80).
\]

精确满足

\[
8\cdot40^2=2\cdot80^2=12800.
\]

但其三次弦差并不相等：

\[
D_1-D_3=8^3-2^3=504.
\]

因此，即使异侧三次差分非零，也不能断言混合二次型的范数目标非零。

D2 证明中的独立零范数分支是必要的。

### 9.3 实际执行源码

本轮独立编写并执行了整数枚举程序，不复用专家原稿的 stdout。

- [window_d_check.py：完整实际执行源码](sandbox:/mnt/data/window_d_check.py)
- [window_d_stdout.txt：完整实际执行输出](sandbox:/mnt/data/window_d_stdout.txt)

SHA-256：

```text
window_d_check.py
5ecd25b7dbb84d5ed2f6ff21e91a10ffe4e6818e366346628ef7ffa228fb2cd0

window_d_stdout.txt
c2cf1fa15d778fd6924c13772970aa249278a0653691b4beea53da79a98f4d84
```

实际程序对每个测试弦对断言：

```python
P = u*w*((v-t)**2-S*S)
assert S*(s-S**3-4*k*S) == 3*(T*T+P)
if P == 0:
    assert abs(i-j) == h
```

并对整数碰撞进行完整有序枚举，不使用浮点近似判定相等。

执行结果：

| 测试集合 | \(h\) | 总能量 | 重复步长碰撞 | 秩近接剔除后的联合剩余 | 最大三矩纤维 |
|---|---:|---:|---:|---:|---:|
| mixed | 1 | 99 | 91 | 8 | 2 |
| mixed | 2 | 74 | 66 | 0 | 2 |
| mixed | 5 | 15 | 15 | 0 | 2 |
| triangular | 1 | 1,035 | 1,035 | 0 | 2 |
| triangular | 2 | 946 | 946 | 0 | 2 |
| triangular | 5 | 703 | 703 | 0 | 2 |
| alternating | 1 | 1,035 | 1,035 | 0 | 2 |
| alternating | 2 | 946 | 946 | 0 | 2 |
| alternating | 5 | 703 | 703 | 0 | 2 |

表中的实验秩近接阈值是 \(h\)，而不是理论剔除阈值 \(n^{49/75}\)。联合剩余指同时排除重复步长和该实验秩近接条件后的碰撞数。

实际 stdout 中的精确指数核验为：

```text
budget: 49/75 overlap: 701/300 ratio_half: 49/150
zero_norm_difference: (8, 40, 2, 80, 504)
local_window: U,W,V,h= 2/5 319/300 2 101/300 loss= 79/150 energy= 379/150 margin= 19/150
global_ledger: 599/100 437/75 17/3
```

程序正常结束，全部整数恒等式与 Fraction 指数断言通过。

实验用于验证恒等式、退化分支和明确反例，不将有限规模测试解释为渐近定理。

#### 附件原文：window_d_check.py

```python
from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction as Q
from math import gcd

def F(x,k): return x**3+k*x
# Find four disjoint h=1 chords on a genuine Z.
# A pair of chords is represented by two intervals in increasing order.
B=defaultdict(list)
found=None
for a,b,c,d in combinations(range(11,41),4):
    u,v=b-a,d-c
    if u==v: continue
    s=F(b,0)-F(a,0)+F(d,0)-F(c,0)
    S=u+v; T=b*b-a*a+d*d-c*c
    for A,st,tt,steps in B[s]:
        if S==st or T==tt or len(set(steps+(u,v)))<4: continue
        intervals=sorted([(A[0],A[1]),(A[2],A[3]),(a,b),(c,d)])
        if all(intervals[j][1]<intervals[j+1][0] for j in range(3)):
            found=(A,(a,b,c,d),s,st,S,tt,T,steps+(u,v),intervals);break
    if found:break
    B[s].append(((a,b,c,d),S,T,(u,v)))
assert found
print('mixed_collision:',found)

# Verify exact pair moment identity and enumerate multiplicities, preserving rank.
def check(z,k,h):
    uv=[(b-a,a+b) for a,b in zip(z,z[h:])]
    d=[F(b,k)-F(a,k) for a,b in zip(z,z[h:])]
    pairs=defaultdict(list); moment=Counter(); ratio=Counter(); touch=0
    for i,j in product(range(len(d)),repeat=2):
        u,v=uv[i]; w,t=uv[j]; s=4*(d[i]+d[j]); S=u+w; T=u*v+w*t
        P=u*w*((v-t)**2-S*S)
        assert S*(s-S**3-4*k*S)==3*(T*T+P)
        if P==0:
            assert abs(i-j)==h
            touch+=1
        g=gcd(u,w); moment[s,S,T]+=1; ratio[s,u//g,w//g]+=1
        pairs[s].append((i,j))
    e=rep=near=both=0
    for ps in pairs.values():
        e+=len(ps)**2
        for (i,j),(l,m) in product(ps,repeat=2):
            ix=(i,j,l,m); us=[uv[t][0] for t in ix]
            r=len(set(us))<4
            a=min(abs(x-y) for x,y in combinations(ix,2))<=h
            rep+=r; near+=a; both+=r and a
    return e,rep,near,e-rep-near+both,max(moment.values()),max(ratio.values()),touch

z=sorted(x for ab in found[-1] for x in ab)
for name,k,z in [('mixed',0,z),('triangular',0,[24**2+24*i+i*(i-1)//2 for i in range(24)]),('alternating',-7,[100+30*i+7*(i%2) for i in range(24)])]:
    for h in (1,2,5):
        print(name,'h=',h,'E, repeat_u, near_rank, residual, moment_max, ratio_max, touch=',check(z,k,h))
print('budget:', Q(199,75)-2, 'overlap:',2+Q(101,300),'ratio_half:',(Q(199,75)-2)/2)
# Real zero-norm indefinite slice with distinct u and nonzero chord difference.
z=[16,24,39,41]
u,v=z[1]-z[0],z[1]+z[0]
w,t=z[3]-z[2],z[3]+z[2]
assert u*v*v==w*t*t and u!=w
s=4*((z[1]**3-z[0]**3)-(z[3]**3-z[2]**3))
assert s==u**3-w**3 and s!=0
print('zero_norm_difference:',(u,v,w,t,s))
U,W,V,h=Q(2,5),Q(319,300),Q(2),Q(101,300)
b=max(Q(0),U+W-V,3*U-2*V)+max(Q(0),U+2*W-V,3*U-V,U-V)
assert 2+b==Q(379,150)<Q(199,75)
assert h+W-U==1
print('local_window:', 'U,W,V,h=',U,W,V,h, 'loss=',b,'energy=',2+b,'margin=',Q(199,75)-2-b)
print('global_ledger:',4-Q(199,300)+Q(199,75),Q(9,2)+Q(199,150),Q(17,3))
assert 4-Q(199,300)+Q(199,75)==Q(599,100)

```

#### 附件原文：window_d_stdout.txt

```text
mixed_collision: ((11, 12, 36, 40), (14, 16, 20, 29), 17741, 5, 11, 327, 501, (1, 4, 2, 9), [(11, 12), (14, 16), (20, 29), (36, 40)])
mixed h= 1 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (99, 91, 91, 8, 2, 2, 12)
mixed h= 2 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (74, 66, 74, 0, 2, 1, 8)
mixed h= 5 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (15, 15, 15, 0, 2, 1, 0)
triangular h= 1 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (1035, 1035, 1035, 0, 2, 1, 44)
triangular h= 2 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (946, 946, 946, 0, 2, 1, 40)
triangular h= 5 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (703, 703, 703, 0, 2, 1, 28)
alternating h= 1 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (1035, 1035, 1035, 0, 2, 2, 44)
alternating h= 2 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (946, 946, 946, 0, 2, 2, 40)
alternating h= 5 E, repeat_u, near_rank, residual, moment_max, ratio_max, touch= (703, 703, 703, 0, 2, 2, 28)
budget: 49/75 overlap: 701/300 ratio_half: 49/150
zero_norm_difference: (8, 40, 2, 80, 504)
local_window: U,W,V,h= 2/5 319/300 2 101/300 loss= 79/150 energy= 379/150 margin= 19/150
global_ledger: 599/100 437/75 17/3

```

---

## 10. 精确指数总账本

以下均为已经完整证明的局部消减，不包含未证明的指数收益。

| 接口 | 估计 | 消费条件 |
|---|---|---|
| D1 混合二次型 | \((M')^\varepsilon\) | 非零范数目标 |
| D2-A 任意重复步长碰撞 | \((M')^\varepsilon n^2\) | 无附加条件 |
| D2 本原比值限制 | \((M')^\varepsilon n^2(1+|\mathcal R|)\) | \(|\mathcal R|\le n^{49/75}\) |
| D2-B 本原乘积限制 | \((M')^\varepsilon n^2R\) | \(R=n^{49/75}\) |
| D3 三矩固定纤维 | \((M')^\varepsilon\) | 任意固定 \(s,S,T\) |
| D4 联合增量近邻 | \((M')^\varepsilon n^2R\) | \(R=n^{49/75}\) |
| D5 中心窗混合能量 | \((M')^\varepsilon m^2B_1B_2\) | \(b_1+b_2\le49/75\) |
| D5 显式真实集合实例 | \((M')^\varepsilon n^{379/150}\) | 式 (7.3)，全部冻结 \(h\) |
| D6 秩近接碰撞 | \((M')^\varepsilon n^2R\) | \(R=n^{49/75}\) |
| 原跨度接触区域 | \((M')^\varepsilon n^{701/300}\) | 全部冻结 \(h\) |

高度损失统一只来自固定次数的整数除数界、实二次单位轨道中的对数因子，以及有限次二进分割。

所有上述损失均可以通过预先缩小辅助 \(\varepsilon\) 吸收到最终任意给定的 \((M')^\varepsilon\) 中。

没有固定正高度幂损失。

---

## 11. 最少待证叶：HRPC-D-RES

经过上述严格消减，本轮可将冻结目标进一步缩减至一个统一剩余命题。

令

\[
R=\lfloor n^{49/75}\rfloor.
\]

定义 \(\mathcal C_h^{\mathrm{res}}\) 为满足以下全部条件的真实秩弦碰撞：

\[
D_i+D_j=D_k+D_l;
\tag{11.1}
\]

对于四个位置的任意两个 \(a<b\)，

\[
|i_a-i_b|>R;
\tag{11.2}
\]

\[
\frac{u_{i_a}u_{i_b}}
{\gcd(u_{i_a},u_{i_b})^2}>R;
\tag{11.3}
\]

并且

\[
(1+|S_{ij}-S_{kl}|)
(1+|T_{ij}-T_{kl}|)>R.
\tag{11.4}
\]

条件 (11.3) 自动排除了所有重复步长。

唯一剩余叶为：

\[
\boxed{
\begin{gathered}
\text{HRPC-D-RES:}\\
|\mathcal C_h^{\mathrm{res}}|
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^{199/75}
\end{gathered}
}
\]

要求对全部真实整数 \(Z\)、全部高度以及全部冻结跨度一致成立。

### 11.1 完整局部返回认证

由 D2-B、D4、D6，

\[
|\mathcal C_h\setminus\mathcal C_h^{\mathrm{res}}|
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^{199/75}.
\]

因此

\[
\boxed{
|\mathcal C_h|
\le
|\mathcal C_h^{\mathrm{res}}|
+
O_{\kappa,\varepsilon}
\left((M')^\varepsilon n^{199/75}\right).
}
\tag{11.5}
\]

所以有严格等价关系：

\[
\boxed{
\text{HRPC-D-RES}
\iff
\text{HRPC-S1}.
}
\]

正向通过式 (11.5)，反向通过子集包含关系。

D5 还可以用于其中满足已预算短中心窗条件的剩余区域，但不能未经计数就将全部剩余碰撞归入这些中心窗。

这一点尚未解决。

---

## 12. 从新剩余叶到全局八阶矩的完整条件返回

为避免将未闭合局部命题冒充全局进展，这里独立核算冻结指数的完整返回。

以下证明仅在 HRPC-D-RES 成立的条件下消费。

### 12.1 高富度截断

在标准化集合 \(Z\) 上，定义

\[
r_4(t)=
\#\{(i_1,i_2,i_3,i_4):
F(z_{i_1})+\cdots+F(z_{i_4})=t\}.
\]

于是

\[
E_{4,F}(Z)=\sum_t r_4(t)^2,
\qquad
\sum_t r_4(t)=n^4.
\]

设截断阈值

\[
r_0=n^{199/100}.
\]

低富度部分满足

\[
\sum_{r_4(t)<r_0}r_4(t)^2
\le r_0n^4=n^{599/100}.
\tag{12.1}
\]

同时，由

\[
F(x)+F(y)
=(x+y)(x^2-xy+y^2+\kappa)
\]

及正化范围内的正因子条件，固定和的二元表示重数为

\[
(M')^\varepsilon.
\]

因此

\[
r_4(t)\ll_\varepsilon(M')^\varepsilon n^2.
\tag{12.2}
\]

### 12.2 高富度秩分割

取任意高富度层

\[
X_r=\{t:r\le r_4(t)<2r\},
\qquad r\ge r_0.
\]

设

\[
q=\max\left(1,
\left\lfloor(r/8)^{1/3}\right\rfloor\right).
\]

将指标区间划分为 \(q\) 个连续区块。

对充分大的 \(n\)，每个区块长度至多为

\[
\ell=\left\lceil\frac nq\right\rceil
\le\left\lceil4nr^{-1/3}\right\rceil.
\]

因此

\[
\ell\le
\left\lceil4n^{1-199/300}\right\rceil
=
\left\lceil4n^{101/300}\right\rceil
\le H.
\tag{12.3}
\]

这完整保留了冻结跨度预算。

四维网格中的单调对角链数量至多为

\[
q^4-(q-1)^4\le4q^3\le r/2.
\]

由于 \(F\) 在标准化范围内严格递增，每个固定和 \(t\) 的非空解盒，在每条单调对角链上至多占据一格。

因此对每个 \(t\in X_r\)，其至少 \(r\) 个表示分布在至多 \(r/2\) 个盒中。

由 Cauchy–Schwarz，同盒中不同表示的有序对数量至少为 \(r\)。

故

\[
r|X_r|
\]

个表示对具有非零秩位移向量，且每个分量的绝对值不超过 \(\ell\)。

### 12.3 按非零位移数量计数

设

\[
L=L_F(Z;H).
\]

将表示对按照非零位移分量数 \(k\) 分类。

\(k=1\) 不可能，因为单个非零弦差无法为零。

\(k=2\) 时，由弦差重数界和两个零位移坐标，贡献至多为

\[
(M')^\varepsilon\ell^2n^3.
\]

\(k=3\) 时，由 Fourier 正交性及 Hölder 不等式，

\[
\int |f_1f_2f_3|
\le
\|f_1\|_2\|f_2\|_4\|f_3\|_4.
\]

再乘一个零位移坐标的 \(n\) 种选择，贡献至多为

\[
(M')^\varepsilon\ell^3n^{3/2}L^{1/2}.
\]

\(k=4\) 时，由四项 Hölder，

\[
\int |f_1f_2f_3f_4|
\le L.
\]

因此贡献至多为

\[
\ell^4L.
\]

合并得到

\[
r|X_r|
\ll_{\kappa,\varepsilon}
(M')^\varepsilon
\left(
\ell^4L+
\ell^3n^{3/2}L^{1/2}
+\ell^2n^3
\right).
\]

乘以 \(r\)，代入 \(\ell\ll nr^{-1/3}\) 和式 (12.2)，有

\[
\boxed{
r^2|X_r|
\ll_{\kappa,\varepsilon}
(M')^\varepsilon
\left(
n^4r^{-1/3}L+
n^{9/2}L^{1/2}
+n^{17/3}
\right).
}
\tag{12.4}
\]

### 12.4 冻结指数精确消费

若 HRPC-D-RES 成立，由第 11 节，

\[
L\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^{199/75}.
\]

代入式 (12.4)，且

\[
r\ge n^{199/100},
\]

主项指数为

\[
4-\frac{199}{300}+\frac{199}{75}
=
\boxed{\frac{599}{100}}.
\]

三非零分量项指数为

\[
\frac92+\frac{199}{150}
=\frac{437}{75}
<\frac{599}{100}.
\]

二非零分量项指数为

\[
\frac{17}{3}
<\frac{599}{100}.
\]

| 全局返回环节 | 指数 | 相对 5.99 的裕量 |
|---|---:|---:|
| 低富度 | \(599/100\) | 0 |
| 四非零位移主项 | \(599/100\) | 0 |
| 三非零位移 | \(437/75\) | \(49/300\) |
| 二非零位移 | \(17/3\) | \(97/300\) |

对高富度层求和，层数为 \(O(\log M')\)，可吸收到高度幂中。

故条件性得到

\[
E_{4,F}(Z)
\ll_{\kappa,\varepsilon}
(M')^\varepsilon n^{599/100}.
\]

这里主项恰好达到冻结指数，而非具有额外正幂裕量。证明依靠直接上界和高度损失吸收，不依靠虚构的严格指数余量。

### 12.5 任意固定整数三次多项式的返回

对于

\[
P(X)=aX^3+bX^2+cX+e,
\]

若 \(a<0\)，先用 \(-P\) 替换，不改变能量。

令

\[
z=3ax+b,\qquad
\kappa=9ac-3b^2.
\]

则

\[
27a^2P(x)
=
z^3+\kappa z+
27a^2e-b^3-\kappa b.
\]

整体非零缩放与整体平移不改变加性碰撞计数。

删除正化阈值以下的元素只涉及 \(O_P(1)\) 个整数，再由 \(L^8\) 三角不等式恢复，得到

\[
\boxed{
\text{HRPC-D-RES}
\Longrightarrow
E_{4,P}(A)
\ll_{P,\varepsilon}
M^\varepsilon N^{5.99}.
}
\]

全局条件返回完整闭合。

---

## 13. 终局审计与未解决事项

本轮终局状态

**PARTIAL_CONSUMABLE**

| 项目 | 结果 |
|---|---|
| 无条件全局指数增益 | **0** |
| 条件全局指数增益 | **1/100** |
| 新增混合中心窗指数 | **379/150** |
| 剩余统一待证叶 | **HRPC-D-RES** |
| HRPC-S1 完整证明 | 未完成 |
| HRPC-S1 渐近反例 | 未发现 |

本轮最值得保留的新数学工具，是 D3 的弦对乘积恒等式

\[
\boxed{
uw(v-t-S)(v-t+S)
=
\frac{S(s-S^3-4\kappa S)}3-T^2.
}
\]

它将不同物理步长、中心距离以及真实秩接触退化统一纳入一个整数因式分解框架，并产生了可严格消费的混合中心窗估计 D5。

D2 则提供了另一条独立的统一算术消减：先提取本原步长比值，再使用判别式一致的二次域范数计数，消除全部重复步长及低复杂度混合系数碰撞。

**真正尚未解决的困难**，是高度不受额外限制、秩间隔很大、所有本原步长比值复杂度均较高，而且一次与二次增量相差较大的四条真实整数弦之间，是否仍可形成超过冻结指数预算的碰撞集合。

现有证明不能将这一剩余区域自动限制在 D5 的可消费中心窗内；所需分割成本也不能无条件吸收。因此不得宣布 HRPC-S1 已经证毕。

本轮新增定理均为数学纸笔证明，辅以实际执行的精确整数实验；未进行 Lean 编译认证。专家原稿的部分嵌入公式在文本读取时缺失，未声称逐字核验这些缺失公式。本轮指数及返回链均按启动提示词重新独立推导。

```text
status = PARTIAL_CONSUMABLE

target_exponent_gain = 0
conditional_target_exponent_gain = 1/100

new_consumable_tools =
    D1_UNIFORM_MIXED_QUADRATIC_NORM
    D2_PRIMITIVE_STEP_RATIO_COMPRESSION
    D3_CHORD_PAIR_THREE_MOMENT_RIGIDITY
    D4_JOINT_MOMENT_NEIGHBORHOOD
    D5_MIXED_CENTER_WINDOW_NO_CARRY
    D6_RANK_PROXIMITY_ELIMINATION

remaining_leaf = HRPC-D-RES

full_HRPC_S1_proof = false
rigorous_asymptotic_counterexample = false
all_height_uniformity_of_proved_tools = true
frozen_rank_span_preserved = true
repository_modified = false
drive_modified = false
```

END TARGETED-R1 WINDOW D
