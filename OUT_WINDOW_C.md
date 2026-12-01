Window C — Round 1 — Drive Sync  
ISO: 2026-12-01T16:09:53+08:00  
Status: candidate, awaiting audit; no unconditional global power saving claimed.

一、研究边界与资料来源  
已通过 Google Drive 完整读取 DISPATCH\_HUB、BOOTSTRAP\_L0.md、DEAD\_ENDS.md、SESSION\_SYNC\_20261201.md。遵守 Window C 外部文献职责，不将两座自有 GitHub 仓库视作外部成果，不检索它们，不读取冻结块 L1。本报告汇总上一轮多语种审计，并重新执行精确整数程序及修正 lucky pairs 的零位移分支。已排除路线不重新提出。部分旧引文仅作为上一轮候选记录，未经本次独立正文复查者明确标记，不升级 verified。

二、目标与有限域谱能量  
设 A⊆\[1,M\]∩Z, \|A\|=N, M≈N²；E\_{s,P}(A)=∫\|Σ\_{x∈A}e(αP(x))\|^{2s}dα。目标 E4≪\_{P,ε}M^ε N⁵，最低 Gate 1 为 N^{6−δ}。E4≤N²E3。对 P=X³，非零差与正二立方和的重数均为 M^{o(1)}：x³−y³=(x−y)(x²+xy+y²)，x³+y³=(x+y)(x²−xy+y²)，固定除数后至多常数个根。一般固定三次的非零差可由 (x−y)\|P(x)−P(y) 同样处理；本报告的 rank-gap 条件归约仅严格写出 X³，尚未逐一处理一般 P 的异常和纤维。

Shkredov 2008, On sets of large trigonometric sums, Math-Net https\://www\.mathnet.ru/im1140 ; https\://arxiv.org/pdf/math/0605689，上一轮核查 Theorem 1.5 的记录：R⊂Spec\_u(B), d=\|B\|/p 时 T\_k(R)≥2^{-4k}du^{2k}\|R\|^{2k}。在 N=\|B\|, p=N^γ,u=N^{θ−1}, \|R\|=N^ρ 下 k=2 给 E+(R)≫N^{4ρ+4θ−γ−3}。γ=2,θ=3/4,ρ=3/2 时为 N⁴，下界低于平凡上界 N^{9/2}。它提供结构下界，不给大值谱排斥。此引文沿用旧审计，未在本次重新核验。  
Shkredov, A short note on the multiplicative energy of the spectrum of a set, https\://arxiv.org/pdf/1805.10468，2018 首稿、2019 发表，Math-Net https\://www\.mathnet.ru/mzm12076。本次重新打开正文并核验首页截图。Theorem 1: E×(R)≪u^{-4}d^{-1}\|R\|^{3/2}，条件 p≤u²N³。结合 E×≥\|R\|⁴/(p−1) 得 \|R\|≪N^{(2γ+3−4θ)/(5/2)}。Parseval（模像单射）已有 \|R\|≪N^{γ+1−2θ}。两指数差 (1+2θ−γ)/5≥0 正好来自原定理适用条件 γ≤1+2θ。故直接组合从不优于 Parseval。在 R=N³ 素数池，θ\<1 时原定理条件也不满足。点—平面关联的证明构件仍可在获得独立更强乘法能量下界后重新审计。  
若 \|R\_{N^θ}\|≪pN^{-b}，对应幅值层八阶矩贡献 N^{8θ−b}，需 b\>8θ−6；最终 N⁵ 需 b≥8θ−5。θ=3/4,4/5,5/6,9/10,1 对应最低节省阈值 0,2/5,2/3,6/5,2；最终阈值 1,7/5,5/3,11/5,3。Parseval 仅有 b≥2θ−1。  
旧审计其它候选：Shkredov https\://arxiv.org/abs/2412.11368 的小差集/Bohr 结构工具（条件 100K²d≤1；p≈N²,K≈N 时失败）；Brandes–Chen–Shparlinski https\://arxiv.org/abs/2303.11913 的完整区间有理逼近（阈值 M^{3/4}=N^{3/2}\>N）；均未在本次重新核验正文，不作为新证明依据。

