TARGETED-R1 — WINDOW A

批次：`CMR-EXP-FINAL-TARGETED-R1-20261201`

```text
status = PARTIAL_CONSUMABLE
target_exponent_gain = 0
conditional_target_exponent_gain = 1/100
D_1/100 = NOT_PROVED
```

本轮建立一个专门适用于二进模数 \(2^j\) 的三维色散相关框架。它不使用素数模 Kloosterman 界，也不依赖逐个一维切片取绝对值。

主要增量是：将对角项、整数径向退化、最高位退化 Fourier 模式分别纳入预算，并给出其余跨切片相关和的精确二进驻点约束与提升数。

**尚未取得完整的 \(\mathcal D_{1/100}\) 证明。** 最后仍需一个带符号的非对角相关和估计，不能将已证明的局部消失条件误记为全局抵消。

# 一、先冻结返回预算

记

\[
r=2^j,\qquad R=r^{5/8},\qquad \eta=\frac1{100}.
\]

采用三个方向同时平移的色散框架，而不是固定两个变量后逐片估计。选择差分参数

\[
L=\lfloor r^{3/5}\rfloor,
\]

实际平移量取 \(8\mathbf b\)，其中 \(\mathbf b\in[0,L)^3\cap\mathbb Z^3\)。固定因子 \(8\) 不影响任何幂指数，但在最高位退化模式的处理过程中有作用。

设 \(S_B\) 为完整盒上的本原 Fourier 系数之和。目标预算如下。

| 环节 | 精确指数 |
|---|---:|
| 原始频率盒体积 \(R^3\) | \(15/8\) |
| 差分参数 \(L\) | \(3/5\) |
| 三维色散外部因子 \(R^3/L^3\) | \(3/40\) |
| 相关和对角预算 | \(15/8\) |
| 允许的非对角相关和指数 | \(389/200\) |
| 最终 \(\lvert S_B\rvert^2\) 指数 | \(101/50\) |
| 最终 \(\lvert S_B\rvert\) 指数 | \(101/100\) |

核心算式为

\[
\frac{389}{200}+\frac3{40}
=\frac{101}{50}.
\]

因此，只要剩余带符号非对角相关和满足

\[
\boxed{\mathfrak C_{\rm rem}
\ll_\varepsilon r^{389/200+\varepsilon},}
\]

并且对所有奇 \(w\) 及所有允许盒一致，就可以返回

\[
|S_B|\ll_\varepsilon r^{101/100+\varepsilon}.
\]

继而消费已冻结的全局链：

\[
\mathcal D_{1/100}
\Longrightarrow
R_F(t;H)\ll_\varepsilon H^{9/25+\varepsilon}
\]

以及

\[
\delta
=\frac{1-16/100}{84}
=\frac1{100}.
\]

最终条件性地得到

\[
\boxed{E_{4,X^3}(A)
\ll_\varepsilon M^\varepsilon N^{599/100}.}
\]

这里的 \(1/100\) 是条件收益，不是本轮已经兑现的无条件收益。

# 二、输入来源与版本审计

## 2.1 专家 3 原稿

已通过 Google Docs 接口读取指定的[专家 3 原稿](https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit)。

实际文档标题：

`EXP_GEN3_FINAL_01_Expert3_D3_BFC.md`

本轮使用原稿中的 \(\Omega_r(w)\)、\(K_r(w;\mathbf m)\)、公式（7）至（9）以及全局返回接口。

读取限制：原稿全部文本段落均已取得，但 Google Docs 原生接口返回的 152 个独立 equation 元素均为空对象。因此不能声称所有内嵌数学公式均被完整还原。缺失部分没有猜测补写；以下证明使用启动提示词已冻结的定义与可读取的显式公式。

## 2.2 Lean 源码实际 Blob SHA

三个指定文件均已成功按 Blob SHA 获取完整源码，并重新计算

\[
\operatorname{SHA1}
\bigl(\texttt{blob}\,\Vert\,\texttt{size}\,\Vert\,0\,\Vert\,\texttt{content}\bigr).
\]

计算结果全部与指定 SHA 一致。

**[KloostermanDispersionKit.lean](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/KloostermanDispersionKit.lean)**

`d4587d5dfb55ed86245ff155389c721934bf43a9`

✓ SHA 完全匹配　100,827 bytes

**[CongruenceVarianceCircleKit.lean](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/CongruenceVarianceCircleKit.lean)**

`8100b0e3eced327fa8cc977a93b18bb9dc33607e`

✓ SHA 完全匹配　68,191 bytes

**[WeylDifferencingHuaKit.lean](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/WeylDifferencingHuaKit.lean)**

`093ce31d8ed536a1ee935c7aea41d137377e0b61`

✓ SHA 完全匹配　108,095 bytes

## 2.3 外部工具签名与适用域

实际读取到以下相关接口。

| Lean 定理名称 | 适用域 | 本轮处理 |
|---|---|---|
| `bilinear_dispersion_cauchy_schwarz` | 素数模 \(p\)，任意复权 | 借鉴中心化与 CS 结构 |
| `bilinear_dispersion_variance_prime` | 素数模 \(p\) | 不调用 |
| `incomplete_kloosterman_inv_bound_prime` | 素数模 \(p\)，非零参数 | 不调用 |
| `interval_mod_fourier_variance_le` | 源码要求素数模 | 不直接调用 |
| `modOrthogonality_sum` | 任意正整数模数 | 可直接迁移 |
| `congruenceSlice_expPolyC` | 任意正整数模数 | 借鉴剩余类投影 |
| `weyl_sq_eq_sum_diff` | 整数区间、任意整数值序列 | 借鉴差分恒等式 |
| `weyl_differencing_norm` | 整系数多项式 | 不直接应用于二进解析相位 |

其中关键的通用正交性签名为：

```lean
theorem modOrthogonality_sum {q : ℕ}
    (hq : 1 ≤ q) (k : ℤ) :
    (∑ j ∈ range q,
      phase ((k : ℝ) * (j : ℝ) / (q : ℝ))) =
      if (q : ℤ) ∣ k then (q : ℂ) else 0
```

而素数模不完全 Kloosterman 界具有实际类型约束：

```lean
theorem incomplete_kloosterman_inv_bound_prime
    {p : ℕ} [Fact p.Prime]
    (M₀ M : ℕ) {b : ZMod p} (hb : b ≠ 0)
```

故该定理不能用于 \(p=2^j\)、\(j\ge2\)。

