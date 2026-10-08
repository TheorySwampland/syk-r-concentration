# Independent review of cubic Laughlin first-boundary exactness

Date: 2026-10-08. Reviewer: Lacia, `/root/kernel_leaf_commutativity`. Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source and independence

The complete reviewed source is [Cubic Laughlin exactness at the first incoming degree](laughlin-cubic-first-boundary-exactness.md), SHA-256 `5cebabdb4b0d465523aebec70875e3619cdcf00c106e547d4cdace9756ebcf36`. The reviewer read the entire frozen file and verified this hash. The source was not modified.

The reviewer did not contribute to this proof. Every section was checked independently, including the actual shuffle normalization, the operator identity, the full rational-ring argument, and the physical quotient by incoming boundaries. A separate focused audit by `/root/kernel_leaf_commutativity/higher_dimension_check`, also uninvolved in the derivation, independently expanded the transverse jet and the Laurent coefficients in source equations (13)--(19). That audit agreed with the complete check. No matrix experiment, parameter trial, certificate replay, or external theorem about rational kernels was used.

The [accepted first-map source](generalized-laughlin-rational-pole-induction.md), its [complete independent review](generalized-laughlin-rational-pole-review.md), and the [invariant-cubic obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/sl2-invariant-cubic-structural-obstruction.md) were read to check the final scope comparison. Their accepted results are imported only where identified below; their earlier computational evidence was not rerun.

## Actual exterior extraction

For odd \(m\), the polynomial \(\Delta_3^m\) is alternating and has degree \(2m\) in each variable. It therefore represents a nonzero actual vector \(C_m\in\Lambda^3\operatorname{Sym}^{2m}\mathbb C^2\). Every source alternant can be written uniquely as \(\alpha=\Delta_3^mR\), where \(R\) is symmetric and belongs to \(\mathbb C[x_1,x_2,x_3,\Delta_3^{-1}]\). The stated bound at infinity follows from the separate degree bound on \(\alpha\), but is not needed by the stronger rational lemma.

Consider the six ordered arguments

\[
(x_1+\epsilon_1,x_1-\epsilon_1,x_2+\epsilon_2,x_2-\epsilon_2,x_3+\epsilon_3,x_3-\epsilon_3).
\]

An unbalanced choice of three arguments for the \(C_m\)-block contains both members of some pair. Its actual polynomial contribution has a factor \(\epsilon_j^m\). The other block is the polynomial \(\alpha\), so no rational denominator can cancel that factor. Such a term contributes neither to \(\epsilon_1\epsilon_2\epsilon_3\) nor to \(\epsilon_1^3\epsilon_2\epsilon_3\) when \(m\ge5\). This checks the suppression on the original exterior expression, before using the rational normalization.

The all-plus balanced assignment has positions \((1,3,5)\), followed by \((2,4,6)\), and has shuffle sign \(-1\). Swapping the choice in one pair changes this sign and sends its \(\epsilon_i\) to \(-\epsilon_i\). Since every selected exponent is odd, each of the eight balanced assignments contributes the same coefficient with the same overall minus sign. The total is therefore exactly \(-8\) times the coefficient of

\[
\Delta(x+\epsilon)^m\Delta(x-\epsilon)^mR(x-\epsilon).
\]

The normalized pair factor is

\[
\prod_{i<j}\left(1-\frac{(\epsilon_i-\epsilon_j)^2}{d_{ij}^2}\right)^m.
\]

Its mixed quadratic coefficient for a pair is \(2m/d_{ij}^2=w_{ij}\). Multiplication by the Taylor series of \(R(x-\epsilon)\) gives the full first coefficient \(-IR\), with no additional factorial. The actual two shuffle coefficients are consequently \(8\Delta^{2m}IR\) and \(8\Delta^{2m}J_1R\), as printed. Vanishing of the actual exterior product implies both equations; no converse from a paired restriction is assumed.

## Transverse operator identity

For an independent expansion, put \(A=w_{12}\), \(B=w_{13}\), \(H=w_{23}\), \(S=A+B\), and

\[
L_A=\frac{A^2}{2}-\frac{A}{d_{12}^2},\qquad
L_B=\frac{B^2}{2}-\frac{B}{d_{13}^2}.
\]

