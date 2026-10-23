# Openness from a supported coefficient

Date: 2026-10-23. Author: Lacia research team.

Status: the supported-coefficient promotion and the conditional triangular \(6+4\) implication are proved. The six-odd-multiplier premise is not proved here. Its simplest shared-core specialization fails for all sufficiently large odd \(q\).

The unit [entry](../ENTRY.md) was reread in full. This note uses actual exterior multiplication and general dimension formulas, with no finite-instance calculation, enumeration, or numerical rank certificate.

## Constant rank

Let \(q\ge5\) be odd, let \(\dim R=n=3q-2\), and write \(E=\Lambda R\). Define the nonempty coefficient open

\[
\mathcal U_{q-2}
=\{\gamma\in E^q:\gamma:E^j\longrightarrow E^{j+q}
\text{ is injective for }0\le j\le q-2\}.
\tag{1}
\]

For \(\gamma\in\mathcal U_{q-2}\), the four ranks defining the two relevant cohomology groups are

\[
\begin{aligned}
\operatorname{rank}(\gamma:E^1\to E^{q+1})&=n,\\
\operatorname{rank}(\gamma:E^{q+1}\to E^{2q+1})&=\binom n{q-3},\\
\operatorname{rank}(\gamma:E^{q-2}\to E^{2q-2})&=\binom n{q-2},\\
\operatorname{rank}(\gamma:E^{2q-2}\to E^{3q-2})&=1.
\end{aligned}
\tag{2}
\]

The second and fourth equalities are exterior duality applied to multiplication in degrees \(q-3\) and \(0\). Thus \(H_\gamma^{q+1}\) and \(H_\gamma^{2q-2}\) are algebraic vector bundles on \(\mathcal U_{q-2}\), of respective ranks

\[
x=\binom n{q+1}-\binom n{q-3}-n,
\qquad
y=\binom n q-\binom n{q-2}-1.
\tag{3}
\]

The rank in degree \(q-1\) does not enter either formula. Its possible jump at a supported coefficient creates no jump in these source and target bundles.

Fix any actual even multipliers \(M_1,\ldots,M_m\in E^{q-3}\). They induce a vector-bundle map

\[
H_\gamma^{q+1}\longrightarrow
(H_\gamma^{2q-2})^m,
\qquad [a]\longmapsto([M_i a])_i.
\tag{4}
\]

Consequently, if (4) is injective at one point of \(\mathcal U_{q-2}\), it is injective on a nonempty coefficient open for these same fixed multipliers. This open intersects the accepted nonempty balanced open \(\mathcal U_{q-1}\), because both are nonempty open subsets of the irreducible coefficient space \(E^q\).

## Actual minor

The same conclusion can be expressed without quotient-bundle language. Consider the actual linear map

\[
F_{\gamma,M}:
E^{q+1}\oplus(E^{q-2})^m
\longrightarrow
E^{2q+1}\oplus(E^{2q-2})^m,
\]

\[
F_{\gamma,M}(a,b_1,\ldots,b_m)
=\bigl(\gamma a,\,(M_i a-\gamma b_i)_i\bigr).
\tag{5}
\]

Its kernel always contains the forced tuples

\[
v\longmapsto
\bigl(\gamma v,M_1v,\ldots,M_mv\bigr),
\qquad v\in R.
\tag{6}
\]

On \(\mathcal U_{q-2}\), this forced space has dimension \(n\), and the primitives \(b_i\) in a kernel tuple are unique once \(a\) is fixed. Therefore (4) is injective if and only if

\[
\dim\ker F_{\gamma,M}=n.
\tag{7}
\]

A witness supplies a nonzero minor of size

\[
\binom n{q+1}+m\binom n{q-2}-n.
\tag{8}
\]

Keeping that minor nonzero proves the asserted coefficient open directly. The argument retains \(\gamma a=0\), every actual primitive \(b_i\), and every fixed multiplier \(M_i\).

## Supported triangular witness

Suppose

\[
R=W\oplus\mathbb Cz,\qquad \dim W=3q-3,
\qquad \gamma_0=\beta\in\Lambda^qW,
\tag{9}
\]

where \(\beta\) is injective through degree \(q-2\) on \(\Lambda W\). The decomposition into the parts without and with \(z\) shows that \(\gamma_0\in\mathcal U_{q-2}\). In particular, the preceding openness argument applies even though \(\gamma_0\) is not assumed to lie in \(\mathcal U_{q-1}\).

