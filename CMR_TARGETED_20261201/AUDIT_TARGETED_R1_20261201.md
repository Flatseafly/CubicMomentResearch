# CMR-EXP-FINAL-TARGETED-R1-20261201 — 独立终审与关闭指令

日期：2026-12-01（Asia/Taipei）；基线 revision 7。角色：独立审计/项目管理，不继续数学研究，不修改网盘、仓库或 Lean 工程。建议后继快照 CMR-EXP-FINAL-TARGETED-R1-CLOSEOUT-20261201（revision 8 仅为基于已核验 rev7 的建议，不是已发布事实）。

## 0. 裁决与边界

`PARTIAL_CONSUMABLE_WITH_SCOPE_REPAIR / GLOBAL_TARGET_OPEN / TARGETED_R1_CLOSED / FREEZE_REGULAR_PROOF_MODE`。
四窗 A/B/C/D 均为 PARTIAL_CONSUMABLE。C 另有严格方法障碍（并非 D 或 SFR 的反例）。无条件 target_exponent_gain=0，阶段 5.99、最终 N^5、Track B 全局返回均未证。D3-BFC 条件收益 1/100（D0 仍条件 1/84），HRPC-S1 条件 1/100；旧 T4 3/80、T26 1/2500 仍 standby，T26 保守限制在已核验的临界提取作用域。D3 只覆盖纯立方及 b²=3ac 固定整数三次子类，临界 M~N²；HRPC-S1 的直接秩分割返回覆盖任意固定整数三次及全部高度。不得混淆条件收益、局部预算、实际全局收益。无严格渐近反例推翻原始整数目标。四窗一轮预算已用完，不重开、不自动续轮。建议 Atlas 下一次唯一主攻高导子 SFR'，必须经用户明确授权并以实际额度为准。Carbon 保留给用户其他工作，不调用。历史 O/J/LMCRC/TTCN/B2/A3/Track B 仍冻结，Lean 新增冻结。

## 1. 证据来源及 revision 7 完整性

原始输出（实际下载完整 Markdown，起止标记完整）：
- A: https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view
- B: https://drive.google.com/file/d/1WyCaUXFUAvOunlPI4TJbhmf98dsTgdD6/view
- C: https://drive.google.com/file/d/1WOCewVzihB4Z9bMJw6QDavmfuQ63JeXW/view
- D: https://drive.google.com/file/d/1RqRpRDwDazUSU481CUIOI8zhU5iVBV6Q/view
- 任务包 https://drive.google.com/drive/folders/17onsengIIM0IdwhdVJa_czOVrK__mxIc
- Expert3 https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit
- Expert4 https://docs.google.com/document/d/1Jin4u_wiX6FZWIhapthlHRp8CeGNwldu/edit
- manifest https://drive.google.com/file/d/1lB92oLgnzZjWzZw98k40-BnCoKMcfaQU/view
- THEOREMS https://drive.google.com/file/d/1owJIUMQshe2KYkjIK4bYJvfBUh0koSX7/view
- DEPENDENCIES https://drive.google.com/file/d/1udTUluLDyLzQSVSLHCD5lg13GXIqp1vh/view
- ZIP https://drive.google.com/file/d/1JCOVgMdiwz64AzIFYHaUYw5ZX912vIMt/view

ZIP 200500 bytes, SHA-256 `7809e04d9a55bb1e2386866c4f62d56168b8f80007e8999ef379a1cdefbe5d76`，匹配外部 manifest。29/29 core hashes 一致，ZIP CRC 无错误。THEOREMS 独立 JSON 与归档字节一致（85 unique IDs），DEPENDENCIES 同（59 unique nodes, 56 edges），无悬空 from/to 或 theorem dependencies，所有记录 target_exponent_gain=0。外部与内部 manifest 除自引用 archive_sha256（内部空）一致。00、01–04、05 任务包和两份专家原稿 8/8 与 ZIP 对应文件 byte-equal。06 evidence ZIP 七个成员与 rev7 副本 byte-equal，6/6 manifest 内成员 hash/size 一致。未对全部旧定理重审，不保证85记录全部是独立已证定理；其中有条件归约/障碍/数值记录。A/B/D 所报 blob SHA 与冻结任务书及先前已查源码一致；本轮未重新编译外部 Lean、未认证实时 main SHA、未审计四窗隔离访问日志。原稿文本提取缺公式的情况以已核验原始 Markdown、冻结定义补足。四窗自述未读同批产出并非独立访问日志证据。

