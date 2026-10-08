# A uniform bound on the highest-source middle kernel

Date: 2026-10-08. Author: /root/generic_rc_independent_reset. Contributor: /root/generic_rc_independent_reset/three_hole_geometry. Status: complete contributor derivation; full middle exactness remains open.

Let \(q\ge3\) be odd, \(V=\operatorname{Sym}^{3q}\mathbb C^2\), and \(N=3q+1\). Use the normalized four-dimensional component \(L_q\subset\Lambda^qV\) and smooth coefficient \(C_q\) constructed in the [lower-component candidate source](three-quasihole-low-spin-candidate.md). The unique highest source representation in \(\Lambda^qV\) is
\[
M_q\cong\operatorname{Sym}^{A}\mathbb C^2,\qquad
A=q(2q+1),\qquad
\alpha_0=v_0\wedge\cdots\wedge v_{q-1}.
\tag{1}
\]
Here \(v_j=X^{3q-j}Y^j\), and \(\alpha_0\) is its highest vector.

This note proves the actual uniform bound
\[
\dim\ker\bigl(C\wedge-:M_q\longrightarrow\Lambda^{2q}V\bigr)\le3
\quad\text{for every }0\ne C\in L_q.
\tag{2}
\]
For the smooth coefficient \(C_q\), this kernel is zero at \(q=3,5\). The incoming line \(\mathbb CC\) lies in \(L_q\cong\operatorname{Sym}^3\), so it has zero intersection with \(M_q\). Thus (2) bounds actual nonboundary cycles on this source component. It does not bound the whole \(H_C^q\), control the remaining source components, or add generic RC coverage.

## Channel

Restrict the literal exterior product to
\[
\mu:L_q\otimes M_q\longrightarrow\Lambda^{2q}V.
\]
There are four distinct source channels:
\[
L_q\otimes M_q
\cong\bigoplus_{r=0}^3\operatorname{Sym}^{A+3-2r}\mathbb C^2.
\tag{3}
\]
A channel is active when its restriction under \(\mu\) is nonzero. The central uniform assertion proved below is that the active set is never empty.

For fixed nonzero \(C\), an active channel is a nonzero multiplicity vector tensored with the order-\(r\) binary transvectant by the corresponding cubic. In an affine chart its leading differential term is
\[
(3)_r\,p(z)\frac{d^r}{dz^r},
\qquad (3)_r=3\cdot2\cdots(3-r+1),
\tag{4}
\]
with \(p\ne0\); channel zero is ordinary multiplication. Near a point where \(p\ne0\), an order-\(r\) homogeneous differential equation has at most \(r\) independent solutions. Its polynomial solution space therefore has dimension at most \(r\le3\). Any active channel gives (2), or equivalently rank at least \(A-2\).

For smooth cubics, the [smooth cubic channel criterion](smooth-cubic-channel-injectivity.md) gives more: a Cartan channel, any two active non-Cartan channels, or an active first channel with \(3\nmid A\) implies injection on \(M_q\). That source proves the complete active-set kernel table. Nonemptiness alone allows a kernel of dimension one, two, or three, so it is not being promoted to exactness.

## Actual coefficient projection

Write \(R=\mathbb C[z_1,\ldots,z_q]^{S_q}\), \(e_q=\prod_i z_i\), and \(\Delta_q=\prod_{i<j}(z_j-z_i)\). A three-quasihole form is \(C_P=\Delta_q^3P\) with \(\deg_{z_i}P\le3\). Exterior multiplication \(C_P\wedge\alpha_0\) vanishes precisely when every Slater coefficient of \(C_P\) supported on indices at least \(q\) vanishes.

Expand the symmetric polynomial \(\Delta_q^2P\) in Schur polynomials. The alternant \(\Delta_qs_\lambda\) has increasing indices
\[
a_i=i-1+\lambda_{q+1-i}.
\]
Thus the required coefficients are exactly
\[
c_\nu(P)=[s_{(q^q)+\nu}]\,\Delta_q^2P,
\qquad \nu\text{ a partition of length at most }q.
\tag{5}
\]
Coefficients whose indices exceed \(3q\) are already zero by the separate-degree bound. Consequently all partitions in (5) can be used without an additional cutoff.

