# Module interface for an odd matrix of two-forms

Date: 2026-10-28. Status: the socle bound, polynomial coefficient gap, critical coefficient classification, and exterior factorization below have complete arguments; independent review remains pending. They do not prove generic matrix injection or higher-compound injection.

The unit [entry](../ENTRY.md) was read in full again. Context is the actual first-compound result in [pfaffian-spin-eta.md](pfaffian-spin-eta.md) and its [lower-range extension](pfaffian-matrix-lower-range.md). This branch uses conditional smaller-dimensional RC and retains the actual exterior action. No finite parameter enumeration, matrix rank calculation, or numerical certificate is used.

## Setup and result

Let

$$
q=2h+1\ge5,\qquad p\ge q+1,\qquad \dim W=2p+1,
\qquad M=H_\eta(W),
$$

where the full generic $q$-form $\eta$ satisfies the smaller-dimensional closed-window consequence of RC. Thus

$$
M^d=0\quad\text{unless}\quad p-h\le d\le p+h+1.
\tag{1}
$$

The endpoint multiplicities are not prescribed. Put $L=\Lambda^2W$, $A=M^{p-1}$, $B=M^{p+1}$, and let $\dim U=q$. Every element of $L$ acts by actual exterior multiplication on $M$.

For a basis $\{\lambda_\alpha\}$ of $L$, introduce independent variables $b_{ij,\alpha}$ for $i<j$, and set

$$
S=\mathbb C[b_{ij,\alpha}],\qquad
\Omega_{ij}=\sum_\alpha b_{ij,\alpha}\lambda_\alpha,
\qquad \Omega_{ji}=-\Omega_{ij},\qquad \Omega_{ii}=0.
\tag{2}
$$

The polynomial kernel is

$$
K=\ker\bigl[\Omega:S\otimes U\otimes A
\longrightarrow S\otimes U^*\otimes B\bigr],
\tag{3}
$$

graded by coefficient degree in the $b$ variables. The body degree of every coefficient in its source remains $p-1$.

The proved restrictions are:

* $K_e=0$ for every coefficient degree $e<h$.
* $K_h$ is exactly the prolongation space in (11) below, represented by the Pfaffian matching pattern with body-valued coefficients.
* For $q\ge9$, those critical coefficients factor through actual $(q-1)$-forms, rather than arbitrary degree-$h$ polynomials in two-forms.

The obvious Pfaffian multiples would start from $M^{p-q}$, which is zero by (1). The classification does not show that all critical coefficients are such multiples, and it makes no claim that higher-degree polynomial kernels are generated in degree $h$.

## Socle bound from lower exactness