三、严格单素数反例  
M=N²。任意 p\>N，将 M 个 P(x)/p mod 1 的相位分到 N 个长度 1/N 的弧中。取某弧内 N 个真实整数端点组成 A。对 1≤a≤floor(N/6)，相位仍位于长度≤1/6 圆周的弧中。旋转中心，实部≥cos(π/6)N，故 \|T\_{P,p}(a)\|≥√3 N/2，非零八阶矩 ≥ cN⁹/p。p≈N^γ 时下界 N^{9−γ}。γ≤3 时不可能对所有单 p、所有 A 证明 N^{6−δ} 的一致界。A 可依赖 p，因此不否定固定 A 的全素数池平均。  
P=X³,p≡2 mod3 的显式构造 A={k^{(2p−1)/3} mod p:1≤k≤N}，取正整数代表。因 3\*(2p−1)/3≡1 mod(p−1)，其模立方像恰为 \[1,N\]。p≈N² 时符合临界稀疏度；p\>4N 时四重卷积支撑 O(N)、质量 N⁴、最大值≤N³，故模八阶矩 Θ(N⁷)。实际 Python 复现见第八节。真实端点保留，但未要求冻结块短窗，不可将反例直接移植 Track B。

四、全增长素数池归约（SESSION\_SYNC 已记录，不是新进展）  
X=N^γ, γ\>0 固定，素数池 P\_X=\[X,2X\]（可限制 p≡2 mod3）。设 J\_{s,p}=(1/p)Σ\_a\|T\_{P,p}(a)\|^{2s}。正交性计数 Δ=ΣP(x\_i)−ΣP(y\_i)≡0 mod p。Δ=0 贡献所有素数；非零 Δ 有 \|Δ\|≪\_P M³，故至多 O\_{P,γ}(1) 个池中素因子。利用池大小 ≍X/log X 得  
E\_s ≤ avg\_p J\_{s,p} ≤ E\_s+O\_{P,γ}(N^{2s}log X/X).  
剔除零频率 N^{2s}/p 后，avg\_p(1/p)Σ\_{a≠0}\|T\|^{2s}=E\_s+O\_{P,γ}(N^{2s−γ}log N)。  
s=2,γ≥2 时 avg J\_2≪M^εN²；因为 \|T\|≤N^{3/4} 时 \|T\|⁸≤N³\|T\|⁴，低幅值区间贡献≪M^εN⁵。  
定义 H\_X=avg\_p(1/p)Σ\_{a≠0,\|T\|\>N^{3/4}}\|T\|⁸。E4≪M^εN⁵+H\_X+N^{8−γ+o(1)}。γ=2 时转移误差指数6，γ=9/4 时23/4，γ=5/2 时11/2，γ=3 时5。要 H\_X≪M^εN^{6−δ} 仍需新的跨素数高谱尾部排斥定理，不能将归约当成突破。  
仅记录上一轮 L0 冻结尺度类比，不启动 Track B：S≈N^{5/3}，∥r∥²₂≪M^εS 时 avg 非零四阶矩=E(r)+O(S⁴log X/X)。X≈N^{503/300} 给 20/3−503/300=1497/300=4.99；平均二阶矩≪M^εS；\|r̂\|≤N^{3/2} 的四阶矩贡献≪M^εN^{14/3}。不宣称这是新定理或替代 L1。

五、最值得保留的 lucky pairs 固定序号跨度接口（修正后的完整条件性证明）  
外部原始论文 Peter J. Bradshaw, Brandon Hanson, Misha Rudnev, Higher convexity and iterated second moment estimates, https\://arxiv.org/pdf/2104.11330，2021首稿。本次重新打开正文核查 Theorem 1.3、Proposition 3.1、Lemma 3.1 及 §4：四个 2-convex N 点集合有 T≲N^{4+24/13}=N^{76/13}，富和集界 N⁴E\_{s−1}/r^{7/3}。PDF 页面截图尝试失败，文本已核验。Proposition 3.1 的 rank partition 部分不依赖离散凸性：r-rich 四项和有 ≫r 个表示对，每坐标的秩差 O(Nr^{-1/3})。凸性用于后续差分能量估计。上一轮 Jun Ikeda https\://arxiv.org/abs/2508.04480 的 Lemma 3 记录不应被用来将差分集合能量替换成原集合能量，本报告不调用该公式。

