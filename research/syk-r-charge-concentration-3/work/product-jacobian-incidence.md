# Incidence for the actual product Jacobian annihilator

Date: 2026-10-28. Status: the product identity, coefficient-incidence bound, and resulting low-support exclusions below are proved. They do not exclude every residual compression or establish the full column theorem. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. This note continues the common-functional branch of [radical-compression-refinement.md](radical-compression-refinement.md), acting directly on its actual product space. No low-support representative for a cohomology class is inferred from a low-support product. No finite-instance rank calculation is used.

## The product identity

Let $q\ge3$ be odd, put $k=q-1$, and let $C\in\Lambda^qV$ with $\dim V=N$. Write

$$
\mathcal J_C:\Lambda^kV^*\longrightarrow V,
\qquad \Omega\longmapsto\iota_\Omega C.
\tag{1}
$$

Suppose a and b are C-cycles of degree p and $2p+k=N$. Fix a volume pairing and define $\Omega_{a,b}\in\Lambda^kV^*$ by

$$
\Omega_{a,b}(B)=\operatorname{top}(Bab).
$$

Then

$$
\boxed{\mathcal J_C(\Omega_{a,b})=0.}
\tag{2}
$$

Indeed, for every covector $\xi\in V^*$, contraction of $Ca=0$ gives

$$
(\iota_\xi C)a=C\iota_\xi a.
$$

Multiplying by b makes the right side zero because $Cb=0$. Therefore $(\iota_\xi C)ab=0$ literally. Its top coefficient is, up to the fixed contraction sign, the pairing of $\xi$ with (1), proving (2).

This is the familiar vanishing of the first contraction of C on cohomology, retained here as a literal constraint on the complementary product. It holds for every C and does not require genericity, RC, or two-degree generation.

## The exact coefficient condition on a supported space

Fix an s-dimensional covector subspace $S\subseteq V^*$, with $k\le s\le N$, and a nonzero d-dimensional space

$$
W\subseteq\Lambda^kS.
$$

The condition $W\subseteq\ker\mathcal J_C$ is a system of linear equations in the actual coefficient C. Its exact codimension is

$$
\boxed{d(N-s)+u(W),\qquad
u(W)=\dim(W\wedge S).}
\tag{3}
$$

To prove this, use the perfect pairing of $\Lambda^qV$ with $\Lambda^qV^*$. The equations say exactly that C annihilates $W\wedge V^*$. Choose a complement $T\subseteq V^*$ to S. The exterior-degree decomposition gives

$$
W\wedge V^*=(W\wedge S)\oplus(W\wedge T),
\qquad W\wedge T\simeq W\otimes T.
$$

The second summand has dimension $d(N-s)$, proving (3). In particular, these equations come from the same full q-form C. No determinantal codimension for an unrelated matrix is inserted.

Every nonzero W satisfies

$$
u(W)\ge s-k.
\tag{4}
$$

For a nonzero $\Omega\in W$, the kernel of $S\to\Lambda^{k+1}S$, $\xi\mapsto\xi\wedge\Omega$, has dimension at most k. Indeed independent wedge-annihilating covectors are simultaneous literal factors of $\Omega$; more than k such factors would make it zero. Thus $\dim(S\wedge\Omega)\ge s-k$, giving (4). Stronger upper-shadow bounds may be substituted in (3) when the actual W is known to satisfy them.

## A full-coefficient incidence bound

Set $b_s=\binom sk$. The parameter space of pairs $(S,W)$ has dimension

$$
s(N-s)+d(b_s-d).
\tag{5}
$$

Suppose a specified algebraic family of such pairs has a uniform bound $u(W)\ge u_0$. The universal incidence of these pairs and coefficients with $W\subseteq\ker\mathcal J_C$ consequently has dimension at most

$$
\dim\Lambda^qV-(d-s)(N-s)+d(b_s-d)-u_0.
\tag{6}
$$

One may stratify by $u(W)$ to regard every coefficient fiber as a vector bundle. The bound then follows from (3), and remains valid for any smaller family of pairs.

**Theorem.** If

