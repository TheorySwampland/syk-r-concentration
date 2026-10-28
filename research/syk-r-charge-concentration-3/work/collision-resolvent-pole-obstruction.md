# Independent resolvent poles generate a Boolean module

Date: 2026-10-28. Status: the exact contraction formula and the Boolean-module obstruction below are proved. They obstruct a pole-based operator closure ansatz; they do not prove nonclosure or a nonzero kernel for the actual collision recursion. Independent review is pending.

The [Möbius resolvent theorem](mobius-collision-resolvent.md) says that each fractional linear lowering has cube zero on the top third-power kernel. It is natural to ask whether the common affine coefficient family and partial fractions keep the number of independent projector poles bounded through repeated source repair. At the level of the actual shared-weight contraction operators, they do not. Even the smaller central second-power line generates a full Boolean module for every collection of at most q distinct poles.

The [actual gauge support](collision-gauge-support.md) and the current-word filtration remain valid. The result here explains why their one-step truncations cannot simply be reused with a fixed pole count. A successful closed state must exploit further relations from the simultaneous H,G rows and their source-image quotient.

## The central line and its resolvents

Let D have $2q$ sites with pairwise-distinct weights $w_i$, and put

$$
P(t)=\prod_{i\in D}(t-w_i),\qquad
R_q(w)=\sum_{|I|=q}
\frac{\Delta(w_I)^2}{\prod_{i\in I}P'(w_i)}z_I.
\tag{1}
$$

This is the nonzero central line from [the conformal-kernel theorem](conformal-kernel.md). In particular

$$
f_DR_q=0,\qquad F_w^2R_q=0.
$$

These properties also follow immediately from Lagrange interpolation: the coefficient after f is a barycentric sum of a polynomial of degree $2q-2$; applying $F_w$ once gives the analogous vector $R_{q-1}$, and applying it again gives zero.

For a pole $s\notin\{w_i\}$ define the actual shared-weight lowering

$$
B(s)=\sum_{i\in D}\frac{f_i}{w_i-s}.
\tag{2}
$$

No independent matrix entries are introduced. Every B(s) is a fractional linear reweighting of the same w.

## Exact mixed contraction

For distinct poles $s_1,\ldots,s_m$, all avoiding the sites, and $0\le m\le q$, one has

$$
\boxed{
\begin{aligned}
B(s_1)\cdots B(s_m)R_q
={}&\frac{(-1)^m\Delta(s_1,\ldots,s_m)^2}
{\prod_{a=1}^{m}P(s_a)}\\
&\quad\cdot\sum_{|I|=q-m}
\frac{\Delta(w_I)^2
\prod_{i\in I}\prod_{a=1}^{m}(w_i-s_a)^2}
{\prod_{i\in I}P'(w_i)}z_I.
\end{aligned}}
\tag{3}
$$

In particular,

$$
\boxed{
B(s_1)\cdots B(s_q)R_q
=\frac{(-1)^q\Delta(s_1,\ldots,s_q)^2}
{\prod_{a=1}^qP(s_a)}\ne0.}
\tag{4}
$$

For a proof, use the rational Lagrange identity

$$
\sum_i\frac{Q(w_i)}{(w_i-s)P'(w_i)}
=-\frac{Q(s)}{P(s)}
\qquad(\deg Q\le2q-1).
\tag{5}
$$

It is the partial-fraction expansion of $Q(s)/P(s)$, with the denominator sign reversed. Suppose (3) is known after m contractions and extract the coefficient of $z_J$ with $|J|=q-m-1$ after the next contraction. The required numerator polynomial is

$$
Q(t)=\prod_{j\in J}(t-w_j)^2
\prod_{a=1}^{m}(t-s_a)^2,
$$

whose degree is always $2q-2$. Its values at the sites in J vanish, so the sum over the missing site may be extended to all sites. Equation (5) supplies one minus sign, the new denominator $P(s_{m+1})$, the new Vandermonde factors $\prod_a(s_{m+1}-s_a)^2$, and the new factors $\prod_j(w_j-s_{m+1})^2$. This proves the induction.

Every vector in (3) is nonzero: all displayed coefficients are nonzero under the assumptions. Specializing two of the poles to the same s is legitimate away from the site poles and gives

$$
\boxed{B(s)^2R_q=0.}
\tag{6}
$$

Thus each individual resolvent already has square zero on the central line, while products at distinct poles survive through degree q.

## Exact Boolean cyclic module

Fix $m\le q$ distinct poles and let $\mathcal V_m$ be the cyclic module generated from $R_q$ by their commuting lowerings. Equation (6) and commutativity give a surjective graded map

$$
\mathbb C[y_1,\ldots,y_m]/(y_1^2,\ldots,y_m^2)
\longrightarrow\mathcal V_m,
\qquad y_I\longmapsto\left(\prod_{a\in I}B(s_a)\right)R_q.
\tag{7}
$$

It is injective. If a nonzero homogeneous kernel element contained the monomial $y_I$ with nonzero coefficient, multiply it by $y_{I^c}$. Every other monomial of the same degree is killed by a square, while the selected term becomes a nonzero multiple of $y_1\cdots y_m$. This would contradict the nonvanishing of its image in (3). Different homogeneous degrees map to different exterior degrees, so this argument also excludes an inhomogeneous relation.

Therefore

$$
\boxed{\mathcal V_m\cong T_m,\qquad
\dim\mathcal V_m=2^m.}
\tag{8}
$$

Its contraction ideal has nilpotency index exactly $m+1$. In particular, no bound independent of q on the number of independent pole directions, or on their joint nilpotency index, follows from the individual Möbius square/cube identities.

The graded profile is exactly $\binom mk$ in contraction degree k. Since each $B(s_a)$ is a linear combination of the local deletion currents, the full current filtration $\mathcal J_r(R_q)$ from [the actual state-support theorem](collision-state-support.md) contains every such word of length at most r. Therefore

$$
\boxed{
\dim\mathcal J_r(R_q)\ge
\sum_{k=0}^{\min(r,m)}\binom mk
\qquad(m\le q).}
\tag{8a}
$$

This is a lower bound on the actual current-generated field space, not a rank bound on a collision normal. Choosing $m=q$ makes the absence of a uniform nilpotency horizon explicit.

## The same fixed affine coefficient already supplies all poles

The operators in (2) arise from precisely the projector resolvents of one actual affine D family. Fix

$$
a_i=d+t w_i
$$

over the rational field of the nonzero formal parameter t. For an auxiliary projector parameter $\tau$, set

$$
s=-\frac{1+\tau d}{\tau t}.
$$

Then

$$
\frac{a_i}{1+\tau a_i}
=\frac1\tau-\frac1{\tau^2t}\frac1{w_i-s}.
$$

Every vector in the cyclic module (8) is ordinary primitive, because all contractions commute with f. Hence its actual resolvent action is exactly

$$
\boxed{
F_{a/(1+\tau a)}\bigm|_{\mathcal V_m}
=-\frac1{\tau^2t}B(s)\bigm|_{\mathcal V_m}.}
\tag{9}
$$

Distinct auxiliary projector parameters supply distinct poles while a,w,d,t stay fixed. Partial fractions in the single site variable can rewrite coefficients, but they cannot remove the independent operator words certified by (8). Those words already occur inside one shared-coefficient resolvent algebra.

## Exact limitation for the collision recursion

The central line used here lies in $\ker F_w^2$, which is a relation subspace for the additional graph quotient $\ker F_w^3/\ker F_w^2$. Equations (3)–(9) do not define operations on that quotient, and they are not a higher-normal detector of the graph. This is the same source-dependence issue that the [actual kernel Gaudin closure](actual-kernel-gaudin-closure.md) keeps explicit.

Nor is a product of auxiliary resolvents automatically a surviving actual Schur coefficient. The true matrix fixes their coefficients and can cancel combinations between H,G, the four rows, and different source corrections. Such cancellation remains a possible closure mechanism. The theorem only excludes obtaining a uniform fixed-pole closure from the common affine weights, individual Möbius nilpotence, and partial fractions alone.

The next substantive target is therefore the actual correlated combination after each old-image repair, rather than a smaller ambient pole algebra. No finite physical case, numerical rank certificate, or independent re-review was used.
