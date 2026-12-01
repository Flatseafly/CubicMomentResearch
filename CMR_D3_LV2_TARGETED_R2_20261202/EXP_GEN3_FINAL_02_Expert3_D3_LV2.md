# EXP-GEN3-FINAL-02 — Expert 3 (Atlas)

来源：用户于本对话提交的专家3第二次集中攻坚回答。以下为人工 Markdown 转录（公式转义及排版规范化，不宣称与平台原始消息逐字节相同）。数学内容与专家结论保持原意。原始聊天消息为原稿来源。

**Outcome C — SUBSTANTIAL_CONSUMABLE_ADVANCE。** 在单个导子内部，先对平移 \(8\mathbf b\) 求和，再对 Fourier 模式 \(\mathbf t\) 取绝对值，可以无条件支付 A32 中此前开放的一整段。对任务书冻结的 \(L=\lfloor r^{3/5}\rfloor\)，若 \(\mathbf t\) 在约化域中恰有两个非零坐标，可支付范围为 \(v\ge 11j/25\)；若三个坐标均非零，可支付范围为 \(v\ge251j/600\)。原截止为 \(3j/4\)。

同一证明允许取 \(L=\lfloor r^{5/8}/8\rfloor\)，将上述两个截止进一步降至 **\(171j/400\)** 和 **\(41j/100\)**。下面给出统一估计、证明，以及这组参数下唯一剩余的带符号命题。本轮实际全局指数收益为 **0**。

## 1. 单导子平移求和定理

沿用 A 窗的约化域
\[
\mathscr T_r=(\mathbb Z/(r/2))\times(\mathbb Z/r)^2,\qquad R=r^{5/8},\qquad B\subset[-R,R]^3.
\]
令 \(1\le L\le R\) 为整数，\(\rho_L(\mathbf b)=\prod_i(1-|b_i|/L)_+\)，并保留 A32 的归一化，定义
\[
U_L(\mathbf t)=\frac2{r^3}\sum_{\substack{\mathbf b\ne0\\|b_i|<L}}\rho_L(\mathbf b) W_B(8\mathbf b,\mathbf t)\mathcal H_r(w;8\mathbf b,\mathbf t).
\]
其中 \(W_B\) 是 \(B\cap(B-8\mathbf b)\) 上限制 \(m_1\) 为奇数的 Fourier 和。记
\[
v=\min\{v_2(t_1),1+v_2(t_2),2+v_2(t_3),j\},\qquad s=\#\{i:t_i\ne0\text{ 于约化域}\}.
\]
以 \(\mathscr T(v,s)\) 表示该层中三个坐标均偶、加权最小赋值恰在两个坐标取得的模式。普通非零模式均满足这两个条件。[A 窗，式 A6 至 A12、A32](https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view)

**定理。** 对 \(4\le v\le j-2\)、\(s\in\{2,3\}\)，一致于所有奇 \(w\) 和所有允许盒 \(B\)，有
\[
\boxed{\sum_{\mathbf t\in\mathscr T(v,s)} |U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon R^{3-s}\frac{L(L+2^v)}r\left(\frac r{2^v}\right)^s.}\tag{1}
\]
这里绝对值已经放在每个 \(\mathbf t\) 上。保留的抵消发生在同一个 \(\mathbf t\)、同一个导子的 \(\mathbf b\) 求和之内。

### 证明

**第一步，保留盒端点对平移的依赖。** 记 \(d_1=2,d_2=d_3=1\)，其中 \(d_1\) 来自奇频率限制。设
\[
P_L(u)=\min\!\left(L,\left\|\frac{8u}{r}\right\|_{\mathbb R/\mathbb Z}^{-1}\right),\qquad M_i(t_i)=\begin{cases}R,&t_i=0,\\ \|d_it_i/r\|_{\mathbb R/\mathbb Z}^{-1},&t_i\ne0.\end{cases}
\]
零分母处取 \(P_L=L\)。由约化域的定义，\(M_i\) 第二行的分母总非零。

