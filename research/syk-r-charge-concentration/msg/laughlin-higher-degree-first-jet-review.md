# Independent review of the higher-degree Laughlin first-jet quotient

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source binding and independence

The complete reviewed source is [Higher-degree Laughlin first-jet quotient](laughlin-higher-degree-first-jet-quotient.md), SHA-256 `f51bbeea89c179ef3f08c6daaa0fb61458117df2da8dec4e8727e769aae5df63`. The reviewer first read it after its freeze notice, verified that hash, and checked every section. The source was not edited.

The reviewer did not contribute to this derivation. A separate read-only audit by `/root/kernel_wall_whole_review/dependency_quantifier_check` independently checked all coupled equations (19)--(25), including occupancy signs, node jets, cardinal boundaries, and the triple coefficient. It agreed with the complete review here. Contributor checks were not substituted for this review. No parameter scan, matrix trial, or certificate replay was used.

The [rational resonance theorem](rational-matching-resonance.md), [its complete review](rational-matching-resonance-review.md), the [uniform first-boundary source](laughlin-uniform-first-boundary-exactness.md), and [its complete review](laughlin-uniform-first-boundary-review.md) are previously accepted inputs. Their relevant operator normalizations were checked against the new formulas. The larger rational-field lemma is proved in the new source and is not silently imported from the smaller-domain resonance theorem.

## Rational-field lemma

The extension to arbitrary rational inputs is valid. No permutation symmetry is needed. Over a characteristic-zero constant field, every nonzero rational function has an integral generic valuation \(r\) at \(z_1=z_2\). In the coefficient of order \(r-2\), only leaving both indices unmatched or matching them to each other can contribute. All other pair denominators are units at that generic diagonal, and at most one normal derivative remains. Hence
\[
[\delta^{r-2}]I_{2a}(g)R
=\{g-r(r-1)\}I_{2a-2}(g)h.
\]

For any integer \(r\), \(r(r-1)\) is \(c(c+1)\) for some integer \(c\ge0\). The assumed exclusion therefore makes the scalar nonzero without imposing parity on \(r\). The coefficient \(h\) is an arbitrary rational function of the remaining variables over the constant field \(K(s)\), precisely the domain of the simultaneous induction. The exclusions remain true in that field extension. The identity-operator base \(I_0=1\) finishes the proof.

In particular, treating the triple center and all free variables as constants is legitimate. No restriction on poles involving those variables is required.

## Exact diagonal order and actual occupancy

For an alternating polynomial, the normal expansion at a pair is odd. Its first coefficient vanishes exactly when the order is at least three. Permuting variables propagates that valuation to every pair divisor, and unique factorization gives divisibility by \(\Delta_p^3\). More generally, a nonzero alternating polynomial with exact generic pair valuation \(r\) is divisible by \(\Delta_p^r\), with odd \(r\).

Thus a hypothetical nonzero cycle with zero first jet has an exact odd \(r\ge3\). Dividing its leading coefficient by the nonzero polynomial \(f(U,t)=C(U,t)\) defines the nonzero rational \(G_r\) in (8). The leading coefficient is not lost under this division.

The target specialization has the correct number of variables:
\[
2(q-1)+3+(p-q-1)=p+q.
\]
For the coefficient linear in every ordinary separation, both members of an ordinary pair cannot lie in \(C\), because their contribution has order \(m>1\). They cannot both lie in \(\alpha\), because its order is \(r>1\). Thus every ordinary pair splits.

After these \(q-1\) splits, exactly one \(C\)-slot remains. If it lies in \(Y\), all three triple points lie in \(\alpha\), whose divisibility supplies total triple degree at least \(3r>r\). If it lies in the triple, the other two triple points belong to \(\alpha\). These are all possibilities. In particular a doubled \(C\)-triple cannot occur; no assumption \(r<m\) is needed.

## Triple coefficient and faithfulness

For the base assignment, the \(C\)-block occupies the first point in each ordinary pair and the first triple point. Its indices are \(1,3,\ldots,2q-1\), giving the sign
\[
\sigma_q=(-1)^{q(q-1)/2}.
\]
Changing an ordinary pair choice reverses the shuffle sign and changes the sign of its separation. The linear coefficient therefore receives the same contribution from every choice, producing \(2^{q-1}\).

The three triple choices have signs \(+,-,+\). The leading source differences are respectively \(c-b,c-a,b-a\), giving
\[
P_r(a,b,c)=(c-b)^r-(c-a)^r+(b-a)^r.
\]
Changes in the source midpoint or the chosen \(C\)-argument introduce positive additional triple degree and do not alter this degree-\(r\) coefficient. The source order in (8) is compatible with the inherited shuffle order; moving its two triple slots past free variables would also have even sign.

