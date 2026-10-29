# Scalar toric polarization and the matrix-factor boundary

Date: 2026-10-28. Status: frozen. The actual scalar reduction, real chamber criterion, explicit polarized family, and matrix-factor endpoint obstruction below are proved. The body derived-tensor problem is not solved by these statements. Independent review is pending. No finite parameter enumeration or numerical rank computation is used.

The unit [entry](../ENTRY.md) was reread in full. The actual cycle and matrix inverse systems are accepted from [spin-cycle-net.md](spin-cycle-net.md) and [pfaffian-net-inverse-system.md](pfaffian-net-inverse-system.md). The full Boolean specialization obstruction in [pfaffian-boolean-obstruction.md](pfaffian-boolean-obstruction.md) is retained as input, without rechecking it. The explicit real star-polygon family below was supplied by the collision-family branch.

## The literal face-ring reduction

Let $q=2h+1$, $h\ge2$, and put $d=q-3=2h-2$. Use independent edge variables $z_j$, indexed cyclically modulo q, and set

$$
\widetilde P_i=\prod_{k=0}^{h-1}z_{i+1+2k},\qquad
T=\mathbb C[z_0,\ldots,z_{q-1}]/(\widetilde P_i).
\tag{1}
$$

[Böhm–Papadakis, §6.2](https://arxiv.org/html/0912.2152#S6.SS2) displays this cycle Pfaffian matrix for $d+3$ variables and identifies its Pfaffian ideal with the cyclic-polytope Stanley–Reisner ideal. Their additional auxiliary variable is unused here. Thus T is the Cohen–Macaulay Gorenstein face ring of $\Delta(d,q)$, of Krull dimension d.

Let $L\in\mathbb C^{q\times3}$ have rows $L_j$ and set

$$
\ell_j(x)=L_jx,\qquad S=\mathbb C[x_1,x_2,x_3],
\qquad A_\ell=S/(P_i),\qquad P_i=\widetilde P_i(\ell).
$$

Assume, as in the actual cycle family, that every three rows of L are independent. The substitution $z_j\mapsto\ell_j$ is onto S. Its linear kernel is $\ker L^{\mathsf T}$, of dimension d. If $\theta_1,\ldots,\theta_d$ is any basis of that kernel, then literally

$$
\boxed{A_\ell\cong T/(\theta_1,\ldots,\theta_d).}
\tag{2}
$$

The accepted matching argument makes $A_\ell$ finite dimensional. Hence the displayed linear forms are a system of parameters on the d-dimensional Cohen–Macaulay ring T and are a regular sequence. In particular the regular Artinian-reduction claim holds for every allowed complex L. It requires no real positivity, fan realization, or generic matrix replacement.

This regularity statement is about the polynomial coefficient ring. It is not flatness of subsequent substitution by exterior two-forms.

## When the given real reduction is polytopal

Suppose now that L is real. Choose a real $d\times q$ matrix V whose row space is $\ker L^{\mathsf T}$, so $VL=0$, and write $v_j$ for its columns. The quotient of degree-one face variables by the parameter relations identifies the class of $z_j$ with $L_j\in\mathbb R^3$.

The complements of the facets of $\Delta(d,q)$ are the triples

$$
\mathcal T=
\{(i,j,k):i<j<k,\ j-i,\ k-j,\ q+i-k\text{ are all odd}\}.
\tag{3}
$$

Equivalently, every run of retained cyclic vertices between the three missing vertices has even length and can be paired into adjacent pairs. This is the even-dimensional cyclic facet criterion for this codimension-three case.

Define two concrete open conditions:

$$
\mathcal H(L)=\{y\in\mathbb R^3:L_jy>0\text{ for all }j\}\ne\varnothing,
$$

$$
\boxed{\mathcal K(L)=
\bigcap_{T\in\mathcal T}
\operatorname{pos}^{\circ}\{L_j:j\in T\}\ne\varnothing.}
\tag{4}
$$

Here $\operatorname{pos}^{\circ}$ means combinations with all three coefficients strictly positive. The determinants are nonzero by hypothesis.

**Proposition.** Conditions (4), including $\mathcal H(L)\ne\varnothing$, are equivalent to the columns of V being outward facet normals of a bounded simple polytope whose facet-intersection complex is $\Delta(d,q)$. Its ample support-number classes are exactly $\mathcal K(L)$.

**Proof.** The positive-functional condition is equivalent to positive spanning of the columns of V. Indeed $\ker V=\operatorname{im}L$, so it says that $\ker V$ contains a vector with every coordinate positive. Such a relation, together with full row rank of V, forces every linear functional nonnegative on all columns to be zero. Conversely, positive spanning expresses each $-v_j$ as a nonnegative combination of columns; summing these relations produces a strictly positive vector in $\ker V$.

Take $\omega\in\mathcal K(L)$, choose $a\in\mathbb R^q$ with $L^{\mathsf T}a=\omega$, and form

$$
\Pi(a)=\{p\in(\mathbb R^d)^*:V^{\mathsf T}p\le a\}.
\tag{5}
$$

For a facet F of $\Delta(d,q)$, the matrix $V_F$ is invertible: its complementary minor is, up to a fixed nonzero factor and sign, the corresponding three-row minor of L. Let $p_F$ solve $V_F^{\mathsf T}p_F=a_F$. The slack vector $a-V^{\mathsf T}p_F$ vanishes on F, and its complementary three coordinates satisfy

$$
L_{F^c}^{\mathsf T}(a-V^{\mathsf T}p_F)_{F^c}=\omega.
\tag{6}
$$

By (4) these three slacks are strictly positive. Thus every F gives a distinct feasible simple vertex with exactly those d active facets. There is a strict interior point near each such vertex, and positive spanning makes $\Pi(a)$ bounded.

Every ridge of the simplicial sphere belongs to exactly two facets. The two corresponding candidate vertices lie at the endpoints of the polytope edge cut out by that ridge. Hence every edge from a candidate vertex leads to another candidate vertex. The vertex graph of a bounded polytope is connected, so all its vertices are the candidates. This proves the required facet-intersection complex. Varying a without changing that complex is precisely the strict-slack condition (6), modulo translations $a\mapsto a+V^{\mathsf T}p$. Its quotient is $\mathcal K(L)$.

Conversely, the normals of such a bounded polytope positively span, giving $\mathcal H(L)\ne\varnothing$. Its strictly positive complementary slacks give (6) for every F, so its support-number class lies in $\mathcal K(L)$. $\square$

This criterion concerns the given labeled real reduction. A complex reduction has no specified real ample cone. A change of coordinates in $\mathbb R^3$ preserves the criterion, while negative individual edge rescalings change the ray orientation and must be tracked explicitly.

## The actual scalar polarization

For the polytope in (5), its face-ring quotient by the linear normal relations is exactly (2). Its volume polynomial on support classes therefore supplies the scalar inverse form, up to the single choice of Frobenius normalization. The real polytope algebra has Hard Lefschetz and Hodge–Riemann relations for every class in the cone (4), by [Timorin, §2.6 and §5](https://www.mathnet.ru/php/getFT.phtml?jrnid=rm&paperid=134&what=fullteng).

When the rays are rational, positive ray rescaling gives the usual rational fan presentation. The same quotient is the even cohomology of the associated projective simplicial toric variety, with algebra degree one corresponding to cohomological degree two; see [Stanley, Theorems 4.20–4.21](https://math.mit.edu/~rstan/pubs/pubfiles/84.pdf). Smoothness is not asserted. For irrational rays, the real simple-polytope algebra and its Hodge–Riemann theorem remain available without claiming an algebraic toric variety.

Thus a scalar polarization is actual once (4) is established. It does not make every summand of a localization or residue formula a positive term. Nor does it say that every arbitrary real parameter sequence is the parameter sequence of this fan.

## An explicit nonempty polarized family

For every $q=2h+1$, choose $c>|\varepsilon|>0$ and let

$$
\vartheta_j=\frac{2\pi h j}{q},\qquad
\boxed{L_j=(1,c+\varepsilon\cos\vartheta_j,
c+\varepsilon\sin\vartheta_j).}
\tag{7}
$$

All q circle points are distinct because $\gcd(h,q)=1$. Any three are noncollinear, so every three rows are independent. Also $L_j(1,0,0)^{\mathsf T}=1>0$.

For a triple in (3), let its positive cyclic index gaps be $g_1,g_2,g_3$. They are odd and sum to q. Multiplication of indices by h gives the three positive angular gaps

$$
\pi\frac{q-g_1}{q},\qquad
\pi\frac{q-g_2}{q},\qquad
\pi\frac{q-g_3}{q}.
\tag{8}
$$

Each lies strictly between zero and $\pi$, and their sum is $2\pi$. The circle center lies strictly inside the triangle, since these three points are not contained in a closed semicircle. Consequently

$$
\boxed{(1,c,c)\in\mathcal K(L),\qquad
(1,0,0)^{\mathsf T}\in\mathcal H(L).}
\tag{9}
$$

This supplies a genuine polarized scalar cycle family for every h. Both conditions and all row determinants are strict finite conditions, so rational perturbations preserve them. Such perturbations provide rational projective toric realizations of the same scalar construction. No body-rank conclusion is included in this argument.

For comparison, the ordered positive Vandermonde rows $L_j=(1,t_j,t_j^2)$ with $t_0<\cdots<t_{q-1}$ do not satisfy this labeled polarization criterion. The two allowed triples $(0,1,2)$ and $(2,3,4)$ have cone interiors whose slices at first coordinate one have second-coordinate intervals $(t_0,t_2)$ and $(t_2,t_4)$. Their intersection is empty. The reduction is still regular by (2). This does not rule out an unrelated real presentation or a different reorientation of the same abstract scalar algebra.

## What the Frobenius paper supplies

[Adiprasito–Katz–Oba–Papadakis–Petrotou, §4.1 and Theorem 5.4](https://arxiv.org/html/2605.02479#S5.SS3) works in characteristic two with the full alternating matrix of independent entries. Its parameter coefficients are algebraically independent over the base field, and its conducting-core theorem gives anisotropy for that generic Artinian reduction. [Theorem 6.1](https://arxiv.org/html/2605.02479#S6) gives a generic-parameter Lefschetz statement for simplicial spheres. These results do not assert positivity for every fixed real reduction, a prescribed sparse cycle specialization, a matrix-factor module, or an exterior body tensor.

A nonzero generic scalar determinant can be transferred from characteristic two to characteristic zero only through a specified integral polynomial model and specialization argument. That does not transfer the characteristic-two Frobenius identity itself to the characteristic-zero exterior algebra. In particular the scalar real chamber above is established directly, without using such a transfer.

## A uniform obstruction for the actual matrix factor

Retain the exact matrix modules from the accepted net inverse-system theorem. Set

$$
V_i=\Lambda^iU,\qquad
t_i=d-i,\qquad
(M_i)_0=V_i,\qquad
\dim(M_i)_{t_i}=\dim V_i.
$$

Their perfect pairing is the actual one

$$
\mathcal B_i(F,G)=
\ell_A\bigl(F^{\mathsf T}\mathscr R_i(\Omega)G\bigr),
\qquad
\mathscr R_i^{\mathsf T}=(-1)^i\mathscr R_i.
\tag{10}
$$

Here $\ell_A:A_d\to\mathbb C$ is the scalar Frobenius functional. The module is the actual image of $\mathscr R_i$ on $A\otimes V_i$; its presentation relations and entire level socle are retained.

For any scalar class $\omega\in A_1$, the endpoint multiplication

$$
\omega^{t_i}:(M_i)_0\longrightarrow(M_i)_{t_i}
$$

is, under the perfect duality (10), represented by

$$
\boxed{K_i(\omega)=
\ell_A\bigl(\mathscr R_i(\Omega)\omega^{t_i}\bigr),
\qquad K_i(\omega)^{\mathsf T}=(-1)^iK_i(\omega).}
\tag{11}
$$

**Theorem.** If i is odd and $\binom qi$ is odd, the endpoint map in (11) is singular for every $\omega\in A_1$. In particular, for every allowed cycle net,

$$
\boxed{\omega^{2h-3}:(M_1)_0\to(M_1)_{2h-3}
\text{ is never an isomorphism, for any scalar }\omega.}
\tag{12}
$$

**Proof.** The matrix in (11) is alternating of odd size under the stated parity condition, so its determinant is zero in characteristic zero. The constants in $V_i$ inject into $M_i$, and (10) identifies the full top component with their dual, so this determinant is the actual endpoint multiplication determinant. For $i=1$, its size is $q=2h+1$ and $\mathscr R_1=\Omega$. $\square$

Thus even an actual ample scalar class from (9) cannot make $M_1$ a Hard-Lefschetz module with that scalar multiplication. This is an obstruction in the specified cofactor module, not an abstract Frobenius-module example. It blocks placing all of the actual factors into the same scalar polarized Lefschetz construction. It does not say that a particular body tensor or critical incoming quotient must inherit this endpoint kernel.

For even i, symmetry of (11) supplies no positive signature or Lefschetz theorem by itself. The matrix image would need its own compatible geometric or polarized-module construction, retaining its trace components. None is provided merely by the scalar toric identification.

## The body boundary and the accepted exclusion

Substitution $S\to\Lambda Z$, $x_a\mapsto B_a\in\Lambda^2Z$, is not flat: a nonzero top exterior form is annihilated by every $x_a$, whereas S is a domain. Therefore the regular parameter restriction in (2) cannot remove the higher homology of

$$
M_i\otimes_S^{\mathbf L}\Lambda Z.
\tag{13}
$$

The actual channel pairing in the cycle note combines $\mathscr R_i(\Omega)$ with the specified body matrix and then quotients by the full incoming map. Scalar positivity does not identify that quotient with a primitive cohomology space, nor does it imply vanishing of its second Tor. The failure (12) makes a blanket matrix-factor Lefschetz replacement impossible even before that body step.

The separate [scalar derived model](kahler-scalar-derived-model.md) places the scalar factor on a product with a common-Kähler body and retains the actual Koszul incoming images. Its degree-phase conjugation changes the scalar difference operators into Kähler sums; it supplies no Tor-vanishing theorem. Noncommuting common-Kähler body forms are not automatically Boolean forms. The accepted [Boolean obstruction](pfaffian-boolean-obstruction.md) excludes, for odd $q\ge13$, every proposed full RC witness whose matrix entries use one common span of disjoint Darboux products, with all Pfaffian normal terms and arbitrary eta retained. It does not exclude the unrestricted exterior or common-Kähler family.

The resulting boundary is precise: the scalar cycle has regular Artinian reductions and a nonempty explicit real polarized subfamily; the actual first matrix factor already fails scalar Hard Lefschetz uniformly; and the body tensor and its incoming quotient require a separate argument. No full compound injection, Tor vanishing, or RC conclusion is claimed.
