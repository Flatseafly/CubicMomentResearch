Round 2 — Window A / Track A：DSJC 有符号相关的约分分母分层与重纤维剥离  
ISO 时间戳：2026-12-01T08:30:36Z（UTC）  
状态：部分无条件进展，核心仍为 candidate；等待中央审计。已从云盘完整读取 DISPATCH\_HUB Round 2、BOOTSTRAP\_L0.md、DEAD\_ENDS.md、SESSION\_SYNC\_20261201.md，并读取 THEOREMS.json。SESSION\_SYNC 第4节确认 Round 1 的判别式归约及公因子净化已审计通过。选择 Window A 任务1（DSJC）；不回归冻结块，不重复 W₂ 普通大筛，不使用抽象 Sidon/BSG/Bloom 或四维消元。没有修改核心数据库。本文覆盖 Round 1 输出，完整自包含本轮证明、代码及真实 stdout。

一、核心结论及 Gate 1 指数  
设 N=\|A\|，M≍N²，P 固定三次整数多项式。将 P 通过 u=3ax+b、κ=9ac−3b² 标准化为 F(u)=u³+κu（27a²P(x)=F(u)+常数，先必要时换 −P）。删去有限异常端点后 U⊂\[1,O\_P(M)\]，F 在 \[min U,max U\] 上正且严格递增。恢复有限异常端点可用 L⁶/L⁸ Minkowski；下文 N 表示净化后的集合大小。记 L=min U，H=max U，T(θ)=Σ\_{u∈U} e(θF(u))，e(t)=exp(2πit)。素数池 ℒ={p prime:N≤p≤2N}，K=\|ℒ\|≍N/log N，p,p' 为有序不同素数，m=pp'；所有平均均以 K(K−1) 归一化。  
固定 x₁,x₂,x₃,y∈U，d=F(x₁)+F(x₂)+F(x₃)−F(y)，q∈U+U。令 D=(4d/q−q²−4κ)/3。原候选计数要求四已知端点互异、d\>0、q\|d、D 为正整数、D≡q² mod4、D≤min(q−2L,2H−q)²，且 D≠(2z−q)²（z 为四个已知端点之一）。若 D 为平方，则恢复 u,v=(q±√D)/2；原六端点计数还要求恢复根均在 U。Round 1 已审计的平方筛给出 E₃≪M^ε(N³+W\_square)，并且 E₃≪M^ε N³+O(1)\[W/K+原 DSJC 有符号相关\]，括号整体非负；异常 (3q,m)\>1 平均绝对贡献≪M^εN³。E₄≤N²E₃。  
本轮取 η=1/4、S=⌊N^{3/4}⌋（约分分母阈值），重纤维门槛 N^{13/4}。  
证明如下三个无条件新接口：  
(A) 放宽四端点互异及恢复端点重合过滤，所增加的平均绝对误差 O\_{P,ε}(M^ε N^{11/3})。  
(B) 对任意固定 q，全池平均绝对纤维相关 ≪\_{P,ε} M^ε N³；所以所有 W\_q\>N^{13/4} 的重纤维的联合贡献 ≪M^εN^{15/4}。  
(C) 对任意与素数对无关的 q 子集，整除条件的所有约分分母 s≤S 的 Fourier/Ramanujan 分量的平均绝对贡献≪M^εN³ S≪M^εN^{15/4}。此结论不要求 \|U+U\| 小，允许 q 稀疏或大规模。  
于是原 DSJC 精确化为：  
DSJC\_clean \= R\_high,light \+ O\_{P,ε}(M^εN^{15/4})，  
其中 R\_high,light 是只保留 W\_q≤N^{13/4}、约分分母 s\>N^{3/4} 的有符号联合余项（定义见第四节）。  
若 R\_high,light≪M^εN^{15/4}（仅需上界），得到 E₃≪M^εN^{15/4}，E₄≪M^εN^{23/4}。这是从6到5.75的条件性节省，不是最终 N⁵。更一般 0\<η≤1/3，S=N^{1−η}、重阈值 N^{3+η}，误差≪M^ε N^{4−η}。  
Gate 1：上述三个实际剥离分支严格低于 N⁴；完整机制尚未闭合，高分母余项不能仅用 Gauss/Weil 逐项取绝对值，第六节给出明确 N⁴ 壁垒。不能将条件性指数当作整体通过。

