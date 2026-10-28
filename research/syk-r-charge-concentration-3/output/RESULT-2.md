# Research result

Updated 2026-10-28. **The exact all-$q$, all-$N$ RC proposition is neither proved nor refuted.** No new complete RC parameter range is claimed. This unit continues from the two pinned research inputs, using general arguments rather than finite-instance exterior matrices. The new derivations below await independent review.

The root [entry](../ENTRY.md) was read in full. The authoritative target remains the [specified proposition](../input/39-syk-r-charge-concentration.md), with provenance and input boundaries in [input/README.md](../input/README.md). The inherited first uniform gap is generic $H_C^{q+1}=0$ at $N=3q+3$; the new auxiliary rank and compatibility theorems do not close it.

## Actual collision gain

The [mixed-cluster continuation](../work/mixed-collision.md) strengthens the preceding boundary gain to the middle and one-step highest primitive types with C index at least two. For auxiliary $r\ge4$, $p=r+1$, it proves

$$
\operatorname{rank}_{\mathrm{gen}}M\ge
\binom{3r+2}{r}-\mathcal K_r+
\begin{cases}2R_r+\mathcal G_r,&r\text{ even},\\R_r+\mathcal G_r,&r\text{ odd},\end{cases}
$$

where the positive sum $\mathcal G_r$ is defined explicitly in that note by the exact weighted-lowering ranks. The proof uses one actual simultaneous splitting of both clusters. Reciprocal C-weight coordinates make the C family linear with fixed primitive multiplier, and its corrected second normals form a triangular matrix with invertible two-copy diagonal symbols. The odd boundary uses an actual kernel graph and an additional highest-only kernel; the even boundary retains the necessary D-kernel restriction. This new bound supersedes the boundary-only bound below.

The [second collision normal](../work/collision-family.md) proves a further generic rank gain for every even auxiliary parameter $r=2s\ge2$, with original projected-power degree $p=2s+1$. Here $r$ is not the odd interaction order in RC. Put

$$
\mu_m(j)=\binom mj-\binom m{j-1},\qquad
R_{2s}=\mu_{2s}(s)\mu_{4s}(s-1),
$$

and let $\mathcal K_{2s}$ be the explicit inherited base-kernel dimension given in the proof. The actual projected-power square satisfies

$$
\boxed{\operatorname{rank}_{\mathrm{gen}}M
\ge\binom{6s+2}{2s}-\mathcal K_{2s}+2R_{2s}.}
$$

The previous three-cluster bound had only $R_{2s}$ in place of $2R_{2s}$. The proof retains the first-order correction to the source, the old image, and the first-normal image. Its new second cokernel line is independent of the first by an explicit nonzero rational determinant. The existing symbolic weighted-lowering theorem supplies a common actual direction for the two required surjections.

The [finite detector construction](../work/finite-jet-detection.md) also gives $5s$ explicit centered perturbation directions whose corrected second normals jointly inject the entire bare boundary source

$$
P_s(T_{2s})\otimes P_{s+1}(T_{4s}).
$$

It uses five squared lowering operators on each four-site block. Their joint kernel has Hilbert profile $(1,4,1)$ and all lowering strings centered in degree one. Tensoring the blocks excludes a primitive joint kernel in degree $s+1$.

Joint detection does not supply a single full-rank coefficient choice. In fact the same collision note proves that retaining an equal-weight cluster of $2s$ sites forces corank at least

$$
\mu_{2s}(s)\frac{s}{s+1}\binom{4s+2}{s}>0
$$

for every choice of the other weights. A full witness must split that cluster as well. The critical determinant scalar and the other primitive source types remain unresolved.

The higher-order scope is now explicit. The [bare third-normal calculation](../work/bare-mixed-third.md) puts the pure C cubic coefficient in the existing second-normal image. The [fourth-normal calculation](../work/fourth-collision-residual.md) likewise removes the central conformal residual through order four. Neither supplies another rank gain. The [reciprocal family](../work/reciprocal-collision.md) has explicit moving kernels even where its common constant kernel is zero.

## Distinct-weight lowering theorem

The [conformal-kernel calculation](../work/conformal-kernel.md) proves that every primitive weighted-lowering power

