# EXP-GEN3-FINAL-03 · Expert 3 · Checkpoint 01

批次为 CMR-D3-LV2-TARGETED-R2-CLOSEOUT-20261202，权威基线为 Revision 10。  
Outcome **C — SUBSTANTIAL_CONSUMABLE_ADVANCE**。审计标记 **AWAITING_INDEPENDENT_AUDIT**。  
实际全局指数收益为 **0**。在下述剩余带符号不等式成立的条件下，全局指数收益为 **1/100**。

## 1. 定理与新增可支付区域

设 \(r=2^j,\ R=r^{5/8},\ L=\max(1,\lfloor R/8\rfloor)\)，\(w\bmod r\) 为任意奇数，\(B=\prod I_i\subset[-R,R]^3\) 为任意轴平行整数盒。记 \(c=(1,2,4)\)，\(F(x)=\sum_i c_i x_i^3\)，\(e_s(z)=\exp(2\pi iz/s)\)，
\[
 \Omega_s(w)=\{x\bmod s:\ x_1,x_2,x_3\ {\rm odd},\ F(x)\equiv w^3\bmod s\}.
\]
沿用 \(K_r(w;m)=r^{-1}\sum_{x\in\Omega_r(w)} e_r(m\cdot x)\) 在本原频率上的定义，非本原频率置零。本原指至少一个坐标奇。以下简写 \(K(m)=K_r(w;m)\)。

约化平移群为 \(\mathscr T_r=(\mathbb Z/(r/2))\times(\mathbb Z/r)^2\)。记 \(a=8b,\ u(b)=\min_i v_2(8b_i)\)，取 \(v_2(0)=+\infty\)。定义
\[
 \mathcal H_r(a,t)=\sum_{n\bmod r}K(n+a)\overline{K(n)}e_r(-n\cdot t),\qquad
 W_B(a,t)=\sum_{\substack{m,m+a\in B\\m_1\ {\rm odd}}}e_r(m\cdot t),
 \qquad \rho_L(b)=\prod_i(1-|b_i|/L)_+.
\]
对任意复函数 \(f\) 定义单导子带符号尾和
\[
 C_f(U)=\frac{2}{r^3}\sum_{t\in\mathscr T_r} f(t)
          \sum_{\substack{b\ne0\\u(b)\ge U}}\rho_L(b)W_B(8b,t)\mathcal H_r(8b,t).
 \tag{1}
\]
将 \(f\) 周期延拓至 \(G=(\mathbb Z/r)^3\)，令
\[
 \widehat f(\gamma)=r^{-3}\sum_{t\in G}f(t)e_r(-\gamma\cdot t),
 \qquad \mathcal A(f)=\sum_{\gamma\in G}|\widehat f(\gamma)|.
\]

**定理。** 对每个 \(\varepsilon>0\)、每个整数 \(j\ge32\)、每个整数 \(3\le U\le\lfloor j/2\rfloor\)，令 \(d=2^U,\ q=r/d,\ S=1+R/d\)。一致于上述 \(w,B,f\)，有
\[
 |C_f(U)|\ll_\varepsilon r^\varepsilon\mathcal A(f)
 \left[R^3+
 \frac{d^5}{r^2}\, S(S+q/d)^2\,(q^2+qS^3)\right].
 \tag{2}
\]
特别地，取 \(U_*=\lceil37j/100\rceil\)，得到
\[
 |C_f(U_*)|\ll_\varepsilon \mathcal A(f)r^{101/50+\varepsilon}.
 \tag{3}
\]
取 \(U=\lceil3j/8\rceil\) 时右端降至 \(\mathcal A(f)r^{2+\varepsilon}\)。

