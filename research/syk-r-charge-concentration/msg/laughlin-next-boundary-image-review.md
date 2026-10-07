# Independent review of the Laughlin next-boundary jet image

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source binding and independence

The complete reviewed source is [Laughlin next-boundary jet image obstruction](laughlin-next-boundary-image.md), SHA-256 `4c37796c59c11ed50eccaf27f1b8433667f1dad6f1866fd9637e03de4b3aba45`. The reviewer read the entire frozen file and verified this hash. The source was not edited.

The reviewer did not contribute to this derivation. Every statement and all nineteen equations were checked independently. A read-only focused audit by `/root/kernel_wall_whole_review/dependency_quantifier_check` separately checked the homogeneous jet degree, equivariant lift, representation decomposition, and source quotient and agreed. Contributor checks were not substituted for this review. No matrix experiment, parameter scan, or certificate replay was used.

The unit entry and input guide were read in full. The previously accepted [higher-degree first-jet source](laughlin-higher-degree-first-jet-quotient.md), SHA-256 `f51bbeea89c179ef3f08c6daaa0fb61458117df2da8dec4e8727e769aae5df63`, and [its complete review](laughlin-higher-degree-first-jet-review.md), SHA-256 `fec5e48200db476df69da1e9c2e57b012343c1f443f4c53bb8f65ff08249abc7`, supply only the stated contraction convention and eventual conditional cohomology injection. The new physical lift and source quotient are proved without a cycle hypothesis.

## Divisible-jet space and physical degree

The parameters satisfy
\[
k=q-1\ge2,\qquad p=k+2,\qquad d=mk,\qquad
T=(m+1)k-2=2A.
\]
Because \(k\) is even, \(A\) is integral. All exponents in the lift are nonnegative integers, and \((m-3)/2\ge1\).

The divisor in (4) has separate ordinary degree
\[
m(k-1)+(m-1)=d-1.
\]
Removing it from the physical jet bound leaves degree at most one in every \(u_i\). Its cluster degree is \(k(m-1)\), and
\[
2d-2-k(m-1)=T.
\]
Thus the residual bounds are exactly the claimed bounds after division. They are not assumed to characterize cycle jets.

The lifting choice (5) exists coefficientwise. For \(0\le r\le2A\), the proposed exponents satisfy \(a_r+b_r=r\) and both lie between zero and \(A\). The averaged monomial is symmetric in \(a,b\) and restricts to \(t^r\), including when \(a_r=b_r\). Symmetry and the separate-degree bounds in \(U\) are preserved.

## Explicit physical lift

Each summand in \(S_G\) is well defined on an unordered selected pair. The complement Vandermonde has even exponent \(m-1\), the cross factor is symmetric in the selected pair and in the complement, and \(\widetilde G\) has the same symmetries. Summing over all unordered pairs therefore gives a fully symmetric polynomial. Multiplication by \(\Delta_p\) gives an alternating polynomial.

The cutoff checks hold term by term. A complement coordinate has degree at most
\[
(m-1)(k-1)+(m-3)+1=(m-1)k-1=w.
\]
A selected coordinate has degree at most
\[
\frac{m-3}{2}k+A=(m-1)k-1=w.
\]
Multiplication by \(\Delta_p\) adds \(p-1=k+1\), and \(w+k+1=d\). Consequently the constructed \(\alpha_G\) is an actual element of \(\Lambda^p\mathbb C[z]_{\le d}\), with no enlargement of the source.

At \((U,t,t)\), exactly one summand can survive: the selected pair must be the two equal coordinates. If neither is selected, the complement Vandermonde vanishes. If exactly one is selected, the other appears in the cross factor with a zero difference raised to the positive exponent \((m-3)/2\). The unique surviving summand is
\[
\Delta_k(U)^{m-1}Q(U,t)^{m-3}G(U,t).
\]
There is no multiplicity factor from the unordered-pair sum.

The normal coefficient of the full Vandermonde is
\[
\lim_{\eta\to0}
\frac{\Delta_p(U,t+\eta,t-\eta)}{-2\eta}
=\Delta_k(U)Q(U,t)^2.
\]
Combining these identities proves (11) with scalar exactly one. Thus every element of \(\mathcal W\) has a physical lift. Nothing in this construction requires that lift to satisfy \(C\wedge\alpha_G=0\).

## Full incoming map and source quotient

At degree \(q+1\), the incoming vectors are exactly \(C\wedge v\), \(v\in V\). The accepted contraction identity gives \(fv'-f'v\), so its residual numerator is precisely
\[
G_v=Qv'-mQ_tv.
\]
It is multiaffine in \(U\). The only possible coefficient of \(t^{d+k-1}\) is \((d-mk)c_d=0\); hence its degree is at most \(d+k-2=T\). This verifies that the entire incoming jet space lies in \(\mathcal W\).

