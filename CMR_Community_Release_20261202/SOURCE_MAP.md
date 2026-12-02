# Source map / 证据与来源

Release baseline: Revision 13, parent Revision 12. The archival database contains 138 research records (including finite computations, unaccepted claims, reductions and counterexamples), 123 graph nodes and 145 edges; these are not counts of formally proved theorems. This public directory is a curated mathematical subset.

| Release file | Source and locator | Boundary |
|---|---|---|
| 01 | `CMR_ATLAS_D8_FUNDAMENTAL_BREAKTHROUGH_01.md`, §§1,3–8 | Local mathematical audit accepted; dynamic platform statement not reauthenticated |
| 02 | `CMR_D8_DIRECT_PROOF_R1.md`, joint D,K fiber proof | Local fiber only, no global gain |
| 03 | Fixed Lean commit `14e25d1cbc73c609448118bc7ccd6fa5f99726c0`; issue #72 independent comment; elementary r₂ proof | r₂ proof not Lean-compiled; source licenses not changed |
| 04 | `CP01_EXTENSION_OUT_B.md`, §§1–6; `AUDIT_CP01_EXTENSION_AB.md` | B1 proof; B8 conditional on earlier exact quadratic-form interface |
| 05 | Individual `Rounds/...` locators listed in the index | Candidate summaries, not standalone proofs; preserve all scope guards |
| 06 | Fixed `DEAD_ENDS.md`; R1 and R2 integer reports; later Atlas proof | Only selected R1 counts independently replayed by the management window; R2 not fully replayed |
| evidence | Atlas original verification script and stdout | No rerun as part of release preparation |

Archived source filenames refer to the original research reports or the relative paths **inside** the Revision 13 research snapshot, not necessarily files at the repository root. The archive includes unfinished research and should not be cited as proof without checking the actual accepted mathematical section and audit. The separately submitted R1_2 remains pending independent audit; its claims are not included as certified results here.

For public citations, prefer this directory at a pinned GitHub commit, the named mathematical section, and the externally reviewed Lean commit linked in 03. Raw source reports can be supplied by the project author if a needed proof is not included in this release. There is no claim of platform acceptance or publication in a mathematical journal.
