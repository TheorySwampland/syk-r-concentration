# Independent review of cubic Laughlin next-boundary exactness

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source binding and independence

The complete reviewed source is [Cubic Laughlin next-boundary exactness](even-laughlin-three-coefficient-r2.md), frozen at SHA-256 `73d5829fcc526c13357e696a9e7062439274d8a119d0bc52f83b05c9758382e3`. The reviewer read the entire final file and independently checked theorem (T), all twenty-three numbered equations, and the scope qualifications. The frozen hash was verified. The source was not edited.

The reviewer did not contribute to this rank argument or its cubic closure. A separate read-only audit by `/root/kernel_wall_whole_review/dependency_quantifier_check` independently checked the general rank lemma, incidence argument, exact coefficient ranks, and arbitrary spectator scope, then confirmed those checks against the final frozen file. The entire physical bridge was checked by the reviewer. Contributor checks were not substituted for this review. No matrix experiment, parameter scan, or certificate replay was used.

The two accepted inputs are:

* [Simple-pole source](laughlin-next-boundary-simple-pole-contributor.md), SHA-256 `f2247e4fa3b3c31265369e79a18f8019aadb5ed7095f6bd31ce6def52fb544e1`, with [complete review](laughlin-next-boundary-simple-pole-review.md), SHA-256 `5e27ea0be660ffe0933361769a1b9b15b64bc5232aa96b1afb367d440b700932`.
* [Higher-degree first-jet source](laughlin-higher-degree-first-jet-quotient.md), SHA-256 `f51bbeea89c179ef3f08c6daaa0fb61458117df2da8dec4e8727e769aae5df63`, with [complete review](laughlin-higher-degree-first-jet-review.md), SHA-256 `fec5e48200db476df69da1e9c2e57b012343c1f443f4c53bb8f65ff08249abc7`.

The former gives the stated cross-factor divisibility for actual cycles at odd nontriangular \(m\ge9\). The latter gives first-jet faithfulness for actual cycles in exterior degree \(p>q\), at odd nontriangular \(m\ge5\). Their use at \(q=3\), \(p=4\), and \(m\ge13\) is within both accepted ranges. The unit entry and input guide were read in full.

## Linear syzygy and projection

The preliminary linear-syzygy observation is correct. If the coefficient vectors span \(T\), of dimension \(h\le3\), rewriting in a basis of \(T\) produces \(h\) linearly independent bivectors \(D_j\) from the original three-dimensional space. In the component
\[
\Lambda^2(X/T)\otimes T
\]
of the relation, their projections must vanish separately. Thus every \(D_j\) lies in \(T\wedge X\). A bivector in this subspace has skew rank at most \(2h\le6\), contradicting the minimum-rank hypothesis.

For a quadratic syzygy, contraction by \(\alpha\) and projection modulo \(U_\alpha\) eliminate exactly the terms containing \(\iota_\alpha A_i\). The remaining relation is (7). Deleting \(r\) rows and columns lowers matrix rank by at most \(2r\), so here every nonzero projected combination has rank at least
\[
14-2\dim U_\alpha\ge8>6.
\]
This also proves that projection is injective on the original three-dimensional space. The linear observation applies and gives the pointwise containment (8) for every \(\alpha\).

## Incidence and constant membership

The passage from pointwise contraction containment to membership in \(L\) has no missing genericity assumption.

For a fixed point \([c:d]\in\mathbb P^5\), at least one of \(A_c,A_d\) is nonzero. The map
\[
(\alpha,\beta)\longmapsto\iota_\alpha A_c+\iota_\beta A_d
\]
therefore has rank at least fourteen, since its image contains the image of that nonzero contraction map. Its kernel has dimension at most \(2n-14\). Consequently the full relation incidence has dimension at most
\[
2n-14+5=2n-9<2n.
\]
The equations are closed and the parameter space is projective, so its image in the pair space is closed. It cannot fill that space. This proves the nonempty open set of pairs for which all six contraction vectors are independent.

For such a pair, the three vectors at \(\alpha\), at \(\beta\), and at \(\alpha+\beta\) each are independent. For the third assertion, a relation at \(\alpha+\beta\) would give a relation among the six vectors with equal coefficients in the two groups.

Using containment (8), write the three unique expansion coefficient vectors for \(\iota_\alpha B\), \(\iota_\beta B\), and \(\iota_{\alpha+\beta}B\). Linearity and six-vector independence force these coefficient vectors to coincide. Fixing one suitable \(\beta\) makes the coefficients constant on a nonempty open set of \(\alpha\). Equality of the resulting linear contraction maps on that open set gives equality everywhere. Therefore \(B\in L\), as required.

