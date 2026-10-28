# Discriminant gradient homotopy

Date: 2026-10-28. Status: the normal-order identity, canonical incoming splitting, quotient trace, and uniform moment obstruction below are proved. Invertibility of the induced operator on the discriminant complement is not proved, and no RC conclusion follows yet.

The unit [entry](../ENTRY.md) was reread in full. This continuation uses the relative invariant from [the multi-pivot note](universal-multi-pivot.md) against the actual universal differential. It does not assume that the coefficient representation is prehomogeneous, does not replace higher contractions by a scalar Casimir, and uses no finite parameter rank calculation.

## Relative gradient

Let $A=\Lambda^qV$, $S=\operatorname{Sym}(A^*)$, and let $D\in S_d$ be the irreducible Grassmannian discriminant. Write its transformation on points as

$$
D(gC)=\det(g)^aD(C),
\qquad aN=qd.
\tag{1}
$$

Thus the line $\mathbb CD$ in the coordinate ring has character $\det^{-a}$. Let

$$
\theta(C)=dD_C\in S_{d-1}\otimes\Lambda^qV^*,
\qquad
\delta=\varepsilon_{\mathcal C},
\qquad
h=\iota_\theta.
$$

The coefficient polynomial degree of $h$ is $d-1$; it contains no coefficient differentiation when acting on a polynomial exterior vector. Euler's identity gives

$$
\langle\theta,\mathcal C\rangle=dD.
\tag{2}
$$

Differentiating (1) along $X\in\mathfrak{gl}(V)$ gives $\theta(X\mathcal C)=a\operatorname{tr}(X)D$. In antisymmetric component notation this is exactly

$$
\boxed{
M_i{}^j:=\frac1{(q-1)!}\sum_A
\mathcal C_{iA}\theta^{jA}
=aD\delta_i{}^j.}
\tag{3}
$$

Taking the trace recovers $q\langle\theta,\mathcal C\rangle=aND$.

## Full normal-order identity

For $0\le k\le q$, define

$$
R_k=
\frac1{(k!)^2(q-k)!}
\sum_{I,J,A}
\mathcal C_{IA}\theta^{JA}
\varepsilon_{i_1}\cdots\varepsilon_{i_k}
\iota_{j_k}\cdots\iota_{j_1},
\tag{4}
$$

where $I,J$ have length $k$, $A$ has length $q-k$, and all ordered indices are summed. In particular,

$$
R_0=dD I,\qquad
R_1=\sum_{i,j}M_i{}^j\varepsilon_i\iota_j,\qquad
R_q=\delta h.
$$

Moving every annihilator in $h\delta$ past every creator gives $h\delta=\sum_{k=0}^q(-1)^kR_k$. A term with $k$ uncontracted creators and annihilators has sign $(-1)^k$; the factorials in (4) remove the ordering multiplicities. Since $q$ is odd, the $k=q$ term cancels with $\delta h$. Thus

$$
\boxed{
K:=\delta h+h\delta
=\sum_{k=0}^{q-1}(-1)^kR_k.}
\tag{5}
$$

On physical degree $p$, (3) gives $R_1=apD I$, so

$$
\boxed{
K_p=(d-ap)D I+
\sum_{k=2}^{q-1}(-1)^kR_k.}
\tag{6}
$$

Both odd operators square to zero, and $K$ commutes with both. It is null-homotopic for the actual differential $\delta$, so its induced action on universal cohomology is zero.

At $N=3q+3$, $p=q+1$, the scalar exposed in (6) is

$$
d-a(q+1)=-\frac{a(q+1)(q-3)}q.
\tag{7}
$$

It vanishes for $q=3$ and is negative for $q\ge5$. The higher terms cannot be discarded. They are not positive Gram operators: the polynomial gradient $\theta(C)$ is not the Hermitian conjugate of $C$.

## Canonical incoming splitting

On physical degree one, every $R_k$ with $k\ge2$ vanishes. Thus

$$
\boxed{h(\mathcal C\wedge v)=(d-a)D v
\qquad(v\in V).}
\tag{8}
$$

Since $N>q$, the scalar $d-a=d(1-q/N)$ is nonzero. Over $S[D^{-1}]$, the incoming vector map is split injective. At physical degree $q+1$, define

$$
P=I-\frac{\delta h}{(d-a)D}.
\tag{9}
$$

Then $P^2=P$, its kernel is $\mathcal C\wedge V$, and its image is $\ker h$. Indeed, $hP=0$, $P\delta v=0$, and $(\delta h)^2=(d-a)D\delta h$. Therefore

$$
\boxed{
G[D^{-1}]\cong
\ker\bigl(h:S[D^{-1}]\otimes\Lambda^{q+1}V
\longrightarrow S[D^{-1}]\otimes V\bigr).}
\tag{10}
$$

Projection preserves outgoing cycles because $\delta P=\delta$. Every cohomology class on this open set has a unique representative in this complement, giving

$$
\boxed{
\mathcal H^{q+1}[D^{-1}]
\cong\ker\delta\cap\ker h
\quad\text{inside physical degree }q+1.}
\tag{11}
$$

