TARGETED-R1 — WINDOW B

批次：`CMR-EXP-FINAL-TARGETED-R1-20261201`

状态：`PARTIAL_CONSUMABLE`

**gain = 0**

本轮取得三个无条件、可独立审计的数学增量：

- 扩大低导子的已支付范围至 \(r\le H^{1741/1140}\)，并且满足 SFR 的实际指数预算，而非要求每个导子达到更强的 \(r^{1+\varepsilon}\) 界。
- 建立空间频率导子、和值频率导子、二进条件质量增量之间的精确对应，以及跨导子的正交关系和带符号碰撞方差公式。
- 利用二元三次范数方程，建立覆盖全部奇 \(w\)、全部导子及 Fejér 权长尾的非负模计数上界。

上述结果尚不足以闭合 SFR。以下严格区分无条件定理、条件消费链和剩余待证估计，不将局部推进计入最终指数收益。

## 一、消费账本

记

\[
\mathfrak S_Q(w)=\frac14+
\sum_{\substack{r\mid Q\\r\ge2}}\frac{T_r(w)}r.
\]

冻结尺度保持不变：

\[
H=M\asymp N^2,\qquad Q\asymp H^{8/3},
\qquad J=\left\lfloor\frac Q{4H}\right\rfloor.
\]

本轮新设低导子截止指数

\[
\boxed{a_0=\frac{1741}{1140}
=1.527192982456\ldots}
\]

| 消费环节 | 输出界 | 状态 |
|---|---:|---|
| Fejér 物理层返回因子 | \(64Q^2/J^3\asymp H^{1/3}\) | 已证 |
| 专家 3 原小盒截止 | \(r\le H^{80/53}\) | 原稿结果 |
| 点态绝对值化在实际预算下的截止 | \(r\le H^{227/150}\) | 已证 |
| 本轮改进后的低导子截止 | \(r\le H^{1741/1140}\) | 本轮已证 |
| 低导子累计贡献 | \(O_\varepsilon(H^{2/75+\varepsilon})\) | 本轮已证 |
| 高导子带符号累计贡献 | \(O_\varepsilon(H^{2/75+\varepsilon})\) | **待证** |
| 全导子非负模计数粗界 | \(O_\varepsilon(H^{4/3+\varepsilon})\) | 本轮已证 |
| 目标整数表示数 | \(O_\varepsilon(H^{9/25+\varepsilon})\) | 条件成立 |
| 最终八阶矩 | \(O_\varepsilon(M^\varepsilon N^{5.99})\) | 条件成立 |

精确的最终返回指数为

\[
\frac13+\frac{2}{75}=\frac9{25}.
\]

因此一旦补齐高导子估计，就有

\[
N^{1-28\delta-o(1)}
\ll_\varepsilon
H^{9/25+\varepsilon}
\ll_\varepsilon N^{18/25+2\varepsilon},
\]

从而

\[
28\delta\ge1-\frac{18}{25}
=\frac7{25},
\qquad
\boxed{\delta\ge\frac1{100}}.
\]

该消费链没有新增集合提取损失、盒数损失或导子数量的幂次损失。

## 二、只读来源与实际版本核验

### 2.1 专家 3 原稿

已成功读取完整原稿：

[EXP_GEN3_FINAL_01_Expert3_D3_BFC.md](https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit)

初次文本接口遗漏了部分内嵌数学公式，随后通过另一只读接口取得包含全部 LaTeX 公式、表格及章节的完整文本。

本轮实际使用原稿中的：

- 富表示值提取式 (2)；
- 正权整数返回式 (3)–(4)；
- 二进驻点精确公式 (7)；
- 分支相位式 (8)–(9)。

原稿更上游任务书的提取前提按本次冻结接口使用，未越权读取其他历史材料。

### 2.2 Lean 源码

三个文件均实际读取成功，返回的 blob SHA 与启动提示词完全一致。

| 文件 | 实际 blob SHA |
|---|---|
| [FejerSamplingKit.lean](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/FejerSamplingKit.lean) | `144254f453fe851771b2b4032572b7fc3128ec3a` |
| [LinnikZeroDiagMajorantKit.lean](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/LinnikZeroDiagMajorantKit.lean) | `872c500f532550bbf60bcf4261ab10aca9f15a1b` |
| [CongruenceVarianceCircleKit.lean](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/CongruenceVarianceCircleKit.lean) | `8100b0e3eced327fa8cc977a93b18bb9dc33607e` |

源码中实际存在且与本轮机制相关的接口如下。

| Lean 定理 | 可迁移机制 |
|---|---|
| `fejer_identity` | 正权与有限三角 Fourier 系数的精确转换 |
| `fejerKernel_le_inv_sq` | Fejér 权远离中心时的平方衰减 |
| `integral_normSq_expPoly_mul_phase` | 带相位的精确碰撞相关 |
| `minor_arc_pointwise_majorant_bound` | 保留实部符号的积分主控 |
| `modOrthogonality_sum` | 有限模正交性 |
| `qFiber_energy_identity` | 同余纤维能量恒等式 |
| `principalFiberGaussSum_dft_eq_ramanujanSum` | Ramanujan 和形式的导子筛选 |

**迁移边界：**这些源码提供正交性、正权和带符号相关的代数基础，但并不提供当前三次曲面的算术抵消估计。本轮没有调用其中的 GRH、Goldbach 参数平衡或素数上筛作为三次曲面估计。

未运行 Lean 编译器，以下新定理属于给出完整数学证明的非形式化结果，不声称已经通过 Lean 内核验证。

## 三、定理 B1：按实际 SFR 预算扩大低导子支付范围

### 3.1 定理陈述

设

\[
R=\frac rH,\qquad r=2^j,\qquad r\mid Q.
\]

对任意奇数 \(w\)，有一致估计

