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