二、放宽互异过滤的误差（新接口 A）  
为保留完整的四端点乘积，将四端点互异及 D≠(2z−q)² 暂时放宽，仍然严格保留 q∈U+U、d\>0、正整数判别式、奇偶及区间约束。记 W\_q 为放宽后的 q 候选数；W=Σ\_q W\_q≪M^ε N⁴，因为固定四端点决定非零 d，q\|d 的选择至多 τ(d)≪M^ε。  
(a) 四已知端点重复的候选总数≪M^ε N³：至多 O(N³) 个四元组，每组至多 τ(d)。  
(b) 若恢复根之一为某个 x\_i，则另一根 v∈\[L,H\]∩Z，且  
F(x\_j)+F(x\_k)=F(y)+F(v)。  
固定 x\_j,x\_k，正和值固定。因 F(y)+F(v)=(y+v)(y²−yv+v²+κ)，选择 y+v 为非零整数和值的因子，固定普通和后至多两个有序解。因此 y,v 有≪M^ε 种选择；再选 x\_i∈U，q=x\_i+v，故此分支 O(M^ε N³)。  
(c) 若恢复根之一等于 y，则另一根 v∈\[L,H\]∩Z，并满足  
2F(y)+F(v)=F(x₁)+F(x₂)+F(x₃)=c₀。  
对每个固定左三元组，整数点位于平面三次曲线 2Y³+V³+κ(2Y+V)−c₀=0 的 O\_P(M) 盒。最高次齐次式 2Y³+V³ 在 Q 上不可约（−2 无有理立方根），故该仿射多项式在 Q 上不可约；如果不绝对不可约，则 Q 上不可约的三次式在代数闭包上的共轭不可约分量只能是三条不同直线，所有有理点都在共轭分量交集中，O(1) 个（可用 Bézout；特征0）。若绝对不可约，直接用 Bombieri–Pila 平面曲线一致整数点界 O\_{d,ε}(M^{1/d+ε})，d=3。因此统一为 O\_ε(M^{1/3+ε}) 个 (y,v)。该处是固定三次曲线的合法应用，不是 DEAD\_ENDS \#12 中将全八元组命题偷换成 Bombieri–Pila 的假证明。外部依据：Browning–Heath-Brown, Integral Points on Elliptic Curves and the Bombieri–Pila Bounds, https\://arxiv.org/abs/1301.4116 （该文摘要回顾统一 N^{1/d+ε} 结果）；Pila, Density of integer points on plane algebraic curves, https\://people.maths.ox.ac.uk/pila/alcurves.pdf 。本轮没有声称新的文献定理。  
再乘 N³ 个左三元组，q=y+v 唯一，得到 O(M^{1/3+ε}N³)=O(M^εN^{11/3})。每个候选对每对素数的 χ 乘积绝对值≤1，故这也是平均绝对误差。注意无需假设所有删除分支的相关为正（重复端点分支未必正）；已直接控制绝对质量。根重合必为平方，因为 D=(2z−q)²\>0 且奇偶条件正确，恢复根均在区间内。所有重叠只影响上界。  
因此可在误差 N^{11/3+o(1)} 内使用完整四端点乘积，这正是之后 Fourier 展开能够闭合的重要净化。

