Window C — Round 2 — 2026-12-01T16:25:04+08:00  
状态：candidate；无原始一般稀疏八阶矩的无条件新幂次节省。提交中央独立审计。

1\. 调度与边界  
实际读取 DISPATCH\_HUB Round 2、BOOTSTRAP\_L0.md、DEAD\_ENDS.md（含新增17–20）、SESSION\_SYNC\_20261201.md（含 Round 1 晋升记录），并读取 Window A 的 Round 1 输出中 DSJC 的精确五元组定义。未读取冻结块 L1；未检索两座自有 GitHub 仓库；未重复 Shkredov 2018、普通 W₂ 大筛或已排除论文的直推。仅使用外部公开正文（HTML）、外部 Sage 源码及独立整数计算。目标锁定：A⊂\[1,M\]∩Z，N=\|A\|，M≈N²，P=X³ 或固定三次；E4≪M^ε N⁵，最低门1为 E4≪M^εN^{6−δ}。本轮分别审计固定序号跨度差分能量和 DSJC。当前 RankGap 归约已获 Round 1 中央审计通过，不重复申报。

2\. 路线一：固定序号跨度的实际弦长分层  
2.1 外部文献 Bradshaw, Growth in Sumsets of Higher Convex Functions，Combinatorica 43 (2023), 769–789，2021预印本 arXiv:2111.03586。  
正文：https\://link.springer.com/article/10.1007/s00493-023-00035-6  
实际核查 Lemma 2.1–2.3 及 Theorem 1.2。Lemma 2.1 用积分 Δ\_d f(x)=∫\_x^{x+d}f'(y)dy 说明固定正实位移 d 的差分将 k-凸降为 (k−1)-凸。Lemma 2.2 用 f(s)+Δ\_d f(S\_-)⊂(f(s),f(s+d)\] 实现不交区间装箱；d 要固定，且在常用装箱中受最小相邻距离控制。Lemma 2.3 通过 A+A−A 中区间点数控制实际差值的排序，而不是把序号差当成实际差。Theorem 1.2 给 \|2^k f(A)−(2^k−1)f(A)\| ≫\_k \|A\|^{k+1}K^{−(2^{k+1}−k−2)}，条件 \|A+A−A\|≤K\|A\|。  
在 k=2 时指数为 N³/K⁴；K≈N 的一般稀疏输入使之失去任何非平凡下界，而且这是和差集下界，不是 L 的上界。不能用 Cauchy–Schwarz 反向得到能量上界。差分函数对固定 d 有凸性，但任意序号位移 h 对应 d\_i=a\_{i+h}−a\_i，通常不是常数。原证明的固定 d 装箱注入没有跨 d\_i 一致性。因此文献本身不通过 Gate 1，保留以下真实整数部分接口而非完整定理。

2.2 独立引理：加权实际弦长多样性预算。  
设 a\_1\<…\<a\_N，h∈\[1,N−1\]，n\_h=N−h，g\_i=a\_{i+h}−a\_i，w\_h(t)=\#{i:a\_{i+h}³−a\_i³=t}。按实际弦长 g 分为 w\_{h,g}，记 n\_g=Σ\_t w\_{h,g}(t)，K\_h=\#{g:n\_g\>0}。  
固定 g，t=f\_g(x)=3gx²+3g²x+g³。f\_g 在正整数上严格递增；不同 x,y 的非零差值  
f\_g(x)−f\_g(y)=3g(x−y)(x+y+g)。  
固定非零 k 后，x−y 必为 k/(3g) 的有符号因子，给定该因子即可唯一恢复 x+y+g，因而有 O\_ε(M^ε) 个有序表示，均匀于 1≤g≤M。零差值恰有 n\_g 个。由差值表示能量恒等式得 E(w\_{h,g})≪M^ε n\_g²。  
Fourier L⁴ Minkowski：  
E(w\_h)^{1/4}≤Σ\_g E(w\_{h,g})^{1/4}≪M^εΣ\_g√n\_g。  
因此  
E(w\_h)≪M^ε(Σ\_g√n\_g)^4≤M^ε K\_h² n\_h².  (R2-L1)  
另由任意非零立方差的除数界，w\_h(t)≤M^ε；于是 E(w\_h)≤M^ε n\_h³。取两者最小。  
令 K\_eff(h)=(Σ\_g√n\_g)^2/n\_h。若 K\_eff(h)≤N^{1/3−ξ} 对所有 h 成立，则 L≤M^εN^{8/3−2ξ}；中央已确认的 LuckyPairs\_RankGap 归约  
E4≪M^ε\[N⁴L^{3/4}+N^{9/2}L^{1/2}+N^{17/3}\]  
给 δ=min(3ξ/2,1/6+ξ,1/3)\>0。这里 ξ\>0 固定，所有 ε 因子通过缩小输入 ε 吸收。若 n\_h≤N^{8/9−ξ}，则无须多样性限制，直接 E(w\_h)≤M^εN^{8/3−3ξ}。  
理想指数：K\_h=N^κ、n\_h≈N 时 E(w\_h)指数 min(3,2+2κ)，κ=0,1/4,1/3,1 分别为2,5/2,8/3,3。故仅当 κ\<1/3 时能突破目标。真实序号结构只给 Σ\_i g\_i≤hM（每个相邻物理间距被覆盖至多 h 次），故 K\_h(K\_h+1)/2≤hM。在 M≈N²、h=1 时仍允许 K\_h≈N。例 a\_i=i(i+1)/2，g\_i=i+1 两两不同，满足 a\_N≤N²，K\_eff(1)=N。这个例子严格否定以普适低弦长多样性作为输入，不否定 L 本身；其差分仍可能低能量。  
本引理不是回归冻结块等长弦路线；它明确保留一般 A 的所有 h 和变化 g，并给出加权分层损失。当前没有证明其充分条件，不能计入全局节省。

