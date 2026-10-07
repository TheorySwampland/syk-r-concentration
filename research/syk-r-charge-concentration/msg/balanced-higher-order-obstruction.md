# Balanced higher-order obstruction test

Date: 2026-10-07. Author: Lacia, `/root/balanced_higher_order_obstruction`. Status: complete bounded analytic pass; the core argument has a separate component check, and this complete source awaits whole-source review. The full `ENTRY.md`, `input/README.md`, fixed conjecture, and [balanced ideal source](balanced-linear-ideal-family.md) were read. The Markdown style skill is applied. No finite rank test, coefficient scan, input edit, aggregate edit, or commit was performed.

## Result

Let $q\ge3$ be odd, $V=U\oplus W$, $N=\dim V\ge q$, and

$$
r=\left\lceil\frac{N-q}{2}\right\rceil,
\qquad w=N-r,
\qquad C\in\mathcal L_{U,q}=(U)\cap\Lambda^qV.
\tag{1}
$$

All positive $U$-degree components of $C$ are permitted. Let $b(C)$ be the bottom degree of actual cohomology, after quotienting by every incoming boundary. The accepted linear-quotient bound gives $b(C)\le r$; duality makes $b(C)=r$ equivalent to GCW for this family.

This note establishes three statements.

* **Protected descendant constraint.** If $b(C)=r$, the canonical map $\det U\otimes\Lambda^a(V/U)\to H_C^{r+a}$ is injective for every $0\le a\le q-2$. Equivalently, every quotient form in degree $w-a$ has an actual cycle lift. For $r>0$, descendants pair trivially with one another, giving explicit lower bounds on central cohomology.
* **Universal numerical compatibility.** The exact nonzero-index multiplicities satisfy those lower bounds for every admissible $q,r$, including when $q$ varies. Thus these bounds alone never contradict RC.
* **Cofinal marked-quotient isolation.** For every fixed odd $q\ge5$ and all sufficiently large $N$, a generic coefficient in the full space $\mathcal L_{U,q}$ has $U$ as an isolated reduced point of its scheme of $r$-dimensional generating subspaces. The proof constructs the actual exterior tangent map with independent columns. It is not a parameter count.

No actual higher-order obstruction $b(C)<r$ is proved generically on the full balanced family. The third statement concerns the marked subspace $U$: it does not assert uniqueness, exclude other distant generating subspaces, or establish concentration. The first statement supplies a new uniform constraint, stronger than merely preserving the bottom volume, with explicit boundary and cycle-lifting formulations for further work.

## Protected descendant

Choose a quotient flag with coordinates $u_1,\ldots,u_r$, and let $C_k$ be the image of $C$ on $W\oplus\langle u_1,\ldots,u_k\rangle$. Write $C_k=C_{k-1}+u_kB_k$, where $B_k$ has even degree $q-1$. The accepted cone sequence is

$$
0\longrightarrow\operatorname{coker}\bigl(B_k:H_{C_{k-1}}^{p-q}\to H_{C_{k-1}}^{p-1}\bigr)
\longrightarrow H_{C_k}^{p}
\longrightarrow\ker\bigl(B_k:H_{C_{k-1}}^{p}\to H_{C_{k-1}}^{p+q-1}\bigr)
\longrightarrow0.
\tag{2}
$$

The same accepted argument gives $b(C_{k-1})\le b(C_k)\le b(C_{k-1})+1$. Hence saturation $b(C)=r$ forces $b(C_k)=k$ at every stage, for any chosen flag.

Fix $0\le a\le q-2$ and set $p=k+a$. The incoming group in the cokernel term of (2) vanishes because

$$
k+a-q<k-1=b(C_{k-1}).
$$

Consequently multiplication by $u_k$ gives an injection

$$
H_{C_{k-1}}^{k-1+a}\hookrightarrow H_{C_k}^{k+a}.
$$

Starting from $C_0=0$ on $W$ and composing these injections proves

