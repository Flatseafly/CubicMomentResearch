# **CubicMomentResearch 云盘协同调度中心 (DISPATCH\_HUB)**

# **1\. 概述与核心定位**

本文档为 **CubicMomentResearch** 项目的分布式并发协同调度中心（DISPATCH\_HUB）。控制中心通过标准化读写协议、严格的审计准入机制以及多窗口并行推理架构，保障三阶矩与加性组合学前沿突破的高效推进与代数验证。

---

# **2\. 固定读写协议 (Read/Write Protocols)**

为确保多窗口并发协同过程中的数据一致性与可追溯性，所有参研窗口与审计系统必须严格遵守以下读写与交互规范：

## **2.1 云盘基础设施**

* **云盘主文件夹**: [CubicMomentResearch](https://drive.google.com/drive/folders/1EccXT1r01-lHxccsKYZq6U8eMgradkU4)

## **2.2 文件分级读取规范**

* **L0 级（全局必读文件）**: 所有窗口在初始化或新一轮迭代开始时，必须完整读取并加载：  
  * `BOOTSTRAP_L0.md`  
  * `DEAD_ENDS.md`  
  * `SESSION_SYNC_20261201.md`  
* **L1 级（条件按需文件）**: 根据各自特定分配的逻辑轨道按需加载：  
  * `SUBPROBLEM_FROZEN.md`（**仅限 Window B 读取**）  
  * `THEOREMS.json`  
  * `DEPENDENCIES.json`

## **2.3 窗口输出覆盖规则**

* **物理写入要求**: 每个窗口在完成本轮研究推演后，须将包含**完整证明推导、计算代码及真实 `stdout` 输出**的报告直接写入并覆盖或追加至对应的专属 Google Doc 输出文档中，并显式标注当前**轮次 (Round)** 与\*\* ISO 时间戳\*\*。  
* **交互框回复限制**: 完成文档写入后，参研窗口在终端/聊天框中**仅允许回复一句简短的完成状态通知**（例如："*Round 1 Task Executed. Output synced to OUT\_WINDOW\_A.*"），严禁在对话框中粘贴长篇报告。

## **2.4 审计与状态更新流程**

1. **自动读取**: 中央审计单元（Gemini）定期检索并读取 `OUT_WINDOW_A`、`OUT_WINDOW_B` 与 `OUT_WINDOW_C` 的最新写入内容。  
2. **严格核验**: 执行"五问准入法则"（Five-Question Gateway Criterion）并调用 SymPy 进行代数及交叉项符号核验。  
3. **状态同步**: 审计通过后，由 Gemini 负责同步更新云盘核心数据库文件，并重新生成 `DISPATCH_HUB` 的下一轮任务分配表。  
4. **用户职责**: 用户仅需在各窗口之间下达发令指示，不承担具体的推演与手动同步工作。

---

# **3\. 当前轮次状态表 (Round 2 — 2026-12-01 16:18 CST)**

| 窗口标识 | 配置与模式 | 状态 | 专属输出文档 (Output Doc) | 核心任务与算子指标 (Assigned Task & Targets) |
| :---- | :---- | :---- | :---- | :---- |
| **Window A** | **Track A 主攻**• Deep Research: 关闭• Model: Pro / Thinking | `READY` | [OUT\_WINDOW\_A](https://docs.google.com/document/d/1_dh6_XTnh6u6xuceQtyykQ2Oc3vrIvYD3WJH-Dfn_6U/edit) (overwrite with Round 2 report) | **上下文加载**: 读取 BOOTSTRAP\_L0.md, DEAD\_ENDS.md, SESSION\_SYNC\_20261201.md。**检索/推导限制**: 禁止重复 W\_2 普通大筛。**执行路径 (二选一推到底并过门 1-3)**: 1\. 攻克有符号 DSJC 接口 (1/\[K(K-1)\]) sum\_{p \!= p'} sum\_{z, (q,pp')=1} chi\_{pp'}(3q) chi\_{pp'}(4d \- q^3 \- 4\*kappa\*q) \<\< M^eps N^{4-eta}（检验能否利用 Weil / Kloosterman / 二次特征双和抵消）；2. 攻克 WinC\_LuckyPairs\_RankGap 目标 L \= sup\_{h \!= 0} \|\|w\_h \* w\_h\|\|\_2^2 \<\< M^eps N^{8/3 \- eta}（固定序号跨度 a\_{i+h}^3 \- a\_i^3 的差分能量）。 |
| **Window B** | **Track B 主攻**• Deep Research: 关闭• Model: Pro / Thinking | `READY` | [OUT\_WINDOW\_B](https://docs.google.com/document/d/1-x6zj5PiWu2IxKKPUhuzLesO_dA5CuFqOY71ZU03YWQ/edit) (overwrite with Round 2 report) | **上下文加载**: 读取 BOOTSTRAP\_L0.md, SUBPROBLEM\_FROZEN.md, DEAD\_ENDS.md, SESSION\_SYNC\_20261201.md。**推导限制**: 禁止重复 D\_box 等标量松弛。**执行路径 (过门 1-3)**: 直攻唯一收束靶心 C\_6^{cubic}(Omega) \<\< M^eps N^{6.1034 \- eta} (eta \> 0)，或利用大平方自由核 (\> N^{9/20}) 乘积主导 Markoff 曲面计数 U\_t^{prim}(v) \<\< M^eps N^{19/75 \- eta} (共同窗) / N^{97/300 \- eta} (一般)。必须同时把同块真实整数端点 x,y in A\_j 塞进 6-prime 近共振估计。 |
| **Window C** | **外部文献精读**• Deep Research: 开启 | `READY` | [OUT\_WINDOW\_C](https://docs.google.com/document/d/1977OHPycqP2XWdkHJZJWjetSbXqDTqaT24Z-mOcCjgU/edit) (overwrite with Round 2 report) | **上下文加载**: 读取 BOOTSTRAP\_L0.md, DEAD\_ENDS.md, SESSION\_SYNC\_20261201.md。**检索负向限制**: 禁止检索自有仓库与重复 Shkredov 2018。**检索域与目标**: 专门检索 2021-2026 年多语种论文与外部代码库中：(1) 能否控制固定序号跨度差分能量 sup\_{h \!= 0} \|\|w\_h \* w\_h\|\|\_2^2 \<\< N^{8/3 \- eta}（不假设整列凸性，利用三次函数 a\_{i+h}^3 \- a\_i^3 的二阶/三阶差商或局部单调段）；(2) 多素数二次特征和 / DSJC 型判别式 Legendre 符号联合抵消工具。**硬性要求**: 每条必须过门 1 指数核算。 |

