# Universal coefficient spectrum and factor support

Date: 2026-10-28. Status: the operator identity, generic-rank limit, and upper torsion-growth statements below are proved by the displayed arguments; independent review remains pending. The strict lower-window vanishing needed for RC is not proved.

The unit [entry](../ENTRY.md) and [exact proposition](../input/39-syk-r-charge-concentration.md) were read in full. This route works with the full universal coefficient complex. It does not replace its matrices by independent generic matrices, and it uses no finite $(q,N)$ rank calculation.

The two delegated calculations are [exact incoming support and dual depth](universal-determinantal-support.md) and [equivariant coefficient persistence](universal-equivariant-syzygy.md). Their role is to retain the actual support and representation constraints when interpreting the spectrum below.

## Universal complex and metric

Let $q\ge3$ be odd, $V=\mathbb C^N$, $A=\Lambda^qV$, and

$$
M=\dim A=\binom Nq,\qquad S=\operatorname{Sym}(A^*),\qquad
C=\sum_{|I|=q}c_Ie_I.
$$

Put

$$
\mathcal H_m^p=
\frac{\ker(C\wedge-:S_m\otimes\Lambda^pV\to S_{m+1}\otimes\Lambda^{p+q}V)}
{C\wedge(S_{m-1}\otimes\Lambda^{p-q}V)}.
\tag{1}
$$

Exterior monomials are orthonormal. Give coefficient monomials the Fischer norm $\|c^\alpha\|^2=\alpha!$. Write $\varepsilon_I=e_I\wedge-$ and $\iota_I=\varepsilon_I^*$. The actual differential and its adjoint are

$$
d=\sum_I c_I\varepsilon_I,\qquad
d^*=\sum_I\partial_I\iota_I.
$$

Each fixed diagonal of physical and coefficient degrees is finite. Since $q$ is odd, $d^2=0$, and finite-dimensional Hodge theory identifies (1) with the kernel of $\Delta=dd^*+d^*d$ in $S_m\otimes\Lambda^pV$.

Normal ordering gives

$$
\boxed{
\Delta_{m,p}=\binom{N-p}{q}\operatorname{id}
+\sum_{I,J}c_J\partial_I\{\varepsilon_J,\iota_I\}.}
\tag{2}
$$

Indeed $\partial_Ic_J=c_J\partial_I+\delta_{IJ}$, and $\sum_I\iota_I\varepsilon_I=\binom{N-p}{q}\operatorname{id}$ on $\Lambda^pV$. Also

$$
\sum_I\varepsilon_I\iota_I=\binom pq\operatorname{id}.
\tag{3}
$$

No claim that the summands in (2) commute is made.

## Exact coherent state quantization

Let $z=(z_I)$ be a unit vector in $\mathbb C^M$, with normalized unitary-invariant measure $d\sigma(z)$ on the unit sphere. Define

$$
k_z(c)=\frac{(\sum_I\overline z_Ic_I)^m}{\sqrt{m!}},\qquad
D_m=\dim S_m=\binom{M+m-1}{m}.
$$

Then $\|k_z\|=1$ and

$$
D_m\int |k_z\rangle\langle k_z|\,d\sigma(z)=\operatorname{id}_{S_m}.
$$

For an operator-valued function $F(z)$ on $\Lambda^pV$, put

$$
\mathsf T_m(F)=D_m\int
|k_z\rangle\langle k_z|\otimes F(z)\,d\sigma(z).
\tag{4}
$$

This is a positive quantization: $F(z)\ge0$ for every z implies $\mathsf T_m(F)\ge0$. The choice of conjugation in $k_z$ fixes the following index convention:

$$
\boxed{
\mathsf T_m(\overline z_Iz_J)
=\frac{c_J\partial_I+\delta_{IJ}}{m+M}.}
\tag{5}
$$

One can verify (5) on coefficient monomials using

$$
\int z^\alpha\overline z^\beta\,d\sigma(z)
=\mathbf1_{\alpha=\beta}\frac{\alpha!}{(M)_{|\alpha|}},
$$

where $(M)_r=M(M+1)\cdots(M+r-1)$. The same integral proves the resolution of the identity in (4).

For the unit coefficient $C_z=\sum_Iz_Ie_I$, let

$$
H_z=(C_z\wedge-)^*(C_z\wedge-)
+(C_z\wedge-)(C_z\wedge-)^*.
$$

It is exactly the finite-dimensional physical Hamiltonian in degree p, with unit coefficient norm. Equations (2), (3), and (5) give the identity

$$
\boxed{
\Delta_{m,p}=(m+M)\mathsf T_m(H_z)-\binom pq\operatorname{id}.}
\tag{6}
$$

