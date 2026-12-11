# EXPERT\_BRIEF\_GEN3\_R3 — Targeted Expert Consultation Brief

**Snapshot ID**: `CMR-GEN3-R3-20261201` (`revision: 4`)  
**Mode**: `Targeted Expert Mode` (Self-contained brief; do NOT request or load prior 60-round history or unrelated frozen-block subproblems).  
**Status**: Prepared for user-approved invocation. Outputs from this consultation default to `candidate` or `hypothesis` and will be audited by normal Proof Mode windows \+ independent GPT Auditor.

---

## 1\. Formal Target & Stage Milestone

Let \$P(X) \= aX^3 \+ bX^2 \+ cX \+ e \\in \\mathbb Z\[X\]\$ (\$a \\ne 0\$ fixed), \$M \\ge 2\$, and \$A \\subseteq {1, \\dots, M}\$ with \$\|A\| \= N\$.

- **Final Target (`Depth0_h2` / `L-goldbach-cut-5b31165ddb202c44682a5942`)**: \$\$E\_{4,P}(A) := \\int\_0^1 \\left\|\\sum\_{x \\in A} e(\\alpha P(x))\\right\|^8 d\\alpha \\ll\_{P,\\varepsilon} M^\\varepsilon N^5.\$\$  
- **Critical Open Regime**: \$M \\asymp N^2\$ (unconditional Hua/trivial baseline is \$N^6\$; dense \$N \\ge M^{1-\\varepsilon/2}\$ and small-difference \$\|A-A\|\\le M^{\\varepsilon/2}N\$ regimes are already closed).  
- **Stage Milestone**: Any unconditional global power saving \$E\_{4,P}(A) \\ll\_{P,\\varepsilon} M^\\varepsilon N^{6-\\delta}\$ on the full critical regime without extra structural assumptions on \$A\$ (priority threshold \$\\delta \\ge 0.01\$, i.e. \$N^{5.99}\$).

---

## 2\. Already Proved Tools (B1 & B2 — Do NOT Re-Prove)

### 2.1 B1: Cubic AP Preimage Capacity (`WinB_G3R1_CubicAPCapacity`, `math_audited`)

For any finite integer arithmetic progression \$I \= {v \+ qj : 0 \\le j \< L}\$ (\$q \\ne 0\$), \$\$\#{x \\in \[1,M\] \\cap \\mathbb Z : P(x) \\in I} \\ll\_{P,\\varepsilon} M^\\varepsilon L^{1/3},\$\$ uniformly in \$q, v, L\$ (via \$p\$-adic 4-point Lagrange interpolation mod \$p^\\ell\$ with \$\\ell \= \\max(0, \\lceil (k-\\nu)/3 \\rceil)\$, CRT over \$Q\_0 \\gtrsim\_P q^{1/3}\$, and complex-root interval localization). Defining \$\\mathrm{Cap}*{1/3}(S) \= \\inf*{S \\subset \\bigcup I\_i} \\sum\_i \|I\_i\|^{1/3}\$, we have \$\\sum\_{d \\in S} r(d) \\ll\_{P,\\varepsilon} M^\\varepsilon N \\mathrm{Cap}\_{1/3}(S)\$.

### 2.2 B2 & B2′: Difference-Support 3rd-Difference Modular Product Sieve (`WinB_G3R1_ThirdDiffModCubeSieve` & `WinB_G3R2_DifferenceSupportCubeSieve`, `math_audited`)

For any real integer subset \$X \\subseteq \[1,M\]\$, let \$n \= \|X\|\$, \$D\_X \= X \- X\$, \$d \= \|D\_X\|\$, \$T \= \\operatorname{diam}(X) \+ 1\$, \$q \\ge 1\$ arbitrary, \$R \\supseteq P(X) \\bmod q\$, \$B \= \|4R \- 4R\|\$. Then: \$\$n^8 \\ll\_{P,\\varepsilon} d^4 \\left\[n^3 \+ M^\\varepsilon n B (1 \+ T^3/q)\\right\]. \\tag{R2.1}\$\$ Taking \$q \= 1 \+ 16(1+\|a\|+\|b\|+\|c\|+\|e\|)M^3\$ gives the modulus-free integer form (\$V\_j(X) := jP(X) \- jP(X)\$): \$\$n^8 \\ll\_{P,\\varepsilon} d^4 \\left\[n^3 \+ M^\\varepsilon n \|V\_4(X)\|\\right\]. \\tag{R2.2}\$\$ **Proof Sketch**: For \$h,k \\in D\_X\$, let \$c(h,k) \= \#{x : x, x+h, x+k, x+h+k \\in X}\$. Two Cauchy–Schwarz steps give \$C\_2 \= \\sum c(h,k) \\ge n^4/d\$ and \$C\_3 \= \\sum c(h,k)^2 \\ge n^8/d^4\$. Degenerate cubes (\$hkl=0\$) contribute \$\\le 3C\_2 \\le 3n^3\$. Non-degenerate cubes satisfy \$\\Delta\_h\\Delta\_k\\Delta\_l P(x) \= 6ahkl \\in V\_4(X)\$, so \$u \= hkl \\in \[-T^3,T^3\]\\setminus{0}\$ has \$O\_P(1+T^3/q)\$ solutions per residue of \$4R-4R\$, each with \$\\le 4\\tau\_3(\|u\|) \\ll\_\\varepsilon M^\\varepsilon\$ factorizations and \$\\le n\$ basepoints.