本轮没有使用任何未经重新证明的素数模或者平方自由模指数和估计。也没有重新编译这三个 Lean 文件，源码版本核验不等于 Lean 内核复验。

---

# 三、D3 专属本原中心化

**状态：PROVED。**

对任意整数 \(j\ge2\)、任意奇整数 \(w\)，定义

\[
\Omega_r(w)=
\left\{
\mathbf x\bmod r:
\begin{array}{l}
x_1,x_2,x_3\text{ 均奇},\\
F(\mathbf x)\equiv w^3\pmod r
\end{array}
\right\},
\]

其中

\[
F(\mathbf x)=x_1^3+2x_2^3+4x_3^3.
\]

暂时保留全部导子的 Fourier 系数：

\[
K_r^{\rm raw}(w;\mathbf m)
=\frac1r\sum_{\mathbf x\in\Omega_r(w)}
e_r(\mathbf m\cdot\mathbf x),
\qquad e_r(t)=e^{2\pi it/r}.
\]

本原部分仍记为 \(K_r\)。

## 引理 A1：本原投影等价于第一坐标奇性投影

对所有 \(\mathbf m\in\mathbb Z^3\)，

\[
\boxed{
K_r(w;\mathbf m)
=\mathbf1_{2\nmid m_1}K_r^{\rm raw}(w;\mathbf m).
}
\tag{A1}
\]

证明：

因为 \(j\ge2\)，将 \(x_2\) 替换为 \(x_2+r/2\) 保持奇性，并且

\[
2(x_2+r/2)^3\equiv2x_2^3\pmod r.
\]

因此 \(\Omega_r(w)\) 在该平移下不变，给出

\[
K_r^{\rm raw}(w;\mathbf m)
=(-1)^{m_2}K_r^{\rm raw}(w;\mathbf m).
\]

故 \(m_2\) 为奇数时 Fourier 系数为零。对 \(x_3\) 作同样处理得到 \(m_3\) 为奇数时也为零。

于是所有非零本原 Fourier 系数必满足 \(m_1\) 奇，反之 \(m_1\) 奇已经保证本原性。证毕。

令

\[
\mathbf e=(r/2,0,0),\qquad
g_r(\mathbf x)
=\frac12\left(
\mathbf1_{\Omega_r(w)}(\mathbf x)
-\mathbf1_{\Omega_r(w)}(\mathbf x+\mathbf e)
\right).
\]

由（A1），

\[
\boxed{
K_r(w;\mathbf m)
=\frac1r\sum_{\mathbf x\bmod r}
g_r(\mathbf x)e_r(\mathbf m\cdot\mathbf x).
}
\tag{A2}
\]

这就是本轮使用的精确中心化。

它不是减去某个未经核验的平均值，而是直接消除全部非本原 Fourier 频率，并保留反周期性：

\[
g_r(\mathbf x+\mathbf e)=-g_r(\mathbf x).
\]

---

# 四、三维差分与对角预算

**状态：PROVED。**

给定任意轴平行整数盒

\[
B\subset[-R,R]^3,
\qquad R=r^{5/8},
\]

写

\[
f_B(\mathbf m)=\mathbf1_B(\mathbf m)K_r(w;\mathbf m),
\qquad
S_B=\sum_{\mathbf m\in\mathbb Z^3}f_B(\mathbf m).
\]

定义不完全跨切片相关和

\[
C_B(\mathbf a)
=\sum_{\mathbf m\in\mathbb Z^3}
f_B(\mathbf m+\mathbf a)\overline{f_B(\mathbf m)}.
\tag{A3}
\]

取

\[
L=\lfloor r^{3/5}\rfloor,\qquad
\rho_L(\mathbf b)
=\prod_{i=1}^3
\left(1-\frac{|b_i|}{L}\right)_+.
\]

## 引理 A2：三维色散不等式

一致地有

\[
\boxed{
|S_B|^2\ll
\frac{R^3}{L^3}
\left[
C_B(\mathbf0)+
\operatorname{Re}
\sum_{\substack{\mathbf b\ne\mathbf0\\|b_i|<L}}
\rho_L(\mathbf b)C_B(8\mathbf b)
\right].
}
\tag{A4}
\]

逐行证明：

第一步，平移平均：

\[
L^3S_B
=
\sum_{\mathbf m}
\sum_{\mathbf u\in[0,L)^3}
f_B(\mathbf m+8\mathbf u).
\]

第二步，外层有效支撑大小为

\[
O((R+8L)^3)=O(R^3).
\]

Cauchy–Schwarz 给出

\[
L^6|S_B|^2
\ll R^3
\sum_{\mathbf m}
\left|
\sum_{\mathbf u\in[0,L)^3}
f_B(\mathbf m+8\mathbf u)
\right|^2.
\]

第三步，展开平方，以 \(\mathbf b=\mathbf u-\mathbf v\) 分组：

\[
\begin{aligned}
&\sum_{\mathbf m}
\left|\sum_{\mathbf u}
f_B(\mathbf m+8\mathbf u)\right|^2\\
&=
\sum_{\mathbf u,\mathbf v}
C_B(8(\mathbf u-\mathbf v))\\
&=
L^3\sum_{\mathbf b}\rho_L(\mathbf b)C_B(8\mathbf b).
\end{aligned}
\]

第四步，除以 \(L^6\)。由于

\[
C_B(-\mathbf a)=\overline{C_B(\mathbf a)},
\]

括号内是实数且非负。得到（A4）。

冻结点态界给出

\[
C_B(\mathbf0)=\sum_{\mathbf m}|f_B(\mathbf m)|^2
\ll R^3.
\]

因此对角项返回的平方指数为

\[
\frac3{40}+\frac{15}{8}
=\frac{39}{20}
<\frac{101}{50}.
\]

平方层面有精确余量

\[
\frac{101}{50}-\frac{39}{20}
=\frac7{100}.
\]

### 为什么不能使用普通单坐标 CS？

如果直接在 \(m_1\) 上使用 CS，则

\[
|S_B|^2
\ll R\sum_{m_1}
\left|\sum_{m_2,m_3}K_r(w;\mathbf m)\right|^2.
\]

展开后的点态对角预算达到

\[
R\cdot R^3=R^4=r^{5/2}.
\]

开平方得到 \(r^{5/4}\)，已经超过目标 \(r^{101/100}\)。

这不是原命题的反例，但表明这种直接色散预算无法仅靠分别估计非负对角项与非对角项的绝对值来闭合。

三维差分（A4）避免了这一预算障碍。

---