在窗口 A 的三个特殊赋值向量上取指示函数之和 \(f_{\rm crit}\)。此时 \(\mathcal A(f_{\rm crit})\le3\)。由 (3) 与旧尾界相减，原临界分支中
\[
 \boxed{\ \lceil37j/100\rceil\le u(b)<\lceil62j/125\rceil\ }
 \tag{4}
\]
的**联合带符号和**达到 \(r^{101/50+\varepsilon}\) 的预算。所有允许的物理位置和频率对均计入。(4) 有 \(63j/500+O(1)\) 个此前未支付的公共赋值层。本定理控制先对 \(t\) 作联合求和得到的复数的模。

## 2. 完整证明

**第一步 · 保留符号，将平移和化为同余频率对。** 对 \(j\ge2\)，\(K(n)\ne0\) 蕴含 \(n_1\) 奇。若 \(n_1\) 偶且 \(n\) 本原，则某个 \(n_i\) 奇，\(i=2\) 或 \(3\)。在该坐标上加 \(r/2\) 保持奇性及曲面同余，并将指数项变号。非本原项依定义为零。故 \(t_1\) 加 \(r/2\) 时 \(W_B,\mathcal H_r\) 同时变号。(1) 中约化域上的 \(2\sum_t\) 正好成为全群上的 \(\sum_t\)。

暂补入 \(b=0\)，代入 \(f\) 的傅里叶展开并对 \(t\) 正交求和。对每个 \(\gamma\) 得到一个二次型
\[
 \mathcal Q_\gamma=
 \sum_{\substack{m,n\in B,\ m_1\ {\rm odd}\\ n\equiv m\bmod d}}
 \prod_i\left(1-\frac{|n_i-m_i|}{8L}\right)_+
 K(n+\gamma)\overline{K(m+\gamma)} .
 \tag{5}
\]
事实上，\(W_B\) 的频率为 \(m\)，\(\mathcal H_r\) 的频率为 \(-k\)，故 \(k=m+\gamma\)，且 \(n=m+8b\)。因 \(8\mid d\)，(5) 精确保留原平移权与交盒条件。只须对 \(\widehat f(\gamma)\ne0\) 处理，周期性保证 \(\gamma_1\) 偶。