$$
\boxed{(d-s)(N-s)+u_0>d(b_s-d),}
\tag{7}
$$

then a generic full coefficient C has no pair in that family with $W\subseteq\ker\mathcal J_C$. In particular, without any additional restriction on W, one may use $u_0=s-k$.

This follows directly from (6): its incidence has dimension strictly less than the full coefficient space. For the full Grassmannian parameter family the projection is proper, so its image is a proper closed subset. For a locally closed subfamily, its closure still has dimension bounded by (6). The theorem is an exclusion criterion only; failure of (7) does not imply dominance or existence.

## Two uniform consequences

First take $s=k+1=q$ and $d=s$. Then $W=\Lambda^kS$, $b_s=s$, and $u(W)=1$. Equation (7) becomes $1>0$. Hence

$$
\boxed{\text{For generic C, no q-plane S satisfies }
\Lambda^{q-1}S\subseteq\ker\mathcal J_C.}
\tag{8}
$$

The incidence has dimension at most one less than the coefficient space: its conditions have codimension $q(N-q)+1$, while the q-plane parameter has dimension $q(N-q)$. No assertion that its image is a hypersurface is needed.

Second fix $s\ge k+2$. If

$$
\boxed{N>k+(s+1)\left(\binom sk-s-1\right),}
\tag{9}
$$

then for generic C, every supported space $W\subseteq\Lambda^kS\cap\ker\mathcal J_C$ has

$$
\boxed{\dim W\le s.}
\tag{10}
$$

To see this, let $d=s+x$ with $1\le x\le b_s-s$. With $u_0=s-k$, the threshold for (7) is

$$
N>s+\frac{d(b_s-d)-(s-k)}{d-s}.
$$

The expression on the right is largest at $x=1$. Indeed its nonconstant part is

$$
\frac{s(b_s-s)-(s-k)}x+b_s-2s-x,
$$

which decreases with positive x. At $x=1$ the threshold is exactly the right side of (9). This excludes all $d>s$ simultaneously. There are finitely many relevant d, so their nonempty generic opens may be intersected.

When $s=k+1$, (8) gives the stronger bound $\dim W\le s-1=k$. When $s=k$, every such space has dimension at most one for elementary dimension reasons.

## Application to the residual product space

Use the setup of [radical-compression-refinement.md](radical-compression-refinement.md): C is an even-dimensional RC witness with two-degree generation; B has maximal actual rank; $R=\ker B$; D has maximal rank on R; $K=\ker(D|_R)$; and $\rho=\dim D(R)<2q-3$. In the common-functional case,

$$
ab=\lambda(b)\omega_a,
\qquad
W=\{\star\omega_a:a\in K/(K\cap P_0)\}
\subseteq\Lambda^kS.
$$

Its dimensions are $d=\dim K/(K\cap P_0)$ and $s=\dim S\le\rho$. Equation (2) puts this exact W in $\ker\mathcal J_C$, so (7)--(10) apply to it directly. They do not require a factorization of a itself.

In particular, if the common support has dimension q, this product space cannot fill $\Lambda^{q-1}S$ for generic C. Its quotient residual dimension is at most $q-1$. For any fixed allowed support s, every quotient residual dimension $d>s$ is excluded once (9) holds. Since $s\le2q-4$, only finitely many support dimensions occur in this low-rank branch at fixed q.

The exact primitive-image sequence in the cited note gives $s+e\le\rho$, where $e=\dim(\Lambda^{q-2}V K\cap G_1^*)$. If $t=N-p>\rho$, the support theorem forces $e\ge1$. Thus, when (9) holds for the relevant s,

$$
\boxed{t>\rho\quad\Longrightarrow\quad
d\le s\le\rho-1,}
\tag{11}
$$

with the sharper $d\le q-1$ when $s=q$. These conclusions retain the unresolved common radical $K\cap P_0$ separately.

The product space may still have dimension at most its support and satisfy all these equations. The high collective-rank regime $\rho\ge2q-3$ is also outside this compression argument. Thus the coefficient incidence removes additional actual low-support product strata but does not prove single-D repair of the full radical, generic corank one, or all-dimensional RC.
