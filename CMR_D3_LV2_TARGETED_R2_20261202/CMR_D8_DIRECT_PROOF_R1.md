# CMR-D8-DIRECT-PROOF-R1 — 原始非退化八元组直接计数：联合纤维消费与停损

- 日期：2026-12-02（UTC+8）
- 权威基线：Revision 12 / CMR-CP01-EXTENSION-AB-20261202
- 对象：项目本地 `Lean/Cut5b31165d.lean` 的 `h2`，项目映射 Depth 8 `L-goldbach-cut-5b31165ddb202c44682a5942`
- Outcome D — `STOP_NO_DIRECT_PROGRESS`
- `AWAITING_INDEPENDENT_AUDIT`
- 实际 D8 全局指数收益：0；本轮新增条件全局收益：0；一般三次、全尺度 N^5：未完成。

## 1. 冻结命题和边界

固定 $P(X)=aX^3+bX^2+cX+e\in\mathbb Z[X]$, $a\ne0$。对每个 $\varepsilon>0$，要求存在仅依赖 $(P,\varepsilon)$ 的 $C>0$，对所有整数 $M\ge2$ 及 $A\subseteq[1,M]\cap\mathbb Z$，$N=|A|>M^{\varepsilon/3}$，满足

$$|\mathcal V_P(A;M)|\le C M^\varepsilon N^5.$$

计数对象是有序 $(x_1,x_2,x_3,x_4,y_1,y_2,y_3,y_4)\in A^8$，且满足全部条件：

- F0: $\sum_iP(x_i)=\sum_iP(y_i)$。
- F1: 八端点两两互异。
- F2: 任意 $i\ne j,k\ne l$，$x_i+x_j\ne y_k+y_l$。
- F3: 任意上述指标，$x_i^2+x_j^2\ne y_k^2+y_l^2$。
- F4: $\sum_i x_i\ne\sum_i y_i$。
- F5: 不存在整数 $t\in[1,M]$ 使 $P(t)=P(x_1)+P(x_2)+P(x_3)$。
- F6: 任意上述指标，$P(x_i)+P(x_j)\ne P(y_k)+P(y_l)$。

实际取得 Revision 12 ZIP 内完整 h2 声明，与上述数学重述一致。附件 C 保留该 h2 原文。F2、F3 是分别不等；F5 是指定三个位置且完整整数区间；未进行改变其位置的重排、平移或去常数项。h2 是本地 Cut 定理前提，不是已证明结论。未查询平台动态 API，当前线上声明、状态及导入许可仍未重新认证。未改变目标为完整矩、块能量或 D3。本轮证明均针对上述八元组，局部上界可对包含它的固定纤维使用，但没有声称其反向等价于更宽的计数。

## 2. 实际读取资料及既有工具

