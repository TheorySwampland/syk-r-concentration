# A contraction obstruction in the three-quasihole family

Date: 2026-10-08. Author: /root/generic_rc_independent_reset. Status: complete contributor derivation. The contraction and parity argument received an independent component audit by /root/generic_rc_independent_reset/generic_descent_check. No coefficient trial, differential-rank computation, or change to an earlier source was used.

Let \(q\ge3\) be odd, let \(V=\operatorname{Sym}^{3q}\mathbb C^2\), and put \(N=3q+1\). The three-quasihole family consists of
\[
C_P=\Delta_q(z)^3P(z)\in\Lambda^qV,
\qquad \deg_{z_i}P\le3,\quad P\text{ symmetric}.
\tag{1}
\]
If the binary expansion of \(q\) contains adjacent ones, every form in the highest \(SL_2\) component of this family fails the fixed-form RC conclusion at degree \(q\). The candidate \(P=1+e_q^3\), and its entire two-term pencil, fail for every odd \(q\ge3\) by a stronger carrier-involution bound below. This is an obstruction for a proper subfamily, not a counterexample to generic RC or an exclusion of the full family (1).

## Contraction identity

Use the ascending Vandermonde and standard increasing Slater convention, with \(v_j=X^{3q-j}Y^j\), \(0\le j\le3q\). The alternating polynomial
\[
\Omega=\Delta_{q+1}(z)^3\in\Lambda^{q+1}V
\tag{2}
\]
is nonzero. Its homogeneous binary expression is a product of pair brackets cubed, with degree \(3q\) in each slot. Thus \(\Omega\) is \(SL_2\)-invariant. Its exterior degree \(q+1\) is even.

For \(\ell\in V^*\), define \(C(\ell)=\iota_\ell\Omega\), with interior product acting in the first slot. Let \(\mathrm{ev}_t\) be evaluation at affine \(t\), and let \(\mathrm{ev}_\infty=v_{3q}^*\) extract the highest coefficient. Evaluation of the last slot gives
\[
\Omega(x_1,\ldots,x_q,t)
=\Delta_q(x)^3\prod_i(t-x_i)^3.
\]
Since \(q\) is odd, moving the evaluated slot to the first position contributes a minus sign. Consequently
\[
C(\mathrm{ev}_\infty)=-C_0,\qquad
C(\mathrm{ev}_0)=C_3,\qquad
C_0=\Delta_q^3,\quad C_3=\Delta_q^3e_q^3.
\tag{3}
\]
In particular,
\[
C_0+C_3=C(\mathrm{ev}_0-\mathrm{ev}_\infty).
\tag{4}
\]
Its explicit carrier below is the span of \(v_1,\ldots,v_{3q-1},v_0+v_{3q}\).

The map \(V^*\to\Lambda^qV\), \(\ell\mapsto C(\ell)\), is equivariant and nonzero. Since \(V^*\) is irreducible, it is injective. Its image \(T_q\) therefore has dimension \(3q+1\) and is an irreducible representation of highest weight \(3q\). The full parameter space in (1) is the symmetric power of the four-dimensional cubic polynomial space, of dimension \(\binom{q+3}{3}\); its highest weight \(3q\) occurs once. Hence \(T_q\) is exactly its highest \(SL_2\) component.

Equivalently, evaluations span \(V^*\), so
\[
T_q=\operatorname{span}\left\{
\Delta_q(x)^3\prod_i(a+bx_i)^3:(a,b)\ne(0,0)
\right\}.
\tag{5}
\]
This identifies the whole component, not merely the two-term candidate.

## Hyperplane carrier

For nonzero \(\ell\), put \(W=\ker\ell\), of dimension \(3q\). Since \(\iota_\ell^2=0\),
\[
\iota_\ell C(\ell)=0,\qquad C(\ell)\in\Lambda^qW.
\tag{6}
\]
The second statement follows by choosing \(u\) with \(\ell(u)=1\) and using \(\Lambda^qV=\Lambda^qW\oplus u\wedge\Lambda^{q-1}W\). The contraction map's injectivity also gives \(C(\ell)\ne0\).

For \(\ell=0\), the form is zero and already has nonzero cohomology in degree \(q\). We henceforth treat \(\ell\ne0\).

Choose a volume on \(W\), and define on \(\Lambda^qW\)
\[
B_C(\alpha,\beta)=[\operatorname{vol}_W]\,
\alpha\wedge C\wedge\beta.
\tag{7}
\]
Because \(q\) is odd, \(B_C\) is alternating. Perfect complementary-degree pairing identifies its radical with \(\ker(C\wedge-:\Lambda^qW\to\Lambda^{2q}W)\). The radical contains the nonzero vector \(C\), since \(C\wedge C=0\).