将每个 \(b_i\) 分成负、零、正三段，删去三个坐标同时为零的一块。固定一块后，求和按坐标分解。若 \(t_i\ne0\)，区间交集上的几何级数分母为 \(1-e_r(d_it_i)\)。在固定符号段内，只要交集非空，它的每个端点要么固定，要么等于固定端点减 \(8b_i\)。第一坐标也满足这一点，因为 \(8b_i\) 保持奇偶性。因此，乘上 \(e_r(8b_ix_i)\) 后，两个端点给出的 \(b_i\) 相位各为
\[
e_r(8b_ix_i)\quad\text{或}\quad e_r(8b_i(x_i-t_i))
\]
乘以一个与 \(b_i\) 无关的常数。非空交集对应一个区间，其上的三角权单调且至多为 \(1\)。一次分部求和即给出相应的 \(P_L\) 界。若 \(t_i=0\)，交集长度在该符号段上单调，且至多为 \(O(R)\)，同样的论证给出 \(O(RP_L(x_i))\)。

合并有限个符号块，得到
\[
\left|\sum_{\mathbf b\ne0}\rho_L(\mathbf b)W_B(8\mathbf b,\mathbf t)e_r(8\mathbf b\cdot\mathbf x)\right|\ll\prod_i M_i(t_i)\sum_{\boldsymbol\delta\in\{0,1\}^3}\prod_i P_L(x_i-\delta_it_i).\tag{2}
\]
这一步使平移求和产生了物理坐标上的区间核。直接对每个 \(\mathbf b\) 取模会失去该因子。

**第二步，在两个曲面的交集上求区间核的质量。** 令 \(q=2^{j-v}\)。A7 将 \(U_L(\mathbf t)\) 写为两个交集和之差，外部因子恰为 \(r^{-2}\)。每个交集中的 \(x_1\) 都由奇数 \(x_2,x_3\) 唯一确定。两个取得最小赋值的坐标中，至少有一个属于 \(\{2,3\}\)，记作 \(a\)，另一个自由变量记作 \(f\in\{2,3\}\setminus\{a\}\)。

固定 \(x_f\bmod r\) 后，对两个交集中的任意一个，**\(x_a\) 只占 \(O(1)\) 个模 \(q\) 的剩余类**。这是 A5 证明中式 A17 的纤维结论。具体地，在固定的奇数模 \(4\) 类内改变 \(x_a\)，若变化量赋值为 \(h\ge2\)，则
\[
2^{-v}(F(\mathbf x-\mathbf t)-F(\mathbf x))
\]
的变化量赋值恰为 \(h+1\)。主动坐标项的赋值为 \(h+1\)，由 \(x_1\) 的变化引入的项赋值至少为 \(h+2\)。故对一个指定右端，两个解必在模 \(2^{j-v-1}\) 下相同。两个交集的右端分别为 \(0\) 和 \(2^{j-v-1}\bmod q\)，可分别应用此结论。[A 窗，式 A7、A14 至 A17](https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view)

对任意中心 \(c\) 和剩余类 \(h_0\bmod q\)，有
\[
\sum_{\substack{u\bmod r\\u\equiv h_0\pmod q}}P_L(u-c)\ll L+2^v\log(2r),\qquad\sum_{u\bmod r}P_L(u-c)\ll r\log(2r).\tag{3}
\]
第一式中，\(8u/r\) 在圆周上遍历一个等距网格，每点重复至多 \(8\) 次。离零最近的点贡献 \(O(L)\)，其余各点按距离求调和和即可。第二式同理。

现在对 \(x_1\) 使用 \(P_L\le L\)，对主动坐标 \(x_a\) 使用（3）的剩余类界，对自由坐标 \(x_f\) 使用完整和界。代入（2），连同 \(r^{-2}\) 得到
\[
|U_L(\mathbf t)|\ll_\varepsilon r^\varepsilon\frac{L(L+2^v)}r\prod_i M_i(t_i).\tag{4}
\]

**第三步，按非零坐标数求和。** 每个 \(t_i\) 都是 \(2^{v-2}\) 的倍数。因此在第 \(i\) 个约化坐标中，\(d_it_i/r\bmod1\) 的网格阶至多为 \(4q\)。去掉零点后，\(M_i(t_i)\) 在该网格上的总和为 \(O(q\log(2r))\)。每个零坐标贡献 \(R\)，非零坐标位置只有常数种选择。将（4）求和即得（1）。证毕。

## 2. 新界支付了多少

下表给出两组参数的相关和预算。截止均按实数不等式理解，\(v\) 取整数。

