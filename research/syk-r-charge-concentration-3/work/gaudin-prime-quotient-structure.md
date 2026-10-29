# The actual regular quotient as a corrected symmetric kernel

Date: 2026-10-28. Status: the exact Gram realization, exceptional-direction elimination, finite-variable kernel, and its nonzero corrected Ward defect below are proved; independent review pending. Invertibility of the regular quotient is not established.

The prime interval, saturated lattices, fast isomorphism, and endpoint cancellation in [gaudin-gamma-prime-interval.md](gaudin-gamma-prime-interval.md) are accepted as setup. Put

\[
s=m-1,\qquad
m=2p-1-\ell,\qquad
p<\ell<2p-1,\qquad 2m>p.
\]

Thus \(s\) is odd, \(s<p-1<\ell\), and \(s+2=m+1\). Work over \(R=\mathbb Z_{(\ell)}\) and reduce modulo \(\ell\) when discussing units.

The actual regular operator is

\[
L_s=\sum_{r=0}^{s}\binom sr^{-1}M_{E_r}d_r.
\]

Its actual source and target are

\[
K=K_{\mathrm{low}}\oplus Rp_p,\qquad
K_{\mathrm{low}}
=\operatorname{span}_R\{m_\lambda:\lambda\vdash p,\lambda_1\le s\},
\]

\[
Q=\Lambda_{R,p}/(E_{s+1},\ldots,E_{p-1})_p.
\]

The desired regular map is \(S_0=\pi L_s|_K\) modulo \(\ell\). Its leading endpoint pairing is already known to vanish. The question here is the invertibility of \(S_0\) itself.

## An exact symmetric form on the actual source

Use the ordinary Hall scalar product, and let

\[
J=\omega\sigma_{1/2},
\qquad
Jp_j=\frac{(-1)^{j-1}}2p_j.
\]

This is an integral automorphism over \(R\), since \(\ell>p\) and \(2\) is a unit. It is Hall self-adjoint and satisfies

\[
JE_r=h_r,\qquad d_r^*=M_{h_r}.
\]

Therefore

\[
\boxed{
JL_s=\sum_{r=0}^{s}\binom sr^{-1}d_r^*Jd_r.
}
\tag{1}
\]

Define the symmetric form

\[
\mathcal B_s(F,G)
=\sum_{r=0}^{s}\binom sr^{-1}
\langle d_rF,Jd_rG\rangle_{\mathrm H},
\qquad F,G\in K.
\tag{2}
\]

This is the actual quotient pairing. Indeed, if
\(W=(E_{s+1},\ldots,E_{p-1})_p\), then

\[
JW=(h_{s+1},\ldots,h_{p-1})_p=K^\perp.
\]

The Hall pairing is perfect over \(R\), and these are saturated direct-summand lattices. Hence

\[
Q\xrightarrow{\ \sim\ }K^*,
\qquad [Z]\longmapsto(F\mapsto\langle F,JZ\rangle_{\mathrm H})
\]

is an integral isomorphism. Under it, the matrix of \(S_0\) is precisely (2). Thus \(S_0\) is a unit if and only if the determinant of the actual form (2) is a unit.

On homogeneous degree \(d\),

\[
\langle F,JG\rangle_{\mathrm H}
=(-1)^d\langle F,G\rangle_{\alpha=-1/2}.
\]

This is a mixed-sign Jack form. Equation (1) supplies no positivity statement.

On \(K_{\mathrm{low}}\), the form also has the literal tensor realization

\[
F\longmapsto
\sum_{r=0}^{s}d_rF\otimes x^ry^{s-r},
\]

with \(J\)-Hall form on the first factor and monomial norm
\(\binom sr^{-1}\) on \(\operatorname{Sym}^s(R^2)\). The source bound ensures that the appended-variable expansion of \(F\) has no omitted terms. The exceptional \(p_p\) direction is handled separately below.

## Exact elimination of the exceptional direction

The bounded-monomial space equals the Schur span with \(\lambda_1\le s\). Let

\[
\epsilon=(-1)^{p-1}.
\]

Since \(d_rp_p=0\) for \(0<r<p\), (2) gives