Writing \((a,b,c)=(\epsilon_1,\epsilon_2,\epsilon_3)\), the product of the three pair factors, modulo \((a^4,b^2,c^2)\), is

\[
\begin{aligned}
1-\frac S2a^2+Aab+Bac+Hbc
&-\left(L_A+\frac{AB}{2}\right)a^3b
-\left(L_B+\frac{AB}{2}\right)a^3c\\
&+\left(AB-\frac{HS}{2}\right)a^2bc.
\end{aligned}
\]

Taking its \(a^3bc\) coefficient after multiplication by \(\exp(-aD_1-bD_2-cD_3)R\), with the minus sign defining \(J_1\), gives the following operator with every coefficient placed on the left:

\[
\begin{aligned}
6J_1={}&D_1^3D_2D_3-3S D_1D_2D_3
+3A D_1^2D_3+3B D_1^2D_2+H D_1^3\\
&-(6L_A+3AB)D_3-(6L_B+3AB)D_2
+(6AB-3HS)D_1.
\end{aligned}
\]

Expanding the composition \((D_1^2-3S)\circ I+2K_1\) gives precisely this expression. In particular, the apparent mixed second-order coefficients cancel by

\[
2D_1A+4A/d_{12}=0,\qquad 2D_1B+4B/d_{13}=0,
\]

and the \(D_3\) coefficient is

\[
D_1^2A-3SA
=6A/d_{12}^2-3A^2-3AB=-6L_A-3AB.
\]

The \(D_2\) coefficient is identical with the indices exchanged. Thus the proof differentiates the coefficients of \(I\) correctly and establishes source equation (8) exactly. In the actual application \(g=2m\); the later rational lemma uses the resulting explicit \(I,K_1\) for arbitrary nonzero complex \(g\), without needing a polynomial jet realization for that parameter.

## Homogeneous translation-invariant kernel

Both operators commute with \(E=\sum_iD_i\), and their degree shifts are \(-3\) and \(-5\). Every localized rational function has a finite homogeneous decomposition, so their common kernel is graded. Also \(E\Delta=0\), and therefore \(E\) acts locally nilpotently on the localization: on a presentation \(P/\Delta^k\), it differentiates only the polynomial numerator.

Take a nonzero homogeneous common-kernel vector killed by \(E\). In coordinates \(u=x_1-x_2\), \(v=(x_1+x_2)/2-x_3\), it is a rational function of \(u,v\). Symmetry makes its Laurent expansion even in \(u\). If it has a pole, symmetry permits using this diagonal, and the leading exponent is a negative even integer \(r\).

The operators in these coordinates are

\[
D_1=\partial_u+\tfrac12\partial_v,\qquad
D_2=-\partial_u+\tfrac12\partial_v,\qquad D_3=-\partial_v.
\]

For a leading term \(u^ra(v)\), the two \(w_{12}\)-terms of \(K_1\) give exactly

\[
[u^{r-4}]K_1R=-g r(r+1)a'(v).
\]

Every other term starts later. Since \(g\ne0\) and \(r\) is negative even, \(a\) is a nonzero constant. Homogeneity fixes the total degree to \(r\), so the next term has the form \(bu^{r+2}v^{-2}\). This does not assume that the remaining series terminates.

Direct substitution gives

\[
K_1(au^r)
=\frac{gar[3g-(r-1)(r-2)]u^{r-3}}{(v+u/2)^2}
-\frac{2gar(r-1)u^{r-2}}{(v+u/2)^3}.
\]

Its first coefficient forces \(3g=(r-1)(r-2)\). Under this relation the next two coefficients of the \(a\)-term are \(-2gar(r-1)v^{-3}\) and \(3gar(r-1)v^{-4}\), at orders \(r-2\) and \(r-1\). Independent differentiation of the \(b\)-term gives

\[
2g(r+2)(r+3)b v^{-3},\qquad
-g(4r^2+12r+14)b v^{-4}
\]

at those same orders. The resulting two equations are exactly

\[
(r+2)(r+3)b=r(r-1)a,\qquad
(4r^2+12r+14)b=3r(r-1)a.
\]

Their difference gives \((r-4)(r+1)b=0\), hence \(b=0\), contradicting the first equation. No division by \(r+2\) occurs. At \(r=-2\), that equation already has zero left side and nonzero right side, so the argument includes that case.

