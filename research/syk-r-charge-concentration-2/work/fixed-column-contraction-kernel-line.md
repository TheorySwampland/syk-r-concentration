# Division from a polynomial contraction kernel line

Date: 2026-10-25. Author: Lacia.

Status: a general division criterion and an additional necessary geometry for low-rank actual multiplier kernels, awaiting independent review. The kernel line may have polynomial degree greater than one. No classification of the remaining rank-drop divisor, codimension-two base locus, or higher generic kernel is claimed.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation is used. The proof extends the quotient-bundle mechanism of [contraction-core division](seed-contraction-core-division-20261025.md) without requiring a complete decomposable core or a constant primitive form.

## Polynomial kernel

Let $H$ be an $m$-dimensional complex vector space, let $1\le\ell\le m-3$, and put

$$
A_0\subset\Lambda^\ell H,
\qquad B=A_0^\perp\subset\Lambda^\ell H^*,
\qquad r=\dim B.
$$

On $P=\mathbb P(H)$ consider the contraction matrix

$$
\mathsf C(v):B\longrightarrow\Lambda^{\ell-1}H^*,
\qquad\lambda\longmapsto\iota_v\lambda.
\tag{1}
$$

Assume its generic kernel has dimension one. Let $S=\operatorname{Sym}(H^*)$. The polynomial kernel of (1) has a primitive homogeneous generator

$$
\lambda(v)\in S_d\otimes B,
\qquad \iota_v\lambda(v)=0,
\qquad 1\le d\le r-1.
\tag{2}
$$

Here primitive means that its scalar coordinate polynomials have no common nonconstant divisor. Indeed, choose a generator over the fraction field, clear denominators, and divide the common polynomial factor. Any rational multiple of the resulting vector that is polynomial has polynomial multiplier, by unique factorization and the absence of a common factor. Thus it generates the full polynomial kernel. Choose $r-1$ rows with independent generic values; their signed maximal minors supply a nonzero kernel vector of degree $r-1$. Dividing its common factor proves the upper bound in (2). The case $d=0$ would give a nonzero constant form annihilated by contraction with every vector, which is impossible.

Define the projective loci

$$
Z=\{[v]:\lambda(v)=0\},
\qquad
D=\{[v]:\operatorname{rank}\mathsf C(v)\le r-2\}.
\tag{3}
$$

Primitiveness gives $\operatorname{codim}Z\ge2$. Also $Z\subseteq D$: where (1) has rank $r-1$, some cofactor vector is nonzero, and that vector is a polynomial multiple of $\lambda$. An empty locus has infinite codimension in the conditions below.

## Division theorem

Suppose $f:A_0\to\Lambda^{\ell+1}H$ is linear and satisfies, for every $v$ in a nonempty projective open,

$$
A\in A_0,\quad vA=0
\quad\Longrightarrow\quad vf(A)=0.
\tag{4}
$$

**Theorem.** In addition to the generic one-dimensional kernel hypothesis, assume

$$
\boxed{
\operatorname{codim}Z\ge3,
\qquad\operatorname{codim}D\ge2,
\qquad d\le m-\ell-2.
}
\tag{5}
$$

Then there is $w\in H$ such that

$$
\boxed{f(A)=A\wedge w\quad(A\in A_0).}
\tag{6}
$$

Let $\mathcal Q$ be the quotient of $H\otimes\mathcal O_P$ by $\mathcal O_P(-1)$, and set

$$
\mathcal E=\Lambda^\ell\mathcal Q,
\qquad \mathcal T=\Lambda^{\ell+1}\mathcal Q.
$$

Because $\iota_v\lambda(v)=0$, the polynomial form (2) descends to a bundle morphism

$$
\sigma:\mathcal E\longrightarrow\mathcal O_P(d).
\tag{7}
$$

It is nonzero precisely outside $Z$. On $P^\circ=P\setminus Z$ its kernel $\mathcal E_0$ is a vector bundle, and

$$
0\longrightarrow\mathcal E_0\longrightarrow\mathcal E
\xrightarrow{\sigma}\mathcal O(d)\longrightarrow0
\tag{8}
$$

is exact. At every point of $U=P\setminus D$, the annihilator of the projected image of $A_0$ in $\Lambda^\ell(H/\langle v\rangle)$ is exactly $\mathbb C\lambda(v)$. Consequently $A_0\otimes\mathcal O_U$ maps onto $\mathcal E_0|_U$.

Hypothesis (4) makes the projected map induced by $f$ vanish on the kernel of this surjection. It first vanishes on a dense open and then everywhere on $U$, since the kernel is a vector bundle there. Hence $f$ induces a bundle map

$$
\mathcal E_0|_U\longrightarrow\mathcal T|_U.
$$

