# Square-zero structure

Date: 2026-10-06. Scope: complex exterior algebras, odd $q\ge3$, and $\dim V=3q$. This note gives a uniform obstruction to bounding the dimension of an arbitrary square-zero subspace from the existence of one lower-regular member. It applies the reviewed upstream adjacent Laughlin theorem and cycle construction; those inputs and the common-factor square-zero construction are not new here. No endpoint search, new RC range, or assertion about the full generic endpoint kernel is made.

## Uniform obstruction

Write $q=2m+1$. There exist an actual $q$-form $B$ and a linear subspace $K\subseteq\Lambda^qV$ such that
\[
B\in K,\qquad K\wedge K=0,\qquad
B:\Lambda^{q-1}V\hookrightarrow\Lambda^{2q-1}V,
\]
but
\[
\boxed{\dim K\ge 1+\binom{q+m}{m}
      =1+\binom{3m+1}{m}>q+1.}
\tag{1}
\]
The displayed lower bound grows exponentially: every factor in
\[
\binom{3m+1}{m}=\prod_{j=1}^{m}\frac{2m+1+j}{j}
\]
is greater than $3$, so this binomial is greater than $3^m$. The already reviewed exact span formula strengthens (1) to
\[
\dim K=1+\binom{2q+m}{m}=1+\binom{5m+2}{m}.
\tag{2}
\]
The proof of (1) below does not use the external square-power theorem needed for (2).

Thus square-zero plus a lower-regular member cannot imply $\dim K\le q+1$, or even a uniform polynomial upper bound. The condition $K=\operatorname{Ann}^q(B)$ would be a substantial additional hypothesis. The constructed $K$ does not satisfy it.

## Accepted input

Let
\[
U=\mathbf C[z]_{\le3q-3},\qquad \dim U=3q-2.
\]
Let $D\in\Lambda^qU$ have increasing Slater coefficients equal to those of
\[
\Delta_q(z_1,\ldots,z_q)^3,
\qquad \Delta_q=\prod_{i<j}(z_j-z_i),
\]
in the unscaled monomial basis $1,z,\ldots,z^{3q-3}$. The [adjacent theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md), Section 8, proves
\[
D:\Lambda^{q-1}U\xrightarrow{\sim}\Lambda^{2q-1}U
\tag{3}
\]
for every odd $q\ge3$. The complete source-bound [Jack review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent-jack-source-review.md) passes this exact exterior consequence, and the [standalone transcription review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/uniform-adjacent-laughlin-tex-constructive-review.md) preserves it. The current source hash was checked as `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce`. This is an explicitly imported reviewed theorem, not an assumption about generic endpoint rank.

For every polynomial $f$ of degree at most $q-1$, put
\[
\alpha_f=f^2\wedge zf^2\wedge\cdots\wedge z^{q-1}f^2
          \in\Lambda^qU.
\tag{4}
\]
The [resultant cycle source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-resultant-cycle-model.md), Section 2, proves directly that
\[
D\alpha_f=0.
\tag{5}
\]
Its [fresh review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-resultant-cycle-model-fresh-review.md), Section 2, passes that proof relative to (3). Cycle membership uses only polynomial division, evaluation and first-derivative functionals at the roots of $f$, and the third-order diagonal zero of $\Delta_q^3$. It does not need the external theorem used elsewhere in the source to identify the full cycle span. Lower-degree $f$ are included by polynomial continuation.

## Construction and square-zero identity

Take $V=U\oplus T$ with $\dim T=2$, and view $B=D$ as a form on $V$. Define
\[
S_m=\operatorname{span}\{\alpha_g:g\in\mathbf C[z]_{\le m}\},
\qquad K=\mathbf CD+S_m.
\tag{6}
\]
All factors in (4) for such a $g$ have degree at most
\[
2m+q-1=2q-2.
\]
Consequently, with $E=\mathbf C[z]_{\le2q-2}$,
\[
S_m\subseteq\Lambda^qE,\qquad \dim E=2q-1,
\qquad S_mS_m=0.
\tag{7}
\]
Equation (5) gives $DS_m=0$, and oddness gives $D^2=0$. These are literal exterior products, so $K^2=0$ in $\Lambda^{2q}V$.

