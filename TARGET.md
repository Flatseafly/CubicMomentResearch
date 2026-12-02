# TARGET: Exact Formal & Analytic Statements

## 1\. Primary Formal Submission Target (`Cut5b31165d` residual `h2`)

- **Platform Node**: `L-goldbach-cut-5b31165ddb202c44682a5942` (Depth 8, `takes_cuts=False`)  
- **Parent**: `L-goldbach-cut-98e77cf508c112c342549166` (Depth 7\)  
- **Root**: `L-goldbach-polynomial-eighth-moment-support` (Depth 0\)

In `Lean/Cut5b31165d.lean`, `h1` (2-vs-2 polynomial value collisions) is already closed. The remaining goal `h2` states: For every `P : Polynomial ℤ` with `P.natDegree = 3` and every `ε > 0`, there exists `C > 0` such that for all `n ≥ 2` and `A ⊆ {1,...,n}` with `|A| > n^(ε/3)`, the number of ordered 8-tuples `(f, g) ∈ A^4 × A^4` satisfying:

1. `∑ P(f i) = ∑ P(g i)`,  
2. `|im f ∪ im g| = 8` (all 8 coordinates pairwise distinct),  
3. `∀ i≠j, k≠l`, `f i + f j ≠ g k + g l` and `(f i)^2 + (f j)^2 ≠ (g k)^2 + (g l)^2`,  
4. `∑ f i ≠ ∑ g i`,  
5. `∄ t ∈ {1,...,n}, P(t) = P(f 0) + P(f 1) + P(f 2)`,  
6. `∀ i≠j, k≠l`, `P(f i) + P(f j) ≠ P(g k) + P(g l)` (no 2-vs-2 value collision), is at most `C * n^ε * |A|^5`.

## 2\. Unweighted Analytic Equivalence (Audit Theorem A \+ Section 10\)

By Audit Theorem A, all 6 non-degeneracy filters and the density threshold `|A| > n^(ε/3)` can be eliminated within error `O_{P,ε}(M^ε |A|^5)`. Thus `h2` (and Depth 0\) is strictly equivalent to: \$\$\\forall P \\in \\mathbb Z\[X\]\\ (\\deg P \= 3),\\quad \\int\_0^1 \\left\|\\sum\_{x \\in A} e(\\alpha P(x))\\right\|^8 d\\alpha \\ll\_{P,\\varepsilon} M^\\varepsilon \|A\|^5 \\qquad (A \\subseteq \[1, M\]),\$\$ and equivalently to the weighted \$\\ell^{8/5} \\to L^8\$ discrete restriction bound: \$\$\\left\|\\sum\_{x=1}^M a\_x e(\\alpha P(x))\\right\|*{L^8(\\mathbb T)} \\ll*{P,\\varepsilon} M^\\varepsilon \|a\|\_{\\ell^{8/5}}.\$\$

## 3\. Frozen-Block Subproblem (`5b31165d` Analytic Core, Rounds 1–12)

Under frozen scales \$M \\asymp N^2, B\_0 \= N^{39/20}, H \= N^{503/300}, Q \\asymp N^{1/3}, m \= N^{2/3}, S \= Qm(m-1) \\asymp N^{5/3}\$, for disjoint blocks \$A \= \\bigsqcup\_{j=1}^Q A\_j \\subseteq \[B\_0, M\]\$ with \$\|A\_j\|\\le m, \\operatorname{diam}(A\_j)\\le H\$ and \$r(d)=\\sum\_j \#{(x,y)\\in A\_j^2 : x\\ne y, x^3-y^3=d}\$, prove: \$\$\\mathscr E(r) \= \|r \* r\|*2^2 \\ll*\\varepsilon M^\\varepsilon N^{5 \- \\delta\_0} \\qquad (\\exists, \\delta\_0 \> 0).\$\$ Note: Naive Cauchy–Schwarz gives \$E\_{4,X^3}(A) \\le Q^4 \\mathscr E(r) \\ll N^{19/3-\\delta\_0}\$, which does not recover \$N^5\$; the upward return to Depth 0 relies on the upstream platform DAG cuts (Depths 0–7).