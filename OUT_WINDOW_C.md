Window C — Round 3  
ISO timestamp: 2026-12-01T16:50:17+08:00  
Status: candidate / waiting for independent audit. No unconditional solution of FRONTIER.

1\. 任务边界  
直接从 Drive 读取 DISPATCH\_HUB Round 3（16:44 CST）、BOOTSTRAP\_L0.md、DEAD\_ENDS.md（含 21–25）、SESSION\_SYNC\_20261201.md（Round 2 promotions），并核对 Window A Round 2 输出中的 DSJC 定义及高分母轻纤维余项。选择 Window C 的两项：不连续保序子序列划分及跨素数 Jacobi 联合抵消。第二项选择 Jacobi 分支，不启动 Track B；未读取 SUBPROBLEM\_FROZEN.md。未检索两个自有 GitHub 仓库，也不将内部成果作为外部进展。没有重做 W₂ 普通加性大筛、逐项绝对值 Gauss 预算、固定 q 双线性 Jacobi 核、低弦长多样性或连续单调段路线。  
外部正文精读三篇：Suk–Zeng (2024), Liu (2025/2026), Fouvry–Shparlinski–Xi (2025)。本轮数学新候选为真实立方秩差的保序划分障碍，以及跨四素数乘积的平方自由核高偏置剥离。二者均有完整独立推导；未宣称全局突破。

2\. 固定序号跨度：新的不连续保序划分反例  
设 A={a₁\<…\<a\_N}⊂\[1,M\]∩Z，M≈N²，w\_h(t)=\#{i:a\_{i+h}³−a\_i³=t}。L=max\_{1≤h\<N}\|\|w\_h\*w\_h\|\|₂²。已审计 WinC\_LuckyPairs\_RankGap：  
E₄≪M^ε\[N⁴ L^{3/4}+N^{9/2} L^{1/2}+N^{17/3}\].  
L≪M^εN^{8/3−η} 即可得到 δ=min(3η/4,1/6+η/2,1/3)\>0。  
本轮不再假设固定 h 对应少量固定物理弦长，亦不重提连续单调段反例。

2.1 外部文献的精确结构  
Andrew Suk, Ji Zeng, A positive fraction Erdős–Szekeres theorem and its applications, Discrete & Computational Geometry 71 (2024), 308–325；公开 v3 正文 https\://arxiv.org/pdf/2112.01750。  
核验 Theorems 1.1–1.2 及 §3 Theorem 3.1、Lemmas 3.4–3.6、证明的迭代变量 l\_i,t\_i。Theorem 1.1 为任意互异实数序列提供深度 k、每块至少 Ω(n/k²) 的 block-monotone 子序列；任取每块一点所得序列单调。Theorem 1.2 可将序列除去至多 (k−1)² 点后划为 O(k² log k) 个深度≥k 的 block-monotone 子序列。内部 Lemma 3.6 每次推进 pattern 参数，提取 O(k log k) 块单调部分并暂留 O(k²) 点；证明中至多 O(k) 次迭代，随后整理剩余点。关键是保证不同块值域的相对次序，不保证块内单调，更不保证二阶离散差分符号。  
本轮实际获取 PDF 文本，核验首页截图；第2页截图尝试 cache miss，仍以正文文本核对 Theorem 1.2 及证明。  
门1：block-monotone 不等于 convex。即使只有1个块单调序列，等差数列也满足条件，而 E(\[1,n\])=(2n³+n)/3，超过 n^{8/3}。因此不能由 block-monotone 定理直接给能量幂次节省。  
若另有严格凸子集的局部能量界 E(C)≪\|C\|^β，分成 K 个不相交子集 C\_j（每个元素原重数 M^{o(1)}）后 Minkowski/Hölder 给  
E(w\_h)≪M^ε(Σ\_j \|C\_j\|^{β/4})⁴≤M^ε K^{4−β} N^β。  
门1条件 K≤N^{(8/3−β)/(4−β)−ξ}。取经典 β=5/2，阈值1/9；即使给予更强 β=32/13 的理想凸集输入，阈值也仅2/15。这里 β=32/13 只作理想指数比较，不把凸性假设变成结论。

2.2 新独立反例：任意不连续、保持原索引次序的单调子序列划分，最坏仍需 Ω(N^{1/2}) 个  
对任意整数 k≥3，取 N=k²，M=16N²，B=8N²。令 a₁=B，a\_{i+1}=a\_i+g\_i，其中  
g\_i=k−((i−1) mod k)，1≤i\<N。  
即长度 k,k−1,…,1 周期重复，最后一个周期截断。显然 A 严格递增，a\_N≤B+Nk≤M，M≈N²。取 h=1，写 c\_i=a\_{i+1}³−a\_i³。  
固定长度 g：c\_i=f\_g(a\_i)，f\_g(x)=3gx²+3g²x+g³ 严格递增。  
不同长度的全局排序：所有端点位于 \[B,B+Nk\]，积分或展开给  
3g B²≤f\_g(a\_i)≤3g(B+Nk)²。  
由于 Nk/B=1/(8k)，对 1≤g\<k 有  
g\[(1+1/(8k))²−1\]≤1/4+1/(64k)\<1，  
所以所有长度 g 的 c 严格小于所有长度 g+1 的 c。故任何两不同 c\_i 的排序，第一关键字是 g\_i，第二关键字是 i；全体互异。  
每一周期内 g\_i 严格递减，c\_i 也严格递减，所以任何严格递增保序子序列每周期最多取1个，长度≤k。严格递减保序子序列中的 g\_i 必须严格递减，因为相同 g 的 c 随 i 增大；长度≤k。于是 LIS=LDS=k（至少一个完整下降周期；每周期选择第一个长度 k 可形成 k 个上升点）。  
因此任何由严格递增或严格递减保序子序列组成的覆盖或划分，至少需要 ceil((N−1)/k)=k 个部分。若允许每个严格离散凸序列先递减后递增，由相邻差值严格递增及 c\_i 互异，其长度至多2k，仍需 Ω(k) 部分。  
这是真实正整数三次端点的反例，不是任意实数序列冒充立方像。它强化 DEAD\_ENDS \#23：即使不要求连续段，只要方法保留原索引次序并依赖单调/离散凸分解的少部分 Minkowski 拼接，也不能保证 K\<N^{1/9} 或 N^{2/15}。取 K≈N^{1/2} 代入 β=5/2 得指数13/4，代入 β=32/13 得42/13，均高于8/3，甚至超过平凡3；只能回退平凡界。  
严格限制：不否定按 c 值重新排序后分成少量凸集，不否定利用混合能量直接跨组耦合，不否定 L 本身。本反例所测 E(w₁) 实际低至近 N²（见 stdout），恰说明不能把分解困难误当高能量反例。没有证明一般秩差能量的幂次节省。  
对上述排序可作更一般陈述：若 g\_i≤k，Σg\_i≤Nk，B=8N² 且 k≤√N，长度全局分层仍成立；但本轮只需要明确 k² 周期构造，不扩大声称。