\[
\boxed{
\frac{|T_r(w)|}{r}
\ll_\varepsilon r^\varepsilon
\left(
\frac{r^{79/40}}{H^3}
+\frac{r^{19/10}}{H^{23/8}}
+\frac{r^{13/8}}{H^{5/2}}
\right).
}
\tag{B1}
\]

因此

\[
\boxed{
\sum_{\substack{r\mid Q\\2\le r\le H^{1741/1140}}}
\frac{|T_r(w)|}{r}
\ll_\varepsilon H^{2/75+\varepsilon}.
}
\tag{B2}
\]

这里允许低导子绝对值化，是因为其损失已被精确支付。高导子仍整体保留符号，不作相同处理。

### 3.2 驻点分支的局部常性

记

\[
d=\lfloor j/2\rfloor,\qquad h=j-d,
\]

并写

\[
D(u,v)=1+2u^3+4v^3.
\]

对于本原频率 \(\mathbf m\)，空间相位为

\[
g(u,v)=w(m_1+m_2u+m_3v)D(u,v)^{-1/3}.
\]

令

\[
a=m_2-2m_1u^2,\qquad
b=m_3-4m_1v^2.
\]

直接求导得到

\[
\begin{pmatrix}
g_u\\g_v
\end{pmatrix}
=
wD^{-4/3}
\begin{pmatrix}
1+4v^3&-2u^2v\\
-4uv^2&1+2u^3
\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}.
\]

中间矩阵的行列式为

\[
(1+4v^3)(1+2u^3)-8u^3v^3
=D(u,v),
\]

它是二进单位。

故驻点条件严格等价于

\[
m_2\equiv2m_1u^2\pmod{2^d},
\]

\[
m_3\equiv4m_1v^2\pmod{2^d}.
\]

当 \(d\ge6\) 时，本原性强制

\[
v_2(m_1)=0,\quad
v_2(m_2)=1,\quad
v_2(m_3)=2.
\]

于是

\[
K_r(w;\mathbf m)=O(1).
\tag{B3}
\]

现在固定 \(m_1,m_2\)，并固定 \(m_3\bmod 2^{14}\)。

对于每个确切二进驻点 \(u_0,v_0\)，近似驻点可以参数化为

\[
u=u_0+2^{d-2}i,\qquad
v=v_0+2^{d-3}k.
\]

在 \(d\ge10\) 时，

\[
3(d-3)\ge j.
\]

由于相位在二进单位区域具有整系数局部展开，三次及以上增量全部消失模 \(2^j\)。一次项因确切驻点条件为零。

剩下的二次修正项，在除以 \(2^j\) 后分母至多为 \(2^7\)。因此修正系数只依赖固定数量的低位数据。

固定 \(m_3\bmod 2^{14}\) 足以固定这些数据：此时

\[
s=\frac{m_3}{4m_1}
\]

固定模 \(2^{12}\)，选定符号分支后，其平方根至少固定模 \(2^{11}\)。

所以原指数和可以写成有界个局部常系数相位之和，其变化部分为

\[
f(s)=wm_1(A+4\sigma s^{3/2})^{2/3},
\qquad A=1+2u_0^3.
\tag{B4}
\]

这里 \(A\) 是奇单位，\(\sigma\in\{-1,1\}\)。

这一步确认了后续一维 Weyl 估计的系数一致性。

### 3.3 四次 Taylor 系数的精确赋值

写

\[
m_3=m_{30}+2^{14}\ell,\qquad
s=s_0+\frac{2^{12}}{m_1}\ell.
\]

在任意整数中心展开 \(f\)，记四次系数为 \(c_4\)。

利用

\[
(A+4\sigma s^{3/2})^{2/3}
=A^{2/3}\sum_{k\ge0}
\binom{2/3}{k}
\left(\frac{4\sigma}{A}\right)^k
s^{3k/2},
\]

检查各项四次系数的二进赋值。

其中 \(k=1\) 给出

\[
\begin{aligned}
v_2(c_{4,1})
&=v_2(2/3)+v_2(4)
+48+v_2\binom{3/2}{4}\\
&=1+2+48-7\\
&=44.
\end{aligned}
\]

对偶数 \(k\ge2\)，内层指数 \(3k/2\) 为整数，其四次二项式系数为整数，赋值严格大于 \(44\)。

对奇数 \(k\ge3\)，有

\[
v_2\binom{3k/2}{4}=-7,
\]

但外层至少含有 \(4^3\)，因此对应赋值至少为

\[
48+6-7=47.
\]

故最低赋值项唯一，从而

\[
\boxed{v_2(c_4)=44.}
\tag{B5}
\]

其余 Taylor 系数均为二进整数。事实上，内层 \(n\) 次系数的赋值下界可取

\[
12n-n-v_2(n!)\ge10n.
\]

该结论对整数展开中心一致。

### 3.4 不固定原稿盒长的四次 Weyl 界

本轮改进点在这里。

不再预先令 \(R=r^{27/80}\)，而是保留实际第三坐标区间长度 \(L\)。

在上述固定低位类中，再按

\[
\ell\equiv\ell_0\pmod{2^b},
\qquad b=\lceil j/5\rceil
\]

分组。

由于

\[
5b\ge j,
\]

每组相位模 \(r\) 精确截断为四次多项式。由 (B5)，其四次首项既约分母满足

\[
q_4=2^{j-4b-44}\asymp r^{1/5}.
\]

有限个较小 \(j\) 可并入绝对常数。

对于长度 \(U\) 的四次多项式和，三次 Weyl 差分给出

\[
|S|^8
\ll
U^4
\sum_{|h_1|,|h_2|,|h_3|<U}
\min\left(
U,\frac1{\|24\theta h_1h_2h_3\|}
\right),
\]

其中 \(\theta\) 为四次首项系数。

零差分项贡献 \(O(U^7)\)。非零差分按乘积

\[
n=|h_1h_2h_3|
\]

归组，其重数由三重除数函数控制。再按首项既约分母分块，得到

