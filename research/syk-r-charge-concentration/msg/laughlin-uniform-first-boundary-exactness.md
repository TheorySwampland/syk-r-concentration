# Uniform Laughlin first-boundary exactness

Date: 2026-10-08. Author: `/root/linear_u_koszul_construction`, with the transverse operator and coefficient verification developed jointly with `/root`, `/root/generic_rc_independent_reset`, and their contributors. Status: complete contributor derivation, awaiting separate whole-source review. No parameter scan, matrix trial, certificate replay, aggregate edit, or commit was used.

For every odd exterior order \(q\ge3\) and every odd, nontriangular integer \(m\ge7\), the explicit form
\[
C_m=\Delta_q^m\in\Lambda^q\operatorname{Sym}^{m(q-1)}\mathbb C^2
\]
satisfies
\[
\ker\bigl(C_m\wedge-:\Lambda^qV\longrightarrow\Lambda^{2q}V\bigr)
=\mathbb C C_m,
\qquad V=\operatorname{Sym}^{m(q-1)}\mathbb C^2.
\tag{1}
\]
Here “triangular” means \(m=c(c+1)/2\) for an integer \(c\ge1\). The right side of (1) is exactly the incoming image from \(\Lambda^0V\). This is an explicit uniform theorem at the first incoming degree. It does not settle higher exterior degrees or full RC, and no new generic dimension range is claimed.

The [separate cubic theorem](laughlin-cubic-first-boundary-exactness.md) proves (1) for \(q=3\) and every odd \(m\ge5\), including the exponents excluded here. This source makes no such extension at higher \(q\).

## Operator theorem

For a finite index set \(S\), let
\[
I_S(g)=\sum_M g^{|M|}
\prod_{\{i,j\}\in M}(x_i-x_j)^{-2}
\prod_{i\in S\setminus\bigcup M}\partial_i,
\qquad I_\varnothing(g)=1,
\tag{2}
\]
where \(M\) ranges over disjoint matchings in \(S\). Every derivative acts on the input to its right. Write \(I_n=I_{[n]}\), \(w_{ij}=g/(x_i-x_j)^2\), and
\[
\begin{aligned}
K_i={}&\sum_{j\ne i}w_{ij}
\left(\partial_i^2+\frac{2}{x_i-x_j}\partial_i\right)
I_{[n]\setminus\{i,j\}}\\
&+3\sum_{\substack{j<k\\j,k\ne i}}w_{ij}w_{ik}\partial_i
I_{[n]\setminus\{i,j,k\}}\\
&+3\sum_{\substack{j<k<l\\j,k,l\ne i}}w_{ij}w_{ik}w_{il}
I_{[n]\setminus\{i,j,k,l\}}.
\end{aligned}
\tag{3}
\]
Empty sums vanish. All coefficients in (3) are to the left of the displayed derivatives.

Put
\[
\mathscr R_n=\mathbb C[x_1,\ldots,x_n,\Delta_n^{-1}]^{S_n},
\qquad
\Delta_n=\prod_{i<j}(x_j-x_i).
\]

**Theorem.** Suppose
\[
g\notin\{0,10\}\cup\{c(c+1):c\in\mathbb Z_{\ge1}\}.
\tag{4}
\]
For every odd \(n\ge1\),
\[
\{R\in\mathscr R_n:I_n(g)R=0,\ K_iR=0\text{ for all }i\}
=\mathbb C.
\tag{5}
\]
No rectangle, finite-dimensionality, or raising-invariance assumption is imposed in (5). Constants belong to this kernel: each matching operator on an odd set has an unmatched derivative, and the derivative-free final line of (3) leaves an odd set.

Together with \(g\ne0\), the exclusion of \(c(c+1)\) is equivalent to requiring
\[
g-r(r-1)\ne0\quad\text{for every even integer }r.
\tag{6}
\]
Indeed, the two roots \(-c,c+1\) have opposite parity; conversely every nonzero even integer \(r\) gives one such nonnegative integer \(c\).

## Transverse coefficient