# 五、D3 跨切片相关和的精确 Fourier 补全

**状态：PROVED。**

本节是本轮的主要结构增量。

对任意 \(\mathbf a\in8\mathbb Z^3\) 定义完整相关 Fourier 变换

\[
\mathcal H_r(w;\mathbf a,\mathbf t)
=
\sum_{\mathbf m\bmod r}
K_r(w;\mathbf m+\mathbf a)
\overline{K_r(w;\mathbf m)}
e_r(-\mathbf m\cdot\mathbf t).
\tag{A5}
\]

由于乘积仅支撑于 \(m_1\) 奇，

\[
\mathcal H_r(\mathbf a,\mathbf t+\mathbf e)
=-\mathcal H_r(\mathbf a,\mathbf t).
\]

可以在约化 Fourier 域

\[
\mathscr T_r
=
(\mathbb Z/(r/2)\mathbb Z)
\times(\mathbb Z/r\mathbb Z)^2
\]

内进行补全。

设

\[
B_{\mathbf a}=B\cap(B-\mathbf a),
\]

以及

\[
W_B(\mathbf a,\mathbf t)
=
\sum_{\substack{\mathbf m\in B_{\mathbf a}\\m_1\ {\rm odd}}}
e_r(\mathbf m\cdot\mathbf t).
\tag{A6}
\]

## 引理 A3：完整相关和的二进曲面交集公式

对所有允许参数，

\[
\boxed{
\begin{aligned}
\mathcal H_r(\mathbf a,\mathbf t)
=\frac r2\sum_{\mathbf x\in\Omega_r(w)}
e_r(\mathbf a\cdot\mathbf x)
\bigl[
&\mathbf1_{\Omega_r(w)}(\mathbf x-\mathbf t)\\
-&\mathbf1_{\Omega_r(w)}(\mathbf x-\mathbf t+\mathbf e)
\bigr].
\end{aligned}
}
\tag{A7}
\]

并且

\[
\boxed{
C_B(\mathbf a)
=\frac2{r^3}
\sum_{\mathbf t\in\mathscr T_r}
W_B(\mathbf a,\mathbf t)
\mathcal H_r(\mathbf a,\mathbf t).
}
\tag{A8}
\]

### 证明（A7）

代入（A2），使用完整模 \(r\) Fourier 正交性：

\[
\begin{aligned}
\mathcal H_r(\mathbf a,\mathbf t)
&=\frac1{r^2}
\sum_{\mathbf x,\mathbf y\bmod r}
g_r(\mathbf x)g_r(\mathbf y)e_r(\mathbf a\cdot\mathbf x)\\
&\qquad\qquad\cdot
\sum_{\mathbf m\bmod r}
e_r(\mathbf m\cdot(\mathbf x-\mathbf y-\mathbf t))\\
&=r\sum_{\mathbf x\bmod r}
g_r(\mathbf x)g_r(\mathbf x-\mathbf t)
e_r(\mathbf a\cdot\mathbf x).
\end{aligned}
\]

由于 \(a_1\) 偶，

\[
e_r(\mathbf a\cdot(\mathbf x+\mathbf e))
=e_r(\mathbf a\cdot\mathbf x).
\]

展开两个 \(g_r\)，将涉及 \(\mathbf x+\mathbf e\) 的项作变量替换，得到（A7）。

### 证明（A8）

对（A5）作 Fourier 逆变换：

\[
K_r(\mathbf m+\mathbf a)\overline{K_r(\mathbf m)}
=
\frac1{r^3}
\sum_{\mathbf t\bmod r}
\mathcal H_r(\mathbf a,\mathbf t)e_r(\mathbf m\cdot\mathbf t).
\]

对 \(B_{\mathbf a}\) 中 \(m_1\) 奇的频率求和。

又有

\[
W_B(\mathbf a,\mathbf t+\mathbf e)
=-W_B(\mathbf a,\mathbf t).
\]

所以两个反周期因子相乘后成为周期函数，完整模域恰好合并为约化模域的两倍。得到（A8）。

这一步无任何估计损失，也不要求 \(r\) 为素数。

---

# 六、低位同余：完整相关和的精确消失条件

**状态：PROVED。**

写

\[
c_1=1,\quad c_2=2,\quad c_3=4.
\]

采用 \(v_2(0)=+\infty\)，并定义截断加权赋值

\[
v(\mathbf t)
=
\min\{v_2(t_1),1+v_2(t_2),2+v_2(t_3),j\}.
\tag{A9}
\]

## 引理 A4：双最小赋值必要条件

若任一 \(t_i\) 为奇数，则

\[
\mathcal H_r(\mathbf a,\mathbf t)=0.
\tag{A10}
\]

若三个 \(t_i\) 均偶，且 \(v=v(\mathbf t)\le j-2\)，则非零相关和要求：

\[
\boxed{
v_2(c_i t_i)=v
\text{ 恰好在两个坐标上成立。}
}
\tag{A11}
\]

证明：

奇平移使相应坐标失去奇性，因此（A7）的两个交集均为空，得到（A10）。

对偶平移，定义

\[
\begin{aligned}
D_{\mathbf t}(\mathbf x)
&=F(\mathbf x-\mathbf t)-F(\mathbf x)\\
&=\sum_{i=1}^3
c_i t_i(-3x_i^2+3t_ix_i-t_i^2).
\end{aligned}
\tag{A12}
\]

因为 \(x_i\) 奇、\(t_i\) 偶，

\[
-3x_i^2+3t_ix_i-t_i^2
\]

始终为奇数。

所以

\[
\frac{D_{\mathbf t}(\mathbf x)}{2^v}
\equiv
\#\{i:v_2(c_it_i)=v\}\pmod2.
\]

另一方面，两个交集分别要求

\[
D_{\mathbf t}(\mathbf x)\equiv0\pmod r
\]

或

\[
D_{\mathbf t}(\mathbf x)\equiv r/2\pmod r.
\]

由于 \(v\le j-2\)，两者均要求

\[
2^{v+1}\mid D_{\mathbf t}(\mathbf x).
\]

最小赋值坐标数必须为偶数，而可能值仅为 \(1,2,3\)，故必须恰好为 \(2\)。证毕。

特别地：

- \(v=1\) 的全部模式消失。
- 三个坐标同时取得最小赋值的模式消失。
- 仅有一个活跃坐标的普通平移模式消失。
- 非零模式必须存在至少两个相互耦合的 Fourier 平移方向。