Moreover, $D$ has full support in $U$. Otherwise its support is contained in a hyperplane $H\subset U$ of dimension $3q-3$, and restriction of (3) would inject $\Lambda^{q-1}H$ into $\Lambda^{2q-1}H$, contrary to
\[
\binom{3q-3}{q-1}>
\binom{3q-3}{2q-1}=\binom{3q-3}{q-2}.
\tag{8}
\]
Since $E$ is proper in $U$, $D\notin S_m$. Thus the sum in (6) is direct.

The support argument also shows that every $q$-form injective in degree $q-1$ requires support dimension at least $3q-2$: any smaller support could be placed in a $(3q-3)$-dimensional subspace and would violate (8). The construction uses this minimal possible support dimension.

## Lower injectivity after adjoining two variables

Injectivity in degree $q-1$ implies injectivity in every degree $r\le q-1$. Indeed, if $0\ne\eta\in\Lambda^rU$ satisfies $D\eta=0$, choose an exterior monomial $\xi$ of degree $q-1-r$ such that $\eta\xi\ne0$. Then $D(\eta\xi)=0$ contradicts (3).

The degree-$q-1$ source after adjoining $T$ splits as
\[
\Lambda^{q-1}(U\oplus T)
=\bigoplus_{j=0}^{2}\Lambda^{q-1-j}U\otimes\Lambda^jT.
\tag{9}
\]
Multiplication by $D\in\Lambda^qU$ preserves the $T$-degree and acts on each summand by the corresponding injective lower-degree map on $U$. Its target summands have different $T$-degrees, so no cancellation occurs between them. This proves the lower injectivity asserted in the uniform obstruction.

## Elementary exponential dimension bound

The alternating polynomial of (4) is exactly
\[
\operatorname{alt}(\alpha_g)(x_1,\ldots,x_q)
=\Delta_q(x_1,\ldots,x_q)\prod_{i=1}^{q}g(x_i)^2.
\tag{10}
\]
Multiplication by the fixed nonzero polynomial $\Delta_q$ is injective. Therefore the dimension of $S_m$ equals the dimension of the span of
\[
Q_g(x_1,\ldots,x_q)=\prod_{i=1}^{q}g(x_i)^2,
\qquad \deg g\le m.
\tag{11}
\]
Choose $m+1$ distinct scalars $t_0,\ldots,t_m$. The values
\[
u_j=g(t_j),\qquad 0\le j\le m,
\]
are independent linear coordinates on the coefficient space of $g$, by polynomial interpolation. For every nonnegative tuple $(c_0,\ldots,c_m)$ with $\sum_jc_j=q$, evaluate (11) on a $q$-tuple having $c_j$ copies of $t_j$. The resulting polynomial in the coefficients of $g$ is
\[
\prod_{j=0}^{m}u_j^{2c_j}.
\tag{12}
\]
These are $\binom{q+m}{m}$ distinct monomials in independent coordinates, hence linearly independent. Each is a linear functional of the polynomial vector $Q_g$. The coordinate map of $g\mapsto Q_g$ therefore has rank at least that number, proving
\[
\dim S_m\ge\binom{q+m}{m}.
\]
There is no evaluation of the alternating polynomial at repeated nodes in this step: the injective multiplication by $\Delta_q$ is first removed, and the symmetric quotient $Q_g$ is then evaluated. This avoids the automatic vanishing of an alternant at collisions.

The [reviewed common-factor span calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/tensor-square-counterexample/laughlin-polynomial-plane-intersections-and-square-zero-spans.md), Section 4, gives the exact dimension in (2), with its [algebraic review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/laughlin-polynomial-plane-square-zero-algebraic-review.md), Section 4. Homogeneously, the present degree-at-most-$m$ family is the family with the fixed degree-$m$ factor at infinity. That exact formula uses square-map surjectivity at parameters $(2,m,q)$; it is unnecessary for the obstruction proved above.

## Why this is not a maximal-rank endpoint example