---

## 3\. Coupled Two-Parameter Graph Extraction (`WinB_G3R2_CoupledGraphExtraction`, `math_audited`)

Assume the high-energy counter-hypothesis \$E\_{4,P}(A) \\ge N^{6-\\delta}\$ (\$M \\asymp N^2\$, e.g. \$\\delta \= 1/100\$, sufficiently large \$N\$; \$N^{o(1)}\$ absorbs \$M^\\varepsilon\$ and \$\\log N\$).

1. **Difference Support**: Let \$r(v) \= \#{(x,y)\\in A^2 : P(x)-P(y)=v}\$, \$D \= {v \\ne 0 : r(v) \> 0}\$, \$m \= \|D\|\$. Since \$h=x-y \\mid v\$ fixes a quadratic in \$y\$, \$r(v) \\le 4\\tau(\|v\|) \\ll M^\\varepsilon\$ for \$v\\ne 0\$ and \$r(0)\\le 3N\$. Removing \$r(0)\\delta\_0\$ from \$E\_4 \= \|r\*r\|*2^2\$ loses \$\\le N^{2+o(1)} \\ll N^{3-\\delta/2}\$, yielding: \$\$m \= N^{2-o(1)} \\le N^2, \\qquad E(D) \= \\sum\_s r*{D+D}(s)^2 \\ge N^{6-\\delta-o(1)}. \\tag{R2.3}\$\$  
2. **Dyadic Popular Sum Level**: Partition \$r\_{D+D}(s)\$ into \$\[t, 2t)\$ (\$t \= 2^j\$) and pick the max-energy level \$Q\$. Setting \$\\lambda \= t/m \\in (0,1\]\$ and \$\\alpha \= m^{-2}\\sum\_{s\\in Q} r\_{D+D}(s) \\in (0,1\]\$, we have \$E(D)/\\log\_2 m \\le 2\\alpha\\lambda m^3\$, hence: \$\$\\alpha\\lambda \\ge N^{-\\delta \- o(1)}, \\qquad \|Q\| \\le \\frac{\\alpha m}{\\lambda}. \\tag{R2.4}\$\$  
3. **Explicit Graph BSG (Full Proof)**: On bipartite graph \$E \= {(x,y)\\in D^2 : x+y \\in Q}\$ of density \$\\alpha\$, call \$(x,z)\$ bad if \$\|Nbr(x)\\cap Nbr(z)\| \< \\beta m\$ (\$\\beta \= \\alpha^2/64\$). Averaging over \$U\_y \= Nbr(y)\$ gives \$\\mathbb E\[\|U\_y\|^2 \- 16b(U\_y)\] \\ge \\frac{3}{4}\\alpha^2 m^2\$. Pruning vertices with \$\>\|U\|/4\$ bad neighbors yields \$S \\subseteq D\$ with: \$\$\|S\| \\ge \\frac{3}{8}\\alpha m, \\qquad \|S-S\| \\le \\frac{16384 \|Q\|^4}{\\alpha^5 m^3} \\le 16384,\\alpha^{-1}\\lambda^{-4} m. \\tag{R2.5}\$\$  
4. **Higher Sumset/Difference Budgets (Plünnecke–Ruzsa)**: \$\$\|2S-2S\| \\ll \\alpha^{-7}\\lambda^{-16} m, \\qquad \|4S-4S\| \\ll \\alpha^{-15}\\lambda^{-32} m. \\tag{R2.6}\$\$  
5. **Real Endpoint Fiber Extraction**: Choose one witness \$(x,y)\\in A^2\$ with \$P(x)-P(y) \= d\_0\$ for each \$d\_0 \\in S\$, and group by anchor \$x\$ into fibers \$X\_x \\subseteq A\$. Since \$\\sum\_x \|X\_x\| \= \|S\|\$ and \$\|X\_x\| \\le N\$, there are **at least \$\\gg \\alpha m / N\$ anchor points \$x\$** each satisfying: \$\$n\_x \= \|X\_x\| \\ge \\frac{3\\alpha m}{16N}, \\qquad P(X\_x) \\subseteq P(x) \- S,\$\$ \$\$\|V\_2(X\_x)\| \\ll \\alpha^{-7}\\lambda^{-16} m, \\qquad \|V\_4(X\_x)\| \\ll \\alpha^{-15}\\lambda^{-32} m. \\tag{R2.7}\$\$ (At \$\\delta \= 0.01\$: \$\\ge N^{0.99-o(1)}\$ anchors each with \$n\_x \\ge N^{0.99-o(1)}\$ real endpoints, all sharing the **same** \$S\$.)  
6. **Coupling with B2′ (R2.2)**: \$\$n\_x^5 \\gtrsim \\frac{\\alpha^5 m^5}{N^5} \\ge N^{5-5\\delta-o(1)}, \\qquad \\frac{n\_x^7}{\|V\_4(X\_x)\|} \\gtrsim \\frac{(\\alpha\\lambda)^{22}\\lambda^{10} m^6}{N^7} \\ge N^{5-32\\delta-o(1)},\$\$ forcing \$\|X\_x \- X\_x\| \\ge N^{(5-32\\delta)/4 \- o(1)}\$ (\$= N^{1.17-o(1)}\$ at \$\\delta=0.01\$).