\[
\mathcal B_s(p_p,F)=\frac{\epsilon}{2}
\langle p_p,F\rangle_{\mathrm H},
\qquad
\mathcal B_s(p_p,p_p)=\frac{\epsilon p}{2}.
\tag{3}
\]

The last scalar is an \(\ell\)-adic unit. The exact Schur complement on \(K_{\mathrm{low}}\) is consequently

\[
\boxed{
\mathcal B_s^{\mathrm{corr}}(F,G)
=
\mathcal B_s(F,G)
-\frac{\epsilon}{2p}
\langle p_p,F\rangle_{\mathrm H}
\langle p_p,G\rangle_{\mathrm H}.
}
\tag{4}
\]

Thus \(S_0\) is a unit exactly when the corrected form (4) is a unit. The exceptional direction contributes a known unit factor; it does not disappear without the rank-one subtraction.

This is also the coordinate correction forced by the \(E_p\) row. Indeed,

\[
[E_p]p_p=\frac{\epsilon p}{2},\qquad
[E_p]L_sF=[E_p]F.
\]

Subtracting
\(\frac{2\epsilon}{p}[E_p]F\,\pi p_p\)
is therefore the exact exceptional-direction elimination in the original source and target.

## A literal finite-variable kernel

Apply \(\omega\) to both arguments of (4). The space \(\omega K_{\mathrm{low}}\) is the Schur span of length at most \(s\), and can be identified with degree-\(p\) symmetric polynomials in \(s\) variables.

Use two such alphabets \(A=(a_1,\ldots,a_s)\) and \(Y=(y_1,\ldots,y_s)\). Put

\[
\mathscr K_s(A,Y)
=
\prod_{i,j=1}^{s}(1+a_iy_j)^{1/2}
\sum_{r=0}^{s}
\binom sr^{-1}e_r(A)e_r(Y).
\tag{5}
\]

In the Schur bases of these two finite-variable spaces, the bidegree-\((p,p)\) coefficient matrix of (5) is exactly the uncorrected form
\(\mathcal B_s(\omega\,\cdot,\omega\,\cdot)\).

One way to verify (5) is to start from the Hall Cauchy kernel. Applying \(J\) to one alphabet gives

\[
\exp\left(
\sum_{j\ge1}\frac{(-1)^{j-1}}{2j}
p_j(A)p_j(Y)\right)
=
\prod_{i,j}(1+a_iy_j)^{1/2}.
\]

The adjoints \(d_r^*=h_r\) multiply the two alphabets by \(h_r\); applying \(\omega\) in both alphabets turns these factors into \(e_r\). This proves (5) with the actual coefficients.

The finite sum has an elementary matching realization:

\[
\boxed{
\sum_{r=0}^{s}
\binom sr^{-1}e_r(A)e_r(Y)
=
\frac1{s!}\sum_{\tau\in S_s}
\prod_{i=1}^{s}(1+a_i y_{\tau(i)}).
}
\tag{6}
\]

For fixed \(r\)-subsets \(I,J\), exactly \(r!(s-r)!\) permutations carry \(I\) to \(J\). This proves (6). Since \(s<\ell\), its normalization is a unit over \(R\).

After the exceptional elimination (4), the full actual kernel is

\[
\boxed{
\mathscr B_{s,p}(A,Y)
=
[\deg_A=\deg_Y=p]\mathscr K_s(A,Y)
-\frac{\epsilon}{2p}p_p(A)p_p(Y).
}
\tag{7}
\]

There is no additional unrecorded \(p_p\) row or \(E_p\) column. The unit condition for \(S_0\) is exactly nonsingularity modulo \(\ell\) of the Schur coefficient matrix of (7).

## The correction removes one oscillator exactly

The rank-one term in (7) is exactly the \(j=p\) term of the logarithm of the Cauchy factor in (5). Since \(s<p\), no \(r=p\) matching term is present. Every \(r>0\) matching term leaves degree strictly below \(p\) for the exponential and therefore cannot involve the \(j=p\) oscillator.

Consequently (7) is equivalently

