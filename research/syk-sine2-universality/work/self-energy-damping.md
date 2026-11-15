# Gaussian coupling and self-energy damping

Date: 2026-11-15. Status: exact Gram identities, negative moments, and simultaneous cavity-basis estimates are derived, pending independent review. They do not yet control a vector selected by the full Schur complement.

## Actual coefficient split

Use the [paired-sector decomposition](paired-quartic-averaging.md), with

\[
S=\{1,2,3,4\},\qquad P=Q_S,\qquad q=N-4,
\qquad M=\binom N4,\qquad d=D/2=2^{q/2}.
\]

Inside the positive total-parity block,

\[
H=\begin{pmatrix}B_+&V\\V^*&B_-\end{pmatrix}.
\]

The off-diagonal Gaussian coefficients are exactly the quartics with odd intersection with \(S\). They are independent of both diagonal blocks. Each has coefficient variance \(1/M\).

All vector estimates below require independence from the explicitly selected Gaussian coefficient family. A vector may depend on every other coefficient, including the opposite diagonal block. This conditioning convention is essential.

## Sector-flat vectors give \(4q\) orthogonal error directions

For \(a\in S\) and \(u\notin S\), set

\[
R_{a,u}=Q_{(S\setminus\{a\})\cup\{u\}}.
\]

These are the \(4q\) overlap-three off-diagonal quartics. For a unit vector \(\psi\) in one \(P\) sector, form the real Gram matrix

\[
\mathcal G_{(a,u),(b,v)}
=\operatorname{Re}\langle R_{a,u}\psi,R_{b,v}\psi\rangle.
\tag{1}
\]

Let

\[
F_s(\psi)^2=
\sum_{\alpha=1}^3\sum_{u<v,\ u,v\notin S}
\left|\langle\psi,\sigma_\alpha^{(s)}
\otimes F_{uv}^{(s)}\psi\rangle\right|^2,
\tag{2}
\]

using the sector Pauli–bilinear basis from the paired-sector note. Then

\[
\boxed{\quad
\|\mathcal G-I_{4q}\|_{\mathrm F}^2=8F_s(\psi)^2.
\quad}
\tag{3}
\]

To prove this, two distinct supports in (1) intersect in three indices when \(a=b\) or \(u=v\); the corresponding quartics anticommute and their real inner product vanishes. When both indices differ, the supports intersect in two indices. Their product is a sign times the overlap-two quartic with inside pair \(\{a,b\}\) and outside pair \(\{u,v\}\).

For each unordered inside pair and outside pair there are four ordered Gram entries with that squared expectation. The six inside bilinears restrict, up to signs, to two copies of the three sector Pauli matrices. This gives the factor \(4\times2=8\) in (3).

In particular, \(F_s(\psi)=0\) makes these \(4q\) vectors orthonormal for the real inner product. More generally,

\[
\sqrt8\,F_s(\psi)\le\delta<1
\quad\Longrightarrow\quad
\mathcal G\ge(1-\delta)I_{4q}.
\tag{4}
\]

This is a quantitative relation between the small sector-noise gradient and many independent coupling directions. It uses actual quartic products, rather than an arbitrary-offset averaging assumption.

## Gaussian negative-moment lemma

Let \(T:\mathbb R^r\to\mathbb R^L\) satisfy \(T^TT\ge cI_r\), let \(g\sim N(0,I_r)\), and let \(h\) be fixed. For

\[
X=\sigma Tg+h,\qquad a=\sigma^2c,
\]

one has

\[
\mathbb E e^{-t\|X\|^2}\le(1+2at)^{-r/2}.
\tag{5}
\]

Project onto \(\operatorname{im}T\). The projected Gaussian covariance has all eigenvalues at least \(a\), and the Gaussian Laplace transform contains a nonpositive mean-shift exponent. Dropping that exponent proves (5).

For \(0<p<r/2\), integrating (5) against \(t^{p-1}/\Gamma(p)\) yields

\[
\mathbb E\|X\|^{-2p}
\le
(2a)^{-p}
\frac{\Gamma(r/2-p)}{\Gamma(r/2)}.
\tag{6}
\]

The same covariance comparison gives

\[
\mathbb P(\|X\|^2\le u)
\le
\frac{(u/(2a))^{r/2}}{\Gamma(r/2+1)}.
\tag{7}
\]

For a convenient fixed-fraction threshold, (5) at \(t=(2a)^{-1}\) gives

\[
\mathbb P\left(\|X\|^2\le\frac{ar}{2}\right)
\le
\exp\left[-\frac r2\left(\log2-\frac12\right)\right].
\tag{8}
\]

