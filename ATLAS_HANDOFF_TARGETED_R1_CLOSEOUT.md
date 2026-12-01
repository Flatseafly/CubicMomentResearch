# ATLAS\_HANDOFF\_TARGETED\_R1\_CLOSEOUT — 专家 3（Atlas）集中攻坚交接包

- **批次与状态**：`CMR-EXP-FINAL-TARGETED-R1-CLOSEOUT-20261201` (`HANDOFF_READY_PENDING_USER_AUTHORIZATION`)  
- **使用约束**：本交接包仅供**用户明确授权后**启动一次集中 Atlas 攻坚；未授权前严禁自动调用。禁止索要或读取历史 60 轮记录或无关冻结分支；禁止将未证假设或条件收益计为无条件收益。

## 1\. 精确定义与唯一主靶心：`D3_SFR_HIGH_001`（`OPEN_PRIORITY_EXPERT_CANDIDATE`）

- **作用域**：仅纯立方 \$P(X)=X^3\$ 及 \$b^2=3ac\$ 固定仿射三次子类；\$M \\asymp N^2\$，\$H \= M\$。  
- **冻结参数与权重**（严禁擅自改换归一化）：  
  - \$Q \= 2^{\\lfloor (8/3)\\log\_2 H\\rfloor}\$，\$r\_0 \= 2^{\\lfloor (1741/1140)\\log\_2 H\\rfloor}\$，\$J \= \\lfloor Q/(4H)\\rfloor\$。  
  - \$W(x) \= \\frac{4}{J^2} \\left\|\\sum\_{0\\le a\<J} e\_Q(ax)\\right\|^2 \\ge 1\$ 于 \$\[1, H\]\$；\$\\omega\_r(m) \= \\left(1 \- \\frac{Q\|m\|}{rJ}\\right)\_+\$。  
  - \$\\Omega\_r(w) \= {(x,y,z)\\bmod r : x,y,z\\text{ 均奇},\\ F(x,y,z)=x^3+2y^3+4z^3 \\equiv w^3\\pmod r}\$；对至少一奇坐标的本原 \$\\mathbf m\$，\$K\_r(w;\\mathbf m) \= r^{-1}\\sum\_{\\mathbf x\\in\\Omega\_r(w)} e\_r(\\mathbf m\\cdot\\mathbf x)\$（其余置 \$0\$）；\$T\_r(w) \= \\sum\_{\\mathbf m\\in\\mathbb Z^3} \\left(\\prod\_{i=1}^3 \\omega\_r(m\_i)\\right) K\_r(w;\\mathbf m)\$。  
- **唯一主靶心 `D3_SFR_HIGH_001`（未证）**： \$\$\\max\_{\\substack{r\\mid Q,\\ r \> r\_0\\ w\\bmod r\\ \\mathrm{odd}}} \\frac{\|T\_r(w)\|}{r} \\ll\_\\varepsilon H^{2/75 \+ \\varepsilon}.\$\$

## 2\. 专家 3 已认证全局返回链

- `D3_SFR_HIGH_001`（主靶心）+ `B1`（低导子支付）+ `C2`（一致幂等价）\$\\implies\$ `SFR`：\$1/4 \+ \\sum\_{r\\mid Q, r\\ge 2} T\_r(w)/r \\ll\_\\varepsilon H^{2/75+\\varepsilon}\$ \$\\implies\$ 奇正整数 \$F(x,y,z)=t\$ 表示数 \$\\ll\_\\varepsilon H^{9/25+\\varepsilon}\$ \$\\implies\$ 联合 7 重和集提取下界 \$N^{1-28\\delta-o(1)}\$ 排除 \$\\delta \< 1/100\$，条件达成纯立方临界阶段目标 \$E\_{4,P}(A) \\ll\_\\varepsilon M^\\varepsilon N^{5.99}\$。

## 3\. A 窗已证高赋值色散工具及 A8 修复（均已独立审计）

- **A1–A7（已证）**：本原投影等价于第一坐标奇性投影（\$j\\ge 2\$）；三维差分（\$R=r^{5/8}, L=\\lfloor r^{3/5}\\rfloor\$，外因子 \$R^3/L^3 \\asymp r^{3/40}\$）后，对角项 \$r^{39/20}\$、整数径向 \$r^{73/40}\$（乘外因子后 \$r^{19/10}\$）、偶 \$t\$ 且最小 \$v=\\min\_i(v\_2(t\_i)+i-1) \\le j-2\$ 须恰两次出现；\$4\\le v\\le j-2\$ 得 \$\|H\_r\| \\ll r^2 2^v\$，高位驻点 \$l\\ge 3\$ 得 \$\|H\_r\| \\ll r^3 2^{-2l}\$；高赋值扇区 \$v \\ge 3j/4\$ 总和 \$\\ll\_\\varepsilon r^{77/40+\\varepsilon}\$（乘外因子后平方指数 \$2\$）。  
- **A8 修复与 A9（已证）**：`A8` 限 \$j \\ge 4\$（或偶平移 \$t\$）；保留小模数反例 \$r=8, t=(0,0,1), a=(8,0,0), w=1\$（实际相关 \$H=0\$，原 RHS \$=64\$），有限小模数由常数吸收。`A9` 要求 \$s=r/2^u \\ge 2\$ 且 \$a'\$ 本原。