## Symmetric coefficient and Koszul kernel

Contracting a symmetric quadratic relation gives
\[
2\sum_i A_i\wedge
\left(\sum_j s_{ij}\iota_\alpha A_j\right)=0.
\]
The factor two and the positive sign are correct: the bivectors have even exterior degree. The same linear-syzygy observation makes each parenthesized vector vanish. Varying \(\alpha\) implies \(\sum_js_{ij}A_j=0\), and independence of the \(A_j\) makes every coefficient zero.

Thus \(\operatorname{Sym}^2L\to\Lambda^4W\) is injective. Since the preceding argument put all quadratic coefficients in \(L\), their symmetric part vanishes and their antisymmetric part is exactly the embedded \(\Lambda^2L\). Conversely those antisymmetric coefficients always give zero because even-degree exterior multiplication is commutative. This proves the full equality (4), including the complete Koszul coefficient compatibility.

## Exact coefficient rank

The expansions in (10) and the coefficient of \(A_1\) in (11) are correct. Its sole zero on the indicated anti-diagonal is the central index, and removing that index leaves \(m+1\) nonzero anti-diagonal entries.

For \(A_2\), direct multiplication gives the coefficient
\[
(-1)^j\left[
\frac{m(m-1)}2
\left(\binom mj+\binom m{j-2}\right)
-m^2\binom m{j-1}
\right],
\]
where binomial coefficients outside their usual range are zero. Rewriting with \(\binom{m+2}{j}\) gives exactly (12).

A zero coefficient is equivalent to
\[
(m+2-2j)^2=\frac{3m(m+2)}{2m-1}.
\]
The left side is an integer. If the right side were integral, \(2m-1\) would divide \(3m(m+2)\), hence also four times that numerator. But
\[
4\cdot3m(m+2)\equiv15\pmod{2m-1},
\]
which is impossible when \(2m-1\ge17\). Thus \(A_2\) has no zero anti-diagonal coefficient for odd \(m\ge9\), and its rank is \(m+3\).

The combination argument controls the entire net. With a nonzero \(A_2\) coefficient, reversing all columns places its nonzero anti-diagonal entries on the diagonal and both lower-degree contributions strictly on one side. With no \(A_2\) term and a nonzero \(A_1\) coefficient, use the index set
\[
\{0,\ldots,m+1\}\setminus\{(m+1)/2\}.
\]
This set is invariant under \(j\mapsto m+1-j\). Reversing its columns therefore again places the nonzero \(A_1\) entries on the diagonal, with \(A_0\) strictly on one side. The missing middle index does not spoil triangularity.

These minors give rank at least \(m+1\) for every nonzero combination, and \(A_0\) attains that rank. Hence (14) is exact. For odd \(m\ge13\), it reaches fourteen. Adding arbitrary finite-dimensional spectator directions extends each skew matrix by zero blocks and preserves its rank, so the general lemma applies in the full enlarged space. Substitution of \((B_0,B_1,B_2)=(\chi,-\psi,\delta)\) gives exactly the three signed relations in (3).

## Finite-parameter net

The map
\[
T_sf(x)=x^df(s+x^{-1})
\]
preserves \(\mathbb C[x]_{\le d}\) and is invertible. For example, its images of the monomial basis form a triangular matrix after reversing the basis order, with nonzero diagonal.

The polynomial realization of the contraction is
\[
A(t)(u,v)=(v-u)^m(t-u)^m(t-v)^m.
\]
Substitution of \(u=s+x^{-1}\), \(v=s+y^{-1}\), and \(t=s+a\), followed by multiplication by \(x^dy^d\), cancels all denominator powers because \(d=2m\). It gives
\[
(\Lambda^2T_s)A(s+a)
=-\Delta_2(x,y)^m(1-ax)^m(1-ay)^m.
\]
The negative sign comes from odd \(m\). Differentiation in \(a\) yields exactly (18), including the factor \(2\) in the second derivative. Consequently the three finite-parameter bivectors are independent and have the same minimum net rank at every finite \(s\). This passage does not assume an unspecified transformation rule for jets.

## Actual triple contraction

The first-jet convention agrees with
\[
\delta=\iota_{e_t'}\iota_{e_t}\alpha.
\]
Differentiating these covectors gives \(\delta'=\psi\); the other term vanishes because \(\iota_{e_t'}^2=0\).

