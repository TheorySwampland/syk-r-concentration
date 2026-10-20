# BGG line fiber and critical quotient

Date: 2026-10-20. Status: exact fiber calculation and support identification; no new RC vanishing. This continues the [second-syzygy reduction](exterior-syzygy-gap-route.md). The coefficient is unchanged throughout every quotient and induced map.

The main conclusion is that, on the accepted lower-gap open at \(N=3q+3\), the BGG sheaf relevant to the missing \(H_\beta^{q+1}\) has support exactly on lines \(L\) for which
\[
H_{\beta\bmod L}^{q}\ne0.
\]
Base change at this particular cohomological position follows from the lower gap; it is not assumed for arbitrary sheaf homology. Even this exact support description leaves the initial graded piece unresolved.

## Linear differential on the principal quotient

Let \(q\ge3\) be odd, \(V=W\oplus\mathbb C\ell\), \(F=\Lambda W\), and
\[
\beta=\beta_0+\ell\gamma,\qquad
\beta_0\in\Lambda^qW,\quad
\gamma\in\Lambda^{q-1}W,\quad
A=\Lambda V/(\beta).
\]
Write \(K_0=\operatorname{Ann}_F(\beta_0)\) and \(I_0=(\beta_0)\). The homology of the degree-one differential \(\ell\wedge-\) on \(A\) is
\[
\boxed{
H^p(A,\ell\wedge-)
\cong
\operatorname{im}\!\left(
\gamma:H_{\beta_0}^{p-q+1}\longrightarrow H_{\beta_0}^{p}
\right).
}
\tag{1}
\]
The image, rather than the kernel of this coefficient action, is essential.

To prove (1), represent an element of \(\Lambda V\) as \(a+\ell b\). Since \(q\) is odd,
\[
\beta(x+\ell y)=\beta_0x+\ell(\gamma x-\beta_0y).
\tag{2}
\]
Consequently, \(\ell a\) lies in \((\beta)\) precisely when
\[
a\in\gamma K_0+I_0.
\]
Modulo the boundaries \(\ell A\), a cycle \(a+\ell b\) is represented by \(a\), and two such representatives differ by \(I_0\). Thus
\[
H(A,\ell\wedge-)\cong(\gamma K_0+I_0)/I_0.
\]
Because \(\gamma\) has even degree, \(\gamma K_0\subset K_0\) and \(\gamma I_0\subset I_0\), giving (1) with the displayed degree shift.

The quotient form \(\beta\bmod\mathbb C\ell\) is intrinsic. Changing the complement changes \(\gamma\) by a contraction of \(\beta_0\). Such a contraction acts trivially on \(H_{\beta_0}\): for a cycle \(x\),
\[
(\iota_\varphi\beta_0)x=\beta_0(\iota_\varphi x).
\]
Thus the induced action in (1) does not depend on the chosen complement. Choosing a generator of the line only trivializes a one-dimensional factor.

## What the accepted lower gap supplies

Now take \(N=\dim V=3q+3\) and assume only the already established condition
\[
H_\beta^j=0\qquad(j\le q).
\tag{3}
\]
The missing \(H_\beta^{q+1}=0\) is not assumed.

The actual one-variable extension gives
\[
0\longrightarrow
\operatorname{coker}\!\left(
\gamma:H_{\beta_0}^{p-q}\to H_{\beta_0}^{p-1}
\right)
\longrightarrow H_\beta^p
\longrightarrow
\ker\!\left(
\gamma:H_{\beta_0}^{p}\to H_{\beta_0}^{p+q-1}
\right)
\longrightarrow0.
\tag{4}
\]
Starting in degree zero and using (3), its left term gives
\[
H_{\beta_0}^{r}=0\qquad(r<q)
\tag{5}
\]
for **every** line, not merely a general line. Its right term at \(p=q\) then gives
\[
\gamma:H_{\beta_0}^{q}\hookrightarrow H_{\beta_0}^{2q-1}.
\tag{6}
\]
At \(p=q+1\), the left term gives the familiar critical-class injection
\[
H_{\beta_0}^{q}\hookrightarrow H_\beta^{q+1},
\tag{7}
\]
since \(H_{\beta_0}^{1}=0\).

Combining (1), (5), and (6),
\[
H^p(A,\ell\wedge-)=0\quad(p<2q-1),
\qquad
H^{2q-1}(A,\ell\wedge-)\cong H_{\beta_0}^{q}.
\tag{8}
\]
The last isomorphism uses the injective action \(\gamma\) and a chosen line generator. Duality on the \((3q+2)\)-dimensional quotient additionally shows that the linear-differential homology can occur only in the four degrees \(2q-1,\ldots,2q+2\).