---

## 4\. Second-Order Finite Difference Fiber Dispersion (`WinB_G3R2_SecondDiffFiberDispersion`, `math_audited`)

For any real integer subset \$X \\subseteq \[1,M\]\$, using \$\\Delta\_h\\Delta\_k P(x) \= hk(6ax \+ 3a(h+k) \+ 2b) \= hk(3a(2x+h+k)+2b) \\in V\_2(X)\$:

- If \$v \= \\Delta\_h\\Delta\_k P(x) \\ne 0\$, 3-factorization of \$hkw \= v\$ gives \$\\le 4\\tau\_3(\|v\|) \\ll M^\\varepsilon\$ triples \$(h,k,w)\$, and \$w\$ uniquely determines \$x\$.  
- If \$v \= 0\$, \$2x+h+k \= \-2b/(3a)\$ has \$O\_P(1)\$ integer solutions.  
- Zero steps contribute \$2n^2-n\$. Thus: \$\$E\_{\\rm add}(X) \= C\_2(X) \\le 2n^2 \- n \+ O\_P(1) \+ O\_{P,\\varepsilon}(M^\\varepsilon \|V\_2(X)\|). \\tag{R2.9}\$\$ Coupling with (R2.7) on every large fiber \$X\_x\$: \$\$\|X\_x \- X\_x\| \\ge \\frac{n\_x^4}{C\_2(X\_x)} \\gtrsim N^{-o(1)} \\frac{\\alpha^{11}\\lambda^{16} m^3}{N^4} \\ge N^{2-16\\delta \- o(1)}. \\tag{R2.10}\$\$ At \$\\delta \= 1/100\$: **every** extracted large fiber satisfies \$n\_x \\ge N^{0.99-o(1)}\$, \$C\_2(X\_x) \\ll N^{2.16+o(1)}\$ (near-minimal additive energy), and \$\|X\_x \- X\_x\| \\ge N^{1.84-o(1)}\$.

---

## 5\. Relevant Counterexamples & Dead Ends (Do NOT Repeat)

1. **`WinC_G3R2_H2Incompatibility`**: The earlier naive extraction target `H2` (\$n \\ge N^{0.95}, T \\le N^{1.02}, q \\ge N^{1.98}, B \\le N^{1.02}\$) is internally incompatible under B2: \$n, T, q\$ force \$B \\gg M^{-\\varepsilon} N^{1.49}\$.  
2. **`WinC_G3R2_PrimitiveModCompressionSpanBarrier`**: \$A\_N \= {1+Ni : 0\\le i\\le N-2}\\cup{2}\$ has \$\\gcd(A-A)=1\$, \$q=N^2\$, \$B=\|4R-4R\|\\le 9N\$, and modular 8th moment \$E\_4^{(q)} \\ge N^7\$, yet every interval of length \$T\\le N^{1.02}\$ contains \$\\le N^{0.02}+2\$ points. Hence **modular compression \+ small \$\\bmod q\$ difference set does NOT imply physical short-interval localization**.  
3. **Refuted Extraction Patterns**: Do NOT assume small doubling implies low-rank GAP containment; do NOT treat individual fibers \$X\_x\$ as independent abstract Sidon sets (single near-Sidon fibers with \$E\_{\\rm add}(X\_x) \\approx N^2\$ are compatible with \$M \\asymp N^2\$, e.g., dilated/Sidon grids).  
4. **Paused / Archived Routes (Out of Scope)**: Frozen-block Track B (no certified return to `Depth0_h2`), A3 rational-arc concentration (exhausted 2/2, weighted tail equivalent to target), and direct Blomer–Pascadi Mellin/rank-one `SL_2` transfer (\$\\lambda \\ge 1/16\$ barrier).