Assume there are six actual odd multipliers \(B_j\in\Lambda^{q-4}W\) and four actual even multipliers \(C_i\in\Lambda^{q-3}W\) such that both maps

\[
H_\beta^{q+1}
\xrightarrow{(B_j)_{j=1}^6}
(H_\beta^{2q-3})^6,
\qquad
H_\beta^q
\xrightarrow{(C_i)_{i=1}^4}
(H_\beta^{2q-3})^4
\tag{10}
\]

are injective. Choose arbitrary lifts \(A_i=C_i+zD_i\in\Lambda^{q-3}R\). Then the ten even multipliers

\[
zB_1,\ldots,zB_6,A_1,\ldots,A_4
\tag{11}
\]

are jointly injective on \(H_{\gamma_0}^{q+1}\).

Indeed,

\[
H_{\gamma_0}^{q+1}
=H_\beta^{q+1}\oplus zH_\beta^q,
\qquad
H_{\gamma_0}^{2q-2}
=H_\beta^{2q-2}\oplus zH_\beta^{2q-3}.
\tag{12}
\]

The six \(zB_j\) detect the first source component and vanish on the second. Once the first component is zero in cohomology, the remaining four columns act on \(zb\) as \(zC_i b\), and detect the second component by (10). The transverse terms \(zD_i\) do not affect this triangular argument.

Combining (11) with (1)–(8), the same ten fixed multipliers are jointly injective for a nonempty open of actual balanced coefficients \(\gamma\) on \(R\). This is a conditional theorem: it reduces generic promotion to the two supported injections in (10); it does not establish the six-odd-multiplier premise.

## Limitation of one shared symplectic core

Let \(q=2s+3\), let \(\omega\) be symplectic on \(W\), and set

\[
D=\omega^{s-1},\qquad B_j=v_jD.
\tag{13}
\]

The six vectors \(v_j\) may be assumed independent: if their span has smaller dimension, enlarge it to a six-plane, which can only decrease the common kernel. Write \(U=\langle v_1,\ldots,v_6\rangle\), choose \(W=U\oplus H\), and put \(\dim H=3q-9\).

The ambient Lefschetz map

\[
D:\Lambda^{q+1}W\xrightarrow{\sim}\Lambda^{2q-4}W
\tag{14}
\]

is an isomorphism. Thus the literal common kernel of the six products \(B_j a\) is

\[
K_{\mathrm{amb}}
=D^{-1}\!\left((\Lambda^6U)\Lambda^{2q-10}H\right),
\qquad
\dim K_{\mathrm{amb}}=\binom{3q-9}{q+1}.
\tag{15}
\]

For every actual \(\beta\), exterior duality bounds the rank of \(\beta:\Lambda^{q+1}W\to\Lambda^{2q+1}W\) by \(\binom{3q-3}{q-4}\). The source boundary space \(\beta W\) has dimension at most \(3q-3\). Hence the six columns have a nonzero common cohomological kernel whenever

\[
\binom{3q-9}{q+1}
-\binom{3q-3}{q-4}
>3q-3.
\tag{16}
\]

This holds for all sufficiently large odd \(q\), since

\[
\frac{\binom{3q-9}{q+1}}{\binom{3q-3}{q-4}}
\longrightarrow
\frac{2^{11}}{3^6}
=\frac{2048}{729}>1,
\tag{17}
\]

while \(\binom{3q-3}{q-4}/(3q-3)\) grows without bound. The surviving class is an actual \(\beta\)-cycle outside \(\beta W\), and all six products vanish literally. Thus the shared-core choice (13) cannot supply a uniform six-odd-multiplier theorem, even though the supported-coefficient openness argument itself is valid.

More generally, for any fixed number \(r\) of independent vectors and \(B_j=v_jD\), the same argument gives common ambient kernel dimension \(\binom{3q-3-r}{q+1}\), with

\[
\frac{\binom{3q-3-r}{q+1}}{\binom{3q-3}{q-4}}
\longrightarrow 32\left(\frac23\right)^r.
\tag{18}
\]

For every \(r\le8\), this limit is greater than \(1\); at \(r=8\) it is \(8192/6561\). Thus every family of at most eight vector multipliers with this same symplectic core fails for all sufficiently large odd \(q\). Nine columns are necessary before this particular dimension obstruction disappears; no sufficiency assertion for nine columns follows.
