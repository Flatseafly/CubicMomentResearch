# CMR-CP01-EXTENSION-A — Fourier 截取范数与尾部全层消费

权威基线：Revision 11。Window A。Outcome: SUBSTANTIAL_CONSUMABLE_ADVANCE。状态：`AWAITING_INDEPENDENT_AUDIT`。实际全局指数收益 0；继承条件全局收益 1/100。

## 0. 输入与结论

- [Atlas CP01 完整证明](https://docs.google.com/document/d/1Q3Vg9SnmUt6OZefqiWF_F4uMA7tU8VJl/edit)，其中报告自身的父版本为 Revision 10。
- [独立终审报告](https://docs.google.com/document/d/1-6u2zv5eiRzeHroihWr7bA-NKRK9mQ1p/edit)，接受 CP01 (2)–(4)。
- [窗口 B 原报告](https://docs.google.com/document/d/1PeqMhXccb5IpYyxpCQpur71b451TlUJX/edit)，特别是 B20、B21、B33、B46–B49 及 §5.1 非分裂额外消费。

Docs 文本接口对 B 首次读取返回 429，随后通过 Drive 文本读取取得完整 Markdown；Atlas 同样以完整 Markdown 补齐初次文本接口遗漏的公式。独立终审文本已读取。本轮只消费这些冻结输入，不重审历史证明，不调用专家。

新定理：全部普通低赋值模式指标的归一化 Wiener 范数至多 $9j$。B20/B21/B33/B46–B48 的纯赋值、折叠活跃坐标数及物理距离截取的联合指标为 $O((1+j)^4)$，其在普通低赋值域内的补集亦然。因此 CP01 的 $u\ge U_*=\lceil37j/100\rceil$ 尾和可在全部普通低赋值模式上统一支付，亦可在上述简单已付区域及其补集上分别支付。保留 B49 的完整平移估计，但不假定其含复杂平方类的截取尾和已付。给出不重复消费的剩余命题。

## 1. 冻结对象

$r=2^j$, $R=r^{5/8}$, $L=\max(1,\lfloor R/8\rfloor)$, $P=r^{3/8}$, $p=r/8$, $c=(1,2,4)$, $e_i=i-1$。$F(x)=x_1^3+2x_2^3+4x_3^3$；$w$ 奇，$B\subset[-R,R]^3$ 为任意轴平行整数盒。

$\Omega_r(w)=\{x\bmod r:x_i\text{ odd}, F(x)\equiv w^3\pmod r\}$。本原频率 $K(m)=r^{-1}\sum_{x\in\Omega_r(w)}e_r(m\cdot x)$，非本原频率置零。定义

$$\mathcal H_r(a,t)=\sum_{n\bmod r}K(n+a)\overline{K(n)}e_r(-n\cdot t),\quad W_B(a,t)=\sum_{m,m+a\in B,\ m_1\text{ odd}}e_r(m\cdot t),$$
$$\rho_L(b)=\prod_i(1-|b_i|/L)_+,\quad u(b)=\min_i v_2(8b_i),\quad v_2(0)=+\infty,$$
$$\Xi(b,t)=2r^{-3}\rho_L(b)W_B(8b,t)\mathcal H_r(8b,t),\quad U_L(t)=\sum_{b\ne0}\Xi(b,t).$$

所有 b 求和均隐含三角权支撑。约化群 $\mathscr T_r=(\mathbb Z/(r/2))\times(\mathbb Z/r)^2$，全群 $G=(\mathbb Z/r)^3$。函数周期延拓后

$$\widehat f(\gamma)=r^{-3}\sum_{t\in G}f(t)e_r(-\gamma\cdot t),\qquad\mathcal A(f)=\sum_{\gamma\in G}|\widehat f(\gamma)|.$$

对 t 的赋值及非零判定都在对应约化坐标群内进行，零类赋值为无穷。令 $v(t)=\min(v_2(t_1),1+v_2(t_2),2+v_2(t_3),j)$，$s(t)=\#\{i:t_i\ne0\}$。普通层 $\mathscr T(v,s)$ 指三个 t_i 均偶、加权最小赋值恰在两坐标取得、原始非零坐标数 s，且 $2\le v\le j-2$。冻结 $\alpha_2=171/400,\alpha_3=41/100$。

$$D=\mathscr O_{\rm low}=\bigsqcup_{s=2}^3\bigsqcup_{2\le v\le j-2,\ v<\alpha_sj}\mathscr T(v,s),\quad D_A=D\cap\{v=2,3\},\quad D_B=D\cap\{v\ge4\}.$$

记 $\Lambda=101/50$，$U_*=\lceil37j/100\rceil$。CP01 已审计输入（$j\ge32,3\le U\le\lfloor j/2\rfloor$）：

$$C_f(U)=\sum_t f(t)\sum_{b\ne0,u(b)\ge U}\Xi(b,t),$$
$$|C_f(U)|\ll_\varepsilon r^\varepsilon\mathcal A(f)[R^3+(d^5/r^2)S(S+q/d)^2(q^2+qS^3)],$$
其中 $d=2^U,q=r/d,S=1+R/d$。特别 $|C_f(U_*)|\ll_\varepsilon r^{\Lambda+\varepsilon}\mathcal A(f)$，$|C_f(\lceil3j/8\rceil)|\ll_\varepsilon r^{2+\varepsilon}\mathcal A(f)$。有限小 j 可统一吸收到常数中。本轮只使用此定理，不优化或重新证明它。

## 2. 定理 CP01-EXT-A1：普通模式的 Wiener 范数

有限阿贝尔群上归一化 Fourier 变换满足 $\widehat{fg}=\widehat f*\widehat g$，故

$$\mathcal A(f+g)\le\mathcal A(f)+\mathcal A(g),\qquad \mathcal A(fg)\le\mathcal A(f)\mathcal A(g).\tag{A1}$$

对任意子群 H 及陪集 a+H，Fourier 系数为 $(|H|/|G|)\overline{\gamma(a)}1_{H^\perp}(\gamma)$，因此

$$\mathcal A(1_{a+H})=1.\tag{A2}$$

若 $\pi:G\to G'$ 是满射群同态，按 $\ker\pi$ 的纤维求和，拉回函数的 Fourier 支撑包含于湮灭子，系数与商群 Fourier 系数一一对应，故

$$\mathcal A_G(g\circ\pi)=\mathcal A_{G'}(g).\tag{A3}$$

直积函数的 Fourier 系数为各坐标系数的乘积，Wiener 范数亦为乘积。

固定 v,s 及双最小位置 I={i,k}，h 为其余坐标。两个最小位置满足

$$t_a\equiv2^{v-e_a}\pmod{2^{v-e_a+1}},\qquad a\in I.\tag{A4}$$

若 $v-e_a<1$ 或不小于相应约化坐标的模数指数，则该模式为空；否则每个是精确赋值陪集，指标范数为1。这里 $v<j$，故截断到 j 不影响最小位置。

- s=2：$t_h=0$，这是约化群上的子群；范数至多1。
- s=3：剩余坐标必须非零且加权赋值大于 v，指标恰为 $1_{2^{v-e_h+1}\mid t_h}-1_{t_h=0}$。因 v>=2，指数 >=1，已满足偶性。若整除指数达到或超过约化坐标模数指数，两个指标相等，差为零。由 A1–A2 范数至多2。

于是

$$\mathcal A(1_{\mathscr T(v,2;I)})\le1,\qquad\mathcal A(1_{\mathscr T(v,3;I)})\le2.\tag{A5–A7}$$

I 的三种选择两两不交，每层 s=2 的范数 <=3，s=3 的范数 <=6。因此

$$\boxed{\mathcal A(1_D)\le9j\ll_\varepsilon r^\varepsilon.}\tag{A8}$$

D_A,D_B 及任意选取的 (v,s,I) 层的并也满足同一界。更一般，任意精确赋值向量（允许零类）都是约化群上的直积陪集，故任意精确赋值向量集合的并有范数至多 $(j+1)^3$。但此粗界不能用于附带非赋值算术条件的集合。

将 A8 代入 CP01（先用 $\varepsilon/2$ 再吸收对数），得到

$$\boxed{|C_{1_D}(U_*)|\ll_\varepsilon r^{101/50+\varepsilon},\qquad |C_{1_D}(\lceil3j/8\rceil)|\ll_\varepsilon r^{2+\varepsilon}.}\tag{A9–A10}$$

上述为全部尾层的联合带符号模界，不是逐 t、逐 b 或逐层绝对和。也覆盖全部 v=2,3 普通层，不只三特殊向量。证毕。

## 3. 定理 CP01-EXT-A2：折叠、物理区间与有限 Boolean 运算

定义 $\sigma(t)=\#\{i:t_i\not\equiv0\pmod p\}$，$M_p(t)=\max_i|t_i|_p$，$|x|_p=\min_{k\in\mathbb Z}|x-kp|$。由于 $p\mid r/2$，折叠为约化群的群同态。

令 $Z_i=1_{t_i\equiv0\pmod p}$，由 A2 有 $\mathcal A(Z_i)=1$、$\mathcal A(1-Z_i)\le2$。对固定活跃位置 J，指标为 $\prod_{i\in J}(1-Z_i)\prod_{i\notin J}Z_i$。对所有 |J|=sigma 求和，得到

$$\boxed{\mathcal A(1_{\sigma(t)=\sigma})\le\binom3\sigma 2^\sigma.}\tag{A11}$$

这也控制固定折叠活跃位置及其任意有限并。对本项目低层的两个最小坐标，其精确赋值 < j-3（j>=32），故折叠后仍非零；所以 $2\le\sigma\le s$。

### 3.1 循环整数区间

设 I 为模 p 的任意循环连续区间，长度 n（0<=n<=p）。若 $a\ne0\bmod p$，几何级数给出

$$|\widehat{1_I}(a)|\le\min(n/p,1/(p|\sin(\pi a/p)|))\le\min(n/p,1/(2|a|_p)).$$

零频率系数 n/p<=1。因此

$$\mathcal A_{\mathbb Z/p}(1_I)\le1+\sum_{a=1}^{\lfloor p/2\rfloor}1/a\ll1+\log p.\tag{A12}$$

空集、全群、单点、跨零点区间均包括在内。由 A3 拉回至 G 不增加范数。故任意三个坐标上的循环区间交指标范数 $O((1+\log p)^3)$。特别任意实数 T 的中心区间 $|x|_p\le T$、$|x|_p<T$ 都满足 A12（端点按实际整数严格/非严格截取）。令 $N_{\le T}=1_{M_p(t)\le T}$，$N_{<T}=1_{M_p(t)<T}$，则

$$\mathcal A(N_{\le T}),\mathcal A(N_{<T}),\mathcal A(1-N_{<T})\ll(1+j)^3.\tag{A13}$$

其中 $1-N_{<T}$ 是远区 $M_p\ge T$ 的精确指标。即使阈值超过折叠域最大距离，指标为空，仍成立。

### 3.2 集合运算

对集合 E,F，$1_{E\cap F}=1_E1_F$, $1_{E\cup F}=1_E+1_F-1_E1_F$, $1_{E\setminus F}=1_E(1-1_F)$。故任何固定数量的布尔运算保持多对数范数。不能直接对 O(j) 个任意相交集合反复用乘积而声称次幂；这里先按互不相交的 (v,s) 分层，再在每层按 sigma 分层，最后对 O(j) 个层相加。

对于每层的有限近远区并，还能保持三次对数：同一层内的多个近区因阈值有序而嵌套；远区同理。若最大近区阈值 a 与最小远区阈值 b 满足 a<b，则两者不交，指标为 $N_{\le a}+1-N_{<b}$；若 a>=b，并为全群。近区、远区缺省时只保留存在的一项。故这种并（及其补）范数仍为 O((1+j)^3)，无需乘积产生六次对数。再乘固定普通层指标（<=6）与 sigma 指标（A11），最后按互不相交的层求和得到 O((1+j)^4)。证毕。

## 4. 显式简单区域并集与 B49 的复杂区域

以下所有区域均限制在 D_B 内，令 $\beta=v/j$。定义 P_easy 为以下各行的并，不含任何额外非分裂/平方类筛选：

| 来源 | 层条件 | 距离截取 |
|---|---|---|
| B20 | s=2, 121/400<=beta<=1/3 | $M_p\le P$ |
| B21 | s=2, 121/400<=beta<=1/3 | $M_p\le r^{(13/25+2\beta)/3}$ |
| B33 | s=2, 41/100<=beta<171/400 | $M_p\le r^{-123/200}2^{5v/2}$ |
| B46 | sigma=2 (s=2,3) | $M_p\ge r^{123/100-\beta}$ |
| B47 | s=3, sigma=3 | $M_p\ge r^{\max(321/200-2\beta,99/50-3\beta)}$ |
| B48 | s=3, sigma=2, beta>=23/200 | 全部距离 |

B20 包含于 B21，不另计。对于 B21 最大半径，若有限 j 的 $T\le r/32$ 原限制不成立则可取 min(T,r/32)；B33 同样按 B22 原半径限制；j>=32 时这里的上界本已满足。远区仅在阈值 <=r/16 时可能非空，且阈值 >=P；超过 r/16 则空。所有原始 v、s 截止严格保留。B48 与 B46 的重叠只计一次。

设 P_B 为 Revision 11 沿用的 B49 合法已付并集，P_hard=P_B\P_easy。按 B 报告 §5.1，可能额外包含依赖 $-A_i/A_k\notin\mathbb Q^2$ 的非分裂近物理模式，其中 $A_a=c_a d_a/2^v$，d_a 是折叠差值中心代表元；不把这些算术条件默认成陪集或区间。不需要知道 P_hard 是否为空即可得到以下账本。如果中央审计的 P_B 只含上述简单行，则 P_hard 为空，结论更强。本文只消费 Revision 11 已合法接受的区域；如某行的审计范围有更严截止，则相应按该截止取层，范数证明仍有效。

B49 提供全平移后的绝对值和：

$$\sum_{t\in P_B}|U_L(t)|\ll_\varepsilon r^{\Lambda+\varepsilon}.\tag{B49 input}$$

因 P_easy 是该合法并集的子集，P_easy、P_hard 的完整平移和均达到预算。没有据此推断其任意 b 截取的上界。

由第3节，

$$\boxed{\mathcal A(1_{P_{easy}}),\ \mathcal A(1_{D_B\setminus P_{easy}})\ll (1+j)^4.}\tag{A14}$$

逐层解释：s=2 只有 sigma=2，近区与远区为上述嵌套或区间并；s=3 按 sigma=2,3 分层，B48 出现时 sigma=2 分支全付；否则仅有远区。每层每个 sigma 的范数为 O((1+j)^3)。O(j) 个互斥层相加。

因此 CP01 直接给出

$$\boxed{|C_{1_{P_{easy}}}(U_*)|+|C_{1_{D_B\setminus P_{easy}}}(U_*)|\ll_\varepsilon r^{\Lambda+\varepsilon}.}\tag{A15}$$

这证明了 B49 简单区域与公共尾部的交集也达到预算。其结论是联合带符号和，不是 $\sum_t|\sum_{u\ge U_*}\Xi|$。同样，对于表中任意一行的交、并、相对补（固定数量；先分层）均可应用 CP01。一般复杂平方类截取的 A(f) 未控制，不能对 P_hard 应用同一结论。

## 5. 无重复消费的指数账本

定义 $\mathfrak S(E,J)=\sum_{t\in E}\sum_{b\ne0,\ u(b)\in J}\Xi(b,t)$。令 $J_\ell=[3,U_*)\cap\mathbb Z$、$J_h=[U_*,\infty)\cap\mathbb Z$，$J_{all}=J_\ell\sqcup J_h$。非零 b 的 u>=3。B49 控制 $\mathfrak S(P_B,J_{all})$；CP01 控制 $\mathfrak S(D_B,J_h)$ 和简单区域截取。A15 与 B49 相减确实给出

$$|\mathfrak S(P_{easy},J_\ell)|\le |\mathfrak S(P_{easy},J_{all})|+|C_{1_{P_{easy}}}(U_*)|\ll_\varepsilon r^{\Lambda+\varepsilon}.\tag{A16}$$

此为合法的短尾扣除；不对 P_hard 做相同推断。采用如下互斥分割：

$$D_B\times J_{all}=(D_B\times J_h)\sqcup(P_{easy}\times J_\ell)\sqcup((D_B\setminus P_{easy})\times J_\ell).\tag{A17}$$

| 区域（B 部分） | 状态 | r 指数 |
|---|---|---:|
| D_B x J_h | CP01+A8，联合带符号 | 101/50+eps |
| P_easy x J_l | B49 全平移减 A15 交集 | 101/50+eps |
| (D_B\P_easy) x J_l | 唯一 B 剩余 | 未证 |

也可等价使用 P_easy x J_all、(D_B\P_easy) x J_h、(D_B\P_easy) x J_l 三块。不要把这两个账本的付项叠加。P_hard x J_all 仍有 B49 原界，但在 A17 中不能再次列为独立付项，因为其尾部已包含于第一行而其低部仍未单独控制。A 窗已付项保持 CP01 (12) 的旧账本；全 D 的 A9 是独立可用定理，但在 A17 只取 D_B，不重复登记 D_A 的旧尾部。零平移不在 S 内，CP01 已在其内部扣回；色散外因子 $R^3/L^3=O(1)$。

CP01 三个来源指数如下（U*=ceil(37j/100)）：15/8（对角扣回），377/200（q^2），101/50（qS^3）。Wiener 范数、有限布尔运算、求层、取整均仅对数或常数损失，不增加固定指数。B49 与 A15 相减仅常数损失。对 $U=\lceil3j/8\rceil$ 的联合尾部最大指数2，余量1/50；此余量不登记为全局收益。

## 6. 精确剩余命题（等价于 CP01 (12) 模已付误差）

取 $\mathcal C\subset D_A$ 为 Atlas 三个特殊精确赋值向量 $(2,1,2),(2,1,1),(3,3,1)$，保留原低赋值截止。定义

$$\mathcal R_2=\mathfrak S(D_A\cap\{s=2\},[3,6]\cap\mathbb Z),$$
$$\mathcal R_{3,small}=\mathfrak S(D_A\cap\{s=3\},[3,6]\cap\mathbb Z),$$
$$\mathcal R_{3,crit}^{<U_*}=\mathfrak S(\mathcal C,[7,U_*)\cap\mathbb Z),$$
$$\mathcal R_{B,new}=\mathfrak S(D_B\setminus P_{easy},J_\ell).$$

新唯一联合充分不等式：

$$\boxed{\operatorname{Re}(\mathcal R_2+\mathcal R_{3,small}+\mathcal R_{3,crit}^{<U_*}+\mathcal R_{B,new})\ll_\varepsilon r^{101/50+\varepsilon}.}\tag{CP01-EXT-A-RES}$$

状态 NOT_PROVED。前三项直接沿用 CP01 (12)，无需重审或改变 A 旧支付边界。B 的任意未付模式现在只需处理 $3\le u<U_*$；若 P_hard 非空，其低部也必须留在新残余。所有模近径向、真实盒边缘和允许的频率对均保留。

严格等价性（模预算误差）：CP01 (12) 原 B 项 $\mathcal R_B=\mathfrak S(D_B\setminus P_B,J_{all})$。由集合恒等式

$$\mathcal R_B-\mathcal R_{B,new}=\mathfrak S(D_B\setminus P_{easy},J_h)-\mathfrak S(P_{hard},J_{all}).\tag{A18}$$

右端第一项由 A15，第二项由 B49，均为 O_eps(r^{Lambda+eps})。故两个剩余不等式在已付预算意义下双向等价。这里没有使用 P_hard 的尾截取界。等价的另一种残余表达式（保留复杂集合的低部筛选，但显式留下交集纠正项）是

$$\mathcal R_{B,alt}=\mathfrak S(D_B\setminus P_B,J_\ell)-C_{1_{P_{hard}}}(U_*).\tag{A19}$$

A19 与 R_B,new 相差 $-\mathfrak S(P_{hard},J_{all})$，由 B49 支付。不得丢弃 A19 第二项；若未来能证该尾交集达预算，才可把所有 B49 旧模式从低部排除。本次选择 A17 的简单区域分割，避免复杂平方类范数假设。因此不是无条件证明原 B49 的任意截断，也不是宣称新残余严格为旧残余的子集（b 方向缩小，复杂 t 方向可能扩大）。

若 CP01-EXT-A-RES 成立，沿继承返回链可获得 D3-LV2、SFR-high-R2 所需结论及 $R_F(t;H)\ll H^{9/25+\varepsilon}$，最终在 $M\asymp N^2$ 的纯立方及既有固定仿射立方子类上 $E_{4,X^3}(A)\ll_\varepsilon M^\varepsilon N^{599/100}$。直接 SFR-high-R2 缺口未独立闭合。实际全局收益仍0，条件收益1/100。不宣称一般三次多项式返回。

## 7. 最终登记

```yaml
batch: CMR-CP01-EXTENSION-A
baseline_revision: 11
window: A
outcome: SUBSTANTIAL_CONSUMABLE_ADVANCE
status: AWAITING_INDEPENDENT_AUDIT
new_proved_theorems:
  - CP01_EXT_A1_ordinary_valuation_wiener_log_bound
  - CP01_EXT_A2_folded_interval_boolean_wiener_bound
  - CP01_EXT_A3_all_ordinary_tail_and_disjoint_B_consumption
ordinary_wiener_bound: 9j
simple_B_union_wiener_bound: O((1+j)^4)
all_ordinary_signed_tail_paid: true
simple_B_tail_intersection_paid: true
complex_B_tail_intersection_paid: false
B49_full_translation_bound_preserved: true
remaining: CP01-EXT-A-RES
D3_LV2: NOT_PROVED
SFR_high_R2: NOT_PROVED
E4_5_99: NOT_PROVED
target_exponent_gain: 0
conditional_target_exponent_gain: 1/100
lean_verified: false
numerical_experiments_executed: false
expert_called: false
hash_audit_performed: false
project_database_modified: false
automatic_next_round: false
```

本次是有限群 Fourier 代数的纸笔证明；未重审历史、未作数值实验、未调用专家、未修改项目数据库，不自动续轮。交由独立终审。END.