For the physical application put \(g=2m\), with \(m\ge5\) odd. For odd \(n\), define
\[
J_iR=(-1)^n\Delta_n^{-2m}
[\epsilon_i^3\prod_{j\ne i}\epsilon_j]\,
\Delta_n(x+\epsilon)^m\Delta_n(x-\epsilon)^mR(x-\epsilon).
\tag{7}
\]
Then the exact differential-operator identity is
\[
6J_i=\left(\partial_i^2-3\sum_{j\ne i}w_{ij}\right)\circ I_n(g)+2K_i.
\tag{8}
\]
The composition sign matters: \(\partial_i^2\) differentiates the coefficients of \(I_n\).

Here is a direct verification for arbitrary odd \(n\). Put \(O=[n]\setminus i\), and abbreviate
\[
\begin{aligned}
P_i&=I_O,&
A_i&=\sum_{j\in O}w_{ij}I_{O\setminus j},\\
B_i&=\sum_{j<k\in O}w_{ij}w_{ik}I_{O\setminus\{j,k\}},&
D_i&=\sum_{j<k<l\in O}w_{ij}w_{ik}w_{il}I_{O\setminus\{j,k,l\}},
\end{aligned}
\]
and \(V_i=\sum_{j\in O}w_{ij}\). Thus
\[
I_n=P_i\partial_i+A_i,
\qquad
K_i=A_i\partial_i^2-(\partial_iA_i)\partial_i+3B_i\partial_i+3D_i,
\tag{9}
\]
where \(\partial_iA_i\) in (9) means differentiation of its coefficient functions only.

Work modulo \(\epsilon_i^4\) and \(\epsilon_j^2\) for \(j\ne i\). A pair involving \(i\) contributes
\[
\left(1-\frac{(\epsilon_i-\epsilon_j)^2}{(x_i-x_j)^2}\right)^m
=1-\frac{w_{ij}}2\epsilon_i^2+w_{ij}\epsilon_i\epsilon_j
-\frac{g-2}{2g}w_{ij}^2\epsilon_i^3\epsilon_j.
\tag{10}
\]
Pairs not involving \(i\) contribute \(1+w_{jk}\epsilon_j\epsilon_k\). Sorting the surviving terms by the number of pairs incident to \(i\), and Taylor expanding \(R(x-\epsilon)\), gives
\[
6J_i=P_i\partial_i^3-3V_iP_i\partial_i
+3A_i\partial_i^2-3V_iA_i
+\frac6g\sum_jw_{ij}^2I_{O\setminus j}
+6B_i\partial_i+6D_i.
\tag{11}
\]
Since \(\partial_i^2w_{ij}=6w_{ij}^2/g\), expanding the right side of (8) using (9) gives exactly (11). This also proves the identity formally for complex \(g\ne0\), with the binomial coefficients in (10) interpreted algebraically.

## Diagonal reduction

We prove (5) by induction in odd \(n\), starting with \(I_1=\partial_1\). Let \(\mathcal K_n\) denote the left side of (5). It is graded by total degree and stable under
\[
E=\sum_i\partial_i.
\tag{12}
\]
Indeed, all coefficient functions are translation invariant and homogeneous. Moreover, \(E\) is locally nilpotent on \(\mathscr R_n\): writing an element as a polynomial divided by a power of \(\Delta_n\), the denominator is killed by \(E\).

First take a nonzero homogeneous \(R\in\mathcal K_n\) with \(ER=0\). At a generic pair diagonal write
\[
\delta=x_1-x_2,\qquad y=(x_1+x_2)/2,\qquad Z=\{3,\ldots,n\},
\]
and
\[
R=\delta^r h(y,z)+O(\delta^{r+2}),\qquad h\ne0.
\tag{13}
\]
The integer \(r\) is even because \(R\) is symmetric. It may be positive, zero, or negative. Put \(\lambda_r=g-r(r-1)\), which is nonzero by (6), and \(P=I_Z(g)\). The leading coefficients are
\[
[\delta^{r-2}]I_nR=\lambda_rPh,
\qquad
[\delta^{r-2}]K_iR=\lambda_rK_i^Zh\quad(i\in Z),
\tag{14}
\]
where \(K_i^Z\) is (3) on the index set \(Z\).

