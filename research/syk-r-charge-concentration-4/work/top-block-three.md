# The full kernel gap one spin below the top resonance

Date: 2026-11-01. Status: a complete uniform full-quotient calculation, pending independent review. In the resonant positive-depth second-label-two module, the actual compound has zero kernel in total spin one below the resonance, at every depth including the two short source boundaries. This supplies one of the full-kernel gaps needed to separate the axial normal from other kernel representations.

The unit [entry](../ENTRY.md) was reread in full. The calculation keeps the complete Cartan target and exact rational arithmetic. The depth remains an indeterminate in the stable calculation; the two boundary formulas retain arbitrary auxiliary size \(n\). No finite physical-parameter enumeration or numerical rank certificate is used.

## Actual block and normalization

Let

\[
n=4s+8,\qquad s\ge1,
\qquad U=V_n=\operatorname{Sym}^n\mathbb C^2,
\qquad \Omega_*=xF-yH-zE.
\]

The [top resonance](spin-top-label-two-resonance.md) lies in total spin \(T=n+s-2\). Here the target is the entire total-spin block

\[
T-1=n+s-3
\tag{1}
\]

of \(\Lambda^2U\otimes(M_{s,2})_s\), without a coefficient-rank restriction.

Use the accepted body isomorphism \(\Delta=xz-y^2:(M_{s,2})_s\to(M_{s,2})_{s+2}\) to normalize the actual compound:

\[
\mathcal K=(1\otimes\Delta^{-1})\Lambda^2\Omega_*.
\tag{2}
\]

This is an inverse between the two specified finite-dimensional graded pieces, not localization of the module. It is diagonal-\(\operatorname{SL}_2\)-equivariant, so it acts on the complete highest multiplicity space of (1). Its kernel there is the highest multiplicity of the original raw kernel in that total spin.

## Complete highest basis

Write \(V_m=\operatorname{Sym}^m\mathbb C^2\). The auxiliary highest vectors are

\[
v_a=(u_1v_2-v_1u_2)^{2a+1}(u_1u_2)^{n-2a-1},
\qquad J=n-2a-1.
\]

The body highest representatives are

\[
\begin{aligned}
A_j&=\Delta^j x^{s-2j}e^2,& L&=s+1-2j,\\
B_j&=\Delta^j x^{s-2j-1}(xef-ye^2),& L&=s-2j,\\
C_j&=\Delta^j x^{s-2j-1}(xf^2-2yef+ze^2),& L&=s-1-2j.
\end{aligned}
\tag{3}
\]

Only representatives with nonnegative polynomial exponents and present Clebsch–Gordan range are included. For a body highest vector \(g\) of spin \(L\), define its excess-\(c\) coupling with \(v_a\) by

\[
H(a,g,c)=\sum_{i=0}^c
(-1)^i\binom ci
\frac{(2L-c+1)_i}{(2J)_{\underline i}}
F_A^iv_a\otimes F_B^{c-i}g.
\tag{4}
\]

Here the numerator is a rising factorial and the denominator a falling factorial, with empty products exactly one. Applying the raising operator gives a telescoping coefficient recurrence, proving that (4) is highest. Its total spin is \(J+L-c\).

For \(s\ge3\), the entire highest multiplicity space of (1) has the following seven-element basis, in this order:

\[
\begin{gathered}
H(0,A_0,3),\quad H(0,A_1,1),\quad
H(0,B_0,2),\quad H(0,B_1,0),\quad H(0,C_0,1),\\
H(1,A_0,1),\quad H(1,B_0,0).
\end{gathered}
\tag{5}
\]

Completeness follows directly from the multiplicity-free auxiliary decomposition and \(S_s\otimes V_2\). Equivalently, the relevant full weight-space dimensions are fifteen and eight in consecutive weights, leaving seven highest vectors. No other auxiliary spin can reach (1) with the available body spin.

## The complete quotient construction

A body monomial is indexed by \((a,b,c,r)\) and denotes

\[
x^{s+a}y^bz^ce^{2-r}f^r.
\]

At polynomial degree \(s+\varepsilon\), its body weight index is \(j=b+2c+r\), with \(a=\varepsilon-b-c\). Let \(\mathcal B_j(s+\varepsilon)\) be the full list of these monomials, omitting precisely those with a negative actual exponent.

The target relation coefficients come from

\[
(x+2ty+t^2z)^{s+1}(e+tf)^2=\sum_kt^kR_k.
\]

The coefficient of \(x^{s+1-b-c}y^bz^ce^{2-r}f^r\) in \(R_k\) is

