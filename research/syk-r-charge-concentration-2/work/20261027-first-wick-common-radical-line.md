# The canonical line is the full first-block common radical

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual split-core construction with exactly the canonical common radical in the first Wick block and zero common radical in the second block. The remaining top Boolean intersection is computed below. This does not establish small corank for one actual free row.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Actual conclusion

Let $q=2m+1\ge5$, let $\dim B=2q$, and use the paired pencil and distinct evaluation points from the [divisibility-vanishing construction](20261027-distinct-core-divisibility-vanishing.md):

$$
\omega(s,t)=\sum_{j=1}^q(s+\lambda_jt)z_j,
\qquad z_j=x_jy_j,
\qquad \lambda_i\ne\lambda_j\ (i\ne j),
\qquad \omega_i=\omega(p_i),
\tag{1}
$$

where $p_1,\ldots,p_m$ are distinct projective points. Take them sufficiently close to $[1:0]$ that all split-core product Lefschetz inverses exist. Then

$$
\boxed{\qquad
\bigcap_{i=1}^m\omega_i\Lambda^{q-3}B
=\mathbb C(\omega_1\cdots\omega_m).
\qquad}
\tag{2}
$$

The product on the right is nonzero. Combining (2) with the [exact first-block common-radical theorem](20261027-first-wick-primitive-commutator.md) gives

$$
\boxed{\qquad
\bigcap_v\ker S_1(K,v)
=\mathbb C(\omega_1\cdots\omega_m).
\qquad}
\tag{3}
$$

For the same core, the preceding construction and the [second-block common-kernel theorem](20261027-second-wick-universal-row-kernel.md) already give

$$
\bigcap_v\ker S_2(K,v)=0.
\tag{4}
$$

Both common-radical conclusions persist on a nonempty open of unrestricted core tuples. Indeed, the intersections are kernels of polynomial difference maps between the individual multiplication images. Those multiplication maps are injective in the relevant source degrees. The product line supplies a lower bound of one for (2) on the product-nonzero open, and the construction supplies the opposite bound. Intersect this open with the previously established core and lower-degree divisibility opens.

## The top Boolean intersection

The prior divisibility note has already removed every nonzero-singleton sector from the left side of (2). It remains to prove the following exact statement.

Let

$$
R_n=\mathbb C[z_1,\ldots,z_n]/(z_1^2,\ldots,z_n^2),
\qquad n=2r+1,
\qquad r\ge1.
$$

Let $\ell_1,\ldots,\ell_n$ be nonzero homogeneous linear functions of $(s,t)$ with pairwise distinct projective zero points, and put

$$
L(p)=\sum_{j=1}^n\ell_j(p)z_j.
$$

For any $r$ distinct projective points $p_1,\ldots,p_r$,

$$
\boxed{\qquad
\bigcap_{i=1}^rL(p_i)(R_n)_{r-1}
=\mathbb C\prod_{i=1}^rL(p_i).
\qquad}
\tag{5}
$$

This computes the intersection for every allowed pencil and every distinct point tuple, rather than only for one numerical specialization.

## Matching section and its scalar coefficient

Use the coefficient pairing in which the squarefree monomials are orthonormal. For an ordered pair of distinct indices define

$$
u_{ab}(p)=\ell_b(p)z_a-\ell_a(p)z_b,
\qquad u_{ba}=-u_{ab}.
$$

A near-perfect matching $M$ consists of $r$ disjoint pairs among the $2r+1$ indices, with one index unused. Choose orientations of its pairs and put

$$
u_M(p)=\prod_{(a,b)\in M}u_{ab}(p).
\tag{6}
$$

The prior Boolean pencil lemma proves that the $u_M(p)$ span the left kernel of multiplication by $L(p)$ at every projective point. It also proves

$$
\bigcap_{p\in\mathbb P^1}L(p)(R_n)_{r-1}=0.
\tag{7}
$$

Both facts retain the points where one coefficient vanishes: the column rank remains constant and the matching sections still span.

Fix a nonzero homogeneous binary polynomial $F(p)$ of degree $r$ with simple zero set $\{p_1,\ldots,p_r\}$. If $f$ lies in the intersection on the left of (5), then every degree-$r$ polynomial $\langle u_M(p),f\rangle$ vanishes at these $r$ points. Thus it is a scalar multiple of $F$:

$$
\langle u_M(p),f\rangle=c_M(f)F(p).
\tag{8}
$$

The linear map $f\mapsto(c_M(f))_M$ is injective. If all its coordinates vanish, the matching spanning theorem puts $f$ in every pencil image, and (7) gives $f=0$.

