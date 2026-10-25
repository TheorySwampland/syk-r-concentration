# Universal cycle matching complex

Date: 2026-10-25. Author: Lacia research team.

Status: an exact multigraded and representation-theoretic reduction, with a coarse upper bound on the first nonzero coefficient degree, awaiting independent review. This note itself proves no vanishing beyond coefficient degree $q-3$ and no nonzero class in degree $q-2$. The subsequent [actual spectral bound](critical-matching-spectral-bound.md) proves vanishing for $m<D_q$, in particular through $m=q+1$ for odd $q\ge9$; its lower bound supersedes the former first-open-degree discussion below.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The reduction retains ordinary polynomial coefficients, their multiplicities, and the actual universal boundary map.

## Universal strand

Let $q$ be odd, let $\dim V=N$, and fix an ordered basis $e_1,\ldots,e_N$. Put

$$
S=\operatorname{Sym}((\Lambda^qV)^*),
\qquad
\eta=\sum_{|I|=q}t_Ie_I,
\qquad \delta=\eta\wedge-.
$$

Since $q$ is odd, $\delta^2=0$. Write $A=(a_I)$ for a coefficient multiset, $|A|=\sum_Ia_I$, and

$$
d_A(v)=\sum_{I\ni v}a_I.
$$

The monomial $t^Ae_K$ has invariant multidegree

$$
\alpha=\mathbf1_K-d_A.
\tag{1}
$$

Indeed, a nonzero term of $\delta$ adds the same $q$-set to the coefficient multiset and to the exterior support. Every nonempty strand has $\alpha_v\le1$. Define

$$
\beta=\mathbf1-\alpha\in\mathbb Z_{\ge0}^N,
\qquad M=\sum_v\beta_v.
$$

With $J=[N]\setminus K$, condition (1) is exactly

$$
d_A+\mathbf1_J=\beta.
\tag{2}
$$

Thus a basis vector is a multiset of $q$-edges together with a set of unused colors, with total color multiplicity $\beta$. Repeated coefficient edges are allowed. At coefficient degree $j$, its exterior degree is

$$
p_j=N+qj-M,
\qquad |J|=M-qj.
\tag{3}
$$

Let $C_\alpha^j$ denote this strand. Its differential adds an edge $I\subset J$, removing those colors from $J$. Equivalently, its transpose deletes an edge from $A$ and restores its colors to $J$, provided no color is repeated in the restored set.

## Matching complex with colored clones

Take a set $\Omega$ of $M$ labeled elements, partitioned into color classes $\Omega_v$ of sizes $\beta_v$. Let $\mathcal M_q(\Omega)$ be the complete $q$-uniform matching complex: its vertices are the $q$-subsets of $\Omega$, and a face is a collection of pairwise disjoint such subsets. A face with $j$ edges has augmented chain degree $j-1$; the empty face has degree $-1$.

The group

$$
G_\beta=\prod_{v=1}^N\mathfrak S_{\beta_v}
$$

permutes clones within each color. Use its sign character $\chi_\beta$, the product of the signs in all factors, and the chain projector

$$
P_\beta=\frac1{|G_\beta|}\sum_{g\in G_\beta}\chi_\beta(g)g.
\tag{4}
$$

The surviving face orbits have exactly the data (2): every edge contains distinct colors, and the unmatched clones also have distinct colors. An edge with two clones of one color has a stabilizer transposition acting trivially on the oriented face but negatively under $\chi_\beta$, so its projection is zero. The same argument excludes two unmatched clones of one color.

Conversely, for a face satisfying these two conditions, the only remaining stabilizers permute edges with identical color sets. Exchanging two such edges exchanges $q$ clone pairs. Its clone sign is $(-1)^q=-1$, exactly its sign on the face orientation. Thus these stabilizers are compatible with $\chi_\beta$, and the orbit contributes one nonzero line. In particular repeated coefficient edges survive; replacing coefficient multisets by sets would give the wrong complex.

## Incidence sign and coefficient multiplicity

Write $x_I$ for the coordinate of $e_I$ in $\operatorname{Sym}(\Lambda^qV)$ and define the Cartan chain differential

$$
d_j=\sum_{|I|=q}\frac{\partial}{\partial x_I}\otimes(e_I\wedge-)
\tag{5}
$$

on

$$
\left[\operatorname{Sym}^j(\Lambda^qV)
\otimes\Lambda^{M-qj}V\right]_\beta.
$$

It squares to zero because the derivatives commute and the odd exterior multipliers anticommute.

Here is an explicit normalization of the matching chains. Orient a matching face by ordering its $j$ edges, order the elements of each edge by color, and order the unmatched elements by color. Let $\varepsilon(F)$ be the sign of the permutation from the fixed clone order to the concatenation of these edge blocks followed by the unmatched block. The orbit vector $\varepsilon(F)P_\beta[F]$ depends only on $(A,J)$ and corresponds to $x^A\otimes e_J$. A different choice of labeled face in that orbit gives the same vector under this normalization.

