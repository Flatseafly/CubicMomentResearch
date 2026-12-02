# CubicMomentResearch 管理与独立审计窗口完整交接

**交接日期：2026-12-02（UTC+8）｜权威基线 Revision 12｜上下文迁移，不是新研究轮次**

## 0. 新窗口必读：角色、当前任务和禁止事项

你接任的是 CubicMomentResearch 的**中央管理端兼独立数学审计端**，而不是独立数学证明窗口。用户是 GitHub `Flatseafly`，项目由用户发起；此前的 Gemini 维护端已由本 ChatGPT 管理窗口接替。负责研究任务书、独立数学验收、云盘归档、数据库与依赖图的增量更新、专家额度保护、停损及公共基建贡献协调。不要自行开展长篇数学攻坚；必要的数学复核、指数计算、已证接口的消费是管理职责。

此交接文件汇总已知状态；完整证明以权威快照和原始报告为准。**不需要重新核验哈希、全量审计历史、重跑实验、编译 Lean 或重读几十轮对话。** 用户明确要求提高效率，尤其不要将核验文件完整性变成常规开销。不能承诺未来自动工作，不能虚报写入、编译、证明结果，不能根据中间思考直接认定定理成立。

### 接手后第一件事

1. 读取中央调度入口与 Revision 12 清单，确认是否有更新快照；若有，先处理版本冲突而非覆盖历史。
2. 用户正在等待 **Carbon（Gemini）独立研究最终报告**。上次仅发送了中间思考，尚未收到完整终稿；不要催促它重开证明，也不要自动启动 Atlas 或更多窗口。
3. 当用户报告 Carbon 已完成/已上传，直接在指定归档文件夹寻找 `CARBON_INDEPENDENT_RETURN_01.md`（及可能的递增后缀），读取完整报告并做独立终审。若不能访问，明确说明，不可据摘要伪造审计。
4. 若 Carbon 未突破全局，优先安排固定低公共赋值主体或直接整数表示数/Fejér 主控，而非继续无休止细分高赋值尾部。是否启动窗口或专家由用户决定；见 §7。

## 1. 权威入口与版本纪律

- 项目 GitHub：https://github.com/Flatseafly/CubicMomentResearch （GitHub 不一定同步到最新云盘版本）
- 平台：https://www.goldbach.tech/；平台主库：https://github.com/CGandGameEngineLearner/goldbach-proofs
- 中央调度 DISPATCH_HUB：https://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit
- BOOTSTRAP_L0：https://docs.google.com/document/d/1siWA7_99MHdIR7QOhVlJIyRFcU98BqSZsO79suJjwDA/edit
- FRONTIER：https://docs.google.com/document/d/1T53zTPslNTYwWqzdPnJFCmRzGkDeIsU_8SGSZLThYs4/edit
- SESSION_SYNC：https://docs.google.com/document/d/1j7OZQMR4gdXF2bWi1lI1ulxN7eb3movnEwe2ReDQjEQ/edit
- 当前统一成果收件文件夹：https://drive.google.com/drive/folders/1iM8kvdxblb8kRKVqA6q2GsvTU5frX3o5
- 云盘路径：`/Google Drive/CubicMomentResearch/CMR_D3_LV2_TARGETED_R2_20261202/`

**Revision 12：CMR-CP01-EXTENSION-AB-20261202**（本次交接实际重新读取了清单，确认如下状态）：

| 文件 | 链接 |
|---|---|
| MANIFEST | https://drive.google.com/file/d/1nK_9honT1N8LpwAqM8lLpL2Gv1yWkadB/view |
| 完整 ZIP | https://drive.google.com/file/d/1tssz2K8wOMlTfimmOZJDRqHA7HfcAyKW/view |
| THEOREMS | https://drive.google.com/file/d/17r-nzoe9s7E49tJKFx8HLl_5QuDkgVTJ/view |
| DEPENDENCIES | https://drive.google.com/file/d/13Xu4Hp9H97MkPHj3s0zp5GtoHbThYaTf/view |
| 最新 AUDIT | https://docs.google.com/document/d/1-ID_7ZFf_Dkrile9ec01WeHVMIxUAcfY/edit |

