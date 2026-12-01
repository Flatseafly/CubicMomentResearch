Round 1 — Drive Sync \| Window B (Track B, Frozen\_5b31165d)  
ISO timestamp: 2026-12-01T08:09:18Z (2026-12-01T16:09:18+08:00)  
Status: CANDIDATE — partial rigorous interfaces and a relaxation obstruction; main target OPEN. Pending independent audit, no database changes.  
Title: Full-prime-pool dual sixth moment, primitive rational relations, and strengthened common-multiplier spectral windows

0\. Context and scope  
DISPATCH\_HUB assigns Window B the frozen problem 5b31165d and two alternatives. This report selects the first alternative, continuing WindowB\_AffineSpectralWindow. The report is the latest prior chat derivation, synchronized here with explicit proof details and the complete existing Python source and actual stdout (not a test-log entry). The earlier chat could not access the GitHub Raw files; during synchronization the Google Drive copies of DISPATCH\_HUB, BOOTSTRAP\_L0.md, DEAD\_ENDS.md, SESSION\_SYNC\_20261201.md, SUBPROBLEM\_FROZEN.md, and THEOREMS.json have been read. The recorded prior net covering margin is 0.0014 and the common-window Markoff threshold is N^{19/75}. No claim is made that the Drive mirror is independently verified against live GitHub HEAD.  
DEAD\_ENDS excludes single/small pools, ratio pools, pure scalar BSG/lattice models, local-interval sparsity alone, finite-field doubling implying small integer multipliers, and abstract cardinality-only AP extraction. We do not use these as proof routes. The scalar box in section 5 is only an obstruction to a specific NEW strengthened-window implication; the general scalar model obstruction is already recorded, so do not register it as a new original-target counterexample. No Markoff claim or L0 upward return is made.  
Sources: DISPATCH\_HUB https\://docs.google.com/document/d/18O1pqf7EqvEKIcYyLFeX9W50c5wAMqy8WCRB5ifdf9Y/edit  
BOOTSTRAP\_L0 https\://docs.google.com/document/d/1siWA7\_99MHdIR7QOhVlJIyRFcU98BqSZsO79suJjwDA/edit  
DEAD\_ENDS https\://docs.google.com/document/d/1-K\_p4tEUjA4fCaOHI-TRPEUTTx0w7JMm39gcB\_qqj9g/edit  
SESSION\_SYNC https\://docs.google.com/document/d/1j7OZQMR4gdXF2bWi1lI1ulxN7eb3movnEwe2ReDQjEQ/edit  
SUBPROBLEM\_FROZEN https\://docs.google.com/document/d/16ioUsiK0\_Klc1nFPhMy-E\_Ck7P84-Qin3kD5uiymg98/edit  
THEOREMS https\://drive.google.com/file/d/1ifnULu15VTLXhG4RAxEBNtSAIxzAJLPm/view

1\. Frozen scales and high-energy hypothesis  
M ≍ N², B₀=N^{39/20}, H=N^{503/300}, Q≍N^{1/3}, m≍N^{2/3}, S=Qm(m−1)≍N^{5/3}.  
A\_j⊂\[B₀,M\]∩Z disjoint, \|A\_j\|≤m, diam(A\_j)≤H. Let f(d)=Σ\_j \#{(x,y)∈A\_j²:x≠y, x³−y³=d}; s=Σ\_d f(d)≤S. Let n₀=Σ\_j\|A\_j\|≲N and r=n₀δ₀+f. In equal-size normalized case s=S and n₀=N. This distinguishes the repository's off-diagonal r convention from the previous chat's full autocorrelation r; diagonal addition does not affect the critical high-energy hypothesis. All estimates below allow \|A\_j\|≤m. Define e(t)=exp(2πit), \\hat f\_p(a)=Σ\_d f(d)e(ad/p), \\hat r\_p(a)=Σ\_j \|Σ\_{x∈A\_j}e(ax³/p)\|²≥0. The Fourier transform of f is real by symmetry, \\hat f\_p(a)≥−n₀, \|\\hat f\_p(a)\|≤s≤S.  
Prime pool P={p:2H≤p≤4H, p≡2 mod 3}, K=\|P\|≍H/log H. Set δ=1/10000, α=1/1000. Suppose E(r)=\|\|r\*r\|\|₂²≥N^{5−δ}. Using the L⁴ triangle inequality, \|\|\\hat f\|\|₄≥\|\|\\hat r\|\|₄−n₀, so E(f)≳N^{5−δ}. This implication also holds trivially if the original hypothesis is E(f)≥N^{5−δ}.  
Let D=ceil(3M²H), D≍N^{4+503/300}, and 3B₀²≤\|d\|≤D for d∈supp f. For d≠0, choosing h=x−y dividing d and using d=h(3y²+3hy+h²) gives O(1) y per h, hence \|\|f\|\|∞≪\_ε M^ε.  
For every p, the mod-p fourth moment is at least E(f) by nonnegative coefficients and inclusion of exact collisions. The zero-frequency term s⁴/p≲N^{5−1/100}, negligible versus E(f). Thus p^{-1}Σ\_{a≠0}\|\\hat f\_p(a)\|⁴≳N^{5−δ}.  
Average second moment: K^{-1}Σ\_p p^{-1}Σ\_a\|\\hat f\_p(a)\|² \= Σ\_d f(d)² \+ O\_C(S²/K), since each nonzero d−d' of polynomial height has O(1) prime divisors in P. This is ≪\_ε M^ε S; S²/K≍N^{5/3−1/100}log N. By Markov, for ≍K primes, p^{-1}Σ\_a\|\\hat f\_p(a)\|²≤S N^{1/2000} (choose ε small). The low-amplitude part \|\\hat f\|≤S N^{−α} contributes ≤ S³ N^{−2α+1/2000}≍N^{4.9985}, negligible. Negative large frequencies cannot occur because n₀≪S N^{−α}. Therefore at least c p N^{5−δ}/S⁴≍N^{1/100−δ} positive frequencies have \\hat f\_p(a)≥S N^{−α}, on each of these primes.  
Take P'⊂P of size ≍K and exactly L≍N^{1/100−δ}=N^{0.0099} such frequencies Λ'\_p for each p∈P'. Constants may be chosen small enough to make L integral. Define Ω={a/p mod 1:p∈P', a∈Λ'\_p}, T=\|Ω\|=\|P'\|L=N^{1.686566...−o(1)}. Distinct primes give distinct nonzero fractions. This is still a growing full-order pool, not a bounded-prime argument.