The coefficient argument proving injectivity is correct. In the elementary-symmetric basis of the multiaffine symmetric polynomials, the \(e_k\) coefficient of \(G_v\) is \((-1)^kv'\). Once it vanishes, \(v\) is constant, and the \(e_{k-1}\) coefficient becomes \((-1)^{k-1}(-mv)\), forcing \(v=0\).

The same two coefficients show \(G_v\ne1\) for every \(v\). Both \(e_k\) and \(e_{k-1}\) have positive \(U\)-degree since \(k\ge2\), so their coefficients in the constant polynomial \(1\) vanish. Thus the lift \(\alpha_1\) cannot be incoming. This proves it is a nonboundary **source vector**; no cycle or cohomology class is inferred.

Let \(B=C\wedge V\). The preceding facts give \(B\subseteq\mathcal E\), \(\mathcal K\subseteq\mathcal E\), and a surjection
\[
j|_{\mathcal E}:\mathcal E\twoheadrightarrow\mathcal W
\]
with kernel \(\mathcal K\). Taking its quotient by the image of \(B\) proves exactly
\[
\mathcal E/(\mathcal K+B)\cong\mathcal W/j(B).
\]
This is the first-isomorphism theorem on source spaces. It does not use first-jet faithfulness on cycles, require nontriangular \(m\), or replace either source by an outgoing kernel.

## Homogeneous jet and equivariant lift

The homogeneous jet degree is \(2d-2\), not \(2d\). To see this intrinsically, homogenize the last two source slots, divide their alternating polynomial by their invariant bracket, and then restrict those slots diagonally. Their degrees have become \(d-1,d-1\), so diagonal restriction has degree \(2d-2\). There is no character twist for \(SL_2\).

After removing the invariant divisor \(\Delta_k^mQ^{m-1}\), each ordinary slot has homogeneous degree one and the cluster slot has homogeneous degree \(T\). The residual ordinary slots are symmetric. This gives the equivariant identification
\[
\mathcal W\cong\operatorname{Sym}^k\mathbb C^2
\otimes\operatorname{Sym}^T\mathbb C^2.
\]

The claimed equivariant polarization can be made explicit. For a homogeneous cluster polynomial \(P\) of degree \(2A\), set
\[
\widetilde P(a,b)
=\binom{2A}{A}^{-1}[s^At^A]\,P(sa+tb),
\]
where \(a,b\) are homogeneous binary vectors. It is symmetric in \(a,b\), has degree \(A\) in each, is equivariant under linear changes of the binary coordinates, and restricts to \(P(a)\) at \(b=a\). Applying this only to the cluster slot gives the normalized Cartan lift in (5).

In homogeneous (6), every complement coordinate has degree exactly \(w\), and every selected coordinate also has degree exactly \(w\), before multiplication by \(\Delta_p\). All remaining factors are invariant brackets, and the sum over positions commutes with the diagonal group action. After multiplying by \(\Delta_p\), every source slot has degree \(d\). The same diagonal evaluation proves (11), so this is indeed an equivariant physical lift.

## Residual representation and dimension

Here \(T\ge k\), and Clebsch--Gordan gives the multiplicity-one decomposition
\[
\operatorname{Sym}^k\otimes\operatorname{Sym}^T
\cong\bigoplus_{r=0}^{k}
\operatorname{Sym}^{k+T-2r}
=\bigoplus_{r=0}^{k}
\operatorname{Sym}^{(m+2)k-2-2r}.
\]
All indices and endpoint weights in (15) are correct.

The homogeneous coefficient \(C\) is invariant. Thus the incoming map and its jet are equivariant. The already proved injectivity identifies their image with \(V\cong\operatorname{Sym}^{d}\). Solving
\[
(m+2)k-2-2r=d=mk
\]
gives \(r=k-1\), the unique summand of that highest weight. Removing it leaves exactly the components in (16), including the final \(\operatorname{Sym}^{mk-2}\). There are \(k\) remaining irreducible summands.

The dimension check is
\[
\begin{aligned}
\dim\mathcal W-\dim V
&=(k+1)(T+1)-(mk+1)\\
&=(k+1)((m+1)k-1)-(mk+1)\\
&=(m+1)k^2-2.
\end{aligned}
\]
For \(k=2\), the two remaining weights are \(2m+2\) and \(2m-2\), as stated. These are representations of the candidate jet quotient and the corresponding source quotient, not representations of a proven cohomology space.

## Conditional cohomology statement and scope

The implication that every actual cycle jet has the strong divisor in (18) remains an explicit unproved hypothesis. The physical lift theorem proves surjectivity onto \(\mathcal W\) from source vectors only. It does not prove surjectivity from cycles, and the example \(\alpha_1\) is not asserted to be a cycle.

If (18) is later established and \(m\) is nontriangular, the accepted first-jet theorem at \(p=q+1>q\) gives the conditional injection in (19). The complete incoming image used in its target is the one computed in (12)--(13). Neither image equality nor vanishing follows.

The endpoint qualification is correct: for \((q,m,N)=(3,5,11)\),
\[
q+1=4=\frac{N-q}{2}.
\]
Therefore the full parameter range cannot be treated uniformly as strict lower-window exactness.

The accepted result is an explicit surjective physical lift, its exact source-level quotient, and the stated equivariant decomposition. It shows that source integrability and incoming boundaries alone do not remove the residual tensor space. It supplies no new generic RC case and no RC counterexample.