2.3 反例：固定秩差序列不能假设只有少量连续单调段。  
取偶数 N≥16，B=N²/2，a\_1=B，相邻实际增量交替 1 与 N/2，全部在 \[1,N²\]。对短弦 g=1，a\_{i+1}³−a\_i³≤3M²；对长弦 g=N/2，下界 3B²N/2\>3M²。故序号差 h=1 的差值交替高低，每个连续单调区间最多两个点，需要 Ω(N) 段。不能以“立方函数三阶导常数”为由假设 h=1 的秩差二阶或三阶差分具有固定符号。该反例仅否定连续单调段分解，并不否定少量不连续子序列的分解（本例两条子序列即可能很好）。也不否定能量界。实际整数测试见第7节。

3\. 路线二：DSJC 精确输入及带符号账本  
采用 Window A 已审计归约：F(u)=u³+κu（由固定三次仿射标准化，去除固定异常端点），U⊂\[1,O\_P(M)\]，F\>0且单射。固定四个真实端点 x₁,x₂,x₃,y，d=F(x₁)+F(x₂)+F(x₃)−F(y)，q∈U+U，q\|d，D=(4d/q−q²−4κ)/3。保留四端点两两不同、d\>0、D\>0整数、D≡q² mod4、D≤min(q−2min U,2max U−q)²，D≠(2z₀−q)²（四个已知端点 z₀）。令 w(D) 为这些五元组权重，W=Σw≪M^εN⁴，W\_square=Σ\_{D正平方}w(D)，actual 再要求恢复 u,v=(q±√D)/2∈U，则 clean E3=2W\_square\_actual。重复端点贡献 O(M^εN³)。这些是已审计项目接口，不声称新发现。  
素数池 p∈\[N,2N\]，K≈N/log N，m=pp'。对 (3q,m)=1，χ\_m(D)=χ\_m(3q)χ\_m(4d−q³−4κq)。删除 p\|q 或 p'\|q 的平均损失 O(W/K)=N^{3+o(1)}。目标有符号平均 DSJC≪M^εN^{4−η}；则 E3≪M^ε(N³+N^{4−η})、E4≤N²E3。门1需 η\>0，非对角项不得换成无符号“随机抵消”。  
直接恒等式：对每个 D，令 S\_D=Σ\_pχ\_p(D)，Z\_D=Σ\_pχ\_p(D)²，则其有序不同素数对平均 (S\_D²−Z\_D)/(K(K−1))。对所有 D 最小值≥−1/(K−1)，对 D 为正平方且 D≪M²，池内整除 D 的素数 O(1)，其平均=1−O(1/K)。因此 DSJC ≥ (1−O(1/K))W\_square−O(W/K)，去掉 q 模异常后仍只损失 O(W/K)。这说明仅证明所有非平方 D 的跨素数符号平均小，至多将 DSJC 缩为 W\_square 加小误差；不会自动控制正平方质量。用“平方自由核1权重小”作假设会循环论证。下面不重复普通 W₂ 大筛。

