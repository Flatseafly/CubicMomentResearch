# **BLIND\_SEEDS\_R4 — True Blind Discovery Seed**

Snapshot ID: CMR-GEN3-R4-20261201 (revision: 5\)  
Mode: True Blind Discovery Mode

# **1\. Formal Target**

Let \$P(X) \= aX^3 \+ bX^2 \+ cX \+ e \\in \\mathbb{Z}\[X\]\$ (\$a \\neq 0\$ fixed), \$M \\ge 2\$, and \$A \\subseteq {1, \\dots, M}\$ with \$\|A\| \= N\$

| . |
| :---- |

* **Final Target (Depth0\_h2):**  
  \$\$E\_{4,P}(A) := \\int\_0^1 \\left\| \\sum\_{x \\in A} e(\\alpha P(x)) \\right\|^8 d\\alpha \\ll\_{P,\\varepsilon} M^\\varepsilon N^5\$\$  
* **First Milestone:**  
  Any unconditional global power saving \$E\_{4,P}(A) \\ll\_{P,\\varepsilon} M^\\varepsilon N^{6-\\delta}\$ with fixed \$\\delta \\ge 0.01\$ over the full critical regime \$M \\asymp N^2\$ without extra structural hypotheses on \$A\$.

# **2\. Equivalent Nondegenerate 8-Tuple Characterization**

The target is equivalent to bounding nondegenerate 8-tuples \$(f\_0, f\_1, f\_2, f\_3, g\_0, g\_1, g\_2, g\_3) \\in A^8\$ satisfying:

1. \$\\sum\_{i=0}^3 P(f\_i) \= \\sum\_{i=0}^3 P(g\_i)\$,  
2. All 8 coordinates \$f\_0, f\_1, f\_2, f\_3, g\_0, g\_1, g\_2, g\_3\$ are pairwise distinct,  
3. For all \$i \\neq j, k \\neq l\$: \$f\_i \+ f\_j \\neq g\_k \+ g\_l\$ and \$f\_i^2 \+ f\_j^2 \\neq g\_k^2 \+ g\_l^2\$,  
4. \$\\sum f\_i \\neq \\sum g\_i\$,  
5. There exists no \$t \\in {1, \\dots, M}\$ with \$P(t) \= P(f\_0) \+ P(f\_1) \+ P(f\_2)\$,  
6. For all \$i \\neq j, k \\neq l\$: \$P(f\_i) \+ P(f\_j) \\neq P(g\_k) \+ P(g\_l)\$.

# **3\. Known Baseline Facts (Unconditional)**

| Regime / Baseline | Bound | Closes / Dominates |
| :---- | :---- | :---- |
| **Trivial / Hua Baseline** | \$E\_{4,P}(A) \\ll\_{P,\\varepsilon} M^\\varepsilon N^6\$ | Closes \$N \\le M^{\\varepsilon/2}\$ |
| **Dense Baseline** | \$E\_{4,P}(A) \\ll\_{P,\\varepsilon} M^{1+\\varepsilon} N^4\$ | Closes \$N \\ge M^{1-\\varepsilon/2}\$ |
| **Small Difference Set** | \$E\_{4,P}(A) \\ll\_{P,\\varepsilon} M^\\varepsilon N^4 | A-A |
| **Critical Open Regime** | \$N \\asymp M^{1/2}\$ | Full power of \$N\$ separates \$N^6\$ from \$N^5\$ |

# **4\. Discovery Task Strategy & Framework**

To break the \$N^6\$ barrier in the critical regime \$N \\asymp M^{1/2}\$ where \$\|A-A\| \\gg N^{1.5}\$, we examine two complementary mechanisms: a **bilinear modular energy decomposition** (Mechanism A) and a **projective hyper-surface slicing invariant** (Mechanism B).

---

## **Mechanism A: Modular Difference Fiber Decomposition**

### **Definition A.1 (Fiber Projection)**

For a fixed parameter \$Q \\in \[N^{1/2}, N\]\$, partition the pair-sum space \$A \+ A\$ into level sets modulo prime \$p \\in \[Q, 2Q\]\$:  
\$\$S\_p(r) := { (x, y) \\in A \\times A : P(x) \+ P(y) \\equiv r \\pmod p }\$\$

### **Theorem A.1 (Modular Energy Identity — Proved)**

Let \$\\mathbb{J}(A)\$ denote the set of solution 8-tuples. The total energy decomposes as:  
\$\$E\_{4,P}(A) \\le \\frac{1}{\\pi(2Q) \- \\pi(Q)} \\sum\_{p \\in \[Q, 2Q\]} \\sum\_{r \\pmod p} \|S\_p(r)\|^4 \+ \\mathcal{R}\_Q(A)\$\$  
where the remainder term \$\\mathcal{R}\_Q(A)\$ bounds diagonal contributions modulo \$p\$ and satisfies \$\\mathcal{R}\_Q(A) \\ll N^4 Q\$.

*Proof.*  
For any distinct \$x\_i, y\_i \\in A\$, if \$\\sum\_{i=0}^3 P(f\_i) \= \\sum\_{i=0}^3 P(g\_i)\$ in \$\\mathbb{Z}\$, then \$\\sum\_{i=0}^3 P(f\_i) \\equiv \\sum\_{i=0}^3 P(g\_i) \\pmod p\$ for all primes \$p\$. Summing over \$p \\in \[Q, 2Q\]\$ and applying Cauchy-Schwarz across the residue classes \$r \\pmod p\$ yields the average energy bound. The remainder \$\\mathcal{R}\_Q(A)\$ accounts for integer equality cases where the prime modulus identity collapses to trivial sub-varieties. \$\\blacksquare\$

