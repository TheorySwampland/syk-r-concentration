# Integral zero-mode spectrum and the exact scalar defect

Date: 2026-10-28. Status: the determinant valuation, dual row, and actual-operator defect are proved; independent review pending. They extend the arithmetic framework of [gaudin-gamma-prime-congruence.md](gaudin-gamma-prime-congruence.md), without establishing nonvanishing outside its stated families.

## Setup

Use that note's degree-\(p\) integral operators

\[
D_0=\sum_{r=0}^p(-1)^rE_rd_r,\qquad
V_0=\sum_{r=0}^p(-1)^rq_re_r^\perp,
\]

where \(E_r=e_r[2X]\), \(q_r=h_r[2X]\), and \(d_r=h_r^\perp\). Let \(P(d)\) be the partition number, with \(P(d)=0\) for \(d<0\).

## The complete determinant valuation

The finite-energy \(\mathfrak{sl}_2\) module constructed in [gaudin-gamma-prime-congruence.md](gaudin-gamma-prime-congruence.md) has charge-\((2j+1)\) dimension

\[
P\bigl(p-j(j+1)\bigr).
\]

Consequently the multiplicity of highest weight \(2j+1\) is

\[
m_j=
P\bigl(p-j(j+1)\bigr)
-
P\bigl(p-(j+1)(j+2)\bigr).
\tag{1}
\]

On the weight-\(1\) line of that irreducible module, \(V_0D_0\) has eigenvalue \((j+1)^2\). Therefore

\[
\det(V_0D_0)
=
\prod_{\substack{j\ge0\\j(j+1)\le p}}
(j+1)^{2m_j}.
\tag{2}
\]

The ordinary involution \(\omega(p_r)=(-1)^{r-1}p_r\) conjugates \(D_0\) to \(V_0\). Hence \(\det V_0=\det D_0\), and (2) gives the exact arithmetic valuation

\[
\boxed{
v_\ell(\det D_0)
=
\sum_{\substack{j\ge0\\j(j+1)\le p}}
m_jv_\ell(j+1)
}
\tag{3}
\]

for every prime \(\ell\). No integral diagonalization of the \(\mathfrak{sl}_2\) representation is asserted or needed: (2) is a characteristic-zero determinant identity between integral matrices, and conjugacy determines its square root up to sign.

All \(m_j\) in the displayed range are positive. Indeed, partition numbers strictly increase when their nonnegative arguments differ by at least two, and the negative-argument convention covers the endpoint. Thus

\[
\boxed{
D_0\text{ is invertible over }\mathbb Z_{(\ell)}
\iff p<\ell(\ell-1).
}
\tag{4}
\]

This makes the unit condition in the prime-congruence proof exact. In particular, if \(2p-1=\ell^a\) with \(\ell\ge3\), then it holds for \(a=1,2\) and fails for every \(a\ge3\).

The last assertion concerns \(D_0\), not \(T_{p-1}\). Singularity of the completed zero mode modulo \(\ell\) does not imply singularity of the actual rational operator.

## A dual row with only the denominator two

Put \(v(F)=F[1]\), and let

\[
\chi_p(F)=\langle p_p,F\rangle_{\mathrm{Hall}}.
\]

Both \(v\) and \(\chi_p\) are integral on \(\Lambda_{\mathbb Z,p}\). Define

\[
\boxed{
w(F)=\frac{F[-1]-\chi_p(F)}2.
}
\tag{5}
\]

Here \([-1]\) is the plethystic negative scalar alphabet, so every power sum is specialized to \(-1\). The functional \(w\) is integral at every odd prime.

The exact identity is

\[
\boxed{wD_0=v.}
\tag{6}
\]

To derive it with the actual normalizations, use the positive Fock form

\[
\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda.
\]

It gives \(D_0^*=V_0\), \(v(F)=\langle q_p,F\rangle_{1/2}\), and

\[
V_0^{-1}q_p
=\omega D_0^{-1}E_p
=-p_p+\frac{(-1)^p}{2}E_p.
\]

The last equality follows from the exact vector identities in the prime-congruence note. Also

\[
\langle p_p,F\rangle_{1/2}
=\frac12\chi_p(F),\qquad
\langle E_p,F\rangle_{1/2}
=(-1)^pF[-1].
\]

These formulas prove \(w=vD_0^{-1}\), hence (6). Since both sides are integral away from two, (6) remains valid after reduction at every odd prime, including primes at which \(D_0\) itself is singular.

## The completed boundary cofactor and the actual defect

Let

\[
u=(-1)^pE_p,\qquad B_p=D_0-uv.
\]

The exact endpoint values are

\[
w(e_p)=(-1)^p,\qquad w(u)=\frac{p+3}{2}.
\]

Thus

\[
wB_p=-\frac{p+1}{2}v,\qquad
\det B_p=-\frac{p+1}{2}\det D_0.
\tag{7}
\]

Its endpoint cofactor satisfies

\[
\boxed{
v\,\operatorname{adj}(B_p)e_p=(-1)^p\det D_0.
}
\tag{8}
\]

Equations (3), (7), and (8) determine the determinant and endpoint-cofactor valuations of the completed-boundary model at every odd prime. For example, when \(\ell\nmid p+1\), they have the same valuation, even when both vanish modulo \(\ell\).

For the actual operator, retain every coefficient correction:

\[
\begin{aligned}
T_{p-1}&=B_p+\mathcal E_p,\\
\mathcal E_p&=
\sum_{r=0}^{p-1}
\left(\binom{2p-2}{r}^{-1}-(-1)^r\right)E_rd_r.
\end{aligned}
\tag{9}
\]

Applying \(w\) to \(T_{p-1}F_{p-1}=e_p\) gives

\[
\boxed{
\gamma_{p-1}
=
(-1)^{p+1}\frac2{p+1}
+\frac2{p+1}\,w\mathcal E_pF_{p-1}.
}
\tag{10}
\]

This is an exact scalar defect identity. It is not an estimate or a closure theorem.

If \(2p-1=\ell^a\), every coefficient of \(\mathcal E_p\) is divisible by \(\ell\) in \(\mathbb Z_{(\ell)}\). The prime-congruence theorem makes \(F_{p-1}\) integral in the cases \(a=1,2\), \(\ell\ge5\), so the final term in (10) vanishes modulo \(\ell\) there. For \(a\ge3\), (3)–(4) show why that argument cannot simply be repeated: the completed zero mode has a genuine arithmetic radical. The divisibility of \(\mathcal E_p\) alone does not control its product with the actual inverse vector.

A possible continuation is to control the arithmetic radical and the scalar \(w\mathcal E_pF_{p-1}\) jointly. Neither the exact determinant valuation nor the dual row by itself supplies that missing control.
