# Independent review of uniform Laughlin first-boundary exactness

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source binding and independence

The complete reviewed source is [Uniform Laughlin first-boundary exactness](laughlin-uniform-first-boundary-exactness.md), SHA-256 `de3e1d1c3e469e8f11082cc9b3551f4881d5736cec7b3cb4a2ae71c059507cd2`. The reviewer first read it after the freeze notice, checked its hash, and independently checked every section. The source was not edited.

The reviewer did not contribute to this proof. A separate read-only audit by `/root/kernel_wall_whole_review/dependency_quantifier_check` independently recomputed the star identity, all three negative-valuation coefficients, the remainder bounds, the elimination, and the complex-coupling nonvanishing. It agreed with the complete audit here. Contributor checks were not substituted for this review. No parameter scan, multiplication-matrix experiment, or certificate replay was used.

The main argument is self-contained in its matching definitions and actual shuffle. Its comparison with the separate cubic theorem agrees with [the cubic source](laughlin-cubic-first-boundary-exactness.md), SHA-256 `5cebabdb4b0d465523aebec70875e3619cdcf00c106e547d4cdace9756ebcf36`, and its [complete independent review](laughlin-cubic-first-boundary-review.md), SHA-256 `994d960c85994a8cf6b7ba1d7a821c928b6bfa0ec70953fad4c879069904d44b`. Their hashes and stated scope were checked; the stronger cubic proof is not a premise of the uniform induction. The lower-degree comparison uses the previously reviewed [generalized injection theorem](generalized-laughlin-rational-pole-induction.md) within its actual range.

## Parameter and kernel

The stated exclusions ensure
\[
\lambda_r=g-r(r-1)\ne0
\]
for every even integer \(r\). The positive even roots give \(g=c(c+1)\) with odd \(c\), and the negative even roots give that same sequence with even \(c\); \(r=0\) accounts for \(g=0\). The additional exclusion \(g=10\) is separate and is exactly where the later elimination leaves a possible pole.

For odd \(n\), constants are killed by \(I_n\) and every \(K_i\). An odd matching set always has an unmatched derivative. In the two-star term, the displayed \(\partial_i\) kills a constant after the remaining matching coefficients, which are independent of \(x_i\); the derivative-free three-star term has an odd remaining set. Empty sums cover \(n=1\).

The common kernel is graded: \(I_n\) has homogeneous degree \(-n\), and \(K_i\) has degree \(-n-2\). All coefficients are invariant under simultaneous translation, so every operator commutes with \(E=\sum_i\partial_i\). This \(E\) is locally nilpotent on the entire localized ring: for a polynomial numerator over \(\Delta_n^t\), only that numerator is differentiated because \(E\Delta_n=0\). These facts justify the later use of homogeneous components and finite translation sequences without any finite-dimensional kernel hypothesis.

## Transverse star identity

The Taylor normalization in equations (7)--(11) is correct. Write \(t=\epsilon_i\), let the other \(\epsilon_j\) be square-zero, and work modulo \(t^4\). A pair involving \(i\) contributes
\[
1-\frac{w_{ij}}2t^2+w_{ij}t\epsilon_j
-\frac{g-2}{2g}w_{ij}^2t^3\epsilon_j.
\]
This follows from the second binomial term: \((t-\epsilon_j)^4=-4t^3\epsilon_j\) in this quotient. Pairs not involving \(i\) contribute \(1+w_{jk}\epsilon_j\epsilon_k\).

An independent collection of the full coefficient gives
\[
\begin{aligned}
J_i={}&\frac16P_i\partial_i^3+\frac12A_i\partial_i^2
-\frac12V_iP_i\partial_i+B_i\partial_i+D_i\\
&-\frac12V_iA_i+\frac1g\sum_jw_{ij}^2I_{O\setminus j}.
\end{aligned}
\]
The \(1/g\) coefficient is particularly sensitive: excluding reuse of the same edge in a quadratic-factor and one-star choice gives \(+1/2\), while its own cubic term gives \(-(g-2)/(2g)\). Their sum is \(1/g\). The common factor \((-1)^n\) in the definition of \(J_i\) supplies exactly the Taylor signs above.