The complement of $U$ in $P^\circ$ has codimension at least two. Hartogs extension of the locally free Hom sheaf extends this map to all of $P^\circ$.

Applying $\mathcal Hom(-,\mathcal T)$ to (8) shows that a lift to $\mathcal E\to\mathcal T$ is obstructed only by

$$
H^1(P^\circ,\mathcal T(-d)).
\tag{9}
$$

This group vanishes. The exterior quotient resolution of $\mathcal T(-d)$ has terms that are sums of the line bundles

$$
\mathcal O(-d-\ell-1),\ldots,\mathcal O(-d-1),\mathcal O(-d).
$$

By (2) and (5), every twist lies between $-(m-1)$ and $-1$. These line bundles are acyclic on $\mathbb P^{m-1}$, so $\mathcal T(-d)$ is acyclic on $P$. Since $Z$ has codimension at least three and $\mathcal T(-d)$ is locally free, its local cohomology with support on $Z$ vanishes in degrees below three. The cohomology sequence with supports therefore identifies the group in (9) with $H^1(P,\mathcal T(-d))=0$.

The lift on $P^\circ$ now extends across $Z$ by Hartogs. The established [quotient-bundle Hom calculation](seed-small-codimension-division-20261025.md) is

$$
H^0(P,\mathcal Hom(\Lambda^\ell\mathcal Q,
\Lambda^{\ell+1}\mathcal Q))=H.
$$

Thus the global lift is multiplication by one fixed $w$. For every $A\in A_0$, the difference $f(A)-A\wedge w$ is divisible by every general vector $v$. Its exterior degree is $\ell+1<m$, so this difference is zero. This proves (6).

The Hartogs, projective line-bundle cohomology, and support-depth facts used here are the same ones stated with primary references in the contraction-core note. No smoothness or complete-intersection hypothesis is imposed on $Z$ or $D$; their stated codimensions suffice.

## Injective contraction alternative

There is a simpler companion statement. Suppose (1) is generically injective, and its noninjectivity locus has codimension at least two. Then every map satisfying (4) again has the form (6), with no numerical bound on $r$.

Indeed, outside that locus the projection $A_0\to\Lambda^\ell(H/\langle v\rangle)$ is surjective. The map induced by $f$ is therefore a map $\mathcal E\to\mathcal T$ on that open. Hartogs extends it globally, and the same Hom calculation proves (6). In this alternative there is no quotient line and no obstruction group (9).

## Actual fixed-column consequence

Let $q\ge5$ be odd, let $\dim R=3q-2$, and let $\gamma\in\Lambda^qR$ be balanced. For a nonzero class $b\in H_\gamma^{q+1}$ set

$$
J_b=\ker\left[\Lambda^{q-3}R\xrightarrow{b}H_\gamma^{2q-2}\right],
\qquad r=\rho(b)=\operatorname{codim}J_b.
$$

Its unique actual primitive map satisfies

$$
Fb=\gamma P_b(F),\qquad
P_b:J_b\longrightarrow\Lambda^{q-2}R.
$$

For every vector $v$ and every $F\in J_b$, $vF=0$ implies $\gamma vP_b(F)=0$. Balanced injectivity in exterior degree $q-1$ therefore gives $vP_b(F)=0$. Thus (4) holds for every vector, including nondecomposable multipliers $F$.

Apply (1) to $B=J_b^\perp$, with $m=3q-2$ and $\ell=q-3$. If $r\le2q$ and the generic contraction kernel is one dimensional, the degree bound is automatic:

$$
d\le r-1\le2q-1=m-\ell-2.
$$

Hence (5) forces $P_b(F)=Fu$ on all of $J_b$. As in the [proper-section theorem](20261025-proper-grassmann-section-alignment.md), the literal annihilator of $b-\gamma u$ in degree $q-3$ is exactly $J_b$, and

$$
r\ge\binom{2q-3}{q-3}>2q.
\tag{10}
$$

For the last inequality, $2\le q-3\le(2q-3)/2$, so the binomial is at least $\binom{2q-3}{2}>2q$ for $q\ge5$. This contradicts $r\le2q$.

We have therefore proved a necessary alternative for every actual class with $0<\rho(b)\le2q$:

* If the contraction of $J_b^\perp$ is generically injective, its noninjectivity locus must contain a divisor.
* If its generic kernel is one dimensional, either $D$ contains a divisor or the primitive kernel vector has a codimension-two base locus $Z$.
* Generic contraction kernel dimension at least two is not excluded by this argument.

These alternatives apply to every balanced coefficient and do not assume that the Grassmannian multiplier section is proper, reduced, or irreducible. They constrain the remaining excess-section branch independently of its dimension. They do not prove the required projected $9\rho$ bound, and they do not exclude any of the three exceptional geometries.