The following generalization replaces the literal-injectivity hypothesis of the [low socle lemma](universal-normal-slice.md#socle-control-from-low-exterior-injectivity) by cohomological exactness.

**Lemma.** Let $\eta\in\Lambda^qW$ have odd degree $q\ge3$. Suppose $H_\eta^j(W)=0$ for every $j<m$. Then

$$
\operatorname{Soc}H_\eta^d(W)=0
\qquad\text{if}\qquad d<\dim W,
\quad d<m+q-2.
\tag{4}
$$

**Proof.** Let a cycle $x\in\Lambda^dW$ represent a socle class. In $\mathbb C[t_1,\ldots,t_n]\otimes\Lambda W$, put $\kappa=\sum_i t_ie_i$. The socle condition permits a coefficient-linear lift

$$
\kappa x=\eta y_1,
\qquad
y_1\in\operatorname{Sym}^1W^*\otimes\Lambda^{d-q+1}W.
$$

If this exterior degree is negative, $\kappa x=0$ already forces $x=0$. Otherwise $\eta\kappa y_1=0$. Since $d-q+2<m$, lower exactness permits a lift $\kappa y_1=\eta y_2$. Iterating gives

$$
\kappa y_j=\eta y_{j+1},
\qquad
y_j\in\operatorname{Sym}^jW^*\otimes
\Lambda^{d-j(q-1)}W.
\tag{5}
$$

The exterior degree of the cycle $\kappa y_j$ is at most $d-q+2<m$, and decreases with $j$. Hence every required lift is justified by the assumed cohomology vanishing. Eventually the next primitive degree is negative, so $\kappa y_J=0$.

The universal-vector Koszul complex has the explicit homotopy

$$
\partial=\sum_i\partial_{t_i}\iota_{e_i^*},
\qquad
\kappa\partial+\partial\kappa=(n+j-g)I
\tag{6}
$$

on coefficient degree $j$ and exterior degree $g$. The scalar is positive for $j>0$ and $g\le n$. Thus $y_J=\kappa z$. Since $\eta\kappa=-\kappa\eta$, replacing $y_{J-1}$ by $y_{J-1}+\eta z$ makes it $\kappa$-closed without changing the preceding equation in (5). Descending in this way yields $y_1+\eta b=\kappa a$ for a coefficient-constant $a$. Consequently $\kappa(x+\eta a)=0$. At coefficient degree zero and exterior degree $d<n$, (6) forces $x=-\eta a$. Its cohomology class is zero. $\square$

Apply (4) with $m=p-h$ from (1). It gives

$$
\operatorname{Soc}M^d=0
\qquad(d\le p+h-2).
\tag{7}
$$

If the socle vanishes from degree $a$ through $a+j-1$, then the full $\Lambda^jW$ multiplier family jointly separates $M^a$. Indeed, if every $j$-fold product kills $x$, every $(j-1)$-fold product lies in the socle and vanishes. Descending the product degree gives $x=0$.

In particular,

$$
\boxed{
\bigcap_{\gamma\in\Lambda^{2k}W}
\ker(\gamma:M^{p-k}\to M^{p+k})=0
\qquad(1\le k<h).}
\tag{8}
$$

For $k=1$, this proves the needed common-kernel condition on $L\otimes A\to B$ for every odd $q\ge5$, uniformly in $p$. For later use, (7) also gives joint separation of $\Lambda^4W$ on $A=M^{p-1}$ when $h\ge4$. The argument does not give these two-form conclusions at $q=3$.

Equation (8) concerns the complete family of actual exterior multipliers. It does not identify it with an exterior compound of one evaluated matrix.

## Polynomial coefficient gap

**Lemma.** Let $T:L\otimes A\to B$ be any linear action with

$$
\bigcap_{\lambda\in L}\ker T_\lambda=0.
\tag{9}
$$

For the odd skew matrix (2), every homogeneous polynomial kernel of coefficient degree $e<h$ is zero. At degree $h$, each nonzero source coefficient is supported on the unique unmatched carrier vertex of a matching on the other $q-1$ vertices.

**Proof.** Write a homogeneous kernel as $x(b)=\sum_\nu b^\nu x_\nu$, with $x_\nu\in U\otimes A$. Regard each variable appearing in $b^\nu$ as an edge on its carrier indices $i,j$. If a vertex $v$ is unused, examine row $v$ of $\Omega x$ at the monomial $b^\nu b_{vi,\alpha}$, where $i\ne v$. The only matrix variable in that monomial incident to $v$ is the appended one. Its coefficient is therefore

$$
\pm T_{\lambda_\alpha}(x_\nu)_i.
$$

It vanishes for every $\alpha$, so (9) gives $(x_\nu)_i=0$. If two carrier vertices are unused, this kills every component of $x_\nu$.

A degree-$e$ monomial uses at most $2e$ vertices. If $e<h$, at least three vertices are unused, proving the first assertion. If $e=h$, a surviving monomial must use exactly $2h=q-1$ vertices. Its $h$ edges are consequently disjoint, and the preceding argument kills every source component except the unmatched vertex. $\square$

Applying this lemma with the actual two-form action and (8) proves

$$
\boxed{K_e=0\qquad(0\le e<h).}
\tag{10}
$$

No substitution of arbitrary maps in $\operatorname{Hom}(A,B)$ occurs: the variables in (2) only vary coefficients of actual two-forms. Condition (9) was proved for precisely that action.

## Critical coefficient space

Define the finite-dimensional prolongation space

$$
\mathcal P_h^a(M)=
\left\{\Phi:\operatorname{Sym}^hL\to M^a:
\beta\Phi(\gamma u)=\gamma\Phi(\beta u)
\text{ for all }\beta,\gamma\in L,
\ u\in\operatorname{Sym}^{h-1}L\right\},
\qquad a=p-1.
\tag{11}
$$

The products outside $\Phi$ are actual two-form actions. The products inside it are symmetric products of formal two-form arguments.

**Proposition.** After fixing the carrier volume convention for the maximal Pfaffians, there is a natural linear identification

$$
\boxed{K_h\cong\mathcal P_h^{p-1}(M).}
\tag{12}
$$

**Proof.** The preceding lemma expresses every possible coefficient as a labeled near-perfect matching, with its value in the unmatched carrier component. Normalize its sign by the corresponding maximal-Pfaffian sign.

Fix $h-1$ matching edges and their labels. Three carrier vertices remain. Their three possible unmatched components give coefficient-linear maps $A_0,B_0,C_0:L\to M^{p-1}$. The kernel equations on the three paths of length two give, with the normalized signs,

$$
\alpha B_0(\beta)=\beta A_0(\alpha),\qquad
\alpha C_0(\gamma)=\gamma A_0(\alpha),\qquad
\beta C_0(\gamma)=\gamma B_0(\beta).
\tag{13}
$$

Subtracting the first two equations with $\beta=\gamma$ and using (9) gives $B_0=C_0$. The third equation and the first then give $A_0=B_0$ in the same way. Thus an edge can slide into the unmatched vertex, retaining its two-form label, without changing the normalized body coefficient.

These slides connect every placement of a fixed multiset of edge labels. One way to see this is to regard the unmatched slot and the two slots of each labeled edge as fixed positions: a slide swaps the vertex in the unmatched slot with a vertex in any other slot. These swaps generate all permutations of carrier vertices, including exchanges of labeled edge positions. The coefficient therefore depends only symmetrically and multilinearly on the $h$ body labels. Denote the resulting map by $\Phi$.

The remaining path equations in (13), with the other $h-1$ labels fixed, are precisely (11). Conversely, given such a $\Phi$, replace each degree-$h$ product in the formal maximal-Pfaffian vector by its image under $\Phi$. Multiplying by $\Omega$ produces only labeled graphs consisting of one path of length two and $h-1$ disjoint edges. The two contributions on that path cancel by (11). The resulting polynomial vector is therefore in $K_h$. Every symmetric label choice occurs in a matching monomial, proving injectivity of this correspondence as well. $\square$

This identifies a concrete actual-module obstruction at the first possible coefficient degree. The classification is stronger than merely locating the carrier matching shape, but it does not assert that $\Phi$ is multiplication by a fixed lower-degree cohomology class.

## Exterior factorization when q is at least nine

For $h\ge4$, every $\Phi$ in (11) factors through the actual wedge map

$$
\operatorname{Sym}^h(\Lambda^2W)\longrightarrow\Lambda^{2h}W.
\tag{14}
$$

To prove this, take a quadratic relation $\rho=\sum_i\alpha_i\beta_i\in\operatorname{Sym}^2L$ whose actual exterior product is zero, and take $u\in\operatorname{Sym}^{h-2}L$. Applying (11) twice gives, for arbitrary $\delta,\epsilon\in L$,

$$
\delta\epsilon\Phi(\rho u)
=\sum_i\alpha_i\beta_i\Phi(\delta\epsilon u)=0.
\tag{15}
$$

Products of two two-forms span $\Lambda^4W$. Joint separation on $M^{p-1}$ from (7) therefore gives $\Phi(\rho u)=0$.

For completeness, the kernel of $\operatorname{Sym}(\Lambda^2W)\to\Lambda^{\mathrm{even}}W$ is generated by these quadratic relations. In a basis, a product of pair variables with a repeated exterior index is zero by a quadratic relation. When all indices are distinct, two-edge exchanges identify, with the exterior sign, every matching on that index set with the canonical adjacent pairing. Repeatedly pairing the smallest remaining index with the next one gives an explicit reduction. The resulting degree-$j$ representatives are indexed by $2j$-subsets, and their images are the independent exterior basis vectors. This proves the presentation and hence (14).

Thus for $q\ge9$ a critical polynomial kernel is encoded by an actual-form linear map

$$
\overline\Phi:\Lambda^{q-1}W\longrightarrow M^{p-1}
\tag{16}
$$

whose pullback satisfies (11). The factorization argument does not cover $q=5,7$, because it requires joint four-form separation on this particular source degree.

## Remaining injection question

Ordinary multiplication by $z\in M^{p-q}$ gives a compatible map

$$
\Phi_z(\beta_1\cdots\beta_h)=\beta_1\cdots\beta_h z.
\tag{17}
$$

Here $M^{p-q}=0$ by (1), so all such maps vanish. Proving that (17) exhausts (11) would eliminate $K_h$. Even after that step, one would still need to exclude new polynomial generators of $K$ in degrees greater than $h$. Neither conclusion follows from the present argument.

For each fixed generic body $\eta$, generic matrix injection is equivalent to $K=0$: a rational kernel can be cleared of denominators, and $S\otimes U\otimes A$ is a free $S$-module. This keeps the all-coefficient-degree issue explicit.

There is also a direct necessary expansion condition. For every subspace $X\subset A$, let $LX\subset B$ be its actual two-form image. If $\dim LX<\dim X$, then every evaluated $\Omega$ has a kernel on $U\otimes X$, by dimension. Top-wedge duality identifies $B^*\cong M^p$, and

$$
(LX)^\perp=
\{y\in M^p:xy=0\text{ in }\Lambda^{2p-1}W\text{ for every }x\in X\}.
\tag{18}
$$

The actual product is well-defined on cohomology representatives: an $\eta$ boundary times an $\eta$ cycle is literally zero. Pairing with every two-form detects a $(2p-1)$-form, proving (18). Conditional RC and the socle result give joint separation, but do not by themselves supply the stronger inequality $\dim LX\ge\dim X$ for every $X$.

The branch therefore leaves two precise module obligations: control the prolongation space (11) and all higher coefficient-degree kernels, or establish an actual exterior-action expansion mechanism strong enough to construct an injective odd matrix. The family separation in (8) supplies neither a compound theorem nor a replacement for these obligations.
