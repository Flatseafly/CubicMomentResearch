# CubicMomentResearch — Community research release / 社区数学成果发布

**2026-12-02 · Revision 13 research closeout · D8 OPEN**

Contributors: Flatseafly / CubicMomentResearch (AI-assisted mathematical research). Independent feedback and formalization by Layer-norm retain their own attribution. This is a curated community research resource, not a solved-task submission, a peer-reviewed paper, or a new software license.

## Start here / 从这里开始

We studied the eighth moment of an arbitrary sparse subset of values of a fixed integral cubic polynomial. The frozen residual task is `L-goldbach-cut-5b31165ddb202c44682a5942` (local h2 signature). For $A\subseteq[1,M]\cap\mathbb Z$, $N=|A|$, the target is $E_{4,P}(A)\ll_{P,\varepsilon} M^\varepsilon N^5$. Here $E_{4,P}$ counts ordered four-versus-four equal-value-sum tuples. The cubic target remains open; the general baseline is $M^\varepsilon N^6$, with no unconditional global exponent gain. Higher-degree parts of the upstream root are not addressed by the cubic equivalence.

本目录面向所有社区研究者，不是针对单一研究者的私人交接。研究原题仍开放；欢迎独立复核、寻找反例、复用工具及推进剩余整数碰撞。

| Material / 数学资源 | Contents / 内容 | Evidence / 证据 |
|---|---|---|
| [01 — D8 equivalence and integer branches](01_D8_Equivalence_and_Integer_Branches.md) | Same-fixed-cubic equivalence to full moment and weighted restriction; varying AP steps, regular moduli, CRT and cross-scale family bounds; sharp lower scale | Paper proof, project-audited; not Lean-verified |
| [02 — Joint D,K fiber](02_DK_Fiber.md) | Fixed polynomial value difference and cross-difference product | Paper proof, project-audited |
| [03 — Public Lean reuse](03_Public_Lean_Reuse.md) | Existing divisor estimates, signed moment fibers, cubic identities, elementary two-square route | Fixed-commit external compilation report; two-square route not formalized |
| [04 — Dyadic shared-residue second moment](04_Dyadic_Shared_Residue_Second_Moment.md) | Scoped dyadic cubic surface bound and proof | Paper proof, project-audited |
| [05 — Advanced tool index](05_Advanced_Tool_Index.md) | 22 candidate interfaces with assumptions and proof locators | Index only; consult original proofs; not a Lean package |
| [06 — Obstructions and experiments](06_Obstructions_and_Experiments.md) | Scope-limited negative results and finite integer counts | Mixed proof and numerical evidence; see labels |
| [Evidence](evidence/README.md) | Original Python checks and stdout | Finite verification; not a proof |
| [Source map and status](SOURCE_MAP.md) | Provenance and audit boundaries | Navigation only |

## Key mathematical conclusions / 主要数学结论

- For the same fixed cubic $P$, the discarded nondegenerate conditions cost at most $O_{P,\varepsilon}(M^\varepsilon N^5)$; hence the frozen D8 estimate is equivalent to the full cubic eighth moment estimate and to the weighted $\ell^{8/5}\to L^8$ bound (up to arbitrary $M^\varepsilon$ losses). This is not equivalence to the entire upstream polynomial-degree problem or to a stronger restriction conjecture.
- Original collisions whose eight polynomial values fit an arithmetic progression of at most $N^3$ terms are bounded by $O(M^\varepsilon N^5)$ even when the step depends on the tuple. Large regular common moduli give another paid region; the specified R2 cross-scale family has full moment $O(M^\varepsilon N^{9/2})$. See exact hypotheses in 01. These regions can overlap and need not cover every collision.
- The remaining problem is the aggregate contribution of genuinely large normalized spans without a usable large regular common modulus. Small individual fibers alone do not control the total number of parameter labels. No asymptotic counterexample is known to this project.

## Reuse and attribution

The Lean sources are linked at the [externally reviewed commit](https://github.com/Flatseafly/CubicMomentResearch/tree/14e25d1cbc73c609448118bc7ccd6fa5f99726c0/Lean), not copied. [Independent compilation review](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/issues/72#issuecomment-7325011157): 10/10 files compiled, three named declarations audited for standard axioms; not all declarations individually axiom-audited. `Cut5b31165d.lean` is a reference interface, not a proof of D8. Paper results are not promoted to verified Lean declarations. No new license is asserted by this release.

Please cite the exact release commit and file/section when reusing an argument; report errors with a reproducible counterexample or an explicit missing inference. Relevant public discussion: [#5737](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5737), [#5542](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5542). Tool candidate: [community toolkit #72](https://github.com/Crescent12138/goldbach-grh-circle-toolkit/issues/72).

The broader repository contains historical work in progress and unaccepted branches. This folder is the curated entry point, not an endorsement of every historical claim. It does not include internal scheduling records or private Drive URLs.