\[
|S|\ll_\varepsilon
U^{1+\varepsilon}
\left(
q_4^{-1}+U^{-1}+q_4U^{-4}
\right)^{1/8}.
\tag{B6}
\]

因 \(24\) 带来的分母约化只改变常数，该界不需要额外的有理逼近假设。

展开右侧：

\[
|S|\ll_\varepsilon
U^\varepsilon
\left(
Ur^{-1/40}
+U^{7/8}
+U^{1/2}r^{1/40}
\right).
\]

每组长度至多为

\[
U\ll 1+Lr^{-1/5},
\]

组数至多为 \(O(r^{1/5})\)。

当 \(L\ge r^{1/5}\) 时，逐组求和得到

\[
\boxed{
\left|\sum_{m_3\in I}K_r(w;\mathbf m)\right|
\ll_\varepsilon
r^\varepsilon
\left(
Lr^{-1/40}
+L^{7/8}r^{1/40}
+L^{1/2}r^{1/8}
\right).
}
\tag{B7}
\]

当 \(L\le r^{1/5}\) 时，由

\[
L^{7/8}r^{1/40}\ge L,
\]

同一结论也由点态界成立。

因此 (B7) 对所有区间长度一致。

### 3.5 带三角权返回

对 \(m_3\) 的三角权使用层集分解：

\[
\omega_r(m_3)
=\int_0^1
\mathbf1_{\{\omega_r(m_3)>u\}}\,du.
\]

每个层集为整数区间，故 (B7) 直接适用，不引入幂次损失。

再对 \(m_1,m_2\) 求和。其有效取值总数为 \(O(R^2)\)，于是

\[
|T_r(w)|
\ll_\varepsilon r^\varepsilon
\left(
R^3r^{-1/40}
+R^{23/8}r^{1/40}
+R^{5/2}r^{1/8}
\right).
\]

除以 \(r\)，代入 \(R=r/H\)，即得到 (B1)。

当 \(rJ/Q\le1\) 时，非零本原频率根本不进入支撑，此时结论平凡成立。

### 3.6 精确指数支付

令 \(r=H^a\)，则 (B1) 三项的 \(H\)-指数分别为

\[
\begin{aligned}
e_1(a)&=\frac{79}{40}a-3,\\
e_2(a)&=\frac{19}{10}a-\frac{23}{8},\\
e_3(a)&=\frac{13}{8}a-\frac52.
\end{aligned}
\]

取

\[
a_0=
\frac{\frac{23}{8}+\frac2{75}}{19/10}
=\frac{1741}{1140}.
\]

精确计算得到

\[
e_1(a_0)=\frac{739}{45600},
\]

\[
e_2(a_0)=\frac2{75},
\]

\[
e_3(a_0)=-\frac{167}{9120}.
\]

三者均不超过 \(2/75\)。

**低导子截止指数比较**

| | |
|---|---:|
| 专家 3 原小盒截止 | **1.509434** |
| 点态界 + SFR 预算 | **1.513333** |
| 本轮 B1 + SFR 预算 | **1.527193** |

横向比较区间为 1.490–1.535，仅展示低导子指数推进，不代表最终目标收益。

由于导子为二次幂，累计求和至多增加 \(O(\log H)\)，可吸收入 \(H^\varepsilon\)。

定理 B1、B2 证毕。

---

## 四、定理 B2：带符号导子的精确二进鞅结构

这是本轮从三个 Lean 工具包迁移得到的主要结构性工具。

与专家原稿逐导子控制不同，这里将所有导子组织成同一个非负条件质量过程。

### 4.1 定义物理层条件质量

定义

\[
\rho(x)=W(x)\mathbf1_{\{x\text{ 奇}\}},
\]

\[
\gamma=\frac{J^3}{64Q^3}\asymp H^{-3}.
\]

对任意 \(r\mid Q,\ r\ge2\)，以及奇剩余类 \(t\bmod r\)，定义

\[
C_r(t)=
\sum_{\substack{x,y,z\bmod Q\\
F(x,y,z)\equiv t\pmod r}}
\rho(x)\rho(y)\rho(z).
\tag{B8}
\]

再定义归一化条件质量

\[
S_r(t)=\gamma rC_r(t).
\tag{B9}
\]

显然

\[
S_r(t)\ge0.
\]

注意：这里所有 \(C_r\) 都使用同一个冻结模长 \(Q\) 和同一个权 \(W\)，没有重新选择各导子的物理权。

### 4.2 精确前缀公式

**定理：**若 \(t\equiv w^3\pmod r\)，则

\[
\boxed{
S_r(t)=\frac14+
\sum_{\substack{s\mid r\\s\ge2}}\frac{T_s(w)}s.
}
\tag{B10}
\]

证明：

展开 Fejér 权：

\[
W(x)=\frac4J
\sum_{|n|<J}
\left(1-\frac{|n|}{J}\right)e_Q(nx).
\]

由于 (B8) 的约束只依赖模 \(r\) 的坐标，分别对三个坐标的高位提升求和，正交性强制

\[
n_i=\frac Qr m_i.
\]

因此

\[
C_r(t)=\frac{64}{J^3}
\left(\frac Qr\right)^3
\sum_{\mathbf m}
\prod_i\omega_r(m_i)
\sum_{\mathbf x\in\Omega_r(w)}
e_r(\mathbf m\cdot\mathbf x).
\]

零频内和为 \(r^2/4\)。

其余频率唯一分解为

\[
\mathbf m=\frac rs\mathbf n,
\qquad s\mid r,
\]

其中 \(\mathbf n\) 至少有一个奇坐标。

由精确提升数，

\[
\sum_{\mathbf x\in\Omega_r(w)}
e_r\left(\frac rs\mathbf n\cdot\mathbf x\right)
=
\left(\frac rs\right)^2sK_s(w;\mathbf n).
\]

同时

\[
\omega_r\left(\frac rs n_i\right)=\omega_s(n_i).
\]

