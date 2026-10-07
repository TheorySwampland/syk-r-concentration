# Independent review of the Laughlin next-boundary simple pole

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for both complete sources and their stated scope.** No mathematical correction is required.

## Source binding and independence

This review covers the following two complete frozen sources as one argument:

* [Laughlin next-boundary triple germ](laughlin-next-boundary-triple-germ-contributor.md), SHA-256 `7f93170c2b69ff75875993e27177013ee3875a55860a0f141dd4a852b0a5bb9c`.
* [Laughlin next-boundary simple pole](laughlin-next-boundary-simple-pole-contributor.md), SHA-256 `f2247e4fa3b3c31265369e79a18f8019aadb5ed7095f6bd31ce6def52fb544e1`.

The reviewer read both entire files, verified both hashes, and checked all twenty-two base equations and all twenty-six successor equations. Neither source was edited. The reviewer did not contribute to either derivation. A read-only focused audit by `/root/kernel_wall_whole_review/dependency_quantifier_check` separately rederived the full mixed coefficient, its occupancy signs, the orders of the other omitted-pair terms, and the final factor, and agreed. Contributor reads were not substituted for independent review. No parameter scan, matrix experiment, or certificate replay was used.

The unit entry and input guide were read in full. The accepted [higher-degree first-jet source](laughlin-higher-degree-first-jet-quotient.md), SHA-256 `f51bbeea89c179ef3f08c6daaa0fb61458117df2da8dec4e8727e769aae5df63`, and [its complete review](laughlin-higher-degree-first-jet-review.md), SHA-256 `fec5e48200db476df69da1e9c2e57b012343c1f443f4c53bb8f65ff08249abc7`, supply the even rational-field lemma and the complete leading paired shuffle. Those exact statements and conventions were checked against the frozen dependency.

## Parameter and operator

The stated range is odd \(q\ge3\), odd nontriangular \(m\ge9\), and \(C=\Delta_q^m\). Nontriangularity is exactly
\[
2m\ne c(c+1)\qquad(c\in\mathbb Z_{\ge0}),
\]
which is the hypothesis needed for the even matching operator. The field lemma permits arbitrary rational inputs and arbitrary characteristic-zero constant fields. In its pair-valuation proof, the coefficient \(2m-r(r-1)\) cannot vanish for any integer \(r\). No symmetry or restricted pole locus is needed.

The commutator in base (8) and successor (8) has the stated positive sign:
\[
\partial_w\!\left(\frac{m}{z-w}\right)
=\frac{m}{(z-w)^2}.
\]
Every mixed derivative in distinct \(W\)-variables of \(\partial_z\log K\) is zero, so no extra product-rule terms occur. Differentiating the coefficients of \(A=K^2I_WM_{K^{-1}}\), and combining this commutator with the matching decomposition, gives exactly
\[
K^2I_{\{z\}\cup W}(H/K)=(A\partial_z-A_z)H.
\]
Here \(A_z\) differentiates operator coefficients only.

The sign and symmetry of the second gauge are also correct:
\[
Q(z,y)=\Delta_W^m\prod_{w\in W}(w-z)^m(y-w)^m,
\qquad Q(y,z)=Q(z,y),
\qquad Q(s,s)=-D.
\]
The final minus sign uses that both \(m\) and \(|W|=q-2\) are odd. It gives
\[
\widetilde A_0=-D^2I_WM_{D^{-1}},
\qquad
\widetilde A_y=\widetilde A_z\quad(z=y=s).
\]

## Complete shuffle and collision order

Base (6) and successor (7) agree exactly with the accepted leading equation after multiplication by \(C(x)^2\). The balanced assignments and every assignment taking \(y\) into \(C\) while omitting one pair have the same common shuffle factor
\[
-2^q(-1)^{q(q-1)/2}.
\]
Every other assignment doubles a pair in \(C\), and its order \(m\) prevents a contribution to the leading pair coefficient. Thus no omitted occupancy is being replaced by a scalar equation on a quotient.

For \(x_1=s+\delta/2\), \(x_2=s-\delta/2\), the two terms omitting \(x_1\) or \(x_2\) are precisely \(P_{12}\). In every other term, the relevant \(C\)-factor has order \(m\), and the source factor remains alternating in \(x_1,x_2\), hence has order at least one. At a generic collision, a matching operator lowers the normal valuation by at most two: the two unmatched normal derivatives or the matching edge \(\{1,2\}\) attain that bound, while all other possibilities lower it less. Multiplication by \(C^2\) therefore gives order at least \(m-1\).

Consequently \(E_j=0\) is justified for \(j<m-1\), including the base fourth row in the claimed range. It is not justified for \(j=m-1\) without the other occupancies.

