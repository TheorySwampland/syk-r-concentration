# Research result

Updated 2026-11-01. **The exact generic all-$q$, all-$N$ RC proposition remains unresolved.** Every nonzero generic raw second-compound source has coefficient rank at least four, for every odd $q\ge9$. A further theorem now proves generic injection on the entire first positive-depth label-two body channel $M_{1,2}$, with all source ranks and symplectic multiplicities retained. A general exterior-shadow theorem strengthens the eta threshold, and the first-failure analysis gives new exact primary-secondary and pencil constraints. The derivations await independent review; no new complete RC parameter range is claimed.

The [entry](../ENTRY.md), [specified proposition](../input/39-syk-r-charge-concentration.md), and [input authority](../input/README.md) retain their original scope. The preceding unit and pinned cache result are used as starting points, without a new review campaign. The [continuation record](../work/continuation.md) tracks the active direction.

## Complete rank-three exclusion

Put $q=2h+1$, $r=h+1$, $\dim U=q$, and $Z=E_{2r}\otimes H_2$. For an actual ternary alternating net $\Omega$, retain

$$
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z.
$$

Let $t(a)$ be the coefficient-flattening rank of a source tensor. The [full deformation closure](../work/rank-three-deformation-closure.md) proves that, for every odd $q\ge9$, one nonempty actual-net open satisfies

$$
\boxed{0\ne a\in\ker K_\Omega\quad\Longrightarrow\quad t(a)\ge4.}
$$

The assertion is simultaneous over every source in the complete exterior body, including all channel multiplicities. Genericity concerns the three original alternating matrices, not independently chosen compound entries. This closes every inherited rank-two interface and the entire rank-three source locus.

The [scalar theorem](../work/scalar-three-chain.md) removes the full scalar projection at coefficient rank at most three. The [higher-label theorem](../work/spin-top-body.md) does the same for every even label at least four, without a shadow bound. These use complete raising-type classifications, full body relations, and proper projective incidence. The [exact auxiliary response calculation](../work/spin-chain-response.md) reduces a positive-label highest three-chain to two endpoints; the [adjoint-body theorem](../work/spin-adjoint-body.md) removes the bottom endpoint by a quantitative Lefschetz isomorphism on the entire critical exterior body.

The remaining positive-depth label-two block has only one possible fixed-spin resonance,

$$
n=4s+8,\qquad T=n+s-2=5s+6,\qquad s\ge1.
$$

The [top-chain classification](../work/spin-top-label-two-resonance.md), including [the triangle boundary](../work/label-two-triangle.md), isolates its unique highest rank-three line. On the actual axial line

$$
\Omega_\epsilon=xF-(1+\epsilon)yH-zE,
$$

the [full-cokernel pairing](../work/top-resonance-pairing.md) identifies the compressed normal on the entire resonance representation with a nonzero multiple of $3J_z^2-T(T+1)I$. The Pell equation for a zero eigenvalue is incompatible with $T\equiv1\pmod5$, so this compression is invertible. The complete [drop-three block](../work/top-block-three.md) and [drop-four block](../work/top-block-four.md) have nonzero symbolic determinants at every structural depth. Together with the upper kernel gaps, these exclude all normal cross terms from other kernel representations.

The [kernel-gap deformation criterion](../work/highest-kernel-deformation.md) then removes the whole moving rank-at-most-three locus, including mixed leading vectors and ramified source motion. Finitely many nonempty body-component opens intersect in the same irreducible net space. The depth-zero label-two component uses its separate accepted generic injection, respecting its special fixed-spin resonance.

The [rank-two proof](../work/positive-label-rank-two.md), [shadow-seven integration](../work/rank-three-shadow-closure.md), and [nonresonant rank-four range](../work/generic-rank-four.md) remain precise intermediate inputs. Their former rank-three targets are now closed. The statement is a raw-source theorem, with no projection through eta and no removal of incoming boundaries or later corrected differentials.

## Complete first-depth channel injection

The [full-channel theorem](../work/first-depth-axial.md) proves, for every auxiliary spin $h\ge3$, that a generic relative recombination of the actual irreducible spin net is injective on

$$
\Lambda^2U\otimes(M_{1,2})_1
\longrightarrow\Lambda^2U^*\otimes(M_{1,2})_3.
$$

Both body levels have dimension nine. Tensoring restores the complete physical symplectic factor $V_{\operatorname{Sp}_{2h+2}}(2^{h-2},1^2)$. There is no coefficient-rank or quadratic-shadow hypothesis. A relative witness supplies a nonempty open in the full actual-net space.

The [complete matched spectrum](../work/first-depth-spectrum.md) leaves only multiplicity-one odd-spin kernel representations satisfying

$$
T(T+1)=2h(h+1)
\quad\text{or}\quad
T(T+1)=3h(h+1)+6.
$$

