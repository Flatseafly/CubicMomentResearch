# BLIND\_SEEDS.md — Blind Research Seed (Window B Only · Gen 3 Round 1\)

**Snapshot ID**: `CMR-GEN3-R1-20261201`  
Independently explore the mathematical problem stated below. No particular proof strategy or auxiliary mathematical framework is prescribed. Clearly distinguish proved claims from hypotheses.

## 1\. Formal Target

Prove that for every integer cubic polynomial P in Z\[X\] (deg P \= 3\) and every eps \> 0, there exists C \= C(P, eps) \> 0 such that for all M \>= 2 and every subset A subset of {1, ..., M} with \|A\| \= N \> M^(eps/3), E\_{4,P}(A) := int\_0^1 \|sum\_{x in A} e(alpha \* P(x))\|^8 d(alpha) \<\<*{P,eps} M^eps \* N^5, equivalently the restricted-type discrete restriction bound \|\|T\_P a\|\|*{L^8(T)} \<\<*{P,eps} M^eps \* \|\|a\|\|*{l^(8/5)}.

## 2\. Exact Non-Degenerate Solution Count Formulation

Equivalently, bound by C \* M^eps \* N^5 the number of ordered 8-tuples (f, g) in A^4 x A^4 satisfying:

1. sum\_{i=0}^3 P(f\_i) \= sum\_{i=0}^3 P(g\_i),  
2. All 8 coordinates f\_0,...,f\_3,g\_0,...,g\_3 are pairwise distinct,  
3. For all i \!= j, k \!= l: f\_i \+ f\_j \!= g\_k \+ g\_l and f\_i^2 \+ f\_j^2 \!= g\_k^2 \+ g\_l^2,  
4. sum f\_i \!= sum g\_i,  
5. There is no t in {1,...,M} with P(t) \= P(f\_0)+P(f\_1)+P(f\_2),  
6. For all i \!= j, k \!= l: P(f\_i)+P(f\_j) \!= P(g\_k)+P(g\_l).

## 3\. Known Baseline Facts (Unconditional)

- **Trivial / Hua baseline**: E\_{4,P}(A) \<\< M^eps \* N^6 (already closes N \<= M^(eps/2)).  
- **Dense baseline**: E\_{4,P}(A) \<\<\_{P,eps} M^(1+eps) \* N^4 (already closes N \>= M^(1 \- eps/2)).  
- **Small difference set**: E\_{4,P}(A) \<\< M^eps \* N^4 \* \|A \- A\| (closes \|A \- A\| \<= M^(eps/2) \* N).  
- **Critical open regime**: N \~ M^(1/2) (and general intermediate sparsity M^(eps/2) \< N \< M^(1 \- eps/2)), where a full power of N separates N^6 from N^5.  
- **First milestone**: Any unconditional global saving E\_{4,P}(A) \<\<\_{P,eps} M^eps \* N^(6 \- delta) with fixed delta \>= 0.01 over the full critical regime without extra structural hypotheses on A.

## 4\. Your Task (Discovery Mode)

Propose **1–2 genuinely new proof mechanisms, global invariants, or asymptotic counterexample constructions** directly attacking the gap between N^6 and N^5 (or refuting it). You may use heuristic analysis and cross-domain ideas; clearly label unproved claims as `hypothesis` or `candidate`.