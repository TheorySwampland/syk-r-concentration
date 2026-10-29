# The scalar derived tensor in a Kähler product

Date: 2026-10-28. Status: frozen. The geometric scalar-module identification and the exact Koszul comparison below are proved under the stated toric polarization hypothesis. They do not give a vanishing theorem for the critical Tor group, and do not identify the actual higher cofactor image modules with polarized cohomology modules.

The unit [entry](../ENTRY.md) was reread in full. The genuine cycle scalar algebra and its real toric chamber are retained from [cycle-toric-polarization.md](cycle-toric-polarization.md). The simultaneously diagonal family is already excluded as a general RC witness by [the Boolean obstruction](pfaffian-boolean-obstruction.md); that completed exclusion is not rederived here.

## Actual common coefficient ring

Put $q=2h+1$, $h\ge2$, and $L=2h+2$. Let

$$
S=\mathbb C[x_1,x_2,x_3],\qquad
A_\ell=S/(P_0,\ldots,P_{q-1}),
$$

where $P_i$ are the matching-product Pfaffians of the actual ternary cycle net $\Omega(x)$. Give each $x_j$ physical degree two.

Assume the actual real linear reduction belongs to the toric chamber specified in the companion note. After a rational perturbation within that chamber if needed, it is the cohomology algebra of a projective simplicial toric space X, over characteristic zero, with complex dimension

$$
\dim_{\mathbb C}X=2h-2.
\tag{1}
$$

The classes of $x_1,x_2,x_3$ form a basis of $H^2(X)$. Choose this real basis inside the ample cone, and denote its elements by $\alpha_j$. This is a simultaneous coordinate choice for the scalar net and the body action, not a replacement of the prescribed matching-product ideal by a different generic algebra.

Let T be a complex torus of dimension L and put

$$
Z=H^1(T,\mathbb C),\qquad \dim_{\mathbb C}Z=2L=4h+4.
$$

Then $H^*(T,\mathbb C)=\Lambda Z$. Choose three real positive Hermitian $(1,1)$ forms $\beta_1,\beta_2,\beta_3$ and use the actual S-action $x_j\mapsto\beta_j\wedge-$. The forms need not commute as Hermitian matrices; their even exterior multiplication operators commute, as required for an S-module.

These choices can retain positive actual edge forms as well. In the companion toric chamber, take a coefficient point y with $\ell_j(y)>0$ for every edge j. Choose the ample basis $\alpha_a$ near one ample class. The Gale-cone criterion makes each $\alpha_a$ a positive combination of the edge divisor classes, so $\alpha_a(y)>0$. Taking $\beta_a$ sufficiently close to $\alpha_a(y)\kappa$ for one fixed Kähler form $\kappa$ makes both $\beta_a$ and every actual $\ell_j(\beta)$ positive. Small generic Hermitian perturbations give genuine noncommutation while preserving these open inequalities. Thus no independent change of the scalar and body coefficient identifications is needed.

Thus both factors have been placed in a single actual algebra

$$
H^*(X\times T,\mathbb C)
=A_\ell\otimes_{\mathbb C}\Lambda Z.
\tag{2}
$$

Every exterior Hodge type of the body is present in (2). A decomposition into primitive channels or Boolean occupation sectors is not used to discard any part of it.

## The exact derived tensor map

For any two S-modules A and M, the diagonal resolution of S as an $S\otimes S$-module gives

$$
\operatorname{Tor}_i^S(A,M)
\cong
H_i\left(
A\otimes M\otimes\Lambda^\bullet\mathbb C^3,
\sum_{j=1}^3(x_j\otimes1-1\otimes x_j)\iota_j
\right).
\tag{3}
$$

One way to verify the derived claim is to insert a free resolution of A. For each free summand, translating its three free polynomial variables by the commuting M-actions makes the difference Koszul complex exact in positive degrees. Computing the resulting double complex in the other order gives (3). No flatness of either finite-dimensional factor is assumed.

Apply (3) to (2). Its differential is the actual difference of the scalar and body multipliers. Define the graded complex-algebra automorphism

$$
J_T(v)=i^k v\qquad(v\in H^k(T,\mathbb C)).
\tag{4}
$$

It sends every body two-form to its negative. Conjugating (3) by $1\otimes J_T$ therefore gives the exact isomorphic complex

