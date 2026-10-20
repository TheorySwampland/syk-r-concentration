# Critical rank codimension from exterior products

Date: 2026-10-20. Author: Lacia research team.

Status: new exploratory deduction, not independently reviewed. An exterior product-shadow estimate gives a uniform lower bound for actual critical rank-jump codimension. Its scale is exponential in \(q\), so it does not establish the small-stratum inequality needed by the secondary extension argument. Two physical exterior families explain precise limitations of stronger shortcuts.

The unit [entry](../ENTRY.md) was read in full. The accepted lower-gap theorem on \(3q-1\) variables is used only in the hyperplane-supported example. No exterior multiplication matrix was constructed, and no accepted proof was independently reviewed.

## Result

Let \(q\ge3\) be odd and put

\[
W=\mathbb C^{3q},\qquad
E=\Lambda^qW,\qquad
M=\binom{3q}{q},\qquad
A=\frac M3=\binom{3q-1}{q-1}.
\tag{1}
\]

For \(0\ne\beta\in E\), write

\[
K_\beta=\ker(\beta:E\longrightarrow\Lambda^{2q}W),
\qquad
k_\beta=\dim K_\beta,
\qquad
h_\beta^q=k_\beta-1.
\tag{2}
\]

The last equality retains the incoming boundary line \(\mathbb C\beta\). Define \(c_d\) to be the codimension in \(E\) of the closure of the nonzero coefficient locus

\[
\{\beta\ne0:h_\beta^q\ge d\},
\tag{3}
\]

with codimension \(+\infty\) for the empty locus. Then

\[
\boxed{\quad
c_d\ge
\max\{0,\ d+1-A,\ 2d+2-M\}.
\quad}
\tag{4}
\]

If the zero coefficient is included in (3), the same bound holds for \(1\le d\le M-1\). At \(d=M\), that locus is \(\{0\}\), of codimension \(M\); the relation \(h=k-1\) is not valid there.

The proof uses the actual map \(\beta\mapsto(\eta\mapsto\beta\eta)\). No independent matrix-entry model is substituted.

## Tangent constraint

Let \(X\) be an irreducible coefficient locus, and take a smooth general point \(\beta\in X\) where the critical kernel dimension is constant, equal to \(k\). Such points form a dense open in \(X\). The kernels form a vector bundle there.

For \(\eta,\zeta\in K_\beta\), choose local kernel sections extending them. Differentiating

\[
\operatorname{top}\bigl(\beta\eta\zeta\bigr)=0
\]

along a tangent direction \(\dot\beta\in T_\beta X\) gives

\[
\operatorname{top}(\dot\beta\,\eta\zeta)=0.
\tag{5}
\]

The two terms differentiating the kernel sections vanish because \(\beta\eta=\beta\zeta=0\). Top-wedge pairing between \(E\) and \(\Lambda^{2q}W\) is perfect. Therefore

\[
T_\beta X\subseteq(K_\beta\wedge K_\beta)^\perp,
\qquad
\operatorname{codim}X\ge
\dim(K_\beta\wedge K_\beta).
\tag{6}
\]

Only the inequality in (6) is asserted. The reduced rank locus can have further equations not detected by these linearized rank conditions.

## Exterior product-shadow bound

For every \(k\)-dimensional subspace \(K\subseteq\Lambda^qW\),

\[
\boxed{\quad
\dim(K\wedge K)\ge
\max\{0,\ k-A,\ 2k-M\}.
\quad}
\tag{7}
\]

Choose a diagonal one-parameter subgroup with distinct weights on the degree-\(q\) monomials and degenerate \(K\) to a monomial subspace \(K_0\). The dimension remains \(k\). Exterior multiplication is compatible with this degeneration, and matrix rank is upper semicontinuous, so

\[
\dim(K\wedge K)\ge\dim(K_0\wedge K_0).
\tag{8}
\]

Let \(\mathcal F\) be the family of \(q\)-subsets indexing the monomial basis of \(K_0\), so \(|\mathcal F|=k\). Let \(\mathcal P\) be the family of \(2q\)-subsets that are unions of two disjoint members of \(\mathcal F\). The distinct resulting monomials are a basis of \(K_0\wedge K_0\), hence

