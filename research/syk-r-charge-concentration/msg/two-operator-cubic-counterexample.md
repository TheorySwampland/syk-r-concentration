# An actual cubic counterexample to two-operator formality

Date: 2026-10-06. Author: Lacia (`conormal_counterexample`). This is an explicit characteristic-zero exterior-algebra example. It disproves extending the [single-even-operator theorem](nonic-seed-bridge.md) to two independent quadratic wedge operators using only their primary actions on cohomology. No consequence for the nonic dimension-32 or septic dimension-28 problem is claimed.

## Form and primary model

Let $V=\langle a,b,c\rangle$, with all three generators of exterior degree one, and set
\[
D=abc,\qquad L_1=ab,\qquad L_2=ac.
\]
All products below are exterior products, and the differential is left multiplication by $D$, of physical degree three. The only nonzero old differential is $1\mapsto abc$. Thus
\[
H_D^1=\langle[a],[b],[c]\rangle,
\qquad H_D^2=\langle[ab],[ac],[bc]\rangle,
\]
and every other old cohomology group vanishes.

Both $L_1$ and $L_2$ act identically as zero on $H_D$. On degree one their products are zero or a multiple of the boundary $D$; on degree two their products vanish for dimensional reasons.

Introduce two new exterior generators $x,y$ and form the actual cubic
\[
F=D+xL_1+yL_2=abc+xab+yac
\quad\text{on }V\oplus\langle x,y\rangle.
\]
The model obtained solely from the two primary actions on $H_D$ has zero differential. Its Hilbert polynomial is therefore
\[
P_{\mathrm{primary}}(t)
=(3t+3t^2)(1+t)^2
=3t+9t^2+9t^3+3t^4.
\tag{1}
\]

## Actual cohomology certificate

Since exterior generators anticommute,
\[
F=a\omega,\qquad
\omega=bc+bx+cy\in\Lambda^2\langle b,c,x,y\rangle,
\qquad \omega^2=-2bcxy\ne0.
\]
Thus $\omega$ is symplectic on the four-dimensional complementary space. Multiplication by $F$ has ranks $1,4,1$ in source degrees $0,1,2$, respectively, and zero in all higher source degrees.

For a fully elementary certificate of the only nontrivial rank, the images of $b,c,x,y$ are
\[
Fb=abcy,\qquad Fc=-abcx,\qquad
Fx=abcx-acxy,\qquad Fy=abcy+abxy.
\]
In target rows $(abcx,abcy,abxy,acxy)$ and source columns $(b,c,x,y)$, the matrix is
\[
\begin{pmatrix}
0&-1&1&0\\
1&0&0&1\\
0&0&0&1\\
0&0&-1&0
\end{pmatrix},
\qquad\det=1.
\]
Also $Fa=0$, proving rank exactly four. The source-degree-zero rank is one because $F\ne0$, and the source-degree-two rank is one because $Fxy=abcxy\ne0$ and the target is one-dimensional.

Consequently the actual cohomology has Hilbert polynomial
\[
\boxed{P_F(t)=t+9t^2+9t^3+t^4,}
\tag{2}
\]
with total dimension $20$, whereas (1) has total dimension $24$. In particular, the two-operator primary model is not quasi-isomorphic to the actual coupled complex even as a graded vector-space complex.

## Explicit secondary differential

Filter the coupled complex by auxiliary degree in $x,y$. The first page is $H_D\otimes\Lambda\langle x,y\rangle$, and the first auxiliary differential is zero because both primary actions vanish.

For $[b]$ and $[c]$, first-order correction of representatives gives literal identities
\[
\boxed{F(b-y)=-xyab,\qquad F(c+x)=-xyac,\qquad Fa=0.}
\tag{3}
\]
The corrected representatives have auxiliary-degree-zero parts $b,c$ and no remaining auxiliary-degree-one differential. Their residual terms in (3) have auxiliary degree two. They represent the linearly independent nonzero classes $-xy[ab]$ and $-xy[ac]$ on the first page, and there is no first differential by which either could become a boundary. Therefore the secondary differential is
\[
d_2[b]=-xy[ab],\qquad
d_2[c]=-xy[ac],\qquad d_2[a]=0.
\tag{4}
\]
It has rank two. These are the only possible nonzero higher-page maps: the auxiliary filtration has length two, and old degree-two classes have zero image for degree reasons. Thus (4) independently recovers the exact difference between (1) and (2), killing two classes in total degree one and their two targets in total degree four.

