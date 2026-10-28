# Research result

Updated 2026-10-28. **The exact all-$q$, all-$N$ RC proposition is neither proved nor refuted.** No new complete RC parameter range is claimed. This unit continues from the two pinned research inputs, using general arguments rather than finite-instance exterior matrices. The new derivations below await independent review.

The root [entry](../ENTRY.md) was read in full. The authoritative target remains the [specified proposition](../input/39-syk-r-charge-concentration.md), with provenance and input boundaries in [input/README.md](../input/README.md). The inherited first uniform gap is generic $H_C^{q+1}=0$ at $N=3q+3$; the new auxiliary rank and compatibility theorems do not close it.

## Actual collision gain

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

A separate [transverse compatibility theorem](../work/line-compatibility.md) uses the coefficient components omitted by a fixed symplectic-line restriction. If $k=(u,z)$ lies in the actual line kernel, these independent components $\tau_g=g_{ef}$ contribute

$$
E_k(\tau)(v,w)
=\left[(xv+yw)\sum_g\tau_g u_g(x,y)\right]
$$

to its transverse obstruction in the cokernel of the full three-row map. Every global socle section must satisfy the complete corrected normal equation. A specified rank-stratum inequality on $\mathbb P(\ker M)$ would eliminate all extendable line kernels generically, even when the restricted kernel is nonzero. Bounding this map after the actual quotient remains open. The inherited top-injection hypothesis is retained wherever levelness is deduced from the global section criterion.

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

## Stable boundary scalar

The [scalar analysis](../work/stable-scalar.md) proves conservation of the top elementary coefficient of $T_{n,n+1}^{-1}e_{n+1}$ and an elementary-index filtration. The drift comparison $S_n=I+(p_1/n)\partial_{p_1}$ has the exact boundary value

$$
(S_n^{-1}e_{n+1})[1]
=(-1)^n\frac{n!}{(2n+1)(2n-1)!}.
$$

A separate fixed-degree deformation has the same leading sign at large coefficient parameter. These results do not control the actual diagonal scalar $\gamma_n=(T_{n,n+1}^{-1}e_{n+1})[1]$. The full inverse needs a relative sign argument; stable accretivity alone remains insufficient.

## Continuation

The next general targets are:

* Split both collision clusters and retain all lower normal images before claiming a higher-order rank gain. The equal-cluster corank theorem rules out completing the determinant within the one-cluster deformation.
* Estimate the transverse map $E_k$ in the complete actual cokernel. This uses independent coefficient directions that the fixed-line test omits and could prove levelness without eliminating every line relation.
* Determine multiplication by the first quadratic relation space on localized Cartan homology, keeping coefficient torsion distinct from generic cohomology.
* Prove nonvanishing of the actual boundary scalar, or find a mechanism controlling the higher finite-variable admissibility conditions. The formal parameter deformation is not a deformation of the actual rectangle map.
* Extend the middle invariant theorem by controlling the actual Cartan map on nontrivial highest-weight multiplicity spaces. Common faithfulness of the full covariant family alone does not control that component.

The [continuation record](../work/continuation.md) records the organization, source boundary, and verification scope. All inherited inputs and other research units remain unchanged. The universal RC objective remains active.