定义 a\_1\<…\<a\_N，b\_i=a\_i³，w\_h(t)=\#{i:b\_{i+h}−b\_i=t}，1≤h\<N；w\_{−h}(t)=w\_h(−t)，w\_0=Nδ\_0。令 L=max\_{h≠0}∥w\_h\*w\_h∥²₂。非零差重数 D≪M^ε，故 ∥w\_h∥²₂≤DN，∥w\_h∥₁≤N。L 为带重数的差分集合能量，不能遗漏权重；它与支撑能量在 M^ε 损失下等价。L≥cN² 由 h=1 的卷积质量和对角线。h 是固定序号跨度，不是固定整数弦长。

令 X\_r={t:r≤r\_4(t)\<2r}，r 足够大时把每一秩轴划分成 q≈c r^{1/3} 个连续区间，每区间长度 O(N/q)，c 为充分小的常数。四维单调对角线覆盖网格，共 O(q³) 条对角线；沿每条对角线坐标区间严格依次增大，Σb\_i=t 最多穿过一格。因此该超平面至多占 r/2 个格子；由鸽巢原理至少 ≫r 个不同表示对同格。小 r 时直接用 r²\|X\_r\|≤O(rN⁴)。令 H=min(N,ceil(CNr^{−1/3}))，每个 lucky pair 都满足 Σ\_j(b\_{i\_j+h\_j}−b\_{i\_j})=0，\|h\_j\|≤H，且并非全部为零。不同 t 的表示对互不重复。  
固定 h 向量，计数等于 w\_{h\_1}\*…\*w\_{h\_4}(0)。  
四个非零位移：Fourier Hölder 给 ≤L；合计 O(H⁴L)。  
三个非零位移：一零位移贡献 N。Cauchy–Schwarz/Hölder 给 \|∫ ŵ\_1 ŵ\_2 ŵ\_3\|≤(DN)^{1/2}L^{1/2}，合计 O(H³D^{1/2}N^{3/2}L^{1/2})。  
两个非零位移：两个零位移贡献 N²，另两项 Cauchy–Schwarz 给 DN；合计 O(H²DN³)。  
一个非零位移不可能求和为零；全零已排除。  
因此  
r\|X\_r\| ≪ H⁴L \+ H³D^{1/2}N^{3/2}L^{1/2} \+ H²DN³.  
H≪Nr^{−1/3}（r≤N³），乘以 r 得  
r²\|X\_r\|≪N⁴Lr^{−1/3}+D^{1/2}N^{9/2}L^{1/2}+DN⁵r^{1/3}.  
又正整数两立方和的有界重数使 r\_4(t)≤D'N²（先固定两项，再对另两项用除数界），故最后一项≪M^εN^{17/3}。对小富度 r≤r0 使用 r²\|X\_r\|≤O(r0N⁴)，大富度用上式，取 r0=L^{3/4}，累加 O(log N) 层（若 r0 超出最大 r，则只有小富度界）。最终得到条件性归约  
E\_{4,X³}(A)≪\_ε M^ε \[N⁴L^{3/4}+N^{9/2}L^{1/2}+N^{17/3}\].  
可附加 N⁵ 无害项。  
若 L≪M^εN^ℓ，则输出指数 max(5,4+3ℓ/4,9/2+ℓ/2,17/3)。  
ℓ=2 →17/3，节省1/3（上一轮漏计零位移的11/2 必须修正）；ℓ=32/13 →76/13，节省2/13；ℓ=5/2 →47/8，节省1/8；ℓ=8/3 →6，恰卡临界。  
新的条件性靶心：sup\_{h≠0}∥w\_h\*w\_h∥²₂≪M^εN^{8/3−η}。若证明，则 δ=min(3η/4,1/6+η/2,1/3)，必要时取更小以吸收 ε。此处只证明条件蕴涵，不宣称所需差分界成立。任意 A 的立方像不必离散凸：A={1,10,11} 时相邻差999、331。未证明其固定秩差集合具有凸性，不能套用凸集能量定理。若能将 B 划分成 K 个 2-convex 子集，则 Minkowski 和 Σ n\_i^{19/26}≤K^{7/26}N^{19/26} 得 E4≲N^{76/13}K^{28/13}；Gate 1 要 K\<N^{1/14−ξ}。无现成分解定理。