$$
f_v^k:P_j(T_N)\longrightarrow P_{j-k}(T_N),\qquad
1\le k\le j\le N/2,
$$

has constant rank on the entire pairwise-distinct complex weight locus. An explicit regular connection intertwines the source and target maps, extending the inherited generic path formula to every distinct configuration.

At $N=2s$, the kernel of $f_v^2$ on $P_s$ is the explicit rational-Vandermonde line $\mathbb C R_s(v)$, with primitive polynomial generator of minimal degree $s(s-1)$. The identity $f_{v^2}^2R_s=-2R_{s-2}$ gives joint injection by the two symbols. Its actual fourth collision realization still vanishes in the lower-normal quotient described above.

The [quadratic moment theorem](../work/moment-direction-rank.md) supplies a further actual simultaneous-weight result. For $K_j(w)=\ker(f_w|P_j(T_N))$, $j\ge2$, and $N\ge4j-1$,

$$
f_{w^2}:K_j(w)\twoheadrightarrow K_{j-1}(w)
$$

is generically surjective, with rank $\mu_N(j-1)-\mu_N(j-2)$. Four weight values give a uniform witness, and a moving-kernel argument transfers it to the full weight space while retaining the relation between $1,w,w^2$. At $N=4s,j=s$ it resolves the quantitative factor of a candidate mixed C·D² normal. The fully repaired cokernel coefficient remains unproved, so this does not yet add a collision rank gain.

## Actual quotient and transverse compatibility

The [quotient dimension theorem](../work/syzygy-geometry.md) proves that every actual base-injective residual pencil in the four-coefficient route has a nonzero polynomial kernel of degree at most five, uniformly for $q=2s+3$, $s\ge2$. With $K_s=\binom{6s+2}{2s}$, its degree-five kernel has dimension at least

$$
\frac{3(2s^3-s^2+38s+30)}{(s+1)(4s+3)(4s+5)}K_s-6
>\frac14K_s-6>0.
$$

Thus the raw primitive pencil's first-kernel degree $2s$ cannot transfer through the actual quotient for $s\ge3$. This does not force a degree-one kernel. The note also computes the exact global section dimension difference: at twist $m\sim\lambda s$, its normalized limit is

$$
\frac{3(\lambda+6)(\lambda-30)}{8(\lambda+4)(\lambda+2)}.
$$

The corresponding dimension obstruction forces global sections above asymptotic twist $30s$, and leaves degree one undecided.

A subsequent [constant-rank correction and constrained-jet theorem](../work/transverse-separation.md) changes the interpretation of the first [transverse compatibility calculation](../work/line-compatibility.md). Its formula for the omitted coefficient components is correct, but the ordinary kernel-to-cokernel derivative vanishes identically on the maximal-rank coefficient open. It cannot eliminate global extensions while retaining a nonzero generic line kernel.

The corrected test retains derivatives of one global source section, rather than arbitrary independent corrections in every transverse direction. The exact first-jet image is computed, and a global source section is determined by its value and first two transverse jets. For $\bar T=T/CZ$, $A=\bar F_f$, and $B=-\bar F_e$, the free action now takes values in

$$
\mathcal R=(\bar T\oplus\bar T)/\{(Ap,Bp):p\in P\}.
$$

Writing $u_g=xu_{g,0}+yu_{g,1}$ and $\beta_i=\sum_g\tau_g u_{g,i}$, it is exactly

$$
\widehat E_k(\tau)(v)=\bigl[([v\beta_0],[v\beta_1])\bigr]\in\mathcal R.
$$

One source preimage must repair both entries; this condition is absent from the old unrestricted quotient. Separation in this joint-column quotient, with the affine correction from the global lift retained, remains open. The inherited top-injection hypothesis is still required wherever the global section criterion implies levelness.

The [second-jet theorem](../work/second-jet-compatibility.md) further eliminates the branch with zero restriction to a fixed symplectic line. Under the inherited base and common-column injections, every global kernel section has a unique line value, a unique compatible first correction, and a unique remaining second correction modulo gauge. The global target is also detected by those jets. Thus the global section space is exactly the kernel of a specified second obstruction

$$
\Theta_g:\mathscr K^{(1)}\longrightarrow
\mathcal C_1\bigl(\Lambda W/(D,g_0)\bigr)_{4s-1},
$$

