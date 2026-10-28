# Lefschetz interface for the primitive quotient

Date: 2026-10-28. Status: the differential-power identity and the uniform obstruction to the proposed transverse symplectic-power witness below have complete arguments; independent review remains pending. Generic full-eta detector injection remains open in the dimensionally admissible range.

The unit [entry](../ENTRY.md) was read in full again. The actual quotient and complete primitive spaces are those of [pfaffian-all-primitive-detector.md](pfaffian-all-primitive-detector.md). This branch does not repeat the unrestricted minimum-rank incidence bound. No finite parameter enumeration, exterior matrix calculation, or numerical rank certificate is used.

## Actual quotient

Let $q=2r-1$, let $E$ be symplectic of dimension $2r$, and set

$$
Z=E\otimes H,\quad \dim H=2,\qquad
W=Z\oplus\mathbb Cz,\qquad
I=(L)\subset\Lambda Z,
\quad L=\langle B_+,B_0,B_-\rangle.
$$

For $2\le k\le r-1$, put $s=k-1$ and $J_k=I^k$. The accepted top-quotient identity is

$$
\bigl(\Lambda W/J_k\bigr)^{2r+k}\cong zP_s^*,
\qquad
P_s\subset\Lambda^{2r-k+1}Z.
\tag{1}
$$

If $\eta=\eta_0+z\eta_1$ and $\gamma=\gamma_0+z\gamma_1$, the detector is exactly

$$
(\gamma_0,\gamma_1)\longmapsto
[\eta_1\gamma_0-\eta_0\gamma_1]
\in(\Lambda Z/J_k)^{2r+k-1}.
\tag{2}
$$

In particular, an existing kernel on the pure $\gamma_0$ source for a proposed $\eta_1$ cannot be repaired by choosing $\eta_0$.

## Differential-power identity

Use the established all-degree identity

$$
\operatorname{Ann}_{\Lambda Z}(P_0)=I
\tag{3}
$$