It remains to show that the possible scalar collections in (8) have dimension at most one.

## Three-index relation

Write $\ell_j(s,t)=a_js+b_jt$ and define

$$
\Delta_{ab}=a_ab_b-b_aa_b.
$$

Every $\Delta_{ab}$ is nonzero for $a\ne b$. The elementary identities

$$
\begin{aligned}
\ell_cu_{ab}-\ell_bu_{ac}+\ell_au_{bc}&=0,\\
\ell_c\Delta_{ab}-\ell_b\Delta_{ac}+\ell_a\Delta_{bc}&=0
\end{aligned}
\tag{9}
$$

hold for any three distinct indices $a,b,c$.

Let $M_0$ be a matching of the remaining $2r-2$ indices. Multiply the first relation in (9) by $u_{M_0}$ and pair with $f$. Equation (8) and cancellation of the nonzero polynomial $F$ give

$$
\ell_c c_{M_0\cup\{ab\}}
-\ell_b c_{M_0\cup\{ac\}}
+\ell_a c_{M_0\cup\{bc\}}=0.
\tag{10}
$$

The three linear functions $\ell_a,\ell_b,\ell_c$ span a two-dimensional space and have a one-dimensional relation space. Comparing with the second relation in (9) proves

$$
\frac{c_{M_0\cup\{ab\}}}{\Delta_{ab}}
=\frac{c_{M_0\cup\{ac\}}}{\Delta_{ac}}
=\frac{c_{M_0\cup\{bc\}}}{\Delta_{bc}}.
\tag{11}
$$

Consequently the orientation-independent quantity

$$
\widetilde c_M
=\frac{c_M}{\prod_{(a,b)\in M}\Delta_{ab}}
\tag{12}
$$

is unchanged when one matching edge is replaced using the unmatched vertex.

## Connected matching move

The graph of near-perfect matchings on an odd complete vertex set is connected under the move just used. A short constructive proof also fixes the scope of the relation.

To transform one matching into a target matching, keep every target edge already obtained. Let $ab$ be a missing target edge, and let $c$ be the current unmatched vertex. None of $a,b,c$ belongs to a fixed target edge.

If one of $a,b$ is unmatched, a single move creates $ab$. Otherwise the current edges containing them are $ax$ and $by$, with all four indices distinct. Use the three moves

$$
\begin{array}{c|c}
\text{changed edge}&\text{new unmatched vertex}\\\hline
ax\longmapsto ac&x\\
ac\longmapsto xc&a\\
by\longmapsto ab&y.
\end{array}
\tag{13}
$$

Each move replaces one edge using precisely the currently unmatched vertex, and none touches a fixed target edge. The number of target edges obtained increases. Iteration proves connectedness.

It follows from (11)--(13) that all $\widetilde c_M$ have one common value. The allowed scalar collections in (8) therefore have dimension at most one. Since the map in (8) is injective, the intersection in (5) has dimension at most one.

## Nonzero actual product

The product $\prod_iL(p_i)$ belongs to every image in (5). To show that it is nonzero, it suffices to prove that binary polynomial evaluation

$$
\operatorname{Sym}^r\langle L(1,0),L(0,1)\rangle
\longrightarrow(R_n)_r
\tag{14}
$$

has no relation coming from the square-zero algebra.

Choose $r$ disjoint pairs of body indices. Within each pair, the two coefficient vectors $(a_j,b_j)$ span $\mathbb C^2$, since their determinant is nonzero. For a homogeneous binary polynomial $G$ of degree $r$, the coefficient in $G(L(1,0),L(0,1))$ of a monomial selecting one index from each pair is $r!$ times the symmetric polarization of $G$ evaluated on the corresponding coefficient vectors. If the evaluated Boolean form is zero, all such polarization values vanish. Multilinearity and the spanning property in each pair force the polarization to vanish identically, so $G=0$.

The product of the $r$ nonzero binary linear factors associated with $p_i$ is a nonzero polynomial. Its Boolean evaluation is therefore nonzero by (14). The upper bound of one is attained, proving (5).

Applying (5) with $r=m$ and $n=q$ proves (2), because every other exterior sector was already eliminated in the preceding divisibility note.

## Remaining individual-rank problem

Equations (3)--(4) remove all fixed radical directions beyond the canonical first-block line. They do not identify the radical of any single actual Schur form. The free row occurs through its original quadratic expressions, and kernels can move as that row varies.

A small-corank critical construction still requires an individual actual free row with the required first- and second-block ranks. The present theorem supplies the exact common-radical input for that problem and closes the previously outstanding top Boolean intersection. It supplies no new full critical witness or RC case.
