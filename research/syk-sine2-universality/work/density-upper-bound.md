# Density upper bound

Research date: 2026-11-15. Status: this note gives an exact reformulation of the remaining finite-density question, a local criterion, and a calculation for one potentially critical state. It does not prove the upper bound for all SYK coefficient configurations.

## Exact remaining criterion

Use the convention of [finite-N foundation](finite-n-foundation.md), and write \(F_N(t)=\overline\mu_N([-t,t])\). The [central-density argument](central-density.md) establishes an extended boundary limit. Excluding \(+\infty\) is equivalent, up to constants depending on \(N\), to

\[
F_N(t)\leq K_Nt,\qquad 0<t<t_N.
\tag{1}
\]

One direction follows from

\[
C_N(\eta)\geq \frac{F_N(\eta)}{2\pi\eta}.
\tag{2}
\]

Conversely, integration by parts gives, since there is no atom at zero,

\[
C_N(\eta)=\frac1\pi\int_0^\infty
\frac{2\eta t}{(t^2+\eta^2)^2}F_N(t)\,dt.
\tag{3}
\]

The part \(t<t_N\) is bounded by \(K_N/2\), because the integral of \(2\eta t^2/(t^2+\eta^2)^2\) on the positive half-line is \(\pi/2\). The remaining part is at most \(\eta/[\pi(t_N^2+\eta^2)]\). No uniformity in \(N\) is required for the finite-density clause alone.

## Why generic Gaussianity is insufficient

Consider

\[
B(x,y,b)=
\begin{pmatrix}
0&x&y\\x&0&b\\y&b&0
\end{pmatrix},
\]

with independent standard Gaussian coefficients. The family is irreducible, centered, and satisfies \(\mathbb EB^2=2I\). At \(x=y=0\), with \(b\neq0\), there is a simple zero eigenvalue. Its local branch has

\[
\lambda(x,y,b)=-2xy/b+O((|x|+|y|)^4).
\]

The Morse lemma with parameter \(b\) converts the branch, near \(b=1\), to a nonzero multiple of a product of two smooth coordinates. A positive smooth coefficient density gives local mass of order \(t\log(1/t)\), hence divergent \(C(\eta)\).

This is not a SYK counterexample. Its coefficient matrices are not involutions or the complete quartic Clifford family. It excludes a proof using only Gaussianity, irreducibility, and scalar second moment. Attempts to realize the same path or triangle mechanism with independent Pauli coefficients introduce additional random matrix elements; tying those coefficients changes the model.

## A local Hessian criterion

Suppose \(H(J^0)\) has a simple zero eigenvalue with unit eigenvector \(\psi\), critical with respect to every coefficient:

\[
\langle\psi,Q_A\psi\rangle=0\quad\text{for all }A.
\]

Let \(\mathcal V=\psi^\perp\), of real dimension \(L=2(D-1)\), and define the real linear map

\[
T:\mathbb R^M\longrightarrow\mathcal V,\qquad
Ta=\sum_Aa_AQ_A\psi,\qquad r=\operatorname{rank}_{\mathbb R}T.
\]

The reduced operator \(H_\perp=H(J^0)|_{\mathcal V}\) is invertible. Eigenvalue perturbation theory gives

\[
\operatorname{Hess}\lambda[a,b]
=-\frac2M\operatorname{Re}\langle Ta,H_\perp^{-1}Tb\rangle.
\tag{4}
\]

The real symmetric form \(\mathfrak b(v,w)=\operatorname{Re}\langle v,H_\perp^{-1}w\rangle\) is nondegenerate on \(\mathcal V\). For \(W=\operatorname{im}T\), the radical of its restriction is \(W\cap W^{\perp_{\mathfrak b}}\), of dimension at most \(L-r\). Pullback by the surjection \(\mathbb R^M\to W\) preserves the rank of this restricted form. Therefore

\[
\operatorname{rank}\operatorname{Hess}\lambda
\geq\max\{0,\,2r-2(D-1)\}.
\tag{5}
\]

If the Hessian rank is at least three, this critical point contributes only \(O(t)\) local spectral mass. The Morse splitting lemma provides smooth local coordinates with \(\lambda(z,w)=q(z)+h(w)\), where \(q\) is a nondegenerate quadratic form in \(s\geq3\) real variables. The pushforward of bounded density on a compact \(z\)-neighborhood under \(q\) has bounded density near zero: polar coordinates in the positive and negative subspaces give an integrable singular radial integral when \(s>2\). Translating by \(h(w)\) and integrating over bounded \(w\) preserves the bound.

