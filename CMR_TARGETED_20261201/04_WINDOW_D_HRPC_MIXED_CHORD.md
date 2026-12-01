# Window D — HRPC 完整弱化弦能量
批次 CMR-EXP-FINAL-TARGETED-R1-20261201。你是独立数学研究窗口 D，普通 GPT Chat 一次性定向工具开发。只读本任务书、专家4原稿 https://docs.google.com/document/d/1Jin4u_wiX6FZWIhapthlHRp8CeGNwldu/edit 及下列公开源码/必要文献。原稿有审计纠偏，以本任务书冻结靶心为准。禁止读同批未审输出、写项目文件、调用 Carbon 或恢复旧路线。

## 冻结目标（第一阶段而非更强原假设）
P(X)=aX³+bX²+cX+e 固定整数 a≠0，A⊂[1,M]∩Z，N=|A|，全高度 E4≪_{P,ε}M^εN^5.99。符号调整后 a>0，z=3ax+b, κ=9ac−3b², F(z)=z³+κz, 27a²P(x)=F(z)+C_P。剔除 O_P(1) 异常点，z0=2|κ|+10，F 在 z>z0 严格递增。Z={z1<…<zn}⊂[z0+1,M']∩Z，M'≍_P M。n≤1 定义 L=0。
固定 h≥1，d_i=F(z_{i+h})−F(z_i)>0, 1≤i≤n−h，w_h(d)=#i:d_i=d。
L_F(Z;H)=max_{1≤h≤min(n−1,H)} ||w_h*w_h||_2²，四弦能量，不是原八阶矩。唯一主目标 **HRPC-S1**：H=ceil(Cn^(101/300))，L_F(Z;H)≪_{κ,ε}(M')^ε n^(199/75)，对所有真实整数 Z、全部高度一致，C 为适当固定绝对常数（可取8；不得无预算缩短跨度）。
此前原 T4(0.1) 要 H=ceil(8^(1/3)n^(83/240)), L≤M'^ε n^(77/30)，修复后条件 δ=3/80；原 δ=1/20 不成立。T26(0.1) standby，不是本窗目标。
已审计秩分割：富度 r 的四元和值层 X_r，q=floor((r/8)^(1/3))，连续指标轴 q 段长≤ceil(n/q)，≤4q³ 条严格单调链，每个 t 每链至多一盒，抽屉给≥r|X_r|同盒互异对。非零弦重数≪M'^ε；混合 k=2,3,4 用 Hölder 得高层 r²|X_r|≪M'^ε[n⁴r^(−1/3)L+n^(9/2)L^(1/2)+n^(17/3)]，实际跨度须≤H。设 β=1/300,γ=1/75，固定富度截断 r*=8(ceil(n/H)+1)³≍n^(2−3β)。低层≤n^(6−3β)，高层四弦 n^(6+β−γ)，三弦 n^(35/6−γ/2)，双弦 n^(17/3)。前两者均599/100，其余更低；二进层及有限异常点吸收至 M'^ε。即 HRPC-S1→任意固定整数三次阶段目标。假设未证，无条件收益0。

## 已有局部工具与边界
u_i=z_{i+h}−z_i>0, v_i=z_{i+h}+z_i>0（v_i严格递增），4d_i=u_i(3v_i²+u_i²+4κ)。对 u_i∈[U0,2U0),v_i∈[V0,2V0) 的指标块 I，m=|I|, 𝒰={u_i:i∈I}，已证 E_chord(I)≪M'^ε min{|𝒰|²m²,m³}，m≤min(n,V0,2hV0/U0)。同 u 由二平方和除数界，望远镜严格。二进块经 L4 Minkowski 合并，固定对数损失可吸收。大步长翼只在实际高度预算下成立，不能假定 M'≍n² 宣称全高度覆盖。若先证临界版必须注明作用域并给出新覆盖链。中频不必下降反链：z_i=n²+in+i(i−1)/2 时 h=1，u_i=n+i,v_i 均递增。小倍增不推出物理窄窗，Dilworth 不免费处理混合能量。实数弦模型 Ω(n³) 仅排除可原样推广的实模型证明。

## 唯一任务
发展不同 u 切片间的真实整数算术耦合：4d_i=u_i q_i 的近邻/乘积色散、固定步长混合二次型和、保序 v_i 与秩 h 的联合约束。先核算明确局部估计能否消费 HRPC-S1（199/75），再具体证明。可提出更弱充分条件（例如直接高富度层所需混合平均），但须先严证完整返回、全部相关 h/退化/高度与同一真实 Z，不能等价改名。禁止仅重复同 u 切片、凭空放置 GAP/反链、忽视混合项或继续原2.92反链目标。允许严格反例推翻 HRPC-S1，区分原 E4 反例。

## 指定公开源码（只读）
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/OscillatoryIntegralSmoothingKit.lean （75efc09418bbb0fc19a43936b02ae235d8209a52；card_closePairSet_le,bilinear_nearDiag_mass_le）
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/PolynomialEnergyKit.lean （4965bfb1a72329ea4d84b6fb451707696581b6bc；poly_diff_kernel_card_le,eisenstein_norm_pairs_card_le）
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/QuadraticStructuralDecompKit.lean （db48a7953ff2c932157eb66dd33fc5e5d276465c；heavy_divisor_fiber_peeling）。普通乘积近邻不含真实秩耦合，Eisenstein 范数与任意二次型不可混用。记录实际 blob SHA 与适用条件。

## 交付
当前聊天 TARGETED-R1 — WINDOW D 开始，END TARGETED-R1 WINDOW D 结束。完整证明、精确指数账本、作用域、退化、反例、实际源码+stdout（如有）、最少待证叶。四选一 PROVED_CONSUMABLE/PARTIAL_CONSUMABLE/RIGOROUS_OBSTRUCTION/STOP_NO_PROGRESS。没有完整无条件链则 target_exponent_gain=0。不得自行入库或续轮。BEGIN WINDOW D.
