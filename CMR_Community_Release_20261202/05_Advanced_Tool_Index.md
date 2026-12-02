# 后续纸笔工具候选索引

以下是云盘数据库中已审局部工具的精确作用域摘要；不是新的 Lean 模块，也不是独立完整定理证明。需要原稿时向项目作者索取相应数学章节。公式使用原记录记号；来源文件名为内部可追溯标识，不是公开链接。部分定义依赖原报告。

## R1_D_UniformNormAndPrimitiveRatioSieve

- 假设：A,B>0, |K|<=X^{O(1)}, K!=0 in D1 (K=0 opposite-sign handled separately in D2); primitive ratio (p,q)=(u_i/g, u_j/g) in Rset
- 结论：D1 bounds Ax^2 +- By^2 = K != 0 by <<_eps X^eps uniformly in A,B (real/imag quadratic field ideal/unit heights). D2 bounds collisions with (u_i/g, u_j/g) in Rset by << M'^eps n^2(1+|Rset|), paying pq <= n^{49/75} within n^{199/75} (deduped against RatioChordAndGcdBudget).
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/TARGETED_R1_OUT_D.md (D1, D2); audited in Rounds/AUDIT_TARGETED_R1_20261201.md §5

## R1_D_OrderedChordMomentFiberExtension

- 假设：Fixed (s=D_i+D_j, S=u_i+u_j, T=u_i v_i + u_j v_j) on real ordered Z with fixed rank h
- 结论：Rewrites Lean/ThreeMomentDivisorBound.lean cross-diff identity S(s-S^3-4*kappa*S)-3T^2 = 3uw[(v-t)^2-S^2] and extends fiber bound << M'^eps to fixed-rank chords including K=0 relay telescoping and repeated endpoints i=j. Not Lean-verified.
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/TARGETED_R1_OUT_D.md (D3); deduped with Lean/ThreeMomentDivisorBound.lean:7,260; audited in Rounds/AUDIT_TARGETED_R1_20261201.md §5

## R1_D_JointMomentAndRankPruning

- 假设：(1+|Delta S|)(1+|Delta T|) <= R (D4) or pairwise rank proximity |i_a - i_b| <= R (D6), R = floor(n^{49/75})
- 结论：Both D4 and D6 collision sectors are bounded by << M'^eps n^2 R <= M'^eps n^{199/75}.
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/TARGETED_R1_OUT_D.md (D4, D6); audited in Rounds/AUDIT_TARGETED_R1_20261201.md §5

## R1_D_MixedCenterWindow

- 假设：Block I with u<=U, V<=v<=V+W, V>=2z_0, B1=1+UW/V+UW^2/V^2+U^3/V^2, B2=1+U(W^2+U^2+|kappa|)/V
- 结论：E_chord(I) << M'^eps m^2 B1 B2; explicit family z_i = n^2 + iL + floor(Li^2/n) achieves n^{379/150} < n^{199/75}. Optional local tool; does not cover arbitrary Z or full HRPC-D-RES.
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/TARGETED_R1_OUT_D.md (D5); audited in Rounds/AUDIT_TARGETED_R1_20261201.md §5

## Exp3_D3BFC_ConductorFourierReturn

- 假设：H=M, Q = max 2^j <= H^{8/3}, J=floor(Q/(4H)), odd t = w^3 mod Q, Fejer weight W(x) >= 1 on [1,H]
- 结论：Exact positive-weight identity sum_{Omega_Q} W(x)W(y)W(z) = (64 Q^2 / J^3) [1/4 + sum_{r|Q, r>=2} T_r(w)/r], bounding odd representations of F=t by O(H^3/Q) + sum_{r|Q,r>=2} (H^3/(Qr)) max_{B subset [-r/(4H), r/(4H)]^3} |sum_{m in B} K_r(w;m)|.
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/EXP_GEN3_FINAL_01_Expert3_D3_BFC.md (§3); audited in Rounds/EXP_GEN3_FINAL_01_DISPATCH_AND_AUDIT_20261201.md

## Exp3_D3BFC_StationaryPhase

- 假设：r = 2^j, d = floor(j/2), h = j - d, odd w, primitive m with v_2(m_1,m_2,m_3) = (0,1,2)
- 结论：Exact 2-adic stationary phase formula K_r(w;m) = 2^{2d-j} sum_{u,v mod 2^h odd; m_2 == 2m_1 u^2 mod 2^d; m_3 == 4m_1 v^2 mod 2^d} e_r(w(m_1+m_2 u+m_3 v) (1+2u^3+4v^3)^{-1/3}), with pointwise bound |K_r(w;m)| << 1.
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/EXP_GEN3_FINAL_01_Expert3_D3_BFC.md (§4); audited in Rounds/EXP_GEN3_FINAL_01_DISPATCH_AND_AUDIT_20261201.md