where $\mathscr K^{(1)}$ is the first-compatible line kernel. Its formula retains all actual coefficient terms and the central Lefschetz inverse. Injectivity is unproved. A separate [source-rank theorem](../work/global-section-separation.md) shows that a nonzero global section requires at least $2s+4$ independent input linear forms in every gauge representative.

The [joint-column theorem](../work/joint-column-separation.md) identifies the effective first free target with the new quadratic pencil generators $K_2/(xK_1+yK_1)$, gives a literal dual product test for its zero-rank stratum, and proves that any nonzero free test has rank at least $2s$. This does not identify the second Cartan target with those binary generators. The [base Euler calculation](../work/line-base-euler.md) also proves unavoidable penultimate Cartan homology for $s\ge8$, ruling out import of the inherited full-linearity theorem for this quotient.

## Universal relation action

The [quadratic relation construction](../work/uniform-construction.md) gives a new structure on universal cohomology for every odd interaction order and every dimension. Set $A=\Lambda^qV$, $S=\operatorname{Sym}(A^*)$, and

$$
\mathcal R=\ker\bigl(\Lambda^2A\longrightarrow\Lambda^{2q}V\bigr).
$$

For a relation $D\wedge_A E$, the differential operator

$$
K_{D\wedge_A E}=D\wedge\partial_E-E\wedge\partial_D
$$

descends to an $S$-linear map of cohomology, increasing exterior degree by $q$ and decreasing coefficient degree by one. These maps anticommute, satisfy an exact top-pairing identity, and are dual to multiplication on an explicitly defined Cartan homology algebra. This avoids the failure of ordinary coefficient differentiation to descend.

Uniformly for $N=q+2$, the action detects the allowed one-dimensional zero-index endpoint pair. Its pairing is twice the induced symplectic form on $V/\ker b_C$. A nonzero generic relation action in a nonzero-index residue would disprove RC, but none has been established. Detection of hypothetical off-window classes is also unproved; the action can vanish on a nonzero module in principle.

The [derivation-lifting continuation](../work/relation-detection.md) now gives a precise necessary obstruction for an invisible class. If a homogeneous polynomial cycle $\alpha$ of coefficient degree $d$ and physical degree $p$ is killed by every relation action, its derivatives define a superderivation of the odd q-Veronese algebra into $E/(C)$. When $N\ge p+q+1$, a lift of this derivative-origin map to the full exterior algebra forces

$$
(qd+N-p)[\alpha]=0,
$$

and hence $[\alpha]=0$. The argument uses the complete identity $C\partial_D\alpha=-D\alpha$ for every coefficient direction. At $N=3q+3$, the upper defect $H_C^{2q+2}$ is automatically invisible by the inherited lower gap, so lifting its actual derivative-origin maps would close the first wall by duality. Lifting arbitrary quotient derivations is too strong, and the residual lifting criterion still contains the unknown cohomology. No unconditional vanishing follows from this reformulation.

The [quotient calculation](../work/quotient-derivation.md) makes that boundary exact. If $h=\dim H_C^{q+1}$, the full upper restriction map satisfies

$$
N+h\le\dim\operatorname{coker}\rho_C\le N+\dim(\Lambda^qV)h.
$$

Its obstruction pairs perfectly with the unknown defect through the nonzero scalar $d+(q+1)/q$. Minimal cokernel dimension $N$ is equivalent to first-wall vanishing, rather than an independently easier assertion. The [sharp unquotiented extension theorem](../work/veronese-derivation-extension.md) and [upper relation-socle criterion](../work/relation-string-consequence.md) retain this distinction.

## Generic Jacobian rigidity

The [vector-field theorem](../work/vector-field-rigidity.md) proves that for odd $q\ge7$, $N\ge3q+3$, and generic full coefficients, the only odd quadratic exterior derivations satisfying $C\Theta(C)=0$ are Euler fields $\Theta(v)=a\wedge v$. The same result holds for $q=5$, $N\ge26$. Consequently, if $J_C$ is generated by the contractions of $C$,

$$
(J_C)_{q+1}\cap\operatorname{Ann}(C)_{q+1}=CV.
$$