这里的条件完全来自 \(F=x^3+2y^3+4z^3\) 的二进加权结构。

---

# 七、提升数与完整交集相关上界

**状态：PROVED。**

以下给出两个可独立使用的完整相关和界。

## 引理 A5：曲面交集计数

对于任意 \(j\)、奇 \(w\)、偶平移 \(\mathbf t\)，若

\[
4\le v(\mathbf t)\le j-2,
\]

则

\[
\boxed{
|\mathcal H_r(w;\mathbf a,\mathbf t)|
\ll r^2 2^v.
}
\tag{A13}
\]

隐常数绝对且不依赖 \(w\)。

### 逐行证明

令

\[
n=j-v.
\]

在奇单位上立方映射为双射。因此存在唯一奇数函数

\[
x=X_w(y,z)
=(w^3-2y^3-4z^3)^{1/3}
\]

在 \(\mathbb Z_2\) 中定义，且其模 \(2^k\) 的值只依赖于 \(y,z,w\bmod 2^k\)。

置

\[
G_{\mathbf t}(y,z)
=2^{-v}D_{\mathbf t}(X_w(y,z),y,z).
\]

两个交集的条件化为

\[
G_{\mathbf t}(y,z)\equiv0
\quad\text{或}\quad
2^{n-1}\pmod{2^n}.
\tag{A14}
\]

若不满足（A11），相关和已经为零。否则两个最小赋值坐标中至少有一个属于 \(y,z\)。不妨先设

\[
v_2(2t_2)=v.
\]

因为 \(v\ge4\)，

\[
t_2\equiv0\pmod4.
\]

