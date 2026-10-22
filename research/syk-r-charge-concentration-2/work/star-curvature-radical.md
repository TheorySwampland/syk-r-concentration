# A large line-star radical eliminates curvature

Date: 2026-10-22. Status: complete theoretical deduction from the accepted all-line seed and the local argument in [the line-factor-free curvature note](line-factor-free-star-curvature.md); not independently reviewed. No finite-parameter multiplication calculation was performed.

The remaining global step in that note closes for every even \(r\ge10\). With
\[
q=3r-1,\qquad u=7r+1,\qquad
R=\binom{4r+1}{r},
\]
take the same generic coefficient \(\beta\in\Lambda^qU\), \(\dim U=u\), and
\[
Z=\ker\!\left(\beta:\Lambda^{2r+1}U
\longrightarrow\Lambda^{5r}U\right).
\]
If \(K\subset\Lambda^rU\) has codimension \(c<R\), and
\[
F:K\longrightarrow\Lambda^{r+1}U,
\qquad
G(\eta,\theta)=\eta F(\theta)-\theta F(\eta)\in Z,
\tag{1}
\]
then
\[
\boxed{\quad G=0,\qquad F(\eta)=\eta w
\text{ for a unique }w\in U.\quad}
\tag{2}
\]
The argument requires no upper bound on \(\dim Z\), no spanning theorem for all line-factor classes, and no separate gluing of locally reconstructed vectors. Its input from the preceding note is that \(Z\) contains no nonzero form with a linear factor and that \(F\) preserves every line star.

## Size of the line-star span

Let \(U\) have dimension \(u\), let \(1\le r\le u\), and let \(K\subset\Lambda^rU\) have codimension \(c\). Define
\[
K_x=K\cap x\Lambda^{r-1}U,
\qquad
S_K=\operatorname{span}_{x\ne0}K_x.
\]
Then
\[
\boxed{\quad
\operatorname{codim}_{\Lambda^rU}S_K
\le\frac ur\,c.
\quad}
\tag{3}
\]

Choose a basis \(e_1,\ldots,e_u\) of \(U\), and put
\[
M_i=e_i\Lambda^{r-1}U,
\qquad T=S_K^\perp\subset(\Lambda^rU)^*.
\]
Restriction of \(T\) to \(M_i\) annihilates \(K\cap M_i\). Its rank is consequently at most
\[
\operatorname{codim}_{M_i}(K\cap M_i)\le c.
\tag{4}
\]

Index the coordinate basis of \(\Lambda^rU\) by its \(r\)-element supports. Choose a set \(P\) of \(\dim T\) coordinate positions for which the projection \(T\to\mathbb C^P\) is an isomorphism; these are pivot columns of any matrix for a basis of \(T\). Let \(I_i\) be the supports containing \(i\). Projection of \(T\) onto \(I_i\) has rank at least \(|P\cap I_i|\), because its further projection to \(P\cap I_i\) is surjective. Each support in \(P\) contains exactly \(r\) indices, so
\[
r\dim T
=\sum_{i=1}^u|P\cap I_i|
\le\sum_{i=1}^u\operatorname{rank}(T\to M_i^*)
\le uc.
\]
Since \(\dim T=\operatorname{codim}S_K\), this proves (3). The proof uses fixed coordinate projections and introduces no degeneration or jump of a star intersection.

## Radical and triple identity

The following lemma applies in every parity. Let
\[
F:K\longrightarrow\Lambda^{r+t}U,
\qquad
G(\eta,\theta)=\eta F(\theta)-(-1)^r\theta F(\eta),
\]
where \(t\ge0\). Suppose \(G(K,K)\subset Z\subset\Lambda^{2r+t}U\), and assume
\[
Z\cap x\Lambda^{2r+t-1}U=0,
\qquad
F(K_x)\subset x\Lambda^{r+t-1}U
\quad(x\ne0).
\tag{5}
\]
If \(\eta\in K_x\) and \(\theta\in K\), both terms of \(G(\eta,\theta)\) are divisible by \(x\). The first condition in (5) therefore implies
\[
G(K_x,K)=0,
\qquad G(S_K,K)=0.
\tag{6}
\]
This strengthens the earlier same-star conclusion to a radical statement involving every second argument.