To check (14), the only terms of a matching operator reaching this order either leave both \(1,2\) unmatched or match them to each other. They give
\(\partial_1\partial_2+g/\delta^2\), and
\(\partial_1\partial_2=\tfrac14\partial_y^2-\partial_\delta^2\).
For an external \(K_i\), every term whose displayed star removes one or both of \(1,2\) has at most one normal derivative and no \(\delta^{-2}\) coefficient. Such a term cannot contribute at order \(r-2\). The terms retaining both indices give precisely \(\lambda_rK_i^Z\). Higher even terms of (13) cannot contribute at that order.

It follows that \(Ph=K_i^Zh=0\). Expand \(h\) at \(y=\infty\). Every Laurent coefficient belongs to \(\mathscr R_{n-2}\): its only possible denominators are remaining diagonals in \(z\), since factors \(y-z_j\) expand with polynomial coefficients in \(z\). These coefficients are symmetric in \(z\), and coefficient extraction commutes with \(P,K_i^Z\). The induction hypothesis makes every Laurent coefficient constant in \(z\). Thus \(h\) is independent of \(z\). The leading coefficient of \(ER=0\) then gives \(\partial_yh=0\), so
\[
h=a\in\mathbb C\setminus\{0\},\qquad \deg R=r.
\tag{15}
\]

If \(r\ge0\), symmetry gives nonnegative valuation on every possible pole divisor, so \(R\) is polynomial. If \(r=0\), (15) makes it constant. If \(r>0\), the polynomial is divisible by \(\Delta_n^r\), whose degree is \(r n(n-1)/2>r\) for \(n\ge3\). This contradicts (15). It remains to exclude \(r<0\).

## Negative valuation

Retain (15), and refine the expansion to
\[
R=a\delta^r+\delta^{r+2}b(y,z)+O(\delta^{r+4}).
\tag{16}
\]
Define
\[
L=\sum_{j\in Z}\frac{g}{(y-z_j)^2}I_{Z\setminus j}(g),
\qquad \ell(y,z)=L1.
\tag{17}
\]
The following three coefficients follow directly from grouping the matchings:
\[
[\delta^{r-3}]K_1R
=ar\{3g-(r-1)(r-2)\}\ell,
\tag{18}
\]
\[
[\delta^r]I_nR
=\{g-(r+2)(r+1)\}Pb-ar\,\partial_y\ell,
\tag{19}
\]
\[
[\delta^{r-2}]K_1R
=g(r+2)(r+3)Pb
+\frac{ar}{2}\{3g-(r-1)(r-4)\}\partial_y\ell.
\tag{20}
\]

For completeness, the matching decomposition for (19) is
\[
\begin{aligned}
I_n={}&(\partial_1\partial_2+w_{12})P\\
&+\sum_{j\in Z}(w_{1j}\partial_2+w_{2j}\partial_1)I_{Z\setminus j}\\
&+\sum_{\substack{j,k\in Z\\j\ne k}}w_{1j}w_{2k}I_{Z\setminus\{j,k\}}.
\end{aligned}
\tag{21}
\]
The first line acting on \(\delta^{r+2}b\) gives the first term of (19). On \(a\delta^r\), the second line gives
\(2gar\sum_j(y-z_j)^{-3}I_{Z\setminus j}1=-ar\partial_y\ell\).
The last line kills the constant coefficient because \(|Z\setminus\{j,k\}|\) is odd.