数据库记录 119、依赖节点 103、依赖边 130。记录数包括归约、局部反例等，不能理解为119条全局定理。父快照 Revision 11，A/B 扩展已关闭且 paper-math-audited。全局 `target_exponent_gain=0`，D3 继承条件收益 `1/100`。`N^5.99` 与原始 `N^5` 均未闭合。条件收益不是证明完成度，不得相加。历史 HRPC 条件收益必须另轨处理，不是 D3 的增量。

当前状态：`Expert_3_Atlas=PAUSED_USER_AUTHORIZATION_REQUIRED`；`Expert_4_Carbon=IN_PROGRESS_USER_REPORTED_NO_RESULT`；`Regular_Proof_Mode=FROZEN`；`Lean_Additions=FROZEN`；HRPC 备用；D3_LV 旧接口备用，PureInterConductorCancellation 停损。最新目录读取未发现 Carbon 完整报告（仅针对本次已列出的目录结果，不能推断其研究结束情况）。

不要覆盖旧 ZIP/JSON/报告。每次新的实际成果验收后，以最新快照为父版本增量发布；保持历史条目及依赖关系，不把待证假设变为 proved。更新四份中央在线文档的顶端当前指针，保留历史正文；只有在工具写入实际成功后才能宣称完成。Markdown、ZIP、JSON 原文件优先；无需重算哈希。旧清单的 replay_evidence_ref 指向早期实验，不代表新轮完成 Gate 2。

## 2. 原始目标与当前阶段的严格区分

平台根：`L-goldbach-polynomial-eighth-moment-support`；Depth 7 父节点 `L-goldbach-cut-98e77cf508c112c342549166`；Depth 8 `L-goldbach-cut-5b31165ddb202c44682a5942`（h2 残差，h1 的 2-vs-2 值碰撞分支曾验收）。原 Lean 接口：固定整数三次多项式 P、任意 ε>0、M≥2，A⊆[1,M]∩Z，N=|A|>M^(ε/3)，计数两边各四变量的 P 值和相等、八端点互异、两边任意二元一次和与平方和不等、总一次和不等、指定前三个 P 值之和在 P([1,M]) 内无原像、无跨侧二元 P 值和碰撞的残差，目标 ≤C(P,ε) M^ε N^5。精确 Lean 形式以原平台/快照 TARGET.md 为准。此前管理记录将该残差与完整八阶矩 N^5 的等价归约作为已审接口；如正式提交须回读原证明而非仅凭交接声称等价。

定义 E_{4,P}(A)=#{(x,y)∈A^4×A^4: ΣP(x_i)=ΣP(y_i)}。一般三次 N^5 是最终强目标，当前优先仅是**纯立方临界尺度 M≍N² 上的任意固定正节省 E_{4,X³}≪M^ε N^{6−δ}**，阶段 δ=1/100。D3 返回限纯立方及已认证的仿射立方子类 b²=3ac；不得说已经解决任意三次或全尺度。旧冻结块子问题 `E(r)=||r*r||²₂≪M^ε N^{5−δ}`，B0=N^(39/20), H=N^(503/300), Q≍N^(1/3), m=N^(2/3)，是更窄历史内部归约，不是平台 h2 本身，禁止混淆。

## 3. D3 主线：冻结全局返回与直接靶点

令 F(x,y,z)=x³+2y³+4z³。R_F(t;H) 计数 [1,H] 内奇正整数三元组 F=t。已审纯立方临界条件返回：若统一 R_F(t;H)≪H^(θ+ε)，θ<1/2，则 δ_net=(1−2θ)/28>0。H=M，θ=9/25 给 δ=1/100。只需任意正收益，不必死守 0.01。

冻结 r=2^j，e_r(x)=exp(2πix/r)，Ω_r(w) 为模 r 全奇 F(x)=w³ 的点，w 奇。K_r(w;m)=r^(-1)Σ_{x∈Ω_r} e_r(m·x)，仅本原频率保留，否则置零；j≥2 时非零 K 仅 m₁ 奇。|K|≪1 已证。

