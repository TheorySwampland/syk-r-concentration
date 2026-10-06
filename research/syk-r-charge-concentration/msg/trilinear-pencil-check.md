# Independent check of the exterior pencil deduction

**Status:** pass. **Scope:** only the section “Large exterior square-zero subspace” of [the trilinear note](trilinear-kernel-progress.md), for odd $q\ge3$. The adjacent Laughlin form and polynomial-plane cycle theorem are accepted inputs here; this check does not re-prove or re-audit them.

**Reviewed source binding:** full-file SHA-256 `b3901a4341527f9b1a84213a1187a1b4f2e14f2346bf2a3321358c0d7f3525ec`; scoped-section SHA-256 `55d3c85a53a2649d616f5663e4a6f987ebbe0f1572c4915335931e61be6da7e5`. The section digest covers the exact UTF-8 bytes beginning with `## Large exterior square-zero subspace` and ending immediately before `## Direct graded Lie obstruction`, including the intervening blank line. This is a component review, not a whole-source disposition.

The imported statements are that $E=\mathbb C[z]_{\le3q-3}$ admits $D\in\Lambda^qE$ for which multiplication $D:\Lambda^{q-1}E\to\Lambda^{2q-1}E$ is an isomorphism, and that

$$
\alpha_f=f^2\wedge zf^2\wedge\cdots\wedge z^{q-1}f^2
\in\operatorname{Ann}^q_E(D)
\qquad(\deg f\le q-1).
$$

## Pencil dimension and square-zero property

Set $U=\mathbb C[z]_{\le q+1}\subset E$. Each factor of $\alpha_{s+tz}$ belongs to $U$, so $P=\operatorname{span}\{\alpha_{s+tz}\}$ lies in $\Lambda^qU$. Since $\dim U=q+2<2q$, the product of every two elements of $P$ is zero.

Under the injective alternating-polynomial realization of the exterior power,

$$
\alpha_{s+tz}\longmapsto
\Delta_q(x)\prod_{i=1}^q(s+tx_i)^2
=\sum_{j=0}^{2q}s^{2q-j}t^j\Delta_q(x)c_j(x).
$$

Each $c_j$ is nonzero and homogeneous of total degree $j$: expand each factor as $s^2+2stx_i+t^2x_i^2$, and choose exponents in $\{0,1,2\}$ with sum $j$. The resulting nonzero coefficients cannot cancel over $\mathbb C$. Multiplication by the nonzero polynomial $\Delta_q$ preserves nonzeroness. Distinct total degrees make the $2q+1$ coefficient vectors independent. Every variable has degree at most $q+1$, so these vectors all remain in the realization of $\Lambda^qU$; there is no truncation issue. Evaluating $s=1$ at $2q+1$ distinct values of $t$ gives an invertible Vandermonde system, so the polynomial values span all coefficient vectors. Therefore $\dim P=2q+1$.

## Independence and lower injection

If $D$ were supported in a proper subspace of $E$, it would lie in $\Lambda^qH$ for some hyperplane $H\subset E$ with $\dim H=3q-3$. The imported injection would then restrict to an injection $\Lambda^{q-1}H\to\Lambda^{2q-1}H$, contradicting

$$
\binom{3q-3}{q-1}>
\binom{3q-3}{q-2}=
\binom{3q-3}{2q-1}.
$$

Thus $D$ has full support in $E$. Because $q+2<3q-2$ for $q\ge3$, this proves $D\notin P$.

Injection at degree $q-1$ also implies injection at every smaller nonnegative degree. Indeed, a nonzero lower-degree cycle could be wedged with a suitable basis monomial to give a nonzero degree-$(q-1)$ cycle, a contradiction. Such a monomial exists by extending an index set of a nonzero coefficient.

For a two-dimensional spectator space $Z$ and $V=E\oplus Z$, the decomposition

$$
\Lambda^{q-1}V=
\bigoplus_{j=0}^{2}\Lambda^{q-1-j}E\otimes\Lambda^jZ
$$

is preserved in spectator degree by multiplication by $B=D$. Its three constituent maps are injective by the preceding argument. Hence $B:\Lambda^{q-1}V\to\Lambda^{2q-1}V$ is injective.

Since $q$ is odd, $D^2=0$. The imported cycle theorem gives $DP=0$, and the support argument gives $P^2=0$. Therefore

$$
K=\mathbb CD\oplus P\subseteq\operatorname{Ann}^q_V(D),
\qquad K^2=0,
\qquad\dim K=2q+2>q+1.
$$

## Full-annihilator distinction

The imported cycles $\alpha_1$ and $\alpha_{z^{q-1}}$ are nonzero monomial wedges with index ranges $[0,q-1]$ and $[2q-2,3q-3]$. The ranges are disjoint for every $q\ge3$, so their exterior product is nonzero. Thus the full annihilator is not square-zero, and $K$ is necessarily a proper subspace of it.

The conclusion that $B$ is not globally maximal endpoint rank then follows by contraposition of the separately established implication “globally maximal endpoint rank implies square-zero full annihilator.” That implication is also treated as an imported input, not re-audited here. The example rigorously disproves a bound based only on a square-zero subspace containing a lower-regular form; it does not refute the bound for a full globally maximal-rank annihilator or the R-charge concentration conjecture.