三、精确 Fourier 化（保留整数整除及区间约束）  
定义 B\_q=min(q−2L,2H−q)²，c\_q=q(q²+4κ)，r\_q=q(q²+κ)（取模3q）。在 d\>0 下：  
q\|d、D∈Z\_{\>0}、D≡q² mod4、D≤B\_q  
当且仅当  
d≡r\_q mod3q，且 d∈I\_q=\[max(1,⌊c\_q/4⌋+1),⌊(c\_q+3qB\_q)/4⌋\]∩Z。  
证明：令 d=qj，4j−q²−4κ=3D；要求 D≡q² mod4 等价 4j−q²−4κ≡3q² mod12，即 j≡q²+κ mod3。正性与上界给出上述整数区间。反向也成立。空区间定义为零。  
当 (3q,m)=1，χ\_m(D)=χ\_m(3q)χ\_m(4d−c\_q)。定义  
G(d)=\#{(x₁,x₂,x₃,y)∈U⁴:F(x₁)+F(x₂)+F(x₃)−F(y)=d}，  
A\_q(m)=1\_{(3q,m)=1} Σ\_d G(d)1\_{I\_q}(d)1\_{d≡r\_q mod3q}χ\_m(3q)χ\_m(4d−c\_q)。  
则放宽的 DSJC=avg\_m Σ\_{q∈U+U} A\_q(m)。  
取固定整数周期 J≫\_P M³，足以使 G 支持和全部 I\_q 落在 (−J/2,J/2) 内。区间 Fourier 展开 1\_{I\_q}(d)=Σ\_{t mod J} b\_q(t)e(td/J)，Σ\_t \|b\_q(t)\|≪log J；由几何级数及 Σ1/t 得到，常数不依赖 q。整除 Fourier 展开  
1\_{d≡r\_q mod3q}=(1/(3q))Σ\_{b mod3q}e(b(d−r\_q)/(3q))。  
本原二次特征 χ\_m（m 为不同奇素数乘积）满足  
χ\_m(v)=τ(χ\_m)^{-1}Σ\_{a mod m,(a,m)=1}χ\_m(a)e(av/m)，\|τ\|=√m。  
从而将 Gauss 展开、同余展开和区间展开代入，四端点和完全因式分解为 T(θ)^3 overline{T(θ)}，其绝对值为 \|T(θ)\|⁴；θ=t/J+b/(3q)+4a/m。全部 q 与 b 相位保留在精确等式中：  
A\_q(m)=1\_{(3q,m)=1}χ\_m(3q)/(3q τ(χ\_m))  
 · Σ\_t b\_q(t) Σ\_{b mod3q}e(−br\_q/(3q)) Σ\_{a mod m}χ\_m(a)e(−ac\_q/m) T(θ)^3 overline{T(θ)}。  
χ\_m(a)=0 在非单位处。符号/相位可直接检查；没有把 T³overline T 错当成 \|T\|⁴ 的等式，只在绝对值估计使用后者。  
接着得到关键均匀矩估计：  
sup\_{θ₀∈R} avg\_m (1/m)Σ\_{a mod m}\|T(θ₀+4a/m)\|⁴ ≪\_{P,ε} M^ε N²。事实上对每个 θ₀，展开四次矩，正交要求 Δ=F(u₁)+F(u₂)−F(u₃)−F(u₄)≡0 mod m。上界可抛弃相位。Δ=0 的有序四元组至多 M^εN²（两项和除数界）；Δ≠0 的高度≪\_P M³，一个 Δ 仅可被 O\_P(1) 个 \[N,2N\] 素数整除（M≍N²），所以每个四元组命中 O\_P(1) 有序素数对，平均 O(N⁴/K²)≪N²log²N。此证明甚至允许 θ₀ 随 m 变化，只要取绝对值后按同一非负碰撞计数上界。4 与 m 互素，故正交有效。  
于是 avg\_m (1/√m)Σ\_a\|T(θ₀+4a/m)\|⁴≪M^εN³。这个估计只用真实三次两项和除数界与双素数共整除，不是 W₂ 大筛。  
对固定 q，在展开式中取绝对值，b 共有3q个、权重1/(3q)；t 的 L¹ 权重为 O(log M)。忽略 (3q,m)=1 仅用于非负上界。故  
avg\_m \|A\_q(m)\|≪\_{P,ε} M^εN³。  
定义重纤维集合 Q\_H={q∈U+U:W\_q\>N^{13/4}}。由 ΣW\_q≪M^εN⁴，\|Q\_H\|≪M^εN^{3/4}，所以  
avg\_m Σ\_{q∈Q\_H}\|A\_q(m)\|≪M^ε N^{15/4}。  
此为接口 B，不假定 q 代表端点对有高重数，只按本轮真实整除候选质量分层。

