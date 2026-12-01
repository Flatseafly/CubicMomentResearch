# EXP-GEN3-FINAL-01 — 定向预研调度与既有审计摘要
批次：CMR-EXP-FINAL-TARGETED-R1-20261201。调度标签，不是新数据库 revision。2026-12-01 Asia/Taipei。

## 权限、预算、目标
全局仍为固定整数三次 P、A⊂[1,M]∩Z、N=|A| 的 E4=∫|Σ_A e(θP(x))|⁸≪_{P,ε}M^εN^5；阶段目标 N^5.99，临界 M≍N²。Track B 无认证全局返回。target_exponent_gain=0，GLOBAL_TARGET_OPEN。普通 Proof Mode、盲探索、旧路线、Lean 新增冻结；仅许可四个普通 GPT Chat 一次性定向预研窗口 A/B/C/D，不是 Gen3-R5，不重置历史预算。首轮各一次，独立终审认定有明确可消费缺口才可建议一次定向补证，不得自行续轮。专家3（用户称 Atlas）短时5h额度不足，用户称次日重置，实际时间/额度未核验；不自动调用。专家4（用户称 Gemini Carbon）额度留给用户其他工作，暂不使用。管理员只负责管理，不做新数学研究，也不能替用户自动开聊天。用户手动启动四窗。各窗仅读指定任务书、专家原稿和指定外部工具，禁止读取同批未审输出或写库。完整输出在本聊天，维护端后续分别归档 TARGETED_R1_OUT_A/B/C/D，不覆盖旧 OUT_WINDOW_A/B/C。

## 原始材料（只读）
- Expert3：https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit
- Expert4：https://docs.google.com/document/d/1Jin4u_wiX6FZWIhapthlHRp8CeGNwldu/edit
- R4 CLOSEOUT manifest：https://drive.google.com/file/d/1UeSCNkFzVMG2e35OUjClDurM-AgsJWeJ/view
- theorem：https://drive.google.com/file/d/18M5dQyaEF2bZeGw0Up3N8HN_Vh7QE9ii/view
- dependencies：https://drive.google.com/file/d/19YoxZXXMqPPXSsFpE9u3cBs9dWOKVV6M/view
- ZIP：https://drive.google.com/file/d/1YBO5F43LsFJBhOo5SKABJkyGF8ZatklE/view
本次确认上述快照文件存在，未重新审核其全部内容；维护端须核验实际版本、哈希及条数，不得假定新 revision。

## 四专家既有终审摘要（不是逐行审计全文）
E1：CLOSED_OUTCOME_D。矩曲线切片、带权系统矩 J4,3≪M^εN^4、二次型换元及零位移退化通过。有效支撑循环；热门层同时达到指定基数/单点重数未证；一般四元二次型盒 O(M) 不成立（H,-H,H+1,-H-1 对角族 Ω(M²)）。Mudgal 的 A^(s) 为乘积集；BDG 用带权离散限制。日志/去重，不开叶。
E2：CLOSED_OUTCOME_D。实数逆三次提升 x_n=P^{-1}(N^4n²), N≤n<2N，临界高度、分离、整数像、除数级重数与 E4≥N^6/12 共存；仅排除可原样迁移到实模型的证明，不排除所有几何。二次像整点界 O(max(M,K)^(1/3+ε)) 对 Q 一致；N^(2/3+ε) 需 K≲N²。P=x³,Q=y²,A={j²:1≤j≤N},K=N³ 为无高度限制说法反例。固定平移 J3 历史重复，Sidon 逆定理未证不准入。障碍非原目标反例。
E3：OUTCOME_C_ADMITTED。D3-BFC：共享 S→加权三立方富表示→Fejér 正权导子返回；驻点公式、点态 O(1)、小盒 r^(27/80)、平方类 r^(15/16)、横向 Hessian 已有终审。D_η 未证，条件 δ=(1−16η)/84；D0→1/84，D0.01→1/100。纯立方及 b²=3ac 子类。后续更弱带符号 SFR 单侧接口未证（任务B）。原验证94/400/80组；保留有限证据，不作渐近证明。建议登记 Exp3_D3BFC_WeightedTripleExtraction, ConductorFourierReturn, StationaryPhase, SmallBoxCancellation, RationalSquareRemoval, TransverseHessian, GlobalConditionalReturn, ExactIntegerChecks（均以前缀 Exp3_D3BFC_ 为准，条件记录必须明确）。D_0.01 和 SFR 是 open admitted 假设，不入已证库。
E4：OUTCOME_C_ADMISSION_WITH_REPAIR。秩分割、同盒计数、全图高阶矩、固定 u 高斯切片、望远镜通过。原 δ=1/20 错用跨度 11/30>83/240，不登记。固定富度截断修复 T4(0.1)：H=ceil(8^(1/3)n^(83/240)),L≤M'^ε n^(77/30)→E4≤M^εN^(477/80)，条件3/80。T26(0.1) 原1/15000通过，改进γ_s=4s 后条件1/2500，standby。阶段弱化 HRPC-S1：H=ceil(Cn^(101/300)), L≤M'^ε n^(199/75)→δ=1/100；任意固定整数三次及全高度。残余不必递减反链；递增步长 z_i=n²+in+i(i−1)/2 否决自动归约；小倍增不推出窄窗；2.92反链不够T26的2.86。大步长翼受高度限制。连续统弦模型仅认证 Ω(n³)，具体常数/物理差集/TTCN 指标未核验。原验证51行/32组，独立108网格/23599纤维；实验跨度比完整假设短。建议去重登记 Exp4_HRPC_OrderedRankPartition, Exp4_HRPC_HighMomentClosure, Audit_HRPC_ImprovedHighMomentClosure, Exp4_HRPC_GaussianChordSlicing, Exp4_HRPC_TelescopingWings, Audit_HRPC_T4_Return_3over80, Audit_HRPC_T26_Return_1over2500；HRPC-S1 open admitted、T4原强版与T26 standby，AntichainOnlyReduction unproved_incomplete。所有实际 gain=0，Lean verified=false（未本项目核验）。

## 验收与交接
四窗分别 A 二进色散、B 带符号返回、C 对抗性、D 完整弦能量。交付冻结量词、全局消费链/精确有理指数、逐行证明或明确未证叶、退化/反例、实际代码/stdout（如有）、外部引用签名与适用域。状态 PROVED_CONSUMABLE / PARTIAL_CONSUMABLE / RIGOROUS_OBSTRUCTION / STOP_NO_PROGRESS。Gate1实质新增且非循环，Gate2严格证明与实际有限复算（无计算 N/A），Gate3真实整数/参数/全局返回。局部反例不得当原目标反例；未证假设不得正无条件 gain。四窗交付后统一独立审计，才考虑 Atlas 一次集中证明（用户明确授权）；没有新增则保持冻结，不因额度重置自动调用。Carbon 暂不用。保留历史快照，不恢复 O/J/LMCRC/TTCN/B2/A3/Track B 常规调度。外部工具只读（05），06证据ZIP是此前核验代码与 stdout 副本，本次未重跑。维护端应从实际 closeout 版本发布新的调度快照、实际核验哈希和依赖，非数学研究任务。