## Base triple germ

The quotient
\[
B(z,a,b;W)=\frac{\alpha(z,W,a,b)}{(a-z)(b-z)(b-a)}
\]
is a polynomial symmetric in its three displayed arguments. Its first-jet restriction is exactly
\[
H(z,t)=(t-z)^2B(z,t,t;W).
\]
The base Taylor calculation yields
\[
6E_4
=A(\beta_{30}-6\beta_{21}+6\beta_{111})
+3A_z(\beta_{20}-2\beta_{11})
+3A_{zz}\beta_1-A_{zzz}\beta_0.
\]
In particular, the coefficient of \(A_{zzz}\beta_0\) is negative. Expanding the two swapped evaluations, or using the displayed \(\partial_t-\partial_z\) expression, gives this same identity. The second row vanishes by \(2h_z-h_t=0\); no general parity of higher triple terms is assumed.

At \(e=y-s\), the first two relevant coefficients of \(A=e^m\widetilde A\) give
\[
\widetilde A_0\beta_0=0,
\qquad
(m-5)\widetilde A_z\beta_0+3\widetilde A_0\beta_1=0.
\]
Differentiation of the first identity along the center uses both
\(\partial_s\widetilde A_0=2\widetilde A_z\) and
\(\partial_s\beta_0=3\beta_1\). It therefore gives the factor \(m-7\), rather than \(m-5\), after subtraction.

For completeness, the closure used here and in the successor is valid for every rational \(a(s,W)\). Put \(R=a/D\) and \(b=m\sum_w(s-w)^{-1}\). Direct coefficient differentiation gives
\[
\widetilde A_0a=-D^2I_WR,
\qquad
\widetilde A_za=2b\widetilde A_0a+D^2I_W(bR).
\]
If both expressions vanish, the single-variable commutator yields
\[
I_WR=0,\qquad
\sum_w\frac{m}{(s-w)^2}I_{W\setminus w}R=0.
\]
Differentiating the first identity in \(s\) and adding twice the second produces \(I_{\{s\}\cup W}(2m)R=0\). This operator has the even number \(q-1\) of variables. The field lemma forces \(a=0\).

Applying this to \(\beta_0\) proves its vanishing. Center differentiation then kills all first derivatives of the symmetric quotient \(B\). Hence the actual alternating source has total triple order at least five, and its first jet has a factor \((t-z)^4\). Generic identities extend polynomially, and distinct linear factors multiply by unique factorization. This proves all stated conclusions of the base source.

## Adjacent recurrence

The centroid coordinates satisfy
\[
\tau=t-z,\qquad \xi=(z+2t)/3,\qquad
\partial_z\tau=-1,\qquad \partial_z\xi=1/3.
\]
The two evaluations in \(P_{12}\) have
\((\tau,\xi,z)=(\pm\delta,s\pm\delta/6,s\mp\delta/2)\).
Expanding one source term \(\tau^n f(\xi)\) in these two evaluations independently verifies successor (12)--(13).

