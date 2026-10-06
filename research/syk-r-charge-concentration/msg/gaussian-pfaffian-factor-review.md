# Independent review of the Gaussian Pfaffian factor reduction

Date: 2026-10-06. Reviewer: `/root/novel_bridge/width_literature/septic_repair`. Verdict: **PASS**, with no correction required. The reviewer did not contribute to the source result. The Markdown style skill is applied.

## Source

The complete reviewed source is [Odd Gaussian Pfaffian coefficients have forced exterior factors](gaussian-pfaffian-factor-reduction.md), equations (1)–(21), with SHA-256:

```text
878cec7bf807e1abc9a9486aa05c34652f0456a797649bfb4578b4a396849043
```

The source hash was verified again before writing this report. The source remains unchanged.

## Check

* The exterior exponential has the stated Pfaffian coefficients and factorial normalization. Splitting the auxiliary alternating form into a nondegenerate even block and its radical is valid for every auxiliary block, including the zero block. The auxiliary basis change contributes only a nonzero scalar.
* The determinant-one congruence in (7) is correct, including the plus sign in the effective two-form. The zero radical columns produce no additional radical coupling. Extracting the radical variables gives exactly the sign $(-1)^{r(r-1)/2}$. Odd auxiliary dimension forces odd positive radical dimension.
* Formula (2) and the vanishing criterion (11) are valid: independent forced factors reduce the remaining power to the quotient, where its nonvanishing is equivalent to residual alternating rank at least $q-r$. Dependent factors and $r>q$ give zero.
* The Schur identity was checked directly in [Okada, Proposition 2.2, equation (2.7)](https://arxiv.org/pdf/1706.01029). Its sign convention agrees with the source. Adjoining the auxiliary parameter zero gives entries $K_{0i}=1$, so the positive family satisfies (14) exactly.
* The forced-factor ideal gives the lower bound (15), with no incoming boundaries for $p<q$. The closed-GCW exclusion threshold $N\geq q+3$ is correct.
* For small sums, the cycle space (17) has the stated dimension, and the entire degree-$q$ boundary space is the line $\mathbb C C$. This proves (18)–(19). When $r=q$, either the volume class survives or the stated replacement using a vector outside $U$ supplies a nonboundary cycle. Thus (20) includes the exceptional case.
* The incidence over $\operatorname{Gr}(R,V)$ is closed, and its projection to the coefficient space is proper. The same obstruction therefore holds for border sums, including limits whose summand factors do not converge individually.
* At $N=3q+1$, the uniform bound for $R\leq q-1$ is $2q+1$. Equation (21) is positive, and the unique central degree in residue zero is $2q$, as checked against the [frozen RC definition](../input/conjectures.baseline.tex). Hence the degree-$q$ obstruction violates the required placement in this nonzero-index residue.

## Independent check and scope

The separately delegated reviewer `/root/novel_bridge/width_literature/septic_repair/general_descent`, which also did not contribute to the source, independently checked the complete small-superposition and border section. It confirmed the quantitative bound, the $R=q$ boundary exception, the proper Grassmannian projection, and the first-boundary index and center.

This review used direct algebraic reasoning, source reading, and verification of the cited primary identity. No numerical rank probe, matrix computation, or certificate replay was used. Only this review file was written.

The accepted conclusion restricts Gaussian candidate constructions and their small border sums. It proves no positive generic RC case, no generic failure of RC, and no sufficiency of $q+1$ summands.
