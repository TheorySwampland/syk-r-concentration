# Fixed-core carrier obstruction for column multiplication

Date: 2026-10-23. Author: Lacia research team.

Status: two uniform obstructions are proved below, awaiting independent review. They rule out the odd five-carrier architecture for every odd \(q\ge23\), and the even six-carrier architecture for every odd \(q\ge21\), for every actual coefficient. They do not obstruct multipliers whose restrictions to the large symplectic summand vary.

The unit [entry](../ENTRY.md) was read in full. The argument uses primitive Lefschetz strings and factorial ratios; no finite exterior instance, enumeration, or numerical rank calculation is used.

## Common annihilator

Write \(q=2s+3\), and let

\[
V=H\oplus U,\qquad \dim H=2n,
\]

with \(H\) symplectic and symplectic form \(x\). Consider actual quadrics of the form

\[
\Omega_i=c_i x+\eta_i,\qquad \eta_i\in\Lambda^2U,
\tag{1}
\]

and degree-\((q-3)\) multipliers \(\Omega_i^s\). The restriction of every quadric to \(H\) is thus proportional to the same form \(x\), and no mixed \(H\)-\(U\) term occurs.

If \(d=\dim U\), the expansion of every power in (1) has only terms

\[
x^{s-j}\eta_i^j,\qquad
0\le j\le \min\{s,\lfloor d/2\rfloor\}.
\tag{2}
\]

For a primitive \(p\)-form \(a\in P_H^p\), the Lefschetz string ends at \(x^{n-p}a\), so

\[
x^k a=0\qquad(k>n-p).
\tag{3}
\]

Consequently, whenever \(s\ge\lfloor d/2\rfloor\) and

\[
s-\lfloor d/2\rfloor>n-p,
\tag{4}
\]

every multiplier in (1) kills \(P_H^p\) literally.

The same conclusion holds for every degree-\(s\) homogeneous polynomial in any number of quadrics from

\[
\mathbb Cx+\Lambda^2U.
\tag{5}
\]

Indeed, each term of such a polynomial has the form \(x^{s-j}\theta_j\), with \(\theta_j\in\Lambda^{2j}U\); terms with \(2j>d\) vanish. Thus increasing the number of powers or including all their polarized products cannot remove this common annihilator.

## Odd space with a five-dimensional carrier

Take

\[
\dim R=3q-2,\qquad
R=H\oplus U,\qquad
\dim H=3q-7=6s+2,\qquad \dim U=5.
\tag{6}
\]

The symplectic half-dimension of \(H\) is \(n=3s+1\). For

\[
p=q+1=2s+4,
\]

the primitive string has top exponent

\[
n-p=s-3.
\tag{7}
\]

The least possible exponent of \(x\) in (2) is \(s-2\), because \(\eta_i^3=0\) on \(U\). Therefore, for \(s\ge3\),

\[
\boxed{\quad
\Omega_i^s P_H^{q+1}=0
\quad\text{for every }\Omega_i\in\mathbb Cx+\Lambda^2U.
\quad}
\tag{8}
\]

Now let \(\gamma\in\Lambda^qR\) be any actual odd coefficient. No genericity or lower-gap assumption is needed in the following count. Put

\[
\begin{aligned}
A_{\mathrm{odd}}(q)
&=\dim P_H^{q+1}
=\binom{3q-7}{q+1}-\binom{3q-7}{q-1},\\
B_{\mathrm{odd}}(q)
&=\dim\Lambda^{2q+1}R
=\binom{3q-2}{q-3}.
\end{aligned}
\tag{9}
\]

The kernel of the actual map

\[
\gamma:P_H^{q+1}\longrightarrow\Lambda^{2q+1}R
\]

has dimension at least \(A_{\mathrm{odd}}(q)-B_{\mathrm{odd}}(q)\). Boundaries in degree \(q+1\) are contained in \(\gamma R\), of dimension at most \(3q-2\). Hence the image of this primitive cycle space in \(H_\gamma^{q+1}\) has dimension at least

\[
\boxed{\quad
A_{\mathrm{odd}}(q)-B_{\mathrm{odd}}(q)-(3q-2).
\quad}
\tag{10}
\]

Every one of these cohomology classes lies in the common kernel of all columns in (8).

For the asymptotic sign, use the base binomial \(\binom{3q-7}{q-3}\). Consecutive factorial ratios give, as \(q\) tends to infinity through odd values,

\[
\frac{\binom{3q-7}{q+1}}{\binom{3q-7}{q-3}}\longrightarrow16,
\qquad
\frac{\binom{3q-7}{q-1}}{\binom{3q-7}{q-3}}\longrightarrow4,
\]

and

\[
\frac{\binom{3q-7}{q-3}}{\binom{3q-2}{q-3}}
\longrightarrow\left(\frac23\right)^5.
\]

Therefore

\[
\boxed{\quad
\frac{A_{\mathrm{odd}}(q)}{B_{\mathrm{odd}}(q)}
\longrightarrow(16-4)\left(\frac23\right)^5
=\frac{128}{81}>1.
\quad}
\tag{11}
\]

The denominator grows exponentially, whereas the boundary allowance in (10) is linear. Thus (10) is positive for every sufficiently large odd \(q\). In particular, no number of block-diagonal powers with this fixed \(H\)-core can give an injective joint map

\[
H_\gamma^{q+1}\longrightarrow
\bigl(H_\gamma^{2q-2}\bigr)^m
\tag{12}
\]