---

## 6\. The Single Unproved Bridge (`B2_SharedDifferenceFiberRigidity`)

Everything from \$E\_{4,P}(A) \\ge N^{6-\\delta}\$ down to (R2.7) \+ (R2.10) is **rigorously proved and audited**: \$\$\\text{High } E\_{4,P}(A) \\ge N^{6-\\delta} \\implies \\text{Coupled } (\\alpha,\\lambda) \\text{ extraction} \\implies \\ge N^{1-\\delta-o(1)} \\text{ fibers } X\_x \\subseteq A \\text{ sharing ONE } S \\implies \|X\_x \- X\_x\| \\ge N^{2-16\\delta-o(1)}.\$\$ The **only missing link** is deriving a contradiction (or proving an asymptotic counterexample) from the **simultaneous existence** of these \$\\gg \\alpha m/N\$ large fibers \$X\_x \\subseteq A \\subseteq \[1, M\]\$ (\$M \\asymp N^2\$) all anchored into the **same** low-growth cubic-difference set \$S \\subseteq P(A) \- P(A)\$:

- Every \$X\_x\$ has \$\|X\_x\| \\gg \\alpha m / N\$, \$P(X\_x) \\subseteq P(x) \- S\$, \$\|V\_2(X\_x)\| \\ll \\alpha^{-7}\\lambda^{-16} m\$, \$\|V\_4(X\_x)\| \\ll \\alpha^{-15}\\lambda^{-32} m\$, and \$\|X\_x \- X\_x\| \\ge N^{2-16\\delta-o(1)}\$.  
- Every element of \$S\$ is a **real integer cubic difference** \$P(u) \- P(v)\$ with \$u, v \\in A\$, and the fibers \$X\_x\$ are subsets of the **same** \$A \\subseteq \[1, M\]\$ (\$M \\asymp N^2\$).

## 7\. Specific Questions for the Expert Oracle

1. **Joint Multi-Fiber Arithmetic Rigidity**: Can the fact that \$\\gg N^{1-\\delta-o(1)}\$ large fibers \$X\_x \\subseteq A\$ all satisfy \$P(X\_x) \\subseteq P(x) \- S\$ (with \$\|S-S\| \\ll \\alpha^{-1}\\lambda^{-4} m\$, \$\|2S-2S\| \\ll \\alpha^{-7}\\lambda^{-16} m\$, and each \$X\_x\$ having \$E\_{\\rm add}(X\_x) \\ll N^{2+16\\delta+o(1)}\$) force a contradiction with \$P\$ being a cubic polynomial on integers in \$\[1, M\]\$? (For instance, via joint divisor counting across \$x\_1, x\_2\$, higher-order finite differences across fibers, or incidence/algebraic rigidity of \$P(y\_1)-P(y\_2) \= P(x\_1)-P(x\_2)\$?)  
2. **External Deep Theorems**: Is there a known deep theorem (e.g. from higher-order additive combinatorics, polynomial Szemerédi/incidence geometry, \$p\$-adic/diophantine geometry, or harmonic analysis) that directly rules out \$E\_{4,P}(A) \\ge N^{6-\\delta}\$ or forces a contradiction in (R2.7)+(R2.10), with all inputs verified?  
3. **Asymptotic Counterexample Check**: Conversely, can a true integer set \$A \\subseteq \[1, N^2\]\$ satisfy all constraints of (R2.7)+(R2.10) — or even \$E\_{4,P}(A) \\gg N^6\$ — or why do known Sidon/near-Sidon constructions fail to achieve \$E\_{4,P}(A) \\ge N^{6-\\delta}\$?

*(Deliver concrete mathematical mechanisms, lemmas, or counterexamples decomposable into Proof Mode tasks for ordinary research windows. Clearly mark unproved steps as `hypothesis` or `candidate`.)*