乘以 \(\gamma r\)，得到 (B10)。

证毕。

这一恒等式说明：不仅最终导子和非负，**任意完整导子前缀也非负。**

### 4.3 相邻导子的精确符号翻转

因为

\[
C_{r/2}(t)=C_r(t)+C_r(t+r/2),
\]

对 \(r\ge4\) 有

\[
\boxed{
S_{r/2}(t)=\frac12
\left(S_r(t)+S_r(t+r/2)\right).
}
\tag{B11}
\]

定义

\[
D_r(t)=S_r(t)-S_{r/2}(t).
\]

由 (B10)，

\[
\boxed{
D_r(t)=\frac{T_r(w)}r,
\qquad t\equiv w^3\pmod r.
}
\tag{B12}
\]

并且

\[
\boxed{
D_r(t)=\frac{\gamma r}{2}
\left(C_r(t)-C_r(t+r/2)\right).
}
\tag{B13}
\]

特别地，

\[
\boxed{
D_r(t+r/2)=-D_r(t).
}
\tag{B14}
\]

**相邻导子的条件质量分解**

```
                 父导子 r/2
             S = (S₊ + S₋)/2
              /             \
          子类 t         子类 t + r/2
          S + Dᵣ          S − Dᵣ
```

同层增量严格反号；固定路径未必抵消

这比一般的逐导子三角不等式提供更多信息，但必须注意：兄弟节点之间的抵消并不自动推出固定 \(w\) 路径上的抵消。

### 4.4 物理权差分公式

在 \(r\ge4\) 时，若 \(x\) 为奇数，则

\[
(x+r/2)^3\equiv x^3+r/2\pmod r.
\]

因此平移第一个坐标，把 \(C_r(t)\) 的支持双射到 \(C_r(t+r/2)\) 的支持。

由此得到精确的物理层带符号差分：

\[
\boxed{
\begin{aligned}
D_r(t)=\frac{\gamma r}{2}
\sum_{\substack{x,y,z\bmod Q\\
x,y,z\text{ 奇}\\F(x,y,z)\equiv t\pmod r}}
&\bigl(W(x)-W(x+r/2)\bigr)\\
&{}\cdot W(y)W(z).
\end{aligned}
}
\tag{B15}
\]

此处没有引入绝对值。

(B15) 是相邻导子精确关系的一个可独立形式化版本。

---

## 五、定理 B3：从空间驻点和转为一维和值频率的带符号乘积

### 5.1 新的 Fourier 表达式

定义

\[
A_r(a)=\sum_{x\bmod Q}\rho(x)e_r(ax^3).
\tag{B16}
\]

由模正交性直接得到

\[
C_r(t)=\frac1r
\sum_{a\bmod r}
e_r(-at)A_r(a)A_r(2a)A_r(4a).
\]

即

\[
S_r(t)=\gamma
\sum_{a\bmod r}
e_r(-at)A_r(a)A_r(2a)A_r(4a).
\tag{B17}
\]

对于 \(r\ge4\)，偶数 \(a\) 的全部贡献恰好等于 \(S_{r/2}(t)\)，因为

\[
A_r(2b)=A_{r/2}(b).
\]

所以

\[
\boxed{
\frac{T_r(w)}r
=
\gamma\sum_{\substack{a\bmod r\\a\text{ 奇}}}
e_r(-aw^3)
A_r(a)A_r(2a)A_r(4a).
}
\tag{B18}
\]

这是空间三维本原频率盒与和值一维本原频率之间的精确对应。

特别值得保留的性质是：系数 \(1,2,4\) 形成同一个二进频率轨道

\[
a\longmapsto2a\longmapsto4a.
\]

因此不能把三个指数和视为彼此无关的任意函数后分别取模。

### 5.2 全导子的共同 Fourier 主控

令 \(r_0\) 为不超过 \(H^{1741/1140}\) 的最大二次幂。

定义高导子尾和

\[
G(t)=\sum_{\substack{r\mid Q\\r>r_0}}D_r(t).
\]

将所有导子的本原频率提升到模 \(Q\)，得到

\[
\boxed{
G(t)=\gamma
\sum_{\substack{b\bmod Q\\
(Q/r_0)\nmid b}}
e_Q(-bt)
A_Q(b)A_Q(2b)A_Q(4b).
}
\tag{B19}
\]

于是

\[
\mathfrak S_Q(w)=S_{r_0}(w^3)+G(w^3).
\tag{B20}
\]

定理 B1 已经支付

\[
0\le S_{r_0}(t)
\ll_\varepsilon H^{2/75+\varepsilon}.
\]

因此 SFR 等价于以下单侧高频主控命题：

\[
\boxed{
\sup_{\substack{t\bmod Q\\t\text{ 奇}}}
G(t)\ll_\varepsilon H^{2/75+\varepsilon}.
}
\tag{B-HF}
\]

这里是单侧上界，不是绝对值上界。

这保留了高导子之间的全部可能抵消，并且消除了原稿假设 \(\mathcal D_\eta\) 中的任意频率盒量词。

(B-HF) 尚未证明。

### 5.3 跨导子的精确正交性

在模 \(Q\) 的奇剩余类上定义均匀期望

\[
\mathbb E_{\mathrm{odd}}f
=\frac2Q\sum_{\substack{t\bmod Q\\t\text{ 奇}}}f(t).
\]

由兄弟节点反号关系，

\[
\mathbb E_{\mathrm{odd}}D_r=0.
\]

如果 \(s<r\)，由于二次幂导子的整除关系，\(D_s\) 在平移 \(r/2\) 下不变，而 \(D_r\) 反号。

因此

\[
\boxed{
\mathbb E_{\mathrm{odd}}D_sD_r=0
\qquad(s\ne r).
}
\tag{B21}
\]

从而

