# CubicMomentResearch — 社区数学遗产交接包

作者/贡献归属：Flatseafly / CubicMomentResearch（AI 辅助研究）；Layer-norm 的独立补证及未来工具保持其本人署名。2026-12-02。此包是待作者公开的精选数学资料，不是正式论文、平台验收或对开源许可证的声明。

## 最重要的结论
固定整系数三次 P，任意正整数支撑：D8 与完整八阶矩 N⁵ 及加权 ℓ^(8/5)→L⁸ 等价；两项证明均在 01。D8 本身仍开放，当前一般 N⁶ 基线，实际全局收益 0。五次指数有严格下界。历史局部分块弦问题及纯立方临界 D3 不等于原题。

## 阅读顺序
1. `03_Public_Lean_Reuse.md`：Layer-norm 目前最需要的除数函数、三矩差、六差值矩形工具及两平方和初等路线。
2. `01_D8_Equivalence_and_Integer_Branches.md`：新数学成果的完整主要证明，包括可变公差、模原像、正则模数、完整 CRT 和指定跨尺度族。
3. `02_DK_Fiber.md`：非退化四元组局部联合纤维。
4. `06_Obstructions_and_Experiments.md`：避免重复研究的适用域及有限数据。
5. `04_Dyadic_Shared_Residue_Second_Moment.md`、`05_Advanced_Tool_Index.md`：更广的数论基础工具候选，部分证明依赖历史原稿。

## 证据等级
- 公开 Lean 代码：固定提交第三方独立编译复核；仅三条声明逐项公理审计。
- 01、02、04：项目中央纸笔审计，尚未外部同行审查或 Lean 验证；保留原证明。
- 05：局部工具目录，不是自包含证明；不提交为已形式化。
- 06：反例必须看作用域；数值不是渐近证明。

原始项目链接：https://github.com/Flatseafly/CubicMomentResearch 。候选工具收录：https://github.com/Crescent12138/goldbach-grh-circle-toolkit/issues/72 。讨论：https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5737 。

本包不含内部调度记录、云盘私有链接、完整研究数据库、原始实验 ZIP 或源码许可证变更。若需要完整历史证明、程序和数据，可联系项目作者按需共享。
