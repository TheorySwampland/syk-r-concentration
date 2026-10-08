# Independent review of generalized Laughlin injection

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source binding and independence

The complete reviewed source is [Generalized Laughlin injection by rational pole induction](generalized-laughlin-rational-pole-induction.md), SHA-256 `a4a7b86b2c0eface25705ca10ecd3053d4590309dc5be096af9b32a6506c42e5`. The reviewer first read it after its freeze notice and verified that hash. The source was not modified.

The reviewer did not participate in this derivation. Every section was checked from the stated operators and the actual exterior shuffle. The earlier author, root, and component checks were not substituted for this independent review. A read-only focused audit by `/root/kernel_wall_whole_review/dependency_quantifier_check` independently checked the rational theorem and gauge identities and agreed. No matrix experiment, finite parameter enumeration, or certificate replay was used.

The following accepted inputs were read, with their displayed hashes verified:

* [Contravariant ideal descent](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md), SHA-256 `a8c9d83dbfe06a34e9494c739ab1a1e1f5ad25290c846dace24d8c6da1fae0ce`.
* [Complete uniform algebraic review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-uniform-algebraic-review.md), SHA-256 `64933d8d6cd93596003dd27b0a2c1ebcc785cb944364333241931cce4846f128`.
* [Paired-shuffle identity](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-shuffle-identities.md), SHA-256 `cc1d22c828764919bfa3f3d3acaa022ecd0693d745f5392fe7b46011daa1a017`.
* [Actual family convention](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-family-and-quintic-certificate.md), SHA-256 `84594c5193e6be6eb196573512b76def730b4179d43b90f086808865001ee77c`.

Only the accepted operator theorem and exterior conventions are needed from these dependencies. The old finite quintic certificate is not a premise.

## Polynomial input and matching gauge

The accepted ideal-descent theorem applies to an arbitrary subspace of the full symmetric polynomial ring. It requires \(F_{n,D}\)-stability, annihilation by \(\prod_iT_i^{(\kappa)}\), regularity of \(\kappa\), and \(D+\kappa j\ne0\) for \(0\le j<n\). It has no finite-dimensionality, grading, rectangle, or positive-pairing requirement. The present application uses only even integer \(\kappa\), within the real-parameter domain of the accepted theorem. The accepted plus-sign singular-parameter classification makes every such integer regular.

The top-product identity has the required normalization. Expanding
\[
\Delta_n(x+\kappa\epsilon)H(x+\epsilon)
\]
in commuting square-zero variables makes its full coefficient the row determinant with entries
\[
x_i^{j-1}\partial_i+\kappa(j-1)x_i^{j-2}.
\]
The apparent second term is zero when \(j=1\). Factoring \(x_i\) from each corresponding Sekiguchi row proves precisely
\[
\Delta_n^{-1}[\epsilon]\,
\Delta_n(x+\kappa\epsilon)H(x+\epsilon)
=\left(\prod_i x_i\right)^{-1}S_n(0,\kappa)H
=C_\kappa H.
\]
Ascending rather than descending columns changes numerator and Vandermonde signs together.

The extension to symmetric rational functions is valid. After moving permutations to the right, the restricted Dunkl product is a finite-order rational differential operator. On the distinct-coordinate open set, elementary symmetric coordinates have nonzero Jacobian, so equality on all symmetric polynomials determines its action on the symmetric rational function field. No pairing or polynomial regularity statement is being extended to that field.

For even integral \(r\), \(\Delta_n^{-r}f\) remains symmetric. For each pair, the square-zero expansion gives
\[
(1+ra)(1+a)^{-r}
=1-\frac{r(r-1)}2a^2
=1+\frac{r(r-1)\epsilon_i\epsilon_j}{(x_i-x_j)^2}.
\]
The formula is valid for negative as well as positive integral \(r\). Overlapping pairs vanish, and every unmatched variable supplies one ordinary derivative. Thus when \(r(r-1)=2m\),
\[
\mathcal I_{n,m}f=\Delta_n^rC_r(\Delta_n^{-r}f).
\]
There is no extra factorial or matching multiplicity.

Finally,
\[
\sum_i x_i^2\partial_i\log\Delta_n
=\sum_{i<j}(x_i+x_j)
=(n-1)\sum_i x_i
\]
gives the exact raising-parameter shift \(m\mapsto m-r(n-1)\). All uses of this gauge in the proof have integral exponents.