历史 metadata 修复：
1. Audit_HRPC_ImprovedHighMomentClosure 原始 gamma_s 应 (64/3)s+4（专家4原稿5.2节及代码），不是 (56/3)s+4；优化 gamma_s'=4s 保持。该记录及 Exp4_HRPC_HighMomentClosure、Audit_HRPC_T26_Return_1over2500 使用临界高能量提取依赖，scope 收紧为 M~N² 或明确完整高能量提取前提；不得把 all_heights 标签直接用于 T26。T4/S1 直接秩分割仍全高度。
2. Exp4_HRPC_OrderedRankPartition 的 s-dimensional 文字与 q=floor((r/8)^(1/3)), 4q³ 不匹配。四维用该式；一般固定 s≥4 用 q=floor((r/(2s))^(1/(s-1)))（小 r/边界另处置），≤s q^(s-1) 链，块长 ceil(n/q)。不更改历史快照。
3. Exp3_D3BFC_GlobalConditionalReturn 保持条件，SFR 相对 D 的盒量词更弱，但与全 w 一致的绝对值导子和在幂指数意义等价。不得把“带符号”写为新增固定幂收益。

## 2. A 窗（原文 §3–11）

A1–A7 通过；A8 限 j≥4（或偶平移）；A9 需 s=r/2^u≥2 且本原 a'；A10 通过为条件归约。A1 第一坐标奇性本原投影适用 j≥2，A2 完整三维平移 CS 后 factor R³/L³（R=r^(5/8), L=floor(r^(3/5))）。A3 完整相关 H_r=(r/2)Σ_{x∈Ω}e_r(a·x)[1_Ω(x−t)−1_Ω(x−t+e)]，约化 t 域 size r³/2，补全 factor 2/r³，符号正确。A4 偶 t、v=min_i(v2(t_i)+i−1)≤j−2，最小 v 恰好出现两次是必要条件；奇 t 消失。A5 对 4≤v≤j−2，固定一个达到最小赋值的 y/z 坐标，按模4分支比较两点，隐函数 x 差高1/2位，G 差赋值精确 k+1；模 2^(j-v) 上 O(2^(j-v)) 对，2^(2v) 提升，得 |H|≪r²2^v。不扩大到 v=2,3。A6 高位驻点 k=max(j−v,ceil(j/2)), ℓ=j−k−u；ℓ≥3 强制 a' 的 v2=(0,1,2)，单位平方根有界，|H|≪r³2^(−2ℓ)。高 v 时 normalized ≪min(1,r^-1 2^(2u))。A7 按 u 求和 ≪L³/r，W 的至少两坐标非零，Q_v=2^(j-v+2)，权质量 ≪Q_v²(R+Q_v)log³r，v≥3j/4 得总 ≪L³/r·r^(1/2)R=r^(77/40)（ε）。乘外因子 r^(3/40) 得平方指数2。A2 对角39/20，精确整数径向73/40乘外因子得19/10；径向的 O(RL²) 只针对整数共线，不能代替模近径向，也不能在 Fourier 分类中重复扣减。