## Justified BGG base change

Retain the previous notation
\[
S=\operatorname{Sym}(V^*),\qquad
\mathcal L_\beta^{-p}=S(-p)\otimes A_p^*,\qquad
M_\beta=H^{1-2q}(\mathcal L_\beta).
\]
Let \(\mathscr L_\beta=\widetilde{\mathcal L_\beta}\) on \(\mathbb P(V)\). After choosing a nonzero generator \(\ell\) of a point \(L\), its termwise fiber is the dual linear-differential complex. Therefore
\[
H^{-p}\!\left(\mathscr L_\beta\otimes k(L)\right)
\cong H^p(A,\ell\wedge-)^*,
\tag{9}
\]
with the tautological line factors trivialized.

In general, (9) is not an identification with the fiber of a homology sheaf. Here the following elementary lemma supplies exactly the needed base change.

**Top-degree base-change lemma.** Let \(\mathscr K^\bullet\) be a bounded complex of vector bundles. If every fiber is exact in all degrees greater than \(t\), then
\[
\mathcal H^t(\mathscr K^\bullet)\otimes k(x)
\cong H^t(\mathscr K^\bullet\otimes k(x))
\]
for every point \(x\). Indeed, start with the highest term and use fiber surjectivity to split off a contractible summand locally. Repeat down through degree \(t+1\). The remaining complex ends in degree \(t\), where homology is a cokernel and therefore commutes with residue-field base change. Flatness of that cokernel is unnecessary.

Equation (8) supplies this lemma's hypothesis with \(t=1-2q\). Hence
\[
\boxed{
\widetilde M_\beta\otimes k(L)
\cong
(H_{\beta\bmod L}^{q})^*
}
\tag{10}
\]
after trivializing the line factor. In particular, the fiber dimension is exactly \(h_{\beta\bmod L}^q\), and Nakayama gives the set-theoretic equality
\[
\boxed{
\operatorname{Supp}\widetilde M_\beta
=
D_\beta
:=\{L\in\mathbb P(V):H_{\beta\bmod L}^{q}\ne0\}.
}
\tag{11}
\]
This does not identify a scheme structure or multiplicity on the critical locus.

## Critical stratum and dimension transfer

For \(d\ge1\), put
\[
B_d(\beta)=\{L:h_{\beta\bmod L}^{q}=d\},
\qquad b_d=\dim B_d(\beta).
\]
The projectivized BGG sheaf over \(B_d(\beta)\) has fibers of dimension \(d-1\), hence total dimension \(b_d+d-1\). The actual line-factor classes injected by (7) have parameter-image dimension at most this same number.

This identifies the dimension expression in the [critical-stratum action criterion](uniform-wall-critical-stratum.md) with a BGG fiber invariant. Its current coefficient-codimension estimates concern a different dimension: a coefficient on \(3q+1\) variables and quotients on \(3q\) variables. They do not automatically apply to the present quotients on \(3q+2\) variables.

For the present problem, let \(Z_{\ge d}\subset\Lambda^q\mathbb C^{3q+2}\) be the locus \(h^q\ge d\), of codimension \(c_d\). Universal restriction to \(V/L\) is a surjective vector-bundle map over \(\mathbb P(V)\). Thus the corresponding incidence has dimension
\[
\dim\Lambda^qV+(3q+2)-c_d.
\]
For generic \(\beta\), it follows that
\[
b_d\le3q+2-c_d,
\tag{12}
\]
with the stratum absent if the right side is negative. The needed \(c_d\), or a uniform bound on the largest critical \(d\), is still unknown here.

## Remaining graded obstruction

The desired first-gap conclusion is
\[
(M_\beta)_{2q+1}=0,
\]
not merely a support statement about \(\widetilde M_\beta\). The natural exact sequence begins
\[
0\longrightarrow H^0_{\mathfrak m_S}(M_\beta)_{2q+1}
\longrightarrow (M_\beta)_{2q+1}
\longrightarrow
H^0\!\left(\mathbb P(V),\widetilde M_\beta(2q+1)\right).
\tag{13}
\]
Consequently, even proving that every critical quotient disappears would only force \(\widetilde M_\beta=0\); it would leave possible finite-length homology at the irrelevant origin. Conversely, a bound on the dimension of \(D_\beta\) alone does not determine the global sections in (13).

The new bridge is (1), the justified base change (10), and the exact support description (11). A continuation must also control the initial graded torsion or global sections in (13), or prove a new depth statement that supplies such control. No numerical computation or independent review of an earlier certificate was performed.