## Diagonal induction

The bases are correct: \(\mathcal I_{0,m}=1\), while for \(n=1\), annihilation by \(\partial_1\) makes every vector constant and \(\partial_1F_{1,m}\) multiplies it by \(m\). This also explains why \(m\ne0\) is needed.

At the generic diagonal \(x_1=x_2\), write
\[
f=\delta^rh(y,z)+O(\delta^{r+1}),\qquad
\delta=x_1-x_2,\quad y=(x_1+x_2)/2.
\]
Symmetry makes the Laurent expansion even in \(\delta\), hence \(r\in2\mathbb Z\). Only two matching types can contribute to order \(r-2\): both indices unmatched, or matched to each other. Their combined coefficient is
\[
\bigl(2m-r(r-1)\bigr)\mathcal I_{n-2,m}h.
\]
If an index is matched to a remaining variable, that denominator is a unit at the generic diagonal and at most one normal derivative remains. Such a term cannot contribute at order \(r-2\). Normal ordering ensures that no hidden derivative differentiates these coefficients.

In these coordinates the first two raising summands are
\[
2my-(y^2+\delta^2/4)\partial_y-2y\delta\partial_\delta.
\]
They do not lower \(\delta\)-order. On its order-\(r\) coefficient the induced operator is \(A+B\), with
\[
A=F_{n-2,m},\qquad
B=(2m-2r)y-y^2\partial_y.
\]
Consequently the order-\(r\) coefficient of every iterate is \((A+B)^\ell h\), even if that coefficient becomes zero and the actual valuation rises. Extracting order \(r-2\) remains valid in that case.

If \(2m-r(r-1)\ne0\), the annihilation of every raising iterate gives
\[
\mathcal I_{n-2,m}(A+B)^\ell h=0
\quad(\ell\ge0).
\]
The operator \(B\) commutes with \(A\) and with \(\mathcal I_{n-2,m}\). In the binomial expansion, every term with an \(A\)-exponent smaller than \(\ell\) is zero by induction on \(\ell\). This leaves
\[
\mathcal I_{n-2,m}A^\ell h=0.
\]
The argument does not commute \(A\) past \(\mathcal I_{n-2,m}\).

The Laurent extraction at \(y=\infty\) has the claimed coefficient ring. Expressing \(f\) as a polynomial divided by a power of \(\Delta_n\) shows that \(h\) has denominators only among \(z_i-z_j\) and \(y-z_i\). Expansion of the latter at infinity has polynomial \(z\)-coefficients. Hence every Laurent coefficient is in \(\mathscr R_{n-2}\), and at least one is nonzero. The \(z\)-operators commute with coefficient extraction. Its full \(F_{n-2,m}\)-orbit is therefore killed by \(\mathcal I_{n-2,m}\), contradicting the induction hypothesis.

This proves the resonance equation for every nonzero member of \(K\), with no bound on its degree, pole order, or orbit dimension.

## Resonance and removal of poles

The two roots of \(r(r-1)=2m\) sum to one. At most one can be even integral; if it exists, it is common to every nonzero member of \(K\). It is nonzero because \(m\ne0\). Full permutation symmetry transfers that valuation to every pair diagonal.

Dividing by \(\Delta_n^r\) therefore removes every possible denominator divisor in \(\mathbb C[x,\Delta_n^{-1}]\). Unique factorization gives
\[
\widetilde K=\Delta_n^{-r}K
\subseteq\mathbb C[x]^{S_n},
\]
including for negative \(r\). This is the step that makes the polynomial ideal-descent theorem applicable.

The matching and raising identities give \(C_r\widetilde K=0\) and \(F_{n,D}\widetilde K\subseteq\widetilde K\), where \(D=m-r(n-1)\). For every required \(j\),
\[
D+rj
=r\left(\frac{r-1}{2}-(n-1-j)\right)\ne0.
\]
The factor in parentheses is a nonzero half-integer, and \(r\ne0\) is a regular integer parameter. Every hypothesis of the accepted polynomial theorem holds, so \(\widetilde K=0\).

Thus the rational theorem holds for every \(n\ge0\) and every nonzero complex \(m\). Nonresonant complex parameters were disposed of by the diagonal induction; the pairing is used only after resonance forces an even integer Dunkl parameter and all rational poles have been removed.

