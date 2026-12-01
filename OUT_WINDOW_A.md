Round 3 — Window A / Track A：秩差多项式子序列预算与模素数代数曲线覆盖反例  
ISO 时间戳：2026-12-01T16:50:21+08:00  
状态：部分无条件引理与严格反例，原 RankGap 目标仍开放；提交中央审计。  
读取：DISPATCH\_HUB Round 3（16:44 CST）、BOOTSTRAP\_L0.md、DEAD\_ENDS.md（含21–25）、SESSION\_SYNC\_20261201.md（含Round 2晋升），以及 OUT\_WINDOW\_C Round 2 的秩差定义和已审计引理。选择任务(2)，不再重复普通 W₂ 大筛、逐项绝对 Gauss 预算、固定 q Jacobi 核、低弦长多样性或连续单调段。未读取独立冻结块文件；不修改数据库或其他窗口输出。本文只使用自包含整数代数和已审计的 RankGap 消费公式，无外部新定理或未验证文献输入。没有宣称 DSJC 已被反驳或封存；本轮直接选择另一允许任务。

1\. 冻结目标与 Gate 1  
令 A={a₁\<⋯\<a\_N}⊂\[1,M\]∩Z，M≍N²。当前目标专门针对 P=X³（一般固定三次仍需另核验归约）。  
h∈{1,…,N−1}，I\_h={1,…,N−h}，n\_h=N−h，  
w\_h(t)=\#{i∈I\_h:a\_{i+h}³−a\_i³=t}。  
𝓛=max\_h \|\|w\_h\*w\_h\|\|₂²（负 h 仅对应反射、能量相同）。  
SESSION\_SYNC 第4节已审计 WinC\_LuckyPairs\_RankGap：  
E\_{4,X³}(A) ≪\_ε M^ε \[N⁴𝓛^{3/4}+N^{9/2}𝓛^{1/2}+N^{17/3}\]。  
因此若 𝓛≪M^ε N^{8/3−η}，则 E₄≪M^ε N^{6−δ}，δ=min(3η/4,1/6+η/2,1/3)\>0。注意这只是固定幂次突破，不是最终 N⁵。  
本轮尝试的非连续结构与 Window C Round 2 的实际弦长分层不同：允许同一子序列内物理弦长全部不同，但要求真实整数端点同时是一个共同整数参数的有界次数多项式。证明在足够少的此类子序列及少量坏边条件下，可严格通过理想指数门；然后检验这种覆盖能否普遍存在。  
固定 D,C≥1。设每个 h 的秩差边可以分成若干组 J\_{h,j}（可任意不连续）与剩余 R\_h。每个组存在 X\_j,Y\_j∈Q\[t\]，deg≤D，以及不同整数参数 t\_i∈\[−M^C,M^C\]，使 (a\_i,a\_{i+h})=(X\_j(t\_i),Y\_j(t\_i))。参数、系数、分组和组数可随 A,h 变化。只要求在实际选取的整数参数点成立，绝不假设曲线连续插值保持端点顺序、凸性或整数性。  
记 n\_j=\|J\_{h,j}\|，r\_h=\|R\_h\|，B\_h=Σ\_j√n\_j，K\_eff^poly(h)=B\_h²/n\_h。  
本轮证明的预算为  
E(w\_h) := \|\|w\_h\*w\_h\|\|₂² ≪\_{D,C,ε} M^ε (B\_h+r\_h^{3/4})⁴。  
若对每个 h 有 K\_eff^poly(h)≤N^{1/3−ξ} 且 r\_h≤N^{8/9−ζ}，其中 ξ,ζ\>0固定，则  
𝓛≪M^ε N^{max(8/3−2ξ,8/3−3ζ)}。  
取 ξ=1/12, ζ=1/36，条件分别为 K\_eff^poly≤N^{1/4}, r\_h≤N^{31/36}，得 𝓛≪M^ε N^{31/12}，η=1/12，E₄≪M^ε N^{95/16}=N^{6−1/16}M^ε。  
精确 Python Fraction 指数账本输出见附录。此为真正可消费的条件性指数门；不意味着上述结构假设无条件成立。

2\. 无条件引理：共同整数多项式参数上的秩差能量  
设一组 J 有 n\_j=s 个边，(x\_i,y\_i)=(X(t\_i),Y(t\_i))，x\_i\<y\_i，x\_i 两两不同，t\_i 为不同的有界整数，X,Y∈Q\[t\] 的次数≤D。设权重 v(d)=\#{i:y\_i³−x\_i³=d}。  
结论 E(v)≪\_{D,C,ε}M^ε s²。  
证明：  
(a) 若 s≤D，直接 E(v)≤s⁴≤D²s²。否则在 D+1 个不同整数参数处的整数值确定 X,Y。Vandermonde 矩阵 V=(t\_i^k)\_{0≤i,k≤D} 可逆，取公共分母 Q=\|det V\|（正整数），QX,QY∈Z\[t\]；Q≤(2M^C)^{D(D+1)/2}。这给出了不依赖任意系数高度假设的统一多项式高度控制。  
(b) 设 G(t)=Q³(Y(t)³−X(t)³)=(QY)³−(QX)³∈Z\[t\]，次数≤3D。令 d₀=max(deg X,deg Y)≥1（x\_i 两两不同），X≠Y。分解  
Y³−X³=(Y−X)(Y²+YX+X²)。  
实有理系数保证第二因子的最高项不可能抵消：若 X,Y 同次数且首项系数为 u,v，则 u²+uv+v²\>0；若次数不同，较大次数项的平方首项非零。所以 deg(Y²+YX+X²)=2d₀，deg G=deg(Y−X)+2d₀≥2。此处明确排除退化成线性多项式导致 N³ 能量的危险；它正是立方差的代数性质，不是任意序列的结论。  
(c) 对任意非零整数差 k，G(t\_i)−G(t\_l)=k 时，Δ=t\_i−t\_l 非零且 Δ\|k。固定 Δ 后 G(z+Δ)−G(z)=k 是次数 deg G−1≥1 的非零多项式方程（首项系数为 deg G·Δ·lc(G)），故 z 至多 3D−1 个可能。又 \|k\|≪Q³M³≤M^{O\_{D,C}(1)}，除数界给出每个非零差的有序表示数≪\_{D,C,ε}M^ε。零差的表示数≤3D s，因为每个 G(t) 值至多3D 个参数。缩放 G=Q³d 为单射缩放，不改变加性能量。  
(d) E(v)=Σ\_k \#{(i,l):G(t\_i)−G(t\_l)=k}²。零差项 O\_D(s²)，非零项以最大重数乘总质量≤M^εs²，证毕。  
该引理允许 t\_i 不连续，不要求相邻普通差固定。例如 a\_i=i(i+1)/2 时每个 h 的全部边由 t=i 的二次多项式参数表示，即使 h=1 的实际弦长多样性达到 N−1，也有 E(w\_h)≪M^ε n\_h²。交替步长例可在奇偶指标上分成两条线性参数曲线，不需要连续单调段。  
对坏边 r\_h：任意非零立方差 d=y³−x³，正弦长 g=y−x\|d，固定 g 后 d=3gx²+3g²x+g³ 对 x\>0 严格递增，故任意秩差边子集的差值重数≪M^ε。其卷积能量 E(v\_bad)≤\|\|v\_bad\*v\_bad\|\|∞\|\|v\_bad\*v\_bad\|\|₁≤\|\|v\_bad\|\|∞r\_h³≪M^εr\_h³。  
对各组与坏边的 Fourier L⁴ 范数用 Minkowski，得到第一节预算。可取 \|J\| 的加权表达，而非仅仅组数；若 K\_h 个组，则 B\_h≤√(K\_h n\_h)。常数与 D,C 固定，ε 损失通过缩小输入 ε 统一吸收。

3\. 真正覆盖全部 h 的结构化正例：多项式准周期及稀疏污染  
设有正整数 K、固定 D 和模型 Q\_r∈Q\[t\]（r mod K，deg≤D），原排序 a\_i 在除至多 R 个指标外满足 a\_i=Q\_{i mod K}(i)。这里不假定实际 A 是区间，不要求模型在坏点上取合法值。对任意 h，至多2R 个 i 使 i 或 i+h 是坏点；余下 i 按 i mod K 分组。对每组 t=i，X(t)=Q\_r(t)，Y(t)=Q\_{r+h mod K}(t+h)，次数仍≤D，整数参数≤N≤M。故  
𝓛≪M^ε \[√(KN)+(2R)^{3/4}\]⁴。  
例如 K≤N^{1/4}, R≤(1/2)N^{31/36}，获得第一节的 E₄≪M^εN^{95/16}，所有 h 同时成立。对于固定周期、无坏点，𝓛≪M^εN²，RankGap 消费给 E₄≪M^εN^{17/3}（其第三项为瓶颈）。这是结构化族上的无条件结果，不是一般 A 的新全局突破。  
实际实验另外对 n=24,48,96，模型 a\_i=n+(n/2)i+i²+2(i mod3)（i 从0起），在两个指标各加1，逐个 h 独立验证多项式表示与坏边计数，并计算真实最大秩差能量。见第二段代码及 stdout。没有假定一般稀疏输入接近该模型。

4\. Gate 2 的渐近反例：普适少量有界次数代数曲线覆盖不成立，即使允许非连续子序列  
本节不仅否定连续段或固定弦长；直接排除上述多项式参数覆盖的普适前提，而且对更宽的任意有界总次数隐式代数曲线同样成立。  
固定整数 d≥1，取素数 p\>d(d+1)，N=2p，M=N²。对 i=0,…,p−1 定义  
x\_i=(2p+1)i+1，  
y\_i=(2p+1)i+2+(i^{d+1} mod p)，  
A\_p={x\_i,y\_i:0≤i\<p}。  
余数取0到p−1。显然 x\_i\<y\_i\<x\_{i+1}，因 y\_i−x\_i∈\[1,p\]，x\_{i+1}−x\_i=2p+1。最大端点≤(2p+1)(p−1)+p+1=2p²≤N²，最小1。故 A\_p 是真正临界高度的整数集合，其排序为 x₀,y₀,x₁,y₁,…。h=1 的真实秩差边包含全部 p 个配对 (x\_i,y\_i)，另有 p−1 个间隙边；没有使用抽象差值替代真实立方。  
定理：任意非零总次数≤d 的实系数二元多项式 H(X,Y)，至多在这些 p 个选定配对中的 d(d+1) 个点上为零。  
证明：若一个实系数 H 在超过 d(d+1) 个指定整数点上为零，这些线性齐次约束组成整数矩阵。非平凡实零空间意味着非平凡有理零空间（秩由非零整数子式决定），因此存在同次数界的非零整系数 H₀ 在全部这些点上为零；除去全部系数的 gcd 后，可取原始整数系数，模 p 仍非零。  
模 p，x\_i≡i+1，y\_i≡i+2+i^{d+1}。考虑  
R(T)=H₀(T+1,T+2+T^{d+1})∈F\_p\[T\]。  
对于单项式 X^jY^k，j+k≤d，代入后的最高次数 e(j,k)=j+(d+1)k，首项系数1。所有 e(j,k) 两两不同：若 e(j,k)=e(j',k')，则 j−j'=(d+1)(k'−k)，而 \|j−j'\|≤d，故只能相等。因此非零模 p 系数中取最大 e，其首项不可能被其他单项式抵消，R 非零，deg R≤d(d+1)。于是 R 至多有 d(d+1) 个不同 F\_p 根，矛盾。证毕。  
这个结果对曲线的可约性、系数高度、斜率、选取点是否连续均无任何限制。也不依赖浮点数或随机概率。  
推论：若以 K 条总次数≤d 曲线覆盖 h=1 的全部边，允许遗漏 r 边，则  
K≥(p−r)/(d(d+1))。  
取 r=o(N)，固定 d，即 K=Ω\_d(N)，严格大于 Gate 1 所需 N^{1/3−ξ}。  
进一步，对于共同参数的有界次数 D 多项式曲线，取 d=2D。任何 X(t),Y(t) 次数≤D 的多项式参数轨迹都位于某个非零总次数≤2D 的隐式代数曲线：代入单项式 X^jY^k（j+k≤2D），共有 (2D+1)(2D+2)/2=2D²+3D+1 个，而代入后的次数≤2D²，所在向量空间维数≤2D²+1，线性相关。故存在非零 H 满足 H(X(t),Y(t))≡0。应用上一定理，每组至多覆盖 d(d+1) 条指定边。  
加权版本也无法逃过：设每个组内包含 r\_j 个指定配对，则 r\_j≤d(d+1)，Σr\_j≥p−r，且 √n\_j≥√r\_j≥r\_j/√(d(d+1))。于是  
B\_h≥(p−r)/√(d(d+1))，  
K\_eff^poly(h)=B\_h²/(N−1)≫\_D N（r=o(N)）。  
所以连加权预算的充分条件也被精确击穿，而不仅是粗糙组数条件。该反例同时允许不连续选点、任意实系数代数曲线以及稀疏删除。  
若试图使 D 随 N 增长，不能沿用第二节固定 D,C 的 M^ε 除数预算（Q 的高度指数随 D² 增长），且该构造本身依赖 d；不存在已证明的统一 growing-degree 消费。这里不将固定次数反例错误扩大为所有可能的子序列或分段方法。  
最重要的区分：这不是 𝓛≪N^{8/3−η} 的反例！它仅反驳“先用普适少量有界次数代数曲线覆盖真实秩差端点，再用曲线内除数刚性”的闭合机制。事实上实验中此反例族的 h=1 能量始终恰为其 Sidon 型平凡计数 2(N−1)²−(N−1)，与目标相容。不能由此推断一般族或该族所有 h 的渐近能量。反例说明低能量不必源自低次数曲线覆盖，必须寻求跨曲线、模不同素数或真实四边之间的更直接约束。

