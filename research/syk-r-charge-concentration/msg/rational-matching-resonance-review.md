# Independent review of rational matching resonance

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source, both directions of its classification, and its stated physical scope.** No mathematical correction is required.

## Source binding and independence

The complete reviewed source is [Rational matching resonance](rational-matching-resonance.md), SHA-256 `285d40e47ab7d24e6a419383622b2b4f385dde7445992fed401b55b7f678c456`. The reviewer first read it after the freeze notice and checked that hash. The source was not edited.

The reviewer did not contribute to this extension. Every section was checked independently. A read-only focused audit by `/root/kernel_wall_whole_review/dependency_quantifier_check` separately checked the converse and scalar injectivity argument and agreed. Author and contributor checks were not substituted for this review. No rank experiment, parameter scan, or certificate replay was used.

The preceding [rational-pole source](generalized-laughlin-rational-pole-induction.md), SHA-256 `a4a7b86b2c0eface25705ca10ecd3053d4590309dc5be096af9b32a6506c42e5`, already passed this reviewer's [complete independent review](generalized-laughlin-rational-pole-review.md), SHA-256 `55bbbf85bb4cdfee79100fc48c01dbc75c859a18b9791f0d13b861d2026c7684`. Those hashes remain unchanged.

The new converse uses [contravariant ideal descent](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md), SHA-256 `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce`, and its [complete algebraic review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-uniform-algebraic-review.md), SHA-256 `64933d8d6cd93596003dd27b0a2c1ebcc785cb944364333241931cce4846f128`. Their full-ring pairing, transpose, and product-rule hypotheses were checked against the present use.

## Necessity and parameter quantifier

The theorem is stated for \(n\ge1\) and \(m\ne0\). The induction correctly uses \(n=0\) as an auxiliary identity-operator base and \(n=1\) as the constant-kernel base. In the latter dimension, stability is possible precisely at \(a=0\).

Outside the stated exceptional locus in dimension \(n\), one is also outside it in dimension \(n-2\) when \(n-2\ge1\). Parity is unchanged, and the possible progression
\[
\{0,r,\ldots,(n-3)r\}
\]
is contained in the dimension-\(n\) progression. The case \(n=2\) uses the identity-operator base directly. Thus the induction invokes nonexistence only at parameters where it has been established.

The pair-diagonal coefficient of the matching operator is unchanged from the accepted proof:
\[
[\delta^{s-2}]\mathcal I_{n,m}f
=\bigl(2m-s(s-1)\bigr)\mathcal I_{n-2,m}h.
\]
The independent raising parameter changes only the coefficient action to
\[
F_{n-2,a}+(2a-2s)y-y^2\partial_y.
\]
This follows directly from the first two coordinate summands of \(F_{n,a}\). The order-\(s\) filtration is preserved, including when an iterate's leading coefficient vanishes. The binomial elimination uses commutation of the \(y\)-operator with the \(z\)-operators, without assuming that \(F_{n-2,a}\) commutes with \(\mathcal I_{n-2,m}\).

The Laurent coefficient extraction at \(y=\infty\) still belongs to \(\mathscr R_{n-2}\), because the only extra denominator factors are \(y-z_i\). It retains every annihilation equation for the raising orbit. Consequently the nonresonant leading coefficient contradicts the induction hypothesis exactly as claimed.

If resonance occurs, the pair valuation is an even integer \(r\), with \(r(r-1)=2m\). There is at most one even integral root, and it is nonzero under the theorem's hypothesis. Symmetry gives that valuation at every pair diagonal. The accepted integral gauge therefore removes every possible pole and produces symmetric polynomials, with
\[
C_r\widetilde K=0,\qquad
F_{n,D}\widetilde K\subseteq\widetilde K,\qquad
D=a-r(n-1).
\]
The parameter \(r\) is regular in the accepted plus-sign convention. The polynomial nonvanishing conditions are
\[
D+rj=a-r(n-1-j)\ne0\qquad(0\le j<n),
\]
which are precisely exclusion of \(\{0,r,\ldots,(n-1)r\}\). Ideal descent proves nonexistence. Thus the necessity statement has the asserted full two-parameter range.

## Realization of the exceptional progression

For odd \(n\) and \(a=0\), constants are a literal stable kernel for any allowed \(m\): every matching leaves an unmatched derivative, and \(F_{n,0}1=0\).

For the resonant progression, fix \(a=rj\), \(0\le j<n\), and set
\[
\ell=n-1-j,\qquad D=-r\ell,\qquad
J=(e_{\ell+1},\ldots,e_n)\subset R_n.
\]
Every such \(J\) is proper and has no degree-zero part. The graded, nondegenerate symmetric Dunkl pairing therefore gives
\[
1\in\widetilde K:=J^{\perp_{B_r}}.
\]
In particular this algebraic orthogonal is nonzero. It is taken inside the full polynomial ring; no completed dual or truncated pairing is required.