Thus every wall cycle in the quadratic Jacobian image is a boundary. The proof gives a uniform coefficient-incidence codimension bound by degenerating the vector-field parameter to its highest-weight line and bounding the square-zero fiber there. It does not prove that all wall cycles lie in this Jacobian image. A general criterion for other physical vector-field degrees is included in the note.

It also gives an injection $H_C^{q+1}\hookrightarrow(E/J_C)_{q+1}$. By duality, every upper-wall class at $N=3q+3$ has a representative in $\operatorname{Ann}(J_C)_{2q+2}$, annihilating every contraction of $C$ literally. This representative control does not force the annihilator piece to vanish.

The same representative argument excludes a lower-wall cohomology socle: the joint vector map $H_C^{q+1}\to V^*\otimes H_C^{q+2}$ is injective in the stated range.

Independently, the [exterior rank-gap theorem](../work/exterior-geometry.md) proves the sharp lower bound

$$
\operatorname{rank}(\alpha\wedge-)|_{\Lambda^jV}
\ge\binom{N-p}{j}+2\binom{N-p-2}{j-1}
$$

for every nondecomposable $p$-form. Its actual coefficient-incidence consequence excludes every nonzero first-wall cycle with essential support at most $2q+2$, for every odd $q\ge5$. Higher-support cycles remain uncontrolled.

## Gaudin cyclicity

The [Gaudin calculation](../work/gaudin-mechanism.md) identifies an exact spectral property of the actual projected-power coefficient. For every regular on-shell Bethe vector $v(t)$,

$$
\langle h(a),v(t)\rangle=(-1)^p p!(N-2p+2)_p,
$$

which equals $(-1)^p(2p)!$ at $N=3p-1$. With the cited generic Bethe-basis and simple-spectrum theorems, this proves that the specified $h(a)$ is cyclic for the Gaudin algebra. The actual multiplier kills no regular Bethe eigenline.

Joint independence of their images remains open. The same-site scalar-intertwiner shortcut is excluded by the total Casimir spectrum. An invariant adjoint-image criterion and the exact product-defect correction identify the bridge that would be needed to prove the determinant nonzero.

The [actual row calculation](../work/bethe-span-bridge.md) puts concrete root functions in that image, including $T_1$ and $2T_1^2+(p-1)T_2$, where $T_j=\sum_\alpha t_\alpha^j$. Their full multiplicative closure is unproved. The [Dunkl analysis](../work/dunkl-module-bridge.md) also excludes ordinary single-coupling transport of the first primitive block for $p\ge3$.

## Middle invariant injection

The [apolar reconstruction theorem](../work/dirichlet-structure.md) proves that the full actual rectangle covariant family $\Psi^{(0)},\ldots,\Psi^{(n)}$ has zero common kernel, for every $n=p-1\ge2$. Its moment matrix is

$$
H_n(Y)=\left(\frac{e_{r+k}(Y\sqcup Y)}{\binom{2n}{r+k}}\right)_{0\le r,k\le n}.
$$

A uniform specialization with $F_Y(t)=t^n-1$ gives its exact nonzero determinant. Covariance then proves that the fixed actual operator $\Psi_p=\Psi^{(0)}$ injects the entire $\mathrm{SL}_2$-invariant source at middle degree $D/2$, where $D=n(n+1)$. The certified dimension is

$$
m_n=[t^{D/2}](1-t)\begin{bmatrix}2n+1\\n\end{bmatrix}_t.
$$

This formula permits zero when there is no invariant. A rational differential left inverse is explicit. The invariant multiplicity can be added once to the existing detected source-string multiplicities of different highest degrees.

The same argument gives the independent whole-rectangle bound

$$
\operatorname{rank}\Psi_p\ge
\left\lceil\frac{1}{n+1}\binom{2n+1}{n+1}\right\rceil.
$$

These conclusions pass to the actual rectangle restriction at every distinct ambient-weight configuration. The pointwise moment matrix itself is singular at some distinct complex configurations for every $n\ge4$; this does not contradict its generic reconstruction or the polynomial kernel theorem. A kernel in a nontrivial highest-weight source sector remains possible.