2\. Gate 1 and dual sixth moment  
ν(d)=T^{-1}Σ\_{θ∈Ω}e(dθ). Since Σ\_d f(d) Re ν(d)≥S N^{−α}, Jensen (probability weight f/s, or weighted Hölder) gives  
Σ\_d f(d)\|ν(d)\|⁶ ≥ (S N^{−α})⁶/s⁵ ≥ S N^{−6α}.  
Using \|\|f\|\|∞≪M^ε yields  
(3) Σ\_{3B₀²≤\|d\|≤D}\|ν(d)\|⁶ ≫\_ε M^{−ε}N^{2491/1500}, where 2491/1500=1.6606666667.  
Any upper bound with a fixed power saving from this exponent contradicts the high-energy hypothesis (ε chosen sufficiently small).

3\. Primitive rational near-relations: repeated-prime layers  
Use w\_D(d)=(sin(πd/(2D))/(πd/(2D)))², w\_D(0)=1. For \|d\|≤D, w\_D≥4/π². Poisson summation or Fourier series of the triangular kernel gives Σ\_{d∈Z} w\_D(d)e(dθ)=2D(1−2D\|\|θ\|\|)\_+ (for D≥1), nonnegative and supported on \|\|θ\|\|≤1/(2D).  
Let C\_q count ordered sextuples of frequencies a\_i/p\_i∈Ω with exactly q distinct primes satisfying  
(4) \|\|a₁/p₁+a₂/p₂+a₃/p₃−a₄/p₄−a₅/p₅−a₆/p₆\|\|≤1/(2D).  
Then  
(5) Σ\_d w\_D(d)\|ν(d)\|⁶ ≪ D T^{−6} Σ\_{q=1}^6 C\_q.

3.1 q≤3. Denominator divides the product of the distinct primes, at most (4H)³≪D, so the near-relation is exactly zero modulo one. Reduction modulo each distinct prime forces its signed numerator sum to vanish, hence each prime appears at least twice. Fix all but one frequency per prime; the remaining one is uniquely determined. Thus C₁+C₂+C₃≪KL⁵+K²L⁴+K³L³≪T³.  
(6) D T^{−6}(C₁+C₂+C₃)≪N^{18509/30000+o(1)}=N^{0.6169667+o(1)}.

3.2 Primitive slope lemma. Fix all but ℓ singleton-prime frequencies (and fix the slot pattern). Let D₀ be product of fixed distinct primes, P=product of ℓ missing distinct primes, gcd(D₀,P)=1. Fixed signed rational sum is A/D₀. Write the total centered near-relation as n/(D₀P), \|n\|≤D₀P/(2D). Then  
(7) n≡AP mod D₀,  
(8) gcd(n,P)=1 (each missing prime occurs once, and its frequency numerator is nonzero).  
For distinct solutions (P₁,n₁),(P₂,n₂), D₀ divides n₁P₂−n₂P₁; equality of slopes would force identical primitive pairs. Hence distinct slopes n/P differ by at least D₀/(4H)^{2ℓ}. All slopes lie in an interval of length D₀/D. Therefore  
(9) \#{(P,n)}≤1+(4H)^{2ℓ}/D.  
Given P,n, prime factorization determines the missing primes, modulo each missing prime determines the missing numerator uniquely, and ℓ\! accounts for ordering. This is an exact integer fiber bound, not a continuous approximation.

3.3 q=4. At least two singleton primes; leave one free, fix 3 primes and 5 frequencies. Since H²/D=o(1), (9) gives O(1) completions. C₄≪K³L⁵, hence  
(10) D T^{−6}C₄≪N^{19103/30000+o(1)}=N^{0.6367667+o(1)}.

3.4 q=5. Multiplicity type (2,1,1,1,1). Leave two singleton primes free and fix 3 primes and 4 frequencies. (9) gives C₅≪K³L⁴(1+H⁴/D).  
(11) D T^{−6}C₅≪D/(K³L²)+H⁴/(K³L²)≪N^{0.6268667+o(1)}+N^{24853/15000+o(1)}.  
Largest exponent 24853/15000=1.6568667. Net margin against (3): 2491/1500−24853/15000=19/5000=0.0038. Hence  
(12) E(r)≥N^{5−1/10000} ⇒ D T^{−6}C₆≫N^{1.6606667−o(1)}.  
This is a conditional reduction; it does not yet bound C₆ from above. Repeated-prime layers all fall below the necessary dual moment size.

