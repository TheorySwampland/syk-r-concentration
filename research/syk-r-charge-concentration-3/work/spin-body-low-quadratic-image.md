# Base-point-free quadratic spans in the critical body

Date: 2026-10-28. Status: the quadratic-ideal and actual body consequences below are proved. Independent review pending. The structured auxiliary span-three locus remains outside this note.

Keep the fixed body $Z=E_{2h+2}\otimes H$, source degree $2h$, and ternary ring S as in [the quadratic-image classification](spin-body-quadratic-shadow.md).

## Four base-point-free quadrics kill every cubic

Let $W\subset S_2$ be base-point-free in $\mathbb P^2$ and have dimension at least four. Choose three sufficiently general quadrics in W forming a regular sequence. Their quotient B is a complete intersection with Hilbert function

$$
(1,3,3,1).
$$

Choose a fourth quadric in W outside their span. Its class in $B_2$ is nonzero. The perfect complete-intersection pairing $B_2\times B_1\to B_3$ says that multiplication of that class by some linear form is nonzero. Since $B_3$ is one-dimensional, the extra quadric kills the entire top. Therefore

$$
\boxed{\mathfrak m^3\subset (W).}
\tag{1}
$$

This is an actual ideal containment, not a statement about the ranks of independently chosen auxiliary matrices.

## The body consequence

Suppose $\alpha\ne0$ in $\Lambda^{2h}Z$ is killed by W. Equation (1) gives $\mathfrak m^3\alpha=0$. Every actual body channel present at degree $2h$ has its only socle at degree at least $2h+4$. Therefore every nonzero component of $\alpha$ must have socle exactly $2h+4$, by the same level argument in the quadratic-image note.

Only the two bottom channels

$$
(a,b)=(h,0),\qquad (h-1,2)
\tag{2}
$$

can occur. Because $\dim W\ge4$, the actual image $S_2\alpha$ has dimension at most two. The second channel in (2) has quadratic image of dimension at least three for every nonzero vector, as proved in the cited note. It is absent. Thus

$$
\boxed{
\alpha\in V_{\operatorname{Sp}(E)}(2^h)
\otimes\text{the scalar bottom of }V_{(1,1)}^{\operatorname{Sp}_4},
\qquad W\subseteq\mathcal H_2(Q_B).}
\tag{3}
$$

The fixed bare-channel determinant from [the anisotropy theorem](spin-compound-anisotropy.md) is nonzero on a nonempty actual net open for $h\ge3$. Hence a rank-one raw tensor $A_0\otimes\alpha$ whose correlated quadratic coefficient span $W_{A_0}$ is base-point-free and has dimension at least four cannot survive on that open.

## The auxiliary scope and the remaining span three

On a constant-corank-one actual net, a nondecomposable auxiliary bivector $A_0$ has base-point-free $W_{A_0}$. Indeed, a projective base point x would give

$$
\Lambda^2\Omega(x)A_0=0.
$$

The kernel of $\Lambda^2\Omega(x)$ is $P(x)\wedge U$, whose nonzero vectors are decomposable. This contradicts the assumed auxiliary rank at least four.

Thus, for such an auxiliary vector, (3) excludes every coefficient span of dimension at least four on the stated bare-channel open. A base-point-free system in three variables cannot have dimension one or two, so the only remaining rank-one raw possibility has

$$
\boxed{\dim W_{A_0}=3,\qquad (W_{A_0})\text{ is a complete intersection of three quadrics}.}
\tag{4}
$$

In that case $\mathfrak m^4\subset(W_{A_0})$. The same body-level argument confines any annihilated source to bottom degree at least $2h-2$. Besides the two channels in (2), the only possible additional body labels are

$$
(h-1,0),\qquad(h-2,2),\qquad(h-3,4),
\tag{5}
$$

with nonexistent negative labels omitted. This is a necessary boundary-channel restriction for that rank-one stratum, not an assertion that any of these channels survives or that the whole raw source has bounded partition size.

The actual auxiliary classification of (4), including its Pfaffian embedding and coefficient correlations, belongs to the separate coefficient-stratum branch. No generic six-matrix substitution or full kernel bound is made here.

No finite physical instance, numerical rank certificate, independent re-review, RESULT edit, or commit was used.