Each pair contraction of \(C\) among evaluation orders \(0,1,2\) differentiates a coincident pair to total order at most three. Its factor of order \(m>3\) therefore makes every such pair contraction zero.

The accepted cross-factor bound gives (19). In applying \(\iota_{e_t''}\) to the bivector \(\delta(t)\), the parameter \(t\) in its coefficients is held fixed: the covector differentiates one polynomial argument twice and evaluates that argument at \(t\). The factor \((t-u)^{m-1}\), with \(m-1>2\), kills the result.

The signs in the actual threefold contraction can be checked in sequence. After the first two contractions, the surviving terms are
\[
A\wedge\iota_{e_t'}\alpha
-A'\wedge\iota_{e_t}\alpha
+C\wedge\delta.
\]
The third contraction gives
\[
A\wedge\chi-A'\wedge\psi+A''\wedge\delta
-C\wedge\iota_{e_t''}\delta.
\]
The last term is zero by (19), and the other discarded terms are precisely the already vanishing pair contractions of \(C\). This proves (20) in the actual exterior complex.

## Shared coefficient and derivative

Applying the full Koszul conclusion to the basis \(A,A',A''\) gives
\[
\delta=\lambda A+\mu A',\qquad
\psi=\nu A+\mu A'',\qquad
\chi=\nu A'-\lambda A''.
\]
The signs agree with (3), and the same scalar \(\mu\) occurs in the first two equations. This shared coefficient is essential.

These coefficients are rational functions of \(t\). The relevant bivectors are polynomial and independent, and a nonzero coordinate minor solves their unique coefficients over \(\mathbb C(t)\). Pointwise identities then give the displayed relations over that field.

Differentiating \(\delta\) and using \(\delta'=\psi\) gives
\[
(\lambda'-\nu)A+(\lambda+\mu')A'=0.
\]
Independence implies \(\lambda=-\mu'\). Setting \(v=-\mu\) proves
\[
\delta=Av'-A'v.
\]
Thus the argument obtains the required parameter compatibility, beyond membership in a two-dimensional span at a fixed parameter.

## Polynomial and physical cutoff

If rational \(v\) had a finite pole of order \(h\ge1\) at \(s\), the term \(Av'\) would have a nonzero pole coefficient of order \(h+1\), proportional to \(A(s)\). The term \(A'v\) has order at most \(h\). Since \(A(s)\ne0\), this cannot cancel, contradicting polynomiality of \(\delta\). Hence \(v\) is polynomial.

The bound \(\deg_t\delta\le2d-2\) is correct. In a contracted pair of distinct basis monomials with exponents \(a,b\), the scalar coefficient is proportional to \((b-a)t^{a+b-1}\). The largest possible exponent is \(d+(d-1)-1=2d-2\).

Since \(A(t)=A_0t^d+A_1t^{d-1}+\cdots\), if \(v\) had degree \(e>d\), the leading term of \(Av'-A'v\) would be
\[
(e-d)A_0v_et^{d+e-1},
\]
which is nonzero and exceeds the jet bound. Therefore \(\deg v\le d\), and the recovered scalar is an actual element of the physical space \(V\).

The incoming contraction formula has the same signs:
\[
j_t(C\wedge v)=Av'-A'v.
\]
The pair contraction of \(C\) is zero, so no further term occurs. The physical difference \(\alpha-C\wedge v\) is a cycle because \(C\wedge C=0\), and its first jet is zero. Accepted first-jet faithfulness applies in degree four and forces this difference to vanish. The reverse inclusion \(C\wedge V\subseteq\ker(C\wedge-)\) follows from the same odd-degree identity. This proves theorem (T).

## Scope

The new exactness statement is
\[
\ker\bigl(\Delta_3^m\wedge-:\Lambda^4V\to\Lambda^7V\bigr)
=\Delta_3^m\wedge V
\]
for every odd nontriangular \(m\ge13\), with \(V=\operatorname{Sym}^{2m}\mathbb C^2\).

The independent algebraic proposition includes all odd \(m\ge13\), including triangular values, and arbitrary spectator directions. Nontriangularity enters the exterior theorem through its accepted jet dependencies. The rank formula also holds at \(m=9,11\), but it does not reach the sufficient threshold of this rank lemma, so the proof makes no exactness claim there.

The source proves no higher coefficient-syzygy statement for even order at least four, no exactness in later physical degrees, and no new generic RC range. Its final scope distinguishes the explicit cubic degree-four theorem from those remaining questions.
