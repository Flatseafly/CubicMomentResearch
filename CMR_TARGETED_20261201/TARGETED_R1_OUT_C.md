TARGETED-R1 — WINDOW C

批次：`CMR-EXP-FINAL-TARGETED-R1-20261201`

**状态：`PARTIAL_CONSUMABLE`**

`target_exponent_gain = 0`

## 0. 核心结论

本窗口取得两项严格可消费的数学结论，以及一组值得继续追踪的有限共振证据。

- **SFR 的带符号版本与绝对值版本，在对奇 \(w\) 一致的幂指数意义下等价。** 两者至多相差一个对数损失。这是由精确导子分解的条件期望结构决定的，而不是数值猜想。
- **D 的任意盒和具有精确的物理空间卷积表示。** 利用该表示，可以绕过大规模三维频率枚举，将指定盒上的全奇 \(w\) 搜索降低至 FFT 卷积和稀疏退化项枚举。
- D 中心盒的最大观测归一化比值，从 \(j=12\) 的 1.77565 上升至 \(j=20\) 的 3.33329。已定位到原点附近三立方表示的局部集中，而非单纯的有理平方方向 \(E\)。
- SFR 在本次扫描的所有高度上没有出现明显增长异常。但这不足以支持其渐近成立。
- 尚未构造出否定 \(\mathcal D_{0.01}\) 或 SFR 的严格渐近反例。

| 指标 | 数值 | 说明 |
|---|---:|---|
| D 最大扫描导子 | 2²⁰ | 1,048,576 |
| 独立驻点精确核验 | 771 次 | 全部通过 |
| D 最大观测归一化比值 | 3.33329 | 不是渐近反例 |
| SFR 最大扫描模数 | 2¹⁸ | 全奇 w 扫描 |

**完整交付文件：** [TARGETED-R1_WINDOW_C.zip](sandbox:/mnt/data/TARGETED-R1_WINDOW_C.zip)

其中包含四份完整可执行 Python 程序、真实 stdout、扩展扫描复核记录及运行说明。

---

## 1. 输入来源与冻结定义核验

实际成功读取：

[专家 3 完整原稿](https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit)