\[
t:=|\mathcal P|=\dim(K_0\wedge K_0).
\]

Let \(\mathcal G\) consist of the complements of the sets in \(\mathcal P\). Thus \(\mathcal G\) is a family of \(q\)-subsets with \(|\mathcal G|=t\).

Choose uniformly a labelled partition of \(\{1,\ldots,3q\}\) into three \(q\)-blocks. Let \(X\) be the number of its blocks belonging to \(\mathcal F\), and \(Y\) the number belonging to \(\mathcal G\). Every pair of \(\mathcal F\)-blocks has its complementary third block in \(\mathcal G\). Consequently

\[
Y\ge\binom X2.
\tag{9}
\]

For \(X\in\{0,1,2,3\}\),

\[
\binom X2\ge X-1,
\qquad
\binom X2\ge2X-3.
\]

Each block is uniformly distributed among the \(M\) possible \(q\)-subsets. Taking expectations in (9) gives

\[
\frac{3t}{M}\ge\frac{3k}{M}-1,
\qquad
\frac{3t}{M}\ge\frac{6k}{M}-3.
\tag{10}
\]

Together with \(t\ge0\) and (8), this proves (7).

To prove (4), apply (6) and (7) to a dense constant-rank open in each irreducible component of (3). Its generic raw kernel dimension satisfies \(k\ge d+1\), and the right side of (7) is nondecreasing in \(k\).

## Moving quotient consequence

Now let \(V\) have dimension \(3q+1\), and let a coefficient \(F\in\Lambda^qV\) vary in the full coefficient space. Over \(\mathbb P(V)\), quotient by the universal line gives the surjective coefficient map to \(\Lambda^q(V/L)\). For fixed \(L\), the inverse image of a critical locus of codimension \(c_d\) has that same codimension.

The universal incidence of pairs \((F,L)\) with nonzero quotient coefficient and \(h_{F\bmod L}^q\ge d\) therefore has dimension at most

\[
\dim\Lambda^qV+3q-c_d.
\tag{11}
\]

It follows that, for generic \(F\), the dimension \(b_d\) of any exact-\(d\) moving quotient stratum satisfies

\[
b_d\le3q-c_d
\tag{12}
\]

whenever that stratum is nonempty. The zero quotient can be excluded on every line on a common nonempty open: for a fixed line its coefficient condition has codimension \(M>3q\).

The first nonzero branch in (4) gives

\[
b_d+d-1\le3q+A-2.
\tag{13}
\]

Indeed, for \(d\le A-1\), use \(b_d\le3q\); for \(d\ge A\), use \(c_d\ge d+1-A\). It also gives the simultaneous all-line bound

\[
\boxed{\quad
h_{F\bmod L}^q\le A+3q-1
\quad\text{for every line }L
\quad}
\tag{14}
\]

on a nonempty full-coefficient open. At \(d=A+3q\), equation (4) gives \(c_d\ge3q+1\), so the corresponding universal incidence has nondense image.

These are quantitative actual-family bounds, but they do not reach the secondary target. For example, at \(q=7\), \(A=\binom{20}{6}=38760\), whereas the accepted secondary rank allowance is \(S=55\). The useful first threshold \(d>S-3q=34\) lies far below the point \(d=A\) at which (4) becomes positive. Equation (13) bounds the relevant class dimension by \(38779\), which is insufficient for the strict requirement \(b_d+d-1<S\).

## A physical zero-normal-rank example

The product-normal argument can be silent at an exponentially large physical critical kernel.

Write \(q=2r+1\), split

\[
W=\mathbb Cv\oplus U,\qquad \dim U=3q-1=6r+2,
\]

and choose a nondegenerate two-form \(\omega\in\Lambda^2U\). Set

\[
\beta=v\omega^r.
\tag{15}
\]

The linear Lefschetz map

\[
\omega^r:\Lambda^qU\longrightarrow\Lambda^{2q-1}U
\tag{16}
\]

is an isomorphism. For completeness, if \(\dim U=2m\), wedge multiplication \(L\) by \(\omega\) and contraction \(\Lambda\) by its inverse satisfy