Put \(\varepsilon=(-1)^r\). Direct expansion gives
\[
\zeta G(\eta,\theta)
=\varepsilon\eta G(\zeta,\theta)
-\theta G(\zeta,\eta).
\tag{7}
\]
The two terms involving \(F(\zeta)\) cancel because \(\theta\eta=\varepsilon\eta\theta\). By (6), equation (7) gives
\[
S_K\,G(K,K)=0.
\tag{8}
\]

Every nonzero \(z\in\Lambda^{2r+t}U\) has multiplication rank
\[
\operatorname{rank}\!\left(z:\Lambda^rU
\longrightarrow\Lambda^{3r+t}U\right)
\ge\binom{u-2r-t}{r}.
\tag{9}
\]
For completeness, choose a nonzero coefficient of \(z\), with coordinate support \(A\) of size \(2r+t\), and split \(U=U_A\oplus U_B\). Multiplication on \(\Lambda^rU_B\), followed by projection to the component with full \(U_A\)-degree, is multiplication by that nonzero coefficient times the volume of \(U_A\). It is injective. This proves (9).

If \(z=G(\eta,\theta)\ne0\), equation (8) puts \(S_K\) inside its kernel. Equations (3) and (9) imply
\[
\binom{u-2r-t}{r}
\le\operatorname{codim}S_K
\le\frac ur\,c.
\]
We have therefore proved the general sufficient criterion
\[
\boxed{\quad
\frac ur\,c<\binom{u-2r-t}{r}
\quad\Longrightarrow\quad G=0,
\text{ under (5).}\quad}
\tag{10}
\]
It replaces the earlier upper bound on \(\dim Z\) by the absence of linear factors in \(Z\).

## The first excluded star range

Return to \(t=1\), even \(r\ge10\), and \(u=7r+1\). The preceding curvature note proves, on one nonempty full-coefficient open chosen before \(K,F\), that
\[
Z\cap x\Lambda^{2r}U=0\quad(x\ne0).
\tag{11}
\]
Its odd-source rigidity argument also proves
\[
F(K_x)\subset x\Lambda^rU
\tag{12}
\]
whenever \(c<R\), for every even \(r\ge6\). Thus (5) holds in the entire range now considered.

The numerical requirement in (10) follows uniformly from
\[
\frac{\binom{5r}{r}}{\binom{4r+1}{r}}
=\prod_{j=0}^{r-1}\frac{5r-j}{4r+1-j}
\ge\left(\frac{5r}{4r+1}\right)^r
\ge\left(\frac{50}{41}\right)^{10}
>\frac{71}{10}
\ge7+\frac1r.
\tag{13}
\]
The third inequality uses that \(5r/(4r+1)\) increases with \(r\). The strict rational inequality can be checked without approximation: \((50/41)^5>8/3\), hence its square exceeds \(64/9>71/10\). Because \(c<R\), (13) gives
\[
\frac{7r+1}{r}\,c<\binom{5r}{r}.
\]
Criterion (10) forces \(G=0\).

Finally, the established [monomial reconstruction theorem](monomial-star-reconstruction.md) applies to the resulting compatibility equation. Its independent condition is
\[
c<\binom{u-2r-1}{r}=\binom{5r}{r},
\]
which follows from \(c<R\) and (13). It gives the unique vector \(w\) in (2). This proves the stated theorem with the actual coefficient kernel retained throughout.

## Full coefficient-action consequence