固定奇数 \(z\)。取同一个模 \(4\) 剩余类中的两个不同奇数 \(y,y'\)，记

\[
k=v_2(y'-y)\ge2.
\]

由奇单位立方根关系，

\[
X_w(y',z)^3-X_w(y,z)^3
=-2(y'^3-y^3).
\]

奇数的立方差与其差具有相同二进赋值，因而

\[
v_2(X_w(y',z)-X_w(y,z))=k+1.
\tag{A15}
\]

再令

\[
A_i=\frac{c_it_i}{2^v}\in\mathbb Z_2.
\]

\(G_{\mathbf t}\) 中第 \(i\) 个坐标的变化量具有精确形式

\[
-3A_i(X_i'-X_i)(X_i'+X_i-t_i).
\tag{A16}
\]

对 \(y\) 坐标，\(A_2\) 奇，且

\[
v_2(y'+y-t_2)=1.
\]

因此该项的赋值恰为 \(k+1\)。

对 \(x\) 坐标，由（A15）以及 \(x+x'-t_1\) 偶，赋值至少为 \(k+2\)。

\(z\) 坐标不变。

于是

\[
v_2(G_{\mathbf t}(y',z)-G_{\mathbf t}(y,z))
=k+1.
\tag{A17}
\]

若两个 \(y,y'\) 满足（A14）中的同一个指定同余，则

\[
y'\equiv y\pmod{2^{n-1}}.
\]

因此对固定 \(z\)，每个模 \(4\) 类至多有两个解模 \(2^n\)，总计至多四个。

若最小赋值坐标选择 \(z\)，同理，此时

\[
v_2(X_w(y,z')-X_w(y,z))=k+2,
\]

反而具有更高赋值，不会破坏（A17）的对应结论。

因此，每个指定右端剩余类在模 \(2^n\) 上有

\[
O(2^n)
\]

个奇数对 \((y,z)\)。

每个模 \(2^n\) 奇数对恰有

\[
2^{2v}
\]

个模 \(r\) 的奇数对提升，而每对唯一确定 \(x\)。

于是两个交集各自的点数均为

\[
O(2^n2^{2v})=O(r2^v).
\]

乘以（A7）的外部因子 \(r/2\)，得到（A13）。

对于 \(v=2,3\)，上面使用的 \(t_i\equiv0\pmod4\) 不一定成立。本轮不把（A13）扩展到这些低赋值退化分支。

## 引理 A6：相关和的高位驻点筛

对非零整数平移 \(\mathbf a\in8\mathbb Z^3\)，令

\[
u=\min_i v_2(a_i),\qquad
\mathbf a=2^u\mathbf a',
\]

其中 \(\mathbf a'\) 本原。

对普通模式 \(v=v(\mathbf t)\le j-2\)，取

\[
k=\max\left(j-v,\left\lceil\frac j2\right\rceil\right),
\qquad
\ell=j-k-u.
\tag{A18}
\]

若 \(\ell\ge3\)，则非零完整相关和必须满足

\[
v_2(a_1')=0,\qquad
v_2(a_2')=1,\qquad
v_2(a_3')=2.
\tag{A19}
\]

并且

\[
\boxed{
|\mathcal H_r(w;\mathbf a,\mathbf t)|
\ll r^3\,2^{-2\ell}.
}
\tag{A20}
\]

证明：

先固定 \(y,z\bmod2^k\)，再写高位提升

\[
y'=y+2^k p,\qquad
z'=z+2^k q,
\]

其中

\[
p,q\bmod2^{j-k}.
\]

由于 \(k\ge j-v\)，两种交集条件在这些高位提升中保持不变。

由于 \(2k\ge j\)，立方展开的二阶及更高项模 \(r\) 消失。隐函数关系给出

\[
x'-x\equiv
-2^k
\left(
2\frac{y^2}{x^2}p+
4\frac{z^2}{x^2}q
\right)\pmod r.
\]

所以高位相位为线性相位：

\[
2^k
\left[
\left(a_2-2a_1\frac{y^2}{x^2}\right)p+
\left(a_3-4a_1\frac{z^2}{x^2}\right)q
\right].
\]

完整 \(p,q\) 求和消失，除非

\[
\begin{cases}
a_2'\equiv2a_1'(y/x)^2\pmod{2^\ell},\\
a_3'\equiv4a_1'(z/x)^2\pmod{2^\ell}.
\end{cases}
\tag{A21}
\]

因为 \(\mathbf a'\) 本原且比值均奇，\(\ell\ge3\) 时（A21）强制（A19）。

此外，每个奇单位平方同余的根数绝对有界。考虑系数 \(2,4\) 带来的固定提升倍数后，（A21）至多允许 \(O(1)\) 个比值对模 \(2^\ell\)。

由精确双射

\[
(y,z)\longleftrightarrow(y/x,z/x)
\]

可知，模 \(2^k\) 的基点数至多为

\[
O(2^{2(k-\ell)}).
\]

每个合法基点恰有

\[
2^{2(j-k)}
\]

个高位提升。故驻点贡献总数至多为

\[
O(2^{2(k-\ell)}2^{2(j-k)})
=O(r^2 2^{-2\ell}).
\]

乘以（A7）的因子 \(r/2\)，得到（A20）。

特别地，当 \(v\ge\lceil j/2\rceil\) 时，可以统一写为

\[
\boxed{
\frac{|\mathcal H_r(w;\mathbf a,\mathbf t)|}{r^3}
\ll \min\{1,r^{-1}2^{2u}\}.
}
\tag{A22}
\]

当 \(\ell\le2\) 时，（A22）由平凡完整和界补足，隐常数仅增加固定倍数。

这是本轮真正建立的 D3 专属跨切片完整相关上界。

---

# 八、无条件消除高赋值非对角分支

**状态：PROVED。**

定义高赋值普通模式为

\[
\mathscr T_{\rm high}^{\rm ord}
=
\left\{
\mathbf t\in\mathscr T_r:
\frac{3j}{4}\le v(\mathbf t)\le j-2
\right\}.
\]

只需考虑满足（A10）、（A11）的模式。

## 定理 A7：高赋值普通模式的总相关预算

对所有奇 \(w\)、所有允许盒 \(B\)，一致地有

\[
\boxed{
\begin{aligned}
\frac2{r^3}
\sum_{\substack{\mathbf b\ne0\\|b_i|<L}}
\rho_L(\mathbf b)
\sum_{\mathbf t\in\mathscr T_{\rm high}^{\rm ord}}
\bigl|
W_B(8\mathbf b,\mathbf t)
\mathcal H_r(8\mathbf b,\mathbf t)
\bigr|
\ll_\varepsilon r^{77/40+\varepsilon}.
\end{aligned}
}
\tag{A23}
\]

这已经低于所需的 \(r^{389/200+\varepsilon}\)。

### 证明

首先处理非本原平移的提升数。

令 \(\mathbf a=8\mathbf b\)，其公共二进赋值为 \(u\ge3\)。

在 \(\|\mathbf a\|_\infty\ll L\) 中，赋值恰为 \(u\) 的非零向量数至多

\[
O(L^3 2^{-3u}).
\tag{A24}
\]

由（A22），对固定高赋值 \(\mathbf t\)，

\[
\begin{aligned}
\sum_{\mathbf a\ne0}
\frac{|\mathcal H_r(\mathbf a,\mathbf t)|}{r^3}
&\ll
\sum_{u\ge3}
L^3 2^{-3u}r^{-1}2^{2u}\\
&\ll\frac{L^3}{r}.
\end{aligned}
\tag{A25}
\]

接着估计不完全盒的 Fourier 权。

由于 \(B_{\mathbf a}\) 为轴平行盒，\(W_B\) 分解为三个区间 Fourier 和的乘积；第一坐标使用步长为 \(2\) 的奇数等差数列。

任意长度 \(O(R)\) 的区间在模 \(Q\) 上满足初等几何级数估计

\[
\left|\sum_{x\in I}e_Q(tx)\right|
\ll
\begin{cases}
R,&t=0,\\
\min(R,Q/\|t\|_Q),&t\ne0.
\end{cases}
\]

因此

\[
\sum_{t\ne0\bmod Q}
\left|\sum_{x\in I}e_Q(tx)\right|
\ll Q\log(2Q).
\tag{A26}
\]

对于固定加权赋值 \(v\)，三个 \(t_i\) 均为 \(2^{v-2}\) 的倍数。相应有效模数至多

\[
Q_v=2^{j-v+2}.
\]

由于（A11）要求两个坐标取得最小赋值，在约化 Fourier 域内至少有两个非零坐标。

于是

\[
\sum_{\substack{\mathbf t:v(\mathbf t)=v\\
\mathcal H_r\ne0}}
\sup_{\mathbf a}|W_B(\mathbf a,\mathbf t)|
\ll
Q_v^2(R+Q_v)\log^3(2r).
\tag{A27}
\]

当 \(v\ge3j/4\) 时，

\[
Q_v\ll r^{1/4}\ll R.
\]

故（A27）至多为

\[
\ll r^{1/2}R\log^3(2r).
\]

将其代入（A25），再按 \(v\) 求和：

\[
\begin{aligned}
\text{（A23）左端}
&\ll_\varepsilon
\frac{L^3}{r}r^{1/2}Rr^\varepsilon\\
&=r^{9/5-1+1/2+5/8+\varepsilon}\\
&=\boxed{r^{77/40+\varepsilon}}.
\end{aligned}
\]

证毕。

精确指数余量为

\[
\frac{389}{200}-\frac{77}{40}
=\frac1{50}.
\]

也就是说，高赋值普通模式即使逐项取绝对值，仍然可以合法支付；这里并没有对原始一维频率切片逐个取绝对值。

---

# 九、最高位退化模式：按较小导子吸收

**状态：PROVED_REDUCTION，不能单独记为无条件 D。**

定义

\[
\mathscr T_{\rm exc}
=\{\mathbf t\in\mathscr T_r:v(\mathbf t)\ge j-1\}.
\]

在约化 Fourier 域内，这恰好是

\[
t_1=0,\qquad
2^{j-2}\mid t_2,\qquad
2^{j-3}\mid t_3.
\]

对充分大的 \(j\)，共有 \(32\) 个模式。

## 引理 A8：最高位退化相关恒等式

对任意 \(\mathbf t\in\mathscr T_{\rm exc}\)，存在与 \(\mathbf x,w\) 无关的符号 \(\sigma_{\mathbf t}\in\{\pm1\}\)，使

\[
\boxed{
\mathcal H_r(w;\mathbf a,\mathbf t)
=\sigma_{\mathbf t}\frac{r^2}{2}
K_r^{\rm raw}(w;\mathbf a).
}
\tag{A28}
\]

证明：

由（A12），每个坐标的差值均为 \(2^{j-1}\) 的倍数。

当赋值恰为 \(j-1\) 时，相应坐标的贡献模 \(r\) 恒等于 \(r/2\)；当赋值至少为 \(j\) 时贡献为零。

所以

\[
D_{\mathbf t}(\mathbf x)\pmod r
\]

与 \(\mathbf x\) 无关，恒为 \(0\) 或 \(r/2\)。

于是（A7）的两个交集恰好一个等于整个 \(\Omega_r(w)\)，另一个为空。得到（A28）。

## 引理 A9：非本原相关平移的精确导子公式

对

\[
\mathbf a=2^u\mathbf a',\qquad
s=r/2^u,
\]

其中 \(\mathbf a'\) 本原且 \(s\ge2\)，有

\[
\boxed{
K_r^{\rm raw}(w;\mathbf a)
=2^uK_s(w;\mathbf a').
}
\tag{A29}
\]

因为每个模 \(s\) 的合法奇数三元组恰有

\[
(r/s)^2=2^{2u}
\]

个模 \(r\) 提升，而相位在这些提升中恒定。归一化因子从 \(s^{-1}\) 变为 \(r^{-1}\)，故净因子为 \(2^u\)。

本轮差分选择 \(\mathbf a=8\mathbf b\)，所以所有非零相关平移均具有 \(u\ge3\)。因此（A29）只涉及严格较小的导子。

### 为什么固定差分步长 \(8\)？

最高位模式在第二、第三坐标的周期分别至多为 \(4,8\)。

当 \(\mathbf a\in8\mathbb Z^3\) 时，在区间交集 \(B_{\mathbf a}\) 中删掉的边界段长度都是这些周期的倍数。

所以：

- 当 \(t_i\ne0\) 时，对应的区间 Fourier 权在交集非空的范围内保持常数；
- 当 \(t_i=0\) 时，对应的权为随 \(|a_i|\) 单调不增的交集长度；
- 第一坐标奇数计数也随 \(|a_1|\) 单调不增。

结合三角差分权 \(\rho_L\)，全部最高位模式的权可以分解为常数复因子乘以三个非负单调权，再分解为中心区间指标函数的正叠加。

这里不需要控制较小导子上的附加线性扭曲指数和。

## 导子归纳预算

假设所有严格较小的导子 \(s<r\) 已经具有

\[
\left|\sum_{\mathbf m\in B_s}K_s(w;\mathbf m)\right|
\le A_\varepsilon s^{1+\eta+\varepsilon}
\]

对所有

\[
B_s\subset[-s^{5/8},s^{5/8}]^3
\]

成立。

对充分大的 \(r\)，所有当前相关平移均满足

\[
\frac{8L}{2^u}
\le (r/2^u)^{5/8},
\qquad u\ge3.
\]

因此较小导子上的归纳假设可以消费。

由（A28）、（A29）与上述分部求和，

\[
\begin{aligned}
\mathfrak C_{\rm exc}
&\ll_\varepsilon
\frac{R^3}{r}
A_\varepsilon
\sum_{u\ge3}
2^u(r/2^u)^{1+\eta+\varepsilon}\\
&\ll_{\eta,\varepsilon}
A_\varepsilon R^3r^{\eta+\varepsilon}.
\end{aligned}
\tag{A30}
\]

取 \(\eta=1/100\)，相关和指数为

\[
\frac{15}{8}+\frac1{100}
=\frac{377}{200}.
\]

乘回外部色散因子后，指数为

\[
\frac{377}{200}+\frac3{40}
=\frac{49}{25}.
\]

平方层面的目标指数是 \(101/50\)，所以有

\[
\frac{101}{50}-\frac{49}{25}
=\frac3{50}
\]

的严格余量。

**这里没有循环论证。** 最高位模式只调用 \(s\le r/8\) 的严格较小导子；只要最后的普通非对角叶能够对每个导子统一成立，整个归纳就能启动并闭合。

---

# 十、径向与其他退化分支

## 10.1 整数精确径向

**状态：PROVED。**

考虑

\[
\mathbf m\times\mathbf a=0,\qquad \mathbf a\ne0.
\]

此时 \(\mathbf m\) 与 \(\mathbf a\) 同属某个本原整数方向 \(\mathbf p\)，即

\[
\mathbf m=k\mathbf p,\qquad
\mathbf a=l\mathbf p.
\]

按 \(s=\|\mathbf p\|_\infty\) 分层。

方向数为 \(O(s^2)\)，合法 \(k,l\) 的数量分别为

\[
O(R/s),\qquad O(L/s).
\]

于是全部精确径向相关对数为

\[
\begin{aligned}
&\#\{(\mathbf m,\mathbf a):
\|\mathbf m\|_\infty\ll R,\
0<\|\mathbf a\|_\infty\ll L,\
\mathbf m\times\mathbf a=0\}\\
&\qquad\ll
\sum_{s\ll L}s^2\frac Rs\frac Ls\\
&\qquad\ll RL^2.
\end{aligned}
\]

由 \(K_r\) 的点态界，径向相关贡献满足

\[
\boxed{
|\mathfrak C_{\rm rad}|
\ll RL^2=r^{73/40}.
}
\tag{A31}
\]

距离相关预算还有

\[
\frac{389}{200}-\frac{73}{40}
=\frac3{25}.
\]

所以相位的一次齐次性导致的**整数精确径向退化可以支付**。

## 10.2 模意义近径向

**状态：NOT_PROVED。**

不能将

\[
\mathbf m\times\mathbf a\equiv0\pmod{2^k}
\]

直接等同于整数精确径向。

因为 \(m_1\) 奇，对固定 \(\mathbf m,a_1\)，后两个坐标满足

\[
a_2\equiv a_1m_2m_1^{-1}\pmod{2^k},
\]

\[
a_3\equiv a_1m_3m_1^{-1}\pmod{2^k}.
\]

初等计数仅给出

\[
\ll R^3L(1+L/2^k)^2
\]

个候选对。

即使 \(2^k>L\)，剩余的 \(R^3L\) 仍然具有指数

\[
\frac{15}{8}+\frac35=\frac{99}{40},
\]

超过相关预算。

故本轮不声称模意义近径向分支已经清除。它仍保留在最终低赋值相关叶中。

## 10.3 退化状态总表

| 分支 | 状态 |
|---|---|
| 非本原原始频率 | 精确中心化分离 |
| 差分零平移 | 已支付 |
| 奇坐标 Fourier 平移 | 恒等消失 |
| 唯一最小加权赋值 | 恒等消失 |
| 三重最小加权赋值 | 恒等消失 |
| \(v\ge3j/4,\ v\le j-2\) | 已无条件支付 |
| \(v\ge j-1\) | 较小导子归纳吸收 |
| 整数精确径向 | 已无条件支付 |
| 模意义近径向 | 保留 |
| \(2\le v<3j/4\) 的双最小模式 | 保留 |

---

# 十一、最少剩余叶：低赋值双最小色散命题

以下为本轮最终压缩后的唯一未证输入。

定义

\[
\mathscr T_{\rm low}
=
\left\{
\mathbf t\in\mathscr T_r:
\begin{array}{l}
t_1,t_2,t_3\text{ 均偶},\\
2\le v(\mathbf t)<3j/4,\\
\#\{i:v_2(c_it_i)=v(\mathbf t)\}=2
\end{array}
\right\}.
\]

定义带符号低赋值相关和

\[
\boxed{
\begin{aligned}
\mathfrak C_{\rm low}(r,w,B)
=
\frac2{r^3}\operatorname{Re}
\sum_{\substack{\mathbf b\ne0\\|b_i|<L}}
\rho_L(\mathbf b)
\sum_{\mathbf t\in\mathscr T_{\rm low}}
W_B(8\mathbf b,\mathbf t)
\mathcal H_r(w;8\mathbf b,\mathbf t).
\end{aligned}
}
\tag{A32}
\]

其中所有权及相关和均具有本轮给出的显式定义，没有隐藏稀疏集或额外未知参数。

### Hypothesis D3-LV

**状态：NOT_PROVED。**

完整量词：

对于任意 \(\varepsilon>0\)，存在常数 \(C_\varepsilon>0\)，使得对于任意整数 \(j\ge2\)、任意奇整数 \(w\)、任意轴平行整数盒

\[
B\subset[-2^{5j/8},2^{5j/8}]^3,
\]

均有

\[
\boxed{
\mathfrak C_{\rm low}(2^j,w,B)
\le C_\varepsilon 2^{j(389/200+\varepsilon)}.
}
\tag{D3-LV}
\]

这里只需要带符号的一侧上界，不需要证明每个 \(\mathcal H_r\) 或每个 Fourier 模式的绝对值都很小。

如希望显式剔除整数径向贡献，可以定义

\[
\mathfrak C_{\rm low}^{\,\circ}
=\mathfrak C_{\rm low}-\mathfrak C_{\rm rad}.
\]

由（A31），两种叶命题在目标尺度上等价。这里是相关预算中的减法，并不意味着整数径向子集与 Fourier 低赋值子集逐点对应。

## 条件返回定理 A10

**状态：PROVED_CONDITIONAL。**

假设 D3-LV 成立，则

\[
\mathcal D_{1/100}\text{ 成立}.
\]

证明：

由（A4）、（A8）及各分支估计，在导子归纳中得到

\[
\begin{aligned}
|S_B|^2
\ll_\varepsilon&
\underbrace{r^{39/20}}_{\text{对角}}\\
&+\underbrace{r^{2+\varepsilon}}_{\text{高赋值普通模式}}\\
&+\underbrace{A_\varepsilon
r^{49/25+\varepsilon}}_{\text{最高位退化}}\\
&+\underbrace{r^{101/50+\varepsilon}}_{\text{D3-LV}}.
\end{aligned}
\tag{A33}
\]

由于前三项的指数均严格小于 \(101/50\)，可以选择足够大的统一归纳常数 \(A_\varepsilon\)，使

\[
|S_B|\le A_\varepsilon r^{101/100+\varepsilon}.
\]

有限个小导子并入该常数，归纳从小导子启动。

最后减去冻结的小盒贡献

\[
O_\varepsilon(r^{1+\varepsilon})
\]

以及有理平方类贡献

\[
O(r^{15/16}),
\]

便得到

\[
\left|
\sum_{\substack{\mathbf m\in B\setminus\mathcal E\\
\|\mathbf m\|_\infty>r^{27/80}}}
K_r(w;\mathbf m)
\right|
\ll_\varepsilon r^{101/100+\varepsilon}.
\]

证毕。

通过冻结全局返回接口，得到条件性目标

\[
E_{4,X^3}(A)\ll_\varepsilon M^\varepsilon N^{5.99}.
\]

固定仿射三次子类 \(b^2=3ac\) 的返回仍使用已冻结的恒等式

\[
(3ax+b)^3
=27a^2(P(x)-e)+b^3.
\]

本轮没有将作用域扩大至一般三次多项式。

**相关和平方层面的指数账本**

所有分支乘回外部色散因子 \(r^{3/40}\) 后的指数

| 分支 | 指数 |
|---|---:|
| 整数径向 | 19/10 |
| 零平移对角 | 39/20 |
| 最高位退化（归纳） | 49/25 |
| 高赋值普通模式 | 2 |
| 低赋值剩余叶（条件） | 101/50 |

横轴从 1.80 至目标指数 2.02；忽略任意小的 \(\varepsilon\) 损失。

---

# 十二、实际执行源码与 stdout

实际使用 Python、NumPy 对 \(r=64,w=13\) 进行完整离散 Fourier 检验。

检验内容：

1. 完整相关和公式（A7）。
2. 最高位模式符号恒等式（A28）。
3. 约化 Fourier 补全公式（A8）。
4. 双最小赋值必要条件的消失样例。
5. 全部关键有理指数。

实际执行源码如下。

```python
import numpy as np
from fractions import Fraction as F

r = 64
j = 6
w = 13

odd = np.arange(1, r, 2)
Y, Z = np.meshgrid(odd, odd, indexing='ij')
root = {int(x**3 % r): int(x) for x in odd}

X = np.vectorize(root.__getitem__)(
    (w**3 - 2*Y**3 - 4*Z**3) % r
)

P = np.zeros((r, r, r))
P[X, Y, Z] = 1

K0 = np.fft.ifftn(P) * r**2
K = K0.copy()
K[::2, :, :] = 0

v = lambda n: j if n % r == 0 else (
    (n % r) & -(n % r)
).bit_length() - 1

ix = np.arange(r)
B = (ix >= 1) & (ix <= 13)
G = K * np.einsum('i,j,k->ijk', B, B, B)
T0 = np.fft.ifftn(P) * r**2

maxerr = 0.
maxhigh = 0.
maxcompletion = 0.
vanish = 0

for a in [(8, 0, 0), (0, 8, 0), (8, 8, 8)]:
    C = K * np.conj(
        np.roll(K, a, axis=(0, 1, 2))
    )
    C = np.roll(
        C, tuple(-z for z in a), axis=(0, 1, 2)
    )
    Ch = np.fft.fftn(C)

    phase = np.exp(
        2j*np.pi*(a[0]*X+a[1]*Y+a[2]*Z)/r
    )

    for t in [
        (0,0,0), (0,16,0), (0,0,8),
        (0,16,8), (2,0,0), (4,2,0),
        (8,4,2), (16,8,0), (0,4,2),
        (0,2,0), (1,2,4)
    ]:
        x = (X-t[0]) % r
        y = (Y-t[1]) % r
        z = (Z-t[2]) % r

        direct = (r/2)*np.sum(
            phase*(
                P[x,y,z]-P[(x+r//2)%r,y,z]
            )
        )

        maxerr = max(maxerr, abs(Ch[t]-direct))

        V = min(
            v(t[0]), 1+v(t[1]), 2+v(t[2]), j
        )

        if V >= j-1:
            sign = (-1)**sum(
                k == j-1 for k in (
                    v(t[0]), 1+v(t[1]), 2+v(t[2])
                )
            )
            maxhigh = max(
                maxhigh,
                abs(Ch[t]-sign*Ch[0,0,0])
            )

        if any(k % 2 for k in t) or (
            V < j-1 and sum(
                k == V for k in (
                    v(t[0]), 1+v(t[1]), 2+v(t[2])
                )
            ) != 2
        ):
            assert abs(Ch[t]) < 1e-8
            vanish += 1

    mask = np.einsum(
        'i,j,k->ijk', B, B, B
    ) * np.roll(
        np.einsum('i,j,k->ijk', B, B, B),
        tuple(-z for z in a),
        axis=(0,1,2)
    )

    mask[::2,:,:] = 0

    W = np.fft.ifftn(mask)*r**3

    maxcompletion = max(
        maxcompletion,
        abs(
            np.sum(mask*C)
            - 2/r**3*np.sum(W[:r//2]*Ch[:r//2])
        )
    )

print('r=64, w=13, three shifts:')
print('max correlation identity error:',
      format(maxerr,'.3e'))
print('max high-mode sign error:',
      format(maxhigh,'.3e'))
print('max reduced Fourier completion error:',
      format(maxcompletion,'.3e'))
print('vanishing checks:', vanish)

R = F(5,8)
L = F(3,5)
eta = F(1,100)
outer = 3*R-3*L

print(
    'outer, diagonal after outer, high-v residual, '
    'leaf, exceptional after outer:',
    outer,
    3*R+outer,
    3*L-1+R+2*(1-F(3,4)),
    2+2*eta-outer,
    3*R+eta+outer
)
```

实际 stdout：

```text
r=64, w=13, three shifts:
max correlation identity error: 1.884e-11
max high-mode sign error: 0.000e+00
max reduced Fourier completion error: 2.842e-14
vanishing checks: 12
outer, diagonal after outer, high-v residual, leaf, exceptional after outer: 3/40 39/20 77/40 389/200 49/25
```

数值检验仅确认上述有限模数样例及归一化因子没有出现明显错误。FFT 浮点误差不是精确整数证明，更不能用来推断 D3-LV 的渐近成立性。

---

# 十三、本轮无法闭合的精确原因

本轮已经把最高位模式、完整相关和的低位消失、部分驻点提升、普通高赋值模式、整数径向退化分别进行了处理。

但是，对低赋值模式

\[
2\le v(\mathbf t)<3j/4,
\]

高位驻点筛只能使用

\[
\ell=j-\max(j-v,\lceil j/2\rceil)-u.
\]

特别是当 \(v\le j/2\) 时，

\[
\ell=v-u.
\]

如果 \(v=O(1)\)，即使相关平移具有最小允许赋值 \(u=3\)，也不会产生任何随 \(r\) 增长的驻点筛节省。

更具体地说：

- （A11）是必要消失条件，但对于固定小赋值层只减少常数比例的候选 Fourier 模式。
- （A13）在低赋值层即使适用，也仅给出完整相关和大小 \(O(r^2 2^v)\)，不足以通过 Fourier 权的直接 \(L^1\) 求和返回目标。
- 横向 Hessian 非退化并不能自动产生所需的低赋值不完全相关抵消。
- 模意义近径向仍可能与低赋值 Fourier 模式耦合。

因此，不能将 D3-LV 标记为已证，也不能把高赋值模式的 \(r^{77/40+\varepsilon}\) 界推广到全部普通模式。

下一步真正需要的新机制，是直接在（A32）中同时利用：

\[
\rho_L(\mathbf b),\quad
W_B(8\mathbf b,\mathbf t),\quad
\mathcal H_r(w;8\mathbf b,\mathbf t)
\]

之间的带符号耦合，而不是再次对这些因子分别作点态绝对值估计。

# 十四、最终可消费登记

```yaml
batch: CMR-EXP-FINAL-TARGETED-R1-20261201
window: A
status: PARTIAL_CONSUMABLE

scope:
  - pure_cubic
  - fixed_affine_cubic_b2_eq_3ac

proved:
  - A1_primitive_odd_coordinate_projection
  - A2_three_dimensional_dispersion
  - A3_exact_reduced_Fourier_completion
  - A4_double_minimal_valuation_filter
  - A5_surface_intersection_lifting_bound
  - A6_complete_correlation_stationary_filter
  - A7_high_valuation_aggregate_bound
  - A8_exceptional_mode_identity
  - A9_exact_conductor_descent
  - integer_radial_pair_bound

conditional:
  - A10_D3_LV_implies_D_1_100

parameters:
  frequency_radius_exponent: 5/8
  differencing_length_exponent: 3/5
  differencing_step: 8
  dispersion_outer_exponent: 3/40
  high_valuation_cutoff: 3/4
  high_valuation_correlation_exponent: 77/40
  remaining_correlation_budget: 389/200

remaining_leaf_count: 1
remaining_leaf: D3-LV

remaining_obstructions:
  - low_valuation_signed_cross_correlation
  - modular_near_radial_degeneracy
  - v_eq_2_or_3_low_bit_degeneracy

target_exponent_gain: 0
conditional_target_exponent_gain: 1/100

D_1_100_proved: false
E4_5_99_proved: false

source_blob_sha_verified: true
Lean_kernel_recompiled: false
numerical_identity_checks_executed: true

expert_document_text_read: true
expert_document_inline_equations_complete: false

repository_modified: false
drive_modified: false
other_windows_read: false
```

本轮能够安全交付的是一套经过逐行推导的二进三维色散工具，以及高赋值完整相关分支的无条件总量估计。最终全局指数收益仍为零。D3-LV 是一个更精确、带符号、剔除了若干退化分支的剩余解析命题，但尚未证明其解决难度显著低于原始 \(\mathcal D_{1/100}\)，因此不将这次结构归约冒记为全局突破。

END TARGETED-R1 WINDOW A