在每个 \(m\bmod d\) 剩余类内写 \(m=h+d z\)。令 \(A_0=8L/d\)。对整数 \(z,z'\) 有实参数滑窗恒等式
\[
 (1-|z-z'|/A_0)_+
 =A_0^{-1}\int_{\mathbb R}
   {\bf1}_{[s,s+A_0)}(z){\bf1}_{[s,s+A_0)}(z')\,ds .
 \tag{6}
\]
三坐标分别代入，(5) 等于各剩余类上的区间和模方的非负积分之和。每个区间是原盒与滑窗在该进程上的交集，长度至多 \(O(S)\)。使交集非空的 \(s\) 的测度为 \(O(A_0+1+R/d)=O(A_0)\)，因为当前 \(d\le\sqrt r,\ j\ge32\)，有 \(A_0\asymp S\)。三重积分的归一化外因子因此为 \(O(1)\)。平移 \(\gamma\) 后剩余类仅被置换，区间中心可以任意。为控制 (5)，足以对各 \(h\bmod d\) 分别给出对所有区间都成立的上包络 \(B_h\)，再估计 \(\sum_h B_h^2\)。

**第二步 · 对高位提升作精确正交。** 对拟估计的区间和 \(\sum_{z_i\in J_i}K(h+d z)\)，若 \(h_1\) 偶则恒零。以下取 \(h_1\) 奇。对 \(\xi\in\Omega_q(w)\) 任选一个曲面提升 \(\widehat\xi\in\Omega_r(w)\)。曲面可用两个奇自由坐标 \(x_2,x_3\) 参数化，因为奇单位立方在每个二次幂模数下为双射。这也可由奇单位群阶是二次幂直接得到。其余提升为 \(\widehat\xi+qz'\)，其中 \(z'_2,z'_3\bmod d\) 任意。由 \(d\mid q,\ q^2\equiv0\bmod r\)，三次展开给出
\[
 z'_1\equiv -2(\xi_2/\xi_1)^2z'_2-4(\xi_3/\xi_1)^2z'_3\pmod d .
\]
于是高位提升指数和恰等于零或 \(d^2\) 乘一个单位相位。在后一种情形，
\[
 h_i\equiv c_i h_1(\xi_i/\xi_1)^2\pmod d,\qquad i=2,3 .
 \tag{7}
\]
条件只依赖 \(h,\xi\bmod d\)，对整个区间内的频率同时成立。

记 \(\mathcal C_h\subset\Omega_d(w)\) 为满足 (7) 的类，偶 \(h_1\) 时取空集。每个 \(h\) 对应 \(O(1)\) 个类。事实上，给定 \(h\)，(7) 分别限定两个奇比值的平方。奇单位的平方根模二次幂至多四个，除去系数 \(c_i\) 至多再有 \(c_i\) 倍提升。平方根数界来自 \((z-z')(z+z')\equiv0\)，对于模数至少 8 的奇数，两因子中一个恰有二进赋值 1，较小模数直接计数。给定比值 \(\lambda_2,\lambda_3\)，
\[
 \xi_1^3(1+2\lambda_2^3+4\lambda_3^3)\equiv w^3\pmod d
\]
唯一确定 \(\xi_1\)。反过来，每个曲面类 \(\eta\in\Omega_d(w)\) 至多对应 \(d\) 个 \(h\)，因为给定 \(h_1\) 后 (7) 唯一确定 \(h_2,h_3\)。

写 \(D_S(x)=\min(S,\|x/q\|^{-1})\)，其中 \(\|\cdot\|\) 为到最近整数的距离，分母为零时取 \(S\)。每个区间几何级数的模为 \(O(D_S(\xi_i))\)。令
\[
 Z_\eta=\sum_{\substack{\xi\in\Omega_q(w)\\\xi\equiv\eta\bmod d}}
               \prod_iD_S(\xi_i).
\]
提升正交和 \(K\) 的归一化给出一组共同上包络
\[
 B_h=C\,\frac{d^2}{r}\sum_{\eta\in\mathcal C_h} Z_\eta .
\]
两种重数结合有限和的平方不等式，得到
\[
 \mathcal Q_\gamma\ll\sum_h B_h^2
 \ll \frac{d^5}{r^2}\sum_{\eta\in\Omega_d(w)} Z_\eta^2 .
 \tag{8}
\]
这里 \(d^4\) 来自提升因子的平方，另一个 \(d\) 是固定曲面类所允许的法向频率数。

**第三步 · 分别控制一个剩余类及整个较小导子曲面。** 在 \(\eta\) 中，\(\xi_2,\xi_3\) 位于指定的模 \(d\) 类，且两者唯一确定 \(\xi_1\bmod q\)。等距网格中离峰最近的项贡献 \(O(S)\)，其余按间距 \(d\) 求调和和。因此
\[
 \max_\eta Z_\eta\ll S\big(S+(q/d)\log(2q)\big)^2 .
 \tag{9}
\]
整个曲面满足
\[
 \sum_\eta Z_\eta \ll_\varepsilon r^\varepsilon(q^2+qS^3).
 \tag{10}
\]
下面给出 (10) 的证明。

对任意 \(m_0=2^k\ge2\)，本原频率 \(a\) 的完整曲面指数和满足
\[
 \left|\sum_{x\in\Omega_{m_0}(w)}e_{m_0}(a\cdot x)\right|\ll m_0 .
 \tag{11}
\]
取 \(D=2^{\lfloor k/2\rfloor},\ Q'=m_0/D\)。当 \(D\ge2\) 时重复第二步的线性提升。若 \(a_1\) 偶，(7) 与本原性矛盾。若 \(a_1\) 奇，基点模 \(D\) 只落在 \(O(1)\) 个曲面类，每类在模 \(Q'\) 有 \((Q'/D)^2\le4\) 个基点，提升因子 \(D^2\le m_0\)。\(k=1\) 直接计数。这就证明 (11)，也证明了 \(|K_r(w;n)|\ll1\)。

对模 \(q\) 的非零频率向量 \(a\)，令 \(g=\gcd(q,a_1,a_2,a_3)\)。投影至 \(\Omega_{q/g}(w)\) 的每个纤维有 \(g^2\) 点，由 (11) 得完整和为 \(O(qg)\)。零频率和为 \(|\Omega_q(w)|\le q^2\)。

令 \(\mathcal F_n(z)=n^{-1}|\sum_{k=0}^{n-1}e^{2\pi ikz}|^2\)。用 \(1\le n\le S\) 的二次幂所对应的 \(\mathcal F_n(x/q)\) 之和乘绝对常数，可以处处上界 \(D_S(x)\)。取 \(n\) 与 \(\min(S,(4\|x/q\|)^{-1})\) 相当且不超过该数时有 \(\mathcal F_n(x/q)\gg n\)，有界部分用 \(n=1\)，在零点取不大于 \(S\) 的最大二次幂即可。这个非负上界的傅里叶系数为 \(O(\log(2r))\)，支撑在 \(|a|\le S\)。三个坐标相乘后使用 (11) 及其非本原版本。因 \(S<q/2\)，零向量单列，其余满足
\[
 \sum_{0<\|a\|_\infty\le S}\gcd(q,a_1,a_2,a_3)
 \ll\sum_{\substack{g\le S\\g\ {\rm a\ power\ of}\ 2}}g(S/g)^3\ll S^3 .
\]
某些坐标等于零的向量也在此计数内。吸收对数便得 (10)。

**第四步 · 扣回零平移。** 用 \(\sum Z_\eta^2\le(\max Z_\eta)\sum Z_\eta\) 将 (9)、(10) 代入 (8)。补入的 \(b=0\) 在每个 \(\gamma\) 上给出 \(\sum_{m\in B,\ m_1\ {\rm odd}}|K(m+\gamma)|^2\ll R^3\)。按 \(\widehat f(\gamma)\) 汇总并取模，即得 (2)。盒边缘、空窗口、零坐标以及所有模近径向频率对在各恒等式中均已保留。

## 3. 指数账本

设 \(d\asymp r^\beta\)，\(0\le\beta\le1/2\)，实际取符合定理的整数 \(U\)。此时 \(q\asymp r^{1-\beta},\ S\asymp r^{5/8-\beta}\)。下表列的是 (2) 括号内各项的 \(r\) 指数。

| 来源 | \(\beta\le3/8\) | \(3/8\le\beta\le1/2\) |
|---|---:|---:|
| 零平移 \(R^3\) | \(15/8\) | \(15/8\) |
| 由 \(q^2\) 产生 | \(21/8-2\beta\) | \(15/8\) |
| 由 \(qS^3\) 产生 | \(7/2-4\beta\) | \(11/4-2\beta\) |

在 \(\beta=37/100\) 处三项依次为 \(15/8,\ 377/200,\ 101/50\)。在 \(\beta=3/8\) 处最大值是 \(2\)，较预算有 \(1/50\) 余量。独立终审接受的旧公共赋值尾界在 \(\beta=3/8\) 给出的指数为 \(21/8\)，本带符号估计对此尾和的指数改善 \(5/8\)。两者取绝对值的位置不同。向上取整仅改变绝对常数。有限小 \(j\) 的消费由统一大常数吸收。

## 4. 精确消费、剩余缺口及全局收益

每个特殊向量 \((2,1,2),(2,1,1),(3,3,1)\) 的每个坐标条件是 \(t_i\equiv2^{k_i}\bmod 2^{k_i+1}\)。对充分大的 \(j\)，三者均位于指定的 \(s=3,\ v=2,3\) 普通层且低于原截止。每个向量定义全群上一个子群陪集。陪集指标的归一化傅里叶系数只支撑在湮灭子，每个非零系数的模等于该陪集密度，故其 \(\mathcal A\) 范数等于 1。三者的并有 \(\mathcal A\le3\)。第一坐标的约化与这些低位条件相容。

取 \(U_0=\lceil62j/125\rceil\)。区间 (4) 上的原始临界和**精确等于** \(C_{f_{\rm crit}}(U_*)-C_{f_{\rm crit}}(U_0)\)。首项用 (3)，末项可用已审计的 A-R2-2。这证明了 (4)，也允许把 A 窗临界分支的未付上端直接改为 \(U_*\)。这个结论是单导子内跨模式的估计，允许所有原盒位置；对任意物理截取子集使用 (2) 时须计入该子集指示函数的实际 \(\mathcal A\) 范数。

令 \(\Xi(b,t)=2r^{-3}\rho_L(b)W_B(8b,t)\mathcal H_r(8b,t)\)。定义 \(\mathcal R_{2}\) 和 \(\mathcal R_{3,\mathrm{small}}\) 分别为 \(v=2,3,\ s=2\) 和 \(s=3\) 的普通模式中、\(3\le u(b)\le6\) 的 \(\Xi\) 和。定义 \(\mathcal R_{3,\mathrm{crit}}^{<U_*}\) 为上述三个特殊向量中、\(7\le u(b)<U_*\) 的 \(\Xi\) 和。取 \(\alpha_2=171/400,\alpha_3=41/100\)。沿用 B49 的合法区域并集，令 \(\mathcal R_{\rm B}\) 为 \(4\le v\le j-2,\ v<\alpha_sj,\ s=2,3\) 中扣除该并集后的原带符号和。A 窗低层同样遵循原 \(v\le j-2,\ v<\alpha_sj\) 截止。

在 D3-LV2 路线，扣除既有已付项及 (4) 后，余下的一条充分不等式为
\[
 \operatorname{Re}\big(\mathcal R_2+\mathcal R_{3,\mathrm{small}}
       +\mathcal R_{3,\mathrm{crit}}^{<U_*}+\mathcal R_{\rm B}\big)
 \ll_\varepsilon r^{101/50+\varepsilon}.
 \tag{12}
\]
**(12) 为 hypothesis。** 本次消费没有对 B49 的物理截取集合拆分平移尾部。式 (2) 中的 \(R^3=r^{15/8}\) 已覆盖临时补入的零平移。D3 色散外因子在冻结尺度为 \(O(1)\)。

直接 SFR 路线的唯一全局缺口仍为题定的 SFR-high-R2，即 \(r\mid Q,\ r>r_1,\ w\) 奇时 \(|T_r(w)|/r\ll_\varepsilon H^{2/75+\varepsilon}\)。低导子部分沿用 Revision 10 的已证界。若 (12) 成立，则由既有返回链获得 SFR-high-R2、\(R_F(t;H)\ll_\varepsilon H^{9/25+\varepsilon}\)，并在 \(A\subset[1,M]\cap\mathbb Z,\ |A|=N,\ M\asymp N^2\) 上得到
\[
 E_{4,X^3}(A)\ll_\varepsilon M^\varepsilon N^{599/100},
 \qquad \delta_{\rm net}=(1-2\cdot9/25)/28=1/100 .
\]
本检查点的无条件结果为 (2)–(4)，实际全局收益为 **0**。本轮仅作纸笔推导，无计算实验。状态为 **AWAITING_INDEPENDENT_AUDIT**。

所用项目输入来自 [Revision 10 交接书](https://docs.google.com/document/d/18whTvmtLJGONtG-twOSL9l-hYvBb1c81/edit)、[独立终审报告](https://docs.google.com/document/d/1W5jwdjs_YRHaeGR3fa3LeJVx7uREp7UP/edit)、[窗口 A 的 §7](https://docs.google.com/document/d/1UDExmFcpHL1QJLS64u4SxLBtPzIPIsq3/edit)及[窗口 B 的 §9](https://docs.google.com/document/d/1PeqMhXccb5IpYyxpCQpur71b451TlUJX/edit)。