5\. 三道门的准确判定及五问  
Gate 1：共同整数多项式参数引理的理想消费严格通过（示例 E₄ 指数95/16\<6）。普适小曲线覆盖机制被第四节的渐近整数反例击穿；完整 RankGap 证明未通过 Gate 1。  
Gate 2：实际 Python 精确整数验证以下内容：非连续奇偶子序列和三角数多项式参数的能量；实际为9个结构化小样本、6个模曲线障碍构型和3个带稀疏污染模型，共18条构型记录；模 p 线性代数以完全整数 Gaussian elimination 检验每个抽样的 d(d+1)+1 个指定配对在单项式矩阵上满列秩；对每个 p 检验12组行子集（首、末与固定种子10组）；全部 h 的模型参数和坏边计数独立核验。渐近反例由第四节证明，不以有限抽样作为全称证明。能量用整数 Counter 卷积，未用浮点相等；对小规模实际立方非零差支持单独统计总能量、3ℓ²−3ℓ、剩余项。较大 p 的全差支持能量计算成本为O(N⁴)，本轮未对 N\>46 的模曲线障碍族计算该额外量，只计算精确 h=1 权重能量；该限制在输出字段中可见。没有伪造未计算结果。  
Gate 3：真实 A 与序号差 h 从未放宽为任意独立端点集；每条曲线分组保留原始边及同一整数参数；坏边用确切数目与真实立方差除数界处理。反例为合法 h=1，非抽象 Sidon 模型。未使用冻结块。没有把低能量等同于凸性、少量曲线或低弦长多样性。  
五问：引理及反例均有完整自包含证明，常数依赖固定 D,C,ε，适用高度与密度明确；已对照 DEAD\_ENDS 与 Window C Round2 不重复其已有固定弦长分层和连续单调段反例，但尚未逐条核对最新版 THEOREMS.json、DEPENDENCIES.json，不能登记 verified；正向预算可消费到 RankGap，负向反例严格排除特定全局闭合机制。未证明一般 L，未宣称一般八阶矩新幂次。DSJC 未选，本轮不作数学证伪或关闭。  
建议提交审计节点（均初始 candidate）：  
WinA\_R3\_PolynomialChordEnergy：固定 D,C 共同整数多项式参数子序列能量≪M^εs²；  
WinA\_R3\_NoncontiguousCurveBudget：E(w\_h)≪M^ε(B\_h+r\_h^{3/4})⁴；  
WinA\_R3\_QuasipolynomialRankGap：排序准周期多项式加稀疏污染模型的统一 h 条件性/结构化输入结果；  
WinA\_R3\_ModularGraphCoverBarrier：真实 A\_p 上任意非零总次数≤d 曲线至多包含 d(d+1) 个选定的 h=1 边；普适少量有界次数曲线覆盖（连加权版本）不成立。建议将这条具体失败机制登记到 DEAD\_ENDS，不能登记 RankGap 本身为已证伪。  
本轮原始任务只部分完成：新引理和严格障碍均已闭合；没有无条件证明 𝓛\<N^{8/3}。不能用本报告替代开放目标证明。

来源（本轮真实云盘读取）：  
DISPATCH\_HUB https\://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit  
BOOTSTRAP\_L0.md https\://docs.google.com/document/d/1siWA7\_99MHdIR7QOhVlJIyRFcU98BqSZsO79suJjwDA/edit  
DEAD\_ENDS.md https\://docs.google.com/document/d/1-K\_p4tEUjA4fCaOHI-TRPEUTTx0w7JMm39gcB\_qqj9g/edit  
SESSION\_SYNC\_20261201.md https\://docs.google.com/document/d/1j7OZQMR4gdXF2bWi1lI1ulxN7eb3movnEwe2ReDQjEQ/edit  
OUT\_WINDOW\_C（Round 2） https\://docs.google.com/document/d/1977OHPycqP2XWdkHJZJWjetSbXqDTqaT24Z-mOcCjgU/edit

6\. 本轮完整实际执行代码（Python标准库）  
\--- /tmp/rank3.py \---  
from collections import Counter  
from fractions import Fraction as Q  
from math import isqrt  
from random import Random

def energy(w):  
    c=Counter()  
    for x,a in w.items():  
        for y,b in w.items(): c\[x+y\]+=a\*b  
    return sum(t\*t for t in c.values())

def rank\_energy(A,h):  
    V=\[x\*\*3 for x in A\]  
    w=Counter(V\[i+h\]-V\[i\] for i in range(len(V)-h))  
    return energy(w),len(w),max(w.values())

def support\_energy(A):  
    V=\[x\*\*3 for x in A\]; D={x-y for x in V for y in V if x\!=y}; l=len(D)  
    e=energy(dict.fromkeys(D,1)); tr=3\*l\*l-3\*l  
    assert e\>=tr  
    return e,tr,e-tr

def rankmod(rows,p):  
    A=\[\[x%p for x in row\] for row in rows\]; r=0  
    for j in range(len(A\[0\])):  
        k=next((k for k in range(r,len(A)) if A\[k\]\[j\]),None)  
        if k is None:continue  
        A\[r\],A\[k\]=A\[k\],A\[r\]; u=pow(A\[r\]\[j\],-1,p); A\[r\]=\[u\*x%p for x in A\[r\]\]  
        for k in range(r+1,len(A)):  
            if A\[k\]\[j\]:  
                u=A\[k\]\[j\]; A\[k\]=\[(x-u\*y)%p for x,y in zip(A\[k\],A\[r\])\]  
        r+=1  
        if r==len(A):break  
    return r