Thus universal cohomology is the exact threshold eigenspace

$$
\boxed{
\mathcal H_m^p\cong
\ker\left(\mathsf T_m(H_z)-\frac{\binom pq}{m+M}\operatorname{id}\right).}
\tag{7}
$$

The subtraction in (6) is essential. Pointwise positivity of the physical Hamiltonian alone does not make the right side strictly positive.

If $\alpha(c)$ is a universal harmonic cycle, then $C_z\alpha(z)=0$ for every z. The reproducing-kernel identity gives the exact energy ratio

$$
\boxed{
\frac{\int\|(C_z\wedge-)^*\alpha(z)\|^2\,d\sigma(z)}
{\int\|\alpha(z)\|^2\,d\sigma(z)}
=\frac{\binom pq}{m+M}.}
\tag{8}
$$

Here $\|\alpha\|^2=(M)_m\int\|\alpha(z)\|^2d\sigma(z)$. This is a full-coefficient identity, not a replacement of the universal complex by one typical coefficient.

## Generic rank is threshold density

The graded module $\mathcal H^p=\bigoplus_m\mathcal H_m^p$ is finite over S. Localization is exact, so its rank over S is the actual generic cohomology dimension $h_{N,q}^{p,\mathrm{gen}}$.

For a finite graded module over the polynomial ring in M variables, a free-rank presentation and a torsion quotient give

$$
\dim\mathcal H_m^p
=h_{N,q}^{p,\mathrm{gen}}\frac{m^{M-1}}{(M-1)!}
+O(m^{M-2}).
$$

Combining this with (7) yields

$$
\boxed{
h_{N,q}^{p,\mathrm{gen}}
=\lim_{m\to\infty}\frac{1}{D_m}
\dim\ker\left(\mathsf T_m(H_z)-\frac{\binom pq}{m+M}\operatorname{id}\right).}
\tag{9}
$$

Consequently generic RC is a statement about the asymptotic multiplicity of the threshold, not generally about absence of that threshold in every coefficient degree. Torsion contributes only to the lower-order term in (9), but may contribute nonzero threshold states in arbitrarily large degrees.

## An actual infinite torsion family

Assume $N\ge2q$ and take physical degree $p=N-1$. For each site i, let

$$
S_i=\mathbb C[c_I:i\in I],\qquad
a=\dim(S_i)_1=\binom{N-1}{q-1}.
$$

For every $F\in(S_i)_m$, the vector

$$
\alpha=F(c)e_{[N]\setminus\{i\}}
\tag{10}
$$

is universally harmonic. The outgoing differential vanishes by exterior degree. Every coefficient derivative that can act on F is indexed by an I containing i, so $\iota_I e_{[N]\setminus\{i\}}=0$ and $d^*\alpha=0$ as well. Different i give orthogonal exterior components. Therefore

$$
\boxed{
\dim\mathcal H_m^{N-1}\ge
N\binom{a+m-1}{m}\qquad(m\ge0).}
\tag{11}
$$

Nevertheless $h_{N,q}^{N-1,\mathrm{gen}}=0$. To prove this, choose C as the sum of volume forms on two disjoint q-planes. Multiplication $v\mapsto Cv$ is injective: the components of v in the two q-planes and in their complement appear in distinct exterior multidegrees. Injection is open, so generic $H_C^1=0$. Top-wedge duality gives generic $H_C^{N-1}=0$.

Thus (11) is actual universal torsion, not a generic counterexample. In particular, a full-spectrum strict threshold gap would be false in this degree even though generic vanishing holds.

## Exact support and growth of the torsion

Let

$$
Z_1=\{C\in\Lambda^qV:\text{some nonzero }v\in V\text{ satisfies }vC=0\}.
$$

The [incoming support calculation](universal-determinantal-support.md) proves that this is the irreducible linear-factor variety and that

$$
\dim Z_1=a+N-1=:d_Z,\qquad
\operatorname{codim}Z_1=\binom{N-1}{q}-N+1=:c.
\tag{12}
$$

The universal upper module is, up to its fixed determinant character, the cokernel of the transpose of the incoming matrix $C:V\to\Lambda^{q+1}V$. Its support is therefore exactly $Z_1$. At the generic point of $Z_1$, the regular-parameter normal form in the cited calculation makes this cokernel the residue field. Hence its generic multiplicity along $Z_1$ is one. Any further components have smaller support dimension.

Let $\deg Z_1$ denote the degree of the projectivized factor variety. The Hilbert multiplicity theorem now gives the exact leading growth

