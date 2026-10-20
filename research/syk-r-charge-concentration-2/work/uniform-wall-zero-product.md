# Zero-product incidence and square-zero critical kernels

Date: 2026-10-20. Author: Lacia research team.

Status: exact exploratory deductions, not independently reviewed. This note consolidates two consequences of an exterior intersection theorem, an exact tangent formula, and a conditional incidence target. It does not prove the target or eliminate all line-annihilated wall classes.

The unit [entry](../ENTRY.md) was read in full. No exterior multiplication matrix or numerical rank calculation was used. The preceding [critical codimension note](uniform-wall-critical-codimension.md) remains unchanged.

## Setup

Let \(q\ge3\) be odd, and put

\[
W=\mathbb C^{3q},\qquad E=\Lambda^qW,\qquad
M=\binom{3q}{q},\qquad
A=\binom{3q-1}{q-1}=\frac M3,
\]

\[
B=\binom{2q-1}{q-1},\qquad
R=\binom{2q}{q}.
\tag{1}
\]

For \(0\ne\beta\in E\), write

\[
K_\beta=\ker\!\left(\beta:E\longrightarrow\Lambda^{2q}W\right),
\qquad k_\beta=\dim K_\beta,\qquad h_\beta^q=k_\beta-1.
\tag{2}
\]

The last equality retains the incoming boundary line \(\mathbb C\beta\) and is asserted only for \(\beta\ne0\). In the tangent discussion, use the convention \(K_0=E\). The lower-gap hypothesis below means that multiplication by \(\beta\) is injective on \(\Lambda^jW\) for every \(0\le j<q\).

## Square-zero refinement

Suppose \(\beta\) has the lower gap and

\[
K_\beta\wedge K_\beta=0.
\tag{3}
\]

Then

\[
\boxed{\quad k_\beta\le A-B.\quad}
\tag{4}
\]