The complete endpoint annihilator is not square-zero. Both
\[
\alpha_1=1\wedge z\wedge\cdots\wedge z^{q-1},
\qquad
\alpha_{z^{q-1}}
=z^{2q-2}\wedge z^{2q-1}\wedge\cdots\wedge z^{3q-3}
\tag{13}
\]
belong to $\operatorname{Ann}^q(D)$ by (5). Their one-particle monomials are disjoint for $q\ge3$, so their exterior product is nonzero. In particular the second form in (13) cannot belong to $K$, whereas the first does. Hence
\[
K\subsetneq\operatorname{Ann}^q_V(D),\qquad
\operatorname{Ann}^q_V(D)^2\ne0.
\tag{14}
\]
The lower-degree injection also implies
\[
\operatorname{Ann}^q_V(D)=\operatorname{Ann}^q_U(D):
\]
the one- and two-spectator components would otherwise give lower-degree annihilators on $U$. Thus (14) is not an artifact of introducing new spectator cycles.

By the accepted tangent identity in [Commuting kernel operators](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md), a globally maximal-rank endpoint form has square-zero complete annihilator. Therefore the constructed $D$ is outside that maximal-rank locus. This note does not disprove any dimension bound requiring the complete annihilator or its globally maximal-rank variation, and it does not address the stronger commuting-operator or higher rank-equation identities available there.

## Independent cubic example

There is also a short cubic example that does not use the adjacent theorem. Let
\[
V=A\oplus F\oplus G,\qquad \dim A=\dim F=\dim G=3,
\]
choose nonzero volume forms $a,f,g$, and put $B=a+f+g$. Fix $0\ne x\in G$. Then
\[
K_3=\mathbf CB\oplus x(A\wedge F)
\tag{15}
\]
has dimension $10$ and is square-zero: two members of the second summand share the factor $x$, while each product of $B$ with $xAF$ has either a repeated $A$ factor, a repeated $F$ factor, or a repeated $G$ factor.

For an analytic check of degree-two injection, the complex $(\Lambda V,B\wedge-)$ is the tensor product of the three block complexes $(\Lambda A,a\wedge-)$, $(\Lambda F,f\wedge-)$, and $(\Lambda G,g\wedge-)$. In each block the degree-zero to degree-three map is an isomorphism; its only cohomology lies in degrees one and two. The tensor-product cohomology therefore starts in total degree three. At degree two there is no incoming differential, so vanishing cohomology means that multiplication by $B$ is injective. This proves the cubic claim without computing an endpoint matrix.

For larger odd $q$, a sum of three disjoint $q$-volumes has degree-three annihilators, so that simple cubic construction does not supply the required lower injectivity. The uniform construction above avoids this obstruction by using the adjacent form.

## Classification consequence

Any $K$ containing a lower-regular member has no nonzero common annihilator of degree at most $q-1$. In particular it has no common degree-one factor. The exterior Hilton–Milner theorem consequently gives only
\[
\dim K\le\binom{3q-1}{q-1}-\binom{2q-1}{q-1}+1.
\tag{16}
\]
This is Theorem 1.5 of Bulavka, Gandini and Woodroofe, [A Hilton–Milner theorem for exterior algebras](https://arxiv.org/html/2406.17857v3). Its hypotheses concern a self-annihilating space with no annihilating one-form. The bound is exponential and is consistent with the examples above; it does not exploit the full lower injectivity of the distinguished member.

The already known [cubic leaf counterexample](kernel-leaf-regularity-test.md) addresses a different boundary: even global maximal endpoint rank, lower injectivity, and square-zero of the complete kernel do not imply that every nonzero kernel member is lower-regular. The present construction instead rules out a small-dimension theorem for arbitrary square-zero spaces containing one lower-regular member, uniformly in odd $q$. Neither observation disposes of the generic complete-kernel problem.

The uniform construction and elementary interpolation bound were independently recovered by `/root/critical_pfaffian/square_zero_structure/uniform_construction`; that collaborator participated in the derivation and is not an uninvolved reviewer of this note. No literature-novelty claim is made.
