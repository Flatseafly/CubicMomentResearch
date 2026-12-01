Round 3 — Window B / Track B (Frozen\_5b31165d)  
ISO timestamp: 2026-12-01T08:52:00Z (2026-12-01T16:52:00+08:00)  
状态：CANDIDATE。局部正核与真实端点反相关引理；全局六素数靶心仍 OPEN。未证明原始能量界或其反例。  
标题：真实立方弦模数上的六素数补全正交性、Eisenstein 二次因子反相关，以及互易谱正核的闭合缺口

0\. 调度、读取和范围  
严格执行 DISPATCH\_HUB Round 3 的 Window B 路径 (1)：剥离 \|n\|≤N^{26/25} 后，控制六互异素数近关系 C₆^{\>N^{26/25}}。不转向 Markoff，不重复 D\_box、任何标量松弛或 B\_R(u) 直接插入 C₆^{loc}，不使用有限素数池或比例池证明。  
本轮重新完整读取 DISPATCH\_HUB、BOOTSTRAP\_L0.md、DEAD\_ENDS.md、SESSION\_SYNC\_20261201.md、SUBPROBLEM\_FROZEN.md。SESSION\_SYNC 的 Round 2 审计提升 B\_ActualChordAveragedSquareWindow、B\_SixPhaseActualChordStrip、B\_SixPrimeSmallPrimitiveNumeratorStrip；DEAD\_ENDS 明确封存 C₆^{loc} 的 7.7684 指数路径，本报告完全不使用该界。THEOREMS.json、DEPENDENCIES.json 仍为较早的原始快照，未体现 SESSION\_SYNC 的全部提升；已实际读取所提供的快照和 EXPONENTS.py，但不自行同步核心数据库。Round 3 调度与同步文件优先确定当前任务。  
原文来源：  
DISPATCH\_HUB https\://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit  
BOOTSTRAP\_L0 https\://docs.google.com/document/d/1siWA7\_99MHdIR7QOhVlJIyRFcU98BqSZsO79suJjwDA/edit  
DEAD\_ENDS https\://docs.google.com/document/d/1-K\_p4tEUjA4fCaOHI-TRPEUTTx0w7JMm39gcB\_qqj9g/edit  
SESSION\_SYNC https\://docs.google.com/document/d/1j7OZQMR4gdXF2bWi1lI1ulxN7eb3movnEwe2ReDQjEQ/edit  
SUBPROBLEM\_FROZEN https\://docs.google.com/document/d/16ioUsiK0\_Klc1nFPhMy-E\_Ck7P84-Qin3kD5uiymg98/edit  
THEOREMS https\://drive.google.com/file/d/1ifnULu15VTLXhG4RAxEBNtSAIxzAJLPm/view  
DEPENDENCIES https\://drive.google.com/file/d/1A4u-hxnsfzXpRVMTymwTZlHLdzRk\_V0n/view  
EXPONENTS https\://drive.google.com/file/d/1gK848VMSQWwb\_PLL6lR38msnzIyZq\_TP/view

本轮核心结论：当真实长弦 \|x³−y³\|\>V≈N^{263/60} 时，每一个固定三频率的全部六素数近关系补全，在该弦所给的整数模数上具有完全互异的互易剩余类。短弦的物理六阶矩贡献至多 N^{89/60}；真实二次因子 σ=x²+xy+y² 则允许在所有弦上建立加权 Gram 正核反相关。由此构造满足门 1 指数的正 Fejér 核上界（6.0997 及 6.093033...），但尚不能从原始大值谱条件推出所需正核质量下界。此缺口不可隐去；以下明确给出代数障碍和下一接口。

1\. 自包含冻结定义与门 1 预账本  
M≍N², B₀=N^{39/20}, H=N^{503/300}, Q≍N^{1/3}, m≍N^{2/3}, S=Qm(m−1)≍N^{5/3}。A=⊔\_j A\_j⊂\[B₀,M\]∩Z，\|A\_j\|≤m，diam(A\_j)≤H；物理窗口可任意重叠，端点位置不统一。  
定义 f(d)=Σ\_j \#{(x,y)∈A\_j²:x≠y, x³−y³=d}，s=Σ\_d f(d)≤S，f 对称。仓库 off-diagonal r 对应 f。若使用完整自相关 r\_full=n₀δ₀+f，n₀=Σ\_j\|A\_j\|≲N；L⁴ 三角不等式允许在临界反设下忽略该对角项。  
令 D=ceil(3M²H)，对实际弦 3B₀²≤\|d\|≤D。由 d=h(3y²+3hy+h²)，h=x−y\|d，固定 h 至多两个 y，故 \|\|f\|\|∞≪\_ε M^ε。  
P={2H≤p≤4H:p≡2 mod 3}，K≍H/log H。令 δ=1/10000，α=1/1000，ℓ=99/10000，t=503/300+ℓ=50597/30000。Round 1 已审计提取：E(f)≥N^{5−δ} ⇒ 有 P'⊂P，K'≍K，每个 p∈P' 选 L≍N^ℓ 个非零频率 Λ\_p，\\hat f\_p(a)≥SN^{-α}。Ω={a/p:p∈P',a∈Λ\_p}，T=K'L≍N^{t}/log N。取 e(t)=exp(2πit)，ν(d)=T^{-1}Σ\_{θ∈Ω}e(dθ)。Jensen 给出  
(1) A₆=Σ\_d f(d)\|ν(d)\|⁶≥SN^{-6α}≍N^{2491/1500}.  
因 \|\\hat f\_p(a)\|≤s，高能量时 s≥S N^{-α}，足以处理不满块情况。  
Round 1 平滑近关系、重复素数剥离及 Round 2 小本原分子剥离给出  
(2) C₆^{\>N^{26/25}}≫N^{30517/5000−o(1)}=N^{6.1034−o(1)}。  
C₆ 计有序六频率、素数两两互异、θ=Σ\_{i≤3}a\_i/p\_i−Σ\_{i≥4}a\_i/p\_i mod 1，取中心化代表 θ=n/(p₁⋯p₆)∈\[−1/(2D),1/(2D)\]，gcd(n,p₁⋯p₆)=1。保留 \|n\|\>N^{26/25} 的关系，记集合 C。  
取 P\_max 为池中最大三个素数的乘积，V=P\_max²/D≲H⁶/D≍N^{263/60}，即 4.383333...。  
门 1 预定局部指数：  
短弦数 ≤N^{1+263/60−39/10}=N^{89/60}，物理 A₆ 下界余量 2491/1500−89/60=133/750。  
长弦互易正核质量上界 T³ N^{26/25}：指数 60997/10000=6.0997，余量 37/10000。  
二次因子正核质量上界 T³ N^{29/60+11/20}：指数 182791/30000=6.093033333...，余量 311/30000。  
以上分别是不同受限算子；除非得到正核质量下界，不能当作 C₆ 全局上界。

2\. 候选 B\_R3\_ActualLongChordStrip：全部近补全共享同一真实长弦  
定义有向真实边集合 E={(j,x,y):x,y∈A\_j,x≠y}。对于 e=(j,x,y)，令 h=x−y，σ=x²+xy+y²，d=hσ，u=\|d\|。全部 p∈P 均与 u、σ 互素。证明：立方在 F\_p 为双射；p\|d ⇒ p\|h，但 0\<\|h\|≤H\<p，矛盾。因 σ\|d，σ 也互素。这是由真实端点与短物理窗得到的性质，而非人为选择模数。  
短弦：\|d\|≤V ⇒ \|h\|≤V/(3B₀²)。对于每个真实 x，所属块唯一，至多 2 floor(V/(3B₀²)) 个整数 y；因此  
(3) Σ\_{0\<\|d\|≤V} f(d)≪N(1+V/B₀²)≪N^{89/60}=S N^{-11/60}.  
由 \|ν(d)\|≤1、(1)，  
(4) Σ\_{\|d\|\>V} f(d)\|ν(d)\|⁶≫SN^{-6α}。  
短弦在物理加权六阶矩中已被严格剥离。设 E\_long={e:\|d\|\>V}，s\_long=\|E\_long\|，则 s\_long≥SN^{-α}−O(N^{89/60})≫SN^{-α}，不会因块未满而失去非空性。这个剥离没有断言短弦与 C₆ 计数存在可直接替换的关系。