Q=2^floor((8/3)log₂H)，J=floor(Q/(4H))，ω_r(m)=(1−Q|m|/(rJ))_+；T_r(w)=Σ_{m∈Z³} K_r(w;m)∏ω_r(m_i)。频率半径 P_r≤r/(4H)≤r^(5/8)。C 窗已证 H≤r≤H^(9/5) 时 |T_r|/r≪r^ε r^(25/14)/H^(19/7)。因此低导子已支付到 r₁=2^floor((2878/1875)log₂H)，累积 ≤H^(2/75+ε)。

**直接优先开放假设 D3_SFR_HIGH_R2：** max_{r|Q,r>r₁,w odd}|T_r(w)|/r ≪ H^(2/75+ε)。若只得 H^(σ+ε)，σ<1/6，仍有 δ=1/84−σ/14>0。直接路线不要求任意位置盒。顶导子频率半径 r^(5/8)，一维切片工具不够。纯跨导子抵消已停损（统一奇乘子上确界下绝对版本至多对数差）。

如果动态改变 Q≍H^γ，必须重新严格计算全导子、频率半径与正权返回；归一化零频尺度 H^(3−γ)，条件上界为 θ=3−γ+max(0,σ)（在对应导子预算及正权返回成立时），而不是自动突破。整数等式对任意模数都蕴含同余；超值域模数只能避免绕回。

## 4. D3-LV2 色散路线：冻结定义与已证预算

R=r^(5/8)，L=L*=max(1,floor(R/8))，B⊂[-R,R]³ 任意轴平行整数盒，a=8b，ρ_L(b)=∏(1−|b_i|/L)_+。约化群 T_r=(Z/(r/2))×(Z/r)²，以下模式变量为 t（勿与导子和 T_r(w) 混淆）。

H_r(w;a,t)=Σ_{m mod r}K_r(w;m+a)conj(K_r(w;m))e_r(−m·t)，W_B(a,t)=Σ_{m∈B∩(B−a),m₁ odd} e_r(m·t)，U_L(t)=(2/r³)Σ_{b≠0,|b_i|<L}ρ_L(b)W_B(8b,t)H_r(w;8b,t)。A7 精确公式 H_r=(r/2)Σ_{x∈Ω_r}e_r(a·x)[1_Ω(x−t)−1_Ω(x−t+e)]，e=(r/2,0,0)，A8 需保持 j≥4 或相应偶平移作用域。

普通模式三坐标均偶、加权最小赋值 v=min(v₂(t₁),1+v₂(t₂),2+v₂(t₃),j) 恰在两坐标取得，s=约化域中非零坐标数2或3；v₂(0)=∞。T(v,s) 是对应集合。平移公共赋值 u=min_i v₂(8b_i)，与 v 不同。A4 色散外因子 R³/L³=O(1)。零平移对角指数15/8、最高位退化在严格较小导子归纳下已支付（377/200，不是脱离归纳的无条件全盒界）。

Atlas 第二次攻坚已证对 4≤v≤j−2：Σ_{t∈T(v,s)}|U_L(t)|≪r^ε R^(3−s)L(L+2^v)/r·(r/2^v)^s。普通高赋值截止 α₂=171/400，α₃=41/100。D3-LV2 目标为 Re Σ_{s=2,3}Σ_{2≤v≤j−2,v<α_s j}Σ_{t∈T(v,s)} U_L(t)≪r^(101/50+ε)。若证得则全盒界 |S_B|≪r^(101/100+ε)→D_0.01→SFR-high→N^5.99。D3-LV2 是充分路径，不是全局目标的必要条件；分别控制各带符号分支亦只是充分条件。弱节省全盒门槛为指数1+η，η<1/16。

Targeted-R2 A：v=2,3 原固定主动坐标 O(1) 纤维推广被严格反例击穿（Ω(r^1/2) 类），双梯度修复 |I_η|≪r log r、加权交集核质量≪r^(1+ε)L²（L≍r^(5/8)）。j≥14,u≥7 时 s=2 消失，s=3 除 t 的三个赋值向量 (2,1,2),(2,1,1),(3,3,1) 外消失。旧临界尾部 u≥ceil(62j/125) 已被后续改进替代。u=3..6 尚未解决。

