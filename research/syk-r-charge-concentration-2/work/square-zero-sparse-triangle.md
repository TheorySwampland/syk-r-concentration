# Sparse triangle coefficient of a square-zero covariant

Date: 2026-10-22. Author: Lacia research team.

Status: uniform theoretical deduction, not independently reviewed. This note supplies new sufficient exclusions in the pure cubic branch of [the cubic coefficient reduction](square-zero-cubic-coefficient-reduction.md). Two small row profiles give image dimension strictly below the linear-factor locus at ambient dimension \(3p\), independently of every lower-input multiplicity. A separate rank-one-tensor classification leaves an exact four-plane Pfaffian problem. None of these statements classifies all sparse coefficient spaces or proves an RC assertion.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior-complex instance, numerical rank computation, or enumeration was used.

## Setup

Fix even \(p\ge8\). In a free graded-commutative algebra over \(\mathbb C\), with parity given by weight, write

\[
F=\sum_j t_jG_j+F_0,\qquad \deg t_j=p-3,\qquad F^2=0.
\tag{1}
\]

Assume the coefficient space \(C=\langle G_j\rangle\) consists of exterior cubics in the weight-one symbols and lies in a triangle:

\[
X=A\oplus B,\qquad \dim A=3,\qquad
C\subset\Lambda^2A\wedge X.
\tag{2}
\]

The identities needed below are \(CG_j=0\) and \(CF_0=0\). The former is automatic from (2). Put

\[
C'=\operatorname{proj}_{\Lambda^2A\otimes B} C.
\]

The results apply to coefficient points varying in an arbitrary family: the final dimension estimates parametrize actual physical carriers and forms, so no dimension of an original coefficient space is added.

## Row profile

Choose a basis \(\sigma_1,\sigma_2,\sigma_3\) of \(\Lambda^2A\), and choose its dual basis \(a_1,a_2,a_3\) of \(A\), after identifying \(\Lambda^3A\) with \(\mathbb C\). Suppose there are subspaces \(B_i\subset B\) such that

\[
\bigoplus_{i=1}^3\sigma_i\otimes B_i\subset C',
\qquad r_i=\dim B_i,\qquad
S=B_1+B_2+B_3,\quad s=\dim S.
\tag{3}
\]

Only these selected subspaces are used; additional coefficient cubics can impose further equations.

