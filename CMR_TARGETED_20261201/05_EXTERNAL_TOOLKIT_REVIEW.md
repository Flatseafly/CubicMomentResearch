# 外部工具筛选记录（既有源码检查摘要）
仓库 https://github.com/Crescent12138/goldbach-grh-circle-toolkit ，已检查 main tree `0776ca2dc0108b16544b94fac8469db3f31fcfbb`（Git tree SHA，非 commit SHA）。2026-12-01 检查目录、README、catalog、实际源码定理签名与部分证明、LICENSE、verify.py。Apache-2.0；README 报告19个纯 Mathlib 模块、214/214 声明核验、Lean v4.36.0；不是本项目独立编译结果。未运行 Lean、未安装或导入代码、未改 GitHub。外部工具只读，main 可能变化，记录实际 blob SHA。不得凭 README 直接入库。

| 模块（lean/GoldbachCircleToolkit） | 已查 blob SHA | 适用性/限制 |
|---|---|---|
| KloostermanDispersionKit | d4587d5dfb55ed86245ff155389c721934bf43a9 | A；中心化/相关展开/补全；bilinear_dispersion_variance_prime 等要求素数 p、mn≡a；不可套增长 2^j 模。 |
| FejerSamplingKit | 144254f453fe851771b2b4032572b7fc3128ec3a | B；fejer_identity 精确三角权，measure sampling 需质量界，不自动给 D3 抵消。 |
| LinnikZeroDiagMajorantKit | 872c500f532550bbf60bcf4261ab10aca9f15a1b | B；minor_arc_pointwise_majorant_bound 需要实际逐点主控；Linnik 专属零对角不迁移。 |
| CongruenceVarianceCircleKit | 8100b0e3eced327fa8cc977a93b18bb9dc33607e | A/B；模正交及纤维能量，具体 Ramanujan 和适用域有差异。 |
| WeylDifferencingHuaKit | 093ce31d8ed536a1ee935c7aea41d137377e0b61 | A；带符号差分；weyl_minor_arc_clean_bound 含 |lc(P)|k!（须重新预算）；hua_cubic_eighth_moment 的 L^5 仅完整整数区间 Icc，非任意稀疏集合。 |
| PolynomialEnergyKit | 4965bfb1a72329ea4d84b6fb451707696581b6bc | D；poly_diff_kernel_card_le、polyEnergy_two_le、polyEnergy_three_le、Eisenstein 范数；基础E2/E3 多属已有成果。 |
| OscillatoryIntegralSmoothingKit | 75efc09418bbb0fc19a43936b02ae235d8209a52 | D；card_closePairSet_le,bilinear_nearDiag_mass_le，乘积近邻除数质量；需要新真实秩耦合。实 VdC 积分不能替代二进短和。 |
| QuadraticStructuralDecompKit | db48a7953ff2c932157eb66dd33fc5e5d276465c | D；heavy_divisor_fiber_peeling；剥离后不自动低能量或 GAP/反链。 |

社区目录 https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/docs/COMMUNITY_TOOLS_CATALOG.md#L119-L130 收录 Flatseafly 的 FourDistinctBlockSpectrum、RatioChordAndGcdBudget（https://github.com/Flatseafly/goldbach-eighth-moment-notes/tree/feat/cubic-spectrum-chord-toolkits），潜在历史重复。上游 https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/6875 实际查询为 open、未 merge，含 HuaCubicIntervalEighthMoment、HughesWooleyCubicEighthMoment、SparsePolynomialSixthMoment、SparseTwoParamCubic 等；不作为已审核定理。#7187 查询为 closed/merged，仅为乘积近邻除数质量，不能直接解决 HRPC。其他开放社区条目未逐一核验。
GRH/素数和/筛法常数/Mertens/Linnik 专属结果不直接消费本项目无条件目标。未来 Lean 解冻可考虑 verify.py、#print axioms、依赖拼装。无新的无条件 target_exponent_gain。此文件只记录适配性，非新增数学证明或新一轮研究。