$$
\boxed{
\operatorname{Tor}_i^S(A_\ell,\Lambda Z)
\cong
H_i\left(
H^*(X\times T)\otimes\Lambda^\bullet\mathbb C^3,
\sum_{j=1}^3(\alpha_j+\beta_j)\wedge\iota_j
\right).}
\tag{5}
$$

The map (4) is complex linear and preserves physical grading. It need not preserve the original real structure; the operators on the right of (5) are nonetheless the stated real Kähler classes in the original product geometry. Each $\alpha_j+\beta_j$ is Kähler. Thus (5) is a genuine common polarized setting for the **scalar** derived tensor, with the entire incoming Koszul image retained.

The product in (2) has complex dimension $4h$. Koszul generators in (5) have physical degree two. Therefore the previously singled-out scalar second Tor at physical degree $4h+4$ is a specified near-middle homogeneous component of this three-operator complex, not simply the kernel of one Lefschetz power.

## The limit of scalar Hodge information

Hard Lefschetz for a Kähler class controls powers of that class between complementary cohomology degrees. The homology in (5) is instead a quotient of simultaneous cycles by simultaneous boundaries for three operators. The geometric identification preserves this quotient; it does not replace it by an individual multiplication map. No vanishing of that homology in physical degree $4h+4$ is proved here.

More decisively, the actual compound problem involves the image modules

$$
M_i=\operatorname{im}\mathscr R_i(\Omega)
$$

with their correlated cofactor inverse-system pairings, not only $A_\ell$. The companion toric note proves a uniform obstruction for $M_1$: its endpoint spaces have odd dimension q, and the scalar Lefschetz endpoint matrix for every $\omega\in S_1$ is the actual odd skew matrix

$$
\left(\operatorname{vol}_{A_\ell}
(\Omega_{rs}\omega^{2h-3})\right)_{r,s}.
\tag{6}
$$

It is always singular. Consequently $M_1$ cannot itself be a polarized Lefschetz module for the same scalar action and endpoint pairing. In particular, tensoring the scalar model (5) with an unspecified auxiliary space is not an identification of $\operatorname{Tor}^S(M_1,\Lambda Z)$.

The ordinary second compound, the corrected middle map, and the second cofactor also remain distinct:

$$
T=\Lambda^2\Omega(B),\qquad
K=T-\Omega c/h,\qquad
\mathscr R_2=T-\Omega c/(h-1).
\tag{7}
$$

No scalar polarization argument here removes either trace correction or their actual matrix-image quotients.

## The noncommuting body still includes the old spin plane

There is an exact overlap worth retaining. Write the symplectic space E as $K\oplus K^*$, with $\dim K=h+1$, and use the body $Z=E\otimes\mathbb C^2$. Choose the holomorphic and antiholomorphic subspaces as $K\otimes\mathbb C^2$ and $K^*\otimes\mathbb C^2$, respectively. After the standard factor of i in the real $(1,1)$ convention, the three spin forms correspond to the symmetric $2\times2$ Hermitian matrix basis.

For example, matrices

$$
I_{h+1}\otimes I_2,\qquad
I_{h+1}\otimes\operatorname{diag}(1,2),\qquad
I_{h+1}\otimes
\begin{pmatrix}1&\varepsilon\\\varepsilon&1\end{pmatrix},
\qquad0<|\varepsilon|<1,
\tag{8}
$$

are positive, linearly independent, and genuinely noncommuting. They span that same three-dimensional spin plane after a parameter basis change. Thus the existence of a common complex structure and a positive basis does not, by itself, remove the previously retained spin-body matrix-image or Tor difficulty. Allowing additional off-block coefficients enlarges the body family, but their ranks require actual arguments.

The separate [extremal-sector construction](kahler-cycle-extremal-sector.md) proves that the old Boolean annihilator mechanism does not persist in the two pure holomorphic sectors for the noncommuting family. Its determinant is a nonzero polynomial on the full real edge-coefficient and Hermitian-body parameter space. The scalar toric chamber, the ample-basis condition, and the strict body/edge positivity conditions above define a nonempty Euclidean open subset of that same full parameter space. A nonzero polynomial cannot vanish on that open set. Thus those scalar polarizations and the extremal-sector rank witness can be realized simultaneously. This argument does not transfer a determinant to a separately constrained chord or spin subfamily.

Interior sectors remain unresolved. The completed results here are the exact scalar comparison (5), its simultaneous parameter realization, and the stated higher-factor limitation, not a new RC witness or a claim that every noncommuting common-Kähler body fails.