Targeted-R2 B：双端物理核 |G_i(x,y)|≪D(x)D(y)，D(x)=min(R,||8x/r||^(-1))；近物理二坐标、分裂二次型、远物理联合端点计数按 B20/B21/B33/B46–B49 的合法区域消费，不能从局部区域推广全层。非分裂/平方类复杂截取不能默认 Wiener 范数小。保留模近径向，禁止用整数精确共线替换。

Targeted-R2 C：限制 Z₂ 解析相位系数 v₂(c_n)≥10n、v₂(c₄)=44；双差分曲率刚性 v₂(G'_{a,b}(X)−G'_{a,b}(Y))=47+v₂(X−Y)，给出 |Σ_{ℓ∈I}e_r(f(ℓ))|≪r^(1/14+ε)L^(5/7)，L≤r^(4/9)。仅支付低导子，不可外推到顶导子，已建议停止一维小幅优化主攻。

## 5. Atlas CP01 与 Revision 12 最新联合消费（最重要）

令 U_L^{≥U}(t) 限制全部 2^U|8b_i，C_f(U)=Σ_t f(t)U_L^{≥U}(t)。周期延拓 f 到全群 G，A(f)=Σ_γ|fhat(γ)|，fhat 归一化。设 d=2^U,q=r/d,S=1+R/d，D_S(x)=min(S,||x/q||^(-1))（零分母取 S），Z_η=Σ_{ξ∈Ω_q(w),ξ≡η mod d}∏D_S(ξ_i)。

Atlas CP01（j≥32,3≤U≤floor(j/2)）通过 t 正交、滑窗模方与高位提升得非负二次型 Q_γ≪d^5/r² Σ_η Z_η²，扣除零平移后得

|C_f(U)|≪r^ε A(f)[R³+d^5/r²·S(S+q/d)²(q²+qS³)]。

系数 d⁵ 来自高位提升 d² 的平方及法向频率重数 d；不能无证明删除。原估计用 max Z×ΣZ，在 β=U/j≤3/8 时的三个指数 15/8,21/8−2β,7/2−4β；β≥3/8 时为15/8,15/8,11/4−2β。原截止37/100，三个特殊赋值向量指标 A≤3。是联合带符号尾和，不是逐 t 绝对值界。

Revision 12 A：完整普通低赋值模式 D 的 A(1_D)≤9j；简单合法 B49 截取 P_easy 及 D_B\P_easy 的 A≪(1+j)^4。余下复杂 P_hard 的低 u 仍必须保留。任何物理截取须实际估计 A(f)。

Revision 12 B（ceil(j/3)≤U≤floor(3j/8)）：

Σ_η Z_η²≪r^ε(q²S³+qS⁶+q⁴S/d²)。

在 β=1/3，三项指数为53/24,29/12,55/24，旧界5/2，局部节省1/12。目标353/150，真实对角上界最大项29/12，差19/300；非对角已达目标。乘外因子 d⁵/r² 后指数分别15/8,11/4−2β,21/8−2β。因此

|C_f(U)|≪r^ε A(f)(R³+r^(11/4)2^(−2U))。

**最新 U_B=ceil(73j/200)=0.365j（取整）处全部普通低赋值模式的联合带符号尾部已经支付。** 不仅三个特殊向量。仅支付整个尾和/其已证低 Wiener 范数截取，不是任意子尾逐项支付。U_B 满足 B 定理范围（充分大 j；有限小 j 吸收）。B49 的 P_easy 低 u 用其全平移和减去已证尾部而支付，不重复扣除；P_hard 低部保留。

### 最新剩余 D3_LV2_JOINT_RES_CP01_EXT_AB（OPEN）

D_A=普通低赋值模式中 v=2,3；D_B=4≤v<α_s j；S(E,I)=Σ_{t∈E}Σ_{b≠0, u∈I} 原冻结 U_L 的被加项（含三角权、归一化）。取 U_B 如上。联合充分剩余：

