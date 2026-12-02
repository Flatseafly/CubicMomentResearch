# CMR-UPSTREAM-AUDIT-01 — 平台母题逆向审计与最小证明义务核验

- 基线：Revision 12 / `CMR-CP01-EXTENSION-AB-20261202`
- 交付状态：`AWAITING_INDEPENDENT_AUDIT`
- 本轮裁决：`STOP_LOSS_EVIDENCE_INCOMPLETE`（证据不足，停止；不授权下一攻坚节点）
- 日期：2026-12-02（UTC+8）
- 性质：有限、只读审计；不新增命题、拆题、叶节点、数据库记录，不运行 Lean、哈希核验或专家模型。

## 0. 核心裁决

**平台的完整根题并不等于当前项目的纯立方临界阶段目标。** 根题同时要求任意整数三次多项式、全尺度任意支撑的八阶矩 $M^\varepsilon N^5$，以及四次及以上的 $M^\varepsilon N^4$。项目文档把三次残差和 Depth 0 称为严格等价，至少漏写了高次分支已另行支付的必要前提；三次残差至完整三次八阶矩的反向接口还有原始证明待恢复的证据缺口。

**平台允许从上层直接结题，但不能把行政关闭当成下层证明。** 主库程序明确支持直接验收父题后 supersede 其 live cuts，并关闭不再可达的动态子题；共享子题如仍被其他 live 路径使用，未必关闭。下层不会因此自动取得独立的 accepted proof。是否适用于指定 Depth 7/8 的当前真实路径，取决于实时状态与 DAG；本轮未取得其动态记录，不能宣布它们已关闭、可领取、已证或已被其他路线消除。

**D3 是寻找固定正收益的阶段性充分路线，而非平台验收必要条件。** 它限定纯立方（以及项目已审仿射立方子类）、$M\asymp N^2$，却额外要求无原支撑约束的统一三元组计数、二进导子及任意频率盒估计。已审 CP01 降低的是内部尾部义务；全局无条件收益仍为 0，继承条件收益 1/100 只达到 $N^{5.99}$，未支付平台 $N^5$。继续这一链条不能作为当前平台最小证明义务的默认选择。

**唯一调度决策：停损。** 不是判断 D3 不可证明，也不是宣布现有节点无价值；是现有证据尚不足以在 Depth 8、Depth 7 和已有祖先间指定一个合法、最小且可验收的攻坚节点。维持冻结，等待本报告独立审计，不开启后续证明或拆题。

## 1. 证据层级及访问结果

