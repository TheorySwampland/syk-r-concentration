# The full Kähler body as a parabolic module

Date: 2026-10-28. Status: the exact particle-hole conjugation, physical grading, and real-form density statement below are proved. No rank or Tor-vanishing assertion is made.

This continues [kahler-cycle-extremal-sector.md](kahler-cycle-extremal-sector.md). The fixed common complex structure is retained, including every interior bidegree and every incoming differential. No further literature search, finite parameter enumeration, or numerical rank calculation is used.

## Body and charge

Let

$$
Z_{\mathbb C}=V\oplus Y,\qquad\dim V=\dim Y=L,
$$

with bases $x_1,\ldots,x_L$ and $y_1,\ldots,y_L$. In the Kähler application $Y=\overline V$ and $L=2h+2$. Absorb the conventional common nonzero factor $i$ in the coefficient identification and write the actual three forms as

$$
B_j=\sum_{a,b=1}^L b_{j,ab}\,x_a\wedge y_b,
\qquad1\le j\le3.
\tag{1}
$$

Let $S=\mathbb C[\xi_1,\xi_2,\xi_3]$ act by $\xi_j\cdot u=B_j\wedge u$, with each $\xi_j$ of physical degree two. Every such action preserves the charge

$$
\delta=p-q
\quad\text{on }\Lambda^pV\otimes\Lambda^qY.
$$

Consequently the full actual body has the charge decomposition

$$
\Lambda Z_{\mathbb C}=
\bigoplus_{\delta=-L}^{L}\mathcal B_\delta,
\qquad
\mathcal B_\delta=
\bigoplus_{p-q=\delta}\Lambda^pV\otimes\Lambda^qY.
\tag{2}
$$

This includes all Hodge bidegrees, not only the holomorphic and antiholomorphic ends.

## An explicit particle-hole convention

Choose the dual volume
$\omega_Y^*=y_1^*\wedge\cdots\wedge y_L^*$. For $v\in\Lambda^qY$, use the contraction convention
$\iota_{y_{i_1}\wedge\cdots\wedge y_{i_q}}
=\iota_{y_{i_q}}\cdots\iota_{y_{i_1}}$ and set

$$
\star_qv=(-1)^{q(q-1)/2}\iota_v\omega_Y^*
\in\Lambda^{L-q}Y^*.
\tag{3}
$$

With this fixed choice,

$$
\star_{q+1}(y_b\wedge v)=\iota_{y_b}(\star_qv).
\tag{4}
$$

Define the particle-hole isomorphism, keeping V before the other exterior factor, by

$$
\mathsf P(u\wedge v)=u\wedge\star_qv,
\qquad u\in\Lambda^pV,\ v\in\Lambda^qY.
\tag{5}
$$

Without the chosen volume, the natural identification includes the fixed line $\det Y$; choosing the volume trivializes that line. The signs in (3) fix one conjugation convention for all bidegrees.

## The actual nilradical action

On $\Lambda(V\oplus Y^*)$, let $\iota_b$ contract the $Y^*$ generator $y_b^*$, so that $\iota_b(y_c^*)=\delta_{bc}$ and $\iota_b(x_a)=0$. The exact conjugated action is

$$
\boxed{
\mathsf P\,(B_j\wedge-)\,\mathsf P^{-1}
=\mathsf D_j:=\sum_{a,b=1}^L b_{j,ab}\,x_a\wedge\iota_b.}
\tag{6}
$$

Indeed, moving $y_b$ past a p-form in V contributes $(-1)^p$ on the left. Contracting a $Y^*$ generator past that same V factor contributes the identical sign on the right, and (4) supplies the remaining equality.

Each $\mathsf D_j$ is the exterior derivation induced by the literal block matrix

$$
N_j=\begin{pmatrix}0&b_j\\0&0\end{pmatrix}
\in\mathfrak{gl}(V\oplus Y^*),
\qquad b_j=(b_{j,ab}):Y^*\to V.
\tag{7}
$$

The space $\operatorname{Hom}(Y^*,V)$ is the abelian nilradical of the corresponding maximal parabolic. Its action on an exterior power is its usual induced action. Although the individual matrices $b_j$ need not commute under a chosen square-matrix identification, the block matrices (7) have pairwise zero products and hence commute. This matches the commuting even wedge actions in (1).