## Exp3_D3BFC_SmallBoxCancellation

- 假设：r = 2^j, odd w, box B subset [-r^{27/80}, r^{27/80}]^3
- 结论：Unconditional cancellation in small boxes: |sum_{m in B} K_r(w;m)| <<_eps r^{1+eps} uniformly in odd w and B, via 4th-order Taylor v_2=44 and 1D Weyl differencing.
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/EXP_GEN3_FINAL_01_Expert3_D3_BFC.md (§4); audited in Rounds/EXP_GEN3_FINAL_01_DISPATCH_AND_AUDIT_20261201.md

## Exp3_D3BFC_RationalSquareRemoval

- 假设：E = {m nonzero : |m_1|, |m_2/2|, |m_3/4| in Z share same squarefree part}, B subset [-r^{5/8}, r^{5/8}]^3
- 结论：Total absolute contribution of rational-square class E in the full box [-r^{5/8}, r^{5/8}]^3 is << r^{15/16}.
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/EXP_GEN3_FINAL_01_Expert3_D3_BFC.md (§4); audited in Rounds/EXP_GEN3_FINAL_01_DISPATCH_AND_AUDIT_20261201.md

## Exp3_D3BFC_TransverseHessian

- 假设：Branch phase phi = w*m_1*(1+B s^{3/2}+C t^{3/2})^{2/3}, s=m_2/(2m_1), t=m_3/(4m_1), B=+-2, C=+-4
- 结论：Transverse Hessian determinant det = BC/(4 sqrt(st)) D^{-5/3} has v_2 = 1 (non-degenerate transverse curvature; phase is homogeneous of degree 1 with radial zero direction).
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/EXP_GEN3_FINAL_01_Expert3_D3_BFC.md (§4); audited in Rounds/EXP_GEN3_FINAL_01_DISPATCH_AND_AUDIT_20261201.md

## R1_A_DyadicCorrelationCompletion

- 假设：r=2^j (j>=2), odd w, 3D dispersion box R=r^{5/8}, L=floor(r^{3/5}), shift 8b
- 结论：A1 primitive projection equals odd first-coordinate projection (deduped); A2-A3 exact 3D dispersion completion H_r (factor 2/r^3, diagonal r^{39/20}, integer radial r^{73/40} -> r^{19/10} after R^3/L^3); A4 forces even t with unique-pair minimal valuation v <= j-2.
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/TARGETED_R1_OUT_A.md (§§3-6, A1-A4); audited in Rounds/AUDIT_TARGETED_R1_20261201.md §2

## R1_A_IntersectionStationarySieve

- 假设：4 <= v <= j-2 (A5); k=max(j-v, ceil(j/2)), l=j-k-u >= 3 (A6); high valuation v >= 3j/4 (A7)
- 结论：A5 bounds |H_r| << r^2 2^v; A6 bounds |H_r| << r^3 2^{-2l}; A7 sums high-valuation sector v >= 3j/4 to << r^{77/40+eps} (r^{2+eps} after outer factor r^{3/40}).
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/TARGETED_R1_OUT_A.md (§§7-9, A5-A7); audited in Rounds/AUDIT_TARGETED_R1_20261201.md §2

## R1_C_HalfModulusConvolutionAndLineBarrier

- 假设：r=2^j (j>=2), axis-parallel box B=I_1 x I_2 x I_3; Q[s] polynomial curves (C3) and single continuous lines in origin window (C4)
- 结论：C1 proves exact identity sum_{m in B} K_r(w;m) = [C_B(t) - C_B(t+r/2)]/(2r), making C-TARGET equivalent to D_0.01 after proved peels. C3 excludes non-constant Q[s] polynomial curves on F; C4 bounds single continuous line in origin window at O(1+r^{1/24}).
- 状态：independently_audited; Lean未验证。
- 来源：Rounds/TARGETED_R1_OUT_C.md (C1, C3, C4); audited in Rounds/AUDIT_TARGETED_R1_20261201.md §4

## R2_C_DoubleDifferenceCurvature

- 假设：restricted Z2 analytic f, v2(c_n)>=10n (n>=1), v2(c4)=44, 1<=L<=r^(4/9)
- 结论：normalized double difference derivative isometry valuation47; arbitrary linear twist complete O(q^1/2); incomplete sum <<r^(1/14+eps)L^(5/7)
- 状态：math_audited; Lean未验证。
- 来源：Rounds/TARGETED_R2_OUT_C.md §2; Rounds/AUDIT_TARGETED_R2_20261202.md

