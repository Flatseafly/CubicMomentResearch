# Window A — D3-BFC 二进多变量色散
批次 CMR-EXP-FINAL-TARGETED-R1-20261201。你是独立数学研究窗口 A，普通 GPT Chat 一次性定向工具开发。仅读本任务书、专家3完整原稿 https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit 及指定公开源码/必要文献。不读同批其他窗未审输出，不修改项目文件，不调用专家，不恢复历史路线。访问失败如实报告。

## 冻结对象与消费链（已有审计，不重证）
P=X³，A⊂[1,M]∩Z，N=|A|，M≍N²，完整 E4=∫|Σ_A e(θx³)|⁸，阶段 N^5.99。D3 仅纯立方及 b²=3ac 的固定仿射三次子类。
r=2^j (j≥1), w 奇，F=x³+2y³+4z³，Ω_r(w)={(x,y,z) mod r: x,y,z奇,F≡w³ mod r}，e_r(t)=exp(2πit/r)。K_r(w;m)=r^−1 Σ_{x∈Ω_r}e_r(m·x) 若 m 至少一奇坐标，否则置0（非本原频率在小导子完整消费）。E 为 m1,m2/2,m3/4 都是非零整数且绝对值同无平方因子部分的集合。
待证 D_η：所有奇 w、轴平行整数盒 B⊂[−r^(5/8),r^(5/8)]³，|Σ_{m∈B\E,||m||∞>r^(27/80)}K_r|≪_{ε,η}r^(1+η+ε)。η=1/100 足够；η<1/16 有正条件收益 (1−16η)/84。D 未证。
已审计驻点公式：d=floor(j/2), h=j−d，D(u,v)=1+2u³+4v³；K=2^(2d−j) Σ_{u,v mod 2^h 奇; m2≡2m1u² mod 2^d; m3≡4m1v² mod 2^d} e_r(w(m1+m2u+m3v)D(u,v)^(-1/3))。大导子非零频率强制 v2(m1,m2,m3)=(0,1,2)；两个单位平方根分支有限，|K|≪1。固定低位类（原稿 m3 mod 2^14 等）局部二次修正系数有界且固定；分支相位 φ=wm1(1+B s^(3/2)+C t^(3/2))^(2/3), s=m2/(2m1), t=m3/(4m1), B=±2,C=±4，分数幂取指定二进单位分支。横向 Hessian det=BC/(4√(st)) D^(-5/3)，v2=1；相位一次齐次，径向零方向。已证小盒 R=r^(27/80) 内任意盒和≪r^(1+ε)，E 在最大盒绝对值总和≪r^(15/16)，四阶 Taylor 赋值44及一维 Weyl 不需重复。
全局链：高 E4≥N^(6−δ) 提取共享 S，m=N^(2−o(1)), αλ≥N^(−δ−o(1)), |S|≳αm, |S−S|≲α^−1 λ^−4m；真实纤维 X³⊂x0³−S, |X|≳αm/N。7S 压缩与 v2 分层得某奇 t 的真实加权三立方表示≥N^(1−28δ−o(1))。Q 最大二次幂≤H^(8/3), H=M，正权导子预算 H³/(Qr)；D_η→R_F(t;H)≪H^(1/3+8η/3+ε)→δ=(1−16η)/84。完整八阶矩、真实整数、全导子链已审计。

## 唯一任务
借鉴色散的中心化、Cauchy–Schwarz、Fourier 补全、对角/非对角预算，建立 D3 专属跨切片相关和界。优先设计可直接消费的完备相关和 lemma，先写如何在 R=r^(5/8) 返回 r^1.01 再推证明；明确差分长度、低位同余与提升数、退化/径向、w 一致性、本原/非本原。取得一个新的严格可消费估计或渐近障碍，否则 STOP。禁止把素数或平方自由模定理套 2^j；禁止一维切片逐项绝对值后闭环（即使每片 O(1) 仍 r^1.25）；禁止仅凭 Hessian 非退化宣称短盒抵消。若另提更弱带权估计，先认证全局充分条件，不可等价改名。

## 指定外部只读源码
main 可能变化，记录实际 blob SHA。
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/KloostermanDispersionKit.lean （d4587d5dfb55ed86245ff155389c721934bf43a9；bilinear_dispersion_cauchy_schwarz, bilinear_dispersion_variance_prime, incomplete_inv_sum_eq_kloosterman_dft）
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/CongruenceVarianceCircleKit.lean （8100b0e3eced327fa8cc977a93b18bb9dc33607e；modOrthogonality_sum,qFiber_energy_identity）
- https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/WeylDifferencingHuaKit.lean （093ce31d8ed536a1ee935c7aea41d137377e0b61；带符号差分；Weyl clean bound 含首项高度，不可无预算套用）。

## 交付格式
当前聊天首行 TARGETED-R1 — WINDOW A，末行 END TARGETED-R1 WINDOW A。定理量词、逐行证明、精确有理指数、引用原文签名及适用性、退化分支、实际执行源码+stdout（如有）、最少剩余叶。标明已证/条件/未证；状态 PROVED_CONSUMABLE/PARTIAL_CONSUMABLE/RIGOROUS_OBSTRUCTION/STOP_NO_PROGRESS 四选一。默认 target_exponent_gain=0；任何正无条件收益必须有完整证明且独立终审。不得自行入库/续轮。不要只给综述。BEGIN WINDOW A.