Normal ordering gives
\[
I_n=P_i\partial_i+A_i,\qquad
K_i=A_i\partial_i^2-A_i'\partial_i+3B_i\partial_i+3D_i,
\]
where the prime differentiates coefficient functions only. Since \(P_i\) is independent of \(x_i\),
\[
(\partial_i^2-3V_i)\circ I_n
=P_i\partial_i^3+A_i\partial_i^2+2A_i'\partial_i
+A_i''-3V_iP_i\partial_i-3V_iA_i.
\]
Adding \(2K_i\) cancels the \(A_i'\) term. Finally,
\[
A_i''=\frac6g\sum_jw_{ij}^2I_{O\setminus j},
\]
so the result is exactly \(6J_i\). Thus equation (8), including its composition order and coefficients, holds. The formal calculation depends polynomially on \(g\) after the displayed substitutions, and its stated interpretation for complex \(g\ne0\) is valid.

## Leading diagonal reduction

Let \(R\) be homogeneous in the common kernel and satisfy \(ER=0\). At a generic pair diagonal its Laurent expansion has only even powers:
\[
R=\delta^rh(y,z)+O(\delta^{r+2}).
\]
Only leaving both \(1,2\) unmatched or matching them together lowers normal order by two in \(I_n\). The resulting operator on the coefficient is
\[
\partial_1\partial_2+\frac g{\delta^2},
\qquad
\partial_1\partial_2=\frac14\partial_y^2-\partial_\delta^2,
\]
giving \(\lambda_rPh\).

For \(K_i\) with \(i\in Z\), a star removing one or both of \(1,2\) leaves at most one normal derivative in its matching factor, and all its star coefficients are units at the generic diagonal. Such a term cannot reach order \(r-2\). If both indices remain, the same two-index calculation factors through the star on \(Z\), giving precisely \(\lambda_rK_i^Zh\). Higher even Laurent terms do not contribute at that order.

Thus \(h\) satisfies all common-kernel equations on \(Z\). Laurent expansion at \(y=\infty\) has coefficients in \(\mathscr R_{n-2}\): the extra factors \(y-z_j\) expand with polynomial \(z\)-coefficients, and only remaining pair diagonals can stay in denominators. The induction hypothesis makes every coefficient constant in \(z\). Equivalently, every \(z\)-derivative of the rational function \(h\) vanishes, so \(h\) depends on \(y\) alone. The leading equation from \(ER=0\) then makes it a nonzero constant \(a\).

Homogeneity gives \(\deg R=r\). If \(r\ge0\), symmetry and unique factorization remove every possible pole. At \(r=0\), the polynomial is constant. At \(r>0\), \(\Delta_n^r\) divides it, but
\[
\deg\Delta_n^r=\frac{rn(n-1)}2>r
\]
for \(n\ge3\), a contradiction. The base \(n=1\) was handled separately.

## Negative valuation coefficient

The remaining calculation retains the next Laurent coefficient:
\[
R=a\delta^r+\delta^{r+2}b+O(\delta^{r+4}),\qquad r<0.
\]
Let \(P=I_Z\), let \(L,L_+\) have the source definitions, and put \(\ell=L1\).

The decomposition (21) is exhaustive: \(1,2\) are mutually matched or both unmatched; exactly one is matched to \(Z\); or each is matched to a distinct member of \(Z\). On \(a\delta^r\), its last line vanishes because the remaining \(Z\)-set is odd. In its second line,
\[
w_{2j}-w_{1j}
=\frac{2g\delta}{(y-z_j)^3}+O(\delta^3).
\]
It therefore contributes \(-ar\,\partial_y\ell\) at order \(r\). The first line on \(\delta^{r+2}b\) contributes \(\{g-(r+2)(r+1)\}Pb\). This proves (19), including its sign.

For \(K_1(a\delta^r)\), the first-line terms with neighbor \(j\in Z\) contribute
\[
-ar(r-1)(r-2)\delta^{r-3}L_+1
+ar(r-1)\delta^{r-2}(\partial_{x_1}L_+)1.
\]
The two-star terms using edge \(12\) add
\[
3gar\delta^{r-3}L_+1.
\]
Their sum is exactly (22).

The remaining matching types cannot add a missing term at these orders. A two-star term using only neighbors in \(Z\) would need the \(x_2\)-derivative part of its remaining matching operator to reach order \(r-2\), but that part leaves an odd \(Z\)-matching set and kills the constant coefficient. Its surviving terms begin at order \(r-1\). Three-star terms containing \(12\) leave an odd set and vanish; those without \(12\) begin at order \(r-1\).

On \(\delta^{r+2}b\), only the first-line term with edge \(12\) reaches order \(r-2\). Since
\[
\partial_1=\partial_\delta+\tfrac12\partial_y,
\]
its leading coefficient is
\[
g(r+2)(r+3)Pb.
\]
All other terms start later. The remainder \(O(\delta^{r+4})\) contributes no earlier than order \(r\), because \(K_1\) lowers normal order by at most four.

Finally,
\[
L_+(\delta)=L+\frac\delta2\partial_yL+O(\delta^2),
\qquad
(\partial_{x_1}L_+)|_{\delta=0}=\partial_yL.
\]
These identities give precisely (18) and (20). In particular the coefficient in (20) proportional to \(a\) is
\[
\frac{ar}{2}\{3g-(r-1)(r-4)\}\partial_y\ell.
\]

## Nonvanishing and elimination

Writing \(k=|Z|\), every perfect matching in \(\ell\) has exactly \((k+1)/2\) edges. Hence all summands have the same nonzero factor \(g^{(k+1)/2}\). After removing it, the sum is positive at distinct real coordinates. This proves that \(\ell\) is nonzero for every complex \(g\ne0\), without assuming that the complex parameter itself is positive.

The \(y^{-2}\) coefficient is likewise that common factor times a positive sum of perfect-matching products on \(Z\setminus j\). It is nonzero, so \(\partial_y\ell\) has a nonzero \(y^{-3}\) coefficient.

Equation (18) therefore forces \(3g=(r-1)(r-2)\). Put
\[
A=g-(r+2)(r+1),\qquad B=g(r+2)(r+3).
\]
Equations (19) and (24) give
\[
A\,Pb=ar\,\partial_y\ell,\qquad
B\,Pb=-ar(r-1)\partial_y\ell.
\]
Eliminating by multiplication, without dividing by \(A\) or \(B\), yields
\[
ar\,\partial_y\ell\,[B+(r-1)A]=0.
\]
Using the forced value of \(g\),
\[
B+(r-1)A=\frac{(r^2-1)(r^2-16)}3.
\]
Thus a negative even \(r\) must be \(-4\), forcing \(g=10\). Its exclusion completes the classification of homogeneous \(E\)-annihilated vectors. No exceptional vanishing denominator was discarded.

## Translation descent

A hypothetical nonconstant homogeneous common-kernel vector has a last nonzero \(E\)-derivative. The preceding classification makes it a nonzero constant. Its penultimate derivative therefore has degree one and satisfies \(EG=c\ne0\). This follows from local nilpotence and homogeneity, without an \(SL_2\) decomposition.

If this \(G\) had a negative diagonal valuation, the leading reduction and Laurent argument would again make its leading coefficient independent of \(z\). The absence of a pole in \(EG\) forces its \(y\)-derivative to vanish. It would then be a nonzero constant, contradicting its required homogeneous degree \(1-r>0\).

Therefore \(G\) is a symmetric polynomial of degree one, \(G=a e_1\). In \(I_ne_1\), only matchings leaving exactly one unmatched index survive, and that derivative equals one. This gives exactly (27). Factoring out \(g^{(n-1)/2}\) leaves a positive matching sum at distinct real coordinates, so \(I_ne_1\ne0\). This is the required contradiction. Grading then proves the theorem for arbitrary rational inputs, not only homogeneous ones.

## Actual exterior map and incoming image

For odd \(m\), the nonzero alternating polynomial \(\Delta_n^m\) has separate degree \(m(n-1)\), and hence defines the stated actual exterior vector on \(\operatorname{Sym}^{m(n-1)}\mathbb C^2\). Every degree-\(n\) source alternant can be normalized as \(\alpha=\Delta_n^mR\), with \(R\in\mathscr R_n\). The incoming vector \(C_m\) is exactly \(R=1\).

The shuffle extraction is performed on the original polynomial alternants. A \(C_m\)-block containing both members of a pair has a factor \(\epsilon_j^m\), which cannot be canceled by its complementary polynomial block \(\alpha\). Since \(m\ge5\), such a term contributes neither to the all-linear coefficient nor to the coefficient cubic in one separation and linear in the others. Omitting a pair forces doubling another pair. Thus only the assignments choosing one member of every pair survive.

For the all-plus assignment, the shuffle sign is
\[
\sigma_n=(-1)^{n(n-1)/2}.
\]
Changing one pair choice reverses this sign and replaces that separation by its negative. Every requested exponent is odd. Consequently all \(2^n\) balanced assignments contribute equally, giving exactly the factor \(2^n\sigma_n\) in front of the corresponding coefficient of \(\mathcal F\). No factorial or target Vandermonde is omitted.

The all-linear coefficient is
\[
(-1)^n\Delta_n^{2m}I_n(2m)R,
\]
because a matching leaves \(n-2|M|\) Taylor derivatives. The transverse coefficient is the stated \((-1)^n\Delta_n^{2m}J_iR\). A zero actual exterior product therefore gives both equations. Applying (8) gives \(K_iR=0\); its derivative composition acts on the identically zero function \(I_nR\), so no coefficient derivative is lost.

For odd nontriangular \(m\ge7\), \(g=2m\) satisfies every exclusion in (4). The proved operator theorem gives \(R\in\mathbb C\), hence \(\alpha\in\mathbb CC_m\). Conversely \(C_m\wedge C_m=0\) because \(n=q\) is odd. Therefore the exterior kernel is exactly the incoming image \(C_m\Lambda^0V\), as asserted.

The theorem proves exactness at physical degree \(q\) for the explicit family, together with the separately accepted lower-degree injection. It does not assert failure at the excluded exponents, classify all higher-degree cohomology, or establish full GCW for this family. No new full generic RC parameter range follows from the source.