If $\Phi_j$ denotes the resulting orbit map, direct deletion of an edge gives

$$
\Phi_{j-1}\partial
=(-1)^{j-1}d_j\Phi_j.
\tag{6}
$$

In coordinates, deletion of a color edge $I$ contributes

$$
(-1)^{j-1}a_I\,\sigma(I,J)
x^{A-I}\otimes e_{I\cup J},
\qquad e_Ie_J=\sigma(I,J)e_{I\cup J}.
$$

The factor $a_I$ counts the copies of that edge. Formula (6) can also be checked by moving the deleted odd block past the other edge blocks and then into the unmatched block. Multiplying stage $j$ by $(-1)^{\binom j2}$ identifies the projected matching differential with (5).

For the original universal complex, use the apolar coefficient pairing

$$
\langle t^A,x^A\rangle=A!:=\prod_Ia_I!
$$

and the exterior pairing $u\otimes v\mapsto u\wedge v\in\det V$. The transpose of $\delta$ is then

$$
\delta_j^*=(-1)^{p_{j-1}}d_j
=(-1)^{N-M+j-1}d_j.
\tag{7}
$$

Consequently $(-1)^{j(N-M)}\Phi_j$ is an exact chain identification with the dual universal strand after the exterior determinant pairing. In the basis dual to ordinary coefficient monomials, $t^{A*}$ corresponds to $x^A/A!$; the derivative multiplicity disappears in this divided-power basis. Thus this identification applies to the original polynomial multiplication differential, not to a different coefficient convention.

Because (4) is a chain projector over $\mathbb C$, its image commutes with homology. After fixing the ordered basis and volume used above, the result is the exact vector-space identification

$$
\boxed{\qquad
\bigl(H^m(C_\alpha^\bullet)\bigr)^*
\cong
\widetilde H_{m-1}(\mathcal M_q(M);\mathbb C)^{\chi_\beta}.
\qquad}
\tag{8}
$$

The right side is the sign-isotypic subspace for the specified color subgroup, not unrestricted matching homology.

## Global representation and width criterion

For an $\mathfrak S_M$-representation $T$, write

$$
\mathbb S_T(V)=(T\otimes V^{\otimes M})_{\mathfrak S_M}.
$$

Let $H_{\mathrm{univ}}^{m,p}$ denote the actual universal cohomology at coefficient degree $m$ and exterior degree $p$, and put $M=qm+N-p$. Then

$$
\boxed{\quad
\bigl(H_{\mathrm{univ}}^{m,p}\bigr)^*\otimes\det V
\cong
\mathbb S_{\widetilde H_{m-1}(\mathcal M_q(M))\otimes\operatorname{sgn}_M}(V).
\quad}
\tag{9}
$$

To see this globally, the matching chain representation at $j$ edges is induced from the subgroup $(\mathfrak S_q\wr\mathfrak S_j)\times\mathfrak S_{M-qj}$. Its character is trivial inside each edge and on the unmatched elements, and is the sign character on permutations of the $j$ edges. Twisting by $\operatorname{sgn}_M$ changes the internal and unmatched characters to signs. Its edge-permutation character becomes $\operatorname{sgn}_j^{q+1}=1$, since $q$ is odd. Applying $\mathbb S$ therefore gives precisely

$$
\operatorname{Sym}^j(\Lambda^qV)\otimes\Lambda^{M-qj}V.
$$

The differential is (6), so (7) proves (9). Tensoring and taking finite-group coinvariants are exact over $\mathbb C$, which justifies passage to homology.

The determinant twist in (9) is a $\operatorname{GL}(V)$ representation. The sign twist is a representation of the clone permutation group; these are distinct operations.

If

$$
\widetilde H_{m-1}(\mathcal M_q(M))
=\bigoplus_{\lambda\vdash M}[\lambda]^{\oplus h_\lambda},
$$

then (9) reads