\[
\boxed{
\mathbb E_{\mathrm{odd}}
\left(\mathfrak S_Q-\frac14\right)^2
=
\sum_{\substack{r\mid Q\\r\ge4}}
\mathbb E_{\mathrm{odd}}D_r^2.
}
\tag{B22}
\]

这是无损的跨导子 \(L^2\) 正交分解。

注意其适用范围为奇 \(t\) 的均匀平均，不能直接将它解释为逐个奇 \(w\) 的一致界。

### 5.4 带符号碰撞方差

写

\[
B(\mathbf x)=\rho(x_1)\rho(x_2)\rho(x_3).
\]

定义加权碰撞计数

\[
L_r(h)=
\sum_{\substack{\mathbf x,\mathbf y\bmod Q\\
F(\mathbf x)-F(\mathbf y)\equiv h\pmod r}}
B(\mathbf x)B(\mathbf y).
\]

二次幂模数的本原 Ramanujan 和满足

\[
\sum_{\substack{a\bmod r\\a\text{ 奇}}}e_r(ah)
=
\frac r2
\left(
\mathbf1_{h\equiv0\pmod r}
-\mathbf1_{h\equiv r/2\pmod r}
\right).
\]

利用 (B18) 与有限 Fourier 正交性，得到

\[
\begin{aligned}
\mathbb E_{\mathrm{odd}}D_r^2
&=
2\gamma^2
\sum_{\substack{a\bmod r\\a\text{ 奇}}}
|A_r(a)A_r(2a)A_r(4a)|^2\\
&=
\gamma^2r
\left(L_r(0)-L_r(r/2)\right).
\end{aligned}
\]

即

\[
\boxed{
\mathbb E_{\mathrm{odd}}D_r^2
=
\gamma^2r
\left(L_r(0)-L_r(r/2)\right)\ge0.
}
\tag{B23}
\]

该公式直接对应 `CongruenceVarianceCircleKit` 的模纤维能量与 Ramanujan 投影机制，同时吸收了 `LinnikZeroDiagMajorantKit` 保留相关项符号的思想。

但是，这里不能使用 Linnik 的零对角结论。

原因是 \(L_r(0)\) 含有真正的对角贡献

\[
\sum_{\mathbf x}B(\mathbf x)^2,
\]

而 \(L_r(r/2)\) 不含该贡献。它并没有在差分中自动消失。

---

## 六、定理 B4：全部奇 \(w\) 的无条件非负模计数主控

下面给出一个不依赖驻点估计、不依赖 Fourier 绝对值化的全导子粗界。

虽然指数远未达到 SFR，但它提供了独立的算术上界，并且严格处理 Fejér 权长尾。

### 6.1 二元三次范数纤维引理

设

\[
a,b\in\{1,2,4\},\qquad a\ne b.
\]

对任意非零整数 \(n\)，有

\[
\boxed{
\#\{(u,v)\in[-L,L]^2\cap\mathbb Z^2:
au^3+bv^3=n\}
\ll_\varepsilon L^\varepsilon.
}
\tag{B24}
\]

这里隐常数对 \(|n|\ll L^3\) 一致。

证明：

取三次域

\[
K=\mathbb Q(\theta),\qquad
\theta^3=a^2b.
\]

由于 \(a^2b\) 不是有理立方，该扩张次数为三。

对

\[
\alpha=au+\theta v
\]

有

\[
N_{K/\mathbb Q}(\alpha)
=a^3u^3+a^2bv^3
=a^2n.
\]

因此主理想 \((\alpha)\) 的范数为 \(|a^2n|\)。

每个有理素数在三次域中至多对应三个素理想。由理想唯一分解，范数固定为 \(|a^2n|\) 的整理想数量至多为

\[
\tau(|a^2n|)^3
\ll_\varepsilon L^\varepsilon.
\]

对于同一个主理想，任意两个生成元之比均为单位。

由于 \(K\) 为一个实嵌入和一对复嵌入的三次域，所有生成元的嵌入绝对值均为 \(O(L)\)。又因范数非零，任意嵌入绝对值都有 \(L^{-O(1)}\) 的下界。

故实嵌入绝对值的对数仅落在长度 \(O(\log L)\) 的区间中。

按长度为 \(1\) 的对数区间分组。同组两个生成元之比为单位，其全部嵌入绝对值均被绝对常数控制。代数整数在 Minkowski 嵌入下构成离散格，因此这种单位只有有限多个。

每个主理想对应 \(O(\log L)\) 个可能生成元。

吸收对数损失，得到 (B24)。

证毕。

这里不需要唯一因子分解整环，只使用理想的唯一分解。

### 6.2 同余版本

若

\[
|u|\le L_1,\qquad |v|\le L_2,\qquad L_1\le L_2,
\]

则对任意剩余类 \(c\bmod r\)，有

\[
\#\{(u,v):au^3+bv^3\equiv c\pmod r,\ u,v\text{ 奇}\}
\ll_\varepsilon
L_2^\varepsilon
\left(1+\frac{L_2^3}{r}\right).
\tag{B25}
\]

因为可能的整数和值落在长度 \(O(L_2^3)\) 的区间内，每个模 \(r\) 剩余类只容许

\[
O\left(1+\frac{L_2^3}{r}\right)
\]

个整数和值。

且 \(au^3+bv^3=0\) 不可能有非零整数解，因为 \(b/a\) 不是有理立方。奇数限制排除了 \((0,0)\)。

故所有纤维都可以使用 (B24)。

### 6.3 Fejér 权长尾的严格支付

以模 \(Q\) 的中心代表元表示每个坐标，使

\[
|x|\le Q/2.
\]

由 Fejér 权的正弦表达式及

\[
|\sin(\pi x/Q)|\ge\frac{2|x|}{Q},
\]

得到

\[
\boxed{
W(x)\ll \min\left(1,\frac{H^2}{|x|^2}\right).
}
\tag{B26}
\]

按二进尺度分解三个坐标。令各尺度满足

\[
H\le L_1\le L_2\le L_3\ll Q.
\]