\[
[\Lambda,L]|_{\Lambda^jU}=(m-j)I.
\]

Their finite-dimensional weight strings give \(L^{m-j}:\Lambda^jU\to\Lambda^{2m-j}U\) as an isomorphism for \(j\le m\). Here \(m=3r+1\), \(j=q=2r+1\), and \(m-j=r\), yielding (16).

For \(a+vb\in\Lambda^qW\), with \(a\in\Lambda^qU\) and \(b\in\Lambda^{q-1}U\),

\[
\beta(a+vb)=v\omega^r a.
\]

Thus (16) gives

\[
K_\beta=v\Lambda^{q-1}U,
\qquad
\dim K_\beta=A,
\qquad
K_\beta\wedge K_\beta=0.
\tag{17}
\]

All linearized critical matrix-rank conditions in (5) vanish at this coefficient, although \(h_\beta^q=A-1\). This is an actual exterior example, not an abstract alternating tensor.

It is not a quotient allowed by a lower-gap seed: \(v\beta=0\) already gives nonzero degree-one cohomology. Its role is to identify the failure of a global positive lower bound for product-normal rank based only on large \(k\).

## A physical hyperplane-supported family

There is a different limitation that persists under the lower gap.

Let \(U\subset W\) be a hyperplane. On the accepted lower-gap open for \(q\)-forms on \(3q-1\) variables,

\[
\alpha:\Lambda^{q-1}U\longrightarrow\Lambda^{2q-1}U
\]

is injective. Duality within \(U\) makes

\[
\alpha:\Lambda^qU\longrightarrow\Lambda^{2q}U
\]

surjective. The two source dimensions are

\[
\dim\Lambda^{q-1}U=A,\qquad
\dim\Lambda^qU=2A,
\]

and the target of the second map has dimension \(A\). Its kernel therefore has dimension exactly \(A\).

Extend \(\alpha\) to \(W=U\oplus\mathbb Cz\) without a \(z\)-coefficient. The component \(z\Lambda^{q-1}U\) contributes no additional degree-\(q\) kernel, because the first map is injective. Hence

\[
H_\alpha^j(W)=0\quad(j<q),
\qquad
h_\alpha^q(W)=A-1.
\tag{18}
\]

The lower-gap statement also follows directly from the spectator decomposition.

Generic coefficients in \(\Lambda^qU\) are concise inside \(U\), so their support hyperplane is unique. The family of coefficients supported on a hyperplane consequently has dimension

\[
(3q-1)+\binom{3q-1}{q}
=3q-1+2A.
\]

It has codimension \(A-3q+1\) in \(E\), and its open subset in (18) lies in the exact critical stratum \(h^q=A-1\). Therefore

\[
\boxed{\quad
c_{A-1}\le A-3q+1
=(A-1)-3q+2.
\quad}
\tag{19}
\]

No assertion that this family is an irreducible component of the full rank locus is needed. Equation (19) is an upper bound obtained from a concrete subfamily.

This family satisfies the lower gap \(H^{<q}=0\). It is excluded by concision, rather than by that gap. A generic moving seed can impose quotient concision on every line, as in the earlier [line-class construction](uniform-wall-line-class.md#quotient-concision). Thus the two physical examples are removed by different restrictions: the example (15) by the lower gap, and the example (18) by quotient concision.

In particular, generic skew-matrix rank-locus codimensions cannot be assigned globally to the physical exterior family. Even a proposed linear bound \(c_d\ge d-C(q)\) must have \(C(q)\ge3q-2\) if it is to hold on the whole nonzero coefficient space.

## Remaining gap

Equation (4) is a proved codimension bound for the whole physical critical coefficient space. It yields the generic moving-quotient bounds (13) and (14), but its threshold is \(A=M/3\), rather than the much smaller accepted secondary allowance.

The next target is a stronger estimate on the concise lower-gap locus actually visited by generic moving quotients. Neither the global product-shadow inequality nor the two excluded families establish such an estimate. At a coefficient of globally maximal critical rank, the same tangent calculation gives \(K_\beta^2=0\), since the rank is constant on an ambient open. Thus even the starting generic critical dimension must be controlled by additional exterior structure before product-normal estimates can become useful near the required small threshold.
