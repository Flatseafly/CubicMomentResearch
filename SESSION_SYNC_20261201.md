# Session Sync — 2026-12-01

## 1\. Repository & Toolchain Sync

- **GitHub Main**: `https://github.com/Flatseafly/CubicMomentResearch` (`6b0f905afb211d49b6f547b92e0ed89532932dcd` \+ `Lean/TOOLCHAIN.md` PR `#7124` static guard rules).  
- **Google Drive Mirror**: `CubicMomentResearch` folder (synced from `CubicMomentResearch-main.zip`).

## 2\. Verified Additions from Parallel Windows A / B / C

- **Window A (`WindowA_LargePrimeEquiv`, `WindowA_FourierLevelSet`)**:  
  - For \$R \= N^3\$, \$\\mathcal P\_R \= {R \\le p \\le 2R, p \\equiv 2 \\pmod 3}\$, \$\\frac{1}{\|\\mathcal P\_R\|} \\sum\_{p \\in \\mathcal P\_R} \\frac{1}{p} \\sum\_{a \\ne 0} \|T\_{P,p}(a)\|^8 \= E\_{4,P}(A) \+ O\_P(N^5 \\log N)\$.  
  - Low/mid-amplitude frequencies \$\|T\_{P,p}(a)\| \\le N^{3/4}\$ already satisfy \$\\frac{1}{p} \\sum\_{\|T\_{P,p}(a)\| \\le N^{3/4}} \|T\_{P,p}(a)\|^8 \\ll\_\\varepsilon M^\\varepsilon N^5\$; remaining Fourier obstacle is purely \$\|T\_{P,p}(a)\| \> N^{3/4}\$.  
- **Window B (`WindowB_AffineSpectralWindow`)**:  
  - On \$\\mathcal P \= {2H \\le p \\le 4H, p \\equiv 2 \\pmod 3}\$, common-multiplier moving affine spectral windows \$W\_p(u, c\_p; R)\$ (\$1 \\le u \\le N^C\$, \$1 \\le R \\le N^{1/100}\$) satisfy \$\\frac{1}{KR} \\sum\_{p \\nmid u} \\sum\_{a \\in W\_p} \\widehat r\_p(a) \\ll\_{\\varepsilon,C} M^\\varepsilon S R^{-1/4}\$, leaving a \$0.0014\$ template-complexity margin against \$\|\\Lambda\_p\| \\gg N^{0.0099}\$.  
- **Window C (External Literature Audit, 2024–2026)**:  
  - Audited and excluded as ready-made bridges: Maldague–Oh (2024), Brüdern–Rydin Myerson (2024/2025), Makhul (2026), Browning–Wilsch (2024), Bloom (2025 \$L^3\$-control), Bloom–Führer–Roche-Newton (2025), Mudgal (2026), Shkredov (2024), Kokkinos–Warren (2025, symmetric 4D reduction `(C1)` inflates to \$N^7\$; algebraic dimension \$7 \> 6\$), Jahn–Raz (2025, rank 1).  
  - Independent Sidon counterexample \$B\_p \= {2pi \+ (i^2 \\bmod p)}\$ (found by both Window A & Window C): Sidon \+ optimal \$L^3\$-control \+ minimal 4th moment still yields \$T\_3(B\_p) \\asymp N^4\$ and \$T\_4(B\_p) \\asymp N^6\$.

## 3\. Active Remaining Targets

- **Track A (`FRONTIER.md`)**:  
  1. Joint multi-frequency repulsion on \$\|T\_{P,p}(a)\| \> N^{3/4}\$ using cubic phase structure; or  
  2. Mixed 6th-moment \$\|1\_B \* 1\_S\|\_2^2 \\ll M^\\varepsilon N^{4-\\eta}\$ (\$B=P(A), S=B+B\$) using shared cubic endpoints \$A\$.  
- **Track B (`SUBPROBLEM_FROZEN.md`)**:  
  1. \$U^{\\rm prim}*t(v) \\ll*\\varepsilon M^\\varepsilon N^{19/75-\\eta}\$ (common window) / \$\\sum\_{v \\in P} \\mathcal U\_{\\rm prim}(v; N^{1/3}) \\ll\_\\varepsilon M^\\varepsilon S N^{97/300-\\eta}\$; or  
  2. Inverse theorem forcing \$\< N^{0.0014-o(1)}\$ common-multiplier spectral structure from shared integer cubic chord measure \$r\$.

## 4\. Round 1 Audit & Promotions (2026-12-01 16:18 CST)

- **Window A**: Verified discriminant square-sieve reduction E\_3 \<\< M^eps N^3 \+ W\_square (via 4d \= q^3 \+ 3q(u-v)^2 \+ 4\*kappa\*q) and stripped (3q, pp') \> 1; refuted ordinary additive large sieve W\_2 \<\< N^{6-delta} via W\_2 \>\> N^6/log^2 N; signed DSJC remains candidate.  
- **Window B**: Verified Dual\_6th\_RepeatedPrime\_Strip (all q \<= 5 repeated-prime layers \<= N^{24853/15000}, margin 19/5000 \= 0.0038, isolating Track B dual 6th moment to C\_6^{cubic}); verified B\_TruncatedChordDivisibility (F\_u(2H) \<\< M^eps N^{413/300}) and B\_WideAffineSpectralWindow (R \<= N^{87/200}, template margin improved 0.0014 \-\> 0.0089); refuted scalar D\_box \+ wide-window relaxation for C\_6.  
- **Window C**: Verified WinC\_LuckyPairs\_RankGap conditional reduction E\_{4,X^3}(A) \<\< M^eps \[N^4 L^{3/4} \+ N^{9/2} L^{1/2} \+ N^{17/3}\] with L \= max\_{h \!= 0} \|\|w\_h \* w\_h\|\|\_2^2 (target L \<\< M^eps N^{8/3 \- eta}); refuted Shkredov 2018 Thm 1 improvement over Parseval and single-prime uniform N^{6-delta} via A \= {k^{(2p-1)/3} mod p}.