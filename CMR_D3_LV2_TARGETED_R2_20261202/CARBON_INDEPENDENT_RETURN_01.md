# CARBON-INDEPENDENT-RETURN-01 — 二维横向十字差分、光滑对偶归约与全局正收益定量障碍证明

- **任务批次**：`CMR-CARBON-INDEPENDENT-RETURN-01`
- **权威基线**：`Revision 11`（`CubicMomentResearch_Atlas_CP01_20261202.zip`、`EXP_GEN3_FINAL_03_Expert3_CHECKPOINT_01.md`、`AUDIT_EXP_GEN3_FINAL_03_CP01.md`、`EXP_GEN3_FINAL_01_Expert3_D3_BFC.md`）
- **专家角色**：Carbon（独立数学证明攻坚，不执行项目管理、历史全量审计或 Lean 形式化）
- **裁决类别**：**Outcome C — SUBSTANTIAL_CONSUMABLE_ADVANCE_WITH_BARRIER_CLOSURE**
- **审计状态**：`AWAITING_INDEPENDENT_AUDIT`
- **实际全局指数收益**：`target_exponent_gain = 0`
- **条件全局指数收益**：在剩余高导子叶 `SFR-HIGH-CARBON`（$\sigma = 2/75$）下为 `1/100`；在任一固定 $\sigma < 1/6$ 下为 $\delta_{\rm net} = \frac{1}{84} - \frac{\sigma}{14} > 0$。

---

## 0. 核心结论概览

针对纯立方临界八阶矩问题（$A \subset [1,M]\cap\mathbb Z,\ |A|=N,\ M\asymp N^2$）及其认证全局返回接口 $F(x,y,z)=x^3+2y^3+4z^3$，本集中研究单元摆脱单坐标切片局限与硬盒折角伪影，完成两项实质性无条件推进，并严格证明阻碍直接突破全局正收益（$\theta < 1/2$ 或 $\sigma < 1/6$）的两条硬性数学障碍：

1. **多变量显式二进曲率推进（定理 C-2D-1 至 C-2D-3）**：
   - 建立固定 $m_1$ 后二元驻点相位的精确局部常振幅分解与**二维十字交叉差分（2D Gowers Box Differencing）曲率刚性定理**。证明归一化混合二阶差分 $G_{a,b}^{\rm cross}(x,y) = (ab)^{-1}\Delta^{(1)}_a\Delta^{(2)}_b f_{\boldsymbol\sigma}(x,y)$ 的四阶混合主部满足精确因式分解恒等式，其 $2\times 2$ 二进 Hessian 行列式在全部有效二进单位域上恒具精确赋值 $v_2 = 115$（归一化矩阵行列式赋值恒为 $3$），完全独立于步长 $(a,b)$ 及其二进赋值，不存在折叠奇点曲线。
   - 证明对一切 $1 \le L \le r^{2/3}$（突破旧单坐标上限 $r^{4/9}$，覆盖顶导子尺度 $L \asymp r^{5/8}$），二维不完全和满足
     $$\left|\sum_{m_2\in I_2}\sum_{m_3\in I_3} K_r(w; m_1, m_2, m_3)\right| \ll_\varepsilon r^{1/10+\varepsilon} L^{8/5},$$
     且结合零次二维非退化完整和给出全尺度上界 $\ll (r + L^2/r)(\log(2r))^2$。
   - 在原始 Fejér 权与一致奇乘子量词下，证明对一切 $H \le r \le H^3$（$r\mid Q$）有
     $$\frac{|T_r(w)|}{r} \ll_\varepsilon r^\varepsilon \min\!\left(\frac{r^{17/10}}{H^{13/5}},\ \frac{r}{H}\right).$$
     由此阶段目标（预算 $2/75$）的已支付低导子截止从 Revision 10/11 基线 $r_1 = 2^{\lfloor (2878/1875)\log_2 H\rfloor}$ 无条件推进至
     $$r_2 = 2^{\lfloor (394/255)\log_2 H\rfloor} \qquad \left(a_2 - a_1 = \frac{394}{255} - \frac{2878}{1875} = \frac{108}{10625} > 0\right);$$
     若以任意全局正收益阈值 $\sigma < 1/6$ 衡量，低导子无条件支付范围达 $r \le H^{83/51-\eta}$（$\frac{83}{51} \approx 1.62745$）；在顶导子 $r = Q \asymp H^{8/3}$ 处将 $|T_Q(w)|/Q$ 无条件压至 $O(H^{5/3}(\log H)^2)$（对应三维盒 $|S_B| \ll r^{13/8}(\log r)^2$）。