Define
\[
\mathcal D_2(z)=\prod_{i\ne j}(1-z_i/z_j)^2
=\frac{\Delta_q(z)^4}{e_q(z)^{2(q-1)}},
\qquad
\langle f,g\rangle_2=\operatorname{CT}\bigl(\mathcal D_2(z)f(z)g(z^{-1})\bigr).
\tag{6}
\]
Schur orthogonality on the torus gives the exact identity
\[
\begin{aligned}
c_\nu(P)
&=\frac1{q!}\operatorname{CT}\left[
\Delta_q(z)^2P(z)\,
s_{(q^q)+\nu}(z^{-1})\,
\Delta_q(z)\Delta_q(z^{-1})\right]\\
&=\frac{(-1)^{\binom q2}}{q!}
\operatorname{CT}\left[
\mathcal D_2(z)\frac{P(z)}{e_q(z)}s_\nu(z^{-1})\right]\\
&=\frac{(-1)^{\binom q2}}{q!}\langle P,e_qs_\nu\rangle_2.
\end{aligned}
\tag{7}
\]
Here \(\Delta_q(z^{-1})=(-1)^{\binom q2}\Delta_q(z)e_q^{-(q-1)}\). Since the \(s_\nu\) form a basis of \(R\), this proves
\[
C_P\wedge\alpha_0=0
\quad\Longleftrightarrow\quad
P\perp_{\langle\, ,\,\rangle_2} e_qR.
\tag{8}
\]
This is an identity for the actual exterior coefficients; no generic-rank premise enters.

## Transfer to the Dunkl product

