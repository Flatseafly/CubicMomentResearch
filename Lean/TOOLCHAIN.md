# Lean Toolchain & Verification Record

- **Lean Version**: `4.36.0` (Mathlib4)  
- **Allowed Axioms**: `[propext, Classical.choice, Quot.sound]` only.  
- **Forbidden Tokens**: `"`, `«`, `»`, `%`, `sorry`, `admit`, `axiom`, `native_decide`, `set_option`, non-`@[simp]` attributes, `#check`, `#eval`, `#print`.  
- **Verified Toolkit Modules (0 sorry, 0 forbidden tokens)**:  
  - `FourDistinctBlockSpectrum.lean`  
  - `CubicChordFiniteDiff.lean`  
  - `RatioChordAndGcdBudget.lean`  
  - `ParametricBlockChordSplit.lean`  
  - `ThreeMomentDivisorBound.lean`  
  - `TwoMomentSumDivisorBound.lean`  
  - `Rounds30to32Core.lean`  
  - `Rounds33to34Core.lean`  
  - `Rounds35to40Core.lean`  
- **Reference Signature**: `Cut5b31165d.lean` (`h2` is the target residual).

## Strict Static Text Guard & Verification Rules (from `goldbach-proofs` PR `#7124`)

1. **No post-header `import`**: After the initial `import` lines, the word `import` must not appear anywhere in the file (including inside comments).  
2. **Substring & Whole-word Bans**:  
   - Substring-level bans (including inside comments, e.g. `alternative`, `external`): `native`, `extern`, `unsafe`, `sorry`.  
   - Whole-word bans: `partial`, `prefix`, `infix`, `postfix`, `macro`, `syntax`, `elab`, `attribute`, `axiom`, `opaque`, `admit`.  
3. **No line-initial `add_` identifiers**: No line may begin with an identifier starting with `add_` (e.g. `add_le_add` must be attached to the end of the previous line).  
4. **No `%` immediately after alphanumeric/underscore**: Never place `%` directly after letters, digits, or `_` (use `Nat.mod` or keep spaces around `%`).  
5. **Community Closure Limit**: Transitive imports of community modules must not exceed 16; if exceeded, inline/copy the needed lemmas into `P0` with explicit attribution to the original module and author.  
6. **Independent Pre-submission Verification**: Before submission, a non-author verifier must check byte-for-byte statement header match, append `#print axioms` to compile-verify standard axioms only, and record the exact SHA-256 of the verified bytes.