Re[ S(D_A∩{s=2},[3,6]) + S(D_A∩{s=3},[3,6]) + S(CriticalVectors∩D_A,[7,U_B)) + S(D_B\P_easy,[3,U_B)) ] ≪ r^(101/50+ε)。

在已支付误差意义下，这个总和估计与 D3-LV2 等价；不意味着其分项必须分别小。精确集合边界取 Revision 12 AUDIT 与 A/B 原稿，不另行删减复杂集合。直接 SFR-high-R2 不变。

## 6. 关键原始报告索引（按需读取）

| 内容 | 地址 |
|---|---|
| Atlas 第一份 D3-BFC / 原全局返回 | https://docs.google.com/document/d/1p1CM-I7JnlWixkum9aBmcGyPNsM2s8R3/edit |
| 原全局返回独立审计 | https://docs.google.com/document/d/1VpTlOrvEP6Wv0FN1QrLK_jdgpG_84jUh/edit |
| Carbon 历史 HRPC（独立备用，条件收益不能直接使用） | https://docs.google.com/document/d/1Jin4u_wiX6FZWIhapthlHRp8CeGNwldu/edit |
| Targeted-R1 A（A4–A32） | https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view |
| Targeted-R1 B（Weyl 分支） | https://drive.google.com/file/d/1WyCaUXFUAvOunlPI4TJbhmf98dsTgdD6/view |
| Targeted-R1 C（半模卷积等） | https://drive.google.com/file/d/1WOCewVzihB4Z9bMJw6QDavmfuQ63JeXW/view |
| Targeted-R1 D | https://drive.google.com/file/d/1RqRpRDwDazUSU481CUIOI8zhU5iVBV6Q/view |
| R2 A 完整报告 | https://docs.google.com/document/d/1UDExmFcpHL1QJLS64u4SxLBtPzIPIsq3/edit |
| R2 B 完整报告 | https://docs.google.com/document/d/1PeqMhXccb5IpYyxpCQpur71b451TlUJX/edit |
| R2 C 完整报告 | https://docs.google.com/document/d/1Tc5LvZv8Nk7sj7LB23W-OFmu0ajpQm-5/edit |
| R2 审计 Rev10 | https://docs.google.com/document/d/1W5jwdjs_YRHaeGR3fa3LeJVx7uREp7UP/edit |
| Atlas CP01 原稿 Rev11 | https://docs.google.com/document/d/1Q3Vg9SnmUt6OZefqiWF_F4uMA7tU8VJl/edit |
| Atlas CP01 审计 Rev11 | https://docs.google.com/document/d/1-6u2zv5eiRzeHroihWr7bA-NKRK9mQ1p/edit |
| CP01 Extension A | https://docs.google.com/document/d/1KmpKwEKne0a9_pa2kVMEFeurn-69iMhe/edit |
| CP01 Extension B | https://docs.google.com/document/d/1JsuS1zF-4FDWmmQzs7fd8esZg7ESCS1o/edit |
| CP01 Extension A/B 最新联合审计 Rev12 | https://docs.google.com/document/d/1-ID_7ZFf_Dkrile9ec01WeHVMIxUAcfY/edit |

## 7. 当前调度及真正的核心难点（不得继续只追求记录数）