四、约分分母联合净化（接口 C）  
在 b/(3q) 中取约分分母 s=3q/gcd(b,3q)，b=0 时 s=1。Ramanujan 和 c\_s(v)=Σ\_{1≤b≤s,(b,s)=1}e(bv/s)=Σ\_{d\|gcd(s,v)}d μ(s/d) 是整数，故  
1\_{d≡r\_q mod3q}= (1/(3q))Σ\_{s\|3q} c\_s(d−r\_q)。  
定义低/高分母核  
L\_q(d)=(1/(3q))Σ\_{s\|3q,s≤S} c\_s(d−r\_q)，  
H\_q(d)=1\_{d≡r\_q mod3q}−L\_q(d)。  
注意 L\_q,H\_q 不一定非负，不能把低/高频分量误作候选五元组子集；二者之和逐整数等于原同余指示。对任意与 m 无关的 q 子集 Q\_0⊆U+U（例如轻纤维），定义 A\_q^lo(m) 将 A\_q(m) 中同余指示替为 L\_q，A\_q^hi 替为 H\_q。  
通过第三节均匀矩估计，对每个约分分数 b/s，贡献绝对均值≪M^εN³/(3q)（区间 Fourier L¹ 对数已吸收）。  
全局求和：  
avg\_m Σ\_{q∈Q\_0}\|A\_q^lo(m)\|≪M^εN³ Σ\_{q≤2H} (1/(3q))Σ\_{s\|3q,s≤S}φ(s)  
≪M^εN³ Σ\_{s≤S} φ(s) (log(2H)/s)  
≪M^εN³ S。  
第二步因 s\|3q 等价 q 是 s/gcd(s,3) 的倍数，调和级数给出≤O(log M/s)，且 gcd(s,3)≤3。即使 \|U+U\|≈M≈N²，也不再损失 \|U+U\|；这是约分分母复用带来的全局耦合。  
取 S=⌊N^{3/4}⌋，得到 N^{15/4}。特别地所有 q≤S/3 的完整纤维已经被此分量覆盖。  
最终冻结余项：  
R\_high,light \= avg\_{p≠p'} Σ\_{q∈U+U: W\_q≤N^{13/4},(3q,pp')=1}  
 Σ\_{d∈I\_q} G(d) H\_q(d) χ\_{pp'}(3q)χ\_{pp'}(4d−c\_q)。  
综合 A/B/C，DSJC\_clean=R\_high,light+O(M^εN^{15/4})。原 DSJC 已除去 (3q,m)\>1；恢复该异常 O(M^ε N³)。此关系是有符号等式带绝对误差，不是通过未知目标做循环估计。只有这个高分母轻纤维余项仍需控制；目前未获得其固定幂次上界。

