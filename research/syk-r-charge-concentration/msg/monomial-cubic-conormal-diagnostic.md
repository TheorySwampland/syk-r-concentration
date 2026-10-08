# Monomial cubic conormal diagnostic

Date: 2026-10-06. Status: direct analytic calculation independently checked in the [cubic diagnostic review](monomial-and-three-volume-cubic-review.md). The check independently recovered the monomial basis, ranks, and literal-product requirement. Scope: a special nongeneric principal cubic on nine variables. This does not test the generic maximal-rank hypothesis or challenge concentration.

## Principal cohomology

Let $V=X\oplus Y$, with bases $x_1,x_2,x_3$ of $X$ and $y_1,\ldots,y_6$ of $Y$, and set $C=x_1x_2x_3$. Products denote exterior products. Since $C$ is the volume form of $X$,
\[
H_C=\operatorname{Ann}(C)/(C)
 =\bigl(\Lambda^1X\oplus\Lambda^2X\bigr)\otimes\Lambda Y
\]
as an exterior module, with products reaching $X$-degree three set to zero. In particular,
\[
U=H_C^3=(X\otimes\Lambda^2Y)\oplus(\Lambda^2X\otimes Y),\qquad \dim U=63,
\]
\[
H_C^5=(X\otimes\Lambda^4Y)\oplus(\Lambda^2X\otimes\Lambda^3Y).
\]

## Injective coefficient despite rank-stratum failure

Choose a symplectic form $\eta=y_1y_2+y_3y_4+y_5y_6\in\Lambda^2Y$. Linear symplectic Lefschetz gives an isomorphism $\eta:\Lambda^2Y\to\Lambda^4Y$ and an injection $\eta:Y\to\Lambda^3Y$. Therefore
\[
\eta:H_C^3\longrightarrow H_C^5
\]
is injective.

Nevertheless, for every $\alpha\in U$, the actual coefficient map
\[
\mu_\alpha:\Lambda^2V\longrightarrow H_C^5,\qquad a\longmapsto[a\alpha]
\]
kills $\Lambda^2X$. Indeed a nonzero product with $X$-degree one becomes a boundary, and a product with $X$-degree two vanishes. Hence $\rho(\alpha)\le36-3=33$. The dense maximal-rank stratum in $\mathbb P(U)$ has dimension $62$, so the sufficient condition $\dim S_\rho<\rho$ fails.

This is an actual principal exterior example showing that the strict rank-stratum criterion is not necessary for an injective coefficient action. The previously recorded scalar-identity linear-map example did not establish this within principal exterior cohomology. The lower gap fails here: $H_C^1=X$ and $H_C^2=(X\otimes Y)\oplus\Lambda^2X$.

## Explicit failure of the relative product inequality

Take $\alpha=x_1y_1y_2$. A monomial coefficient $a\in\Lambda^2V$ has nonzero image under $\mu_\alpha$ exactly when it is supported in $\{x_2,x_3,y_3,y_4,y_5,y_6\}$ and is not $x_2x_3$. Its nonzero images are distinct cohomology monomials. Consequently
\[
\rho(\alpha)=\binom62-1=14.
\]
Write $D=\ker\mu_\alpha$. It has the monomial basis of all pairs meeting $A=\{x_1,y_1,y_2\}$, together with $x_2x_3$.

The cohomology $H_C^4$ has the monomial basis of degree-four supports with $X$-degree one or two. Its subspace
\[
K=\ker\bigl(H_C^4\xrightarrow{\alpha\wedge-}\Lambda^7V\bigr)
\]
is spanned by the basis monomials meeting $A$. This is a literal product map: distinct disjoint supports have distinct nonzero images, while the quotient ambiguity $C\Lambda^1V$ is killed by $\alpha$.

Let $Z\subset U^*$ be spanned by $v\mapsto[va\gamma]_{\mathrm{top}}$ for $a\in D$, $\gamma\in K$. Each nonzero monomial product $a\gamma$ yields, up to sign, one coordinate functional on $U$.

If $a\ne x_2x_3$, a nonzero product $a\gamma$ contains at least two members of $A$, because both factors meet $A$ and their supports are disjoint. Thus it detects only $v$ with $|\operatorname{supp}(v)\cap A|\le1$. The exceptional coefficient $x_2x_3$ detects no $v\in U$: any disjoint $\gamma\in K$ must contain $x_1$ to have positive $X$-degree, so the complementary $v$ has $X$-degree zero.

Conversely, let $v\in U$ be a basis monomial meeting $A$ in at most one member. Its complementary six-element support contains one or two $X$ variables and at least two members of $A$. Choose $a$ to be a pair of complementary $Y$ variables meeting $A$, and let $\gamma$ comprise the other four variables. If $x_1$ lies in the complement, $\gamma$ automatically meets $A$ through $x_1$; otherwise both $y_1,y_2$ lie there, and choose $a$ to contain exactly one of them. Then $a\in D$, $\gamma\in K$, and $a\gamma$ detects $v$. Therefore
\[
Z^\perp=\operatorname{span}\{v\in U:\lvert\operatorname{supp}(v)\cap A\rvert\ge2\}.
\]
An explicit basis is
\[
\alpha;\quad x_k y_1y_2\ (k=2,3);\quad
x_1y_i y_j\ (i=1,2,\ j=3,\ldots,6);\quad
x_1x_k y_i\ (k=2,3,\ i=1,2).
\]
Its dimension is $1+2+8+4=15$. Hence
\[
\dim Z=63-15=48<63-14=49.
\]
The relative conormal-product inequality fails by one at this specific nonzero endpoint class.

The same count has a geometric interpretation. Decomposable three-forms whose support three-plane meets $X$ in exactly a line give a projective family of dimension $\dim\mathbb P(X)+\dim\operatorname{Gr}(2,V/\ell)=2+12=14$. The stabilizer of $X$ acts transitively on this locus, and every corresponding coefficient map has rank $14$. Its affine tangent space at $\alpha$ is precisely the displayed fifteen-dimensional space.

## Relationship to prior work

The upstream [fixed endpoint coefficient-rank note](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/fixed-endpoint-coefficient-rank-strata.md) already derives the exact tangent criterion and states that its strict incidence condition is only sufficient. It also supplies a concise three-volume quintic violating the condition outside its generic hypotheses. The present cubic adds the explicit simultaneous facts of an injective coefficient action and a failing rank-stratum/conormal bound in an actual principal module. No claim is made that the sufficient criterion fails on the generic maximal-rank open.
