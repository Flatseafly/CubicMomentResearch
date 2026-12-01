# Window B — D3-BFC 带符号 Fejér 导子返回
批次 CMR-EXP-FINAL-TARGETED-R1-20261201。你是独立数学研究窗口 B，普通 GPT Chat 一次性任务。仅读本任务书、专家3完整原稿 https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit 及指定公开工具/必要文献。不读同批其他窗未审输出，不改项目文件，不调用专家。

## 冻结目标与定义
M≍N², A⊂[1,M]∩Z, N=|A|, P=X³，完整 E4=∫|Σ_A e(θx³)|⁸≪M^εN^5.99；仅纯立方及 b²=3ac 仿射子类。F=x³+2y³+4z³；r=2^j, Ω_r(w)={(x,y,z) mod r 均奇:F≡w³ mod r}, w 奇；K_r(w;m)=r^−1Σ_{Ω_r}e_r(m·x) 对至少一奇坐标的本原 m，其他 m 定义0。|Ω_r|=r²/4；Q→r 每点 (Q/r)² 提升。原稿驻点公式、小盒 r^(27/80) 界、点态 O(1)、有理平方类 E 剥离 r^(15/16) 已通过独立终审。
H=M，Q 最大二次幂≤H^(8/3)，J=floor(Q/(4H))，只处理充分大 H，小 H 常数吸收。W(x)=4/J² |Σ_{0≤a<J}e_Q(ax)|²≥1 于 [1,H]，ω_r(m)=(1−Q|m|/(rJ))_+，T_r(w)=Σ_{m∈Z³} Π_i ω_r(m_i) K_r(w;m)（有限、实数）。
后续工具审查已给出精确正权恒等式：Σ_{(x,y,z)∈Ω_Q} W(x)W(y)W(z)=64Q²/J³ [1/4+Σ_{r|Q,r≥2} T_r(w)/r]。
括号非负。本轮唯一主目标是 **SFR：1/4+Σ_{r|Q,r≥2}T_r(w)/r≪_ε H^(2/75+ε)**，对全部奇 w 一致。这是比 Σ|T_r|/r 界、任意频率盒绝对值界 D_0.01 更弱的充分条件，未证。
因 64Q²/J³≍H³/Q≍H^(1/3)，SFR→奇正整数 F=t 表示数≤H^(9/25+ε)。高 E4≥N^(6−δ) 的共享 S 七重和增长及 v2 分层已提取某奇 t 至少 N^(1−28δ−o(1)) 个真实三元表示；H=M≍N²，比较 1−28δ 与18/25，排除 δ<1/100，允许 M^ε 得端点。正权模计数只是整数等式计数上界，不能冒充等式。

## 唯一任务
保留带符号导子共同抵消，发展可消费的新主控估计。可直接研究非负模计数上界、构造更优正权、带符号 Fourier 主控/相关差分、相邻导子精确关系；换权、换模长或只控制部分 w 时，必须给出覆盖全部真实富表示值的替代全局链和净指数。先给消费账本再证明。不得只重述恒等式；不得逐导子/频率绝对值化而无预算；不得用 GRH、素数分布、Linnik 二幂零对角代替立方曲面算术。若不能推进，明确 STOP，不交回循环猜想。

## 指定外部只读源码
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/FejerSamplingKit.lean （144254f453fe851771b2b4032572b7fc3128ec3a；fejer_identity, circlePoly_measure_sampling）
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/LinnikZeroDiagMajorantKit.lean （872c500f532550bbf60bcf4261ab10aca9f15a1b；minor_arc_pointwise_majorant_bound 需要实际逐点主控）
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/CongruenceVarianceCircleKit.lean （8100b0e3eced327fa8cc977a93b18bb9dc33607e）。记录实际 blob SHA；不得凭 README 推断适用。

## 交付
当前聊天首行 TARGETED-R1 — WINDOW B，末行 END TARGETED-R1 WINDOW B。提交完整证明/条件消费链、精确指数账本、反例与退化、实际源码/stdout（如有）、最少待证叶。状态 PROVED_CONSUMABLE/PARTIAL_CONSUMABLE/RIGOROUS_OBSTRUCTION/STOP_NO_PROGRESS 四选一。未获完整无条件目标则 gain=0。不得自行入库、消耗专家或续轮。BEGIN WINDOW B.