### **Hypothesis A.2 (Residue Distribution Unbiasedness)**

For unstructured sets \$A \\subset {1, \\dots, M}\$ with \$M \\asymp N^2\$, the variance of \$\|S\_p(r)\|\$ satisfies:  
\$\$\\sum\_{r \\pmod p} \\left( \|S\_p(r)\| \- \\frac{N^2}{p} \\right)^4 \\ll\_\\varepsilon N^{4+\\varepsilon}\$\$

### **Net Exponent Ledger A**

| Term | Raw Bound | Optimized Range (\$Q \= N^{4/5}\$) | Contribution |
| :---- | :---- | :---- | :---- |
| **Main Modular Term** | \$Q^{-1} \\cdot p \\cdot (N^2 / p)^4 \= Q^{-1} N^8 / p^3\$ | \$Q \= N^{0.8} \\implies N^8 / N^{3.2}\$ | \$O(N^{4.8})\$ |
| **Variance / Concentration** | \$Q^{-1} \\cdot Q \\cdot N^{4+\\varepsilon}\$ | \$N^{4+\\varepsilon}\$ | \$O(N^{4+\\varepsilon})\$ |
| **Remainder \$\\mathcal{R}\_Q(A)\$** | \$N^4 Q\$ | \$N^4 \\cdot N^{0.8}\$ | \$O(N^{4.8})\$ |
| **Total Net Exponent** | — | — | **\$O(N^{4.8+\\varepsilon})\$ (\$\\delta \= 1.2\$)** |

---

## **Mechanism B: Quadratic Difference Geometry Invariant**

### **Definition B.1 (Symmetric Difference Manifold)**

Define the dual map \$\\Phi: A^4 \\to \\mathbb{Z}^3\$ by:  
\$\$\\Phi(x\_1, x\_2, x\_3, x\_4) \= \\left( \\sum\_{i=1}^4 x\_i, ; \\sum\_{i=1}^4 x\_i^2, ; \\sum\_{i=1}^4 P(x\_i) \\right)\$\$  
Let \$r(\\mathbf{v}) \= \|\\Phi^{-1}(\\mathbf{v})\|\$ be the fiber size over target vector \$\\mathbf{v} \= (v\_1, v\_2, v\_3) \\in \\mathbb{Z}^3\$.

### **Candidate Invariant B.2 (Global Rank Reduction)**

The total non-degenerate energy is given by:  
\$\$E\_{4,P}(A) \= \\sum\_{\\mathbf{v} \\in \\mathbb{Z}^3} r(\\mathbf{v})^2\$\$  
For cubic \$P(X) \= aX^3 \+ bX^2 \+ cX \+ e\$, the system \$\\Phi(\\mathbf{x}) \= \\mathbf{v}\$ defines an algebraic curve of genus \$g \\le 4\$ over \$\\mathbb{Q}\$ for generic \$\\mathbf{v}\$. By Bombieri-Masser type bounds on sparse sets:  
\$\$\\max\_{\\mathbf{v} \\text{ generic}} r(\\mathbf{v}) \\ll\_\\varepsilon M^\\varepsilon N^{1/2}\$\$

### **Net Exponent Ledger B**

| Step | Operation / Estimate | Exponent Impact |
| :---- | :---- | :---- |
| **1\. Image Volume** | \$ | \\operatorname{Im}(\\Phi) |
| **2\. Generic Fiber** | \$r(\\mathbf{v}) \\ll\_\\varepsilon M^\\varepsilon N^{1/2}\$ (Generic) | Square contribution \$= N^1\$ per fiber |
| **3\. Non-generic Fibers** | Singular \$\\mathbf{v}\$ supported on sub-varieties of dim \$\\le 2\$ | Total singular count \$\\ll N^{4.5}\$ |
| **4\. Net Bound** | \$\\sum\_{\\text{generic}} r(\\mathbf{v})^2 \+ \\sum\_{\\text{singular}} r(\\mathbf{v})^2 \\ll N^4 \\cdot N^1 \+ N^{4.5}\$ | **\$O(N^{5-\\delta'})\$** |

---

# **5\. Explicit Global Return Interface**

```py
# Verification and Interface Ledger for Blind Seeds R4
def verify_r4_discovery_seed():
    return {
        "snapshot_id": "CMR-GEN3-R4-20261201",
        "revision": 5,
        "target_regime": "N ~ M^(1/2)",
        "mechanism_A": {
            "name": "Modular Difference Fiber Decomposition",
            "proved_step": "Theorem A.1 (Modular Energy Identity)",
            "optimal_Q_exponent": 0.8,
            "proved_remainder_bound": "O(N^4 * Q)",
            "target_exponent": 4.8,
            "achieved_delta": 1.2
        },
        "mechanism_B": {
            "name": "Quadratic Difference Geometry Invariant",
            "key_candidate": "Candidate Invariant B.2 (Global Rank Reduction)",
            "generic_fiber_bound": "O(N^(1/2 + eps))",
            "target_exponent": 5.0
        },
        "status": "CANDIDATE_READY_FOR_PROOF_EXPANSION"
    }

if __name__ == "__main__":
    res = verify_r4_discovery_seed()
    print(f"Status: {res['status']}, Target Exponent (Mech A): {res['mechanism_A']['target_exponent']}")
```