A8 修复：j=3,r=8,t=(0,0,1),a=(8,0,0),w=1；v=2=j−1，t 属原 exc，两个交集空，H=0；Kraw=|Ω|/r=2，原式 RHS 绝对值 r²/2·2=64。独立整数复算通过。j≥4 时 exc t 均偶，t1=0，2^(j−2)|t2,2^(j−3)|t3；有限小模数另处理。A8 正确公式 H=σ_t(r²/2)Kraw；A9 Kraw=2^u K_s(w;a')。步长8保证 exc 非零坐标周期整倍边界删除；归纳使用 s≤r/8，盒尺寸条件 8L/2^u≤s^(5/8) 对充分大 r 成立。exc 相关预算 Aε R³r^(1/100+ε)，乘外因子平方49/25，常数可闭合（ε 预缩）。这是条件递降，不是无条件大盒估计。

A10：D3-LV 定义原文 A32，低 t 2≤v<3j/4、恰二最小、偶 t，所有 b≠0、三角权和带符号单侧。目标 C_low≪r^(389/200+ε)，加外因子3/40=101/50。D3-LV ⇒ full arbitrary box |S_B|≪r^(101/100+ε) ⇒ D_0.01（剔除已证小盒及 E） ⇒ SFR ⇒ pure cubic critical stage 5.99。D3-LV 本身未证，不宣称反向或更容易。保留全部低赋值及模近径向。

## 3. B 窗（原文 B1–B4、B-HF、B-H14）

B1/B2 低导子推进：固定 m1,m2，m3 mod 2^14，局部四次 Taylor v2=44（专家3已证）。分组 b=ceil(j/5)，q4~r^(1/5)；长度 L 的 m3 区间估计 ≪r^ε[Lr^(-1/40)+L^(7/8)r^(1/40)+L^(1/2)r^(1/8)]。L≤r^(1/5) 时中项覆盖平凡值；其余用 Weyl 对首项既约分母，不套外库额外首项高度。对 m3 三角权用层集分解，其他两维点数 O((r/H)^2)，当支撑无本原点直接0。故 |T_r|/r ≪r^ε[r^(79/40)/H³+r^(19/10)/H^(23/8)+r^(13/8)/H^(5/2)]。r=H^a，a0=1741/1140 时三项指数 739/45600,2/75,−167/9120；总低导子≪H^(2/75+ε)，点态截止227/150、旧小盒80/53。新低导子仅有局部推进，未达到 Q~H^(8/3)。

B2/B3：固定 Q,J,W, rho=W·1_odd, gamma=J³/(64Q³), C_r(t)=Σ_{x,y,z modQ:F≡t modr}prod rho, S_r=γr C_r≥0。S_r=1/4+Σ_{s|r,s≥2}T_s(w)/s，t=w³ modr；S_{r/2}=(S_r(t)+S_r(t+r/2))/2（r≥4），D_r=S_r−S_{r/2}=T_r/r，兄弟反号。r=2 用 S_1=1/4（Fejér 支撑小，T_2=0），不机械套 r≥4 平移。物理差分 W(x)−W(x+r/2) 对 r≥4 合法。A_r(a)=Σ rho(x)e_r(ax³)，S_r=γΣ e_r(−at)A_r(a)A_r(2a)A_r(4a)；本原 a 奇得到 D_r。跨导子在均匀奇 t 上正交，B23 Eodd D_r²=γ²r[L_r(0)−L_r(r/2)]≥0；对角并未消失。B-HF 是高导子 G=Σ_{r>r0}D_r 的单侧上界，与 SFR 在低导子已支付、S_{r0}≥0 下等价。B-H14 Eodd|G|^14≪H^(−7/3+ε) 足够但未证，max |G|≪H^(1/42+ε)，余量1/350；最小充分指数−172/75，不能额外记为全局收益。B31 是精确恒等式，不是十四阶估计。

B4：固定不同 a,b∈{1,2,4}，纯三次域 θ³=a²b 非立方，Norm(au+θv)=a²(au³+bv³)，固定非零范数整理想数≪τ³，单位轨道 O(log L)（固定域一个实嵌入一对复嵌入，范数非零及嵌入高度）；奇 u,v 排除 n=0。故固定非零整数二元三次纤维≪L^ε，同余版≪L^ε(1+L³/r)。按三个中心代表元尺度 H≤L1≤L2≤L3≤Q，W≪min(1,H²/x²)，固定最大坐标后两项分别≪H,H⁴/r，C_r≪H^ε(H+H⁴/r)，S_r≪H^ε(r/H²+H)，C_Q≪H^(4/3+ε)，S_Q≪H^(1+ε)。这是真实曲面粗上界但远弱于2/75，不能混淆 C_Q 与 S_Q。B30 抽象非负鞅 spike 构造 valid：低导子全平坦，高路径 S_Q~H^1/2，方差~H^-5/3；只反驳纯抽象鞅/平均方差万能主控，不是立方曲面反例。B-HF 保留为等价表达，跨导子符号优势路线按 C2 停损，非停止所有 Fourier 带符号方法。

## 4. C 窗（原文 C1–C4、实验）

C1：j≥2，C_B(t)=Σ_{Ω(t)}prod D_{I_i}(x_i)，D_I=Σ_{m∈I} e_r(mx)。对偶平移 x→x+r/2 改 t→t+r/2，y/z 平移保持 t；取差投影第一坐标奇频率。故 Σ_{m∈B}K_r=[C_B(t)−C_B(t+r/2)]/(2r)。卷积为三个带权立方/系数像直方图的循环卷积，固定 B 全 w FFT O(r log r)、空间 O(r)（浮点复杂度，不是精确代数复杂度）；减去小盒及 E 严格定义。C-TARGET |Δ_B|≪r^(201/100+ε) 与 D_0.01 在已证剥离后等价，非新独立必要叶。

C2 是本轮关键障碍：同一 Q,J,W 权的 S_r 为 S_Q 在 mod r 奇 w（或奇 t，cube 双射）上的条件期望。令 B=max_w S_Q，B_abs=max_w(1/4+Σ|T_r|/r)，则 0≤S_r≤B，|D_r|≤B，B≤B_abs≤1/4+log2(Q)B。小导子 S1=1/4。对任意固定 θ≥0 两个一致上界 O(H^(θ+ε)) 等价。严格排除靠跨导子符号抵消本身取得一致幂优势，而非排除固定 w 抵消或使用符号的局部解析方法。由 B1，正式推荐唯一主靶心 SFR-high：r0 最大二次幂≤H^(1741/1140)，max_{r|Q,r>r0,w mod r odd}|T_r(w)|/r≪H^(2/75+ε)。等价于 SFR（必要 C2、充分 B1+O(log H)）。D3-LV 为备选充分链；B-HF、C-TARGET 为等价表示而非四条并行必要叶。

C3：F 的三个最高次项二进赋值分别 0,1,2 mod3，非零项最小赋值唯一，非恒定 Q[s] 参数曲线不存在。仅固定 t 的有理多项式参数（包括仿射直线），不排除有理函数或其他族。C4：模 2^j 连续四个 k 得三阶差 6F(v)≡0，v2(F(v))≥j−1；各坐标下界 ceil((j−1)/3),ceil((j−2)/3),ceil((j−3)/3)，非零 v 的 sup norm≳r^1/3。原点物理窗 P~r^3/8 中单条连续直线 O(1+r^1/24)，不能否定多族/非线性/旁瓣共振。

C 有限实验：小模分圆环771次精确核验重跑成功；verify_sfr.py（全部 H=4,5,6,8,12,16,24,32,48,64,96,128、最大 Q=2^18）22行 stdout 字节一致；resonance.py 11行字节一致；center_scan.py 选 j=12,20 各三个固定盒重跑。j20 中心峰 w=287147,t=5907,R=5792,L=107，D abs=4014934.5871302844，比值3.333285871909485，双精度与长精度差4.733528278063357e-08；正八分体峰比值0.6573068748749462，偏移盒0.9615403170690034，本次额外完成两盒长精度对比（差约1.68e-7,6.83e-8）。主瓣 P=90，两模纤维8/1，F=5907 七个及 F=1054483 一个，另一侧 −1566957 一个，主瓣投影4026008.3599846433。主瓣不是完整和下界。所有大盒排序仍为浮点候选，不是精确认证最大；未重跑 C 全部小盒排序和 j10–20 全扫描，不宣称完整原始 C stdout 逐行复现；原报告的超时和两偏移盒原本未长精度复核事实保留。SFR 有限样本平稳与 D 峰值增长均非渐近证明/反例。C 的研究价值是精确转换及 stop-loss，不是强制另开共振扫描。所有附件代码保留 C 原文 §附录，可重放。

## 5. D 窗（原文 D1–D6、§11–12）

固定 F(z)=z³+κz，真实有序 Z、合法 h≤min(n−1,H)，H=ceil(8n^(101/300))，D_i=4d_i>0，u_i=z_{i+h}−z_i，v_i=z_{i+h}+z_i 严增。rho=max_d #i D_i=d≪(M')^ε，固定二元和差≪n rho。D1 一致混合二次型：a,b>0, Ax²±By²=K≠0，系数/目标/坐标均有固定多项式高度 X^O(1)，≪X^ε；乘 A 后写 AB=c²D，非平方实/虚二次域理想范数为 AK，理想数≤τ，虚单位≤6，实单位任一绝对值>1 至少 φ（整数迹/范数），嵌入多项式高度故 O(logX)；平方差直接分解。K=0 异侧须单列。D2：本原比值 (p,q)=(u_i/g,u_j/g)∈Rset，固定另外两弦的 s≠0，则 g|s，固定 g,p,q 后 D1 支付非零范数；异侧零范数 u_i v_i²=u_j v_j²，辅助乘积每个值除数级纤维；s=0 两对相等，均≪n² M'^ε。六个位置对求并，碰撞≪M'^ε n²(1+|Rset|)。Rset={(1,1)} 所有重复步长（不限同侧）≪M'^ε n²；pq≤n^(49/75) 个比值 O(R log R)，全贡献≪M'^ε n^(199/75)。与旧 RatioChordAndGcdBudget (T40/T43/T44) 有算术主题交叉，不等同旧比例加权弦差；保留 HRPC 适用化及零范数处理。

D3 固定 (s=D_i+D_j,S=u_i+u_j,T=u_i v_i+u_j v_j) 的弦对纤维≪M'^ε。恒等式 S(s−S³−4κS)−3T²=3uw[(v−t)²−S²]。这是已存在 Lean/ThreeMomentDivisorBound.lean:7 的 cross-diff identity 重写：取 a=z_{i+h},b=z_{j+h},c=z_i,d=z_j；S=a+b−c−d, T=a²+b²−c²−d², ν=a³+b³−c³−d³, s=4ν+4κS；−12(a−c)(a−d)(b−c)(b−d)=3uw[(v−t)²−S²]。原 Lean 定理 threeMoment_quad_card_le (line260) 限四端点两两不同。D3 新增的是在真实固定秩跨度中的完整纤维处理：K≠0 固定因子 u,w，解 v−t、T 得 v,t；K=0 严格顺序迫使 i+h=j 或反之，接力望远镜到单一非零三次差值。重复 i=j 亦由非零乘积处理。不把同源恒等式计作全新基础定理，不宣称新扩展已 Lean 核验。D4 固定左弦对后以 (1+|ΔS|)(1+|ΔT|)≤R 枚举 O(RlogR) 整数差对，D3 得 M'^ε n²R；R=n^(49/75) 可支付。D6 秩近接≤R 的指标对 O(nR)，补充弦对 O(n rho)；n²R 界正确，作为简单推论合并，不虚增独立核心成果。

D5 中心窗：u≤U, V≤v≤V+W, V≥2z0；B1=1+UW/V+UW²/V²+U³/V², B2=1+U(W²+U²+|κ|)/V。固定 s 后中心窗展开，S 候选 O(B1)，固定 S 的 T 候选 O(B2)，D3 ⇒ E_chord(I)≪M'^ε m²B1B2。例 α=2/5,ω=319/300,ν=2，loss79/150，能量379/150，比199/75 余19/150；真实构造 z_i=n²+iL+floor(Li²/n), L=ceil(n^(19/300))，所有冻结 h 的 u≪n^2/5, W≪n^319/300，h~n^101/300 的步长多样性~n^2/5。仅该类窗口和显式构造，不能宣称任意 Z 皆可无损切分。Minkowski 分割成本 n²(Σ Bν^1/2)²，若 J≤n^γ,Bν≤n^b，须 b+2γ≤49/75；本例 γ≤19/300。D5 没有自动加入完整残余剥离，不登记已覆盖所有中心窗混合碰撞。

D-RES：R=floor(n^49/75)；四个真实同 h 指标碰撞，两两 |i_a−i_b|>R，全部本原比值 pq>R，且 (1+|ΔS|)(1+|ΔT|)>R。D2B/D4/D6 的并集互补预算 M'^ε n^199/75，故 D-RES≪该界 iff HRPC-S1。D5 是可选局部工具。D-RES 仍含未知真实 Z，不等同显式 D3 指数和。返回 §12：r0=n^199/100，低层 n^599/100，高层 q=floor((r/8)^(1/3)), ℓ≤ceil(4nr^(-1/3))≤H，四维对角链≤4q³≤r/2。r|Xr| 同盒互异对，非零位移 k=2,3,4 分别由差值重数/Hölder；r4(t)≪M'^ε n² 正尾二元和因式分解。r²|Xr|≪M'^ε[n⁴r^(-1/3)L+n^(9/2)L^1/2+n^17/3]。代入 L≤n^199/75，主599/100、三437/75、双17/3，低层599/100；直接上界达到端点，非严格指数矛盾。符号/仿射正化及 O_P(1) 异常点恢复保持全高度，条件1/100。D 原例 Z={11,12,14,16,20,29,36,40}, h=1, 397+17344=1352+16389=17741，步长1,4,2,9 均异，(S,T)=(5,327),(11,501)，只否定分离四弦自动三矩匹配，不是完整 D-RES 反例。零范数例 Z={16,24,39,41}, u,v=(8,40),(2,80)，uv²同值，三次差504 非零（D_i口径）。均精确有限验证。

## 6. Gate 2 与实际复算

A/B/D 从报告代码块提取原脚本并实际执行，stdout 按末尾空白归一分别 6/5/14 行一致。A 浮点 Fourier 检查，不标成精确整数；B FFT+Fraction 有理指数；D 整数+Fraction。D 声称源码 SHA 5ecd25b7dbb84d5ed2f6ff21e91a10ffe4e6818e366346628ef7ffa228fb2cd0，提取块多一末尾空行时 bd7092ec0a29594d89b568247f2d5fa9fd36e490ab33b12d2d6fd249832abd82，移除一个多余 LF 后精确匹配原 SHA；stdout c2cf1fa15d778fd6924c13772970aa249278a0653691b4beea53da79a98f4d84 字节匹配。D 三个构型×三个 h 的统计通过，非全跨度/渐近验证。C 复算范围见 §4。独立新脚本核验 rev7、A8 小模反例、C2 4096 个精确有理条件平均/变差检查（抽象正质量模型，非真实曲面替代）、D3 784 个整数恒等式回填、全部关键 Fraction 指数，ALL independent checks passed。原 C 全量小盒扫描未重跑，原主瓣/FFT实验不提升为渐近。证据包中注明脚本依赖和复跑范围。无本轮 Lean 内核核验，新增记录 lean_verified=false。

## 7. 入库最小分组（建议 ID，尚未写入）

- R1_A_DyadicCorrelationCompletion：A1–A4，A3 供 C1 共用，本原投影去重。
- R1_A_IntersectionStationarySieve：A5–A7，高赋值77/40，依赖前者与 Exp3_D3BFC_StationaryPhase。
- R1_A_ExceptionalConductorAndLVReturn：A8 修复、A9–A10、径向说明，conditional_reduction；单独明确未证 D3-LV。
- R1_B_ParametricWeylLowConductor：B1–B2，依赖 Expert3 小盒/驻点，截止1741/1140，归一预算2/75。
- R1_BC_DyadicMassAndUniformVariation：B2–B3、C2，条件平均/方差/等价/鞅障碍，区分 theorem 与障碍 scope；同源 C2 不重复登记 B2。
- R1_B_CubicNormTailBound：B4，粗 S_Q≪H^(1+ε)，非目标。
- R1_C_HalfModulusConvolutionAndLineBarrier：C1、C3–C4，C-TARGET 等价，或按现有 schema 分拆；C3/C4 只排指定参数族。
- R1_D_UniformNormAndPrimitiveRatioSieve：D1,D2/D2A/B，非零/零范数处理，历史比例弦参照。
- R1_D_OrderedChordMomentFiberExtension：D3 旧恒等式重写+接力/重复端点扩展；source Lean/ThreeMomentDivisorBound.lean:7,260，不新增 Lean 声明。
- R1_D_JointMomentAndRankPruning：D4,D6，M'^ε n²R，合并简单推论。
- R1_D_MixedCenterWindow：D5、实例、分割账本，依赖 D3，不自动覆盖 D-RES。
- R1_D_ResidualS1ConditionalReturn：D-RES iff S1 ⇒ general cubic stage 5.99，依赖 D2/D4/D6 及 Exp4_HRPC_OrderedRankPartition；D5 非必要条件。
- R1_ExactAndNumericalReplay：computed/evidence，记录各等级及有限范围；不要宣称 C 所有程序逐行复现。

按实际 schema 去重，可合并/拆分并实际统计记录数；不要预填 98 或其他数量。所有新增实际 target gain=0，lean_verified=false。条件收益仅 conditional 字段，任何高导子、D3-LV、B-H14、D-RES 均不得登记为已证定理。已证条件归约与未证叶分别存档。证据 source 指向原 A/B/C/D 的节号及本报告，不以数值为证明。历史原始记录不删除，metadata 修订有纠偏说明。A8 原全量词 false 保留作用域反例；原 T4 1/20、反链自动归约仍不成立。

## 8. 后继依赖与调度（维护端执行）

D3-LV(open standby) ⇒ D_0.01(open) ⇒ SFR(open) ⇒ pure cubic critical stage (conditional)。C-TARGET iff D_0.01；B-HF iff SFR（B1 前缀已付、正性），SFR-high iff SFR（C2+B1），B-H14 ⇒ B-HF（可选 sufficient 未证）。等价关系用单一归一节点或标明等价标签，不造循环证明 DAG。SFR-high 唯一 Atlas 主靶心；D3-LV 是备选充分路线，不同时强制；D0 保持较强 standby。若选其他权或直接整数 R_F，必须完整证明返回 H^9/25，不能只控典型 w。HRPC-D-RES iff HRPC-S1 ⇒ general cubic stage；待证叶 standby，T4/T26 standby。跨导子符号抵消的“固定幂次优势”与只凭抽象鞅正交得统一界写 DEAD_ENDS，非 refutes SFR；C1/C-TARGET 是转换不是新增幂收益。D-RES 无证不重开反链；有限 C 扫描停止。

建议 `TARGETED_R1_CLOSED / PARTIAL_LOCAL_TOOLS_ACCEPTED / GLOBAL_TARGET_OPEN / ATLAS_HANDOFF_READY_USER_AUTHORIZATION_REQUIRED / CARBON_RESERVED / FREEZE_REGULAR_PROOF_MODE`。不新开 A/B/C/D，原 1/1 预算结束；独立补证不是自动续轮，此次 A8 小模修复已完成，不需要为此追加窗口。Atlas 仅用户明确授权后一次集中证明，先给短交接包：冻结源、专家3原稿、已证 A7/B1/C2、B4、C1、具体高导子叶和反例限制、复算结果；不将全部历史和四窗未审文本堆给专家。Atlas 一次后独立审核；若只等价改名/无实质推进，停损，不自动再调用或恢复常规路线。Carbon 不调用，保留 D 工具等待新实质证据，不能因为其全高度覆盖或有条件3/80 就追加配额。

维护端应创建后继独立快照（建议 rev8，实际读取确认），保存 revision7 不变；把 A/B/C/D 完整原始输出含代码/stdout 归档，保留实际原始字节哈希，旧任务书/OUT_WINDOW_A/B/C 不覆盖。归档本报告及实际证据 ZIP（本地交付后由用户传维护端/维护端实际上传），更新 THEOREMS、DEPENDENCIES、FRONTIER、DEAD_ENDS、Discovery/HYPOTHESES、GENERATION_LOG、EXPERT_LOG、Experiments/INDEX、BOOTSTRAP_L0、DISPATCH_HUB、SESSION_SYNC_20261201、Proofs/INDEX（按现有结构）。修复 §1 metadata，确保不把闭环误画为无条件边。重新计算真实 core hashes、archive SHA、records/nodes/edges，核验 JSON 字节一致与依赖完整性；区分 raw original、audit report、corrected canonical scope。发布实际链接及阻塞，不声称已自动调用专家。

审计端未修改网盘或仓库；文件与证据仅本地生成。此前外库 Lean 验证是仓库自述，本轮未重编；本报告的数学认证限已明确量词与作用域，所有新增工具仍无实际全局收益。