这里允许重新排序坐标，但对应系数仍分别来自 \(1,2,4\)，且任意两个系数之比都不是有理立方。

固定最大尺度 \(L_3\) 所对应的坐标。剩余两坐标使用 (B25)，得到该盒中的无权模计数界

\[
\ll_\varepsilon
Q^\varepsilon L_3
\left(1+\frac{L_2^3}{r}\right).
\]

乘上三个坐标的权上界，得到

\[
\begin{aligned}
C_r^{\rm box}(t)
&\ll_\varepsilon
Q^\varepsilon
\frac{H^6}{L_1^2L_2^2L_3^2}
L_3\left(1+\frac{L_2^3}{r}\right)\\
&=
Q^\varepsilon
\left(
\frac{H^6}{L_1^2L_2^2L_3}
+
\frac{H^6L_2}{rL_1^2L_3}
\right).
\end{aligned}
\]

利用 \(L_i\ge H\) 及 \(L_2\le L_3\)，有

\[
\frac{H^6}{L_1^2L_2^2L_3}\le H,
\]

\[
\frac{H^6L_2}{rL_1^2L_3}\le\frac{H^4}{r}.
\]

二进尺度组合只有 \(O(\log^3Q)\) 个，故

\[
\boxed{
C_r(t)\ll_\varepsilon
H^\varepsilon\left(H+\frac{H^4}{r}\right)
}
\tag{B27}
\]

对全部奇 \(t\)、全部 \(r\mid Q\) 一致。

归一化后，

\[
\boxed{
0\le S_r(t)\ll_\varepsilon
H^\varepsilon\left(\frac r{H^2}+H\right).
}
\tag{B28}
\]

特别是 \(r=Q\) 时，

\[
\boxed{
C_Q(t)\ll_\varepsilon H^{4/3+\varepsilon},
}
\]

\[
\boxed{
\mathfrak S_Q(w)\ll_\varepsilon H^{1+\varepsilon}.
}
\tag{B29}
\]

### 6.4 收益评估

(B29) 是完整、无条件的正权模计数界，覆盖原权的全部长尾，不依赖逐项 Fourier 绝对值化。

但是其归一化指数仍为

\[
1,
\]

目标为

\[
\frac2{75}.
\]

缺口为

\[
\boxed{1-\frac2{75}=\frac{73}{75}.}
\]

所以该粗界只能作为后续主控估计的安全上界，不足以产生全局正指数收益。

---

## 七、反例、退化与不可消费捷径

### 7.1 零频及退化频率

零频贡献精确为 \(1/4\)，已完全支付。

对于较大导子，任一坐标频率为零都与

\[
v_2(m_1)=0,\quad
v_2(m_2)=1,\quad
v_2(m_3)=2
\]

不相容。

因此零坐标频率不会形成遗漏的高导子主项。

对专家原稿中的共同无平方因子方向 \(\mathcal E\)，半径 \(R\) 内的频率数满足

\[
|\mathcal E\cap[-R,R]^3|
\ll\sum_{d\le R}(R/d)^{3/2}
\ll R^{3/2}.
\]

又因为

\[
R\le r^{5/8},
\]

结合点态界有

\[
\frac1r\sum_{\mathbf m\in\mathcal E}
\left|\prod_i\omega_r(m_i)K_r(w;\mathbf m)\right|
\ll r^{-1/16}.
\]

所以这些方向在所有导子上的累计贡献为 \(O(1)\)。

(B-HF) 可以继续包含这些已支付方向，也可以将其显式剔除，两种处理不会改变指数账本。

### 7.2 严格反例：鞅正交性不能单独推出一致上界

以下构造不是立方曲面反例，而是对纯抽象鞅主控机制的严格反例。

仍取

\[
r_0\asymp H^{1741/1140}.
\]

固定奇剩余类 \(t_0\bmod Q\)，令

\[
\mathcal B=
\{t\bmod Q:t\equiv t_0\pmod{r_0}\},
\qquad
|\mathcal B|=\frac Q{r_0}.
\]

取

\[
L=H^{1/2},
\]

构造非负函数

\[
S_Q^*(t)=
\frac14+
L\mathbf1_{\{t=t_0\}}
-\frac{L}{|\mathcal B|}
\mathbf1_{\{t\in\mathcal B\}}.
\tag{B30}
\]

因为

\[
\frac{L}{|\mathcal B|}
\asymp H^{1/2+1741/1140-8/3}=o(1),
\]

故对充分大的 \(H\)，该函数处处非负。

将 \(S_Q^*\) 按二进剩余类条件平均，得到 \(S_r^*\)。它具有与 (B11)、(B14)、(B21) 完全相同的抽象性质。

甚至对所有 \(r\le r_0\)，均有

\[
S_r^*(t)=\frac14.
\]

也就是说，全部低导子完全没有误差。

但沿 \(t_0\) 的高导子路径，

\[
S_r^*(t_0)
=\frac14+L\frac{r-r_0}{Q},
\]

所以

\[
D_r^*(t_0)=\frac{Lr}{2Q}>0
\qquad(r>r_0).
\]

所有高导子增量同号累积，最终

\[
S_Q^*(t_0)\asymp H^{1/2},
\]

远远超过 \(H^{2/75}\)。

另一方面，它的均方误差却只有

\[
\begin{aligned}
\mathbb E_{\mathrm{odd}}
\left(S_Q^*-\frac14\right)^2
&=\frac{2L^2}{Q}
\left(1-\frac1{|\mathcal B|}\right)\\
&\asymp H^{-5/3}.
\end{aligned}
\]

**因此，即使同时具备非负性、全部低导子精确控制、兄弟反号、跨导子正交以及很强的平均方差界，仍不足以推出 SFR。**

必须加入真实三次曲面的额外算术信息。

### 7.3 平均值控制不能覆盖真实富表示值

由