- [Revision 12 ZIP](https://drive.google.com/file/d/1tssz2K8wOMlTfimmOZJDRqHA7HfcAyKW/view)：成功下载、解包定位；阅读 TARGET.md、Lean/Cut5b31165d.lean、DEAD_ENDS.md、Proofs/INDEX.md；解析 THEOREMS.json（119 条），按本轮三矩/双矩/能量相关项检索，未逐行重审全部记录。
- [GitHub 项目](https://github.com/Flatseafly/CubicMomentResearch)：读取 main 上 TARGET.md、Cut5b31165d.lean、DEAD_ENDS.md、Proofs/INDEX.md、THEOREMS.json。main 的 THEOREMS.json 实际只有 16 条，不能替代 Rev12；最终以 ZIP 为准。
- [交接文档](https://drive.google.com/file/d/1By2rSHgZER7VhtXK-MVZE56DF2OtkKJd/view)：实际读取 Markdown，继承冻结、停损及证明作用域；文中管理端角色指令不改变本任务的独立研究角色。
- [最新上游审计](https://docs.google.com/document/d/1aK6kGF02vaxVhV5mCj990uqzdlpikVkB/edit)：取得正文，重点核对第2、4、5、6节和附件A；部分公式在 Docs 文本抽取中缺失，以 ZIP 的实际 h2 为准。历史 Audit_ThmA/Sec10 原始证明待恢复，不在本轮重证或升级；不使用反向完整矩等价作为证明输入。
- [Carbon 报告](https://docs.google.com/document/d/1TVKy9XwdFlfT6DqEmPPKVJaZ_oAksrH-/edit)：取得正文的摘要、有关公式及结论；部分公式抽取缺失，未做完整独立审核；不采信或消费其未验收定理和障碍，更不使用其条件收益。
- [固定提交三矩模块](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/ThreeMomentDivisorBound.lean)：读取 `threeMoment_crossDiff_identity`, `threeMoment_quad_card_le` 与翻译唯一性接口。固定 $(L,U,V)$，四端点互异，统一 $O_\varepsilon(M^\varepsilon)$。
- [固定提交双矩模块](https://github.com/Flatseafly/CubicMomentResearch/blob/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean/TwoMomentSumDivisorBound.lean)：读取 `fixed_x1_nondeg_fiber_card_le`, `R2_le_rpow_mul_card` 等及上游审计的 `R2_sq_sum_le` 作用域说明；纯立方正向双弦，固定一次、三次和。不能将等一次和的能量直接用于 F4 不等。
- [公共工具库](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/tree/main/lean/GoldbachCircleToolkit)：实际读取四个第一优先级模块 `PolynomialEnergyKit.lean`（`polyEnergy_two_le`, `polyEnergy_three_le`, `vinogradov2DEnergy_three_le`），`WeylDifferencingHuaKit.lean`（`hua_cubic_eighth_moment`，整数区间长度 L 而非任意稀疏 N），`PolynomialMomentBarrierKit.lean`（二次矩障碍，仅二次域），`QuadraticStructuralDecompKit.lean`（`heavy_divisor_fiber_peeling`，重整除纤维与余项划分）。没有调用任何以区间基数代替稀疏集合大小的公式，亦未引入二次障碍、GRH 或其他外部条件。本轮实际证明只需初等代数、整数除数界与项目已给三矩恒等式；无未审外部定理输入。PR #6875 的签名与状态仅继承上游审计，不重新查询或认证。其余模块未因与单机制无直接消费关系而展开。

上述读取不是历史证明全审、哈希验证或 Lean 编译。未读取不相关的全部历史报告。

## 3. 单一直接机制：两组 2-vs-2 三矩与交叉差乘积耦合

始终保留原八元组的坐标顺序。定义两个四端点块

$$q=(x_3,x_4;y_1,y_2),\qquad r=(x_1,x_2;y_3,y_4).$$

这只是标记分组，不是重排 F5 中的指定位置。对一般四元块 $z=(p_1,p_2;q_1,q_2)$ 定义

$$L(z)=p_1+p_2-q_1-q_2,\quad U(z)=p_1^2+p_2^2-q_1^2-q_2^2,$$
$$V(z)=p_1^3+p_2^3-q_1^3-q_2^3,\qquad D(z)=P(p_1)+P(p_2)-P(q_1)-P(q_2),$$
$$K(z)=(p_1-q_1)(p_1-q_2)(p_2-q_1)(p_2-q_2).$$

于是 F0 给出 $D(q)+D(r)=0$，并且 $D=aV+bU+cL$（块内常数项抵消；P 未被替换）。F1 给出 $K(q),K(r)\ne0$；F2 给出 $L(q),L(r)\ne0$；F3 给出 $U(q),U(r)\ne0$；F6 给出 $D(q),D(r)\ne0$；F4 给出 $L(q)+L(r)\ne0$。其余跨组非碰撞与 F5 始终保留为精确合法性测试。

设 $d=D(q)\ne0$。固定 q 后，令 $\ell=L(r)$、$u=U(r)$、$v=V(r)$。联合方程为

$$av+bu+c\ell=-d,$$
$$4\ell v-3u^2-\ell^4=-12K(r).$$

合法消去 v 得到精确等式

$$12aK(r)=4\ell d+4b\ell u+4c\ell^2+3au^2+a\ell^4.\tag{1}$$

这是本轮尝试的耦合核心。此时 $\ell\ne0,-L(q)$，$u\ne0$，且 $a\mid(-d-bu-c\ell)$。范围分别为 $|\ell|\le2M$、$|u|\le2M^2$、$|v|\le2M^3$、$0<|K(r)|\le M^4$。对每个固定 $(q,\ell,u)$，v 唯一确定（非整数即空）；由既有三矩除数界，合法 r 至多 $O_\eta(M^\eta)$。但式(1) 不是一个只含已固定 q 的方程：左边 K(r) 仍随 r 变化。F2–F4、F6 只是排除零值或一条线，不提供额外的定值方程。F5 是否能给出额外耦合，在第4节直接检验。

### 3.1 将联合纤维压成单个交叉差乘积参数（严格局部结论）

可以比直接固定 $(\ell,u,v)$ 更节约标签：给定 $d$ 与 $k\ne0$，满足 $D(r)=-d,K(r)=k,L(r)\ne0$ 的四端点互异块 r 至多 $O_{P,\eta}(M^\eta)$，对 d,k 一致。

证明：四个有符号交叉差 $g_{ij}=p_i-q_j$ 都是 k 的非零有符号除数。因此其四元组至多 $(2\tau(|k|))^4$ 种。给定四个 g，令 $t=q_1$，则

$$p_1=t+g_{11},\quad p_2=t+g_{21},\quad q_2=t+g_{11}-g_{12}.$$

若 $g_{22}\ne g_{21}-g_{11}+g_{12}$，该标签无解。否则所有端点由 t 唯一确定；一次差 $\ell$ 与 t 无关，且为 $g_{12}+g_{21}$（直接代入）。把端点代入 D，三次项抵消，二次项系数为 $3a\ell\ne0$。所以 $D(r)=-d$ 是 t 的非零二次多项式方程，至多两个整数根。原条件 F1、F5 及其余跨块条件只会进一步筛去候选，并未增加计数。取经典除数界 $\tau(n)\ll_{\eta/16} n^{\eta/16}$，由于 $|k|\le M^4$，总上界 $2(2\tau(|k|))^4\ll_\eta M^\eta$。证毕。

该事实说明可固定乘积 k 而非两个自由矩标签；但还没有压缩 k 的总数。定义 $\mathcal K_q=\{K(r):(q,r)\text{ 来自原合法八元组}\}$，以及 $\mathcal I_q=\{(L(r),U(r)):(q,r)\text{ 来自原合法八元组}\}$。二者是本轮计数账本中的实际投影，不是新待证目标。得到严格上界

$$|\mathcal V_P(A;M)|\ll_{P,\eta} M^\eta\sum_{q}\min\{|\mathcal K_q|,|\mathcal I_q|\}.\tag{2}$$

q 至多 $N^4$；(2) 中不能自动把任一投影基数置为 $O(N)$。要注意，这只是逐纤维有效上界，不是已经获得全局节省。

### 3.2 直接支付全部合法块的实际基线（不用完整矩）

先证明任意固定整数 k，正区间中的二元 P 值和纤维

$$\#\{(s,t)\in A^2:P(s)+P(t)=k\}\ll_{P,\eta}M^\eta.\tag{3}$$

这是对原计数完成基线的普通算术引理，不是后续开放命题。写 $w(z)=3az+b$，$B=9ac-3b^2$，$C_0=27a^2e-9abc+2b^3$。精确恒等式

$$27a^2P(z)=w(z)^3+B w(z)+C_0.$$

令 $X=w(s),Y=w(t)$。则

$$H:=27a^2k-2C_0=(X+Y)(X^2-XY+Y^2+B).$$

若纤维非空，$|H|\ll_P M^3$。当 $H\ne0$ 时，$X+Y$ 是 H 的有符号非零除数。固定其值后，$XY$ 由方程确定，至多两个有序根对 $(X,Y)$，故由除数界取指数 $\eta/3$ 得 (3)。当 $H=0$ 时，若 $X+Y=0$，则 $s+t=-2b/(3a)$，正整数解个数仅依赖 P；否则 $X^2-XY+Y^2=-B$，而左边至少 $(X^2+Y^2)/2$，故也只有 $O_P(1)$ 个解。不存在遗漏的零纤维。这里只是对等式进行可逆坐标计算，P、A、F5 均未改写为其他问题。

现在固定 q 以及 $y_3,y_4$（总六端点）。F0 规定

$$P(x_1)+P(x_2)=P(y_3)+P(y_4)-D(q).$$

(3) 对每个六端点标签给出 $O_{P,\eta}(M^\eta)$ 个完成；只保留满足全部原约束的完成。六端点至多 $N^6$ 种，故

$$\boxed{|\mathcal V_P(A;M)|\ll_{P,\eta} M^\eta N^6.}\tag{4}$$

这也是对 (2) 的真实账本校准：固定 q，允许的 r 至多 $N^2 O(M^\eta)$，因而两个投影也至多如此。式(2) 单独只给至多 $M^{2\eta}N^6$；取 $\eta=\varepsilon/2$ 才可写成 $M^\varepsilon N^6$。式(4) 直接取 $\eta=\varepsilon$ 即可。此处没有新的指数收益；也未重复支付 h1 分支。

## 4. F5 的实际作用及同机制的五端点检验

为检验 F5 是否直接消除尚未支付的参数，固定五个原位置 $(x_4,y_1,y_2,y_3,y_4)=\beta$，记

$$T_\beta=\sum_{i=1}^4P(y_i)-P(x_4).$$

F0 和 F5 共同给出 $P(x_1)+P(x_2)+P(x_3)=T_\beta\notin P([1,M]\cap\mathbb Z)$。这一步确实消费 F5：若 $T_\beta$ 在上述集合内，该整个五端点纤维为空。记 $\mathcal B$ 为实际出现的合法五端点投影，则 $|\mathcal B|\le N^5$，其中每个 T 都满足上述无原像条件。

固定 $\beta$ 后，再固定 $s=x_1+x_2+x_3$。用第3.2节的 w、B、C0，令 $X_i=w(x_i)$、$S=X_1+X_2+X_3=3as+3b$。精确三项乘积公式为

$$3(X_1+X_2)(X_1+X_3)(X_2+X_3)=S^3+BS+3C_0-27a^2T_\beta.\tag{5}$$

若右边非零，三个有符号因子由除数标签选出，且三因子唯一决定三个 $X_i$（例如 $2X_1=(X_1+X_2)+(X_1+X_3)-(X_2+X_3)$）。非空纤维时右边高为 $O_P(M^3)$，取除数指数 $\eta/9$ 得 $O_{P,\eta}(M^\eta)$。若右边为零，至少一个 $X_i+X_j=0$，即 $x_i+x_j=-2b/(3a)$，只有 $O_P(1)$ 种正整数对，剩余一项由 $P(x_k)$ 的固定值决定，至多3根；三种位置成本为常数。故同一统一上界对全部 s,T 成立。

重要区别：式(5) 中的 S 不是 $w(s)=3as+b$。一般 P 的常数项在三项与一项之间不抵消，且 s 可能大于 M。因此 F5 绝不自动推出右边非零，更不能推出唯一 s。这里独立处理了零乘积分支，没有使用失效的 F5 平移不变性。

对每个 $\beta\in\mathcal B$，记实际出现的指定三项一次和集合为 $S_\beta$。式(5) 直接给出该原始纤维上界 $O(M^\eta)|S_\beta|$。另一方面，只固定 $x_1$ 并用 (3) 处理剩余两项，给出同一纤维 $O(M^\eta)N$。所以完整地消费到原计数为

$$|\mathcal V_P(A;M)|\ll_{P,\eta}M^\eta\sum_{\beta\in\mathcal B}\min\{N,|S_\beta|\}\le C_{P,\eta}M^\eta N^6.\tag{6}$$

实际一次和范围 $[3,3M]$。F4 只排除 $s=\sum y_i-x_4$；F2、F3、F6 仍可在候选补全上精确检验，但本次未证它们能将合计 (6) 从 N^6 降至 N^5。不能把 $T_\beta\notin P([1,M])$ 当作 s 唯一性或均匀三元除数界。本节是对同一联合纤维机制的实际消费检查，不是重启历史固定总和差攻坚：没有固定或逐层优化全局一次差作为额外假设，未留下任何新开放节点。

## 5. 真实整数诊断：合法滤器不自动固定矩参数

选择 $P(X)=X^3$、$A=[1,40]\cap\mathbb Z$、$N=M=40$，例如 $\varepsilon=1$ 满足密度门槛。以下两个独立搜索都是有限精确整数验证，不是随机模拟、连续或模反例。

### 5.1 固定六端点、同一 F5 值及同一 D，仍不同 L/U/K

固定 $x_3=6,x_4=15$、$y=(1,2,24,31)$。两组合法补全：

| x | 指定前三项立方和 | r 的 (L,U,V) | r 的 K | 全局一次差 |
|---|---:|---|---:|---:|
| (9,34,6,15) | 40249 | (-12,-300,-3582) | 9900 | 6 |
| (16,33,6,15) | 40249 | (-6,-192,-3582) | 2160 | 12 |

二者都满足全部 F0–F6；对完整 [1,40] 的立方像检验 F5。固定 q 的 D=3582，因此二者 r 的 D=-3582 一致。由 (1) 可直接复核 K。说明即使在比固定 q 更强的六端点固定条件下，且指定三项值和相同，(L,U,K) 也不唯一。只否定此处错误的确定性消元，不否定 $M^\varepsilon$ 级纤维界，更不构成 D8 渐近反例。

### 5.2 固定五端点时，指定三项一次和也非唯一

固定 $x_4=15$、$y=(1,2,3,37)$，同一 $T_\beta=47314$。两组合法 x 为 $(7,16,35,15)$、$(9,22,33,15)$，两侧立方总和均为50689。x 总一次和分别73、79（指定前三项分别58、64），总平方和分别1755、1879。二者均满足 F0–F6。于是 F5 不能让式(5)的 s 自动固定。同样不说明大纤维的渐近大小。

两次程序完整代码、复现命令与实际 stdout 见附录 A/B。另用 Python 直接计算第5.1节的交叉差乘积及全局一、二、三次差，实际输出为 `9900`, `[6, -44, 0]`, `2160`, `[12, 64, 0]`（代码附 A）。没有运行其他实验或 Lean；不把有限数据当渐近下界。

## 6. F0–F6 消费表

| 条件 | 实际消费 | 未获得的推论 |
|---|---|---|
| F0 | 固定 q 后 D(r)=-D(q)；固定五端点后 T 固定；(1),(3),(5) | 不能固定其余一次/平方参数 |
| F1 | K 非零、交叉差均为非零除数；原八端点仍逐项互异检查 | 不是全局投影小基数 |
| F2 | L(r),L(q) 非零，§3.1 平移方程二次系数非零 | 未证乘积标签总数节省 |
| F3 | U(r),U(q) 非零，保留所有跨侧平方和不匹配筛选 | 未得到独立定值方程或总量收益 |
| F4 | 排除 L(r)=-L(q)，也排除五端点纤维的一个 s 值 | 不能把非零差当成固定差 |
| F5 | 直接删除 T 有完整区间原像的五端点纤维；原位置完全保留 | 不保证式(5)非零或 s 唯一；未证删除量有幂次收益 |
| F6 | d 非零，排除二元 P 值和碰撞；其他跨侧碰撞仍筛除 | 不固定三矩；不自动支付所有 k 标签 |

无一条件被更换为不同命题，且未声称每个条件都提供了独立指数节省。F3 与 F4 的数值排除、F5 的删除在本轮只实现结构性限制，不产生一致幂次收益。

## 7. 指数账本

| 对原八元组的计数步骤 | 实际标签/范围 | 单纤维上界 | 合计/说明 |
|---|---|---|---|
| 固定 q | 四原端点，至多 N^4 | d 固定 | 非零 d,L,U,K；全局一次差仍非零 |
| 固定 q,L(r),U(r) | 实际投影 I_q，粗范围 O(M^3) | M^η（固定 V，三矩定理） | M^η Σ_q |I_q|；不能假设 I_q≤N |
| 固定 q,K(r) | 实际投影 K_q，粗范围 O(M^4) | M^η（交叉差+二次平移） | M^η Σ_q |K_q|；尚无统一净收益 |
| 固定 q,y3,y4 | 六原端点，至多 N^6 | M^η（二元 P 和引理，零值亦支付） | M^η N^6 |
| 固定 β=(x4,y1..y4) | 合法五端点投影 B，至多 N^5 | 每 β 的三项 T 不在完整区间像 | 只删除 F5 不合法纤维 |
| 再固定指定三项 s | 每 β 的 S_β，区间 [3,3M] | M^η（三因子，零值亦支付） | M^η Σ_β |S_β| |
| 对同一 β 改用固定 x1 | N 种，剩余两项 | M^η | (6)，M^η N^6 |

所有因子均从原始整数端点或固定 P 产生，非空纤维时高度界统一。经典除数界缩放见正文；若把两个含 $M^\eta$ 的估计合用，取 $\eta=\varepsilon/2$。N>M^{ε/3} 不是 N≤M^ε，不能吸收额外 N；比如临界 M=N²，$M^\varepsilon N^6$ 与 $M^\varepsilon N^5$ 差一个 N 因子。即使为目标预留更小的除数指数，任意小固定 ε 下差距仍存在。此上界不是原计数 N^6 下界，也不是已证明任何其他路线不可能奏效。

## 8. 裁决与停损

- 最后严格结论：对一般固定整数三次 P、所有 M,A，(4) 以及保留真实投影的 (2)、(6) 成立。§3.1 是固定交叉乘积与固定值差的直接纤维压缩；§4 精确利用 F5 删除整纤维。两者均未证明可一致消费出全局正指数收益。
- 失败位置：不能从 F0–F6 把实际标签的合计降一个 N 指数。数值例仅说明最简单的唯一性消元不合法，不能说明所需总量界为假，也不证明任何方法必然失败。既有三矩除数界需要固定全部三差；双弦二矩对角界与 F4 跨一次差不同；公共工具中的完整区间/二次结构结论不匹配原稀疏一般三次问题。
- 本轮未证明 D8 或严格渐近反例；未证明全尺度 $N^{6-\delta}$ 任意固定 δ>0；未证明任何新可独立支付的全局残差分支。局部纤维重参数化与有限诊断不符合 Outcome C 的直接消费门槛。
- Outcome D — STOP_NO_DIRECT_PROGRESS。真实 D8 指数收益为0；与正式 N^5 相差一个 N 指数（相对于本轮统一基线）。不创建后续待证叶节点或新的充分条件树，不恢复 D3 等内部路线，不自动续轮。

```yaml
batch: CMR-D8-DIRECT-PROOF-R1
baseline_revision: 12
outcome: STOP_NO_DIRECT_PROGRESS
audit_status: AWAITING_INDEPENDENT_AUDIT
D8_full_proof: false
D8_counterexample: false
D8_unconditional_exponent_gain: 0
D8_new_conditional_exponent_gain: 0
D8_baseline_exponent_this_round: 6
D8_required_exponent: 5
D8_general_cubic_all_scales_N5: false
local_h2_checked: true
platform_live_statement_recertified: false
project_database_modified: false
revision_13_created: false
new_open_leaves_created: false
Lean_formalization_performed: false
other_experts_invoked: false
automatic_continuation: false
```

## 附录 A：六端点固定实验

保存下列代码为 `d8_witness.py`，运行 `python d8_witness.py`（Python 3，无第三方依赖）。

```python
from itertools import combinations
from collections import defaultdict
M=40
A=range(1,M+1)
C={i:i**3 for i in A}
values=set(C.values())
pairs=defaultdict(list)
for t in combinations(A,2):pairs[sum(C[x] for x in t)].append(t)
def ok(x,y):
 return (sum(C[i] for i in x)==sum(C[i] for i in y) and len(set(x+y))==8 and sum(x)!=sum(y) and sum(C[i] for i in x[:3]) not in values and all(not ({sum(i**k for i in p) for p in combinations(x,2)} & {sum(i**k for i in p) for p in combinations(y,2)}) for k in (1,2,3)))
for y in combinations(A,4):
 sy=sum(C[i] for i in y)
 for tail in combinations(A,2):
  t=sy-sum(C[i] for i in tail)
  if len(pairs[t])<2:continue
  xs=[z+tail for z in pairs[t] if ok(z+tail,y)]
  if len(xs)>=2:
   print('M=',M,'fixed x3,x4=',tail,'y=',y,'Ppair=',t)
   for x in xs[:2]:
    l,u,v=(sum(i**k for i in x[:2])-sum(i**k for i in y[2:]) for k in (1,2,3))
    print('x=',x,'T=',sum(C[i] for i in x[:3]),'L,U,V=',(l,u,v),'total L=',sum(x)-sum(y),'F0-F6=',ok(x,y))
   raise SystemExit
```

实际 stdout：

```text
M= 40 fixed x3,x4= (6, 15) y= (1, 2, 24, 31) Ppair= 40033
x= (9, 34, 6, 15) T= 40249 L,U,V= (-12, -300, -3582) total L= 6 F0-F6= True
x= (16, 33, 6, 15) T= 40249 L,U,V= (-6, -192, -3582) total L= 12 F0-F6= True
```

额外乘积核验（实际以 `python -` 执行）：

```python
for x,y in [((9,34,6,15),(1,2,24,31)),((16,33,6,15),(1,2,24,31))]:
 u,v=x[:2];w,z=y[2:]; print((u-w)*(u-z)*(v-w)*(v-z));print([sum(i**k for i in x)-sum(i**k for i in y) for k in (1,2,3)])
```

```text
9900
[6, -44, 0]
2160
[12, 64, 0]
```

## 附录 B：五端点固定实验

保存下列代码为 `d8_search.py`，运行 `python d8_search.py`。F0 由搜索中的 `t=sy-C[a]` 以及 `tr[t]` 的构造精确保证；其余条件由 `ok` 检验。组合枚举只用于找一个存在见证，不用组合数代替有序八元组总计数。

```python
from itertools import combinations
from collections import defaultdict
M=40
A=range(1,M+1)
C={i:i**3 for i in A}
vals=set(C.values())
tr=defaultdict(list)
for t in combinations(A,3):tr[sum(C[x] for x in t)].append(t)
def ok(x,y):
 if len(set(x+y))!=8 or sum(x)==sum(y) or sum(C[i] for i in x[:3]) in vals:return False
 return all(not ({sum(i**k for i in p) for p in combinations(x,2)} & {sum(i**k for i in p) for p in combinations(y,2)}) for k in (1,2,3))
for y in combinations(A,4):
 sy=sum(C[i] for i in y)
 for a in A:
  t=sy-C[a]
  if len(tr[t])<2:continue
  xs=[z+(a,) for z in tr[t] if ok(z+(a,),y)]
  if len(xs)>=2:
   print('M=',M,'fixed x4=',a,'y=',y,'T=',t)
   for x in xs[:2]:print('x=',x,'sum=',sum(x),'sq=',sum(i*i for i in x),'cube=',sum(C[i] for i in x))
   raise SystemExit
```

实际 stdout：

```text
M= 40 fixed x4= 15 y= (1, 2, 3, 37) T= 47314
x= (7, 16, 35, 15) sum= 73 sq= 1755 cube= 50689
x= (9, 22, 33, 15) sum= 79 sq= 1879 cube= 50689
```

## 附录 C：Revision 12 本地 h2 冻结原文

来源：实际取得的 ZIP 内 `CubicMomentResearch-main/Lean/Cut5b31165d.lean`。下列仅截取 h2 参数，不表示平台在线声明重新认证，也不表示 Lean 已证明 h2。

```lean
    (h2 : ∀ (x1 : Polynomial ℤ), x1.natDegree = (3 : ℕ) → ∀ (x3 : ℝ), (0 : ℝ) < x3 → ∃ (x5 : ℝ), (0 : ℝ) < x5 ∧ ∀ (x6 : ℕ), (2 : ℕ) ≤ x6 → ∀ x8 ⊆ Finset.Icc (1 : ℕ) x6, (↑x6 : ℝ) ^ (x3 / (3 : ℝ)) < (↑x8.card : ℝ) → (↑{x11 ∈ {x11 ∈ {x11 ∈ {x11 ∈ {x11 ∈ (Fintype.piFinset fun (x11 : Fin (4 : ℕ)) => x8).product (Fintype.piFinset fun (x11 : Fin (4 : ℕ)) => x8) | ∑ x12 : Fin (4 : ℕ), Polynomial.eval (↑(x11.1 x12) : ℤ) x1 = ∑ x12 : Fin (4 : ℕ), Polynomial.eval (↑(x11.2 x12) : ℤ) x1 ∧ ∀ (x12 : Fin (4 : ℕ) × Fin (4 : ℕ)), x11.1 x12.1 ≠ x11.2 x12.2} | ∀ (x12 x13 : Fin (4 : ℕ) × Fin (4 : ℕ)), x12.1 ≠ x12.2 → x13.1 ≠ x13.2 → x11.1 x12.1 + x11.1 x12.2 ≠ x11.2 x13.1 + x11.2 x13.2 ∧ x11.1 x12.1 ^ (2 : ℕ) + x11.1 x12.2 ^ (2 : ℕ) ≠ x11.2 x13.1 ^ (2 : ℕ) + x11.2 x13.2 ^ (2 : ℕ)} | (Finset.image x11.1 Finset.univ ∪ Finset.image x11.2 Finset.univ).card = (8 : ℕ) ∧ ∑ x12 : Fin (4 : ℕ), x11.1 x12 ≠ ∑ x12 : Fin (4 : ℕ), x11.2 x12} | {x12 ∈ Finset.Icc (1 : ℤ) (Int.ofNat x6) | Polynomial.eval x12 x1 = Polynomial.eval (↑(x11.1 (0 : Fin (4 : ℕ))) : ℤ) x1 + Polynomial.eval (↑(x11.1 (1 : Fin (4 : ℕ))) : ℤ) x1 + Polynomial.eval (↑(x11.1 (2 : Fin (4 : ℕ))) : ℤ) x1}.card = (0 : ℕ)} | {p ∈ (Finset.univ : Finset ((Fin (4 : ℕ) × Fin (4 : ℕ)) × (Fin (4 : ℕ) × Fin (4 : ℕ)))) | p.1.1 ≠ p.1.2 ∧ p.2.1 ≠ p.2.2 ∧ Polynomial.eval (↑(x11.1 p.1.1) : ℤ) x1 + Polynomial.eval (↑(x11.1 p.1.2) : ℤ) x1 = Polynomial.eval (↑(x11.2 p.2.1) : ℤ) x1 + Polynomial.eval (↑(x11.2 p.2.2) : ℤ) x1}.card = (0 : ℕ)}.card : ℝ) ≤ x5 * (↑x6 : ℝ) ^ x3 * (↑x8.card : ℝ) ^ (5 : ℕ))
```

END — AWAITING_INDEPENDENT_AUDIT — STOP_NO_DIRECT_PROGRESS