## R2_C_StationaryBranchIntervalBound

- 假设：fixed m1,m2, odd w, genuine B1 stationary branches, L<=r^(4/9)
- 结论：same incomplete sum bound for K_r along m3
- 状态：math_audited; Lean未验证。
- 来源：Rounds/TARGETED_R2_OUT_C.md §3; Rounds/AUDIT_TARGETED_R2_20261202.md

## R2_C_FejerLowConductorExtension

- 假设：frozen Fejer Q,J, H<=r<=H^(9/5), r|Q
- 结论：|T_r|/r<<r^eps r^(25/14)/H^(19/7); low prefix up to r1=2^floor((2878/1875)log2H) paid at H^(2/75+eps)
- 状态：math_audited; Lean未验证。
- 来源：Rounds/TARGETED_R2_OUT_C.md §4–5; Rounds/AUDIT_TARGETED_R2_20261202.md

## Exp3_CP01_SignedFourierTail

- 假设：j>=32,3<=U<=floor(j/2), d=2^U,q=r/d,S=1+R/d, frozen L*, all odd w, allowed boxes and complex f on reduced quotient
- 结论：|C_f(U)| <<_eps r^eps A(f)[R^3+d^5/r^2 S(S+q/d)^2(q^2+q S^3)]
- 状态：math_audited; Lean未验证。
- 来源：Rounds/EXP_GEN3_FINAL_03_Expert3_CHECKPOINT_01.md; Rounds/AUDIT_EXP_GEN3_FINAL_03_CP01.md

## CP01_EXT_A_OrdinaryWiener

- 假设：frozen ordinary low-mode domain D, reduced quotient
- 结论：A(1_D)<=9j; same for union of (v,s,I) layers
- 状态：math_audited; Lean未验证。
- 来源：Rounds/CP01_EXTENSION_OUT_A.md §2; Rounds/AUDIT_CP01_EXTENSION_AB.md

## CP01_EXT_A_FoldedIntervalWiener

- 假设：P_easy restricted to legal B20/B21/B33/B46–B48 simple subset, no square-class restriction
- 结论：A(1_P_easy),A(1_(D_B\P_easy))<< (1+j)^4
- 状态：math_audited; Lean未验证。
- 来源：Rounds/CP01_EXTENSION_OUT_A.md §3–4; Rounds/AUDIT_CP01_EXTENSION_AB.md

## CP01_EXT_B_SharedResidueSecondMoment

- 假设：ceil(j/3)<=U<=floor(3j/8), q=r/d, S=1+R/d, w odd
- 结论：sum Z_eta^2<<r^eps(q^2 S^3+q S^6+q^4 S/d^2); at beta=1/3 exponent 29/12, gain 1/12, gap 19/300 to target
- 状态：math_audited; Lean未验证。
- 来源：Rounds/CP01_EXTENSION_OUT_B.md §1–5; Rounds/AUDIT_CP01_EXTENSION_AB.md

## CP01_EXT_B_ImprovedSignedTail

- 假设：same U range; arbitrary f retain Wiener norm
- 结论：|C_f(U)|<<r^eps A(f)(R^3+r^(11/4)d^(-2)); cutoff ceil(73j/200)
- 状态：math_audited; Lean未验证。
- 来源：Rounds/CP01_EXTENSION_OUT_B.md §6; Rounds/AUDIT_CP01_EXTENSION_AB.md

## R13_CarbonFejerLocal

- 假设：frozen dyadic F=x^3+2y^3+4z^3; odd w; Fejer weights; 4H<r<=Q; r|Q
- 结论：|T_r|/r<=r^eps min(r^(17/10)/H^(13/5),r/H); low cutoff 394/255; no global gain
- 状态：math_audited; Lean未验证。
- 来源：Rounds/REV13/CARBON_INDEPENDENT_RETURN_01.md §2 C-2D-0--3; Rounds/REV13/CLOSEOUT_AUDIT.md

## R13_CarbonSmoothTail

- 假设：smooth compact autocorrelation; centered reduced quotient; keep distance-to-periodic-lattice and normalization
- 结论：positive weight return and far-mode decay only; no claim near-core positivity or impossibility
- 状态：math_audited; Lean未验证。
- 来源：Rounds/REV13/CARBON_INDEPENDENT_RETURN_01.md §3 C-DUAL-1; Rounds/REV13/CLOSEOUT_AUDIT.md
