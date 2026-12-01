# FRONTIER: Core Open Mathematical Obstructions (L0)

## Primary Open Problem (`Depth0_h2` $\iff E_{4,P}(A) \ll_{P,\varepsilon} M^\varepsilon |A|^5$)
By `Audit_ThmA` and `Audit_Sec10`, the formal Lean target `h2` (`Cut5b31165d.lean`) is strictly equivalent to:
$$\forall P \in \mathbb Z[X]\ (\deg P = 3),\quad \int_0^1 \left|\sum_{x \in A} e(\alpha P(x))\right|^8 d\alpha \ll_{P,\varepsilon} M^\varepsilon |A|^5 \qquad (A \subseteq [1, M]),$$
equivalently $\|T_P a\|_{L^8(\mathbb T)} \ll_{P,\varepsilon} M^\varepsilon \|a\|_{\ell^{8/5}}$.

### Already Closed Regimes (No Further Work Needed)
- **Extremely sparse**: $N \le M^{\varepsilon/2}$ (from $N^6$).
- **Extremely dense**: $N \ge M^{1-\varepsilon/2}$ (from $MN^4$).
- **Small difference set**: $|A - A| \le M^{\varepsilon/2} N$ (from generalized Hua bound $M^\varepsilon N^4 |A - A|$).
- **High-position short intervals**: $A \subseteq [B, B+W]$ with $W^2/B = M^{o(1)}$ (from $\sup_h J_{4,P}(A;h) \ll M^\varepsilon N^5$).

### Exact Remaining Gap
- **General intermediate sparsity** (critically $N \asymp M^{1/2}$): unconditional baseline is $N^6$, target is $N^5$ (any fixed power saving $N^{6-\delta}$ or $M^\varepsilon N^5$ is open).
- Local rigidity tools (divisor bounds, 3-factor identities, mixed differences, BSG) each introduce a new free parameter when summed globally. What is missing is a **global mechanism coupling many local fibers simultaneously**.
- **Two Converged Targets (Windows A/C)**:
  - **(a) Cross-frequency joint repulsion on the high-amplitude Fourier level set** $|T_{P,p}(a)| > N^{3/4}$ (since `WindowA_FourierLevelSet` already closes $|T_{P,p}(a)| \le N^{3/4}$ to $M^\varepsilon N^5$).
  - **(b) Mixed sixth-moment coupling** $\|1_B * 1_S\|_2^2 \ll M^\varepsilon N^{4-\eta}$ exploiting that $B = P(A)$ and $S = B + B$ share the exact same underlying cubic endpoints (or bypassing the 2D horizontal-separation injectivity loss in Lai–Wu Eq. (4.27)).

*(Note: For the separate frozen-block subproblem `5b31165d` $\mathscr E(r) \ll M^\varepsilon N^{5-\delta_0}$, see L1 file `SUBPROBLEM_FROZEN.md`.)*