| 平移长度 | 允许的相关和指数 | 两个非零坐标已支付 | 三个非零坐标已支付 |
|---|---|---|---|
| 原 A32 的 \(L=\lfloor r^{3/5}\rfloor\) | \(389/200\) | \(v\ge11j/25\) | \(v\ge251j/600\) |
| \(L_*=\max(1,\lfloor R/8\rfloor)\) | \(101/50\) | \(v\ge171j/400\) | \(v\ge41j/100\) |

对于第一行，在 \(2^v\le L\) 时，（1）的两项分别为
\[
r^{113/40+\varepsilon}2^{-2v},\qquad r^{16/5+\varepsilon}2^{-3v}.
\]
这给出表中两个截止。（1）的完整右端对 \(v\) 单调递减，故也覆盖 \(2^v>L\)。例如在偶数 \(j\) 的 \(v=j/2\) 层，原 A22、A25、A27 直接给出 \(r^{97/40+\varepsilon}\)，而（1）给出 **\(r^{73/40+\varepsilon}\)**。同一冻结尺度上，相关和指数下降了 **\(3/5\)**。

第二行选择 \(L_*\) 是为了令 A4 的外部因子 \(R^3/L_*^3=O(1)\)。在两个截止附近，（1）分别为
\[
r^{23/8+\varepsilon}2^{-2v},\qquad r^{13/4+\varepsilon}2^{-3v}.
\]
令指数等于 \(101/50\)，即得 \(171/400\) 与 \(41/100\)。按 \(v\) 求和只增加对数因子。

这一参数调整也保留了最高位模式的严格较小导子归纳。对充分大的 \(r\)，若 \(8\mathbf b=2^u\mathbf a'\ne0\)，则 \(u\ge3\)，且
\[
\|\mathbf a'\|_\infty\le\frac{8L_*}{2^u}\le\frac R{2^u}\le(r/2^u)^{5/8}.
\]
因此 A28 至 A30 的较小盒假设仍可直接使用。零平移对角项的平方层指数为 \(15/8\)，最高位项在较小导子归纳下的指数为 \(15/8+1/100=377/200\)，两者均严格小于 \(101/50\)。有限小模数并入常数。[A 窗，式 A4、A28 至 A30](https://drive.google.com/file/d/1wPne9v1tvWqPA8HEfIpel4tXM4MsXfVj/view)

## 3. 唯一剩余缺口与全局账本

取 \(L=L_*\)，令 \(\alpha_2=171/400,\ \alpha_3=41/100\)。这条证明路径只剩如下单侧估计。

**Hypothesis（未证）。** 对任意 \(\varepsilon>0\)，一致于 \(j\)、奇 \(w\) 和允许盒 \(B\)，有
\[
\boxed{\operatorname{Re}\sum_{s=2}^{3}\sum_{\substack{2\le v\le j-2\\v<\alpha_s j}}\sum_{\mathbf t\in\mathscr T(v,s)} U_{L_*}(\mathbf t)\le C_\varepsilon r^{101/50+\varepsilon}.}\tag{5}
\]
\(v=2,3\) 的低位退化完整保留。（1）和（5）的频率和均包含模近径向对 \(\mathbf m\times8\mathbf b\equiv0\pmod{2^k}\)。证明没有用整数共线计数替代这些对。

若（5）成立，将（1）、对角项和最高位归纳代入 A4，即得
\[
|S_B|\ll_\varepsilon r^{101/100+\varepsilon}.
\]
三个 Fejér 三角权是中心区间指标的正加权平均，且 \(rJ/Q\le r^{5/8}\)。于是对 \(r\mid Q\)，
\[
\frac{|T_r(w)|}{r}\ll_\varepsilon r^{1/100+\varepsilon}\ll_\varepsilon H^{2/75+\varepsilon}.
\]
经已认证的返回接口，条件性得到
\[
R_F(t;H)\ll_\varepsilon H^{9/25+\varepsilon},\qquad \delta_{\rm net}=\frac{1-2(9/25)}{28}=\frac1{100},\qquad E_{4,X^3}(A)\ll_\varepsilon M^\varepsilon N^{599/100}.
\]
[独立终审报告及全局返回接口](https://docs.google.com/document/d/1VpTlOrvEP6Wv0FN1QrLK_jdgpG_84jUh/edit)

```text
outcome = SUBSTANTIAL_CONSUMABLE_ADVANCE
target_exponent_gain = 0
conditional_target_exponent_gain = 1/100
SFR_high = 未证
```
