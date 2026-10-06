# Parity audit

Date: 2026-10-06. This derivation uses the exact model and quantifiers in `input/conjectures.baseline.tex`, read in full, and was completed independently of the upstream research attempts. It addresses obstructions forced by dimension, nilpotence, and top-wedge duality; it does not claim to classify all algebraic restrictions on multiplication by a single exterior form.

## Conclusion

The skew-matrix obstruction for a self-dual differential occurs only at the endpoint $p=(N-q)/2$ in odd dimension. Its residue has zero Euler index, so it cannot refute fixed-parameter RC. The central cohomology pairing in even dimension imposes a parity condition, but the proposed RC multiplicity satisfies that condition automatically. The corresponding parity condition for an entire fermion-parity block is the sum of these degreewise conditions and gives no additional restriction.

More strongly, for every admissible $(N,q)$ there exists an abstract differential on a graded vector space with dimensions $\binom Np$, the same perfect-pairing symmetry and adjoint signs as the exterior algebra, and all GCW exactness properties. Thus these abstract restrictions, by themselves, cannot contradict GCW or RC. Realizing this abstract differential as $C\wedge(-)$ is the substantive missing condition.

## Pairing identity

Fix a volume identification $\Lambda^N V\simeq\mathbb C$ and write $\langle x,y\rangle=[x\wedge y]$ whenever the degrees sum to $N$. For $x\in\Lambda^pV$ and $y\in\Lambda^{N-p-q}V$,

$$
\langle d_Cx,y\rangle=(-1)^p\langle x,d_Cy\rangle.
$$

This follows by moving the odd-degree form $C$ past $x$. It implies $r_p=r_{N-p-q}$. A differential is paired with itself only when

$$
2p+q=N.
$$

Since $q$ is odd, this requires odd $N$ and gives precisely the lower endpoint of the closed GCW window. All other differential matrices come in transpose pairs between distinct degree spaces; their ranks need not be even.

At the self-dual degree, put

$$
B_C(x,y)=[x\wedge C\wedge y],\qquad x,y\in\Lambda^pV.
$$

Exchanging $x$ and $y$ moves the two degree-$p$ factors past one another and past $C$, giving

$$
B_C(y,x)=(-1)^{p^2+2pq}B_C(x,y)=(-1)^pB_C(x,y).
$$

Consequently the central differential has even rank when $p$ is odd. The residue containing $p$ also contains $p+q=N-p$, and its binomial terms cancel in pairs in the Euler sum. Its index is zero, exactly as in the baseline index lemma.

## Endpoint quotient

The subspace $W=\operatorname{im}(d_C:\Lambda^{p-q}V\to\Lambda^pV)$ lies in the radical of $B_C$: the product of the two copies of $C$ vanishes. Thus $B_C$ descends to

$$
Q=\Lambda^pV/W,\qquad \dim Q=\binom Np-r_{p-q}.
$$

If lower-degree GCW exactness has already been obtained, this dimension equals

$$
t_p=\sum_{j\geq0}(-1)^j\binom N{p-jq}.
$$

The equal endpoint multiplicity is the nullity of the quotient form:

$$
\varepsilon_{N,q}=t_p-r_p.
$$

For odd $p$ the parity restriction is therefore

$$
\varepsilon_{N,q}\equiv t_p\pmod2.
$$

In particular, odd $t_p$ forces at least one endpoint class. A symmetric quotient form, or an alternating quotient form of even dimension, has no parity-forced nullity. Additional nullity remains possible because the forms arising from $C$ occupy a restricted family.

For example, $(N,q,p)=(21,11,5)$ has no incoming differential and $t_p=\binom{21}{5}=20349$, so the alternating central matrix is singular. Both affected degrees, $5$ and $16$, are allowed endpoints in the omitted zero-index residue. This example does not contradict RC or GCW.

## Even-dimensional middle cohomology

For even $N=2m$, top-wedge pairing descends to a nondegenerate form on $H_C^m$ whose symmetry is $(-1)^m$. Nondegeneracy follows from the adjoint identity: the orthogonal complement of the cocycle space is the boundary space. Thus odd $m$ forces $h_C^m$ even.