There is no omitted contribution from the remainder. Over the Laurent coefficient field \(\mathbb C(v)\), the denominators \(v+u/2\) are units. The two singular \(w_{12}\)-terms lower \(u\)-valuation by at most four; every other term lowers it by at most three. Thus \(O(u^{r+4})\) contributes only from \(u^r\), beyond all coefficients used above.

With all diagonal poles removed, unique factorization in the localization makes \(R\) a polynomial. If its diagonal valuation is zero, the \(u^{-2}\) coefficient of \(IR\) is \(-g h'(v)\), where \(R=h(v)+O(u^2)\). Hence \(h\) is a nonzero constant, and homogeneity makes the polynomial constant. If the valuation is positive even \(r\), the same leading \(K_1\) equation makes the leading coefficient constant and the total degree equal to \(r\). Symmetry then makes every diagonal factor divide \(R\) to order \(r\), so \(\Delta^r\mid R\), requiring degree at least \(3r\). This contradiction completes the classification of the homogeneous vectors killed by \(E\).

## Descent to the full rational kernel

The preceding classification suffices for the full ring. A hypothetical nonconstant common-kernel element has a nonconstant homogeneous component \(f\). The last nonzero member of its locally nilpotent \(E\)-sequence is a nonzero constant. That sequence has positive length, since an \(E\)-killed homogeneous vector was just proved constant. Its penultimate member \(G\) is therefore homogeneous of degree one and satisfies \(EG=c\ne0\).

For a pole of \(G\) at the same diagonal, use \(y=(x_1+x_2)/2\), \(z=x_3\), and write its leading term as \(u^rh(y,z)\), with negative even \(r\). Here \(D_3=\partial_z\). The leading \(K_1\) coefficient is

\[
g r(r+1)\partial_z h.
\]

It forces \(\partial_z h=0\). Since \(E=\partial_y+\partial_z\), the leading pole coefficient in \(EG=c\) also gives \(\partial_yh+\partial_zh=0\). Thus \(h\) is a nonzero constant. Homogeneity would give \(\deg G=r<0\), contradicting degree one. Symmetry excludes poles at the other diagonals as well.

Consequently \(G\) is a symmetric homogeneous linear polynomial \(a(x_1+x_2+x_3)\). Its image is

\[
K_1G=3a w_{12}w_{13},
\]

which is zero only for \(a=0\) because \(g\ne0\). This contradicts \(EG\ne0\). The full rational common kernel is therefore exactly the constants for every nonzero complex \(g\). The proof uses neither a rectangle restriction nor finite-dimensionality of that kernel.

## Physical conclusion and scope

Applying the rational lemma to the actual source normalization gives \(\alpha=cC_m\) for every vector in the degree-three exterior kernel. Conversely \(C_m\wedge C_m=0\), since its exterior degree is odd. This proves equality with the incoming image \(C_m\Lambda^0V_m\), so \(H^3_{C_m}=0\). The incoming line is retained and identified explicitly; raw injectivity in degree three is not claimed.

The accepted first-map theorem applies here with its source parameter \(p=2\), giving injectivity in degrees \(0,1,2\) for the same \(V_m=\operatorname{Sym}^{2m}\mathbb C^2\) and every odd \(m\ge3\). Its use to combine these vanishings with the new degree-three exactness is valid. At \(m=5\), the dimension is eleven, and exterior duality adds degrees \(8,9,10,11\); the remaining support is exactly within the closed window \([4,7]\).

The separate \(m=9\) warning also has the correct applicability. Homogenizing \(\Delta_3^9\) gives the product of the pair brackets to the ninth power, so this cubic is \(SL_2\)-invariant on \(\operatorname{Sym}^{18}\mathbb C^2\). The accepted invariant dimensions \(5\to10\to3\) force at least two degree-twelve classes and, by duality, degree-seven classes, outside \([8,11]\). Those existing counts were imported, not recalculated. The new first-boundary theorem does not control those degrees and does not conflict with that obstruction.

Finally, \(m\ge5\) is the correct range for the proof: at \(m=3\), an unbalanced assignment may contribute to the transverse exponent three, so the implication \(K_1R=0\) has not been obtained. No all-degree concentration claim for this family, higher-order analogue, or new generic RC coverage follows from the reviewed source.

Only this review file was written. The frozen source, aggregate record, and archived evidence were left unchanged; no commit was made.