The exterior Hilton–Milner theorem states that a self-annihilating subspace of \(\Lambda^qW\), with no common nonzero annihilating vector, has dimension at most \(A-B+1\). Its hypotheses hold here: \(\beta\in K_\beta\), so a vector annihilating all of \(K_\beta\) would annihilate \(\beta\), contrary to the lower gap. [Bulavka–Gandini–Woodroofe, Theorem 1.5](https://arxiv.org/html/2406.17857v2).

The alternating form

\[
(u,v)\longmapsto\operatorname{top}(\beta uv)
\]

on \(E\) has radical \(K_\beta\), and hence

\[
k_\beta\equiv M\equiv A\pmod2.
\tag{5}
\]

Meanwhile \(B\) is even. Indeed, modulo \(2\),

\[
(1+x)^{2q-1}=(1+x)(1+x^2)^{q-1},
\]

so, since \(q-1\) is even,

\[
B\equiv\binom{q-1}{(q-1)/2}\equiv0\pmod2.
\]

The last central binomial coefficient is even because complementation pairs its subsets without fixed points. The endpoint \(A-B+1\) therefore has the wrong parity in (5), proving (4).

There are two further consequences.

First, the full kernel is saturated under annihilation:

\[
\operatorname{Ann}_{\Lambda^qW}(K_\beta)=K_\beta,
\qquad
\operatorname{Ann}_{\Lambda^jW}(K_\beta)=0\quad(0\le j<q).
\tag{6}
\]

For the first identity, (3) gives one inclusion, while \(\beta\in K_\beta\) gives the reverse inclusion. For the second, annihilating \(K_\beta\) entails annihilating \(\beta\), and the lower gap applies.

Second, \(\beta\) must be concise. Otherwise choose a hyperplane \(U\subset W\) supporting \(\beta\), and write \(W=U\oplus\mathbb Cz\). The lower gap makes

\[
\beta:\Lambda^{q-1}U\longrightarrow\Lambda^{2q-1}U
\]

injective. Duality inside \(U\) makes

\[
\beta:\Lambda^qU\longrightarrow\Lambda^{2q}U
\]

surjective. Its source and target dimensions are \(2A\) and \(A\). The spectator component \(z\Lambda^{q-1}U\) contributes no kernel, so \(k_\beta=A\), contradicting (4).

At a coefficient of globally maximal critical rank, the kernel product in (3) vanishes: the rank is constant on an ambient open, and the tangent calculation in the [preceding note](uniform-wall-critical-codimension.md#tangent-constraint) gives \(K_\beta^2=0\). Intersecting this open with the accepted generic lower-gap open therefore yields the generic bound

\[
h_{\mathrm{gen}}^q\le A-B-1.
\tag{7}
\]

This improves the coarse \(A-1\) bound but remains exponential. It does not control rank jumps on exceptional coefficients or on every moving line quotient.

## Exact incidence target

Consider the actual exterior zero-product variety

\[
Z_q=\{(\alpha,\beta)\in E\times E:\alpha\beta=0\}.
\tag{8}
\]

Let \(c_d\) be the codimension of the closure of the nonzero coefficient locus \(h_\beta^q\ge d\), with the empty locus assigned infinite codimension. The proposed target is

\[
\boxed{\quad \dim Z_q\le M+3q-1.\quad}
\tag{9}
\]

This is unresolved.

It is equivalent to the family of inequalities

\[
\boxed{\quad c_d\ge d-3q+2\qquad(0\le d\le M-1).\quad}
\tag{10}
\]

To see the equivalence, stratify the nonzero coefficient space by the exact value \(h_\beta^q=d\). Over each constant-rank stratum, the fiber in the other coefficient is the vector space \(K_\beta\), of dimension \(d+1\). A stratum of codimension \(c\) thus contributes dimension \(M-c+d+1\). The fiber over \(\beta=0\) has dimension \(M\). Taking the maximum over the finitely many exact strata proves the equivalence; threshold loci are unions of the exact strata with larger \(d\).

The hyperplane-supported family in the [preceding note](uniform-wall-critical-codimension.md#a-physical-hyperplane-supported-family) gives

\[
\dim Z_q\ge M+3q-1.
\tag{11}
\]

Indeed, its coefficient dimension is \(2A+3q-1\), and its critical raw kernel has dimension \(A\). Thus (9), if true, would be sharp on the whole coefficient space. It cannot be strengthened to the bound suggested only by the generic critical kernel.

There is a precise conditional consequence for the first even seed. For a generic \(q\)-form on \(3q+1\) variables, let \(b_d\) denote the dimension of the line locus with quotient critical cohomology dimension \(d\). The established restriction-incidence argument gives \(b_d\le3q-c_d\). Under (10),

\[
b_d+d-1\le6q-3.
\tag{12}
\]

For odd \(q\ge7\), the accepted secondary rank bound with \(r=2\) is

\[
S=\binom{q+4}{2}>6q-3.
\tag{13}
\]

The [secondary incidence criterion](uniform-wall-critical-stratum.md) would then kill every surviving leading class annihilated by at least one line, for any fixed primary pair and a generic actual secondary coefficient. This remains conditional on (9). Classes without a linear annihilator remain outside that conclusion.

## Tangent reformulation

For \(F:E^2\to\Lambda^{2q}W\), \(F(\alpha,\beta)=\alpha\beta\), the derivative is

\[
dF_{(\alpha,\beta)}(a,b)=a\beta+\alpha b.
\tag{14}
\]

Under the perfect top-wedge pairing between \(E\) and \(\Lambda^{2q}W\),

\[
(\operatorname{im}dF_{(\alpha,\beta)})^\perp
=K_\alpha\cap K_\beta.
\tag{15}
\]

Indeed, annihilating the first summand for every \(a\) is equivalent to belonging to \(K_\beta\), and annihilating the second for every \(b\) is equivalent to belonging to \(K_\alpha\). Hence the scheme tangent space to the zero-product equations satisfies the exact formula

\[
\boxed{\quad
\dim T^{\mathrm{scheme}}_{(\alpha,\beta)}Z_q
=M+\dim(K_\alpha\cap K_\beta).
\quad}
\tag{16}
\]

Consequently, a bound

\[
\dim(K_\alpha\cap K_\beta)\le3q-1
\tag{17}
\]

at a general point of every irreducible component would prove (9). Equation (17) has not been established. The dimension of a reduced component is bounded by the scheme tangent dimension; equality is not assumed, since the displayed equations may have extra infinitesimal directions.

## Fixed rectangular family

A broad class of elementary counterexample attempts can be excluded.

Let \(P,Q\subset E\) be fixed nonzero linear subspaces satisfying \(P\wedge Q=0\). The exterior cross-annihilation theorem gives

\[
\dim P+\dim Q\le M-R+1.
\tag{18}
\]

This is [Bulavka–Gandini–Woodroofe, Theorem 1.7](https://arxiv.org/html/2406.17857v2), applied with exterior degree \(q\) and ambient dimension \(3q\).

Consider the image of

\[
\operatorname{GL}(W)\times P\times Q\longrightarrow E^2,
\qquad(g,\alpha,\beta)\longmapsto(g\alpha,g\beta).
\]

Every fiber has dimension at least one: scalar matrices can be absorbed by multiplying both \(\alpha\) and \(\beta\) by the inverse \(q\)-th power of the scalar. Therefore

\[
\begin{aligned}
\dim\overline{\operatorname{GL}(W)\cdot(P\times Q)}
&\le9q^2+\dim P+\dim Q-1\\
&\le M+9q^2-\binom{2q}{q}.
\end{aligned}
\tag{19}
\]

For every integer \(q\ge5\),

\[
\binom{2q}{q}>9q^2.
\tag{20}
\]

At \(q=5\), this is \(252>225\). The successive ratio of the left side is \(4-2/(q+1)\), larger than the successive ratio \((q+1)^2/q^2\) of the right side for \(q\ge5\). Thus

\[
\boxed{\quad
\dim\overline{\operatorname{GL}(W)\cdot(P\times Q)}<M
\qquad(q\ge5).
\quad}
\tag{21}
\]

The same exclusion holds for any finite union of such fixed-orbit rectangular families. It does not bound families of rectangles with additional moduli, or nonrectangular families in which \(K_\alpha\) varies with \(\alpha\). The hyperplane-supported family proving (11) is of the latter kind.

## Moving common factor

One family with additional moduli can also be excluded. Let \(F_d\subset E^2\) be the locus of pairs admitting a common nonzero homogeneous factor of degree \(d\):

\[
\alpha=\theta u,\qquad \beta=\theta v,
\qquad
0\ne\theta\in\Lambda^dW,\quad
u,v\in\Lambda^{q-d}W.
\]

No zero-product condition is imposed in this definition. Thus a bound for all of \(F_d\) also bounds \(F_d\cap Z_q\).

For \(2\le d\le q-1\), choose the factor projectively. Each multiplication image has dimension at most \(\binom{3q}{q-d}\), so

\[
\begin{aligned}
\dim\overline{F_d}
&\le\binom{3q}{d}-1+2\binom{3q}{q-d}\\
&\le\binom{3q}{q-1}+2\binom{3q}{q-2}-1\\
&=\frac{2q^2}{(2q+1)(q+1)}M-1\\
&<M-1.
\end{aligned}
\tag{22}
\]

The second inequality uses monotonicity of the binomial coefficients below the middle degree. The first can equivalently be obtained from the total space of two copies of \(\mathcal O(-1)\otimes\Lambda^{q-d}W\) over \(\mathbb P(\Lambda^dW)\); parameter redundancies only lower the image dimension.

For \(d=1\), multiplication by a line generator has image dimension \(A\), giving

\[
\dim\overline{F_1}\le2A+3q-1<M+3q-1.
\tag{23}
\]

For \(d=q\), the pairs are proportional, and

\[
\dim\overline{F_q}=M+1<M+3q-1.
\tag{24}
\]

Since there are only finitely many possible degrees, (22)–(24) exclude every family whose pair has a common nonconstant homogeneous factor, even when the factor and its degree vary. This conclusion does not assume that an even-degree factor squares to zero. It gives no factorization theorem for a general zero-product pair.

## Remaining gap

The square-zero refinement (4), saturation (6), tangent identity (16), rectangular-family exclusion (21), and moving common-factor bounds (22)–(24) are proved. The global incidence target (9), its rank-codimension form (10), and the generic common-kernel bound (17) remain open here.

No exterior counterfamily exceeding \(M+3q-1\) was found. No new \(q=3\) upper bound was established. The connection with the \(E_8\) graded representation on \(\Lambda^3\mathbb C^9\) was only an unpursued lead and is not used in any deduction.

The remaining task is to control coefficient-dependent annihilator families, especially those with concise lower-regular coefficients and large critical nullity. The present deductions do not establish universal R-charge concentration.