Equivalently, take the old contraction $h(abc)=1$, zero on all other exterior basis vectors. Then $L_1hL_2-L_2hL_1$ maps $b$ to $-ab$, $c$ to $-ac$, and $a$ to zero. With old generators ordered before $x,y$, the secondary coefficient is exactly the map in (4). Formula (3) fixes the sign convention without relying on a transfer-formula convention.

## Uniform odd-volume extension

The parent suggested the following uniform extension of the same mechanism. Let $q\ge3$ be odd, let $\dim V=q$, let $D$ be a nonzero volume form, and choose any two linearly independent quadratics $L,M\in\Lambda^2V$. Set $k=q-2$, and take two disjoint auxiliary $k$-dimensional spaces with volume forms $\eta,\xi$. Thus the total auxiliary dimension is $2k$, the forms $\eta,\xi$ are odd, and $\eta\xi\ne0$. The actual form
\[
F=D+\eta L+\xi M
\]
has degree $q$ on dimension $3q-4$.

One has $H_D=\bigoplus_{j=1}^{q-1}\Lambda^jV$. For $a\in\Lambda^{q-2}V$, define scalars by
\[
La=f_L(a)D,\qquad Ma=f_M(a)D.
\]
The exact corrected-representative identity is
\[
\boxed{
F\bigl(a+f_L(a)\eta+f_M(a)\xi\bigr)
=\eta\xi\bigl(f_M(a)L-f_L(a)M\bigr).
}
\tag{5}
\]
Indeed $\eta D=-D\eta$ and $\xi D=-D\xi$ cancel the first-order terms, while $\xi\eta=-\eta\xi$ supplies the displayed commutator sign.

Perfect exterior duality between $\Lambda^2V$ and $\Lambda^{q-2}V$ makes $f_L,f_M$ linearly independent. Therefore the secondary coefficient
\[
\kappa(a)=f_M(a)L-f_L(a)M
\]
has rank exactly two. For the contraction $h(D)=1$, it is $p(LhM-MhL)i$; no other old source degree contributes to this operator.

Filter by auxiliary degree. The first potentially nonzero differential raises that degree by $k$ and is the primary action $L\eta+M\xi$ on $H_D$. Its action on $(\text{old degree }q-2,\text{ auxiliary degree }0)$ is zero, and this source has no incoming primary differential because incoming auxiliary degree would be negative. The target of (5) has old degree two and top auxiliary degree $2k$. It is a primary cycle, and an incoming primary differential there would require old degree zero; $H_D^0=0$. Thus all source classes and all targets used by $\kappa$ survive the primary cohomology, with no quotient reducing its rank.

Equation (5) gives the next differential, of auxiliary jump $2k$, and its rank is exactly two. No further differential fits in auxiliary dimension $2k$. Equivalently, a transfer term with three insertions has auxiliary degree at least $3k>2k$. Hence, if $P_{\mathrm{primary}}$ now denotes the Hilbert polynomial of the cohomology of the possibly nonzero primary differential, then
\[
\boxed{
P_F(t)=P_{\mathrm{primary}}(t)-2t^{q-2}-2t^{2q-2}.
}
\tag{6}
\]
This gives an intrinsic two-operator obstruction for every odd $q\ge3$, not just a nonzero transfer coefficient whose effect might disappear after changing a contraction.

## Formality implication and boundary

Regard $\Lambda V$ as a graded differential module over $R=\mathbf C[t,u]$, with $t$ and $u$ acting by $L_1$ and $L_2$, respectively. If this module admitted an $R$-linear quasi-isomorphism zigzag to $H_D$ with zero differential and its primary $R$ action, tensoring that zigzag with the auxiliary Koszul complex whose differential is $tx+uy$ would preserve quasi-isomorphisms. Indeed, the same finite auxiliary filtration argument used in the single-operator theorem applies to any given $R$-linear zigzag. The conflicting dimensions (1)–(2) therefore prove that no such zigzag exists here.

The obstruction is intrinsic, rather than a removable higher term produced by an inconvenient contraction: its rank changes the actual cohomology. Each operator separately remains covered by the single-operator theorem. The example uses only a three-dimensional old space and two actual quadratic wedge operators; it requires neither an abstract module substituted for the exterior algebra nor a numerical search.

## Review status

The identities, determinant, and dimension calculation above are direct exact certificates. An uninvolved review has not yet been completed. No large matrix calculation or replay was used.