[06_AUDIT_EVIDENCE.zip](https://drive.google.com/file/d/1OVLWiBcRIJvg6bAgY4RV6U2YJOtoUqGo/view)

ZIP 内仅读取指定的 `expert3audit/check.py` 与 `expert3audit/stdout.txt`。

未读取 A/B/D 窗口输出，未调用其他专家，未修改网盘或仓库文件。原稿的文本提取存在部分内嵌数学公式缺失的问题，因此涉及 SFR 的权重定义由原稿明确给出的 Fejér 权及其导子分解独立推导。

原始审计包记录：

```text
exact cyclotomic full sum vs stationary formula: 94
exact stationary quadratic correction/local constancy branches: 400
fourth difference v2=47 and fifth progression difference zero: 80
eta 0 representation exponent 1/3 conditional delta 1/84
eta 1/100 representation exponent 9/25 conditional delta 1/100
eta 1/16 representation exponent 1/2 conditional delta 0
ALL ASSERTIONS PASSED
```

以上是原始证据包中的记录，不是本窗口新运行的输出。

本窗口冻结

\[
\Omega_r(w)=
\left\{
(x,y,z)\bmod r:
\begin{array}{l}
x,y,z\text{ 均奇},\\
x^3+2y^3+4z^3\equiv w^3\pmod r
\end{array}
\right\}.
\]

对本原频率，

\[
K_r(w;\mathbf m)
=\frac1r\sum_{\mathbf x\in\Omega_r(w)}
e_r(\mathbf m\cdot\mathbf x),
\]

非本原频率置零。

记

\[
d=\lfloor j/2\rfloor,\quad
h=j-d,\quad r=2^j.
\]

采用原稿驻点公式

\[
\begin{aligned}
K_r(w;\mathbf m)
={}&2^{2d-j}
\sum_{\substack{
u,v\bmod 2^h\text{ 奇}\\
m_2\equiv2m_1u^2\pmod{2^d}\\
m_3\equiv4m_1v^2\pmod{2^d}
}}
e_r\left(
\frac{w(m_1+m_2u+m_3v)}
{(1+2u^3+4v^3)^{1/3}}
\right).
\end{aligned}
\]

剔除条件全部使用整数运算：

\[
R=\lfloor r^{5/8}\rfloor,\qquad
L=\lfloor r^{27/80}\rfloor.
\]

频率满足

\[
\max_i|m_i|>L,
\]

并排除 \(m_1,m_2/2,m_3/4\) 均为非零整数且绝对值无平方因子部分相同的频率。

---

## 2. 实验计划与实际覆盖范围

| 实验 | 参数范围 | 覆盖程度 |
|---|---|---|
| 驻点公式精确核验 | \(j=1,\ldots,8\) | 771 组抽样等式 |
| D 任意盒搜索 | \(j=2,\ldots,6\) | 全奇 \(w\)、全部有效整数盒 |
| D 任意盒搜索 | \(j=7,8\) | 全奇 \(w\)、每个 \(w\) 2513 个候选盒 |
| D 任意盒搜索 | \(j=9,\ldots,12\) | 每级 18–19 个奇 \(w\)、2513 个候选盒 |
| D 扩展搜索 | \(j=10,\ldots,20\) | 三种固定盒、全奇 \(w\) |
| SFR 全剩余类搜索 | 12 个 \(H\)，最大 128 | 全奇 \(w\bmod Q\) |
| SFR 分圆环复核 | \(H\le32\) | 最大值与绝对和最大值候选 |
| 主瓣共振精确计数 | \(j=10,\ldots,20\) | 指定峰值及其半模平移 |

特殊奇乘子的初始候选包括

\[
1,3,5,7,\ r-1,r-3,\
r/2\pm1,\ r/4\pm1,
\]

以及中心盒扫描所得最大值位置和固定随机种子生成的奇数。

随机种子为 `20261201`。

### 2.1 三种扩展扫描盒

\[
B_0=[-R,R]^3,
\]

\[
B_1=[0,R]^3,
\]

\[
B_2=
[-R,\lfloor R/2\rfloor]
\times[-\lfloor R/2\rfloor,R]
\times[0,R].
\]

三种盒均执行 \(E\) 剔除与小盒剔除，不是未净化的原始盒和。

### 2.2 复杂度控制

小导子采用驻点事件枚举，而不是对每个频率重新枚举 \(O(r^2)\) 个曲面点。

对 \(j\ge6\)，利用有效频率的必要条件

\[
m_1\equiv1\pmod2,\quad
m_2\equiv2\pmod4,\quad
m_3\equiv4\pmod8
\]

压缩三维频率张量。

构造三维前缀和后，每个盒只需八项容斥计算。

大导子则采用下一节的精确卷积恒等式。这样才能将扫描推进至 \(r=2^{20}\)，而不需要存储规模为 \(R^3=r^{15/8}\) 的完整频率张量。

---

## 3. 严格可消费定理 C1：D 的物理空间卷积表示

这是本窗口取得的第一个无条件工具。

### 定理 C1

设 \(r=2^j\)，\(j\ge2\)，\(t=w^3\bmod r\)。对任意轴平行整数盒

\[
B=I_1\times I_2\times I_3
\]

定义一维 Dirichlet 核

\[
D_I(x)=\sum_{m\in I}e_r(mx)
\]

及加权模计数

\[
C_B(t)=
\sum_{\substack{x,y,z\bmod r\text{ 均奇}\\
F(x,y,z)\equiv t\pmod r}}
D_{I_1}(x)D_{I_2}(y)D_{I_3}(z).
\]

则有精确恒等式

\[
\boxed{
\sum_{\mathbf m\in B}K_r(w;\mathbf m)
=
\frac{C_B(t)-C_B(t+r/2)}{2r}.
}
\tag{C1}
\]

这里左侧的非本原频率仍按冻结定义置零。

### 证明

当 \(j\ge2\) 时，对于奇 \(x,y,z\)，

\[
F(x+r/2,y,z)
\equiv F(x,y,z)+r/2\pmod r.
\]

而

\[
F(x,y+r/2,z)\equiv F(x,y,z)\pmod r,
\]

\[
F(x,y,z+r/2)\equiv F(x,y,z)\pmod r.
\]

后两个平移说明，只要 \(m_2\) 或 \(m_3\) 为奇数，对应的完整 Fourier 和必为零。

因此在本原频率中，唯一可能有非零贡献的情形是 \(m_1\) 为奇数。

再由第一个平移，

\[
\widehat{\Omega}_{t+r/2}(\mathbf m)
=(-1)^{m_1}\widehat{\Omega}_{t}(\mathbf m).
\]

所以两者相减恰好提取 \(m_1\) 为奇数的频率，并产生因子 2。将三维 Fourier 和展开，即得到 (C1)。证毕。

### 3.1 卷积实现

定义

\[
a_i(s)=
\sum_{\substack{x\bmod r\text{ 奇}\\
c_ix^3\equiv s\pmod r}}
D_{I_i}(x),
\qquad(c_1,c_2,c_3)=(1,2,4).
\]

则在循环群 \(\mathbb Z/r\mathbb Z\) 上，

\[
C_B=a_1*a_2*a_3.
\]

因此固定盒 \(B\) 的所有 \(w\) 值可以用

\[
O(r\log r)
\]

次浮点运算求出，空间复杂度为 \(O(r)\)。

对于冻结的 D 检验对象，精确地有

\[
\begin{aligned}
S_D(B,w)
={}&
\frac{C_B(t)-C_B(t+r/2)}{2r}\\
&-\frac{C_{B\cap[-L,L]^3}(t)
-C_{B\cap[-L,L]^3}(t+r/2)}{2r}\\
&-\sum_{\substack{\mathbf m\in B\cap E\\
\|\mathbf m\|_\infty>L}}
K_r(w;\mathbf m).
\end{aligned}
\tag{C2}
\]

最后一项可以通过 \(E\) 的稀疏枚举和驻点公式单独计算。

**意义：** 以后研究 D 的最坏共振，不必先从 \(R^3=r^{15/8}\) 个频率开始。可以直接研究两个相差半模数的加权三立方模纤维之间的不均衡。

这仍然只是精确归约和计算加速，不是 D 所需的幂次上界。

---

## 4. 严格可消费定理 C2：SFR 带符号与绝对值版本的指数等价性

这是本窗口最值得直接进入后续证明账本的结论。

令

\[
A_Q(x)=
\frac1J\left|
\sum_{0\le a<J}e_Q(ax)
\right|^2,
\qquad
J=\left\lfloor\frac Q{4H}\right\rfloor.
\]

它与专家原稿的权重关系为

\[
W(x)=\frac4J A_Q(x).
\]

定义

\[
a_Q(m)=\left(1-\frac{|m|}{J}\right)_+.
\]

按精确导子分离，定义

\[
T_r(w)=
\sum_{\mathbf m\in\mathbb Z^3}
K_r(w;\mathbf m)
\prod_{i=1}^3
a_Q\left(\frac Qr m_i\right).
\tag{C3}
\]

此处 \(r\mid Q\)，且 \(K_r\) 已自动去除非本原频率。

于是冻结的 SFR 左端恰为

\[
S_Q(w)=
\frac14+
\sum_{\substack{r\mid Q\\r\ge2}}\frac{T_r(w)}r.
\]

### 定理

定义

\[
B(H)=\max_{w\bmod Q\text{ 奇}} S_Q(w),
\]

以及

\[
B_{\rm abs}(H)=
\max_{w\bmod Q\text{ 奇}}
\left(
\frac14+
\sum_{\substack{r\mid Q\\r\ge2}}
\frac{|T_r(w)|}{r}
\right).
\]

则

\[
\boxed{
B(H)\le B_{\rm abs}(H)
\le\frac14+(\log_2 Q)B(H).
}
\tag{C4}
\]

特别地，对任意固定 \(\theta\ge0\)，下列两个命题等价：

\[
B(H)\ll_\varepsilon H^{\theta+\varepsilon},
\]

\[
B_{\rm abs}(H)\ll_\varepsilon H^{\theta+\varepsilon}.
\]

### 证明

对于 \(r\mid Q\)，定义折叠权重

\[
A_r(x)=\frac rQ
\sum_{\substack{u\bmod Q\\u\equiv x\pmod r}}
A_Q(u).
\]

这是非负权重。

再定义

\[
S_r(w)=\frac1{r^2}
\sum_{\mathbf x\in\Omega_r(w)}
A_r(x)A_r(y)A_r(z).
\]

利用 Fourier 展开和导子提升数，有

\[
S_r(w)
=\frac14+
\sum_{\substack{s\mid r\\s\ge2}}
\frac{T_s(w)}s.
\tag{C5}
\]

另一方面，奇单位上的立方映射是双射，因此对模 \(r\) 的奇 \(w\)，

\[
\boxed{
S_r(w)=
\frac rQ
\sum_{\substack{v\bmod Q\\
v\equiv w\pmod r}}
S_Q(v).
}
\tag{C6}
\]

证明 (C6) 时，可以先把 \(v\) 的提升改写为 \(t=v^3\) 的提升，再交换模纤维求和与三个坐标的折叠求和。归一化因子精确为

\[
\frac r{Q^3}
\left(\frac Qr\right)^3
=\frac1{r^2}.
\]

所以 \(S_r\) 是终端非负函数 \(S_Q\) 关于模 \(r\) 信息的条件期望。

```text
                       S₁ = 1/4
                      /         \
                    S₂           S₂
                   /  \         /  \
                 S₄    S₄     S₄    S₄
                  ⋮    ⋮       ⋮    ⋮
                 S_Q  S_Q     S_Q  S_Q
                 二进剩余类细分
```

示意：每个低导子函数都是其终端提升值的平均；相邻层之差即导子增量。

从而

\[
0\le S_r(w)\le B(H).
\]

由 (C5)，

\[
\frac{T_r(w)}r=S_r(w)-S_{r/2}(w).
\]

因此

\[
\frac{|T_r(w)|}{r}\le B(H).
\]

对全部 \(\log_2 Q\) 个导子求和，即得 (C4)。反向不等式由三角不等式直接成立。又因 \(Q\asymp H^{8/3}\)，对数因子可以吸入任意小正幂。证毕。

### 4.1 对后续攻坚策略的影响

这严格排除了以下希望：

> 在对全部奇 \(w\) 一致的上界中，单纯利用不同导子 \(T_r(w)/r\) 之间的带符号抵消，相比绝对值导子和获得固定的正幂收益。

逐个 \(w\) 的绝对和确实可能明显大于带符号和，但取全奇 \(w\) 上确界后，两者的最优幂指数相同。

建议将待证 SFR 直接替换为等价形式

\[
\boxed{
\max_{\substack{r\mid Q\\w\bmod r\text{ 奇}}}
\frac{|T_r(w)|}{r}
\ll_\varepsilon H^{2/75+\varepsilon}.
}
\tag{SFR'}
\]

必要性由定理 C2 得到；充分性由导子求和得到。

这不是 SFR 的证明，但它严格缩小了应当关注的机制。

---

## 5. D：精确驻点核验与小导子实验

### 5.1 分圆环精确核验

采用

\[
\mathbb Z[X]/(X^{r/2}+1)
\]

表示整数系数指数和。

若直接曲面枚举所得系数为 \(c_k\)，则其唯一约化系数为

\[
c_k-c_{k+r/2},
\qquad 0\le k<r/2.
\]

驻点公式的系数在乘回相应归一化因子后，同样约化并逐项比较。

本窗口独立运行：

```text
independent exact cyclotomic checks: 771
```

全部断言通过。

这里的等式检验是精确整数运算，并非浮点容差比较。

### 5.2 小导子盒最大值候选

令

\[
\rho_D(j)=
\frac{|S_D(B,w)|}{r^{1.01}}.
\]

| \(j\) | \(R\) | 候选最大盒和绝对值 | \(\rho_D(j)\) |
|---:|---:|---:|---:|
| 2 | 2 | 2.000000 | 0.493116 |
| 3 | 3 | 2.828427 | 0.346277 |
| 4 | 5 | 7.391036 | 0.449308 |
| 5 | 8 | 26.788883 | 0.808636 |
| 6 | 13 | 75.229710 | 1.127581 |
| 7 | 20 | 212.281446 | 1.579901 |
| 8 | 32 | 466.528212 | 1.724073 |
| 9 | 49 | 902.561544 | 1.656205 |
| 10 | 76 | 1932.083175 | 1.760447 |
| 11 | 117 | 3498.749951 | 1.582959 |
| 12 | 181 | 7903.899179 | 1.775652 |

其中 \(j\le6\) 穷举有效整数盒及全部奇 \(w\)，但最大值排序使用浮点运算，未对每个候选之间的大小关系实施精确代数比较。

每级选出的最大值候选均重新生成精确整数分圆环系数，并使用 40 位区间算术求值。

例如 \(j=12\)：

```text
D j=12 R=181 L=16 events=5977344
wcount=19 boxes/w=2513 bestw=199
box=[(-181,181),(-178,178),(-180,180)]
abs=7903.89917862
ratio=1.77565196
hash=0bf616bdfca8b6d1
```

对应的区间求值为

\[
\begin{aligned}
[&7903.89917862442590455168500363978345205065382,\\
 &7903.89917862442590455168500363978345211356628].
\end{aligned}
\]

这是一个可靠的有限见证值，而不是渐近下界。

完整真实输出：

[stdout.txt](sandbox:/mnt/data/window_c/stdout.txt)

---

## 6. D：大导子扩展扫描

利用定理 C1，对三种固定盒扫描所有奇 \(w\)，结果如下。

**三种盒的最大观测归一化比值**

纵轴：最大 |S_D(B,w)| / r¹·⁰¹

| \(j\) | 中心盒 | 正八分体盒 | 非对称偏移盒 |
|---:|---:|---:|---:|
| 10 | 1.76045 | 0.47533 | 0.84609 |
| 11 | 1.58296 | 0.66263 | 0.68993 |
| 12 | 1.77565 | 0.51480 | 0.72898 |
| 13 | 1.84277 | 0.57115 | 0.72199 |
| 14 | 2.19823 | 0.55499 | 0.67931 |
| 15 | 2.29951 | 0.48163 | 1.04104 |
| 16 | 2.69212 | 0.63508 | 0.89534 |
| 17 | 3.26888 | 0.56279 | 0.90382 |
| 18 | 2.92156 | 0.58967 | 1.01332 |
| 19 | 3.20696 | 0.57781 | 0.97232 |
| 20 | **3.33329** | 0.65731 | 0.96154 |

最强有限见证为

\[
r=1048576,\quad
R=5792,\quad L=107,\quad
w=287147.
\]

在完整剔除 \(E\) 和小盒后，

\[
|S_D(B_0,w)|
\approx4014934.5871302844.
\]

真实 stdout：

```text
extendedD 20 boxType 0 R 5792 L 107
EpositiveEvents 3976960 w 287147
abs 4014934.5871302844
ratio 3.333285871909485
doubleLongDiff 4.733528278063357e-08
```

### 6.1 对 D 的判断

目前中心盒比值出现了明确的有限尺度增长，不能将其简单描述为始终稳定在常数 1 附近。

但

\[
\frac{|S_D|}{r^{1.01}}\approx3.33
\]

与

\[
|S_D|\ll_\varepsilon r^{1.01+\varepsilon}
\]

完全可能相容。

没有证据证明该比值必然无界，更没有证明存在固定 \(\xi>0\)，使某个无限子序列满足

\[
|S_D|\gg r^{1.01+\xi}.
\]

所以不得将图中的有限增长率称为渐近指数。

---

## 7. 最坏共振的物理空间定位

这是本窗口最值得进一步研究的实验发现。

对中心盒，Dirichlet 核为

\[
D_R(x)=
\frac{\sin((2R+1)\pi x/r)}
{\sin(\pi x/r)}.
\]

它在原点附近的主瓣宽度为

\[
P=\left\lfloor\frac r{2R+1}\right\rfloor
\asymp r^{3/8}.
\]

记

\[
n_P(t)=
\#\left\{
\begin{array}{l}
x,y,z\in[-P,P]\text{ 均奇}:\\
F(x,y,z)\equiv t\pmod r
\end{array}
\right\}.
\]

针对中心盒最大值位置，精确枚举了主瓣内的模纤维以及对应整数值。

| \(j\) | \(t=w^3\bmod r\) | \(P\) | \(n_P(t)\) | \(n_P(t+r/2)\) |
|---:|---:|---:|---:|---:|
| 12 | 105 | 11 | 3 | 0 |
| 13 | 7739 | 14 | 2 | 1 |
| 14 | 15705 | 19 | 2 | 0 |
| 15 | 16611 | 24 | 0 | 4 |
| 16 | 65309 | 31 | 4 | 0 |
| 17 | 227 | 41 | 4 | 0 |
| 18 | 475 | 53 | 5 | 1 |
| 19 | 259451 | 69 | 2 | 5 |
| 20 | 5907 | 90 | 8 | 1 |

这些计数是精确整数结果。

特别值得关注的是整数值 227 连续出现在三个导子上：

\[
\begin{array}{c|c}
j&\text{峰值对应的整数纤维}\\ \hline
15&F=227\quad(4\text{ 个表示})\\
16&F=-227\quad(4\text{ 个表示})\\
17&F=227\quad(4\text{ 个表示})
\end{array}
\]

\(j=20\) 时，

\[
t=5907
\]

的主瓣内八个模表示具体分为

\[
F=5907:\quad7\text{ 个},
\]

\[
F=1054483:\quad1\text{ 个}.
\]

而半模平移纤维只有一个表示：

\[
F=-1566957:\quad1\text{ 个}.
\]

真实 stdout：

```text
resonance 15 t 16611 P 24 counts [0, 4]
maxCount 6 mainLobeProjection 90550.82387252485
exactF [{}, {227: 4}]

resonance 16 t 65309 P 31 counts [4, 0]
maxCount 7 mainLobeProjection 199058.57461295635
exactF [{-227: 4}, {}]

resonance 17 t 227 P 41 counts [4, 0]
maxCount 8 mainLobeProjection 407273.51067419164
exactF [{227: 4}, {}]

resonance 20 t 5907 P 90 counts [8, 1]
maxCount 10 mainLobeProjection 4026008.3599846433
exactF [{5907: 7, 1054483: 1}, {-1566957: 1}]
```

对 \(j=20\)：

**原点主瓣贡献与完整 D 盒和**

| 指标 | 数值 |
|---|---:|
| 仅主瓣投影贡献的绝对值 | 4,026,008 |
| 剔除 E 与小盒后的完整盒和绝对值 | 4,014,935 |

主瓣单独贡献不构成严格下界，因为外部旁瓣及剔除项仍可能产生正负抵消。

**最坏共振定位结论：** 在已经测试的盒中，最明显的峰值来自中心盒的物理主瓣纤维不均衡。剔除 \(E\) 后，这一现象仍然存在。

因此，不应将 \(E\) 的剔除误认为已经消除了所有低维或强相干共振。

完整数据：[resonance_stdout.txt](sandbox:/mnt/data/window_c/resonance_stdout.txt)。

---

## 8. 严格排除一类渐近反例构造

上述主瓣实验提示：尝试构造具有大量整数表示的固定或变化整数值 \(t\)，可能产生强共振。

但是，一个自然的构造途径受到如下严格限制。

### 引理 C3：不存在非平凡有理多项式参数曲线

若

\[
X(s),Y(s),Z(s)\in\mathbb Q[s]
\]

满足恒等式

\[
X(s)^3+2Y(s)^3+4Z(s)^3=t,
\]

其中 \(t\in\mathbb Q\) 为常数，则三个多项式均为常数。

**证明。** 假设最大次数为 \(D\ge1\)。取最高次项 \(s^{3D}\) 的系数。其非零项来自

\[
a^3,\quad2b^3,\quad4c^3.
\]

相应二进赋值分别为

\[
3v_2(a),\quad
1+3v_2(b),\quad
2+3v_2(c).
\]

这些赋值模 3 两两不同，所以最小赋值唯一，不可能发生抵消。矛盾。证毕。

特别地，任何固定整数纤维 \(F=t\) 都不包含非平凡有理仿射直线。

### 引理 C4：模直线构造的步长障碍

若整数向量 \(\mathbf a,\mathbf v\)，\(\mathbf v\ne0\)，满足

\[
F(\mathbf a+k\mathbf v)\equiv t\pmod{2^j}
\]

对四个连续整数 \(k\) 成立，则

\[
6F(\mathbf v)\equiv0\pmod{2^j}.
\]

因此

\[
v_2(F(\mathbf v))\ge j-1.
\]

利用同样的赋值唯一性，

\[
v_2(v_1)\ge\left\lceil\frac{j-1}{3}\right\rceil,
\]

\[
v_2(v_2)\ge\left\lceil\frac{j-2}{3}\right\rceil,
\]

\[
v_2(v_3)\ge\left\lceil\frac{j-3}{3}\right\rceil,
\]

其中零坐标赋值约定为无穷大。

所以任何这样的非零模直线步长满足

\[
\|\mathbf v\|_\infty\gg r^{1/3}.
\]

在物理主瓣尺度 \(P\asymp r^{3/8}\) 内，这类单独的等差参数族至多容纳

\[
O\left(1+\frac{r^{3/8}}{r^{1/3}}\right)
=O(r^{1/24})
\]

个点。

这严格排除了单条连续模直线作为高密度主瓣共振的直接构造。

但它不排除多个模直线族叠加、有理非多项式参数、非线性模曲线及变化参数的更复杂构造。

---

## 9. SFR：全奇剩余类扫描结果

对每个 \(H\)，使用精确整数公式

\[
Q=2^{\lfloor\log_2(H^8)/3\rfloor}
\]

确定最大允许二次幂。

扫描过程中采用 C2 的条件期望分解，通过循环卷积计算全部 \(S_r(w)\)，并提取

\[
\frac{T_r(w)}r=S_r(w)-S_{r/2}(w).
\]

下表的绝对和列不含零频 \(1/4\)。

| \(H\) | \(Q\) | \(J\) | \(\max_w S_Q(w)\) | \(\max_w\sum |T_r(w)|/r\) |
|---:|---:|---:|---:|---:|
| 4 | 32 | 2 | 0.250000 | 0.000000 |
| 5 | 64 | 3 | 0.250000 | 0.000000 |
| 6 | 64 | 2 | 0.250000 | 0.000000 |
| 8 | 256 | 8 | 0.295189 | 0.045189 |
| 12 | 512 | 10 | 0.284942 | 0.042285 |
| 16 | 1024 | 16 | 0.298881 | 0.048881 |
| 24 | 4096 | 42 | 0.306749 | 0.074665 |
| 32 | 8192 | 64 | 0.321801 | 0.072967 |
| 48 | 16384 | 85 | 0.294683 | 0.054805 |
| 64 | 65536 | 256 | 0.317884 | 0.075427 |
| 96 | 131072 | 341 | 0.302633 | 0.058861 |
| 128 | 262144 | 512 | 0.311252 | 0.064189 |

**SFR 带符号和与绝对值和**

| H | 最大带符号 SFR | 1/4 + 最大绝对值和 | 零频基准 |
|---:|---:|---:|---:|
| 4 | 0.25 | 0.25 | 0.25 |
| 5 | 0.25 | 0.25 | 0.25 |
| 6 | 0.25 | 0.25 | 0.25 |
| 8 | 0.295189 | 0.295189 | 0.25 |
| 12 | 0.284942 | 0.292285 | 0.25 |
| 16 | 0.298881 | 0.298881 | 0.25 |
| 24 | 0.306749 | 0.324665 | 0.25 |
| 32 | 0.321801 | 0.322967 | 0.25 |
| 48 | 0.294683 | 0.304805 | 0.25 |
| 64 | 0.317884 | 0.325427 | 0.25 |
| 96 | 0.302633 | 0.308861 | 0.25 |
| 128 | 0.311252 | 0.314189 | 0.25 |

在扫描范围内，

\[
\max_{H,w}\frac{S_Q(w)}{H^{2/75}}
\approx0.293393.
\]

### 9.1 带符号抵消的实际例子

在 \(H=32,Q=8192\)，取 \(w=7543\)，精确分圆环区间求值给出

\[
S_Q(7543)\approx0.2005030361469872,
\]

而

\[
\sum_r\frac{|T_r(7543)|}{r}
\approx0.0729670367794201.
\]

此时确实存在显著的导子正负抵消。

但定理 C2 说明：这种逐点抵消不能在全 \(w\) 一致意义下提供固定正幂优势。

### 9.2 原始整数模计数

另行精确枚举

\[
\#\{x,y,z\in[1,H]\text{ 均奇}:F(x,y,z)\equiv t\pmod Q\}.
\]

最大表示数分别为：

| \(H\) | 最大模表示数 |
|---:|---:|
| 8 | 3 |
| 16 | 5 |
| 32 | 6 |
| 48 | 9 |
| 64 | 7 |
| 96 | 9 |
| 128 | 12 |

这些是原始整数盒中的精确模计数，不是 SFR 加权值，也不等同于固定整数等式的最大表示数。

---

## 10. 精确性、浮点误差与计算成本

本次实验将结果分成三个等级。

| 结果类型 | 精确性 |
|---|---|
| 驻点公式分圆环相等 | 精确整数 |
| \(E\) 判定、小盒判定、整数模纤维计数 | 精确整数 |
| D 小导子最大值候选 | 精确分圆环系数＋40 位区间求值 |
| SFR 的 \(H\le32\) 指定候选 | 精确分圆环系数＋40 位区间求值 |
| 大导子 FFT 最大值 | 浮点全剩余类搜索 |
| 物理主瓣加权贡献 | 浮点求和 |

### 10.1 实测浮点差异

SFR 双精度与扩展精度对全部扫描点的最大差异为：

\[
\max|S_Q^{(64)}-S_Q^{(\mathrm{long})}|
\approx2.28\times10^{-16}.
\]

绝对值导子和的最大实测差异为

\[
2.51\times10^{-14}.
\]

小模数 SFR 与直接物理曲面求和的差异不超过

\[
3.34\times10^{-16}.
\]

D 的 \(j=20\) 中心盒双精度与扩展精度差异约为

\[
4.73\times10^{-8}.
\]

**重要限制：** 上述差异是独立精度计算之间的实测差异，不是经过严格误差传播证明的全局 FFT 误差上界。因此，大导子最大值仍应表述为数值候选最大值，而不是精确代数意义下已认证的最大值。

### 10.2 实际成本

小导子扫描在 \(j=5\) 时，对每个 \(w\) 穷举了 3,581,577 个盒。

\(j=11\) 时驻点事件数为 6,460,416；\(j=12\) 为 5,977,344。

扩展算法在 \(j=20\) 枚举了 3,976,960 个正方向 \(E\) 驻点事件，同时通过卷积搜索 524,288 个奇乘子。

首轮扩展扫描完整运行到 \(j=20\) 的三个盒。第二轮对三个盒均采用扩展精度复核，在完成 \(j=20\) 中心盒后触及单次 120 秒运行上限。因此，\(j=20\) 的两个偏移盒只有首轮双精度结果，未完成扩展精度复核。

这个中断已如实保留在交付说明中。

---

## 11. 完整代码和真实 stdout

**完整独立实验包**

4 份 Python 源码、stdout、复核记录、README

[下载 TARGETED-R1_WINDOW_C.zip](sandbox:/mnt/data/TARGETED-R1_WINDOW_C.zip)

**驻点公式与 D 小导子扫描**

[完整 check.py](sandbox:/mnt/data/window_c/check.py) · [真实 stdout](sandbox:/mnt/data/window_c/stdout.txt)

**SFR 双精度复核与精确分圆环计算**

[完整 verify_sfr.py](sandbox:/mnt/data/window_c/verify_sfr.py) · [真实 stdout](sandbox:/mnt/data/window_c/verify_stdout.txt)

**大导子中心盒与偏移盒卷积扫描**

[完整 center_scan.py](sandbox:/mnt/data/window_c/center_scan.py) · [第二轮实际 stdout](sandbox:/mnt/data/window_c/center_stdout.txt) · [首轮 j=20 末两条记录](sandbox:/mnt/data/window_c/first_run_j20_tail.txt)

**主瓣共振整数计数**

[完整 resonance.py](sandbox:/mnt/data/window_c/resonance.py) · [真实 stdout](sandbox:/mnt/data/window_c/resonance_stdout.txt)

依赖：

```bash
pip install numpy scipy mpmath
```

运行方式：

```bash
python -u check.py
python -u verify_sfr.py
python -u center_scan.py
python -u resonance.py
```

精确整数分圆环检验不依赖浮点零值判定。高精度区间求值只用于指数和绝对值或实部数值认证。

---

## 12. 建议保留与拒绝的精确命题

| 命题 | 本窗口判断 |
|---|---|
| 原稿驻点公式 (7) | 保留，独立精确核验通过 |
| 原稿小盒定理 (5) | 暂保留，本窗口未发现反证，未完成独立完整证明审计 |
| 原稿退化界 (6) | 暂保留，未发现反证 |
| \(\mathcal D_{0.01}\) | 保留为未证高风险假设 |
| SFR | 保留为未证假设 |
| 定理 C1：物理空间精确卷积恒等式 | **无条件成立，可直接消费** |
| 定理 C2：SFR 指数等价性 | **无条件成立，可直接消费** |
| 引理 C3：无有理多项式参数曲线 | **无条件成立** |
| 引理 C4：连续模直线步长障碍 | **无条件成立** |
| 跨导子带符号抵消可提供固定全局幂收益 | **拒绝，由 C2 排除** |
| 剔除 \(E\) 后已不存在显著共振 | **拒绝此有限尺度描述** |
| 有限归一化比值增长已经否定 D | **拒绝，逻辑不成立** |

---

## 13. 未覆盖区域与下一步最有价值的严格靶点

本窗口尚未覆盖：

任意盒的全量搜索在 \(j\ge7\) 未完成；大导子仅搜索三种固定形状。尚未穷尽特殊奇 \(w\) 所形成的渐近参数族。没有对旁瓣抵消建立严格控制。SFR 的大高度扫描仍有限，尤其没有覆盖远大于 \(H=128\) 的尺度。

建议下一步不再以泛化的一维 Weyl 改善或跨导子带符号抵消为主要目标，而应针对 C1 给出的精确差分模纤维进行分析。

设

\[
\Delta_B(t)=C_B(t)-C_B(t+r/2).
\]

由于原稿小盒与 \(E\) 已声称具有足够上界，D 的核心可集中到

\[
\boxed{
\sup_{\substack{B\subset[-R,R]^3\\t\text{ 奇}}}
|\Delta_B(t)|
\ll_\varepsilon r^{2.01+\varepsilon}.
}
\tag{C-TARGET}
\]

这一命题与原稿 D 加上已经支付的小盒和 \(E\) 贡献具有直接的双向归约关系。

在中心盒主瓣中，单个有效点的典型权重贡献尺度为

\[
\frac{R^3}{r}\asymp r^{7/8}.
\]

因此，要单靠高密度主瓣点构成 D 的严格反例，所需的有效相干点数量尺度约为

\[
r^{1.01-7/8+\xi}
=r^{27/200+\xi},
\qquad \xi>0.
\]

相应的主瓣平均模纤维规模只有

\[
\frac{P^3}{r}\asymp r^{1/8}.
\]

两者之间仅有

\[
\frac{27}{200}-\frac18=\frac1{100}
\]

的指数间隙。

**这解释了为什么当前 D 假设如此敏感：主瓣模纤维只要产生固定的、超过 \(r^{0.01}\) 的相对幂次集中，并且这种集中能够抵抗旁瓣抵消，就可能形成真正的障碍。**

现有有限结果已经将最坏共振定位至这一机制附近，但尚未跨越严格渐近反例所要求的门槛。

---

## 14. 最终交接

```text
batch = CMR-EXP-FINAL-TARGETED-R1-20261201
window = C

status = PARTIAL_CONSUMABLE
target_exponent_gain = 0

rigorous_asymptotic_counterexample_D = false
rigorous_asymptotic_counterexample_SFR = false

exact_stationary_checks = 771
max_extended_D_j = 20
max_SFR_Q = 262144

D_max_observed_normalized_ratio = 3.333285871909485

new_unconditional_tools:
  C1: physical convolution / half-modulus difference
  C2: signed-versus-absolute SFR exponent equivalence
  C3: no nonconstant rational polynomial parametrization
  C4: modular affine-line step obstruction

dominant_observed_resonance:
  central Dirichlet main-lobe fiber imbalance

recommended_rejection:
  uniform power gain from inter-conductor cancellation

remaining_hard_gap:
  uniform half-modulus weighted fiber discrepancy bound
```

本窗口的主要消费价值是：**将 D 的危险共振转译为精确物理模纤维不均衡问题，并严格证明 SFR 不存在依靠跨导子正负抵消获得一致幂收益的捷径。**

没有将任何实验结果提升为未经证明的渐近定理，也没有记入正的全局指数收益。

---

## 附录：原交付 ZIP 中的完整代码、真实 stdout 与运行说明（单文件归档）

归档说明：前文保留原回复的全部文字、数学公式、表格、链接与数值；原界面图表、卡片和示意图以 Markdown 表格及文本示意保存。以下各附件原文直接取自本轮已交付的 `TARGETED-R1_WINDOW_C.zip`，未重新运行或修改。

### `README.txt`

````text
TARGETED-R1 — WINDOW C
Independent experiment. Python 3; numpy, scipy, mpmath.
Run from this directory:
  python -u check.py
  python -u verify_sfr.py
  python -u center_scan.py
  python -u resonance.py
stdout.txt, verify_stdout.txt, resonance_stdout.txt are actual outputs.
center_stdout.txt is actual partial stdout of the SECOND extended scan, with long-double comparison for all three boxes. It reached j=20 boxType=0, then hit the 120-second tool timeout. First extended scan completed all three boxes through j=20, comparing long-double only for boxType=0. The final two lines of that first successful run are transcribed in first_run_j20_tail.txt, as returned by the execution tool; no long-double comparison was done for those two lines.
Numeric maxima are not certified global maxima in exact arithmetic. D small-scale selected witnesses and SFR selected witnesses H<=32 have exact integer cyclotomic coefficients and interval evaluation. FFT precision discrepancies are empirical, not rigorous absolute error bounds. No external files were modified.
````

### `check.py`

````python
import numpy as np
from itertools import product,combinations
from scipy.fft import fft,ifft
from random import Random
import mpmath as mp
import hashlib
rng=Random(20261201)
def rf(r,p,q):
 a,b=0,r+1
 while b-a>1:
  m=(a+b)//2
  if m**q<=r**p:a=m
  else:b=m
 return a
def sf(n):
 n=abs(n);a=2
 while a*a<=n:
  while n%(a*a)==0:n//=a*a
  a+=1
 return n
def E(a,b,c):return a!=0 and b!=0 and c!=0 and b%2==0 and c%4==0 and sf(a)==sf(b//2)==sf(c//4)
def icube(r):
 ic=np.zeros(r,dtype=np.int64)
 for x in range(1,r,2):ic[pow(x,3,r)]=pow(x,-1,r)
 return ic
def fold(c):return c[:len(c)//2]-c[len(c)//2:]
def crosscheck():
 n=0
 for j in range(1,9):
  r=1<<j;d=j//2;h=j-d;ic=icube(r)
  u,v=np.meshgrid(np.arange(1,r,2),np.arange(1,r,2),indexing='ij');x=ic[(1+2*u**3+4*v**3)%r]
  a,b=np.meshgrid(np.arange(1,1<<h,2),np.arange(1,1<<h,2),indexing='ij');y=ic[(1+2*a**3+4*b**3)%r]
  for m in [(1,2,4),(1,-2,-4),(1,18,100),(2,1,4),(1,0,0)]+[tuple(rng.randrange(-r,r) for _ in range(3)) for _ in range(30)]:
   if not any(t%2 for t in m):continue
   for w in (1,r-1,rng.randrange(1,r,2)):
    c=np.bincount((w*x*(m[0]+m[1]*u+m[2]*v)%r).ravel(),minlength=r)
    keep=((m[1]-2*m[0]*a*a)%(1<<d)==0)&((m[2]-4*m[0]*a*0-4*m[0]*b*b)%(1<<d)==0)
    e=np.bincount((w*y*(m[0]+m[1]*a+m[2]*b)%r)[keep],minlength=r)*(1<<(2*d))
    assert np.array_equal(fold(c),fold(e)),(j,w,m)
    n+=1
 print('independent exact cyclotomic checks:',n,flush=True)
def events(j):
 r=1<<j;d=j//2;h=j-d;D=1<<d;R=rf(r,5,8);L=rf(r,27,80);ic=icube(r)
 axes=[np.arange(-R,R+1,dtype=np.int64) for _ in range(3)]
 if d>=3:axes=[a[a%k==v] for a,k,v in zip(axes,(2,4,8),(1,2,4))]
 sh=tuple(len(a) for a in axes);ids=[];phases=[];us=np.arange(1,1<<h,2,dtype=np.int64)
 for i,a in enumerate(axes[0]):
  ub=[(k,us[(b-2*a*us*us)%D==0]) for k,b in enumerate(axes[1])];ub=[(k,u) for k,u in ub if len(u)]
  vb=[(l,us[(c-4*a*us*us)%D==0]) for l,c in enumerate(axes[2])];vb=[(l,v) for l,v in vb if len(v)]
  for k,u in ub:
   b=int(axes[1][k])
   for l,v in vb:
    c=int(axes[2][l]);aa=int(a)
    if not (aa%2 or b%2 or c%2) or max(abs(aa),abs(b),abs(c))<=L or E(aa,b,c):continue
    U=u[:,None];V=v[None,:]
    p=((aa+b*U+c*V)*ic[(1+2*U**3+4*V**3)%r]%r).ravel()
    phases.extend(p);ids.extend([(i*sh[1]+k)*sh[2]+l]*len(p))
 return axes,sh,np.array(ids,dtype=np.int32),np.array(phases,dtype=np.int64),R,L
def prefix(A):return np.pad(A,((1,0),)*3).cumsum(0).cumsum(1).cumsum(2)
def box(P,lo,hi):
 out=0
 for bits in product((0,1),repeat=3):out=out+(-1)**(3-sum(bits))*P[tuple(np.where(b,hi[:,i],lo[:,i]) for i,b in enumerate(bits))]
 return out
def candidates(axes,exhaustive):
 sh=[len(a) for a in axes];ll=[];hh=[]
 if exhaustive:
  for b in product(*(list(combinations(range(n+1),2)) for n in sh)):
   ll.append([x[0] for x in b]);hh.append([x[1] for x in b])
 else:
  for k in range(2500):
   z=[sorted(rng.sample(range(n+1),2)) for n in sh];ll.append([x[0] for x in z]);hh.append([x[1] for x in z])
  for s in (1,.75,.5,.25):
   ll.append([np.searchsorted(a,-max(abs(a))*s) for a in axes]);hh.append([np.searchsorted(a,max(abs(a))*s,side='right') for a in axes])
  for signs in product((-1,1),repeat=3):
   ll.append([0 if s<0 else np.searchsorted(a,0) for a,s in zip(axes,signs)]);hh.append([np.searchsorted(a,0,side='right') if s<0 else len(a) for a,s in zip(axes,signs)])
  ll.append([0]*3);hh.append(sh)
 return np.array(ll,dtype=int),np.array(hh,dtype=int)
def dscan():
 for j in range(2,13):
  r=1<<j;scale=2.**(2*(j//2)-j);axes,sh,idx,p,R,L=events(j)
  hist=np.bincount(p,minlength=r);fc=ifft(hist)*r*scale;cw=int(np.argmax(np.where(np.arange(r)%2,np.abs(fc),-1)))
  ws=list(range(1,r,2)) if j<=8 else sorted(set([1,3,5,7,r-1,r-3,r//2-1,r//2+1,r//4-1,r//4+1,cw]+[rng.randrange(1,r,2) for _ in range(8)]))
  lo,hi=candidates(axes,j<=6);best=(-1,None);roots=np.exp(2j*np.pi*np.arange(r)/r)
  for w in ws:
   z=roots[(w*p)%r];A=(np.bincount(idx,weights=z.real,minlength=np.prod(sh))+1j*np.bincount(idx,weights=z.imag,minlength=np.prod(sh))).reshape(sh)*scale
   vals=box(prefix(A),lo,hi);k=int(np.argmax(abs(vals)));v=abs(vals[k])
   if v>best[0]:best=(v,(w,lo[k].copy(),hi[k].copy()))
  v,(w,l,h)=best;ends=[(int(a[x]),int(a[y-1])) for a,x,y in zip(axes,l,h)];coord=np.array(np.unravel_index(idx,sh)).T
  keep=np.all((coord>=l)&(coord<h),axis=1);coeff=np.bincount((w*p[keep])%r,minlength=r);f=fold(coeff).astype('<i8');digest=hashlib.sha256(f.tobytes()).hexdigest()[:16]
  mp.iv.dps=40;re=mp.iv.mpf(0);im=mp.iv.mpf(0)
  for k,c in enumerate(f):
   if c:
    ang=2*mp.iv.pi*k/r;re+=int(c)*mp.iv.cos(ang);im+=int(c)*mp.iv.sin(ang)
  mag=mp.iv.sqrt(re**2+im**2)*scale
  print(f'D j={j:2} R={R:4} L={L:3} events={len(p):8} wcount={len(ws):3} boxes/w={len(lo):7} bestw={w:4} box={ends} abs={v:.8f} ratio={v/r**1.01:.8f} centerBest={abs(fc[cw]):.6f}@{cw} iv={mag} hash={digest}',flush=True)
def sfr(H):
 Q=1<<(((H**8).bit_length()-1)//3);J=Q//(4*H)
 if not J:return
 x=np.arange(Q);x=np.minimum(x,Q-x);A=np.empty(Q);A[0]=J;A[1:]=(np.sin(np.pi*J*x[1:]/Q)/np.sin(np.pi*x[1:]/Q))**2/J
 prev=np.full(Q,.25);av=np.zeros(Q);mxerr=0.
 for j in range(1,Q.bit_length()):
  r=1<<j;a=A.reshape(-1,r).mean(axis=0);u=np.arange(1,r,2,dtype=np.int64);c=u*u%r*u%r
  fs=[fft(np.bincount((k*c)%r,weights=a[u],minlength=r)) for k in (1,2,4)];s=ifft(fs[0]*fs[1]*fs[2]).real/r**2
  w=np.arange(Q,dtype=np.int64)%r;ss=s[w*w%r*w%r];av+=abs(ss-prev);prev=ss;mxerr=max(mxerr,float(np.max(abs(s[::2]))))
 odd=np.arange(1,Q,2);w=int(odd[np.argmax(prev[odd])]);wa=int(odd[np.argmax(av[odd])]);u=np.arange(1,H+1,2,dtype=np.int64);c=u**3%Q;pair=(c[:,None]+2*c[None,:])%Q;counts=np.zeros(Q,dtype=np.int64)
 for z in c:counts+=np.bincount((pair+4*z).ravel()%Q,minlength=Q)
 assert counts.sum()==len(u)**3
 cross=float('nan')
 if Q<=2048:
  u=np.arange(1,Q,2,dtype=np.int64);ic=np.zeros(Q,dtype=np.int64);ic[u**3%Q]=u;direct=0.
  for z in u:
   xx=ic[(pow(w,3,Q)-2*u**3-4*int(z)**3)%Q];direct+=np.sum(A[xx]*A[u]*A[z])
  cross=abs(direct/Q**2-prev[w])
 print(f'SFR H={H:3} Q={Q:7} J={J:4} maxS={prev[w]:.9f}@{w} ratio={prev[w]/H**(2/75):.9f} absSum={av[wa]:.9f}@{wa} absAtBest={av[w]:.9f} integerMax={counts.max()} evenResidual={mxerr:.2e} directDiff={cross:.2e}',flush=True)
if __name__=='__main__':
 crosscheck();dscan()
 for H in [4,5,6,8,12,16,24,32,48,64,96,128]:sfr(H)
````

### `stdout.txt`

````text
independent exact cyclotomic checks: 771
D j= 2 R=   2 L=  1 events=      16 wcount=  2 boxes/w=   3375 bestw=   1 box=[(-2, -1), (-2, 2), (-1, 0)] abs=2.00000000 ratio=0.49311635 centerBest=0.000000@1 iv=[1.99999999999999999999999999999999999999995408, 2.00000000000000000000000000000000000000004592] hash=68b3b1a053310769
D j= 3 R=   3 L=  2 events=      72 wcount=  4 boxes/w=  21952 bestw=   1 box=[(-3, 3), (-3, 0), (-3, 0)] abs=2.82842712 ratio=0.34627737 centerBest=0.000000@1 iv=[2.82842712474619009760337744841939615713918602, 2.82842712474619009760337744841939615713950744] hash=042c518958f587d2
D j= 4 R=   5 L=  2 events=      96 wcount=  8 boxes/w= 287496 bestw=   1 box=[(-5, -3), (-5, 2), (-3, 4)] abs=7.39103626 ratio=0.44930800 centerBest=0.000000@1 iv=[7.39103626009029404902546551517430629457908898, 7.39103626009029404902546551517430629457954816] hash=9929d632d981ff03
D j= 5 R=   8 L=  3 events=    2304 wcount= 16 boxes/w=3581577 bestw=  13 box=[(-8, 7), (-5, 2), (-8, 8)] abs=26.78888325 ratio=0.80863611 centerBest=24.399833@3 iv=[26.7888832490288668805918693106793336404897323, 26.7888832490288668805918693106793336404923037] hash=e2f380fcd457b5e5
D j= 6 R=  13 L=  4 events=    2432 wcount= 32 boxes/w=  22050 bestw=   9 box=[(-13, 13), (-10, 10), (-12, 12)] abs=75.22971027 ratio=1.12758065 centerBest=75.229710@9 iv=[75.2297102730782551184721141890453850100602327, 75.229710273078255118472114189045385010073457] hash=9a0093f55fad5497
D j= 7 R=  20 L=  5 events=   36352 wcount= 64 boxes/w=   2513 bestw=  41 box=[(-19, 19), (-18, 18), (-20, 20)] abs=212.28144621 ratio=1.57990134 centerBest=212.281446@23 iv=[212.281446207231416263592504112248956812273657, 212.281446207231416263592504112248956812338309] hash=71b4abaccd773b06
D j= 8 R=  32 L=  6 events=   31232 wcount=128 boxes/w=   2513 bestw=  35 box=[(-31, 31), (-30, 30), (-28, 28)] abs=466.52821231 ratio=1.72407259 centerBest=466.528212@35 iv=[466.528212314916781712090615662216945538913911, 466.528212314916781712090615662216945539207784] hash=682420d7a60073b2
D j= 9 R=  49 L=  8 events=  448000 wcount= 18 boxes/w=   2513 bestw= 255 box=[(-49, 49), (-46, 46), (-44, 44)] abs=902.56154373 ratio=1.65620528 centerBest=902.561544@1 iv=[902.56154373449115023993639686248236174121177, 902.561543734491150239936396862482361742140411] hash=be2cb900eb45b7de
D j=10 R=  76 L= 10 events=  451840 wcount= 19 boxes/w=   2513 bestw=  93 box=[(-75, 75), (-74, 74), (-76, 76)] abs=1932.08317469 ratio=1.76044663 centerBest=1932.083175@93 iv=[1932.08317469207517774857452191619967437717501, 1932.08317469207517774857452191619967438126573] hash=62f64fb72532f232
D j=11 R= 117 L= 13 events= 6460416 wcount= 19 boxes/w=   2513 bestw=  35 box=[(-117, 117), (-114, 114), (-116, 116)] abs=3498.74995132 ratio=1.58295895 centerBest=3498.749951@35 iv=[3498.74995131585802290512992455404711550610654, 3498.74995131585802290512992455404711552129392] hash=a69922a38389499b
D j=12 R= 181 L= 16 events= 5977344 wcount= 19 boxes/w=   2513 bestw= 199 box=[(-181, 181), (-178, 178), (-180, 180)] abs=7903.89917862 ratio=1.77565196 centerBest=7903.899179@199 iv=[7903.89917862442590455168500363978345205065382, 7903.89917862442590455168500363978345211356628] hash=0bf616bdfca8b6d1
SFR H=  4 Q=     32 J=   2 maxS=0.250000000@1 ratio=0.240926780 absSum=0.000000000@1 absAtBest=0.000000000 integerMax=1 evenResidual=0.00e+00 directDiff=1.11e-16
SFR H=  5 Q=     64 J=   3 maxS=0.250000000@1 ratio=0.239497403 absSum=0.000000000@1 absAtBest=0.000000000 integerMax=3 evenResidual=0.00e+00 directDiff=5.55e-17
SFR H=  6 Q=     64 J=   2 maxS=0.250000000@1 ratio=0.238335815 absSum=0.000000000@1 absAtBest=0.000000000 integerMax=3 evenResidual=0.00e+00 directDiff=5.55e-17
SFR H=  8 Q=    256 J=   8 maxS=0.295188522@67 ratio=0.279265358 absSum=0.045188522@67 absAtBest=0.045188522 integerMax=3 evenResidual=0.00e+00 directDiff=0.00e+00
SFR H= 12 Q=    512 J=  10 maxS=0.284941668@179 ratio=0.266672232 absSum=0.042284590@179 absAtBest=0.042284590 integerMax=4 evenResidual=0.00e+00 directDiff=1.11e-16
SFR H= 16 Q=   1024 J=  16 maxS=0.298881233@437 ratio=0.277580389 absSum=0.048881233@75 absAtBest=0.048881233 integerMax=5 evenResidual=0.00e+00 directDiff=3.33e-16
SFR H= 24 Q=   4096 J=  42 maxS=0.306749033@375 ratio=0.281823737 absSum=0.074665182@1399 absAtBest=0.056749033 integerMax=4 evenResidual=0.00e+00 directDiff=nan
SFR H= 32 Q=   8192 J=  64 maxS=0.321800912@2357 ratio=0.293393128 absSum=0.072967037@3447 absAtBest=0.071800912 integerMax=6 evenResidual=0.00e+00 directDiff=nan
SFR H= 48 Q=  16384 J=  85 maxS=0.294682686@7929 ratio=0.265779525 absSum=0.054804754@7303 absAtBest=0.044682686 integerMax=9 evenResidual=0.00e+00 directDiff=nan
SFR H= 64 Q=  65536 J= 256 maxS=0.317883951@20819 ratio=0.284514106 absSum=0.075426910@979 absAtBest=0.075301404 integerMax=7 evenResidual=0.00e+00 directDiff=nan
SFR H= 96 Q= 131072 J= 341 maxS=0.302632536@65227 ratio=0.267950795 absSum=0.058861114@33747 absAtBest=0.052632536 integerMax=9 evenResidual=0.00e+00 directDiff=nan
SFR H=128 Q= 262144 J= 512 maxS=0.311252303@110253 ratio=0.273476685 absSum=0.064189106@20819 absAtBest=0.064189106 integerMax=12 evenResidual=0.00e+00 directDiff=nan
````

### `verify_sfr.py`

````python
from check import *

def scan(H,dtype):
 Q=1<<(((H**8).bit_length()-1)//3);J=Q//(4*H);x=np.arange(Q);x=np.minimum(x,Q-x).astype(dtype);A=np.empty(Q,dtype=dtype);A[0]=J;pi=np.arccos(dtype(-1));A[1:]=(np.sin(pi*J*x[1:]/Q)/np.sin(pi*x[1:]/Q))**2/J
 prev=np.full(Q,.25,dtype=dtype);av=np.zeros(Q,dtype=dtype)
 for j in range(1,Q.bit_length()):
  r=1<<j;a=A.reshape(-1,r).mean(axis=0);u=np.arange(1,r,2,dtype=np.int64);c=u*u%r*u%r
  fs=[]
  for k in (1,2,4):
   b=np.zeros(r,dtype=dtype);np.add.at(b,(k*c)%r,a[u]);fs.append(fft(b))
  s=ifft(fs[0]*fs[1]*fs[2]).real/r**2;w=np.arange(Q,dtype=np.int64)%r;ss=s[w*w%r*w%r];av+=abs(ss-prev);prev=ss
 return Q,J,prev,av

def exact(H,w):
 Q=1<<(((H**8).bit_length()-1)//3);J=Q//(4*H);mp.iv.dps=40;S=mp.iv.mpf(1)/4;V=mp.iv.mpf(0);n=0
 for j in range(1,Q.bit_length()):
  r=1<<j;step=Q//r;M=(J-1)//step
  if M==0:continue
  d=j//2;h=j-d;D=1<<d;ic=icube(r);us=np.arange(1,1<<h,2,dtype=np.int64);axis=np.arange(-M,M+1,dtype=np.int64);axes=[axis]*3
  if d>=3:axes=[axis[axis%k==v] for k,v in zip((2,4,8),(1,2,4))]
  hist=np.zeros(r,dtype=np.int64)
  for a in axes[0]:
   ub=[(b,us[(b-2*a*us*us)%D==0]) for b in axes[1]];ub=[(b,u) for b,u in ub if len(u)]
   vb=[(c,us[(c-4*a*us*us)%D==0]) for c in axes[2]];vb=[(c,v) for c,v in vb if len(v)]
   for b,u in ub:
    for c,v in vb:
     if not (a%2 or b%2 or c%2):continue
     U=u[:,None];Z=v[None,:];p=(w*(a+b*U+c*Z)*ic[(1+2*U**3+4*Z**3)%r]%r).ravel();weight=int(J-abs(a)*step)*int(J-abs(b)*step)*int(J-abs(c)*step);np.add.at(hist,p,weight);n+=len(p)
  f=fold(hist);conj=fold(hist[(-np.arange(r))%r]);assert np.array_equal(f,conj)
  term=mp.iv.mpf(0)
  for k,c in enumerate(f):
   if c:term+=int(c)*mp.iv.cos(2*mp.iv.pi*k/r)
  term/=J**3*(1<<(2*h));S+=term;V+=abs(term)
 return S,V,n

if __name__=='__main__':
 for H in [4,5,6,8,12,16,24,32,48,64,96,128]:
  Q,J,s,a=scan(H,np.float64);_,_,t,b=scan(H,np.longdouble);odd=np.arange(1,Q,2);w=int(odd[np.argmax(t[odd])]);wa=int(odd[np.argmax(b[odd])]);print('precision',H,Q,'maxdiffS',float(np.max(abs(t-s))),'maxdiffAbs',float(np.max(abs(b-a))), 'maxS',float(t[w]),'w',w,'maxAbs',float(b[wa]),'wa',wa,flush=True)
  if H<=32:
   for z in sorted({w,wa}):
    S,V,n=exact(H,z);print('cyclotomic SFR',H,z,'events',n,'S',S,'absSum',V,flush=True)
````

### `verify_stdout.txt`

````text
precision 4 32 maxdiffS 0.0 maxdiffAbs 3.330126972789227e-16 maxS 0.25 w 1 maxAbs 5.421010862427522e-20 wa 1
cyclotomic SFR 4 1 events 0 S [0.25, 0.25] absSum [0.0, 0.0]
precision 5 64 maxdiffS 0.0 maxdiffAbs 3.328229618987377e-16 maxS 0.25 w 1 maxAbs 2.439454888092385e-19 wa 1
cyclotomic SFR 5 1 events 0 S [0.25, 0.25] absSum [0.0, 0.0]
precision 6 64 maxdiffS 0.0 maxdiffAbs 3.3306690738754696e-16 maxS 0.25 w 1 maxAbs 0.0 wa 1
cyclotomic SFR 6 1 events 0 S [0.25, 0.25] absSum [0.0, 0.0]
precision 8 256 maxdiffS 3.995285005609084e-17 maxdiffAbs 3.7047188233829687e-16 maxS 0.29518852151267855 w 67 maxAbs 0.045188521512678534 wa 67
cyclotomic SFR 8 67 events 512 S [0.295188521512678531829385980220841621853422371, 0.29518852151267853182938598022084162185344533] absSum [0.0451885215126785318293859802208416218534273937, 0.0451885215126785318293859802208416218534410255]
precision 12 512 maxdiffS 5.380353280959316e-17 maxdiffAbs 3.416456570773385e-16 maxS 0.28494166800497167 w 179 maxAbs 0.04228458983398746 wa 179
cyclotomic SFR 12 179 events 2688 S [0.284941668004971676447148038902656823299066405, 0.284941668004971676447148038902656823299095103] absSum [0.0422845898339874575734642739269276678373645864, 0.0422845898339874575734642739269276678373861104]
precision 16 1024 maxdiffS 5.76524505219167e-17 maxdiffAbs 2.176346125884465e-15 maxS 0.2988812327309012 w 437 maxAbs 0.048881232730901204 wa 437
cyclotomic SFR 16 437 events 6144 S [0.298881232730901206110851943895771789456930866, 0.298881232730901206110851943895771789457011222] absSum [0.0488812327309012061108519438957717894569373235, 0.0488812327309012061108519438957717894570062001]
precision 24 4096 maxdiffS 2.2776377138489234e-16 maxdiffAbs 2.219036586426082e-15 maxS 0.30674903261215475 w 375 maxAbs 0.07466518193894636 wa 1399
cyclotomic SFR 24 375 events 104960 S [0.306749032612154741318753683493467994003929969, 0.306749032612154741318753683493467994004130859] absSum [0.0567490326121547413187536834934679940039400134, 0.0567490326121547413187536834934679940041172272]
cyclotomic SFR 24 1399 events 104960 S [0.279057024946635524662314776557268026993548608, 0.279057024946635524662314776557268026993870032] absSum [0.0746651819389463616994262464699442568814711132, 0.0746651819389463616994262464699442568817638389]
precision 32 8192 maxdiffS 1.0711917464156784e-16 maxdiffAbs 2.5814311625793618e-15 maxS 0.32180091191184174 w 2357 maxAbs 0.07296703677942008 wa 7543
cyclotomic SFR 32 2357 events 1098240 S [0.321800911911841713232465535690998901988346807, 0.32180091191184171323246553569099890198910445] absSum [0.0718009119118417132324655356909989019883539814, 0.0718009119118417132324655356909989019890915352]
cyclotomic SFR 32 7543 events 1098240 S [0.200503036146987217665131986830104212885712227, 0.200503036146987217665131986830104212886369425] absSum [0.0729670367794200853662976989330262496265613161, 0.0729670367794200853662976989330262496272041645]
precision 48 16384 maxdiffS 1.2433088412977522e-16 maxdiffAbs 4.228713733345213e-15 maxS 0.29468268608131165 w 7929 maxAbs 0.0548047538888905 wa 889
precision 64 65536 maxdiffS 1.3658236867886142e-16 maxdiffAbs 3.941779628396924e-15 maxS 0.31788395121854424 w 20819 maxAbs 0.07542690979282839 wa 31789
precision 96 131072 maxdiffS 1.8195622959737978e-16 maxdiffAbs 1.9588226440186984e-14 maxS 0.30263253553049296 w 65227 maxAbs 0.05886111434685768 wa 33747
precision 128 262144 maxdiffS 1.578327312595773e-16 maxdiffAbs 2.508776064495677e-14 maxS 0.31125230256396763 w 110253 maxAbs 0.06418910618921339 wa 20819
````

### `center_scan.py`

````python
from check import rf,sf,fold
from scipy.fft import fft,ifft
import numpy as np
import sys
from math import isqrt

def fast_icube(r):
 x=np.arange(1,r,2,dtype=np.int64);c=x*x%r*x%r;y=x.copy()
 for _ in range(6):y=y*(2-x*y)%r
 ic=np.zeros(r,dtype=np.int64);ic[c]=y;assert np.all(x*y%r==1);return ic

def ehists(j,R,L,boxes):
 r=1<<j;d=j//2;h=j-d;ic=fast_icube(r);q2=1<<(d-1);q3=1<<(d-2);H=1<<h
 hist=np.zeros((len(boxes),r),dtype=np.int64);n=0
 def roots(a,q):
  base=np.array([a%q,(-a)%q,(a+q//2)%q,(-a+q//2)%q]);return (base[:,None]+q*np.arange(H//q)[None,:]).ravel()
 def within(m,B):return all(a<=x<=b for x,(a,b) in zip(m,B))
 for a in range(1,R//4+1,2):
  if sf(a)!=a:continue
  for x in range(1,isqrt(R//a)+1,2):
   inv=pow(x,-1,H);m1=a*x*x
   for y in range(1,isqrt(R//(2*a))+1,2):
    m2=2*a*y*y;U=roots(y*inv,q2)[:,None]
    for z in range(1,isqrt(R//(4*a))+1,2):
     m3=4*a*z*z;m=(m1,m2,m3)
     if max(m)<=L:continue
     V=roots(z*inv,q3)[None,:];p=((m1+m2*U+m3*V)*ic[(1+2*U**3+4*V**3)%r]%r).ravel();n+=len(p)
     for k,B in enumerate(boxes):
      if within(m,B):np.add.at(hist[k],p,1)
      if within(tuple(-v for v in m),B):np.add.at(hist[k],(-p)%r,1)
 return hist,n

def physical(j,B,dtype=np.float64):
 r=1<<j;u=np.arange(1,r,2,dtype=np.int64);c=u*u%r*u%r;pi=np.arccos(dtype(-1));scale=1/r
 def kernel(a,b,step):
  if a>b:return np.zeros(len(u),dtype=dtype)
  x=(step*u)%r;z=np.minimum(x,r-x).astype(dtype);n=b-a+1;v=np.empty(len(x),dtype=dtype);keep=z!=0;v[~keep]=n;v[keep]=np.sin(pi*n*z[keep]/r)/np.sin(pi*z[keep]/r)
  # exact Dirichlet centered at (a+b)/2; use signed x for the phase
  xs=np.where(x>r//2,x-r,x).astype(dtype)
  if a+b==0:return v
  return v*np.exp(1j*pi*(a+b)*xs/r)
 def conv(B,step):
  if any(a>b for a,b in B):return np.zeros(r,dtype=dtype)
  fs=[]
  for k,(a,b) in zip((1,2,4),B):
   val=kernel(a,b,step);v=np.zeros(r,dtype=val.dtype);np.add.at(v,(k*c)%r,val);fs.append(fft(v))
  return ifft(fs[0]*fs[1]*fs[2])*scale
 ev=[(-((-a)//2),b//2) for a,b in B] # ceil(a/2),floor(b/2)
 return conv(B,1)-conv(ev,2)

def scan(j):
 r=1<<j;R=rf(r,5,8);L=rf(r,27,80);boxes=[[(-R,R)]*3,[(0,R)]*3,[(-R,R//2),(-R//2,R),(0,R)]];hist,n=ehists(j,R,L,boxes);w=np.arange(1,r,2,dtype=np.int64);t=w*w%r*w%r;scale=2.**(2*(j//2)-j)
 for k,B in enumerate(boxes):
  S=[(max(-L,a),min(L,b)) for a,b in B];a=physical(j,B)[t]-physical(j,S)[t];e=ifft(hist[k])*r*scale;v=a-e[w];p=int(np.argmax(abs(v)))
  # long double independent FFT on entire centered box, for each j
  err=float('nan')
  if True:
   b=physical(j,B,np.longdouble)[t]-physical(j,S,np.longdouble)[t]-ifft(hist[k].astype(np.longdouble))[w]*r*scale;err=float(np.max(abs(v-b)))
  print('extendedD',j,'boxType',k,'R',R,'L',L,'EpositiveEvents',n,'w',int(w[p]),'abs',float(abs(v[p])),'ratio',float(abs(v[p])/r**1.01),'doubleLongDiff',err,flush=True)
if __name__=='__main__':
 for j in range(10,21):scan(j)
````

### `center_stdout.txt`

````text
extendedD 10 boxType 0 R 76 L 10 EpositiveEvents 4736 w 419 abs 1932.0831746920762 ratio 1.760446625371953 doubleLongDiff 3.0186783034576982e-12
extendedD 10 boxType 1 R 76 L 10 EpositiveEvents 4736 w 433 abs 521.6707690388789 ratio 0.47532816233755093 doubleLongDiff 2.6230977994025897e-12
extendedD 10 boxType 2 R 76 L 10 EpositiveEvents 4736 w 791 abs 928.5768730761419 ratio 0.8460867751544209 doubleLongDiff 2.2451218281407897e-12
extendedD 11 boxType 0 R 117 L 13 EpositiveEvents 43520 w 2013 abs 3498.7499513158623 ratio 1.5829589533343722 doubleLongDiff 9.666513239200953e-12
extendedD 11 boxType 1 R 117 L 13 EpositiveEvents 43520 w 437 abs 1464.573938545025 ratio 0.6626253550837802 doubleLongDiff 3.6213238866539182e-12
extendedD 11 boxType 2 R 117 L 13 EpositiveEvents 43520 w 387 abs 1524.9308090871593 ratio 0.6899329506391534 doubleLongDiff 6.934708469561833e-12
extendedD 12 boxType 0 R 181 L 16 EpositiveEvents 20992 w 3897 abs 7903.899178624433 ratio 1.775651957020092 doubleLongDiff 2.322023456810284e-11
extendedD 12 boxType 1 R 181 L 16 EpositiveEvents 20992 w 1793 abs 2291.4962438181933 ratio 0.5147965197790012 doubleLongDiff 6.905107187956564e-12
extendedD 12 boxType 2 R 181 L 16 EpositiveEvents 20992 w 975 abs 3244.8691681283635 ratio 0.728976693458284 doubleLongDiff 9.963258821513127e-12
extendedD 13 boxType 0 R 279 L 20 EpositiveEvents 150528 w 4195 abs 16519.395452249482 ratio 1.8427664920705698 doubleLongDiff 4.751658515819942e-11
extendedD 13 boxType 1 R 279 L 20 EpositiveEvents 150528 w 6933 abs 5120.090914720246 ratio 0.5711547980841284 doubleLongDiff 1.955902639833477e-11
extendedD 13 boxType 2 R 279 L 20 EpositiveEvents 150528 w 5879 abs 6472.236023736389 ratio 0.7219888710690909 doubleLongDiff 2.6095524079362623e-11
extendedD 14 boxType 0 R 430 L 26 EpositiveEvents 70784 w 15241 abs 39685.99277795465 ratio 2.198229897691183 doubleLongDiff 2.3023235040476857e-10
extendedD 14 boxType 1 R 430 L 26 EpositiveEvents 70784 w 7195 abs 10019.592197764638 ratio 0.5549909575157335 doubleLongDiff 1.9203886459366919e-10
extendedD 14 boxType 2 R 430 L 26 EpositiveEvents 70784 w 1143 abs 12263.941899985977 ratio 0.6793067745321051 doubleLongDiff 1.1171079930536799e-10
extendedD 15 boxType 0 R 663 L 33 EpositiveEvents 567808 w 23579 abs 83606.4792218222 ratio 2.2995110496804814 doubleLongDiff 4.279354475061263e-10
extendedD 15 boxType 1 R 663 L 33 EpositiveEvents 567808 w 13789 abs 17511.29636240835 ratio 0.4816303694926719 doubleLongDiff 6.93497411273118e-10
extendedD 15 boxType 2 R 663 L 33 EpositiveEvents 567808 w 9091 abs 37850.39306243811 ratio 1.0410365068824494 doubleLongDiff 3.285701407528399e-10
extendedD 16 boxType 0 R 1024 L 42 EpositiveEvents 286208 w 25573 abs 197123.97420898822 ratio 2.6921218719177777 doubleLongDiff 1.0345575950076342e-09
extendedD 16 boxType 1 R 1024 L 42 EpositiveEvents 286208 w 60715 abs 46501.80040543048 ratio 0.6350750306114018 doubleLongDiff 1.5779018847175661e-09
extendedD 16 boxType 2 R 1024 L 42 EpositiveEvents 286208 w 13789 abs 65558.73959083701 ratio 0.8953356254919032 doubleLongDiff 8.2757729288162e-10
extendedD 17 boxType 0 R 1579 L 53 EpositiveEvents 2224128 w 105499 abs 482040.8167215039 ratio 3.2688785703007874 doubleLongDiff 2.985904678125691e-09
extendedD 17 boxType 1 R 1579 L 53 EpositiveEvents 2224128 w 46779 abs 82991.66760199353 ratio 0.5627940089862115 doubleLongDiff 5.685153318476059e-09
extendedD 17 boxType 2 R 1579 L 53 EpositiveEvents 2224128 w 102077 abs 133280.22052493796 ratio 0.9038173565510376 doubleLongDiff 2.547887649853229e-09
extendedD 18 boxType 0 R 2435 L 67 EpositiveEvents 1047808 w 160067 abs 867642.3482878241 ratio 2.9215641042416465 doubleLongDiff 7.257705309534024e-09
extendedD 18 boxType 1 R 2435 L 67 EpositiveEvents 1047808 w 55243 abs 175118.5145461845 ratio 0.5896668910823276 doubleLongDiff 1.1167922838120256e-08
extendedD 18 boxType 2 R 2435 L 67 EpositiveEvents 1047808 w 98181 abs 300934.0532758621 ratio 1.0133185978412438 doubleLongDiff 5.736600427745568e-09
extendedD 19 boxType 0 R 3756 L 85 EpositiveEvents 8421376 w 215587 abs 1918044.446874106 ratio 3.2069563596120663 doubleLongDiff 1.6181936931318905e-08
extendedD 19 boxType 1 R 3756 L 85 EpositiveEvents 8421376 w 458803 abs 345580.7885083238 ratio 0.5778085639635149 doubleLongDiff 4.232786459227283e-08
extendedD 19 boxType 2 R 3756 L 85 EpositiveEvents 8421376 w 995 abs 581530.9501728803 ratio 0.9723155175092638 doubleLongDiff 1.6859648015989435e-08
extendedD 20 boxType 0 R 5792 L 107 EpositiveEvents 3976960 w 287147 abs 4014934.5871302844 ratio 3.333285871909485 doubleLongDiff 4.733528278063357e-08
````

### `first_run_j20_tail.txt`

````text
extendedD 20 boxType 1 R 5792 L 107 EpositiveEvents 3976960 w 237141 abs 791724.5047998698 ratio 0.6573068748749462 doubleLongDiff nan
extendedD 20 boxType 2 R 5792 L 107 EpositiveEvents 3976960 w 341995 abs 1158172.9333371122 ratio 0.9615403170690034 doubleLongDiff nan
````

### `resonance.py`

````python
from check import rf
import numpy as np
from collections import Counter
from math import sin,pi
# all w here are observed numerical maxima for full centered box
peaks={10:419,11:2013,12:3897,13:4195,14:15241,15:23579,16:25573,17:105499,18:160067,19:215587,20:287147}
for j,w in peaks.items():
 r=1<<j;R=rf(r,5,8);t=pow(w,3,r);P=r//(2*R+1);u=np.arange(-P,P+1,dtype=np.int64);u=u[u%2!=0];c=u**3;pair=c[:,None]+2*c[None,:];hist=np.zeros(r,dtype=np.int64);count=[0,0];weighted=[0.,0.];exact=[Counter(),Counter()];vals=np.sin(np.pi*(2*R+1)*u/r)/np.sin(np.pi*u/r);weights=vals[:,None]*vals[None,:]
 for z,zv in zip(c,vals):
  f=pair+4*z;res=f%r;hist+=np.bincount(res.ravel(),minlength=r)
  for k,tt in enumerate((t,(t+r//2)%r)):
   ok=res==tt;count[k]+=int(np.count_nonzero(ok));weighted[k]+=float(np.sum(weights[ok])*zv)
   exact[k].update(map(int,f[ok]))
 assert hist.sum()==len(u)**3
 # main-lobe-only contribution to primitive physical projection, not entire D
 near=abs(weighted[0]-weighted[1])/(2*r)
 print('resonance',j,'t',t,'P',P,'counts',count,'maxCount',int(hist.max()),'mainLobeProjection',near,'exactF',list(map(dict,exact)),flush=True)
````

### `resonance_stdout.txt`

````text
resonance 10 t 1019 P 6 counts [1, 0] maxCount 2 mainLobeProjection 1565.1102601693071 exactF [{-5: 1}, {}]
resonance 11 t 133 P 8 counts [1, 0] maxCount 3 mainLobeProjection 2065.1525354594405 exactF [{133: 1}, {}]
resonance 12 t 105 P 11 counts [3, 0] maxCount 4 mainLobeProjection 5079.751660028498 exactF [{-3991: 2, 105: 1}, {}]
resonance 13 t 7739 P 14 counts [2, 1] maxCount 4 mainLobeProjection 9479.94552500473 exactF [{-453: 2}, {3643: 1}]
resonance 14 t 15705 P 19 counts [2, 0] maxCount 6 mainLobeProjection 27291.700634231805 exactF [{-679: 2}, {}]
resonance 15 t 16611 P 24 counts [0, 4] maxCount 6 mainLobeProjection 90550.82387252485 exactF [{}, {227: 4}]
resonance 16 t 65309 P 31 counts [4, 0] maxCount 7 mainLobeProjection 199058.57461295635 exactF [{-227: 4}, {}]
resonance 17 t 227 P 41 counts [4, 0] maxCount 8 mainLobeProjection 407273.51067419164 exactF [{227: 4}, {}]
resonance 18 t 475 P 53 counts [5, 1] maxCount 9 mainLobeProjection 837369.5049724067 exactF [{475: 5}, {-130597: 1}]
resonance 19 t 259451 P 69 counts [2, 5] maxCount 10 mainLobeProjection 1685773.9518169467 exactF [{783739: 1, 1308027: 1}, {-2693: 5}]
resonance 20 t 5907 P 90 counts [8, 1] maxCount 10 mainLobeProjection 4026008.3599846433 exactF [{5907: 7, 1054483: 1}, {-1566957: 1}]
````

END TARGETED-R1 WINDOW C
