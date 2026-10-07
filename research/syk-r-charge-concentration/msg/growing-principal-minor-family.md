# Growing principal-minor family

Date: 2026-10-07. Author: Lacia, `/root/growing_principal_minor_family`. Status: bounded analytic handoff; the odd-cycle and tridiagonal arguments received a focused independent contributor check, not a fresh whole-source review. The Markdown style skill is applied. No coefficient scan, numerical experiment, input edit, aggregate edit, or commit was performed.

## Result

Fix odd $q\ge3$ and $N\ge q$, let $V=\mathbb C^N$ with its stated ordered basis, and define the literal scalar form

$$
C_q(L)=\sum_{|I|=q}\det(L_I)e_I,
\qquad L=L^{\mathsf T}\in\operatorname{Mat}_{N\times N}(\mathbb R).
\tag{1}
$$

The proposed family with $L$ positive definite is **not** excluded by any bound, depending only on $q$, on the dimension of a linear ideal containing $C_q(L)$. More precisely, write $N=mq+s$, $0\le s<q$. There exist positive definite $L$ with

$$
H_{C_q(L)}^p=0\quad(p<m),
\qquad b(C_q(L))\ge m.
\tag{2}
$$

These vanishings hold on a nonempty Zariski-open subset of the full space of symmetric matrix parameters, which meets the positive definite cone and the locus where every matrix entry is nonzero. In particular, the assertion concerns genuinely dense positive definite matrices as well as the sparse specialization used to prove it.

This is a feasibility result for this coefficient family. Its slope $N/q$ is the already familiar disjoint-volume benchmark; it does not improve the moving central-window bound. No generic exactness theorem at slope $N/2$ is proved.

In the other direction, every positive definite matrix tridiagonal in the stated order gives a linearly factored $C_q(L)$, for every odd $q$. Thus a theorem asserting central-window exactness for **every** positive definite $L$ is false. Genericity within the matrix family remains essential.

## Odd-cycle specialization

Let $L_0$ be block diagonal, with $m$ blocks equal to adjacency matrices of weighted cycles of length $q$, and $s$ additional zero rows and columns. All diagonal entries are zero, and every cycle edge has a nonzero real weight. The blocks occupy consecutive groups of $q$ coordinates. Let $c_a$ be the product of the $q$ edge weights in block $a$.

A proper induced subgraph of a cycle is a disjoint union of paths. Such a graph is bipartite. Its zero-diagonal adjacency determinant vanishes in odd size: in a determinant permutation, every nonzero cycle has even length, since there are neither loops nor odd graph cycles. This also follows directly from the path matching expansion.

Consider a principal minor of total order $q$. If its support is not one complete cycle block, its intersections with all blocks are proper; some intersection has odd size because $q$ is odd, or an isolated zero coordinate is selected. Its determinant therefore vanishes. In a full $q$-cycle block, the only nonzero determinant permutations covering all vertices are the two orientations of the cycle. A cover by transpositions is impossible in odd size, and there is no proper cycle of length at least three. Both orientations have sign $(-1)^{q-1}=1$. Hence

$$
C_q(L_0)=2\sum_{a=1}^m c_a\,\Omega_a,
\qquad \Omega_a=\operatorname{vol}(V_a),\quad \dim V_a=q.
\tag{3}
$$

This includes $q=3$: the two orientations of a triangle are distinct permutation terms.

The actual cohomology of (3), including the incoming image, is explicit. On one block, multiplication by $2c_a\Omega_a$ pairs degree zero isomorphically with degree $q$ and is zero on every other degree. Thus its cohomology is $\bigoplus_{j=1}^{q-1}\Lambda^jV_a$. In the tensor product decomposition of $\Lambda V$, the $a$th summand of the differential carries the sign

$$
(-1)^{\sum_{b<a}\deg\alpha_b}
$$

on a homogeneous tensor $\alpha_1\otimes\cdots\otimes\alpha_m$: this uses odd $q$ and the actual exterior parity. Splitting each block into its contractible pair and zero-differential cohomology therefore gives

$$
\boxed{
\sum_p h_{C_q(L_0)}^p z^p
=\big((1+z)^q-1-z^q\big)^m(1+z)^s.
}
\tag{4}
$$

In particular,

$$
b(C_q(L_0))=m,
\qquad h_{C_q(L_0)}^m=q^m.
\tag{5}
$$