## Actual exterior shuffle

For even \(p\ge2\), odd \(m\ge3\), and \(q=p+1\), the alternant \(\Delta_q^m\) is nonzero, alternating, and has separate degree \(mp\). In the unscaled monomial convention it defines an actual exterior vector in \(\Lambda^q\operatorname{Sym}^{mp}\mathbb C^2\). Its homogenization is a product of \(SL_2\)-invariant pair brackets, proving the stated invariance.

Dividing a source alternant by \(\Delta_p\) leaves the symmetric rectangle of separate degree
\[
D=mp-(p-1)=(m-1)p+1.
\]
The signed exterior shuffle divided by the full target Vandermonde gives exactly source equation (18); its cross denominator includes the shuffle sign. Its target separate degree is \(mp-2p=(m-2)p\). Equivariance and the same Vandermonde differentiation identity make its kernel \(F_{p,D}\)-stable.

The confluence argument keeps all terms of the actual shuffle. Before dividing by the full Vandermonde, a term putting both members of one pair into the \(C\)-block contains the pair separation to power at least \(m\ge3\). It cannot contribute to the coefficient linear in every separation. Omitting \(y\) from that block forces such a double assignment. Hence the surviving assignments contain \(y\) and exactly one point from every pair in \(C\). Their signed coefficient is the product of \(\partial_{u_i}-\partial_{v_i}\) in (19).

The base assignment has shuffle sign \((-1)^{p(p-1)/2}\), and swapping one pair reverses it. The full Vandermonde has leading paired factor
\[
(\epsilon_1\cdots\epsilon_p)\Delta_p(x)^4
\prod_i(y-x_i)^2.
\]
This verifies the normalization and the absence of a factorial in (19). Only the forward implication from a zero full shuffle is used.

## Highest free-coordinate coefficient

The numerator of (19) has \(y\)-degree at most \(mp\), and its denominator is monic of \(y\)-degree \(2p\). Since the quotient is a polynomial of degree at most \((m-2)p\), its coefficient at that degree is obtained by taking the numerator's leading coefficient. Any derivative hitting \(\prod_i(y-u_i)^m\) lowers that degree. The resulting coefficient is precisely (20).

For \(R=\Delta_p^{-(m-1)}P\), symmetry is preserved because \(m-1\) is even. Substitution yields
\[
\Delta_p(x+\epsilon)^m\Delta_p(x-\epsilon)^mR(x-\epsilon).
\]
For one pair, with \(d=x_j-x_i\) and \(a=\epsilon_j-\epsilon_i\),
\[
(d+a)^m(d-a)^m
=d^{2m}\left(1+\frac{2m\epsilon_i\epsilon_j}{d^2}\right).
\]
Thus disjoint matchings contribute \((2m)^{|M|}\), while each unmatched variable contributes a derivative of \(R(x-\epsilon)\). Its sign is
\[
(-1)^{p-2|M|}=(-1)^p.
\]
The complete coefficient is therefore exactly
\[
(-1)^{p(p-1)/2}(-1)^p
\Delta_p^{2m-4}\mathcal I_{p,m}R,
\]
as claimed. Equality is first checked on the distinct-coordinate open set, where every rational substitution is defined; that is sufficient for the kernel implication. No fractional power is introduced.

Finally,
\[
D-(m-1)(p-1)=m.
\]
The transformed kernel is consequently \(F_{p,m}\)-stable and killed by \(\mathcal I_{p,m}\). The rational theorem makes it zero, proving injectivity of the actual exterior multiplication map.

## Degree and scope

The propagation to source degrees \(k<p\) is valid. Choose a nonzero exterior basis coefficient of a putative kernel vector and a disjoint basis wedge of degree \(p-k\). The coefficient on their union cannot cancel with another source coefficient, so the resulting degree-\(p\) vector is nonzero and remains killed by \(C\), a contradiction. There are no incoming boundaries for \(k\le p=q-1\).

At \(m=3\), \(N=3p+1\) makes the source and target dimensions equal, recovering the accepted adjacent isomorphism. For larger odd \(m\), the conclusion is an explicit injective family at \(N=m(q-1)+1\), through physical degree \(q-1\). It supplies neither exactness at the later physical layers nor a new full RC parameter pair. The complete fixed RC objective remains unresolved.