Before ordinary-pair extraction, the remaining expression is
\[
f(U+\epsilon,t)f(U-\epsilon,t)
G_r(U-\epsilon,t,Y)P_r.
\]
Modulo all \(\epsilon_i^2\), each factor involving \(t-u_i\) has no linear contribution. The pair factors among ordinary centers are
\[
1+\frac{2m\epsilon_i\epsilon_j}{(u_i-u_j)^2}.
\]
Since \(q-1\) is even, the unmatched Taylor derivatives have sign \(+1\). This proves exactly the factor and operator in (11):
\[
2^{q-1}\sigma_q f^2P_r I_{q-1}(2m)G_r.
\]

The polynomial \(P_r\) is nonzero for every odd \(r\ge3\), as its value \(2-2^r\) at \((0,1,2)\) shows. A zero actual shuffle thus forces \(I_{q-1}(2m)G_r=0\). Applying the field lemma over \(\mathbb C(t,Y)\) contradicts \(G_r\ne0\). This proves the first-jet theorem for every stated \(p>q\), including \(m=5\).

The proof uses the literal polynomial shuffle before division by any outgoing Vandermonde. It does not infer an exterior equation from abstract matching data, and does not assume that a paired restriction is injective.

## Cutoff extension and rank scope

No separate-degree bound on \(\alpha\) entered the exact-valuation argument. Therefore the same fixed coefficient \(C\), embedded by its original monomials, satisfies the theorem in every larger polynomial cutoff. The source correctly makes no new \(SL_2\)-invariance claim for that embedding.

With \(N\) ambient monomials, factoring \(\Delta_p^3\) leaves a symmetric rectangle of separate degree at most
\[
W=N-3p+2.
\]
For \(W\ge0\), its monomial-orbit basis has cardinality
\[
\binom{W+p}{p}=\binom{N-2p+2}{p}.
\]
Injectivity on this subspace gives the displayed rank lower bound. For \(W<0\), the clustering subspace is zero. Thus the nontrivial range really ends at \(\lfloor(N+2)/3\rfloor\); beyond it, first-jet injectivity holds already on the entire source for degree reasons. The source does not turn this into an exactness claim near the moving critical degree.

## Contraction and incoming quotient