At a critical zero of a homogeneous branch, the radial direction lies in the Hessian kernel. Restriction to the coefficient sphere preserves the nonzero Hessian rank. This criterion does not address multiple zero eigenvalues, and it can be vacuous when \(D\) is exponentially larger than \(M\).

## A quartic-flat Golay state

The geometry investigation constructs a state at \(N=26\) from the extended binary Golay code and the length-two repetition code:

\[
C=C_{24}\oplus\{00,11\}\subset\mathbb F_2^{26}.
\]

This self-dual even code has dimension thirteen and contains the full parity word. Consistent Majorana stabilizer signs give a pure state in the positive-parity block. No nonzero codeword has weight four, so every quartic expectation vanishes.

Quartic vectors \(Q_A\psi\) lie in orthogonal complex lines according to stabilizer syndrome. Within a syndrome their phases differ by real or imaginary units. Two quartic monomials commute precisely when their supports intersect evenly. Thus a syndrome contributes real rank one if all its terms commute with a representative, and real rank two if an anticommuting term occurs.

The exact binary calculation in [golay-tangent-rank.py](golay-tangent-rank.py) gives:

| Quartic syndrome size | Number | Real rank per syndrome |
| --- | ---: | ---: |
| 1 | 276 | 1 |
| 2 | 2024 | 2 |
| 6 | 1771 | 1 |

Singleton groups use both last Majoranas and a pair among the first twenty-four. The pairs use one last Majorana and a triple among the first twenty-four; the choices of last Majorana give independent real and imaginary directions. Each sextet consists of six disjoint tetrads in one Golay coset.

Hence

\[
M=\binom{26}{4}=14950,\qquad
r=276+2(2024)+1771=6095,
\]

and the coefficient annihilator \(\{J:H(J)\psi=0\}\) has dimension \(M-r=8855\).

If a member of this subspace has \(\psi\) as a simple zero eigenvector, then \(D=4096\), and (5) gives

\[
\operatorname{rank}\operatorname{Hess}\lambda
\geq2(6095)-2(4095)=4000.
\]

Such a simple critical point is therefore locally integrable. The later [exact annihilator certificate](stabilizer-rank-witness.md) establishes a simple-zero member and generic compressed and full corank one for this Golay state. Thus this locally integrable stratum is nonempty. Quartic-flat states by themselves are not evidence of density divergence.

The script uses twelve shifted copies of \(g(x)=x^{11}+x^9+x^7+x^6+x^5+x+1\), extends each to even parity on twenty-four coordinates, and adds the final pair generator. The exact weight enumerator is

\[
1+z^2+759z^8+759z^{10}+2576z^{12}+2576z^{14}
+759z^{16}+759z^{18}+z^{24}+z^{26}.
\]

It uses integer bit operations, without floating-point spectral calculations.

## A separate bridge to the limiting density

Finite \(c_N\) alone does not identify its asymptotics. Suppose for a fixed \(\delta>0\) and \(0<\alpha<1\) that the mean density has a representative satisfying

\[
|\rho_N(x)-\rho_N(0)|\leq L_N|x|^\alpha,\qquad |x|\leq\delta.
\tag{6}
\]

Then

\[
|C_N(\eta)-\rho_N(0)|
\leq C_\alpha L_N\eta^\alpha
+\frac{\eta}{\pi\delta^2}
+\frac{2\rho_N(0)\eta}{\pi\delta}.
\tag{7}
\]

The second term bounds the probability-measure tail, and the third the missing Poisson mass of the constant \(\rho_N(0)\). For \(\alpha=1\), replace the first term by \(CL_N\eta\log(1+\delta/\eta)\).

At an admissible mesoscopic scale \(\eta_N\), (7) and the supplied local law imply \(c_N\to(2\pi)^{-1/2}\) if \(L_N\eta_N^\alpha\to0\). One need not assume \(\rho_N(0)\) bounded beforehand: absorb its small coefficient in (7), using boundedness of \(C_N(\eta_N)\). At scales just above \(N^{-1/2}\), this requires roughly \(L_N=o(N^{\alpha/2})\), with logarithmic factors included. No such estimate has been proved here.

## Remaining gap

A full upper bound needs control of every angular zero stratum. A sufficient route would bound the regular coarea contribution and show that every critical simple-zero branch and every multiple-zero configuration has locally \(O(t)\) spectral mass. The Golay calculation, with its later existence certificate, treats a specific nonempty family; the Gaussian comparison pencil shows why the critical-stratum analysis cannot simply be omitted.