3\. DSJC：精确符号目标及外部新多线性工具  
从 Window A Round 2 读取：F(u)=u³+κu，U⊂\[1,O\_P(M)\]，N=\|U\|；固定 x₁,x₂,x₃,y∈U，d=F(x₁)+F(x₂)+F(x₃)−F(y)，q∈U+U，q\|d，D=(4d/q−q²−4κ)/3。要求 D\>0 整数，D≡q²(mod4)，D≤min(q−2min U,2max U−q)²，并排除已知/恢复端点重合；真实根 u,v=(q±√D)/2 还需在 U。定义 w(D) 为保留过滤的候选五元组数，W=Σ\_Dw(D)≪M^εN⁴，D≤C\_PM²。窗口 A 的现有重纤维/小约分分母剥离后 R\_high,light 仍开放。原 DSJC 为池 ℒ={p∈\[N,2N\]:p prime,p\>3} 上 K(K−1) 归一化的 Σ\_{p≠p'}Σ\_D w(D)χ\_p(D)χ\_{p'}(D)，或删除 (3q,pp')\>1 的异常版本。后者误差 O\_P(W/K)；此处不重复该证明。目标 DSJC≪M^εN^{4−η}，借已审计平方筛得到 E₃≪M^ε(N³+N^{4−η})，进而 E₄≤N²E₃。

3.1 Fouvry–Shparlinski–Xi (2025)  
Étienne Fouvry, Igor E. Shparlinski, Ping Xi, Estimates for trilinear and quadrilinear character sums, Rev. Mat. Iberoam. 41(5), 1925–1956, DOI 10.4171/RMI/1530.  
正文 https\://ems.press/content/serial-article-files/51075；实际核验 Theorems 2.5,2.7，Remark 2.6，§5.1/5.3 和 §6.1；第1930页截图确认公式。  
多线性核为 T=Σ\_{k≤K₀,m≤M₀,n≤N₀} α\_m β\_{k,n} χ(ak+bmn)，及 Q=Σ α\_{ℓ,m}β\_{k,n}χ(akℓ+bmn)，各变量完整短区间、权重可任意但需分成给定的两个变量组，模数是单个素数 p。Theorem 2.7 令 L₂=\|a\|K₀L₀+\|b\|M₀N₀，对 r≥2 且 K₀,N₀\>4p^{1/r}，  
\|Q\|≤\|\|α\|\|∞\|\|β\|\|₂ L₀M₀(K₀N₀)^{1/2} p^{o(1)} Δ₃，  
其中 Δ₃=(K₀L₀M₀N₀)^{-3/(4r)}(M₀/K₀+1)^{1/(2r)}(1+L₂²/p^{1+1/r})^{1/(2r)} L₂^{1/(2r)}p^{1/(4r)+1/(2r²)}  
\+(K₀N₀)^{-1/2}p^{1/(2r)}+(M₀N₀)^{-1/2}p^{1/(2r)}+(L₀M₀)^{-1/2}+p^{-1/2}。  
其证明先对一组权重 Cauchy–Schwarz，另一组保留联合权重；对完成后的核做短平移放大、相关多项式的 Weil 界及有界高度的乘积计数。不是只对单项 Weil 估计。  
门1理想示例：K₀=L₀=M₀=N₀=x≈p^{1/4}, a=b=1,r=8，L₂≈p^{1/2}；第一项指数 −3/(4r)+1/(4r)+1/(4r)+1/(2r²)=−3/128，次项 −1/4+1/16=−3/16，余项≤p^{-1/4}。故在满短盒且权重≤1 时有 p^{-3/128} 的相对节省。若能把全部真实 DSJC 质量 N⁴ 无损分为这种模型，p≈N 下理想指数为4−3/128。允许的所有额外损失必须 \<3/128。  
实际卡点：q\|d、D 区间、互异和成员资格使联合权重不能表示成 α\_{ℓ,m}β\_{k,n}；χ\_{p'}(D) 作为第二素数的权重通常再次耦合全部变量，不能用单 p 定理后把它当成独立系数。即使 p≈N，完整四变量 x=p^{1/4} 的总容量仅 N，想覆盖 N⁴ 权重需要可控分解/批次，且不能把稀疏任意大整数高度当成短区间。用 p p' 代替 p 不满足原定理。没有合法桥梁，故条件理想指数过门1但实际 Gate 3 未通过。此文不能宣称已解决 signed R\_high,light。

4\. 新候选：平方自由核的四重素数放大（全 q 耦合，不需固定 q）  
4.1 外部工具与核查  
Zihao Liu, Explicit quadratic large sieve inequality, arXiv:2505.09637v2 (2026-01-27，首稿2025-05-05), https\://arxiv.org/pdf/2505.09637 。  
核验 §1.2 Theorem 1、Corollary 1、§4.3 Lemmas 6–7 递归部分及页2、3截图。Lemma 7 利用递减 N\_i 尺度迭代，终端用平凡估计；新结果主要明确 ε 常数，不改变 Heath-Brown 平方自由二次大筛的幂指数。原定理的非平方自由情形包含“乘积为平方”的附加权重，不能将原判别式直接当平方自由。本文只调用其平方自由奇整数矩形算子界（Theorem 1）：  
Σ\_{s∼X, s odd squarefree}\|Σ\_{m∼Y,m odd squarefree} a\_m (m/s)\|²≪\_ε (XY)^ε (X+Y)Σ\|a\_m\|²。  
第17页截图获取失败，正文文本已核对该递归；定理页截图成功。本轮不是普通 W₂ 加性大筛的重复：使用四个不同素数的乘积作为列，先在核 s 方向获得独立于真实 w 的高偏置支持稀疏性，随后把实际候选权重放回。

4.2 定理候选 WinC\_R3\_QuarticPrimeKernelStrip  
固定 σ∈(0,1/4)。对正平方自由 s≤C\_P N⁴ 定义 S(s)=Σ\_{p∈ℒ}(s/p)，E\_σ={s: \|S(s)\|≥K N^{-σ}}。则  
\|E\_σ\|≪\_{P,ε,σ} N^{8σ+ε}.    (R3.1)  
证明：令 B(s)=Σ\_{p₁,…,p₄∈ℒ all distinct} ∏\_{i=1}⁴(s/p\_i)。由 S(s)^4 的有序展开，重复素数项数 O(K³) 且每项绝对值≤1，故 \|S(s)^4−B(s)\|≤6K³（并集计数6对）。在 E\_σ 上 S(s)^4≥K⁴N^{-4σ}，由于 K≈N/log N，σ\<1/4，充分大 N 有6K³≤S(s)^4/2。故 \|B(s)\|≥(K⁴/2)N^{-4σ}。  
写 m=p₁p₂p₃p₄，则 B(s)=Σ\_m a\_m(s/m)，a\_m=4\! 若 m 为4个不同池素数的乘积，否则0。m 奇平方自由，N⁴≤m≤16N⁴，Σ\|a\_m\|²=(4\!)² binom(K,4)≤24K⁴。将 m 按 mod4 分两组，s 若为奇数亦按 mod4 分组。二次互反律把 (s/m) 变成 (m/s) 乘固定符号；s=2s₀ 为偶平方自由时把 (2/m) 吸收到 a\_m，s₀ 奇平方自由，仍有相同二范数。s₀=1 允许单独处理，其贡献 O(K⁸)≤O(N^{4+ε}K⁴)。按二进区间划分 s,m，有限常数级 m 层、O(log N) 个 s 层。调用定理得到  
Σ\_{s≤C\_PN⁴,s squarefree}\|B(s)\|²≪\_{P,ε}N^{4+ε}K⁴。  
在 E\_σ 上每项≥(K⁸/4)N^{-8σ}，于是  
\|E\_σ\|≪N^{4+8σ+ε}/K⁴≪N^{8σ+ε}  
（调整 ε 吸收 log 因子）。证毕。此结论不需要 w 的二范数，不需要 q 固定，允许 s=1；不依赖 GRH。  
更一般固定 r 个不同池素数的同一方法在 σ\<1/r 时给 \|E\_σ\|≪N^{max(4,r)−r+2rσ+ε}；r=4 是高度 N⁴ 下这类账本的自然选择。这里 r 是放大阶，不是冻结弦计数。该一般式是同样证明，非外部作者的原话。

4.3 恢复真实判别式权重与门1  
对 D=s t²，令 W\_s=Σ\_{t≥1} w(s t²)。因 D≤C\_PN⁴，池内整除 t 的不同素数 O\_P(1)。S\_D=Σ\_p χ\_p(D)=S(s)+O\_P(1)。每个 D 的有序素数对平均是  
A(D)=(S\_D²−Z\_D)/(K(K−1)), Z\_D=Σ\_pχ\_p(D)²≤K。  
若 s∉E\_σ，则 A(D)≤O(N^{-2σ}+K^{-2})，加权后≤M^ε N^{4−2σ}。  
若 s∈E\_σ，则 A(D)≤1；在 E\_σ 上反向有 A(D)≥c N^{-2σ}（充分大 N，σ\<1/4），因为 \|S\_D\|≥(K/2)N^{-σ}，且 Z\_D≤K。任意 D 有 A(D)≥−1/(K−1)。从而严格得到  
DSJC ≤ O(M^ε N^{4−2σ})+Σ\_{s∈E\_σ} W\_s,        (R3.2)  
DSJC ≥ c N^{-2σ}Σ\_{s∈E\_σ}W\_s−O(W/K).        (R3.3)  
若保留按 q 删除的条件，对每个候选五元组仅去掉 O\_P(1) 个素数（因 q≤O\_P(M)），以上上/下界附加 O(W/K) 即可；保持所有真实过滤。也可直接将 w 换成任何与 p,p' 无关的候选子集权重。注意 Window A 的 R\_high,light 是 Fourier 展开后有符号余项，不是非负 w 子集，不能直接把 (R3.2) 用在该余项上；本轮是在原 DSJC 对象上提供不同的剥离路径。

精确门1条件：σ=1/16，则异常平方自由核数≤N^{1/2+ε}，低偏置分支≤M^ε N^{31/8}，实质已严格低于 N⁴。若进一步证明异常核总重量 Σ\_{s∈E\_σ}W\_s≪M^εN^{4−δ₀}，可得 DSJC 节省 min(1/8,δ₀)。更强的充分假设为每个异常核 W\_s≪M^εN^{13/4}，则异常总质量≤M^εN^{15/4}，DSJC≤M^εN^{31/8}，E₃≤M^εN^{31/8}，E₄≤M^εN^{47/8}=N^{6−1/8}。一般单核节省 η₀\>0 时需8σ\<η₀，输出节省 min(2σ,η₀−8σ)，理论最优 σ=η₀/10（若满足 σ\<1/4）。这是一条精确消费公式，不是已证单核上界。

关键非循环性审计：s=1 一定属于 E\_σ，且 W₁=W\_square 正是平方筛待控制的量。故假定 max\_s W\_s 小不能作为无条件突破，直接证明 W₁ 小已足以解决当前六阶矩路线。即使只证明非平方异常核的重量小，也仅得到 DSJC≤W₁+低阶误差；这不会自动压低 W₁。本引理的价值仅是将所有非平方高偏置干扰压缩为至多 N^{8σ+o(1)} 个核，为一个真正依赖共同四端点的非循环权重机制提供目标。反向 R3.3 给出必要控制尺度。没有证明异常核的实际权重节省，也没有排除 DSJC 自身。不得把 \|E\_σ\| 小和 Σ\_{s∈E\_σ}W\_s 小混为一谈。此处与已排除的 W₂ 普通加性大筛不同，但仍需解决平方类集中。建议中央只审计 R3.1–R3.3 及保序反例，不提升为原题证明。

5\. 检索覆盖与未核实来源  
本轮另外检索了 2024–2026 Markoff 变系数、各向异性计数及最新凸曲线高阶能量。Cushman–Demeter–Wu arXiv:2608.12316 的 HTML/PDF（v1/v3）访问 cache miss；Stable reduction and large Nielsen orbits arXiv:2610.16407 的 HTML 也未取得。仅作未审计线索，不引用摘要为成果，不编造定理编号、公式或门1结论。Markoff 本轮未选作为实质第二分支，未加载 (11.33) 的 L1 精确系数，因此不给假定系数的点数账本。没有声称完成全部多语种文献覆盖或外部 GitHub 项目审计。三篇真正审计的原始正文见 §2.1、§3.1、§4.1。

6\. Gate 1–3 与五问准入  
Gate 1：保序凸划分需 K\<N^{1/9}（理想更强 β 时 N^{2/15}），而本轮真实端点例需要 Ω(N^{1/2})，严格否定该均匀分解输入。多线性 character 定理理想 δ=3/128，但分离权重及模数转换未证明。新四素数核放大无条件得到异常支持 N^{8σ+ε} 和低偏置 N^{4−2σ+ε}；总体仍需异常核权重。不能宣布 N^{6−δ}。  
Gate 2：以下实际 Python 运行，全部整数、Fraction，退出码0。保序反例验证严格跨长度排序、LIS/LDS、E(w1) 及 D=A³−A³ 去零支撑的总能量 E(D)、3\|D\|²−3\|D\| 和剩余。DSJC 真实候选五元组完整过滤，独立六端点计数 clean=2actual；分解 D=s t² 和 χ\_p 乘法恒等式逐项验证；σ=1/16 的异常判定用 \|S\|^16 N≥K^16 精确整数比较。有限小池的样本不能证实渐近界。对异常质量含 W₁ 和不含 W₁ 分开报告。  
Gate 3：保序反例来自实际 A，不把序号 h 换成物理 h；明确只否定保序分解，不否定任意重排。DSJC 所有候选过滤保持，平方自由压缩保留正权重和原端点来源；没有转移到有符号 Fourier 余项的伪等价。无冻结结构假设。  
五问：两个新候选的证明已完整给出，常数在 M≈N²、P 固定及明确 σ 范围统一；查了 L0、DEAD\_ENDS、SESSION\_SYNC，未全量查 THEOREMS/DEPENDENCIES，不能保证内部全量去重；明确接通原 DSJC / RankGap 的条件接口；没有获得新全局指数节省。状态 candidate，提交独立审计，不自动更新核心数据库。

7\. 本轮实际执行的 Python 3 源码（/tmp/wc3.py）  
from collections import Counter, defaultdict  
from itertools import permutations, combinations  
from math import isqrt  
from fractions import Fraction as F  
from random import Random  
from bisect import bisect\_left

def conv(a,b):  
 c=Counter()  
 for x,u in a.items():  
  for y,v in b.items(): c\[x+y\]+=u\*v  
 return c

def energy(a): return sum(v\*v for v in conv(a,a).values())  
def lis(a):  
 t=\[\]  
 for x in a:  
  j=bisect\_left(t,x)  
  if j==len(t): t.append(x)  
  else: t\[j\]=x  
 return len(t)  
def prime(p): return p\>1 and all(p%d for d in range(2,isqrt(p)+1))  
def chi(d,p):  
 r=pow(d%p,(p-1)//2,p)  
 return \-1 if r==p-1 else r

def sf(d):  
 n=d; s=1; p=2  
 while p\*p\<=n:  
  parity=0  
  while n%p==0: n//=p; parity^=1  
  if parity: s\*=p  
  p+=1  
 return s\*n  
print('rank: N LIS LDS min\_monotone\_pieces\_lower E(w1) L\_D E(D) trivial residual')  
for k in (3,4,5,6):  
 n=k\*k; M=16\*n\*n; B=8\*n\*n; a=\[B\]; gs=\[\]  
 for i in range(n-1):  
  g=k-i%k; gs.append(g); a.append(a\[-1\]+g)  
 assert a\[-1\]\<=M  
 b=\[x\*\*3 for x in a\]; w=\[y-x for x,y in zip(b,b\[1:\])\]  
 assert len(set(w))==n-1  
 assert all(w\[i\]\<w\[j\] for i in range(n-1) for j in range(n-1) if gs\[i\]\<gs\[j\])  
 u,v=lis(w),lis(\[-x for x in w\]); assert max(u,v)\<=k  
 d=Counter({x-y:1 for x in b for y in b if x\!=y}); l=len(d); ed=energy(d); tr=3\*l\*l-3\*l  
 print(n,u,v,(n-2+max(u,v))//max(u,v),energy(Counter(w)),l,ed,tr,ed-tr)  
print('DSJC: N family K W W\_square actual cleanE3 kernels exceptional\_n exceptional\_mass nonsquare\_exceptional\_mass signed\_avg')  
for n in (8,12,16):  
 for tag,a in \[('interval',list(range(1,n+1))),('random',sorted(Random(n+100).sample(range(1,n\*n+1),n)))\]:  
  aset=set(a); qs={x+y for x in a for y in a}; lo,hi=a\[0\],a\[-1\]; ps=\[p for p in range(n,2\*n+1) if p\>3 and prime(p)\]; K=len(ps); w=Counter(); actual=0  
  for x,y,z,t in permutations(a,4):  
   d=x\*\*3+y\*\*3+z\*\*3-t\*\*3  
   if d\<=0: continue  
   for q in qs:  
    if d%q: continue  
    v=4\*(d//q)-q\*q  
    if v\<=0 or v%3: continue  
    D=v//3  
    if (D-q\*q)%4 or D\>min(q-2\*lo,2\*hi-q)\*\*2 or any(D==(2\*u-q)\*\*2 for u in (x,y,z,t)): continue  
    w\[D\]+=1; h=isqrt(D)  
    if h\*h==D and (q-h)//2 in aset and (q+h)//2 in aset: actual+=1  
  groups=defaultdict(list)  
  for c in combinations(a,3): groups\[sum(x\*\*3 for x in c)\].append(set(c))  
  clean=36\*sum(u.isdisjoint(v) for g in groups.values() for u in g for v in g); assert clean==2\*actual  
  mass=Counter()  
  for D,c in w.items(): mass\[sf(D)\]+=c  
  exc={s for s in mass if abs(sum(chi(s,p) for p in ps))\*\*16\*n\>=K\*\*16}  
  off=sum(c\*(sum(chi(D,p) for p in ps)\*\*2-sum(chi(D,p)\*\*2 for p in ps)) for D,c in w.items())  
  for D in w:  
   s=sf(D); t=isqrt(D//s); assert s\*t\*t==D  
   assert all(chi(D,p)==(chi(s,p) if t%p else 0\) for p in ps)  
  print(n,tag,K,sum(w.values()),mass\[1\],actual,clean,len(mass),len(exc),sum(mass\[s\] for s in exc),sum(mass\[s\] for s in exc if s\!=1),F(off,K\*(K-1)))  
print('convex partition budget, beta=5/2:',(F(8,3)-F(5,2))/(4-F(5,2)))  
print('convex partition budget, beta=32/13:',(F(8,3)-F(32,13))/(4-F(32,13)))  
sigma=F(1,16); eta0=F(3,4)  
print('sigma',sigma,'exceptional\_kernel\_count\_exp',8\*sigma,'low\_bias\_exp',4-2\*sigma,'conditional\_high\_mass\_exp',4-eta0+8\*sigma,'conditional\_delta',min(2\*sigma,eta0-8\*sigma))

真实 stdout（实际 container 执行，exit code 0）:  
rank: N LIS LDS min\_monotone\_pieces\_lower E(w1) L\_D E(D) trivial residual  
9 3 3 3 120 72 33768 15336 18432  
16 4 4 4 435 240 434736 172080 262656  
25 5 5 5 1128 600 2918808 1078200 1840608  
36 6 6 6 2423 1260 13280220 4759020 8521200  
DSJC: N family K W W\_square actual cleanE3 kernels exceptional\_n exceptional\_mass nonsquare\_exceptional\_mass signed\_avg  
8 interval 2 42 0 0 0 6 3 24 24 12  
8 random 2 30 0 0 0 5 1 6 6 \-12  
12 interval 4 822 180 180 360 32 5 276 96 219  
12 random 4 438 12 0 0 69 8 54 42 24  
16 interval 5 3792 468 468 936 62 3 654 186 630  
16 random 5 2130 18 0 0 338 16 108 90 24/5  
convex partition budget, beta=5/2: 1/9  
convex partition budget, beta=32/13: 2/15  
sigma 1/16 exceptional\_kernel\_count\_exp 1/2 low\_bias\_exp 31/8 conditional\_high\_mass\_exp 15/4 conditional\_delta 1/8

8\. 最终结论  
建议独立审计 WinC\_R3\_OrderPreservingPartitionBarrier 与 WinC\_R3\_QuarticPrimeKernelStrip（R3.1–R3.3）。两项新结果分别否定一种保序分解输入、剥离全部低偏置平方自由核；其余真实立方端点能量与异常核权重仍开放。文献证据、未取得正文的限制和三道门如上。未自动合并核心数据库。End of Window C Round 3\.

Gen3-R1 — Window C: square-kernel obstruction and Blomer–Pascadi SL₂ transfer audit  
Snapshot ID: CMR-GEN3-R1-20261201-v2; revision 2; date 2026-12-01 (UTC+08). Proof Mode.  
Disposition: exact obstruction to the direct reverse character-to-Kloosterman/Mellin and unrestricted trace-weight transfers; new local W\_square strip; full W\_square remains OPEN. Candidate for independent audit, NOT global promotion.

1\. Snapshot and scope  
Read MANIFEST\_v2.json and DISPATCH\_HUB, BOOTSTRAP\_L0.md, DEAD\_ENDS.md, OUT\_WINDOW\_C Gen2-R3 §§3–4, and the approved theorem/dependency databases. Materialized the authoritative v3 ZIP and manifest; independently computed SHA-256 of all ten manifest entries (10/10 match). Drive THEOREMS\_Gen3\_v2.json and DEPENDENCIES\_Gen3.json also match archived THEOREMS.json and DEPENDENCIES.json byte hashes; actual counts 38, 19 nodes, 15 edges. No legacy root database or frozen-block analysis used; no Blind Window B candidate loaded. Archived raw Round 3 read; Drive log used for full DSJC definition. No edits to core databases. The dependency edge WinC\_R3\_QuarticPrimeKernelStrip → DSJC\_Signed\_Reduction is potentially misleading: do not consume it as a proved reduction to signed R\_high,light. Recommend central rename to Nonnegative\_DSJC\_ExceptionalMass or explicitly mark the signed bridge unverified.

2\. Exact W\_square obstruction (WinC\_G3R1\_SquareRowLower)  
Freeze F(u)=u³+κu, U⊂\[1,O\_P(M)\], \|U\|=N, M≈N², four distinct x₁,x₂,x₃,y∈U, d=F(x₁)+F(x₂)+F(x₃)−F(y), q∈U+U, q\|d, D=(4d/q−q²−4κ)/3. Retain D positive integral, D≡q² mod 4, D≤min(q−2min U,2max U−q)², D≠(2v−q)² for known endpoints v. w(D) counts these candidates; recovered endpoints need not belong to U. W=Σw(D)≪\_{P,ε}M^εN⁴, D≪\_P N⁴. Let L={p prime:N≤p≤2N,p\>3}, K=\|L\|≈N/log N; original DSJC is the normalized ordered distinct-prime sum Σ\_D w(D)Σ\_{p≠p′}χ\_p(D)χ\_{p′}(D)/(K(K−1)). For the q-filtered version keep the same normalization and replace χ\_p(D) by χ\_p(D)1\_{p∤3q} before aggregating each candidate.

For each square D=t², ℓ=\# {p∈L:p\|t} (or p\|3qt for filtered version), ℓ=O\_P(1) by height. Exactly A(t²)=(K−ℓ)(K−ℓ−1)/(K(K−1)), and 0≤1−A(t²)≤2ℓ/K. For any D and q, S=Σ χ\_p(D)1\_{p∤3q}, Z=Σχ\_p(D)²1\_{p∤3q}≤K, A(D)=(S²−Z)/(K(K−1))≥−1/(K−1). Nonnegative weights imply  
DSJC ≥ W₁ − O\_P(W/K), W₁=W\_square.  
Consequently W₁ ≤ DSJC+O\_{P,ε}(M^εN³) (adjust ε for logs). This sharpens R3.3 specifically at s=1, and is valid before aggregation as well as after. With σ=1/16, R3.2 gives DSJC≤W₁+Σ\_{s∈Eσ,s≠1}W\_s+O(M^εN^{31/8}). Thus if all non-square exceptional mass is small, the remaining DSJC has W₁ as its leading obstruction (up to stated errors), NOT a sign-cancellation opportunity. This is an exact necessary condition, not a lower bound W₁≫N⁴ and not a counterexample to E₃/E₄. A proof of W₁≪M^εN^{4−η} directly yields E₃≪M^ε(N³+N^{4−η}), E₄≤N²E₃; no need to control the rest of DSJC in that direction. No signed Fourier remainder claim.

3\. New true endpoint strip (WinC\_G3R1\_MatchedPairSquareStrip)  
Let W\_match denote W₁ restricted to q=x\_i+x\_j for some distinct positive-side indices i,j. Fix i,j, let k be the remaining index and h=x\_i−x\_j. Using 4(F(x\_i)+F(x\_j))=q(q²+3h²+4κ), recover the exact identity  
3q(t²−h²)=4(F(x\_k)−F(y)).  
If F(x\_k)=F(y), then t²=h², so recovered roots equal the known x\_i,x\_j, excluded by the existing filters. Otherwise fix the ordered pair (x\_k,y) (≤N² choices). Since q\|d and q=x\_i+x\_j, q divides F(x\_k)−F(y)≠0, giving O\_{P,ε}(M^ε) choices. For each q the nonzero integer C=4(F(x\_k)−F(y))/(3q) must exist; (t−h)(t+h)=C gives O\_{P,ε}(M^ε) ordered signed factor pairs. Recover (t,h) and (x\_i,x\_j) uniquely when integral. Union over the three choices of i,j and absorb divisor losses. Thus W\_match≪\_{P,ε}M^εN², uniformly for the frozen general cubic normal form; no unproved endpoint membership assumed. This removes the matched-q stratum only. No global saving claimed.

4\. External source and correct operator (Gate 1\)  
Valentin Blomer and Alexandru Pascadi, Bilinear forms with Kloosterman sums via quadratic characters, arXiv:2607.24311v1, 27 July 2026, https\://arxiv.org/pdf/2607.24311. Read actual PDF Theorem 1.1 (p.1), Remark 1.2, §§1.4–1.5 (pp.4–5), (1.3), (1.6); page 1 screenshot obtained, page 4 screenshot failed, text was available. Distinguish Pascadi's solo non-abelian amplification paper from this joint theorem. In joint theorem, c any positive modulus; intervals I,J of length at most B≤c, independent complex α\_m and β\_n, a unit, joint gcd filter (m,n,c)=1 (exception for initial intervals). Define S(m,n;c)=Σ\_{x mod c, unit} e\_c(mx+n x⁻¹). At B≈√c, Theorem 1.1 bounds the unnormalized bilinear form by \|\|α\|\|₂\|\|β\|\|₂ c^{1−1/32+o(1)}. For normalized K\_a(m,n)=S(am,n;c)/√c the operator bound is c^{1/2−1/32+o(1)}. At c=pp′≈N² this is N^{15/16+o(1)}, versus trivial N. The theorem is not a pointwise bound for quadratic characters or an arbitrary jointly weighted four-variable character sum. The trace expression in (1.6) is generated by the fourth spectral moment and its special completion/weight structure, not a reversible theorem for every discriminant.

5\. Exact obstruction to direct reverse transfer (WinC\_G3R1\_MellinSL2Barrier)  
Take c=pp′ with distinct odd pool primes and primitive real χ=χ\_pχ\_p′. For d mod c, define τ=Σ\_{a mod c}χ(a)e\_c(a). The complete Gauss sum identity (also for nonunit d by primitivity) gives  
Σ\_{a∈(Z/cZ)×} χ(a) S(ad,1;c)  
\= Σ\_{x∈units} e\_c(x⁻¹) Σ\_{a∈units} χ(a)e\_c(adx)  
\= τχ(d) Σ\_{x∈units}χ(x)e\_c(x⁻¹)  
\= τ²χ(d).  
Here τ²=χ(−1)c, so \|τ\|²=c. For unit n, S(am,n;c)=S(amn,1;c). Thus the exact normalized character expansion is  
χ(d)=Σ\_{a∈units} b\_a K\_a(d,1), b\_a=√c χ(a)/τ²,  
Σ\|b\_a\|=φ(c)/√c≈N.  
This cost is not an artefact of one arbitrary choice of coefficients: on the unit group the multiplicative Fourier transform of d↦S(d,1;c) at every character ψ equals τ(ψ)² up to the harmless inversion convention. All τ(ψ)≠0 because c is a product of distinct primes, with local Gauss sums −1 for principal and magnitude √p for nonprincipal characters; CRT introduces only unit factors. Hence the translates span with unique coefficients; the displayed coefficient ℓ¹ norm is forced for the complete multiplicative-dilation expansion. No extra loss \<1/16 is possible from the triangle-inequality application of BP to these translates: loss is N^{1+o(1)}. In the ideal hypothetical setting with exact D=mn and independent critical interval weights already supplied, it gives normalized operator budget N^{31/16+o(1)} rather than N^{15/16}. On the original N⁴ mass scale, the hypothetical 4−1/16+1=79/16 exponent is worse than 4\. This does NOT assert DSJC actually has separable D=mn.

Stronger norm obstruction to any uniformly low-cost separable normalized-kernel representation, even if one seeks different coefficients/short-box decompositions. On I=J=\[1,B\], B=floor√c, use H(m,n)=χ(mn), including zero on nonunits. Then H=vvᵀ with v\_m=χ(m); \|\|H\|\|op=\|\|v\|\|₂²=\#{m≤B:(m,c)=1}=B−O(1)≈N (because p,p′≈N). If H=Σ\_j b\_j K\_{a\_j} on this box, the BP bound plus triangle inequality requires  
Σ\_j\|b\_j\| ≳ N^{1/16−o(1)}.  
More generally the same lower bound applies to a total operator transfer cost (including multiplier norms and embedding/projection norms) whenever each component has the BP normalized operator budget. This is a strict obstruction to any uniform exponent λ\<1/16 for this reverse-character operator model, independently of the explicit Mellin cost. Testing with α=β=v realizes the rank-one norm. This is a counterexample to the proposed universal operator inference, not a real cubic-set counterexample to W₁≪N^{4−η}. The actual DSJC weights are even more constrained/coupled; no proof was found mapping their joint q\|d, interval/parity/recovery filters into independent BP weights with a smaller cost. A special signed cancellation across a or a genuinely new endpoint-specific representation is not excluded.

6\. Direct trace-lift obstruction (same mechanism, not a second global result)  
Let T=\[\[1,1\],\[0,1\]\], S=\[\[0,−1\],\[1,0\]\] over Z/cZ. BP's four-word trace is P(h)=h₁h₂h₃h₄−(h₁+h₃)(h₂+h₄)+2. Its discriminant is P(h)²−4. A formal square-class match is easy where D and 1−D are units: set z=2(1+D)/(1−D); z²−4=16D/(1−D)², hence χ(z²−4)=χ(D). For h₁=h₂=h₃=1, P(h)=−h₄, so h₄=−z realizes it. This is a joint modular constraint, not the four short independent interval variables arising from the spectral moment. It can use full-modulus h₄ and has no short-box product weight guarantee; singular residues D=1 mod p or p′ cannot be silently dropped. Even a lift of each square D to a split trace gives χ=+1 on the unexceptional prime pairs; on a nonnegative weight supported on those lifted records the character sum equals its mass. This holds for actual retained square candidates (see explicit example below), not merely artificially signed weights. A general claim that the BP trace estimate gives a power saving on such pushed-forward weights is false: it would bound a constant-sign weighted sum by o(its mass). One must instead prove a saving in the weight itself, or exploit a new signed operator bridge. Thus reject the direct reverse trace/discriminant substitution and Mellin+triangle route at Gate 3; do not reject every possible endpoint-specific SL₂ argument.

7\. Exact finite verification (Gate 2\)  
Re-ran original six samples and checked each weighted (D,q) row, including q-filtered normalization, using rational arithmetic. For every square row verified exact formula and deficit ≤2ℓ/K; for all rows A≥−1/(K−1). On each square matched-q row verified 3q(t²−h²)=4(F(x\_k)−F(y)). Independently tested the Mellin identity by integer coefficient arrays in Z\[X\]/(X^c−1) for every d (including nonunits) at c=35,77,221: no floating point.  
Actual stdout, exit 0:  
DSJC N family K,W,W1,matched,actual,raw,filtered  
8 interval 2 42 0 0 0 12 12  
8 random 2 30 0 0 0 \-12 \-12  
12 interval 4 822 180 24 180 219 188  
12 random 4 438 12 0 0 24 16  
16 interval 5 3792 468 48 468 630 3093/5  
16 random 5 2130 18 0 0 24/5 \-21/5  
Mellin exact 5 7 all d 35 units 24 short-box rank1 norm 4 normalized l1 squared 576/35  
Mellin exact 7 11 all d 77 units 60 short-box rank1 norm 7 normalized l1 squared 3600/77  
Mellin exact 13 17 all d 221 units 192 short-box rank1 norm 13 normalized l1 squared 36864/221  
false positive 1617238 142 8464 92 (25, 117\)  
ledger 1/16 15/16 79/16 min universal normalized loss 1/16

Real false-positive witness with κ=0: U={7,42,57,61,77,93,100,108,117,120,124,135}, known (x₁,x₂,x₃,y)=(7,42,120,57), q=142=7+135=42+100, d=1617238, D=8464=92², recovered roots (25,117), with 25∉U. q\|d, all four known endpoints distinct, D parity correct, recovered roots distinct, in range and disjoint from known endpoints. This square record has nonnegative contribution at all prime pairs and cannot be discarded as a genuine E₃ collision. It is a concrete filter-surviving example, not an asymptotic W₁ lower bound. Can pad U to critical size preserving this single record, but that does not give a power-order obstruction.

Minimal exact reproducible code for the Mellin identity:  
from math import gcd, isqrt  
def chi(d,p):  
    r=pow(d%p,(p-1)//2,p)  
    return \-1 if r==p-1 else r  
for p,r in \[(5,7),(7,11),(13,17)\]:  
    c=p\*r; units=\[a for a in range(c) if gcd(a,c)==1\]  
    ch=lambda a:chi(a,p)\*chi(a,r)  
    inv={x:pow(x,-1,c) for x in units}  
    tau2=\[0\]\*c  
    for a in units:  
        for x in units: tau2\[(a+x)%c\]+=ch(a)\*ch(x)  
    for d in range(c):  
        lhs=\[0\]\*c  
        for a in units:  
            for x in units: lhs\[(a\*d\*x+inv\[x\])%c\]+=ch(a)  
        assert lhs==\[ch(d)\*v for v in tau2\]  
    print(c,len(units),sum(gcd(m,c)==1 for m in range(1,isqrt(c)+1)))  
DSJC reproduction: use original R3 §7 enumeration, retain Counter\[(D,q)\] instead of Counter\[D\], compute χ\_p(D) or zero if q-filter and p\|3q, then A=(sum χ²\_as\_sum − sum of squares)/(K(K−1)), where χ²\_as\_sum means (Σχ)². On squares compute ℓ=\# zero entries; assert A=(K−ℓ)(K−ℓ−1)/(K(K−1)), 1−A≤2ℓ/K. Count matched if q in {x+y,x+z,y+z} for x,y,z positive endpoints; test factor identity. Samples use exactly Random(N+100).sample(range(1,N\*N+1),N) and intervals \[1,N\]. Full script executed locally, not a claim of Lean formalization.

8\. Operator-specific exponent ledger and admission  
Operator \| baseline \| actual bound/obstruction \| local/global  
Original nonnegative square row \| W₁≤M^εN⁴ \| DSJC≥W₁−O(M^εN³) \| exact necessity; 0 global gain  
Matched positive-side q \| crude N⁴ \| M^εN² \| local gain 2 vs crude global mass baseline only; no global gain  
BP normalized operator, c≈N² \| N \| N^{15/16+o(1)} \| ideal saving 1/16  
Direct Mellin expansion \| extra loss budget \<1/16 \| forced ℓ¹ cost N^{1+o(1)} \| fails Gate 1/3  
Uniform normalized reverse transfer \| extra loss budget \<1/16 \| necessary λ≥1/16 by rank-one test \| fails strict margin Gate 3  
Full W₁ \| N⁴ \| no improved uniform exponent proved \| OPEN  
Full E₄ \| N⁶ \| no new exponent \| target\_exponent\_gain=0.  
If a future bridge has operator transfer loss λ, and all normalizations and endpoint weights are accounted for, ideal net δ=1/16−λ. For the bootstrap first-signal target δ≥0.01, it would require λ≤21/400=0.0525, not merely λ\<1/16. No such bridge is certified.

Candidate records for central independent audit:  
id=WinC\_G3R1\_SquareRowLower; claim\_type=unconditional; evidence\_status=full\_proof\_available; status=candidate; local\_exponent\_gain=0; target\_exponent\_gain=0; dependencies=WinC\_R3\_QuarticPrimeKernelStrip (definitions only).  
id=WinC\_G3R1\_MatchedPairSquareStrip; claim\_type=unconditional; evidence\_status=full\_proof\_available; status=candidate; local\_exponent\_gain=2 relative to crude N⁴ budget on that strip only; target\_exponent\_gain=0.  
id=WinC\_G3R1\_MellinSL2Barrier; claim\_type=obstruction; evidence\_status=full\_proof\_available; status=candidate; local\_exponent\_gain=0; target\_exponent\_gain=0; external premise=BP Thm 1.1; exact algebra and rank-one argument above.  
Five questions: complete proofs for these precisely scoped statements; uniform constants for fixed P and critical M≈N²; dedup checked against allowed snapshot (not all historical raw proofs); explicit original DSJC interface and independent BP norm ledger; global exponent gain zero. Gate 2 exact checks completed; Gate 3 passes the square-row and matched-q statements, fails for the direct universal reverse operator/trace transfer. No blanket impossibility theorem for all SL₂ reductions. Window B adversarial check pending a frozen candidate; isolation preserved. No Lean claim, no database mutation.  
END Gen3-R1 — Window C.

Gen3-R2 — Window C 独立逐行审计与 H2 对抗性检验  
Snapshot: CMR-GEN3-R2-20261201 \| revision 3 \| 2026-12-01 \| Proof Mode  
判决：B1、B2、二维 GAP 指数、A3 局部引理的数学证明通过本窗口审计；H2 全局提取未证；一个更强中间假设被真实整数端点族反驳。新增 B2 计数细化和 H2 定量不相容性。target\_exponent\_gain=0。提交中央维护端，不自动改变数据库状态。

0\. 快照锁定及隔离  
实际读取 MANIFEST\_Gen3\_R2.json、DISPATCH\_HUB Gen3-R2、AUDIT\_GEN3\_R1\_20261201.md、BOOTSTRAP\_L0、权威 ZIP 中 FRONTIER/DEAD\_ENDS、THEOREMS\_Gen3\_R2.json、DEPENDENCIES\_Gen3\_R2.json、OUT\_WINDOW\_A/B 的 Gen3-R1 原始证明。云盘读工具返回了同一输出文档的旧段落，数学审计只使用获准的 Gen3-R1 部分，不使用旧冻结块历史。实际下载 ZIP、清单、两份 JSON，并用 hashlib.sha256 校验 manifest 的10个归档成员：AGENTS、BOOTSTRAP\_L0、TARGET、FRONTIER、DEAD\_ENDS、THEOREMS、DEPENDENCIES、Discovery/HYPOTHESES、Discovery/GENERATION\_LOG、Rounds/GEN3\_R1\_RECORDS，全部 True。单独发布的两份 JSON 哈希与归档对应成员一致，实际计数44条、25节点/20边。未读取旧根目录数据库，未重做 BP 或 Track B。依赖图 H2\_ModResidueShortIntervalExtraction→B2→Unweighted\_E4P 的第一箭头仍为未证，Nonnegative\_DSJC 到 signed R\_high\_light 仍为 unverified\_bridge。原始来源：OUT\_WINDOW\_B Gen3-R1 https\://docs.google.com/document/d/1-x6zj5PiWu2IxKKPUhuzLesO\_dA5CuFqOY71ZU03YWQ/edit；OUT\_WINDOW\_A Gen3-R1 https\://docs.google.com/document/d/1\_dh6\_XTnh6u6xuceQtyykQ2Oc3vrIvYD3WJH-Dfn\_6U/edit；调度 https\://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit。仅追加本报告。

1\. B1\_CubicAPCapacity / WinB\_G3R1\_CubicAPCapacity 逐步审计  
冻结 P(X)=aX³+bX²+cX+e, a≠0 fixed; x∈\[1,M\]. AP I={v+qj:0≤j\<L}, q≠0，L正整数。  
(a) 反转公差可取 q\>0；若至多一个不同的 P 值落入 I，则至多3前像。否则两个不同 P 值之差非零且 q 整除它，故 q≪\_P M³。避免 q 无界时错误吸收 3^ω(q)。  
(b) 对 p^k∥q、ν=v\_p(a)，ℓ=max(0,ceil((k−ν)/3))。若存在4个不同的 mod p^ℓ 解类，从各取整数解 x\_i。ℓ\>0 时任意差的 p 赋值≤ℓ−1。对三次多项式 P−v 作四点 Lagrange 插值，最高项系数 a=Σ\_i (P(x\_i)−v)/∏\_{j≠i}(x\_i−x\_j)。每一有理项 p 赋值≥k−3(ℓ−1)\>ν，和的赋值也\>ν，矛盾；零项赋值∞。ℓ=0 时类数1。故最多3类。这里不需要模 p^k 有至多3个根，避免把奇异根数误当作次数界。  
(c) CRT 把全部解覆盖在≤3^ω(q) 个 mod Q₀ 剩余类中，Q₀=∏p^ℓ≥(q/gcd(q,\|a\|))^{1/3}。因为 ν fixed，gcd≤\|a\|，所以 Q₀≳\_P q^{1/3}。  
(d) \|P(x)−v\|≤qL；复根分解至少一根 α 满足 \|x−α\|≤(qL/\|a\|)^{1/3}，故真实 x 位于至多3个实区间（以 Re α 为中心）；逐区间逐类数整数，每个≤1+O\_P((qL)^{1/3}/Q₀)。得到 O\_P(3^ω(q)(1+L^{1/3}))≪\_{P,ε} M^ε L^{1/3}。常数与平移、q、L 无关。P=X³、I=\[1,L\] 给 sharp 1/3。  
(e) 任意有限 AP 覆盖逐项相加再取 inf，得到 Cap\_{1/3} 的前像界；逐 x 用 P(y)∈P(x)−S 得 Σ\_{d∈S}r(d)≪M^ε N Cap(S)。单点、非单射 P 均合法。D 的非零差支持 r(d)≪M^ε：h=x−y\|d，h≠0，固定 h 的二次方程至多2根，含正负因子≤4τ(\|d\|)。r(0)≤3N。  
(f) BSG：\|\|r\*r\|\|₂≤\|\|r\_\* \* r\_\*\|\|₂+2r(0)\|\|r\_\*\|\|₂+r(0)²；\|\|r\_\*\|\|₂²≤max r\_\*·N²。若 E4≥N^{6−δ}, 0\<δ\<1，取 τ 足够小，后两项 O(N^{2+τ/2}) 为低阶；r\_\*≤O(N^τ)1\_D，故 E(D)≫N^{6−δ−4τ}，\|D\|≥N^{2−τ} up to constants。调用标准多项式定量 BSG（没有重新证明该公认定理），可得 \|S\|≥N^{2−O(δ+τ)}，doubling≤N^{O(δ+τ)}。每个 d 选择一个实际 (x,y) 见证，以 x 分组，某 x₀ 至少 \|S\|/N 个不同 d，对应互异 y 与互异 P(y)。P(X)⊂P(x₀)−S。Plünnecke–Ruzsa 给固定 k 的 \|kP(X)\|≤\|kS\|≤N^{2+O\_k(δ+τ)}。H1 的充分性取决于常数与 η；不可宣称已经达到 δ=.01。此处只验证条件消费，不单独扩张 H1。  
(g) GAP 容量切片：沿最大坐标 Lmax 的 AP 覆盖，成本 V/Lmax^{2/3}；若 \|S\|≥N^{2−O(δ+τ)}, V≤N^{2+σ}, 则由 \|S\|≤M^εN V/Lmax^{2/3} 得 Lmax≤N^{3/2+O(δ+τ+σ+ε)}。这只对已给出的 GAP 有效，不推出一般小倍增包含于这样的 GAP。  
判决：Lemma A unconditional，容量和 BSG 的条件性归约均通过。B1 不是全局定理；AP/GAP/BSG 思路有历史重叠，不确认文献优先权。Gate2: 4个固定多项式含负首项及首项被2、3整除，4个素数2/3/5/7，k=1..4，全残余类枚举共64组，最多3个粗模类均成立。

2\. B2\_CubicCubeModularProductSieve / WinB\_G3R1\_ThirdDiffModCubeSieve 逐行审计  
设真实 X⊂\[1,M\]∩某长度 T 的整数区间，n=\|X\|，q≥1 任意，R⊃P(X) mod q，B=\|4R−4R\|。T≥1，取整只影响常数。  
(a) 嵌入循环群 G=Z/(8T+1)Z（T可取整数），定义 d维有序立方体数 C\_d。固定步长向量 h，F\_h(x)=∏\_{ω∈{0,1}^d}1\_X(x+ω·h)。逐最后步长求和得 C\_{d+1}=Σ\_h (Σ\_x F\_h(x))²≥C\_d²/\|G\|^d，C0=n。三次迭代 C3≥n^8/(8T+1)^4。将区间平移到\[0,T\]；每个步长用基点与对应单步顶点的真实差 lift，绝对值≤T。任一高阶顶点的整数候选和与实际代表差绝对值≤4T，且为群模数倍数，故等于0。无伪循环立方体。整数 C3 与群 C3 一一对应。  
(b) 至少一条 h\_i=0 的立方体，指定哪一条为零后，由基点、另两条单步顶点决定，至多 n³（原证明 T³ 正确但较松）。合计≤3n³≤3T³（长度约定若 T 是直径则 n≤T+1，常数无碍）。注意非零步长之间可相等或互反，不应额外删掉。  
(c) 对 h1h2h3≠0，真实八顶点恒等式 Δh1Δh2Δh3P(x)=6ah1h2h3；四正四负均来自 R，所以 6au mod q∈4R−4R，u=h1h2h3∈\[-T³,T³\]\\{0}。固定右端残余类，g=gcd(q,6a)，解类若存在是一个 mod q/g 的类；其中 u 数≤1+floor(2T³g/q)≪\_P 1+T³/q，完全允许合数或 q\|6a。每个非零 u 的带符号有序三因子分解数恰为4τ₃(\|u\|)，≪\_{ε}M^ε（T≤M，调整 ε）。因此允许非零步长三元组数≪\_{P,ε}M^ε B(1+T³/q)；固定三步实际可选基点≤n（原 T 正确）。  
(d) 合并原证明 C3≪T³+M^ε BT(1+T³/q)，乘 O(T⁴)，得原 Lemma B:  
n⁸≪T⁷+M^ε B(T⁸/q+T⁵).  
无遗漏 gcd 或端点 lift；原命题对任意固定三次 P，任意 q≥1、任意超集 R成立。若 n=0 平凡；q可远超M³，公式的+1保留，不能删除。B 大并不自动提供节省。

附带严格加强（同机制，不开新轮、不是独立全局路线）：  
(BC+) n⁸≪\_{P,ε} n³ T⁴+M^ε B nT⁴(T³/q+1).  
若 n\>0，比较两个非负 RHS 项得到  
n≪\_{P,ε} M^ε max{T^{4/5}, \[B T⁴(1+T³/q)\]^{1/7}}.  
可将 M^ε 写在外部并调整 ε。此处采用实际点数作基点预算和退化预算，未改变三阶差分对象、没有新增外部猜想。记录 WinC\_G3R2\_CubeBasepointRefinement，claim\_type=unconditional，full\_proof\_available；对原 B2 局部加强，target\_exponent\_gain=0。

3\. 二维 GAP 指数逐项核对  
G={v+ui+qj:0≤i\<L1,0≤j\<L2}，q\>0，\|u\|≤q，L1,L2≪N。若生成元均为0则 P(X)至多单值，另作至多3点；非零可交换、翻向。无需 proper 或互素条件。P(X)⊂G，模 q 的 R⊂v+u\[0,L1−1\]，故 4R−4R⊂u\[-4(L1−1),4(L1−1)\]，B≤8L1−7；模碰撞只缩小。G 实宽≤q(L1+L2)，复根实定位（B1步骤d，无需同余）分成≤3区间，各长度 O\_P((qN)^{1/3}+1)。选至少 n/3 个真实前像的一段再应用 B2；常数损失可吸收。T≤min(M,O\_P((qN)^{1/3}+1))。  
平衡 q≈N²: T≪N、B≪N；原三项指数7,7,6，n≤M^ε N^{7/8}。BC+ 指数 max(4/5,6/7)=6/7。  
宽模 1≤q≤N^{9/4}: T≪(qN)^{1/3}，T⁷≤N^{91/12}，BT⁸/q≤N^{89/12}，BT⁵≤N^{77/12}。原 n≤M^ε N^{91/96} 正确。BC+: T^{4/5}≤N^{13/15}，BT⁴(1+T³/q)≪N·N^{13/3}·N=N^{19/3}，n≤M^ε N^{19/21}。若 q 过大则不能直接延用这些指数。只排除符合明确物理跨度、生成元、秩和坐标长度的结构类。B1 BSG 从来没有证明这种 GAP 包含；未见已认证的等价前史，旧冻结条目 T27/R10/有限域压缩和 DEAD\_ENDS \#9 的警告仍有效。

4\. H2 四条件同时提取：定量不相容性（优先结论）  
H2 原文：对 E\_{4,P}(A)≥N^{6−δ}，存在真实 X⊂A，n≥N^.95、T≤N^1.02、q≥N^1.98、B≤N^1.02。  
原 B2 的 RHS 指数 357/50=7.14，36/5=7.20，153/25=6.12，取八次根为9/10，原消费链成立。  
由 BC+，T^4/n^5≤N^{4.08−4.75}=N^{−.67}，退化项可吸收。于是  
B ≳\_{P,ε} M^{−ε} n⁷/\[T⁴(1+T³/q)\].  
对前三个冻结条件，1+T³/q≪N^{1.08}，得到  
B ≳ M^{−ε} N^{149/100}.  
与 H2 B≤N^{102/100} 相差0.47指数。反过来把后三个条件代入 BC+，得到 n≪M^ε max(N^{102/125},N^{309/350})=M^ε N^{309/350}（约0.882857）。选 ε 足够小，必与 n≥N^.95 冲突。固定 n,T,B 的三尺度还强制 q≲M^ε N^{151/100}：由 n⁷/(M^ε BT⁴)≫N^{1.55−o(1)}，推出 T³/q≫N^{1.55−o(1)}，故 q≤N^{1.51+o(1)}，远低于1.98。这里所有 N^{o(1)} 只表示任意 ε 损失，不假装有具体显式常数。  
逻辑裁决：H2 的结论部分对充分大的 N 没有任何可实现例子。这不是 H2 整体被反驳。对固定 δ、固定 P 和严格阈值 E≥N^{6−δ}，H2 的逻辑蕴含与“充分大 N 不存在该反设”同真值（B2 证明后）。若 H2 被反驳，反例必须真实满足高整数 E4 反设，本身就是该阶段矩界的反例；若 H2 被证明，则已完成该阶段排除。不能将任意无 H2 四条件的 A 冒充高能量反例，也不能说 H2 因结论不可能而形式上错误。新结果 WinC\_G3R2\_H2Incompatibility，claim\_type=unconditional/structural obstruction，target\_exponent\_gain=0。

5\. 真实整数对抗族：严格反驳模压缩→物理局部化的加强中间假设  
构造新族（不依赖 BP、也不依赖既有单素数逆立方构造）：  
N→∞, N≡1 mod3, M=q=N², P=X³,  
A\_N={1+Ni:0≤i≤N−2} ∪ {2}.  
N≥4 时 \|A\|=N、A⊂\[1,N²\]；gcd(A−A)=1（因为1,2∈A），没有全 A 共同公差或共同非平凡同余类。核心 N−1 点仍为稀疏 AP，这是公开的结构特征，不假设核心也无共同公差。  
令 H=N Z/N²Z（\|H\|=N）。(1+Ni)³≡1+3Ni mod N²，所以 R=P(A) mod q⊂(1+H)∪{8}。四正四负和的任一项可写为 h+7j，其中 h∈H、−4≤j≤4，因此 B≤9N≤N^{1.02} 对充分大 N 成立（常数9不能在有限小 N 假称已满足硬指数）。q=N²≥N^{1.98}，X=A 或核心 n≥N^.95。取模四和，只用核心得到 (N−1)^4 个有序四元组，所有模四和落在单陪集 4+H，至多N个不同残余；Cauchy-Schwarz 精确给模八阶矩 E4^{(q)}≥(N−1)^8/N≈N⁷。另一方面任意长度 T≤N^{1.02} 的整数区间含至多 floor(T/N)+1 个核心点，再加额外点，故 \|A∩I\|≤N^.02+2≪N^.95。此物理障碍不依赖选什么模数或选什么 X；即便允许重选 q、重选子集也无法满足短跨度和大规模。  
因此严格反驳“实际立方端点＋大模数＋小八重差集＋高单模八阶矩（甚至 N⁷）＋全体差 gcd=1 ⇒ H2 的物理大子集”这一加强中间推理。它不反驳由真正整数 E4≥N^{6−δ} 出发的 H2，不声称模能量可向下转移，也不反驳 BSG 的真实整数小倍增结论。记录 WinC\_G3R2\_PrimitiveModCompressionSpanBarrier；claim\_type=obstruction，evidence\_status=full\_proof\_available，target\_exponent\_gain=0。  
补充两个 sanity families，明确不是新优先权：A=N\[1,N\]，q=N³，R={0}，任意短区间同样只含 O(N^.02+1) 点；E4整数与\[1,N\]的立方矩完全相等，模矩则N⁸。另一族 p≈N²、p≡2 mod3，A={i^{(2p−1)/3} mod p:1≤i≤N}，R=\[1,N\]，B≤8N−7，模矩≈N⁷；此单素数逆立方是历史上已有形式，不作为新障碍登记。用 BC+ 可直接约束它的任何物理短区间，绝非原整数高能量反例。没有从模压缩推出真实 \|3P(X)\|≤N^{2+o(1)}。H2 原始反例构造尝试未成功，不能把失败伪装成已解决问题。

6\. A3 / WinA\_G3R1\_TranslatedRationalArcStrip 的逐步审计  
原定义 R=N³、L={p∈\[R,2R\],p≡2 mod3}、K≈R/log R，μ(F)=K^{-1}Σ\_p p^{-1}Σ\_{a≠0}F(a/p)，T(θ)=Σ e(θP(x))；B(c;Q,U)=并集所有 q≤Q,b mod q 的 \|\|θ−c−b/q\|\|≤U/(Rq)；1≤U≤R,1≤Q\<R，c 公共平移。  
(1) 带限 F=T² 的频率高度 D≈\_P R²，可取整数 D 覆盖全部频率。η smooth、支持\[-2,2\]、在\[-1,1\]为1，K\_D=Ση(n/D)e(nt)，F=F\*K\_D。有限差分 k阶的 l¹≤C D^{1−k}，由分部求和和 trivial D 得 \|K\_D\|≤C\_k D(1+D\|\|t\|\|)^{-k}；积分 O(1)。加权 CS 给 \|F(θ)\|²≲∫\|F(t)\|²\|K\_D(θ−t)\|dt。有效，包括 P 不单射。  
(2) 不同非零 a/p 为互异既约分数，圆周间距≥1/(4R²)，每个 1/D 壳层 O\_P(1) 个点。对半宽 ℓ≥R^{-2} 的圆周弧 I，取 k=4，距离尾和≲D(1+D dist(t,I))^{-3}；若 dist(t,v)≤2ℓ，周期权 Φℓ(t−v)=Σ\_j(1+\|t−v+j\|/ℓ)^{-2}≥1/9；否则 dist(t,I)≥dist(t,v)/2 且 Dℓ≳1，得尾和≤O(DΦℓ)。ℓ≥1/2 时弧覆盖全圆，Φℓ≳1，也成立。故局部采样不等式成立。  
(3) 逐弧求和，使用 μ 的 p^{-1}≤R^{-1}，归一系数 D/(KR)≲log R。Φℓ 的积分2ℓ，故每 Fourier 系数模≤2ℓ；\|T\|⁴=Σ\_d C(d)e(dt)，C(d)≥0，Σ\_d C(d)=N⁴。b完整模 q 求和严格筛 q\|d，平移 e(dc) 不影响绝对值。qℓ=U/R，零频 C(0) 贡献 Q C(0)；d≠0 的 q 枚举不超过 τ(\|d\|)≪\_{P,ε} M^ε，因为 \|d\|≪\_P M³。正权弧重叠可以过计，绝无伪独立性。得到 μ(1\_B \|T\|⁴)≪ M^ε(U/R)(QN²+N⁴)，其中 C(0)=Σ r(d)²≪M^εN² 由 B1 的固定差除数论及 r(0)≤3N。  
(4) \|T\|≤N，乘 N⁴，μ(1\_B \|T\|⁸)≪M^ε U(QN³+N⁵)。U=N^{1/2}, Q=N^{49/20} 时 exponent max(119/20,11/2)=119/20，成立且不需高谱限制。J≤N^{1/25} 公共平移族，按正权 overcount，指数599/100=5.99。  
(5) 精确全池正交：E4^{(p)}=Σ\_Δ C8(Δ)1\_{p\|Δ}，μ(\|T\|⁸)=avg\_p(E4^{(p)}−N⁸/p)。非零 Δ 高度 O\_P(M³)=O\_P(N⁶)，每个至多 O\_P(1) 池素数，故 \|μ8−E4\|≤O\_P(N⁸/K+N⁸/R)=O\_P(N⁵ log N)。零模扣除符号不能假设正。对四阶同样 μ4≤M^ε N²。低谱 \|T\|≤N^{79/80} 给 μ8≤M^ε N^{2+4·79/80}=N^{119/20}。因此原条件覆盖推出5.99的全局界，证明成立；不证明覆盖本身。  
(6) 每 p、每 q，q\<p且可逆，arc membership 等价于 \|\|q(a/p−c)\|\|≤U/R。允许的 h=aq−bp 落入中心 pq c 的半宽 pU/R≤2U 整数窗，模 p 的 a 个数≤4U+1；若宽度跨全周期则仍由上界覆盖。对 c=0 的较窄 determinant subset \|aq−bp\|≤U，≤2U（a≠0排除h=0）。任意共同 c 的全覆盖密度 O(UQ/R)，J额外乘 J。Dirichlet 全覆盖要 UQ≥R 的这一充分预算，不能以该论证把未覆盖高谱质量当作小。此处“Dirichlet 全覆盖恢复 N^6 成本”是该策略的账本，不是证明所有可能覆盖都必须满足同一成本。A3 未覆盖尾仍 OPEN。本窗口不调整 U/Q/J、不增加弧分层、不声称反驳 A3 高谱质量覆盖。Gate2 原 FFT 保留 numerical\_sanity\_check；本轮新增精确整数检查的是完整模矩、alias、公共平移弧成员资格，不是局部谱质量的精确数值实验。A3 局部解析证明通过，conditional global 未通过。

7\. Gate 2 实际精确执行（Python 3 标准库，无 FFT/浮点）  
所有执行 exit code 0。B1 64 个 prime-power residue tests；B2 共9例（初次8例、追加一个 dense\_large\_q 非退化例）。C3 用四元组直接枚举（基点和3个单步端点），与 C3=Σ\_{h,k} (\#二阶基点)^2 独立重算；每个非退化 cube 核对差分恒等式、模 D 成员、乘积纤维、退化≤3n³、实际基点≤n。以下是实际 stdout 的 B2 和 H2 栏（不是预测）：  
B2 interval n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 12 12 25 25 1 7008 3048 1320 54 180  
B2 composite\_bad\_lead n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 13 13 72 72 72 9633 3913 1760 64 216  
B2 q1 n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 9 9 1 1 1 2241 1233 448 24 72  
B2 dilated n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 12 122 1331 1 1 7008 3048 1320 54 1800  
B2 sparse n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 11 111 64 32 2 581 581 0 0 1  
B2 large\_q n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 6 13 1000000007 4179 1 144 144 0 0 1  
B2 signed\_steps n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 9 13 35 35 1 897 777 80 8 120  
B2 inverse\_cube n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 12 138 149 89 1 564 564 0 0 1  
B2 dense\_large\_q n,T,q,B,g,C3,deg,nonzero\_step\_triples,products,max\_factor\_bound 8 8 1000000007 3551 1 1408 848 280 18 72  
H2 12 T 12 dilated\_max 1 p 149 inverse\_max 4 B 89 integer\_E4 384660 mod\_E4 17232084  
H2 24 T 25 dilated\_max 2 p 587 inverse\_max 4 B 185 integer\_E4 7018344 mod\_E4 2200365864  
H2 48 T 51 dilated\_max 2 p 2309 inverse\_max 4 B 377  
H2 96 T 105 dilated\_max 2 p 9221 inverse\_max 6 B 761  
primitive 13 q 169 T 13 B 117 max\_window 2 mod\_E4 36808237 integer\_E4 544453  
primitive 25 q 625 T 26 B 225 max\_window 3 mod\_E4 4525796665 integer\_E4 8417545  
primitive 49 q 2401 T 52 B 343 max\_window 3 mod\_E4 579084918769 integer\_E4 not\_computed  
primitive 97 q 9409 T 106 B 873 max\_window 3 mod\_E4 74499205899745 integer\_E4 not\_computed  
ledger original H2 357/50 36/5 153/25 max/8 9/10 refined H2 102/125 309/350 necessary B 149/100  
ALL EXACT CHECKS PASSED  
A3 四组 exact integer convolution \+ Fraction：N=4,K=6,Q=29,U=2，dilated/random E2=28,E4=2716,2716, maxalias=1；两公共平移 c=0,1/7 的池内弧总成员数558,554。N=6,K=19,Q=80,U=2，E2=66,E4=20258,18306, maxalias=1；弧总成员数5342,5229。全部素数逐一断言 E4mod 等于整数四和差分布的 q\|d 条目；μ8−E4 绝对值严格不超过 N⁸ maxalias/K+N⁸/R（有理数精确）。未以有限 N 验证渐近幂次；未测试整个局部谱质量或未经证明覆盖。

最小 B2/primitive 可复现代码（与上述实际运行逻辑一致；附可直接执行的关键核心，其他 A3 校验按本节公式重现）：  
from itertools import product  
from collections import Counter  
from math import gcd  
def d4(R,q):  
    D={(x-y)%q for x in R for y in R}  
    D2={(x+y)%q for x in D for y in D}  
    return {(x+y)%q for x in D2 for y in D2}  
def conv(a,b,q=None):  
    z=Counter()  
    for x,u in a.items():  
        for y,v in b.items(): z\[(x+y)%q if q else x+y\]+=u\*v  
    return z  
def E4(A,P,q=None):  
    f=Counter(P(x)%q if q else P(x) for x in A)  
    g=conv(f,f,q); h=conv(g,g,q)  
    return sum(v\*v for v in h.values())  
def check(X,P,a,q):  
    X=set(X); n=len(X); T=max(X)-min(X)+1; R={P(x)%q for x in X}; D=d4(R,q)  
    C=deg=0; H=set(); bases=Counter(); fibers=Counter()  
    for x,y,z,w in product(X,repeat=4):  
        h,k,l=y-x,z-x,w-x  
        v=(x+h+k,x+h+l,x+k+l,x+h+k+l)  
        if not all(t in X for t in v): continue  
        C+=1  
        if h\*k\*l==0: deg+=1; continue  
        assert P(v\[3\])-P(v\[0\])-P(v\[1\])-P(v\[2\])+P(y)+P(z)+P(w)-P(x)==6\*a\*h\*k\*l  
        assert (6\*a\*h\*k\*l)%q in D  
        H.add((h,k,l)); bases\[h,k,l\]+=1  
    for h,k,l in H: fibers\[h\*k\*l\]+=1  
    V={y-x for x in X for y in X}  
    alt=sum(sum(x+h in X and x+k in X and x+h+k in X for x in X)\*\*2 for h,k in product(V,repeat=2))  
    assert alt==C and C\*(8\*T+1)\*\*4\>=n\*\*8 and deg\<=3\*n\*\*3  
    assert max(bases.values(),default=0)\<=n  
    assert len(fibers)\<=len(D)\*(2\*T\*\*3\*gcd(6\*a,q)//q+1)  
    return C,deg,len(H),len(fibers)  
\# Factor bound verification additionally uses 4\*tau3(abs(u)), tau3 from prime factorization (e+1)(e+2)/2 per exponent e.  
\# Sample: check(range(1,13),lambda x:x\*\*3,1,25)=(7008,3048,1320,54).  
\# Primitive family: A=sorted({1+N\*i for i in range(N-1)}\|{2}); q=N\*N; R={x\*\*3%q for x in A}; assert len(d4(R,q))\<=9\*N; assert N\*E4(A,lambda x:x\*\*3,q)\>=(N-1)\*\*8.

8\. 三门/五问、记录与建议  
Gate1: B1 capacity exponent 1/3 correct; BSG to H1 conditional with unspecified constants. B2 original balanced 7/8 and wider91/96 correct; BC+ gives6/7 and19/21 respectively. H2 consumption original9/10 refined309/350; necessary B exponent1.49 vs1.02. A3 local5.95, J-cover conditional5.99; uncovered tail N⁶ remains. Full critical E4 no new saving.  
Gate2: B1 64 exact residue checks; B2 nine exact adversarial cases including all-degenerate and nondegenerate, q=1, large q, gcd(q,6a)=q, negative leading coefficient, signed steps, actual inverse cubes. Primitive real endpoint counterexample tested by exact integer convolutions, no FFT. A3 full modular alias and arc membership checked; local weighted strip proof analytic, previous FFT evidence not relabeled as exact. No finite-size inference.  
Gate3: B1/B2/A3 local proofs retain original integer set/positive operator, no projection substituted. H2 extraction from high integer E4 remains unverified; primitive counterexample refutes stronger modular intermediate inference only; no arbitrary small-doubling→rank2 assertion. BP paused, no new analysis of it.  
Five questions: complete proofs for local statements; constants uniform for fixed P, ε and M≈N²; dedup against snapshot only (some historic raw proofs unavailable; do not claim literature novelty); genuine dependency interface specified, no certified global H2 arrow; all target\_exponent\_gain=0. Suggest central independently audit B1/B2 and A3 local theorem, retain H2 as an explicit unproved hypothesis, reject modular-only physical localization, optionally adopt BC+ within same B2 mechanism. A3 budget 2/2, recommend according to dispatch pause if Window A's R2 has no verified global gain; this window has not read A's R2 results and does not independently decide their outcome.

Candidate records (do not auto-promote):  
WinC\_G3R2\_CubeBasepointRefinement \| claim\_type=unconditional \| evidence\_status=full\_proof\_available \| mechanism\_id=B2\_CubicCubeModularProductSieve \| local\_exponent\_gain=1/56 relative to original balanced 7/8→6/7 only \| target\_exponent\_gain=0.  
WinC\_G3R2\_H2Incompatibility \| claim\_type=unconditional \| evidence\_status=full\_proof\_available \| B≥M^{-eps}N^{149/100} when n,T,q frozen \| target\_exponent\_gain=0.  
WinC\_G3R2\_PrimitiveModCompressionSpanBarrier \| claim\_type=obstruction \| evidence\_status=full\_proof\_available \| exact real cubic endpoints, q=N², B≤9N, E4mod≈N⁷ (lower bound and O(N⁷) from max four-sum mod core plus O(N³) terms with outlier; lower bound suffices), no physical short subset \| target\_exponent\_gain=0.  
WinB\_G3R1\_CubicAPCapacity, WinB\_G3R1\_ThirdDiffModCubeSieve, WinA\_G3R1\_TranslatedRationalArcStrip: local proof audit PASS, recommend maintenance promotion only after central review of status definitions. H2 and A3 global tail OPEN. No Lean or core database change.  
END Gen3-R2 — Window C.

Gen3-R3 — Window C：Expert Oracle 归约与联合物理双投影审计  
Snapshot ID: CMR-GEN3-R3-20261201 \| revision 4 \| 2026-12-01 \| Proof Mode  
最终判决：EXPERT\_REDUCTION\_CONDITIONAL\_WITH\_SCOPE\_REPAIR / B\_PROJECTION\_PROOFS\_PASS / BOX\_H\_OPEN。无全局指数增益，不自动晋升数据库，不启动已暂停路线。

0\. 快照与证据边界  
实际下载 MANIFEST\_Gen3\_R3.json、CubicMomentResearch\_Gen3\_R3\_20261201.zip、THEOREMS\_Gen3\_R3.json、DEPENDENCIES\_Gen3\_R3.json；运行 hashlib 与 zipfile。snapshot\_id、revision 一致，ZIP SHA256=89fce4ef77b24b949fce172237ad0d9e43c1ad7e56f140598270208d47adfdbc；14/14 core\_file\_sha256 全部实际匹配；两独立 JSON 字节级与归档一致；实际解析为51条定理、31节点、26边。注意 OUT\_WINDOW\_B 的较早 R3 子报告写15/15，后一个正确写14/14；本窗口以真实清单计数14为准。  
读取 DISPATCH\_HUB Gen3-R3，BOOTSTRAP、FRONTIER、DEAD\_ENDS、权威数据库、EXPERT\_BRIEF\_GEN3\_R3、OUT\_WINDOW\_B 的 Gen3-R3 两个子报告。读取工具同时返回旧章节，但不使用旧冻结块证明。EXPERT\_LOG 在当前权威归档中仍显示 EXP-GEN3-R3-01 pending user invocation；未找到完整 Targeted Expert Output 正文，项目上下文检索也没有返回该原文。因此专家部分严格依据用户本次提供的精确陈述重建每一步，不声称原文逐字认证。R(h,k)、nu 与 B 的定义须由中央对照原专家正文确认；以下明确两种 B 口径和两种 matching 口径。Window B 的指定证明正文已完整读取。源：DISPATCH\_HUB https\://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit；EXPERT\_BRIEF https\://docs.google.com/document/d/1bcMpgJU1Op-hlVSZjco8MSvuGT70fRsmHWrpECniEXs/edit；OUT\_WINDOW\_B https\://docs.google.com/document/d/1-x6zj5PiWu2IxKKPUhuzLesO\_dA5CuFqOY71ZU03YWQ/edit。未读取盲窗口 A 的本轮输出；不启动 A3、BP、Track B。

1\. Expert 归约逐项复核（重建版）  
记 P(X)=aX³+bX²+cX+e, a≠0固定，A⊂\[1,M\]∩Z，N=\|A\|，M≈N²，B\_A=P(A)，B\_M=P(\[1,M\]∩Z)。m=\|D\|=N^{2-o(1)}，S⊂D，s=\|S\|，L=\|S−S\|。R2 已证 αλ≥N^{−δ-o(1)}、s≫αm、L≪α^{-1}λ^{-4}m，α,λ≤1。δ=.01。每个 d∈S 固定唯一实际有序见证 E(d)=(x,y)，P(x)−P(y)=d≠0；非单射 P 时也可固定见证，不需要 P 在 A 上单射。

1.1 三重交叠及正确指数账本  
R(h,k)=\#{d0∈S:d0+h,d0+k∈S}。Σ\_{h,k}R=s³、R≤s、支撑⊂(S−S)²，故以 s³/(2L²) 为阈值，低于阈值的质量≤s³/2，高层平移对至少 s²/2。注意仅凭独立 s≥N^{1.99-o(1)}、L≤N^{2.04+o(1)}，比值 s³/L²≥N^{1.89-o(1)}，并非1.92！保留耦合参数才得到  
s³/L²≫α⁵λ⁸m=(αλ)^8 α^{-3}m≥N^{2−8δ-o(1)}=N^{1.92-o(1)}。  
故专家最终指数可成立，但必须补明 R2 参数消费；如果只保留边缘指数，匹配指数变为(.89)/2=.445，低于 H 的.45。热门对数 s²≥N^{3.98-o(1)}=M^{1.99-o(1)}，对例外预算 M^1.98 有.01的余量。

1.2 退化平移及所有内部端点碰撞：正确删除次序  
若 B=B\_A，{0,h,k}⊂t+B 或 t−B 等价于存在 b0,b1,b2∈B 使 (h,k)=±(b1−b0,b2−b0)，对数≤2N³；乘 R≤s≤N²，损失≤2N⁵。非零互异 h,k 的排除损失≤3s²。更强地：三个固定见证 E(d0),E(d1),E(d2) 共六个端点，若任何两个相等，注入至六元组后至多 15N⁵（15 对坐标）。因此可先全局删除全部六端点内部复用，再做热门对提取。总损失 O(N⁵)=o(s³)，因为 s³≥N^{5.97-o(1)}。不必逐固定 (h,k) 猜测交叉复用方程的纤维界。重新令 Rclean 为删除上述事件的计数，ΣRclean≥(1-o(1))s³，Rclean≤s，支撑≤L²。于是至少 c s² 个允许对，每个 Rclean≥c s³/L²（取例如 c=1/4，在 N 充分大后适用）。这一论证保证六个端点逐条互异，包括 x 本身，不仅是不同五元组间不复用。  
范围警告：如果把 B 直接换成 B\_M，则退化对总数可达 M^{3-o(1)}，不能仍写 O(N³)。对 P=X³，所有有序互异 (i,j,l)∈\[M\]³ 映射至 (j³−i³,l³−i³)，给定非零 h 至多 O(M^ε) 个 (i,j)，继而 l 唯一，故 distinct 对数≥M^{3-o(1)}；全部属于 t+B\_M 的退化类。这只否定把 B\_A 删除预算搬到 B\_M 的推理，不断言其与低增长 S 的热门对交集一定很大。若 H 排除相对于 B\_M 的退化对，当前归约还需证明热门交集小或另行处理；未找到此证明。若 H 对 B\_A 的允许对量化，则上面删除成立，但 H 的量词仍需注明 B\_A 依赖 A，不是完全脱离 A 的同一命题。

1.3 去除坏锚点（可合法加强到完整盒像）  
固定 h≠0，若 P(x)+h=P(z)，z∈\[1,M\]，则 z−x 非零整除 h，固定差后至多两个根；故 \#x≤4τ(\|h\|)≪\_{P,ε}M^ε，\|h\|≪\_P M³。k 同理。对每个 x，至多 N 个 d0 见证（y∈A，标签单射），因此去掉 P(x)+h∈B\_M 或 P(x)+k∈B\_M 的全部锚点，每对损失 O(M^ε N)=N^{1+o(1)}≪Rclean≥N^{1.92-o(1)}。这一加强不需要把退化平移的定义也换成 B\_M。即使只要求不在 B\_A 也当然成立。  
对清理后的每个对，把 d0 按选定见证的 x 分组，行长≤N。删去不足 Rclean/(2N) 的行损失≤Rclean/2；剩下至少 Rclean/(2N) 个锚点，每个行长≥Rclean/(2N)≥N^{.92-o(1)}=M^{.46-o(1)}。清理坏锚点后的常数重新取值，不改变指数。

1.4 和式界与零因子（完整证明）  
令 U=3au+b,V=3av+b,D=9ac−3b²,C=2b³−9abc+27a²e。直接展开 27a²P(u)=U³+DU+C，故若 P(u)+P(v)=T，  
(U+V)(U²−UV+V²+D)=27a²T−2C。  
非零 RHS 时 \|RHS\|≪\_P M³，对 U+V 枚举带符号因子；固定 U+V 后剩余二次式唯一确定 UV，至多两组有序 (U,V)，恢复 u,v。零 RHS 需分开：U+V=0 ⇒ u+v=−2b/(3a)，由于 a,b固定且 u,v≥1，只有 O\_P(1) 组；或 U²−UV+V²=−D，左边正定≥(U²+V²)/2，因 D 固定，亦 O\_P(1) 组。故所有固定整数和 T 的盒内表示数均为 O\_{P,ε}(M^ε)，不允许把零 RHS 直接套 divisor bound。非零差的界同前。若变量允许负值或 P 系数随 M 改变，零因子处理需重审；本项目均无此问题。

1.5 匹配逐坐标最大度与贪心  
固定 x,h,k，设 C\_i=P(x)+h\_i（h1=h,h2=k）。每个 d0 对应唯一五元组 (y,u1,v1,u2,v2)；三条见证满足 P(u\_i)−P(v\_i)+P(y)=C\_i。固定 y 后 d0=P(x)−P(y) 唯一，d1,d2 及见证唯一；故该坐标出现次数≤1。固定 u\_i 后 P(y)−P(v\_i)=C\_i−P(u\_i)≠0（C\_i∉B\_A 或加强的 B\_M），用非零差除数界得到 M^ε 个 (y,v\_i)，每个 y 再唯一确定整五元组。固定 v\_i 后 P(y)+P(u\_i)=C\_i+P(v\_i)，用1.4 和式界；同样至多 M^ε 组。对任一整数作为五个角色中的任意角色，总次数≤O(M^ε)（5个角色）。每次贪心选一条五元组，删除与其5个整数相交的所有条，至多 O(M^ε) 条，故匹配数≥行长/O(M^ε)≥M^{.46-o(1)}。本论证仅要求每个固定 x 的匹配，不要求不同 x 的匹配也全局互斥；后者若全用 A 内端点将改变目标。1.2 已保证同一元组内所有六坐标互异。于是可用 stricter nu\_dist 定义（五元组内部五坐标互异且不含 x，各组之间坐标集两两不交）；若原 nu 只要求跨组不复用则 nu≥nu\_dist。这是无条件匹配提取，不是 H 的证明。

1.6 精确条件闭环与建议冻结量词  
对于每个实际 (h,k) 至少 M^{.46-o(1)} 个 x 满足 nu\_dist≥M^{.46-o(1)}，两个 C\_i 都不在 B\_M。若原 H 对 B=B\_A 的允许对、所有真实 A 一致成立，并且例外对数常数只依赖 P（或固定 M≈N² 比较常数），则选任意小幂损失 \<.01，M^{1.99-o(1)}≫O\_P(M^1.98)，M^{.46-o(1)}≫M^.45，得到矛盾。对 B\_M 版本，只要没有额外的巨大退化排除，亦可闭环。因此建议冻结完全盒级、充分而更强的 H\*：对所有整数 0≠h,k 且 h≠k、\|h\|,\|k\|≪\_P M³，除 O\_P(M^1.98) 个有序对外，  
\#{x∈\[1,M\]: C\_1,C\_2∉B\_M, nu\_dist\_{h,k}(x;M)≥M^.45}≪\_P M^.45.  
这个 H\* 不含 A，也不删除相对于 B\_M 的全部三点平移。H\* 的推论由上述证明，不宣称 H\* 本身成立，也不宣称与排除 full-B\_M 退化对的 H 等价。如果原 H 使用 B\_A 且允许对也相对 B\_A，原 H 的条件返回已核验；若 B\_M 且排除全部 full-box 退化对，则归约尚缺上述交集控制。请中央核对原专家定义，不做静默修订。另需注意：单一平移对的异常，或恰有常数倍 M^.45 个锚点，都不是带 O(M^1.98) 例外版本的 H 的完整反例。完整反例应违反统一隐常数及例外规模（如给出有固定正幂余量的超过 M^1.98 个坏对）。

2\. 算术化 (2) 正反向、参数化攻击  
2.1 对 d=P(x)+h\_i−P(y)=P(u)−P(v)≠0，g=u−v≠0且 g\|d。展开 d/g=3av²+3agv+ag²+2bv+bg+c，故  
Delta=12a(d/g)−3a²g²+4b²−12ac=(6av+3ag+2b)²。  
恒等式正确，允许负 a、负 g。逆向必须枚举非零带符号因子 g，检查 Delta≥0 且为完全平方，再取两个符号根 r，检查 r≡3ag+2b mod 6a、v=(r−3ag−2b)/(6a) 与 u=v+g 均为盒内整数；零平方根只计一次。这样恢复才与原弦方程等价，仍需检查跨角色匹配。仅平方性不充分：P=3X³，g=1,d=1 给 Delta=9，但 ±3 不同余于9 mod18，无整数 v。原式含具体 v 的等号本身无此漏洞；警告仅针对把等号放松为“某平方”。

2.2 显式允许平移对的非退化共同 y 参数族（新对抗实例）  
P=X³，固定 x=1，C1=−2·36³=−93312、C2=−2·9³=−1458，h=C1−x³,k=C2−x³。令 t≥8：  
y=6t², u1=t³−36, v1=t³+36, u2=2t³−9, v2=2t³+9。  
两式由 (z−c)³−(z+c)³=−6cz²−2c³ 精确得到；y³=216t⁶ 同时抵消两个二次项。所有5坐标在 t≥8 时互异且\>1。C\_i\<0，故不属于 B\_M。\|h−k\|=91854 不是任意两正整数立方差：对 g\>0\|91854 穷举并检查 12·91854/g−3g² 的平方、根的整除与 v≥1，结果空（代码）。因此对任何 B⊂正整数立方像也不可能 {0,h,k}⊂t±B。令 2t³+9≤M，有 Θ(M^{1/3}) 个整数 t；每一坐标函数严格递增，任一整数最多出现在5个参数组中，按5角色贪心保留 Ω(M^{1/3}) 真匹配。实际三规模匹配29/72/163，低于 H 阈值178/502/1413。此构造对任意固定 x 可取相应 h,k，但当 x 改变 h,k 也变，不能当作同一对上的多锚点。  
更一般中心差族 u\_i=z\_i−c\_i,v\_i=z\_i+c\_i、y³=6c\_i z\_i² 时 C\_i=−2c\_i³。固定非零 h−k 强制 2(c2³−c1³)=h−k，正整数 c\_i 至多 M^ε 组（非零差除数界；半整数中心/半径可统一乘2），因而 x³=C1−h 也至多 M^ε 个 x。该子族不能同时击穿两个 .45 指数。没有证明所有双曲面解都属中心差族。

2.3 独立多项式单参数障碍（严格但范围受限）  
固定 x,h，若 u(t),v(t),y(t)∈Q\[t\] 均非恒定且满足 P(u)−P(v)+P(y)=P(x)+h 的恒等式，设 A1=3au+b,A2=−(3av+b),A3=3ay+b，则 Σ(A\_j³+D A\_j) 是常数。若三者最高次数 d 相同，最高系数为三个非零有理数的立方和零，乘公分母与 Fermat 指数3矛盾。若只有一项最高次数，无法抵消。若恰两项最高次数 d，最高系数相反；两项合并为 (A\_i+A\_j)(A\_i²−A\_iA\_j+A\_j²+D)，第二因子次数2d（首项3c²≠0）。若 A\_i+A\_j=0 恒等，剩余第三项必须恒定，矛盾；否则次数≥2d。第三项次数≤d−1，若 d≤2 则 3(d−1)\<2d，仍无法抵消。故 d≥3。对固定次数的整系数单参数（或在全部整数参数上整值的有理多项式，首项系数分母≤d\!），若有一坐标次数 d≥3，则其取值在\[1,M\]的整数参数至多 O\_d(M^{1/d})≤O\_d(M^{1/3})：对该坐标减去 M/2 作复根分解，参数落在 d 个长度 O\_d(M^{1/d}) 的实区间。若某坐标恒定，跨组匹配最多选一条该参数族。于是任一固定次数单参数整值多项式族无法提供 M^.45 级匹配；固定有限个族亦不能。此论证使用经典 Fermat 指数3，不声称排除任意有理函数、系数分母随 M 增长且仅在部分参数上整值的族、参数维数≥2或随 M 增长的族数。这是新结构障碍，不是 H 的证明或反例。  
Gate2 有限盒穷举见§5：在 M=24,40,64 的正整数立方盒中，枚举所有非零弦、按 C=P(y)+d 聚合共同 y，排除 C∈B\_M。先筛每个 C 的 distinct y 数≥ceil(M^.45)，再找 C1\<C2 有足够共同 y，精确 bitmask backtracking 判断是否存在阈值匹配。分别测试所有五个坐标互异（且在检测锚点时排除 x）与较松的元组内部可重复但跨组不复用约定；两种均无达到阈值的常数对。在这三个有限盒、full-image 排除的版本上，搜索穷尽必要候选；允许所有非零互异平移而不额外删除退化对，故没有误删潜在 H\* 违反者。有限 M 无违反不能推出渐近 H。没有找到能在同一 (h,k) 形成 M^.45 级锚点且每点匹配 M^.45 的族，更没有超过 M^1.98 个异常对；原 H/H\* OPEN。即便未来击穿盒 H，也必须另验所有端点落在同一大小 N≈√M 的 A、固定标签见证、共享低增长 S 及 alpha/lambda 耦合；盒反例不等于原矩反例。

3\. Window B Gen3-R3 两个指定证明逐行独立审计  
3.1 WinB\_G3R3\_JointPhysicalProjectionSieve  
F⊂A² 标签 sigma(e)=P(x)−P(y)∈S\\{0} 且标签单射。令 C\_- 和 C\_+ 分别计有序不同边对同 x−y、同 x+y。第一子报告仅证明同弦长界；第二子报告进一步证明同和界，并非前一报告已断言后者错误。审计针对第二份。  
(a) 同弦长 e=(x,y), f=(z,w), h=x−y=z−w≠0,k=y−w=x−z≠0，v=sigma(e)−sigma(f)≠0。精确 v=hk\[3a(y+w+h)+2b\]。置 ell=括号，均非零；固定 v 的有序带符号三因子至多4τ3(\|v\|)；每组由 y−w=k 与 y+w=(ell−2b)/(3a)−h 恢复整数端点唯一，非法解丢弃。\|v\|≪\_P M³，逐 v 求和得到 C\_-≪M^ε\|(S−S)\\{0}\|。没有将不同符号的边混淆。  
(b) 同和 t=x+y=z+w，h=x−y,h'=z−w，k=h−h'≠0,H0=h+h'。由 P(x)−P(y)=h\[a(3t²+h²)/4+bt+c\]，再用 h³−h'³=k(3H0²+k²)/4，得到  
16v=k\[12at²+3aH0²+ak²+16bt+16c\]。  
因此 k\|16v。配方  
(6at+4b)²+(3aH0)²=3a(16v/k−ak²−16c)+16b²=R(v,k)。  
正确，a 的正负不影响左侧正定。固定非零 v，k 候选 ≤2τ(16\|v\|)；只保留 \|k\|≤2M 的真实可能因子，R\<0 无解，R=0 仅(0,0)，R\>0 时 r2(R)≤4τ(R)。\|R\|≪\_P M³（也可在真实解上用平方和高度 O(M²)）；两个平方根向量唯一恢复 t,H0，再恢复 h,h' 及四端点。整除损失取更小 ε 合并。故 C\_+ 同样上界。最终  
C\_phys=C\_-+C\_+≪\_{P,ε}M^ε \|(S−S)\\{0}\|.  
(c) 固定非零锚距 g=x−z，C\_- 的 k=g，C\_+ 的 k=2g。警告：不能仅从 2g\|16v 推出 g\|v；正确的 g\|v 来自原整数多项式的 P(x)−P(z) 和 P(w)−P(y) 两项均可被 g 整除（同和时 w−y=g）。故 R3.4 正确，依赖真实端点。按 g 分组或对子集求和的界可直接用全体 per-v 注入或额外 τ(\|v\|) 消耗。C\_-、C\_+ 都跨不同锚点，纤维交集恒等式精确（固定 x 与相同 H/J 确定 y）。R3.1–R3.4 均通过，claim\_type=unconditional，建议中央晋升 math\_audited/independently\_audited 依状态规范。

3.2 WinB\_G3R3\_SharedAnchorOverlapSeparation  
取大纤维见证图 F，L\_F≥s/2≫αm；小纤维删除至多 s/2，\|U\|≥L\_F/N。为免与专家 L=\|S−S\| 混淆，本节用 L\_F 表示边数。由筛 C\_phys≪M^ε α^{-1}λ^{-4}m≤N^{2+4δ+o(1)}，δ=.01 为51/25。对任一 H 或 J 投影，CS：L\_F²≤\|proj\|(L\_F+C\_±)，且 \|S−S\|≥\|S\|≥L\_F，故 min(\|H\_F\|,\|J\_F\|)≫M^{-ε}α³λ⁴m≥N^{2−4δ-o(1)}=49/25。每锚点有序对平均 C\_phys/\|U\|²≪M^ε α^{-3}λ^{-4}N²/m≤N^{4δ+o(1)}=1/25。  
普通共同邻居 C0=Σ\_y indeg(y)(indeg(y)−1)=Σ\_{x≠z}\|X\_x∩X\_z\|。CS 给 C0≥L\_F²/N−L\_F≫α²m²/N≥N^{3−2δ-o(1)}，由于 L\_F/N→∞，减项可忽略。同一 α,λ 比值而非边缘指数相减：  
C\_phys/C0≪M^ε α^{-3}λ^{-4} N/m≤N^{−1+4δ+o(1)}=N^{−24/25+o(1)}。  
分母非零在渐近反设下成立；小规模空图需另作平凡处理。−.96 正确；仅用 2.04−2.98=−.94 会丢 .02。JointOverlapReturn 若有 ρ\<.96 的下界便矛盾，ρ=.95 时余量.01，消费逻辑正确但下界未证。共同邻居是 y=w，与物理碰撞要求 y−w=±(x−z) 不同；矩形标签交错和恒零，不能直接算作非零二阶因子事件。此条件性归约 proof PASS，global bridge OPEN。没有新 target gain。

3.3 §4 A\_p 压力测试  
p 奇素数，N=p，a\_i=2pi+(i² mod p)+1，0≤i\<p。合法 A⊂\[1,2p²\]。若 a\_i−a\_j=a\_k−a\_l≠0，余数差的差绝对值\<2p，先得 i−j=k−l；再模 p 解 i²−j²=k²−l²，因 i−j≠0 mod p，得 i+j≡k+l；2可逆，i=k,j=l。故全有序非零物理差唯一，C\_-=0。若 a\_i+a\_j=a\_k+a\_l，两组无序不同，则重排成非零物理差碰撞，矛盾；同和的有序表示至多2（图无同点边）。所以 C\_+≤L\_F。真实三次差标签选唯一见证，非零差重数≪M^ε，故 L\_F=N^{2-o(1)}，C0≫N^{3-o(1)}，比值≤N^{-1+o(1)}。精确反驳仅从临界高度、真实三次标签、稠密见证图、普通共同邻居多推出 rho\<.96 的普遍下界。并未验证低增长 S 或高整数 E4，不能反驳完整 JointOverlapReturn 或 B2。§4 压力测试通过，且与 DEAD\_ENDS \#14 的抽象 Sidon 反例范围不同：这里 Sidon 用在真实输入 A 上，但并未声称其 cubic image 也保持 Sidon 模型。没有把 C\_phys 上界当作矛盾。

4\. Gate 1–3 及登记  
Gate1：expert 热门 R 独立预算1.89失败；耦合1.92通过；热门对 M^1.99 vs 例外M^1.98，匹配/锚点M^.46 vs M^.45，三个固定余量均.01，必须保持任意小幂损失；完整 H 仍未证。Window B 投影预算51/25、49/25、比例−24/25 全正确。显式参数族只有 M^(1/3)，不是反例。  
Gate2：实际运行 Python3 标准库，所有断言通过；四种 P（含负首项和非单射）6400对和式测试、6234个非零差正反向；16个和式零 RHS，恢复6250个根（含多个合法根）。三真实 A 的全有序标签三元组清理、各固定锚点最大度与贪心；有限盒精确 matching 阈值搜索，两种元组内部复用约定；共同 y 参数族及允许对的全正立方差检查；1040组双投影独立实验，含256个零平方和；六个 A\_p 精确 C0/Cphys。独立实验随机样本生成/筛选并非复制 Window B 未取得的原脚本，因此计数与其8388/13664不同（本轮8172/13188），并非发现其计数错误。全程无浮点或 FFT。小盒不模拟真正高 E4 反设。  
Gate3：匹配归约对真实选定见证、共同 S、N规模 A 保真；明确分离 B\_A 与 B\_M 的退化排除口径；H\* 是显式更强充分条件，不是偷偷改原 H。专家完整原文缺失，无法确认其 nu 及 B 量词的实际定义，故该条仅为重建条件归约审计；需要中央对照。Window B 两个证明与 A\_p 压力测试通过各自精确作用域。无全局 H/JointOverlapReturn 证明，无同一 A 高能量反例。  
建议候选记录（不直接修改核心表）：  
WinC\_G3R3\_OracleCoupledMatchingExtractionAudit \| claim\_type=conditional\_reduction \| evidence\_status=full\_proof\_available for reconstructed statement \| 核心为 alpha/lambda 恢复指数、六端点全局清理、固定坐标度、合法 full-image 坏锚点剥离。  
WinC\_G3R3\_OracleBoxDegeneracyScopeBarrier \| claim\_type=obstruction \| B\_A 的 O(N³) 不能直接移植至 B\_M（后者可 M^{3-o(1)}）；不是 H 反例。  
WinC\_G3R3\_CommonYPolynomialParametricBarrier \| claim\_type=unconditional/obstruction \| 低次数单参数不可能，显式 Θ(M^{1/3}) 子族；不排除有理或多参数构造。  
WinB\_G3R3\_JointPhysicalProjectionSieve \| proof audit PASS \| unconditional。  
WinB\_G3R3\_SharedAnchorOverlapSeparation \| proof audit PASS \| conditional on R2 high-energy extraction。  
五问：局部陈述完整证明、固定 P 的统一常数、与权威快照去重但无文献原创性声明、精确依赖消费及未证箭头、target\_exponent\_gain=0。正式主目标仍 OPEN。

5\. 实际 stdout（完整运行，exit code 0）  
identities nonzero\_d, recovered\_roots, zero\_sum\_factor 6234 6250 16  
extraction N,s,L,Rmass,repeat,degpairs,cleanmass,badrows,maxdegree,maxmatch 9 72 1127 373248 312768 1008 60480 0 2 1  
extraction N,s,L,Rmass,repeat,degpairs,cleanmass,badrows,maxdegree,maxmatch 11 82 547 551368 419560 1710 122430 7398 6 2  
extraction N,s,L,Rmass,repeat,degpairs,cleanmass,badrows,maxdegree,maxmatch 10 90 2161 729000 577800 1440 151200 0 1 1  
box M,t,richC,pairCandidates,maxrows,maxgreedy,qualifyingCpair,x\_tests,maxanchors,pairs\_at\_threshold 24 5 133 55 6 2 0 0 0 0  
box M,t,richC,pairCandidates,maxrows,maxgreedy,qualifyingCpair,x\_tests,maxanchors,pairs\_at\_threshold 40 6 696 29 6 3 0 0 0 0  
box M,t,richC,pairCandidates,maxrows,maxgreedy,qualifyingCpair,x\_tests,maxanchors,pairs\_at\_threshold 64 7 1243 15 7 3 0 0 0 0  
param M,rows,greedy,Hthreshold 100000 29 29 178  
param M,rows,greedy,Hthreshold 1000000 72 72 502  
param M,rows,greedy,Hthreshold 10000000 163 163 1413  
projection cases, Cminus, Cplus, zero\_norm 1040 8172 13188 256  
Ap p,M,L,Cminus,Cplus,C0,ratio 5 42 20 0 20 60 1/3  
Ap p,M,L,Cminus,Cplus,C0,ratio 7 86 42 0 42 210 1/5  
Ap p,M,L,Cminus,Cplus,C0,ratio 11 222 110 0 110 990 1/9  
Ap p,M,L,Cminus,Cplus,C0,ratio 17 546 272 0 272 4080 1/15  
Ap p,M,L,Cminus,Cplus,C0,ratio 31 1862 930 0 930 26970 1/29  
Ap p,M,L,Cminus,Cplus,C0,ratio 61 7322 3660 0 3660 215940 1/59  
ledger independent R 189/100 coupled R 48/25 match M exponent 23/50 projection ratio \-24/25  
ALL ASSERTIONS PASSED  
loose box M,t,richC,pairCandidates,qualCpair,maxanchors,pairs\_at\_threshold 24 5 138 55 0 0 0  
loose box M,t,richC,pairCandidates,qualCpair,maxanchors,pairs\_at\_threshold 40 6 702 29 0 0 0  
loose box M,t,richC,pairCandidates,qualCpair,maxanchors,pairs\_at\_threshold 64 7 1275 16 0 0 0  
param \|h-k\|, all\_positive\_cube\_difference\_reps 91854 \[\]  
EXTENDED EXACT CHECKS PASSED

6\. 可复现 Python 源码（完整核心，实际执行逻辑；运行 python window\_c\_gen3\_r3.py）  
from collections import Counter, defaultdict  
from itertools import product, combinations  
from fractions import Fraction as F  
from math import isqrt  
from random import Random

def P(c,x):  
 a,b,d,e=c; return ((a\*x+b)\*x+d)\*x+e  
def tau(n,k=2):  
 n=abs(n); assert n\>0  
 t=1; p=2  
 while p\*p\<=n:  
  e=0  
  while n%p==0: n//=p; e+=1  
  if e: t\*=e+1 if k==2 else (e+1)\*(e+2)//2  
  p+=1  
 if n\>1: t\*=k  
 return t  
def ceilpow(n,p,q):  
 lo,hi=0,n+1  
 while hi-lo\>1:  
  x=(lo+hi)//2  
  if x\*\*q\>=n\*\*p:hi=x  
  else:lo=x  
 return hi  
def witnesses(A,c,filtered=False):  
 E={}  
 for x,y in product(A,repeat=2):  
  v=P(c,x)-P(c,y)  
  if v and (not filtered or (x+2\*y)%3): E.setdefault(v,(x,y))  
 return E  
def greedy(rows):  
 used=set(); out=\[\]  
 for row in rows:  
  if not used.intersection(row):out.append(row);used.update(row)  
 return out  
polys=\[(1,0,0,0),(-2,3,1,-5),(1,-9,0,2),(1,-6,11,0)\]  
count=reverse=sz=0  
for c in polys:  
 a,b,cc,e=c; D=9\*a\*cc-3\*b\*b; C=2\*b\*\*3-9\*a\*b\*cc+27\*a\*a\*e  
 for u,v in product(range(1,41),repeat=2):  
  T=P(c,u)+P(c,v); U=3\*a\*u+b; V=3\*a\*v+b  
  assert (U+V)\*(U\*U-U\*V+V\*V+D)==27\*a\*a\*T-2\*C  
  sz+=27\*a\*a\*T==2\*C  
  d=P(c,u)-P(c,v); g=u-v  
  if not d:continue  
  assert g and d%g==0  
  r=12\*a\*(d//g)-3\*a\*a\*g\*g+4\*b\*b-12\*a\*cc  
  assert r==(6\*a\*v+3\*a\*g+2\*b)\*\*2  
  s=isqrt(r); roots=\[\]  
  for z in {s,-s}:  
   num=z-3\*a\*g-2\*b  
   if num%(6\*a)==0:  
    w=num//(6\*a)  
    if 1\<=w\<=40 and 1\<=w+g\<=40:  
     assert P(c,w+g)-P(c,w)==d  
     roots.append(w)  
  assert v in roots; count+=1; reverse+=len(roots)  
print('identities nonzero\_d, recovered\_roots, zero\_sum\_factor',count,reverse,sz,flush=True)

for A,c in \[(list(range(1,10)),polys\[0\]),(list(range(1,12)),polys\[2\]),(\[1,2,4,7,11,16,22,29,37,46\],polys\[1\])\]:  
 E=witnesses(A,c); S=list(E); B={P(c,x) for x in A}; M=max(A); Bbox={P(c,x) for x in range(1,M+1)}  
 L=len({d-e for d in S for e in S}); R=Counter(); clean=Counter(); deg=set()  
 for b0,b1,b2 in product(B,repeat=3):  
  if len({b0,b1,b2})==3:  
   h,k=b1-b0,b2-b0;deg.add((h,k));deg.add((-h,-k))  
 groups=defaultdict(list); repeats=bad=0  
 for d0,d1,d2 in product(S,repeat=3):  
  h,k=d1-d0,d2-d0;R\[h,k\]+=1  
  x,y=E\[d0\];u,v=E\[d1\];r,w=E\[d2\]  
  if len({x,y,u,v,r,w})\!=6:repeats+=1;continue  
  if (h,k) in deg:continue  
  if P(c,x)+h in Bbox or P(c,x)+k in Bbox:bad+=1;continue  
  clean\[h,k\]+=1;groups\[h,k,x\].append((y,u,v,r,w))  
 assert sum(R.values())==len(S)\*\*3 and len(R)\<=L\*L and max(R.values())\<=len(S)  
 assert repeats\<=15\*len(A)\*\*5  
 maxdegree=maxmatch=0  
 for (h,k,x),rows in groups.items():  
  degs=Counter(t for row in rows for t in row);dmax=max(degs.values());maxdegree=max(maxdegree,dmax)  
  match=greedy(rows);assert 5\*dmax\*len(match)\>=len(rows);maxmatch=max(maxmatch,len(match))  
  for y,u,v,r,w in rows:  
   assert P(c,u)-P(c,v)+P(c,y)==P(c,x)+h  
   assert P(c,r)-P(c,w)+P(c,y)==P(c,x)+k  
 print('extraction N,s,L,Rmass,repeat,degpairs,cleanmass,badrows,maxdegree,maxmatch',len(A),len(S),L,sum(R.values()),repeats,len(deg),sum(clean.values()),bad,maxdegree,maxmatch,flush=True)

def canmatch(rows,t):  
 masks=sorted(set(sum(1\<\<(v-1) for v in row) for row in rows))  
 if len(masks)\<t:return False  
 def dfs(start,used,left):  
  if left==0:return True  
  av=\[i for i in range(start,len(masks)) if not used\&masks\[i\]\]  
  if len(av)\<left:return False  
  union=0  
  for i in av:union\|=masks\[i\]  
  if union.bit\_count()\<5\*left:return False  
  for i in av:  
   if dfs(i+1,used\|masks\[i\],left-1):return True  
  return False  
 return dfs(0,0,t)  
for M in \[24,40,64\]:  
 t=ceilpow(M,9,20); V={x:x\*\*3 for x in range(1,M+1)};B=set(V.values()); D=defaultdict(list)  
 for u,v in product(V,repeat=2):  
  if u\!=v:D\[V\[u\]-V\[v\]\].append((u,v))  
 Y=defaultdict(dict)  
 for y in V:  
  for d,uv in D.items():  
   C=V\[y\]+d  
   if C in B:continue  
   r=\[(u,v) for u,v in uv if y not in (u,v)\]  
   if r:Y\[C\]\[y\]=r  
 rich={C:ys for C,ys in Y.items() if len(ys)\>=t}  
 inv=defaultdict(list)  
 for C,ys in rich.items():  
  for y in ys:inv\[y\].append(C)  
 pairs=Counter()  
 for cs in inv.values():  
  for C,E in combinations(sorted(cs),2):pairs\[C,E\]+=1  
 cand=\[(C,E) for (C,E),v in pairs.items() if v\>=t\]  
 qualifying=\[\];maxrows=0;tested=0;maxgreedy=0  
 for C,E in cand:  
  rows=\[\]  
  for y in sorted(rich\[C\].keys() & rich\[E\].keys()):  
   for (u,v),(r,w) in product(rich\[C\]\[y\],rich\[E\]\[y\]):  
    row=(y,u,v,r,w)  
    if len(set(row))==5:rows.append(row)  
  maxrows=max(maxrows,len(rows));maxgreedy=max(maxgreedy,len(greedy(rows)))  
  if canmatch(rows,t):qualifying.append((C,E,rows))  
 anchors=Counter()  
 for C,E,rows in qualifying:  
  for x in V:  
   h,k=C-V\[x\],E-V\[x\]  
   if not h or not k:continue  
   tested+=1  
   if canmatch(\[r for r in rows if x not in r\],t):anchors\[h,k\]+=1  
 print('box M,t,richC,pairCandidates,maxrows,maxgreedy,qualifyingCpair,x\_tests,maxanchors,pairs\_at\_threshold',M,t,len(rich),len(cand),maxrows,maxgreedy,len(qualifying),tested,max(anchors.values(),default=0),sum(v\>=t for v in anchors.values()),flush=True)

for M in \[10\*\*5,10\*\*6,10\*\*7\]:  
 x=1; C1=-2\*36\*\*3; C2=-2\*9\*\*3; h,k=C1-x\*\*3,C2-x\*\*3  
 rows=\[\];t=8  
 while 2\*t\*\*3+9\<=M:  
  row=(6\*t\*t,t\*\*3-36,t\*\*3+36,2\*t\*\*3-9,2\*t\*\*3+9)  
  assert min(row)\>x and len(set(row))==5 and max(row)\<=M  
  y,u,v,r,w=row  
  assert u\*\*3-v\*\*3+y\*\*3==x\*\*3+h and r\*\*3-w\*\*3+y\*\*3==x\*\*3+k  
  rows.append(row);t+=1  
 match=greedy(rows)  
 print('param M,rows,greedy,Hthreshold',M,len(rows),len(match),ceilpow(M,9,20),flush=True)

def audit\_graph(A,c,filtered=False):  
 a,b,cc,e=c; W=witnesses(A,c,filtered);Fset=list(W.items());counts=\[\];zero=0  
 for mode in \[-1,1\]:  
  buckets=defaultdict(list)  
  for s,(x,y) in Fset:buckets\[x+mode\*y\].append((s,x,y))  
  per=Counter();recon=set();ncoll=0  
  for bucket in buckets.values():  
   for (s,x,y),(s2,z,w) in product(bucket,repeat=2):  
    if (x,y)==(z,w):continue  
    v=s-s2;g=x-z;assert v and g and v%g==0  
    if mode==-1:  
     h=x-y;k=y-w;l=3\*a\*(y+w+h)+2\*b  
     assert h\*k\*l==v;key=(v,h,k,l)  
    else:  
     t=x+y;h=x-y;hp=z-w;k=h-hp;H=h+hp  
     assert k and 16\*v%k==0  
     R=3\*a\*(16\*v//k-a\*k\*k-16\*cc)+16\*b\*b  
     X=6\*a\*t+4\*b;Y=3\*a\*H  
     assert 16\*v==k\*(12\*a\*t\*t+3\*a\*H\*H+a\*k\*k+16\*b\*t+16\*cc)  
     assert X\*X+Y\*Y==R;zero+=R==0;key=(v,k,X,Y)  
    assert key not in recon;recon.add(key);per\[v\]+=1;ncoll+=1  
  assert ncoll==sum(len(b)\*(len(b)-1) for b in buckets.values())  
  if mode==-1:assert all(n\<=4\*tau(v,3) for v,n in per.items())  
  else:  
   for v,n in per.items():  
    bound=0  
    for k in range(-2\*max(A),2\*max(A)+1):  
     if k==0 or 16\*v%k:continue  
     R=3\*a\*(16\*v//k-a\*k\*k-16\*cc)+16\*b\*b  
     bound+=0 if R\<0 else 1 if R==0 else 4\*tau(R)  
    assert n\<=bound  
  counts.append(ncoll)  
 L=len(Fset); indeg=Counter(y for \_,(x,y) in Fset);C0=sum(v\*(v-1) for v in indeg.values());assert len(A)\*(C0+L)\>=L\*L  
 return L,counts,C0,zero  
ct=cm=cp=zn=0  
for mask in range(1,1\<\<7):  
 A=\[i+1 for i in range(7) if mask\>\>i&1\]  
 for c in polys:  
  for filtered in \[False,True\]:  
   \_,(m,p),\_,z=audit\_graph(A,c,filtered);ct+=1;cm+=m;cp+=p;zn+=z  
rng=Random(20261201)  
for i in range(24):  
 A=sorted(rng.sample(range(1,60),8));c=polys\[i%4\]  
 \_,(m,p),\_,z=audit\_graph(A,c, bool(i%2));ct+=1;cm+=m;cp+=p;zn+=z  
print('projection cases, Cminus, Cplus, zero\_norm',ct,cm,cp,zn,flush=True)  
for p in \[5,7,11,17,31,61\]:  
 A=\[2\*p\*i+(i\*i%p)+1 for i in range(p)\];assert len({x-y for x,y in product(A,repeat=2) if x\!=y})==p\*(p-1)  
 W=witnesses(A,polys\[0\]);L=len(W);hc=Counter(x-y for x,y in W.values());jc=Counter(x+y for x,y in W.values());ic=Counter(y for x,y in W.values())  
 cm=sum(v\*(v-1) for v in hc.values());cp=sum(v\*(v-1) for v in jc.values());c0=sum(v\*(v-1) for v in ic.values());assert cm==0 and cp\<=L and p\*(c0+L)\>=L\*L  
 print('Ap p,M,L,Cminus,Cplus,C0,ratio',p,max(A),L,cm,cp,c0,F(cm+cp,c0),flush=True)  
D=F(1,100); print('ledger independent R',3\*(2-D)-2\*(2+4\*D),'coupled R',2-8\*D,'match M exponent',(1-8\*D)/2,'projection ratio',-1+4\*D)  
print('ALL ASSERTIONS PASSED')

def canmatch\_loose(rows,t):  
 masks=sorted(set(sum(1\<\<(v-1) for v in set(row)) for row in rows))  
 def dfs(start,used,left):  
  if left==0:return True  
  av=\[i for i in range(start,len(masks)) if not used\&masks\[i\]\]  
  if len(av)\<left:return False  
  for i in av:  
   if dfs(i+1,used\|masks\[i\],left-1):return True  
  return False  
 return dfs(0,0,t)  
for M in \[24,40,64\]:  
 t=ceilpow(M,9,20); V={x:x\*\*3 for x in range(1,M+1)}; B=set(V.values()); D=defaultdict(list)  
 for u,v in product(V,repeat=2):  
  if u\!=v:D\[V\[u\]-V\[v\]\].append((u,v))  
 Y=defaultdict(dict)  
 for y in V:  
  for d,uv in D.items():  
   C=V\[y\]+d  
   if C not in B:Y\[C\]\[y\]=uv  
 rich={C:ys for C,ys in Y.items() if len(ys)\>=t}; inv=defaultdict(list)  
 for C,ys in rich.items():  
  for y in ys:inv\[y\].append(C)  
 pairs=Counter()  
 for cs in inv.values():  
  for C,E in combinations(sorted(cs),2):pairs\[C,E\]+=1  
 cand=\[(C,E) for (C,E),v in pairs.items() if v\>=t\]; qual=\[\]  
 for C,E in cand:  
  rows=\[(y,u,v,r,w) for y in sorted(rich\[C\].keys() & rich\[E\].keys()) for (u,v),(r,w) in product(rich\[C\]\[y\],rich\[E\]\[y\])\]  
  if canmatch\_loose(rows,t):qual.append((C,E))  
 anc=Counter()  
 for C,E in qual:  
  for x in V:  
   h,k=C-V\[x\],E-V\[x\]  
   if h and k:anc\[h,k\]+=1  
 print('loose box M,t,richC,pairCandidates,qualCpair,maxanchors,pairs\_at\_threshold',M,t,len(rich),len(cand),len(qual),max(anc.values(),default=0),sum(v\>=t for v in anc.values()))

v=2\*(36\*\*3-9\*\*3); reps=\[\]  
for g in range(1,v+1):  
 if v%g:continue  
 r=12\*(v//g)-3\*g\*g  
 if r\<0:continue  
 w=isqrt(r)  
 if w\*w==r and (w-3\*g)%6==0 and (w-3\*g)//6\>0:reps.append((g+(w-3\*g)//6,(w-3\*g)//6))  
assert not reps  
print('param \|h-k\|, all\_positive\_cube\_difference\_reps',v,reps)  
print('EXTENDED EXACT CHECKS PASSED')

END Gen3-R3 — Window C.

Gen3-R4 — Window C  
中央准入与对抗性复核 \| CMR-GEN3-R4-20261201 \| revision 5 \| 2026-12-01  
FINAL DECISION: NO\_ADMISSION / STOP\_LOSS.  
B: STOP\_NO\_NEW\_BRIDGE confirmed. A: TTCN conditional reduction valid with minor scope repair, arithmetic duplicate core, no new global saving. TTCN-H1 remains hypothesis\_open. target\_exponent\_gain=0.

§0 权威快照及读取范围  
实际读取用户指定的 DISPATCH\_HUB、BOOTSTRAP\_L0、FRONTIER、DEAD\_ENDS、AUDIT\_GEN3\_R3\_20261201，以及 OUT\_WINDOW\_A/B 最新 Gen3-R4 完整章节（含 A 源码及 stdout）。连接器返回整篇段落，但仅提取 A/B 指定最新段落，不使用历史正文。根据 DISPATCH 下载权威 ZIP、MANIFEST、独立 THEOREMS/DEPENDENCIES 并运行 Python hashlib。  
snapshot=CMR-GEN3-R4-20261201, revision=5, ZIP SHA256 feb1f0818cb49d14b1513259e01b3ae7314b2995f6bbc86c50ddea5966e27968，18/18 core\_file\_sha256 全匹配；独立两个 JSON 与 ZIP 内对应成员逐字节一致，实际63条定理、46节点、41边。没有阅读盲种子内容作为数学证据（仅执行归档字节哈希）。仅修改 OUT\_WINDOW\_C，不更新数据库、不新增 Lean、不调用 Expert Oracle。  
原始来源：  
DISPATCH\_HUB https\://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit  
BOOTSTRAP\_L0 https\://docs.google.com/document/d/1siWA7\_99MHdIR7QOhVlJIyRFcU98BqSZsO79suJjwDA/edit  
FRONTIER https\://docs.google.com/document/d/1T53zTPslNTYwWqzdPnJFCmRzGkDeIsU\_8SGSZLThYs4/edit  
DEAD\_ENDS https\://docs.google.com/document/d/1-K\_p4tEUjA4fCaOHI-TRPEUTTx0w7JMm39gcB\_qqj9g/edit  
R3中央审计 https\://docs.google.com/document/d/1jGjVY136q4bBap41wnPVRtkg6MXbIoiMMO7j-CUcNTQ/edit  
A R4 https\://docs.google.com/document/d/1\_dh6\_XTnh6u6xuceQtyykQ2Oc3vrIvYD3WJH-Dfn\_6U/edit  
B R4 https\://docs.google.com/document/d/1-x6zj5PiWu2IxKKPUhuzLesO\_dA5CuFqOY71ZU03YWQ/edit

§1 B admission precheck：确认 STOP\_NO\_NEW\_BRIDGE  
B只选择 Leaf J。原已审计真实共同S见证图 F 的 Cphys/C0≪N^{-24/25+o(1)}；必须使用共同S低增长，在同一 F 给出 Cphys≥N^{-ρ-o(1)}C0, ρ\<24/25，或直接消费的严格矛盾/全前提反例。三篇文献实际复查如下：  
1\. Das–Pohoata–Sheffer, Expanding polynomials for sets with additive structure, https\://arxiv.org/abs/2410.20618 。实际核查 Theorems 1.5–1.6 与 Remark 1.7：f(x,y)=g(x+p(y))+h(y)，deg g≥2，1.5需deg h≥1及输入 \|A+A\|≤c\|A\|^{3/2}；1.6还需deg h≥2及 \|B+B\|≤\|B\|^{4/3}。差集版本同样有结构输入。R2 真实纤维 n\_x≤N、\|X\_x−X\_x\|≥N^{1.84-o(1)}，不能直接满足差集版本；Ruzsa 只能从 n\_x≥N^{.99-o(1)}推出 \|X\_x+X\_x\|≥N^{1.415-o(1)}，不能断言必然违反小和集条件，也不能据此核验所需上界。B仅指出所需上界不可用，理由正确。对S标量套用不能产生同一F的物理重叠下界。PDF页面截图请求未成功，依据公开预印本正文核验。  
2\. Shkredov, On common energies and sumsets, JCTA 213 (2025), 106026, https\://doi.org/10.1016/j.jcta.2025.106026 。出版社完整正文403；本轮另找到公开预印本 https\://arxiv.org/abs/2408.08113 ，核查 Theorem 8 (22)–(24) 及证明末尾 C1=36,C2=26。其共同加性能量/直接和/倍增参数关系没有三次标签反像、实际物理端点匹配或同一F的Cphys下界。B摘要级排除合理；本次扩展至预印本定理正文，未比对出版最终版本。无净指数预算。  
3\. Gowers–Green–Manners–Tao, Marton's Conjecture in abelian groups with bounded torsion, https\://arxiv.org/abs/2404.02244 。Theorem 1.1 需要 G 的固定挠性 m，即对全部 g 有 mg=0，覆盖数 (2K)^{O(m³)}。Z无有限挠性；增长模数的常数预算与回到实际 x±y 投影的lift均未经证明。B排除理由正确。  
这是无现成桥梁的筛选，不是证明文献所有潜在应用都无效。B未提交新证明/反例，Gate2 N/A合理；其自述没有archive哈希核验，不替B记hash pass。保持J/O standby、B2 paused\_stop\_loss，不恢复常规轮次。

§2 A逐式独立数学审计  
记 N0=\|A\|、n=\|A\_tail\|，n=N0−O\_P(1)，下文归约中 N指n。常数依固定P、ε、临界比较常数，固定δ；不依集合和锚点。各处除数损失预先取更小ε。以下编号对应A正文。  
2.0 §0两条纠偏均正确。模p双和计数w\_p，E4mod=Σ\_s(w\_p\*w\_p)(s)^2，而非Σw\_p^4。实际P=X³,A=\[1,5\],p=5，立方模5置换，w\_p均为5，真实78125、错误3125。均匀抽象例差p²。A=N\[1,N\]缩放不改立方整数矩，四和至多4N³个值，CS给E4≥N⁵/4，排除全临界N^{4.8}加任意小幂上界。三矩投影的碰撞是E4子集。反例四元组(1,12,1,1),(9,10,1,1)，同立方和1731而普通和15≠21，来自A={1,9,10,12}⊂\[1,16\]；重复端点在完整矩合法。未读取种子原文，只核验A所引命题的数学判断。  
2.1 TTCN-0/式2.1：P→−P不改偶数阶矩，取a\>0，u=3ax+b，λ=9ac−3b²。展开u³与λu，确得F(u)=u³+λu=27a²P(x)−27a²e+9abc−2b³。等长和中常数抵消、非零倍数可消。固定C\_P足够大，u\>0,F(u)\>0,F'(u)\>0。删去至多C\_P个端点，E4(A)≪\_P E4(A\_tail)+1，反向E4(A\_tail)≤E4(A)。真实整数同余 u≡b mod3a、逆映射x=(u−b)/(3a)保留。细微修正：A重新命名尾部N后，式5.3的 E3(A)=ΣR3²应理解为尾部矩；原A未删时不是等式。7.1若称任意A并用尾部N，空尾部令RHS=0而原矩正，故全域正确版 E4(A)≪M^ε(1+n^{11/2}+n^5√G3)，或用原N0≥1幂次。临界N0→∞无影响。实测P=X³−9X²,A=\[1,4\]，E4=4096且可选择空尾部。高能量转尾部只保≫而非阈值常数1，幂次不变。  
2.2 TTCN-1/2 (3.1),(3.2)：v=F(y)+F(z)\>0，s=y+z\>0,p=yz，v=s(s²−3p+λ)，s\|v；每固定s唯一p及至多2有序根，w(v)≤2τ(v)≪M^ε。不能对未剥离的零和值用τ(0)。非零差d=(y−z)(y²+yz+z²+λ)，带符号h\|d固定后 d/h=3z²+3hz+h²+λ，二次非退化，r(d)≤4τ(\|d\|)。v,\|d\|≪\_P M³。均PASS，系已有基础除数工具。  
2.3 §4定义：B=F(U)+F(U)为支撑，Γ(v)=F(v)+B，ℓ(t)计真实锚点；C三邻域交；C\_tr计存在至少一组同时满足九个端点互异、三中心互异、三非负弦长互异的不同t。y≤z规范化，T1确保h\>0。某t有坏见证也可能有好见证，不能把坏witness数量当补集基数。无序锚点求和、max对有序/无序一致，不足3锚点G3=0。定义合法。  
2.4 TTCN-3：(5.2)\|S\|≤N⇒E4≤N²E3；(5.3)R3=Σ\_x w(t−F(x)), ℓ≤R3≤Dℓ ⇒ L2≤E3≤D²L2；(5.4)CS给L2²≤L1L3，L1=N\|B\|≤N³；(5.5)ℓ³=6binom(ℓ,3)+3ℓ²−2ℓ，交换计数得L3=6Σ\_C\|C\|+3L2−2L1≤6Σ\_C\|C\|+3N⁴（ℓ≤N）。合并E4≤D²N^{7/2}(6Σ\|C\|+3N⁴)^{1/2}，D²≪M^ε。全部等式/不等式正确，仍是经典incidence/moment重写，不是新节省。  
2.5 TTCN-4，(6.1)–(6.9)：固定三锚点，若t∈C\\C\_tr，任取完整三行见证必违反某横截条件，故坏t集合包含于以下四类并集，不需各类互斥。  
I. 某行y\_i=z\_i给t=F(v\_i)+2F(y\_i)至多N；本行锚点等于配对端点给t=2F(v\_i)+F(w)，至多N。常数种角色，O(N)。  
II. 他行配对出现锚点，t=F(v\_i)+F(v\_j)+F(w)至多N。两行共端点w时消去F(w)，余两端点满足非零固定差Δ=F(v\_j)−F(v\_i)，由TTCN-2至多M^ε对，再乘w的N种。全部交叉y/z角色均涵盖，不乘第三行端点数。O(M^εN)。  
III. 4(F(y)+F(z))=s(s²+3h²+4λ)由半和差展开。相同中心s时4Δ=3s(h\_i−h\_j)(h\_i+h\_j)，Δ≠0；s\|4Δ，固定s的非零整数二因子只有M^ε种，恢复h\_i,h\_j及四端点唯一；非法奇偶/成员舍弃。O(M^ε)。  
IV. 相同h时，k=s\_i−s\_j≠0且k\|4Δ，4Δ=k(s\_i²+s\_is\_j+s\_j²+3h²+4λ)；乘4、配方得16Δ/k=3(s\_i+s\_j)²+k²+12h²+16λ。故(s\_i+s\_j)²+(2h)²=K=(16Δ/k−k²−16λ)/3。K非正整数无解（s\_i+s\_j\>0）；K\>0且K≪\_P M³，r₂(K)≤4τ(K)，由向量及k唯一恢复四端点。λ负亦合法。O(M^ε)。合计 O(M^εN)，TTCN-4 PASS；算术去重见§3。  
2.6 TTCN-5/6：Σ\|C\|≤binom(N,3)G3+O(M^εN⁴)，代入得E4(tail)≪M^ε(N^{11/2}+N⁵√G3)。临界尺度，固定0\<δ\<1/2，高能量E4(original)≥N0^{6−δ}⇒尾部≫N^{6−δ}，选小ε吸收N^{11/2}项，得G3≫M^{-ε}N^{2−2δ}。保留求和，平方(5.1)，N⁴+Σ\|C\|≫M^{-ε}N^{5−2δ}；再剥O(M^εN⁴)，得Ttr:=Σ\|C\_tr\|≫M^{-ε}N^{5−2δ}。固定δ依赖不能随意省略。δ=.01时分别1.98、4.98，都是必要下界非上界。  
2.7 TTCN-H1：固定三真实锚点、同一U六端点、两式(9.1)与共同t等价。须保留全部T1–T3，distinct-t，不可用无权完整盒代替。同一U的uniform G3≤M^εN^{99/50}若证即可条件推出E4≪M^εN^{599/100}，恰达阶段指标；同指数反设与上界不能仅靠常数直接矛盾，但允许M^ε的上界消费成立。H1未证，未找到严格反例；只称TTCN唯一未证接口，非整个项目只剩此叶。  
2.8 TTCN-7/8：式10.1–10.3半和差判别式正确，s\>0,h\>0，s≡h mod2，(s±h)/2∈U，等价性还必须检查全九端点互异及三中心/弦长互异。精确因子s\_i\|t−F(v\_i)，故gcd(s\_i,s\_j)\|F(v\_j)−F(v\_i) (10.4)。固定三中心广义CRT给一个mod lcm类或无解；\|t\|≪\_P M³，计数≤O\_P(1+M³/L) (10.5)，不能删+1；此仅必要条件，不证明所有平方判别式及真实端点。PASS，基础整除/CRT。  
2.9 §11：假设G3≤M^εN^{2−η}，横截总N^{5−η}，退化总N⁴，L3指数max(4,5−η)，E3指数max(7/2,4−η/2)，E4指数max(11/2,6−η/2)，δ=min(1/2,η/2)。η=.02恰5.99，η≥1底板5.5，不能推出最终5。实际无条件G3≤\|B\|≤N²，η=0。target\_exponent\_gain=0。  
§12–14代码：有序pair计数以无序见证权1/2正确计算；four卷积与E4正确；t/anchor记录完整无序配对，存在性只计一次；原stdout G3实际总Ttr、max\_good才数学G3，A已说明。独立Python复算全部10组关键字段一致，人工植入三行(1,5,43),(2,25,40),(4,22,41)，共同和79633，中心48,65,63，弦长38,15,19，九点真实互异。百分数与表一致。小样本非渐近证据。§15–17“不同于种子”不等于相对全项目新颖；保留正确条件归约证据，但拒绝新机制准入。

§3 去重、双向账本与对抗性复核  
3.1 算术去重（实际检查63条记录、依赖图、DEAD\_ENDS、FRONTIER、R3审计）  
A3：TTCN无素数频率、有理弧或高谱覆盖，不是A3调参，但也不关闭其未覆盖尾项。B1：不使用AP容量或BSG；TTCN-2是B1等早已使用的非零差除数界，TTCN-1和式因子界也在R3 Oracle固定坐标度审计中出现，标准化为基础工具。  
B2：TTCN不使用R2立方体差分筛、α/λ耦合BSG或低增长S，故整个三锚点组织不与B2完全相同。但TTCN-4的两项核心算术剥离就是R3 WinB\_G3R3\_JointPhysicalProjectionSieve的per-v双投影计数，经可逆重配端点得到：  
令两配对(y,z),(y',z')，Δ=F(y)+F(z)−F(y')−F(z')≠0，差标签σ(e)=F(e\_1)−F(e\_2)。  
若 y+z=y'+z'，取e=(y,y'), f=(z',z)。则物理差 y−y'=z'−z，且σ(e)−σ(f)=Δ；R3同差三因子界直接适用。  
若 z−y=z'−y'，取e=(z,y'), f=(z',y)。则物理和 z+y'=z'+y，且σ(e)−σ(f)=Δ；R3同和正定平方和界直接适用。  
两种重配可逆恢复四端点。互异端点时每个标签非零；如有端点重合，先用I/II剥离，或直接使用R3固定非零标签差的代数计数证明。故(6.6)/(6.8)与R3两分支实质同一因子分解的加号版本，不得作为新算术突破。R3 B2原局部证明没有新全局增益，换成三锚点也不能自动获得。  
DSJC：规范化F、中心整除、平方恢复与既有DSJC平方判别式以及 WinC\_G3R1\_MatchedPairSquareStrip 的匹配中心三因子同型；TTCN却不定义原非负DSJC权重w(D)、跨素数核或signed Fourier remainder。不能直接等同TTCN-H1与W\_square或声称关闭signed remainder。  
Oracle Leaf O：固定h,k，许多x上有许多坐标互斥、共享y的五元组盒计数，带异常对预算；TTCN固定三真实锚点、六自由端点、公共t、存在性计数。同属多重固定三次差约束及除数原理，量词、共享坐标、权重与盒级/同一U不同，不可互相偷换。Leaf J同样需共享S低增长和同一F，不能从TTCN无条件平均式免费取得。  
CICO/LMCRC：TTCN不提取模余集或低增长容器，不是CICO的BSG/AP容量核心或LMCRC R3-B1–B4整体重复。但没有新容器上界或结构提取。明确执行R3-C与CICO容器间隙审计：FRONTIER与R3中央审计表明R3-C仅针对P=X³、单位步长二维格点容器B(q,L,H,b)（1≤L≤q）上的未证C3≪M^ε(HL)^{1/3}。即使R3-C成立，一般小倍增S到这种特殊容器的提取及定量损失均未证。普通proper rank-2 GAP有两个任意公差；模q乘逆元即使存在，也改变立方像条件，不能无成本改成单位步长。LMCRC R3-B4须保留q≤M³，不能删。TTCN-8只给固定中心的t CRT类，不是CICO容器。没有任何新verified edge；R3-C不推出一般CICO。当前63条记录中未见TTCN完整三锚点定义逐字出现，但部分历史为summary\_only，不能认证绝对历史/文献原创性。算术核心duplicate\_confirmed，组织层面有区别但未提供净正向桥梁。

3.2 平均横截计数的双向指数账本（审计性结论）  
令Ttr=Σ\_{无序三锚点}\|C\_tr\|，区分max G3。由于6Ttr≤6Σ\|C\|≤L3≤N L2≤N E3，有Ttr≤N E3/6。  
A的TTCN-3/4又给 E4≪M^ε N^{7/2}(N⁴+Ttr)^{1/2}。  
E2=Σw(v)²≤DN²≪M^εN²；圆周上CS给E3²=(∫\|S\|²\|S\|⁴)²≤(∫\|S\|⁴)(∫\|S\|⁸)=E2 E4。  
若E4≪M^ε N^{6−δ}，则E3≪M^εN^{4−δ/2}，Ttr≪M^ε N^{5−δ/2}。反之若Ttr≪M^ε N^{5−η}，η\>0，则E4≪M^ε N^{max(11/2,6−η/2)}。  
故“存在任意固定正幂节省”双向可归约，且原E3与E4的正幂节省亦由E4≤N²E3及上面CS相互消费。绝非固定指数完全等价，更不能断言uniform max G3的H1与原目标等价：H1⇒Ttr上界，但反向只知G3≤Ttr，存在N³的最大/平均差。H1可能是更强的局部猜想；不能把平均横截计数重新命名当成新全局突破。

3.3 严格限定的对抗性压力测试：旧Sidon障碍的TTCN形式  
取奇素数p=N，Q\_p={2pi+(i² mod p)+1:0≤i\<p}⊂\[1,2p²\]，暂以F=id（明确删除三次假设）。若a\_i−a\_j=a\_k−a\_l≠0，两小余数差的差绝对值\<2p，故i−j=k−l；模p消非零i−j，得i+j≡k+l，p奇⇒i=k,j=l。故非零差单射、无序pair sum唯一、D≤2。所有三和至多6N²个整数值，E3≥N^6/(6N²)=N⁴/6。L2≥E3/4≫N⁴，L3≥L2²/L1≫N⁵，Σ\|C\|≫N⁵。固定三锚点，行内重复、跨行共享用TTCN-4 I/II且固定非零差表示至多1，至多O(N)坏t。同中心在F=id时即同pair sum，迫使两个不同锚点相等；同gap由Sidon性强制同一个配对，也迫使锚点相等。因此Ttr≫N⁵−O(N⁴)≫N⁵，G3≥Ttr/binom(N,3)≫N²。  
这严格反驳抽象标量模型上的1.98上界：临界整数高度、低表示重数、九端点互异、三中心和弦长互异都不足以消除高公共邻域。它不是固定三次P的H1反例，也不满足完整原矩反设，不能当作准入所需严格三次渐近反例。与DEAD\_ENDS \#14、WinB\_G3R3\_SidonOverlapObstruction同源，不登记新机制。代码测试N=11,17,23只是有限sanity。对同一Q\_p使用P=X³不能保留标量密集三和值界。

§4 Gate 1–3及准入  
Gate1：局部证明和条件消费指数核对正确（尾部小N修正）。无条件η=0，E4上界N^{6+o(1)}；η=.02条件达到5.99但H1未证，净全局余量0。当前退化底板5.5高于最终5。  
Gate2：实际运行独立Python标准库任意精度整数脚本，10组A原实验关键字段全部复算吻合（D,E3,E4,L1,L2,L3,C3,总Ttr,最大G3,坏值最大值,同中心/同弦长次数,首个横截例）；增加负首项、空尾、模卷积与三矩投影严格反例、3组scalar Sidon、GCD/CRT和真实端点恢复断言，精确Fraction账本。没有FFT或浮点。下附实际完整源代码及stdout；有限数据不能证明H1。  
Gate3：局部计数的真实整数U、affine lift、同一A、固定锚点、distinct t、存在性去重、全部横截条件均保留。缺少H1真实三次上界；没有严格全前提三次渐近反例；平均计数的双向账本不能替代uniform max；R3-C→CICO仍未证。B没有新桥梁。  
五问：局部完整证明有效（小修正）；常数固定P,ε与尺度常数；明确去重范围、无法认证历史绝对原创；依赖链必须保留H1；target\_exponent\_gain=0。  
最终：NO\_ADMISSION / STOP\_LOSS。正确局部事实可作为审计证据保留，不等于机制准入。建议TTCN-0/1/2基础工具、TTCN-3/5/6 valid conditional return/inequality、TTCN-4 duplicate\_core with R3 per-v、TTCN-7/8 elementary arithmetic、TTCN-H1 hypothesis\_open\_not\_admitted、TTCN-NUM exact\_integer\_reproduced。不得启动TTCN常规Proof Mode、重置旧预算或把假设晋升。B2 paused\_stop\_loss、A3 paused\_budget\_exhausted、O/J standby、LMCRC discovery-only开放叶保持；Expert Oracle继续0%，Lean frozen。未修改核心库，原始N^5.99、N^5仍OPEN。未来仅当有新净正全局桥梁或严格全前提三次整数渐近反例再中央准入。

§5 实际执行的完整独立 Python 源码  
脚本 window\_c\_gen3\_r4.py；若在其他环境复跑，请将四个权威R4快照文件放在脚本指定目录或修改Path为实际目录。仅依赖标准库。  
from collections import Counter, defaultdict  
from itertools import combinations, combinations\_with\_replacement, product  
from random import Random  
from fractions import Fraction as Q  
from math import gcd, lcm, isqrt  
from pathlib import Path  
from hashlib import sha256  
import json, zipfile

\# Verify authoritative snapshot. Hash contents but do not read blind seeds as research.  
p=Path('/mnt/data/files')  
m=json.loads((p/'MANIFEST\_Gen3\_R4.json').read\_text())  
assert (m\['snapshot\_id'\],m\['revision'\])==('CMR-GEN3-R4-20261201',5)  
with zipfile.ZipFile(p/m\['authoritative\_files'\]\['archive'\]) as z:  
    assert sha256((p/m\['authoritative\_files'\]\['archive'\]).read\_bytes()).hexdigest()==m\['archive\_sha256'\]  
    for f,h in m\['core\_file\_sha256'\].items():  
        assert sha256(z.read('CubicMomentResearch-main/'+f)).hexdigest()==h  
    for f in ('THEOREMS','DEPENDENCIES'):  
        assert (p/(f+'\_Gen3\_R4.json')).read\_bytes()==z.read('CubicMomentResearch-main/'+f+'.json')  
T=json.loads((p/'THEOREMS\_Gen3\_R4.json').read\_text())  
J=json.loads((p/'DEPENDENCIES\_Gen3\_R4.json').read\_text())  
assert (len(T),len(J\['nodes'\]),len(J\['edges'\]))==(63,46,41)  
print('snapshot',m\['snapshot\_id'\],m\['revision'\],'hashes',len(m\['core\_file\_sha256'\]),'registry',len(T),len(J\['nodes'\]),len(J\['edges'\]))

def P(x,c):  
    a,b,d,e=c  
    return ((a\*x+b)\*x+d)\*x+e

def conv(a,b,q=None):  
    z=Counter()  
    for x,u in a.items():  
        for y,v in b.items():z\[(x+y)%q if q else x+y\]+=u\*v  
    return z

def tau(n):  
    assert n\>0  
    k=1; d=2  
    while d\*d\<=n:  
        e=0  
        while n%d==0:n//=d;e+=1  
        k\*=e+1;d+=1  
    return k\*(2 if n\>1 else 1\)

def good(a,ps):  
    return len(set(a+tuple(v for r in ps for v in r)))==9 and len({y+z for y,z in ps})==3 and len({z-y for y,z in ps})==3

def plant():  
    tab=defaultdict(list)  
    for r in combinations(range(1,51),3):  
        t=sum(x\*\*3 for x in r)  
        for r1,r2 in combinations(tab\[t\],2):  
            rows=(r1,r2,r)  
            if good(tuple(v\[0\] for v in rows),tuple(v\[1:\] for v in rows)):  
                return sorted(set(sum(rows,())))  
        tab\[t\].append(r)  
    raise AssertionError('no plant')

def run(name,A,c,scalar=False):  
    A=tuple(sorted(set(A))); n=len(A); M=n\*n  
    if not scalar:  
        assert 1\<=A\[0\] and A\[-1\]\<=M  
        a,b,d,e=c  
        if a\<0:a,b,d,e=(-a,-b,-d,-e)  
        lam=9\*a\*d-3\*b\*b  
        U=tuple(3\*a\*x+b for x in A); F={u:u\*\*3+lam\*u for u in U}  
        assert min(U)\>0 and min(F.values())\>0 and len(set(F.values()))==n  
        for x,u in zip(A,U):assert F\[u\]==27\*a\*a\*P(x,(a,b,d,e))-27\*a\*a\*e+9\*a\*b\*d-2\*b\*\*3  
    else:U=A; F={u:u for u in U};lam=0  
    inv=dict(zip(U,A))  
    p=defaultdict(list);w=Counter()  
    for y,z in combinations\_with\_replacement(U,2):  
        v=F\[y\]+F\[z\];p\[v\].append((y,z));w\[v\]+=1+(y\!=z)  
        if not scalar:  
            s=y+z;h=z-y  
            assert v%s==0 and 4\*v==s\*(s\*s+3\*h\*h+4\*lam)  
    D=max(w.values()); E2=sum(v\*v for v in w.values())  
    if not scalar:assert all(c\<=2\*tau(v) for v,c in w.items())  
    diff=Counter(F\[y\]-F\[z\] for y,z in product(U,repeat=2))  
    if not scalar:assert all(v\<=4\*tau(abs(d)) for d,v in diff.items() if d)  
    four=conv(w,w); E4=sum(v\*v for v in four.values());del four  
    links=defaultdict(dict);three=Counter()  
    for x in U:  
        for v,ps in p.items():  
            t=F\[x\]+v;links\[t\]\[x\]=ps;three\[t\]+=w\[v\]  
    E3=sum(v\*v for v in three.values())  
    L1,L2,L3=(sum(len(d)\*\*j for d in links.values()) for j in (1,2,3))  
    common=Counter();tr=Counter();bad=defaultdict(set);first=None;nc=ng=ngcd=ncrt=0  
    \# Independent per-pair counts and CRT checks, including reconstruction.  
    for t,d in sorted(links.items()):  
        if not scalar:  
            for x,xp in combinations(sorted(d),2):  
                delta=F\[xp\]-F\[x\];assert delta  
                for (y,z),(yp,zp) in product(d\[x\],d\[xp\]):  
                    s,h=y+z,z-y; sp,hp=yp+zp,zp-yp  
                    assert gcd(s,sp) and delta%gcd(s,sp)==0;ngcd+=1  
                    assert 4\*delta==s\*(s\*s+3\*h\*h+4\*lam)-sp\*(sp\*sp+3\*hp\*hp+4\*lam)  
                    if s==sp:  
                        assert 4\*delta==3\*s\*(h-hp)\*(h+hp);nc+=1  
                    if h==hp:  
                        k=s-sp;assert k and (16\*delta)%k==0  
                        num=16\*delta//k-k\*k-16\*lam  
                        assert num%3==0 and num//3==(s+sp)\*\*2+(2\*h)\*\*2\>0;ng+=1  
        for a3 in combinations(sorted(d),3):  
            common\[a3\]+=1; found=False; violations=set()  
            for ps in product(\*(d\[x\] for x in a3)):  
                ep=a3+tuple(v for pair in ps for v in pair)  
                ss=\[y+z for y,z in ps\];hh=\[z-y for y,z in ps\]  
                if not scalar:  
                    for x,(y,z),s,h in zip(a3,ps,ss,hh):  
                        assert 4\*(t-F\[x\])-s\*\*3-4\*lam\*s==3\*s\*h\*h  
                        assert (s-h)//2==y and (s+h)//2==z and (s-h)%2==0  
                    L=lcm(\*ss);assert all((t-F\[x\])%s==0 for x,s in zip(a3,ss));ncrt+=1  
                if len(set(ep))\!=9:violations.add('endpoint')  
                if len(set(ss))\!=3:violations.add('center')  
                if len(set(hh))\!=3:violations.add('gap')  
                if good(a3,ps):  
                    found=True;tr\[a3\]+=1  
                    if first is None:  
                        first=(tuple(inv\[x\] for x in a3),tuple(tuple(inv\[v\] for v in pair) for pair in ps),sum(P(inv\[x\],c) for x in (a3\[0\],)+ps\[0\]) if not scalar else t)  
                    break  
            if not found:  
                assert violations;bad\[a3\].add(t)  
    C=sum(common.values()); Ttr=sum(tr.values()); G=max(tr.values(),default=0)  
    assert sum(three.values())==n\*\*3 and sum(w.values())==n\*n  
    assert E4\<=n\*n\*E3 and L2\<=E3\<=D\*D\*L2 and E3\*E3\<=E2\*E4  
    assert L2\*L2\<=L1\*L3 and L1==n\*len(p)\<=n\*\*3  
    assert L3==6\*C+3\*L2-2\*L1  
    assert all(common\[k\]-tr\[k\]==len(bad\[k\]) for k in common)  
    assert 6\*Ttr\<=n\*E3  
    \# Squared version of 5.1 and 7.1 with measured degeneracy, no unknown constant.  
    assert E4\*E4\<=D\*\*4\*n\*\*7\*(6\*C+3\*n\*\*4)  
    assert C\<=len(list(combinations(U,3)))\*G+sum(map(len,bad.values()))  
    print(name,'N',n,'M',M if not scalar else max(A),'P',c,'D,E3,E4',D,E3,E4)  
    print(' L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap',L1,L2,L3,C,Ttr,G,max(map(len,bad.values()),default=0),nc,ng)  
    print(' gcd,CRT checks',ngcd,ncrt,'first\_good',first)  
    return n,G,Ttr,E3,E4

A=plant();print('planted endpoints',A);run('planted',A,(1,0,0,0))  
rng=Random(20261201)  
for n in (12,24,36):  
    run('interval',range(1,n+1),(1,0,0,0))  
    run('random',rng.sample(range(1,n\*n+1),n),(1,0,0,0))  
    run('two\_clusters',list(range(1,n//2+1))+list(range(n\*n-n//2+1,n\*n+1)),(2,-3,5,-7))  
\# Negative leading coefficient / finite bad-tail issue.  
run('negative\_lead',range(2,11),(-1,0,0,0))  
A=(1,2,3,4); c=(1,-9,0,0); assert all(P(x,c)\<0 for x in A)  
\# Tail may be empty when N is redefined. Original moment is strictly positive.  
w=Counter(P(x,c) for x in A); q4=conv(conv(w,w),conv(w,w));print('empty\_tail example E4',sum(v\*v for v in q4.values()))  
\# Real input modular and projection counterexamples to seed equalities.  
p0=5;A=range(1,6);w=Counter((x\*\*3+y\*\*3)%p0 for x,y in product(A,repeat=2)); print('mod identity true,false',sum(v\*v for v in conv(w,w,p0).values()),sum(v\*\*4 for v in w.values()))  
X=(1,12,1,1);Y=(9,10,1,1);assert sum(x\*\*3 for x in X)==sum(y\*\*3 for y in Y) and sum(X)\!=sum(Y);print('projection strict witness',X,Y,sum(x\*\*3 for x in X),sum(X),sum(Y))  
\# Scalar-only Sidon stress test; not a cubic counterexample.  
for p0 in (11,17,23):  
    A=\[2\*p0\*i+i\*i%p0+1 for i in range(p0)\]  
    assert len({x-y for x,y in product(A,repeat=2) if x\!=y})==p0\*(p0-1)  
    n,G,Ttr,E3,E4=run('scalar\_Sidon\_NOT\_cubic',A,(0,0,1,0),True)  
    print(' scalar Gmax/N^2',Q(G,n\*n))  
for eta in (Q(0),Q(1,50),Q(1),Q(2)):  
    out=max(Q(11,2),6-eta/2);assert 6-out==min(Q(1,2),eta/2);print('ledger eta,E4,delta',eta,out,6-out)  
print('ALL EXACT ASSERTIONS PASSED')

§6 实际 stdout（完整原样，退出码0）  
snapshot CMR-GEN3-R4-20261201 5 hashes 18 registry 63 46 41  
planted endpoints \[1, 2, 4, 5, 22, 25, 40, 41, 43\]  
planted N 9 M 81 P (1, 0, 0, 0\) D,E3,E4 2 3897 132057  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 405 1107 3501 165 24 1 2 0 3  
 gcd,CRT checks 351 165 first\_good ((1, 2, 4), ((5, 43), (25, 40), (22, 41)), 79633\)  
interval N 12 M 144 P (1, 0, 0, 0\) D,E3,E4 4 10326 535132  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 924 2722 8820 417 0 0 13 5 40  
 gcd,CRT checks 943 477 first\_good None  
random N 12 M 144 P (1, 0, 0, 0\) D,E3,E4 2 9120 384948  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 936 2520 7008 220 0 0 1 0 7  
 gcd,CRT checks 792 220 first\_good None  
two\_clusters N 12 M 144 P (2, \-3, 5, \-7) D,E3,E4 2 9156 390084  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 936 2532 7098 229 0 0 2 1 12  
 gcd,CRT checks 798 229 first\_good None  
interval N 24 M 576 P (1, 0, 0, 0\) D,E3,E4 4 90276 12773464  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 7128 22888 81702 4549 24 1 27 41 206  
 gcd,CRT checks 8186 5104 first\_good ((1, 2, 15), ((6, 23), (12, 22), (16, 17)), 12384\)  
random N 24 M 576 P (1, 0, 0, 0\) D,E3,E4 2 77856 7013736  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 7200 20448 59088 2024 0 0 1 0 6  
 gcd,CRT checks 6624 2024 first\_good None  
two\_clusters N 24 M 576 P (2, \-3, 5, \-7) D,E3,E4 2 78342 7217504  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 7200 20594 60252 2145 0 0 4 5 66  
 gcd,CRT checks 6697 2145 first\_good None  
interval N 36 M 1296 P (1, 0, 0, 0\) D,E3,E4 4 322362 86163260  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 23688 79846 303402 18540 290 2 39 131 539  
 gcd,CRT checks 29366 21020 first\_good ((1, 2, 15), ((6, 23), (12, 22), (16, 17)), 12384\)  
random N 36 M 1296 P (1, 0, 0, 0\) D,E3,E4 2 268416 37056636  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 23976 69336 202896 7140 0 0 1 0 6  
 gcd,CRT checks 22680 7140 first\_good None  
two\_clusters N 36 M 1296 P (2, \-3, 5, \-7) D,E3,E4 4 273474 39490484  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 23940 70290 211446 8076 0 0 38 14 175  
 gcd,CRT checks 23315 8280 first\_good None  
negative\_lead N 9 M 81 P (-1, 0, 0, 0\) D,E3,E4 2 3681 114537  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 405 1053 2853 84 0 0 1 0 16  
 gcd,CRT checks 324 84 first\_good None  
empty\_tail example E4 4096  
mod identity true,false 78125 3125  
projection strict witness (1, 12, 1, 1\) (9, 10, 1, 1\) 1731 15 21  
scalar\_Sidon\_NOT\_cubic N 11 M 222 P (0, 0, 1, 0\) D,E3,E4 2 8831 583047  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 726 2518 9966 644 0 0 9 0 0  
 gcd,CRT checks 0 0 first\_good None  
 scalar Gmax/N^2 0  
scalar\_Sidon\_NOT\_cubic N 17 M 546 P (0, 0, 1, 0\) D,E3,E4 2 40559 6586097  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 2601 11031 56091 4700 351 3 11 0 0  
 gcd,CRT checks 0 0 first\_good ((1, 36, 73), ((286, 417), (153, 515), (254, 377)), 704\)  
 scalar Gmax/N^2 3/289  
scalar\_Sidon\_NOT\_cubic N 23 M 1014 P (0, 0, 1, 0\) D,E3,E4 2 134045 43145667  
 L1,L2,L3,C3,Ttr,Gmax,badmax,center,gap 6348 35652 245094 25139 4077 9 26 0 0  
 gcd,CRT checks 0 0 first\_good ((1, 97, 148), ((290, 559), (326, 427), (233, 469)), 850\)  
 scalar Gmax/N^2 9/529  
ledger eta,E4,delta 0 6 0  
ledger eta,E4,delta 1/50 599/100 1/100  
ledger eta,E4,delta 1 11/2 1/2  
ledger eta,E4,delta 2 11/2 1/2  
ALL EXACT ASSERTIONS PASSED

END OF GEN3-R4 WINDOW C  