4\. Strengthened WindowB via real cubic endpoints  
4.1 Truncated divisibility count (candidate B\_TruncatedChordDivisibility).  
For 1≤u≤N^C and real J≥1 define F\_u(J)=Σ\_{u\|d,0\<\|d\|≤Ju}f(d).  
Claim  
(13) F\_u(J)≪\_{ε,C}M^ε N\[1+(H²J/B₀²)^{1/3}\].  
Proof: Fix actual endpoint x and g=gcd(x,y), x=gX, y=gY. Let q=u/gcd(u,g³). From u\|x³−y³ we have X³≡Y³ (mod q). For q\>1 the coprimality gcd(X,Y)=1 forces both X,Y units mod q; there are at most O\_ε(M^ε) cube roots of unity ζ modulo q (prime powers and CRT), so Y≡ζX (mod q). For q=1 use the single residue class. Fix x,g,ζ. Candidates y lie in one residue class modulo gq≥u/g², in the same actual block as x. Its physical span H and g\|y give count ≤1+H/g. Also \|x³−y³\|≥3B₀²\|x−y\| and \|d\|≤Ju give \|x−y\|≤Ju/(3B₀²); interval length ≤2Ju/(3B₀²) and effective step gq≥u/g² yield count ≤1+2Jg²/(3B₀²). Consequently  
(14) count≤1+min(H/g,Jg²/B₀²)≤1+(H²J/B₀²)^{1/3},  
using min(A,B)^3≤A²B. Sum over g\|x, roots ζ and all actual endpoints; divisor and unit-root factors are M^{o(1)}, uniformly for polynomial-height u. This proves (13) and retains all block labels, cubic nonlinearity and anchors; no minimum spacing, shared block origin or gcd purification is needed. In particular  
(15) F\_u(2H)≪M^ε N(1+H/B₀^{2/3})≪M^ε N^{413/300}=M^ε S N^{−29/100}.

4.2 Moving affine spectral windows (candidate B\_WideAffineSpectralWindow).  
For p∤u, arbitrary c\_p∈F\_p, W\_p={c\_p+b u^{-1} mod p:1≤b≤R}, with R≤N^{87/200}\<p. Let D\_R(t)=R^{-1}Σ\_{b=1}^R e(bt). For d≠0 and balanced k\_p≡d/u mod p, \|k\_p\|≤p/2≤2H, \|D\_R(k\_p/p)\|≲min(1,2H/(R\|k\_p\|)) (value 1 if k\_p=0). If d−ku≠0 then p\|d−ku can hold for O\_C(1) primes in P for that integer k, because its magnitude is polynomial in N. Summing over \|k\|≤2H and dividing by K gives ≪\_C log²N/R. The only exceptional k is d/u if u\|d and \|d/u\|≤2H. Hence, using the triangle inequality after expanding the window sum and treating d=0 separately,  
(16) (KR)^{-1}Σ\_{p∤u}Σ\_{a∈W\_p}\\hat r\_p(a) ≪ n₀+S log²N/R+Σ\_{u\|d,0\<\|d/u\|≤2H} f(d)min(1,2H/(R\|d/u\|)).  
Apply (13) with J≈H/R and dyadic layers J≈2^j H/R (cap at 2H); since R\<H, J≥1 and the decay 2^{−j} beats growth 2^{j/3}. This last sum is ≪M^ε N\[1+H/(B₀^{2/3}R^{1/3})\]. Thus  
(17) K^{-1}Σ\_{p∤u}Σ\_{a∈W\_p}\\hat r\_p(a)≪\_{ε,C}M^ε\[S+NR+(NH/B₀^{2/3})R^{2/3}\].  
Writing R=N^ρ, the last exponent is 413/300+2ρ/3, ≤5/3 when ρ≤87/200=0.435. Also 1+ρ\<5/3. Hence  
(18) K^{-1}Σ\_{p∤u}Σ\_{a∈W\_p}\\hat r\_p(a)≪\_{ε,C}M^ε S for 1≤R≤N^{87/200}.  
In particular, unlike the previously recorded average R^{-1/4} estimate for R≤N^{1/100}, this gives an O(S) budget for the unnormalized sum per prime even for much longer windows.

4.3 Template covering implication.  
Because \\hat r\_p(a)≥0 at every a and \\hat f\_p(a)≥S N^{−α} on Λ'\_p,  
(19) Σ\_{p∤u}\|Λ'\_p∩W\_p\|≪M^ε K N^α.  
At most O\_C(1) primes divide u; even giving all L frequencies on those primes costs O\_C(L) per template. For ≤N^σ templates of uniformly bounded polynomial height, the fraction of Ω covered is ≪M^ε N^{σ+0.001−0.0099}+O\_C(N^σ/K), so tends to zero if σ\<0.0089 (choose ε small). Prior margin 0.0014 improves to 0.0089; prior length exponent 0.01 improves to 0.435. These are local spectral exclusion gains, not a global energy exponent saving. No inverse theorem forcing such a cover is proved.

5\. Six-distinct-prime barrier and exact relaxation countermodel  
Leaving two free singleton primes in C₆ yields C₆≪K⁴L⁴(1+H⁴/D), hence D T^{−6}C₆≪D/(K²L²)+H⁴/(K²L²)≪N^{3.3335333+o(1)}; deficit 1.6728666 against the required 1.6606667. Mechanical fiber optimization fails. We next test the implication of the new wide-window bound together with shared integer measure, low multiplicity, nonnegative Fourier transform and physical heights. The following is a relaxation only (not a legal cubic extremizer); scalar lattice countermodels were already listed in DEAD\_ENDS, and the specific additional property tested here is the strengthened wide-window budget.

5.1 Integer box. Take equal-size normalized S even, I=ceil(sqrt S)≍N^{5/6}, A=ceil(3B₀²), B=4IA+1. Let D\_box={iA+jB: \|i\|,\|j\|\<I} minus zero. The map is injective by B\>4IA. gcd(A,B)=1. Nonzero \|d\|≥A and \|d\|≪AI²≍N^{167/30}=N^{5.5666667}\<D for large N.  
Define μ(iA+jB)=(I−\|i\|)(I−\|j\|)/I² including zero. \|\|μ\|\|∞=1, \|\|μ\|\|₁=I², and \\hat μ(θ)=I^{-2}\|Σ\_{0≤i,j\<I}e((iA+jB)θ)\|²≥0.