六、其它多语种与外部代码审计记录（未重新核验的项目不升级）  
Konyagin–Makarychev–Shparlinski–Vyugin, https\://arxiv.org/abs/1711.05335，2017/2019，Markoff 图及子群方程。上一轮记录 Lemma 2.2–2.3 的完整轨道交叠模型 O(t1t2/p+(t1t2)^{1/3})；本次只重新打开题名摘要，未独立复查精确引理条件，故只作条件指数模型。t\_i≈N^α,p≈N^γ，交叠指数 max(2α−γ,2α/3)，相对节省 min(γ−α,α/3)。若 N^κ 条轨道实际短窗每条仅 N^β 点，需 β\>κ+max(2α−γ,2α/3)。标准模素数轨道不能自动转化为变系数、primitive 整数短窗。Ghosh–Sarnak 标准 Markoff 型轨道数模型 \|k\|^{1/3+ε}（旧引文未重核）：参数高度 N^a、目标 N^u 时至少需 a\<3u；u=19/75 或97/300 对应 a\<19/25 或97/100。变系数 Vieta 变换甚至可能不保持整数性。Chang–Shparlinski https\://arxiv.org/abs/1408.4514 的高维短盒乘积计数（旧引文的变量数门槛 \>50 或 \>82 未重核）不能直接调用到三/四维。  
Booker–Sutherland SumsOfThreeCubes：https\://github.com/AndrewVSutherland/SumsOfThreeCubes，https\://arxiv.org/abs/2007.01209。旧审计记录 admissible.c 的 ccmodp、set\_chi、admissible 及 Algorithm 3.5 立方互反律筛，未在本次重新下载源码。固定 z，x³+y³=k−z³，正整数根可经因式分解枚举，给 r\_3(k)≪M^εN，E3≪M^εN⁴。需要对热门 k 的可接受第三端点 Z\_A(k) 证明 \|Z\_A(k)\|≪M^εN^{1−η}（或有效加权平均）才有节省；算法加速不能充当点数上界。  
libbgs Markoff 图算法 https\://arxiv.org/abs/2401.00630，矩阵 \[\[0,1\],\[-1,x\]\] 的特征值及 p±1 阶数工具只减少遍历成本，不等于短窗点数节省；上一轮源码获取失败。Mathlib https\://leanprover-community.github.io/mathlib4\_docs/Mathlib/Analysis/Fourier/ZMod.html 中 ZMod.dft 接口可形式化模正交性与全素数池归约，未运行 Lean 编译，无新指数。此前俄语文献检索有结果，中/法 HAL/德/日及 Coq/Isabelle/Sage 未找到已经验证的直接桥梁；并非证明它们不存在相关结果。

七、门1–3与五问审计  
Gate 1：Shkredov 直接组合失败；单素数一致大值上界严格反例；全素数池归约及低幅值结论与 SESSION\_SYNC 重复，不算新突破；lucky pairs 条件接口 ℓ\<8/3 有正余量，但未证明该输入；Markoff 模型引理精确假设及窗口移植未核验，不能算通过。  
Gate 2：本轮实际执行下附 Python，逐项复现模立方区间数据，并计算真实整数三次 E3,E4、固定秩差加权最大能量。全为整数或 Fraction，无浮点判等。D 为对称非零差支撑，L=\|D\| 时分别列 E(D),3L²−3L,残余；残余不是 Lean 全过滤后完全非退化计数。AP 仅为数值对照。  
Gate 3：候选秩差归约保留真实三次端点、无需共同窗假设，未偷换为等长物理弦或凸序列；单素数构造保留真实端点但 A 依赖 p；固定 A 跨素数的高谱尾部未解决。Markoff 轨道至稀疏短窗未建立。  
五问：条件性归约给出证明，常数在明确假设内统一；仅核对 L0/dead ends，未对 THEOREMS.json/DEPENDENCIES.json 全量去重；能直接蕴涵 Track A 的 δ，但输入仍未证，不能晋升 verified。当前无无条件新突破。

八、实际执行的 Python 3 代码  
from collections import Counter  
from fractions import Fraction as F  
from random import Random  
from math import isqrt

def conv(a,b,p=None):  
    c=Counter()  
    for x,u in a.items():  
        for y,v in b.items():  
            c\[(x+y)%p if p else x+y\]+=u\*v  
    return c

def energy(a): return sum(v\*v for v in conv(a,a).values())  
def prime(p): return p\>1 and all(p%d for d in range(2,isqrt(p)+1))

