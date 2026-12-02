# 已公开 Lean 工具：社区复用指南

固定版本： https://github.com/Flatseafly/CubicMomentResearch/tree/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean

- `ThreeMomentDivisorBound.divisor_card_le_rpow`: 任意 ε>0、n≥1 的 τ(n)≤Cε n^ε。可接 r₂(n)≤4τ(n)，无需重写。
- `ThreeMomentDivisorBound.threeMoment_crossDiff_identity`、`threeMoment_quad_card_le`: 带符号 2-vs-2 三矩差、四互异正端点除数纤维；不等同于四个同号三矩和纤维。
- `TwoMomentSumDivisorBound.fixed_x1_nondeg_fiber_card_le`、`R2_le_rpow_mul_card`、`R2_sq_sum_le`: 正向双弦一次/三次联合纤维和求和。保留原源码的正端点及方向假设。
- `GoldbachEighthMoment.Rounds35to40.four_cross_diff_identity`、`three_factor_collision_identity`、`eq_of_three_factor_diffs`: 六差值矩形可用恒等式与参数恢复。

独立验证报告：https://github.com/Crescent12138/goldbach-grh-circle-toolkit/issues/72#issuecomment-7325011157 。10/10 文件编译成功，三条声明公理核验，不等于全部声明逐项审计。工具链 Lean 4.36.0 / Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842。Cut5b31165d.lean 是参考签名，排除。公开源码仅链接，不复制；许可证由原作者明确。

## 两平方和的合作切入口
对 n≥1，本原表示 x²+y²=n、gcd(x,y)=1，n>1 时 y 模 n 可逆（轴向本原表示仅 n=1）。令 t=x/y mod n，t²=-1 mod n。同根的两向量行列式为 n 的倍数；Lagrange 恒等式限制为 0,±n，每个模根最多四个旋转。CRT 与素数幂根数给 ≤2^ω(n) 个根。按 gcd d 分解得 r₂(n)≤4∑_{d²|n}2^ω(n/d²)=4τ(n)，乘性等式按素数幂验证。纸笔路线，尚未 Lean 编译。

固定 Mathlib 已有 `GaussianInt` 欧氏整环实例及 `Zsqrtd.norm_mul`：
https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/Zsqrtd/GaussianInt.lean#L229
https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/Zsqrtd/Basic.lean#L437
UFD 类型类推导可检查，但尚未实际运行 #synth。