5.2 Symmetric integer rounding. Independently keep each d\>0 with probability μ(d), keeping −d simultaneously. For any fixed θ, the discrepancy from \\widehat{μ−δ₀}(θ) is a sum of independent bounded centered terms, hence Hoeffding bounds its magnitude by O(I sqrt(log N)) with polynomially small exceptional probability. A polynomially fine net of the circle and derivative bound O(D I²) for the difference extend this bound uniformly (choose sufficiently fine net and large constant). At θ=0 the rounded mass differs from I²−1 by O(I sqrt(log N)), and \|S−(I²−1)\|=O(I). Add/delete O(I sqrt(log N)) opposite pairs within D\_box to make mass exactly S, preserving uniform error. There are enough available/selected pairs since D\_box has ≍4I² points. Obtain f̃∈{0,1}, symmetric, mass S, and r̃=Nδ₀+f̃ with \\hat r̃≥N−1−O(I sqrt(log N))\>0 for large N.

5.3 Full pool Bohr spectra. For every p∈P let B\_p={a≠0: \|\|aA/p\|\|≤1/(12I), \|\|aB/p\|\|≤1/(12I)}. Map p residues into (R/Z)², partition into (12I)² equal boxes, and subtract one point from the largest box. This gives \|B\_p\|≥p/(144I²)−1≫N^{1/100} for large N. For d=iA+jB∈D\_box and a∈B\_p, \|\|ad/p\|\|\<1/6, so Re e(ad/p)≥1/2. Thus  
(20) \\hat f̃\_p(a)≥S/2.  
Select L≍N^{0.0099} frequencies per prime.

5.4 Wide-window exclusion still holds. If u\|d and \|d/u\|≤2H for a nonzero supported d, u≥A/(2H)≍N^{667/300}≫I². For any two divisible box points u\|iA+jB and u\|i'A+j'B, gcd(A,B)=1 implies u\|ij'−i'j (multiply and subtract the congruences, then use Bezout). Since \|ij'−i'j\|\<2I²\<u, determinant=0. All such points lie on one rational line through origin; at most O(I) nonzero integer parameter points in the box. Therefore  
(21) F̃\_u(2H)≪I.  
The nonexact-resonance argument (16) applies equally to this measure. Thus K^{-1}Σ\_{p∤u}Σ\_{a∈W\_p}\\hat r̃\_p(a)≪S log²N+NR+IR. When R≤N^{87/200}, NR≤N^{1.435}, IR≤N^{1.2683333}, both below S. Consequently  
(22) K^{-1}Σ\_{p∤u}Σ\_{a∈W\_p}\\hat r̃\_p(a)≪M^ε S.  
The countermodel satisfies the strengthened window exclusion, as well as all the other scalar/Fourier constraints listed above.

5.5 Six distinct primes survive. For Ω from the chosen Bohr sets, Re ν(d)≥1/2 for every d in supp f̃. Therefore Σ\_d w\_D(d)\|ν(d)\|⁶≫S. By (6), (10), (11), repeated prime layers are at most N^{1.6568667+o(1)}, and by (5)  
(23) D T^{−6}C₆≫N^{5/3}.  
The measure itself has critical integer energy: \|supp(f̃\*f̃)\|≪I²≍S by the box sumset, so \|\|f̃\*f̃\|\|₂²≥S⁴/O(S)≫S³≍N⁵. This proves that shared integer measure, height, multiplicity 1, positivity, full pool and even the new wide-window estimate do not suffice to control C₆. Crucial missing property is generation from actual same-block cubic endpoints. This model does not satisfy that property; it is NOT a counterexample to 5b31165d nor to the filtered T46–T50/Thm A system.

6\. Exact integer experiments and gates  
Full original code and verbatim stdout appended in sections 9–10. No reconstructed or invented output. The script uses only Python standard library and exact integer/Fraction arithmetic for equality, CRT, determinant, divisibility, exponents. True finite frozen blocks N=8,27, full pools 6,38, L=2 proxy frequencies, and all ordered near-relations computed by exact rational triple multisets with ordering multiplicities. For N=27, random\_common proxy: C\_q=\[760,253080,6073920,0,0,0\]. Planted CRT adversarial array: C\_q=\[760,253080,6073920,2880,49680,1440\]; exact zeros=\[760,253080,6073920,0,0,0\]. Fibres\_456=\[56,486,14\], max\_fibre=\[1,1,1\]. q=4,5,6 nonzero relations deliberately planted, not only diagonal cases. Two-sided resonance uses x=693, y=630,756, g=63, u=63³, d/u=331,−397 (≤502=2H); 209 multipliers, 836 tests, max\_count=4, max\_gcd=126, max\_class\_size=2. Other tests random common, spread AP, one-prime arc, large gcd; these are legal actual blocks for the tested scales. Integer box finite rounding test N=64, I=31, S=960; 484 multipliers, max resonant count=26; scaled I=3 Bohr test full pool 132 primes, 29952 exact phase checks. Finite check of asymptotic spectral membership is NOT claimed: real-block selection is integer triangular phase proxy; planted arrays are abstract; box test is scaled and finite positivity on the entire circle is proved asymptotically, not certified numerically.  
Gate 1: ideal exponent ledger gives margin 0.0038 for repeated layers; resonance saving 0.29, maximal window exponent 87/200, template margin 0.0089. Main target still FAILS Gate 1 because unrestricted C₆ not controlled.  
Gate 2: exact checks PASS for tested identities, fiber inequalities, resonance counting and abstract-model conditions; all assertions passed. Protocol's full energy/nontrivial residual separation for a candidate \*global\* bound is not established by this script; no global Gate 2 pass claimed.  
Gate 3: (13)–(19) retain same-block cubic endpoints, arbitrary overlapping physical windows, anchors and disjoint A\_j; (6), (10), (11) general rational combinatorics apply to actual extracted Ω without relaxing cubic support in the lower bound. The scalar model deliberately fails full structural fidelity and is used only to refute the stated relaxation implication. Global target has not passed Gate 3\.  
The previous chat stated these as candidate theorems; they are not independently audited or Lean verified. No promotion to verified and no claim of a new global exponent gain.

