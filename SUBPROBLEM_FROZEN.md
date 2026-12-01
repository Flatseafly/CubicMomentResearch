# SUBPROBLEM\_FROZEN (L1): Frozen-Block Subproblem `5b31165d`

Under frozen scales \$M \\asymp N^2, B\_0 \= N^{39/20}, H \= N^{503/300}, Q \\asymp N^{1/3}, m \= N^{2/3}, S \= Qm(m-1) \\asymp N^{5/3}\$, prove for disjoint blocks \$A \= \\bigsqcup\_{j=1}^Q A\_j \\subseteq \[B\_0, M\]\$ (\$\|A\_j\|\\le m, \\operatorname{diam}(A\_j)\\le H\$): \$\$\\mathscr E(r) \= \|r \* r\|*2^2 \\ll*\\varepsilon M^\\varepsilon N^{5 \- \\delta\_0} \\qquad (\\exists, \\delta\_0 \> 0).\$\$ *Warning*: Naive Cauchy–Schwarz gives \$E\_{4,X^3}(A) \\le Q^4 \\mathscr E(r) \\ll N^{19/3-\\delta\_0}\$, which does not recover \$N^5\$ (`Audit_Sec5_2`).

## Unconditionally Stripped (R1–R12 \+ Orthogonal A–G)

- **T39–T40**: Heavy ordinary chords & small linear projections \$\|\\mathcal H\_{a,b}\| \< N^{5/3-\\eta}\$.  
- **T42–T44**: Common-window shared templates \$\|U\| \\ll N^{1079/1200}\$ (without minimum spacing).  
- **T46–T50**: \$\\gcd(x,y) \\ge N^{28/75}\$, \$\\gcd(\|h\_i\|, \|d\_j\|) \\ge N^{3/100}\$, \$\\operatorname{rad}\\gcd(\|d\_i\|, \|d\_j\|) \\ge N^{221/300}\$ (common window: \$\\ge N^{9/100}\$).  
- **Orthogonal Thm A–B4**: All near-differences \$\|d\_i \\pm d\_j\| \\le N^{19/6}\$ stripped to \$N^{5-397/900+\\varepsilon}\$; high energy must spread over \$\\gg M^{-\\varepsilon} N^{397/900-\\delta}\$ disjoint \$N^{19/6}\$-windows.  
- **T53–T60**: Near-equal-length square-ratio branches & small squarefree kernels \$\\le N^{9/20}\$ stripped; forced into product-dominated anisotropic Markoff surface \$t(X^2+Y^2+Z\_1^2) \+ 2XYZ\_1 \= K\_{t,v}\$ with fiber \$\\ge N^{47/100-o(1)}\$ (common window: \$A\_2(r\_3) \\le N^{263/300+o(1)}\$, threshold \$N^{19/75}\$).  
- **WindowB\_AffineSpectralWindow**: Over \$\\mathcal P \= {2H \\le p \\le 4H, p \\equiv 2 \\pmod 3}\$, for any common integer multiplier \$1 \\le u \\le N^C\$, per-prime shift \$c\_p \\in \\mathbb F\_p\$, and \$1 \\le R \\le N^{1/100}\$, \$\\frac{1}{KR}\\sum\_{p\\nmid u}\\sum\_{a\\in W\_p(u,c\_p;R)}\\widehat r\_p(a) \\ll\_{\\varepsilon,C} M^\\varepsilon S R^{-1/4}\$ (saves \$1/400\$ at \$R=N^{1/100}\$, net covering margin \$0.0014\$; common-multiplier template complexity \$\< N^{0.0014-o(1)}\$ eliminated).

## Exact Remaining Targets for Frozen Subproblem

1. Bound \$U^{\\rm prim}*t(v) \\ll*\\varepsilon M^\\varepsilon N^{19/75-\\eta}\$ (common window) or \$\\sum\_{v\\in P} \\mathcal U\_{\\rm prim}(v; N^{1/3}) \\ll\_\\varepsilon M^\\varepsilon S N^{97/300-\\eta}\$ (general).  
2. Or prove non-zero frequency fourth-moment repulsion over the full prime pool \$\\mathcal P \= {2H \\le p \\le 4H, p \\equiv 2 \\pmod 3}\$ (Orthogonal Eq. 8.1): \$\\frac{1}{K}\\sum\_{p\\in\\mathcal P} \\frac{1}{p}\\sum\_{a\\ne 0} \|\\widehat r\_p(a)\|^4 \\ll\_\\varepsilon M^\\varepsilon N^{5-\\delta\_0}\$.