4\. 外部文献：二次特征、模数相关性、可用构件  
4.1 Bonolis–Pierce, Application of a polynomial sieve: beyond separation of variables，2024发表，最新版含勘误。  
https\://arxiv.org/html/2209.02494v3  
核查 Proposition 4.2、§5 (5.2)–(5.4) 及 appended correction。Prop 4.2 对好约化的光滑射影超曲面给完全 Fourier 核：零型 O(p^{n−1/2})，好型 O(p^{n/2})，坏型 O(p^{(n+1)/2})；借助切超平面奇异维数和有限域点计数控制坏频。§5 先对 p,p' 的 CRT 核做 Poisson，再依赖平滑全盒权重 W(x)=w(x/B) 的快速 Fourier 衰减，处理 bad-bad 等层。该快速衰减是稀疏任意集合指标不具备的关键结构，而不是单纯 Weil 常数问题。  
最新版勘误将 Theorem 1.1 改为 B^{n−1+1/(n+1)} (log B)^{n/(n+1)} (log\|\|F\|\|)^{h(n)}；明确旧 Lemma 2.1 存在缺口，正确版本额外限制 y 的高度。这些对多变参数应用必须保留。即使假设固定 q 后能符合 n=4 的光滑齐次全盒定理（实际 DSJC 尚未验证），B=M≈N² 给 N^{32/5}=N^{6.4}，超过 N⁴ 门1线12/5，且尚未累计 q。更根本的是 DSJC 的 q\|d、四端点成员资格及判别式过滤是非平滑权重，不可把完整盒的符号抵消转给子集。结论：保留 CRT+坏频分层构件，不通过 Gate 1。

4.2 Rena Chu, Estimates for short character sums evaluated at homogeneous polynomials，2025。  
https\://arxiv.org/html/2501.12325v2  
核查 Theorem 1.1、Corollary 1.2、Theorem 1.3、§6/Proposition 6.7 的递归逻辑。定理输入 n 变量 n 次齐次多项式在代数闭包中分解为 n 个线性无关线性因子，完整盒边长 H\_i，H\_min≤p^{1/2}，r\>n。字符和上界 ∏H\_i · H\_min^{−n/r} p^{n(r+n)/(4r²)+ε}。以 H\_min=p^{1/4+κ₀}，形式节省指数 nκ₀/r−n²/(4r²)\>0 当 r\>n/(4κ₀)。内部乘法能量 Theorem 1.3 在 H\_i∼H≤√p 的盒上给 E≪H^{2n}p^ε，利用格点、较小盒或降维递归。  
DSJC 固定 q 后的判别式多项式 4(Σ F(x\_i)−F(y))−q³−4κq 既不满足上述齐次可分解形式，又不是完整短盒，且模数是 pp' 而非单 p。即便理想把单个 prime 的盒节省记作 p^{−σ}，也没有合法方法把该结果传给任意稀疏四变量乘积上的带约束 Jacobi 符号。门1不能计入 σ。

4.3 Blomer–Pascadi, Bilinear forms with Kloosterman sums via quadratic characters，2026-07-27。  
https\://arxiv.org/html/2607.24311  
核查 Theorem 1.1、Lemma 3.3 及 §3.3/§5。Theorem 1.1 对模 c、两个长度 ≤H 的整数区间上的任意分离权重 α,β，有 Kloosterman 双线性界  
\|\|α\|\|₂\|\|β\|\|₂ c^{1+o(1)}(H^{1/8}/c^{3/32}+H^{5/16}/c^{3/16}+H^{2/3}/c^{7/18})。  
H=√c 时第一、二项 c^{−1/32}，第三项 c^{−1/18}，故相对于 \|\|α\|\|\|\|β\|\|c 的节省为 c^{−1/32}。在 c≈N² 时是 N^{−1/16}。理想无损归约若存在，可以击穿 DSJC 为 N^{4−1/16}，但不能把定理对象直接替换为 Jacobi 符号核。  
真正值得保留的 Lemma 3.3：对奇平方自由 c、g∈SL₂(Z)，特定非交换字符 χ\_c°(g)=d·( (Tr(g)²−4)/(c/d) )，d=g 的 level 与 c 的 gcd。证明是计算 P¹(F\_p) 上固定点；非标量 g 的固定点方程为二次方程，判别式 Tr(g)²−4。§3.3 用 Hölder 把乘积矩阵变量分组为两个计数问题及两个完整变量的字符和。这里依赖 SL₂ 行列式1及 Kloosterman 矩阵乘积；DSJC 的 D=(4d/q−q²−4κ)/3 并未给出一个保持高度、独立权重和短区间的 SL₂ 乘积模型。不能假设任意 D 可无损写成 Tr²−4，更不能把从 Kloosterman 到 Jacobi 的证明方向倒过来。  
精确可行条件：在 c≈N²，归约额外损失 λ\<1/16，才留 η=1/16−λ；目前没有归约。若四端点先压成两个 pair-sum 坐标，每个通常可有 N² 个值、实际高度 M³≈N⁶，已不同于长度 N 的区间假设。门1：条件理想指数通过，实际结构未通过。