## 4\. B 窗低导子支付及单导子 Fourier 结构（均已独立审计）

- **B1–B2（已证）**：结合专家 3 小盒与局部四次 Taylor \$v\_2=44\$，证明 \$\|T\_r(w)\|/r \\ll\_\\varepsilon r^\\varepsilon (r^{79/40}/H^3 \+ r^{19/10}/H^{23/8} \+ r^{13/8}/H^{5/2})\$，将低导子截止推进至 \$r\_0 \= 2^{\\lfloor (1741/1140)\\log\_2 H\\rfloor}\$，且 \$\\sum\_{2\\le r\\mid Q, r\\le r\_0} \|T\_r(w)\|/r \\ll\_\\varepsilon H^{2/75+\\varepsilon}\$。  
- **B2–B4（已证）**：\$S\_r \= \\gamma r C\_r \\ge 0\$，\$S\_{r/2}=(S\_r(t)+S\_r(t+r/2))/2\$（\$r\\ge 4\$；\$S\_1=1/4, T\_2=0\$），\$D\_r \= T\_r/r\$；跨导子在均匀奇 \$t\$ 上正交，碰撞方差 \$\\mathbb E\_{\\rm odd}\[D\_r^2\] \= \\gamma^2 r \[L\_r(0)-L\_r(r/2)\] \\ge 0\$；纯三次域 \$\\theta^3=a^2 b\$ 给出粗上界 \$S\_Q \\ll H^{1+\\varepsilon}\$（远弱于 \$H^{2/75}\$）。

## 5\. C2 一致指数等价与 C 窗主要对抗证据（均已独立审计）

- **C2（已证）**：\$0 \\le S\_r \\le B := \\max\_w S\_Q\$，\$B \\le B\_{\\rm abs} := \\max\_w (1/4 \+ \\sum \|T\_r\|/r) \\le 1/4 \+ (\\log\_2 Q) B\$。一致奇乘子上确界下，带符号 `SFR` 与绝对值版本在幂指数意义等价；结合 `B1`，`D3_SFR_HIGH_001` 与 `SFR` 等价。  
- **C1, C3–C4 及对抗证据**：`C1` 给出物理空间半模卷积恒等式 \$\\sum\_{\\mathbf m\\in B} K\_r \= \[C\_B(t)-C\_B(t+r/2)\]/(2r)\$；`C3` 排除 \$F\$ 上非恒定 \$\\mathbb Q\[s\]\$ 多项式曲线；`C4` 控原点窗单条连续直线为 \$O(1+r^{1/24})\$。有限扫描（\$j\\le 20\$）中心盒比值升至 `3.33329`（局限于局部聚集，**非**渐近反例），`SFR` 扫描（\$H\\le 128, Q\\le 2^{18}\$）未见异常增长。

## 6\. 可选合法返回路径（`OR` 关系，不与主靶心同时强制）

- **`D3_LV`（`OPEN_ALTERNATIVE_SUFFICIENT`，未证）**：\$C\_{\\rm low} \\ll\_\\varepsilon r^{389/200+\\varepsilon}\$（\$2\\le v \< 3j/4\$，恰二最小，偶 \$t\$，带符号单侧）\$\\implies D\_{0.01} \\implies \\mathrm{SFR}\$。  
- **直接整数计数 \$R\_F(t;H)\$** 或合法替代正权（须完整认证返回 \$H^{9/25+\\varepsilon}\$ 且覆盖全部奇 \$w\$）。

## 7\. 禁止重复的旧机制与复算附件索引

- **禁止重开**：`PureInterConductorCancellation_NoUniformPowerAdvantage`（`STOP_LOSS`：禁止指望纯跨导子符号抵消带来额外固定幂收益，但不否定单导子内部抵消或 `SFR`）；抽象鞅尖峰 `B30`；`O`/`J`/`LMCRC`/`TTCN`/`B2`/`A3`/`Track B`。  
- **原稿与复算附件**：  
  - 专家 3 原稿：`Rounds/EXP_GEN3_FINAL_01_Expert3_D3_BFC.md`  
  - 先前证据：`Experiments/EXP_GEN3_FINAL_01_AUDIT_EVIDENCE/`  
  - 本轮独立复算证据：`Experiments/TARGETED_R1_AUDIT_EVIDENCE/`（含 `replay_A/B.py`、`C/*`、`independent_gate2.py` 及全部 stdout）

## 8\. 状态分类明示（严禁混淆）

- **已证工具**：专家 3 原稿（提取、驻点、\$r^{27/80}\$ 小盒、\$E\$ 剔除 \$r^{15/16}\$、横向 Hessian）；A1–A9（含 A8 \$j\\ge 4\$ 修复）；B1–B4；C1–C4。  
- **未证假设**：`D3_SFR_HIGH_001`（主靶心）、`D3_LV`（备选）、`D_0.01` / `SFR`。  
- **条件收益**：`1/100`（仅在 `D3_SFR_HIGH_001`、`D_0.01`、`SFR` 或 `D3_LV` 成立时成立）。  
- **实际无条件收益**：`target_exponent_gain = 0`（`Lean_Additions = FROZEN`）。