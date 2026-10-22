# Effective reduction of the cubic coefficient

Date: 2026-10-22. Author: Lacia research team.

Status: uniform theoretical deduction, not independently reviewed. For even \(p\ge8\), this note excludes two broad classes of degree-\((p-3)\) input behavior from dominating the square-zero component containing the linear-factor locus at ambient dimension \(3p\). The bounds are effective and do not depend on the number of inputs in the noetherian covariant cover. Pure exterior cubic coefficients remain unresolved. No RC vanishing theorem is claimed.

The unit [entry](../ENTRY.md) was reread in full. No finite parameter instance, exterior multiplication matrix, numerical rank calculation, or enumeration was used. The input is the finite covariant cover and its free graded-commutative interpretation in [square-zero-odd-strength.md](square-zero-odd-strength.md). The relevant component is the one constructed in [square-zero-component-germ.md](square-zero-component-germ.md).

## Statement

Fix even \(p\ge8\). Work first in a free graded-commutative algebra over \(\mathbb C\), with finitely many positive-weight generators, each having parity equal to its weight modulo two. Let \(F\) have weight \(p\) and satisfy \(F^2=0\). Separate all odd generators \(t_1,\ldots,t_s\) of weight \(p-3\):

\[
F=\sum_{j=1}^s t_jG_j+F_0.
\tag{1}
\]

The \(G_j\) have weight three and \(F_0\) uses none of the \(t_j\). The inequality \(2(p-3)>p\) makes this decomposition unique.

Weight-three odd covariants have three possible kinds of term:

\[
G_j=\text{linear combination of weight-three odd generators}
\; +\;\sum_{i,a}c_{j,i,a}x_i y_a
\; +\;H_j(x),
\tag{2}
\]

where \(x_i\) have weight one, \(y_a\) have weight two, and \(H_j\in\Lambda^3\langle x_i\rangle\).

**Proposition.** Evaluate the generators as exterior forms on \(V=\mathbb C^{3p}\). If at least one \(G_j\) has a nonzero term of either of the first two kinds in (2), every resulting factorless value of \(F\) belongs to a finite union of families whose closures have dimension strictly less than

\[
\dim L_p(V)=\binom{3p-1}{p-1}+3p-1.
\tag{3}
\]

The families and their dimension bounds below depend only on \(p\), not on the number of free input symbols or coefficient parameters.

Consequently, in a finite covariant cover that dominates the component \(Y\) containing \(L_p(V)\), a generic factorless output cannot come from either of those two kinds of cubic coefficient. After restricting coefficient parameters to the corresponding vanishing locus, every weight-\((p-3)\) coefficient is a pure exterior cubic in the weight-one inputs. This is an effective reduction of the remaining cover type, rather than a claim that those pure cubics vanish.

## Coefficient identity

Comparison of the coefficients of \(t_it_j\), for \(i\ne j\), and of \(t_j\) in \(F^2=0\) gives

\[
G_iG_j=0,
\qquad G_jF_0=0.
\tag{4}
\]

Individual squares \(G_j^2\) vanish automatically because the \(G_j\) are odd.

Suppose first that some \(G_j\) has a nonzero coefficient of a weight-three odd generator \(z\). By a linear change among such generators and then the homogeneous substitution \(z\mapsto z+G_j-z\), one may take \(G_j=z\). This is an invertible triangular change of generators. In a free graded-commutative algebra,

\[
\operatorname{Ann}(z)=(z).
\]

Equation (4) therefore makes every \(G_i\) a scalar multiple of \(G_j\), and makes \(F_0\) divisible by \(G_j\). Thus

\[
F=G T,
\qquad \deg G=3,\quad\deg T=p-3.
\tag{5}
\]

All finite-dimensional evaluations lie in the family of products of an arbitrary cubic and an arbitrary \((p-3)\)-form. Its affine dimension is at most