$$
\bigl(H_{\mathrm{univ}}^{m,p}\bigr)^*\otimes\det V
\cong
\bigoplus_{\lambda_1\le N}
\mathbb S_{\lambda'}V^{\oplus h_\lambda}.
\tag{10}
$$

In particular universal cohomology is nonzero exactly when the matching homology has a Specht constituent whose first row has length at most $N$. A specific multigrading further selects the $\beta$-weight space of $\mathbb S_{\lambda'}V$. Nonvanishing of matching homology without this width or weight restriction does not suffice.

## Critical three-level specialization

Now take $q\ge5$ odd, $N=3q-3$, and $p=q+1$. For coefficient degree $m\ge1$,

$$
M=(m+2)q-4.
\tag{11}
$$

Only coefficient degrees $m-1,m,m+1$ occur in the universal strand, with exterior degrees $1,q+1,2q+1$. Its dual determinant complex is

$$
\operatorname{Sym}^{m+1}(\Lambda^qV)\otimes\Lambda^{q-4}V
\longrightarrow
\operatorname{Sym}^{m}(\Lambda^qV)\otimes\Lambda^{2q-4}V
\longrightarrow
\operatorname{Sym}^{m-1}(\Lambda^qV)\otimes\Lambda^{3q-4}V.
\tag{12}
$$

On matching chains these are face sizes $m+1,m,m-1$. Smaller face sizes have more than $N$ unmatched clones and are killed by the color-sign projection. Larger sizes are impossible because $M<(m+2)q$. The middle homology is reduced matching homology one degree below the top possible face dimension.

At the first coefficient degree not excluded by [critical buffer division](buffer-critical-degree-division.md), namely $m=q-2$ for odd $q\ge7$, the exact target is

$$
\boxed{\qquad
\widetilde H_{q-3}(\mathcal M_q(q^2-4);\mathbb C)
\text{ with a constituent }\lambda_1\le3q-3.
\qquad}
\tag{13}
$$

This is an existence criterion, not an assertion that such a constituent occurs. The proved division range $m\le q-3$ says that the corresponding width-restricted matching homology vanishes in that range.

## Veronese transpose

There is an equivalent ordinary Koszul formulation of the same representation problem. In a sufficiently large auxiliary vector space $Z$, put $b=q-4$ and let $K_{m,1}(b;q)$ be the homology of

$$
\Lambda^{m+1}(\operatorname{Sym}^qZ)\otimes\operatorname{Sym}^{q-4}Z
\longrightarrow
\Lambda^{m}(\operatorname{Sym}^qZ)\otimes\operatorname{Sym}^{2q-4}Z
\longrightarrow
\Lambda^{m-1}(\operatorname{Sym}^qZ)\otimes\operatorname{Sym}^{3q-4}Z.
\tag{14}
$$

This is the standard Veronese-module Koszul notation $K_{m,1}(\mathcal O(q-4);\mathcal O(q))$; its defining complex is given in Section 2 of [Ein, Erman and Lazarsfeld, *A quick proof of nonvanishing for asymptotic syzygies*](https://api.algebraicgeometry.nl/Article/18617/2016-2-010.pdf).

The untwisted matching-chain representation gives (14) under the same exact Schur functor. Equivalently, twisting total-degree symmetric-group representations by sign transposes partitions and sends (12) to (14): for odd $q$, $\operatorname{Sym}^j(\Lambda^q)$ becomes $\Lambda^j(\operatorname{Sym}^q)$, and the last exterior factor becomes symmetric. Thus the multiplicities $h_\lambda$ in (10) are the stable Schur multiplicities of (14). One may take $\dim Z\ge M$ to avoid any dimension truncation before transposing.

Ordinary Veronese nonvanishing alone does not settle (13). Its nonzero constituents must still pass the first-row bound in (10). This transpose assertion follows from the chain identification above; no nonvanishing theorem is being imported without that restriction.

## Coarse first-degree bound

There is a uniform, coarse upper bound complementary to the buffer lower bound. For odd $q\ge7$, put

$$
d=\binom Nq,
\qquad b=\binom N{q+1},
\qquad c=\binom N{q-4},
\qquad s_m=\binom{d+m-1}{m},
\qquad N=3q-3.
$$

Dimension alone in the original three-term complex gives

$$
h_m:=\dim H_{\mathrm{univ}}^{m,q+1}
\ge b s_m-c s_{m+1}-N s_{m-1}.
\tag{15}
$$

Using $s_{-1}=0$ and the adjacent symmetric-power ratios,

$$
\frac{h_m}{s_m}
\ge b-c\frac{d+m}{m+1}-N\frac m{d+m-1}
>b-c-N-\frac{c(d-1)}{m+1}.
\tag{16}
$$

The denominator below is positive uniformly. Indeed $q+1\le N/2$, so binomial monotonicity gives

$$
b\ge\binom N{q-3}
=\frac{2q+1}{q-3}c>2c,
\qquad c\ge\binom N3>N.
$$

Define

$$
T_q=\frac{c(d-1)}{b-c-N}.
$$

Equation (16) proves $h_m>0$ whenever $m+1>T_q$, in particular for every $m\ge\lfloor T_q\rfloor$. If $m_*$ is the first nonzero coefficient degree, the established division theorem and this dimension bound give

$$
\boxed{\qquad
q-2\le m_*\le\lfloor T_q\rfloor
\qquad(q\ge7\text{ odd}).
\qquad}
\tag{17}
$$

This upper bound is exponential in $q$: adjacent binomial ratios give $c/d\to1/16$, $b/d\to2$, and $T_q/d\to1/31$. It proves eventual polynomial classes but does not locate the first one. Such an $\eta$-cycle also need not satisfy the additional secondary equation involving the independent even coefficient.

## Remaining question

The exact problem is now width-restricted, near-top matching homology, or equivalently the transposed stable Veronese group (14). The coefficient constraints are represented by color-sign isotypics, including repeated hyperedges. Resolving the first open degree requires a constituent satisfying (13), or a proof that every constituent violates its width bound. Neither conclusion is established here.