$$
\boxed{
\dim\mathcal H_m^{N-1}
=\frac{\deg Z_1}{(d_Z-1)!}m^{d_Z-1}
+O(m^{d_Z-2}).}
\tag{13}
$$

The degree in (13) also has an explicit coefficient formula. On $\mathbb P(V)$, let $\mathcal L=\mathcal O(-1)$ and $\mathcal Q=V/\mathcal L$. The factor incidence is the projective bundle of

$$
\mathcal W=\mathcal L\otimes\Lambda^{q-1}\mathcal Q,
\qquad\operatorname{rank}\mathcal W=a.
$$

Its map to $\mathbb P(\Lambda^qV)$ is generically one-to-one because a generic factor form has exactly one common exterior line. The tautological hyperplane class agrees with the coefficient hyperplane class. Therefore the projective-bundle formula gives $\deg Z_1=\int_{\mathbb P(V)}s_{N-1}(\mathcal W)$.

In the Grothendieck group, the exterior Euler sequence gives

$$
[\mathcal W]
=\sum_{j=0}^{q-1}(-1)^j\binom N{q-1-j}[\mathcal O(-j-1)].
$$

Taking total Chern classes and then the Segre inverse yields

$$
\boxed{
\deg Z_1=[t^{N-1}]
\prod_{i=1}^q(1-it)^{(-1)^i\binom N{q-i}}.}
\tag{14}
$$

Equations (9), (12), and (13) show that this nonzero threshold multiplicity has normalized density of exact order $m^{-c}$. It disappears from the generic rank while remaining large in absolute dimension. This is a quantitative actual-family example of the distinction needed in a spectral proof.

## A pointwise gap cannot be uniform

For every $1\le p\le N-1$, choose a decomposable unit coefficient $C_0=e_I$ and a degree-p monomial $e_J$ with

$$
1\le|I\cap J|\le q-1.
$$

Such a J exists throughout this range. Both exterior multiplication and contraction by $C_0$ kill $e_J$, so $H_{C_0}e_J=0$. Thus no strictly positive lower bound for $H_z$ can hold on the whole coefficient sphere.

There is also a quantized upper bound. The coherent trial vector $k_{C_0}\otimes e_J$ satisfies

$$
\langle k_{C_0}\otimes e_J,\Delta_{m,p}(k_{C_0}\otimes e_J)\rangle
=\binom{N-p}{q}.
$$

This follows from (2), since the coherent expectation of its normally ordered part is $mH_{C_0}$. Hence

$$
\boxed{
\lambda_{\min}(\mathsf T_m(H_z))
\le\frac{\binom{N-p}{q}+\binom pq}{m+M}.}
\tag{15}
$$

The useful scale is therefore $1/m$. Equation (15) does not rule out the strictly larger-than-threshold estimate needed in a torsionfree degree; it rules out replacing that estimate by a fixed positive symbol gap.

## First wall and representation persistence

At $p=q+1$, $N\ge2q$, the incoming cokernel and the universal homology module are reflexive, as proved from the exact incoming rank locus in [the support note](universal-determinantal-support.md). In this particular degree, generic vanishing is therefore equivalent to vanishing of every coefficient-degree module. At $N=3q+3$, a nonzero threshold eigenspace in any degree would already be a generic RC defect. The upper torsion example above does not apply to that torsionfree statement.

The [equivariant persistence theorem](universal-equivariant-syzygy.md) adds a necessary condition on any such defect. In the determinant-dual matching description, a width-admissible constituent $\lambda$ at coefficient degree m forces constituents

$$
\lambda\sqcup(q^k),\qquad k\ge0,
$$

with nondecreasing multiplicities. At the first wall these insertions leave the first-row width unchanged. Thus a prospective counterexample cannot be isolated in one coefficient degree; it forces an entire bounded-width ray.

The same note computes the exact mixed Casimir on the coefficient Cartan channel and identifies other coefficient channels feeding the same total representation. Positivity of one Cartan channel alone is insufficient. The full all-degree threshold analysis or a support theorem controlling its generic density remains unresolved.

## Continuation boundary

The new completed statements are the exact coherent-state identity (6), the threshold-density formula (9), the explicit infinite torsion family (11), its precise support and leading growth (13)--(14), and the actual incoming support/depth and representation-persistence theorems in the companion notes.

Neither generic rank openness, a Buchsbaum–Rim expected-height hypothesis that fails for the incoming matrix, nor a coefficient-uniform positive Hamiltonian gap supplies the required first-wall vanishing. A useful continuation must exploit correlations between all coefficient channels, or derive the needed $1/m$ threshold separation in the actual torsionfree degree. No new complete RC range, universal vanishing theorem, or counterexample is claimed.