There is also a useful effective version at every even \(r\ge4\), including the values below the full-threshold range. At \(q=3r-1\), \(u=7r+1\), put
\[
R_{\mathrm{eff}}(r)=
\min\left\{
\binom{4r+1}{r},
\binom{6r-2}{r-1},
\left\lceil\frac{r}{7r+1}\binom{5r}{r}\right\rceil
\right\}.
\tag{14a}
\]
If the integer \(c<R_{\mathrm{eff}}(r)\), the second term gives exactly the strict odd-source rigidity threshold needed for line preservation in the preceding note. The third gives the strict inequality \((u/r)c<\binom{5r}{r}\): for an integer \(c\), \(c<\lceil a\rceil\) implies \(c<a\). The same radical proof therefore yields \(G=0\), and monomial reconstruction follows because \(c<\binom{5r}{r}\). The first term retains the final physical multiplication-rank contradiction. Thus the primary wall action and the smallest secondary-corner action are at least \(R_{\mathrm{eff}}(r)\) for every even \(r\ge4\). This is one general binomial formula, with no finite-instance rank input. For even \(r\ge10\), the preceding comparisons show \(R_{\mathrm{eff}}(r)=\binom{4r+1}{r}\).

The coefficient-star theorem extends to the additional parameter family
\[
\boxed{\quad q=3r-1,\qquad r\ge10\text{ even}.\quad}
\tag{14}
\]
More precisely, for every \(n\ge3q+2\), a nonempty open in the full coefficient space \(\Lambda^q\mathbb C^n\), chosen before \(\alpha\), has
\[
\operatorname{codim}
\{\gamma\in\Lambda^{q-1}W:
\alpha\gamma\in\beta\Lambda^qW\}
\ge\binom{n-2q+r}{r}
\tag{15}
\]
for every \(\alpha\in\Lambda^{q+1}W\setminus\beta W\).

For every \(n\ge3q+1\), another common nonempty full-coefficient open has, simultaneously for every \(r\le\ell\le q-2\),
\[
\operatorname{codim}
\{\gamma\in\Lambda^\ell W:
\gamma\alpha\in\beta\Lambda^{\ell+1}W\}
\ge\binom{n-q-\ell+r-1}{r}
\tag{16}
\]
for every \(\alpha\notin\beta W\). No cycle hypothesis on \(\alpha\) is imposed.

Here is the dimension check and proof of this extension. In the primary construction of [the unified star note](unified-star-route.md), the actual quotient has
\[
u=n-q+1+r\ge2q+r+3=7r+1.
\]
At the smallest dimension \(n=3q+2\), the local theorem (2) supplies the formerly missing compatibility on that quotient, with threshold \(R=\binom{4r+1}{r}\). The physical division map is the one constructed in that note, so its curvature belongs to the actual kernel \(Z\) required in (1).

For \(n\ge3q+3\), the quotient instead satisfies
\[
u\ge7r+2=q+4r+3.
\tag{17}
\]
This is exactly the existing smaller injection seed for multiplication in degree \(2r+1\). Its other hypothesis, \(2r+1\le q-2\), holds already for \(r\ge4\). Thus the original literal-injection argument applies at every larger \(n\); no extension of the radical inequality (13) is needed.

In the lower-coefficient construction, the quotient dimension is
\[
u=n-\ell+r\ge2q+r+3=7r+1.
\]
Equality occurs only at \(n=3q+1,\ell=q-2\), where (2) applies again. Every other allowed pair has \(u\ge7r+2\), so (17) and the original injection argument apply.

For each fixed support, projection from the ambient full coefficient space to the quotient coefficient space is surjective. The required good-quotient condition consequently defines a nonempty ambient coefficient open, and for a coefficient in that open it holds on a dense open of support planes. This condition precedes \(\alpha\), just as in the original argument. The finitely many lower degrees can be imposed simultaneously.