One may arrange that the selected pure rows lift to literal cubics \(\sigma_i\wedge B_i\subset C\). If \(\Lambda^3A\subset C\), subtract its multiples from the lifts. Otherwise the projection \(C\to C'\) is injective. For each \(i\), its lift on \(\sigma_i\otimes B_i\) has the form

\[
\sigma_i b+\lambda_i(b)\operatorname{vol}_A.
\]

Extend \(\lambda_i\) from \(B_i\) to \(B\) and replace the complement by the graph of a linear map \(h:B\to A\) satisfying \(\sigma_i h(b)=\lambda_i(b)\operatorname{vol}_A\) on each \(B_i\). The three coordinate functionals of \(h\) can be chosen independently. This is an invertible change of weight-one generators. Thus, in the resulting splitting, set

\[
D=\bigoplus_i\sigma_i\wedge B_i\subset C.
\tag{4}
\]

Let \(P_i=\operatorname{vol}_{B_i}\) and \(P_S=\operatorname{vol}_S\); their scalar choices will be absorbed into coefficients. Expanding an element by its \(A\)-degree gives the exact annihilator of \(D\):

\[
\boxed{\quad
H\in\operatorname{Ann}(D)
\iff
H=H_{\ge2}+\sum_{i=1}^3a_iP_iH_i+P_SH_0.
\quad}
\tag{5}
\]

Here \(H_{\ge2}\) has \(A\)-degree at least two, \(H_i\) can be chosen independent of \(A\) and \(B_i\), and \(H_0\) can be chosen independent of \(A\) and \(S\). Arbitrary remaining weighted generators are retained as a coefficient algebra.

Indeed, write the \(A\)-degree-zero part as \(h_0\) and the degree-one part as \(\sum_i a_i h_i\). The equations \(\sigma_i bH=0\), for \(b\in B_i\), say exactly that \(S h_0=0\) and \(B_i h_i=0\). In an exterior algebra, the common annihilator of a subspace \(E\) is its volume ideal \((\operatorname{vol}_E)\): in a basis containing \(E\), every surviving monomial must contain all of its basis generators. This remains true over the other free weighted inputs, proving (5). Every component of \(A\)-degree at least two is annihilated automatically.

Since each \(G_j\) has \(A\)-degree at least two, (5) applies to all of \(F\), with

\[
\deg H_i=p-1-r_i,\qquad \deg H_0=p-s.
\tag{6}
\]

There are two useful sufficient conditions for the last term to vanish:

* \(\Lambda^3A\subset C\), which annihilates only elements with positive \(A\)-degree.
* The row span of the full space \(C'\) has dimension greater than \(p\). The degree-zero component is annihilated by this entire row span and has weight \(p\), so its required exterior volume has excessive weight.

The estimates below first treat \(H_0=0\), then retain it explicitly.

## Physical carrier

Put

\[
n=3p,\qquad m=n-3,\qquad
K=\binom m{p-2},\qquad
\ell=\binom{n-1}{p-1}+n-1.
\tag{7}
\]

The triangle part in (5), for fixed \(A\), has dimension

\[
T=3\binom m{p-2}+\binom m{p-3}.
\tag{8}
\]

Choosing \(A\) costs \(3m\) parameters. Choosing the three ordered lines \(\mathbb Ca_i\subset A\) costs at most six further parameters. Their scales are absorbed into the coefficient forms.

If \(H_0=0\), the selected \(B_i\) need only be chosen in \(V/A\). Changing a lift by \(A\) changes \(a_iP_iH_i\) by a triangle term. Hence all outputs are covered by a family of dimension at most

\[
D_{\mathrm{zero}}(r_1,r_2,r_3)
=3m+6+\sum_i r_i(m-r_i)+T
+\sum_i\binom{m-r_i}{p-1-r_i}.
\tag{9}
\]

If \(H_0\) is retained, choose the actual \(r_i\)-planes \(B_i\subset V\), whose sum is disjoint from \(A\) on the relevant open set. This costs at most \(\sum_i r_i(n-r_i)\). The sum \(S\) is determined by those planes and requires no extra parameter. All \(A\)-components of the coefficient multiplying \(P_S\) can be absorbed into the other summands of (5), because \(P_S\) is divisible by every \(P_i\). Thus the dimension bound is

\[
D_{\mathrm{keep}}(r_1,r_2,r_3;s)
=3m+6+\sum_i r_i(n-r_i)+T
+\sum_i\binom{m-r_i}{p-1-r_i}
+\binom{m-s}{p-s}.
\tag{10}
\]

Complements merely give local coordinates for these families. No arbitrary lower-input multiplicity appears: each evaluated coefficient has been enlarged to the full exterior-power space of its stated degree.

For the profiles used below, \(s\le6\), so \(\dim(A+S)\le9<n\). Evaluations on which these selected weight-one vectors become dependent are limits of evaluations injective on \(A+S\). They therefore lie in the closure of the same families. Passing to those closures does not increase the dimension bounds.

The triangle gap calculated in [the top-input note](square-zero-top-input.md#triangle) is

\[
\ell-(3m+T)=\frac p{p-1}K-6p+8.
\tag{11}
\]

For all subsequent positivity claims, one convenient uniform bound is

\[
K\ge\binom{3p-3}{6}
\ge\frac{(2p)^6}{720}>1944p,
\qquad p\ge8.
\tag{12}
\]

The first inequality follows from binomial unimodality, since \(6\le p-2\le(3p-3)/2\). Each of the six numerator factors in the middle expression is at least \(2p\). Finally \((2p)^6/(720p)=4p^5/45\ge4\cdot8^5/45>1944\).

## Profile with a vanishing degree-zero term

**Proposition.** Suppose the last term of (5) vanishes and the selected row dimensions, up to permutation, are either \((2,2,2)\) or \((1,2,3)\). Then the closure of the physical image has dimension strictly less than \(\ell\).

For \((2,2,2)\), (9) and (11) give the exact gap

\[
\begin{aligned}
\ell-D_{\mathrm{zero}}(2,2,2)
&=\frac p{p-1}K-3\binom{m-2}{p-3}-24p+32\\
&=\frac{p+2}{3p-4}K-24p+32>0.
\end{aligned}
\tag{13}
\]

The final inequality follows from (12) and \((p+2)/(3p-4)>1/3\).

For \((1,2,3)\), define

\[
R_r=\frac{\binom{m-r}{p-1-r}}K.
\]

Then

\[
R_1=\frac{2p-1}{3p-3},\qquad
\frac{R_2}{R_1}=\frac{p-2}{3p-4}<\frac13,
\qquad
\frac{R_3}{R_2}=\frac{p-3}{3p-5}<\frac13.
\]

Consequently

\[
\frac p{p-1}-(R_1+R_2+R_3)
>\frac p{p-1}-\frac{13}{9}\frac{2p-1}{3p-3}
=\frac{p+13}{27(p-1)}>\frac1{27}.
\tag{14}
\]

The plane parameters in (9) give

\[
\ell-D_{\mathrm{zero}}(1,2,3)
>\frac K{27}-24p+34>0
\tag{15}
\]

by (12). Choosing subspaces of the stated dimensions also proves the result whenever larger row subspaces contain either profile.

## Profile with a retained degree-zero term

**Proposition.** Without assuming that \(H_0=0\), the image closure still has dimension below \(\ell\) in either of the following cases:

* \((r_1,r_2,r_3)=(2,2,2)\) and the row span of the full space \(C'\) has dimension at least three.
* \((r_1,r_2,r_3)=(1,2,3)\) and \(s\ge5\).

For \(s\ge3\), the additional coefficient in (10) is at most \(\binom{m-3}{p-3}\), and

\[
\frac{\binom{m-3}{p-3}}K
=\frac{2(p-2)(2p-1)}{3(3p-4)(3p-5)}<\frac29.
\tag{16}
\]

Indeed, \((p-2)/(3p-4)<1/3\) and \((2p-1)/(3p-5)<1\). Combining (13), (16), and the actual-plane parameter count (10) yields

\[
\ell-D_{\mathrm{keep}}(2,2,2;s)
>\frac K9-24p+14>0.
\tag{17}
\]

For the second profile, increasing \(s\) by one multiplies the ratio \(\binom{m-s}{p-s}/K\) by \((p-s)/(m-s)<1/3\) for \(s\ge3\). Thus for \(s\ge5\) that ratio is less than \(2/81\). Formula (14) leaves more than \(K/27\) before this additional term, so

\[
\ell-D_{\mathrm{keep}}(1,2,3;s)
>\frac K{81}-24p+16>0.
\tag{18}
\]

Both positivity claims follow directly from (12). These exclusions use only the linear annihilator conditions; discarding the remaining equation \(F^2=0\) enlarges the families and is harmless for their upper bounds.

For the first assertion, it remains to cover the possibility that the selected sum \(S\) has dimension two while the full row span is larger. Then all three \(B_i\) equal one two-plane \(B_0\). The \(A\)-degree-zero coefficient is annihilated by the full row span, so it is divisible by the volume of some three-plane \(E\supset B_0\) in that span. The \(A\)-degree-one part still has the form \(\sum_i a_i\operatorname{vol}_{B_0}H_i\). The coefficient count is therefore bounded by the same expression used for (17). Choosing the actual \(B_0\) and \(E\supset B_0\) costs at most \(2(n-2)+(n-3)\), which is smaller than the \(6(n-2)\) plane parameters already allowed there. Thus (17) also proves this remaining case of the assertion.

For example, a coefficient space \(\Lambda^3A\oplus\bigoplus_i\sigma_iB_i\) with all \(\dim B_i=2\) has dimension seven and satisfies (13), even when the total weight-one space is much larger. It need not satisfy the earlier dense-triangle threshold. Without \(\Lambda^3A\), the same six rows satisfy (17) as soon as the full coefficient space has row span of dimension at least three.

The missing smallest rectangular case has \(B_1=B_2=B_3=B_0\), \(\dim B_0=2\), and coefficient space \(\Lambda^2A\otimes B_0\), after the graph normalization. Indeed, if the full row span is only two-dimensional, then \(C'=\Lambda^2A\otimes B_0\); adding a kernel \(\Lambda^3A\) was already excluded by (13). Its exact common annihilator is

\[
(\Lambda^2A)+(\Lambda^2B_0).
\tag{19}
\]

The degree-zero term can then be nonzero, and the square-zero equation between the two summands is not automatic. This case is not excluded by (17).

## Rank-one tensor projection

There is a separate exact classification at the opposite end of the row-profile picture. Assume every element of \(C'\subset\Lambda^2A\otimes B\) has tensor rank at most one, and that \(C\) has no nonzero common linear annihilator. Then

\[
\boxed{\qquad C=\Lambda^3E,\qquad \dim E=4.\qquad}
\tag{20}
\]

A linear space of rank-at-most-one matrices has a common factor in one tensor direction: comparing a rank-one tensor with every other tensor, then comparing any pair with independent first factors, proves this elementary alternative. A common \(\Lambda^2A\)-factor makes all lifts divisible by a linear factor of that bivector, since \(\Lambda^3A\) is also divisible by it. This contradicts the hypothesis.

In the other alternative write \(C'\subset D_0\otimes\mathbb Cb\), with \(D_0\subset\Lambda^2A\). If \(C\to C'\) is injective, its graph in \(\Lambda^3A\) is removed by replacing \(b\) by \(b+a_0\), using the perfect pairing \(\Lambda^2A\times A\to\Lambda^3A\). This again produces a common linear factor. Otherwise \(\Lambda^3A\subset C\). A subspace of dimension at most two in \(\Lambda^2A\) has a common linear factor, so the hypothesis forces \(D_0=\Lambda^2A\). Then \(E=A\oplus\mathbb Cb\) gives (20).

The exact annihilator, over all other weighted inputs, is

\[
\operatorname{Ann}(\Lambda^3E)=(\Lambda^2E).
\tag{21}
\]

Writing \(E=\langle e_1,e_2,e_3,e_4\rangle\), one therefore has

\[
F=\sum_{i<j}e_ie_jP_{ij}
+\sum_{i<j<k}e_ie_je_kQ_{ijk}
+e_1e_2e_3e_4R,
\tag{22}
\]

with coefficients independent of \(E\), of weights \(p-2,p-3,p-4\). The equation \(F^2=0\) is exactly

\[
P_{12}P_{34}-P_{13}P_{24}+P_{14}P_{23}=0.
\tag{23}
\]

The \(Q_{ijk}\) and \(R\) are unrestricted by this equation. The raw four-plane carrier count is too large to supply the required dimension gap; (23) is a genuine residual Pfaffian equation among six even coefficients.

One subbranch is excluded. If all six \(P_{ij}\) have a common weight-one factor \(z\) outside \(E\), then \(F\in(\Lambda^3(E+\mathbb Cz))\). The physical image lies in the family of forms with at least three factors in a five-plane, whose dimension is at most

\[
5(n-5)+10\binom{n-5}{p-3}
+5\binom{n-5}{p-4}+\binom{n-5}{p-5}.
\tag{24}
\]

Relative to \(L_0=\binom{n-1}{p-1}\), the three binomial ratios are respectively less than \(4/81,2/81,1/81\). For the first, cancellation reduces the claim to \(9p^2+30p-16>0\); each subsequent ratio is less than half its predecessor. The fiber in (24) is therefore less than \(17L_0/27\). Since \(10L_0/27>12p-24\) for \(p\ge8\), the total in (24) is less than \(L_0+n-1=\ell\). The last inequality follows already from \(L_0\ge\binom{3p-1}{3}\).

## Scope

The sparse row profile gives an exact annihilator normal form before physical evaluation and retains every lower weighted input. The explicit dimension exclusions are (13), (15), (17), (18), and the five-plane family (24). Their image closures cannot dominate an irreducible component containing the linear-factor locus.

Unresolved cases include sparse projections containing no suitable independent row directions, the smallest rectangular core (19), the general Pfaffian equation (23), and coefficient spaces with a common linear annihilator. No argument here replaces a dependent collection of evaluated inputs by independent free generators, and no conclusion is drawn for the entire pure cubic branch.