These bounds hold uniformly in the deterministic shift \(h\). Thus other off-diagonal coefficients can be conditioned upon rather than discarded.

## Sector coupling: conditional moments and an entire bare eigenbasis

Fix a sector unit vector \(\psi\) independent of the overlap-three Gaussian coefficients. Condition on all other coefficients, including the overlap-one part of \(V\). If (4) holds, apply the lemma to \(V^*\psi\) in the positive sector, or \(V\psi\) in the negative sector. The real covariance has at least \(4q\) eigenvalues bounded below by \((1-\delta)/M\). Hence

\[
\mathbb E_{\mathrm{selected}}
\|V^*\psi\|^{-2p}
\le
\left(\frac{M}{2(1-\delta)}\right)^p
\frac{\Gamma(2q-p)}{\Gamma(2q)},
\qquad 0<p<2q.
\tag{9}
\]

For example, the inverse squared coupling has conditional expectation at most
\[
\frac{M}{2(1-\delta)(2q-1)}.
\]

Now take any orthonormal eigenbasis \(\psi_1,\ldots,\psi_d\) of the bare diagonal block \(B_+\), selected measurably from coefficients independent of \(V\). The conclusion holds simultaneously for every basis vector satisfying (4):

\[
\begin{aligned}
\mathbb P_V\bigg(
&\exists j:\ \sqrt8F_+(\psi_j)\le\delta,\\
&\qquad \|V^*\psi_j\|^2<
\frac{2(1-\delta)q}{M}
\ \bigg|\ B_+,B_-,\text{other conditioned coefficients}
\bigg)\\
&\le
d\exp\left[-2q\left(\log2-\frac12\right)\right]\\
&=
\exp\left[-q\left(\frac32\log2-1\right)\right].
\end{aligned}
\tag{10}
\]

The positive rate is
\(\frac32\log2-1\approx0.03972077\).
No independence between the different vectors' coupling events is needed. The identity \(d=2^{q/2}\) accounts for the entire exponentially large eigenbasis in this union bound.

There is also an expectation estimate for the worst eligible basis vector. Interpret the maximum over an empty eligible set as zero. Taking \(p=q\) in (9), and using
\(\Gamma(2q)/\Gamma(q)\ge q^q\), gives

\[
\mathbb E_V
\max_{\{j:\sqrt8F_+(\psi_j)\le\delta\}}
\|V^*\psi_j\|^{-2}
\le
\frac{M}{\sqrt2(1-\delta)q}.
\tag{11}
\]

The same statements hold in the other sector. A union over both bare eigenbases costs only a further factor two in (10).

## A cubic-size family for a full quartic-flat vector

A stronger statement is available for a unit vector \(\psi=(u,v)\) in the full positive-parity block. Select

\[
\mathcal A_*=
\{A:|A|=4,\ 1\in A,\ |A\cap S|\text{ is odd}\}.
\]

Its size is

\[
r_*=\binom q3+3q.
\tag{12}
\]

Every two selected supports share index \(1\). For distinct \(A,B\in\mathcal A_*\), an odd intersection makes \(Q_AQ_B\) anti-Hermitian; intersection two makes their product a sign times a quartic. Therefore a full quartic-flat vector, satisfying
\[
\langle\psi,Q_C\psi\rangle=0
\quad\text{for all }|C|=4,
\]
has \(r_*\) real-orthonormal vectors \(Q_A\psi\).

There is an exact near-flat version. Let \(\mathcal G_*\) be their real Gram matrix. Counting ordered pairs with fixed symmetric difference gives

\[
\begin{aligned}
\|\mathcal G_*-I\|_{\mathrm F}^2
={}&6(q-4)
\sum_{\substack{|C|=4\\C\subset S^c}}
|\langle Q_C\rangle_\psi|^2\\
&+2q
\sum_{\substack{|C|=4\\
|C\cap\{2,3,4\}|=2\\1\notin C}}
|\langle Q_C\rangle_\psi|^2.
\end{aligned}
\tag{13}
\]

For the first sum, the common intersection of \(A,B\) is \(\{1,j\}\) with \(j\) outside \(S\cup C\), giving \(q-4\) choices and six ordered two-two splits of \(C\). For the second sum, \(j\) can be the remaining inside index, giving four splits, or one of \(q-2\) available outside indices, giving two splits. The total is \(4+2(q-2)=2q\). Other quartic symmetric differences cannot occur in this selected family.

If the square root of (13) is at most \(\delta<1\), then \(\mathcal G_*\ge(1-\delta)I\). Let \(\psi\) be independent of the selected Gaussian coefficients, while allowing dependence on all the other coefficients. The whole off-diagonal operator acts as

