Round 1 — Window A / Track A / DSJC 判别式联合筛  
ISO 时间戳：2026-12-01T08:08:28Z（UTC，报告整理及实验回放开始）  
状态：candidate，未证明原目标；提交中央审计。依据 DISPATCH\_HUB Round 1，已读取 BOOTSTRAP\_L0.md、DEAD\_ENDS.md、SESSION\_SYNC\_20261201.md。选择任务 2。未读取 SUBPROBLEM\_FROZEN.md，不使用冻结块、抽象 Sidon/BSG/Bloom 或四维消元。本文同步本窗口上一轮完整实质推导，并附原始代码、已保存的实验记录及本次真实 stdout 回放。原始 77 条记录中包含重复基准，不是 77 个独立集合；较大规模批处理两次超时，未完成记录不纳入。没有声称 DSJC 已证，也没有修改核心数据库。

一、目标与标准化  
设 A⊆\[1,M\]、N=\|A\|、M≍N²，P(X)=aX³+bX²+cX+e，a≠0。B=P(A)，S=B+B，目标 \|\|1\_B\*1\_S\|\|₂²≪\_{P,ε} M^ε N^{4−η}。定义 E\_{j,P}(A)=∫₀¹ \|Σ\_{x∈A}e(αP(x))\|^{2j}dα。  
可先以 −P 替换 P 使 a\>0，令 u=3ax+b，κ=9ac−3b²，F(u)=u³+κu。直接展开得 27a²P(x)=F(u)+C\_P，C\_P=27a²e−9abc+2b³。删除有限个只依赖 P 的异常端点，使 U={3ax+b:x∈A} 为正整数集合、F\>0 且单射。若需恢复原集合，先对去除异常点后的指数和使用 Minkowski，加上 O\_P(1) 项即可；不能将负值相消的零和值直接当作非零除数问题。  
两项和表示函数有界：F(u)+F(v)=(u+v)(u²−uv+v²+κ)，正和值 d 的普通两项和 q=u+v 为 d 的正因子，给定 q,d 后 u,v 至多两个有序解。因此 r\_{B+B}(d)≪\_{P,ε}M^ε（仿射平移后同理），从 1\_S≤r\_{B+B}≪M^ε1\_S 得 \|\|1\_B\*1\_S\|\|₂²≤E₃≪M^ε\|\|1\_B\*1\_S\|\|₂²。此处及下文 ε 可任意缩小吸收有限次损失。  
固定 x₁,x₂,x₃,y∈U，令 d=F(x₁)+F(x₂)+F(x₃)−F(y)。若存在 u,v∈U 使 F(u)+F(v)=d，则 q=u+v∈U+U，q\|d，且  
4d=q³+3q(u−v)²+4κq，  
D=(4d/q−q²−4κ)/3=(u−v)²。  
反过来 D=h²、奇偶满足时 u=(q+h)/2，v=(q−h)/2。须核验 u,v∈U，不能把区间成员资格当作集合成员资格。

二、全局判别式权重  
L=min U，H=max U。候选五元组 z=(x₁,x₂,x₃,y,q) 满足四已知端点两两不同、q∈U+U、d\>0、q\|d、D∈Z\_{\>0}、D≡q² (mod 4)、D≤min(q−2L,2H−q)²；对 z₀∈{x₁,x₂,x₃,y} 要求 D≠(2z₀−q)²。定义 w(k)=\#{z:D=k}、W=Σw(k)、W₂=Σw(k)²。D 的支持高度 X≪\_P M²；四端点固定 d 后，q 只有 τ(d) 个可能，故 W≪M^εN⁴。定义 W\_square=Σ\_{k=h²\>0}w(k)，W\_square\_actual 进一步要求恢复根均属于 U。严格恒等式 E₃^clean=2W\_square\_actual≤2W\_square（六端点全部互异；2 来自余下两个端点排列）。  
重复端点：左右共享端点，消去后是两项和碰撞，贡献≪M^εN³；单侧重复，固定重复端点、该侧其余端点及另一侧一个端点，最后两项和值确定，亦≪M^εN³。因此 E₃≪M^εN³+W\_square。删除异常端点后的证明可按第一节恢复。