After compatibility is established in these two ways, the established monomial reconstruction, actual-primitive, pole-removal, and incoming-boundary steps of the unified note apply unchanged. Their independent inequalities still hold: \(q\ge2r\), the primary support dimension \(q-1-r=2r-2\) is at least three, and the target codimension \(\binom{u-q-1}{r}\) is at most the monomial reconstruction bound \(\binom{u-2r-1}{r}\). They prove (15)–(16) with all quotients and maps coming from the same coefficient.

At the two smallest corners, the improved target is \(\binom{q+r+2}{r}=\binom{4r+1}{r}\). This is a uniform coefficient-action theorem for infinitely many interaction orders, rather than a numerical witness. It still does not give an upper bound on the wall cohomology or construct a coefficient attaining the corank required for RC. Universal RC therefore remains unresolved.

## Degree-adapted injection

The same dimension check also sharpens the original lower-coefficient theorem outside the special family (14). Its actual hypotheses can be stated as
\[
q\text{ odd},\quad r\ge2,\quad r\le\ell\le q-2,
\quad n\ge3q+1,\quad q\ge2r+3,
\quad n-\ell+r\ge q+4r+3.
\tag{17a}
\]
Under (17a), a common nonempty full-coefficient open has the rank bound (16), simultaneously for all applicable \(r,\ell\). The proof is the existing literal-injection and reconstruction proof: the last inequality is exactly the required quotient dimension, and \(q\ge2r+3\) is exactly the seed's degree condition. The stronger old assumption \(q\ge3r\) was sufficient for the smallest possible quotient dimension, rather than necessary at each coefficient degree.

For example, on the odd wall \(n=3q+2\), write \(\ell=q-s\), \(s\ge2\). Every integer
\[
2\le r\le
\min\left\{
q-s,
\left\lfloor\frac{q+s-1}{3}\right\rfloor,
\left\lfloor\frac{q-3}{2}\right\rfloor
\right\}
\tag{17b}
\]
therefore yields
\[
\operatorname{codim}
\{\gamma\in\Lambda^{q-s}W:
\gamma\alpha\in\beta\Lambda^{q-s+1}W\}
\ge\binom{q+s+r+1}{r}
\tag{17c}
\]
for every \(\alpha\notin\beta W\), on a coefficient open fixed before \(\alpha\). Here \(s\) ranges over coefficient degrees, not over separately chosen primitive coefficients. All the action maps still use the same \(\beta\).

## Why spanning is unnecessary

In fact \(S_K=K\) is false even at codimension much smaller than the target \(R\). Let \(U=A\oplus W\), with \(\dim A=r+2\), \(\dim W=6r-1\), and let \(\omega\) be a nondegenerate two-form on \(A\). For even \(r\), set
\[
\alpha_0=\omega^{r/2},\qquad
L=\bigoplus_{j=0}^{r-2}\Lambda^jA\otimes\Lambda^{r-j}W,
\qquad K=\mathbb C\alpha_0\oplus L.
\tag{18}
\]
Multiplication \(x\mapsto x\alpha_0\) on \(A\) is an isomorphism \(A\to\Lambda^{r+1}A\), as follows directly from a symplectic basis. If \(x(\lambda\alpha_0+\beta)=0\), with \(\lambda\ne0\), \(\beta\in L\), the \(A\)-degree-\(r+1\) and \(A\)-degree-\(r\) components force \(x_A=0\) and \(x_W=0\), respectively. Hence every line-factor vector of \(K\) lies in \(L\). Since \(L\) is spanned by line-factor coordinate monomials, \(S_K=L\ne K\).

Here
\[
\operatorname{codim}K
=\binom{r+2}{2}+(6r-1)\binom{r+2}{3}-1
<R\qquad(r\ge6).
\]
For example, uniformly for \(r\ge6\), the displayed polynomial is less than \(2r^4\), while \(R\ge\binom{4r+1}{4}\ge27r^4/8\). Thus a proof requiring exact star spanning would fail in the intended range. The quantitative bound (3), together with the physical curvature identity, avoids this obstruction.