\[
H_{\mathrm{off}}\psi=(Vv,V^*u).
\]

The unselected off-diagonal contribution is a deterministic shift after conditioning. The lemma gives

\[
\mathbb E_{\mathcal A_*}
\left(\|Vv\|^2+\|V^*u\|^2\right)^{-p}
\le
\left(\frac{M}{2(1-\delta)}\right)^p
\frac{\Gamma(r_*/2-p)}{\Gamma(r_*/2)},
\quad 0<p<r_*/2.
\tag{14}
\]

At \(p=1\), the bound is
\[
\frac{M}{(1-\delta)(r_*-2)}=O(N),
\]
which reflects the cubic number of available coupling directions.

### An actual cavity eigenbasis

Delete the terms in \(\mathcal A_*\) from the Hamiltonian and choose an orthonormal eigenbasis of the resulting cavity matrix. This basis is independent of the deleted Gaussian coefficients and may depend on every retained off-diagonal coefficient.

Applying (8) to all \(D\) cavity eigenvectors satisfying the near-flat criterion (13) gives

\[
\begin{aligned}
\mathbb P\bigg(
\exists\text{ eligible cavity vector }\psi=(u,v):\
\|Vv\|^2+\|V^*u\|^2
<\frac{(1-\delta)r_*}{2M}
\ \bigg|\ H_{\mathrm{cavity}}
\bigg)\\
\le
D\exp\left[-\frac{r_*}{2}
\left(\log2-\frac12\right)\right]
=\exp[-cN^3+O(N^2)]
\end{aligned}
\tag{15}
\]

for some numerical \(c>0\) and sufficiently large \(N\). This is a statement about the actual Gaussian cavity construction, not a deterministic-offset model. It neither asserts that every cavity eigenvector is near-flat nor identifies those vectors with eigenvectors of the full Hamiltonian.

## Consequence for self-energy damping

For \(z=E+i\eta\), let

\[
R_-=\left[(B_--E)^2+\eta^2I\right]^{-1},
\qquad
\operatorname{Im}\Sigma_+=\eta V R_-V^*.
\]

Condition on \(B_-\) and on a sector vector \(\psi\) independent of the selected overlap-three coefficients. Put
\[
L_-^2=\|B_--E\|_{\mathrm{op}}^2+\eta^2.
\]
Then

\[
\langle\psi,\operatorname{Im}\Sigma_+\psi\rangle
\ge\frac{\eta}{L_-^2}\|V^*\psi\|^2.
\]

Under (4), equation (9) therefore yields

\[
\mathbb E_{\mathrm{selected}}
\langle\psi,\operatorname{Im}\Sigma_+\psi\rangle^{-p}
\le
\left(\frac{ML_-^2}{2(1-\delta)\eta}\right)^p
\frac{\Gamma(2q-p)}{\Gamma(2q)}.
\tag{16}
\]

Equations (10)–(11) transfer to the corresponding damping of eligible bare-sector eigenvectors. The full-vector bound (14) likewise controls the sum of the two sector damping forms after replacing \(L_-^2\) by the maximum of the two block bounds.

A sharper application can use the actual weighted Gram matrix
\[
T_\psi^*R_-T_\psi,
\]
where \(T_\psi\) has the selected error vectors as columns and real inner products are understood. If this matrix has \(r_0\) eigenvalues at least \(b_0\), the same Gaussian lemma gives negative moments of the damping up to order \(r_0/2\), with covariance scale \(\eta b_0/M\). This is an exact sufficient condition involving the actual opposite-block resolvent.

The unweighted Gram identity alone does not supply a useful lower bound after projection onto a narrow resonant spectral band of \(B_-\). Its image is only polynomial-dimensional, while the sector dimension is exponential. A spectral projection can miss that image. Establishing the needed projected or weighted Gram bound for the actual joint law is a further task.

## Scope of the progress

The estimates show that a small sector-noise gradient is accompanied by many independent off-diagonal Gaussian coupling directions. They give finite negative moments and simultaneous bounds over an entire independent bare or cavity eigenbasis, with explicit polynomial scales and exponential failure probabilities.

Two gaps remain before they can bound the full Schur response:

* The vector selected by the full self-energy or resolvent depends on the same selected coefficients. Conditioning on such a vector does not preserve the Gaussian law used in (5).
* The lower bound (16) retains a factor of \(\eta\). An \(\eta\)-independent spectral-density estimate needs additional information about resonant opposite-sector projections or another mechanism coupling the Hermitian and imaginary Schur parts.

Thus these are actual-model coupling and cavity regularization results, not yet a general finite-density theorem.