7\. Next exact remaining target  
C₆^{cubic}(Ω)≪\_ε M^ε N^{6.1034−η}, η\>0, would contradict (12), since  
6.1034=6(503/300+0.0099)−(4+503/300)+5/3−0.006.  
Must exploit simultaneously d=(x−y)(x²+xy+y²) with x,y from actual A\_j, not only the scalar/Fourier interfaces (section 5). No need to repeat single-prime, ≤67-prime, proportional-pool, scalar BSG or abstract AP-cardinality routes. The main E(r)≪M^ε N^{5−δ₀} remains OPEN. No Markoff result claimed.

8\. Five-question admission checklist (pending auditor)  
Mathematical validity: complete proof candidates for primitive fiber bound, truncated divisibility and strengthened windows above, subject to independent verification. Uniformity: constants depend on ε,C and fixed scale constants, arbitrary disjoint A\_j and positions; equal-size examples used only in the relaxation/test. Duplicate check: prior WindowB recorded 0.0014 and R≤N^{0.01}; proposed stronger interface is not the same conclusion. Known scalar model category is already dead, additional wide-window property is the precise obstruction tested here. Dependency: conditional energy→large spectrum→dual sixth moment→six-distinct-prime count; exact truncated divisibility→wide-window budget→complexity exclusion. No claim of closed global target or completed dependency merge. Exponent gain: strict elimination of repeated-prime layers and stronger exclusion; global gain unproved. Keep candidate status until central auditor approves. This report adds proof details and notation clarification to the prior chat, without claiming new experiments beyond the archived actual run.

9\. Complete Python source — trackB\_six\_prime\_check.py  
\#\!/usr/bin/env python3  
"""Track B exact integer/rational checks. Python standard library only.  
Finite spectral selections use an integer triangular-phase proxy, not a  
certification of the asymptotic Fourier threshold. Planted CRT arrays are  
abstract adversarial frequency sets, not genuine high-energy block families.  
"""  
from collections import Counter, defaultdict  
from fractions import Fraction as F  
from itertools import combinations\_with\_replacement  
from math import gcd, isqrt, prod  
from bisect import bisect\_left, bisect\_right  
import random

def iroot(z,b):  
    lo,hi=0,1  
    while hi\*\*b\<=z: hi\*=2  
    while hi-lo\>1:  
        mid=(lo+hi)//2  
        if mid\*\*b\<=z: lo=mid  
        else: hi=mid  
    return lo

def primes(H):  
    return \[p for p in range(2\*H,4\*H+1) if p%3==2 and p\>1  
            and all(p%d for d in range(2,isqrt(p)+1))\]