The tensor splitting removes the degree-$q$ boundary in every block. These are cohomology statements, not merely counts of annihilators.

## Positive definite transfer

Put $L(t)=L_0+tI_N$ and $D(t)=C_q(L(t))$. Every coefficient of every exterior multiplication map $d_{D(t)}$ is polynomial in $t$. For each $0\le p<m$, choose nonzero minors at $t=0$ realizing the incoming rank $r_{p-q}(0)$ and outgoing rank $r_p(0)$. A rank-zero minor is interpreted as the constant one. Their product is a polynomial nonzero at zero.

Away from its finitely many roots, both ranks are at least their values at zero. Equation (4) gives

$$
r_{p-q}(0)+r_p(0)=\binom Np.
$$

Oddness supplies $D(t)^2=0$, so for every $t$ the sum of these ranks is at most $\binom Np$. Consequently it is exactly $\binom Np$ away from those roots, and $H_{D(t)}^p=0$. Taking the product over the finitely many degrees $p<m$ proves simultaneous vanishing except at finitely many complex values of $t$.

Since $L_0$ is real symmetric, $L_0+tI_N$ is positive definite for all sufficiently large positive real $t$. Increasing the threshold beyond all real exceptional roots proves (2) for **every sufficiently large real $t$** on this pencil. No value of that threshold or minor evaluation is required. Equality $b=m$ and the value $h^m=q^m$ are claimed only at $t=0$; the shift can kill more cohomology.

The same minor argument with the entries of $L$ as parameters supplies a nonempty Zariski-open set of symmetric matrices. Its intersection with the positive definite cone contains the pencil points just constructed. Vanishing remains true in a Euclidean neighborhood of each such point. A sufficiently small perturbation makes all off-diagonal entries nonzero while preserving positive definiteness and these vanishings. For positive definite $L$, all coefficients $\det L_I$ in (1) are strictly positive.

The previously accepted [linear-quotient bound](positive-coefficient-family.md) states that

$$
C\in(U)\quad\Longrightarrow\quad b(C)\le\dim U,
\tag{6}
$$

with the actual incoming boundaries removed. Given any putative bound $r(q)$, choose $m>r(q)$. The positive definite examples above have $b\ge m$ and hence belong to no ideal generated by at most $r(q)$ linear forms, even if that generating subspace is allowed to depend on $L$. This excludes a uniform bounded-ideal obstruction without requiring a closure argument for the ideal incidence.

It does not exclude a growing ideal bound or another obstruction that might still rule out central-window witnesses.

## Tridiagonal obstruction

Suppose $L$ is symmetric tridiagonal in the fixed order, with diagonal entries $d_i$ and edge entries $b_i=L_{i,i+1}$. Define

$$
\ell=\sum_i d_i e_i.
$$

Then for every odd $q$,

$$
\boxed{\ell\wedge C_q(L)=0.}
\tag{7}
$$

To prove this, fix an ordered $(q+1)$-set $J=\{j_1<\cdots<j_{q+1}\}$. Its coefficient in the left side is

$$
\sum_{a=1}^{q+1}(-1)^{a-1}d_{j_a}\det L_{J\setminus\{j_a\}}.
\tag{8}
$$

A determinant of a principal tridiagonal submatrix expands as a sum over matchings: an unmatched vertex contributes its $d_i$, and an edge $\{i,i+1\}$ contributes $-b_i^2$. Group (8) by a fixed matching $M$ on $J$. The removed vertex must be unmatched, and for every such choice the scalar weight is the same,

$$
\prod_{\{i,i+1\}\in M}(-b_i^2)
\prod_{j\in J\setminus V(M)}d_j.
$$

Each edge of $M$ occupies two consecutive positions in the ordered set $J$. Removing these pairs leaves an even number $q+1-2|M|$ of unmatched positions, whose signs $(-1)^{a-1}$ alternate. Their sum is zero. An empty unmatched set contributes no term. This proves (7), including vanishing weights or diagonal entries. Removing a vertex never introduces a new edge, because tridiagonality is imposed in the original order.

For positive definite $L$, $\ell\ne0$ and $C_q(L)\ne0$. Choose a linear functional $v$ with $v(\ell)=1$. Contracting (7) gives

$$
C_q(L)=\ell\wedge\iota_v C_q(L).
\tag{9}
$$