in that range, for any actual \(\gamma\).

## Even space with a six-dimensional carrier

The parallel obstruction has a different ambient dimension. Let

\[
\dim W=3q-3,\qquad
W=H\oplus U,\qquad
\dim H=3q-9=6s,\qquad \dim U=6.
\tag{13}
\]

Here \(n=3s\), and \(P_H^{q+1}\) has string-top exponent

\[
n-(q+1)=s-4.
\tag{14}
\]

Since \(\eta_i^4=0\), the least \(x\)-exponent in \(\Omega_i^s\) is \(s-3\). Thus for \(s\ge4\) every power, and every polynomial multiplier covered by (5), kills \(P_H^{q+1}\).

For an arbitrary actual \(\beta\in\Lambda^qW\), define

\[
\begin{aligned}
A_{\mathrm{even}}(q)
&=\binom{3q-9}{q+1}-\binom{3q-9}{q-1},\\
B_{\mathrm{even}}(q)
&=\dim\Lambda^{2q+1}W
=\binom{3q-3}{q-4}.
\end{aligned}
\tag{15}
\]

The common column kernel in \(H_\beta^{q+1}\) has dimension at least

\[
\boxed{\quad
A_{\mathrm{even}}(q)-B_{\mathrm{even}}(q)-(3q-3).
\quad}
\tag{16}
\]

Using \(\binom{3q-9}{q-3}\) as base, the numerator again has limiting ratio \(16-4=12\). Adding six ambient directions contributes the inverse factor \((2/3)^6\), while replacing the target lower index \(q-3\) by \(q-4\) contributes a factor \(2\). Thus

\[
\boxed{\quad
\frac{A_{\mathrm{even}}(q)}{B_{\mathrm{even}}(q)}
\longrightarrow
(16-4)\,2\left(\frac23\right)^6
=\frac{512}{243}>1.
\quad}
\tag{17}
\]

As before, (16) is positive for every sufficiently large odd \(q\). This rules out the entire fixed-core architecture on the even space of dimension \(3q-3\).

The dimension in (13) is essential. The ratio in (17) is not a count for an odd space of dimension \(3q-2\) with a six-dimensional carrier and an extra direction: the unrestricted coefficient in that extra direction introduces another cycle equation. The odd-dimensional conclusion is instead supplied by the five-dimensional carrier calculation (6)–(12).

## Explicit sufficient range

The preceding asymptotic signs admit simple uniform rational bounds. Factorial cancellation in (9) gives

\[
\frac{A_{\mathrm{odd}}(q)}{B_{\mathrm{odd}}(q)}
=\frac{8(q-6)(2q-7)(2q-3)(2q-1)(2q+1)}
{(q+1)(3q-6)(3q-4)(3q-3)(3q-2)}.
\tag{18}
\]

The ratios \((q-6)/(q+1)\), \((2q-7)/(3q-6)\), and \((2q-3)/(3q-4)\) increase with \(q\); the remaining two paired ratios in (18) are greater than \(2/3\). Therefore, for all \(q\ge23\),

\[
\frac{A_{\mathrm{odd}}(q)}{B_{\mathrm{odd}}(q)}
\ge\frac{32}{9}\frac{17}{24}\frac{13}{21}\frac{43}{65}
=\frac{2924}{2835}>\frac{33}{32}.
\tag{19}
\]

Put \(m=3q-2\ge67\). Since \(2\le q-3\le m/2\), one has \(B_{\mathrm{odd}}(q)\ge\binom m2\). Hence the lower bound (10) is strictly greater than

\[
\frac1{32}\binom m2-m
=m\left(\frac{m-1}{64}-1\right)>0.
\tag{20}
\]

Likewise, cancellation in (15) gives

\[
\frac{A_{\mathrm{even}}(q)}{B_{\mathrm{even}}(q)}
=\frac{16(q-8)(2q-9)(2q-5)(2q-3)(2q-1)(2q+1)}
{(q+1)(3q-8)(3q-6)(3q-5)(3q-4)(3q-3)}.
\tag{21}
\]

The first three ratios \((q-8)/(q+1)\), \((2q-9)/(3q-8)\), and \((2q-5)/(3q-6)\) increase, and the last three are greater than \(2/3\). Thus for \(q\ge21\),

\[
\frac{A_{\mathrm{even}}(q)}{B_{\mathrm{even}}(q)}
\ge\frac{128}{27}\frac{13}{22}\frac35\frac{37}{57}
=\frac{30784}{28215}>\frac{13}{12}.
\tag{22}
\]

Now \(m=3q-3\ge60\) and \(B_{\mathrm{even}}(q)\ge\binom m2\), so (16) is greater than \(\binom m2/12-m>0\). These are sufficient uniform ranges, not claims of optimal onset. Only scalar factorial identities and monotone rational inequalities are used.

## Consequence for the proposed multiplier family

Both obstructions apply to full paired-cube collections of powers whenever the carrier and ambient dimensions have the specified values. They also apply to families such as

\[
x^{s-2}Q_iQ_j,\qquad Q_i\in\mathbb Cx+\Lambda^2U,
\]

because these lie in the polynomial class (5). Taking eight powers, ten polarized quadratic products, or arbitrarily many members of the same algebra does not repair the obstruction.

A viable bounded-column construction must therefore leave this fixed-core architecture, for example by varying the restriction of the quadrics to \(H\) or introducing mixed \(H\)-carrier terms. The theorem does not assert that either modification by itself suffices.