4.4 Cheng–Winterhof, Multiplicative character sums over two classes of subsets of quadratic extensions of finite fields (2025, 中国/奥地利作者)。  
https\://arxiv.org/html/2502.14436  
核查 §2 Lemma 2.1、Corollary 2.2：在 F\_{q^r}（r 偶数）中，要求多项式没有共享共轭根，并有一个适合范数条件的非平凡根重数。完整 F\_q 上相关和 ≤(rD−1)√q；对平移多项式，需根不共轭且某根生成扩域。其结构是子域和坐标限制/固定稀疏位权，不是任意整数稀疏子集，也不是 F\_p×F\_p' 的 CRT 环（没有共同素域）。对 p≈N 的完整单变量，理想 √p 只表示 N^{1/2}，相对 N 的理想节省1/2；对子集选取字符正值可以完全消除该节省。没有从整数整除条件 q\|d 到子域完整和的结构保持，故实际 Gate 1 不通过。

4.5 本轮独立接口：带整除条件的双线性 Jacobi 核，明确其临界瓶颈。  
固定 q、m=pp' 且 (6q,m)=1。写 c=F(x₁)+F(x₂)=q i+r，v=F(x₃)−F(y)=q j−r（r∈\[0,q−1\]），则 q\|d 等价于配对余数，d/q=i+j。因 D=(4(i+j)−q²−4κ)/3，若 D 整数，χ\_m(D)=χ\_m(3)χ\_m(4(i+j)−q²−4κ)。对暂不施加联合过滤的分离权重，设 f\_r(i),g\_r(j) 为两对端点计数，折叠到 Z/mZ。核 k(t)=χ\_m(4t−q²−4κ) 的非归一化 DFT 对单位频率模长 √m，对非单位频率为0（本原特征 Gauss 和及单位仿射变化）。因此  
\|Σ\_{i,j mod m} f\_r(i)g\_r(j)k(i+j)\|≤√m \|\|f\_r\|\|₂\|\|g\_r\|\|₂.  
这个二范数算子界可独立证明，不是重复已排除的 W₂ 加性大筛：它固定 q 并保留两对真实端点的余数配对。  
若每个余数类的两边分别有 X,Y 个单位权重、无模折叠碰撞，则相对平凡 XY 的因子 ≤√(m/(XY))。m≈N²，需要 XY\>N^{2+2η} 才节省 N^{−η}。均匀余数理想模型 X≈Y≈N²/q，则因子 ≈q/N；仅 q≤N^{1−η} 有节省。q≈N² 的真实大普通和恰使该机制无效；即便无折叠、无联合过滤都失败。实际四端点互异、D 区间、排除已知端点等过滤会破坏分离权重，且符号和不能通过删过滤直接上界；没有把上述估计冒充完整 DSJC 证明。条件性预算失败，不建议把普通 bilinear Gauss completion 当作全局突破。

对 κ=0 且 p≡2 mod3，x↦x³ 是置换，完整 Σ\_{x mod p}χ\_p(4x³+C)=0 对每个 C 精确成立。若 q 与 m 互素，再按 q\|d 的 x 模 q 根分层，完整周期 qm 上 CRT 也给零。但是原区间 M≈N²、qm 最高 ≈N⁴，且 A 稀疏；完整周期消去不继承给任意真实 A。Python 实验对 5,11,17,23,29 及所有 C 确认局部完整零和。不得把该实验作为 DSJC 跨素数平均证明。