三、Gate 1：理想指数及真实消费  
全增长素数池 ℒ={p prime:N≤p≤2N}，K=\|ℒ\|≍N/log N。χ\_p 为 Legendre 符号。C\_{p,p'}=Σ\_k w(k)χ\_p(k)χ\_{p'}(k)，p≠p'。核心候选 DSJC：  
(1/\[K(K−1)\]) Σ\_{p≠p'} C\_{p,p'} ≪\_{P,ε} M^ε N^{4−η}，存在固定 η\>0。  
有符号全池平均，不是逐素数对一致绝对值上界。对正平方 k≤X≪N⁴，池内能整除 k 的素数仅 O\_P(1)，故 Σ\_pχ\_p(k)≥K/2（充分大 N）。非负平方筛：  
W\_square ≤ (4/K²)Σ\_k w(k)(Σ\_pχ\_p(k))²  
≤ 4W/K+(4/K²)Σ\_{p≠p'}C\_{p,p'}。  
对角与非对角的组合整体非负。故 E₃≤O\_{P,ε}(M^εN³)+O(1)\[W/K+K^{-2}Σ\_{p≠p'}C\_{p,p'}\]，采用同一正系数，避免对负非对角项分别使用含糊的大 O。  
W/K≪M^εN³。若 DSJC 成立且 η=1/10，则 E₃≪M^εN^{39/10}，由 \|T\_P1\_A\|≤N 得 E₄≤N²E₃≪M^εN^{59/10}。这只是临界尺度固定幂次节省，不是最终 N⁵。η=1/10 是理想账本试验值，未证明存在任何 η。Gate 1 通过条件性消费，不代表候选成立。

四、无条件模逆元异常净化  
m=pp'。每个 q≤2H≪M，池内整除 q 的素数仅 O\_P(1)。交换求和顺序，对所有 q 与素数对平均，(q,m)\>1 的绝对贡献≤O\_P(W/K)≪M^εN³。主分支 (3q,m)=1，  
χ\_m(D)=χ\_m(3q)χ\_m(4d−q³−4κq)。  
理由：3qD=4d−q³−4κq，χ\_m(3q)²=1。故真正需要在 q\|d 的稀疏整除条件下，跨四个真实三次端点和普通两项和 q，控制如下有符号平均：  
(1/\[K(K−1)\]) Σ\_{p≠p'} Σ\_{z∈𝒟(U), (q,pp')=1} χ\_{pp'}(3q)χ\_{pp'}(4d−q³−4κq) ≪M^εN^{4−η}。  
这就是未证明的核心接口。