Exact symbolic determinants retain all representation boundaries. The actual axial cofactor is nonzero on each remaining representation in the full cokernel. The [quadrupole theorem](../work/quadrupole-repair.md) then supplies a nonsingular relative spin-two normal for every occurring spin. Its genuine exceptional spin $T=3$ is absent for $h\ge3$. If both kernel families occur, their spins differ by more than two, so no normal cross term remains. One shared actual deformation removes the entire kernel.

The [complete body operator](../work/first-depth-body-operator.md), exact matrix files, and symbolic implementations retain the actual quotient target. The depth-zero label-two channel and scalar depth two already have their separate accepted generic injections. The remaining relative-degree-one channel is $M_{0,4}$; its closure would force every raw source into the square of the body ideal. That closure is not yet asserted.

## Improved eta threshold and the full kernel budget

The [general non-beta shadow theorem](../work/eta-rank-four-shadow.md) proves a sharp bound for a $t$-dimensional space $L\subset\Lambda^eV$, $3\le t\le e+1$, not contained in $\Lambda^eH$ for an $(e+1)$-plane:

$$
\dim\partial^jL\ge
\sum_{i=0}^{t-1}\binom{e-i}{j}
+\binom{e-1}{j}-\binom{e-t+1}{j}.
$$

It treats all-decomposable alpha spaces separately and preserves a nondecomposable member under generic contraction. The endpoint contraction and full exterior Kruskal–Katona expansion are retained. Sharpness does not supply a classification of every equality case.

For the full spectator eta evaluation, after the accepted generic decomposable-coefficient pruning, define

$$
F_q(t)=B_q(t-1)+\binom{q+3}{4},
\qquad3\le t\le q+4,
$$

where $B_q(t)$ is the inherited exact unrestricted spectator minimum. Every remaining rank-$t\ge4$ eta-closed coefficient span satisfies

$$
\boxed{R(S)\ge
\max\{B_q(t),F_q(\min\{t,q+4\})\}.}
$$

In particular the uniform threshold is now

$$
E_q:=F_q(4)
=\binom{q+4}{4}+2\binom{q+3}{4}+\binom{q+2}{4}.
$$

It exceeds the [preceding rank-three threshold](../work/eta-rank-three-shadow.md) $D_q$ by exactly $\binom{q+2}{4}$. A complete bound $\dim X_\Omega\le E_q$ on the actual raw kernel would suffice for eta incidence after pruning. **No such upper bound is proved.**

The [full kernel identity](../work/compound-dimension.md), with its [actual resolution model](../work/compound-resolution.md), expresses the remaining problem as a weighted sum of nullities of explicit square Cartan maps. It retains every symplectic multiplicity and origin-Tor contribution. It does not replace the actual maps by generic matrices. The new $M_{1,2}$ theorem removes its entire weighted term, rather than bounding only a selected source stratum.

The [rank-space obstruction](../work/eta-rank-space.md) explains why a minimum coefficient rank alone cannot provide the missing image-dimension bound. Its sharp fiber estimate gives the opposite inequality, and its abstract constant-rank construction survives every eta in the same exterior ambient space. That model is not asserted to be an actual net kernel.

## Auxiliary and body geometry retained

Several uniform geometric results remain useful independently of the now completed rank-three exclusion.

* The [nonrooted common-vector theorem](../work/nonrooted-common-vector.md) removes every positive-label raw source supported on $u\wedge U$ when $u$ lies outside the Pfaffian image, at arbitrary coefficient rank. Its full three-generator Koszul argument retains the body relations and first-factor kernel.
* The [rooted-plane theorem](../work/pfaffian-rooted-plane.md) proves generic response saturation $\operatorname{Sat}(L)=L$ for a generic rooted plane, for odd $q\ge9$. A whole rooted three-space of response at most ten forces a $4\to7$ compression; a full incidence count excludes it generically for odd $q\ge21$.
* The [three-support theorem](../work/nonrooted-response.md) proves that $c(\Lambda^2D_3)\le10$ forces a $3\to5$ compression. Its complete unmarked incidence excludes that compression for odd $q\ge15$. Together, these arguments exclude all-decomposable auxiliary three-spaces in the stated range.
* The [four-support theorem](../work/support-four-response.md), with its [mixed-response calculation](../work/quaternionic-mixed.md), retains a genuine exception to stronger compression. For generic odd $q\ge23$, a nondegenerate four-support plane of response at most ten has an exact eight-dimensional tensor structure. Actual constant-corank realizations exist, and the marked incidence dimension is net-space dimension plus four; dominance is not claimed. Every auxiliary two-plane has response nine, and its corresponding annihilator conic is generically rank two.
* The [body comparison](../work/conic-response-body.md) excludes pairing that canonical tensor-factor response with the spin-one coefficient three-space in $M_{1,2}$ under any invertible relative coefficient change. The body annihilator conic is generically nonsingular, so equality of the response and body kernels is impossible. Other body coefficient spaces are not classified.

