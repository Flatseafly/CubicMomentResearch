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

---

# FRONTIER: Core Open Mathematical Obstructions (L0)

## Primary Open Problem (`Depth0_h2` \$\\iff E\_{4,P}(A) \\ll\_{P,\\varepsilon} M^\\varepsilon \|A\|^5\$)

By `Audit_ThmA` and `Audit_Sec10`, the formal Lean target `h2` (`Cut5b31165d.lean`) is strictly equivalent to: \$\$\\forall P \\in \\mathbb Z\[X\]\\ (\\deg P \= 3),\\quad \\int\_0^1 \\left\|\\sum\_{x \\in A} e(\\alpha P(x))\\right\|^8 d\\alpha \\ll\_{P,\\varepsilon} M^\\varepsilon \|A\|^5 \\qquad (A \\subseteq \[1, M\]),\$\$ equivalently \$\|T\_P a\|*{L^8(\\mathbb T)} \\ll*{P,\\varepsilon} M^\\varepsilon \|a\|\_{\\ell^{8/5}}\$.

### Already Closed Regimes (No Further Work Needed)

- **Extremely sparse**: \$N \\le M^{\\varepsilon/2}\$ (from \$N^6\$).  
- **Extremely dense**: \$N \\ge M^{1-\\varepsilon/2}\$ (from \$MN^4\$).  
- **Small difference set**: \$\|A \- A\| \\le M^{\\varepsilon/2} N\$ (from generalized Hua bound \$M^\\varepsilon N^4 \|A \- A\|\$).  
- **High-position short intervals**: \$A \\subseteq \[B, B+W\]\$ with \$W^2/B \= M^{o(1)}\$ (from \$\\sup\_h J\_{4,P}(A;h) \\ll M^\\varepsilon N^5\$).

### Exact Remaining Gap

- **General intermediate sparsity** (critically \$N \\asymp M^{1/2}\$): unconditional baseline is \$N^6\$, target is \$N^5\$ (any fixed power saving \$N^{6-\\delta}\$ or \$M^\\varepsilon N^5\$ is open).  
- Local rigidity tools (divisor bounds, 3-factor identities, mixed differences, BSG) each introduce a new free parameter when summed globally. What is missing is a **global mechanism coupling many local fibers simultaneously**.  
- **Two Converged Targets (Windows A/C)**:  
  - **(a) Cross-frequency joint repulsion on the high-amplitude Fourier level set** \$\|T\_{P,p}(a)\| \> N^{3/4}\$ (since `WindowA_FourierLevelSet` already closes \$\|T\_{P,p}(a)\| \\le N^{3/4}\$ to \$M^\\varepsilon N^5\$).  
  - **(b) Mixed sixth-moment coupling** \$\|1\_B \* 1\_S\|\_2^2 \\ll M^\\varepsilon N^{4-\\eta}\$ exploiting that \$B \= P(A)\$ and \$S \= B \+ B\$ share the exact same underlying cubic endpoints (or bypassing the 2D horizontal-separation injectivity loss in Lai–Wu Eq. (4.27)).

*(Note: For the separate frozen-block subproblem `5b31165d` \$\\mathscr E(r) \\ll M^\\varepsilon N^{5-\\delta\_0}\$, see L1 file `SUBPROBLEM_FROZEN.md`.)*

---

# AGENTS.md — Unified AI Research Protocol

## 1\. Three-Tier Context Loading (Prevent Context Bloat & Anchoring)

- **L0 (Mandatory for every new window)**: `TARGET.md`, `AGENTS.md`, `FRONTIER.md` (or the single-file `BOOTSTRAP_L0.md` if GitHub browsing is limited).  
- **L1 (Load by role/direction)**: `THEOREMS.json`, `DEPENDENCIES.json`, `DEAD_ENDS.md`, and `SUBPROBLEM_FROZEN.md` (load `SUBPROBLEM_FROZEN.md` ONLY if working on the frozen-block subproblem).  
- **L2 (On-demand exact lookup)**: `Lean/`, `Proofs/`, `Experiments/`, `EXPONENTS.py`.

## 2\. Four Independent Web-GPT Roles

- **Window A (Direct Proof)**: Attack `Depth0/h2` (\$E\_{4,P}(A) \\ll M^\\varepsilon \|A\|^5\$ / \$\\ell^{8/5}\\to L^8\$) or a specific open node in `FRONTIER.md`.  
- **Window B (Counterexamples & Extremizers)**: Try to refute `TARGET.md` or candidate intermediate lemmas via exact integer/asymptotic constructions.  
- **Window C (External Literature)**: Deep-search 2024–2026 papers (discrete restriction, decoupling, higher differences, incidence geometry) and read internal proof lemmas; never cite `work in preparation` or self-cite our own repo as external progress.  
- **Window D (Independent Auditor)**: Check quantifiers, constants uniformity, degenerate branches, and run `python3 EXPONENTS.py`.

## 3\. Three-Gate Pre-Flight Check

Before investing in local proofs:

- **Gate 1 (Ideal Exponent Ledger)**: Verify ideal exponents strictly beat the target (`EXPONENTS.py`).  
- **Gate 2 (Exact Integer Adversarial Test)**: Run Python/C++ exact integer checks (no floating-point equality; separate total energy, trivial `3L^2 - 3L`, and non-trivial residual).  
- **Gate 3 (Structural Fidelity)**: Preserve cubic nonlinearity, non-disjointness/common-window freedom, and block-dependent anchors.

## 4\. Five-Question Admission Gate (Before Merging into `THEOREMS.json`)

Every candidate result starts as `status: "candidate"` and can be promoted to `"verified"` only if all 5 are answered:

1. Is the mathematical proof completely valid (no hidden axioms, no circular lemmas)?  
2. Are all constants and quantifiers uniform (`P, eps`, `A ⊆ [1, M]`)?  
3. Does it duplicate an existing theorem in `THEOREMS.json`?  
4. Does it actually connect to `TARGET.md` in `DEPENDENCIES.json`?  
5. Does it yield a new global exponent gain or strictly eliminate a key obstruction?