五、Gate 2：精确整数对抗实验（本轮实际执行）  
Python 直接使用整数 Counter 计算 G(d)，以 Ramanujan 整数公式和 Fraction 完整分解低/高分母，Legendre 使用 pow(a,(p−1)//2,p)。对于每个 q，断言低高分量分子和等于 3q 倍真实整除相关；逐 d 校验 D 的正性、奇偶、范围和特征恒等式。另用有序四元组 × q 完全独立枚举，核对净化质量以及放宽与净化误差；对全部轻纤维严格断言 heavy+lightlow+lighthigh=Cfull。L0 非零三次差值支持 D\_\* 另行统计 E(D\_\*)、3\|D\_\*\|²−3\|D\_\*\|、非平凡剩余。  
n=12,18；每个 n 有连续区间、共同缩放、gcd=1 的缩放加离群点、固定种子随机、临界高度高位区间、一般三次（F=u³+15u）；另有 n=18 的显式等三次和构造。共13个完整构型。输出字段 floor\_low\_light 和 floor\_high\_light 是精确 Fraction 除以素数对数之后的整数下取整，不是浮点近似；计算过程中保留全部分数并断言恒等式。K=4 仅为小规模测试，无法据此判定渐近抵消。比如 N=18 的 scaled：W=139606，Wmax=37043，clean=1538，full=51716/3，低轻=179（下取整），高轻=14595（下取整），重纤维=14783/6；原 DSJC\_clean 与放宽后的 full 有显著有限尺度差异，不能隐去重复端点分支。高位区间 clean=0 而 full 很大，说明放宽产生的退化项确实需要第二节严格证明，不能用实测认为可忽略。  
Gate 2：分解、净化与整除恒等式精确测试全部通过；高分母余项尚未被证明，小样本不能证明候选，也不能据此宣布整体门2通过。输出的 W\_square 为放宽候选平方质量，不是 E₃。  
另请注意此前 Round 1 已审计的 W₂ 反例不再作为本轮分析工具。本轮证明和实验均未使用 W₂。

六、继续尝试闭合高分母：直接逐项 Gauss/Weil 绝对值预算的严格 N⁴ 壁垒  
第三节展开的自然做法是对全部 a,b,t,q 取绝对值，再利用双素数矩估计。下面证明即便每个局部估计达到其真实尺度，这个预算仍不能获得全局固定幂次节省，且障碍落在高分母轻纤维之内，不是 W₂ 路线的重复。  
令 N 沿大素数趋于无穷，P=X³，U=N\[1,N\]⊂\[1,N²\]。取 q=Nq₀，其中 q₀∈\[N/2,N) 为素数，q₀≠3。此 q∈U+U。由 q\|d 及齐次性 d=N³d₀，必有 q₀\|d₀。固定三个左端点对应的原始 i∈\[1,N\]，右端点 j 满足 j³≡常数 mod q₀，至多3个剩余类，各至多2个 j（q₀≥N/2）。所以 W\_q≤6N³\<N^{13/4}（N 足够大），全部是轻纤维。q≍M；B\_q≍M²，I\_q 长度≍M³，故取固定 J≍M³ 足够大时 b\_q(0)=\|I\_q\|/J≍1。高分母包含 s=3q 的所有既约 b，且 φ(3q)/(3q)≫1（q₀,N 均素数）。q 有 ≍N/log N 个。  
需要下界每个频率格点的非负绝对预算。对任意 θ₀，  
avg\_{m:(3q,m)=1}(1/m)Σ\_{a mod m}\|T(θ₀+4a/m)\|² ≥ N−O(log²N+N/K)；  
这里 avg 仍以全 K(K−1) 归一化，排除含 q 的至多 O(K) 个素数对损失 O(N/K)，对非零两值差 Δ=F(u)−F(v) 最坏取负号，能被 O(1) 个素数对整除，合计 O(N²/K²)。F 单射保证对角为 N。  
非单位 a 的贡献也可控：若 p\|a，则 1/m Σ\_{a:p\|a}\|T(θ₀+4a/m)\|² ≤(1/p)\#{u,v:F(u)≡F(v) mod p'}。双池平均 ≤(1/N)(N+O(N²/K))≪log N，另一个 p'\|a 同理。因此仅单位 a 的平均二次矩仍 ≥N/2。  
对概率质量≤1的平均测度（素数对与 a/m），Cauchy–Schwarz 得  
avg\_{m:(3q,m)=1}(1/m)Σ\_{a∈(Z/m)^×}\|T(θ₀+4a/m)\|⁴ ≫N²。  
乘 √m≥N，说明 Gauss 展开取绝对值后每个既约 b 的真实非负预算 ≫N³。现在只取 t=0（绝对权重 ≍1）、s=3q 的 b（总权重 ≍1），对上述全部轻 q 求和：  
avg\_m Σ\_{q light} \[1\_{(3q,m)=1}\|b\_q(0)\|/(3q√m)\] Σ\_{b:(b,3q)=1} Σ\_{a:(a,m)=1}\|T(b/(3q)+4a/m)\|⁴ ≫ N⁴/log N。  
这是实际 cubic U 的非负 Fourier 绝对预算下界，不是 DSJC 或 R\_high,light 自身的下界。故单靠 Gauss 完全和的 √m 界、逐 q/b/a 绝对值及四阶矩（即使精确）无法严格突破 N⁴；必须利用 a,b,q 的符号相位联合抵消。此失败路线到此终止。核心 R\_high,light 仍未被反例否定，保留 DSJC 路线，不擅自声称 rank-gap 已研究或已解决。

七、Gate 3 / 审计提交  
结构保真：F 真三次、U 任意、q∈U+U、d\>0、精确整除和几何区间均保留；互异过滤唯一放宽项由第二节无条件绝对误差恢复。恢复根不必属于 U 的原 DSJC 上界放宽保持不变。没有固定普通和、没有假定独立素数、没有假定 q 均匀；显式利用不同素数对共同整除非零真实三次差。低/高分母均为有符号 Fourier 分量；不存在将负量误当成候选质量的推导。  
拟提交审计候选节点：  
WinA\_R2\_DegenerateRecoveryStrip：O(M^ε N^{11/3})，无条件（依赖统一平面曲线界）；  
WinA\_R2\_FixedQ\_GaussPool：avg\|A\_q\|≪M^εN³，无条件；  
WinA\_R2\_ReducedDenominatorStrip：avg Σ\|A\_q^lo\|≪M^εN³ S，无条件；  
WinA\_R2\_HeavyFiberStrip：重阈值 N^{13/4} 联合相关≪M^εN^{15/4}，无条件；  
WinA\_R2\_AbsoluteGaussBarrier：真实缩放区间上高分母轻纤维绝对预算≳N⁴/log N，无条件，建议登记具体死路；  
WinA\_R2\_HighDenominatorLightSigned：R\_high,light≪M^εN^{15/4}，未证明 candidate。  
本轮已读 THEOREMS.json，但该次取回版本未列出全部 Round 1 推广，依 SESSION\_SYNC 第4节为 Round 1 审计依据；未对 DEPENDENCIES.json 做完整五问核验，不将任何新节点自行升级 verified。全局 Gate 1 与 Gate 2 均只针对已完成剥离及条件消费；完整 DSJC 未证明，尚无无条件八阶矩指数突破。  
来源：DISPATCH\_HUB https\://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit  
BOOTSTRAP\_L0.md https\://docs.google.com/document/d/1siWA7\_99MHdIR7QOhVlJIyRFcU98BqSZsO79suJjwDA/edit  
DEAD\_ENDS.md https\://docs.google.com/document/d/1-K\_p4tEUjA4fCaOHI-TRPEUTTx0w7JMm39gcB\_qqj9g/edit  
SESSION\_SYNC\_20261201.md https\://docs.google.com/document/d/1j7OZQMR4gdXF2bWi1lI1ulxN7eb3movnEwe2ReDQjEQ/edit

八、完整本轮实际运行 Python 源码  
\# round2\_dsjc.py  
from collections import Counter  
from fractions import Fraction as Q  
from math import gcd,isqrt  
from itertools import product  
from bisect import bisect\_left,bisect\_right  
from random import Random

def primes(a,b):  
    return \[p for p in range(max(5,a),b+1) if all(p%d for d in range(2,isqrt(p)+1))\]  
def divs(n):  
    return sorted({v for d in range(1,isqrt(n)+1) if n%d==0 for v in (d,n//d)})  
def mobius(n):  
    s=1  
    for p in range(2,isqrt(n)+1):  
        if n%p==0:  
            n//=p;s=-s  
            if n%p==0:return 0  
    return \-s if n\>1 else s  
def ram(s,t):  
    return sum(d\*mobius(s//d) for d in divs(gcd(s,t)))  
def chi(a,p):  
    v=pow(a%p,(p-1)//2,p)  
    return \-1 if v==p-1 else v

def calc(A,k,name):  
    A=sorted(set(A));n=len(A);L,H=A\[0\],A\[-1\];F=lambda x:x\*\*3+k\*x  
    V=list(map(F,A));assert len(set(V))==n and min(V)\>0  
    ps=primes(n,2\*n);K=len(ps);assert K\>=2  
    den=K\*(K-1);S=isqrt(isqrt(n\*\*3))  
    R=Counter(x+y for x in V for y in V);D=Counter(x-y for x in V for y in V)  
    g=Counter()  
    for x,a in R.items():  
        for y,b in D.items():g\[x+y\]+=a\*b  
    vals=sorted(g);Cfull=0;Clow=Q(0);Chigh=Q(0);W=0;Wmax=0;heavy=0;numq=0;lightlow=Q(0);lighthigh=Q(0)  
    Wsquare=0;Clean=0;Bad=0;cleanW=0  
    qs=sorted({x+y for x in A for y in A})  
    for q in qs:  
        B=min(q-2\*L,2\*H-q)\*\*2;c=q\*(q\*q+4\*k)  
        lo=max(1,c//4+1);hi=(c+3\*q\*B)//4;mod=3\*q;r=q\*(q\*q+k)%mod  
        ss=\[s for s in divs(mod) if s\<=S\];p0=\[p for p in ps if gcd(p,mod)==1\]  
        f=ln=hn=wq=0  
        for d in vals\[bisect\_left(vals,lo):bisect\_right(vals,hi)\]:  
            z=3\*q\*(4\*d-c);chs=\[chi(z,p) for p in p0\];v=sum(chs)\*\*2-sum(x\*x for x in chs);wt=g\[d\]  
            l=sum(ram(s,d-r) for s in ss);h=mod\*int((d-r)%mod==0)-l  
            ln+=wt\*v\*l;hn+=wt\*v\*h  
            if (d-r)%mod==0:  
                disc=(4\*(d//q)-q\*q-4\*k)//3  
                assert 0\<disc\<=B and (disc-q\*q)%4==0  
                assert all(chi(z,p)==chi(disc,p) for p in p0)  
                f+=wt\*v;wq+=wt  
                t=isqrt(disc)  
                if t\*t==disc:Wsquare+=wt  
        assert ln+hn==mod\*f  
        Cfull+=f;Clow+=Q(ln,mod);Chigh+=Q(hn,mod);W+=wq;Wmax=max(Wmax,wq);numq+=bool(wq)  
        if wq\*\*4\>n\*\*13:heavy+=f  
        else:lightlow+=Q(ln,mod);lighthigh+=Q(hn,mod)  
    for x1,x2,x3,y in product(A,repeat=4):  
        d=F(x1)+F(x2)+F(x3)-F(y)  
        if d\<=0:continue  
        for q in qs:  
            if d%q:continue  
            z=4\*(d//q)-q\*q-4\*k  
            if z\<=0 or z%3:continue  
            k0=z//3  
            if (k0-q\*q)%4 or k0\>min(q-2\*L,2\*H-q)\*\*2:continue  
            a=\[chi(k0,p) for p in ps if gcd(p,3\*q)==1\];v=sum(a)\*\*2-sum(t\*t for t in a)  
            if len({x1,x2,x3,y})\<4 or k0 in \[(2\*t-q)\*\*2 for t in (x1,x2,x3,y)\]:Bad+=1  
            else:Clean+=v;cleanW+=1  
    assert Clow+Chigh==Cfull and cleanW+Bad==W  
    assert lightlow+lighthigh+heavy==Cfull and abs(Cfull-Clean)\<=den\*Bad  
    DS={x-y for x in V for y in V if x\!=y};ell=len(DS);ss=Counter(x+y for x in DS for y in DS)  
    et=sum(v\*v for v in ss.values());tr=3\*ell\*ell-3\*ell;assert et\>=tr  
    print(name,'N',n,'S',S,'K',K,'q',numq,'W',W,'Wmax',Wmax,'square',Wsquare,'bad',Bad,'clean',Q(Clean,den),'full',Q(Cfull,den),'floor\_low\_light',lightlow//den,'floor\_high\_light',lighthigh//den,'heavy',Q(heavy,den),'E\_D',et,'triv',tr,'res',et-tr,flush=True)

if \_\_name\_\_=='\_\_main\_\_':  
    eta=Q(1,4);assert Q(3)+Q(3,4)==4-eta and Q(11,3)\<4-eta  
    print('ledger low/heavy',4-eta,'degenerate',Q(11,3),'conditional E3',4-eta,'conditional E4',6-eta,flush=True)  
    for n in (12,18):  
        rng=Random(827+n)  
        for a,k,name in \[(list(range(1,n+1)),0,'interval'),(\[n\*x for x in range(1,n+1)\],0,'scaled'),(\[n\*x for x in range(1,n)\]+\[n\*n-1\],0,'scaled\_gcd1'),(rng.sample(range(1,n\*n+1),n),0,'random'),(list(range(n\*n-n+1,n\*n+1)),0,'high'),(\[3\*x+2 for x in rng.sample(range(1,n\*n+1),n)\],15,'general')\]:calc(a,k,name)  
    calc(\[1,2,3,4,6,10,12,15,16,20,24,30,32,40,48,60,64,80\],0,'taxicab')

九、真实 stdout（2026-12-01 本轮实际执行；python /mnt/data/round2\_dsjc.py \| tee /mnt/data/round2\_dsjc\_stdout.txt）  
ledger low/heavy 15/4 degenerate 11/3 conditional E3 15/4 conditional E4 23/4  
interval N 12 S 6 K 4 q 21 W 5839 Wmax 714 square 4935 bad 5017 clean 188 full 13354/3 floor\_low\_light 778 floor\_high\_light 3672 heavy 0 E\_D 188536 triv 48768 res 139768  
scaled N 12 S 6 K 4 q 21 W 23622 Wmax 6229 square 5652 bad 11958 clean 105 full 25189/6 floor\_low\_light 73 floor\_high\_light 3405 heavy 2159/3 E\_D 188536 triv 48768 res 139768  
scaled\_gcd1 N 12 S 6 K 4 q 31 W 19937 Wmax 5588 square 5151 bad 10799 clean 88 full 24047/6 floor\_low\_light 64 floor\_high\_light 3289 heavy 1960/3 E\_D 169748 triv 51876 res 117872  
random N 12 S 6 K 4 q 66 W 5421 Wmax 270 square 4359 bad 4857 clean 4 full 6905/2 floor\_low\_light 84 floor\_high\_light 3368 heavy 0 E\_D 123156 triv 51876 res 71280  
high N 12 S 6 K 4 q 21 W 4356 Wmax 396 square 4356 bad 4356 clean 0 full 3861 floor\_low\_light 25 floor\_high\_light 3835 heavy 0 E\_D 126900 triv 51876 res 75024  
general N 12 S 6 K 4 q 61 W 5245 Wmax 217 square 4356 bad 4765 clean \-16 full 10687/3 floor\_low\_light 19 floor\_high\_light 3543 heavy 0 E\_D 123156 triv 51876 res 71280  
interval N 18 S 8 K 4 q 33 W 25698 Wmax 2559 square 17784 bad 18612 clean 988 full 100493/6 floor\_low\_light 2667 floor\_high\_light 14081 heavy 0 E\_D 1419590 triv 265518 res 1154072  
scaled N 18 S 8 K 4 q 33 W 139606 Wmax 37043 square 20535 bad 51346 clean 1538 full 51716/3 floor\_low\_light 179 floor\_high\_light 14595 heavy 14783/6 E\_D 1419590 triv 265518 res 1154072  
scaled\_gcd1 N 18 S 8 K 4 q 49 W 123922 Wmax 34032 square 20022 bad 48406 clean 1489 full 17218 floor\_low\_light 180 floor\_high\_light 16198 heavy 5035/6 E\_D 1238062 triv 265518 res 972544  
random N 18 S 8 K 4 q 146 W 21515 Wmax 498 square 15699 bad 17639 clean 76 full 25573/2 floor\_low\_light 145 floor\_high\_light 12640 heavy 0 E\_D 720630 triv 279990 res 440640  
high N 18 S 8 K 4 q 33 W 15606 Wmax 918 square 15606 bad 15606 clean 0 full 14484 floor\_low\_light 53 floor\_high\_light 14430 heavy 0 E\_D 750582 triv 279990 res 470592  
general N 18 S 8 K 4 q 152 W 20830 Wmax 459 square 15682 bad 17380 clean \-22 full 81041/6 floor\_low\_light 42 floor\_high\_light 13464 heavy 0 E\_D 720630 triv 279990 res 440640  
taxicab N 18 S 8 K 4 q 90 W 40651 Wmax 2139 square 18192 bad 25765 clean 903 full 33103/2 floor\_low\_light 1553 floor\_high\_light 14997 heavy 0 E\_D 786102 triv 279990 res 506112  
\--- END STDOUT \---  
报告完毕：剥离接口和绝对值壁垒提交审计，保留有符号高分母轻纤维余项为唯一未证明的新接口。  