The [response-plane comparison](../work/eta-higher-rank.md) retains exact cokernel sheaves, determinant multiplicities, and the excess response kernel. The [evaluation-relation theorem](../work/evaluation-relation.md) includes length-two and length-three schemes and their actual stratum dimensions. Neither turns an auxiliary relation into a physical lower-rank source without its required lift.

The [scalar determinant formula](../work/scalar-determinant.md) is another retained body identity. For scalar depth three, with $t=\operatorname{tr}A$, $e_2$ the second elementary invariant and $e_3=\det A$,

$$
\det R_A=
\frac{(9t^3+12te_2-8e_3)(3t^3+12te_2+56e_3)}{84035}.
$$

Every coefficient three-space contains a nonzero traceless singular matrix with multiplication rank at most four. The scalar projection theorem already removes these candidate raw sources generically; the determinant formula is not an outstanding scalar branch.

## Normal direction and higher-factor boundary

The [actual normal-space theorem](../work/spin-net-normal-space.md) identifies directions beyond auxiliary congruences and relative coefficient recombinations as spins $4,6,\ldots,2h-2$. A highest spin-four probe is $x(F+tE^3)-yH-zE$. Its all-order survivors are retained: the [spin-four calculation](../work/spin-four-normal-action.md) shows that this highest-only probe preserves six harmonic modes.

A different explicit actual line,

$$
\Omega_t=\sum_{i=1}^3x_i(J_i+tJ_i^3),
$$

has an injective scalar-prolongation normal for every $h\ge3$, with a nonzero minor beginning at $t^{2h+3}$. This is a concrete witness for the predecessor's already established generic scalar-Tor vanishing, not a new generic range. The actual full compound normal still passes through the higher-factor connecting quotient.

The [relative-harmonic rank theorem](../work/anisotropic-spin.md) proves coefficient rank at least $h$ for every nonzero member of the constructed persistent relative-family subspace, including all mode mixtures and symplectic multiplicities. That subspace is not the full kernel.

The [explicit primitive next-kernel embedding](../work/primitive-next-embedding.md) now parameterizes the entire matched next kernel by $R\in S_{2h-1}$:

$$
G_R=P(\partial)\bigl(Q\nabla R-2h\,xR\bigr),
\qquad Y_R=\Phi_B^{-1}G_R,
\qquad x\cdot G_R=-(h+1)Q\,P(\partial)R.
$$

Its body inverse is an explicit radial/tangential formula. The whole remaining first-image intersection is the radical of a specified crossed bilinear form; the canonical parameter slice has exactly the harmonic-gradient intersection $\mathcal H_{h+1}$. Higher odd-spin mixtures and the actual antisymmetry condition remain. The [vector parameter model](../work/primitive-next-vector.md) supplies a complementary derivation.

The [scalar Lefschetz comparison](../work/scalar-lefschetz-limit.md) proves strong Lefschetz for every apolar algebra of a positive quadratic power and retains the infinite matched compound resonance family with exactly those scalar algebras. Scalar Lefschetz alone therefore cannot imply ordinary-compound injection; the actual matrix image and connecting map remain essential.

On its exact first-normal kernel, the [second-order normal identity](../work/compound-dimension.md) cancels all second Pfaffian jets:

$$
B_2(g,g')=h\langle\chi_g,\chi_{g'}\rangle
-\langle v_g,T_0v_{g'}\rangle,
\qquad T_0v_g=-\Omega\chi_g.
$$

It retains the actual repair space and its higher-factor radical. Its required nondegeneracy is unproved. The [highest-support theorem](../work/spin-highest-support.md) likewise retains genuine auxiliary and body boundaries rather than assuming unlimited propagation.

## Witness obstruction and polarized model

The [sharp matching theorem](../work/morse-route.md) applies for every odd $q\ge3$ and every $N\ge q$. An acyclic matching of the original full exterior-multiplication support has at most $\binom{N-q}{p}$ pairs starting in degree $p$, and this bound is attained simultaneously in every degree. A full-support decomposable Vandermonde form proves the obstruction. Larger rank certificates must retain cancellation between distinct coefficient monomials.

The same note proves permanent monomial classes from independent transversals of a sparse support. Every proper two-coloring of a viable even-dimensional witness support must be balanced within the RC window. Cyclic $q$-interval support fails for all sufficiently large even $N$, despite having no decomposable full-support realization.

The [linear-cover theorem](../work/linear-cover-obstruction.md) gives, for every $C\in I_L=L\wedge\Lambda^{q-1}V$, $\dim L=n$, and $N\ge nq$,

$$
h_C^{n+k}\ge\binom{N-n}{k}\quad(0\le k\le q-2),
\qquad
h_C^{n+q-1}\ge\binom{N-n}{q-1}-n.
$$

The proof keeps literal common cycles and removes poles from an incoming Laurent-series primitive. Upper semicontinuity supplies the dimension bound at every target coefficient; it does not claim that the same named cycles remain nonboundaries everywhere. An optimized seed proves that every first-wall coefficient with linear cover of dimension at most $q+1$ fails RC. The [equal-half bidegree theorem](../work/cartan-form.md) supplies another general witness obstruction, including cotangent Cartan cubics.

The [paired-volume theorem](../work/block-transfer.md) constructs an actual even strong Lefschetz action on the full cohomology of paired volume blocks. The [uniform perturbation model](../work/uniform-construction.md) gives an exact sufficient odd-differential criterion in every even dimension. That rank criterion is unproved. The simplest one-generator completion fails RC, and no homogeneous contraction commutes with the actual even Lefschetz operator; the higher transfer cannot be silently discarded.

## Actual quotient pencil at a first failure

The [quotient-divisor theorem](../work/global-obstruction.md) applies to every coefficient in even dimension: the tied-residue quotient complex on $\mathbb P(V)$ has rank-zero virtual class but nonzero first Chern class. Its bad-quotient locus meets every projective line; a proper such locus contains a divisor. This is compatible with RC's free tied residue in odd dimension.

At a possible first failure $N=2p+q+1$, restriction to a general projective line gives the actual even-multiplier pencil

$$
M(s,t):H_{C_0}^p\otimes\mathcal O
\longrightarrow(H_{C_0}^p)^*\otimes\mathcal O(1).
$$

Write $D=\dim H_{C_0}^p$ and split its kernel as $\bigoplus_{i=1}^r\mathcal O(-a_i)$, with $a_i\ge0$. The endpoint torsion divisor has degree

$$
\delta=D-r-2\sum_i a_i\ge0,
\qquad \dim H_C^p\le\#\{i:a_i=0\}.
$$

The zero indices are exactly constant common-kernel vectors. Saturation $\dim H_C^p=r$ forces a trivial global reflexive endpoint sheaf. The inherited common-variable repair rules out $r\le1$ at a genuine first failure.

The [full two-variable incidence](../work/all-dimension-secondary.md) now retains

$$
C=C_0+xB_0+yB_1+xyE,
\qquad
H_C^p\simeq\ker\bigl[\delta_{B_0,B_1}+\overline E:
\ker\overline B_0\cap\ker\overline B_1\to(H_{C_0}^{p+1})^*\bigr].
$$

For a fixed nonzero bottom class, the exact coefficient codimension is $r_0+r_1+\kappa$, including the primary rank, the independent $E$ action, and the secondary image modulo that action. This repairs every actual endpoint radical of dimension at most $q$ when the full even common radical $P_0$ has dimension at most one. The stronger product-rank budget is $tq-t(t-1)/2+\kappa$ for $1\le t\le q$. For $q=3$, an exact shear absorbs $E$ into $B_1$ while preserving the full secondary map.

The [coefficient-derivative theorem](../work/all-dimension-next.md) links the constant kernel $K$ to the pencil's index-one summands. If their number is $\ell$, then

$$
\mathcal B K\subseteq
\overline B_0(\ker\overline B_1)\cap
\overline B_1(\ker\overline B_0),
\qquad
\dim\!\left(\overline B_0(\ker\overline B_1)\cap
\overline B_1(\ker\overline B_0)\right)=\ell.
$$

In particular, $\ell=0$ implies $K=P_0$. Together with the retained secondary map, this rules out first failure whenever $\ell=0$ and $\dim P_0\le1$, without an endpoint-rank bound. A genuine first failure must therefore have an index-one summand or a common radical of dimension at least two. Neither alternative is yet excluded.

The [quotient-plane theorem](../work/all-dimension-plane.md) proves that the off-endpoint locus has codimension at least $2q$ and gives the exact two-term transfer on a general plane. It also retains the third correction invisible on every plane fiber. For $q=3$, a first failure requires nonzero actual predecessor triples satisfying $B_i a_j=B_j a_i$; their generic exclusion remains open.

## Remaining objective

The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$. Every nonzero generic raw second-compound source now has coefficient rank at least four for odd $q\ge9$. The inherited all-rank quadratic body-shadow floor remains six; no rank-four shadow classification is claimed.

The required upper bound on the actual coefficient-span image in eta incidence is still missing. The full eta action does not preserve the body projections used above. Incoming images, eta boundaries, spectator contributions, primitive repairs, higher compounds, and the later corrected differential all remain necessary. Even a complete first-wall result would leave all-dimension propagation.

No finite $(q,N)$ enumeration or numerical exterior rank certificate was used. The symbolic neighboring-block identities include their structural representation boundaries. The research remains active.