| 资料 | 实际读取及用途 | 边界 |
|---|---|---|
| [平台根题 registry](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/problems/goldbach/routes/exceptions/tasks/L-goldbach-polynomial-eighth-moment-support.json) | GitHub connector 直接读取 statement、元数据 | 静态登记不代表 live accepted 状态 |
| [平台 CONTRIBUTING](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/CONTRIBUTING.md)、[desk.py](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/deploy/desk.py)、[reductions.py](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/deploy/reductions.py)、[测试](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/deploy/test_cut_refute.py) | 源码/规则阅读，不执行 | 判断当前检出的 main 的一般机制，不能认证线上部署版本完全一致 |
| [平台](https://www.goldbach.tech/)、[CLI](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/tools/goldbach.py#L870) | 尝试访问站点及 CLI 指示的 `https://www.movan.tech/goldbach/api/task?lemma=...` 三个目标 ID，另尝试 goldbach.tech 对应端点；未取到有效 task JSON | 三个节点的实时状态、完整祖先链及兄弟验收均 UNKNOWN；不是 404 即命题不存在 |
| GitHub 主库动态节点检索 | 精确 ID 搜索无匹配；递归 main tree 返回 46488 paths，未 truncated；未找到两个完整 ID 对应文件，尝试 Cut<完整ID>.lean 路径 404 | 动态命题由平台生成，仓库静态路径失败不等于节点未登记 |
| [项目交接](https://drive.google.com/file/d/1By2rSHgZER7VhtXK-MVZE56DF2OtkKJd/view)、[Rev12 ZIP](https://drive.google.com/file/d/1tssz2K8wOMlTfimmOZJDRqHA7HfcAyKW/view) | 读取交接及实际下载解包；定位 MANIFEST/TARGET、Lean 签名、原始归约报告及审计 | 项目内部证据，不冒充平台实时原文 |
| [Atlas 原报告](https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit) | 获取文档并对照 ZIP `Rounds/EXP_GEN3_FINAL_01_Expert3_D3_BFC.md` 关键原始接口 | 不重审历史全部推导 |
| [Carbon 最新报告](https://docs.google.com/document/d/1TVKy9XwdFlfT6DqEmPPKVJaZ_oAksrH-/edit) | 获取文档，检查可见摘要、主定理与返回指数；未逐段复核完整证明 | 不计入 Rev12 已证成果；存在审计异议 |
| [工具库](https://github.com/Crescent12138/goldbach-grh-circle-toolkit)、[选型](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/docs/tooling/TOOLKIT_GUIDE.md)、[Cat 5](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/docs/tooling/COMMUNITY_TOOLS_CATALOG.md)、[手册](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/docs/MASTER_TECHNIQUES_HANDBOOK.md)、[JSON目录](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/docs/tool_catalog.json) | 查阅目录及第一优先级四个数学模块实际签名；另读取 PR 6875 head 源码和项目固定版本六个模块 | 目录不是验收凭证；未全审21模块；未取得平台 verified-imports 实时清单 |

Rev12 `MANIFEST.json` 记录 119 个定理、103 个依赖节点、130 条边；保持原值。`target_exponent_gain=0`，`conditional_target_exponent_gain=0.01`。Carbon 交付作为未验收参考，不能改写基线状态。本文所有 UNKNOWN 不做负面数学结论。

## 2. 平台命题逐层审计

### 2.1 Depth 0：已核对的正式静态原文

来源：`research/problems/goldbach/routes/exceptions/tasks/L-goldbach-polynomial-eighth-moment-support.json` 的 `statement` 字段。逐字抄录 Lean 声明体（JSON 转义解码）：

```lean
by
  classical
  exact ∀ P : Polynomial ℤ, 3 ≤ P.natDegree → ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ M : ℕ, 2 ≤ M → ∀ A : Finset ℕ, A ⊆ Finset.Icc 1 M →
    let K := fun t : ℝ => ∑ n ∈ A, Complex.exp (2 * (Real.pi : ℂ) * Complex.I * ((P.eval (n : ℤ) : ℤ) : ℂ) * (t : ℂ))
    intervalIntegral (fun t : ℝ => ‖K t‖^8) 0 1 MeasureTheory.volume ≤ C * (M : ℝ)^ε * (A.card : ℝ)^(if P.natDegree = 3 then (5 : ℕ) else 4)
```

量词顺序：固定任意 $P$，次数至少3；任意 $\varepsilon>0$，存在 $C(P,\varepsilon)>0$，对所有 $M\ge2$ 和所有 $A\subseteq[1,M]\cap\mathbb N$ 一致。无临界稀疏限制，无互异性限制，无额外数论假设。空集也在域内。$N=|A|$。`challenge_only: true`、`parallel: true`、`imports: []`、`depends_on: []` 是 registry 元数据，不能读成数学已证或线上获准导入所有模块。

由整数频率正交性，积分精确计数有序 $(f,g)\in A^4\times A^4$ 满足 $\sum P(f_i)=\sum P(g_i)$，允许重复。次数3为 $E_{4,P}(A)\le C M^\varepsilon N^5$；次数≥4为 $E_{4,P}(A)\le C M^\varepsilon N^4$。不是仅纯立方命题。

### 2.2 Depth 7 与 Depth 8：平台实时证据缺失；项目本地原文对照

Depth 7 ID `L-goldbach-cut-98e77cf508c112c342549166`；Depth 8 ID `L-goldbach-cut-5b31165ddb202c44682a5942`。实际线上 statement、accepted status、cuts、parents、兄弟节点 ID、各层 Depth 1–6 的精确命题无法读取。不能伪造完整逐层链。

Rev12 `TARGET.md` §1 将 Depth 8 指向 `Lean/Cut5b31165d.lean` 的 **h2**，声称 h1 已闭合、Depth 8 `takes_cuts=False`。本地 Lean 文件的真实声明为 `theorem Conjectures.Cuts.Cut5b31165d (h1 : ...) (h2 : ...) : ...`，其结论是未排除 2-vs-2 值碰撞的残差。注意：**h2 是该本地定理的前提而不是定理结论**。文件名/命题名相似不能用于证明线上动态任务 ID 与前提的映射；需要官方 receipt/task record。附件 A 逐字保存三条本地 Lean 类型供复核，明确非平台实时记录。

以下定义仅为忠实重述已存在的声明（不是新增命题或内部叶）：对 $P\in\mathbb Z[X]$，$\deg P=3$，$\varepsilon>0$，令 $C=C(P,\varepsilon)>0$，对任意 $M\ge2$、$A\subseteq[1,M]\cap\mathbb N$ 且 $N>M^{\varepsilon/3}$，考察有序 $f,g:\mathrm{Fin}(4)\to A$。本地结论计数共同满足：

1. $\sum_i P(f_i)=\sum_i P(g_i)$。
2. $\forall i,j, f_i\ne g_j$；且 $|\mathrm{im}(f)\cup\mathrm{im}(g)|=8$（后者已蕴含前者）。
3. 对所有 $i\ne j,k\ne l$，同时 $f_i+f_j\ne g_k+g_l$，$f_i^2+f_j^2\ne g_k^2+g_l^2$。是两种不等式的合取，不是仅排除二者同时相等。
4. $\sum_i f_i\ne\sum_i g_i$。
5. 不存在整数 $1\le t\le M$ 使 $P(t)=P(f_0)+P(f_1)+P(f_2)$。是指定前三项，且是在完整区间内无原像，而非只在 A 无原像、或每个三元子组均无原像。

本地 h1 再要求存在 $i\ne j,k\ne l$ 使 $P(f_i)+P(f_j)=P(g_k)+P(g_l)$；本地 h2 要求不存在这样的指标。二者计数均要求 $\le C M^\varepsilon N^5$。计数是原八元组而非指标碰撞个数；存在性/无存在性用有限集 card 正数/零写出。

| 现有对象 | 量词、域 | 计数与目标 | 退化情形与状态 |
|---|---|---|---|
| Depth 0 正式 root | deg≥3、所有 M≥2、所有 A、C 对 M,A 一致 | 完整有序 8 元，三次 N⁵，高次 N⁴ | 不排除任何退化；静态原文 VERIFIED，live UNKNOWN |
| Depth 1–6 | UNKNOWN | UNKNOWN | 未取得实际祖先链，不能凭历史推定哪一分支已证 |
| Depth 7 正式节点 | UNKNOWN | UNKNOWN | 项目映射为 h1/h2 之前的母题；本地结论可读，线上一致性未证 |
| 本地母题结论 | deg=3, N>M^(ε/3)，上述 1–5 | 残差（容许 2-vs-2 值碰撞），N⁵ | 本地 cut 源码存在；不证明任一前提已验收 |
| 本地 h1（兄弟） | 同上，加存在 2-vs-2 值碰撞 | 碰撞子集 N⁵ | 项目历史称已闭合；可由 E₂ 界数学消费，官方状态 UNKNOWN |
| Depth 8 正式节点 | UNKNOWN | UNKNOWN | TARGET 指向下行 h2，实际登记未认证 |
| 本地 h2 | 同上，加无 2-vs-2 值碰撞 | 最小已知残差 N⁵ | 项目内部尚未闭合；保留全部结构，不代换为完整矩 |

### 2.3 残差与完整矩：精确逻辑关系

- 同域内，完整三次 $E_{4,P}\ll M^\varepsilon N^5$ **无条件蕴含**本地 h2、本地 h1 和本地母题，因为都是子集计数。
- 本地 h1 与 h2 对本地结论按有限集穷尽、互斥划分；同一个 $P,\varepsilon$ 的两个一致常数相加即可。本地母题也分别蕴含 h1 与 h2。这是本地类型的逻辑事实，不是线上 accepted 证明。
- h1 碰撞项可直接消费已知 $E_{2,P}(A)\ll M^\varepsilon N^2$：每个固定左右二元指标组合，已选二元 P 和相等，剩余二元 P 和也相等，至多 $E_2^2$；有限指标选择成本为常数，预留 ε/2。因此甚至为 $\ll M^\varepsilon N^4$。无需 D3。这是核验已有接口的计数消费，不新增研究任务。线上兄弟是否已验收仍未知。
- 密度门槛本身没有新增证明难度：$N\le M^{\varepsilon/3}$ 时 $E_4\le N^8\le M^\varepsilon N^5$。其余被滤掉的退化项必须逐项支付，不能把不等式条件直接删去。
- 项目 `THEOREMS.json` 的 `Audit_ThmA` / `Audit_Sec10` 标为 `math_audited`、`lean_verified=false`、`evidence_status=raw_proof_pending_recovery`，`proof_location=Proofs/INDEX.md (legacy summary; raw proof pending recovery)`；前者结论 `E_{4,P}(A) = |V_P(A;M)| + O_{P,eps}(M^eps N^5)`，后者声称加权限制等价。`scale_regime=Full_critical_sparsity` 不能仅凭标签推出全域。继承已有内部审计记录但此次未取得原始逐项证明，特别是平方和相等、三项值原像等退化项是否在任意三次、所有 M,A 上支付且与 h2 完全同一集合，不能重新盖章。
- 故：若 Audit ThmA 的 $V_P$ 确是 h2、所有补集支付及量词一致，则 h2 与**完整三次分支**等价（吸收常数及 ε）；当前只能给这条带作用域的条件归约。若 $V_P$ 实为 h1+h2 之前残差，则还要消费 h1。即便三次等价已证，**不等于完整 root**，还需四次以上所有分支已证。加权 $\ell^{8/5}\to L^8$ 的历史接口也不能改变次数域；由集合估计至一般系数需处理层集与相位/对数损失，当前不重证。

## 3. 平台验收机制（源码证据，不是经验推断）

来源： [CONTRIBUTING.md](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/CONTRIBUTING.md)，[desk.py L1449–1458](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/deploy/desk.py#L1449-L1458)，[reductions.py L235–246](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/deploy/reductions.py#L235-L246)，[reductions.py L397–473](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/deploy/reductions.py#L397-L473)，[desk.py L2496–2507](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/deploy/desk.py#L2496-L2507)。

1. 正式提交以冻结声明及允许导入为准，独立验收通过才登记 accepted proof；不能用较弱阶段估计替代要求。
2. `reductions.assembly_plans` 收集某一拆法的全部 accepted/assembled 前提，按 binder 顺序组合；`complete` 写入父题证书并调用 `settle`。即实际的 upward assembly 是 AND，不是只证一个子题即结题；多个替代拆法按 OR。
3. `desk.settle` 对已 settle 的 parent 将 live reductions 更新为 `superseded`，重新计算 `inactive_tasks`，释放符合 `run_id IS NULL` 等条件的未提交活动租约；不会给每一个后代伪造 accepted proof。
4. `inactive_tasks` 使用非 cut 根出发，经 `state='live'` 的 cut 边递归计算 reachable；失去所有活路径的动态任务 inactive。状态序列化将这些任务标 `claims_closed=True`、原因 `cut_inactive`。共享子题还可达则不自动关闭。测试 `test_cut_refute.py` 约 L277 展示 exclusive 与 shared 任务区别；该测试是 refutation 情形，不能误引为直接父题 proof 测试。
5. 所以，**直接证明某个现有祖先、正式验收且使当前子题失去全部 live 可达路径，可以行政关闭当前拆题，不要求先证明该叶。** 但结题对象是祖先，子题行政关闭不是独立证明验收，不自动获该子题 credit。反之若祖先只数学上已证、未提交/验收，或子题共享于其他 live cut，则不保证行政关闭。是否还可直接领取 Depth 7、或某个更上层节点，必须依真实 live 记录，本轮不能确定。

### 3.1 逻辑关系图（实线为数学接口；虚线为待证/未核实；不代表实际 live DAG）

```mermaid
flowchart TD
  R[正式 Root: degree 3 N^5 / degree >=4 N^4]
  C[完整三次矩 N^5]
  H[四次及以上 N^4]
  P[本地母题结论: 条件1-5]
  A[本地 h1: 有值碰撞]
  B[本地 h2: 无值碰撞]
  J[历史补集支付 Audit ThmA: 原证待恢复]
  R --> C
  R --> H
  C --> P
  P --> A
  P --> B
  A --> AND[本地 cut: h1 AND h2]
  B --> AND
  AND --> P
  P -. 与补集支付合用 .-> J
  J -. 条件反向 .-> C
  C --> BOTH[三次 AND 高次]
  H --> BOTH
  BOTH --> R
  X[Depth 1-7 正式动态链 UNKNOWN] -. 待平台记录 .-> R
  Y[Depth 8 正式节点 UNKNOWN] -. 项目映射未认证 .-> B
```

行政机制另图：`祖先 accepted → 该祖先 live cuts superseded → 重新计算可达性 → 独占且无活路径的动态后代 claims_closed`；**没有** `祖先 accepted → 后代 independently proved` 边。

## 4. Revision 12 内部证明负担逆向核对

主源：`TARGET.md`、`FRONTIER.md`、`Rounds/EXP_GEN3_FINAL_01_Expert3_D3_BFC.md`、`Rounds/AUDIT_TARGETED_R2_20261202.md`、`Rounds/EXP_GEN3_FINAL_03_Expert3_CHECKPOINT_01.md`、`Rounds/AUDIT_CP01_EXTENSION_AB.md`。下列都是既有对象，不引入新目标。

| 路线/已有节点 | 真正作用域和输出 | 相对正式 h2 的额外负担或缺口 | 逻辑性质 |
|---|---|---|---|
| 正式 h2（项目本地映射） | 任意三次，N>M^(ε/3)，全部原滤器；N⁵ | 无需控制已排除退化或无关集合/频率 | 正式待核对任务 |
| 完整三次矩 | 所有 A,所有 M,任意三次，N⁵ | 丢弃6组约束；补集支付成功才可称等价 | ⇒ h2；反向依旧证据缺口 |
| 旧 frozen blocks | 纯立方、M~N²，B₀=N^(39/20), H=N^(503/300), Q~N^(1/3), m=N^(2/3)；块内差卷积 N^(5−δ₀) | 块结构与原支撑不自动对应；丢弃互异等条件；上返未认证 | TARGET 明示 UNVERIFIED RETURN CHAIN；暂停 |
| Atlas D3 全局返回 | 纯立方/已审仿射立方子类 b²=3ac，M~N²；固定 F=x³+2y³+4z³ 的真实三元组 | 移除 A、非碰撞、端点互异等条件；用全高度整数表示上界；本身仍未达 N⁵ | 已审条件充分返回，不是 h2 等价 |
| D3_SFR_HIGH_R2 | 对全部高导子 r|Q、全部奇 w 的中心 Fejér 加权本原和，统一归一化预算 | 均匀所有 w/导子，而原题无这种量词；模计数可能含非整数等式解 | 直接 OR 充分路线；在已证低导子支付后与旧 SFR-high 等价 |
| 任意盒 D_η | 所有轴平行整数盒 B⊆[-r^(5/8),r^(5/8)]³，删小盒和有理平方方向后的和 ≤r^(1+η+ε) | 从固定中心权变为任意位置、长宽各异的盒；全盒控制不是 SFR 必要条件 | 单向 ⇒ Fejér 返回 |
| D3-LV2 | ordinary modes 低 valuation 的联合带符号相关和 ≤r^(101/50+ε) | 额外相关和、平移与频率几何；不应逐 t 取绝对值/强制各分支分别小 | ⇒ D_0.01 / SFR；并非逆推 |
| CP01 extensions A/B | 对已定义普通模式和简单集合的 Wiener norm、共享类二阶矩及 signed tail | 复杂算术截取和固定低 u 仍在残差；不能推广到任意掩码 | 已证内部支付，联合残差与 LV2 在已支付误差内等价 |

### 4.1 指数与量词账本

原 Atlas 报告 §1–3：反设完整纯立方矩 $E_4\ge N^{6-\delta}$，提取真实纤维共同邻域；选最大二进赋值层，去公共幂，得到奇正数集 $U\subset[1,H]$。存在奇数 t 使 F=t 的有序三元组数至少 $N^{1-28\delta-o(1)}$。该下界允许三元坐标重复。用所有奇正整数盒 $[1,H]^3$ 的一致上界 $\ll H^{\theta+\varepsilon}$（$H\le M$）消费时，临界 M~N² 得 $\delta_{net}=(1-2\theta)/28$，仅 θ<1/2 给正收益。该统一上界与原 h2 的无原像、无跨边二元碰撞和八端点互异性没有形式等价；未证明 h2 反推这一整数表示上界。

沿用固定 $Q=2^{\lfloor(8/3)\log_2 H\rfloor}$、$J=\lfloor Q/(4H)\rfloor$；$r=2^j\mid Q$，奇 w。$\Omega_r(w)=\{\mathbf x\bmod r:\ x_i\text{奇}, F(\mathbf x)\equiv w^3\pmod r\}$；$K_r(w;\mathbf m)=r^{-1}\sum_{\Omega_r(w)}e_r(\mathbf m\cdot\mathbf x)$ 对至少一奇坐标的本原频率，其余置零。$\omega_r(m)=(1-Q|m|/(rJ))_+$，$T_r(w)=\sum_{\mathbf m}\prod_i\omega_r(m_i)K_r(w;\mathbf m)$。低导子 cutoff $r_1=2^{\lfloor(2878/1875)\log_2 H\rfloor}$ 已支付。

`D3_SFR_HIGH_R2` 剩余 $\max_{r\mid Q,r>r_1,w\ odd}|T_r(w)|/r\ll H^{2/75+\varepsilon}$；保留权重和归一化；不能用素数模工具代替。顶导子频率半径至 $r^{5/8}$。若统一预算 $H^{\sigma+\varepsilon}$，非负 σ<1/6，则 θ=1/3+σ、δ=1/84−σ/14。σ=2/75 给 δ=1/100。即使 σ=0，这一固定 Q 返回的账面最强节省也只有 1/84（零频项 θ=1/3 的基线），不能凭增强局部抵消直接取 δ=1。D_η 给 δ=(1−16η)/84；η=1/100 恰为 1/100。历史表述中“任何正收益”对应的是阶段目标而非正式平台目标。**实际 0、条件 0.01、与 N⁵ 尚差 0.99 个 N 指数；M~N² 时任意 ε 不能吞固定 0.99。**

旧 frozen block 的 naive $Q^4\mathscr E(r)\ll N^{19/3-\delta_0}$（TARGET §3）不推出 N⁵；就这一粗估而言需 δ₀≥4/3（还需 ε 和上返适用域）。不因为有局部 N^(5−δ₀) 便宣称整题完成。

### 4.2 LV2 与 CP01：可支付但不越界

`D3_LV2` 的冻结对象为 $R=r^{5/8}$、$L_* =\max(1,\lfloor R/8\rfloor)$，$\Re\sum_{s=2}^3\sum_{2\le v\le j-2,v<\alpha_s j}\sum_{t\in\mathscr T(v,s)} U_{L_*}(t)\ll r^{101/50+\varepsilon}$，$\alpha_2=171/400,\alpha_3=41/100$；沿用 Atlas 定义、折叠模近径向、三角权重及非零 b。逐分支 A、B 界是充分 AND；已支付误差下联合剩余才与原 LV2 等价，不能由联合界推出每支小，更不能由 SFR 反推 LV2。

Rev12 审计明确：ordinary mask $A(f)\le9j$；简单 $P_{easy}$ 与其补集 Fourier 范数 $O((1+j)^4)$，并非任意复杂算术截取。共享类界（$d=2^U,q=r/d,S$ 按 CP01 原定义）为 $\sum Z_\eta^2\ll r^\varepsilon(q^2S^3+qS^6+q^4S/d^2)$，仅 $\lceil j/3\rceil\le U\le\lfloor3j/8\rfloor$。零平移 b=0 扣除后 $|C_f(U)|\ll r^\varepsilon A(f)(R^3+r^{11/4}d^{-2})$。在 $U_B=\lceil73j/200\rceil$ 支付尾部（指数 101/50）；不是 cutoff j/3，也不是逐模式绝对值界。β=1/3 真实对角上界指数 29/12，目标 353/150，差19/300；上界差距不是下界障碍。仍须保留原审计写明的联合余项：固定 u=3..6，三种临界赋值向量在 7≤u<U_B，以及 $D_B\setminus P_{easy}$ 在 3≤u<U_B；$P_{hard}$ 的低部不得二次支付。

本轮只确认上述已经审定接口的消费范围。它们对正式残差没有独立 N⁵ 返回，对全三次、全尺度及高次无直接证明效力。

### 4.3 Carbon（未正式入库）

报告提供二维切片盒界、导子 Fejér 估计及 I–III 障碍分析。按可见声明，固定 m₁ 的盒和 $\ll r^{1/10+\varepsilon}L^{8/5}$，$L\le r^{2/3}$；导子界 $|T|/r\ll r^\varepsilon\min(r^{17/10}/H^{13/5},r/H)$，所述 r 域须与实际 r|Q 交叉。报告称 cutoff 可推至 394/255 等。即便暂接受所写上界，顶导子 r~H^(8/3) 的 min 仍为 $H^{5/3}$ 量级，不达 σ<1/6（第一项更大）。这是上界不足，不是数学下界或原题反例。报告存在待审争议；对其短盒等价、连续模型、UFD/参数化等陈述不重新认证，不把所声称改进写入 Rev12，不宣称解决真实整数 D3 或正式残差。Carbon 完整论证未逐行读审，未作采信判定。

## 5. 外部及社区工具可消费性

状态标记：**EXT** 外部仓源码签名可读/自述验证记录，不等于平台已准入；**PR** 尚未合并的候选；**DISC** 社区待审讨论；**LOCAL** 项目固定版本源码与既有验证记录。没有重新编译或检查全部传递依赖，未能访问 verified-imports 在线清单，因此没有将任何 EXT/PR/DISC/LOCAL 标作平台已正式验收可导入。即使数学上可消费，也需平台准入或在许可范围内移植并独立验收。

### 5.1 第一优先级：工具库数学声明

下表源码位置均相对于 [lean/GoldbachCircleToolkit](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/tree/main/lean/GoldbachCircleToolkit)；行号为本轮读取 main 时的定位。记 k=P.natDegree、E₂/E₃ 为四/六阶有序计数、τ 为正整数除数函数、N=|A|；T 是明确的除数上界参数，不凭空假设常数。

| 定理、源码 | 精确输入（数学重述） | 输出 | 对应已有节点 / 直接消费？ | 欠缺 |
|---|---|---|---|---|
| EXT [PolynomialEnergyKit](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/PolynomialEnergyKit.lean#L48) L48,72 | 整系数 P、非恒定次数 k、有限整数 A；固定值 | 单值纤维≤k；等值有序对≤kN | 退化支付，可直接消费 | 非值碰撞八元未处理 |
| EXT 同文件 [L216](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/PolynomialEnergyKit.lean#L216) | k≥2；δ≠0 | 非零 P 差纤维≤2(k−1)τ(|δ|) | 本地 h1 及等差退化，直接 | δ=0 用单值纤维；仍须合计 |
| EXT 同文件 L291 / L387 | k≥2；E₂ 的 T 控制所有非零 P 差，E₃ 的 T 控制非零二元和差 | E₂≤(k²+2(k−1)T)N²；E₃≤kNE₂+2(k−1)TN⁴ | h1 已有 N⁴ 支付；相同端点等退化可消费，不需重推 | 六阶 N⁴ 并非 N³；E₄ 朴素再接仍 N⁶；原 h2 排除这些退化 |
| EXT 同文件 L1093 / L1173 / L1248 | Eisenstein 范数 x²+xy+y²=m>0；固定三元组的一次和、平方和 S₁,S₂；T 控制相应正整数 m，2m=3S₂−S₁² | 范数纤维≤6τ(m)；三元固定联合纤维≤max(1,6T)，二参数三元能量≤max(1,6T)N³ | 可支付固定线性+平方纤维，涉及原题已滤退化 | 原题不等而非固定相等；缺实际联立和合计，不能直接完成残差 |
| EXT [WeylDifferencingHuaKit](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/WeylDifferencingHuaKit.lean#L1396) L1396 | 任意有限整数支撑 A、整多项式 P、整数矩阶 | 积分与 polyEnergy 精确对应 | root 与计数形式直接消费 | 仅恒等式无指数收益 |
| EXT 同文件 [L1993](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/WeylDifferencingHuaKit.lean#L1993) | deg P=3；整数区间 Icc，card≤L；区间上 |P(n)|≤V；T 控制 1..4V 的 τ | 区间八阶矩≤(432+144T+24T²)L⁵ | 稠密区间或已知短包络可直接使用；任意稀疏 A 仅可用整区间计数支配 | L 不自动等于 N；临界整区间为 M⁵，非 N⁵ |
| EXT 同文件 L445,606,1128,1428 | 一维整数区间和、整数多项式差分；次弧有互素有理逼近及除数输入；全次数 Hua 的差分条件 | 带符号/取范数 Weyl 差分、次弧显式界、区间 Hua | root 的常规区间层；不直接用于 D3 | K_r 非一维原多项式区间和；模 2^j、驻点相位与联合低位抵消未支付 |
| EXT [PolynomialMomentBarrierKit](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/PolynomialMomentBarrierKit.lean#L188) L188,302 | 二次能量；r≥1（通用版本 r≥2）；0<α<1（通用 α<1/2）；C>0；分别 η+αβ<(2r−2)α，或 1+η+αβ≤2rα | 任意下限之外存在整数域和子集违反对应二次矩幂上界；以实际签名为准 | 排除适用域内二次黑盒策略 | 不可迁移为三次 h2 障碍；不能把 α 参数擅自强化为额外 cardinality 等式 |
| EXT [QuadraticStructuralDecompKit](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/lean/GoldbachCircleToolkit/QuadraticStructuralDecompKit.lean#L198) L198 | A 自然数且正，D、τ≥1 的阈值（D 按源码自然数域） | 重整除纤维清单（除数>D，每纤维≥τ）与剩余部分（每重纤维<τ）分解，基数和守恒 | 可复用结构分解，不是能量节省 | 需要实际能量消费；不新设结构假设 |
| EXT 同文件 L255,306 | 平移区间二次型，rL²<2N₀；平移 AP，d≥1，rL gcd(2r₀,d)≤d | 二次和相等推出一次、平方和分别相等 | 原题若有相应二次限制方可用 | 任意 A、三次多项式和 D3 不满足这些前提 |

除数界 $M^\varepsilon$ 来自固定 P 后整数值高至 $O_P(M^k)$ 并使用缩小 ε 的除数上界；不能让 C 随 A,M 变化。已读四模块足够判断它们能显著减少**退化分支的重推工作**，但不能消除本地 h2 的非退化核心。第二优先级未逐模块核对；由于当前没有合法切换的正式节点，未把 Weil/Kloosterman/Fejér/色散目录声称列作已支付输入。已有 CP01 使用真实二进 Fourier/Wiener；任何替换需匹配模数、权、正负号和归一化，不得把完整和的假设当结论。尤其不使用 GRH 给无条件命题。

### 5.2 社区 Cat 5：状态与签名

目录 [Cat 5 L126–129](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/blob/main/docs/tooling/COMMUNITY_TOOLS_CATALOG.md#L126-L129) 区分候选和外部仓。实际查询平台 [PR #6875](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/6875) 返回 state=open, merged=false, draft=false，head `a652305e17b475f21aaad60c36fae4932cbea292`；直接读该 head 源码，而非 PR 标题。当前 main 递归 tree 无下列同名模块路径；平台 verified-imports 未取得。故按 PR 候选处理，不能声称 accepted。其他讨论的验收尚未核实。

| 工具及位置 | 输入 | 输出 | 可消费节点及限制 |
|---|---|---|---|
| PR [HuaCubicIntervalEighthMoment L2014](https://github.com/m-rui001/goldbach-proofs/blob/a652305e17b475f21aaad60c36fae4932cbea292/lean/Conjectures/Goldbach/HuaCubicIntervalEighthMoment.lean#L2014) | 固定任意三次整数 P，ε>0，C 一致；完整区间 1..n | I₈≤C n^(5+ε) | 稠密完整区间可用；稀疏 root/h2 不自动成立 |
| PR [HughesWooleyCubicEighthMoment L3037](https://github.com/m-rui001/goldbach-proofs/blob/a652305e17b475f21aaad60c36fae4932cbea292/lean/Conjectures/Goldbach/HughesWooleyCubicEighthMoment.lean#L3037) | P deg3、ε>0，∃C 后 ∀M≥2, A⊆[1,M] 有限整数集 | I₈≤C M^(1+ε)N⁴ | 任意支撑基线；M~N² 得 N⁶，不是 N⁵；高次不适用 |
| PR 同文件 L3044/3050 | 同类全域一致量词；后者使用有序四元组的 ldiff 线性差像 | E₃≤C M^ε N⁴；I₈≤C M^ε N⁴·card(image ldiff) | 小差集结构时有用；原 h2 的线性不等不保证差像仅 N M^ε |
| PR `SparseTwoParamCubicEighth`、`SparseGeneralCubicTwoParamEighth`（PR #6875 patch） | A,M 先于 ∃C；双参数相等，general 额外正 c₃、3c₃+c₂≥1 | N⁵ 形式的双参数计数 | **签名常数可依赖 A,M，不能直接当平台一致界**；h2 排除总一次和相等；一般三次的系数限制也不自动满足 |
| PR `SparsePolynomialSixthMoment.lean` L5456,L5476,L5578（同 head） | 固定 P，任意 M,A 的一致量词，次数域分别按声明；三次双参数需等一次和与 P 和 | 六阶 N⁴，四阶 N²，三次双参数六阶 N³ | 已滤退化及基线；仍无非退化八阶 N⁵ |
| DISC `MomentLadder` / `CubicPairSumFibre` / `GmUnsmoothingReduction` | Cat 5 对应讨论 #6863/#6670/#6664 | 实际定理签名与 accepted 状态未取得 | 不依目录名称宣称可消费；无法确认消除任何开放节点 |
| LOCAL/EXT `FourDistinctBlockSpectrum` / `RatioChordAndGcdBudget` | 项目固定源码；见下表 | Newton 分块及比例弦恒等式等 | 可复用局部接口；不是平台接受的完整 root 证明 |

PR #6875 数学证明未在本轮重审或编译；本轮确认的是声明作用域与 PR 状态。四/六阶常规方法不应重复攻坚。双参数声明即便修改为真正 uniform，也仅处理等一次和分支而非 h2 的不等分支；这里不提出任何修订、拆题或新假设。

### 5.3 项目固定提交的形式化模块

固定版本 [14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean](https://github.com/Flatseafly/CubicMomentResearch/tree/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean)。读取重点六文件实际定理签名；下表按定理名定位，避免与 Rev12 ZIP 行号混同。Rev12 `Lean/TOOLCHAIN.md` 自述已验证，不重新编译，不冒充当前平台导入许可。

| 工具定理及源码 | 精确输入 | 精确输出 | 对应原题 / 直接消费 | 欠缺 |
|---|---|---|---|---|
| [ThreeMomentDivisorBound.lean](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/ThreeMomentDivisorBound.lean) `threeMoment_quad_card_le` | ε>0，∃C>0，∀M≥2, 整数 l,μ,ν；四端点在 [1,M] 且两两互异，固定 2-vs-2 一、二、三次差 | 纤维≤C M^ε；恒等式 4lν−3μ²−l⁴=−12(a−c)(a−d)(b−c)(b−d) | **最贴近 h2 的互异条件**；固定三差的界可以直接引用 | P 差仅提供 aν+bμ+cl，l、μ 不是固定，不能把纤维上界当总计数；缺合计，不能任意删去变量 |
| [TwoMomentSumDivisorBound.lean](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/TwoMomentSumDivisorBound.lean) `fixed_x1_nondeg_fiber_card_le`, `R2_le_rpow_mul_card`, `R2_sq_sum_le` | A⊆正整数 [1,M]；正向双弦 xᵢ>yᵢ；固定 l=Σ(xᵢ−yᵢ), c=Σ(xᵢ³−yᵢ³)；第一条另固定 x₁ 且 (l−x₁)³−c+x₁³≠0 | 非退化固定纤维≤CM^ε，R₂(l,c)≤CM^εN，任意有限 T 上 ΣR₂²≤CM^ε N·chordCount(A)²≤CM^εN⁵ | 可直接消费正向双弦且一次、三次总和同时匹配 | h2 总一次和不等，不能用对角 l 匹配界支付跨 l；一般三次未覆盖 |
| [Rounds30to32Core.lean](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/Rounds30to32Core.lean) `endpoint_congruence_of_cube_diff`、`card_filter_mod_interval_le` | u₁,u₂ 奇，共同 v，3v≤k，2^k divides ((2^v u₁)³−(2^v u₂)³)；区间指定模剩余 | 2^(k−2v) divides 2^v(u₁−u₂)；长度 L 的单剩余类≤L/mod+1 | 可用于已有二进 D3 局部刚性 | 不给联合多变量带符号抵消 |
| [ParametricBlockChordSplit.lean](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/ParametricBlockChordSplit.lean) `eightTupleBalanceCount_eq_weightedAddEnergy`, `weightedAddEnergy_eq_sum_conv_sq`, `weightedAddEnergy_le_sup_mul_addEnergy` | 冻结块 J,B 覆盖 A、A⊆[1,M]，按源定义正向同块弦；非负权 w≤W；T 覆盖和集 | 块内 balance 精确等于加权能量；卷积平方恒等；≤W⁴·addEnergy | 旧冻结块及块内结构 | 非完整 root；未认证跨块上返 |
| [CubicChordFiniteDiff.lean](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/CubicChordFiniteDiff.lean) `vertical_diff_factor`、`vertical_diff_dvd_and_unique` | 整数 b,w,p,h；第二条 h,w≠0 且给定同一差 t | 竖直差=3phw(2b+w+ph)；固定归一化 t 时相应整除与 b 唯一 | 原 h2 非重复端点、局部弦归约可引用 | 无全量碰撞计数；一般三次需对应恒等式 |
| [Rounds35to40Core.lean](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/Rounds35to40Core.lean) `four_cross_diff_identity`、`same_h_cubic_diff_factor`、`three_factor_collision_identity`、`eq_of_three_factor_diffs` | 四端点三矩差或同弦差 h、原签名的三因子条件 | 交叉差恒等式、同 h 因式分解及三因子固定时注入 | 与互异、一次/平方和限制相关，局部直接消费 | h2 允许不同 h，且未固定三差；不存在自动 N⁵ 合计 |
| [FourDistinctBlockSpectrum.lean](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/FourDistinctBlockSpectrum.lean) `distinct4Sum_eq_newton`, `sum_l4_norm_le`（Rev12 文件定位） | 有限 J、实函数 f；有限频率 Ξ 及实 V | ordered distinct4Sum=p₁⁴−6p₁²p₂+3p₂²+8p₁p₃−6p₄；ℓ⁴ Minkowski | 块去重和已有块组合恒等式 | 不给四互异块额外节省；没有已证全局返还 |
| [RatioChordAndGcdBudget.lean](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/RatioChordAndGcdBudget.lean) `proportional_cubic_diff_identity`、`proportional_window_abs_bound`、`exists_common_divisor_ge_of_gcd_ge`、`sum_filter_dvd_swap` | 整数比例弦 a,b、共同窗口及源签名比例约束；gcd 阈值 | 比例差恒等式、窗口上界、公共因子存在及有限和交换 | 可复用算术预算 | 原题不保证比例/窗口；不是统一稀疏矩估计 |

由此，原 h2 中真实互异性及三矩差耦合是与现有工具天然对接的结构；但不能为了使用它们强行加入固定三差或等一次和。D3 本身对这些过滤条件利用有限：通过完整矩反设提取真实纤维，随后控制所有整数盒及频率对象。**丢掉结构确实增加统一性负担，不等于数学难度已经证明更大。** 对任何现有正式开放节点，本轮未发现一个已准入且签名、量词、指数完全匹配的现成定理可一键结题。

## 6. 下一阶段价值比较与停损

| 候选（仅现有） | 原结构保留 | 可能的实际价值 | 证明难度/验收判断 |
|---|---|---|---|
| Depth 8 直接证明 | 若项目映射正确，保留全部6组滤器及密度门槛；本地最细 | 避免 D3 新增的统一 w/导子/盒；三矩联合纤维工具天然可消费；不承担已滤掉退化 | 难度 UNKNOWN；官方类型、当前可领取状态 UNKNOWN |
| Depth 7 直接证明 | 若映射正确，保留前5组，允许 h1 碰撞 | h1 可由已有 E₂ 快速数学支付；若正式 accepted 且独占路径，可关闭 Depth 8，无需另提交子题 | 与 h2 在 h1 支付条件下等价，不必然更容易；实际平台状态 UNKNOWN |
| Depth 1–6 已有祖先 / root | 向上可能恢复原结构也可能扩大域，未得链不猜；root 无滤器且含高次 | accepted 可使独占动态后代停止；但完整 root 明确有更广次数与密度域 | 祖先具体数学难度 UNKNOWN；root 绝非仅三次 N^5；高次兄弟状态 UNKNOWN |
| 继续 D3/SFR/LV2/CP01 | 保留纯立方临界与真实纤维起始结构；后端最坏情形广 | 已有大量可复用内部支付，适合独立阶段研究；直接 SFR 比 arbitrary box 少一层统一量词 | 只承诺条件 N^5.99，未达正式 N⁵；无证据证明该路线必要或更易；保持冻结 |

证据支持的结论是：不能继续以“只要获得任意正指数收益就完成平台题”为调度前提；不能默认上游行政关闭必定发生；不能以本地历史摘要代替正式动态原文。若用户的目标仅为平台核验，必须按实际可领取的现有节点的冻结类型组织证明。但本轮**不指定攻坚节点**，原因是缺少两条动态记录、Depth1–6 真实祖先链和兄弟验收记录、历史补集支付原证、以及工具准入清单。它们是审计证据，不是新数学叶节点。没有足够证据时唯一推荐为 `STOP_LOSS_EVIDENCE_INCOMPLETE`；不自动续轮。

## 7. 可消费成果与明确不可消费范围（归档结论）

- 已核验根题原文；可直接纠正项目对“Depth0”的次数域口径，但本轮不修改数据库。
- 平台一般行政关闭与 upward assembly 机制有源码依据；是否作用于这条 DAG 未获 live 证据。
- 本地 cut 是严格有限集划分接口；h1 碰撞可用已有 E₂ 数学支付。既有三矩、双矩、有限差分工具对原结构有价值；未发现直接解决 h2 的已认证输入。
- 旧 Audit ThmA/Sec10 保留内部原审计状态，不擅自撤销；但此次反向等价独立审计未完成，不得作为完整根题的新认证。
- CP01 局部进展保持 Rev12，条件与无条件严格区分；Carbon 未验收，所有新增结论不消费。二次黑盒障碍仅在二次域有效，D3 任意盒/特定模短盒障碍不构成原 h2 反例。
- 没有重新验证哈希、编译 Lean、运行实验、修改项目数据库、创建新命题/拆题、调用专家或派发后续任务。仅交付本报告。报告内容需要独立审计，非平台提交。

## 附件 A. Revision 12 本地 Lean 声明原文

来源：Rev12 ZIP `Lean/Cut5b31165d.lean` L8–11；这是实际取得的本地声明，并非未能取得的线上 Depth7/8 动态记录。下方保留 h1、h2、母题的完整量词和滤器（仅附声明，不附证明体）。

```lean
theorem Conjectures.Cuts.Cut5b31165d
    (h1 : ∀ (x1 : Polynomial ℤ), x1.natDegree = (3 : ℕ) → ∀ (x3 : ℝ), (0 : ℝ) < x3 → ∃ (x5 : ℝ), (0 : ℝ) < x5 ∧ ∀ (x6 : ℕ), (2 : ℕ) ≤ x6 → ∀ x8 ⊆ Finset.Icc (1 : ℕ) x6, (↑x6 : ℝ) ^ (x3 / (3 : ℝ)) < (↑x8.card : ℝ) → (↑{x11 ∈ {x11 ∈ {x11 ∈ {x11 ∈ {x11 ∈ (Fintype.piFinset fun (x11 : Fin (4 : ℕ)) => x8).product (Fintype.piFinset fun (x11 : Fin (4 : ℕ)) => x8) | ∑ x12 : Fin (4 : ℕ), Polynomial.eval (↑(x11.1 x12) : ℤ) x1 = ∑ x12 : Fin (4 : ℕ), Polynomial.eval (↑(x11.2 x12) : ℤ) x1 ∧ ∀ (x12 : Fin (4 : ℕ) × Fin (4 : ℕ)), x11.1 x12.1 ≠ x11.2 x12.2} | ∀ (x12 x13 : Fin (4 : ℕ) × Fin (4 : ℕ)), x12.1 ≠ x12.2 → x13.1 ≠ x13.2 → x11.1 x12.1 + x11.1 x12.2 ≠ x11.2 x13.1 + x11.2 x13.2 ∧ x11.1 x12.1 ^ (2 : ℕ) + x11.1 x12.2 ^ (2 : ℕ) ≠ x11.2 x13.1 ^ (2 : ℕ) + x11.2 x13.2 ^ (2 : ℕ)} | (Finset.image x11.1 Finset.univ ∪ Finset.image x11.2 Finset.univ).card = (8 : ℕ) ∧ ∑ x12 : Fin (4 : ℕ), x11.1 x12 ≠ ∑ x12 : Fin (4 : ℕ), x11.2 x12} | {x12 ∈ Finset.Icc (1 : ℤ) (Int.ofNat x6) | Polynomial.eval x12 x1 = Polynomial.eval (↑(x11.1 (0 : Fin (4 : ℕ))) : ℤ) x1 + Polynomial.eval (↑(x11.1 (1 : Fin (4 : ℕ))) : ℤ) x1 + Polynomial.eval (↑(x11.1 (2 : Fin (4 : ℕ))) : ℤ) x1}.card = (0 : ℕ)} | (0 : ℕ) < {p ∈ (Finset.univ : Finset ((Fin (4 : ℕ) × Fin (4 : ℕ)) × (Fin (4 : ℕ) × Fin (4 : ℕ)))) | p.1.1 ≠ p.1.2 ∧ p.2.1 ≠ p.2.2 ∧ Polynomial.eval (↑(x11.1 p.1.1) : ℤ) x1 + Polynomial.eval (↑(x11.1 p.1.2) : ℤ) x1 = Polynomial.eval (↑(x11.2 p.2.1) : ℤ) x1 + Polynomial.eval (↑(x11.2 p.2.2) : ℤ) x1}.card}.card : ℝ) ≤ x5 * (↑x6 : ℝ) ^ x3 * (↑x8.card : ℝ) ^ (5 : ℕ))
    (h2 : ∀ (x1 : Polynomial ℤ), x1.natDegree = (3 : ℕ) → ∀ (x3 : ℝ), (0 : ℝ) < x3 → ∃ (x5 : ℝ), (0 : ℝ) < x5 ∧ ∀ (x6 : ℕ), (2 : ℕ) ≤ x6 → ∀ x8 ⊆ Finset.Icc (1 : ℕ) x6, (↑x6 : ℝ) ^ (x3 / (3 : ℝ)) < (↑x8.card : ℝ) → (↑{x11 ∈ {x11 ∈ {x11 ∈ {x11 ∈ {x11 ∈ (Fintype.piFinset fun (x11 : Fin (4 : ℕ)) => x8).product (Fintype.piFinset fun (x11 : Fin (4 : ℕ)) => x8) | ∑ x12 : Fin (4 : ℕ), Polynomial.eval (↑(x11.1 x12) : ℤ) x1 = ∑ x12 : Fin (4 : ℕ), Polynomial.eval (↑(x11.2 x12) : ℤ) x1 ∧ ∀ (x12 : Fin (4 : ℕ) × Fin (4 : ℕ)), x11.1 x12.1 ≠ x11.2 x12.2} | ∀ (x12 x13 : Fin (4 : ℕ) × Fin (4 : ℕ)), x12.1 ≠ x12.2 → x13.1 ≠ x13.2 → x11.1 x12.1 + x11.1 x12.2 ≠ x11.2 x13.1 + x11.2 x13.2 ∧ x11.1 x12.1 ^ (2 : ℕ) + x11.1 x12.2 ^ (2 : ℕ) ≠ x11.2 x13.1 ^ (2 : ℕ) + x11.2 x13.2 ^ (2 : ℕ)} | (Finset.image x11.1 Finset.univ ∪ Finset.image x11.2 Finset.univ).card = (8 : ℕ) ∧ ∑ x12 : Fin (4 : ℕ), x11.1 x12 ≠ ∑ x12 : Fin (4 : ℕ), x11.2 x12} | {x12 ∈ Finset.Icc (1 : ℤ) (Int.ofNat x6) | Polynomial.eval x12 x1 = Polynomial.eval (↑(x11.1 (0 : Fin (4 : ℕ))) : ℤ) x1 + Polynomial.eval (↑(x11.1 (1 : Fin (4 : ℕ))) : ℤ) x1 + Polynomial.eval (↑(x11.1 (2 : Fin (4 : ℕ))) : ℤ) x1}.card = (0 : ℕ)} | {p ∈ (Finset.univ : Finset ((Fin (4 : ℕ) × Fin (4 : ℕ)) × (Fin (4 : ℕ) × Fin (4 : ℕ)))) | p.1.1 ≠ p.1.2 ∧ p.2.1 ≠ p.2.2 ∧ Polynomial.eval (↑(x11.1 p.1.1) : ℤ) x1 + Polynomial.eval (↑(x11.1 p.1.2) : ℤ) x1 = Polynomial.eval (↑(x11.2 p.2.1) : ℤ) x1 + Polynomial.eval (↑(x11.2 p.2.2) : ℤ) x1}.card = (0 : ℕ)}.card : ℝ) ≤ x5 * (↑x6 : ℝ) ^ x3 * (↑x8.card : ℝ) ^ (5 : ℕ)) :
    ∀ (x1 : Polynomial ℤ), x1.natDegree = (3 : ℕ) → ∀ (x3 : ℝ), (0 : ℝ) < x3 → ∃ (x5 : ℝ), (0 : ℝ) < x5 ∧ ∀ (x6 : ℕ), (2 : ℕ) ≤ x6 → ∀ x8 ⊆ Finset.Icc (1 : ℕ) x6, (↑x6 : ℝ) ^ (x3 / (3 : ℝ)) < (↑x8.card : ℝ) → (↑{x11 ∈ {x11 ∈ {x11 ∈ {x11 ∈ (Fintype.piFinset fun (x11 : Fin (4 : ℕ)) => x8).product (Fintype.piFinset fun (x11 : Fin (4 : ℕ)) => x8) | ∑ x12 : Fin (4 : ℕ), Polynomial.eval (↑(x11.1 x12) : ℤ) x1 = ∑ x12 : Fin (4 : ℕ), Polynomial.eval (↑(x11.2 x12) : ℤ) x1 ∧ ∀ (x12 : Fin (4 : ℕ) × Fin (4 : ℕ)), x11.1 x12.1 ≠ x11.2 x12.2} | ∀ (x12 x13 : Fin (4 : ℕ) × Fin (4 : ℕ)), x12.1 ≠ x12.2 → x13.1 ≠ x13.2 → x11.1 x12.1 + x11.1 x12.2 ≠ x11.2 x13.1 + x11.2 x13.2 ∧ x11.1 x12.1 ^ (2 : ℕ) + x11.1 x12.2 ^ (2 : ℕ) ≠ x11.2 x13.1 ^ (2 : ℕ) + x11.2 x13.2 ^ (2 : ℕ)} | (Finset.image x11.1 Finset.univ ∪ Finset.image x11.2 Finset.univ).card = (8 : ℕ) ∧ ∑ x12 : Fin (4 : ℕ), x11.1 x12 ≠ ∑ x12 : Fin (4 : ℕ), x11.2 x12} | {x12 ∈ Finset.Icc (1 : ℤ) (Int.ofNat x6) | Polynomial.eval x12 x1 = Polynomial.eval (↑(x11.1 (0 : Fin (4 : ℕ))) : ℤ) x1 + Polynomial.eval (↑(x11.1 (1 : Fin (4 : ℕ))) : ℤ) x1 + Polynomial.eval (↑(x11.1 (2 : Fin (4 : ℕ))) : ℤ) x1}.card = (0 : ℕ)}.card : ℝ) ≤ x5 * (↑x6 : ℝ) ^ x3 * (↑x8.card : ℝ) ^ (5 : ℕ) := by

```

---
`AWAITING_INDEPENDENT_AUDIT` — `STOP_LOSS_EVIDENCE_INCOMPLETE` — 本轮停止。