\[
\sum_{x\bmod Q}\rho(x)=\frac{2Q}{J},
\]

可得

\[
\mathbb E_{\mathrm{odd}}\mathfrak S_Q=\frac14.
\]

因此 Markov 不等式给出

\[
\mathbb P_{\mathrm{odd}}
\left(
\mathfrak S_Q>H^{2/75}
\right)
\ll H^{-2/75}.
\]

这说明 SFR 的阈值对绝大多数奇剩余类成立。

但专家原稿的提取过程只保证存在一个真实富表示值，并未保证该值避开上述异常集合。

故这一平均意义结果不能消费到最终目标。

---

## 八、一个新的可量化高矩主控入口

本节不增加第二个必须证明的叶子，而是给出证明 (B-HF) 的一个充分条件。

由 (B19)，高导子尾和 \(G(t)\) 是定义在有限奇剩余类上的实函数。

假设可以证明

\[
\boxed{
\mathbb E_{\mathrm{odd}}|G(t)|^{14}
\ll_\varepsilon H^{-7/3+\varepsilon}.
}
\tag{B-H14}
\]

则

\[
\begin{aligned}
\max_{t\text{ 奇}}|G(t)|
&\le
\left(\frac Q2\,
\mathbb E_{\mathrm{odd}}|G|^{14}\right)^{1/14}\\
&\ll_\varepsilon
H^{(8/3-7/3)/14+\varepsilon}\\
&=H^{1/42+\varepsilon}.
\end{aligned}
\]

由于

\[
\boxed{\frac2{75}-\frac1{42}=\frac1{350}>0,}
\]

(B-H14) 足以闭合 SFR，并保有 \(1/350\) 的 \(H\)-指数余量。

实际上，十四阶矩的最低充分要求仅为

\[
\mathbb E_{\mathrm{odd}}|G|^{14}
\ll_\varepsilon
H^{-172/75+\varepsilon}.
\]

### 8.1 精确十四阶相关表达式

令

\[
\mathcal H=
\{b\bmod Q:(Q/r_0)\nmid b\},
\]

\[
P(b)=A_Q(b)A_Q(2b)A_Q(4b).
\]

由于 \(G\) 为实函数，

\[
|G(t)|^{14}=G(t)^{14}.
\]

直接展开并对奇 \(t\) 使用模正交性，得到

\[
\boxed{
\begin{aligned}
\mathbb E_{\mathrm{odd}}|G|^{14}
=\gamma^{14}
\sum_{b_1,\ldots,b_{14}\in\mathcal H}
\prod_{\nu=1}^{14}P(b_\nu)
\Bigg(
&\mathbf1_{\sum b_\nu\equiv0\pmod Q}\\
-&\mathbf1_{\sum b_\nu\equiv Q/2\pmod Q}
\Bigg).
\end{aligned}
}
\tag{B31}
\]

这一表达式具有以下特点：

- 全部高导子同时参与，没有拆成逐导子绝对值估计。
- 保留了两个总频率纤维之间的精确负号。
- 每个频率块始终保持 \(b,2b,4b\) 的耦合。
- 不包含原稀疏集合 \(A\)、见证图或锚点。

但是，(B31) 目前只是严格恒等式，尚未证明所需的十四阶矩上界。

不能把随机模型给出的矩尺度当作定理。

---

## 九、实际运行代码及 stdout

本轮实际执行了 Python 数值核验，检查：

- B1 的精确分数指数；
- 原始 Fejér 权下各导子的归一化条件质量；
- 相邻导子的符号翻转；
- 和值 Fourier 奇频率投影与导子增量的一致性；
- 最大条件质量所在路径上的高导子符号。

### 9.1 实际执行源码

```python
import numpy as np
from fractions import Fraction as F

a0 = F(1741,1140)
print('cutoff', a0, 'exponents',
      [a*a0-b for a,b in [
          (F(79,40), F(3)),
          (F(19,10), F(23,8)),
          (F(13,8), F(5,2))
      ]])

for H in (8,16,32,64):
    # floor(log2(H^(8/3))) without floating point
    Q = 1 << ((H**8).bit_length()-1)//3
    J = Q//(4*H)

    x = np.arange(1,Q,2,dtype=np.int64)
    W = 4/J**2 * (
        np.sin(np.pi*J*x/Q) /
        np.sin(np.pi*x/Q)
    )**2

    f = np.zeros(Q)
    f[x**3 % Q] = W

    lam = J**3/(64*Q**3)
    S = {}
    D = {}
    err = 0.

    for k in range(1,Q.bit_length()):
        r = 1 << k
        u = f.reshape(-1,r).sum(0)
        v = np.fft.fft(u)
        i = np.arange(r)

        p = v*v[(2*i)%r]*v[(4*i)%r]
        S[r] = lam*r*np.fft.ifft(p).real

        if r >= 4:
            D[r] = S[r]-np.tile(S[r//2],2)
            d = lam*r*np.fft.ifft(p*(i%2)).real
            err = max(
                err,
                np.max(np.abs(D[r]-d)),
                np.max(np.abs(
                    D[r]+np.roll(D[r],r//2)
                ))
            )

    t = 1+2*int(np.argmax(S[Q][1::2]))
    vals = [D[r][t%r] for r in D]

    print(
        f'H={H:2d} Q={Q:5d} J={J:3d} '
        f'mean={S[Q][1::2].mean():.8f} '
        f'max={S[Q][t]:.8f} t={t} '
        f'err={err:.2e} '
        f'last4={[round(v,8) for v in vals[-4:]]}'
    )
```

### 9.2 实际 stdout