Since \(e_nR_n\subset J\), adjointness gives, for every \(v\in\widetilde K\) and \(f\in R_n\),
\[
B_r(f,C_rv)=B_r(e_nf,v)=0.
\]
The product \(C_r\) preserves \(R_n\), so nondegeneracy on \(R_n\) yields \(C_rv=0\).

The invariance of \(J\) under the transpose \(A_D\) is the substantive new converse step. For every generator \(e_k\), \(k\ge\ell+1\), and every \(f\in R_n\), the accepted product rule gives
\[
A_D(e_kf)
=(n-k+1)(D+r(k-1))e_{k-1}f
+e_kA_Df-2B_k(f).
\]
At \(k=\ell+1\), the first coefficient vanishes because \(D+r\ell=0\). At \(k>\ell+1\), its elementary factor \(e_{k-1}\) belongs to \(J\). The remaining two terms belong to \(J\), since
\[
B_k(f)\in(e_k,\ldots,e_n)\subseteq J.
\]
Every element of \(J\) is a finite sum of such generator multiples, so \(A_DJ\subseteq J\).

For \(g\in J\) and \(v\in\widetilde K\), this gives
\[
B_r(g,F_{n,D}v)=B_r(A_Dg,v)=0,
\]
hence \(F_{n,D}\widetilde K\subseteq\widetilde K\). The integral even gauge \(\Delta_n^r\) is invertible in the rational localization and preserves symmetry. It produces a nonzero space satisfying both required conditions at \(a=rj\).

This proves realization of **every** exceptional value, including both endpoints and all intermediate values. At \(j=n-1\), the polynomial constant line is itself stable because \(D=0\), giving the explicit line \(\mathbb C\Delta_n^r\). At the other values the larger orthogonal construction supplies stability. The argument establishes existence, without asserting a classification of all kernel vectors.

## Scalar operator injectivity

The Möbius covariance has the correct weight. With
\[
y_i=\frac{x_i}{1+tx_i},\qquad w_i=1+tx_i,
\]
an unmatched derivative contributes \(w_i^{-2}\), while
\[
y_i-y_j=\frac{x_i-x_j}{w_iw_j}
\]
shows that a matched inverse square contributes both endpoint factors \(w_i^{-2}w_j^{-2}\). Distinct matching edges and unmatched indices have disjoint coordinate support. Consequently no derivative differentiates another factor, and every term has the common weight \(\prod_iw_i^{-2}\).

Differentiating the exact rational identity at \(t=0\) gives
\[
\mathcal I_{n,m}F_{n,0}
=(F_{n,0}-2e_1)\mathcal I_{n,m}
\]
with the stated sign. A finite-\(t\) substitution need not preserve the restricted pole ring, but that is not needed: the identity holds in the rational function field, and its derivative at zero acts on \(\mathscr R_n\). Both \(F_{n,0}\) and \(\mathcal I_{n,m}\) preserve that ring.

Thus the entire rational kernel is \(F_{n,0}\)-stable. At \(a=0\), the classification proves injectivity exactly for even \(n\) without an even integral resonance. The converse witnesses are explicit: constants for odd \(n\), and
\[
\mathcal I_{n,m}\Delta_n^r=\Delta_n^rC_r1=0
\]
at a resonance. Therefore source equation (14) is an actual if-and-only-if for the operator, under the standing hypothesis \(m\ne0\), and not merely a statement about selected stable subspaces.

## Actual physical scope

For the physical family, dividing a degree-\(k\) alternant by \(\Delta_k^m\) gives a symmetric rational function because both are alternating for odd \(m\). The raising parameter changes from \(m(q-1)\) to
\[
m(q-1)-m(k-1)=m(q-k),
\]
as claimed.

For odd \(q,m\) and even \(k\), this parameter is nonzero. At an even integral resonance,
\[
\frac ar=\frac{(r-1)(q-k)}2
\]
is a half-integer, since both numerator factors are odd. It cannot lie in the integral progression required by the theorem. The resulting scalar vanishing criterion is valid at every such degree.

The source correctly limits the actual exterior implication. At \(k=q-1\), the accepted full shuffle argument supplies the matching-operator equation. At \(k=q+1\), accepted degree-one injection gives nonzero vectors
\[
\alpha=C\wedge v,\qquad C\wedge\alpha=0.
\]
These are literal incoming boundaries, and their image is \(SL_2\)-stable because \(C\) is invariant. Normalization preserves their nonzero dimension and converts raising stability to the stated \(F_{k,a}\)-stability. Imposing the scalar matching equation on all actual cycles would therefore contradict the proved criterion.

The window arithmetic checks:
\[
\frac{N-q}{2}=\frac{(m-1)(q-1)}2.
\]
For \(m\ge5\), \(q\ge5\), this is strictly larger than \(q+1\); for \(q=3,m=5\), it equals \(q+1=4\). Hence the example has exactly the strict-window and endpoint status stated in the source.

The complete accepted result is the exact stable-kernel parameter locus, its realization, and the sharp scalar injectivity criterion. It does not identify later exterior cycles modulo their incoming boundaries, establish a stable-width exclusion, or add a full GCW/RC case.
