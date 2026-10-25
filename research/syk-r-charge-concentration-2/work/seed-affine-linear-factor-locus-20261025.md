# The affine locus of linear-factor representatives

Date: 2026-10-25. Author: Lacia. Status: direct geometric consequence of the accepted simultaneous-factor theorem, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. This note describes the entire linear-factor locus in each boundary coset; it does not assert that a nonzero class has a linear-factor representative.

## Exact coset description

Let $q\ge3$ be odd, $N=3q+1$, and assume the accepted lower gap $H_\beta^j=0$ for $j<q+1$. For a nonzero class $c\in H_\beta^{q+1}$, define its intrinsic degree-one annihilator

\[
L(c)=\{x\in V:[xc]=0\},
\qquad \ell=\dim L(c).
\tag{1}
\]

The [simultaneous-factor theorem](uniform-wall-linear-annihilator.md) gives $\ell\le q+1$. If $\ell>0$, it supplies a representative $\alpha$ whose literal linear annihilator is exactly $L(c)$:

\[
x\alpha=0\quad(x\in L(c)).
\tag{2}
\]

Then the complete locus of representatives of $c$ having at least one nonzero linear factor is

\[
\boxed{\qquad
\{\alpha+\beta v:v\in V,\ \operatorname{Ann}^1(\alpha+\beta v)\ne0\}
=\alpha+\beta L(c).
\qquad}
\tag{3}
\]

It is an affine linear subspace of dimension $\ell$, intrinsic to the boundary coset. If $L(c)=0$, the linear-factor locus is empty instead.

**Proof.** If $x(\alpha+\beta v)=0$ for some $x\ne0$, then $[xc]=0$, so $x\in L(c)$. Equation (2) now gives $x\beta v=0$. The lower gap makes $\beta:E_2\to E_{q+2}$ injective, hence $xv=0$ and $v\in\mathbb Cx\subseteq L(c)$.

Conversely, if $0\ne v\in L(c)$, then $v\alpha=0$ and $v\beta v=0$, so $v$ is a factor of $\alpha+\beta v$. At $v=0$, any nonzero member of $L(c)$ annihilates $\alpha$. This proves (3). Finally $\beta:V\to E_{q+1}$ is injective, so the affine dimension is $\ell$. Different choices of $\alpha$ give the same set by its representative-independent definition. $\square$

Thus, whenever the locus is nonempty, its codimension in the full $N$-dimensional boundary coset is

\[
N-\ell\ge2q.
\tag{4}
\]

Every nonzero cohomology class therefore has a general representative with no linear factor, even when it also has special representatives with many literal factors. This conclusion requires no quotient-line gap and no assumption on $G_a$.

## Radical consequence

Let $\mathcal R_\beta$ be the actual raw common radical, put $d=\dim\mathcal R_\beta$, and write $R_\beta=\mathcal R_\beta/(\beta V)$. Let $\mathcal F\subseteq\mathcal R_\beta$ be its closed locus of forms with a nonzero linear annihilator. It is closed because it is a rank-drop locus for multiplication $V\to E_{q+2}$.

On the nonzero cohomological quotient, (3) gives fibers of dimension at most $q+1$. Therefore

\[
\dim\bigl(\mathcal F\setminus\beta V\bigr)
\le\dim R_\beta+(q+1)
=d-2q.
\tag{5}
\]

The zero-class fiber is the whole incoming space $\beta V$, of dimension $N$. Consequently,

\[
\boxed{\qquad
\dim\mathcal F\le\max\{N,d-2q\}.
\qquad}
\tag{6}
\]

In particular,

\[
\boxed{\qquad
\text{a general raw-radical vector has a linear factor}
\quad\Longleftrightarrow\quad
\mathcal R_\beta=\beta V
\quad\Longleftrightarrow\quad
R_\beta=0.
\qquad}
\tag{7}
\]

For the nontrivial direction, if $d>N$, both entries of the maximum in (6) are strictly less than $d$, so the general member is factorless. Conversely every incoming vector $\beta v$ has a linear factor. If $R_\beta\ne0$, (6) bounds the codimension of the total linear-factor locus in $\mathcal R_\beta$ below by $\min\{\dim R_\beta,2q\}$.