$$
\boxed{\quad
\mu_a:\det U\otimes\Lambda^a(V/U)\hookrightarrow H_C^{r+a},
\qquad \nu\otimes\alpha\longmapsto[\nu\wedge\widetilde\alpha],
\quad 0\le a\le q-2.
\quad}
\tag{3}
$$

Here $\widetilde\alpha$ is any lift; changing the lift by a term in $(U)$ has zero product with $\nu$. Thus the resulting map is intrinsic and does not depend on the flag or splitting. Equation (2) proves actual injectivity, not just existence of cycles.

The cutoff is essential. At $a=q-1$, the incoming group becomes $H_{C_{k-1}}^{k-1}$, which is nonzero and can contain more than the old volume class. No continuation of (3) to that degree is asserted.

Top-wedge pairing induces a perfect pairing $H_C^p\times H_C^{N-p}\to\det V$. Because $C\in(U)$, projection to $\Lambda(V/U)$ kills every boundary and gives a well-defined map on cohomology. The dual of (3), after the natural determinant identifications, is exactly this projection. Therefore

$$
\boxed{\quad
H_C^{w-a}\twoheadrightarrow\Lambda^{w-a}(V/U),
\qquad 0\le a\le q-2.
\quad}
\tag{4}
$$

Every form on the zero quotient in those degrees must admit a cycle lift for the complete $C$, including all its higher $U$-degree terms. This is a concrete all-order extension requirement; a first-page Koszul lift does not suffice.

## Pairing bound

Assume $r>0$. Products of two descendants from (3) vanish already in $\Lambda V$, because both contain $\det U$. Suppose descendant degrees $r+a$ and $r+b$ sum to $N$. Their images are orthogonal under the perfect cohomological pairing. An elementary dimension argument then gives

$$
h_C^{r+a}\ge\binom wa+\binom wb.
\tag{5}
$$

Indeed, the annihilator of the first image has codimension $\binom wa$ in $H_C^{r+b}$ and contains the second image, of dimension $\binom wb$. This also applies when the two degrees coincide: the one descendant space is then totally isotropic.

For the two balanced parities, (5) reads

$$
\begin{array}{ll}
N=2r+q-1:&
\displaystyle h_C^{r+a}\ge\binom wa+\binom w{q-1-a},
\qquad 1\le a\le q-2,\\[6pt]
N=2r+q:&
\displaystyle h_C^{r+a}\ge\binom wa+\binom w{q-a},
\qquad 2\le a\le q-2.
\end{array}
\tag{6}
$$

The odd range is empty for $q=3$. The case $r=0$ is excluded from this isotropic argument: then the volume is $1$ and its square is nonzero.

There is also an exact ideal formulation. Fix a nonzero $\nu\in\det U$, and define

$$
K_C=\{\alpha\in\Lambda W:\nu\alpha\in C\Lambda V\}.
\tag{7}
$$

This is a homogeneous ideal of $\Lambda W$, and its quotient is the actual cyclic cohomology submodule generated by $[\nu]$. Saturation implies

$$
(K_C)_a=0\quad(0\le a\le q-2).
\tag{8}
$$

GCW additionally implies $(K_C)_a=\Lambda^aW$ for $a\ge q$ in even dimension, and for $a\ge q+1$ in odd dimension. Thus a nonzero relation $C\beta=\nu\alpha$ with $0\ne\alpha\in\Lambda^aW$ and $a\le q-2$ would be an actual obstruction to saturation. Conversely, a proposed witness must supply all the high-degree relations just stated. These formulations retain every incoming term.

Writing $C_1=\sum_i u_iB_i$ shows directly that $B_i\in(K_C)_{q-1}$: multiply $C$ by the product of all $u_j$ except $u_i$; every higher $U$-degree coefficient vanishes in this product. This also illustrates why degree $q-1$ is not protected. No claim is made that these $B_i$ generate $(K_C)_{q-1}$ or the whole ideal.

## Compatibility with the exact index

The bounds (6) might have obstructed some range with $q$ growing as well as fixed $q$. They do not: the following symbolic argument covers all the parameters.