\[
\boxed{
\mathscr B_{s,p}
=
[\deg_A=\deg_Y=p]\,
\exp\left(
\sum_{j=1}^{p-1}\frac{(-1)^{j-1}}{2j}
p_j(A)p_j(Y)\right)
\sum_{r=0}^{s}\binom sr^{-1}e_r(A)e_r(Y).
}
\tag{8}
\]

All denominators in the degree range under consideration are \(\ell\)-adic units. Equation (8) is an exact arithmetic kernel for the actual quotient, not a positive or same-dimension substitute.

## Exact covariance of the uncorrected kernel

Let

\[
\alpha=\frac{s+2}{2},\qquad
\delta_A=\sum_{i=1}^{s}\partial_{a_i},\qquad
\mathcal R_\alpha^Y
=\sum_{j=1}^{s}y_j(\alpha-y_j\partial_{y_j}),
\]

and define \(\delta_Y,\mathcal R_\alpha^A\) similarly. The particular kernel (5) satisfies

\[
\boxed{
\delta_A\mathscr K_s=\mathcal R_\alpha^Y\mathscr K_s,
\qquad
\delta_Y\mathscr K_s=\mathcal R_\alpha^A\mathscr K_s.
}
\tag{9}
\]

This is a literal identity for the actual matching kernel. For a fixed permutation in (6), every \(a_i\) participates in \(s\) factors of exponent \(1/2\) and one matched factor of exponent one. Its total exponent is \(\alpha=s/2+1\). Logarithmic differentiation shows that the constant term
\((\alpha-s/2-1)\sum_jy_j\)
cancels in the difference between the two sides. The remaining fractions agree term by term. Averaging proves (9).

In the present prime interval,

\[
2p-s-2=\ell,
\qquad
\boxed{\alpha\equiv p\pmod\ell.}
\tag{10}
\]

Thus the uncorrected form has an exact modular \(\mathfrak{sl}_2\)-type covariance at the relevant degree. This does not yet apply unchanged to the actual corrected form.

## The actual correction has a nonzero Ward defect

Write \(\mathscr K_{s,d}\) for the bidegree-\((d,d)\) part of (5), and, for \(d>s\), put

\[
\mathscr B_{s,d}
=\mathscr K_{s,d}
-\frac{(-1)^{d-1}}{2d}p_d(A)p_d(Y).
\]

For \(d-1>s\), the exact corrected identity is

\[
\boxed{
\delta_A\mathscr B_{s,d}
=
\mathcal R_\alpha^Y\mathscr B_{s,d-1}
-
\frac{(-1)^{d-1}\alpha}{2(d-1)}
p_{d-1}(A)p_1(Y)p_{d-1}(Y).
}
\tag{11}
\]

Indeed, take the indicated bidegree component of (9), and use

\[
\delta_Ap_d(A)=d\,p_{d-1}(A),
\qquad
\mathcal R_\alpha^Yp_{d-1}(Y)
=\alpha p_1(Y)p_{d-1}(Y)-(d-1)p_d(Y).
\]

The two \(p_d(Y)\) terms cancel exactly, leaving the displayed defect.

At \(d=p\), the defect in (11) is nonzero modulo \(\ell\). Its scalar coefficient is a unit by (10), \(p<\ell\), and \(p-1<\ell\). Its polynomial has a nonzero coefficient at \(a_1^{p-1}y_1^p\). Thus the ordinary uncorrected contravariant recursion (9) cannot simply be applied to the determinant of the actual quotient: its exceptional-direction elimination changes the recursion by a nonzero rank-one term.

This does not exclude a corrected branching or determinant identity. It specifies the term such an identity must retain.

## Remaining quotient question

The whole unit problem for \(S_0\) is now the explicit symmetric coefficient matrix (7), equivalently (8). The exceptional \(p_p/E_p\) contribution is eliminated by a proved unit Schur step, and the actual remaining kernel has the nonzero covariance defect (11).

No determinant factorization or kernel vector for this corrected matrix has been established. The uncorrected matching form, its tensor interpretation, and its covariance do not by themselves prove the required unit statement. The leading endpoint is still forced to vanish, and the first surviving \(\gamma_{p-1}/\ell\) observation remains a separate calculation on this actual quotient. No finite-\(p\) or prime enumeration, numerical rank, result-record edit, or repository commit is made.