2. **光滑包络对偶消尾与关键定量障碍证明（定理 C-DUAL-1 及障碍定理 I–III）**：
   - **光滑包络消尾定理（C-DUAL-1）**：构造物理空间严格非负的离散光滑卷积平方包络替代折角 Fejér 核，证明在 $L_* \asymp R = r^{5/8}$ 色散框架下，全部远物理模式（$\max_i |t_i|_{r/2^{\delta_{i,1}}} > r^{3/8+\varepsilon}$）、中间物理尺度缺口、$v(\mathbf t) > \frac{3}{8}j + \varepsilon j$ 普通模式及 31 个非零最高位退化模式的总贡献超多项式衰减至 $O_{A,\varepsilon}(r^{-A})$。
   - **障碍定理 I（D3 全尺度色散的物理正定障碍）**：消除折角傅里叶伪影后，剩余近物理低赋值带符号和在扣除 $O(r^{15/8})$ 零平移与零模式后，精确恒等于非负物理短盒互异解对加权和 $\frac{1}{r^2}\sum_{\mathbf x \neq \mathbf y \in \Omega_r(w)} \prod_{i=1}^3 G_i^{\rm smooth}(x_i,y_i)$，在 $|x_i|, |y_i| \le H$ 主瓣上逐项严格非负，不存在跨模式 $\mathbf t$ 的符号相消；将其压至 $r^{17/8-\eta}$ 与直接证明模 $r$ 短盒点计数 $N_r(w^3; H) \ll H^{1/2-\eta'}$ 严格同构。
   - **障碍定理 II（多维 Weyl–van der Corput $2^k$ 凸性极限与一阶二维折叠奇点）**：证明任意 $k \ge 1$ 次逐移位取模的 Cauchy–Schwarz 差分格式在顶导子 $R = r^{5/8}$ 处即使内层达到完美三维平方根抵消 $O(R^{3/2})$，其理论下限仍为 $r^{\frac{15}{8}(1 - 2^{-k-1})} \ge r^{45/32} > r^{17/16}$，不可能跨越 $\sigma < 1/6$ 阈值；同时证明一阶二维向量差分的三次主部判别式在 $\mathbb Q_2$ 中分裂，在正比例 $\asymp D^2$ 的平移方向上产生二进 Airy 折叠奇点曲线。
   - **障碍定理 III（$\mathbb Z[\sqrt[3]{2}]$ 切片基准与连续统伪反例饱和）**：由纯三次域 $\mathbb Q(\sqrt[3]{2})$ 唯一分解给出直接无条件整数点界 $R_F(t; H) \ll_\varepsilon H^{1+\varepsilon}$，并证明保留稀疏纤维 $U \subset [1,M]$（$|U|\le N$）的切片界 $|U| M^\varepsilon \ll N^{1+\varepsilon}$ 在连续统 Sidon 伪反例上精确饱和于临界阈值 $\theta = 1/2$。

依任务书停损与交付准则，上述障碍明确刻画了当前技术路线不可突破的定量边界；本报告不将局部导子推进或消尾归约误计为全局八阶矩正收益，完整归档后即行结束。

---

## 1. 冻结定义与二维驻点精确分解

保持权威基线定义：令 $F(\mathbf x) = x_1^3 + 2x_2^3 + 4x_3^3$，$H = M \asymp N^2$，$Q = 2^{\lfloor (8/3)\log_2 H\rfloor}$，$J = \lfloor Q/(4H)\rfloor$。对二次幂 $r = 2^j \ge 2$ 及奇数 $w$，记 $e_r(u) = \exp(2\pi i u/r)$，
$$\Omega_r(w) = \{\mathbf x \bmod r : x_1, x_2, x_3 \text{ 均奇},\ F(\mathbf x) \equiv w^3 \pmod r\}.$$
对本原频率 $\mathbf m = (m_1, m_2, m_3) \in \mathbb Z^3$（至少一个奇坐标），定义 $K_r(w; \mathbf m) = r^{-1}\sum_{\mathbf x \in \Omega_r(w)} e_r(\mathbf m \cdot \mathbf x)$，非本原频率置 $K_r(w; \mathbf m) = 0$。记 Fejér 权与单导子和为
$$\omega_r(m) = \left(1 - \frac{Q|m|}{r J}\right)_+, \qquad T_r(w) = \sum_{\mathbf m \in \mathbb Z^3} K_r(w; \mathbf m) \prod_{i=1}^3 \omega_r(m_i).$$
由既有引理 A1（半周期平移 $x_2 \mapsto x_2 + r/2$ 或 $x_3 \mapsto x_3 + r/2$ 反号），对一切 $j \ge 2$，若 $K_r(w; \mathbf m) \neq 0$，则必有 $2 \nmid m_1$。

### 引理 C-2D-0（二维横向驻点分支的局部常振幅与二进解析展开）

设 $j \ge 40$，$r = 2^j$，$w$ 与 $m_1$ 为奇整数。
1. 若 $v_2(m_2) \neq 1$ 或 $v_2(m_3) \neq 2$，或 $\frac{m_2}{2m_1} \not\equiv 1 \pmod 8$，或 $\frac{m_3}{4m_1} \not\equiv 1 \pmod 8$，则 $K_r(w; m_1, m_2, m_3) = 0$。
2. 固定模 $(2^{15}, 2^{16})$ 有效剩余类 $(m_{2,0}, m_{3,0}) = (2\widetilde{m}_{2,0}, 4\widetilde{m}_{3,0})$，其中 $\widetilde{m}_{2,0} \equiv \widetilde{m}_{3,0} \equiv m_1 \pmod 8$。令
   $$s_0 := \frac{\widetilde{m}_{2,0}}{m_1} \in 1 + 8\mathbb Z_2, \qquad t_0 := \frac{\widetilde{m}_{3,0}}{m_1} \in 1 + 8\mathbb Z_2, \qquad \lambda := \frac{2^{14}}{m_1} \in 2^{14}\mathbb Z_2^\times.$$
   则存在仅依赖于 $(j \bmod 2,\ w \bmod 128,\ m_1 \bmod 2^{14},\ \widetilde{m}_{2,0} \bmod 2^{14},\ \widetilde{m}_{3,0} \bmod 2^{14},\ \boldsymbol\sigma)$ 的四个复常数 $A_{\boldsymbol\sigma}$（$\boldsymbol\sigma = (\sigma_2, \sigma_3) \in \{\pm 1\}^2$），满足 $|A_{\boldsymbol\sigma}| \le 64$，使得对一切 $(x, y) \in \mathbb Z^2$，在 $m_2 = 2(\widetilde{m}_{2,0} + 2^{14} x)$、$m_3 = 4(\widetilde{m}_{3,0} + 2^{14} y)$ 上精确成立：
   $$K_r(w; m_1, m_2, m_3) = \sum_{\boldsymbol\sigma \in \{\pm 1\}^2} A_{\boldsymbol\sigma} \, e_r\bigl(f_{\boldsymbol\sigma}(x, y)\bigr), \tag{1}$$
   其中二进解析相位定义为（分数幂取主分支 $z^\alpha = \sum_{k\ge 0}\binom{\alpha}{k}(z-1)^k$ 在 $1 + 2\mathbb Z_2$ 或 $1 + 8\mathbb Z_2$ 上的唯一解析值）：
   $$f_{\boldsymbol\sigma}(x, y) := w m_1 \Bigl( 1 + 2\sigma_2 (s_0 + \lambda x)^{3/2} + 4\sigma_3 (t_0 + \lambda y)^{3/2} \Bigr)^{2/3}. \tag{2}$$
3. 函数 $f_{\boldsymbol\sigma}(x, y)$ 在整个 $\mathbb Z_2^2$ 上一致展开为二进整系数限制幂级数
   $$f_{\boldsymbol\sigma}(x, y) = \sum_{m, n \ge 0} c_{m, n} x^m y^n, \qquad c_{m, n} \in \mathbb Z_2,$$
   且对一切 $m + n \ge 1$，其系数满足
   $$v_2(c_{m, n}) \ge 12(m + n) + 1. \tag{3}$$

**证明**：令 $d = \lfloor j/2 \rfloor \ge 20$，$h = j - d = \lceil j/2 \rceil \in \{d, d+1\}$。以奇单位比值 $u \equiv x_2 x_1^{-1} \pmod r,\ v \equiv x_3 x_1^{-1} \pmod r$ 参数化 $\Omega_r(w)$，得 $x_1 \equiv w(1 + 2u^3 + 4v^3)^{-1/3} \pmod r$。将 $(u, v)$ 写为 $(u_0 + 2^h y_1, v_0 + 2^h y_2)$（$u_0, v_0 \bmod 2^h$ 奇，$y_1, y_2 \bmod 2^d$），因 $2h \ge j$ 且相位 $\Phi(u,v) = w(m_1 + m_2 u + m_3 v)(1 + 2u^3 + 4v^3)^{-1/3}$ 在奇单位处二进整解析，高位二阶及以上项模 $r$ 消失。对 $y_1, y_2 \bmod 2^d$ 正交求和，非零当且仅当 $\partial_u \Phi(u_0,v_0) \equiv \partial_v \Phi(u_0,v_0) \equiv 0 \pmod{2^d}$。设 $\Delta_0 = (1 + 2u_0^3 + 4v_0^3)^{1/3} \in \mathbb Z_2^\times$，$\Lambda = (m_1 + m_2 u_0 + m_3 v_0)\Delta_0^{-3}$，驻点同余化为 $m_2 \equiv 2 u_0^2 \Lambda \pmod{2^d}$ 与 $m_3 \equiv 4 v_0^2 \Lambda \pmod{2^d}$。以 $u_0, v_0$ 线性组合并加上 $m_1$ 得 $\Delta_0^3 \Lambda \equiv m_1 + (\Delta_0^3 - 1)\Lambda \pmod{2^d}$，故 $\Lambda \equiv m_1 \pmod{2^d}$，从而
$$K_r(w; m_1, m_2, m_3) = 2^{2d - j} \sum_{\substack{u_0, v_0 \bmod 2^h\text{ 奇} \\ m_2 \equiv 2 m_1 u_0^2 \pmod{2^d} \\ m_3 \equiv 4 m_1 v_0^2 \pmod{2^d}}} e_r\bigl(\Phi(u_0, v_0)\bigr). \tag{4}$$
因 $d \ge 20$ 且 $m_1, u_0, v_0$ 均奇，$u_0^2 \equiv v_0^2 \equiv 1 \pmod 8$，立刻导出第 1 款的精确消失条件。

当必要条件满足时，令 $s = \frac{m_2}{2m_1} = s_0 + \lambda x \in 1 + 8\mathbb Z_2$，$t = \frac{m_3}{4m_1} = t_0 + \lambda y \in 1 + 8\mathbb Z_2$，记 $s^{1/2}, t^{1/2} \in 1 + 4\mathbb Z_2$ 为二进主平方根。模 $2^d$ 同余等价于 $u_0^2 \equiv s \pmod{2^{d-1}}$ 与 $v_0^2 \equiv t \pmod{2^{d-2}}$。在奇单位中，$(u_0 - s^{1/2})(u_0 + s^{1/2})$ 两因子之差为 $2 s^{1/2}$（二进赋值恰为 $1$），故恰有一因子赋值 $\ge d - 2$。因此合法 $(u_0, v_0) \bmod 2^h$ 无重无漏地双射对应于 $\boldsymbol\sigma = (\sigma_2, \sigma_3) \in \{\pm 1\}^2$、$i_2 \in \{0, 1, \dots, 2^{h-d+2}-1\}$、$i_3 \in \{0, 1, \dots, 2^{h-d+3}-1\}$：
$$u_0 \equiv u_* + 2^{d-2} i_2 \pmod{2^h}, \qquad v_0 \equiv v_* + 2^{d-3} i_3 \pmod{2^h}, \qquad u_* = \sigma_2 s^{1/2},\ v_* = \sigma_3 t^{1/2}.$$
在确切二进驻点 $(u_*, v_*)$ 处对 $\Phi$ 作二进 Taylor 展开：
- 零阶项：因 $m_1 + m_2 u_* + m_3 v_* = m_1(1 + 2\sigma_2 s^{3/2} + 4\sigma_3 t^{3/2}) = m_1 \Delta_*^3$，故 $\Phi(u_*, v_*) = w m_1 \Delta_*^2 = f_{\boldsymbol\sigma}(x, y)$；
- 一阶项：$\partial_u \Phi(u_*, v_*) = \partial_v \Phi(u_*, v_*) = 0$；
- 三阶及以上项：$\Phi$ 在 $(u_*, v_*)$ 处的各阶差商 Taylor 系数均属于 $\mathbb Z_2$（仅除以 $3$ 的幂次与奇单位 $\Delta_*$），且对 $\alpha + \beta \ge 3$，增量幂次赋值为 $\alpha(d-2) + \beta(d-3) \ge 3(d-3) \ge \frac{3(j-1)}{2} - 9 \ge j$（因 $j \ge 40 > 21$），故模 $r = 2^j$ 恒等于 $0$；
- 二阶项：$Q_{\boldsymbol\sigma}(i_2, i_3) = \frac{1}{2}\partial_{uu}\Phi(u_*,v_*) 2^{2d-4} i_2^2 + \partial_{uv}\Phi(u_*,v_*) 2^{2d-5} i_2 i_3 + \frac{1}{2}\partial_{vv}\Phi(u_*,v_*) 2^{2d-6} i_3^2$。因 $j - (2d - 6) \le 7$，$e_r(Q_{\boldsymbol\sigma}(i_2, i_3))$ 仅依赖于二阶系数模 $2^7$ 的值。由于 $s \equiv s_0 \pmod{2^{14}},\ t \equiv t_0 \pmod{2^{14}}$，主平方根满足 $s^{1/2} \equiv s_0^{1/2} \pmod{2^{13}},\ t^{1/2} \equiv t_0^{1/2} \pmod{2^{13}}$，故对一切 $(x, y) \in \mathbb Z^2$，高斯和振幅
  $$A_{\boldsymbol\sigma} := 2^{2d - j} \sum_{i_2 = 0}^{2^{h-d+2}-1} \sum_{i_3 = 0}^{2^{h-d+3}-1} e_r\bigl(Q_{\boldsymbol\sigma}(i_2, i_3)\bigr)$$
  完全独立于 $(x, y)$，且由项数给出 $|A_{\boldsymbol\sigma}| \le 2^{2d - j + 2h - 2d + 5} = 2^{2h - j + 5} \le 2^6 = 64$，证得 (1)–(2)。

最后证 (3)：对 $m \ge 1$，半整数二项式系数满足 $v_2\binom{3/2}{m} = -m - v_2(m!) \ge -(2m - 1)$，结合 $v_2(\lambda^m) = 14m$ 得 $v_2\bigl(\binom{3/2}{m}\lambda^m\bigr) \ge 12m + 1$。记 $\delta_1(x) = 2\sigma_2[(s_0 + \lambda x)^{3/2} - s_0^{3/2}]$，$\delta_2(y) = 4\sigma_3[(t_0 + \lambda y)^{3/2} - t_0^{3/2}]$，则 $\delta_1(x) + \delta_2(y)$ 的每个 $m+n \ge 1$ 次单项式系数二进赋值均 $\ge 12(m+n) + 2$。外层展开 $D_0^{2/3}\sum_{k\ge 0} \binom{2/3}{k} D_0^{-k} (\delta_1 + \delta_2)^k$ 中，$D_0 = 1 + 2\sigma_2 s_0^{3/2} + 4\sigma_3 t_0^{3/2} \equiv 1 \pm 2 + 4 \equiv 3 \text{ 或 } 7 \pmod 8 \in \mathbb Z_2^\times$，且 $\binom{2/3}{k} \in \mathbb Z_2$，故对一切 $m+n \ge 1$ 有 $v_2(c_{m,n}) \ge 12(m+n) + 1$。$\blacksquare$

---

## 2. 二维十字交叉差分与全导子区间上界定理

### 定理 C-2D-1（二维零次非退化完整和与高导子基准界）

设 $f_{\boldsymbol\sigma}(x, y)$ 如引理 C-2D-0 所定义。
1. 对任意二次幂 $q = 2^k \ge 2$、任意 $u \in \mathbb Z_2^\times$ 及任意整数 $(c_1, c_2) \in \mathbb Z^2$，完整二维模 $q$ 指数和满足一致上界
   $$\left|\sum_{x \bmod q} \sum_{y \bmod q} e_q\bigl(u f_{\boldsymbol\sigma}(x, y) + c_1 x + c_2 y\bigr)\right| \ll q, \tag{5}$$
   其中隐常数为绝对常数。
2. 对任意 $r = 2^j \ge 2$、任意奇数 $w$、任意整数 $m_1$ 及长度不超过 $L$（$1 \le L \le r$）的任意整数区间 $I_2, I_3$，有
   $$\left|\sum_{m_2 \in I_2} \sum_{m_3 \in I_3} K_r(w; m_1, m_2, m_3)\right| \ll r (\log(2r))^2. \tag{6}$$
   特别地，在全导子范围 $4H < r \le Q$ 上一致于奇 $w$ 有
   $$\frac{|T_r(w)|}{r} \ll \frac{r}{H} (\log(2r))^2. \tag{7}$$

**证明**：设 $D(s, t) = 1 + B s^{3/2} + C t^{3/2}$，其中 $B = 2\sigma_2,\ C = 4\sigma_3$。对 $F_0(s, t) = D(s, t)^{2/3}$ 求二阶偏导数：
$$\partial_{ss} F_0 = \frac{B(1 + C t^{3/2})}{2 s^{1/2} D^{4/3}}, \qquad \partial_{tt} F_0 = \frac{C(1 + B s^{3/2})}{2 t^{1/2} D^{4/3}}, \qquad \partial_{st} F_0 = -\frac{B C s^{1/2} t^{1/2}}{2 D^{4/3}}.$$
直接计算二阶行列式分子：
$$BC(1 + C t^{3/2})(1 + B s^{3/2}) - B^2 C^2 s^{3/2} t^{3/2} = BC(1 + B s^{3/2} + C t^{3/2}) = BC D,$$
故精确成立
$$\det \nabla^2_{s, t}(w m_1 D^{2/3}) = (w m_1)^2 \frac{B C}{4 \sqrt{s t}} D^{-5/3}. \tag{8}$$
在 $(s_0, t_0) \in (1 + 8\mathbb Z_2)^2$ 处，$v_2(2 c_{2,0}) = 28 + 0 = 28$，$v_2(c_{1,1}) = 28 + 2 = 30$，$v_2(2 c_{0,2}) = 28 + 1 = 29$。记二阶 Hessian 常矩阵为 $M_2 = \begin{pmatrix} 2 c_{2,0} & c_{1,1} \\ c_{1,1} & 2 c_{0,2} \end{pmatrix} = 2^{28} \widetilde{M}_2$，其中 $\widetilde{M}_2 \in M_{2\times 2}(\mathbb Z_2)$。由 (8) 及 $v_2(BC/4) = 1$，有 $v_2(\det \widetilde{M}_2) = 1$。
对任意 $\mathbf z = (x,y),\ \mathbf z' = (x',y') \in \mathbb Z_2^2$，由 (3) 知 $m + n \ge 3$ 的各项系数满足 $v_2(c_{m,n}) \ge 37$，多项式梯度差分解给出存在 $R_2(\mathbf z', \mathbf z) \in M_{2\times 2}(\mathbb Z_2)$ 使得
$$\nabla f_{\boldsymbol\sigma}(\mathbf z') - \nabla f_{\boldsymbol\sigma}(\mathbf z) = \bigl(2^{28}\widetilde{M}_2 + 2^{37} R_2(\mathbf z', \mathbf z)\bigr)(\mathbf z' - \mathbf z).$$
左乘伴随矩阵 $\operatorname{adj}(\widetilde{M}_2) \in M_{2\times 2}(\mathbb Z_2)$，右端系数矩阵为 $2^{28}(\det \widetilde{M}_2) I_2 + 2^{37}\operatorname{adj}(\widetilde{M}_2) R_2(\mathbf z', \mathbf z)$。因 $v_2(2^{28}\det \widetilde{M}_2) = 29 < 37$，提出 $2^{29}$ 后矩阵在 $M_{2\times 2}(\mathbb Z_2)$ 中可逆，故对一切 $\mathbf z, \mathbf z' \in \mathbb Z_2^2$ 有
$$\min_{i=1,2} v_2\bigl(\partial_i f_{\boldsymbol\sigma}(\mathbf z') - \partial_i f_{\boldsymbol\sigma}(\mathbf z)\bigr) \le \min\bigl(v_2(x' - x), v_2(y' - y)\bigr) + 29. \tag{9}$$

现对 $q = 2^k$（不妨设 $k \ge 62$，否则 $q < 2^{62}$ 由平凡界 $q^2 \ll q$ 吸收），令 $d_0 = \lfloor k/2 \rfloor \ge 31,\ h_0 = k - d_0$。将 $(x, y) \bmod q$ 写为 $(x_0 + 2^{h_0} u_1, y_0 + 2^{h_0} u_2)$，因 $2h_0 \ge k$，对 $(u_1, u_2) \bmod 2^{d_0}$ 求和仅保留满足 $u \nabla f_{\boldsymbol\sigma}(x_0, y_0) + \mathbf c \equiv \mathbf 0 \pmod{2^{d_0}}$ 的驻点类 $(x_0, y_0) \bmod 2^{h_0}$。由 (9)，任意两个驻点类必满足 $x_0' \equiv x_0 \pmod{2^{d_0 - 29}}$ 且 $y_0' \equiv y_0 \pmod{2^{d_0 - 29}}$，故模 $2^{h_0}$ 至多有 $(2^{h_0 - d_0 + 29})^2 \le 2^{60}$ 个驻点类，每类贡献 $2^{2d_0} \le q$，证得 (5)。

对 $j < 40$ 由 $|K_r| \ll 1$ 平凡成立；对 $j \ge 40$，按 $(m_2, m_3) \bmod (2^{15}, 2^{16})$ 分成有界个有效剩余类，每类中 $(x, y)$ 遍历长度 $\le L < r$ 的整数区间。由 (5) 及标准二维模 $r$ 区间 Fourier 补全（一维区间核 $\ell^1$ 傅里叶范数 $\ll (1 + L/r)\log(2r) \ll \log(2r)$），即得 (6)。对 Fejér 权 $\omega_r(m_2)\omega_r(m_3)$ 作层集积分 $\int_0^1 \int_0^1 \mathbf 1_{\omega_r(m_2)>u_2}\mathbf 1_{\omega_r(m_3)>u_3}\,du_2 du_3$，再对 $|m_1| \le rJ/Q \le r/(4H)$ 求和，即得 (7)。$\blacksquare$

---

### 定理 C-2D-2（二元二进解析相位的十字交叉差分完成界）

设 $f_{\boldsymbol\sigma}(x, y)$ 如引理 C-2D-0 所定义。
1. **混合二阶差分的精确四阶曲率刚性**：对任意非零整数 $a, b \in \mathbb Z \setminus \{0\}$，定义归一化十字交叉差分函数
   $$G_{a,b}(x, y) := \frac{f_{\boldsymbol\sigma}(x + a, y + b) - f_{\boldsymbol\sigma}(x, y + b) - f_{\boldsymbol\sigma}(x + a, y) + f_{\boldsymbol\sigma}(x, y)}{a b}. \tag{10}$$
   则 $G_{a,b}(x, y) \in \mathbb Z_2\langle x, y \rangle$，且对一切 $\mathbf z = (x, y),\ \mathbf z' = (x', y') \in \mathbb Z_2^2$ 一致于 $(a, b)$ 成立：
   $$\min_{i=1,2} v_2\bigl(\partial_i G_{a,b}(\mathbf z') - \partial_i G_{a,b}(\mathbf z)\bigr) \le \min\bigl(v_2(x' - x),\ v_2(y' - y)\bigr) + 59. \tag{11}$$
2. **二维十字交叉不完全和估计**：对任意二次幂 $r = 2^j \ge 2$，当 $1 \le L \le r^{2/3}$ 时，对长度均不超过 $L$ 的任意整数区间 $I_2, I_3$ 一致有
   $$\left|\sum_{x \in I_2} \sum_{y \in I_3} e_r\bigl(f_{\boldsymbol\sigma}(x, y)\bigr)\right| \ll_\varepsilon r^{1/10 + \varepsilon} L^{8/5}. \tag{12}$$
   从而一致于奇数 $w$、整数 $m_1$ 及长度 $\le L$（$1 \le L \le r^{2/3}$）的整数区间 $I_2, I_3$ 有
   $$\left|\sum_{m_2 \in I_2} \sum_{m_3 \in I_3} K_r(w; m_1, m_2, m_3)\right| \ll_\varepsilon r^{1/10 + \varepsilon} L^{8/5}. \tag{13}$$

**证明**：
**第一步 · 证明十字差分的整性与精确四阶行列式恒等式 (11)**。
对单项式 $x^m y^n$，$\Delta^{(1)}_a \Delta^{(2)}_b (x^m y^n) = \bigl((x+a)^m - x^m\bigr)\bigl((y+b)^n - y^n\bigr)$。
- 若 $m = 0$ 或 $n = 0$，该式恒等于 $0$；
- 若 $m \ge 1,\ n \ge 1$，则 $(x+a)^m - x^m \in a\mathbb Z[x]$ 且 $(y+b)^n - y^n \in b\mathbb Z[y]$，故除以 $ab$ 后仍属于 $\mathbb Z[x, y]$。结合 (3) 的系数估值，得 $G_{a,b}(x,y) \in \mathbb Z_2\langle x, y \rangle$。
- 当 $m \ge 1,\ n \ge 1$ 且 $m + n \le 3$ 时，$\frac{\Delta^{(1)}_a \Delta^{(2)}_b(x^m y^n)}{ab}$ 至多是一次线性多项式（对应 $(m,n)=(1,1),(2,1),(1,2)$ 分别为 $1,\ 2x+a,\ 2y+b$），其梯度恒为常向量，对梯度差 $\nabla G_{a,b}(\mathbf z') - \nabla G_{a,b}(\mathbf z)$ 的贡献恒等于 $\mathbf 0$。
- 当 $m + n = 4$ 且 $m, n \ge 1$ 时，直接计算三个单项式的归一化十字差分：
  $$\frac{\Delta^{(1)}_a\Delta^{(2)}_b(x^3 y)}{ab} = 3x^2 + 3ax + a^2, \qquad \frac{\Delta^{(1)}_a\Delta^{(2)}_b(x^2 y^2)}{ab} = (2x+a)(2y+b), \qquad \frac{\Delta^{(1)}_a\Delta^{(2)}_b(x y^3)}{ab} = 3y^2 + 3by + b^2.$$
  求梯度并关于 $\mathbf z', \mathbf z$ 作差，全部含 $a, b$ 的一次项与常数项精确抵消，四次齐次层对梯度差的贡献恰为与 $(a, b)$ 完全无关的线性映射
  $$M_4 (\mathbf z' - \mathbf z), \qquad M_4 := \begin{pmatrix} 6 c_{3,1} & 4 c_{2,2} \\ 4 c_{2,2} & 6 c_{1,3} \end{pmatrix} = \left.\nabla^2_{x, y}\bigl(\partial_{xy} f_{\boldsymbol\sigma}(x, y)\bigr)\right|_{(0,0)}.$$

下面精确计算 $M_4$ 各元素及 $\det M_4$ 的二进赋值。令 $g_0(s, t) := \partial_{st}(D^{2/3}) = -\frac{BC}{2} h(s, t)$，其中 $h(s, t) = s^{1/2} t^{1/2} D^{-4/3}$，$X := B s^{3/2},\ Y := C t^{3/2},\ D = 1 + X + Y$。求 $h$ 的二阶偏导数得：
$$h_{ss} = \frac{t^{1/2}}{4 s^{3/2} D^{10/3}} P_1, \qquad h_{tt} = \frac{s^{1/2}}{4 t^{3/2} D^{10/3}} P_2, \qquad h_{st} = \frac{1}{4 s^{1/2} t^{1/2} D^{10/3}} Q_0,$$
其中
$$P_1 = -D^2 - 12 X D + 28 X^2, \qquad P_2 = -D^2 - 12 Y D + 28 Y^2, \qquad Q_0 = D^2 - 4(X + Y) D + 28 X Y.$$
在 $(s_0, t_0) \in (1 + 8\mathbb Z_2)^2$ 处，$v_2(X) = v_2(2\sigma_2) = 1$，$v_2(Y) = v_2(4\sigma_3) = 2$，$v_2(D) = 0$，故 $P_1, P_2, Q_0$ 均为二进奇单位（赋值均为 $0$）。结合 $-\frac{BC}{2} = -4\sigma_2\sigma_3$（赋值为 $2$）及分母 $4$（赋值为 $2$），知 $\partial_{ss} g_0, \partial_{st} g_0, \partial_{tt} g_0$ 在 $(s_0, t_0)$ 处均为二进奇单位。乘以链式法则因子 $w m_1 \lambda^4$（$v_2(\lambda^4) = 56$），得 $M_4 = 2^{56} \widetilde{M}_4$，其中 $\widetilde{M}_4 \in M_{2\times 2}(\mathbb Z_2)$。
按 $D$ 的幂次直接展开 $P_1 P_2 - Q_0^2$（注意到 $D^4$ 项 $(-1)(-1) - 1^2 = 0$ 与 $D^0$ 项 $(28X^2)(28Y^2) - (28XY)^2 = 0$ 同时恒等于零），得到精确代数因式分解：
$$P_1 P_2 - Q_0^2 = 4 D \Bigl[ 5(X + Y) D^2 - \bigl(11(X^2 + Y^2) - 14 X Y\bigr) D - 28 X Y (X + Y) \Bigr]. \tag{14}$$
因 $v_2(X) = 1,\ v_2(Y) = 2,\ v_2(D) = 0$，方括号内三项的精确二进赋值依次为：
- $v_2\bigl(5(X+Y)D^2\bigr) = v_2(X+Y) = 1$；
- $v_2\bigl((11(X^2+Y^2) - 14XY)D\bigr) = v_2(11 X^2 + \text{模 }16\text{ 倍数}) = 2$；
- $v_2\bigl(28 X Y (X+Y)\bigr) = 2 + 1 + 2 + 1 = 6$。
唯一最低赋值项不可抵消，故 $v_2(P_1 P_2 - Q_0^2) = 2 + 1 = 3$ 恒成立！从而
$$\det M_4 = (w m_1)^2 \lambda^8 \left(-\frac{BC}{2}\right)^2 \frac{P_1 P_2 - Q_0^2}{16 s_0 t_0 D_0^{20/3}}, \qquad v_2(\det \widetilde{M}_4) = 3, \qquad v_2(\det M_4) = 112 + 3 = 115.$$
对于 $m + n \ge 5$ 的所有高阶项，由 (3) 有 $v_2(c_{m,n}) \ge 12 \cdot 5 + 1 = 61$，故存在 $R_{a,b}(\mathbf z', \mathbf z) \in M_{2\times 2}(\mathbb Z_2)$ 使得
$$\nabla G_{a,b}(\mathbf z') - \nabla G_{a,b}(\mathbf z) = \bigl(2^{56}\widetilde{M}_4 + 2^{61} R_{a,b}(\mathbf z', \mathbf z)\bigr)(\mathbf z' - \mathbf z).$$
左乘 $\operatorname{adj}(\widetilde{M}_4) \in M_{2\times 2}(\mathbb Z_2)$，因 $v_2(2^{56}\det \widetilde{M}_4) = 56 + 3 = 59 < 61$，提出 $2^{59}$ 后右端矩阵在 $M_{2\times 2}(\mathbb Z_2)$ 中严格可逆，证得 (11)。

**第二步 · 十字差分完整和与不完全和估计**。
由 (11)，完全重复定理 C-2D-1 第一步的半导子 Taylor 驻点筛（只需将常数偏移 $29$ 替换为 $59$），对任意 $q = 2^k \ge 2$、奇单位 $u \in \mathbb Z_2^\times$ 及 $(c_1, c_2) \in \mathbb Z^2$，一致于一切非零整数 $a, b$ 有
$$\left|\sum_{x \bmod q} \sum_{y \bmod q} e_q\bigl(u G_{a,b}(x, y) + c_1 x + c_2 y\bigr)\right| \ll q. \tag{15}$$
记 $\nu = v_2(ab)$，$ab = 2^\nu u$（$u$ 奇），定义有效导子 $q_{a,b} := r / \gcd(r, ab) = 2^{\max(0, j - \nu)} \ge 1$。对任意长度均不超过 $L$ 的整数区间 $I'_2, I'_3$：
- 若 $\nu < j$，则 $e_r(\Delta^{(1)}_a \Delta^{(2)}_b f_{\boldsymbol\sigma}(x, y)) = e_{q_{a,b}}(u G_{a,b}(x, y))$，由 (15) 及二维模 $q_{a,b}$ 区间 Fourier 补全得
  $$\left|\sum_{x \in I'_2} \sum_{y \in I'_3} e_r\bigl(\Delta^{(1)}_a \Delta^{(2)}_b f_{\boldsymbol\sigma}(x, y)\bigr)\right| \ll q_{a,b}\left(1 + \frac{L}{q_{a,b}}\right)^2 (\log(2r))^2 \ll \left(q_{a,b} + \frac{L^2}{q_{a,b}}\right) (\log(2r))^2; \tag{16}$$
- 若 $\nu \ge j$，则 $r \mid ab$，指数项恒等于 $1$，左端模长至多为 $L^2 \le 1 + L^2 = q_{a,b} + L^2/q_{a,b}$，故 (16) 对一切非零整数 $a, b$ 无条件一致成立。

**第三步 · 二维十字交叉 van der Corput 展开与参数配平**。
设 $S_2 := \sum_{x \in I_2} \sum_{y \in I_3} e_r(f_{\boldsymbol\sigma}(x, y))$。若 $L \le r^{1/4}$，平凡界 $|S_2| \le L^2 \le r^{1/10} L^{8/5}$ 已成立。下设 $r^{1/4} < L \le r^{2/3}$。
选取二次幂步长因子 $p_1 = 2^{k_1},\ p_2 = 2^{k_2}$ 及正整数移位长度 $D_1, D_2$，满足 $p_1 D_1 \le L,\ p_2 D_2 \le L$。
先对 $x \in I_2$ 应用 Cauchy–Schwarz，并在内层对 $y$ 作步长 $p_2$、长度 $D_2$ 的平移平均（保持 $\sum_{x \in I_2}$ 在内层二维和内）：
$$|S_2|^2 \le L \sum_{x \in I_2} \left|\sum_{y \in I_3} e_r(f_{\boldsymbol\sigma}(x, y))\right|^2 \ll \frac{L^4}{D_2} + \frac{L^2}{D_2} \sum_{1 \le h_2 < D_2} |T_1(h_2)|,$$
其中 $T_1(h_2) := \sum_{y \in I_{3, h_2}} \sum_{x \in I_2} e_r\bigl(\Delta^{(2)}_{p_2 h_2} f_{\boldsymbol\sigma}(x, y)\bigr)$，$I_{3, h_2} = I_3 \cap (I_3 - p_2 h_2)$。
平方并再次应用 Cauchy–Schwarz：
$$|S_2|^4 \ll \frac{L^8}{D_2^2} + \frac{L^4}{D_2} \sum_{1 \le h_2 < D_2} |T_1(h_2)|^2.$$
对每个 $T_1(h_2)$ 关于 $y \in I_{3, h_2}$ 应用 Cauchy–Schwarz，并在内层对 $x$ 作步长 $p_1$、长度 $D_1$ 的平移平均：
$$|T_1(h_2)|^2 \ll \frac{L^4}{D_1} + \frac{L^2}{D_1} \sum_{1 \le h_1 < D_1} \left|\sum_{x \in I_{2, h_1}} \sum_{y \in I_{3, h_2}} e_r\bigl(\Delta^{(1)}_{p_1 h_1} \Delta^{(2)}_{p_2 h_2} f_{\boldsymbol\sigma}(x, y)\bigr)\right|.$$
合并两式并同除以 $L^8$，完整保留两次差分的对角项，得：
$$\frac{|S_2|^4}{L^8} \ll D_2^{-2} + D_1^{-1} + \frac{1}{L^2 D_1 D_2} \sum_{1 \le h_1 < D_1} \sum_{1 \le h_2 < D_2} |C_{\rm cross}(h_1, h_2)|. \tag{17}$$
在 (16) 中取 $a = p_1 h_1,\ b = p_2 h_2$，则 $q_{a,b} = \max\bigl(1, \frac{r}{p_1 p_2 2^{v_2(h_1)+v_2(h_2)}}\bigr) \le 1 + \frac{r}{p_1 p_2}$，且 $q_{a,b}^{-1} \le \frac{p_1 p_2}{r} 2^{v_2(h_1) + v_2(h_2)}$。利用初等二进分层和
$$\sum_{1 \le h < D} 2^{v_2(h)} \le \sum_{k=0}^{\lfloor \log_2 D \rfloor} \frac{D}{2^k} \cdot 2^k \ll D \log(2D),$$
代入 (17) 得：
$$\frac{|S_2|^4}{L^8} \ll (\log(2r))^4 \left( D_2^{-2} + D_1^{-1} + L^{-2} + \frac{r}{L^2 p_1 p_2} + \frac{p_1 p_2}{r} \right). \tag{18}$$

现令 $D := (L^4 / r)^{1/5}$。因 $r^{1/4} < L \le r^{2/3}$，有 $1 < D \le L^{1/3}$（因 $D^5 = L^4 / r \le L^4 / L^{3/2} = L^{5/2} \implies D \le L^{1/2}$）。当 $D$ 有界时平凡界已满足；当 $D$ 充分大时，取整数 $D_2 = \lfloor D \rfloor \asymp D$、$D_1 = \lfloor D^2 \rfloor \asymp D^2 \le L$，并取不超过 $L/D_1, L/D_2$ 的最大二次幂作为 $p_1 \asymp L/D^2,\ p_2 \asymp L/D$。于是：
- 对角与常数项：$D_2^{-2} \asymp D^{-2}$，$D_1^{-1} \asymp D^{-2}$，$L^{-2} \le D^{-4} \le D^{-2}$；
- 主完成项：$\frac{r}{L^2 p_1 p_2} \asymp \frac{r D^3}{L^4} = D^{-2}$（由 $D^5 = L^4/r$ 精确配平）；
- 逆导子项：$\frac{p_1 p_2}{r} \asymp \frac{L^2}{r D^3} \le D^{-2} \iff L^2 \le r D = r^{4/5} L^{4/5} \iff L^{6/5} \le r^{4/5} \iff L \le r^{2/3}$，恰由定理尺度条件保证！
故 $|S_2|^4 \ll (\log(2r))^4 L^8 D^{-2} = (\log(2r))^4 r^{2/5} L^{32/5}$，开四次方根并吸收对数因子即得 (12)。由引理 C-2D-0 对至多有界个剩余类与四个符号分支求和（有限小 $j < 40$ 由 $|K_r| \ll 1$ 吸收），即得 (13)。$\blacksquare$

---

### 定理 C-2D-3（Fejér 专用全导子新界与低导子支付截止推进）

在任务书全部冻结参数下：
1. 对任意 $r \mid Q$（$r \ge 2$）及任意奇数 $w$，一致有
   $$\frac{|T_r(w)|}{r} \ll_\varepsilon r^\varepsilon \min\!\left(\frac{r^{17/10}}{H^{13/5}},\ \frac{r}{H}\right) \qquad (4H < r \le Q), \tag{19}$$
   且当 $r \le 4H$ 时 $T_r(w) = 0$。
2. 令新低导子截止为
   $$r_2 := 2^{\lfloor (394/255) \log_2 H \rfloor},$$
   则无条件成立
   $$\max_{w \bmod Q\text{ odd}} \sum_{\substack{r \mid Q \\ 2 \le r \le r_2}} \frac{|T_r(w)|}{r} \ll_\varepsilon H^{2/75 + \varepsilon}. \tag{20}$$
   因此，完整阶段目标（$\delta_{\rm net} = 1/100$）严格归约为更高阈值上的剩余叶 `SFR-HIGH-CARBON`：
   $$\max_{\substack{r \mid Q,\ r > r_2 \\ w \bmod r\text{ odd}}} \frac{|T_r(w)|}{r} \ll_\varepsilon H^{2/75 + \varepsilon}; \tag{SFR-HIGH-CARBON}$$
   而任意严格正全局收益（$\delta_{\rm net} = \frac{1}{84} - \frac{\sigma}{14} > 0,\ \sigma < 1/6$）的低导子部分在 $r \le H^{83/51 - \eta}$ 上已无条件闭合，仅需对 $r > 2^{\lfloor (83/51)\log_2 H \rfloor}$ 证明 $|T_r(w)|/r \ll_\varepsilon H^{\sigma + \varepsilon}$。

**证明**：记频率支撑半径 $P_r = rJ/Q \le r/(4H)$。若 $r \le 4H$，则 $P_r \le 1$，因本原频率要求 $m_1$ 为奇数（$|m_1| \ge 1$），此时 $\omega_r(m_1) = (1 - |m_1|/P_r)_+ = 0$，故 $T_r(w) = 0$。
下设 $4H < r \le Q \le H^{8/3}$。此时 $P_r \le \frac{1}{4} r \cdot r^{-3/8} = \frac{1}{4} r^{5/8} \le r^{2/3}$（对充分大 $H$），完全落在定理 C-2D-2 的适用域 $L \le r^{2/3}$ 内！
利用层集积分表示 $\omega_r(m_i) = \int_0^1 \mathbf 1_{\{\omega_r(m_i) > u_i\}}\,du_i$（$i=2,3$），对每个固定 $m_1$（$|m_1| < P_r$）应用 (13)：
$$\left|\sum_{m_2, m_3 \in \mathbb Z} \omega_r(m_2)\omega_r(m_3) K_r(w; m_1, m_2, m_3)\right| \le \int_0^1\int_0^1 \left|\sum_{\omega_r(m_2)>u_2}\sum_{\omega_r(m_3)>u_3} K_r(w; \mathbf m)\right| du_2 du_3 \ll_\varepsilon r^{1/10+\varepsilon} P_r^{8/5}.$$
再对 $|m_1| < P_r$ 求和（$\omega_r(m_1) \le 1$），得 $|T_r(w)| \ll_\varepsilon r^{1/10+\varepsilon} P_r^{13/5} \ll_\varepsilon r^{1/10+\varepsilon} (r/H)^{13/5} = r^{27/10+\varepsilon} H^{-13/5}$。两边除以 $r$ 并结合定理 C-2D-1 的 (7)，即得 (19)（其中两界在 $r = H^{16/7}$ 处交汇：$r \le H^{16/7}$ 用第一式，$H^{16/7} < r \le Q$ 用第二式）。

令 $r = H^a$。第一式的归一化 $H$ 指数为 $e_{\rm 2D}(a) = \frac{17}{10} a - \frac{13}{5}$。
- 令 $e_{\rm 2D}(a_2) = \frac{2}{75}$，解得 $a_2 = \frac{10}{17}\left(\frac{13}{5} + \frac{2}{75}\right) = \frac{394}{255}$（因 $\frac{394}{255} < \frac{16}{7}$，第一式生效）。对 $2 \le r \le r_2$ 的 $O(\log H)$ 个二次幂导子累加并吸收对数因子，证得 (20)。
- 令 $e_{\rm 2D}(a_*) = \frac{1}{6}$，解得 $a_* = \frac{10}{17}\left(\frac{13}{5} + \frac{1}{6}\right) = \frac{83}{51}$。$\blacksquare$

---

## 3. 光滑自相关包络消尾与不可突破的关键定量障碍证明

本节严格考察绕开折角伪影后的 D3 色散框架、高阶多维二进差分与直接整数表示数路线，给出精确消尾定理及三条定量障碍证明。

### 定理 C-DUAL-1（光滑自相关包络返回与远物理模式超多项式消去）

取非零偶光滑函数 $\eta \in C_c^\infty((-1/2, 1/2))$，满足 $\eta \ge 0$ 及 $\int_{\mathbb R} \eta(u)\,du = 1$，令 $\Phi := \eta * \eta \in C_c^\infty((-1, 1))$。对 $Q = 2^{\lfloor (8/3)\log_2 H \rfloor}$，$J = \lfloor Q/(4H) \rfloor \ge 8$，定义模 $Q$ 周期非负光滑权
$$W_{\rm sm}(x) := \frac{4}{J^2} \left|\sum_{|a| < J/2} \eta\!\left(\frac{a}{J}\right) e_Q(a x)\right|^2. \tag{21}$$
1. **无损整数返回**：对一切 $x \in \mathbb Z$ 有 $W_{\rm sm}(x) \ge 0$；对充分大的 $H$ 及一切 $x \in [1, H] \cap \mathbb Z$ 有 $W_{\rm sm}(x) \ge 1$。其导子分解给出：对任意奇数 $t \equiv w^3 \pmod Q$，
   $$R_F^{\rm odd}(t; H) \le \sum_{\mathbf x \in \Omega_Q(w)} \prod_{i=1}^3 W_{\rm sm}(x_i) \ll \frac{H^3}{Q} + \sum_{\substack{r \mid Q \\ 4H < r \le Q}} \frac{H^3}{Q r} |T_r^{\rm sm}(w)| + O_A(H^{-A}), \tag{22}$$
   其中 $T_r^{\rm sm}(w) := \sum_{\mathbf m \in \mathbb Z^3} K_r(w; \mathbf m) \prod_{i=1}^3 \Phi\!\left(\frac{Q m_i}{r J}\right)$。
2. **D3 色散远物理模式与非零最高位退化模式的完全消去**：在导子 $r = 2^j$ 上令 $R_r := r J / Q \le r^{5/8}$，$L_* := \max(1, \lfloor R_r / 8 \rfloor)$，对光滑权和 $T_r^{\rm sm}(w)$ 实施 A4 三维平移色散：
   $$|T_r^{\rm sm}(w)|^2 \ll C_{\rm sm}(\mathbf 0) + \operatorname{Re} \sum_{\substack{\mathbf b \neq \mathbf 0 \\ |b_i| < L_*}} \rho_{L_*}(\mathbf b) \frac{2}{r^3} \sum_{\mathbf t \in \mathscr T_r} W_{\rm sm}(8\mathbf b, \mathbf t) \mathcal H_r(w; 8\mathbf b, \mathbf t), \tag{23}$$
   其中 $W_{\rm sm}(\mathbf a, \mathbf t) := \sum_{\mathbf m \in \mathbb Z^3,\ m_1\text{ odd}} \prod_{i=1}^3 \Phi\!\left(\frac{m_i + a_i}{R_r}\right)\Phi\!\left(\frac{m_i}{R_r}\right) e_r(\mathbf m \cdot \mathbf t)$。对每个 $\mathbf t \in \mathscr T_r = (\mathbb Z/(r/2)\mathbb Z) \times (\mathbb Z/r\mathbb Z)^2$ 选取中心代表元 $t_1 \in (-r/4, r/4],\ t_2, t_3 \in (-r/2, r/2]$。则对任意 $\varepsilon > 0$ 与任意 $A > 0$，一致于 $|\mathbf a| \le 8L_*$ 有
   $$\sum_{\substack{\mathbf t \in \mathscr T_r \\ \max(|t_1|, |t_2|, |t_3|) > (r / R_r) r^\varepsilon}} \bigl|W_{\rm sm}(\mathbf a, \mathbf t) \mathcal H_r(w; \mathbf a, \mathbf t)\bigr| \ll_{A, \varepsilon} r^{-A}. \tag{24}$$
   特别地，在 $R_r \asymp r^{5/8}$ 处，一切 $\max_i |t_i| > r^{3/8+\varepsilon}$ 的远物理模式、中间物理模式、$v(\mathbf t) > \frac{3}{8}j + \varepsilon j$ 普通模式以及 $\mathscr T_{\rm exc} \setminus \{\mathbf 0\}$ 中的全部 31 个非零最高位退化模式均被无条件消去至 $O_{A,\varepsilon}(r^{-A})$。

**证明**：当 $x \in [1, H]$ 且 $|a| < J/2 \le Q/(8H)$ 时，$|ax/Q| < 1/8$，故 $\cos(2\pi ax/Q) \ge \frac{\sqrt 2}{2}$。由 Euler–Maclaurin 求和，$\sum_{|a|<J/2} \eta(a/J) = J \int \eta(u)\,du + O_N(J^{-N}) = J + O_N(J^{-N})$，从而 $W_{\rm sm}(x) \ge \frac{4}{J^2} \cdot \frac{1}{2}(J - O(1))^2 \ge 1$（对充分大 $H$）。展开模方并用 $\mathbb Z$ 上泊松求和计算离散自相关：
$$\frac{1}{J}\sum_{a\in\mathbb Z}\eta\!\left(\frac{a}{J}\right)\eta\!\left(\frac{a+M}{J}\right) = \sum_{\ell \in \mathbb Z} \int_{\mathbb R} \eta(u)\eta\!\left(u + \frac{M}{J}\right) e(\ell J u)\,du = \Phi\!\left(\frac{M}{J}\right) + O_N(J^{-N}),$$
按 $\gcd(\mathbf M, Q) = Q/r$ 分离本原频率即得 (22)。

对于第 2 款，记 $g_{\alpha}(u) := \Phi(u + \alpha)\Phi(u) \in C_c^\infty((-1, 1))$，对一切 $|\alpha| \le 1$，其各阶导数 $\|g_\alpha^{(k)}\|_{L^1(\mathbb R)} \le C_k$ 一致有界，故实傅里叶变换满足 $|\widehat{g_\alpha}(\xi)| \ll_k (1 + |\xi|)^{-k}$。
- 对 $i = 2, 3$，在 $\mathbb Z$ 上应用泊松求和：
  $$\sum_{m_i \in \mathbb Z} g_{a_i/R_r}\!\left(\frac{m_i}{R_r}\right) e_r(m_i t_i) = R_r \sum_{\ell \in \mathbb Z} \widehat{g_{a_i/R_r}}\!\left(R_r \frac{t_i - \ell r}{r}\right).$$
- 对 $i = 1$，用 $\mathbf 1_{2\nmid m_1} = \frac{1}{2}(1 - (-1)^{m_1})$ 在 $\mathbb Z$ 上应用泊松求和：
  $$\sum_{m_1\text{ odd}} g_{a_1/R_r}\!\left(\frac{m_1}{R_r}\right) e_r(m_1 t_1) = \frac{R_r}{2} \sum_{\ell \in \mathbb Z} \widehat{g_{a_1/R_r}}\!\left(R_r \frac{t_1 - \ell r}{r}\right) - \frac{R_r}{2} \sum_{\ell \in \mathbb Z} \widehat{g_{a_1/R_r}}\!\left(R_r \frac{t_1 - r/2 - \ell r}{r}\right).$$
在全群 $(\mathbb Z/r\mathbb Z)^3$ 求和中，利用反周期性 $\mathcal H_r(w; \mathbf a, \mathbf t + (r/2,0,0)) = -\mathcal H_r(w; \mathbf a, \mathbf t)$（引理 A3），将第二项作平移代换 $t_1' = t_1 - r/2 \pmod r$，负号相消后与第一项精确合并为 $2$ 倍，即等价于在中心代表元 $|t_1| \le r/4,\ |t_2|, |t_3| \le r/2$ 上仅保留第一项核！当 $\max_i |t_i| > (r/R_r) r^\varepsilon$ 时，对所有 $\ell \in \mathbb Z$ 均有 $\bigl|R_r \frac{t_i - \ell r}{r}\bigr| \gg r^\varepsilon$，取充分大的分部积分阶数 $k = \lceil (A + 10)/\varepsilon \rceil$ 即得 $|W_{\rm sm}(\mathbf a, \mathbf t)| \ll_{A,\varepsilon} r^{-A-6}$。结合平凡界 $|\mathcal H_r| \le r^3$ 及 $|\mathscr T_r| < r^3$，即得 (24)。因 $\mathscr T_{\rm exc}\setminus\{\mathbf 0\}$ 中任一非零元必有某坐标 $|t_i| \ge r/8 \gg r^{3/8+\varepsilon}$，故同时消失。$\blacksquare$

---

### 关键定量障碍定理 I–III（为何现有路线在 $\theta < 1/2$ / $\sigma < 1/6$ 前精确受阻）

#### 障碍定理 I（D3 全尺度色散近物理核心的严格物理正定障碍）
在定理 C-DUAL-1 的光滑色散式 (23) 中，令双端光滑滑窗核为（取 $\rho_{L_*}$ 的连续滑窗权）
$$G_i^{\rm sm}(x, y) := \sum_{\substack{m, n \in \mathbb Z,\ n \equiv m \pmod 8 \\ 2\nmid m\text{ 若 }i=1}} \Phi\!\left(\frac{n}{R_r}\right)\Phi\!\left(\frac{m}{R_r}\right)\left(1 - \frac{|n - m|}{8 L_*}\right)_+ e_r(n x - m y).$$
补入零平移 $\mathbf b = \mathbf 0$（其总贡献为 $C_{\rm sm}(\mathbf 0) \ll R_r^3 \le r^{15/8}$）并扣除零模式 $\mathbf t = \mathbf 0$（由引理 A8–A9 归约为严格较小导子 $s \le r/8$）后，剩余近物理低赋值模式 $\mathcal N_r := \{0 < \max_i |t_i| \le r^{3/8+\varepsilon}\}$ 的带符号总和精确恒等于：
$$\sum_{\mathbf t \in \mathcal N_r} \widetilde{U}_{L_*}^{\rm sm}(\mathbf t) + O_A(r^{-A}) = \frac{1}{r^2} \sum_{\substack{\mathbf x, \mathbf y \in \Omega_r(w) \\ \mathbf x \not\equiv \mathbf y \pmod{r/2^{\delta_{i,1}}}}} \prod_{i=1}^3 G_i^{\rm sm}(x_i, y_i) - \frac{1}{r^2} \sum_{\mathbf x \in \Omega_r(w)} G_1^{\rm sm}(x_1, x_1 + r/2) G_2^{\rm sm}(x_2, x_2) G_3^{\rm sm}(x_3, x_3)$$
（注：展开 A7 的两项中，含 $+\mathbf e = (r/2,0,0)$ 的项因 $|x_1| \le r^{3/8+\varepsilon}$ 使 $|x_1 - t_1 + r/2| \ge r/4 \gg r^{3/8+\varepsilon}$，核 $G_1^{\rm sm}$ 超多项式衰减为 $O_A(r^{-A})$）。
对一切物理短盒点 $|x_i|, |y_i| \le \frac{r}{32 R_r} \asymp H$，滑窗分解中每个区间长度 $\le 8 L_* \le R_r$ 上相位振荡 $|8 b x_i / r| \le 1/4$，故 $G_i^{\rm sm}(x_i, y_i) \asymp R_r^2 > 0$ **严格为正实数**；对一般 $\mathbf x, \mathbf y$，滑窗积分亦保证在对称对 $(\mathbf x, \mathbf y) + (\mathbf y, \mathbf x)$ 上实部非负：
$$\sum_{\mathbf t \in \mathcal N_r} \widetilde{U}_{L_*}^{\rm sm}(\mathbf t) \gg \frac{R_r^6}{r^2} \, \#\bigl\{ (\mathbf x, \mathbf y) \in ([-c H, c H] \cap \mathbb Z_{\rm odd})^3 \times ([-c H, c H] \cap \mathbb Z_{\rm odd})^3 : \mathbf x \neq \mathbf y,\ F(\mathbf x) \equiv F(\mathbf y) \equiv w^3 \pmod r \bigr\}. \tag{25}$$
**定量结论**：在顶导子 $r = Q \asymp H^{8/3},\ R_Q \asymp Q^{5/8}$ 处，外因子为 $R_Q^6 / Q^2 \asymp Q^{7/4}$。因此，要求近物理带符号和不超过 $Q^{17/8 - \eta}$（对应 $\sigma < 1/6$）或 $Q^{101/50}$（对应 $\sigma = 2/75$），在数学上**不存在跨模式 $\mathbf t$ 的正负号相消可用**，而与直接证明模 $Q$ 短盒点计数满足 $N_Q(w^3; c H) \ll H^{1/2 - \eta'}$ 或 $H^{9/25}$ 严格等价。

---

#### 障碍定理 II（多维 Weyl–van der Corput $2^k$ 凸性极限与一阶二维折叠奇点）
1. **$2^k$ 差分凸性下限**：在顶导子频率盒 $B \subset [-R, R]^3$（体积 $V = R^3 = r^{15/8}$）上，对任意 $k \ge 1$ 次迭代 Cauchy–Schwarz 差分格式（产生 $|S_B|^{2^k}$ 并对 $k$ 个三维移位参数取模），即便每个非零移位上的 $k$ 阶差分三维和均达到最优平方根界 $O(V^{1/2}) = O(r^{15/16})$，对角与非对角平均给出的上界仍满足
   $$|S_B| \gg V \cdot \bigl(V^{-1/2}\bigr)^{2^{-k}} = r^{\frac{15}{8}\left(1 - 2^{-k-1}\right)}. \tag{26}$$
   对 $k = 1$ 有 $\frac{15}{8}\cdot\frac{3}{4} = \frac{45}{32} = 1.40625$；对 $k = 2$ 有 $\frac{15}{8}\cdot\frac{7}{8} = \frac{105}{64} = 1.640625$。二者均严格大于任意全局正收益阈值（$\sigma < 1/6$）所需的 $r^{17/16} = r^{1.0625}$（至少超出 $r^{11/32}$）。
2. **一阶二维向量差分的折叠奇点（Airy Fold Curve）**：对引理 C-2D-0 的 $f_{\boldsymbol\sigma}(x, y)$ 及本原二维向量 $\tilde{\mathbf a} = (\tilde{a}_1, \tilde{a}_2) \in \mathbb Z^2 \setminus 2\mathbb Z^2$，归一化一阶向量差分 $G_{2^\mu \tilde{\mathbf a}}^{(1)}(x, y) := 2^{-\mu}[f_{\boldsymbol\sigma}(x + 2^\mu \tilde{a}_1, y + 2^\mu \tilde{a}_2) - f_{\boldsymbol\sigma}(x, y)]$ 的三次齐次主部 Hessian 为
   $$M_3(\tilde{\mathbf a}) = 2^{41} \begin{pmatrix} u_{30}\tilde{a}_1 + 4 u_{21}\tilde{a}_2 & 4 u_{21}\tilde{a}_1 + 4 u_{12}\tilde{a}_2 \\ 4 u_{21}\tilde{a}_1 + 4 u_{12}\tilde{a}_2 & 4 u_{12}\tilde{a}_1 + 2 u_{03}\tilde{a}_2 \end{pmatrix}, \qquad u_{ij} \in \mathbb Z_2^\times.$$
   其行列式二次型 $Q_{\det}(\tilde{a}_1, \tilde{a}_2) := 2^{-82}\det M_3(\tilde{\mathbf a}) = A \tilde{a}_1^2 + B' \tilde{a}_1 \tilde{a}_2 + C' \tilde{a}_2^2$ 的系数满足 $v_2(A) = 2,\ v_2(B') = 1,\ v_2(C') = 3$，故判别式 $\Delta_{\det} = B'^2 - 4 A C' \in 4(1 + 8\mathbb Z_2)$ 在 $\mathbb Q_2$ 中为平方数，$Q_{\det}$ 在 $\mathbb Z_2[\tilde{a}_1, \tilde{a}_2]$ 中分裂为两个一次线性因子。当 $(\tilde{a}_1, \tilde{a}_2)$ 落入满足 $v_2(Q_{\det}(\tilde{a}_1, \tilde{a}_2)) \ge 11$ 的正密度扇区（在 $|\mathbf h| < D$ 中占 $\asymp D^2$ 个移位向量）时，精确 Hessian 行列式 $\det \nabla^2 G_{2^\mu \tilde{\mathbf a}}^{(1)}(x, y)$ 与 $m+n\ge 4$ 高阶项（赋值 $52$）发生抵消，在 $\mathbb Z_2^2$ 内产生一维零行列式折叠奇点曲线，破坏一致 $O(q)$ 完整和界。这从反面证明定理 C-2D-2 的十字交叉差分是唯一全局无奇点的二维差分形式。

---

#### 障碍定理 III（$\mathbb Q(\sqrt[3]{2})$ 唯一分解基准界与稀疏纤维伪反例饱和）
1. **无条件直接整数表示数界 $\theta = 1$**：对任意奇数 $t \in \mathbb Z$ 及 $H \ge 2$，若 $(x, y, z) \in ([1, H]\cap\mathbb Z)^3$ 满足 $x^3 + 2y^3 + 4z^3 = t$，固定任意 $z \in [1, H]$，令 $m = t - 4z^3$。因 $t$ 奇，必有 $m \equiv 1 \pmod 2 \implies m \neq 0$，且 $|m| \le |t| + 4H^3 \ll H^3$（若 $|t| > 7H^3$ 则 $R_F(t;H) = 0$）。在纯三次域 $K = \mathbb Q(\theta)$（$\theta = \sqrt[3]{2}$，整数环 $\mathcal O_K = \mathbb Z[\theta]$ 为主理想整环，类数 $h_K = 1$，单位群由 $\pm 1$ 与单个基本单位 $\varepsilon_0 = \theta - 1$ 生成）中：
   $$x^3 + 2y^3 = N_{K/\mathbb Q}(x + y\theta) = m \neq 0.$$
   范数为 $|m|$ 的主理想 $(\alpha) \subset \mathbb Z[\theta]$ 个数不超过 $\tau_3(|m|) \ll_\varepsilon H^\varepsilon$。在每个伴随类 $\alpha = \pm \alpha_0 \varepsilon_0^k$（选标准代表元使全嵌入满足 $|m|^{1/3} \ll |\sigma_i(\alpha_0)| \ll |m|^{1/3}$）中，由 $x, y \in [1, H]$ 知实嵌入 $|x + y\theta| \le 3H$ 且复共轭嵌入 $|x + y\omega\theta| \le 3H$，结合乘积等于 $|m| \ge 1$ 得每个嵌入模长 $\ge (3H)^{-2}$，故 $|k| \ll \log H$。每个固定 $z$ 至多有 $O_\varepsilon(H^\varepsilon)$ 个解 $(x,y)$，对 $z \in [1, H]$ 求和无条件给出：
   $$R_F(t; H) \ll_\varepsilon H^{1 + \varepsilon}. \tag{27}$$
   若保留 `EXP_GEN3_FINAL_01` 第二节提取的稀疏纤维 $U \subset [1, M]\cap\mathbb Z_{\rm odd}$（$|U| \le N,\ M \asymp N^2$），对 $z \in U$ 求和直接给出 $\#\{(u,v,z)\in U^3 : F(u,v,z) = t\} \ll_\varepsilon |U| M^\varepsilon \le M^\varepsilon N^1$，恰停留在下界 $N^{1 - 28\delta - o(1)}$ 的临界点 $\delta = 0$（对应 $\theta = 1/2$）。
2. **连续统 Sidon 伪反例饱和**：取奇素数 $p \asymp N$，$M = 2p^2 \asymp N^2$，实数集 $\tilde{A}_{\mathbb R} = \{ (p^4(2pi + (i^2 \bmod p)))^{1/3} : (p+1)/2 \le i < p \} \subset [M/2, M]$ 的立方集 $B' = \tilde{A}_{\mathbb R}^3 \subset \mathbb Z$ 满足 $|B'| \asymp N$、$|7B'| \ll N^2$，且任意固定 $z \in \tilde{A}_{\mathbb R}$ 后 $u^3 + 2v^3 = t - 4z^3$ 在 $\tilde{A}_{\mathbb R}^2$ 上至多 $2$ 解，但由抽屉原理仍存在奇数（缩放后）$t$ 使 $\tilde{A}_{\mathbb R}^3$ 上的解数 $\gg |B'|^3 / |7B'| \asymp N^1 = M^{1/2}$。因此，任何不深入利用端点真整数性在 $H$ 尺度上突破 $\theta < 1/2$ 的纯加性组合与二元切片除数界论证，逻辑上均无法获得 $\delta_{\rm net} > 0$。

---

## 4. 精确指数账本、退化分支与全局消费关系

### 4.1 二维十字差分与导子支付精确指数账本

| 项目 | 旧基线（Revision 10/11 Window C） | 本轮新无条件结果（Carbon） | 净变化 / 状态 |
|---|---:|---:|---|
| 显式相位驻点变量维数 | $1$ 维（仅 $m_3$） | **$2$ 维横向 $(m_2, m_3)$** | 升维突破单切片限制 |
| 归一化曲率精确二进赋值 | $v_2(24 c_4) = 47$ | **$v_2(\det M_4) = 115$（$\det \widetilde{M}_4$ 赋值 $3$）** | 精确因式分解 (14)，零折叠奇点 |
| 不完全和适用最大频率半径 | $L \le r^{4/9} \approx r^{0.4444}$ | **$L \le r^{2/3} \approx r^{0.6667}$** | **覆盖顶导子半径 $r^{5/8} = r^{0.625}$** |
| 二维横向盒 $(I_2 \times I_3)$ 估计 | $r^{1/14+\varepsilon} L^{12/7}$（外乘 $L$） | **$\min\bigl(r^{1/10+\varepsilon} L^{8/5},\ r^{1+\varepsilon}\bigr)$** | 全尺度一致改善 |
| 单导子归一化 Fejér 界 $|T_r(w)|/r$ | $r^\varepsilon r^{25/14} H^{-19/7}$（限 $r \le H^{9/5}$） | **$r^\varepsilon \min\bigl(r^{17/10} H^{-13/5},\ r H^{-1}\bigr)$（全 $r \le Q$）** | 消除适用上限，全导子有效 |
| 阶段目标（预算 $2/75$）低导子截止 | $a_1 = \frac{2878}{1875} \approx 1.534933$ | **$a_2 = \frac{394}{255} \approx 1.545098$** | **净推进 $+\frac{108}{10625}$** |
| 旧截止 $a_1$ 处归一化指数与余量 | $\frac{2}{75}$（余量 $0$） | **$\frac{88}{9375}$（严格正余量 $\frac{54}{3125}$）** | 严格幂次节省 |
| 任意正收益（$\sigma < 1/6$）低导子覆盖 | $a < \frac{407}{250} = 1.628$（受 $9/5$ 限制内为 $\frac{14}{25}\cdot\frac{121}{42}=\frac{242}{150}=1.6133$） | **$a < \frac{83}{51} \approx 1.627451$** | 拓宽全局正收益低导子区 |
| 顶导子 $r = Q \asymp H^{8/3}$ 无条件界 | 平凡界 $H^{7/3}$（外推非法值 $H^{43/21}$） | **$H^{5/3} (\log H)^2$（全盒 $r^{13/8}(\log r)^2$）** | 顶导子无条件降阶 $2/3$ |
| 实际全局八阶矩指数收益 $\delta_{\rm net}$ | $0$ | **$0$** | 诚实计账，未破 $\sigma < 1/6$ |

### 4.2 退化分支核查表

| 退化分支 | 处理机制 | 状态 |
|---|---|---|
| 第一坐标偶本原频率（$2\mid m_1$） | 半周期平移 $x_2 \text{ 或 } x_3 \mapsto +r/2$ 精确反号为零 | 已精确包含 |
| 非平方二进比值或错误 $2$-进赋值层 | 引理 C-2D-0 第 1 款驻点筛精确为零 | 已精确包含 |
| 模近径向与有理平方方向 $\mathcal E$ | 未作任何人工剔除，完整保留在 $(x, y)$ 区间和与 Fejér 和内 | 完整保留 |
| 第一次/第二次十字差分零移位对角 | 式 (17) 完整保留 $D_2^{-2} + D_1^{-1}$ | 已严格支付 |
| 移位乘积高二进赋值（含 $\nu \ge j$ 整除 $r$） | $\sum_{h<D} 2^{v_2(h)} \ll D\log(2D)$ 及 $q_{a,b} = \max(1, r/2^\nu)$ 统一覆盖 | 已严格支付 |
| 有限小导子（$j < 40$）与 $r \le 4H$ | 小 $j$ 由 $|K_r|\ll 1$ 吸收进常数；$r \le 4H$ 时 $P_r \le 1$ 无奇 $m_1$ 故恒为零 | 已严格支付 |
| 远物理模式与 31 个非零最高位模式（光滑返回） | 定理 C-DUAL-1 泊松求和与反周期合并，超多项式衰减 $O_A(r^{-A})$ | 已严格支付 |
| 高导子近物理主瓣（$r_2 < r \le Q$） | 受障碍定理 I & II 制约，需跨 $m_1$ 非平凡三维非凸抵消 | **OPEN (`SFR-HIGH-CARBON`)** |

### 4.3 全局消费关系

1. **直接 Fejér 返回链（更新后最小未证叶）**：
   $$\text{定理 C-2D-3（已证 } r \le r_2\text{）} \ +\ \text{未证叶 } \max_{\substack{r\mid Q,\ r > r_2 \\ w\text{ odd}}} \frac{|T_r(w)|}{r} \ll_\varepsilon H^{\sigma+\varepsilon}\ \left(\sigma < \frac{1}{6}\right)$$
   $$\Longrightarrow\ R_F^{\rm odd}(t; H) \ll_\varepsilon H^{\frac{1}{3} + \sigma + \varepsilon} \Longrightarrow\ E_{4, X^3}(A) \ll_\varepsilon M^\varepsilon N^{6 - \delta_{\rm net}}, \qquad \delta_{\rm net} = \frac{1}{84} - \frac{\sigma}{14} > 0.$$
   特别地，当 $\sigma = \frac{2}{75}$ 时给出纯立方阶段里程碑 $\delta_{\rm net} = \frac{1}{100}$（即 $E_{4,X^3}(A) \ll_\varepsilon M^\varepsilon N^{599/100}$，同时覆盖既有认证仿射立方子类 $b^2 = 3ac$，不声称一般三次多项式）。
2. **光滑包络等价返回链**：用定理 C-DUAL-1 的 $T_r^{\rm sm}(w)$ 替代 $T_r(w)$ 具有完全相同的全局消费结论，且在单导子色散分析中免除全部远物理模式与非零最高位退化模式负担。

---

## 5. 结构化交付登记

```yaml
batch: CMR-CARBON-INDEPENDENT-RETURN-01
baseline_revision: 11
expert: Carbon
outcome: SUBSTANTIAL_CONSUMABLE_ADVANCE_WITH_BARRIER_CLOSURE
audit_status: AWAITING_INDEPENDENT_AUDIT

submitted_unconditional_theorems:
  - Lemma_C_2D_0_bivariate_stationary_local_constancy
  - Theorem_C_2D_1_nondegenerate_2D_complete_sum_and_top_conductor_bound
  - Theorem_C_2D_2_bivariate_cross_difference_curvature_rigidity
  - Theorem_C_2D_3_fejer_conductor_cutoff_394_over_255
  - Theorem_C_DUAL_1_smooth_autocorrelation_envelope_far_mode_elimination
  - Barrier_Theorems_I_II_III_positivity_convexity_and_anisotropic_norm_limits

conductor_cutoff_stage_target:
  previous_revision_11: 2878/1875
  new_carbon: 394/255
  net_cutoff_gain: 108/10625
  old_cutoff_new_exponent: 88/9375
  old_cutoff_strict_margin: 54/3125

conductor_cutoff_any_positive_gain_sigma_lt_1_over_6:
  new_carbon_upper_limit: 83/51

top_conductor_Q_unconditional_bound:
  normalized_T_Q_over_Q_exponent_in_H: 5/3
  box_S_B_exponent_in_r: 13/8
  cross_difference_applicable_radius_in_r: 2/3

remaining_open_leaf:
  name: SFR-HIGH-CARBON
  conductor_range: "2^floor((394/255)*log2(H)) < r <= Q"
  stage_target_bound: "H^(2/75 + epsilon)"
  positive_gain_threshold: "H^(sigma + epsilon) with sigma < 1/6"
  uniform_in_odd_w: true
  proved: false

target_exponent_gain: 0
conditional_target_exponent_gain: 1/100

modular_near_radial_retained: true
local_workspace_files_read: false
local_workspace_modified: false
project_database_modified: false
other_experts_invoked: false
Lean_formalization_performed: false
numerical_experiments_claimed_as_proof: false
automatic_continuation: false
```

# END CARBON_INDEPENDENT_RETURN_01
