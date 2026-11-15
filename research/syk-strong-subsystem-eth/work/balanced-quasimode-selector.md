# A balanced quasimode selector

Status: complete consequence of the existing quantitative iid quasimode theorem, awaiting independent review. A rank-\(N\) joint state satisfies the exact marginal, parity, and central-support constraints of the common-envelope lift while having vanishing Majorana overlap and commutator norm \(O(N^{-1/2}(\log N)^{-c})\), for every fixed \(c<1\). This is an obstruction to a robust replacement of exact stationarity, not a counterexample involving exact eigenstates.

The [entry](../ENTRY.md) was reread in full. This note uses the quantitative theorem in [quasimode-multiplicity.md](quasimode-multiplicity.md) without rerunning or independently reviewing it. The lifted selector and its exact-eigenstate meaning are established in [selector-majorana-lift.md](selector-majorana-lift.md).

## Result

Use

$$
V(e_a\otimes\psi)=\gamma_a\psi,
\qquad
\widehat H=I_N\otimes H,
\qquad
B=\mathbf1_{[-1,1]}(H).
$$

Fix \(0<c<1\). For the actual iid quartic model, with probability tending to one there exists a density operator \(\rho_N\) on \(\mathbb C^N\otimes\mathscr H\) with

$$
\operatorname{rank}\rho_N=N,
\qquad
\operatorname{Tr}_{\mathscr H}\rho_N=I_N/N,
\qquad
\rho_N=(I_N\otimes B)\rho_N(I_N\otimes B),
\qquad
[\rho_N,I_N\otimes P]=0,
\tag{1}
$$

such that

$$
\boxed{
\operatorname{Tr}(\rho_N V^*V)=o_{\Pr}(1),
\qquad
\|[\widehat H,\rho_N]\|_1
\le\frac{C_c}{\sqrt N(\log N)^c}.
}
\tag{2}
$$

All spinor components can be chosen in positive parity. Thus the obstruction does not require coherence between the paired parity sectors.

The exact overlap criterion from the lift would require

$$
\operatorname{Tr}(\rho V^*V)\ge1-o(1)
$$

when the commutator in (2) is exactly zero. Equations (1)–(2) show that its other constraints and a small trace-norm commutator do not suffice at the stated scale.

## Construction without a growing union bound

Choose the deterministic orthonormal complex label basis

$$
z_{r,\pm}=\frac{e_{2r-1}\pm i e_{2r}}{\sqrt2},
\qquad 1\le r\le N/2.
\tag{3}
$$

For a complex vector \(z\), write \(\gamma(z)=\sum_a z_a\gamma_a\). Every vector in (3) is isotropic and has norm one, so

$$
\|\gamma(z)\|=\sqrt2.
\tag{4}
$$

Fix a central interval \(J\) with closure in \((-1,1)\), and let \(g_J>0\) be its distance from the band boundary. The quantitative quasimode theorem, applied at \(m=1\), supplies for each prescribed label \(z\) a positive-parity unit vector \(\psi_z\) and center \(e_z\in J\) with

$$
\gamma(z)\psi_z=0,
\qquad
\|(H-e_z)\psi_z\|\le
\delta_N:=\frac{C_{c,J}}{\sqrt N(\log N)^c},
\tag{5}
$$

on an event of probability \(1-p_N\), where \(p_N\to0\). The same probability bound applies to every prescribed label. Indeed each label is the image of \((e_1+ie_2)/\sqrt2\) under an \(SO(N)\) rotation, including the minus sign in (3), by compensating orientation on unused coordinates. The spin lift preserves positive parity, and the iid quartic law is rotation invariant.

The events for the \(N\) labels need not be independent, and their simultaneous success is not claimed. Let \(F_N\) be the fraction of failed labels. Linearity of expectation gives

$$
\mathbb EF_N\le p_N,
\qquad F_N\xrightarrow{\Pr}0.
\tag{6}
$$

For a successful label project to the exact central band and normalize:

$$
q_z=\|(I-B)\psi_z\|^2\le\delta_N^2/g_J^2,
\qquad
\chi_z=\frac{B\psi_z}{\sqrt{1-q_z}}.
$$

The energy residual and annihilation defect satisfy

$$
\|(H-e_z)\chi_z\|
\le\frac{\delta_N}{\sqrt{1-q_z}},
\qquad
\|\gamma(z)\chi_z\|^2
\le\frac{2q_z}{1-q_z}.
\tag{7}
$$

The second inequality uses \(\gamma(z)\psi_z=0\), so \(\gamma(z)B\psi_z=-\gamma(z)(I-B)\psi_z\), followed by (4).

For every failed label choose one arbitrary normalized positive-parity exact central eigenstate as \(\chi_z\). This fallback exists with probability tending to one by the known central-band mass result. It has zero commutator residual and obeys \(\|\gamma(z)\chi_z\|^2\le2\). Define

$$
\rho_N=\frac1N\sum_{z\text{ in }(3)}
|z\rangle\langle z|\otimes|\chi_z\rangle\langle\chi_z|.
\tag{8}
$$

The orthonormal label basis proves every assertion in (1), including rank exactly \(N\). It also gives

$$
\operatorname{Tr}(\rho_N V^*V)
=\frac1N\sum_z\|\gamma(z)\chi_z\|^2
\le2F_N+\frac{2\delta_N^2}{g_J^2-\delta_N^2}
\xrightarrow{\Pr}0.
\tag{9}
$$

For any normalized \(\chi\),

$$
\|[H,|\chi\rangle\langle\chi|]\|_1
=2\sqrt{\langle H^2\rangle_\chi-\langle H\rangle_\chi^2}
\le2\|(H-e)\chi\|.
\tag{10}
$$

The commutator of (8) is block diagonal in the label basis, so its trace norm is the average of the block trace norms. The failed blocks contribute zero. Equations (7) and (10) therefore give

$$
\|[\widehat H,\rho_N]\|_1
\le\frac{2\delta_N}{\sqrt{1-\delta_N^2/g_J^2}},
\tag{11}
$$

which proves (2). Measurable choices can be inherited from the quasimode construction and spectral calculus; no simultaneous probability estimate stronger than (6) is required.

## Cost of a commutator certificate

The construction yields a quantitative requirement for a natural gap-free dual argument. Put \(\widehat B=I_N\otimes B\). Suppose that, for a realized Hamiltonian, Hermitian operators \(K\) on the joint space and \(L\) on the label space satisfy \(\operatorname{Tr}L=0\), and

$$
\widehat B V^*V\widehat B
\succeq
(1-\varepsilon)\widehat B
+i[\widehat H,K]
+\widehat B(L\otimes I)\widehat B.
\tag{12}
$$

Here \(K=\widehat B K\widehat B\) may be assumed when the inequality is stated only on the central support. For an exactly stationary admissible selector, the last two terms have zero trace expectation, so (12) would prove an overlap lower bound \(1-\varepsilon\).

For the approximate selector (8), the \(L\) term still vanishes exactly by its marginal, while

$$
\left|\operatorname{Tr}\rho_N i[\widehat H,K]\right|
\le\|K\|\,\|[\rho_N,\widehat H]\|_1.
$$

Consequently any certificate (12), including one chosen adaptively from the full disorder, obeys

$$
\boxed{
\|K\|
\ge
\frac{1-\varepsilon-\operatorname{Tr}(\rho_NV^*V)}
{\|[\rho_N,\widehat H]\|_1}.
}
\tag{13}
$$

If the denominator vanishes while the numerator is positive, no such certificate exists. For every fixed \(\varepsilon_0<1\), any certificate with \(\varepsilon\le\varepsilon_0\) must therefore satisfy, with probability tending to one,

$$
\boxed{
\|K\|\ge c_{c,J,\varepsilon_0}\sqrt N(\log N)^c,
\qquad 0<c<1.
}
\tag{14}
$$