5\. 多语种及外部代码的实际覆盖  
搜索了俄语 Math-Net 字符和/凸集、中文二次特征和/平方筛、HAL 法语资源、日语 J-STAGE 和英文/德国学派 arXiv。最终取得以上五篇可读正文；俄/法/日检索未取得满足本题输入的新增可核验正文桥梁，不宣称不存在。使用 HTML 正文而非 PDF，未把摘要候选当成成果。  
实际打开 Sage 外部源码 https\://raw.githubusercontent.com/sagemath/sage/develop/src/sage/arith/misc.py 中 legendre\_symbol、jacobi\_symbol、kronecker\_symbol。Legendre 检查奇素数再调用 Kronecker；Jacobi 检查奇分母再委托 Kronecker（源码公开，未在本机安装 Sage）。可作整数符号的独立验证基础，不能提供渐近节省。本轮计算使用 Python pow 模幂 Euler 判据及 Fraction，非 Sage 或浮点 FFT。没有找到已形式化通过门1的外部项目。  
   
6\. 三道门和五问  
Gate 1：条件性 R2-L1 在 K\_eff\<N^{1/3} 有余量；一般 K\_eff=N 反例明确排除无条件低多样性假设。连续单调段假设被真实整数构造否定。DSJC 文献中 Blomer–Pascadi 理想 1/16 有余量但核转换未建立；Bonolis–Pierce/Chu/Cheng–Winterhof 的输入失配或完成损失不通过。双线性 Gauss 接口只在小 q 且分离性、低折叠时有余量。未通过全局门1。  
Gate 2：已实际执行下列整数代码，退出码0；真实 stdout 原样附录。秩差用实际整数三次，D 支撑能量分别给总、3L²−3L、残余。DSJC 用全部有序四端点，严格判别式筛，独立六端点计数 assert clean=2\*actual；有符号平均保留负值。有限测试不证明渐近界；AP 仅作数值对照。  
Gate 3：未将固定序号跨度偷换固定物理弦；未将 DSJC 的任意稀疏输入、联合过滤、q\|d 擅自去掉。中间“无过滤”或“均匀余数”仅明确作为条件性分析。无冻结块输入或虚构区间凸性。  
五问：独立引理、反例和符号核推导给出完整证明；常数在明确整数高度下统一；仅与 L0 和 DEAD\_ENDS 去重，未全量读取 THEOREMS/DEPENDENCIES；条件接口直接连接已审计的 LuckyPairs/DSJC，但输入尚缺。未获无条件 N^{6−δ}，不得升为 verified global breakthrough。建议审计 R2-L1、连续段反例以及固定 q 的核预算；下一轮仅在能处理大 q 联合过滤或跨弦长混合能量时继续，禁止把本轮条件直接当成结论。

7\. 实际执行代码（python /tmp/wc\_round2.py）  
from collections import Counter  
from fractions import Fraction as F  
from itertools import permutations  
from math import isqrt  
from random import Random

def conv(a,b):  
 c=Counter()  
 for x,u in a.items():  
  for y,v in b.items(): c\[x+y\]+=u\*v  
 return c