五、普通加性大筛尝试及精确障碍  
换池 ℒ\_Z={p prime:Z≤p≤2Z}，K\_Z≍Z/log Z，取 Z 为 N 的固定正幂，平方筛对角 W/K\_Z。  
ŵ(θ)=Σw(k)e(kθ)。对于不同奇素数 p,p'，χ\_m 是本原二次特征，\|τ(χ\_m)\|=√m。Gauss 和展开 C\_{p,p'}=τ(χ\_m)^{-1}Σ\_{a mod m}χ\_m(a)ŵ(a/m)（至多无关单位相位），Cauchy–Schwarz 得 \|C\_{p,p'}\|²≤Σ\_{(a,m)=1}\|ŵ(a/m)\|²。  
这些分数分母≤4Z²，除了有序素数对交换外无重复。加性大筛 Σ\_{p≠p'}\|C\_{p,p'}\|²≪(X+Z⁴)W₂。再用 Cauchy–Schwarz 得平均绝对相关≪(log Z)(√X/Z+Z)√W₂。于是  
E₃≪M^ε\[N³+N⁴/Z+(√X/Z+Z)√W₂\]。  
X≍N⁴ 时最优 Z≍N，误差为 N√W₂。若 W₂≪M^εN^{29/5}，将达到 N^{39/10}；但该统一二阶能量命题是假的。

六、渐近反例（只击穿 W₂ 路线，不击穿原题或 DSJC）  
取 P=X³、U=\[1,n\]，q∈\[n/2,n\] 为素数且 q\>3。取  
x₁∈\[0.59q,0.60q\]，x₂∈\[0.61q,0.62q\]，x₃∈\[0.63q,0.64q\]，y∈\[0.49q,0.50q\]；  
x₁,x₂,x₃≡0 mod 3，y≡−q mod 3。  
四区间不交。由精确有理端点计算，0.557407q³≤d≤0.598823q³，因而 0.409876q²≤D≤0.465098q²（下界采用向下截断，上界向上截断）。若 q\|d，模 3 条件保证 3\|4d/q−q²；q 奇时 D≡q² mod 4。对四个已知端点，(2z₀−q)²≤0.0784q²，因此不会重合。充分大 q 时 D≤(q−2)²，且 2n−q≥q，满足区间界；q∈U+U。  
计数 q\|d：模 q 正交给出 q^{-1}Σ\_{a mod q} S₁(a)S₂(a)S₃(a)overline(S₄(a))。零频率≍q³；对非零 a，由完全三次指数和 Weil 界（q\>3）及区间补全（模 3 等差步长可逆），\|S\_i(a)\|≪√q log q，总误差 O(q²log⁴q)=o(q³)。每个 q 贡献 ≫q³；池内素数数目≍n/log n，故 W≫n⁴/log n。选出的 D 全部位于 O(n²) 个整数中，Cauchy–Schwarz 得 W₂≫n⁶/log²n。  
搬到临界高度：A\_N=N\[1,N\]，M=N²。缩放 x\_i,y,q→N 倍，d→N³d，D→N²D，所有合法条件保留，W₂≫N⁶/log²N，支持高度 X≍N⁴。再取 A\_N'=N\[1,N−1\]∪{N²−1}，全局 gcd=1，但大缩放子集仍保留下界。故任意固定 δ\>0 的统一 W₂≪\_ε M^εN^{6−δ} 不成立（取充分小 ε）。而 √X/Z+Z≥2X^{1/4}≍N，普通大筛预算不可能在此例严格突破 N⁴。此路线终止，不将其包装为可证闭合。  
共同平方缩放对 p∤g 的 χ\_p(g²D)=χ\_p(D)，所以 W₂ 反例并不直接反驳 DSJC。将 D 压成平方自由核后，核 1 的权重就是 W\_square，直接假定该权重能量小会循环论证。

七、Gate 2：原始实验与限制  
精确整数模同余连接、isqrt、位掩码、Legendre 查表；NumPy int64 仅在测试尺度使用，并对 Gram 总绝对量设置 2^62 上界。E₃^clean 用独立的三元组 combinations 枚举计算并断言等于 2W\_square\_actual。对 n≤32 单列 D\_\* 非零差集能量 E(D\_\*)、平凡项 3L\_\*²−3L\_\*、剩余能量。下面是此前保存的 CSV 数据摘录（不是重新冒充 stdout；完整可复现代码附后）。  
case,n,W,E3\_clean,mean\_abs\_C  
interval,48,671736,90864,41885  
high\_interval,48,24,0,26/3  
random\_sparse,48,214410,0,5617/6  
two\_clusters,48,57828,6336,10567/3  
two\_residues\_prime,48,46800,0,925/2  
general\_cubic,48,194220,0,3769/6  
interval,64,2313672,253368,1505884/13  
random\_sparse,64,765798,0,21081/13  
two\_clusters,64,192204,18576,132287/13  
general\_cubic 使用 P=x³+2x²+3x+1，标准化 F=u³+15u。  
额外对抗（case,n,W,W₂,E3\_clean,mean\_abs\_C）：  
interval,48,671736,683322984,90864,41885  
scaled\_interval,48,8798538,3937344948,90864,164558/3  
interval\_plus\_outlier,48,790098,759675996,83448,268807/6  
scaled\_interval\_plus\_outlier,48,8368254,3567806532,83448,305923/6  
taxicab\_dilations,24,53322,983412,432,4888/5  
显式真碰撞族：1³+12³+15³=2³+10³+16³=5104，取互不交的倍数复制。  
非零差集审计 n=32：interval E=26683948,triv=2831436,res=23852512；random\_sparse E=8127456,triv=2949216,res=5178240。  
记录总量：未净化24、净化38、额外15，共77；有限测试没有发现 DSJC 反例，不能验证渐近指数。普通大筛路线有严格渐近反例，已排除。  
八、Gate 3 与五问准入  
结构保真：保留 F(u) 的三次非线性、任意 U 及真实四端点；仅主动放宽恢复根的集合成员资格为区间成员资格，这是上界放宽而非等价；实验另记 actual 并独立校验。所有模异常、重复端点、零判别式处理明确。无条件归约、平方筛、公因子异常消除、普通大筛接口及其反例可供审计；DSJC 是 candidate，非无条件成果。未进行 THEOREMS.json/DEPENDENCIES.json 逐项去重和依赖核验，不能登记 verified。未证明 N^6→N^{6−δ}，未证明 N⁵。最终保留第四节有符号核，普通二阶能量路线禁止重复。  
来源：DISPATCH\_HUB https\://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit  
BOOTSTRAP\_L0.md https\://docs.google.com/document/d/1siWA7\_99MHdIR7QOhVlJIyRFcU98BqSZsO79suJjwDA/edit  
DEAD\_ENDS.md https\://docs.google.com/document/d/1-K\_p4tEUjA4fCaOHI-TRPEUTTx0w7JMm39gcB\_qqj9g/edit  
SESSION\_SYNC\_20261201.md https\://docs.google.com/document/d/1j7OZQMR4gdXF2bWi1lI1ulxN7eb3movnEwe2ReDQjEQ/edit

九、完整原始 Python 源码（四个文件）  
\--- l0\_trackA\_square\_sieve.py \---  
from collections import Counter, defaultdict  
from math import isqrt  
from fractions import Fraction  
import random, csv, argparse, time  
import numpy as np

def primes(lo,hi):  
    return \[p for p in range(max(5,lo),hi+1) if all(p%d for d in range(2,isqrt(p)+1))\]

def trial(A,kappa=0,label=''):  
    A=sorted(set(A)); n=len(A); lo,hi=A\[0\],A\[-1\]  
    V=\[x\*\*3+kappa\*x for x in A\]; assert min(V)\>0 and len(set(V))==n  
    Qs=sorted({x+y for x in A for y in A})  
    C=Counter(x+y for x in V for y in V); D=Counter(x-y for x in V for y in V)  
    cand=Counter(); sq=sq\_actual=zero\_actual=zero\_all=0; aset=set(A)  
    for q in Qs:  
        bound=min(q-2\*lo,2\*hi-q)\*\*2  
        byres=defaultdict(list)  
        for v,w in C.items(): byres\[v%q\].append((v,w))  
        for v,w in D.items():  
            for v0,w0 in byres.get((-v)%q,()):  
                d=v+v0  
                if d\<=0: continue  
                num=4\*(d//q)-q\*q-4\*kappa  
                if num\<0 or num%3: continue  
                disc=num//3  
                if disc\>bound or (disc-q\*q)%4: continue  
                wt=w\*w0  
                if disc==0:  
                    zero\_all+=wt  
                    if q%2==0 and q//2 in aset: zero\_actual+=wt  
                    continue  
                cand\[disc\]+=wt  
                h=isqrt(disc)  
                if h\*h==disc:  
                    sq+=wt  
                    if (q-h)%2==0 and (q-h)//2 in aset and (q+h)//2 in aset: sq\_actual+=wt  
    triple=Counter(x+y+z for x in V for y in V for z in V)  
    E3=sum(v\*v for v in triple.values())  
    mixed=Counter(x+s for x in V for s in C); mix=sum(v\*v for v in mixed.values())  
    assert E3==2\*sq\_actual+zero\_actual, (label,E3,sq\_actual,zero\_actual)  
    trivial=6\*n\*\*3-9\*n\*n+4\*n  
    ps=primes(n,2\*n); K=len(ps)  
    vals=np.array(list(cand),dtype=np.int64); weights=np.array(list(cand.values()),dtype=np.int64)  
    assert sum(cand.values())\*K\*K\<2\*\*62  
    chi=\[\]  
    for p in ps:  
        lut=np.full(p,-1,dtype=np.int64); lut\[0\]=0  
        for r in range(1,p): lut\[r\*r%p\]=1  
        chi.append(lut\[vals%p\])  
    Cmat=np.array(chi,dtype=np.int64); gram=(Cmat\*weights)@Cmat.T  
    off=int(gram.sum()-np.trace(gram)); absoff=int(np.abs(gram-np.diag(np.diag(gram))).sum()); diagonal=int(np.trace(gram))  
    mx=max((abs(int(gram\[i,j\])) for i in range(K) for j in range(K) if i\!=j),default=0)  
    L=len(D)-1; eD=trivD=resD=''  
    if n\<=32:  
        dd=np.array(\[d for d in D if d\],dtype=np.int64)  
        sums=(dd\[:,None\]+dd\[None,:\]).ravel(); \_,counts=np.unique(sums,return\_counts=True)  
        eD=int(counts@counts); trivD=3\*L\*L-3\*L; resD=eD-trivD  
        assert resD\>=0  
    return dict(case=label,n=n,lo=lo,hi=hi,kappa=kappa,K=K,W=sum(cand.values()),W\_zero=zero\_all,unique\_discs=len(cand),square=sq,square\_actual=sq\_actual,zero\_actual=zero\_actual,E3=E3,E3\_trivial=trivial,E3\_nontrivial=E3-trivial,mixed=mix,off\_num=off,abs\_off\_num=absoff,off\_den=K\*(K-1),diagonal=diagonal,max\_abs\_off=mx,L=L,E\_D=eD,E\_D\_trivial=trivD,E\_D\_residual=resD)

def cases(n):  
    rng=random.Random(3271+n); M=n\*n  
    yield list(range(1,n+1)),0,'interval'  
    yield \[1+i\*n for i in range(n)\],0,'full\_span\_AP'  
    yield list(range(M-n+1,M+1)),0,'high\_interval'  
    yield rng.sample(range(1,M+1),n),0,'random\_sparse'  
    yield list(range(1,n//2+1))+list(range(M-(n-n//2)+1,M+1)),0,'two\_clusters'  
    p=primes(n,2\*n)\[0\]  
    yield \[1+(i//2)\*p+(i%2)\*2 for i in range(n)\],0,'two\_residues\_prime'  
    yield \[i\*i for i in range(1,n+1)\],0,'squares\_input'  
    yield \[3\*x+2 for x in rng.sample(range(1,M+1),n)\],15,'general\_cubic'

def main():  
    ap=argparse.ArgumentParser(); ap.add\_argument('--sizes',default='16,24,32'); ap.add\_argument('--out',default='/mnt/data/l0\_trackA\_square\_sieve.csv'); args=ap.parse\_args()  
    with open(args.out,'w',newline='') as f:  
        writer=None  
        for n in map(int,args.sizes.split(',')):  
            for A,k,l in cases(n):  
                t=time.monotonic(); row=trial(A,k,l)  
                if writer is None: writer=csv.DictWriter(f,fieldnames=list(row));writer.writeheader()  
                writer.writerow(row);f.flush()  
                print(l,n,'W',row\['W'\],'E3',row\['E3'\],'mixed',row\['mixed'\],'sq',row\['square'\],'off',str(Fraction(row\['off\_num'\],row\['off\_den'\])) if row\['off\_den'\] else 'NA','abs',str(Fraction(row\['abs\_off\_num'\],row\['off\_den'\])) if row\['off\_den'\] else 'NA','s',round(time.monotonic()-t,2),flush=True)  
if \_\_name\_\_=='\_\_main\_\_': main()

\--- l0\_trackA\_square\_clean.py \---  
from collections import Counter, defaultdict  
from math import isqrt  
from fractions import Fraction  
from itertools import combinations  
import random, csv, time, argparse  
import numpy as np  
from l0\_trackA\_square\_sieve import primes, cases

def evaluate(A,kappa,label):  
    A=sorted(set(A)); n=len(A); lo,hi=A\[0\],A\[-1\]; V=\[x\*\*3+kappa\*x for x in A\]  
    Qs=sorted({x+y for x in A for y in A}); aset=set(A)  
    pair=\[(V\[i\]+V\[j\],(1\<\<i)\|(1\<\<j),i,j) for i,j in combinations(range(n),2)\]  
    diff=\[(V\[i\]-V\[j\],(1\<\<i)\|(1\<\<j),i,j) for i in range(n) for j in range(n) if i\!=j\]  
    C=Counter(); sq=sq\_actual=0  
    for q in Qs:  
        bound=min(q-2\*lo,2\*hi-q)\*\*2  
        byres=defaultdict(list)  
        for v,mask,i,j in pair: byres\[v%q\].append((v,mask,i,j))  
        special=\[(2\*x-q)\*\*2 for x in A\]  
        for v,mask,i,j in diff:  
            for v0,mask0,k,l in byres.get((-v)%q,()):  
                if mask\&mask0: continue  
                d=v+v0  
                if d\<=0: continue  
                num=4\*(d//q)-q\*q-4\*kappa  
                if num\<=0 or num%3: continue  
                disc=num//3  
                if disc\>bound or (disc-q\*q)%4: continue  
                if disc in (special\[i\],special\[j\],special\[k\],special\[l\]): continue  
                C\[disc\]+=2  
                h=isqrt(disc)  
                if h\*h==disc:  
                    sq+=2  
                    if (q-h)//2 in aset and (q+h)//2 in aset: sq\_actual+=2  
    sums=defaultdict(list)  
    for i,j,k in combinations(range(n),3): sums\[V\[i\]+V\[j\]+V\[k\]\].append((1\<\<i)\|(1\<\<j)\|(1\<\<k))  
    cleanE3=72\*sum(1 for masks in sums.values() for m1,m2 in combinations(masks,2) if not m1\&m2)  
    assert cleanE3==2\*sq\_actual,(label,n,cleanE3,sq\_actual)  
    ps=primes(n,2\*n); K=len(ps)  
    vals=np.array(list(C),dtype=np.int64); weights=np.array(list(C.values()),dtype=np.int64)  
    assert sum(C.values())\*K\*K\<2\*\*62  
    chi=\[\]  
    for p in ps:  
        lut=np.full(p,-1,dtype=np.int64);lut\[0\]=0  
        for r in range(1,p):lut\[r\*r%p\]=1  
        chi.append(lut\[vals%p\])  
    mat=np.array(chi,dtype=np.int64);gram=(mat\*weights)@mat.T  
    off=int(gram.sum()-np.trace(gram));abs\_off=int(np.abs(gram-np.diag(np.diag(gram))).sum())  
    max\_off=max((abs(int(gram\[i,j\])) for i in range(K) for j in range(K) if i\!=j),default=0)  
    assert Fraction(4)-1\<Fraction(39,10)\<4  
    return dict(case=label,n=n,lo=lo,hi=hi,kappa=kappa,K=K,W=sum(C.values()),unique\_discs=len(C),W2=sum(v\*v for v in C.values()),D\_max=max(C,default=0),square=sq,square\_actual=sq\_actual,E3\_six\_distinct=cleanE3,off\_num=off,abs\_off\_num=abs\_off,off\_den=K\*(K-1),diagonal=int(np.trace(gram)),max\_abs\_off=max\_off)

def main():  
    ap=argparse.ArgumentParser();ap.add\_argument('--sizes',default='16,24,32,48,64');ap.add\_argument('--out',default='/mnt/data/l0\_trackA\_square\_clean.csv');args=ap.parse\_args()  
    with open(args.out,'w',newline='') as f:  
        writer=None  
        for n in map(int,args.sizes.split(',')):  
            for A,k,l in cases(n):  
                t=time.monotonic();row=evaluate(A,k,l)  
                if writer is None:writer=csv.DictWriter(f,fieldnames=list(row));writer.writeheader()  
                writer.writerow(row);f.flush()  
                print(l,n,'W',row\['W'\],'six',row\['E3\_six\_distinct'\],'squares',row\['square'\],'off',str(Fraction(row\['off\_num'\],row\['off\_den'\])),'abs',str(Fraction(row\['abs\_off\_num'\],row\['off\_den'\])),'s',round(time.monotonic()-t,2),flush=True)  
if \_\_name\_\_=='\_\_main\_\_':main()

\--- l0\_trackA\_square\_extra.py \---  
from l0\_trackA\_square\_clean import evaluate  
from l0\_trackA\_square\_sieve import cases  
from fractions import Fraction  
import csv, random, time

def family(n):  
    yield list(range(1,n+1)),0,'interval'  
    yield \[n\*x for x in range(1,n+1)\],0,'scaled\_interval'  
    yield list(range(1,n))+\[n\*n\],0,'interval\_plus\_outlier'  
    yield \[n\*x for x in range(1,n)\]+\[n\*n-1\],0,'scaled\_interval\_plus\_outlier'  
    rng=random.Random(3271+n)  
    yield rng.sample(range(1,n\*n+1),n),0,'random\_sparse'  
    if n%6==0:  
        A=\[\]; k=1  
        while len(A)\<n:  
            B=\[k\*x for x in (1,2,10,12,15,16)\]  
            if not set(A).intersection(B): A+=B  
            k+=1  
        assert len(A)==n and max(A)\<=n\*n  
        yield A,0,'taxicab\_dilations'  
with open('/mnt/data/l0\_trackA\_square\_extra.csv','w',newline='') as f:  
    wr=None  
    for n in (24,32,48):  
        for A,k,l in family(n):  
            t=time.monotonic();r=evaluate(A,k,l)  
            if wr is None:wr=csv.DictWriter(f,fieldnames=list(r));wr.writeheader()  
            wr.writerow(r);f.flush()  
            print(l,n,'W',r\['W'\],'W2',r\['W2'\],'Dmax',r\['D\_max'\],'six',r\['E3\_six\_distinct'\],'abs',str(Fraction(r\['abs\_off\_num'\],r\['off\_den'\])),'s',round(time.monotonic()-t,2),flush=True)

\--- l0\_trackA\_square\_ledger.py \---  
from fractions import Fraction as F  
eta=F(1,10)  
prime=F(1)  
W=F(4)  
diag=W-prime  
cor=F(4)-eta  
assert diag\<cor\<4  
E3=max(F(3),diag,cor)  
E4=E3+2  
assert E4==F(59,10)\<6  
assert (F(58,10)/2)+1==F(39,10)  
assert F(6)/2+1==4  
print('diagonal',diag,'E3',E3,'E4',E4,'large\_sieve\_tau',F(58,10))

十、本次实际回放 stdout（原始工具输出，退出码0）  
执行：  
cd /mnt/data  
python l0\_trackA\_square\_ledger.py  
python l0\_trackA\_square\_clean.py \--sizes 16,24 \--out /tmp/l0\_replay.csv  
python l0\_trackA\_square\_sieve.py \--sizes 16 \--out /tmp/l0\_replay\_sieve.csv  
stdout:  
diagonal 3 E3 39/10 E4 59/10 large\_sieve\_tau 29/5  
interval 16 W 3792 six 936 squares 468 off 630 abs 630 s 0.01  
full\_span\_AP 16 W 600 six 0 squares 0 off \-162/5 abs 348/5 s 0.01  
high\_interval 16 W 0 six 0 squares 0 off 0 abs 0 s 0.0  
random\_sparse 16 W 2442 six 0 squares 12 off \-123/5 abs 411/5 s 0.01  
two\_clusters 16 W 354 six 0 squares 0 off \-84/5 abs 222/5 s 0.01  
two\_residues\_prime 16 W 918 six 0 squares 18 off 24/5 abs 396/5 s 0.01  
squares\_input 16 W 1812 six 0 squares 18 off \-186/5 abs 60 s 0.02  
general\_cubic 16 W 1506 six 0 squares 18 off \-336/5 abs 372/5 s 0.01  
interval 24 W 29382 six 6336 squares 3168 off 15884/5 abs 15884/5 s 0.09  
full\_span\_AP 24 W 6492 six 0 squares 24 off \-50 abs 142 s 0.04  
high\_interval 24 W 0 six 0 squares 0 off 0 abs 0 s 0.01  
random\_sparse 24 W 13200 six 0 squares 174 off 12/5 abs 1308/5 s 0.05  
two\_clusters 24 W 2736 six 360 squares 192 off 234 abs 1394/5 s 0.07  
two\_residues\_prime 24 W 4134 six 0 squares 36 off \-28/5 abs 696/5 s 0.03  
squares\_input 24 W 12870 six 72 squares 138 off 10 abs 210 s 0.1  
general\_cubic 24 W 15510 six 0 squares 102 off \-328/5 abs 996/5 s 0.09  
interval 16 W 16660 E3 25666 mixed 6564 sq 12405 off 63243/5 abs 63243/5 s 0.02  
full\_span\_AP 16 W 11554 E3 22336 mixed 6016 sq 10800 off 107499/10 abs 107499/10 s 0.01  
high\_interval 16 W 10800 E3 22336 mixed 6016 sq 10800 off 10800 abs 10800 s 0.01  
random\_sparse 16 W 16077 E3 22336 mixed 6016 sq 11016 off 49824/5 abs 49824/5 s 0.02  
two\_clusters 16 W 11361 E3 22372 mixed 6028 sq 10821 off 50832/5 abs 50832/5 s 0.02  
two\_residues\_prime 16 W 12536 E3 22336 mixed 6016 sq 10821 off 8545 abs 8545 s 0.02  
squares\_input 16 W 14175 E3 22336 mixed 6016 sq 10824 off 48741/5 abs 48741/5 s 0.03  
general\_cubic 16 W 13829 E3 22336 mixed 6016 sq 10824 off 99741/10 abs 99741/10 s 0.01  
\--- END STDOUT \---  
报告结束。等待审计，不宣称无条件突破。  