Thus $[\ell]\ne0$ in $H^1$: there is no incoming image in degree one because $q\ge3$. Also $H^0=0$ because $C_q(L)\ne0$, so $b(C_q(L))=1$. Every such matrix fails GCW when $N>q+2$, and at every even $N$ in that range it fails the exact fixed RC profile. The usual odd-dimensional zero-index caveat remains; no blanket RC claim for those odd dimensions is made.

Diagonal matrices are included. Equation (7) is an order-specific matching identity; no statement for a general dense matrix, or for arbitrary relabelings of a path under the literal convention (1), is inferred.

## Why the earlier mechanism does not transfer

For positive definite $L=A^{\mathsf T}A$ with invertible real $N\times N$ matrix $A$, Cauchy–Binet gives

$$
\det L_I=\sum_{|S|=q}\det(A_{S,I})^2.
\tag{10}
$$

Thus (1) is a sum of $\binom Nq$ squared-maximal-minor forms, rather than one such form with a fixed $q$-dimensional Gram space. The number of summands grows with $N$.

Equivalently, with rank-one symmetric features $X_i=a_i a_i^{\mathsf T}$ for the columns $a_i$ of $A$, Cauchy–Binet gives $e_q(\sum_i z_iX_i)=\sum_{|I|=q}\det L_I\prod_{i\in I}z_i$, where $e_q$ is the degree-$q$ elementary symmetric function of matrix eigenvalues. Polarizing $q!e_q$ supplies the symmetric coefficient functional. These $X_i$ are linearly independent: multiplying $\sum_i t_iX_i=0$ on the left by $A^{-1}$ and on the right by $A^{-\mathsf T}$ gives $\operatorname{diag}(t_i)=0$. Their feature-row span is therefore all of $V$, so the [symmetric-feature lemma](positive-coefficient-family.md) gives only the vacuous ideal $(V)$. The concrete examples (2) prove that no alternative uniformly bounded feature ideal can contain the entire family.

There is also a precise obstruction to directly importing the [fixed-auxiliary Gaussian factorization](gaussian-pfaffian-factor-reduction.md). In a doubled exterior algebra, with $x$ generators ordered before $y$ generators, put

$$
\Omega_L=\sum_{i,j}L_{ij}x_i y_j.
$$

The coefficient of $x_Iy_I$ in $\exp\Omega_L$ is $(-1)^{q(q-1)/2}\det L_I$ for $|I|=q$. Obtaining (1) therefore requires selecting equal $x$ and $y$ index sets and replacing a paired occupation by one physical exterior generator. This is a diagonal coefficient projection, not extraction of one fixed auxiliary occupation.

The distinction is algebraic: the even elements $x_i y_i$ commute, whereas their proposed images $e_i$ anticommute. An algebra homomorphism with these images would imply $e_i e_j=e_j e_i=-e_i e_j$ and therefore $e_i e_j=0$, a contradiction for $i\ne j$. The natural coefficient projection is consequently not an algebra homomorphism and does not intertwine Gaussian multiplication with $d_{C_q(L)}$. Neither Gaussian factorization nor ordinary commuting-polynomial positivity identifies the required incoming-aware exterior differential through this projection.

## Stop condition and scope

The analytic pass establishes an unbounded escape from fixed-dimensional feature or linear-ideal obstructions, an exact cohomological specialization with positive definite transfer, and an all-odd-$q$ tridiagonal exclusion. The contributor `/root/growing_principal_minor_family/odd_cycle_contributor` independently checked the determinant signs, actual tensor cohomology, finite-exception argument, and matching cancellation. This does not replace a complete fresh review of this handoff.

The full dense family is neither proved successful nor excluded. The remaining lower degrees

$$
\lfloor N/q\rfloor\le p<(N-q)/2
$$

have no vanishing argument here. Requiring the substituted exterior minors to be nonzero in those degrees merely restates the missing construction, and no further rank search is justified by the present analysis. No new RC dimension, generic full-space counterexample, uniform central-window theorem, or positive-definite Hodge theorem is claimed.

The [entry](../ENTRY.md), [input guide](../input/README.md), [fixed conjecture](../input/conjectures.baseline.tex), accepted result 4, the complete [positive coefficient source](positive-coefficient-family.md), and the [positivity package review](uniform-positivity-and-rank-review.md) were consulted. The Gaussian and fixed-basis companion arguments were checked for the distinctions above. Their earlier obstructions are not used as substitutes for a theorem about this growing family.