def en(w): return sum(v\*v for v in conv(w,w).values())  
def prime(p): return p\>=2 and all(p%d for d in range(2,isqrt(p)+1))  
def chi(x,p):  
 a=pow(x%p,(p-1)//2,p)  
 return \-1 if a==p-1 else a

def rank(A):  
 n=len(A); b=\[x\*\*3 for x in A\]; vals=\[\]  
 for h in range(1,n):  
  w=Counter(b\[i+h\]-b\[i\] for i in range(n-h)); vals.append(en(w))  
 d=Counter({x-y:1 for x in b for y in b if x\!=y}); L=len(d); E=en(d); tr=3\*L\*L-3\*L  
 return max(vals),1+vals.index(max(vals)),E,tr,E-tr  
print('rank: n family max\_energy h E(D) trivial residual')  
for n in (12,24,32):  
 B=n\*n//2; a=\[B\]  
 for i in range(n-1): a.append(a\[-1\]+(1 if i%2==0 else n//2))  
 tri=\[i\*(i+1)//2 for i in range(1,n+1)\]  
 for tag,A in \[('alternating',a),('triangular',tri),('random',sorted(Random(n+71).sample(range(1,n\*n+1),n)))\]:  
  assert len(set(A))==n and max(A)\<=n\*n  
  if tag=='alternating':  
   ds=\[y\*\*3-x\*\*3 for x,y in zip(A,A\[1:\])\]  
   assert all((ds\[i+1\]-ds\[i\])\*(ds\[i+2\]-ds\[i+1\])\<0 for i in range(len(ds)-2))  
  print(n,tag,\*rank(A))  
print('DSJC: n family W square actual cleanE3 signed\_avg masked\_avg')  
for n in (8,12,16):  
 for tag,A in \[('interval',list(range(1,n+1))),('random',sorted(Random(31+n).sample(range(1,n\*n+1),n)))\]:  
  aset=set(A); qs={x+y for x in A for y in A}; lo,hi=A\[0\],A\[-1\]; ps=\[p for p in range(n,2\*n+1) if p\>3 and prime(p)\]; K=len(ps); W=Counter(); masked=Counter(); actual=squares=0  
  for x,y,z,t in permutations(A,4):  
   d=x\*\*3+y\*\*3+z\*\*3-t\*\*3  
   if d\<=0: continue  
   for q in qs:  
    if d%q: continue  
    num=4\*(d//q)-q\*q  
    if num\<=0 or num%3: continue  
    D=num//3  
    if (D-q\*q)%4 or D\>min(q-2\*lo,2\*hi-q)\*\*2 or any(D==(2\*v-q)\*\*2 for v in (x,y,z,t)): continue  
    W\[D\]+=1; masked\[q,D\]+=1  
    s=isqrt(D)  
    if s\*s==D:  
     squares+=1  
     if (q-s)//2 in aset and (q+s)//2 in aset: actual+=1  
  off=sum(w\*((sum(chi(D,p) for p in ps))\*\*2-sum(chi(D,p)\*\*2 for p in ps)) for D,w in W.items())  
  moff=sum(w\*((sum(chi(D,p) for p in ps if q%p))\*\*2-sum(chi(D,p)\*\*2 for p in ps if q%p)) for (q,D),w in masked.items())  
  \# Independent ordered triple count with all six endpoints distinct.  
  tr=Counter()  
  from itertools import combinations  
  groups={}  
  for c in combinations(A,3): groups.setdefault(sum(x\*\*3 for x in c),\[\]).append(set(c))  
  clean=36\*sum(1 for g in groups.values() for u in g for v in g if u.isdisjoint(v))  
  assert clean==2\*actual  
  print(n,tag,sum(W.values()),squares,actual,clean,F(off,K\*(K-1)),F(moff,K\*(K-1)))  
print('complete local cancellation for cubic permutation primes')  
for p in (5,11,17,23,29):  
 assert p%3==2  
 s=max(abs(sum(chi(4\*x\*\*3+c,p) for x in range(p))) for c in range(p))  
 assert s==0  
 print(p,s)  
print('ledger: K\_length exponent \-\> rank energy exponent')  
for k in (F(0),F(1,4),F(1,3),F(1)):  
 print(k,min(F(3),2+2\*k),'margin',F(8,3)-min(F(3),2+2\*k))  
print('bilinear Kloosterman normalized saving at c=N^2',F(1,16))

真实 stdout（退出码0）:  
rank: n family max\_energy h E(D) trivial residual  
12 alternating 231 1 123156 51876 71280  
12 triangular 231 1 126036 51876 74160  
12 random 231 1 123156 51876 71280  
24 alternating 1035 1 2452392 912456 1539936  
24 triangular 1035 1 2476872 912456 1564416  
24 random 1035 1 2442888 912456 1530432  
32 alternating 1891 1 8167776 2949216 5218560  
32 triangular 1891 1 8200320 2949216 5251104  
32 random 1891 1 8127456 2949216 5178240  
DSJC: n family W square actual cleanE3 signed\_avg masked\_avg  
8 interval 42 0 0 0 12 12  
8 random 72 6 0 0 12 18  
12 interval 822 180 180 360 219 188  
12 random 438 18 0 0 8 \-2  
16 interval 3792 468 468 936 630 3093/5  
16 random 1596 36 0 0 138/5 123/5  
complete local cancellation for cubic permutation primes  
5 0  
11 0  
17 0  
23 0  
29 0  
ledger: K\_length exponent \-\> rank energy exponent  
0 2 margin 2/3  
1/4 5/2 margin 1/6  
1/3 8/3 margin 0  
1 3 margin \-1/3  
bilinear Kloosterman normalized saving at c=N^2 1/16

Round 2 结论：两条任务均已审计，无无条件桥梁；提交独立审计，不自动更新核心数据库。End of Window C Round 2\.  