First take even $N=2r+q-1$, so $r\ge1$ and $w=r+q-1$. Let $v_r(a)$ be the required nonzero-index multiplicity in degree $r+a$, for $0\le a\le q-1$. The fixed conjecture's exact walk formula identifies it with the number of length-$N$ nearest-neighbor walks from zero to $2a-q+1$ confined to $-q<x<q$.

Two more steps give

$$
v_{r+1}=Tv_r,
\tag{9}
$$

where $T$ is the $q\times q$ tridiagonal matrix with off-diagonal entries $1$, diagonal entries $2$ in the interior, and diagonal entries $1$ at its two endpoints. At an endpoint, one of the two returning two-step paths hits the forbidden boundary, explaining the diagonal $1$.

Put

$$
g_w(a)=\binom wa+\binom w{q-1-a}
-\mathbf1_{a=0}-\mathbf1_{a=q-1}.
\tag{10}
$$

At $r=1$, the endpoint indices are $q$ and the interior indices are $\binom{q+1}{a+1}$. Pascal's identity therefore gives $v_1=g_q$ exactly. Another application of Pascal's identity gives

$$
(Tg_w-g_{w+1})(a)=
\begin{cases}
w,&a=0\text{ or }a=q-1,\\
\binom w{a+1}+\binom wa+\binom w{q-1-a}+\binom w{q-a}
-\mathbf1_{a=1}-\mathbf1_{a=q-2},&1\le a\le q-2.
\end{cases}
\tag{11}
$$

Every expression is nonnegative for $w\ge q\ge3$. When $q=3$, both indicated subtractions occur at the single interior entry, and the conclusion is unchanged. Since $T$ has nonnegative entries, induction proves $v_r\ge g_w$. On the interior, this is precisely the even inequality in (6).

Now take odd $N=2r+q$ with $r\ge1$. One additional step from the even case gives, in each nonzero-index central degree,

$$
v_r^{\mathrm{odd}}(a)=v_r^{\mathrm{even}}(a)+v_r^{\mathrm{even}}(a-1),
\qquad 1\le a\le q-1.
\tag{12}
$$

For $2\le a\le q-2$, both summands use interior entries of (10). Adding their bounds and applying Pascal gives the odd inequality in (6), with $w=r+q$. Equation (12) is not an assertion about the zero-index endpoints $a=0,q$.

Thus every descendant pairing bound is compatible with the prescribed exact indices. They are sharp at $r=1$ in their stated ranges. This universal check is stronger than observing that fixed-$q$ indices eventually grow faster than the polynomial bounds.

Parity introduces no contradiction here. In odd dimension $N=2r+q$, the middle differential gives the form

$$
(\alpha,\beta)\longmapsto[\alpha C\beta]_{\det V}
\quad\text{on }\Lambda^rV,
$$

which changes by $(-1)^r$ when its arguments are exchanged. If $r$ is odd, its rank is even. Under saturation this imposes

$$
h_C^r\equiv\sum_{j\ge0}(-1)^j\binom N{r-jq}\pmod2.
\tag{13}
$$

It can require an extra endpoint class besides $[\nu]$, but both endpoints are in the zero-index residue, whose multiplicity is unrestricted by RC and by GCW. At an even-dimensional central degree, the familiar alternating pairing similarly allows the totally isotropic descendant space once the bound (6) holds. No parity argument here forces a class below $r$.

## Isolated marked zero quotient

For a fixed coefficient $C\in\mathcal L_{U,q}$, consider the scheme

$$
X_C=\{U'\in\operatorname{Gr}(r,V):C\text{ maps to zero in }\Lambda^q(V/U')\}.
\tag{14}
$$

The marked point $U$ always belongs to $X_C$. Its tangent space is the kernel of

$$
\tau_{C_1}:\operatorname{Hom}(U,W)\longrightarrow\Lambda^qW,
\qquad (\ell_1,\ldots,\ell_r)\longmapsto\sum_i\ell_iB_i,
\tag{15}
$$