\[
D_{\mathrm{prod}}=\binom{3p}{3}+\binom{3p}{p-3}.
\tag{6}
\]

We deliberately omit the available reciprocal-scaling subtraction. The estimate in (6) is already sufficient.

## Bilinear part

It remains to consider coefficients with no weight-three odd input:

\[
G_j=\ell_j(y)+H_j(x),
\qquad
\ell_j(y)=\sum_{i,a}c_{j,i,a}x_i y_a.
\tag{7}
\]

The part of \(G_iG_j=0\) with exterior \(x\)-degree two gives

\[
\ell_i(y)\wedge\ell_j(y)=0.
\tag{8}
\]

Thus the matrix with columns \(\ell_j(y)\), considered as a matrix of linear functions in the \(y_a\), has rank at most one for every value of \(y\).

The elementary rank-one-space alternative applies: a linear space of rank-at-most-one matrices either has a common one-dimensional image or a common one-dimensional row space. To prove it, choose one nonzero matrix \(u\otimes a\). For every other rank-one matrix \(v\otimes b\), the pencil has rank at most one only if \(u,v\) are proportional or \(a,b\) are proportional. If one matrix has an image different from \(\mathbb Cu\), comparing it with every matrix forces a common row space. Otherwise all images are already common.

In the common-image case, write

\[
\ell_j=x\,l_j(y).
\]

If two of the linear forms \(l_j\) are independent, the part of (4) linear in \(y\) implies \(xH_j=0\) for every \(j\). Hence every \(G_j\) is divisible by \(x\). For a nonzero \(l_j\), write \(G_j=x(l_j+Q_j(x))\). The even element \(l_j+Q_j(x)\) is a non-zero-divisor: choose \(l_j\) as a polynomial generator and translate that generator by the quadratic exterior term \(Q_j\). The relation \(G_jF_0=0\) then implies \(xF_0=0\), so \(F_0\), and thus all of \(F\), is divisible by \(x\).

Such evaluations have a linear factor, or are zero. They do not contribute to the factorless locus.

In every remaining case with a nonzero bilinear part, a change among the \(t_j\), followed by changes among the \(x_i\) and \(y_a\), gives

\[
G_1=\sum_{i=1}^r x_i y_i+H_1(x),\qquad
G_j=H_j(x)\quad(j>1),
\qquad r\ge1.
\tag{9}
\]

The coefficients of \(y_i\) in \(G_1G_j=0\) give \(x_iH_j=0\) for all \(i\le r\). Therefore, with \(\nu=x_1\cdots x_r\),

\[
H_j=\nu h_j\quad(j>1).
\tag{10}
\]

For \(r>3\), these \(H_j\) vanish. Split off all terms of \(H_1\) involving one of \(x_1,\ldots,x_r\) and absorb them by triangular substitutions \(y_i\mapsto y_i+Q_i(x)\). Then

\[
G:=G_1=\sum_{i=1}^r x_i y_i+H,
\tag{11}
\]

where \(H\) is a pure cubic in the remaining weight-one generators. The relations in (4) give \(Hh_j=0\).

## Koszul normal form

The following elementary normal form controls the whole remainder \(F_0\), including any lower inputs of arbitrarily large multiplicity:

\[
\boxed{\quad
GF_0=0
\quad\Longrightarrow\quad
F_0=G B+\nu h,\qquad Hh=0.
\quad}
\tag{12}
\]

Here \(B\) has weight \(p-3\), \(h\) has weight \(p-r\), and \(h\) is independent of the distinguished \(x_i,y_i\), \(i\le r\).

To prove (12), regard multiplication by the odd element \(G\) as a differential. The factor

\[
\Lambda(x_1,\ldots,x_r)\otimes\mathbb C[y_1,\ldots,y_r],
\qquad d_0=\sum_i x_i y_i\wedge-,
\]