\[
\binom2r\,2^b\frac{(s+1)_{\underline{b+c}}}{b!c!},
\qquad b+2c+r=k.
\tag{6}
\]

For a critical source body index \(j\), form the full target matrix

\[
\left[\Delta\mathcal B_j(s)\ \middle|\ xR_{j+2},yR_{j+1},zR_j\right]
\tag{7}
\]

in \(\mathcal B_{j+2}(s+2)\). The first coordinates of its inverse give the exact quotient map used in (2); the last three coordinates retain every actual relation. At weights above the critical maximum, the whole target is a relation space and is reduced to zero.

Only \(j=0,1,2,3\) are needed. In the stable range, the determinants of (7) are respectively

\[
2,\qquad
\frac{4(s+1)(s+2)(2s+3)}3,
\]

\[
\frac{(s+1)^2(s+2)(2s+1)(2s+3)^2}{9},
\qquad
\frac{s(s+1)^3(s+2)(2s+1)^2(2s+3)^2}{135}.
\tag{8}
\]

They are nonzero in the stated range. The raw operator applied before this quotient is exactly

\[
x^2FF-xyFH-xzFE+y^2HH+yzHE+z^2EE.
\tag{9}
\]

Equations (3)–(9) specify the entire seven-by-seven matrix of (2), without a body pairing or an assumed primitive projection. The complete rational matrix is saved in [top-minus-one-quotient.json](top-minus-one-quotient.json), and [top-minus-one-quotient.py](top-minus-one-quotient.py) implements these formulas. The script also verifies exact equality of each normalized image with its coordinates in the full highest basis; it rejects floating-point coefficients.

## Stable determinant

Exact determinant calculation in the basis (5) gives

\[
\boxed{
\det\mathcal K_{T-1}
=-\frac{424673280\,(s+1)^2(s+2)^5(3s+4)^2(3s+5)(5s+6)}{(2s+1)^2},
\qquad s\ge3.}
\tag{10}
\]

Every factor is nonzero for positive integral \(s\). The saved artifact includes both the matrix and a row-factorized polynomial determinant certificate, so (10) is traceable without reproducing large rational entries in this note.

## Actual short-depth boundary

The seven-vector formula is not extrapolated through absent body covariants. Instead, keep \(n\) indeterminate and recompute (7) in the actual source and target monomials.

At \(s=1\), the complete highest basis consists of entries one, three, six, and seven of (5). The other representatives are absent, or their Clebsch–Gordan excess is outside the body range. The resulting four-by-four determinant is

\[
\boxed{
\det\mathcal K_{n-2}
=\frac{3n^3(n-2)(n+2)^2(n+4)(3n-14)}{25}.}
\tag{11}
\]

It is nonzero for every \(n\ge8\), and therefore at the resonant auxiliary degree as well. The full matrix is in [top-minus-one-quotient-boundary-1.json](top-minus-one-quotient-boundary-1.json).

At \(s=2\), only \(H(0,B_1,0)\) is absent from (5). The complete six-by-six determinant is

\[
\boxed{
\det\mathcal K_{n-1}
=\frac{27n^4(n-4)(n-2)^2(n+2)(n+4)^2(n+6)(3n-16)}{1715}.}
\tag{12}
\]

Again it is nonzero for every \(n\ge8\). Its full matrix is in [top-minus-one-quotient-boundary-2.json](top-minus-one-quotient-boundary-2.json). Equations (11)–(12) are uniform symbolic auxiliary-size formulas for the structural source boundaries, not numerical checks at two physical models.

## Full-kernel conclusion

**Theorem.** For every \(s\ge1\), \(n=4s+8\), and the actual spin net,

\[
\boxed{
\ker\left[\Lambda^2\Omega_*:
\Lambda^2V_n\otimes(M_{s,2})_s
\longrightarrow\Lambda^2V_n\otimes(M_{s,2})_{s+2}\right]
\text{ has no total-spin }n+s-3\text{ summand}.}
\tag{13}
\]

The proof is (10)–(12), applied to the complete highest multiplicity space. Diagonal equivariance then excludes the entire irreducible isotypic summand, with no rank restriction. Tensoring with the full symplectic multiplicity factor preserves this kernel gap.

The [resonance note](spin-top-label-two-resonance.md) already identifies multiplicity one at total spin \(T\), and zero kernel at \(T+1,T+2\). Equation (13) supplies the remaining odd-step lower neighbor. The two-spin-lower block is a separate calculation. Only after all normal-coupled kernel representations are controlled can the [axial first normal](top-resonance-pairing.md) be promoted from its restriction on the resonance representation to a statement about every possible low-rank leading vector.