Since $K$ preserves the incoming image and acts there by $(d-a)D$, it descends to $G$. In (10), the induced operator is $h\delta$. Its invertibility would imply (11) vanishes. This is sufficient and stronger than the desired exactness: $h\delta$ can have a kernel even when $\delta$ is injective on $\ker h$.

For a polynomial cycle $\alpha$, the vector
\[
\gamma=(d-a)D\alpha-\mathcal C\wedge h\alpha
\]
is killed by both $\delta$ and $h$ and represents $(d-a)D[\alpha]$. No divisibility of $\gamma$ by $D$ is asserted beyond this equality in cohomology.

## Exact quotient trace

The trace of the bilinear operator $K_p(C,\theta)$ depends only on $\langle\theta,C\rangle$. For a coordinate pair $C=e_I$, $\theta=e_I^*$, it is the projection onto exterior monomials containing all of $I$ or avoiding all of $I$. Thus

$$
\operatorname{tr}_{\Lambda^pV}K_p
=dD\left[\binom{N-q}{p}+\binom{N-q}{p-q}\right].
\tag{12}
$$

At $p=q+1$, subtracting the incoming trace $N(d-a)D$ and using $Na=qd$ gives

$$
\boxed{
\operatorname{tr}_{G}\overline K
=dD\binom{N-q}{q+1}.}
\tag{13}
$$

This proves that the induced operator is nonzero on $D\ne0$. A nonzero trace does not imply invertibility.

## Missing higher moment

The one-body equation (3) fixes the scalar contraction and the adjoint component of $C\otimes\theta$. It does not evaluate

$$
\frac1{(q-k)!}\sum_A C_{IA}\theta^{JA},
\qquad2\le k\le q-1,
\tag{14}
$$

which enter (6). Differentiating relative invariance again yields

$$
\operatorname{Hess}D_C(XC,YC)+\theta(XYC)
=a^2\operatorname{tr}(X)\operatorname{tr}(Y)D
\qquad(X,Y\in\mathfrak{gl}(V)).
\tag{15}
$$

Replacing higher moments by orbit derivatives therefore introduces the actual Hessian; it does not eliminate the unknown tensor. Neither generic prehomogeneity nor a scalar Bernstein–Sato identity is available from (1).

The sum of the higher terms in (6) descends to $G$, although an individual $R_k$ need not do so. Any surviving first-wall class must satisfy the exact resonance equation

$$
\overline{\left[\sum_{k=2}^{q-1}(-1)^kR_k\right]}[\alpha]
=(ap-d)D[\alpha].
\tag{16}
$$

No spectral or algebraic bound excluding (16) is proved here.

## Uniform obstruction to the scalar moment

There is a direct construction at the exact first wall showing that a scalar one-body moment, even together with the actual differential, is insufficient. This is a uniform family, not a finite rank computation.

Let $q\ge5$ be odd, $N=3q+3$, and label coordinates by $\mathbb Z/N$. Put

$$
T=\{0,1,\ldots,q-2,q\},\qquad
C_0=\sum_{i\in\mathbb Z/N}e_{T+i},\qquad
\theta_0=\sum_{i\in\mathbb Z/N}e_{T+i}^*.
\tag{17}
$$

All exterior monomials use their increasing-index orientation. Distinct cyclic translates of $T$ meet in at most $q-2$ points. For a shift $1$ or $2$ the intersection has $q-2$ points; for $3\le j\le q-2$ it has $q-j$ points; shifts $q-1,q$ give one point. The remaining shifts are disjoint or reduce to these by symmetry, since $N>2q$.

An off-diagonal one-body contraction requires two supports meeting in exactly $q-1$ points and vanishes. Every coordinate belongs to exactly $q$ translates. Consequently

$$
\boxed{M(C_0,\theta_0)=qI,\qquad
\langle\theta_0,C_0\rangle=N.}
\tag{18}
$$

Let $A_0$ be the coordinates congruent to zero modulo three, so $|A_0|=q+1$, and set $\alpha_0=e_{A_0}$. Since $\{0,\ldots,q-2\}$ contains all three residue classes, every translated edge meets both $A_0$ and its complement. Therefore

$$
C_0\wedge\alpha_0=0,\qquad
\iota_{\theta_0}\alpha_0=0.
\tag{19}
$$

The class of $\alpha_0$ is nonzero: every monomial in $C_0\wedge V$ contains an edge $T+i$, hence an index outside $A_0$, and cannot contribute to $e_{A_0}$. Thus (18) permits an actual first-wall joint kernel and nonzero cohomology.

This pair is not the discriminant-gradient pair on $D\ne0$. Every edge has fewer than $q-1$ indices in $A_0$. Any coordinate $q$-plane in $A_0^*$ is therefore a tangency point for the hyperplane defined by $C_0$ on the Plücker Grassmannian, so $D(C_0)=0$. The construction does not refute the discriminant-complement strategy. It proves that the higher gradient/discriminant relation must enter such a strategy; the scalar moment identity alone cannot supply exactness.