If \(A=\binom{3q}{q}\) is even, an alternating form on the \(A\)-dimensional space \(\Lambda^qW\) has even-dimensional radical. Therefore
\[
\dim\ker(C\wedge-:\Lambda^qW\to\Lambda^{2q}W)\ge2,
\qquad \dim H_C^q(W)\ge1.
\tag{8}
\]
The second inequality subtracts the actual incoming image \(\mathbb C C\) from \(\Lambda^0W\). Adding the one-dimensional spectator \(u\) preserves these nonboundary classes: a degree-\(q\) boundary in \(V=W\oplus\mathbb C u\) still lies in the same incoming line \(\mathbb C C\). Thus \(\dim H_C^q(V)\ge1\).

## Two-term candidate

For \(C=C_0+C_3\), use the monomial reversal \(A v_j=v_{3q-j}\). Put \(h=(q-1)/2\) and \(n=(3q+1)/2=3h+2\). On \(V\), the two eigenspaces of \(A\) have equal dimension \(n\). However, the carrier \(W=\ker(v_0^*-v_{3q}^*)\) removes one negative-eigenvalue quotient line, so the eigenspace dimensions on \(W\) are \(n,n-1\).

Reciprocating the Vandermonde cube interchanges \(C_0,C_3\) with common sign \(s=(-1)^h\). Hence
\[
AC=sC,\qquad \det(A|W)=(-1)^{n-1}=-s.
\tag{9}
\]
The actual middle pairing (7) therefore satisfies
\[
B_C(A\alpha,A\beta)=\frac{\det(A|W)}s B_C(\alpha,\beta)
=-B_C(\alpha,\beta).
\tag{10}
\]
It pairs only opposite reversal eigenspaces in \(\Lambda^qW\). Their dimension difference in absolute value is
\[
\begin{aligned}
b_q&=\left|\operatorname{tr}(\Lambda^q(A|W))\right|
=\left|[t^q](1+t)^n(1-t)^{n-1}\right|\\
&=\binom{n-1}{h}
=\binom{(3q-1)/2}{(q-1)/2}.
\end{aligned}
\tag{11}
\]
Thus its radical has dimension at least \(b_q\), and the same incoming-boundary argument gives \(\dim H_C^q(V)\ge b_q-1>0\) for every odd \(q\ge3\). For example, the lower bounds are \(3\) at \(q=3\) and \(20\) at \(q=5\).

This also applies to \(C_0+tC_3\) for every \(t\): for \(t\ne0\), rescaling all affine variables makes the relative coefficient equal to one, because it changes by a \(3q\)-th power. The endpoint \(t=0\) inherits the kernel bound by rank semicontinuity; the other projective endpoint follows in the same way. The equal eigenspace dimensions on the full \(V\) would not give this bound. The hyperplane carrier in (6) is the essential additional step.

## Parity and physical scope

Lucas's binary coefficient rule gives
\[
\binom{3q}{q}\text{ odd}
\quad\Longleftrightarrow\quad
q+(2q)\text{ has no binary carry}
\quad\Longleftrightarrow\quad
q\,\&\,(2q)=0.
\tag{12}
\]
The bitwise overlap with a one-place shift is nonzero exactly when \(q\) has adjacent ones. One may obtain the coefficient rule directly from \((1+t)^{2^j}=1+t^{2^j}\) over \(\mathbb F_2\). Thus (8) applies to all of \(T_q\), for example, at \(q=3,7,11,13,15\). Parity alone does not exclude every nonzero element of \(T_q\) at \(q=5,9,17,21\), whose binary expansions have no adjacent ones.

At \(N=3q+1\), degree \(q\) is strictly below the closed lower endpoint \((N-q)/2=q+\tfrac12\). It also lies in a nonzero-index residue: the ordinary residue-zero index is
\[
\chi_0
=1-\binom{3q+1}{q}+\binom{3q+1}{2q}-(3q+1)
=\frac{q}{q+1}\binom{3q+1}{q}-3q>0.
\tag{13}
\]
The positivity holds for \(q\ge3\), for example by \(\binom{3q+1}{q}\ge\binom{3q+1}{2}>3(q+1)\). The degree in that residue nearest \(N/2\) is \(2q\), whereas (8) forces a nonboundary class at \(q\). Hence the stated forms fail the fixed-form concentration requirement.

For the values of \(q\) covered by (12), a successful choice inside (1) must therefore have a nonzero component outside \(T_q\). This is only a necessary condition: no lower-component choice is proved to repair the defect, and no assertion about the generic full three-quasihole family follows. A general element of \(T_q\) when \(\binom{3q}{q}\) is odd remains undecided; the particular two-term pencil is excluded by (9)--(11) for all odd \(q\).

## Provenance

The [two-quasihole inversion source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-two-quasihole-inversion-obstruction.md) and [cross-product matching source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-two-quasihole-cross-product-matching.md) were read in full to distinguish their endpoint and reciprocal-subfamily scope. The argument here identifies a new actual carrier: contraction of the invariant even form (2), followed by the alternating middle pairing on that carrier. The reversal-pairing estimate itself uses the mechanism of equations (12)--(13) in the archived inversion source; the new carrier reduction makes it applicable at \(N=3q+1\). The author and contributor independently checked the contraction sign, the full component identification, the incoming-boundary count, and the binary parity condition. The contributor supplied the stronger reversal bound after carrier reduction, which the author independently checked. No whole-family exclusion is inferred.