The conclusion allows arbitrary coefficient dependence of \(K\) and \(L\). Additional terms whose expectation vanishes from exact band support or parity commutation do not change the argument. The same lower bound applies to a robust scalar inequality

$$
\operatorname{Tr}(\rho V^*V)
\ge1-\varepsilon-C_N\|[\widehat H,\rho]\|_1
$$

claimed for every state with the other constraints in (1).

No bound at the logarithmic endpoint \(c=1\) is asserted. A growing multiplier remains possible, and (14) does not rule out a certificate that uses the exact commutator constraint with adequate quantitative strength.

## Choosing thermal exact-energy support

The good vectors in (8) can be chosen using [thermal-support-quasimode.md](thermal-support-quasimode.md), while retaining the same \(\delta_N\) and failed-fraction argument. Fix \(0<a<1/4\) and put \(\epsilon_N=N^{-a}\). For each label define the bilinear involution

$$
A_z=I-\gamma(z)^*\gamma(z).
\tag{15}
$$

For the first plus label this is \(Z_1\); every other \(A_z\) is a spin rotation of this observable. The cited theorem supplies a central quasimode \(\chi_z\) with

$$
\langle\chi_z,A_z\chi_z\rangle\ge1-C\delta_N^2,
\qquad
\chi_z\in\operatorname{Ran}
\sum_{\substack{j:\ E_j\in[-1,1]\\
|\langle\psi_j,A_z\psi_j\rangle|\le\epsilon_N}}P_j.
\tag{16}
$$

It also gives the same residual bound. Thus the earlier good-label overlap estimate holds without a further projection. Rotation invariance gives one common failure probability tending to zero for these stronger choices, so (6) still applies.

Let \(\mathcal D_H\) denote exact energy dephasing in the selected parity sector, and set

$$
\bar\rho_N=(\mathrm{id}\otimes\mathcal D_H)(\rho_N).
$$

For each good label, (16) implies

$$
\left|
\operatorname{Tr}\!\left(
\mathcal D_H(P_{\chi_z})\gamma(z)^*\gamma(z)
\right)-1
\right|\le\epsilon_N.
$$

Each failed block is already an exact eigenstate, and its overlap lies in \([0,2]\). Therefore

$$
\boxed{
\operatorname{Tr}(\rho_NV^*V)=o_{\Pr}(1),
\qquad
\left|\operatorname{Tr}(\bar\rho_NV^*V)-1\right|
\le\epsilon_N+F_N=o_{\Pr}(1).
}
\tag{17}
$$

The dephased state satisfies all exact selector constraints. Its overlap is the thermal benchmark, so the coherent low-overlap construction remains compatible with ETH even on the exact states it actually uses.

This is also an order-one trace-distance effect, despite the small commutator in (2). The label-conditioned observable

$$
\mathcal A=\sum_z|z\rangle\langle z|\otimes A_z
$$

has norm one. Both states are diagonal in this label basis, and their \(\mathcal A\) expectation difference is the difference between the two overlaps in (17). Hence

$$
\boxed{\|\rho_N-\bar\rho_N\|_1\ge1-o_{\Pr}(1).}
\tag{18}
$$

Thus a small commutator at the proved scale controls neither proximity to exact energy dephasing nor the change of the balanced-selector overlap under that dephasing. No statement of discontinuity for the fixed-\(N\) dephasing channel is intended.

## Remaining distinction

This gives an actual iid mechanism compatible with the polynomial rank reduction: balanced label directions can all be assigned polarized central quasimodes, with a vanishing fraction handled by exact central eigenstates. Their joint state nearly commutes with the Hamiltonian but has vanishing overlap, whereas the desired exact selector lower bound is one. The original strong ETH problem therefore still requires an estimate that uses exact stationarity more strongly than a uniformly bounded commutator penalty. No bound on the balanced exact-selector overlap has been proved here.