is the Koszul cochain complex for the polynomial regular sequence \(y_1,\ldots,y_r\). Its cohomology is one-dimensional over the remaining coefficient algebra, represented by \(\nu\) with every \(y_i\) set to zero. One can see the required deformation retract directly. With

\[
h_0=\sum_i\iota_{x_i}\frac{\partial}{\partial y_i},
\]

the anticommutator \(d_0h_0+h_0d_0\) acts on a monomial by the nonnegative integer

\[
\deg_y+r-\deg_x.
\]

It is zero exactly on the summand \(\mathbb C\nu\). Dividing \(h_0\) by that positive integer on every other summand supplies the contraction. Multiplication by \(H\) acts on the separate coefficient factor and graded-anticommutes with this contraction. Consequently the same retract identifies the total cohomology for \(G=d_0+H\) with \(\nu\) times the cohomology of multiplication by \(H\) on the remaining factor. Every cycle has the representative asserted in (12), and its difference from that representative is \(G\) times an element. All operators preserve the weighted grading with the appropriate shift.

Combining (1), (10), and (12), and absorbing \(B\) into the independent odd input \(t_1\), yields the normal form

\[
\boxed{\quad
F=G T+\nu Q,
\qquad
G=\sum_{i=1}^r x_i y_i+H,
\qquad H Q=0.
\quad}
\tag{13}
\]

The variables \(t_j\), \(j>1\), may occur in \(Q\), but \(T=t_1+B\) does not occur there. Formula (13) is a pointwise covariant identity, with no denominator in the exterior-form inputs.

## Carrier of dimension at least two

Suppose \(r\ge2\). After evaluation on \(V\), if the \(x_i\) are dependent then \(\nu=0\) and the result belongs to (5). Otherwise let \(R\subset V\) be their \(r\)-dimensional span. The value in (13) belongs to the family

\[
\alpha=G T+\operatorname{vol}_R Q,
\qquad
G\in\Lambda^3V,\quad T\in\Lambda^{p-3}V,
\quad Q\in\Lambda^{p-r}(V/R).
\tag{14}
\]

Only \(2\le r\le p\) need be retained. We may discard the equation \(HQ=0\) for this dimension estimate. The choice of \(R\) contributes \(r(3p-r)\) dimensions; its volume scale is absorbed in \(Q\). Thus the closure of this family has dimension at most

\[
D_r=\binom{3p}{3}+\binom{3p}{p-3}
+\binom{3p-r}{p-r}+r(3p-r).
\tag{15}
\]

This count has no factor equal to the number of original inputs. Arbitrary coefficient parameters have been absorbed into the actual forms \(G,T,Q\) and the carrier \(R\).

## One-dimensional carrier

For \(r=1\), choose a complement \(V=\mathbb Cx\oplus U\), put \(m=\dim U=3p-1\), and absorb all components containing \(x\) into the other factors. The resulting value has the form

\[
\alpha=(xy+H)T+xQ,
\qquad
y\in\Lambda^2U,\quad H\in\Lambda^3U,
\quad H Q=0.
\tag{16}
\]

There is a useful parameter redundancy. Write \(T=T_0+xT_1\). The term \(-xH T_1\) can be absorbed into \(xQ\), and the new \(Q\) still satisfies \(HQ=0\), since \(H^2=0\). Thus one can impose

\[
T\in\Lambda^{p-3}U,
\qquad Q\in\Lambda^{p-1}U.
\tag{17}
\]

If \(H=0\), the whole expression has factor \(x\). For every nonzero cubic \(H\), multiplication on \(\Lambda^{p-1}U\) has rank at least

\[
R_3=\binom{m-3}{p-1}.
\tag{18}
\]

Indeed, choose one nonzero cubic coordinate of \(H\), use its three-dimensional support, and multiply by forms on a complementary subspace. Projection to that full support component is injective. This estimate requires neither factorlessness nor genericity of \(H\).

The coefficient pair \((y,H)\) has dimension

\[
\binom m2+\binom m3=\binom{3p}{3}.
\]