from [the spin bridge](all-dimension-spin-bridge.md#the-full-annihilator-of-the-middle-body-socle). For a homogeneous exterior ideal $I$, define its contraction differential power by

$$
I^{\langle k\rangle}_{\partial}
=\left\{\gamma\in\Lambda Z:
\iota_{\xi_j}\cdots\iota_{\xi_1}\gamma\in I
\text{ for all }0\le j<k,\ \xi_i\in Z^*\right\}.
\tag{4}
$$

The condition with $j=0$ is included. Leibniz's rule shows that (4) is an exterior ideal.

**Proposition.** For the complete contraction spaces $P_s$,

$$
\boxed{\operatorname{Ann}_{\Lambda Z}(P_s)
=I^{\langle s+1\rangle}_{\partial}.}
\tag{5}
$$

**Proof.** Suppose $\gamma P_s=0$. Every contraction of $p\in P_{s-1}$ lies in $P_s$. Euler's identity

$$
\sum_i e_i\wedge\iota_{e_i^*}p=(\deg p)p
$$

therefore gives $\gamma p=0$. Contracting this identity then gives $(\iota_\xi\gamma)p=0$, because the other term contains $\gamma\iota_\xi p$. Repeating proves that every contraction of $\gamma$ of order at most $s$ annihilates $P_0$. Equation (3) gives the inclusion in (4).

Conversely, induct on $s$. The case $s=0$ is (3). If $\gamma$ satisfies (4), then both $\gamma$ and every first contraction $\iota_\xi\gamma$ satisfy the order-$s$ condition. By induction they annihilate $P_{s-1}$. Contracting $\gamma p=0$ for $p\in P_{s-1}$ now gives $\gamma\iota_\xi p=0$. Such contractions span $P_s$, proving the converse. $\square$

Every product of $s+1$ elements of $L$ belongs to (4): fewer than $s+1$ vector contractions leave at least one original quadratic factor intact. Consequently

$$
I^{s+1}\subseteq I^{\langle s+1\rangle}_{\partial}
=\operatorname{Ann}(P_s).
\tag{6}
$$

The same identity after adjoining the spectator holds coefficientwise, with the ideals extended from $\Lambda Z$.

The stronger equality $I^{\langle k\rangle}_{\partial}=I^k$ has not been established here. It is equivalent, by Frobenius double-annihilator duality, to

$$
\operatorname{Ann}(I^k)=P_{k-1}\,\Lambda Z.
\tag{7}
$$

Using the known complementary-degree identity in (1), equation (7) is exactly a level-ideal assertion: $\Lambda Z/I^k$ would have its entire exterior socle in degree $2r+k-1$. A top-degree identification alone does not prove that assertion in all degrees. Even if (7) is proved, generic injectivity of the single multiplication map (2) would still require a separate argument.

## The proposed transverse symplectic form

Split $E=F\oplus F^*$ with $\dim F=r$, choose dual bases $e_i,f_i$, and choose $a,b$ in $H$. Put

$$
Q_A=\sum_{i=1}^r(e_i a)(f_i b),\qquad
Q_B=\sum_{i=1}^r(e_i b)(f_i a),
$$

$$
B=\frac{Q_A+Q_B}{2}=B_0\in L,
\qquad
D=\frac{Q_A-Q_B}{2}.
\tag{8}
$$

Here $D$ is the suggested antisymmetric-$H$ cross-pairing, outside $L$. It is a nondegenerate two-form on $Z$. Indeed

$$
Z=A\oplus B',\qquad
A=\langle e_i a,f_i b\rangle,\quad
B'=\langle e_i b,f_i a\rangle,
$$

and $Q_A,Q_B$ are nondegenerate on their respective $2r$-dimensional summands. Thus ambient symplectic Lefschetz applies to $D$. The following shows why that ambient fact does not descend to the required quotient.

## Uniform failure of the power specialization

**Theorem.** For every $r\ge3$, take $k=2$ and $\eta_1=D^{r-1}$. For every $\eta_0\in\Lambda^{2r-1}Z$, the actual detector (2) has a kernel of dimension at least $4r$ on its pure $\Lambda^3Z$ source.

**Proof.** Both $D+B=Q_A$ and $D-B=-Q_B$ have rank $2r$, so

$$
(D+B)^{r+1}=(D-B)^{r+1}=0.
$$

Subtract and expand. All terms after the linear-$B$ term contain at least three factors from $I$, giving

$$
D^rB\in I^3.
\tag{9}
$$

One vector contraction sends $I^3$ into $I^2$. Therefore, for every $\xi\in Z^*$,

$$
D^{r-1}\gamma_\xi\in I^2,
\qquad
\gamma_\xi=D\,\iota_\xi B+rB\,\iota_\xi D
\in\Lambda^3Z.
\tag{10}
$$

The map $\xi\mapsto\gamma_\xi$ is injective. If $\xi\in A^*$, its mixed $(A,B')$ bidegree $(1,2)$ component is

$$
\frac{r-1}{4}(\iota_\xi Q_A)Q_B.
\tag{11}
$$

This is injective in $\xi$, since $Q_A$ is nondegenerate and $Q_B\ne0$. For $\xi\in(B')^*$, the mixed bidegree $(2,1)$ component is

$$
\frac{1-r}{4}Q_A(\iota_\xi Q_B),
\tag{12}
$$

which is likewise injective. The possible bidegrees for the first summand are $(3,0),(1,2)$, and those for the second are $(2,1),(0,3)$, so the two images cannot cancel. This proves a $4r$-dimensional cubic kernel for multiplication by $D^{r-1}$ modulo $I^2$.

Finally use these cubics as $\gamma_0$, with $\gamma_1=0$, in (2). Equation (10) makes their $\eta_1$ images zero. The body-only term $\eta_0\gamma_0$ lies in degree $2r+2$, where the body quotient $\Lambda Z/I^2$ is zero by the accepted top-quotient calculation. Thus every one of these classes is killed by the full $\eta$, for arbitrary $\eta_0$. Since $I^2$ has no cubic part, none is removed by a source quotient. $\square$

This is a uniform failure of the particular specialization $\eta_1=D^{r-1}$. It does not assert failure for generic full $\eta_1$, and it does not give a kernel for every transverse symplectic form. The obstruction comes from the actual rank-$2r$ cross-pairings in (8), not from a formal positivity argument or a source-target dimension guess.

## Boundary of the requested parameter range

There is one immediate scope qualification if the detector request includes $q=5$. Uniformly in $r$, the $k=2$ target is

$$
P_1=V_{(2^{r-1},1)}^{\operatorname{Sp}_{2r}}\otimes H,
\qquad
\dim P_1=\frac{8r}{r+5}D_r,
\quad D_r=\dim V_{(2^r)}^{\operatorname{Sp}_{2r}}.
\tag{13}
$$

For clarity, the Weyl-dimension ratio between the two displayed symplectic weights is $4r/(r+5)$: changing the last coordinate from $2$ to $1$ contributes $2/3$ from its long root, $r$ from the difference roots, and $6/(r+5)$ from the sum roots. The factor $2$ in (13) is $\dim H$.

At the admissible boundary $r=3$, this gives target dimension $252$, whereas $\dim\Lambda^3W=\binom{13}{3}=286$. Thus the full detector is impossible for every $\eta$ at that boundary. This is solely a source-target qualification from the uniform character formula; it is not a numerical rank experiment or an additional parameter search. It does not obstruct an intended detector theorem restricted to $q\ge7$.

## Remaining mechanism

The contraction differential power (5) is an exact all-degree description. Identifying it with the ordinary power would provide a useful level-ideal theorem, but that equality and a corresponding generic multiplication theorem remain separate obligations.

The proposed four-cross-quadric construction cannot supply the requested simultaneous detector injection: its transverse symplectic power already has the uniform kernel (10). A successful construction needs more general even $\eta_1$ coefficients, or a mechanism that controls the coupled images in (2) without this specialization. The odd spectator term must still be retained for the full source; it cannot remove the pure-body kernel proved here.
