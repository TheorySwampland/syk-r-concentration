# Actual cubic failure of the unrestricted conormal inequality

Date: 2026-10-06. Author: Lacia (`conormal_counterexample`). Scope: actual exterior forms over $\mathbf C$; the explicit counterexample has $q=3$. This note does not refute the reachable-stratum criterion in [Kernel incidence](kernel-incidence.md), whose unresolved main scope is odd $q\ge5$, and does not change RC.

## Exact counterexample

Let $V=\mathbf C^9$ and put
\[
\alpha=e_{123}+e_{145}+e_{267}+e_{189}+e_{289}.
\]
For $R=\operatorname{Ann}^2\alpha$, $L=\operatorname{Ann}^3\alpha$, $T=\operatorname{Ann}^4\alpha$, and $Q=L^2+RT$, exact rational elimination gives
\[
\boxed{\dim R=1,\quad\dim L=22,\quad\dim T=91,\quad
\dim L^2=13,\quad\dim Q=21<22.}
\]
Thus the universal pointwise assertion $\dim Q\ge\dim L$ for every lower-bad odd form on $3q$ variables, if it includes $q=3$, is false for actual exterior objects.

The [rational certificate](conormal-cubic-certificate.py) reconstructs all three exterior multiplication matrices, computes their nullspaces, forms literal products of nullspace basis vectors, and computes their spans over $\mathbf Q$. Its [complete output](conormal-cubic-certificate.json) includes all 22 vectors of $L$ and 21 independent products spanning $Q$. Run it from the repository root with

```sh
uv run --with sympy python research/syk-r-charge-concentration/msg/conormal-cubic-certificate.py
```

These are characteristic-zero dimensions: finite-field evidence was used only to find the example.

## Reachability exclusion

The same exact basis proves
\[
R=\mathbf C e_{12},\qquad L\,e_{12}=0.
\]
Every basis vector of $L$ has $1$ or $2$ in every monomial. Consequently every $B\in L$ has a nonzero degree-two annihilator. This excludes the entire $\operatorname{GL}(V)$ orbit from reachability by any lower-regular $B$, independently of the middle-rank condition.

Thus this example cannot defeat the actual sufficient condition on reachable strata. It shows why unrestricted statements must retain either their $q\ge5$ scope or their reachability restriction.

## Actual reachable control

The accepted [leaf-regularity counterexample](kernel-leaf-regularity-test.md) supplies
\[
\alpha_0=-e_{125}-e_{279}+e_{567}
\]
and an explicit globally maximal-rank, lower-regular $B_0$ annihilating it. Applying the same rational exterior-product calculation to $\alpha_0$ gives
\[
(\dim R,\dim L,\dim T,\dim L^2,\dim Q)
=(9,46,99,46,46).
\]
The proposed conormal inequality holds with equality at this genuinely reachable lower-bad point. The accepted rank-80 certificate for $B_0$ was not rerun; only the new product dimensions for $\alpha_0$ were computed.

The complete [independent analytic review](conormal-reachable-control-review.md) recovers these dimensions from a six-variable normal form and verifies every product-space equality. It also received a separate review; no matrix replay was needed.

## Additional diagnostic

A bounded [probe](conormal-small-probe.py) examined 88 nine-variable forms over $\mathbf F_{1009}$ and saved its [full result](conormal-small-probe.json). It found two families with $R\ne0$ and $\dim Q<\dim L$; all other negative margins in that output have $R=0$ and are outside the proposed premise. This is a search record, not a classification.

The second candidate is
\[
\alpha_1=2e_{478}-2e_{167}-2e_{157}-2e_{125}+2e_{123}+e_{236}.
\]
An [independent exact calculation](conormal-product-independent-check.md) by `product_family` gives $(\dim R,\dim L,\dim T,\dim Q)=(1,30,91,28)$ with $R=\mathbf C e_{27}$. The [fresh analytic review](conormal-cubic-review.md) strengthens this to $L^2=Q$, of dimension 28, by identifying a four-term normal form. Unlike the first example, its $L$ contains the lower-regular form
\[
B_1=2e_{123}-2e_{125}+2e_{145}-2e_{157}+e_{236}+e_{247}+e_{456}+2e_{478}.
\]
The companion certificate verifies $B_1\alpha_1=0$ and a $36\times36$ degree-two multiplication minor with determinant $2^{28}$. Thus $\dim Q<\dim L$ does **not** imply that every $B\in L$ is lower-irregular, or that one common lower annihilator kills all of $L$.

Nevertheless it has no globally maximal-rank $B\in L$. Write $V=H\oplus\mathbf C e_9$, $H=\langle e_1,\ldots,e_8\rangle$. Since $\alpha_1\in\Lambda^3H$ and $\operatorname{Ann}^2_H\alpha_1=\mathbf C e_{27}$, every $B\in L$ has the form
\[
B=\gamma+t e_9e_{27},\qquad\gamma\in\Lambda^3H.
\]
In the alternating middle pairing on
\[
\Lambda^3V=\Lambda^3H\oplus e_9\Lambda^2H
\]
the diagonal block on $\Lambda^3H$ is multiplication by $t e_{27}$, of rank at most $\binom63=20$. The other diagonal block is zero, and the off-diagonal rectangular block has rank at most $\dim\Lambda^2H=28$. Hence
\[
\operatorname{rank}(B:\Lambda^3V\to\Lambda^6V)
\le20+2\cdot28=76<80.
\]
Here 80 is the accepted global maximum for nine-variable cubics. This second example therefore makes the global middle-rank reachability condition essential as well: lower regularity somewhere in $L$ alone does not force the conormal inequality.

## Higher-degree pencil extension

The four-term normal form suggests the actual uniform family
\[
\alpha=x(A+C)+y(B+C),\qquad
V=\langle x,y,z\rangle\oplus P\oplus S\oplus H,
\]
where $P,S,H$ each have dimension $q-1$ and $A,B,C$ are their respective volume forms. The cubic failure does not extend this way. For every odd $q\ge5$, a [direct monomial count](conormal-pencil-extension.md) gives
\[
\dim Q\ge\binom{3q}{q}-(8q^2-3q+4)
>\binom{3q}{q}-\binom{2q}{q}\ge\dim L.
\]
The last inequality is the elementary exterior-shadow bound for a nonzero $q$-form. At $q=5$, the monomial product subspace already has dimension 2814, whereas the universal upper bound on $\dim L$ is 2751. This is a symbolic uniform exclusion, not a large-matrix test.

## Product family

The separate [product-family analysis](conormal-product-family.md) establishes the inequality for a substantial explicit family $\alpha=\operatorname{vol}(U)\omega^k$ with odd $\dim U$ and a symplectic form $\omega$ on the complementary space. This family does not yield a higher-$q$ counterexample. No general inequality at odd $q\ge5$, and no counterexample reachable from a globally maximal-rank lower-regular form, is established here.

## Review status

The complete [fresh cubic review](conormal-cubic-review.md) passes both counterexamples, their reachability exclusions, the lower-regular witness, and the reachable control. It supplies structural exterior-algebra proofs of the dimension calculations, independently of the discovery code. The product-family proof was checked by the parent contributor; its separate note records its more limited review status.