The kernel incidence for \(HQ=0\), with \(H\ne0\), has fibers of dimension at most \(\binom m{p-1}-R_3\). Therefore the closure of the factorless family in (16) has dimension at most

\[
D_1=(3p-1)+\binom{3p}{3}+\binom{3p-1}{p-3}
+\binom{3p-1}{p-1}-\binom{3p-4}{p-1}.
\tag{19}
\]

The use of \(\Lambda^{p-3}U\) in (17), rather than \(\Lambda^{p-3}V\), is essential to the effective estimate. It is what makes the elementary rank bound (18) sufficient for every nonzero cubic, including a decomposable one.

## Uniform comparison at dimension \(3p\)

Set

\[
n=3p,\qquad
L_0=\binom{3p-1}{p-1},\qquad
T_0=\binom{3p-1}{p-3}.
\]

The exact ratios give

\[
\frac{T_0}{L_0}
=\frac{(p-1)(p-2)}{(2p+2)(2p+1)}<\frac14,
\tag{20}
\]

\[
\begin{aligned}
\frac{R_3}{T_0}
&=\frac{2(2p+2)(2p+1)(2p)(2p-1)}
{3(p-1)(p-2)(3p-1)(3p-2)}\\
&>\frac{32}{27}.
\end{aligned}
\tag{21}
\]

For the last inequality, bound the four ratios with respective denominators \(3p-1,3p-2,p-1,p-2\) by \(2/3,2/3,2,2\), and retain the factor \(2/3\).

Since \(p\ge8\), binomial monotonicity gives \(T_0\ge\binom{n-1}{5}\). Moreover,

\[
\frac{\binom{n-1}{5}}{\binom n3}
=\frac{(n-3)(n-4)(n-5)}{20n}
\ge\frac{27n^2}{1280}
\ge\frac{243}{20}>\frac{27}{5},
\tag{22}
\]

using \(n\ge24\) and \(n-j\ge3n/4\) for \(3\le j\le5\). Equations (21) and (22) imply

\[
R_3-T_0>\frac5{27}T_0>\binom n3.
\tag{23}
\]

Thus (19) is strictly smaller than \(L_0+n-1=\dim L_p(V)\), proving the required exclusion for \(r=1\).

For \(r\ge2\), use

\[
\frac{\binom{3p}{p-3}}{L_0}<\frac38,
\qquad
\frac{\binom{3p-2}{p-2}}{L_0}<\frac13,
\qquad
\binom{3p-r}{p-r}\le\binom{3p-2}{p-2}.
\tag{24}
\]

Also \(r(n-r)\le n^2/4<\binom n3\). By (20) and (22),

\[
\binom n3<\frac5{27}T_0<\frac5{108}L_0.
\]

Consequently

\[
D_r<\left(\frac38+\frac13+\frac5{54}\right)L_0
=\frac{173}{216}L_0<L_0.
\tag{25}
\]

The product family (6) is smaller still. This completes the dimension comparison for every branch asserted in the proposition.

## Use in the finite covariant cover

Fix a coefficient point of one morphism in the finite cover. The preceding argument applies to its free graded-commutative covariant. Allowing that coefficient point to vary does not add its parameter dimension to (6), (15), or (19): every resulting value is already covered by the displayed families with arbitrary physical factors and carriers. Degenerations are also covered after taking their closures, whose dimensions do not change.

The union of the product family, the finitely many carrier families \(2\le r\le p\), and the family in (16) with \(H\ne0\) has closure of dimension strictly smaller than \(\dim L_p(V)\). Hence it cannot contain the generic point of any irreducible component \(Y\supseteq L_p(V)\). All remaining evaluations in the classified branches have a linear factor.

If \(Y\) were strictly larger than \(L_p(V)\), a generic point of \(Y\) would be factorless. A cover morphism dominating that point must therefore have all coefficients of weight-three odd inputs and all weight-one-times-weight-two terms in the \(G_j\) equal to zero on its relevant generic coefficient locus. The only possible coefficients of the degree-\((p-3)\) inputs are then