3\. 候选 B\_R3\_PrimitiveCompletionReciprocalInjection  
固定一个有序前三频率 τ=(a₁/p₁,a₂/p₂,a₃/p₃)，分母 D₀=p₁p₂p₃，固定分子 A/D₀=Σ\_{i≤3}a\_i/p\_i。若前三素数不互异，C 中无补全。将后三素数排序，视为一个无序补全 c（其频率随素数一起排序）；最多 3\! 种顺序。设补全素数积 P\_c=p₄p₅p₆，中心化近关系 θ\_c=n\_c/(D₀ P\_c)，其中  
n\_c≡A P\_c (mod D₀)，gcd(n\_c,D₀ P\_c)=1，\|n\_c\|≤D₀P\_c/(2D)，\|n\_c\|\>N^{26/25}。  
给定 n\_c,P\_c，缺失素数由唯一分解确定，频率模对应素数由 CRT 唯一确定：a\_i≡−n\_c (D₀P\_c/p\_i)^{-1} (mod p\_i)。故不同无序补全给出不同有理数 θ\_c。记补全集 C\_τ，b\_τ=\|C\_τ\|；C₆^{\>}=6Σ\_τ b\_τ，前提是前三有序、后三仅去掉排列（是的，六互异素数排除了相同补全项）。  
对两个补全 c,c' 定义  
(5) k(c,c')=(n\_c P\_{c'}−n\_{c'}P\_c)/D₀ ∈Z。  
D₀ 整除分子是因为 n\_c≡AP\_c mod D₀。若 c≠c'，则 k≠0，并且  
(6) \|k\|=P\_c P\_{c'}\|θ\_c−θ\_{c'}\|≤P\_cP\_{c'}/D≤V。  
对任何与全池素数互素的正整数 v，定义互易剩余类  
ρ\_v(θ\_c)=n\_c (D₀P\_c)^{-1} mod v。  
于是有精确等价  
(7) ρ\_v(θ\_c)=ρ\_v(θ\_{c'}) ⇔ v\|k(c,c')。  
证明：两侧同乘分母，得到 v\|(n\_cP\_{c'}−n\_{c'}P\_c)，而 gcd(v,D₀)=1。无需假设补全的两组三素数之间互异，也无需它们的乘积互素；这一点保证整个固定三频率纤维都可同时比较。  
结论 A：对每个真实长弦 u\>V，模 u 的映射 c↦ρ\_u(θ\_c) 是单射。由 (6)(7)，不同 c 若同余则 0\<\|k\|≤V\<u，矛盾。  
结论 B：对于任意真实 σ=x²+xy+y²，或任意实际弦 u，单个剩余类的补全数 ≤1+floor(V/v)（可放宽常数）。理由：同余意味着 v\|k，故不同 θ\_c 的实数距离≥v/P\_max²；全部 θ\_c 在长度 1/D 的同一实区间。取 v=σ≥3B₀²，得到统一上界  
(8) max\_b \#{c∈C\_τ:ρ\_σ(θ\_c)=b}≪1+V/σ≪N^{29/60}。  
这是真正将同块真实整数端点放进六互异素数补全关系的模数，而不是上一轮 B\_R(u) 的单频率窗插入。它控制同一固定三频率下的全部补全，允许任意大小的原始补全纤维。

4\. 候选 B\_R3\_EisensteinEndpointGramRepulsion：真实二次因子正核  
对 e=(j,x,y)∈E，σ\_e=x²+xy+y²。由 Eisenstein 环 Z\[ω\]（ω²+ω+1=0）范数 N(x−ωy)=σ\_e。Euclidean UFD 中每个范数等于整数 v 的元素整除 v（z·bar z=v）；每个有理素因子 p^a 贡献的环内除数数量 ≤(a+1)²（分裂、惰性或分歧三类；分歧时 2a+1≤(a+1)²），再乘 6 个单位。故 \#有序整数表示 (x,y) of σ\_e=v≤6τ(v)²≪M^ε，对实际端点当然仍成立。每对真实端点所属块唯一，不能再乘 Q。  
因此任意 0≠k、\|k\|≤V（或任何固定多项式高度），  
(9) \#{e∈E: σ\_e\|k}≪\_ε M^ε，  
因为枚举 σ\_e\|k 的正因数，然后用上述范数表示数；所有除数损失可由选择更小 ε 合并。对 u\_e=\|d\_e\| 也有同类结论（u\_e\|k 蕴含 σ\_e\|k）。此处真正使用二次范数生成和实际整数端点，不用任意测度的低倍增。  
定义对固定 τ 的归一化正半定矩阵  
(10) G\_τ(c,c')=(1/s)Σ\_{e∈E}(1/σ\_e)Σ\_{b mod σ\_e} e(b(ρ\_{σ\_e}(θ\_c)−ρ\_{σ\_e}(θ\_{c'}))/σ\_e)  
\=(1/s)Σ\_{e∈E} 1\_{σ\_e\|k(c,c')}.  
其对角项为 1；每一 e 的子矩阵是字符 Gram 矩阵、且逐项 0/1，故 G\_τ 非负且半正定。对 c≠c'，(6)(7)(9) 给 0≤G\_τ(c,c')≪M^ε/s。设 m\_{τ,e}(b)=\#{c∈C\_τ:ρ\_{σ\_e}(θ\_c)=b}，得到  
(11) (1/s)Σ\_{e∈E}Σ\_b m\_{τ,e}(b)² ≤ b\_τ \+ O\_ε(M^ε b\_τ²/s).  
更精确，非对角重复数的平均 ≤M^ε b\_τ(b\_τ−1)/s。对任意系数 z\_c∈C，  
\|z\*(G\_τ−I)z\|≪M^ε b\_τ/s ·\|\|z\|\|₂²  
（由逐项界和 Cauchy-Schwarz，或行和界）。即在 b\_τ≪s N^{-γ} 的轻纤维内，真实二次因子字符向量几乎正交，误差 O(M^ε N^{-γ})。例如 b\_τ≈N^{1.0437}（只是目标 C₆/T³ 的平均指数，绝不能当成全部纤维的一致界），由于 s≥SN^{-α}，误差指数 ≤1.0437−5/3+0.001=−0.6219666...。  
对真实长弦模数 u\_e，定义同样 Gram 矩阵并平均于 E\_long，由结论 A 它精确等于 I，完全不受纤维大小限制。此正核反相关是实际端点同余约束的直接结果；它给出 Bessel/Gram 接口，但未自动提供与高幅值 \\hat f\_p(a) 的测试向量关联。

5\. 真实端点上的两套正 Fejér 核：通过门 1 的定量上界  
定义归一化 Fejér 核 F\_R(z)=R^{-2}\|Σ\_{k=0}^{R−1}e(kz)\|²≥0，≤1。对整数模数 v，1≤R≤v，任意实数中心 φ，  
(12) Σ\_{b=0}^{v−1} F\_R(b/v−φ)=v/R。  
证明：展开双和，求 b 的指数和，仅 k=l 的 R 项保留。此等式精确，对移动中心亦成立。  
长弦核：对每个 e∈E\_long 取 R\_e=ceil(u\_e/N^{26/25})，则 1≤R\_e≤u\_e。任意可依赖 τ,e 的中心 φ\_{τ,e}，定义  
(13) K\_long=(6/s\_long) Σ\_{e∈E\_long}Σ\_τ Σ\_{c∈C\_τ} F\_{R\_e}(ρ\_{u\_e}(θ\_c)/u\_e−φ\_{τ,e}).  
由单射及 (12)，每一 τ,e 的内和 ≤u\_e/R\_e≤N^{26/25}。因此  
(14) K\_long≤6 T³ N^{26/25}≪N^{6.0997+o(1)}。  
亦可用任意非负权重 W\_{τ,e} 在 Z/u\_e 上，满足 Σ\_b W\_{τ,e}(b)≤N^{26/25}。硬剩余类窗口或不连续任意集合均包括，不能依赖补全 c 来选择中心。  
二次因子核：对全部 e∈E 取 R'\_e=ceil(σ\_e/N^{11/20})。定义  
(15) K\_sigma=(6/s) Σ\_{e∈E}Σ\_τΣ\_{c∈C\_τ} F\_{R'\_e}(ρ\_{σ\_e}(θ\_c)/σ\_e−φ'\_{τ,e}).  
由 (8)(12)，每个内和 ≪N^{29/60} N^{11/20}，故  
(16) K\_sigma≪T³ N^{29/60+11/20}≪N^{6.093033333...+o(1)}。  
两种上界严格低于目标，且都是非负、带有真实端点的完整六素数补全加权计数。若能由高能量反设证明以下任一条件，即关闭 Track B：  
(17a) 存在允许的中心，使 K\_long≫M^{-ε}N^{-κ} C₆^{\>}, κ\<37/10000；  
(17b) 存在允许的中心，使 K\_sigma≫M^{-ε}N^{-κ} C₆^{\>}, κ\<311/30000。  
这是本轮新的精确条件化闭合接口，而不是已证结论。若能迫使上述核捕获固定比例的残差，则自动矛盾。即使核中心任意依赖前三频率与真实端点，(14)(16) 仍成立；真正缺的是从原始高谱到互易剩余类低复杂度的下界，而非正核上界。没有用虚构标量松弛来论证。

6\. 正核转移的代数障碍：为何 (17) 还没有证明  
对于任意真实 u=\|x³−y³\| 和六频率关系 θ\_c，定义互易变换后的频率  
θ\_c^{(u)}=Σ\_{i≤3} a\_i \\bar u\_{p\_i}/p\_i−Σ\_{i≥4} a\_i \\bar u\_{p\_i}/p\_i mod 1，  
其中 \\bar u\_p 是模 p 逆元。若 θ\_c^{(u)}=v\_c/(D₀P\_c) mod 1，则 u v\_c≡n\_c mod D₀P\_c。于是由精确有理数恒等式  
(18) θ\_c^{(u)}≡θ\_c/u−ρ\_u(θ\_c)/u mod 1。  
因此 e(uθ\_c)=e(u² θ\_c^{(u)}), 而 \\\|u θ\_c^{(u)}\\\|=\\\|θ\_c\\\|。对真正的近关系，互易相位距其对应网格点 −ρ\_u/u 至多 1/(2Du)。然而物理加权高谱信息只直接控制倍频 u²，近关系条件只直接控制倍频 u；两者均对 θ\_c^{(u)}→θ\_c^{(u)}+j/u 不变。它们没有点态地区分 u 个互易剩余类。  
这一代数事实可用精确非负核恒等式表示。对任意正整数 R,u，  
(19) F\_R(u t)=Σ\_{j=0}^{u−1} F\_{Ru}(t−j/u)。  
展开 Fejér Fourier 系数：求 j 后仅 k≡0 mod u 的谐波保留，系数恰变成 F\_R(u t) 的系数。原近关系上 F\_R(θ\_c) 对适当 R≤D 可给常数正下界，但 (19) 要付出所有 u 个网格中心；在整数网格上其质量为 u。不能仅凭 F\_R(u θ\_c^{(u)}) 大就选出某个低复杂度互易中心，或者将 (14) 的 N^{26/25} 预算无损赋给整个梳状核。若在本轮长弦注入界中支付 u 个中心，即使取 u 的最低长弦量级 N^{263/60}，T³ u 的指数也已达到 5.0597+4.383333...=9.443033...，远超过 6.1034。  
注意这不是声称真实 Ω 可以任意执行上述网格平移；它仅证明某个点态推理所使用的两个相位信息无法区分这些网格类，且直接梳状核分解不能通过门 1。未构造标量反例，更未构造满足真实高能量反设的反例。跨多个真实端点的非线性相互制约可能正是突破 (17) 的所在，但需要另外证明，不能用代数不变性断言整个路径必死。  
同样，Gram 正交 (10)–(11) 只提供上界/近正交；若以集中在 b=0 的测试向量使所有字符相关，归一化范数成本随模数 v 增长，不能免费应用 Bessel 压低 b\_τ。缺的是由实际谱大值强制的低范数测试向量。明确禁止把正核上界误当成对整个 C₆ 的上界。

7\. 精确整数 Python 执行及门 2  
完整代码与实际 stdout 见附录。已实际运行云盘 EXPONENTS.py 和新编 round3\_B.py；输出不是估计或手填预测。程序使用 Fraction、整数 CRT、整除、整数 Taylor 余弦误差包络；未用浮点相等。  
四个真实 N=27 合法块族：高位置共同随机窗、低位置共同随机窗、分散短 AP、高位置交错 AP。全部池 p∈\[2H,4H\]、p≡2 mod3，共 38 个素数；S=216。所有实际弦 u=hσ 及其 σ 与全部池素数互素。  
为非空检验多补全纤维，每个家族使用全部认证 \\hat f\_p(a)\>0 的频率作为有限实验谱；每个 p 有 196–434 左右的认证正频率，具体数据见 stdout。首三频率选正谱排序中的靠前频率，对 8 个固定首三频率各枚举余下 35 素数的全部 6545 个三元组合，精确求解 n≡A P\_c mod D₀、\|n\|≤D₀P\_c/(2D)，并用真正正谱集合筛选补全。仅保留 \|n\|\>floor(N^{26/25})；这不是抽象 CRT 植入，不伪称有限正值条件就是渐近 SN^{-α} 门槛。CRT 精确断言包含 6 个互异素数、gcd(n,D₀P\_c)=1 及互易恒等式 (18)。  
结果：四族共 4287 个（分别1053、1041、1045、1148）大分子无序补全，最大纤维分别145、144、148、155；462996 次互易恒等式检查。两高位置族分别 70 与 86 条有向长弦，长弦加权注入条目分别 36855 与 49364（按正向弦计重，未重复负向）。低位置和分散短 AP 在有限规模无长弦，不隐瞒此事实。真实 σ 加权有序非对角碰撞数分别4、8、6、4；真实完整弦模数碰撞分别0、0、4、0。说明程序确实检验了非平凡同余碰撞，并非所有对都碰巧不相等。独立枚举每对补全的 k，再逐实际端点模数检查整除，精确重现全部碰撞。任意自适应硬窗口（选首个实际剩余类为起点，长度 floor(N^{26/25})）命中数 ≤严格预算。Fejér 网格质量 (12) 由解析 Fourier 展开精确证明，程序检查相应整数索引条件，不声称数值穷举巨大模数全部复指数。  
所有家族报告 E(f)、三个平凡配对族并集 3G(0)²−3Σ\_d f(d)^4 和非平凡残差；对 f∈{0,1} 即 3S²−3S。实验无渐近高能量证明、无全部 Ω 的 C₆ 总计数；固定首三频率的完整补全纤维用于独立检验局部定理。小规模指数验证与大规模定理的严格推导分开。  
余弦认证：T0=10^12，PI0/T0\<π\<(PI0+1)/T0，X/T0 与实际角度偏差\<2/T0；cos 为 1-Lipschitz。Taylor 递推每项整数截断误差≤1/T0，初项以后递推系数在 n≥2 时≤π²/(2n(2n−1))\<1；20 项累积误差远小于 1000/T0，余项 ≤4^42/42\!\<1/T0。用严格下界 val−ERR·s\>0 选频率，输出 ppm 向下取整可能显示 0，但真实认证下界仍正。

8\. 三门及五问准入最终判决  
门1：短弦物理矩剥离 margin 133/750 PASS；(14) 正核 margin 37/10000 PASS；(16) 正核 margin 311/30000 PASS；但两种正核对 C₆ 全体的质量下界 (17) 未证明，故全局门1 FAIL，不能宣布闭合。  
门2：实际运行整数程序，四真实族、38 全池素数、8 个完整补全纤维/族、正谱认证、非零碰撞、能量三配对剥离全部通过。非空长弦注入检验通过。未模拟渐近高能量假设，亦未证明 (17)。  
门3：(3)–(16) 均在真实冻结块、实际端点、真实 u=hσ、完整增长素数池及任意块位置下证明；尤其 (9) 用真实 Eisenstein 范数计数，保留跨端点约束。没有重复 D\_box、标量松弛、B\_R(u) 插入；但 (17) 尚缺所需的三次相位桥，故全局门3 未通过。  
五问：数学有效性——候选局部引理有完整证明，待独立审计；常数统一——只依 ε、固定尺度常数，所有实际块均可，不假设满块；去重——与 Round 2 平均平方窗和小本原分子剥离不同，DEAD\_ENDS 已核对；依赖——(1)–(2) 强制真实谱和大分子 C₆，(3)–(16) 是真实端点正核接口，(17) 是缺失箭头；指数——局部固定余量明确，原始能量全局增益 0（尚未证明）。  
建议仅候选登记 B\_R3\_ActualLongChordStrip、B\_R3\_PrimitiveCompletionReciprocalInjection、B\_R3\_EisensteinEndpointGramRepulsion、B\_R3\_ReciprocalFejerConditional。不要将 (17) 标为 verified。下一轮唯一可保留的该路线问题：能否利用同一 Ω 在全部真实端点的高幅值约束，强制 (17a) 或 (17b) 的低损失正核捕获？或者能否利用新的真实端点关联测试向量，在完全正交的长弦字符空间中建立 Bessel 强制上界？直接梳状核全中心成本已明确不合格，不应再重复。  
主靶心 E(f)≪M^ε N^{5−δ₀} 与 C₆^{\>}≪M^ε N^{6.1034−η} 仍 OPEN，无 Markoff 主张，无 L0 向上回推。只将本报告写入 OUT\_WINDOW\_B，不更新其他窗口或数据库。

附录 A. 完整实际执行 Python 代码 round3\_B.py  
\#\!/usr/bin/env python3  
\# Round 3: exact CRT completion, real cubic chord moduli, reciprocal residues.  
from collections import Counter  
from fractions import Fraction as F  
from itertools import combinations  
from math import gcd, isqrt, prod, factorial  
import random

T0=10\*\*12; PI0=3141592653589; ERR=1000  
assert 4\*\*42\*T0 \< factorial(42)  
def root(z,b):  
    lo,hi=0,1  
    while hi\*\*b\<=z: hi\*=2  
    while hi-lo\>1:  
        k=(lo+hi)//2  
        if k\*\*b\<=z: lo=k  
        else: hi=k  
    return lo  
def primes(H):  
    return \[p for p in range(2\*H,4\*H+1) if p%3==2 and all(p%i for i in range(2,isqrt(p)+1))\]  
def cos\_table(p):  
    \# pi in (PI0/T0,(PI0+1)/T0), integer Taylor; error \<= ERR/T0.  
    c=\[\]  
    for j in range(p//2+1):  
        X=2\*PI0\*j//p; term=T0; val=T0  
        for n in range(1,21):  
            term=term\*X\*X//(T0\*T0\*(2\*n)\*(2\*n-1))  
            val+=(-term if n%2 else term)  
        c.append(val)  
    return \[c\[min(j,p-j)\] for j in range(p)\]  
def legal\_blocks(N,H,B,M,mode):  
    Q=root(N,3); m=Q\*Q; rng=random.Random(20261201+N)  
    if mode=='high\_common\_random':  
        xs=rng.sample(range(M-H,M+1),N); A=\[xs\[j\*m:(j+1)\*m\] for j in range(Q)\]  
    elif mode=='low\_common\_random':  
        xs=rng.sample(range(B,B+H+1),N); A=\[xs\[j\*m:(j+1)\*m\] for j in range(Q)\]  
    elif mode=='spread\_short\_AP':  
        A=\[list(range(B+j\*(H+1),B+j\*(H+1)+m)) for j in range(Q)\]  
    else:  
        step=H//(N-1); xs=\[M-(N-1-i)\*step for i in range(N)\]  
        A=\[xs\[j::Q\] for j in range(Q)\]  
    assert len(set(sum(A,\[\])))==N and all(len(a)==m and max(a)-min(a)\<=H for a in A)  
    assert B\<=min(sum(A,\[\]))\<=max(sum(A,\[\]))\<=M  
    return A  
def spectrum(f,P):  
    s=sum(f.values()); good={}; ranked={}; lower=10\*\*99  
    for p in P:  
        r=Counter()  
        for u,w in f.items(): r\[u%p\]+=w  
        c=cos\_table(p); val=\[sum(w\*c\[a\*d%p\] for d,w in r.items()) for a in range(p)\]  
        good\[p\]={a for a in range(1,p) if val\[a\]\>ERR\*s}  
        ranked\[p\]=sorted(good\[p\],key=lambda a:(-val\[a\],a))  
        lower=min(lower,min(val\[a\]-ERR\*s for a in good\[p\]))  
        assert ranked\[p\]  
    return good,ranked,lower

def completions(first,P,good,D):  
    fixed={p for p,a in first}; D0=prod(fixed); A=sum(a\*(D0//p) for p,a in first)  
    C=\[\]; tested=0; ncut=root(N\*\*26,25)  
    for pp in combinations(\[p for p in P if p not in fixed\],3):  
        tested+=1; pp3=prod(pp); den=D0\*pp3; W=den//(2\*D)  
        n0=A\*pp3%D0; n=n0+((-W-n0+D0-1)//D0)\*D0  
        for n in range(n,W+1,D0):  
            if abs(n)\<=ncut or gcd(n,den)\!=1: continue  
            aa=tuple((-n\*pow(den//p,-1,p))%p for p in pp)  
            if not all(a in good\[p\] for p,a in zip(pp,aa)): continue  
            second=tuple(zip(pp,aa))  
            assert (sum(a\*(den//p) for p,a in first)-sum(a\*(den//p) for p,a in second)-n)%den==0  
            assert 0\<abs(n) and 2\*D\*abs(n)\<=den and len(set(p for p,a in first+second))==6  
            C.append((n,pp3,den,second))  
    assert len({F(n,den) for n,pp3,den,second in C})==len(C)  
    return D0,C,tested

def audit(N,mode):  
    H=root(N\*\*503,300); B=root(N\*\*39,20)+1; M=2\*N\*N; D=3\*M\*M\*H; P=primes(H); Pmax=prod(P\[-3:\])  
    A=legal\_blocks(N,H,B,M,mode); edges=\[(x,y) for a in A for x in a for y in a if x\>y\]  
    mod\_u=Counter(x\*\*3-y\*\*3 for x,y in edges); mod\_sig=Counter(x\*x+x\*y+y\*y for x,y in edges)  
    f=Counter(mod\_u); f.update({-u:w for u,w in mod\_u.items()}); s=sum(f.values())  
    for x,y in edges:  
        h=x-y; sig=x\*x+x\*y+y\*y; u=x\*\*3-y\*\*3  
        assert u==h\*sig and sig\>=3\*B\*B and 0\<h\<=H and u\<=D  
        assert all(gcd(u,p)==gcd(sig,p)==1 for p in P)  
    long={u:w for u,w in mod\_u.items() if u\*D\>Pmax\*\*2}  
    short\_mass=2\*sum(w for u,w in mod\_u.items() if u\*D\<=Pmax\*\*2)  
    \# Every short directed edge has \|x-y\| \<= floor(Pmax^2/(3B^2 D)).  
    assert short\_mass\<=2\*N\*(Pmax\*\*2//(3\*B\*B\*D))  
    good,ranked,lower=spectrum(f,P); rng=random.Random(3202612)  
    print(f'N={N} {mode} H={H} pool={len(P)} S={s} long\_mass={2\*sum(long.values())} short\_mass={short\_mass} V\_floor={Pmax\*\*2//D} positive\_spectrum\_range={min(map(len,good.values()))}:{max(map(len,good.values()))} min\_certified\_positive\_ppm={lower\*10\*\*6//(s\*T0)}')  
    ct=mx=all\_long=all\_sig=all\_u=recip\_checks=hard\_hits=hard\_budget=0; pair\_divisor\_max=0; fibres=8  
    for i in range(fibres):  
        pp=sorted(rng.sample(P,3)); first=tuple((p,ranked\[p\]\[i%min(8,len(ranked\[p\]))\]) for p in pp)  
        D0,C,tested=completions(first,P,good,D); b=len(C); ct+=b; mx=max(mx,b)  
        \# Each completion uses three distinct primes, sorted. It represents 3\! ordered completions.  
        sig\_coll=0; u\_coll=0; target=root(N\*\*26,25)  
        for mod,w in mod\_sig.items():  
            labels=\[n\*pow(den,-1,mod)%mod for n,pp3,den,second in C\]  
            groups=Counter(labels); sig\_coll+=w\*sum(k\*(k-1) for k in groups.values())  
            assert max(groups.values(),default=0)\<=1+Pmax\*\*2//(D\*mod)  
        for u,w in mod\_u.items():  
            labels=\[n\*pow(den,-1,u)%u for n,pp3,den,second in C\]; groups=Counter(labels)  
            u\_coll+=w\*sum(k\*(k-1) for k in groups.values())  
            assert max(groups.values(),default=0)\<=1+Pmax\*\*2//(D\*u)  
            if u in long:  
                assert len(groups)==b; all\_long+=w\*b  
                \# Arbitrary adaptive consecutive hard residue window of length target.  
                c=labels\[0\] if labels else 0  
                k=sum((r-c)%u\<target for r in labels); assert k\<=target  
                hard\_hits+=w\*k; hard\_budget+=w\*target  
                R=(u+target-1)//target; assert 1\<=R\<=u and u\<=R\*target  
                \# Exact discrete Fejer mass identity: only equal indices in \[0,R) differ by a multiple of u.  
                assert (R-1)//u==0  
            for (n,pp3,den,second),r in zip(C,labels):  
                v=(sum(a\*pow(u,-1,p)\*(den//p) for p,a in first)-sum(a\*pow(u,-1,p)\*(den//p) for p,a in second))%den  
                assert (u\*v-n)%den==0 and ((u\*v-n)//den+r)%u==0  
                recip\_checks+=1  
        \# Independently recover the weighted collision kernel from exact determinants.  
        ds=du=0  
        for (n,p,den,\_),(n2,p2,den2,\_) in combinations(C,2):  
            det=n\*p2-n2\*p; assert det%D0==0  
            k=det//D0; assert k\!=0 and D\*abs(k)\<=p\*p2\<=Pmax\*\*2  
            sd=sum(w for mod,w in mod\_sig.items() if k%mod==0)  
            ud=sum(w for mod,w in mod\_u.items() if k%mod==0)  
            ds+=2\*sd; du+=2\*ud; pair\_divisor\_max=max(pair\_divisor\_max,sd)  
        assert ds==sig\_coll and du==u\_coll  
        all\_sig+=sig\_coll; all\_u+=u\_coll  
    print(f'  fixed\_first\_triples={fibres} missing\_prime\_triples\_each={tested} unordered\_large\_n\_completions={ct} max\_fibre={mx}')  
    print(f'  exact\_reciprocity\_checks={recip\_checks} weighted\_long\_injective\_entries={all\_long} sigma\_offdiag={all\_sig} chord\_offdiag={all\_u} max\_sigma\_divisor\_weight\_per\_pair={pair\_divisor\_max}')  
    print(f'  adaptive\_long\_residue\_hits={hard\_hits} exact\_budget={hard\_budget}')  
    G=Counter()  
    for d,w in f.items():  
        for v,z in f.items(): G\[d+v\]+=w\*z  
    E=sum(w\*w for w in G.values()); G0=G\[0\]; triv=3\*G0\*G0-3\*sum(w\*\*4 for w in f.values())  
    assert E\>=triv  
    print(f'  exact\_energy={E} trivial\_union={triv} nontrivial\_residual={E-triv}')  
if \_\_name\_\_=='\_\_main\_\_':  
    h=F(503,300); b0=F(39,20); d=4+h; s=F(5,3); a=F(1,1000); ell=F(99,10000); t=h+ell  
    V=6\*h-d; short=1+V-2\*b0; target=6\*t-d+s-6\*a  
    long\_cap=3\*t+F(26,25); sigma\_cap=3\*t+V-2\*b0+F(11,20)  
    assert V==F(263,60) and short==F(89,60) and s-short==F(11,60)  
    assert target==F(30517,5000) and target-long\_cap==F(37,10000) and target-sigma\_cap==F(311,30000)  
    print('ledger:', 'V=',V,'short=',short,'short\_mass\_saving=',s-short,'physical\_margin=',s-6\*a-short,'C6\_target=',target,'long\_kernel=',long\_cap,'long\_margin=',target-long\_cap,'sigma\_kernel=',sigma\_cap,'sigma\_margin=',target-sigma\_cap)  
    N=27  
    for mode in ('high\_common\_random','low\_common\_random','spread\_short\_AP','high\_interleaved\_AP'): audit(N,mode)  
    print('ALL ROUND 3 EXACT CHECKS PASSED')

附录 B. 实际 stdout（先 EXPONENTS.py，后 round3\_B.py）  
N=64: L=960, trivial\_3L2\_3L=2761920  
N=216: L=7560, trivial\_3L2\_3L=171438120  
All frozen-scale exponents & Gate-1 margins verified\!  
ledger: V= 263/60 short= 89/60 short\_mass\_saving= 11/60 physical\_margin= 133/750 C6\_target= 30517/5000 long\_kernel= 60997/10000 long\_margin= 37/10000 sigma\_kernel= 182791/30000 sigma\_margin= 311/30000  
N=27 high\_common\_random H=251 pool=38 S=216 long\_mass=70 short\_mass=146 V\_floor=543281102 positive\_spectrum\_range=208:416 min\_certified\_positive\_ppm=3  
  fixed\_first\_triples=8 missing\_prime\_triples\_each=6545 unordered\_large\_n\_completions=1053 max\_fibre=145  
  exact\_reciprocity\_checks=113724 weighted\_long\_injective\_entries=36855 sigma\_offdiag=4 chord\_offdiag=0 max\_sigma\_divisor\_weight\_per\_pair=1  
  adaptive\_long\_residue\_hits=280 exact\_budget=8400  
  exact\_energy=193752 trivial\_union=139320 nontrivial\_residual=54432  
N=27 low\_common\_random H=251 pool=38 S=216 long\_mass=0 short\_mass=216 V\_floor=543281102 positive\_spectrum\_range=196:434 min\_certified\_positive\_ppm=1  
  fixed\_first\_triples=8 missing\_prime\_triples\_each=6545 unordered\_large\_n\_completions=1041 max\_fibre=144  
  exact\_reciprocity\_checks=112428 weighted\_long\_injective\_entries=0 sigma\_offdiag=8 chord\_offdiag=0 max\_sigma\_divisor\_weight\_per\_pair=1  
  adaptive\_long\_residue\_hits=0 exact\_budget=0  
  exact\_energy=193752 trivial\_union=139320 nontrivial\_residual=54432  
N=27 spread\_short\_AP H=251 pool=38 S=216 long\_mass=0 short\_mass=216 V\_floor=543281102 positive\_spectrum\_range=212:428 min\_certified\_positive\_ppm=0  
  fixed\_first\_triples=8 missing\_prime\_triples\_each=6545 unordered\_large\_n\_completions=1045 max\_fibre=148  
  exact\_reciprocity\_checks=112860 weighted\_long\_injective\_entries=0 sigma\_offdiag=6 chord\_offdiag=4 max\_sigma\_divisor\_weight\_per\_pair=1  
  adaptive\_long\_residue\_hits=0 exact\_budget=0  
  exact\_energy=195480 trivial\_union=139320 nontrivial\_residual=56160  
N=27 high\_interleaved\_AP H=251 pool=38 S=216 long\_mass=86 short\_mass=130 V\_floor=543281102 positive\_spectrum\_range=210:424 min\_certified\_positive\_ppm=21  
  fixed\_first\_triples=8 missing\_prime\_triples\_each=6545 unordered\_large\_n\_completions=1148 max\_fibre=155  
  exact\_reciprocity\_checks=123984 weighted\_long\_injective\_entries=49364 sigma\_offdiag=4 chord\_offdiag=0 max\_sigma\_divisor\_weight\_per\_pair=1  
  adaptive\_long\_residue\_hits=344 exact\_budget=10320  
  exact\_energy=218328 trivial\_union=139320 nontrivial\_residual=79008  
ALL ROUND 3 EXACT CHECKS PASSED

END OF WINDOW B ROUND 3 REPORT

════════════════════════════════════  
Discovery Mode / Window B — CMR-GEN3-R1-20261201  
独立发现：算术级数前像容量与三阶有限差分立方体  
2026-12-01

输入边界：唯一读取的研究正文为 BLIND\_SEEDS.md（Snapshot ID: CMR-GEN3-R1-20261201）。未读取 OUT\_WINDOW\_B 的既有正文或其他项目文件；以下推导不调用旧项目结论。本文提出两条互补机制，并给出可独立核查的无条件引理。未证明全局节省 δ≥0.01，也不声称已完成最终 N^5 界。由于盲测不查历史，不能保证项目历史或文献中从未出现过这些思路。

0\. 冻结问题  
P(X)=aX³+bX²+cX+e∈Z\[X\]，a≠0，A⊂\[1,M\]∩Z，\|A\|=N。E₄,P(A) 计数四个 P 值之和相等的有序八元组。种子目标 E₄,P(A)≪\_{P,ε} M^ε N⁵，第一里程碑是在 M≍N² 的全部集合上证明 E₄,P(A)≪ M^ε N^{6−δ}，δ≥0.01。下述机制直接处理完整矩，不假设种子中列出的非退化排除条件已被分别证明。种子把非退化计数称为等价，此处并不调用该等价性。

机制一：高能量逆归约 \+ 三次前像的算术级数容量

1\. 无条件引理 A（单一 AP 的三次前像容量）  
对任意整数等差数列 I={v+qj:0≤j\<L}（q≠0），有  
   \#{x∈\[1,M\]∩Z:P(x)∈I} ≪\_{P,ε} M^ε L^{1/3}.  
常数不依赖 q,v,L。允许 q 为负，反转序列即可。

证明。若 I 与 P(\[1,M\]) 的交至多一个不同值，则至多 3 个前像，已满足。否则 \|q\|≪\_P M³。设 q\>0，p^k∥q，v\_p(a)=ν，ℓ=max(0,ceil((k−ν)/3))。断言 P(x)≡v (mod p^k) 的解至多占据 3 个 mod p^ℓ 的剩余类。ℓ=0 时显然。否则若有四个两两不同 mod p^ℓ 的解 x₁,…,x₄，利用 P(X)−v 的 Lagrange 插值首项系数公式，  
   a=Σ\_{i=1}⁴ (P(xᵢ)−v)/∏\_{j≠i}(xᵢ−xⱼ).  
每项 p-adic 赋值至少 k−3(ℓ−1)\>ν，矛盾。CRT 因此把所有解包含在至多 3^{ω(q)} 个 mod Q₀ 的剩余类中，其中 Q₀=∏\_{p^k∥q}p^ℓ≥(q/gcd(q,\|a\|))^{1/3}。  
另一方面，\|P(x)−v\|≤qL。将 P(X)−v 在 C 上分解为三个线性因子，则至少一个复根与 x 的距离≤(qL/\|a\|)^{1/3}。所以实数前像包含于至多三个长度 O\_P((qL)^{1/3}) 的区间。逐区间、逐剩余类计数，得到 O\_P(3^{ω(q)}(1+(qL)^{1/3}/Q₀))。由 q≪\_P M³ 及标准除数界，得所述结论。∎  
该指数 1/3 不可普遍改善：P=X³，I=\[1,L\]，M≥L^{1/3} 时即有 floor(L^{1/3}) 个前像。

2\. AP 容量不变量  
对有限整数集合 S，定义  
   Cap₁/₃(S)=inf\_{S⊂⋃Iᵢ} Σᵢ \|Iᵢ\|^{1/3}，  
其中覆盖使用非零公差的有限 AP，也允许单点。引理 A 给出任意平移 w 的容量界  
   \#{x∈A:P(x)∈w+S} ≪ M^ε Cap₁/₃(S).  
这不是普通的覆盖点数，而是与三次多项式匹配的分数覆盖代价；对多项式像的平移集中，容量低意味着严格的人数上限。

令 r(d)=\#{(x,y)∈A²:P(x)−P(y)=d}，D={d≠0:r(d)\>0}。对每个 d≠0，h=x−y 必为 d 的非零整数因子；固定 h 后关于 y 的方程是首项系数 3ah≠0 的二次方程，故 r(d)≤4τ(\|d\|)≪ M^ε。同时 r(0)≤3N。逐 x 应用引理 A 得  
   Σ\_{d∈S} r(d) ≪ M^ε N Cap₁/₃(S)。  
尤其 \|D∩S\| 满足相同上界。这一步保留真实立方差端点，不依赖对任意抽象整数集合的无条件容量猜测。

3\. 高能量反设下的严格逆归约  
在临界 M≍N²，固定小 τ\>0，将所有除数损失吸收为 N^τ。若 E₄,P(A)≥N^{6−δ}（0\<δ\<1），令 r\*=r−r(0)δ₀。由 Parseval，E₄=\|\|r\*r\|\|₂²，且  
   \|\|r\*r\|\|₂ ≤ \|\|r\*\*r\*\|\|₂ \+ 2r(0)\|\|r\*\|\|₂ \+ r(0)²，  
这里 \|\|r\*\|\|₂≤O(N^{1+τ/2})；因此后两项 O(N^{2+τ/2}) 对高能量主项 N^{3−δ/2} 可忽略（取 τ\<1）。逐项 r\*≤O(N^τ)1\_D 得  
   E(D)=\|\|1\_D\*1\_D\|\|₂² ≫ N^{6−δ−4τ},  
   N^{2−τ}≪\|D\|≤N²。  
应用标准多项式定量 Balog–Szemerédi–Gowers 定理：存在绝对常数 C₁，及 S⊂D 满足  
   \|S\| ≫ N^{2−C₁(δ+τ)},   \|S+S\|/\|S\| ≪ N^{C₁(δ+τ)}。  
这里只使用标准 BSG 的多项式依赖，不假定某个未经验证的最优数值常数。

每个 d∈S 至少选一个有序见证 (x,y)；不同 d 的见证不同。对 x 求平均，存在 x₀ 有至少 \|S\|/N 个不同差值见证。于是存在 X⊂A（每个不同差值选一个 y），  
   \|X\|≥\|S\|/N,   P(X)⊂P(x₀)−S,  
且 P 在 X 上单射。用标准 Plünnecke–Ruzsa 界，存在绝对 C₂，  
   \|X\|≫N^{1−C₁(δ+τ)},    \|3P(X)\|≪N^{2+C₂(δ+τ)}。  
同样对任意固定 k，\|kP(X)\|≤N^{2+O\_k(δ+τ)}。因此一个真正足以打破 N⁶ 的新靶子是：  
   \[假设 H1\] 存在 η\>0，使每个临界附近、大小 n≥N^{1−c} 的整数子集 X 都满足 \|3P(X)\|≫ M^{-ε} n^{2+η}。  
若 H1 成立且 c 允许 BSG 提取的规模，则取 τ、ε 足够小及 δ\>0 满足 (C₂+(2+η)C₁)(δ+τ)\<η（留出常数损失），即可得到某个全局固定幂节省。δ≥0.01 仍需定量核验。H1 未证；这里没有把它视为已知定理。

4\. 已排除的结构和真正剩余障碍  
若 S 能由 m 个 AP 覆盖，每个长度≤L，则 \|S\|≪ M^ε N mL^{1/3}。特别地，近 N² 规模的 S 不可能被一个长度 N^{2+o(1)} 的 AP 承载（上界 N^{5/3+o(1)}）。  
若 S⊂G 为 proper GAP，坐标长度 L₁,…,L\_d，总体积 V=∏Lᵢ，最长方向 Lmax，沿该方向切片给出 Cap₁/₃(G)≤V/Lmax^{2/3}。结合上一节得到必要条件  
   Lmax ≤ N^{3/2+O(δ+τ+σ)}  
（当 V≤N^{2+σ} 时；把 M^ε 损失吸收进去）。这是严格的条件性排除，不宣称小倍增 S 必存在这样一个体积近 N² 的 GAP。一般 BSG 也不推出低秩或长方向。  
秩二平衡箱 L₁≈L₂≈N 时，切片容量上界 N^{4/3} 无法矛盾。因此须额外利用两方向耦合，机制二给出新的严格工具。

机制二：真实前像立方体的三阶有限差分模乘积筛

5\. 无条件引理 B（适用于任意整数模数，非素数也可）  
设 X⊂某个长度至多 T 的连续整数区间且 X⊂\[1,M\]，1≤T≤M，n=\|X\|。q≥1 为任意整数，R⊂Z/qZ 包含 P(X) mod q。令 B=\|4R−4R\|（模 q 的四正四负和集）。则对任意 ε\>0，  
   n⁸ ≪\_{P,ε} T⁷ \+ M^ε B(T⁸/q \+ T⁵).              (B)  
关键之处：R 不必为区间，不要求 P 模 q 可逆；非零三阶差分中的三个步长完全来自真实的 X。

证明（全部步骤为整数计数）。  
(a) 在长度 8T+1 的循环群中嵌入 X。设 C\_d 为所有 d 维加法立方体（基点和 d 个有序步长）其 2^d 个顶点均落于 X 的个数。令 F\_h(x)=∏\_{ω∈{0,1}^d}1\_X(x+ω·h)，则  
   C\_{d+1}=Σ\_h (Σ\_x F\_h(x))²≥C\_d²/(8T+1)^d。  
从 C₀=n 得 C₃≥n⁸/(8T+1)^4。每个步长取基点和对应顶点之间的整数差，绝对值≤T；所有顶点的群关系提升到整数关系，因为可能差的绝对值≤4T，小于群模数。所以 C₃ 也是真实整数加法立方体的计数下界。  
(b) 至少一条步长 hᵢ=0 的退化立方体至多 O(T³)：基点 O(T)，另外两步各 O(T)。  
(c) 对三条步长均非零者，三阶差分恒等式为  
   Δ\_{h₁}Δ\_{h₂}Δ\_{h₃}P(x)=6a h₁h₂h₃。  
八个顶点给出 6a h₁h₂h₃ mod q ∈4R−4R。对每个指定剩余类，整数乘积 u=h₁h₂h₃ 必在 \[-T³,T³\] 且 6au 落入该剩余类。其可能值个数≤O\_P(T³/q+1)，因为 gcd(q,6a)≤6\|a\|。每个非零 u 的有序带符号三因子分解数≤4τ₃(\|u\|)≪\_ε M^ε。故非退化步长三元组数≪ M^ε B(T³/q+1)，再乘基点 O(T)。  
(d) 合并得到 C₃≪T³+M^ε BT(T³/q+1)，与 (a) 比较并乘 O(T⁴) 即为 (B)。∎

6\. 二维 GAP 的无条件排除（实际幂节省）  
设 G={v+u i+q j:0≤i\<L₁,0≤j\<L₂}，q\>0，\|u\|≤q（可以交换两生成元并反转方向）。假设 P(X)⊂G。模 q 后 R⊂v+u\[0,L₁−1\]，所以 B≤8L₁（实际上可用 min(q,8L₁−7)）。同时 G 的实宽 W≤q(L₁+L₂)。对 P(X)−v' 作复根分解，前像落于至多三个长度 O\_P((W+1)^{1/3}+1) 的区间，选取含至少 \|X\|/3 个点的一个。取 T≤min(M,O\_P((q(L₁+L₂)+1)^{1/3}+1))，应用 (B)。

特别地，平衡情形 L₁,L₂≪N，q≍N²，M≍N²：  
   T≪N, B≪N,  
   \|X\|⁸ ≪ M^ε (N⁷+N·N⁸/N²+N·N⁵) ≪ M^ε N⁷。  
因此  
   \|X\| ≪\_{P,ε} M^ε N^{7/8}.                       (C)  
相比逐 AP 切片给出的 N^{4/3} 上界，这里实现了明确的 1/8 幂节省；无需 q 为素数，也没有对坐标 i,j 的分布作随机假设。

更宽的情形：若 L₁,L₂≪N 且 1≤q≤N^{9/4}，则取 T≪(qN)^{1/3}。三个项分别满足  
   T⁷≪N^{91/12},  
   L₁T⁸/q≪N^{89/12},  
   L₁T⁵≪N^{77/12}。  
故 \|X\|≪M^ε N^{91/96}，仍有 5/96 的前像节省。此处指数来自取 q 的上限；不是全局矩节省。对 q≍N² 的结论 (C) 更强。  
注意这个排除适用于任意平移的 GAP，因此也适用于机制一提取的 P(x₀)−S，只要 S 确实包含在符合参数的 GAP 中。它严格排除了特定结构型反设，尚未排除一般高秩、超大公差或非 GAP 集中。

7\. 可直接交给后续窗口的“模余集 \+ 实区间”接口  
不要求证明一般 Freiman 结构定理达到理想秩；只需寻找下述局部化结论：  
   \[假设 H2\] 若 E₄,P(A)≥N^{6−δ}，则存在 X⊂A，\|X\|≥N^{0.95}，X 落入长度 T≤N^{1.02} 的区间，并存在 q≥N^{1.98} 使 R=P(X) mod q 满足 \|4R−4R\|≤N^{1.02}。  
若 H2 能在 δ=0.01（以及适当 M^ε 损失）下证明，则直接由引理 B：  
   T⁷≤N^{7.14}；  
   B T⁸/q≤N^{1.02+8.16−1.98}=N^{7.20}；  
   B T⁵≤N^{6.12}。  
因此 \|X\|≪M^ε N^{0.90}，与 \|X\|≥N^{0.95} 矛盾。H2 中 q 不必为素数，不必给出完整 GAP，只需余集八重差集小、真实整数前像短区间。三个约束同时必要：不能用投影后的虚拟端点代替 X，不能仅仅证明小 \|R\|，不能丢失实区间长度。

H2 尚未证明，也不宣称由高能量必然推出。它只是一个与明确计数引理相配套的定量充分条件；若发现反例，应修改局部化接口，而不是否定引理 B。作为后续计算检验，可取 N 逐渐增长，构造 L₁,L₂≈N，q≈N² 或 q≈N^{9/4}，扫描 u,v 以及任意 P，精确统计满足 P(x)∈G 的 x。实现时对每个 x 解线性同余 u i≡P(x)−v (mod q)，再检查 0≤i\<L₁ 和 0≤(P(x)−v−ui)/q\<L₂，绝不使用浮点近似。对超大公差 q\>N^{9/4} 的构造，记录 T、B、\|X\| 和引理 B 右端，判断失败来自实区间尺度还是模余集规模。本报告不伪造任何数值实验结果。

8\. 判决与建议  
\[已证\] 引理 A、容量不等式、基于标准 BSG 的逆归约、引理 B、二维 GAP 的特定尺度排除。  
\[待证\] H1/H2，以及能够覆盖所有高能量集合的结构局部化定理。尚无全局 δ=0.01，也无 N^5 渐近反例。  
优先建议继续机制二：它用 8 个真实整数端点的三阶差分把模碰撞改写为有界整数乘积，再以除数界计数。与抽象小倍增归约不同，它已经为平衡二维结构给出严格的 N^{7/8} 前像上界。下一阶段的唯一关键是从高矩提取适配 (B) 的短区间与模余集，而不是重复证明 (B) 本身。  
════════════════════════════════════

══════════════════════════════════════════════════  
Gen3-R2 \| Window B — B2 Proof Mode (Semi-Blind)  
CMR-GEN3-R2-20261201 · revision 3 · 2026-12-01  
主题：带耦合参数的定量 BSG 提取、差集支撑版 B2、二阶差分的逆纤维稀疏障碍

结论先行：本轮无条件完成从 E₄,P(A)≥N^5.99 到大量真实端点逆纤维及其高阶像集的显式定量提取；用强化 B2 把 H2 的四项同步提取替换为可直接消耗的差集支撑条件。得到每个大逆纤维 X 的 \|X−X\|≥N^{1.17−o(1)}，再用同一有限差分—整数因子机制的二阶版本强化至 \|X−X\|≥N^{1.84−o(1)}。尚不能从反设排除该分散纤维分支，故 target\_exponent\_gain=0，未证明 H2、未证明全局 N^5.99，未构造反例。不得把以下条件性闭合登记为全局定理。

§0 快照核验、去重和任务边界  
MANIFEST\_Gen3\_R2.json: snapshot\_id=CMR-GEN3-R2-20261201，revision=3，theorem\_count=44，dependency\_nodes=25，dependency\_edges=20。已下载权威 CubicMomentResearch\_Gen3\_R2\_20261201.zip，在归档中逐个以实际字节计算 SHA-256，清单 10/10 全部吻合；另行下载 THEOREMS\_Gen3\_R2.json，确认是 44 条 JSON 记录、SHA-256=76b203d2be53735c96b05b12026fc214097a60c2e9a45f0b06aa0ecab4ef2680，与归档 THEOREMS.json 完全相同。依赖表节点/边数为 manifest 声明，本窗口未解析依赖图（不在 Window B allowlist）。没有使用旧根目录版本。加载权威归档内 BOOTSTRAP\_L0、DEAD\_ENDS、FRONTIER、Discovery/HYPOTHESES，权威定理表，以及 OUT\_WINDOW\_B 的 Gen3-R1 节；未使用其他窗口输出。BOOTSTRAP 中针对原盲窗的旧隔离提示，以本轮 DISPATCH/manifest 明确半盲许可为准。仅为遵循 Gate 定义核对 AGENTS 中相应规则，不引入其余内容。

去重核对：  
• WinB\_G3R1\_ThirdDiffModCubeSieve 已登记为 candidate / unconditional / full\_proof\_available，B2 本身不是本轮新定理；H2 未证。WinB\_G3R1\_CubicAPCapacity 已登记，保留辅助地位，不展开 H1。  
• DEAD\_ENDS \#7、\#9：标量小倍增/二维抽象模型不能推出真实整数立方端点或低高度整数压缩；本轮完全不使用 GAP 包含、秩上界、模压缩假设。\#8：局部稀疏单独不足，本轮同时保留高能量反设与真实端点图；\#14：仅 Sidon 和抽象矩条件无法打破 N⁶，故不把最后得到的近 Sidon 性视为矛盾。\#3、\#10、\#11、\#13 涉及旧冻结 Track B 模池、二维提升、能量口径及返回链，均不使用。  
• THEOREMS 的 Lean\_Toolkits\_v2 包含 CubicChordFiniteDiff，B\_TruncatedChordDivisibility、B\_R3\_EisensteinEndpointGramRepulsion 等有局部整除接口；它们不是本轮的全局逆图双参数提取。WinC\_R1\_LuckyPairsRankGap、WinA\_R3\_PolynomialChordEnergy 处理有序弦等不同对象，未调用。44 条摘要中未发现下面双参数图引理及其与输入立方体支撑数的定量耦合结论；因部分历史记录只有摘要，不声称已穷尽历史原始证明或文献优先权。  
冻结目标：原始全矩 E₄,P(A)=∫\|Σ\_{x∈A}e(αP(x))\|⁸，M≍N²，P=aX³+bX²+cX+e，a≠0 固定。以下所有 N^{o(1)} 均指固定 P 下任意小幂损失，可由标准除数界及 log N 吸收；不以 o(1) 隐藏固定 δ 损失。取 δ=1/100，反设 E₄≥N^{6−δ}，仅讨论充分大 N。所有输入 X⊂A 保持真实整数端点。

§1 \[PROVED\] B2 的差集支撑强化 B2′：不需要短实区间  
令 X⊂\[1,M\]，n=\|X\|，D\_X=X−X，d=\|D\_X\|，T=diam(X)+1。q≥1 任意整数，R⊃P(X) mod q，B=\|4R−4R\|。则  
  n⁸ ≪\_{P,ε} d⁴ \[ n³ \+ M^ε n B(1+T³/q) \].                 (R2.1)  
相对 R1 用 T⁴ 做 Cauchy–Schwarz 支撑、用 T 计基点，这里替换为真实 d⁴ 和 n。短区间不再必需，尤其物理跨度大而输入坐标差集小的集合也被覆盖。

严格证明。对 h,k∈D\_X，设 c(h,k)=\#{x:x,x+h,x+k,x+h+k∈X}。令 C₂=Σc(h,k)，C₃=Σc(h,k)²。C₂ 是 X 的普通四阶加性能量（四点平行四边形），C₃ 是有序三维立方体个数：两个基点之差为第三步 l。由两次 Cauchy–Schwarz：  
  C₂=Σ\_h r\_X(h)²≥n⁴/d，  
  C₃≥C₂²/d²≥n⁸/d⁴。  
至少一个步长为零的 C₃ 立方体至多 3C₂≤3n³（固定零步后剩余二维立方体；并集上界）。其余立方体满足  
  Δ\_hΔ\_kΔ\_l P(x)=6ahkl，hkl≠0。  
对 u=hkl，\|u\|≤T³，6au mod q∈4R−4R。每个指定剩余类允许 O\_P(1+T³/q) 个整数 u，因为 gcd(q,6a)≤6\|a\|。每个非零 u 的有序带符号三因子分解≤4τ₃(\|u\|)≪\_ε M^ε。故非零步长三元组至多 O(M^ε B(1+T³/q))，每组三步至多 n 个基点。上界与下界合并，即 (R2.1)。全过程无循环群到整数的虚假提升，也无 FFT/近似。∎

整数无模版本：记 V\_j(X)=jP(X)−jP(X)，jP(X) 为 j 重和集，取 q=1+16(1+\|a\|+\|b\|+\|c\|+\|e\|)M³，则 T³/q≤1 且 4R−4R 的模投影无碰撞，B=\|V₄(X)\|。因此  
  n⁸ ≪ d⁴\[n³+M^ε n \|V₄(X)\|\].                              (R2.2)  
这是 B2 原理的直接加强，而非独立 H1 路线。

§2 \[PROVED\] 定量提取：保留两个耦合参数，不隐藏 BSG 损失  
2.1 从全矩到非零多项式差值支撑。定义 r(v)=\#{(x,y)∈A²:P(x)−P(y)=v}，D={v≠0:r(v)\>0}，m=\|D\|。  
对 v≠0，h=x−y 是 v 的非零整数因子；固定 h 后 P(y+h)−P(y)=v 为非退化二次方程，所以 r(v)≤4τ(\|v\|)≪M^ε；r(0)≤3N。令 r\*=r−r(0)δ₀。由 Fourier/Parseval，E₄=\|\|r\*r\|\|₂²。\|\|r\*\|\|₂≤N^{1+o(1)}，去掉含零项的 L² 范数损失≤N^{2+o(1)}，远小于反设的 N^{3−δ/2}。于是  
  m=N^{2−o(1)}（且 m≤N²），  
  E(D)=Σ\_s r\_{D+D}(s)² ≥ N^{6−δ−o(1)}。                  (R2.3)  
此处确为四弦卷积能量，而非二弦重数。

2.2 二进制热门和值。对 r\_{D+D}(s) 按 \[t,2t)（t=2^j）分层，选能量最大的层 Q。设  
  λ=t/m，α=m^{-2}Σ\_{s∈Q}r\_{D+D}(s)，0\<α,λ≤1。  
Q 层能量至少 E(D)/(1+log₂m)，并且至多 2αλm³。因此  
  αλ≥N^{−δ−o(1)}, \|Q\|≤α m/λ。                          (R2.4)  
关键点是不能把 \|Q\| 粗略替换为 m N^δ 而丢掉 α 与 λ 的耦合。

2.3 显式图 BSG 引理（本轮提供完整证明）。  
任意有限整数集 D（\|D\|=m），及图 E={(x,y)∈D²:x+y∈Q} 密度 α，若 \|Q\|≤αm/λ，则存在 S⊂D：  
  \|S\|≥(3/8)αm，  
  \|S−S\|≤16384 α^{-1} λ^{-4} m。                          (R2.5)  
证明：左右顶点均为 D。记 Nbr(x) 为右邻域，c(x,z)=\|Nbr(x)∩Nbr(z)\|。设 β=α²/64，称 c(x,z)\<βm 的有序对为坏对。在均匀随机右顶点 y 的邻域 U\_y 中，E\|U\_y\|²≥α²m²；坏有序对计数 b(U\_y) 的期望≤βm²。因此存在 U 使  
  \|U\|²−16b(U)≥(3/4)α²m²。  
于是 \|U\|≥αm/2，且 b(U)≤\|U\|²/16。删去坏邻居数\>\|U\|/4 的顶点，剩余 S 大小≥3\|U\|/4≥3αm/8。每对 x,x'∈S 至少 \|U\|/2 个共同好中间点 z；每个 z 至少 (βm)² 条长四路径 x→y₁→z→y₂→x'。路径数≥α⁵m³/16384。记录四个和值 (x+y₁,z+y₁,z+y₂,x'+y₂)∈Q⁴，其交错和等于 x−x'；固定 x,x' 时四元标签唯一确定路径。每个差值选定一个端点对，不同差值的标签集合不交。因此  
  \|S−S\| ≤16384 \|Q\|⁴/(α⁵m³)≤16384α^{-1}λ^{-4}m。  
证明完成。注意：未作任何 GAP 或秩推断。

2.4 高阶增长预算。标准 Plünnecke–Ruzsa 不等式（仅集合和差增长）：若 \|S−S\|≤K\|S\|，则 \|jS−jS\|≤K^{2j}\|S\|。代入 (R2.5)，或直接写成 \|S−S\|^{2j}/\|S\|^{2j−1}，得到  
  \|4S−4S\|≪α^{−15}λ^{−32}m，  
  \|2S−2S\|≪α^{−7}λ^{−16}m。                               (R2.6)  
这里 j 固定；绝对常数虽大但与 N 无关。调用的是标准集合增长不等式，不是 PFR、Freiman 或低秩进展。

2.5 真实端点图提取。对每个 d₀∈S 任选唯一一对见证 (x,y)∈A²，P(x)−P(y)=d₀。按 x 分纤维 X\_x（已选见证的 y 集合）。固定 x 不同 d₀ 对应不同 y 且 P(y) 不同，因此 P 在 X\_x 上单射。Σ\_x \|X\_x\|=\|S\|，每纤维至多 N，故至少 \|S\|/(2N) 个 x 满足  
  n\_x=\|X\_x\|≥\|S\|/(2N)≥3αm/(16N)。  
并且对所有这些真实纤维  
  P(X\_x)⊂P(x)−S，  
  \|V₄(X\_x)\|≪α^{−15}λ^{−32}m，  
  \|V₂(X\_x)\|≪α^{−7}λ^{−16}m。                              (R2.7)  
在 δ=.01 时，至少 N^{.99−o(1)} 个锚点各有 n\_x≥N^{.99−o(1)} 个真实端点；这是无条件反设提取，超过 H2 的 .95 大小门槛。α 和 λ 的耦合必须保留至最后，不独立取最坏值。这里“至少”允许固定常数吸收到 o(1)。

§3 \[PROVED\] B2′ 与双参数提取的定量耦合  
任取 (R2.7) 的大纤维 X，n=\|X\|，d=\|X−X\|。由 (R2.2) 分两项：  
  d⁴ ≫ M^{-ε} min(n⁵, n⁷/\|V₄(X)\|)。  
代入 (R2.7)：  
  n⁵ ≳ α⁵ m⁵/N⁵ ≥ N^{5−5δ−o(1)}，  
  n⁷/\|V₄(X)\| ≳ α²² λ³² m⁶/N⁷  
                  \= (αλ)²² λ¹⁰ m⁶/N⁷  
                  ≥ N^{5−32δ−o(1)}。  
故  
  \|X−X\| ≥ N^{(5−32δ)/4−o(1)} \= N^{117/100−o(1)}。         (R2.8)  
这一步保留了 B2 与高能量之间此前缺失的显式指数账本。不能把 (R2.8) 写成矛盾：在 M≍N² 下该差集大小完全可能。

可消费替换接口 H2′（一般形式）：  
若反设强制存在 X⊂A，q≥1，使 d=\|X−X\|，n=\|X\|，B=\|4(P(X) mod q)−4(P(X) mod q)\|，T=diam(X)+1，并对固定 κ\>0 有  
  n⁵ ≥ N^κ d⁴，且 n⁷ ≥ N^κ d⁴ B(1+T³/q)，              (H2′)  
则 (R2.1) 直接矛盾。取 ε 足够小，M^ε=N^{2ε+o(1)}。原 H2 的指数参数蕴含 H2′（例如 κ=1/4）：第一项余量 .95×5−4×1.02=.67；第二项余量 .95×7−4×1.02−1.02−(3×1.02−1.98)=.47，固定常数可吸收。H2′ 不要求 T≤N^1.02 或 B≤N^1.02，允许任意模数及长跨度输入 AP；这里的“更弱”是所需参数条件放宽，而非声称存在满足原本已矛盾条件的真实集合。它是严格可消耗的充分条件，尚未从反设无条件得到。

在已经无条件得到的 (R2.7) 上，q 可直接选足够大（见 §1），完全不必另行提取特殊模数或模余集。剩余单项提取目标为：  
  H2′\_fiber: 至少一个 (R2.7) 的大真实端点纤维满足  
      \|X−X\|≤N^{29/25}=N^{1.16}。  
代入 (R2.8) 即矛盾。Gate 1 精确分数：乘积项账本 5−32/100−4×29/25=1/25；退化项 5(1−1/100)−4×29/25=31/100。两者均严格为正，可吸收任意小幂损失。这里仅把原来的四同步条件压到一个真实纤维条件，未证明 H2′\_fiber。它不需要整个 A 小倍增，也不需要任何低秩 GAP 假设。H2 的原始 X 不一定属于本轮选出的 S 纤维，因此不声称 H2 在逻辑上直接蕴含 H2′\_fiber；真正的普遍弱化是上面的 (H2′)。

§4 \[PROVED\] 同一有限差分筛的二阶加强：近 Sidon 逆纤维障碍  
为判定 B2′ 的剩余提取是否容易，保留真实端点，下降一阶差分并把基点也纳入整数因子。对任何 X⊂\[1,M\]，仍记 C₂ 为普通四阶能量，V₂(X)=2P(X)−2P(X)，有  
  C₂(X) ≤ 2n²−n \+ O\_P(1) \+ O\_{P,ε}(M^ε \|V₂(X)\|)。       (R2.9)  
证明：非退化平行四边形 h,k≠0 的二阶差分  
  v=Δ\_hΔ\_kP(x)=hk(6ax+3a(h+k)+2b)  
               \=hk(3a(2x+h+k)+2b)∈V₂(X)。  
若 v≠0，设 w=3a(2x+h+k)+2b；由 hkw=v，三因子分解至多 4τ₃(\|v\|)≪M^ε，而固定 h,k,w 后 x 由线性方程唯一确定。若 v=0，则 2x+h+k=−2b/(3a)；两对相对顶点均为正整数且和等于这一固定常数，只有 O\_P(1) 个四元组（若常数不为适当正整数则无解）。零步长并集恰为 2n²−n。逐 v 计数得到 (R2.9)。这个结论与 B2 同源，是对整数有限差分筛可消费性的补强，而非独立扩展 H1。

对 (R2.7) 每个大纤维，  
  C₂(X)≪N^{o(1)} α^{−7} λ^{−16} m，  
  \|X−X\|≥n⁴/C₂(X)  
         ≳N^{-o(1)} α¹¹ λ¹⁶ m³/N⁴  
         ≥N^{2−16δ−o(1)}=N^{46/25−o(1)}。               (R2.10)  
同时 C₂(X)≪N^{2+16δ+o(1)}=N^{2.16+o(1)}。由于 n≥N^{.99−o(1)}，此为近最小普通输入能量的定量结构约束，而非严格 Sidon 性。  
更强的条件性闭合门槛：若能证明至少一个大纤维 \|X−X\|≤N^{1.83}，则 (R2.10) 矛盾，差集指数余量 1/100。它不要求物理短区间。任何 Y⊂X 也继承 V₂ 上界及 (R2.9)；如果 Y 位于长度 L 的输入 AP，\|Y−Y\|≤2L−1，从 \|Y\|⁴≤\|Y−Y\| C₂(Y) 可得 \|Y\|≪N^{o(1)}(L α^{−7}λ^{−16}m)^{1/4}（吸收 n²≤N² 的项）。这是对大逆纤维内所有局部输入 AP 的同时约束，不是对整个 A 的全局局部稀疏结论。由于原项目已有整个 A 小差集基线，(R2.10) 的新增内容仅是高能量提取出的真实逆纤维层面，不把它重新包装成全局幂节省。

§5 严格剩余分支与负面判决  
高矩反设自动提取近 N 个真实端点的大纤维，并自动保证相应整数高阶像集增长可控；特殊 q、低秩 GAP、物理短区间均不必作为初始目标。真正剩余分支是：这些纤维可能在 \[1,M\] 中高度分散，\|X−X\|≥N^{1.84−o(1)}。例如完全一般的间隔为 N 的输入 AP 已说明 \|X\|≈N 与 M≈N² 本身不保证物理局部集中（它不满足这里高能量提取的像集条件，因此不是 H2 的反例）；幂次间隔的 Sidon 型有限测试还显示非退化 C₃ 可以为零，故不能仅从 n 推出足够真实加法立方体。DEAD\_ENDS \#14 已排除抽象 Sidon 性本身作为闭合理由。本轮没有构造满足全部高能量反设的反例，也没有从小增长推导低秩或低跨度。下一步必须利用所有大纤维来自同一个 S 及真实多项式差的耦合，而不是在单个近 Sidon 纤维上强加加法密度。

§6 Gate 2：精确整数程序与实际输出  
独立 Python 程序 window\_b\_gen3\_r2\_gate2.py（本轮会话提供源码/标准输出下载；以下记录足以独立复现）。不使用 float、FFT、近似立方根。  
(a) 穷举 \[1,8\] 的 255 个非空子集 × 三种固定三次多项式：x³，−2x³+3x²+x−5，x³−9x²+2。再加 5 种真实输入构型；共 770 个 (X,P) 用例。  
(b) 对每个 X 建立 c(h,k) 的真实基点列表；C₂=Σc，C₃=Σc²，非零步立方体枚举每个列表的两个不同基点。逐个检查 Δ³P=6ahkl、Δ²P=hk(6ax+3a(h+k)+2b)，检查零因子分支，逐非零乘积精确整数分解 τ₃，并用集合枚举 V₂,V₄ 验证成员关系。核对 n⁸≤d⁴C₃、C₃−C₃\_nonzero≤3C₂≤3n³。  
(c) 对 q=1,2,6,17,128,100003，直接从整数集合 V₄ 取模，检查每剩余类允许的产品数量和 gcd(q,6a) 修正，用整数不等式 q\*C₃\_nonzero≤4n\*tau3\_max\*B\*(2T³ gcd(q,6a)+q) 检验。共 4620 个模数用例。  
(d) 图测试：10 个来自真实立方差支撑的 D，另加 3 个一般 D。精确整数 Counter 枚举 D+D 重数、按 bit\_length 选层、Fraction 计算 α,λ,β；逐候选邻域计算 score，验证大纤维图引理的全部不等式，逐 x,x'∈S 验证 Σ\_{z∈U}c(x,z)c(z,x')≥α⁵m³/16384。  
实际程序输出（所有 assert 通过）：  
spread\_AP n=8 diam+1=218 D=15 C3\_nonzero=560  
powers\_two n=8 diam+1=128 D=57 C3\_nonzero=0  
two\_clusters n=8 diam+1=94 D=21 C3\_nonzero=160  
quadratic n=8 diam+1=64 D=51 C3\_nonzero=0  
irregular n=8 diam+1=96 D=55 C3\_nonzero=0  
Gate2 exact: X/P cases=770 mod cases=4620 nonzero ordered cubes=9600 zero second differences=384 graph cases=13  
Gate1: cube product margin=1/25 degenerate margin=31/100 D lower cubic=117/100 D lower quadratic=46/25  
构型定义：spread\_AP={1+31j:0≤j\<8}；powers\_two={2^j:0≤j\<8}；two\_clusters={1,2,3,4,91,92,93,94}；quadratic={j²:1≤j≤8}；irregular={2,9,10,34,39,56,78,97}。测试是精确有限验证，证明来自 §1–4 的数学推导；不能把有限例视为证明高能量反设可实现或不可实现。

§7 Gate 1–3 / Admission 判决与交接  
Gate 1：以有理数精确计算局部及条件余量；δ=.01 时 B2′ 的输入差集下界 117/100，二阶加强 46/25。无全局 target gain。  
Gate 2：如 §6，精确整数测试通过；涵盖负首项、非零二次项、二阶零因子、合数模数、无非退化立方体的稀疏构型与真实差支撑图。未对大 N 的假设性高能量实例作虚构实验。  
Gate 3：直接使用全局 E₄,P(A)，非冻结 Track B；r\*r 口径正确；D 的每个元素真实见证；S 的每条边、X 的每个顶点真实；Plünnecke 只提供增长界；无 GAP、低秩或虚拟端点。到原目标的最后一步仍是未证提取，不标记通过全局返回。  
建议供独立审计的新增条目（未改 THEOREMS/DEPENDENCIES；待总控审计）：  
• WinB\_G3R2\_DifferenceSupportCubeSieve：unconditional, full\_proof\_available，(R2.1)/(R2.2)，parent=WinB\_G3R1\_ThirdDiffModCubeSieve；target\_exponent\_gain=0。  
• WinB\_G3R2\_CoupledGraphExtraction：unconditional implication under explicit high-energy premise，(R2.3)–(R2.8)，target\_exponent\_gain=0。  
• WinB\_G3R2\_SecondDiffFiberDispersion：unconditional implication under explicit high-energy premise，(R2.9)–(R2.10)，target\_exponent\_gain=0。  
• H2′/H2′\_fiber：conditional candidate，若实际提取成立则消耗，不能登记为已证。  
最终判决：PARTIAL\_PROOF / EXTRACTION\_GAP\_REDUCED；不是 H2 证明，不是全局节省，也不是反例。保留 B2 主机制，不另开 H1、不重启旧 Track B。优先在下一轮分析所有共享 S 的大纤维的同时分散性是否可与真实立方差的整除结构相容；如果不能取得新的全局桥接，应明确停机而非重复调参。  
══════════════════════════════════════════════════

══════════════════════════════════════════════════  
Gen3-R3 \| Window B — B2 Joint-Fiber Rigidity (Proof Mode)  
CMR-GEN3-R3-20261201 · revision 4

判决：JOINT\_DIVISOR\_BOUND\_PROVED / GLOBAL\_BRIDGE\_OPEN。未闭合 B2\_SharedDifferenceFiberRigidity；target\_exponent\_gain=0。以下为真实共享差值图上的联合定理及其精确临界障碍，不是新的 H2 参数版本。

§0 快照与范围  
MANIFEST snapshot\_id 与 DISPATCH 一致；实际归档 SHA-256=89fce4ef77b24b949fce172237ad0d9e43c1ad7e56f140598270208d47adfdbc，15/15 core\_file\_sha256 均逐字节吻合；独立 THEOREMS\_Gen3\_R3.json 共51条，SHA-256=8f0c2e5cd18fdc13f0a36c066df1fc17b90b80a20bd4b387178fbda7bf6480eb，与归档一致。依赖节点31/边26为清单声明，未解析依赖表。使用归档 BOOTSTRAP、FRONTIER、DEAD\_ENDS、权威定理表及 OUT\_WINDOW\_B Gen3-R2；未使用旧根文件、其他窗口正文或 Expert Oracle 正文。保留 R2 三个 math\_audited 核心。DEAD\_ENDS \#4 的旧冻结等长弦假设不能作为全局提取；\#7、\#9、\#14 及 R2 H2 禁区均遵守。下面只研究联合图中真实等长弦的碰撞上界，不假定等长弦集中。未声称历史优先权。

§1 \[PROVED\] 联合平移差分注入（JointDiagonalTranslationDivisorBound）  
P(t)=at³+bt²+ct+e，a≠0 固定，A⊂\[1,M\]，N=\|A\|，M≍N²。取 R2 的 S⊂D，m=\|D\|=N^{2-o(1)}，α λ≥N^{-δ-o(1)}，\|S\|≫αm，\|S−S\|≪α^{-1}λ^{-4}m。对每个 s∈S 选择唯一真实见证 (x,y)，P(x)−P(y)=s。令 G 为这些有向边；可只保留 R2 大纤维上的边，所得 G' 仍有 L≫αm 条边（删去小于 \|S\|/(2N) 的行至多损失 \|S\|/2）。每条边的差值标签仍单射。定义 k(t)=\#{(x,y)∈G':x−y=t}，H={t:k(t)\>0}。  
联合定理：  
  Σ\_t k(t)(k(t)−1) ≪\_{P,ε} M^ε \|S−S\|.       (R3.1)  
证明：左边计不同真实边 (x,y),(x+h,y+h)，h≠0，t=x−y≠0。令 s=P(x)−P(y)，s'=P(x+h)−P(y+h)，则  
  v=s'−s=h t \[3a(x+y+h)+2b\] ∈ S−S.  
由于选定标签单射，v≠0。设 w=3a(x+y+h)+2b，故 w≠0。给定 v，至多 4τ₃(\|v\|) 个有序带符号三因子 (h,t,w)，且每个三因子唯一确定 x+y=(w−2b)/(3a)−h，x−y=t，进而唯一确定四个端点（不合法的整数或区间解直接丢弃）。\|v\|≪\_P M³，标准除数界即得 (R3.1)。这是跨锚点的真实联合约束；无需输入加法立方体存在，不使用 Sidon/GAP。  
同理对 k\_+(t)=\#{(x,y)∈G':x+y=t}，若两边同和，则第二边为 (x+h,y−h)，标签差为 h\[3a(x²+y²)+3ah(x−y)+2ah²+2b(x+y)+2c\]，并不具有上述三个线性因子；本轮不声称相同的除数界。

§2 \[PROVED\] 联合消耗式与严格指数账本  
由 Cauchy–Schwarz，L²≤\|H\|Σ k(t)²≤\|H\|(L+O(M^ε\|S−S\|))。代入 R2 耦合预算：  
  \|H\| ≫ N^{-o(1)} α³ λ⁴ m ≥ N^{2−4δ−o(1)}.       (R3.2)  
因为 α³λ⁴=(αλ)^3 λ≥(αλ)^4（α≤1）。δ=1/100 时得到 \|H\|≥N^{49/25−o(1)}=N^{1.96−o(1)}。与 R2 的每个大纤维差集下界 N^{1.84−o(1)} 不同，H 是所有真实见证边的输入弦长联合支撑，不能混同。且对任意 K≥2，Σ\_{t:k(t)≥K}k(t)≪M^ε\|S−S\|/(K−1)。取 K=N^{1/20}，高重数弦边占比≪N^{-1/100+o(1)}，因为 \|S−S\|/L≪α^{-2}λ^{-4}≤N^{4δ+o(1)}。这表明反设图绝大多数边必须具有低弦长重数，而不是假设其集中。  
直接可消费的联合条件（candidate，未证）：若真实共享 S 的提取图必满足 Σ\_t k(t)(k(t)−1)≥N^{2+η}，其中 η\>4δ，则 (R3.1) 与 \|S−S\|≤N^{2+4δ+o(1)} 矛盾。等价的充分方向是强制 \|H\|≤N^{1.95}，由 (R3.2) 立即矛盾。这里不是调整 H2 的局部参数；它是联合边图的消耗门槛。没有证明这两个充分条件中的任何一个，且它们彼此并非逻辑等价。

§3 临界障碍与停止判决  
仅由 L≫αm 和 \|H\|≤2M−1，Cauchy–Schwarz 给 Σ k²≥L²/(2M−1)，量级至多能保证 N^{2−2δ−o(1)}；扣除 L 后甚至不能保证非对角项的正幂下界。上界预算为 N^{2+4δ+o(1)}，因此不存在正的全局指数余量。即便完全保留真实共享 S、α λ 耦合及共同锚点结构，本轮的平移差分注入只控制等长弦碰撞，未控制不同弦长之间的耦合。不能把低重数或联合弦长分散本身当作矛盾。旧 DEAD\_ENDS \#4/\#14 提醒不能用等长弦集中或抽象 Sidon 推断替代缺失的算术桥接。没有构造满足全部反设的渐近反例。没有调整 H2、没有引入低秩 GAP、没有开启其他机制。

§4 Gate 2 实测（精确整数）  
实际运行 JavaScript 穷举 \[1,8\] 的255个非空子集，P=x³、−2x³+3x²+x、x³−9x²，共765组。每组取 S 为全部非零真实差值支撑，按 x,y 递增顺序选首个见证；枚举有序边对，筛 u−x=v−y≠0，验证 s'−s=h(x−y)\[3a(x+y+h)+2b\]、s'−s∈S−S、非零性、(h,t,w) 注入及 Σ k(k−1) 精确计数。输出 cases=765, pairs=11778, zeros=0，全部断言通过。所有整数在 JS 安全整数范围内，无 FFT 或浮点近似。该测试只验证联合恒等式和注入，不是对大 N 高能量反设的实证，也未单独测试 BSG 提取后的 S。  
Gate 1：49/25=2−4/100；高重数边比例指数 4/100−1/20=−1/100；全局目标无正余量。Gate 3：真实差值标签单射、共享 S、跨锚点、全矩 R2 反设接口均保留；最后矛盾未证，不能标记全局通过。

§5 交接  
建议仅将 (R3.1) 登记为待独立审计的 unconditional 联合计数引理 WinB\_G3R3\_JointDiagonalTranslationDivisorBound，(R3.2) 为其在 R2 反设下的推论，target\_exponent\_gain=0。不要将联合充分条件登记为定理。当前机制仍未闭合；本轮停止于明确的不同弦长耦合障碍，不以局部指数冒充全局进展。未修改 THEOREMS 或 DEPENDENCIES。  
══════════════════════════════════════════════════

══════════════════════════════════════════════════  
Gen3-R3 \| Window B — B2 Joint-Fiber Rigidity (Proof Mode)  
CMR-GEN3-R3-20261201 · revision 4 · 2026-12-01  
唯一靶点：B2\_SharedDifferenceFiberRigidity  
本轮结论：PARTIAL\_PROOF / JOINT\_PROJECTION\_SIEVE / GLOBAL\_BRIDGE\_OPEN。  
没有闭合 N^5.99，没有渐近反例，没有修改 H2 参数。获得一个同时作用于全部真实逆纤维的严格二阶因子分解—双投影筛，及其可直接消费的联合重叠判据；遗留的重叠下界尚不能由 R2 已证前提推出。target\_exponent\_gain=0。

§0 权威快照与去重  
实际下载 MANIFEST\_Gen3\_R3.json、CubicMomentResearch\_Gen3\_R3\_20261201.zip、THEOREMS\_Gen3\_R3.json。确认 snapshot\_id=CMR-GEN3-R3-20261201，revision=4。归档 SHA-256=89fce4ef77b24b949fce172237ad0d9e43c1ad7e56f140598270208d47adfdbc，与 manifest 一致；逐实际文件字节验证 core\_file\_sha256 14/14 全部一致。独立定理表 51 条，SHA-256=8f0c2e5cd18fdc13f0a36c066df1fc17b90b80a20bd4b387178fbda7bf6480eb，与归档 THEOREMS.json 一致。依赖节点31、边26为清单声明；未另行解析依赖图（Window B allowlist 不含依赖表）。  
读取本轮 DISPATCH\_HUB、归档 BOOTSTRAP\_L0.md、FRONTIER.md、DEAD\_ENDS.md、51条权威定理记录、OUT\_WINDOW\_B Gen3-R2 节。其他核心文件仅作哈希核对；未使用专家专用 brief、其他窗口报告正文或旧根目录文件。  
B2-R2-1/2/3 已标记 math\_audited，作为已证接口保留，不重复证明，不修改 H2。DEAD\_ENDS \#7/\#9/\#14 与 Gen3-R2 的 H2、模压缩障碍全部遵守。下述结论不由一般小倍增推 GAP，不调用抽象 Sidon 增长定理；只用真实整数端点、标签差集、精确二阶因子分解。权威定理表未见以下全图双投影碰撞不等式及其 alpha/lambda 联合预算，不能据摘要缺失声称文献或旧项目中绝对不存在相似公式。  
冻结：P(X)=aX³+bX²+cX+e，a≠0 固定，A⊂\[1,M\]∩Z，\|A\|=N，M≍N²，δ=1/100。E₄,P(A)≥N^(6−δ) 为反设。记 D=(P(A)−P(A))\\{0}，m=\|D\|=N^(2−o(1))。R2-2 提供 α,λ∈(0,1\]，αλ≥N^(−δ−o(1))，S⊂D，\|S\|≫αm，\|S−S\|≪α^(-1)λ^(-4)m，\|2S−2S\|≪α^(-7)λ^(-16)m，\|4S−4S\|≪α^(-15)λ^(-32)m。选定每个 s∈S 的唯一真实见证 (x,y)∈A²，P(x)−P(y)=s。所有 o(1) 仅为任意小幂及常数/log 损失，不隐藏固定 δ。

§1 \[PROVED\] 全图双投影二阶有限差分筛  
设 F⊂A×A 为任意真实见证边集，标签 σ(x,y)=P(x)−P(y) 非零且在 F 上单射，标签全落在同一个 S。记 L=\|F\|，物理弦长 H(x,y)=x−y，端点和 J(x,y)=x+y。定义  
  C\_−(F)=\#{(e,f)∈F²:e≠f, H(e)=H(f)},  
  C\_+(F)=\#{(e,f)∈F²:e≠f, J(e)=J(f)}.  
两者计有序边对。则  
  C\_−(F)+C\_+(F) ≪\_{P,ε} M^ε \|(S−S)\\{0}\|.              (R3.1)  
这里使用共同 S 而非各纤维自己的 \|2P(X)−2P(X)\|，省去了 R2 逐纤维高阶增长的损失。任意固定的非零标签差 v=σ(e)−σ(f) 分别至多 M^{o(1)} 个上述碰撞边对。

证明 A：同物理弦长。  
若 e=(x,y), f=(z,w)，且 x−y=z−w=h，则 h≠0（标签非零），令 k=y−w=x−z。两边不同故 k≠0。直接二阶有限差分：  
  v=P(y+h)−P(y)−P(w+h)+P(w)  
   \=h k \[3a(y+w+h)+2b\].  
v≠0 由标签单射得到。置 ℓ=3a(y+w+h)+2b，则 h k ℓ=v 为三个非零整数因子的精确分解。每个有序带符号三因子分解唯一确定 y+w=(ℓ−2b)/(3a)−h 与 y−w=k，继而唯一恢复 y,w,x,z（不是整数或超出范围者舍弃）。因此固定 v 的碰撞数≤4τ₃(\|v\|)≪\_{P,ε}M^ε，因为 \|v\|≪\_P M³。逐 v∈(S−S)\\{0} 求和。

证明 B：同端点和（反射投影）。  
若 x+y=z+w=t，记 h=x−y，h'=z−w，k=h−h'≠0，H₀=h+h'。恒等式  
  P(x)−P(y)=h\[a(3t²+h²)/4+bt+c\].  
因此  
  16v=k\[12at²+3aH₀²+ak²+16bt+16c\].                    (R3.2)  
特别地 k\|16v。固定这个带符号整数因子 k，配方得  
  (6at+4b)²+(3aH₀)²  
    \= 3a(16v/k−ak²−16c)+16b² \= R(v,k).                 (R3.3)  
这是正定二元整数平方和，不要求 a\>0。若 R\<0 无解；R=0 至多一组整数平方根向量；R\>0，整数有序带符号平方和表示数 r₂(R)≤4τ(R)，由高斯整数分解或经典两平方和公式。实际解有 \|k\|≤2M，\|R\|≪\_P M³，故每个 k 的候选数≪\_{P,ε} M^ε。由 (6at+4b,3aH₀) 唯一恢复 t,H₀，再由 h=(H₀+k)/2, h'=(H₀−k)/2 唯一恢复四端点。k 的个数≤2τ(16\|v\|)；总数仍≪\_{P,ε}M^ε（缩小除数界所用 ε）。逐 v 求和即得 (R3.1)。零平方和已经单独处理，不将其视为可无限参数化的退化支。∎

重要结构：两种碰撞都跨越不同真实锚点（固定 x 时相同 H 或 J 都固定 y）。它们分别等价于真实纤维的平移重叠和反射重叠：  
  C\_−=Σ\_{x≠z}\|(x−X\_x)∩(z−X\_z)\|,  
  C\_+=Σ\_{x≠z}\|(x+X\_x)∩(z+X\_z)\|.  
不把 X\_x 或其像当作独立抽象集合。标签差 v 来自同一个 S−S，所有碰撞共享同一整数因子预算。进一步，若固定非零锚点间距 g=x−z，则两类碰撞均有 g\|v；同弦长证明中 k=g，同和证明中 k=2g。故对按 g 分组的 C\_±(g)，  
  C\_−(g)+C\_+(g) ≪ M^ε \#{v∈(S−S)\\{0}:g\|v}.            (R3.4)  
对任意一组 g 可求和，并以 τ(\|v\|) 控制每个 v 的重复消费。该式不是假设模压缩，不改变任何 H2 参数。

§2 \[PROVED\] 与 B2-R2 的联合定量消费  
取 R2 选定见证图中所有大纤维：X\_x={y:(x,y) 被选中}，保留满足 \|X\_x\|≥\|S\|/(2N) 的锚点集合 U。小纤维总边数至多 \|S\|/2，所以保留图 F 的边数 L≥\|S\|/2≫αm，\|U\|≥L/N，且每纤维 n\_x≥\|S\|/(2N)。原 R2-3 的 \|X\_x−X\_x\|≥N^(2−16δ−o(1)) 仍成立（不替换、不弱化）。

代入 (R3.1)：  
  C\_phys := C\_−+C\_+ ≪ M^ε α^(-1)λ^(-4)m  
                         ≤ N^(2+4δ+o(1)).              (R3.5)  
因为 α^(-1)λ^(-4)≤(αλ)^(-4)，m≤N²。δ=.01 时上界 N^(51/25+o(1))=N^(2.04+o(1))。

令 H\_F={x−y:(x,y)∈F}, J\_F={x+y:(x,y)∈F}。对每种投影，按投影值计重数 r，Σr=L，Σr²=L+C\_±。Cauchy–Schwarz 和 \|S−S\|≥\|S\|≥L 给出  
  min(\|H\_F\|,\|J\_F\|)  
   ≫ M^(-ε) α³λ⁴m  
   ≥ N^(2−4δ−o(1))=N^(49/25−o(1)).                    (R3.6)  
这里 α³λ⁴≥(αλ)^4。所有大纤维的平移和反射支撑在物理高度上几乎达到临界 N²，而非只说明单纤维差集大。

更强的同锚点族重叠预算：  
  C\_phys/\|U\|² ≪ N^{o(1)} α^(-3)λ^(-4) N²/m  
                     ≤ N^(4δ+o(1)).  
所以在所有大锚点有序对上，平均的平移/反射重叠至多 N^(1/25+o(1))。分母为 \|U\|²，与 \|U\|(\|U\|−1) 渐近等价。

§3 \[PROVED\] 同一批纤维的普通共同邻居与物理重叠之间的严格分离  
定义  
  C₀=Σ\_{x≠z∈U}\|X\_x∩X\_z\|  
     \=Σ\_{y∈A} r\_F^in(y)(r\_F^in(y)−1).  
由 Σ\_y r\_F^in(y)=L 和 Cauchy–Schwarz，  
  C₀≥L²/N−L ≫ α²m²/N ≥ N^(3−2δ−o(1)).               (R3.7)  
最后一步因 L/N→∞。每一个普通共同邻居 y 都真实见证两个标签 P(x)−P(y), P(z)−P(y)∈S，两者差等于 P(x)−P(z)，并非虚拟点。  
与 (R3.5) 用同一 L、α、λ 联合相除，得  
  C\_phys/C₀ ≪ M^ε α^(-3)λ^(-4) N/m  
                 ≤ N^(−1+4δ+o(1)).                    (R3.8)  
在 δ=.01 下为 N^(−24/25+o(1))=N^(−.96+o(1))。  
这是本轮最直接可消费的联合多纤维刚性结论：同一真实锚点族既有至少 N^(2.98−o(1)) 普通共同邻居事件，同时所有物理平移/反射碰撞不超过 N^(2.04+o(1))，且保留了 alpha/lambda 耦合，比例上界比独立使用两个指数更强（−.96 而不是 −.94）。

唯一消费判据（尚未证明，不登记为定理）：  
  \[Candidate — JointOverlapReturn\]  
  在 R2 全部反设提取前提（尤其真实 S 的小增长及共同锚点）下，证明存在固定 ρ\<24/25，使同一 F 满足  
      C\_phys ≥ N^(−ρ−o(1)) C₀.  
  则与 (R3.8) 矛盾。例：若证明 ρ=19/20=0.95，则严格指数余量 1/100；连同 B2-R2 返回原全矩，直接闭合 δ=1/100 的阶段目标。  
  等价地，可证明 C\_phys/C₀ 的任何超过 N^(−24/25) 的固定幂下界。此判据不涉及 H2，不改变模数、短区间或纤维阈值；也不要求将任意小倍增集放进 GAP。  
未证明这个下界。不得把 C₀ 的共同邻居事件当成 C\_phys 的平移或反射事件：前者 y=w，后者必须 y−w=±(x−z)。对不同锚点，前者与后者是不同类型的边对。由大量四环也不能自动转换：矩形 (x,y),(x,w),(z,y),(z,w) 的标签交错和恒为零，二阶混合差分退化，不能使用非零三因子计数。下界必须额外消耗 S 的小增长与 P 的真实耦合。

§4 对消费判据的真实整数压力测试（不宣称反驳全前提）  
为了确认不能从“临界高度+真实三次标签+稠密共同锚点”偷推出 JointOverlapReturn，用 DEAD\_ENDS \#14 已知构型作为真实输入端点，而不是把抽象 Sidon 集当成多项式像。取任意奇素数 p，N=p，  
  A\_p={2p i+(i² mod p)+1:0≤i\<p}⊂\[1,2p²\]，  
  P(X)=X³.  
对每个非零实际立方差取一个真实边见证，得 F\_p 与标签 S\_p=D。由固定非零差的除数界 L\_p=N^(2−o(1))。  
证明物理弦长在全部不同端点有序对上单射：若 a\_i−a\_j=a\_k−a\_l≠0，则两小余数之差的差绝对值\<2p，故 i−j=k−l；模 p 用 i²−j²=k²−l² 且 i−j 非零可逆，推出 i+j≡k+l (mod p)。p 奇，得到 i=k,j=l。因而 C\_−=0。由非零差单射，普通和的无序表示也至多一个，故在不同端点有序对上每个和至多两个表示，C\_+≤L\_p。另一方面 C₀≥L\_p²/N−L\_p=N^(3−o(1))。  
所以 C\_phys/C₀≤N^(−1+o(1))，足以否定仅由真实端点、高度、稠密见证图推导 ρ\<.96 的普遍下界。这一构型没有验证 \|S\_p−S\_p\| 的小增长条件、alpha/lambda 耦合或 E₄≥N^5.99，绝不是 B2\_SharedDifferenceFiberRigidity 或原命题的反例。结论仅为：JointOverlapReturn 若成立，必须实质使用共享 S 的增长预算，不能仅靠普通共同邻居多。这个压力测试不重新启用抽象 Sidon 路线。

§5 Gate 1–3 及可复现精确整数检查  
Gate 1（所有固定指数使用 Fraction）：  
  δ=1/100；  
  联合碰撞上界 2+4δ=51/25；  
  双投影支撑下界 2−4δ=49/25；  
  平均重叠上界 4δ=1/25；  
  联合比例上界 −1+4δ=−24/25；  
  候选ρ=19/20时条件余量 24/25−19/20=1/100。  
  未获得全局 target gain，消费判据为未证候选。

Gate 2（实际执行 window\_b\_gen3\_r3\_joint\_check.py）：  
• 穷举 \[1,7\] 的127个非空子集，4种三次多项式 (a,b,c,e)=(1,0,0,0),(-2,3,1,-5),(1,-9,0,2),(1,-6,11,0)，每种分别使用完整见证选择和筛边条件 (x+2y) mod 3≠0；另用固定 seed=20261201 的24个8点整数集。每个非零标签只保留唯一真实有序见证。  
• 分别按 x−y、x+y 分桶，逐有序不同边对验证三因子恒等式、k\|16v、(R3.2)/(R3.3)，逐非零 v 枚举整数因子并验证 4τ₃(\|v\|) 及两平方和表示上界（R=0 单独计数），核验碰撞计数与 Cauchy–Schwarz 投影不等式。所有运算使用整数/isqrt/Fraction，无浮点、FFT 或近似。  
• 对上述 A\_p 实际构造真实立方差见证并计算碰撞；只是图投影压力测试，不伪称模拟高能量反设。  
实际输出：  
exact witness graph cases= 1040 ordered collisions h,s= \[8388, 13664\] zero norm cases= 256  
p= 5 M= 42 L= 20 h offdiag= 0 s offdiag= 20  
p= 7 M= 86 L= 42 h offdiag= 0 s offdiag= 42  
p= 11 M= 222 L= 110 h offdiag= 0 s offdiag= 110  
p= 17 M= 546 L= 272 h offdiag= 0 s offdiag= 272  
p= 31 M= 1862 L= 930 h offdiag= 0 s offdiag= 930  
p= 61 M= 7322 L= 3660 h offdiag= 0 s offdiag= 3660  
collision upper exponent= 51/25 projection lower exponent= 49/25 mean overlap upper exponent= 1/25 conditional margin= 1/100  
全部 assert 通过。1040 是真实见证图测试数，包含无碰撞情形；8388/13664 是精确枚举的两类有序非对角碰撞，256 是二元范数 RHS=0 的实际测试事件。有限测试不证明渐近全局结论。源码和 stdout 在本轮对话提供。

Gate 3：所有计数保持同一真实 S 的唯一有序边见证、同一 A、共同锚点结构，保留 R2 的 αλ 与所有高阶增长上界；实际新筛只需要一阶 S−S 上界。没有将一般小倍增替代低秩 GAP，没有用独立抽象 Sidon 集证明闭合，没有调整 H2。全局返回的缺口严格定位到 JointOverlapReturn，未通过全局 admission。

§6 总控登记建议与停机判决  
建议待 Window C 审计的新条目 WinB\_G3R3\_JointPhysicalProjectionSieve：unconditional（R3.1–R3.4），full\_proof\_available，机制 B2\_CubicCubeModularProductSieve，target\_exponent\_gain=0。  
WinB\_G3R3\_SharedAnchorOverlapSeparation：conditional implication under high-energy premise（R3.5–R3.8），full\_proof\_available，依赖 WinB\_G3R2\_CoupledGraphExtraction、上述双投影筛，target\_exponent\_gain=0。  
JointOverlapReturn：candidate / unproved；仅用于精确记录可消费条件，不作为新独立机制，不重新启动 H2，不视为已完成 B2 关闭。§4 是删去共享 S 小增长前提后的压力测试，并非完整反例。未修改权威定理表、manifest 或依赖图。  
最终判决：本轮找到真正联合的、由同一个 S−S 消耗的多纤维上界和双投影算术刚性；但尚无直接完成矛盾的联合下界。B2\_SharedDifferenceFiberRigidity 保持 OPEN，阶段目标 N^5.99 未闭合。若总控继续本机制，必须证明使用 S 小增长的 JointOverlapReturn 或直接证明与 (R3.5)/(R3.8) 矛盾的联合定理；若不能，则按原预算停机，不重复调参或把局部上界包装成全局节省。  
══════════════════════════════════════════════════

Gen3-R4 \| Window B — B2 Admission Pre-check ONLY  
CMR-GEN3-R4-20261201, revision 5, 2026-12-01  
Decision: STOP\_NO\_NEW\_BRIDGE  
Mechanism: B2\_SharedDifferenceFiberRigidity \= paused\_stop\_loss (unchanged)  
Selected standby leaf: J / JointOverlapReturn. Leaf O (H/H\*) not investigated.

§1 Scope and authoritative state  
Read the six requested Drive documents: DISPATCH\_HUB, BOOTSTRAP\_L0.md, FRONTIER.md, DEAD\_ENDS.md, AUDIT\_GEN3\_R3\_20261201.md and only the Gen3-R3 section of OUT\_WINDOW\_B (filtered from the connector response). Dispatch/bootstrap/frontier identify the current R4 snapshot and revision 5; the audit intentionally refers to R3 revision 4\. No separate archive/manifest hash verification was performed in this six-document pre-check. R3 audited results are retained, no ordinary B2 proof round is reopened.

§2 Frozen admission interface (not a new result)  
Keep the same real integer witness graph F from the R2–R3 high-energy extraction, with injective nonzero cubic-difference labels in the shared S, m=N^(2−o(1)), αλ≥N^(−1/100−o(1)), \|S−S\|≪α^(−1)λ^(−4)m and the existing higher-growth budgets. C\_phys=C\_−+C\_+ counts equal physical differences or sums of distinct edges, while C₀ counts common right-endpoints of distinct anchors. R3 independently audited C\_phys/C₀≪N^(−24/25+o(1)). Admission requires a lower bound on the SAME F, C\_phys≥N^(−ρ−o(1))C₀ for fixed ρ\<24/25, or another rigorous directly consumable contradiction preserving these premises, or a full-premise asymptotic counterexample. Existing R3 Sidon obstruction only refutes the weakened statement without low growth of S, and is not a full-leaf counterexample.

§3 Limited external theorem screening (no admission)  
1\. Expanding polynomials for sets with additive structure, arXiv:2410.20618, Theorems 1.5–1.6 (https\://arxiv.org/abs/2410.20618). The theorem explicitly needs small sumsets of its input sets, e.g. \|A+A\|≤c\|A\|^(3/2), and controls polynomial image cardinality on Cartesian products. In the physical endpoint variables the required small sumset hypothesis is unavailable (R2's large fibers in fact have difference set ≥N^(1.84−o(1)); Ruzsa \|X−X\|≤\|X+X\|²/\|X\| alone does not establish the required small sumset). Substituting S instead does not turn its scalar labels into the physical endpoints or give the joint collision lower bound on F. No valid transfer or net exponent ledger identified. Rejected as a ready bridge, not a refutation of the theorem.  
2\. On common energies and sumsets, JCTA 2025, DOI 10.1016/j.jcta.2025.106026 (https\://doi.org/10.1016/j.jcta.2025.106026). Public abstract describes a polynomial relation between small doubling and common additive energies of subsets. The relevant sets there would be scalar labels, not physical endpoints; no verified lower bound for the same F's C\_phys follows. Full publisher text returned access denied; abstract-level screening only, not a comprehensive theorem audit. Rejected for admission on available evidence.  
3\. Gowers–Green–Manners–Tao, Marton's conjecture in abelian groups with bounded torsion (https\://arxiv.org/abs/2404.02244). Its stated group-structure hypothesis does not directly apply to integers with ordinary addition, and no verified physical-coordinate lift with the necessary quantitative loss was found. No assumption of low-rank GAP or of a modular-to-integer transfer is made.  
These are limited relevance screens, not a claim that all external mathematics has been exhausted. No new upper/lower bound closing the frozen interface, or asymptotic counterexample preserving low growth of S, has been established.

§4 Gate and stop decision  
Gate 1: no new positive global exponent margin; target\_exponent\_gain=0. Gate 2: not applicable (no new theorem or construction submitted; no new numerical experiment claimed). Gate 3: no valid external-to-real-witness-graph bridge certified. Keep JointOverlapReturn hypothesis\_open / standby; H/H\* unchanged. No H2 parameter changes, no repeated local sieve, no new mechanism name, no dropping the low-growth premise, no abstract Sidon or low-rank GAP shortcut, no Expert Oracle invocation. No theorem/dependency/Lean updates. STOP\_NO\_NEW\_BRIDGE; do not reset B2 budget.  