The contraction convention agrees with the normal jet. For two basis polynomials \(u,v\),
\[
\iota_{e_t'}\iota_{e_t}(u\wedge v)
=u(t)v'(t)-v(t)u'(t),
\]
which is the limit of their alternant at \((t+\eta,t-\eta)\) divided by \(-2\eta\). Moving this pair to the last two slots of a larger alternant has even sign.

The bound \(\deg_tj_t\alpha\le2d-2\) is correct. A pair of distinct monomial degrees \(i,j\le d\) contributes \((j-i)t^{i+j-1}\); the maximum is \(2d-2\).

Twice applying the contraction rule gives
\[
j_t(C\wedge\beta)
=(j_tC)\wedge\beta
+C\wedge j_t\beta
+c_t\wedge\iota_{e_t'}\beta
-c_t'\wedge\iota_{e_t}\beta.
\]
Here \(q\) is odd and \(q-1\) is even, fixing both cross signs. Since \(j_tC=0\), this is precisely (16). The term \(C\wedge j_t\beta\) is retained.

Every incoming vector is a cycle because \(C\wedge C=0\). If a cycle jet equals an incoming jet, subtracting the corresponding incoming vector gives a cycle with zero jet, which vanishes by the proved theorem. This verifies the injection on the actual cohomology quotient in (17). The target is an ambient jet quotient; surjectivity onto it is not asserted.

At \(p=q+1\), an incoming vector has \(\beta=v\), so its jet is \(fv'-f'v\). This proves the stated necessary and sufficient boundary criterion for an **actual cycle**. Uniqueness of \(v\) follows because \(v'/v\) cannot equal \(m\sum_i(t-u_i)^{-1}\) identically in the independently varying \(U\), unless \(v=0\).

## Complete paired equation

For the \(q\) ordinary pairs and one free point used in (20), there are exactly two surviving occupancy types: \(C\) takes one point from every pair and omits \(y\), or \(C\) takes \(y\) and omits one pair completely. Every other type doubles a pair in \(C\), and its order \(m\ge5\) exceeds every requested separation exponent.

Balanced assignments contribute
\[
-2^q\sigma_qC(x)^2 I_qR_y,
\]
since \(q\) is odd. For omitted pair \(r\), the base shuffle sign differs from the balanced one by \(2(q-r+1)\) transpositions, hence is unchanged. The source pair contributes \(-2\eta\); the other choices contribute \(2^{q-1}\). Moving both source pair members past the later source slots has even sign. The resulting contribution has the same common factor, times
\[
\ell_r(y)^{2m}I_{U_r}T_r^{(0)}.
\]
The squared ratio of the two \(C\)-factors is exactly \(\ell_r^{2m}\). This verifies every term and relative sign in (20).

For a transverse omitted pair, the coefficient is \(T_i^{(1)}\). For a transverse split pair in an omitted-\(r\) term, the free-point factor contributes
\[
1-\frac{m\epsilon_i^2}{(y-x_i)^2},
\]
giving \(J_i^{U_r}-m(y-x_i)^{-2}I_{U_r}\). The defining Taylor signs make this formula valid in the even cardinality of \(U_r\) as well. Thus (21) has the complete occupancy and the same stated common factor.

## Node jet and cardinal boundary

Write
\[
\alpha(U,s,z)=(z-s)h(s,z),\qquad h(s,z)=h(z,s),
\]
and put \(f(t)=C(U,t)\). The signs from moving the distinguished node to the final \(x\)-slot cancel between the numerator and denominator. At that node,
\[
F=\frac{h(t,t)}f,\qquad H=\frac{3h_{zz}(t,t)}f.
\]
The symmetric two-variable expansion gives
\[
G=\frac{h_{zz}-h_{sz}}f
=\frac23H-\frac{(fF)''}{2f}.
\]
Together with \(f'/f=b_r\), this proves (22). It also gives
\[
R_{x_r}=0,\qquad
\left.\partial_y^2R_y\right|_{y=x_r}=(\partial_r+b_r)F_r.
\]
The change from \(f(x_r)\) to \(f(y)\) supplies exactly \(\ell_r^{-m}\) in the two \(T_r\) formulas.

For \(C\wedge v\), the term omitting \(y\) has sign \(+1\). Each term omitting \(x_r\) has the combined wedge and \(C\)-reordering sign \(-1\), yielding (23). At a node, all other cardinal terms vanish through derivative order three because their zero has order \(m\ge5\). Therefore
\[
F_r=(\partial_r-b_r)v(x_r).
\]
Writing \(F=v'-bv\), direct differentiation gives
\[
H=(\partial_t^2+b\partial_t+b^2+2b')F.
\]
Substitution into the preceding formula for \(G\) yields
\[
6G=(\partial_t^2-2b\partial_t+b^2+5b')F,
\]
exactly (24). Thus the paired equations keep the literal nonzero incoming vectors.

## Unrestricted triple row

The normalization of (25) also checks independently. For source jets \(A=fF\), \(B=fG\), the degree-three part of the three-point alternation has coefficient
\[
\frac18\bigl(fA''-4f'A'+4f''A-6fB\bigr)
\]
on the ascending \(\Delta_3(a,b,c)\). This follows by expanding the symmetric function \(h(s,z)\) above to second order. In particular \(P_3=-3\Delta_3\), which fixes the sign of the \(B\)-term.

Before ordinary-pair extraction, write
\[
b_\pm=\partial_t\log f(U\pm\epsilon,t)
=b\pm\sum_i a_i\epsilon_i.
\]
After division by \(f_+f_-\), the coefficient of \(F'\) is \(-2b-6\sum_i a_i\epsilon_i\). The coefficient of \(F\) is
\[
b^2+5b'
+\sum_i(6ba_i+3a_i')\epsilon_i
+18\sum_{i<j}a_ia_j\epsilon_i\epsilon_j.
\]
An inserted single \(\epsilon_i\) changes the unmatched Taylor sign, while two inserted separations do not. Pair extraction therefore gives exactly
\[
(6a_i\partial_t-6ba_i-3a_i')I_{U\setminus i}F
\]
and the displayed \(18a_ia_j\) terms, together with the first line of (25). Its complete prefactor is \(2^{q-1}\sigma_qf^2/8\).

The relation to \(L(y)\) is exact. Set the triple displacements to \((\epsilon,-\epsilon,y-t)\). Then
\[
\Delta_3(\epsilon,-\epsilon,y-t)
=-2\epsilon(y-t)^2+2\epsilon^3.
\]
Comparing its \(\epsilon(y-t)^2\) coefficient with the common paired factor in (20) proves that the expression in (25) equals \(4L''(t)\). Hence it adds no independent equation to the full identity \(L(y)=0\).

When \(F=0\), the normalizations give \(G=4G_3\), because \(-2\eta^3fG=(-2\eta)^3fG_3\). The remaining row therefore agrees with the order-three case of (11). This also supplies an internal sign and factor check.

## Remaining image problem

The last compatibility statement has the correct sign:
\[
\partial_{u_i}F=-\frac{m}{(t-u_i)^2}v(t)
\]
for an incoming first jet. The source has not proved that arbitrary actual cycle jets obey this common-\(v\) condition, or its higher-degree incoming analogue. The faithful jet theorem and exact quotient injection establish neither image equality.

The accepted conclusions are first-jet faithfulness in every stated later degree and cutoff, the quantitative restricted-source rank bound, and the complete incoming and coupled jet formulas. They neither prove later-degree exactness nor add a full generic RC parameter range, and they do not conflict with the already known failure of the invariant cubic family at \((3,9,19)\).