def adversary(p,d):  
    pairs=\[((2\*p+1)\*i+1,(2\*p+1)\*i+2+pow(i,d+1,p)) for i in range(p)\]  
    A=\[x for xy in pairs for x in xy\]; N=2\*p  
    assert A==sorted(set(A)) and 1\<=A\[0\] and A\[-1\]\<=N\*N  
    assert all((y-x-1)%p==pow(x-1,d+1,p) for x,y in pairs)  
    mons=\[(j,k) for j in range(d+1) for k in range(d+1-j)\]  
    assert len({j+(d+1)\*k for j,k in mons})==len(mons)  
    \# Every primitive coefficient vector has nonzero reduction; substitution is injective.  
    rows=\[\[pow(x,j,p)\*pow(y,k,p)%p for j,k in mons\] for x,y in pairs\]  
    r=d\*(d+1)+1; assert p\>=r  
    rng=Random(103+p+d)  
    for ix in \[list(range(r)),list(range(p-r,p))\]+\[rng.sample(range(p),r) for \_ in range(10)\]:  
        assert rankmod(\[rows\[i\] for i in ix\],p)==len(mons)  
    e,l,m=rank\_energy(A,1); print('curve\_barrier',p,d,'N',N,'maxA',A\[-1\],'monomials',len(mons),'min\_cover',(p+d\*(d+1)-1)//(d\*(d+1)),'E\_h1',e,'support',l,'maxmult',m,flush=True)  
    if N\<=46: print('D energy/triv/res',\*support\_energy(A),flush=True)

\# Noncontiguous exact polynomial parametrization examples.  
def test\_pieces(A,groups,h,name):  
    n=len(A); V=\[x\*\*3 for x in A\]; w=Counter(V\[i+h\]-V\[i\] for i in range(n-h))  
    assert sorted(i for group in groups for i in group)==list(range(n-h))  
    es=\[\]  
    for group in groups:  
        z=Counter(V\[i+h\]-V\[i\] for i in group); es.append(energy(z))  
    print(name,'N',n,'h',h,'sizes',\[len(g) for g in groups\],'pieceE',es,'E',energy(w),'D energy/triv/res',\*support\_energy(A),flush=True)

if \_\_name\_\_=='\_\_main\_\_':  
    xi=Q(1,12); zeta=Q(1,36)  
    good=2+2\*(Q(1,3)-xi); bad=3\*(Q(8,9)-zeta); ell=max(good,bad); eta=Q(8,3)-ell  
    print('ledger',good,bad,'L',ell,'eta',eta,'E4',max(4+3\*ell/4,Q(9,2)+ell/2,Q(17,3)),flush=True)  
    for n in (16,24,32):  
        A=\[n\*n//2\]  
        for i in range(n-1): A.append(A\[-1\]+(1 if i%2==0 else n//2))  
        assert A\[-1\]\<=n\*n  
        test\_pieces(A,\[list(range(0,n-1,2)),list(range(1,n-1,2))\],1,'alternating')  
        A=\[i\*(i+1)//2 for i in range(1,n+1)\]  
        test\_pieces(A,\[list(range(n-1))\],1,'triangular')  
        test\_pieces(A,\[list(range(n-n//2))\],n//2,'triangular')  
    for p,d in \[(23,2),(43,4),(97,6),(211,6),(509,6),(1009,6)\]:adversary(p,d)

\--- /tmp/rank3\_model.py \---  
from rank3 import energy,rank\_energy  
from collections import Counter  
\# Residue-class polynomial model with controlled sparse corruption.  
for n in (24,48,96):  
    k=3; A=\[n+i\*n//2+i\*i+(i%k)\*2 for i in range(n)\]  
    assert A==sorted(set(A)) and max(A)\<=2\*n\*n  
    bad={n//3,2\*n//3}; B=\[a+(i in bad) for i,a in enumerate(A)\]  
    assert B==sorted(set(B))  
    for h in range(1,n):  
        good=\[\[\] for \_ in range(k)\]; rem=\[\]  
        for i in range(n-h):  
            if i in bad or i+h in bad:rem.append(i)  
            else:good\[i%k\].append(i)  
        assert len(rem)\<=2\*len(bad)  
        for r,idx in enumerate(good):  
            for i in idx:  
                \# n even: X(i)=n+(n//2)i+i^2+2r; Y(i)=X(i+h) with residue shifted.  
                assert B\[i\]==n+(n//2)\*i+i\*i+2\*r  
                j=i+h  
                assert B\[j\]==n+(n//2)\*j+j\*j+2\*((r+h)%k)  
        ws=\[Counter(B\[i+h\]\*\*3-B\[i\]\*\*3 for i in idx) for idx in good+\[rem\]\]  
        w=Counter();\[w.update(z) for z in ws\]  
        assert energy(w)==rank\_energy(B,h)\[0\]  
    L=max(rank\_energy(B,h)\[0\] for h in range(1,n))  
    print('corrupted\_polynomial\_model',n,'period',k,'bad\_indices',len(bad),'all\_h\_verified',n-1,'L',L)

7\. 真实 stdout（两次执行均退出码0，首次执行与复跑输出一致）  
执行 python /tmp/rank3.py \> /tmp/rank3\_stdout.txt 后 cat 原样：  
ledger 5/2 31/12 L 31/12 eta 1/12 E4 95/16  
alternating N 16 h 1 sizes \[8, 7\] pieceE \[120, 91\] E 435 D energy/triv/res 434736 172080 262656  
triangular N 16 h 1 sizes \[15\] pieceE \[435\] E 435 D energy/triv/res 448848 172080 276768  
triangular N 16 h 8 sizes \[8\] pieceE \[120\] E 120 D energy/triv/res 448848 172080 276768  
alternating N 24 h 1 sizes \[12, 11\] pieceE \[276, 231\] E 1035 D energy/triv/res 2452392 912456 1539936  
triangular N 24 h 1 sizes \[23\] pieceE \[1035\] E 1035 D energy/triv/res 2476872 912456 1564416  
triangular N 24 h 12 sizes \[12\] pieceE \[276\] E 276 D energy/triv/res 2476872 912456 1564416  
alternating N 32 h 1 sizes \[16, 15\] pieceE \[496, 435\] E 1891 D energy/triv/res 8167776 2949216 5218560  
triangular N 32 h 1 sizes \[31\] pieceE \[1891\] E 1891 D energy/triv/res 8200320 2949216 5251104  
triangular N 32 h 16 sizes \[16\] pieceE \[496\] E 496 D energy/triv/res 8200320 2949216 5251104  
curve\_barrier 23 2 N 46 maxA 1058 monomials 6 min\_cover 4 E\_h1 4005 support 45 maxmult 1  
D energy/triv/res 36441306 12848490 23592816  
curve\_barrier 43 4 N 86 maxA 3698 monomials 15 min\_cover 3 E\_h1 14365 support 85 maxmult 1  
curve\_barrier 97 6 N 194 maxA 18818 monomials 28 min\_cover 3 E\_h1 74305 support 193 maxmult 1  
curve\_barrier 211 6 N 422 maxA 89042 monomials 28 min\_cover 6 E\_h1 354061 support 421 maxmult 1  
curve\_barrier 509 6 N 1018 maxA 518162 monomials 28 min\_cover 13 E\_h1 2067561 support 1017 maxmult 1  
curve\_barrier 1009 6 N 2018 maxA 2036162 monomials 28 min\_cover 25 E\_h1 8134561 support 2017 maxmult 1  
\--- END STDOUT 1 \---  
执行 python /tmp/rank3\_model.py 原样：  
corrupted\_polynomial\_model 24 period 3 bad\_indices 2 all\_h\_verified 23 L 1035  
corrupted\_polynomial\_model 48 period 3 bad\_indices 2 all\_h\_verified 47 L 4371  
corrupted\_polynomial\_model 96 period 3 bad\_indices 2 all\_h\_verified 95 L 17955  
\--- END STDOUT 2 \---

Round 3 结论：不连续多项式参数覆盖方案具有严格正向消费，但普适少量有界次数代数曲线覆盖被显式真实整数模图族排除。该失败机制不再重复。一般 RankGap 仍开放，DSJC 未研究，原八阶矩尚无无条件幂次突破。提交中央独立审计。End of Window A Round 3\.

\# Gen3-R1 — Window A / Route A3 (Proof Mode)  
Snapshot: CMR-GEN3-R1-20261201-v2 \| revision 2 \| 2026-12-01  
Decision: LOCAL PROOF ONLY; global continuation signal NOT achieved. Round budget: 1/2 without global gain.

\#\# 0\. Snapshot lock and route  
MANIFEST\_v2.json explicitly matches snapshot\_id. Materialized the authoritative CubicMomentResearch\_Gen3\_20261201\_v3.zip; all 10 manifest SHA-256 entries matched, archive THEOREMS.json contains 38 entries and DEPENDENCIES.json contains 19 nodes / 15 edges (archive-internal names, not obsolete Drive-root files). Read BOOTSTRAP\_L0, DEAD\_ENDS, Round 3 Window C §4 (immutable archive), Gen3 theorem registry. No frozen-block history used, no Blind B content used (blind file hash only). The route selected is A3 exclusively: original whole-set cubic exponential sum and its nonzero prime-frequency eighth moment. No estimate on DSJC, W\_s, W\_square or R\_{high,light} is used. No inference between those objects. W\_square remains Window C's exclusive task. Sources: MANIFEST\_v2.json; DISPATCH\_HUB §1; BOOTSTRAP\_L0 §1–3; archive Rounds/GEN2\_R3\_WINC\_RAW\_20261201.md §4.3.

\#\# 1\. New operator-specific theorem: translated thin rational-arc high-spectrum strip  
id: WinA\_G3R1\_TranslatedRationalArcStrip  
mechanism\_id: A3\_RationalArcDivisorLocalization  
claim\_type: unconditional  
evidence\_status: full\_proof\_available (self-audited; independent audit and Lean not performed)  
scale\_regime: Full\_critical\_sparsity, local frequency strip only  
local\_exponent\_gain: 1/20 (explicit parameters below)  
target\_exponent\_gain: 0  
dependencies: elementary divisor estimate, prime number theorem in fixed progression 2 mod 3, smooth Fourier reproduction (proved below); no DSJC bridge.

Let P∈Z\[X\] be a fixed cubic, A⊂\[1,M\]∩Z, \|A\|=N, M≍N². Write e(t)=exp(2πit), T(θ)=Σ\_{x∈A}e(θP(x)), T\_{P,p}(a)=T(a/p). Put R=N³, L={p prime: R≤p≤2R, p≡2 mod 3}, K=\|L\|≍R/log R. Define μ(F)=K^{-1}Σ\_{p∈L}p^{-1}Σ\_{1≤a\<p} F(a/p), the positive nonzero-frequency sampling functional. For integers 1≤Q\<R, 1≤U≤R and any single shift c∈R/Z, define the union  
B(c;Q,U) \= ⋃\_{1≤q≤Q} ⋃\_{0≤b\<q} {θ: \|\|θ-c-b/q\|\|≤U/(Rq)}.  
All residues b are allowed, not only reduced fractions. The shift c is fixed across the prime pool; it may depend on A and N. Norm denotes circle distance. Then  
(1) μ(1\_B \|T\|⁴) ≪\_{P,ε} M^ε (U/R)(Q N²+N⁴).  
(2) μ(1\_B 1\_{\|T\|\>N^{3/4}} \|T\|⁸) ≪\_{P,ε} M^ε U(Q N³+N⁵).  
Indeed (2) also holds without the high-spectrum restriction.  
At U=⌊N^{1/2}⌋, Q=⌊N^{49/20}⌋, the RHS of (2) is ≪ M^ε(N^{119/20}+N^{11/2}) \= M^ε N^{6-1/20}, uniformly over c. This is an actual strip of the same nonnegative eighth-moment sampling operator, not a surrogate norm. In particular c=0 includes every a/p with an approximation 1≤q≤Q, integer b and \|aq-bp\|≤U (with b chosen modulo q). For a finite union of J translated copies the same bound is multiplied by J.

\#\#\# Proof of (1): localized sampling \+ arithmetic orthogonality  
Step 1\. Write F(θ)=T(θ)². Its integer frequencies satisfy \|n\|≤D for a suitably large integer D≍\_P R², since M≍N². Choose a fixed smooth function η supported on \[-2,2\] and equal to 1 on \[-1,1\]. Define K\_D(t)=Σ\_{n∈Z}η(n/D)e(nt). Fourier orthogonality gives F=F\*K\_D. Summation by parts k times in the finite Fourier series gives \|K\_D(t)\|≪\_k D(1+D\|\|t\|\|)^{-k}: the k-th finite differences have ℓ¹ norm O\_k(D^{1-k}), and the trivial ℓ¹ bound is O(D). Thus ∫\|K\_D\|≪1. Weighted Cauchy–Schwarz yields \|F(θ)\|²≪∫\|F(t)\|² \|K\_D(θ-t)\|dt.  
Step 2\. The set Ω={a/p: p∈L,1≤a\<p} consists of distinct reduced fractions with circle spacing at least 1/(4R²); this also holds across the wrap at 0\. For an interval I={θ:\|\|θ-v\|\|≤ℓ} with ℓ≥1/R², summing the preceding reproducing-kernel inequality over Ω∩I yields  
Σ\_{θ∈Ω∩I}\|F(θ)\|² ≪ D∫\|F(t)\|² Φ\_ℓ(t-v)dt,  
where Φ\_ℓ(u)=Σ\_{j∈Z}(1+\|u+j\|/ℓ)^{-2}.  
To justify the kernel domination, spacing and D≍R² imply each shell of thickness 1/D around t contains O\_P(1) points; the sum of D(1+D\|\|θ-t\|\|)^{-4} is O(D(1+D dist(t,I))^{-3}). If \|\|t-v\|\|≤2ℓ, Φ\_ℓ(t-v)≥1/9; otherwise dist(t,I)≥\|\|t-v\|\|/2 and Dℓ≳1, so this expression is O(D(1+\|\|t-v\|\|/ℓ)^{-2})≤O(DΦ\_ℓ(t-v)). For ℓ≥1/2 the same bound is immediate. This proves the localized sampling inequality with no unproved local large-sieve input.  
Step 3\. Apply Step 2 to all arcs in B with ℓ\_q=U/(Rq)≥1/R², sum (overlaps only overcount positive values), and normalize by 1/(KR). The Fourier coefficients of Φ\_ℓ satisfy \|hat Φ\_ℓ(d)\|≤∫Φ\_ℓ=2ℓ. The expansion  
\|F(t)\|²=\|T(t)\|⁴=Σ\_d C(d)e(dt),  
C(d)=\#{(x1,x2,x3,x4)∈A⁴:P(x1)+P(x2)-P(x3)-P(x4)=d}  
has C(d)≥0, Σ\_d C(d)=N⁴, \|d\|≪\_P M³. Sum over b modulo q: Σ\_b e(db/q)=q·1\_{q\|d}. The translation contributes only e(dc). Consequently  
Σ\_{b mod q}∫\|F(t)\|² Φ\_{ℓ\_q}(t-c-b/q)dt  
≤ 2qℓ\_q \[C(0)+Σ\_{d≠0,q\|d} C(d)\].  
This is an inequality for a direct positive fourth moment; the use of absolute values of coefficients does not involve the archived signed DSJC Gauss budget. Crucially qℓ\_q=U/R is independent of q, and every nonzero d has O\_{P,ε}(M^ε) positive divisors. Summing in q gives ≤ (2U/R)(Q C(0)+O(M^ε N⁴)). D/(KR)≪\_P log R, absorbed into M^ε.  
Step 4\. C(0)≪\_{P,ε} M^ε N²: write r(d)=\#{(x,y)∈A²:P(x)-P(y)=d}. For d≠0, h=x-y divides d; each nonzero fixed h gives a quadratic P(y+h)-P(y)=d with nonzero leading coefficient 3a\_3h, hence at most two integer y. Thus r(d)≤4τ(\|d\|). For d=0, each y admits at most three x, so r(0)≤3N. Therefore C(0)=Σ\_d r(d)²≤9N²+O(M^ε N²). This completes (1), valid even when P is not injective on A. Finally \|T\|≤N implies (2), with the precise N⁴ factor. QED.

\#\# 2\. Exact global transfer and the unresolved tail  
Let E\_{4,P}(A)=∫\|T\|⁸. Orthogonality mod p counts ordered eight-tuples whose signed P-sum Δ is divisible by p. Every nonzero Δ has \|Δ\|≪\_P M³≍N⁶ and at most O\_P(1) prime divisors in \[R,2R\]. Thus  
μ(\|T\|⁸)=E\_{4,P}(A)+O\_P(N⁸/K+N⁸/R)=E\_{4,P}(A)+O\_P(N⁵ log N).  
The term N⁸/R removes a=0; no positivity of that signed difference is assumed. Similarly μ(\|T\|⁴)≪ M^ε N² using C(0) and N⁴/K. For any 0\<δ≤1, μ(1\_{\|T\|≤N^{1-δ/4}}\|T\|⁸)≪ M^ε N^{6-δ}. In particular the original N^{3/4} cutoff gives N⁵. Taking δ=1/20 yields threshold V=N^{79/80}. Combining these exact transfers with (2), for any c,  
(3) E\_{4,P}(A) ≪ M^ε N^{119/20}+ μ(1\_{θ∉B(c;Q,U)}1\_{\|T\|\>N^{79/80}}\|T\|⁸).  
This is a reduction, not a bound for the final term. It isolates genuinely near-maximal high spectrum outside all selected thin rational arcs. It is legitimate to replace one shift by J≤N^{1/25} shifts, with error ≪M^ε N^{599/100}=N^{6-1/100} M^ε (including the low and sampling errors). Hence a precise conditional sufficiency statement:  
If the near-maximal high spectrum, apart from eighth-moment mass ≪M^ε N^{599/100}, is covered by at most N^{1/25} translates of B(0;⌊N^{49/20}⌋,⌊N^{1/2}⌋), then the requested first global signal δ≥1/100 follows. No such covering is proved. This condition is not asserted equivalent to the target. claim\_type: conditional; evidence\_status: full\_proof\_available for implication only.

\#\# 3\. Why this does not yet finish A3 (quantified operator barrier)  
At c=0 and Q\<R, the exact determinant condition \|aq-bp\|≤U, a≠0, gives at most 2U residues a per q and p (q invertible, nonzero h=aq-bp in \[-U,U\]). The larger circle-arc condition in B permits \|aq-bp\|≤(p/R)U≤2U, hence at most 4UQ residues per p. Thus thin arc coverage has proportion O(UQ/R); with our exponents it is O(N^{-1/20}). For arbitrary fixed shifts the same estimate with O((U+1)Q) holds by counting integer h within distance p q ℓ\_q≤2U of pq c, for each q. Consequently even J≤N^{1/25} shifts can only cover O(N^{-1/100}) of the full residue space. This says nothing about the concentration of the actual high spectrum. Dirichlet with denominator limit Q supplies width 1/(qQ), corresponding to U=R/Q; UQ/R=1, making the diagonal contribution N^6. Covering the torus by shifts and dividing by their density also restores this diagonal cost. No use of a small fixed prime pool, no claim of a single-prime eighth-moment saving, and no extrapolation from Sidon alone. The remaining precise obstacle is a power saving for the eighth-moment mass of high frequencies outside such arcs, or an unconditional inverse mechanism concentrating the actual near-maximal spectrum into ≤N^{1/25} translates. No proof of either is obtained. Do not rename the strip or reset the round budget.

\#\# 4\. Exact exponent ledger (A3 operator, not DSJC)  
All exponent statements suppress M^ε, with M≍N² and ε arbitrary. Set U=N^u, Q=N^β, V=N^v.  
prime pool K=N^{3-o(1)}, normalized sampling factor D/(KR)=N^{o(1)}.  
C(0): N²; sum\_{d≠0}C(d)≤N⁴; divisor multiplicity N^{o(1)}.  
localized fourth moment diagonal: u+β−1; nonzero d: u+1.  
localized eighth moment (multiply by N⁴): max(3+u+β,5+u).  
low spectrum ≤V: 2+4v.  
prime alias/zero-mode error: 5+o(1).  
u=1/2, β=49/20: diagonal 119/20=5.95, nonzero 11/2=5.5.  
v=79/80: 2+4v=119/20.  
J≤N^{1/25}: 119/20+1/25=599/100=5.99.  
Uncovered high tail: only general exponent 6 (from \|T\|≤N and μ(\|T\|⁴)≪N²). Net global gain: 0, not 0.05 or 0.01. Dirichlet full coverage forces u+β≥3, diagonal exponent≥6.

\#\# 5\. Gates and five-question audit  
Gate 1 (exponent): local strip PASS with 1/20 margin; global A3 target FAIL/OPEN (uncovered tail 6). Conditional covering criterion has exactly 1/100 margin.  
Gate 2 (hypotheses/real endpoints): PASS for the local theorem: arbitrary true A⊂\[1,M\], any fixed integer cubic; no generic Sidon substitute, no equidistribution assumption on A, no restriction to X³. Constants depend on P, critical comparability constants, ε.  
Gate 3 (transfer/no loss): PASS for (1)–(3), using explicitly normalized full prime pool and proved Fourier sampling; no claimed global transfer from the strip alone. Cross-pool shift must be common, not arbitrary c\_p. No frozen-block or DSJC use. Independent review pending.  
Five-question self-check: (i) exact target? Depth0\_h2 original E4, first δ≥0.01, not frozen blocks; (ii) exact counted object? μ of \|T\|⁸ restricted to stated arcs; (iii) all hypotheses checked? cubic divisor identity, integer bandwidth, Farey separation, full fixed-progression prime pool; (iv) no circularity/exponent loss? all inequalities and normalization shown, no assumed E4 improvement; (v) failure/novelty status? local theorem, no global gain, no claim of literature priority; conditional inverse step explicitly unproved. The allowlisted compact bootstrap invokes Gates 1–3 but does not spell out a separate verbatim five-question template; this is an explicit self-check, not a claimed reproduction of an inaccessible legacy template.

\#\# 6\. Finite sanity test (not evidence of asymptotic saving)  
Used exact integer four-sum convolution to obtain E4, FFT to evaluate modular moments on all primes p∈\[N³,2N³\], p≡2 mod3. A=N\[1,N\], P=X³ (AP) and seeded Random(N).sample(range(1,N²+1),N), P=2X³−3X²+X+7 (random). Q=⌊N^{49/20}⌋, U=⌊sqrt N⌋. For c=0 tested exact determinant SUBSET \|aq-bp\|≤U (not the slightly wider B), via modular inverses q^{-1}h. Checked \#marked≤2UQ and exact-rounded modular eighth average≥E4. Threshold N^{3/4}; all moment columns exclude a=0 except modular\_total.  
N \| case \| K \| Q \| U \| E4 exact \| modular\_total \| coverage \| high\_det\_strip \| high\_det\_complement  
8 \| AP \| 38 \| 163 \| 2 \| 70728 \| 80247.47 \| 0.6569 \| 27921.71 \| 12724.22  
8 \| random \| 38 \| 163 \| 2 \| 66424 \| 89802.42 \| 0.6569 \| 32794.88 \| 18411.98  
12 \| AP \| 108 \| 440 \| 3 \| 535132 \| 597052.48 \| 0.7562 \| 219846.87 \| 72758.60  
12 \| random \| 108 \| 440 \| 3 \| 385236 \| 553723.87 \| 0.7562 \| 186070.38 \| 58625.73  
16 \| AP \| 236 \| 891 \| 4 \| 1971440 \| 2232553.81 \| 0.7837 \| 721452.93 \| 194078.18  
16 \| random \| 236 \| 891 \| 4 \| 1298416 \| 2033011.42 \| 0.7837 \| 560644.91 \| 152032.09  
High strip+complement numerical balance error \< 6e-10 in all six cases. FFT not used in proof. Tiny N and determinant-subset choice prevent any empirical inference of exponent saving or global coverage.

Disposition: submit WinA\_G3R1\_TranslatedRationalArcStrip as an unconditional local theorem for independent review. Do NOT record target\_exponent\_gain\>0; no closure of A3. One further round maximum without verified global progress under dispatch. Do not mix with nonnegative DSJC or signed R\_{high,light}.  
\--- END Gen3-R1 WINDOW A \---

\# Gen3-R2 — Window A / A3 final round (Proof Mode)  
Snapshot CMR-GEN3-R2-20261201 \| revision 3 \| 2026-12-01  
mechanism\_id: A3\_RationalArcDivisorLocalization (unchanged)  
Disposition: NO GLOBAL GAIN; 2/2 exhausted. Recommend PAUSE A3 per DISPATCH\_HUB. Strict counterexample to the stronger pointwise covering assertion, NOT to the original weighted N^5.99 concentration assertion. No new local strip or parameter optimization.

\#\# 0\. Snapshot lock and scope  
Actually materialized MANIFEST\_Gen3\_R2.json, CubicMomentResearch\_Gen3\_R2\_20261201.zip, THEOREMS\_Gen3\_R2.json and DEPENDENCIES\_Gen3\_R2.json. Verified snapshot\_id and revision; SHA-256 matched 10/10 manifest entries inside authoritative ZIP, including the archive-internal BOOTSTRAP\_L0, FRONTIER, DEAD\_ENDS, THEOREMS and DEPENDENCIES (not legacy Drive-root files). External theorem and dependency JSON were byte-identical to archive copies; counts 44 theorems, 25 nodes, 20 edges. Read compact bootstrap, frontier, dead-end register, Round 2 dispatch, Round 1 audit and the Gen3-R1 text of OUT\_WINDOW\_A. No frozen-block proof history used. Manifest hashes of other files were checked without interpreting their contents. Prior registry contents not used as new assumptions. No core database changes. No DSJC or signed R\_high,light inference.  
Fixed exactly R=N³, Q=floor(N^(49/20)), U=floor(N^(1/2)), J\_max=floor(N^(1/25)), V=N^(79/80). The common shifts may be arbitrary real numbers modulo 1, and may depend on A,N. Define L={p prime: R≤p≤2R, p≡2 mod 3}, K=\|L\|; μ(F)=K^{-1}Σ\_{p∈L}p^{-1}Σ\_{1≤a\<p}F(a/p). T(θ)=Σ\_{x∈A}e(θP(x)). B(c) is the unchanged R1 union over 1≤q≤Q, 0≤b\<q of \|\|θ-c-b/q\|\|≤U/(Rq). Write C=⋃\_{j≤J} B(c\_j), H={θ:\|T(θ)\|\>V}, and Tail(C)=μ(1\_{H\\C}\|T\|⁸).  
Target: Tail(C)≪\_{P,ε} M^ε N^(599/100), for some allowed common-shift cover, or genuine unconditional global saving. Neither is proved here. The precise weighted target is not refuted.

\#\# 1\. Logical audit: the weighted covering criterion is equivalent to the global milestone, given the R1 estimate  
id: WinA\_G3R2\_WeightedConcentrationEquivalence  
claim\_type: conditional (conditional only on validity of the previous R1 strip theorem, which is pending independent line-by-line audit)  
evidence\_status: full\_proof\_available for implication/equivalence  
local\_exponent\_gain=0; target\_exponent\_gain=0.  
By R1, uniformly in every allowed cover C,  
μ(1\_C \|T\|⁸) ≪ M^ε J U(QN³+N⁵) ≪ M^ε N^(599/100).  
The full fourth moment μ(\|T\|⁴)≪M^ε N² follows directly from integer cubic difference multiplicity r(d)≤4τ(\|d\|) for d≠0, r(0)≤3N, and at most O\_P(1) primes of L dividing each nonzero four-term signed P-sum of size O\_P(M³). Thus μ(1\_{H^c}\|T\|⁸)≤V⁴ μ(\|T\|⁴)≪M^ε N^(119/20).  
Also μ(\|T\|⁸)=E4+O\_P(N⁵ log N): each nonzero eight-term signed sum is O\_P(M³) and divisible by O\_P(1) primes of L; the a=0 subtraction is O(N⁸/R). These are the exact full-pool transfer bounds, not single-prime estimates.  
Consequently for every C, uniformly,  
0≤ μ(\|T\|⁸)−Tail(C) ≪ M^ε N^(599/100),  
and \|E4−Tail(C)\|≪ M^ε N^(599/100).  
In particular the infimum over admissible covers differs from E4 by at most the same order. For every fixed P and critical M≍N², the following uniform asymptotic assertions (∀ε\>0) are equivalent, assuming R1:  
(a) E4≪M^ε N^5.99;  
(b) for each A there exists an admissible cover with Tail(C)≪M^ε N^5.99;  
(c) every admissible cover has Tail(C)≪M^ε N^5.99, including an empty cover.  
(a)⇒(c) uses positivity and prime alias error alone; (c)⇒(b) trivial; (b)⇒(a) uses the R1 strip bound. No ability to choose shifts can, by itself, save a larger order of magnitude than the target budget. In particular a strict counterexample to (b) is necessarily a counterexample to (a); conversely a counterexample to (a) defeats every allowed cover. This is not a proof or refutation of either assertion. It explains why exhibiting high points outside arcs is insufficient. The same equivalence with N^(6−δ) holds for fixed 0\<δ≤0.01. No parameter altered.

\#\# 2\. Strict asymptotic obstruction to pointwise thin-arc concentration  
id: WinA\_G3R2\_DilatedCubicPeakCoverBarrier  
mechanism\_id: A3\_RationalArcDivisorLocalization  
claim\_type: counterexample (ONLY to universal pointwise high-spectrum coverage)  
evidence\_status: full\_proof\_available; exact\_integer\_sanity\_check; independent audit pending.  
scale\_regime: true critical sparsity N prime, M=N², fixed P=X³.  
local\_exponent\_gain=0; target\_exponent\_gain=0.  
The stronger statement refuted is: for every A of critical sparsity, there exist J≤J\_max common shifts such that every nonzero prime-frequency point with \|T\|\>V belongs to C. More quantitatively, there is an explicit selected subset of the high spectrum on which any admissible cover misses 1−o(1) of the points. This is not a counterexample to weighted concentration, nor a claim about the unweighted proportion of the entire high spectrum.

Construction: let N run through primes ≥5, A\_N={Ni:1≤i≤N}, M=N², P(X)=X³. For every p∈L let a\_p be the unique inverse of R=N³ modulo p, chosen 1≤a\_p\<p. Since p\>R (R composite), write a\_p R−k\_p p=1 with 0≤k\_p\<R. Then k\_p p≡−1 mod R, so k\_p≡−p^{-1} mod R. The k\_p are distinct as p runs over \[R,2R\]: equality would imply p≡p' mod R, impossible for distinct primes in the open interval (R,2R). Set θ\_p=a\_p/p. Exactly θ\_p=k\_p/R+1/(pR).  
For true cubic endpoints,  
T(θ\_p)=Σ\_{i=1}^N e(a\_p R i³/p)=Σ\_{i=1}^N e(i³/p).  
These are genuine prime-frequency values, not an abstract surrogate spectrum. We show a uniform lower bound \|T(θ\_p)\|≥N/50 for all sufficiently large N and all p∈L.

For i≤floor(N/2), 0≤i³/p≤1/8, so cos(2πi³/p)≥sqrt(2)/2\>7/10. All negative cosine terms satisfy p/4\<i³\<3p/4 (since i³≤R\<p). Put λ=p/R∈(1,2). The negative interval in i/N has length  
f(λ)=min(1,(3λ/4)^(1/3))−(λ/4)^(1/3).  
For λ≤4/3, this is increasing, and for λ≥4/3 it is decreasing. Its maximum is 1−3^(-1/3)\<31/100 (because (69/100)^3\<1/3). Hence the number of negative terms is at most (31/100)N+1. Every other term is nonnegative; each negative term ≥−1. Therefore  
Re T(θ\_p) ≥ (7/10)floor(N/2)−(31/100)N−1 ≥ N/25−17/10 ≥ N/50 for N≥100.  
Since V=N^(79/80), N/50\>V for all N\>50^80. Thus the selected set S\_N={θ\_p:p∈L}⊂H in the asymptotic regime. No finite numerical high-threshold assertion is used.

Uniform covering bound: if θ\_p∈B(c), for some q≤Q,  
\|\|q(θ\_p−c)\|\|≤U/R.  
Using θ\_p−k\_p/R=1/(pR) and q\<p gives the necessary condition  
\|\|q(k\_p/R−c)\|\|≤(U+1)/R.  
For fixed q,c, consider all k modulo R. Let g=gcd(q,R). The map k↦qk mod R has image the multiples of g modulo R and fibers of exactly g elements. The circle condition on qk mod R cuts an interval of length 2(U+1) in the circle of circumference R, so there are at most 2(U+1)/g+2 image points (valid also when wrapping at 0). Consequently at most 2(U+1)+2g choices of k can satisfy it, uniformly in the real shift c. Since N is prime and Q\<R,  
Σ\_{q≤Q} gcd(q,N³) ≤ Q+N floor(Q/N)+N² floor(Q/N²) ≤3Q.  
This follows by bounding gcd(q,N³) by 1+N·1\_{N\|q}+N²·1\_{N²\|q}. Injectivity of p↦k\_p and union bound give  
\|S\_N∩B(c)\| ≤ 2(U+1)Q+6Q,  
\|S\_N∩C\| ≤ J\[2(U+1)Q+6Q\] ≪ J U Q ≪ N^(299/100).  
The prime number theorem in progression 2 mod 3 gives \|S\_N\|=K≍N³/log N. Thus the fraction of S\_N covered by any allowable C is O(N^(-1/100)log N)=o(1), uniformly in all shifts. In particular all-point coverage is false for actual integer cubic data. This simultaneously handles all common shifts, not a fixed finite list or prescribed shifts. No contradiction is claimed for per-prime shifts, which the dispatch forbids.

\#\# 3\. Exact weighted consumption: why the counterexample does NOT refute the actual target  
Each selected point carries μ weight 1/(Kp). For sufficiently large N at least K/2 of them remain uncovered and all are in H. Their contribution is at least  
(K/2)/(2RK)·(N/50)^8 \= N⁵/(4·50⁸).  
Their total contribution is at most K·N⁸/(KR)=N⁵. In fact the selected uncovered mass is Θ(N⁵) for every admissible C, uniformly. The frozen threshold is N^5.99; this construction falls short by exponent 99/100. One cannot multiply by a fictitious additional factor of N from independent prime choices: μ normalizes by K and every point above corresponds to a specific single prime.  
Moreover T\_{A\_N}(θ)=Σ\_{i≤N}e(Rθ i³). Multiplication by integer R preserves Haar probability on the circle, so E4(A\_N)=E4(\[1,N\]) for P=X³. The already closed dense-interval regime (equivalently classical cubic Hua bound) yields E4(A\_N)≪\_ε N^(5+ε). The full prime-pool eighth moment is then ≪\_ε N^(5+ε) after the transfer error, so this family satisfies the true weighted concentration bound even with no cover at all. It is a strict counterexample only to pointwise concentration. Its mechanism is dilation generating many rational centers at denominator R above Q, not a small-prime-pool counterexample or a generic Sidon model. This distinguishes it from the R1 Dirichlet full-torus measure obstacle. It refutes a tempting stronger inverse statement about actual high-spectrum points, not the actual mass assertion, and is not counted as new local strip gain.  
No way to amplify the true uncovered mass from N^5 to beyond N^5.99 was established. The unconditional general upper bound remains M^ε N^6, via \|T\|≤N and fourth moment. We cannot exclude a different proof of the true weighted criterion. Do not label A3 mathematically refuted.

\#\# 4\. Exact integer Gate 2 reproducibility (no FFT, no approximate real threshold)  
Ran Python exact integer arithmetic on prime N=11,23,43,67. Computed Q and J by integer roots (checked Q^20≤N^49\<(Q+1)^20 and J^25≤N\<(J+1)^25); U=isqrt(N). Sieve all primes in \[R,2R\], p≡2 mod3. Verified all inverse identities aR−kp=1, distinct k, gcd-sum≤3Q, negative-term count bound 100·\#{i:p\<4i³\<3p}≤31N+100. For each rational shift separately (J=1 at these finite N), exact coverage tested using integer criterion: for c=t/s, d=(sqa−qtp) mod (sp), membership iff R·min(d,sp−d)≤Usp. Candidate grid enumeration is exhaustive: for each q, g=gcd(q,R), z satisfies \|sgz−(qtR mod sR)\|≤s(U+1); enumerate k=(q/g)^(-1)z mod (R/g) plus all g lifts. Every actual covered point must lie among these candidates; only exact membership marks it covered. Tested per-q candidate upper bound 2(U+1)+2g. No float or FFT. The small-N lower bound for Re T is deliberately not compared to the asymptotic V; these tests certify arithmetic and membership only, not high-threshold membership or arbitrary-shift theorem by finite sampling.

Actual stdout (N,R,Q,U,J,K,distinct\_k,sum\_gcd,min\_Re\_lower\_times10):  
11,1331,355,3,1,86,86,895,-5  
23,12167,2168,4,1,625,625,6260,-3  
43,79507,10046,6,1,3402,3402,28862,7  
67,300763,29777,8,1,11573,11573,85613,21  
Exact covered / exact uncovered, shifts 0, 1/7, 2/11 respectively:  
N=11: 80/6; 75/11; 75/11  
N=23: 523/102; 535/90; 536/89  
N=43: 3031/371; 3037/365; 3036/366  
N=67: 10573/1000; 10534/1039; 10542/1031  
All integer assertions passed. Exact selected prime points tested: 15686 (86+625+3402+11573); 3 separate shift tests per N. The theorem for arbitrary real shifts and J growing is the proof in §2, not extrapolation of this table. Source code reproduction core follows (all integer operations):  
    from math import gcd,isqrt  
    \# For prime N, R=N\*\*3; use floor integer roots for Q,J.  
    \# For each p in exact prime sieve:  
    a=pow(R,-1,p); k=(a\*R-1)//p  
    assert a\*R-k\*p==1 and 1\<=a\<p and 0\<=k\<R  
    neg=sum(p\<4\*i\*\*3\<3\*p for i in range(1,N+1))  
    assert 100\*neg\<=31\*N+100  
    \# For each q, shift t/s, enumerate grid candidates:  
    g=gcd(q,R); mod=R//g; inv=pow(q//g,-1,mod)  
    center=q\*t\*R%(s\*R); width=s\*(U+1)  
    lo=-((-(center-width))//(s\*g)); hi=(center+width)//(s\*g)  
    assert (hi-lo+1)\*g\<=2\*(U+1)+2\*g  
    \# For each z in range(lo,hi+1), enumerate k in  
    \# range((z\*inv)%mod,R,mod); look up actual (a,p) if present.  
    d=(s\*q\*a-q\*t\*p)%(s\*p)  
    member=(R\*min(d,s\*p-d)\<=U\*s\*p)

\#\# 5\. Operator-specific exponent ledger and Gates  
Fixed parameters: u=1/2; β=49/20; j=1/25; v=79/80.  
K=N^(3-o(1)); selected cardinality N^(3-o(1)); per-point mass weight ≍1/(KN³).  
Selected cover capacity exponent u+β+j=299/100=2.99; fraction O(N^-0.01 log N).  
Uniform selected magnitude Θ(N); selected uncovered contribution exponent 8−3=5 (after K cancellation), not 5.99 or 6\.  
R1 covered budget: 599/100; low spectrum: 119/20; alias error 5+o(1).  
True uncovered upper exponent: 6, unchanged. Strict weighted counterexample would require exceeding 599/100 by a fixed power after M^ε, not merely exhibiting omitted points. Selected obstruction's shortfall 599/100−5=99/100.  
Gate 1: pointwise cover refutation PASS (cardinality gap 1/100); weighted original target OPEN/FAIL; no global exponent gain. No additional local strip.  
Gate 2: true P=X³, exact integer A\_N⊂\[1,N²\], full prime pool, all shifts handled uniformly; exact arithmetic tests passed for their stated limited scope. Analytical cosine bound supplies asymptotic high threshold. Independent audit pending.  
Gate 3: no transfer of pointwise counterexample to weighted failure; weighted equivalence requires R1 estimate in the reverse direction, which remains a candidate pending independent full audit. No bridge to DSJC, signed R\_high,light, or Track B.  
Five-question check: exact object? original whole-set E4 and actual full-pool tail; exact target? N^5.99; hypotheses? fixed cubic, critical true integer endpoints, unchanged U/Q/J/V, common shifts; losses? full normalization and exponent shortfall shown; status? strict pointwise counterexample only, weighted target neither proved nor disproved, no priority claim.  
Record recommendation: claim\_type=counterexample for DilatedCubicPeakCoverBarrier with scope=stronger\_pointwise\_concentration\_only; claim\_type=conditional for WeightedConcentrationEquivalence (R1 premise), evidence\_status=full\_proof\_available; target\_exponent\_gain=0 for both, local\_exponent\_gain=0. No Lean work. Round budget 2/2 exhausted. Recommend pause A3\_RationalArcDivisorLocalization under dispatch, without declaring the full weighted problem false. No rename or further rounds absent new authorization/central review.  
\--- END Gen3-R2 WINDOW A \---

Gen3-R4 — Window A

Window A｜Gen3-R4 独立数学攻坚报告

Snapshot ID：CMR-GEN3-R4-20261201（revision 5）

本轮新机制：三锚点横截公共邻域法（Three-Anchor Transversal Common Neighborhood，简称 TTCN）。

本轮取得的实质性成果：  
• 建立完整八阶矩与三锚点公共邻域之间的无条件定量不等式。  
• 严格剥离行内重复、跨行共享端点、配对中心重合、配对弦长重合四类退化分支。  
• 将第一阶段目标归约为单个具有六个自由整数端点、两个固定三次差约束的局部计数命题。  
• 实际执行 Python 精确整数计算，完成 10 组构型验证，并找到具有九个互异真实整数端点的非退化实例。

最终状态：条件归约已证，全局返回接口仍为 HYPOTHESIS，尚未无条件关闭 δ=0.01 或最终 N^5 目标。

本轮只通过 Google Drive 读取了指定的 BLIND\_SEEDS\_R4.md 种子文档（实际读取 ID 为 1ixWgHfngLQosO7SAljpx6v\_LJ8UhQAouX-47ijEpSwk，原始地址：https\://docs.google.com/document/d/1ixWgHfngLQosO7SAljpx6v\_LJ8UhQAouX-47ijEpSwk/edit），未搜索或读取其他项目文件，研究阶段未修改云盘文件。由于保持盲研究隔离，无法核验该机制是否与其他窗口存在独立重复。

0\. 种子文档的必要数学纠偏

在开始独立推导前，必须指出 R4 种子中两条不能直接调用的数学接口，否则后续指数账本会建立在错误恒等式上。

0.1 Modular Energy Identity 缺失卷积结构

设  
\$\$m\_p(r)=\\\#\\{(x,y)\\in A^2:P(x)+P(y)\\equiv r\\pmod p\\}.\$\$

真正的模 p 八阶能量是  
\$\$E\_{4,P}^{(p)}(A)=\\sum\_{s\\bmod p}\\left(\\sum\_{r\\bmod p}m\_p(r)m\_p(s-r)\\right)^2.\$\$

即  
\$\$\\boxed{E\_{4,P}^{(p)}(A)=\\\|m\_p\*m\_p\\\|\_2^2.}\$\$

而不是  
\$\$\\sum\_{r\\bmod p}m\_p(r)^4.\$\$

例如，对于完全均匀的抽象纤维分布  
\$\$m\_p(r)=\\frac{N^2}{p},\$\$

两者分别为  
\$\$\\\|m\_p\*m\_p\\\|\_2^2=\\frac{N^8}{p},\$\$

以及  
\$\$\\sum\_r m\_p(r)^4=\\frac{N^8}{p^3}.\$\$

相差整整 p^2。

因此种子文档中 Q=N^{0.8} 所声称的净指数 4.8，不能由所给模能量推导获得。

实际上，任何适用于所有临界稀疏集合的 N^{4.8+ε} 上界都是不可能的。取  
\$\$A=\\{N,2N,\\ldots,N^2\\},\\qquad M=N^2,\$\$  
则  
\$\$E\_{4,X^3}(A)=E\_{4,X^3}(\[1,N\])\\gg N^5.\$\$

因为四个立方之和最多占据 4N^3 个整数值，Cauchy–Schwarz 给出  
\$\$E\_{4,X^3}(A)\\ge\\frac{N^8}{4N^3}=\\frac14N^5.\$\$

0.2 三维矩投影不等于完整八阶矩

对于  
\$\$\\Phi(\\mathbf x)=\\left(\\sum\_i x\_i,\\sum\_i x\_i^2,\\sum\_iP(x\_i)\\right),\$\$  
以及  
\$\$r(\\mathbf v)=\|\\Phi^{-1}(\\mathbf v)\|,\$\$  
有  
\$\$\\sum\_{\\mathbf v}r(\\mathbf v)^2=\\\#\\left\\{(\\mathbf x,\\mathbf y):\\begin{array}{l}\\sum x\_i=\\sum y\_i,\\\\\\sum x\_i^2=\\sum y\_i^2,\\\\\\sum P(x\_i)=\\sum P(y\_i)\\end{array}\\right\\}.\$\$

因此只能直接断言  
\$\$\\boxed{\\sum\_{\\mathbf v}r(\\mathbf v)^2\\le E\_{4,P}(A).}\$\$

等号一般不成立。

尤其种子中要求处理的非退化分支本身包含  
\$\$\\sum\_i x\_i\\ne\\sum\_i y\_i,\$\$  
恰恰不在上述三维投影碰撞的计数范围内。

以下新机制完全绕开这两个问题，直接控制完整八阶矩。

1\. 新机制 TTCN：从全局八阶矩到固定三锚点横截计数

核心思路不是直接计算八元立方方程的解数，而是：

如果八阶矩接近 N^6，则必然存在三个固定的真实整数锚点，使得三个平移后的二元三次和值集合拥有异常庞大的共同邻域。

更重要的是，可以严格证明：这个共同邻域中的大量元素，不能由端点交换、公共端点、相同配对中心或相同弦长解释。

流程图（静态文字版）：  
完整八阶矩 E₄ ≥ N^{6−δ}  
→ 六阶矩下界 E₃ ≥ N^{4−δ}  
→ 三锚点共同邻域提取：平均共同邻域 ≥ N^{2−2δ}  
→ 严格剥离四类退化解：每组三锚点损失 O(M^ε N)  
→ 固定三锚点的横截整数系统：六个真实自由端点、两个约束  
→ 唯一待证返回接口 G₃ ≪ M^ε N^{1.98}。

前五层均有无条件数学证明。最后一层为本轮明确提出的 HYPOTHESIS。

2\. 冻结定义与三次多项式整数标准化

2.1 原始对象

设  
\$\$P(X)=aX^3+bX^2+cX+e,\\qquad a\\ne0,\$\$  
\$\$A\\subseteq\[1,M\]\\cap\\mathbb Z,\\qquad \|A\|=N.\$\$

定义  
\$\$S\_A(\\alpha)=\\sum\_{x\\in A}e(\\alpha P(x)),\$\$  
以及  
\$\$E\_{k,P}(A)=\\int\_0^1\|S\_A(\\alpha)\|^{2k}\\,d\\alpha.\$\$  
其中本轮研究 E\_{3,P}(A), E\_{4,P}(A)。

2.2 Lemma TTCN-0：整数标准化

PROVED

不失一般性，设 a\>0。若原多项式首项系数为负，则以 −P 代替 P，不改变任何偶数阶矩。

令  
\$\$u=3ax+b,\$\$  
\$\$\\lambda=9ac-3b^2,\$\$  
\$\$F(u)=u^3+\\lambda u.\$\$

则有精确恒等式  
\$\$\\boxed{F(3ax+b)=27a^2P(x)-27a^2e+9abc-2b^3.}\\tag{2.1}\$\$

逐行证明

首先展开  
\$\$(3ax+b)^3=27a^3x^3+27a^2bx^2+9ab^2x+b^3.\$\$

另一方面，  
\$\$\\begin{aligned}\\lambda(3ax+b)&=(9ac-3b^2)(3ax+b)\\\\&=27a^2cx-9ab^2x+9abc-3b^3.\\end{aligned}\$\$

两式相加，得到  
\$\$\\begin{aligned}F(3ax+b)&=27a^3x^3+27a^2bx^2\\\\&\\quad+27a^2cx+9abc-2b^3\\\\&=27a^2P(x)-27a^2e+9abc-2b^3.\\end{aligned}\$\$  
证毕。

因此对于任意 k≥1，  
\$\$\\sum\_{i=1}^kP(x\_i)=\\sum\_{i=1}^kP(y\_i)\$\$  
等价于  
\$\$\\sum\_{i=1}^kF(3ax\_i+b)=\\sum\_{i=1}^kF(3ay\_i+b).\$\$

有限异常端点处理

由于 P 固定，可以选择常数 C\_P，使得当 x\>C\_P 时，  
\$\$u=3ax+b\>0,\\qquad F(u)\>0,\$\$  
且 F 在相应区间严格递增。

把 A 分解为  
\$\$A=A\_{\\mathrm{tail}}\\sqcup A\_{\\mathrm{bad}},\$\$  
其中  
\$\$\|A\_{\\mathrm{bad}}\|\\le C\_P.\$\$

由  
\$\$\|z+w\|^8\\le2^7(\|z\|^8+\|w\|^8),\$\$  
得到  
\$\$E\_{4,P}(A)\\ll\_P E\_{4,P}(A\_{\\mathrm{tail}})+1.\$\$

所以只需证明尾部集合的结论。

下文重新用 N 表示尾部集合大小，并令  
\$\$U=\\{3ax+b:x\\in A\_{\\mathrm{tail}}\\}.\$\$  
于是  
\$\$\|U\|=N,\\qquad U\\subseteq\[1,O\_P(M)\],\$\$  
且 F 在 U 上为正值单射。

所有后续端点均来自这个真实整数集合 U，并通过  
\$\$x=\\frac{u-b}{3a}\$\$  
唯一对应原始集合中的整数端点。

3\. 基础算术引理：两个非零纤维的除数刚性

3.1 Lemma TTCN-1：二元三次和值表示重数

PROVED

定义  
\$\$w(v)=\\\#\\{(y,z)\\in U^2:F(y)+F(z)=v\\}.\$\$  
则  
\$\$\\boxed{D:=\\max\_vw(v)\\ll\_{P,\\varepsilon}M^\\varepsilon.}\\tag{3.1}\$\$

逐行证明

设  
\$\$F(y)+F(z)=v.\$\$  
由于 F(y),F(z)\>0，有 v\>0。

令  
\$\$s=y+z,\\qquad p=yz.\$\$

利用  
\$\$y^3+z^3=(y+z)^3-3yz(y+z),\$\$  
得到  
\$\$v=s(s^2-3p+\\lambda).\$\$  
故 s\|v。

又因为 s\>0，其候选数量至多为 τ(v)。

对于每个固定的 s，有  
\$\$p=\\frac{s^2+\\lambda-v/s}{3}.\$\$  
所以 p 唯一确定。

此时 y,z 必须是二次方程  
\$\$X^2-sX+p=0\$\$  
的两个根。

因此每个 s 至多对应两个有序整数端点对。

所以  
\$\$w(v)\\le2\\tau(v).\$\$

由于  
\$\$0\<v\\ll\_PM^3,\$\$  
应用标准除数估计  
\$\$\\tau(n)\\ll\_\\varepsilon n^\\varepsilon,\$\$  
并重新分配任意小指数损失，即得  
\$\$w(v)\\ll\_{P,\\varepsilon}M^\\varepsilon.\$\$  
证毕。

3.2 Lemma TTCN-2：非零三次差值表示重数

PROVED

对于任意非零整数 d，定义  
\$\$r(d)=\\\#\\{(y,z)\\in U^2:F(y)-F(z)=d\\}.\$\$  
则  
\$\$\\boxed{r(d)\\ll\_{P,\\varepsilon}M^\\varepsilon.}\\tag{3.2}\$\$

逐行证明

令 h=y−z。则  
\$\$\\begin{aligned}d&=y^3-z^3+\\lambda(y-z)\\\\&=h(y^2+yz+z^2+\\lambda).\\end{aligned}\$\$

由于 d≠0，必有 h≠0，h\|d。

代入 y=z+h，得到  
\$\$\\frac dh=3z^2+3hz+h^2+\\lambda.\$\$

固定 h 后，这是关于 z 的非退化二次方程。

因此至多有两个整数解。

有符号因子 h 的数量至多为 2τ(\|d\|)。

故  
\$\$r(d)\\le4\\tau(\|d\|).\$\$

由于  
\$\$\|d\|\\ll\_PM^3,\$\$  
得到  
\$\$r(d)\\ll\_{P,\\varepsilon}M^\\varepsilon.\$\$  
证毕。

4\. 三锚点公共邻域的精确定义

定义二元和值集合  
\$\$B=F(U)+F(U).\$\$

对于每个真实整数锚点 v∈U，定义其平移邻域  
\$\$\\Gamma(v)=F(v)+B.\$\$

亦即 t∈Γ(v) 当且仅当存在 y,z∈U，使得  
\$\$t=F(v)+F(y)+F(z).\$\$

对于每个整数 t，定义锚点度数  
\$\$\\ell(t)=\\\#\\{v\\in U:t\\in\\Gamma(v)\\}.\$\$

定义锚点矩  
\$\$L\_j=\\sum\_t\\ell(t)^j,\\qquad j=1,2,3.\$\$

对于三个两两不同的固定锚点  
\$\$\\mathbf v=(v\_1,v\_2,v\_3)\\in U^3,\$\$  
定义共同邻域  
\$\$C(\\mathbf v)=\\Gamma(v\_1)\\cap\\Gamma(v\_2)\\cap\\Gamma(v\_3).\$\$

其元素 t 对应真实整数系统  
\$\$\\begin{cases}F(v\_1)+F(y\_1)+F(z\_1)=t,\\\\F(v\_2)+F(y\_2)+F(z\_2)=t,\\\\F(v\_3)+F(y\_3)+F(z\_3)=t.\\end{cases}\\tag{4.1}\$\$

其中 y\_i,z\_i∈U。

将每组无序端点对规范化为 y\_i≤z\_i。

定义配对中心与弦长  
\$\$s\_i=y\_i+z\_i,\\qquad h\_i=z\_i-y\_i.\$\$

横截条件

称 t∈C(v) 为一个横截共同邻域值，如果存在满足式 (4.1) 的整数端点，使得：  
\$\$\|\\{v\_1,v\_2,v\_3,y\_1,z\_1,y\_2,z\_2,y\_3,z\_3\\}\|=9,\\tag{T1}\$\$  
\$\$\|\\{s\_1,s\_2,s\_3\\}\|=3,\\tag{T2}\$\$  
\$\$\|\\{h\_1,h\_2,h\_3\\}\|=3.\\tag{T3}\$\$

记全部这样的整数 t 构成集合 C\_tr(v)。

最终定义本轮核心不变量：  
\$\$\\boxed{G\_3(U)=\\max\_{\\substack{\\mathbf v\\in U^3\\\\v\_1,v\_2,v\_3\\text{ 两两不同}}}\|C\_{\\mathrm{tr}}(\\mathbf v)\|.}\\tag{4.2}\$\$

如果不存在三个不同锚点，则约定 G\_3(U)=0。

注意，G\_3(U) 统计的是不同的整数和值 t，而不是端点表示的重数。

结构图（静态文字版）：  
v₁ → (y₁,z₁) → t  
v₂ → (y₂,z₂) → t  
v₃ → (y₃,z₃) → t  
固定上方三个锚点，只允许下方六个真实端点发生变化；九个端点全部来自真实整数集合 U。

5\. 第一主定理：八阶矩强制三锚点公共邻域膨胀

Theorem TTCN-3

PROVED

有无条件不等式  
\$\$\\boxed{E\_{4,P}(A)\\ll\_{P,\\varepsilon}M^\\varepsilon N^{7/2}\\left(N^4+\\sum\_{\\mathbf v}\|C(\\mathbf v)\|\\right)^{1/2},}\\tag{5.1}\$\$  
其中求和遍历所有无序三元锚点集合。

完整证明

第一步：八阶矩返回六阶矩

由于  
\$\$\|S\_A(\\alpha)\|\\le N,\$\$  
所以  
\$\$\|S\_A(\\alpha)\|^8\\le N^2\|S\_A(\\alpha)\|^6.\$\$  
积分得  
\$\$\\boxed{E\_{4,P}(A)\\le N^2E\_{3,P}(A).}\\tag{5.2}\$\$

第二步：六阶矩返回锚点二阶矩

定义有序三元和值表示函数  
\$\$R\_3(t)=\\\#\\{(x,y,z)\\in U^3:F(x)+F(y)+F(z)=t\\}.\$\$

那么  
\$\$R\_3(t)=\\sum\_{x\\in U}w(t-F(x)).\$\$

只有当 t−F(x)∈B 时，相应项才非零。

每个非零项均不超过 D。

所以  
\$\$R\_3(t)\\le D\\ell(t).\$\$

由 Fourier 正交性，  
\$\$E\_{3,P}(A)=\\sum\_tR\_3(t)^2.\$\$

从而  
\$\$E\_{3,P}(A)\\le D^2\\sum\_t\\ell(t)^2=D^2L\_2.\\tag{5.3}\$\$

第三步：锚点二阶矩返回三阶矩

应用 Cauchy–Schwarz：  
\$\$\\begin{aligned}L\_2^2&=\\left(\\sum\_t\\ell(t)^{1/2}\\ell(t)^{3/2}\\right)^2\\\\&\\le\\left(\\sum\_t\\ell(t)\\right)\\left(\\sum\_t\\ell(t)^3\\right)\\\\&=L\_1L\_3.\\end{aligned}\$\$

另一方面，  
\$\$L\_1=\\sum\_{x\\in U}\|\\Gamma(x)\|=N\|B\|.\$\$

显然 \|B\|≤N²。  
所以 L\_1≤N³。

于是  
\$\$\\boxed{L\_2\\le N^{3/2}L\_3^{1/2}.}\\tag{5.4}\$\$

第四步：三阶矩的精确组合恒等式

对于任意非负整数 k，  
\$\$k^3=6\\binom{k}{3}+3k^2-2k.\$\$

取 k=ℓ(t)，对 t 求和：  
\$\$L\_3=6\\sum\_t\\binom{\\ell(t)}3+3L\_2-2L\_1.\$\$

交换计数顺序，  
\$\$\\sum\_t\\binom{\\ell(t)}3=\\sum\_{\\mathbf v}\|C(\\mathbf v)\|.\$\$

由于 ℓ(t)≤N，  
\$\$L\_2\\le NL\_1\\le N^4.\$\$

因此  
\$\$\\boxed{L\_3\\le6\\sum\_{\\mathbf v}\|C(\\mathbf v)\|+3N^4.}\\tag{5.5}\$\$

第五步：合并

结合式 (5.2)—(5.5)，  
\$\$\\begin{aligned}E\_{4,P}(A)&\\le N^2E\_{3,P}(A)\\\\&\\le N^2D^2L\_2\\\\&\\le D^2N^{7/2}L\_3^{1/2}\\\\&\\le D^2N^{7/2}\\left(6\\sum\_{\\mathbf v}\|C(\\mathbf v)\|+3N^4\\right)^{1/2}.\\end{aligned}\$\$

由 TTCN-1，  
\$\$D\\ll\_{P,\\varepsilon}M^\\varepsilon.\$\$

重新分配任意小指数损失，得到式 (5.1)。  
证毕。

6\. 第二主定理：四类退化分支全部剥离

Theorem TTCN-4

PROVED

对于任意三个两两不同的固定整数锚点  
\$\$\\mathbf v=(v\_1,v\_2,v\_3),\$\$  
有  
\$\$\\boxed{\|C(\\mathbf v)\\setminus C\_{\\mathrm{tr}}(\\mathbf v)\|\\ll\_{P,\\varepsilon}M^\\varepsilon N.}\\tag{6.1}\$\$

这是本轮的主要无条件整数刚性结果。  
下面逐类证明。

6.1 退化类型 I：单行端点重复

如果某一行满足 y\_i=z\_i，则  
\$\$t=F(v\_i)+2F(y\_i).\$\$

固定锚点 v\_i 后，至多有 N 个候选和值。

如果 v\_i=y\_i 或者 v\_i=z\_i，则  
\$\$t=2F(v\_i)+F(w)\$\$  
对某个 w∈U 成立。

同样至多产生 N 个候选和值。  
总共只有三个行指标与有限种重复方式。

故此类退化贡献  
\$\$\\boxed{O(N).}\\tag{6.2}\$\$

6.2 退化类型 II：跨行共享真实端点

首先考虑一个锚点出现在另一行的配对端点中。

例如 v\_i=y\_j，i≠j。  
则  
\$\$t=F(v\_i)+F(v\_j)+F(z\_j).\$\$

由于两个锚点均固定，至多有 N 个候选和值。

再考虑两行的配对端点共享某个整数 w。

不妨设 y\_i=y\_j=w。  
于是  
\$\$F(v\_i)+F(w)+F(z\_i)=F(v\_j)+F(w)+F(z\_j).\$\$

消去 F(w)，得到  
\$\$F(z\_i)-F(z\_j)=F(v\_j)-F(v\_i).\$\$

由于 F 在 U 上为单射且 v\_i≠v\_j，  
\$\$F(v\_j)-F(v\_i)\\ne0.\$\$

根据 TTCN-2，  
\$\$\\\#\\{(z\_i,z\_j)\\in U^2:F(z\_i)-F(z\_j)=F(v\_j)-F(v\_i)\\}\\ll\_{P,\\varepsilon}M^\\varepsilon.\$\$

而公共端点 w 只有 N 种选择。

因此对应的不同和值数量不超过  
\$\$O\_{P,\\varepsilon}(M^\\varepsilon N).\$\$

所有跨行共享方式只有常数种。

所以此类退化贡献  
\$\$\\boxed{O\_{P,\\varepsilon}(M^\\varepsilon N).}\\tag{6.3}\$\$

6.3 退化类型 III：配对中心重合

PROVED

这一分支甚至可以完全去掉 N 因子。

对于任意配对  
\$\$y=\\frac{s-h}{2},\\qquad z=\\frac{s+h}{2},\$\$  
有精确恒等式  
\$\$\\boxed{4(F(y)+F(z))=s(s^2+3h^2+4\\lambda).}\\tag{6.4}\$\$

证明：  
\$\$\\begin{aligned}y^3+z^3&=\\frac{(s-h)^3+(s+h)^3}{8}\\\\&=\\frac{2s^3+6sh^2}{8}\\\\&=\\frac{s^3+3sh^2}{4}.\\end{aligned}\$\$

再加上 λ(y+z)=λs 即得。

固定两个不同锚点 v\_i,v\_j，令  
\$\$\\Delta=F(v\_j)-F(v\_i)\\ne0.\$\$

公共和值条件等价于  
\$\$F(y\_i)+F(z\_i)-F(y\_j)-F(z\_j)=\\Delta.\$\$

使用式 (6.4)，  
\$\$4\\Delta=s\_i(s\_i^2+3h\_i^2+4\\lambda)-s\_j(s\_j^2+3h\_j^2+4\\lambda).\\tag{6.5}\$\$

如果 s\_i=s\_j=s，则  
\$\$\\begin{aligned}4\\Delta&=3s(h\_i^2-h\_j^2)\\\\&=3s(h\_i-h\_j)(h\_i+h\_j).\\end{aligned}\$\$

因此  
\$\$\\boxed{4\\Delta=3s(h\_i-h\_j)(h\_i+h\_j).}\\tag{6.6}\$\$

由于 s\>0 且 Δ≠0，所有因子均非零。

首先 s\|4Δ。  
故 s 的候选数量为 O\_{P,ε}(M^ε)。

固定 s 后，  
\$\$(h\_i-h\_j)(h\_i+h\_j)=\\frac{4\\Delta}{3s}.\$\$

右侧是固定非零整数，因此其有符号因子对数量为 O\_{P,ε}(M^ε)。

每个因子对唯一确定 h\_i,h\_j。

而 s,h\_i,h\_j 又唯一确定两个配对的四个端点。

所以对于固定锚点对，具有相同配对中心的端点配置总数为 O\_{P,ε}(M^ε)。

相应的和值数量也不超过该数量。

故此类退化贡献  
\$\$\\boxed{O\_{P,\\varepsilon}(M^\\varepsilon).}\\tag{6.7}\$\$

6.4 退化类型 IV：配对弦长重合

PROVED

这是另一条独立的整数刚性分支。

假设 h\_i=h\_j=h。

式 (6.5) 变为  
\$\$4\\Delta=(s\_i-s\_j)(s\_i^2+s\_is\_j+s\_j^2+3h^2+4\\lambda).\$\$

记 k=s\_i−s\_j。

由于 Δ≠0，必有 k≠0，k\|4Δ。  
所以 k 的候选数量为 O\_{P,ε}(M^ε)。

固定 k 后，  
\$\$\\frac{4\\Delta}{k}=s\_i^2+s\_is\_j+s\_j^2+3h^2+4\\lambda.\$\$

利用恒等式  
\$\$4(s\_i^2+s\_is\_j+s\_j^2)=3(s\_i+s\_j)^2+(s\_i-s\_j)^2,\$\$  
得到  
\$\$\\frac{16\\Delta}{k}=3(s\_i+s\_j)^2+k^2+12h^2+16\\lambda.\$\$

整理为  
\$\$\\boxed{(s\_i+s\_j)^2+(2h)^2=\\frac{16\\Delta/k-k^2-16\\lambda}{3}.}\\tag{6.8}\$\$

记右侧为 K。

如果 K 不是正整数，则不存在整数解：其中 K=0 也不可能，因为 s\_i+s\_j\>0。

若 K 为正整数，则 K≪\_P M³。

此时式 (6.8) 是固定整数的二平方和方程。

标准二平方和表示公式给出  
\$\$r\_2(K)=4\\sum\_{d\\mid K}\\chi\_4(d),\$\$  
从而  
\$\$r\_2(K)\\le4\\tau(K)\\ll\_{P,\\varepsilon}M^\\varepsilon.\$\$

这里 χ₄ 为模 4 的非主实特征。该公式也可由高斯整数环的唯一分解直接推出。

所以固定 k 后，(s\_i+s\_j,2h) 的候选数量为 O\_{P,ε}(M^ε)。

结合 s\_i−s\_j=k，可以唯一恢复 s\_i,s\_j,h，进而恢复两个配对的四个整数端点。

因此所有同弦长配置的数量为 O\_{P,ε}(M^ε)。

故此类退化贡献  
\$\$\\boxed{O\_{P,\\varepsilon}(M^\\varepsilon).}\\tag{6.9}\$\$

6.5 完成退化剥离

如果 t∈C(v)\\C\_tr(v)，则从每个锚点邻域中任取一组见证配对。

由于不存在满足全部横截条件的见证配置，该选定配置必至少违反以下条件之一：  
• 行内端点互异；  
• 跨行端点互异；  
• 三个配对中心互异；  
• 三个配对弦长互异。

由式 (6.2)、(6.3)、(6.7)、(6.9)，  
\$\$\\begin{aligned}\|C(\\mathbf v)\\setminus C\_{\\mathrm{tr}}(\\mathbf v)\|&\\ll N+M^\\varepsilon N+M^\\varepsilon+M^\\varepsilon\\\\&\\ll M^\\varepsilon N.\\end{aligned}\$\$  
证毕。

退化分支账本（分支｜每组固定三锚点损失｜关键证明工具）  
行内重复｜N｜单自由端点  
跨行共享端点｜M^ε N｜非零差值除数分解  
配对中心重合｜M^ε｜三因子乘积  
配对弦长重合｜M^ε｜二平方和  
合计｜M^ε N｜全部无条件

7\. 第三主定理：完整全局返回不等式

Theorem TTCN-5

PROVED

对于任意整数三次多项式 P，以及任意真实整数子集 A⊆\[1,M\]，有  
\$\$\\boxed{E\_{4,P}(A)\\ll\_{P,\\varepsilon}M^\\varepsilon\\left(N^{11/2}+N^5G\_3(U)^{1/2}\\right).}\\tag{7.1}\$\$

这是本轮唯一核心全局返回不等式。

完整证明

根据 TTCN-4，对于每组三个不同锚点，  
\$\$\|C(\\mathbf v)\|\\le\|C\_{\\mathrm{tr}}(\\mathbf v)\|+O\_{P,\\varepsilon}(M^\\varepsilon N).\$\$

对所有无序锚点三元组求和，  
\$\$\\begin{aligned}\\sum\_{\\mathbf v}\|C(\\mathbf v)\|&\\le\\sum\_{\\mathbf v}\|C\_{\\mathrm{tr}}(\\mathbf v)\|+O\_{P,\\varepsilon}(M^\\varepsilon N^4)\\\\&\\le\\binom N3G\_3(U)+O\_{P,\\varepsilon}(M^\\varepsilon N^4)\\\\&\\ll N^3G\_3(U)+M^\\varepsilon N^4.\\end{aligned}\$\$

代入 TTCN-3：  
\$\$\\begin{aligned}E\_{4,P}(A)&\\ll M^\\varepsilon N^{7/2}\\left(N^4+N^3G\_3(U)+M^\\varepsilon N^4\\right)^{1/2}\\\\&\\ll M^\\varepsilon N^{7/2}\\left(N^2+N^{3/2}G\_3(U)^{1/2}\\right)\\\\&=M^\\varepsilon\\left(N^{11/2}+N^5G\_3(U)^{1/2}\\right).\\end{aligned}\$\$

其中各处的 ε 损失通过预先选取更小的除数估计指数统一吸收。  
证毕。

8\. 反设提取：极端八阶矩会产生什么整数结构？

Corollary TTCN-6

PROVED

设临界尺度 M≍N²，且存在固定 0\<δ\<1/2 使  
\$\$E\_{4,P}(A)\\ge N^{6-\\delta}.\$\$

则对任意充分小的 ε\>0，  
\$\$\\boxed{G\_3(U)\\gg\_{P,\\varepsilon}M^{-\\varepsilon}N^{2-2\\delta}.}\\tag{8.1}\$\$

证明

由 TTCN-5，  
\$\$N^{6-\\delta}\\ll M^\\varepsilon\\left(N^{11/2}+N^5G\_3(U)^{1/2}\\right).\$\$

因为 6−δ\>11/2，在 M≍N² 下选取足够小的 ε，第一项可被左侧吸收。

从而  
\$\$N^{6-\\delta}\\ll M^\\varepsilon N^5G\_3(U)^{1/2}.\$\$

因此  
\$\$G\_3(U)^{1/2}\\gg M^{-\\varepsilon}N^{1-\\delta}.\$\$

平方并重新命名 ε，得到  
\$\$G\_3(U)\\gg M^{-\\varepsilon}N^{2-2\\delta}.\$\$  
证毕。

更强的全局提取

事实上，同一反设还强制  
\$\$\\boxed{\\sum\_{\\mathbf v}\|C\_{\\mathrm{tr}}(\\mathbf v)\|\\gg\_{P,\\varepsilon}M^{-\\varepsilon}N^{5-2\\delta}.}\\tag{8.2}\$\$

证明方法是保留 TTCN-3 中的求和形式，而不立即用最大值 G\_3(U) 替换。

具体而言，TTCN-3 平方后得到  
\$\$E\_{4,P}(A)^2\\ll M^\\varepsilon N^7\\left(N^4+\\sum\_{\\mathbf v}\|C(\\mathbf v)\|\\right).\$\$

代入反设，  
\$\$N^{12-2\\delta}\\ll M^\\varepsilon N^7\\left(N^4+\\sum\_{\\mathbf v}\|C(\\mathbf v)\|\\right).\$\$

于是  
\$\$N^4+\\sum\_{\\mathbf v}\|C(\\mathbf v)\|\\gg M^{-\\varepsilon}N^{5-2\\delta}.\$\$

由于 δ\<1/2，右侧指数严格大于 4。

再使用 TTCN-4 剥离全部退化贡献 O(M^ε N⁴)，即得式 (8.2)。

所以高能量反设产生的不是孤立的一组三锚点。

它要求整个锚点空间出现总量接近 N^5 的横截共同邻域结构。

9\. 唯一未证全局返回接口

Hypothesis TTCN-H1

HYPOTHESIS

设 M≍N²。

对于任意真实整数集合  
\$\$U=\\{3ax+b:x\\in A\_{\\mathrm{tail}}\\},\$\$

任意三个两两不同的固定锚点 v\_1,v\_2,v\_3∈U，考虑整数系统  
\$\$\\begin{cases}F(y\_1)+F(z\_1)-F(y\_2)-F(z\_2)=F(v\_2)-F(v\_1),\\\\F(y\_1)+F(z\_1)-F(y\_3)-F(z\_3)=F(v\_3)-F(v\_1).\\end{cases}\\tag{9.1}\$\$

其中六个自由端点均属于 U，并且满足全部横截条件 (T1)—(T3)。

猜想该系统产生的不同整数和值  
\$\$t=F(v\_1)+F(y\_1)+F(z\_1)\$\$  
的数量满足  
\$\$\\boxed{\|C\_{\\mathrm{tr}}(v\_1,v\_2,v\_3)\|\\ll\_{P,\\varepsilon}M^\\varepsilon N^{99/50}.}\\tag{TTCN-H1}\$\$

其中 99/50=1.98。

条件返回证明

如果 TTCN-H1 成立，则  
\$\$G\_3(U)\\ll M^\\varepsilon N^{1.98}.\$\$

代入 TTCN-5，  
\$\$\\begin{aligned}E\_{4,P}(A)&\\ll M^\\varepsilon\\left(N^{5.5}+N^5(N^{1.98})^{1/2}\\right)\\\\&\\ll M^\\varepsilon\\left(N^{5.5}+N^{5.99}\\right).\\end{aligned}\$\$

故  
\$\$\\boxed{E\_{4,P}(A)\\ll\_{P,\\varepsilon}M^\\varepsilon N^{5.99}.}\$\$  
即  
\$\$\\boxed{\\delta=0.01.}\$\$

这正好达到种子要求的第一阶段里程碑。

10\. TTCN-H1 的进一步整数化：中心整除与三平方判别式系统

这一部分不是另外提出一个全局猜想，而是对唯一接口 TTCN-H1 的等价算术展开。

对于三组配对，写成  
\$\$y\_i=\\frac{s\_i-h\_i}{2},\\qquad z\_i=\\frac{s\_i+h\_i}{2}.\$\$

则共同和值条件等价于  
\$\$\\boxed{4(t-F(v\_i))=s\_i(s\_i^2+3h\_i^2+4\\lambda),\\quad i=1,2,3.}\\tag{10.1}\$\$

真实端点条件为  
\$\$\\boxed{\\frac{s\_i-h\_i}{2}\\in U,\\qquad\\frac{s\_i+h\_i}{2}\\in U.}\\tag{10.2}\$\$

特别地，s\_i≡h\_i (mod 2)。

再将式 (10.1) 写为  
\$\$\\boxed{h\_i^2=\\frac{4(t-F(v\_i))-s\_i^3-4\\lambda s\_i}{3s\_i}.}\\tag{10.3}\$\$

因此对于固定锚点，寻找横截共同邻域值等价于寻找这样的 t：

存在三个两两不同的正整数中心 s\_i，使三个有理表达式 (10.3) 同时为三个两两不同的正整数平方，并且满足全部真实端点约束。

Lemma TTCN-7：中心公因子的锚点约束

PROVED

对于每个共同邻域配置，  
\$\$\\boxed{\\gcd(s\_i,s\_j)\\mid F(v\_j)-F(v\_i).}\\tag{10.4}\$\$

证明

由二元和值分解，  
\$\$t-F(v\_i)=s\_i(s\_i^2-3y\_iz\_i+\\lambda).\$\$

所以 s\_i\|t−F(v\_i)。

同理 s\_j\|t−F(v\_j)。

记 g=gcd(s\_i,s\_j)。

则  
\$\$g\\mid t-F(v\_i),\\qquad g\\mid t-F(v\_j).\$\$

两式相减，得到  
\$\$g\\mid F(v\_j)-F(v\_i).\$\$  
证毕。

由此可见，三个自由配对中心并非彼此独立。

它们的所有两两公因子，都被三个固定锚点的三次差值限制。

Lemma TTCN-8：固定中心三元组的 CRT 压缩

PROVED

固定 (v\_1,v\_2,v\_3),(s\_1,s\_2,s\_3)。

设  
\$\$L=\\operatorname{lcm}(s\_1,s\_2,s\_3).\$\$

则所有可能的整数和值 t 至多处于一个模 L 的剩余类中，并且其数量满足  
\$\$\\boxed{\\\#\\{t:\\text{满足固定中心系统}\\}\\ll\_P1+\\frac{M^3}{L}.}\\tag{10.5}\$\$

证明

由上一节的整除关系，  
\$\$t\\equiv F(v\_i)\\pmod{s\_i},\\qquad i=1,2,3.\$\$

广义中国剩余定理表明，这三个同余条件：

要么无解，要么全部整数解恰好组成一个模  
\$\$L=\\operatorname{lcm}(s\_1,s\_2,s\_3)\$\$  
的剩余类。

另一方面，由全部端点的高度界，  
\$\$\|t\|\\ll\_PM^3.\$\$

因此在允许区间内，属于单一模 L 剩余类的整数数量至多为  
\$\$O\_P(1+M^3/L).\$\$  
证毕。

当前尚未突破的难点

式 (10.3)、(10.4)、(10.5) 分别提供平方判别式约束、中心公因子约束、整数和值的 CRT 压缩。

但直接对全部中心三元组求和，候选数仍可能过大。

因此真正需要的新估计是：同时利用三个平方条件与真实 U-端点条件，而不能逐中心或逐纤维孤立求和。

本轮没有把这一步标成已证。

11\. 净指数账本

令待证横截共同邻域界为  
\$\$G\_3(U)\\ll M^\\varepsilon N^{2-\\eta}.\$\$

则所有指数传递如下（步骤｜上界｜N 指数）：

二元和值表示重数｜M^ε｜0+o(1)  
锚点数｜N³｜3  
单组三锚点退化贡献｜M^ε N｜1  
全局退化贡献｜M^ε N⁴｜4  
单组横截贡献｜M^ε N^{2−η}｜2−η  
全局横截贡献｜M^ε N^{5−η}｜5−η  
锚点三阶矩｜M^ε(N⁴+N^{5−η})｜max(4,5−η)  
锚点二阶矩｜M^ε(N^{3.5}+N^{4−η/2})｜max(3.5,4−η/2)  
六阶矩｜同上｜max(3.5,4−η/2)  
八阶矩｜M^ε(N^{5.5}+N^{6−η/2})｜max(5.5,6−η/2)

最终净节省为  
\$\$\\boxed{\\delta=\\min\\left(\\frac12,\\frac{\\eta}{2}\\right).}\$\$

TTCN 指数传递验证器（原交互图表静态表示）：  
局部节省 η ∈ \[0,2\]；假设 G₃ 指数 \= 2−η；返回 E₄ 指数 \= max(5.5,6−η/2)；全局节省 δ=min(0.5,η/2)。第一阶段目标当且仅当 η≥0.02 时由此条件性达到。  
η=0.02 → G₃ 指数 1.980 → E₄ 指数 5.990 → δ=0.010。  
η 从 0 增至 1 时，E₄ 指数从 6 线性下降至 5.5；η≥1 后维持 5.5。最终目标 N^5 位于该底板之下。

这里还有一个必须明确的局限：

即使 TTCN-H1 被大幅强化，当前 TTCN-5 返回机制仍存在 N^{5.5} 的退化项底板。

因此该机制直接针对第一阶段指数节省；若要进一步达到完整 N^5，还必须改善全局退化账本或更换六阶矩到八阶矩的传递方式。

不能宣称当前归约已经条件性关闭最终 N^5 命题。

12\. 完整可执行 Python 精确整数代码

实际执行完成。追加存档前已在本地重新执行以下完整代码，所得 stdout 与原报告一致。

以下是本轮实际执行的完整代码。

所有多项式值、和值表示重数、能量、公共邻域、横截条件、中心恒等式、弦长恒等式均使用 Python 原生任意精度整数计算。

没有使用浮点近似、随机碰撞哈希代替整数相等，也没有预先写死计算结果。

\--- BEGIN PYTHON CODE \---  
from collections import Counter, defaultdict  
from itertools import (  
    combinations,  
    combinations\_with\_replacement,  
    product,  
)  
from random import Random

def P(x, coeff):  
    a, b, c, e \= coeff  
    return ((a\*x+b)\*x+c)\*x+e

def normalized(A, coeff):  
    a, b, c, e \= coeff  
    assert a \> 0

    lam \= 9\*a\*c \- 3\*b\*b

    U \= tuple(3\*a\*x+b for x in A)  
    F \= {u: u\*\*3+lam\*u for u in U}

    assert min(U) \> 0  
    assert min(F.values()) \> 0  
    assert len(set(F.values())) \== len(U)

    for x, u in zip(A, U):  
        assert F\[u\] \== (  
            27\*a\*a\*P(x, coeff)  
            \- 27\*a\*a\*e  
            \+ 9\*a\*b\*c  
            \- 2\*b\*\*3  
        )

    return U, F, lam

def good(anchors, pairs):  
    endpoints \= anchors \+ tuple(  
        v for pair in pairs for v in pair  
    )

    return (  
        len(set(endpoints)) \== 9  
        and len({y+z for y, z in pairs}) \== 3  
        and len({z-y for y, z in pairs}) \== 3  
    )

def run(name, A, coeff):  
    A \= tuple(sorted(set(A)))

    N \= len(A)  
    M \= N\*N

    assert A\[0\] \>= 1  
    assert A\[-1\] \<= M

    U, F, lam \= normalized(A, coeff)

    \# Exact unordered pair witnesses,  
    \# together with ordered representation weights.  
    pairs \= defaultdict(list)  
    w \= Counter()

    for y, z in combinations\_with\_replacement(U, 2):  
        v \= F\[y\] \+ F\[z\]

        pairs\[v\].append((y, z))  
        w\[v\] \+= 1 if y \== z else 2

    D \= max(w.values())

    \# Exact fourth-sum representation function.  
    four \= Counter()

    for v, m in w.items():  
        for z, n in w.items():  
            four\[v+z\] \+= m\*n

    E4 \= sum(c\*c for c in four.values())

    \# links\[t\]\[x\] records all pair witnesses  
    \# for t \= F(x) \+ F(y) \+ F(z).  
    links \= defaultdict(dict)  
    three \= Counter()

    for x in U:  
        for v, ps in pairs.items():  
            t \= F\[x\] \+ v

            links\[t\]\[x\] \= ps  
            three\[t\] \+= w\[v\]

    E3 \= sum(c\*c for c in three.values())

    L1 \= sum(len(d) for d in links.values())  
    L2 \= sum(len(d)\*\*2 for d in links.values())  
    L3 \= sum(len(d)\*\*3 for d in links.values())

    common \= Counter()  
    transverse \= Counter()

    center\_checks \= 0  
    gap\_checks \= 0

    example \= None

    for t, d in sorted(links.items()):

        \# Verify arithmetic identities for every  
        \# two-anchor common-neighborhood witness.  
        for x, xp in combinations(sorted(d), 2):  
            delta \= F\[xp\] \- F\[x\]

            assert delta \!= 0

            for (y, z), (yp, zp) in product(  
                d\[x\], d\[xp\]  
            ):  
                s, h \= y+z, z-y  
                sp, hp \= yp+zp, zp-yp

                assert 4\*delta \== (  
                    s\*(s\*s+3\*h\*h+4\*lam)  
                    \- sp\*(sp\*sp+3\*hp\*hp+4\*lam)  
                )

                \# Equal-center factorization.  
                if s \== sp:  
                    assert 4\*delta \== (  
                        3\*s\*(h-hp)\*(h+hp)  
                    )  
                    center\_checks \+= 1

                \# Equal-gap sum-of-two-squares identity.  
                if h \== hp:  
                    k \= s-sp

                    assert k \!= 0  
                    assert (16\*delta) % k \== 0

                    assert 16\*delta//k \== (  
                        3\*(s+sp)\*\*2  
                        \+ k\*k  
                        \+ 12\*h\*h  
                        \+ 16\*lam  
                    )

                    gap\_checks \+= 1

        \# Exact three-anchor common neighborhoods.  
        for anchors in combinations(sorted(d), 3):  
            common\[anchors\] \+= 1

            \# A value t is counted once if there  
            \# exists at least one transverse witness.  
            for ps in product(  
                \*(d\[x\] for x in anchors)  
            ):  
                if good(anchors, ps):  
                    transverse\[anchors\] \+= 1

                    if example is None:  
                        inv \= dict(zip(U, A))

                        example \= (  
                            tuple(inv\[x\] for x in anchors),  
                            tuple(  
                                tuple(inv\[x\] for x in p)  
                                for p in ps  
                            ),  
                            sum(  
                                P(inv\[x\], coeff)  
                                for x in (anchors\[0\],) \+ ps\[0\]  
                            )  
                        )

                    break

    C3 \= sum(common.values())  
    G3 \= sum(transverse.values())

    \# Verify exact mass and moment identities.  
    assert sum(three.values()) \== N\*\*3  
    assert sum(four.values()) \== N\*\*4

    assert E4 \<= N\*N\*E3  
    assert E3 \<= D\*D\*L2

    assert L2\*L2 \<= L1\*L3  
    assert L1 \<= N\*\*3

    assert L3 \== 6\*C3 \+ 3\*L2 \- 2\*L1

    assert all(  
        transverse\[k\] \<= v  
        for k, v in common.items()  
    )

    max\_common \= max(common.values(), default=0)  
    max\_good \= max(transverse.values(), default=0)

    max\_bad \= max(  
        (  
            v-transverse\[k\]  
            for k, v in common.items()  
        ),  
        default=0,  
    )

    print(  
        f'{name}: N={N}, M={M}, P={coeff}, '  
        f'D={D}, E3={E3}, E4={E4}'  
    )

    print(  
        f'  L1={L1}, L2={L2}, L3={L3}, '  
        f'C3={C3}, G3={G3}'  
    )

    print(  
        f'  max\_common={max\_common}, '  
        f'max\_good={max\_good}, max\_bad={max\_bad}, '  
        f'center\_checks={center\_checks}, '  
        f'gap\_checks={gap\_checks}'  
    )

    print(f'  first\_good={example}')

def plant():  
    \# Find three disjoint triples of positive integers  
    \# with exactly equal cubic sums.  
    table \= defaultdict(list)

    for row in combinations(range(1, 51), 3):  
        t \= sum(x\*\*3 for x in row)

        for r1, r2 in combinations(table\[t\], 2):  
            rows \= (r1, r2, row)

            anchors \= tuple(r\[0\] for r in rows)  
            ps \= tuple(r\[1:\] for r in rows)

            if good(anchors, ps):  
                return sorted(set(sum(rows, ())))

        table\[t\].append(row)

    raise AssertionError('no planted configuration')

if \_\_name\_\_ \== '\_\_main\_\_':  
    rng \= Random(20261201)

    C \= (1, 0, 0, 0\)

    A \= plant()

    print('planted endpoints:', A)

    run('planted', A, C)

    for n in (12, 24, 36):  
        run('interval', range(1, n+1), C)

        run(  
            'random',  
            rng.sample(range(1, n\*n+1), n),  
            C  
        )

        run(  
            'two\_clusters',  
            list(range(1, n//2+1))  
            \+ list(range(n\*n-n//2+1, n\*n+1)),  
            (2, \-3, 5, \-7)  
        )

    print('all exact-integer assertions passed')  
\--- END PYTHON CODE \---

13\. 实际运行 stdout（完整原始输出）

以下输出与追加存档前重新执行的 Python 原始 stdout 完全一致。代码仅在上方进行了换行和注释排版调整，计算逻辑未改变。

\--- BEGIN STDOUT \---  
planted endpoints: \[1, 2, 4, 5, 22, 25, 40, 41, 43\]  
planted: N=9, M=81, P=(1, 0, 0, 0), D=2, E3=3897, E4=132057  
  L1=405, L2=1107, L3=3501, C3=165, G3=24  
  max\_common=2, max\_good=1, max\_bad=2, center\_checks=0, gap\_checks=3  
  first\_good=((1, 2, 4), ((5, 43), (25, 40), (22, 41)), 79633\)  
interval: N=12, M=144, P=(1, 0, 0, 0), D=4, E3=10326, E4=535132  
  L1=924, L2=2722, L3=8820, C3=417, G3=0  
  max\_common=13, max\_good=0, max\_bad=13, center\_checks=5, gap\_checks=40  
  first\_good=None  
random: N=12, M=144, P=(1, 0, 0, 0), D=2, E3=9120, E4=384948  
  L1=936, L2=2520, L3=7008, C3=220, G3=0  
  max\_common=1, max\_good=0, max\_bad=1, center\_checks=0, gap\_checks=7  
  first\_good=None  
two\_clusters: N=12, M=144, P=(2, \-3, 5, \-7), D=2, E3=9156, E4=390084  
  L1=936, L2=2532, L3=7098, C3=229, G3=0  
  max\_common=2, max\_good=0, max\_bad=2, center\_checks=1, gap\_checks=12  
  first\_good=None  
interval: N=24, M=576, P=(1, 0, 0, 0), D=4, E3=90276, E4=12773464  
  L1=7128, L2=22888, L3=81702, C3=4549, G3=24  
  max\_common=27, max\_good=1, max\_bad=27, center\_checks=41, gap\_checks=206  
  first\_good=((1, 2, 15), ((6, 23), (12, 22), (16, 17)), 12384\)  
random: N=24, M=576, P=(1, 0, 0, 0), D=2, E3=77856, E4=7013736  
  L1=7200, L2=20448, L3=59088, C3=2024, G3=0  
  max\_common=1, max\_good=0, max\_bad=1, center\_checks=0, gap\_checks=6  
  first\_good=None  
two\_clusters: N=24, M=576, P=(2, \-3, 5, \-7), D=2, E3=78342, E4=7217504  
  L1=7200, L2=20594, L3=60252, C3=2145, G3=0  
  max\_common=4, max\_good=0, max\_bad=4, center\_checks=5, gap\_checks=66  
  first\_good=None  
interval: N=36, M=1296, P=(1, 0, 0, 0), D=4, E3=322362, E4=86163260  
  L1=23688, L2=79846, L3=303402, C3=18540, G3=290  
  max\_common=39, max\_good=2, max\_bad=39, center\_checks=131, gap\_checks=539  
  first\_good=((1, 2, 15), ((6, 23), (12, 22), (16, 17)), 12384\)  
random: N=36, M=1296, P=(1, 0, 0, 0), D=2, E3=268416, E4=37056636  
  L1=23976, L2=69336, L3=202896, C3=7140, G3=0  
  max\_common=1, max\_good=0, max\_bad=1, center\_checks=0, gap\_checks=6  
  first\_good=None  
two\_clusters: N=36, M=1296, P=(2, \-3, 5, \-7), D=4, E3=273474, E4=39490484  
  L1=23940, L2=70290, L3=211446, C3=8076, G3=0  
  max\_common=38, max\_good=0, max\_bad=38, center\_checks=14, gap\_checks=175  
  first\_good=None  
all exact-integer assertions passed  
\--- END STDOUT \---

代码输出字段 G3 表示全部锚点三元组的横截贡献总和，而 max\_good 才对应数学定义中的最大值不变量 G\_3(U)。二者应严格区分。

14\. 数值实验解读

14.1 全部构型的核心数据

构型｜N｜完整公共邻域总数｜横截公共邻域总数｜G\_3(U)  
人工植入｜9｜165｜24｜1  
Interval｜12｜417｜0｜0  
Random｜12｜220｜0｜0  
Two clusters｜12｜229｜0｜0  
Interval｜24｜4549｜24｜1  
Random｜24｜2024｜0｜0  
Two clusters｜24｜2145｜0｜0  
Interval｜36｜18540｜290｜2  
Random｜36｜7140｜0｜0  
Two clusters｜36｜8076｜0｜0

横截条件剥离效果（原图表数据）：  
人工植入 N=9：24/165，14.55%。  
Interval N=12：0/417，0%。  
Interval N=24：24/4549，0.53%。  
Interval N=36：290/18540，1.56%。  
Random N=36：0/7140，0%。  
Two clusters N=36：0/8076，0%。

在所测试的小规模构型中，四类退化结构占据了绝大多数三锚点公共邻域计数。

特别是 N=36 的连续区间构型，虽然某组三锚点的普通共同邻域最大达到 39，但横截共同邻域最大仅为 2。

这说明退化剥离确实改变了待研究对象，而不是仅仅重新命名原始计数。

不过，这些样本远未达到近极端 E₄≍N⁶ 的能量区间，不能据此证明 TTCN-H1，更不能通过小规模数据外推渐近指数。

14.2 非空性验证：九个真实整数端点

人工植入搜索实际找到集合  
\$\$\\boxed{A=\\{1,2,4,5,22,25,40,41,43\\}.}\$\$

其中 N=9，满足 A⊆\[1,81\]，M=N²。

取固定锚点 (v₁,v₂,v₃)=(1,2,4)。

对于 P(X)=X³，有  
\$\$\\begin{aligned}1^3+5^3+43^3&=79633,\\\\2^3+25^3+40^3&=79633,\\\\4^3+22^3+41^3&=79633.\\end{aligned}\$\$

原始端点结构图（文字版）：  
第 1 行：固定锚点 1；自由端点 5,43；中心 48；弦长 38。  
第 2 行：固定锚点 2；自由端点 25,40；中心 65；弦长 15。  
第 3 行：固定锚点 4；自由端点 22,41；中心 63；弦长 19。  
三行共同立方和值：79633。

三个原始配对中心分别为 48,65,63。

三个原始配对弦长分别为 38,15,19。

它们均两两不同，且九个整数端点全部互异。标准化 u=3x 只会将中心、弦长同时乘以 3，不改变互异条件。

因此该横截系统不是空问题。

15\. 本轮机制与种子原有机制的实质区别

对比维度｜种子机制｜TTCN 新机制  
主要对象｜八元方程的模投影或三矩投影｜固定三个真实锚点的共同邻域  
原始变量｜八个自由端点｜固定三锚点后六个自由端点  
主要约束｜模同余或多矩相等｜两个固定非零三次差约束  
能量返回｜种子中的恒等式存在问题｜完整 Cauchy–Schwarz 与组合恒等式  
退化处理｜候选泛型与奇异纤维划分｜明确的四类整数退化剥离  
待证核心｜剩余类均匀性或曲线纤维界｜横截三锚点共同邻域 N^{1.98} 界

TTCN 并不依赖：  
• 抽象的模均匀分布假设；  
• 未证明的泛型曲线整数点界；  
• 三维投影与完整八阶矩的错误等价；  
• 原始集合具有任何小倍增、区间聚集或随机性假设。

但它确实引入了一个新的、目前未解决的横截共同邻域问题。

其潜在优势是把全局高能量反设转化为固定锚点的近二次饱和现象，使三个配对中心和三个整数平方判别式可以同时参与算术约束。

16\. 最终可登记成果

编号｜内容｜状态  
TTCN-0｜任意整数三次多项式的整数标准化｜PROVED  
TTCN-1｜二元三次和值除数纤维界｜PROVED  
TTCN-2｜非零三次差值除数纤维界｜PROVED  
TTCN-3｜八阶矩到三锚点公共邻域归约｜PROVED  
TTCN-4｜四类横截退化分支统一剥离｜PROVED  
TTCN-5｜完整八阶矩的全局返回不等式｜PROVED  
TTCN-6｜高能量反设强制横截邻域膨胀｜PROVED  
TTCN-7｜配对中心公因子受锚点差限制｜PROVED  
TTCN-8｜固定三中心 CRT 压缩界｜PROVED  
TTCN-H1｜固定三锚点横截共同邻域 N^{1.98} 界｜HYPOTHESIS  
TTCN-NUM｜十组精确整数计算及全部断言｜COMPUTED

17\. 最终全局返回接口（冻结版）

INTERFACE\_ID:  
    TTCN-H1

STATUS:  
    HYPOTHESIS

INPUT:  
    P in Z\[X\], degree(P) \= 3  
    M asymp N^2  
    A subset \[1,M\], \|A\| \= N

NORMALIZATION:  
    F(u) \= u^3 \+ lambda\*u  
    U \= {3\*a\*x+b : x in A\_tail}

FIXED ANCHORS:  
    v1, v2, v3 in U  
    pairwise distinct

FREE ENDPOINTS:  
    y1,z1,y2,z2,y3,z3 in U

EQUATIONS:  
    F(v1)+F(y1)+F(z1)  
    \= F(v2)+F(y2)+F(z2)  
    \= F(v3)+F(y3)+F(z3)  
    \= t

TRANSVERSALITY:  
    all nine endpoints are pairwise distinct  
    all three pair centers are pairwise distinct  
    all three pair gaps are pairwise distinct

COUNTING OBJECT:  
    number of distinct integer values t

REQUIRED BOUND:  
    G\_3(U) \<\<\_{P,eps} M^eps \* N^(99/50)

PROVED RETURN:  
    E\_4,P(A) \<\<\_{P,eps}  
        M^eps \* (N^(11/2) \+ N^5 \* sqrt(G\_3(U)))

CONDITIONAL GLOBAL EXPONENT:  
    599/100 \= 5.99

CONDITIONAL DELTA:  
    1/100 \= 0.01

UNCONDITIONAL MILESTONE CLOSED:  
    NO

Window A 最终判定：本轮最值得保留的是 TTCN-4 与 TTCN-5 的组合。它将高八阶矩问题转化为一个具备真实端点约束、固定锚点参数、严格退化剥离和准确指数传递的整数计数接口。

下一步唯一需要验证的核心命题，是 TTCN-H1，而不是重新进行全局八元方程的宽泛分析。

本轮研究原先已在当前对话中完整交付。此处依照用户后续指示追加存档，未读取或修改历史章节；原报告中种子链接字符重复之处已使用正确原始地址。

END OF GEN3-R4 WINDOW A  