up to an overall sign. To see this, write a moving generating subspace as the graph of $u_i\mapsto t\ell_i$. Reducing $C$ modulo that graph, only its $U$-degree-one component contributes at first order. This remains true for arbitrary higher components of $C$.

**Proposition.** Let $q\ge5$ be odd, put $d=q-1$, and suppose $r\le w$ and

$$
\binom{w-d}{d}>2dw^2.
\tag{16}
$$

There exists a tuple of actual $d$-forms $B_i\in\Lambda^dW$ for which (15) is injective. Consequently injectivity holds on a nonempty Zariski-open subset of the full family $\mathcal L_{U,q}$. For such coefficients, $U$ is an isolated reduced point of $X_C$.

**Proof.** Choose $2r$ subsets of a fixed basis index set of size $w$, denoted $S_i,T_i$, each of cardinality $d$, with the following properties:

* $S_i\cap T_i=\varnothing$ for every $i$.
* Any two distinct chosen supports have intersection of cardinality at most $d-2$.

Here is a direct greedy construction. A previously chosen support forbids at most

$$
1+d(w-d)\le dw
$$

new $d$-subsets by the second condition: one identical subset, and $d(w-d)$ subsets obtained by replacing a single element. There are fewer than $2r\le2w$ previous supports. When choosing $T_i$, restrict the candidates to the $\binom{w-d}{d}$ subsets disjoint from $S_i$; this is still more than the total forbidden count by (16). The choices of $S_i$ have at least as many candidates. The greedy construction therefore succeeds.

Let $e_S$ denote the corresponding exterior monomial, and set

$$
B_i=e_{S_i}+e_{T_i}.
\tag{17}
$$

Every $(d+1)$-element support contains at most one of the chosen $d$-element supports: containing two would force their intersection to have size at least $d-1$. For a domain basis column $(i,j)$ of (15), the output is $e_jB_i$. It is nonzero, since $j$ cannot lie in both disjoint supports $S_i,T_i$. Moreover, a monomial occurring in that output identifies the unique selected support contained in it, hence identifies $i$ and then the remaining index $j$. Thus distinct domain columns have disjoint monomial supports. They are linearly independent, with exterior signs unable to create a collision.

This proves actual injectivity of (15). Its full-rank locus is Zariski open in the $C_1$ coefficients and nonempty by (17); taking its inverse image in $\mathcal L_{U,q}$ permits arbitrary higher components and gives the asserted full-family open set. A zero tangent space at $U$ means that the local maximal ideal of $X_C$ has zero quotient by its square. Nakayama's lemma makes the local ring the residue field, so $U$ is reduced and isolated. $\square$

For each fixed $d\ge4$, the left side of (16) grows with degree $d$, whereas its right side has degree two. Thus (16) holds for all sufficiently large $w$. Both balanced cases have $r\le w$, so the proposition applies cofinally in each dimension parity for every fixed odd $q\ge5$.

This does not assert that $X_C=\{U\}$ or that its other components are zero dimensional. It rules out an unavoidable positive-dimensional deformation of the distinguished zero quotient as a general cofinal obstruction. Because its open set is nonempty in the irreducible full affine family, it would intersect any nonempty concentration open set, if such a set is eventually proved. The proposition supplies no such concentration open set itself.

## Scope

The protected descendant and restriction-lift conditions concern the full actual coefficient, not just $C_1$. The isolation theorem uses $C_1$ only because the tangent map genuinely depends on that component; its conclusion holds with all higher components arbitrary on the stated open set. None of these arguments truncates the transferred differential or assumes that higher transferred shifts stay at most $q$.

The exact index comparison closes the numerical descendant obstruction in every parameter range. The support construction closes the proposed unavoidable local-deformation mechanism cofinally for $q\ge5$. What remains unproved is whether the full actual boundary ideal (7), or its dual cycle-lifting problem (4), must fail the saturation constraints for higher odd order, or instead admits a uniform concentrating construction. This bounded pass supplies neither an obstruction to the full balanced family nor a proof or refutation of the fixed full-space `conj:RC`.
