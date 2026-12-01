# CMR-D3-LV2-TARGETED-R2-20261202

你是独立 GPT Chat 数学研究窗口 B，本轮一次性定向工具开发；不是专家模型，不开启常规 Proof Mode，不重读历史60轮。目标是为额度暂不足的 Atlas 消除真实数学缺口。只读本任务书、同文件夹专家2次攻坚转录和审计、下列指定既有证明，以及必要公开文献。其他本批窗口未经审输出禁止读取。不要检查哈希、编译 Lean、修改仓库或数据库。禁止自动续轮或调用专家。

## 冻结定义和已证接口
纯立方临界 M≍N²，阶段目标 E_{4,X³}(A) ≪ M^ε N^{5.99}；实际收益0。F(x)=x₁³+2x₂³+4x₃³；r=2^j，e_r(u)=exp(2πiu/r)，Ω_r(w) 为模 r 全奇 F(x)=w³ 的点，w奇。
K_r(w;m)=r^{-1}Σ_{x∈Ω} e_r(m·x) 若 m 本原（至少一奇），否则0；j≥2时仅 m₁奇有贡献。R=r^{5/8}，L*=max(1,floor(R/8))，B 为 [-R,R]^3 内任意轴平行整数盒。a=8b，ρ_L(b)=∏(1-|b_i|/L)_+，t 取约化域 T_r=(Z/(r/2))×(Z/r)^2；e=(r/2,0,0)。
H_r(w;a,t)=Σ_{m mod r} K_r(w;m+a) conjugate(K_r(w;m)) e_r(-m·t)；
W_B(a,t)=Σ_{m∈B∩(B-a),m₁奇}e_r(m·t)；
U_L(t)=(2/r³)Σ_{b≠0, |b_i|<L}ρ_L(b) W_B(8b,t) H_r(w;8b,t)。

A 窗 A7 精确恒等式：H_r=(r/2)Σ_{x∈Ω} e_r(a·x)[1_Ω(x-t)-1_Ω(x-t+e)]。A4 三维色散外因子 R³/L*³=O(1)。普通模式 2≤v≤j-2 非零贡献必须三个 t_i 均偶且加权最小赋值 v=min(v₂(t₁),1+v₂(t₂),2+v₂(t₃),j) 恰在两个坐标取得（v₂(0)=∞）。T(v,s) 表示这类模式且约化域内非零坐标数 s=2,3。对角已支付；最高位在严格较小导子归纳下已支付（A8 仅 j≥4 或相应偶平移条件）。

Atlas 新定理（已审计，4≤v≤j-2、s=2,3）：
$$\sum_{t\in T(v,s)}|U_L(t)|\ll_\epsilon r^\epsilon R^{3-s}\frac{L(L+2^v)}r(r/2^v)^s.$$
原 L=floor(r^{3/5}) 截止 11/25、251/600；L* 截止 α₂=171/400、α₃=41/100，已支付 v≥α_s j 的普通模式（仍须 v≥4，有限小 j 吸入常数）。不能把界直接用于 v=2,3。

剩余命题 D3-LV2：
$$\Re\sum_{s=2}^3\sum_{2\le v\le j-2,\,v<\alpha_s j}\sum_{t\in T(v,s)}U_{L_*}(t)\ll_\epsilon r^{101/50+\epsilon}.$$
一致于所有奇 w、所有 B、j。模近径向必须完整保留。不得以整数共线计数替换或重复扣减。若证明 D3-LV2，则全盒界 r^{101/100+ε}→D_0.01→SFR-high→R_F(t;H)≪H^{9/25+ε}→纯立方临界 N^{5.99}。这是已审计条件消费链，不需重证。D3-LV2 并不与 SFR-high 证明等价。

## 本窗唯一靶心：跨 Fourier 模式抵消
$$\Re\sum_{s=2}^3\sum_{4\le v\le j-2,\ v<\alpha_s j}\sum_{t\in T(v,s)}U_{L_*}(t)\ll_\epsilon r^{101/50+\epsilon}.$$
保持 b 已先求和的结构，攻击剩余 t 模式之间的相关性。逐 t 取绝对值的 Atlas 界已不足，不能只是反复优化该界。允许使用物理空间卷积、二进联合驻点、高阶相关和、分支同余及其他可靠工具。若引入新的 CS 或补全，必须计算外因子、对角、模近径向及退化项的完整预算。不研究 v=2,3；与 A 的完整结论联合才足以证明 D3-LV2。
指定既有证明：A 窗 https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view ，C 窗的半模卷积恒等式 https://drive.google.com/file/d/1WOCewVzihB4Z9bMJw6QDavmfuQ63JeXW/view 。Atlas 定理及审计见本批目录。

## 交付和停损
优先完整证明本窗靶心或严格渐近反例；否则仅交付有明确消费预算的新增定理，不能把等价重写、实验趋势或未证假设冒充进展。每完成一个实质新定理，立即输出命题、完整证明、精确指数账本和作用域，减少输出截断风险。不能达到阶段目标时，接受有严格全局正收益的替代路线（须给出完整返回）。结尾 `status=PROVED_CONSUMABLE / PARTIAL_CONSUMABLE / RIGOROUS_COUNTEREXAMPLE / STOP_NO_NEW_PROGRESS`（择一，局部完成不得冒称全局），`target_exponent_gain`、`conditional_target_exponent_gain`、剩余缺口。输出从 `TARGETED-R2 — WINDOW B` 到 `END TARGETED-R2 WINDOW B`。初轮仅一次，等待管理端审核；不要自行写网盘。
