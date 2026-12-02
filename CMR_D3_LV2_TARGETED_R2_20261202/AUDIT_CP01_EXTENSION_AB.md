# CP01 extensions A/B — independent paper-math audit (2026-12-02)

Parent Revision 11. Both original submissions accepted as SUBSTANTIAL_CONSUMABLE_ADVANCE, with the scopes below. Carbon independent return is still running as reported by user; no result received or consumed. Actual global exponent gain 0; inherited conditional gain 1/100. No new mathematics beyond auditing and consuming the submitted interfaces; no new experiments, Lean compile or hash checks.

Sources: Rounds/CP01_EXTENSION_OUT_A.md (https://docs.google.com/document/d/1KmpKwEKne0a9_pa2kVMEFeurn-69iMhe/edit), Rounds/CP01_EXTENSION_OUT_B.md (https://docs.google.com/document/d/1JsuS1zF-4FDWmmQzs7fd8esZg7ESCS1o/edit); frozen CP01 and R2 audits.

## A: ACCEPT A1, A2, A3

A1–A8: normalized Fourier convolution/submultiplicativity and coset norm 1 are correct; quotient pullback preserves the norm. For each fixed v,s,I, minimum positions are exact valuation cosets, remaining position is zero (s=2) or subgroup minus zero (s=3). Norm at most 1 or 2. Three choices I and O(j) layers give <=9j. Empty/invalid levels and quotient zero class handled. Exact valuations at the minimum remain nonzero modulo r/8 for j>=32.

A11–A14: folded activity is a finite Boolean combination of subgroup indicators; cyclic interval Fourier mass is O(log p) from geometric series and harmonic sum. Product in 3 coordinates gives O(j^3); per mutually disjoint layer, nested near and far regions combine without multiplying O(j) factors. O(j) layer sum gives O((1+j)^4) for P_easy and D_B\\P_easy. Preserve strict/non-strict boundaries and B49's accepted scope. P_easy is the legal simple subset from B20/B21/B33/B46–B48; do not include non-split/square-class conditions in this norm claim. For finite j, respect original T constraints; bounded cases absorbed. A15–A18 valid by CP01 and B49 absolute sum over full translations, then subtraction of *proved* tail intersection. The identity R_B_old-R_B_new = S(D_B\\P_easy,J_h)-S(P_hard,J_all) is exact. If P_hard is nonempty its low portion stays in residual. Do not claim new residual is a set-theoretic subset of old one or bound arbitrary B49 sub-tail by original full sum. Accept conditional residual equivalence modulo paid errors, not a proof of the residual.

## B: ACCEPT B1 and B8

B2–B3: for j/3<=U<=3j/8, n=q/d divides d and q divides d^2. Center representatives y=x+dz, |z_i|<n, z!=0. Cubic subtraction gives necessary normal congruence mod n, not equivalence. After dividing gcd g<n and x1^2, if z1' odd no solutions; else a coefficient z2' or z3' odd. For fixed other ratio, square congruence has O(1) roots including fixed powers 2 or 4 and small moduli. Odd cube map gives unique x1 for each ratio pair. At most O(n g) residue triples.

B4: on anisotropic boxes A_i=min(X_i,Y_i), B_i=max(X_i,Y_i), fixed z allowed x_i interval O(A_i). Choose two smallest A coordinates modulo n, third coordinate determined up to <=4 by original mod-q cubic equation. Since A_i>=q/S, A_i/n>=d/S>>1, T_i=2B_i/d>>1 on stated range. Summing gcd by divisors and expanding nonempty coordinate subsets bounds by O(log(2n) prod T_i); exclusion of z=0 essential. Obtains O(log r) prod B_i A_(1) A_(2)/(d^3 n). No dropped partial-coordinate coincidences or modular near-radial pairs. B5: six dyadic kernel decompositions recover all weights and yield q^4 S/d^2 after cancelling products A_i B_i; log losses only. B6: actual diagonal, pointwise W<=S^3 and CP01 total mass bound yield q^2 S^3+q S^6. No max-fiber shortcut used. All bounds uniform odd w.

Exponents at beta=1/3: 53/24,29/12,55/24; old bound 5/2, gain 1/12; target 353/150, gap 19/300. Only the *bound on* true diagonal remains above target; no lower bound or barrier proved. Multiplying by d^5/r^2 gives 15/8,11/4-2beta,21/8-2beta. B8 follows from CP01 orthogonal quadratic form, subtract b=0, retain A(f). Thus |C_f(U)| <=_eps r^eps A(f)(R^3+r^(11/4)d^(-2)) for ceil(j/3)<=U<=floor(3j/8). With U_B=ceil(73j/200), for sufficiently large j this range holds, 11/4-2(73/200)=101/50. B's original consumption for three critical vectors is accepted. Finite small j absorbed in frozen-scale statements. No assertion of 1/3 cutoff.

## Joint consumption (direct combination of A and B audited statements)

Set U_B=ceil(73j/200), J_l=[3,U_B) in integers, J_h=[U_B,infty). Apply B8 to 1_D, 1_P_easy and 1_(D_B\\P_easy); A's logarithmic bounds pay every such tail at r^(101/50+eps). B49 gives full translation sums for P_easy and P_hard separately by absolute mass. Therefore S(P_easy,J_l)=S(P_easy,J_all)-C_(1_P_easy)(U_B) is paid. B part disjoint partition: D_B x J_h, P_easy x J_l, (D_B\\P_easy) x J_l. Do not pay P_hard x J_all a second time. A low-valuation part uses prior exact vanishing for u>=7 outside three critical vectors and new tail; for sufficiently large j original low v cutoff holds; smaller j absorbed. Remaining joint hypothesis:

Re[ S(D_A intersect {s=2},[3,6]) + S(D_A intersect {s=3},[3,6]) + S(CriticalVectors intersect D_A,[7,U_B)) + S(D_B\\P_easy,[3,U_B)) ] <=_eps r^(101/50+eps).

All S sums over frozen nonzero b with triangular support. This is equivalent to the original D3-LV2 bound modulo paid errors, and sufficient for the inherited 1/100 conditional return. Not an unconditional global bound. Direct SFR-high-R2 (low conductor cutoff 2878/1875) unchanged. Entire ordinary low-mode tail is now paid at 0.365j, not just the three critical vectors; comparison against CP01 0.37 is j/200+O(1) layers. Do not claim absolute per-t control. No new result for arbitrary complex arithmetic restrictions. A and B are complementary, no additive global gain.

## Dispatch state

A/B closed math_audited. Carbon independent return in progress (user report), no task revision or injection of new outputs. Atlas paused pending user authorization and quota. No new windows dispatched; keep proof/discovery/Lean frozen until next management decision. Next optional technical target is the true diagonal bound at U=ceil(j/3), currently exponent 29/12 vs 353/150 (gap 19/300); do not open automatically, and do not equate this sufficient subproblem with the global objective.
