# The first arithmetic endpoint coefficient

Date: 2026-10-28. Status: the exact endpoint functional and its conditional prime reduction are proved; independent review pending. The required quotient invertibility and the nonzero value of the functional remain open.

This continues the frozen integral decomposition in [gaudin-gamma-prime-interval.md](gaudin-gamma-prime-interval.md). It retains both actual endpoint channels and every coefficient of the original operator.

## Setup

Let \(p<\ell<3p/2-1\) be an odd prime, and put

\[
m=2p-1-\ell,\qquad
c_r=\binom{2p-2}{r}^{-1},\qquad
T=\sum_{r=0}^{p-1}c_rE_rd_r.
\]

Thus \(m\) is even, \(2m>p\), and \(4\le m\le p-2\). Use the integral lattices

\[
K=\operatorname{span}\{m_\lambda:\lambda_1<m\}\oplus\mathbb Z_{(\ell)}p_p,
\qquad
W=(E_m,\ldots,E_{p-1})_p,
\]

the monomial complement \(F\) of \(K\), and the actual quotient \(Q=\Lambda_p/W\). The reduced regular map is

\[
S_0=
\left.
\pi\sum_{r=0}^{m-1}\binom{m-1}{r}^{-1}E_rd_r
\right|_{\overline K}.
\]

Let \(f=T^{-1}e_p\), and \(\gamma=f[1]\). Introduce its three high-generator coefficients

\[
A=[E_{p-1}E_1]f,\qquad
B=[E_{p-2}E_2]f,\qquad
C=[E_{p-2}E_1^2]f.
\tag{1}
\]

The indecomposable coefficient is fixed exactly:

\[
[E_p]f=\frac12.
\tag{2}
\]

Indeed, every nonidentity term \(E_rd_rf\), with \(0<r<p\), is a product of two positive-degree factors and has no \(E_p\) coefficient. The coefficient of \(E_p\) in \(e_p=[z^p](1+\sum E_jz^j)^{1/2}\) is \(1/2\).

## The two actual endpoint channels

Write

\[
\zeta_1=[m_{(p-1,1)}]f,\qquad
\zeta_2=[m_{(p-2,2)}]f.
\]

Evaluation of \(Tf=e_p\) at one letter gives exactly

\[
\boxed{
\gamma=-\frac{\zeta_1}{p-1}
-\frac{\zeta_2}{(p-1)(2p-3)}.
}
\tag{3}
\]

Only \(r=0,1,2\) survive because \(E_r[1]=\binom2r\). Both displayed channels are therefore required.

The coproduct in the \(E\)-generator coordinates is

\[
E_j[X+x]=E_j+2xE_{j-1}+x^2E_{j-2}.
\tag{4}
\]

The \(E_{p-1}E_1\) coefficient of the full equation \(Tf=e_p\) receives contributions only from channels \(r=0,1,p-1\). It gives

\[
(1+2c_1)A+c_1+\frac{c_{p-1}}2\zeta_1=-\frac14,
\]

hence

\[
\boxed{
\zeta_1
=-\frac{(p+1)+4pA}{2(p-1)c_{p-1}}.
}
\tag{5}
\]

For the second channel, put

\[
R=
B+4C
+c_2\left(\frac12+4A+B+4C\right)
+8c_1(A+B+2C).
\tag{6}
\]

The two target coefficients \(E_{p-2}E_2\) and \(E_{p-2}E_1^2\) receive only the channels \(r=0,1,2,p-2\). Combining the first coefficient with four times the second eliminates the companion fast coordinate \([m_{(p-2,1,1)}]f\) and yields

\[
\boxed{
c_{p-2}\zeta_2=\frac12-R.
}
\tag{7}
\]

For completeness, the low-channel output at these two target monomials is

\[
\begin{aligned}
B_{\rm out}
&=B+c_2\left(\frac12+4A+B+4C\right),\\
C_{\rm out}
&=C+2c_1(A+B+2C).
\end{aligned}
\]

Thus \(R=B_{\rm out}+4C_{\rm out}\). In the high channel,

\[
d_{p-2}f
=\zeta_2m_2+\zeta_3m_{11},
\]

and the same combination extracts \(\zeta_2\), since

\[
m_2=\frac12E_1^2-E_2,\qquad
m_{11}=\frac12E_2-\frac18E_1^2.
\]

The corresponding combination on the input \(e_p\) equals
\(-1/4+4(3/16)=1/2\). This proves (7) with the full companion correction retained until its exact cancellation.

## An exact three-coefficient functional

Define

\[
\mathcal G_p(A,B,C)=
\frac{(p+1)+4pA}{2(p-1)^2}
-
\frac{\frac12-R}{p(2p-3)},
\tag{8}
\]

with \(R\) as in (6), \(c_1=1/[2(p-1)]\), and
\(c_2=1/[(p-1)(2p-3)]\).

Since \(c_{p-2}=p\,c_{p-1}/(p-1)\), substitution of (5) and (7) into (3) gives the exact identity

\[
\boxed{
\gamma
=\binom{2p-2}{p-1}\,
\mathcal G_p(A,B,C).
}
\tag{9}
\]

Equation (9) holds over \(\mathbb Q\) without an \(S_0\)-unit hypothesis. Its three arguments are coefficients of the actual full inverse \(f\), so it has not discarded any other channel or replaced that inverse by a model.

This identity also shows why a one-channel Ward argument would be insufficient: (5) determines only \(\zeta_1\), while the independent second observation (7) still contributes through (3).

## Reduction after the forced cancellation

Assume now that \(S_0\) is invertible over \(\mathbb F_\ell\). The actual Schur formula in the interval note then proves that \(f\) is \(\ell\)-integral and

\[
\overline f=k_0=S_0^{-1}\overline y_Q\in\overline K.
\]

Its fast component is divisible by \(\ell\), and its exceptional \(p_p\) coordinate vanishes modulo \(\ell\). Define \(A_0,B_0,C_0\) by the same \(E\)-coefficient extraction as (1), now on the literal polynomial representative \(k_0\in\overline K\).

The unit residue of the last channel is

\[
a_{p-1}
=
m(-1)^{p-1-m}\binom{p-1}{m}
=
\overline{\ell c_{p-1}}.
\]

Every denominator in (8) is an \(\ell\)-adic unit in the stated range. Therefore (9) reduces to

\[
\boxed{
\frac{\gamma}{\ell}
\equiv
a_{p-1}^{-1}
\mathcal G_p(A_0,B_0,C_0)
\pmod\ell.
}
\tag{10}
\]

This is the first surviving endpoint test from the full quotient. It is equivalent to the two-channel Schur observation in equation (21) of the interval note, but it requires only the three explicit high-generator coefficients of the actual regular solution.

Consequently, the two remaining obligations are precise:

* Prove that the actual \(S_0\) is an \(\ell\)-adic unit.
* Prove \(\mathcal G_p(A_0,B_0,C_0)\ne0\) for its actual inverse input.

No value or sign of these three coefficients is established here. The corrected symmetric-kernel realization in [gaudin-prime-quotient-structure.md](gaudin-prime-quotient-structure.md) retains them, but its uncorrected Ward symmetry cannot determine them because of the saved nonzero exceptional-direction defect.