print('MODULAR CUBE-INTERVAL TEST: N p E4 nonzero-moment numerator/p L E(D) trivial residual')  
for n,p in \[(16,257),(32,1031),(64,4127),(128,16421)\]:  
    assert prime(p) and p%3==2  
    a=\[pow(k,(2\*p-1)//3,p) for k in range(1,n+1)\]  
    b=Counter(pow(x,3,p) for x in a)  
    assert b==Counter(range(1,n+1))  
    c=conv(b,b,p); c=conv(c,c,p)  
    e=sum(v\*v for v in c.values())  
    d=Counter({(x-y)%p:1 for x in b for y in b if x\!=y})  
    L=len(d); ed=sum(v\*v for v in conv(d,d,p).values()); tr=3\*L\*L-3\*L  
    print(n,p,e,f'{p\*e-n\*\*8}/{p}',L,ed,tr,ed-tr)  
print('TRUE INTEGER CUBES: N family E3 E4 max fixed-index-gap energy L E(D) trivial residual')  
for n in (12,16,24):  
    for name,a in \[('AP',list(range(1,n+1))),('random',sorted(Random(20261201+n).sample(range(1,n\*n+1),n))),('alternating',sorted({i\*n+(i%2) for i in range(1,n+1)}))\]:  
        b=\[x\*\*3 for x in a\]; w=Counter(b); c=conv(w,w); t3=sum(v\*v for v in conv(c,w).values()); t4=sum(v\*v for v in conv(c,c).values())  
        gap=max(energy(Counter(b\[i+h\]-b\[i\] for i in range(n-h))) for h in range(1,n))  
        d=Counter({x-y:1 for x in b for y in b if x\!=y}); L=len(d); ed=energy(d); tr=3\*L\*L-3\*L  
        assert t4\<=n\*n\*t3  
        print(n,name,t3,t4,gap,L,ed,tr,ed-tr)  
print('EXPONENT LEDGER')  
for ell in (F(2),F(32,13),F(5,2),F(8,3)):  
    terms=(F(5),4+3\*ell/4,F(9,2)+ell/2,F(17,3))  
    print('ell',ell,'four-term upper exponent',max(terms),'saving',6-max(terms))  
for g in (F(2),F(5,2),F(3)):  
    print('prime scale',g,'error exponent',8-g,'single-prime lower exponent',9-g)

真实 stdout（进程退出码 0）：  
MODULAR CUBE-INTERVAL TEST: N p E4 nonzero-moment numerator/p L E(D) trivial residual  
16 257 128912240 28835478384/257 30 17170 2610 14560  
32 1031 16478320352 15889636655136/1031 62 155186 11346 143840  
64 4127 2108508564928 8420339870747200/4127 126 1318002 47250 1270752  
128 16421 269866184924032 4359415028599601536/16421 254 10860786 192786 10668000  
TRUE INTEGER CUBES: N family E3 E4 max fixed-index-gap energy L E(D) trivial residual  
12 AP 10326 535132 291 128 188536 48768 139768  
12 random 9120 384660 231 132 123156 51876 71280  
12 alternating 9192 395444 231 132 130484 51876 78608  
16 AP 25666 1971440 595 232 764032 160776 603256  
16 random 22336 1298416 435 240 434160 172080 262080  
16 alternating 22372 1307616 435 240 441056 172080 268976  
24 AP 90276 12773464 1507 540 6283012 873180 5409832  
24 random 77856 7013736 1035 552 2442600 912456 1530144  
24 alternating 80070 7546240 1035 548 2650396 899268 1751128  
EXPONENT LEDGER  
ell 2 four-term upper exponent 17/3 saving 1/3  
ell 32/13 four-term upper exponent 76/13 saving 2/13  
ell 5/2 four-term upper exponent 47/8 saving 1/8  
ell 8/3 four-term upper exponent 6 saving 0  
prime scale 2 error exponent 6 single-prime lower exponent 7  
prime scale 5/2 error exponent 11/2 single-prime lower exponent 13/2  
prime scale 3 error exponent 5 single-prime lower exponent 6

九、最终判决  
优先审计修正后的固定序号跨度 lucky pairs 条件归约。全素数池高幅谱尾部仍开放。没有外部现成定理闭合 FRONTIER，不能合并为 verified。End of Window C Round 1\.  