More explicitly, for even \(n\), its degree-\(n\) contribution is
\[
(n-2)(A_zf-Af'/3),
\]
and its degree-\((n+2)\) contribution is
\[
\frac{n-6}{24}
\left(A_{zzz}f-A_{zz}f'+\frac13A_zf''-\frac1{27}Af'''\right).
\]
For odd \(n\), its degree-\((n-1)\) contribution is \(-2nAf\), and its degree-\((n+1)\) contribution is
\[
\frac{4-n}{4}
\left(A_{zz}f-\frac23A_zf'+\frac19Af''\right).
\]
Applying these identities to the four source coefficients in (11) gives every term of (12)--(13), including \(h_2,g_2\). Higher source orders cannot contribute to the two rows under consideration.

For \(k+2<m-1\), extraction of \(e^{m-1}\) and \(e^m\) from \(E_k=0\) gives exactly
\[
\widetilde A_0h=0,\qquad
\widetilde A_0h'=-2Z,\qquad
G=-\frac{(k-2)(3m-5)}{6(k+1)}Z.
\]
In the next row, only \(A_{zzz}h\), \(A_{zz}h'\), and \(A_{zz}g\) can reach \(e^{m-2}\). Their sum is
\[
\frac{m(m-1)}{24}
\bigl((k-6)(7-m)Z+6(3-k)G\bigr).
\]
Thus the elimination coefficient is precisely
\[
\frac{2\bigl((m+1)(k-4)(k-1)+8(m-5)\bigr)}{k+1},
\]
which is positive for the specified integer range. The closure gives \(h=0\). The remaining identity \(A(s,y)g=0\), after division by \(e^m\), has constant and linear coefficients \(\widetilde A_0g=0\) and \(\widetilde A_zg=0\), so it also gives \(g=0\).

The induction therefore removes two consecutive orders, including a possible odd order, at each step. The index range \(k=4,6,\ldots,m-5\) is correct and leaves \(H=O(\tau^{m-3})\). For the smallest allowed exponent \(m=9\), this interior range consists of \(k=4\), and the endpoint is \(k=6\).

## Full mixed endpoint

At the first mixed row, the signs in the full forcing can be checked before applying any operator:
\[
C(x)=-\delta^mD+O(\delta^{m+2}),\qquad
\alpha(x_1,x_2,W,y)=-\delta J+O(\delta^3).
\]
Their quotient begins with \(+\delta^{1-m}J/D\). The pair indicial scalar is
\[
2m-(1-m)(-m)=m(3-m)=\kappa.
\]
For every omitted \(r\in W\), moving the colliding pair to the last source slots is an even permutation. The degree-minus-two jet contractions commute, giving the same calculation with \(-\delta B_r\) and \(-\delta^mD_r\). This proves the complete mixed equation (10), including its relative signs.

At \(k=m-3\), the lower equation \(E_k=0\) still gives the identities above. The balanced forcing must now be retained. Since \(|W|\) is odd,
\[
J(s;W,y)=-H(y,s).
\]
Since \(k\) is even, at \(y=s+e\) this becomes
\[
J=-e^k\bigl(h+e(h'/3-g)+O(e^2)\bigr).
\]
Together with the negative sign in \(\widetilde A_0\), its contribution to the balanced bracket at degree \(e^{m-2}=e^{k+1}\) is exactly
\[
\widetilde A_0(h'/3-g)=-2Z/3-G.
\]

For each other omitted-pair bracket, write \(D_r=e^{2m}D_r^\circ\), where \(D_r^\circ\) is regular and nonzero at generic \(e=0\). The input \(B_r\) does not depend on \(y\), and the derivatives in \(I_{W\setminus r}\) act on neither \(s\) nor \(y\). Therefore the bracket retains a factor \(e^{2m}\). It cannot affect the extracted coefficient, even though it is present in the full mixed equation.

The complete degree-\(e^{m-2}\) equation is consequently
\[
0=\frac{m(m-1)}{24}
\bigl((k-6)(7-m)Z+6(3-k)G\bigr)
+m(3-m)(-2Z/3-G).
\]
Substitution of \(k=m-3\) and the lower-row value of \(G\) gives exactly
\[
0=\frac{m(m-3)(m-5)(m-7)}{12}Z.
\]
This factor is nonzero for \(m\ge9\). The same closure kills \(h\), and the still unmixed equation \(E_k=0\) then kills \(g\). Hence \(H=O(\tau^{m-1})\). The endpoint does not impose \(E_{m-1}=0\) separately.

## Conclusion and scope

Applying the endpoint result to every uncontracted coordinate and using unique factorization proves the exact claimed divisor
\[
\prod_{u\in U}(t-u)^{m-1}\mid j_t\alpha(U)
\]
for every actual degree-\((q+1)\) cycle in the stated range. Since \(C(U,t)\) has exponent \(m\) on each of these divisors, the normalized first jet has at most simple poles there.

The argument uses no separate-degree cutoff, so the stated extension to alternating polynomials in larger polynomial spaces is valid for the same fixed coefficient \(C\). It asserts no invariance of that coefficient in an enlarged representation.

The incoming formula \(j_t(C\wedge v)=fv'-f'v\) is consistent with all signs and with the surviving simple poles. Incoming jets are not set to zero. The proof leaves divisibility by \(\Delta_{q-1}(U)^m\) unproved and does not identify the cycle-jet image with the incoming image. The [physical-lift obstruction](laughlin-next-boundary-image.md), frozen at SHA-256 `4c37796c59c11ed50eccaf27f1b8433667f1dad6f1866fd9637e03de4b3aba45`, remains a source-level obstruction to inferring that equality from polynomial jet integrability alone.

The base total-order-five statement is valid. The successor proves a first-jet statement and correctly avoids a general higher total triple-order assertion: factors of \(\Delta_3^2\) in the symmetric triple quotient are invisible on its restriction to two equal arguments.

The qualifications at \(m=7\) and \(m=5\) are accurate. The base closure degenerates at \(m=7\), and its initial fourth row is already mixed at \(m=5\). Neither exponent is included. Neither source proves next-boundary exactness, supplies a new generic RC parameter, or disproves RC.