Therefore, as actual S-modules,

$$
\boxed{
\mathcal B_\delta\simeq
\Lambda^{L+\delta}(V\oplus Y^*)
\quad(-L\le\delta\le L),}
\tag{8}
$$

where S acts by the specified three matrices (7). The fixed determinant line is restored if the original Levi action, rather than just the S-module, is tracked.

This is a restriction of the standard $\mathfrak{gl}_{2L}$ parabolic representation to the actual three-plane
$\operatorname{span}\{b_1,b_2,b_3\}\subset\operatorname{Mat}_L(\mathbb C)$. It is not a substitution of the full nilradical for that three-plane, and it is not a quaternionic $\mathfrak{sp}_4$ model for a general triple.

## Physical grading is retained

Put $r=L+\delta$. In (8), a component containing p V generators has $r-p$ generators from $Y^*$. It came from
$q=L-(r-p)$ generators of Y. Its original physical degree is therefore

$$
\boxed{d=p+q=L+2p-r=2p-\delta.}
\tag{9}
$$

The allowed range is

$$
\max(0,\delta)\le p\le\min(L,L+\delta).
$$

Thus the physical degrees of $\mathcal B_\delta$ run from $|\delta|$ to $2L-|\delta|$ in steps of two. Every action in (6) raises p by one and lowers the number of $Y^*$ factors by one. It preserves r and raises the physical degree in (9) by two, exactly as required by the original two-form action. Ordinary exterior degree r in the particle-hole model is not used as the original physical degree.

For any actual S-free complex $F_\bullet$, tensoring (8) gives a degree-preserving isomorphism of complexes

$$
\boxed{
F_\bullet\otimes_S\Lambda Z_{\mathbb C}
\simeq
\bigoplus_{\delta=-L}^{L}
F_\bullet\otimes_S\Lambda^{L+\delta}(V\oplus Y^*),}
\tag{10}
$$

using (9) on the right. Hence every kernel, incoming image, and resulting Tor quotient is preserved. Polynomial maps made from the same $B_j$, including the distinct ordinary compound, corrected middle map, and cofactor map, conjugate separately through (6). Equation (10) does not identify those maps with one another or assign ranks to them.

## Positivity and complex Zariski density

The real vector space $\operatorname{Herm}_L$ of Hermitian matrices is a real form of $\operatorname{Mat}_L(\mathbb C)$: its complexification is the whole complex matrix space. The positive-definite matrices form a nonempty Euclidean-open subset of that real form.

**Lemma.** The set of positive Hermitian triples is complex Zariski dense in $\operatorname{Mat}_L(\mathbb C)^3$.

Choose a real basis of $\operatorname{Herm}_L$. A complex polynomial vanishing on all positive triples vanishes on a nonempty Euclidean-open subset of $\mathbb R^{3L^2}$ in these coordinates. Its real and imaginary polynomial parts are therefore identically zero. Since this real basis complexifies to a basis of all complex matrix triples, the original complex polynomial is zero. This proves the lemma.

The same conclusion holds after imposing the open conditions of three-dimensional coefficient span and genuine noncommutation, provided they are imposed within this nonempty positive family. Their nonemptiness is supplied by the uniform triple in [kahler-cycle-extremal-sector.md](kahler-cycle-extremal-sector.md). Positivity is Euclidean open inside the Hermitian real form; it is not being called a complex Zariski-open condition, or an open subset of all complex matrices in their real topology.

A positive triple can be normalized by Hermitian congruence so that the first matrix is the identity and the second is positive diagonal; the third remains positive Hermitian. This is a basis normalization. The literal slice with a fixed identity and a prescribed diagonal matrix is not claimed to be Zariski dense in the unnormalized triple space.

All minors of the actual body maps are polynomials in the complex matrix entries. The lemma consequently shows that positivity alone cannot force an additional polynomial rank-drop identity that fails for general complex triples. It does not establish a nonzero minor for any particular map or simultaneous complex, and it gives no Tor-vanishing or RC conclusion. Such a conclusion still requires the actual three-plane maps and their incoming quotients in (10).