There is a unique self-dual residue under $a\mapsto N-a\pmod q$, because $q$ is odd. For even $N$, it is the residue containing $m$. Write $m=a+jq$ with $0\leq a<q$. Its required central RC multiplicity is

$$
|\chi_a|=(-1)^j\chi_a
=\binom{2m}{m}+2\sum_{k\geq1}(-1)^k\binom{2m}{m-kq}.
$$

The central binomial coefficient is even for $m\geq1$, since $\binom{2m}{m}=2\binom{2m-1}{m-1}$. Therefore the proposed multiplicity is even. It satisfies the alternating-pairing restriction automatically, including every case with odd $m$.

The boundary subspace inside $\Lambda^mV$ is isotropic. If its dimension is $r$, the required central cohomology has dimension $\binom{2m}{m}-2r=|\chi_a|>0$. This respects the isotropic-dimension bound for either a symmetric or an alternating middle pairing.

## Full parity block

For odd $N$, the top pairing identifies the odd-degree space with the dual of the even-degree space. The bilinear form $[x\wedge C\wedge y]$ on the sum of all odd-degree spaces is alternating: every nonzero homogeneous entry has odd degrees on both sides. Its rank is

$$
\sum_{p\text{ odd}}r_p.
$$

The involution $p\mapsto N-q-p$ preserves degree parity. Every distinct paired degree contributes $2r_p$ to this sum; its only possible fixed degree is $p=(N-q)/2$. Thus the even-rank condition on the entire block reduces exactly to the endpoint condition already established. For even $N$, the involution interchanges degree parity and relates the two blocks, imposing no additional even-rank condition on either block separately.

## Abstract realization

The following construction is an obstruction audit, not a construction of an exterior form. Retain the graded vector-space dimensions, perfect top pairing, the displayed adjoint identity, and $d^2=0$, but allow $d$ to be any linear operator of degree $q$ satisfying these restrictions.

For a residue with a unique nearest degree, construct a chain exact below and above that degree. The lower ranks are the alternating partial sums $t_p$; the upper ranks are obtained by the corresponding recurrence from the top. These ranks are nonnegative and bounded by the adjacent vector-space dimensions: the binomial dimensions increase on the lower half, and the top recurrence is the same fact after reflection. The remaining central dimension is the positive index multiplicity from the baseline index lemma.

Pair every non-self-dual residue with its reflected residue. An arbitrary chain just constructed on the first residue determines its adjoint chain on the second. The required central degrees are reflected, and the index multiplicities agree. This realizes the prescribed ranks without further constraints.

In the self-dual residue for even $N$, construct the exact lower half and its dual upper half. At the middle degree, choose a hyperbolic paired boundary/complement subspace of dimension $2r$ and its nondegenerate orthogonal complement of dimension $|\chi_a|$. The isotropic-dimension inequality and, when necessary, the even dimension of the alternating complement were verified above. Choose the central maps adjoint to one another. The boundary is isotropic, so the composite through the middle degree is zero.

In the self-dual residue for odd $N$, construct the exact lower tail and its dual upper tail. The remaining endpoint quotient has dimension $t_p$. Give it a symmetric nondegenerate form when $p$ is even, and an alternating form of maximal rank when $p$ is odd. This leaves endpoint cohomology $0$ in the symmetric case and $t_p\bmod2$ in the alternating case. Extend the form by zero on the incoming boundary; the resulting middle map composes to zero with both neighboring maps.

All the graded pairings in this construction have the same dimensions and symmetry types as the exterior top pairing, so a degree-preserving change of basis identifies them with that pairing. The resulting abstract complex has no cohomology outside the closed window for any $(N,q)$.

This establishes the precise limit of the audit: a stronger generic obstruction would have to use polynomial relations or representation-theoretic restrictions specific to the linear family $C\mapsto C\wedge(-)$, rather than merely a Pfaffian parity condition on the self-dual complex.