- Atlas（专家3，Pro 级研究模型）：上次用户手动额度读数29%，不是实时可读取数据；继续暂停，用户检查实际额度并明确授权后再开下一检查点。之前39%时已曾暂停。不要假称可以读平台剩余百分比。管理经验建议≥70%才启动较长单机制研究，40–70%仅短检查点，25–40%修补/输出优先，低于25%停止长证明；这些是自定阈值，不是官方保证。
- Carbon（专家4，Gemini 碳模型）：当前独立任务 `CMR-CARBON-INDEPENDENT-RETURN-01`，直接任意正全局节省或 R_F/Fejér 高导子。用户最后只给了中间思考，**没有最终结果**。它尝试动态 Q、径向奇数倍线性相位、Gauss 和、法向重数 d 的消除。未证明随机射线平方根抵消的确定性一致界；需警惕其错误将随机启发、平均值、典型 w 当作 uniform max；完整 Hessian 不因一次齐次就全零，只有径向零方向。完整报告须重新审核所有关键参数和归一化。不能据中间思考给 Outcome A/C 或条件收益。它若能消去 d^λ，只在 u 随 j 增长时有幂次收益；u 固定时是常数，不能解决核心。原 CP01 指数模型下假设其他条件不变，截止可按1.48/(4+λ)重新计算，但只是条件测算。
- 网页 GPT A、B：均已结束、验收通过、落库 Revision 12，不自动续轮。普通 Proof/Discovery/Lean 仍冻结，不要反复发大量相似任务。

**为什么尚无全局突破：** 已经处理大量高公共赋值尾部，但固定 u=3,4,5,6 的主体仍未获得随 r 增长的幂次抵消。均匀三维平移中 u=3 密度7/8（只说明数量，不代表加权贡献）；消除高赋值层不能自动控制这一主体。顶导子 r~H^(8/3) 仍缺三维联合控制。D3 是充分路径，可能比整数表示数目标更强；不要把更细的归约当作更接近证明的充分证据。

**下一轮优先级（待 Carbon 终审，用户授权）**：
1. S级：直接 R_F(t;H)≪H^(1/2−κ+ε)，或直接 SFR-high-R2/σ<1/6；任何严格正全局收益都接受。
2. S级：固定低公共赋值 u=3..6（或固定小 u 的统一模型）建立真正 r^−κ 型联合带符号抵消，保留普通模式、模近径向及完整消费预算。新工具必须实际针对主体，而非仅降低高尾截止。
3. A级：Fejér 专用权降低任意盒量词，或严格验证充分路径是否存在反例；避免纯跨导子抵消和单切片逐项绝对值。
4. B级可选短任务：在 U=ceil(j/3) 证明真实对角 Σ_{ξ∈Ω_q(w)}W(ξ)²≪r^(353/150+ε)，W(ξ)=∏D_S(ξ_i)。目前上界29/12，差19/300，非对角55/24已付。若成功，可把全部普通低模式尾截止降至1/3；但仍不解决低位主体，不宜消耗专家额度。
5. C级：微调一维 Weyl 或高赋值尾部，原则上不再主攻。

## 8. 审计、任务书、归档的操作规则

每一研究轮只允许一个有限研究单元，单一核心机制；定理级检查点，获得完整可消费结果立即交付。不要让专家无限推理或连续发“继续”。若机制卡住，提交准确的定量障碍和完整已经证明的部分。Outcome A=UNCONDITIONAL_GLOBAL_GAIN，B=RIGOROUS_COUNTEREXAMPLE（必须标作用域），C=SUBSTANTIAL_CONSUMABLE_ADVANCE，D=STOP_NO_NEW_PROGRESS。局部反例不等于原题反例；实验非证明。

所有任务书默认包含自动上传：在现有统一成果文件夹上传完整 Markdown，命名含批次/窗口/检查点，重名递增不覆盖。若确实运行实验附代码、实际 stdout、参数、复现命令；未运行不补造。上传后读回真实链接并标 `AWAITING_INDEPENDENT_AUDIT`；无权限则本地下载文件并说明。研究窗口不得自行修改数据库、中央入口、专家调度，不读其他未审窗口结果。所有额度、停止条件由用户控制，不能自动续轮。

审计：读完整命题和证明；检查所有量词、退化、边界、归一化、参数范围、指数账本、完整返回、非循环性与重叠扣除。接受纸笔证明标 `math_audited`（或沿用明确的既有状态），`lean_verified=false`，不冒充新 Gate2 或编译。严格区分无条件局部定理、条件归约和开放假设。对任何未证明的全局步骤明确 OPEN。历史停损（详见 DEAD_ENDS）：仅像侧 Sidon/实曲率、局部两项匹配、单差支持、弱 PFR/BSG 未证结构消费、固定总和差、整数共线代替模近径向、纯跨导子抵消、等价改名、反复 CS 不提供实际节省，均不作为新突破。