For (18)--(20), set
\[
L_+(\delta)=\sum_{j\in Z}\frac{g}{(y+\delta/2-z_j)^2}I_{Z\setminus j}.
\]
The terms of \(K_1(a\delta^r)\) through order \(r-2\) are
\[
ar\{3g-(r-1)(r-2)\}\delta^{r-3}L_+(\delta)1
+ar(r-1)\delta^{r-2}(\partial_{x_1}L_+(\delta))1
+O(\delta^{r-1}).
\tag{22}
\]
Here coefficient differentiation \(\partial_{x_1}\) of \(L_+\) is ordinary differentiation of its first argument, so at \(\delta=0\) it equals \(\partial_yL\). Expanding \(L_+(\delta)=L+(\delta/2)\partial_yL+O(\delta^2)\) gives the terms proportional to \(a\) in (18) and (20). The terms incident to the pair \(12\) acting on \(\delta^{r+2}b\) give \(g(r+2)(r+3)Pb\) in (20). All-\(Z\) two-star terms that nominally reach order \(r-2\) kill the constant coefficient by odd cardinality of their remaining matching operator. Three-star terms start at order \(r-1\). Finally, the remainder in (16) can start no earlier than order \(r\) under \(K_1\), which lowers the normal order by at most four. Thus none of the displayed coefficients omits a higher Laurent term.

Both \(\ell\) and \(\partial_y\ell\) are nonzero rational functions. Indeed, with \(k=|Z|\) odd,
\[
\ell=I_{\{y\}\cup Z}(g)1
\]
is the perfect-matching sum on an even set. After factoring out \(g^{(k+1)/2}\), every summand is positive at distinct real coordinates. Also its leading term at \(y=\infty\) is a nonzero multiple of \(y^{-2}\); the coefficient is a sum of positive perfect-matching products on the sets \(Z\setminus j\). This proves the two nonvanishing statements for every complex \(g\ne0\).

Since \(a,r,\ell\) are nonzero, (18) forces
\[
3g=(r-1)(r-2).
\tag{23}
\]
Equation (20) then becomes
\[
g(r+2)(r+3)Pb+ar(r-1)\partial_y\ell=0.
\tag{24}
\]
Eliminate \(Pb\) between (19) and (24), without dividing by either coefficient of \(Pb\), and use (23). The result, up to an irrelevant nonzero overall sign, is
\[
0=\frac{ar\,\partial_y\ell}{3}(r^2-1)(r^2-16).
\tag{25}
\]
As \(r<0\) is even, (25) forces \(r=-4\), and (23) then forces \(g=10\), excluded by (4). This excludes every negative valuation and finishes the classification of homogeneous \(E\)-annihilated vectors in \(\mathcal K_n\).

## Translation descent

It remains to pass from those vectors to the entire common kernel; finite-dimensional \(SL_2\) representation theory is not needed. If a nonconstant homogeneous \(R\in\mathcal K_n\) existed, local nilpotence of \(E\) and the classification just proved would make its last nonzero derivative a nonzero constant. Consequently, an earlier derivative would give
\[
G\in\mathcal K_n,\qquad \deg G=1,\qquad EG\in\mathbb C\setminus\{0\}.
\tag{26}
\]
If \(G\) had a negative diagonal valuation \(r\), the same nonresonant reduction (14) and Laurent-coefficient argument would make its leading coefficient \(h\) independent of \(z\). Since \(EG\) has no pole, the coefficient of \(\delta^r\) in \(EG\) gives \(\partial_yh=0\). But \(h\) is homogeneous of degree \(1-r\ne0\), a contradiction. Thus \(G\) is a symmetric polynomial of degree one, so \(G=a e_1(x)\).

For odd \(n\),
\[
I_n(g)e_1(x)
=g^{(n-1)/2}\sum_{\substack{M\text{ matching}\\|M|=(n-1)/2}}
\prod_{\{i,j\}\in M}(x_i-x_j)^{-2}\ne0.
\tag{27}
\]
The matching sum is positive at distinct real coordinates and hence is a nonzero rational function. This contradicts (26). Since \(\mathcal K_n\) is graded, its arbitrary elements also are constants. The induction and theorem (5) are proved.

## Actual exterior shuffle

Let \(n=q\ge3\) be odd, \(m\ge5\) odd, and \(V=\operatorname{Sym}^{m(n-1)}\mathbb C^2\). Any \(\alpha\in\Lambda^nV\) has alternant
\[
\alpha(x)=\Delta_n(x)P(x)=\Delta_n(x)^mR(x),
\qquad R=\Delta_n^{-(m-1)}P\in\mathscr R_n.
\tag{28}
\]
The parity of \(m-1\) makes \(R\) symmetric. In particular, \(R=1\) represents \(C_m\).