```text
cutoff 1741/1140 exponents [Fraction(739, 45600), Fraction(2, 75), Fraction(-167, 9120)]
H= 8 Q=  256 J=  8 mean=0.25000000 max=0.29518852 t=37 err=3.33e-16 last4=[np.float64(-0.0), np.float64(0.0), np.float64(0.0), np.float64(0.04518852)]
H=16 Q= 1024 J= 16 mean=0.25000000 max=0.29888123 t=499 err=1.67e-15 last4=[np.float64(-0.0), np.float64(0.0), np.float64(0.01009915), np.float64(0.03878208)]
H=32 Q= 8192 J= 64 mean=0.25000000 max=0.32180091 t=2189 err=2.16e-15 last4=[np.float64(0.01339715), np.float64(0.01569001), np.float64(0.00752265), np.float64(0.0351911)]
H=64 Q=65536 J=256 mean=0.25000000 max=0.31788395 t=7029 err=3.39e-15 last4=[np.float64(0.00769344), np.float64(0.00374294), np.float64(0.01344609), np.float64(0.0441611)]
```

**实际 Fejér 模计数核验**

固定理论均值：**0.25**

最大恒等式核验误差：**3.39 × 10⁻¹⁵**

| H | 最大归一化模计数 | 均值 |
|---|---:|---:|
| 8 | 0.29518852 | 0.25 |
| 16 | 0.29888123 | 0.25 |
| 32 | 0.32180091 | 0.25 |
| 64 | 0.31788395 | 0.25 |

FFT 浮点数值检验，不是渐近上界证明。

\(H=64\) 时，最大条件质量路径上的最后四个导子贡献为：

| r | |
|---|---:|
| 8192 | +0.00769344 |
| 16384 | +0.00374294 |
| 32768 | +0.01344609 |
| 65536 | +0.04416110 |

四项全部为正。

这一实测与第七节的抽象障碍一致：即使兄弟剩余类严格反号，最大值所在的实际路径仍然可能出现连续同号积累。

这些有限规模数据不构成 SFR 的反例，也不构成 SFR 的证明。

---

## 十、最终完整条件消费链

令

\[
r_0=2^{\lfloor a_0\log_2H\rfloor},
\qquad a_0=\frac{1741}{1140}.
\]

本轮消费图为：

**八阶矩高能量反设**

\[
E_4(A)\ge N^{6-\delta}
\]

↓

**专家 3 冻结富表示接口**

\[
\#\{F=t\}\ge N^{1-28\delta-o(1)}
\]

↓

**Fejér 正权返回**

\[
\#\{F=t\}\ll H^{1/3}(S_{r_0}(t)+G(t))
\]

| 低导子已支付 | 唯一未闭合叶 |
|---|---|
| \(S_{r_0}\ll H^{2/75+\varepsilon}\) | \(G\ll H^{2/75+\varepsilon}\) |

↓

**条件整数表示数上界**

\[
\#\{F=t\}\ll H^{9/25+\varepsilon}
\]

↓

**条件最终目标**

\[
E_4(A)\ll_\varepsilon M^\varepsilon N^{5.99}
\]

对于所有奇正整数 \(t\)，模 \(Q\) 下均有唯一奇立方根 \(w\)。所以一旦 (B-HF) 成立，覆盖范围是全部真实富表示值，不需要对提取出的 \(t\) 增加任何分布假设。

对固定三次多项式

\[
P(X)=aX^3+bX^2+cX+e,\qquad b^2=3ac,
\]

利用恒等式

\[
(3ax+b)^3
=27a^2(P(x)-e)+b^3,
\]

经过符号及二进赋值分层，回到奇正整数纯立方的情形，高度为 \(O_P(M)\)。因此指数账本不变。

本轮没有为 \(b^2\ne3ac\) 的一般三次多项式建立对应接口。

## 十一、最少待证叶

只保留以下一个必要且充分的剩余命题：

\[
\boxed{
\begin{aligned}
\sup_{t\text{ 奇}}
\sum_{\substack{b\bmod Q\\(Q/r_0)\nmid b}}
e_Q(-bt)
A_Q(b)A_Q(2b)A_Q(4b)
\ll_\varepsilon H^{227/75+\varepsilon}.
\end{aligned}
}
\]

其中

\[
\frac{227}{75}=3+\frac2{75},
\]

用于抵消归一化系数

\[
\gamma\asymp H^{-3}.
\]

固定 \(r_0\) 后，此命题与剩余高导子 SFR 完全对应。

十四阶矩 (B-H14) 是证明该命题的一个充分方案，而不是新增的独立必要条件。

## 十二、最终审计结论

| 审计项目 | 结论 |
|---|---|
| 完整专家原稿读取 | 成功 |
| 指定源码 SHA 核验 | 三个全部一致 |
| 低导子新指数推进 | 已证明 |
| 相邻导子精确符号关系 | 已证明 |
| 跨导子正交及带符号方差 | 已证明 |
| 全奇 \(w\) 非负模计数粗界 | 已证明 |
| 抽象鞅机制的反例 | 已证明 |
| 高导子 SFR 主控 | 未证明 |
| 十四阶矩充分条件 | 消费链已证明，估计未证明 |
| Lean 内核核验 | 未执行 |
| 网盘及仓库修改 | 无 |
| 其他研究窗口输出读取 | 无 |

本轮最有价值的无条件推进是：将专家 3 的小盒估计改造成适应实际盒长的参数化 Weyl 界，并建立一个精确保留高导子共同符号的有限 Fourier 主控接口。

但决定最终指数的高频乘积抵消仍然没有被解决。尤其不能因为获得了鞅结构、正交性或较强的平均控制，就宣布 SFR 闭合。

```text
batch = CMR-EXP-FINAL-TARGETED-R1-20261201
window = B

status = PARTIAL_CONSUMABLE

proved_low_conductor_cutoff = 1741/1140
proved_low_conductor_budget = 2/75

signed_conductor_identity = PROVED
dyadic_martingale_identity = PROVED
signed_collision_variance = PROVED
uniform_positive_count_bound = PROVED

remaining_leaf = B-HF
SFR = UNPROVED

conditional_target_exponent_gain = 1/100
gain = 0
```

END TARGETED-R1 WINDOW B
