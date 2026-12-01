# SUBPROBLEM_FROZEN (L1): Frozen-Block Subproblem `5b31165d`

Under frozen scales $M \asymp N^2, B_0 = N^{39/20}, H = N^{503/300}, Q \asymp N^{1/3}, m = N^{2/3}, S = Qm(m-1) \asymp N^{5/3}$, prove for disjoint blocks $A = \bigsqcup_{j=1}^Q A_j \subseteq [B_0, M]$ ($|A_j|\le m, \operatorname{diam}(A_j)\le H$):
$$\mathscr E(r) = \|r * r\|_2^2 \ll_\varepsilon M^\varepsilon N^{5 - \delta_0} \qquad (\exists\, \delta_0 > 0).$$
*Warning*: Naive Cauchy–Schwarz gives $E_{4,X^3}(A) \le Q^4 \mathscr E(r) \ll N^{19/3-\delta_0}$, which does not recover $N^5$ (`Audit_Sec5_2`).

## Unconditionally Stripped (R1–R12 + Orthogonal A–G)
- **T39–T40**: Heavy ordinary chords & small linear projections $|\mathcal H_{a,b}| < N^{5/3-\eta}$.
- **T42–T44**: Common-window shared templates $|U| \ll N^{1079/1200}$ (without minimum spacing).
- **T46–T50**: $\gcd(x,y) \ge N^{28/75}$, $\gcd(|h_i|, |d_j|) \ge N^{3/100}$, $\operatorname{rad}\gcd(|d_i|, |d_j|) \ge N^{221/300}$ (common window: $\ge N^{9/100}$).
- **Orthogonal Thm A–B4**: All near-differences $|d_i \pm d_j| \le N^{19/6}$ stripped to $N^{5-397/900+\varepsilon}$; high energy must spread over $\gg M^{-\varepsilon} N^{397/900-\delta}$ disjoint $N^{19/6}$-windows.
- **T53–T60**: Near-equal-length square-ratio branches & small squarefree kernels $\le N^{9/20}$ stripped; forced into product-dominated anisotropic Markoff surface $t(X^2+Y^2+Z_1^2) + 2XYZ_1 = K_{t,v}$ with fiber $\ge N^{47/100-o(1)}$ (common window: $A_2(r_3) \le N^{263/300+o(1)}$, threshold $N^{19/75}$).
- **WindowB_AffineSpectralWindow**: Over $\mathcal P = \{2H \le p \le 4H, p \equiv 2 \pmod 3\}$, for any common integer multiplier $1 \le u \le N^C$, per-prime shift $c_p \in \mathbb F_p$, and $1 \le R \le N^{1/100}$, $\frac{1}{KR}\sum_{p\nmid u}\sum_{a\in W_p(u,c_p;R)}\widehat r_p(a) \ll_{\varepsilon,C} M^\varepsilon S R^{-1/4}$ (saves $1/400$ at $R=N^{1/100}$, net covering margin $0.0014$; common-multiplier template complexity $< N^{0.0014-o(1)}$ eliminated).

## Exact Remaining Targets for Frozen Subproblem
1. Bound $U^{\rm prim}_t(v) \ll_\varepsilon M^\varepsilon N^{19/75-\eta}$ (common window) or $\sum_{v\in P} \mathcal U_{\rm prim}(v; N^{1/3}) \ll_\varepsilon M^\varepsilon S N^{97/300-\eta}$ (general).
2. Or prove non-zero frequency fourth-moment repulsion over the full prime pool $\mathcal P = \{2H \le p \le 4H, p \equiv 2 \pmod 3\}$ (Orthogonal Eq. 8.1): $\frac{1}{K}\sum_{p\in\mathcal P} \frac{1}{p}\sum_{a\ne 0} |\widehat r_p(a)|^4 \ll_\varepsilon M^\varepsilon N^{5-\delta_0}$.