\[
G_j\in\Lambda^3 X,
\qquad G_iG_j=0,
\qquad G_jF_0=0,
\tag{26}
\]

where \(X\) is the space of weight-one input symbols.

## Dense triangle coefficient

One further sufficient criterion treats part of the pure cubic case (26). Split the space of weight-one symbols as \(X=A\oplus B\), with \(\dim A=3\) and \(\dim B=b\). Suppose the cubic coefficient space \(\mathcal C=\langle G_j\rangle\) lies in \(\Lambda^2A\wedge X\), and let

\[
\mathcal C'\subset\Lambda^2A\otimes B\cong A^*\otimes B
\]

be its projection. Then

\[
\boxed{\quad
b\ge p+1,\qquad \dim\mathcal C'>2b+p-1
\quad\Longrightarrow\quad F\in(\Lambda^2A).
\quad}
\tag{27}
\]

Expand \(F_0\) by its \(A\)-degree. Its degree-zero part is annihilated by every row vector occurring in \(\mathcal C'\). The span of those rows has dimension at least \(\lceil\dim\mathcal C'/3\rceil>p\). A nonzero exterior form of degree at most \(p\) has at most \(p\) independent linear annihilators. Separating monomials in all other weighted symbols therefore shows that this degree-zero part vanishes.

Write the degree-one part as \(\sum_{i=1}^3a_i\eta_i\). After again separating the other weighted symbols, each coefficient has \(\eta_i\in\Lambda^dB\) for some \(d\le p-1\). If one \(\eta_i\ne0\), the map

\[
B^3\longrightarrow\Lambda^{d+1}B,
\qquad(v_i)\longmapsto\sum_i v_i\eta_i
\]

has rank at least \(b-d\ge b-p+1\). Indeed, its restriction to the corresponding copy of \(B\) has kernel of dimension at most \(d\). Its full kernel thus has dimension at most \(2b+p-1\). The equation \(\mathcal C F_0=0\), after the degree-zero part has vanished, puts \(\mathcal C'\) inside this kernel, a contradiction. Hence the degree-one part also vanishes, proving \(F_0\in(\Lambda^2A)\). Every \(G_j\) already belongs to that ideal, which proves (27).

For the full coefficient space \(\mathcal C=\Lambda^2A\wedge X\), direct expansion gives the common annihilator \((\Lambda^{\ge2}A)\oplus(A\wedge\Lambda^bB)\), tensored with the other free inputs. Its second summand has minimum weight \(b+1\). Thus the same conclusion already holds for this full space when \(b\ge p\).

After physical evaluation, all such outputs lie in the triangle carrier for a subspace of dimension at most three. Its dimension at \(n=3p\) is at most

\[
3(n-3)+3\binom{n-3}{p-2}+\binom{n-3}{p-3}<\dim L_p,
\]

as proved in [the top-input note](square-zero-top-input.md#triangle). Thus this dense triangle branch is also excluded from dominating \(Y\). The criterion does not cover sparse triangle coefficient spaces, small \(B\), or coefficient spaces without triangle containment.

## Remaining case

Equation (26) is a genuine residual hierarchy. A pure cubic is nilpotent in the free exterior algebra and need not be an exterior coordinate. Its annihilator can therefore contain nonmultiples, so the Koszul normalization above cannot be applied without a nonzero bilinear part.

The argument does not classify these self-annihilating cubic coefficient spaces, does not control covariants whose highest inputs have still smaller degrees, and does not provide an effective bound for the entire factorless square-zero variety. In particular it does not prove that \(L_p(\mathbb C^{3p})\) is a component. It removes the other degree-\((p-3)\) coefficient types and the dense triangle subcase above with explicit inequalities valid uniformly for even \(p\ge8\).