The [lower-rectangle continuation](../work/rectangle-cartan.md) now detects nontrivial original highest weights as well. It injects every invariant sector of $\operatorname{Sym}^{n+1}(\operatorname{Sym}^s\mathbb C^2)$ for $0\le s\le n$, the entire width-two source, and whole lower-width highest spaces satisfying

$$
\ell_s+s<\left\lfloor\frac n{\lceil s/2\rceil}\right\rfloor.
$$

The last condition is used for $s\ge1$, with relative highest weight $\ell_s=(n+1)s-2d$. Exact multiplicities and safe combinations are proved. The full-width Cartan channel remains unresolved.

## Stable boundary scalar

The [scalar analysis](../work/stable-scalar.md) proves conservation of the top elementary coefficient of $T_{n,n+1}^{-1}e_{n+1}$ and an elementary-index filtration. The drift comparison $S_n=I+(p_1/n)\partial_{p_1}$ has the exact boundary value

$$
(S_n^{-1}e_{n+1})[1]
=(-1)^n\frac{n!}{(2n+1)(2n-1)!}.
$$

A separate fixed-degree deformation has the same leading sign at large coefficient parameter. These results do not control the actual diagonal scalar $\gamma_n=(T_{n,n+1}^{-1}e_{n+1})[1]$. The full inverse needs a relative sign argument; stable accretivity alone remains insufficient.

The [full-term resolvent](../work/scalar-resolvent.md) supplies a convergent integral, an exact creation-orbit criterion, and finite Schur elimination reducing the scalar problem by one degree. It also proves uniform obstructions to standard positive cones and elementary-basis total nonnegativity. One opposite-parity path detour resums with the desired sign; the complete inverse coefficient remains uncontrolled.

The [finite-free identification](../work/finite-free-operator.md) expresses the actual moment functional as normalized multiplicative convolution and the fixed map as polarization followed by duplicated diagonal specialization. It preserves nonzero circular-domain stability. Nonconstant homogeneous highest sources vanish on the diagonal and lie outside that stability class, so the theorem does not resolve the remaining kernel. A signed third-cumulant calculation also prevents wholesale use of the cited log-concavity machinery.

## Construction boundary

The [uniform propagation analysis](../work/uniform-induction.md) gives an explicit dimension ceiling for every pure-bidegree construction, excludes a fixed multihomogeneous all-$N$ witness, and bounds the number of states needed by a positive stationary transfer. The [one-U-degree theorem](../work/balanced-koszul.md) excludes that whole family at the first wall for every odd $q\ge5$.

The [Veronese degeneration](../work/veronese-deformation.md) is an actual coefficient-preserving flat model with its entire special-fiber cohomology computed. That fiber has off-window classes; an explicit delayed class has a first raw deformation term that is already a boundary after source correction. The remaining effective differential retains all shared coefficients, so neither the special fiber nor bounded early pages settle RC.

The [Hodge obstruction](../work/mixed-hodge.md) excludes nonzero positive semidefinite Frobenius tests involving fewer than $p$ distinguished sites. At the sharp threshold a correlated test is positive rank one, with radical already containing the possible multiplier kernel. The exact commutator and square-map identities are retained without claiming full injection.

## Continuation

The next general targets are:

* Split both collision clusters and retain all lower normal images before claiming a higher-order rank gain. The equal-cluster corank theorem rules out completing the determinant within the one-cluster deformation.
* Estimate the corrected first map $\widehat E_k$ in the joint-column quotient and the exact second obstruction $\Theta_g$ on its compatible kernel. Both retain derivatives of one global source section and the actual affine correction. The earlier unrestricted normal map vanishes generically and supplies no separate extension test.
* Determine multiplication by the first quadratic relation space on localized Cartan homology, keeping coefficient torsion distinct from generic cohomology.
* Prove nonvanishing of the actual boundary scalar, or find a mechanism controlling the higher finite-variable admissibility conditions. The formal parameter deformation is not a deformation of the actual rectangle map.
* Extend the middle invariant theorem by controlling the actual Cartan map on nontrivial highest-weight multiplicity spaces. Common faithfulness of the full covariant family alone does not control that component.

The [first continuation record](../work/continuation.md) and [expanded-team continuation](../work/continuation-2.md) record the organization, source boundary, correction, and verification scope. All inherited inputs and other research units remain unchanged. The universal RC objective remains active.