Use the standard increasing Slater convention, so the actual alternant of \(C_m\wedge\alpha\) is the signed shuffle over a first block of \(n\) variables for \(C_m\) and its complementary block for \(\alpha\). Specialize its \(2n\) ordered arguments to
\[
(x_1+\epsilon_1,x_1-\epsilon_1,\ldots,x_n+\epsilon_n,x_n-\epsilon_n).
\tag{29}
\]
For the coefficients \(\prod_j\epsilon_j\) and \(\epsilon_i^3\prod_{j\ne i}\epsilon_j\), any shuffle placing both members of a pair in the \(C_m\)-block vanishes: that pair contributes its separation to the power \(m\ge5\), larger than every requested individual exponent. The other block is the actual polynomial alternant \(\alpha\), so it cannot cancel that factor with a pole. A shuffle omitting a pair from the \(C_m\)-block must double another pair, since the block has size \(n\). Thus precisely the assignments choosing one member of every pair survive.

Let \(\sigma_n=(-1)^{n(n-1)/2}\). If the \(C_m\)-block chooses \(x_i+s_i\epsilon_i\), \(s_i\in\{1,-1\}\), the shuffle sign is \(\sigma_n\prod_i s_i\). The base sign counts the inversions between the odd and even positions of (29); switching a pair reverses its sign. Therefore a coefficient with every \(\epsilon_i\)-exponent odd is exactly \(2^n\sigma_n\) times that coefficient in
\[
\mathcal F(\epsilon)=\Delta_n(x+\epsilon)^m\Delta_n(x-\epsilon)^mR(x-\epsilon).
\tag{30}
\]
This is an identity for the actual alternating shuffle, before division by any target Vandermonde.

The square-zero factorization
\[
\Delta_n(x+\epsilon)^m\Delta_n(x-\epsilon)^m
=\Delta_n(x)^{2m}\prod_{i<j}(1+w_{ij}\epsilon_i\epsilon_j)
\quad\pmod{\epsilon_1^2,\ldots,\epsilon_n^2}
\]
gives
\[
[\prod_i\epsilon_i]\mathcal F
=(-1)^n\Delta_n^{2m}I_n(2m)R.
\tag{31}
\]
Every matching leaves \(n-2|M|\) Taylor derivatives on \(R(x-\epsilon)\), accounting for the common sign. By definition (7), the higher coefficient is
\[
[\epsilon_i^3\prod_{j\ne i}\epsilon_j]\mathcal F
=(-1)^n\Delta_n^{2m}J_iR.
\tag{32}
\]

If \(C_m\wedge\alpha=0\), the actual coefficients (31)--(32), each multiplied by the nonzero scalar \(2^n\sigma_n\), vanish. Hence \(I_n(2m)R=J_iR=0\), and (8) gives \(K_iR=0\) for every \(i\). If \(m\) is odd, nontriangular, and at least seven, then \(g=2m\) satisfies (4). The operator theorem gives \(R\in\mathbb C\), so \(\alpha\in\mathbb CC_m\). Conversely \(C_m\wedge C_m=0\), since its exterior degree is odd. This proves (1), including the full incoming image.

## Scope and provenance

The dimension in (1) is \(N=m(q-1)+1\), but only physical degree \(q\) is proved exact here. The [rational pole injection theorem](generalized-laughlin-rational-pole-induction.md) separately handles degrees below \(q\). No assertion about all lower-window degrees follows from these fixed-degree results, and the full invariant Laughlin family is not asserted to satisfy GCW.

The cubic transverse identity and three-variable pole mechanism were developed in the [cubic first-boundary source](laughlin-cubic-first-boundary-exactness.md). The present proof adds the full odd-variable matching operator, its nonresonant diagonal induction, the uniform two-equation elimination leaving only \(g=10\), and translation descent on the unrestricted rational ring. `/root` independently verified the general operator and elimination. `/root/linear_u_koszul_construction/transverse_w_check` independently grouped the matchings for (18)--(20), checked the complex-coupling nonvanishing, and identified the precise parity cancellation in (22). These are contributor checks. Separate whole-source review is required before canonical promotion.