Use the plus-sign Dunkl operators at \(\kappa=2\):
\[
T_i=\partial_i+2\sum_{j\ne i}\frac{1-s_{ij}}{z_i-z_j},
\qquad
B_2(f,g)=(f(T)g)(0).
\tag{9}
\]
The monic Jack basis \(J_\lambda\), with inverse Jack parameter \(\kappa=2\), is orthogonal for the torus form (6). This standard torus orthogonality is stated, with the reciprocal parameter \(\alpha=1/2\), in [Sahi, Introduction](https://arxiv.org/html/q-alg/9608013). The combinatorial pairing also discussed there is not being identified with \(B_2\).

For clarity, Fischer orthogonality follows separately. The commuting Cherednik operators and their Sekiguchi product are
\[
\mathcal C_i=z_iT_i+2\sum_{j>i}s_{ij},\qquad
\mathcal S(u)=\prod_i(u+\mathcal C_i),\qquad
\mathcal S(u)J_\lambda
=\prod_i\bigl(u+\lambda_i+2(q-i)\bigr)J_\lambda.
\tag{10}
\]
These definitions, commutativity, and eigenvalues are given in [Feigin–Jimbo–Miwa–Mukhin, §2.1, equations (2.1)–(2.7)](https://arxiv.org/html/math/0112127#S2.SS1). Under \(B_2\), multiplication by \(z_i\) and \(T_i\) are adjoints, and reflections are self-adjoint. Thus every \(\mathcal C_i\), and hence \(\mathcal S(u)\), is self-adjoint. The numbers \(\lambda_i+2(q-i)\) are strictly decreasing, so their multiset determines \(\lambda\). Distinct Jack polynomials therefore have distinct eigenvalue polynomials in (10) and are \(B_2\)-orthogonal.

Both forms have nonzero Jack norms. For the torus form, use its positive Hermitian realization and the real coefficients of \(J_\lambda\). For the Fischer form, \(\kappa=2\) is regular: on homogeneous polynomials of degree \(d>0\),
\[
\sum_i z_iT_i=d+2\sum_{i<j}(1-s_{ij})
\tag{11}
\]
is positive definite under an \(S_q\)-invariant Hermitian inner product. Thus no nonzero such polynomial is killed by all \(T_i\). Regularity gives nondegeneracy of \(B_2\), including its symmetric restriction, by the argument in §2 of the accepted [contravariant ideal-descent source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md). Orthogonality then makes every Jack norm nonzero.

Finally,
\[
e_qJ_\lambda=J_{\lambda+(1^q)}.
\tag{12}
\]
For example, \(\mathcal C_i e_q=e_q(\mathcal C_i+1)\) proves the shifted eigenvalue statement, and monicity identifies the polynomial. Hence \(e_qR\) is the span of exactly those \(J_\lambda\) with \(\lambda_q\ge1\). Its orthogonal complement is the same for both forms. By the Fischer adjoint relation, (8) becomes
\[
\boxed{\quad
C_P\wedge\alpha_0=0
\quad\Longleftrightarrow\quad
e_q(T_1,\ldots,T_q)P=0.
\quad}
\tag{13}
\]
This transfer uses positive coupling two, not the negative coupling of the adjacent Laughlin proof.

## Uniform nonvanishing

Suppose all four channels in (3) vanished. Then \(C_P\wedge\alpha_0=0\) for every parameter \(P\) in the nonzero copy of \(\operatorname{Sym}^3\) defining \(L_q\). By (13), its entire parameter space \(K\subset R\) is killed by \(e_q(T)\). The same parameter space is stable under the physical lowering operator
\[
F_3=3e_1-\sum_i z_i^2\partial_i.
\tag{14}
\]
Theorem 1 of the accepted contravariant ideal-descent source applies to \(K\), with \(D=3\), \(\kappa=2\). Regularity was checked in (11), and all its required coefficients \(D+\kappa j=3+2j\), \(0\le j<q\), are nonzero. The theorem forces \(K=0\), a contradiction. At least one channel is active, proving the uniform bound (2).

The same argument gives a slightly broader statement: no nonzero form in the full three-quasihole family annihilates the entire \(M_q\). Indeed, the forms that do so constitute an \(SL_2\)-stable subspace of that family, hence an \(F_3\)-stable parameter space to which (13) and ideal descent apply. This means that each nonzero form has some nonzero product with \(M_q\); it does not make that fixed-form map injective.

## Actual Cartan channel at \(q=3\)

Use the orbit-average polarization
\[
\Phi_q(u_{j_1}\cdots u_{j_q})
=\frac1{q!}\sum_{\sigma\in S_q}\prod_i z_i^{j_{\sigma(i)}}.
\]
At \(q=3\), the highest parameter is
\[
T=u_0^2u_3-3u_0u_1u_2+2u_1^3,\qquad
C_+=\Delta_3^3\Phi_3(T).
\]
Its coefficient on \((3,4,5)\) is \(-56\). The three polarization terms give:

| Exponent multiset | Coefficient in \(T\) | Orbit size | Raw \(\Delta_3^3\) sum | Contribution |
| --- | ---: | ---: | ---: | ---: |
| \((0,0,3)\) | \(1\) | \(3\) | \(-24\) | \(-8\) |
| \((0,1,2)\) | \(-3\) | \(6\) | \(36\) | \(-18\) |
| \((1,1,1)\) | \(2\) | \(1\) | \(-15\) | \(-30\) |

One can verify these entries directly from
\[
[z_1^a z_2^b z_3^c]\Delta_3^3
=(-1)^{a+b-3}\sum_j(-1)^j
\binom3j\binom3{a-j}\binom3{b-3+j},
\qquad a+b+c=9,
\tag{15}
\]
with out-of-range binomial coefficients zero. The tuple \((3,4,5)\) is disjoint from \(\alpha_0=v_0\wedge v_1\wedge v_2\), so \(C_+\wedge\alpha_0\ne0\). This is the highest vector of the Cartan channel. That channel is therefore active, and the fixed smooth \(C_3\) map injects on the entire \(M_3\cong\operatorname{Sym}^{21}\), of dimension \(22\).

## Actual first channel at \(q=5\)

Here \(A=55\). The target \(\Lambda^{10}\operatorname{Sym}^{15}\) has highest weight \(60\), and its weight-\(58\) space is one-dimensional, entirely the lowering of that highest line. It has no highest vector of weight \(58=A+3\), so the Cartan channel is zero.

The highest parameter is \(h_5=u_0D\), where
\[
D=u_0^2u_3^2-6u_0u_1u_2u_3+4u_0u_2^3
+4u_1^3u_3-3u_1^2u_2^2,\qquad
C_+=\Delta_5^3\Phi_5(u_0D).
\]
The single coefficient needed for the next channel is
\[
[v_4\wedge v_6\wedge v_7\wedge v_8\wedge v_{11}]C_+
=\frac{2187}{10}\ne0.
\tag{16}
\]
For target \(\mathbf a=(4,6,7,8,11)\), its normalized calculation is:

| Exponent multiset \(\lambda\) | Coefficient in \(u_0D\) | Orbit size | Raw \(\Delta_5^3\) sum | Contribution |
| --- | ---: | ---: | ---: | ---: |
| \((0,0,0,3,3)\) | \(1\) | \(10\) | \(783\) | \(783/10\) |
| \((0,0,1,2,3)\) | \(-6\) | \(60\) | \(-1854\) | \(927/5\) |
| \((0,0,2,2,2)\) | \(4\) | \(10\) | \(-216\) | \(-432/5\) |
| \((0,1,1,1,3)\) | \(4\) | \(20\) | \(576\) | \(576/5\) |
| \((0,1,1,2,2)\) | \(-3\) | \(30\) | \(738\) | \(-369/5\) |

The raw integer in each row is
\[
\sum_{\beta\in\operatorname{Orb}(\lambda)}
\sum_{\substack{\sigma,\tau\in S_5\\
\rho=\mathbf a-\beta-\sigma-\tau\in S_5}}
\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)\operatorname{sgn}(\rho),
\tag{17}
\]
where permutations mean exponent vectors of \(0,1,2,3,4\). This is the determinant expansion of \(\Delta_5^3\). An independent expansion of the ten factors \((z_j-z_i)^3\) gives the same five integer sums. Thus (16) is a single exact coefficient evaluation, not a rank or parameter scan.

To identify its channel, let \(Fv_j=(15-j)v_{j+1}\) and put
\[
\alpha_1=\frac{F\alpha_0}{55}
=\frac15v_0\wedge v_1\wedge v_2\wedge v_3\wedge v_5,
\qquad c_1=\frac{FC_+}{3}.
\]
The first-channel highest tensor is \(C_+\otimes\alpha_1-c_1\otimes\alpha_0\). Since the Cartan product \(C_+\wedge\alpha_0\) vanishes, its lowering gives
\[
(FC_+)\wedge\alpha_0=-C_+\wedge(F\alpha_0).
\]
Therefore its actual image is
\[
\beta_1=C_+\wedge\alpha_1-c_1\wedge\alpha_0
=\frac{58}{3}C_+\wedge\alpha_1\ne0,
\tag{18}
\]
where nonvanishing follows from (16), whose indices are disjoint from those of \(\alpha_1\). The first channel is active. Since \(3\nmid55\), the smooth cubic channel criterion proves injection of \(C_5\wedge-\) on the whole \(M_5\cong\operatorname{Sym}^{55}\), of dimension \(56\).

## Scope

The uniform contribution is the exact coefficient-to-Dunkl kernel transfer (13), nonemptiness of the actual channel set, and the highest-source kernel bound (2). The two targeted coefficients identify an injective channel at \(q=3,5\). No other \(q\), coefficient choice, or matrix rank was trialed.

Uniform injectivity on \(M_q\) still requires stronger information about which channels are active. Even that would leave the other source representations in \(\Lambda^qV\) untreated. The actual incoming line has been retained throughout and lies outside \(M_q\); no conclusion here proves the desired full identity \(\ker m_C^q=\mathbb CC\).

The contributor independently checked the coefficient-to-Dunkl transfer, the positive-parameter descent, the uniform bound, and the two channel identifications. The \(q=5\) coefficient was independently evaluated by factor expansion and determinant convolution. The general transvectant criterion is imported from the separate root-authored source linked above.
