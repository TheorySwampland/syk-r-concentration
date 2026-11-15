# Paired quartic noise in parity sectors

Research date: 2026-11-15. Status: the actual coefficient decomposition, Schur identity, and obstructions to an overly uniform conditional estimate are proved as research derivations, pending independent review. The joint average over the actual Schur-complement law remains uncontrolled.

## Exact split by a quartic involution

Fix

\[
P=Q_{\{1,2,3,4\}}=-\gamma_1\gamma_2\gamma_3\gamma_4,
\qquad
\Pi_s=\frac{I+sP}{2},\quad s=\pm1,
\]

inside the positive total-parity block. Put \(q=N-4\), \(M=\binom N4\), and \(d=D/2\). A quartic \(Q_B\) commutes with \(P\) when \(|B\cap\{1,2,3,4\}|\) is even, and anticommutes when that intersection is odd.

The overlap-two quartics have a special property that does not hold for a general commutation-graph partition. If \(Q_B\) has overlap two, then

\[
PQ_B=\varepsilon_B Q_{B'},
\qquad
B'=B\triangle\{1,2,3,4\},
\qquad \varepsilon_B\in\{\pm1\},
\]

and \(B'\) is another quartic. The \(6\binom q2\) overlap-two supports split into \(3\binom q2\) disjoint pairs.

For each pair, the original contribution is

\[
J_BQ_B+J_{B'}Q_{B'}
=
Q_B(J_B+\varepsilon_BJ_{B'}P).
\]

Define

\[
g_{B,s}=\frac{J_B+s\varepsilon_BJ_{B'}}{\sqrt2}.
\]

The two variables \(g_{B,+},g_{B,-}\) are independent standard Gaussians. Different pairs use disjoint original coefficients. Thus the overlap-two noise in the two \(P\) sectors becomes independent after an orthogonal Gaussian coordinate change.

The whole Hamiltonian has the exact block form

\[
H=
\begin{pmatrix}
tI_d+D_++W_+&V\\
V^*&-tI_d+D_-+W_-
\end{pmatrix},
\qquad t=M^{-1/2}J_P.
\tag{1}
\]

Here:

* \(D_\pm\) are the restrictions of the overlap-zero quartics. They share their original Gaussian coefficients.
* \(W_+\) and \(W_-\) are independent overlap-two Gaussian noises.
* \(V\) contains all overlap-one and overlap-three terms.
* The coefficient groups defining \(t\), \(D_\pm\), \(W_+\), \(W_-\), and \(V\) are mutually independent, except for the stated sharing between \(D_+\) and \(D_-\).

The term counts are \(1\), \(\binom q4\), \(6\binom q2\), \(4\binom q3\), and \(4q\), respectively, whose sum is \(M\).

## The sector noise is explicit

The four chosen Majoranas form a two-dimensional chiral spin space in each \(P\) sector. Positive total parity requires the outside \(q\)-Majorana parity to equal the same sign \(s\). Hence

\[
\Pi_s\mathcal H_+
\simeq
\mathbb C^2\otimes\mathcal S_{q,s},
\qquad
\dim\mathcal S_{q,s}=2^{q/2-1}.
\]

Choose the three inside bilinears with supports \(12,13,14\); their restrictions are Pauli matrices \(\sigma_a^{(s)}\), after fixed signs and a unitary basis choice. Let

\[
F_{uv}^{(s)}=(i\gamma_u\gamma_v)|_{\mathcal S_{q,s}},
\qquad 5\le u<v\le N.
\]

Then

\[
W_s=
\sqrt{\frac2M}
\sum_{a=1}^3\sum_{u<v}
g_{a,uv}^{(s)}
\,\sigma_a^{(s)}\otimes F_{uv}^{(s)},
\tag{2}
\]

with all \(g_{a,uv}^{(s)}\) independent. Also \(D_s=I_2\otimes D_{{\rm out},s}\), where \(D_{{\rm out},s}\) is the outside quartic pencil with the inherited coefficients.

Thus the new independent sector noise is a three-component Pauli coupling to a full quadratic Majorana family. It is not an independent scalar potential on either sector: every coefficient in (2) is traceless.

## Schur-complement averaging criterion

Write

\[
B_+=tI+D_++W_+,\qquad
B_-=-tI+D_-+W_-,
\qquad z=E+i\eta.
\]

The diagonal resolvent block is

\[
G_{++}(z)=
\left[B_+-z-V(B_--z)^{-1}V^*\right]^{-1}.
\tag{3}
\]

Condition on every coefficient except those of \(W_+\). The effective Hermitian and positive imaginary parts are

\[
\begin{aligned}
K_+(z)
&=tI+D_+-EI-\operatorname{Re}\Sigma_+(z),\\
Y_+(z)
&=\eta I+\operatorname{Im}\Sigma_+(z),\\
\Sigma_+(z)&=V(B_--z)^{-1}V^*.
\end{aligned}
\]

In particular,

\[
Y_+(z)=
\eta I+
\eta V\left[(B_--E)^2+\eta^2I\right]^{-1}V^*
\ge\eta I.
\tag{4}
\]

The variables \(K_+,Y_+\) are independent of \(W_+\). There is an analogous formula for the negative sector.

Define the sector response

\[
\mathcal R_s(K,Y)
=
\frac1d\mathbb E_{W_s}
\operatorname{Im}\operatorname{Tr}(K+W_s-iY)^{-1}.
\tag{5}
\]

Equations (3)–(5) give the exact full-model identity

\[
\operatorname{Im}\mathbb E\tau(H-z)^{-1}
=
\frac12\sum_{s=\pm}
\mathbb E_{\rm remaining}
\mathcal R_s(K_s(z),Y_s(z)).
\tag{6}
\]

A sufficient new averaging theorem would therefore bound the right side uniformly as \(\eta\downarrow0\), retaining the actual joint distribution of the Hermitian shift and the positive self-energy in (4). Uniformity in \(E\) on an interval would give a Wegner bound there by Stieltjes inversion.

Independence of the two sector noises makes (6) valid. It does not make \(\mathcal R_s\) uniformly bounded for arbitrary \(K,Y\). The latter, stronger assertion is false for the actual noise (2), as shown below.

## What paired noise forces at a critical eigenvector

For a normalized eigenvector \(\psi=(u,v)\), the derivatives in the new independent Gaussian coordinates are

\[
\partial_{J_P}\lambda
=
M^{-1/2}(\|u\|^2-\|v\|^2),
\]

and

\[
\partial_{g^{(s)}_{a,uv}}\lambda
=
\sqrt{\frac2M}
\left\langle
\psi_s,\,
(\sigma_a^{(s)}\otimes F_{uv}^{(s)})\psi_s
\right\rangle.
\tag{7}
\]

Thus the squared gradient from the scalar pivot and paired sector coordinates is exactly

\[
\frac1M(\|u\|^2-\|v\|^2)^2
+
\frac2M
\sum_{s,a,u<v}
\left|
\left\langle
\psi_s,\,
(\sigma_a^{(s)}\otimes F_{uv}^{(s)})\psi_s
\right\rangle
\right|^2.
\tag{8}
\]

At a simple critical zero of the full coefficient pencil, both sector weights equal \(1/2\), and each normalized sector component has every Pauli–bilinear expectation zero. The pairing removes cancellation between the two sectors: the two sets of expectations must vanish separately.

These are real restrictions on a possible critical state. They are not impossible restrictions. The actual sector noise admits pure states with all these expectations zero at every target \(N\ge18\).

## Flat vectors for the actual sector noise

For \(q=14\), index seven coordinates by the nonzero vectors of \(\mathbb F_2^3\). Let \(S\) be the evaluations of homogeneous linear functions on those coordinates. Then \(S\) is the length-seven binary simplex code of dimension three: every nonzero word has weight four, and two distinct nonzero words overlap in two coordinates. In particular \(S\) is self-orthogonal.

Put \(H=S^\perp\), of dimension four. It has no weight-one or weight-two word, because the seven parity-check columns are distinct and nonzero. Define

\[
C_{14}=\{(u,u+v):u\in H,\ v\in S\}.
\tag{9}
\]

This code has dimension seven. The mod-two inner product of two such words is \(u\cdot v'+v\cdot u'+v\cdot v'=0\), so it is even and self-dual. If \(v=0\), a nonzero word has weight \(2|u|\ge6\). If \(v\ne0\), its weight is \(|v|+2|u\setminus\operatorname{supp}v|\ge4\). Thus it has no word of weight two. The all-ones word is obtained by taking \(u=\mathbf1_7\in H\), \(v=0\).

For general \(q=8k-2\), \(k\ge2\), append \(k-2\) copies of the self-dual length-eight code \(\mathrm{RM}(1,3)\). This code consists of affine Boolean functions on \(\mathbb F_2^3\), has dimension four and minimum weight four. The direct sum remains self-dual and has no word of weight two.

The corresponding Majorana stabilizer state \(\chi_s\) can be chosen in either outside parity sector. Because the code has no weight-two word,

\[
\langle\chi_s,i\gamma_u\gamma_v\chi_s\rangle=0
\quad\text{for every }u<v.
\]

For any unit qubit vector \(\alpha\), the legitimate sector vector

\[
\psi_s=\alpha\otimes\chi_s
\]

therefore satisfies

\[
\langle\psi_s,
(\sigma_a^{(s)}\otimes F_{uv}^{(s)})\psi_s\rangle=0
\quad\text{for every }a,u,v.
\tag{10}
\]

The construction and its required distance properties follow directly from the displayed binary inner-product and weight identities. No eigenvalue calculation is used.

## Uniform arbitrary-offset averaging fails

Let \(W\) denote either actual sector noise, and let \(P_\psi=|\psi_s\rangle\langle\psi_s|\). Equation (10) gives

\[
P_\psi W P_\psi=0
\]

for every realization.

Choose a fixed Hermitian \(K_0\) with kernel exactly \(\mathbb C\psi_s\), all other eigenvalues of magnitude at least one, and trace zero. For example, on \(\psi_s^\perp\), take \(d-2\) eigenvalues equal to \(1\) and one equal to \(-(d-2)\). Put \(K_R=RK_0\).

On an event \(\|W\|\le L\) of fixed positive probability, and for \(R>4L\), \(K_R+W\) has one isolated eigenvalue near zero. The scalar Schur complement relative to \(P_\psi\) gives

\[
|\lambda_R|\le\frac{2L^2}{R}.
\]

There is no first-order term because \(P_\psi WP_\psi=0\). At \(\eta_R=2L^2/R\), this eigenvalue contributes at least \(1/(2\eta_R)\) to the imaginary resolvent trace. Therefore

\[
\mathcal R_s(K_R,\eta_R I)\ge c_{d,L}R.
\tag{11}
\]

There is no bound on (5) uniform over arbitrary Hermitian offsets \(K\), even if the offset is required to be traceless and the regulator is scalar.

The offsets in (11) are not asserted to have the actual graded Schur-complement law. The conclusion is that such a law cannot simply be discarded in favor of an arbitrary-offset estimate.

## Uniformity in the matrix regulator also fails

The obstruction persists with \(K=0\) if arbitrary positive matrix regulators are allowed. Set

\[
Y_\eta=\eta P_\psi+\eta^{-1}(I-P_\psi).
\tag{12}
\]

Relative to \(\psi_s\oplus\psi_s^\perp\), write

\[
W=
\begin{pmatrix}
0&w^*\\
w&W_\perp
\end{pmatrix}.
\]

Then

\[
\langle\psi_s,(W-iY_\eta)^{-1}\psi_s\rangle
=
\frac1{-i\eta-w^*(W_\perp-i\eta^{-1}I)^{-1}w}.
\tag{13}
\]

On \(\|W\|\le L\), the correction in the denominator has magnitude at most \(L^2\eta\) and nonnegative imaginary part. Hence the imaginary part of (13) is at least

\[
\frac1{2(1+L^2)^2\eta}.
\]

Since \(\operatorname{Im}(W-iY_\eta)^{-1}\) is positive semidefinite, its trace dominates this matrix element. Thus

\[
\mathcal R_s(0,Y_\eta)\ge c_{d,L}\eta^{-1}.
\tag{14}
\]

This already uses a large-regulator scale \(\eta^{-1}\), which a bounded-coupling Schur self-energy can reach. It still does not constitute an actual-model counterexample: the special regulator and its probability have not been shown to arise from the joint law in (4).

## Remaining paired-noise problem

The pairing supplies actual independent Gaussian noise in the two \(P\) sectors and yields the exact response formula (6). It also turns full criticality into separate sector-flatness constraints, rather than a cancellation between sector expectations.

However, the most direct conditional Wegner lemma—uniform over arbitrary Hermitian shifts and positive matrix regulators—fails for this very sector noise. A valid proof must estimate (5) together with the actual distribution and algebraic relation of \(K_s,Y_s\) in (4). In particular it must account for how rarely a nearly flat sector vector aligns with a weakly damped self-energy direction.

No such joint estimate is established here. Independence of the paired Gaussian coordinates alone does not yet prove finite central density or a quantitative microscopic counting bound.