def blocks(N,H,B,M,mode,P):  
    Q=iroot(N,3); m=Q\*\*2; assert N==Q\*m  
    rng=random.Random(20261201+N)  
    if mode=='random\_common':  
        xs=rng.sample(range(B,B+H+1),N)  
        A=\[xs\[j\*m:(j+1)\*m\] for j in range(Q)\]  
    elif mode=='spread\_AP':  
        A=\[list(range(B+j\*(H+1),B+j\*(H+1)+m)) for j in range(Q)\]  
    elif mode=='one\_prime\_arc':  
        p=P\[len(P)//2\]; A=\[\]  
        for j in range(Q):  
            lo=B+j\*(H+1)  
            A.append(sorted(range(lo,lo+H+1),key=lambda x:(min(x\*\*3%p,(-x\*\*3)%p),x))\[:m\])  
    elif mode=='large\_gcd':  
        step=m; lo=((B+step-1)//step)\*step  
        A=\[\[lo+step\*(j\*m+i) for i in range(m)\] for j in range(Q)\]  
    elif mode=='two\_sided\_resonance':  
        assert N==27  
        \# x=693, y=630 or 756, gcd=63, u=63^3, q=1.  
        special=\[630,693,756\]  
        A=\[special+\[x for x in range(B,B+H+1) if x not in special\]\[:m-3\]\]  
        A.extend(list(range(B+j\*(H+1),B+j\*(H+1)+m)) for j in range(1,Q))  
    else: raise ValueError(mode)  
    assert len(set(sum(A,\[\])))==N  
    assert all(len(a)==m and max(a)-min(a)\<=H for a in A)  
    assert B\<=min(sum(A,\[\])) and max(sum(A,\[\]))\<=M  
    C=\[(j,x,y,x\*\*3-y\*\*3,gcd(x,y)) for j,a in enumerate(A) for x in a for y in a if x\!=y\]  
    f=Counter(d for j,x,y,d,g in C)  
    assert len(C)==Q\*m\*(m-1) and all(d and f\[d\]==f\[-d\] for d in f)  
    return C,f

def resonance(C,H,B,N):  
    \# Check a range of small/large multipliers, including actual chord values,  
    \# cubic gcd factors and u=quadratic chord factor.  
    us={1,N\*N,1\<\<(3\*B\*B-1).bit\_length()}  
    for j,x,y,d,g in C:  
        us.update((abs(d),g\*\*3,x\*x+x\*y+y\*y))  
    checks=0; max\_count=0; max\_gcd=0; max\_group=0  
    for u in sorted(us):  
        for J in (1,max(1,H//8),H,2\*H):  
            groups=defaultdict(list)  
            for j,x,y,d,g in C:  
                if d%u or abs(d)//u\>J: continue  
                q=u//gcd(u,g\*\*3); X=x//g; Y=y//g  
                assert gcd(X,q)==gcd(Y,q)==1  
                zeta=(Y\*pow(X,-1,q))%q if q\>1 else 0  
                assert q==1 or pow(zeta,3,q)==1  
                assert 3\*B\*B\*abs(x-y)\<=abs(d)\<=J\*u  
                assert g\*q\*g\*g\>=u  
                groups\[j,x,g,q,zeta\].append(y)  
                max\_gcd=max(max\_gcd,g)  
            total=0  
            for (j,x,g,q,zeta),ys in groups.items():  
                ys.sort(); c=len(ys); total+=c; max\_group=max(max\_group,c)  
                assert all((y2-y1)%(g\*q)==0 and y2-y1\>=g\*q for y1,y2 in zip(ys,ys\[1:\]))  
                bound=min(F(H,g),F(J\*g\*g,B\*B))  
                assert c-1\<=bound  
                assert (c-1)\*\*3\*B\*B\<=H\*H\*J  
            cap=1+iroot(H\*H\*J//(B\*B),3)  
            assert total\<=len(groups)\*cap  
            assert total==sum(1 for j,x,y,d,g in C if d%u==0 and abs(d)//u\<=J)  
            checks+=1; max\_count=max(max\_count,total)  
    print(f'    resonance: multipliers={len(us)} tests={checks} max\_count={max\_count} max\_gcd={max\_gcd} max\_class\_size={max\_group}',flush=True)

def select(f,P):  
    out={}  
    for p in P:  
        r=Counter()  
        for d,w in f.items(): r\[d%p\]+=w  
        a=max(range(1,p//2+1), key=lambda a:sum(w\*(p-4\*min(a\*d%p,(-a\*d)%p)) for d,w in r.items()))  
        out\[p\]=(a,p-a)  
    return out

def plant(out,P,D):  
    pos=0; planted=\[\]  
    for k,coef in \[(4,(1,1,-1,-1)),(5,(2,1,-1,-1,-1)),(6,(1,1,1,-1,-1,-1))\]:  
        if len(P)-pos\<k: continue  
        pp=P\[pos:pos+k\]; pos+=k; den=prod(pp)  
        if den\<2\*D: continue  
        aa=\[pow(c\*(den//p),-1,p) for p,c in zip(pp,coef)\]  
        for p,a in zip(pp,aa): out\[p\]=(a,p-a)  
        assert sum(F(c\*a,p) for p,c,a in zip(pp,coef,aa))%1==F(1,den)  
        planted.append(k)  
    return planted

def audit(out,D,H):  
    freq=\[(p,a) for p in sorted(out) for a in out\[p\]\]  
    assert all(0\<a\<p for p,a in freq) and len(set(freq))==len(freq)  
    vals=\[F(a,p) for p,a in freq\]; T=len(vals)  
    triples=\[\]  
    for i,j,k in combinations\_with\_replacement(range(T),3):  
        mult=1 if i==k else (3 if i==j or j==k else 6\)  
        triples.append(((vals\[i\]+vals\[j\]+vals\[k\])%1,(i,j,k),mult))  
    triples.sort(); vs=\[x\[0\] for x in triples\]; size=len(vs)  
    w=F(1,2\*D); C=Counter(); Z=Counter(); fibres=defaultdict(set)  
    def check(i,j):  
        v,I,mi=triples\[i\]; z,J,mj=triples\[j\]  
        delta=(v-z)%1  
        if delta\>F(1,2): delta-=1  
        assert abs(delta)\<=w  
        slots=tuple(freq\[k\] for k in I+J); signs=(1,1,1,-1,-1,-1)  
        cnt=Counter(p for p,a in slots); q=len(cnt); weight=mi\*mj\*(1 if i==j else 2\)  
        C\[q\]+=weight  
        if not delta: Z\[q\]+=weight  
        den=prod(cnt); n=delta\*den  
        assert n.denominator==1; n=n.numerator  
        if q\<=3:  
            assert den\<2\*D and n==0  
            assert all(sum(s\*a for s,(pp,a) in zip(signs,slots) if pp==p)%p==0 for p in cnt)  
        else:  
            assert n\!=0  
            singles=sorted(p for p,v in cnt.items() if v==1)  
            ell=1 if q==4 else 2  
            missing=set(singles\[:ell\]); assert len(missing)==ell  
            Pmiss=prod(missing); D0=den//Pmiss  
            key=tuple(None if p in missing else (p,a) for p,a in slots)  
            A=sum(s\*a\*(D0//p) for s,(p,a) in zip(signs,slots) if p not in missing)  
            assert gcd(n,Pmiss)==1 and (n-A\*Pmiss)%D0==0  
            assert 2\*D\*abs(n)\<=D0\*Pmiss  
            fibres\[(q,key,D0)\].add((Pmiss,n))  
    for i,v in enumerate(vs):  
        for j in range(i,bisect\_right(vs,v+w,i,size)): check(i,j)  
    for i in range(bisect\_right(vs,w)):  
        for j in range(bisect\_left(vs,vs\[i\]+1-w),size): check(i,j)  
    maxfib=Counter(); nfib=Counter()  
    for (q,key,D0),points in fibres.items():  
        ell=1 if q==4 else 2  
        pts=sorted(points,key=lambda x:F(x\[1\],x\[0\]))  
        for (P1,n1),(P2,n2) in zip(pts,pts\[1:\]):  
            det=n2\*P1-n1\*P2  
            assert det\>0 and det%D0==0  
        assert len(pts)\<=1+(4\*H)\*\*(2\*ell)//D  
        maxfib\[q\]=max(maxfib\[q\],len(pts)); nfib\[q\]+=1  
    assert sum(C\[q\] for q in (1,2,3))==sum(Z\[q\] for q in (1,2,3))  
    assert sum(Z\[q\] for q in (4,5,6))==0  
    print(f'    T={T} D={D} triple\_multisets={size} ordered\_near\_counts={\[C\[q\] for q in range(1,7)\]}',flush=True)  
    print(f'    exact\_zero\_counts={\[Z\[q\] for q in range(1,7)\]} fibres\_456={\[nfib\[q\] for q in (4,5,6)\]} max\_fibre={\[maxfib\[q\] for q in (4,5,6)\]}',flush=True)  
    return C

def main():  
    h=F(503,300); s=F(5,3); b=F(39,20); alpha=F(1,1000); delta=F(1,10000)  
    l=h-s-delta; d=4+h; threshold=s-6\*alpha  
    rep3=d-3\*(h+l); rep4=d-3\*h-l; rep5=max(d-3\*h-2\*l,h-2\*l)  
    rho=F(87,200); resonance\_exp=1+h-2\*b/3  
    assert max(rep3,rep4,rep5)\<threshold and resonance\_exp+2\*rho/3==s and 1+rho\<s  
    print('exact\_exponents:', 'threshold=',threshold,'q\<=3=',rep3,'q4=',rep4,'q5=',rep5,'margin=',threshold-rep5,'resonance\_exp=',resonance\_exp,'max\_window\_exponent=',rho,flush=True)  
    for N in (8,27):  
        H=iroot(N\*\*503,300); B=iroot(N\*\*39,20)+1; M=4\*N\*N; D=3\*M\*M\*H; P=primes(H)  
        assert P and (4\*H)\*\*3\<2\*D  
        print(f'N={N} H={H} B={B} M={M} full\_pool={len(P)}',flush=True)  
        for mode in ('random\_common','spread\_AP','one\_prime\_arc','large\_gcd'):  
            C,f=blocks(N,H,B,M,mode,P); assert max(map(abs,f))\<=D  
            print(f'  {mode}: S={sum(f.values())}',flush=True)  
            resonance(C,H,B,N)  
            \# Full-pool exhaustive rational near-relation check on two distinct  
            \# actual constructions; the other families test resonance only.  
            if mode in ('random\_common','one\_prime\_arc'): audit(select(f,P),D,H)  
        if N==27:  
            C,f=blocks(N,H,B,M,'two\_sided\_resonance',P)  
            assert {(x,y) for j,x,y,d,g in C if x==693 and g==63 and d%(63\*\*3)==0 and abs(d)//(63\*\*3)\<=2\*H}\>={(693,630),(693,756)}  
            print('  two\_sided\_resonance: exact multi-point gcd class',flush=True)  
            resonance(C,H,B,N)  
        C,f=blocks(N,H,B,M,'random\_common',P); out=select(f,P); planted=plant(out,P,D)  
        print(f'  CRT adversarial arrays, planted\_distinct\_counts={planted}',flush=True)  
        Q=audit(out,D,H); assert all(Q\[q\]\>0 for q in planted)  
    print('ALL CHECKS PASSED',flush=True)

def fake\_box\_check():  
    \# Check full-size integer support/rounding and a scaled Bohr test.  
    \# The finite rounding test does not certify nonnegative Fourier on the  
    \# whole circle; that is an asymptotic concentration argument in the proof.  
    N=64; H=iroot(N\*\*503,300); B=iroot(N\*\*39,20)+1; M=4\*N\*N  
    D=3\*M\*M\*H; Q=iroot(N,3); m=Q\*Q; S=Q\*m\*(m-1)  
    I=isqrt(S-1)+1; A=3\*B\*B; BB=4\*I\*A+1; assert gcd(A,BB)==1  
    coords={i\*A+j\*BB:(i,j) for i in range(1-I,I) for j in range(1-I,I) if i or j}  
    assert len(coords)==(2\*I-1)\*\*2-1  
    assert min(map(abs,coords))\>=3\*B\*B and max(map(abs,coords))\<=D  
    rng=random.Random(20261201)  
    pos=\[d for d in sorted(coords) if d\>0\]  
    picked={d for d in pos if rng.randrange(I\*I)\<(I-abs(coords\[d\]\[0\]))\*(I-abs(coords\[d\]\[1\]))}  
    before=2\*len(picked)  
    while 2\*len(picked)\<S: picked.add(next(d for d in pos if d not in picked))  
    while 2\*len(picked)\>S: picked.remove(min(picked))  
    supp=sorted(picked\|{-d for d in picked}); assert len(supp)==S  
    us={1,A,BB,A//(2\*H),A//H,abs(A+BB)}  
    us.update(abs(d) for d in supp)  
    max\_res=0; tested=0  
    for u in sorted(us):  
        if u\<=0: continue  
        rr=\[coords\[d\] for d in supp if d%u==0 and abs(d)//u\<=2\*H\]  
        if rr:  
            assert u\*2\*H\>=A and u\>2\*(I-1)\*\*2  
            i,j=rr\[0\]  
            assert all((i\*v-j\*w)%u==0 and i\*v-j\*w==0 for w,v in rr)  
            assert len(rr)\<=2\*I-2  
        max\_res=max(max\_res,len(rr)); tested+=1  
    print(f'fake\_integer\_support: N={N} I={I} S={S} before\_adjustment={before} after\_adjustment={len(supp)} min\_height={min(map(abs,supp))} max\_height={max(map(abs,supp))} tested\_multipliers={tested} max\_resonant\_count={max\_res}',flush=True)  
    \# At accessible N the asymptotic p/(144 I^2) lower bound is less than 1\.  
    \# Use I=3 explicitly as a scaled, exact, non-asymptotic Bohr test.  
    I=3; BB=4\*I\*A+1; P=primes(H); lens=\[\]; ntests=0  
    ds=\[i\*A+j\*BB for i in range(1-I,I) for j in range(1-I,I) if i or j\]  
    for p in P:  
        freq=\[a for a in range(1,p) if 12\*I\*min(a\*A%p,(-a\*A)%p)\<=p and 12\*I\*min(a\*BB%p,(-a\*BB)%p)\<=p\]  
        assert len(freq)\>= (p+(12\*I)\*\*2-1)//((12\*I)\*\*2)-1 and freq  
        for a in freq:  
            for d in ds:  
                assert 6\*min(a\*d%p,(-a\*d)%p)\<=p  
                ntests+=1  
        lens.append(len(freq))  
    print(f'fake\_scaled\_bohr: I={I} full\_pool={len(P)} min\_Bp={min(lens)} max\_Bp={max(lens)} exact\_phase\_checks={ntests}',flush=True)  
    print('FAKE MODEL INTEGER CHECKS PASSED (no claim of real cubic endpoints)',flush=True)

if \_\_name\_\_=='\_\_main\_\_':  
    main()  
    fake\_box\_check()  
10\. Actual complete stdout — trackB\_six\_prime\_stdout.txt  
exact\_exponents: threshold= 2491/1500 q\<=3= 18509/30000 q4= 19103/30000 q5= 24853/15000 margin= 19/5000 resonance\_exp= 413/300 max\_window\_exponent= 87/200  
N=8 H=32 B=58 M=256 full\_pool=6  
  random\_common: S=24  
    resonance: multipliers=29 tests=116 max\_count=2 max\_gcd=6 max\_class\_size=1  
    T=12 D=6291456 triple\_multisets=364 ordered\_near\_counts=\[120, 5400, 14400, 0, 0, 0\]  
    exact\_zero\_counts=\[120, 5400, 14400, 0, 0, 0\] fibres\_456=\[0, 0, 0\] max\_fibre=\[0, 0, 0\]  
  spread\_AP: S=24  
    resonance: multipliers=22 tests=88 max\_count=2 max\_gcd=2 max\_class\_size=1  
  one\_prime\_arc: S=24  
    resonance: multipliers=28 tests=112 max\_count=2 max\_gcd=5 max\_class\_size=1  
    T=12 D=6291456 triple\_multisets=364 ordered\_near\_counts=\[120, 5400, 14400, 0, 0, 0\]  
    exact\_zero\_counts=\[120, 5400, 14400, 0, 0, 0\] fibres\_456=\[0, 0, 0\] max\_fibre=\[0, 0, 0\]  
  large\_gcd: S=24  
    resonance: multipliers=29 tests=116 max\_count=2 max\_gcd=12 max\_class\_size=1  
  CRT adversarial arrays, planted\_distinct\_counts=\[4\]  
    T=12 D=6291456 triple\_multisets=364 ordered\_near\_counts=\[120, 5400, 14400, 2880, 2880, 0\]  
    exact\_zero\_counts=\[120, 5400, 14400, 0, 0, 0\] fibres\_456=\[56, 28, 0\] max\_fibre=\[1, 1, 0\]  
N=27 H=251 B=619 M=2916 full\_pool=38  
  random\_common: S=216  
    resonance: multipliers=229 tests=916 max\_count=2 max\_gcd=23 max\_class\_size=1  
    T=76 D=6402801168 triple\_multisets=76076 ordered\_near\_counts=\[760, 253080, 6073920, 0, 0, 0\]  
    exact\_zero\_counts=\[760, 253080, 6073920, 0, 0, 0\] fibres\_456=\[0, 0, 0\] max\_fibre=\[0, 0, 0\]  
  spread\_AP: S=216  
    resonance: multipliers=199 tests=796 max\_count=2 max\_gcd=5 max\_class\_size=1  
  one\_prime\_arc: S=216  
    resonance: multipliers=224 tests=896 max\_count=2 max\_gcd=33 max\_class\_size=1  
    T=76 D=6402801168 triple\_multisets=76076 ordered\_near\_counts=\[760, 253080, 6073920, 0, 0, 0\]  
    exact\_zero\_counts=\[760, 253080, 6073920, 0, 0, 0\] fibres\_456=\[0, 0, 0\] max\_fibre=\[0, 0, 0\]  
  large\_gcd: S=216  
    resonance: multipliers=225 tests=900 max\_count=4 max\_gcd=63 max\_class\_size=1  
  two\_sided\_resonance: exact multi-point gcd class  
    resonance: multipliers=209 tests=836 max\_count=4 max\_gcd=126 max\_class\_size=2  
  CRT adversarial arrays, planted\_distinct\_counts=\[4, 5, 6\]  
    T=76 D=6402801168 triple\_multisets=76076 ordered\_near\_counts=\[760, 253080, 6073920, 2880, 49680, 1440\]  
    exact\_zero\_counts=\[760, 253080, 6073920, 0, 0, 0\] fibres\_456=\[56, 486, 14\] max\_fibre=\[1, 1, 1\]  
ALL CHECKS PASSED  
fake\_integer\_support: N=64 I=31 S=960 before\_adjustment=966 after\_adjustment=960 min\_height=166033935 max\_height=123894522327 tested\_multipliers=484 max\_resonant\_count=26  
fake\_scaled\_bohr: I=3 full\_pool=132 min\_Bp=4 max\_Bp=68 exact\_phase\_checks=29952  
FAKE MODEL INTEGER CHECKS PASSED (no claim of real cubic endpoints)  
END OF WINDOW B ROUND 1 REPORT  