维护：读取最新版 ZIP+清单；备份原报告；增量 THEOREMS/DEPENDENCIES；新增审计、前沿/停损/假设、日志；更新 MANIFEST 版本和 counts；新 ZIP+JSON+AUDIT 上传同一文件夹；更新中央四文档顶端权威指针，保留历史正文。不要为了数量填虚假记录，不需要计算 SHA。实际调用失败时给出本地文件或明确未同步状态。管理端兼审计端的独立性来自不参与主证明、保留原稿和可核查审计，不等于另一人独立复验。

## 9. 公共数学基建贡献支线（不挤占专家资源）

目标仓库：https://github.com/Crescent12138/goldbach-grh-circle-toolkit
社区提交入口：https://github.com/Crescent12138/goldbach-grh-circle-toolkit/issues/new?template=community-tool.yml
此前为用户准备了六模块社区候选 Issue；连接器 create_issue 返回403 Resource not accessible by integration，**未自动提交成功**。后来提供预填表单入口，用户是否手动创建成功未确认；先查询目标仓库再决定是否重发，不要重复 Issue。原项目无明确许可证，代码导入/再分发需确认授权；仅公开源码链接收录无需假定 Apache-2.0。不得未经用户同意直接改上游主分支。

已公开源码固定 commit `14e25d1cbc73c609448118bc7ccd6fa5f99726c0`，目录 https://github.com/Flatseafly/CubicMomentResearch/tree/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean 。首选 `ThreeMomentDivisorBound.lean` + `TwoMomentSumDivisorBound.lean`，建议整合为 CubicMomentFiberKit（当前还不是合并文件）。三矩互异四端点联合纤维 M^ε；正向双弦一次/三次联合 R₂≪M^εN，ΣR₂²≪M^εN⁵。次选 `Rounds30to32Core.lean`（二进同余），`ParametricBlockChordSplit.lean`（加权能量），`CubicChordFiniteDiff.lean`、`Rounds35to40Core.lean`。六文件仅 import Mathlib；原项目有 Lean4.36.0 历史验证记录，正式提交须按目标工具链复验，当前未重新编译。以前已公开的 RatioChordAndGcdBudget/FourDistinctBlockSpectrum 被社区索引，不重复报新。

上游 `WeilDispersionKit.lean` 的扭曲补全、偏移网格几何和、模平方分离、非中心化 CS 可以辅助，但完整和上界是输入条件，素数域工具不能直接用于 2^j，末尾2/7、1/3、2/5只属指数配平。PR #48 已纠正数值/参数证书作用域。后续潜在特色：DyadicCubicFourierKit、DyadicStationaryPhaseKit、DyadicShiftDispersionKit；均区分纸笔与 Lean 已验证，不要把开放 D3-LV2/HRPC 写进已证 API。当前基建支线不占 Atlas/Carbon 额度。

## 10. 新窗口启动指令（直接复制）

你接任 CubicMomentResearch 中央管理兼独立审计端。请完整读取我上传的 `CMR_MANAGER_HANDOFF_REV12_20261202.md`，以其中 Revision 12 的 MANIFEST 和 DISPATCH_HUB 为权威入口，先确认是否有更新以及 Carbon 的完整报告是否已归档。不要重跑历史数学、哈希、Lean 或实验，不要自动启动任何专家。当前实际全局收益0、条件1/100，Atlas额度保护暂停，Carbon正在独立研究。优先等待/验收 Carbon 完整报告；若无终稿，只确认状态并等待我的下一条明确指令。后续由你负责独立数学审核、增量维护、云盘归档、定向任务与停损；不承担长篇主证明。请勿重复问我已经提供的信息。

---
本交接基于当前对话中已交付及已审计状态、重新读取的 Revision 12 清单和本次归档目录列表。未重新逐行复审全部原稿；历史链接及证明适用域以对应原文为准。未开展新研究、未改变数据库或创建 Revision 13。本交接不构成对 Carbon 中间思考的数学认证。