More precisely, stratifying nonzero $c\in R_\beta$ by the value $\ell=\dim L(c)$ gives an affine fiber of dimension exactly $\ell$ over each class in that stratum, and no fiber over the stratum $\ell=0$. Equation (5) is the resulting uniform dimension estimate.

## Cube-zero annihilator reconstruction

There is a separate literal restriction when

\[
K_a=\operatorname{Ann}(a)^q,
\qquad K_a^3=0.
\tag{8}
\]

Suppose $a$ has two independent linear annihilators $x,y$. Then

\[
\boxed{\qquad K_a=(x,y)E_{q-1}.\qquad}
\tag{9}
\]

The right side is contained in $K_a$ because $xa=ya=0$. If some $Q\in K_a$ had nonzero image $\bar Q$ in $\Lambda^q(V/\langle x,y\rangle)$, choose $A,B$ of degree $q-1$ on that quotient with $\bar QAB\ne0$. Such a choice exists: the quotient has dimension $3q-1$, and the required product has degree $3q-2$; one may detect a nonzero coefficient of $\bar Q$ by choosing $2q-2$ complementary basis vectors and splitting them into two groups. But then

\[
(xA)(yB)Q\ne0,
\]

contradicting (8), since all three factors lie in $K_a$. This proves (9).

If also $\beta a=0$, equation (9) forces $\beta\bmod\langle x,y\rangle=0$. A generic coefficient avoids every such two-plane ideal. Indeed, for a fixed two-plane, that condition has codimension $\binom{N-2}{q}$, while the two-plane Grassmannian has dimension $2(N-2)$. Uniformly for $q\ge3$,

\[
\binom{3q-1}{q}\ge\binom{3q-1}{2}>2(3q-1).
\]

The corresponding incidence projects to a proper closed coefficient subset. Therefore, on a nonempty full coefficient open,

\[
\boxed{\qquad
\beta a=0,\quad K_a^3=0
\quad\Longrightarrow\quad
\dim\operatorname{Ann}^1(a)\le1.
\qquad}
\tag{10}
\]

This conclusion uses actual ideal reconstruction, with no multiplication-rank estimate or large-$q$ threshold. It applies wherever the [incidence-tangent theorem](seed-radical-incidence-tangent-20261025.md) supplies $K_a^3=0$, including its generic derivative-rank-one and derivative-rank-two cases.

For a single factor there is an exact remaining reduction. Write $a=xb$, choose a complement $W$ to $\mathbb Cx$, and represent $b$ on $W$. Put

\[
J=\operatorname{Ann}_{\Lambda W}(b)^q,
\qquad \dim W=3q.
\]

Then

\[
K_a=x\Lambda^{q-1}W\oplus J,
\qquad
\boxed{\quad K_a^3=0\quad\Longleftrightarrow\quad J^2=0.\quad}
\tag{11}
\]

The decomposition follows directly from $aQ=0$. If $K_a^3=0$, the products $xA j_1j_2$ vanish for every $A\in\Lambda^{q-1}W$ and $j_1,j_2\in J$. Complementary monomials detect every degree-$2q$ form this way, so $J^2=0$. Conversely, expand three elements $xA_i+j_i$. Terms with at least two factors $x$ vanish; every remaining term contains a product of two members of $J$, and hence vanishes when $J^2=0$.

Thus the one-factor case reduces to an actual self-annihilating degree-$q$ kernel on the critical quotient of dimension $3q$. Equation (11) does not make that kernel one-dimensional, nor does it force $b$ to be proportional to $\beta\bmod x$.

## Relation to the zero-derivative problem

If the generic zero-derivative branch has a nonzero common radical, then its general raw representative must already be factorless by (7). The [product-carrier exclusion](seed-zero-derivative-product-carrier-exclusion-20261025.md) separately eliminates specified nonlinear-product families on its generic high-rank locus for sufficiently large $q$.

These statements explain why merely producing a linear factor after a boundary adjustment does not classify the generic raw-radical geometry. A complete argument still needs a structural consequence of the actual coefficient fiber being open in $\operatorname{Ann}(a)^q$, or of that annihilator having zero cube. Neither property is shown here to force a linear factor or bounded product strength.
