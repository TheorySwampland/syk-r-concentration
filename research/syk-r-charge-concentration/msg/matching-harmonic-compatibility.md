# Harmonic compatibility at the matching width boundary

Date: 2026-10-08.

Status: complete analytic contributor result, submitted for root review. Independent contributor checks passed for the projection identity, the positive correction, and the actual cycle family where that correction vanishes. This note supplies a necessary condition for harmonic vectors at exact width \(s+q\), together with precise limitations of two proposed corrections. It proves no new RC case or all-degree width exclusion. No rank trial or plethysm scan is used.

The unit entry and the accepted [coefficient-vanishing source](matching-laplacian-coefficient-vanishing.md) and [channel-compatibility source](matching-channel-compatibility.md) were read. A bounded search of current and archived work for matching Laplacians, coexact projections, scalar corrections, and leakage found no preceding version of the argument below. Other Schur-complement and harmonic-support results concern different operators. This is a local duplication check, not a literature novelty claim.

## Statement

Fix odd \(q\ge5\), \(s\ge2q+1\), and \(d\ge2\). Put

\[
n=qd+s,\qquad m=s+q,\qquad
c=\binom sq,\qquad C=\binom mq,
\]

\[
a=\frac{\binom{s-2}{q-2}+1}{(q-2)(s-1)},
\qquad b=qa-1,\qquad
r=c-aqs-b,
\]

\[
L=C+d-1,\qquad
\kappa=(d-1)\left(b+\frac rC\right)>0.
\tag{1}
\]

Work in the sum \(E_m\) of the \(\mathfrak S_n\)-isotypic components of the oriented \(d\)-block chain space \(C_{d-1}\) whose partitions have first row exactly \(m\). Write \(J=J_{\rm glob}\) for the accepted global one-vertex-exchange operator. Then every cycle \(v\in E_m\) satisfies

\[
\boxed{
\langle v,\Delta v\rangle
\ge(c-bd)\|v\|^2-a\langle v,Jv\rangle
+\frac{a^2}{L\kappa}\|\partial Jv\|^2.
}
\tag{2}
\]

In particular, a unit harmonic vector \(h\in E_m\) must satisfy

\[
\boxed{
a\langle h,Jh\rangle+bd-c
\ge\frac{a^2}{L\kappa}\|\partial Jh\|^2.
}
\tag{3}
\]

The last term retains the failure of \(J\) to preserve cycles. It is a uniform necessary harmonic condition, but a quantitative lower bound for it on possible harmonic vectors is not proved. Actual nonzero cycle spaces at exact width \(m\) have \(\partial Jv=0\) in every coefficient degree \(d\ge2\), as constructed below. Thus no strictly positive lower bound for this term can hold on all cycles in the target width.

## Exact lower projection

Use \(\partial\) with the chain degree understood, and set

\[
A=\partial^*\partial,\qquad
B=\partial\partial^*,\qquad
\Delta=A+B.
\]

All three operators preserve each \(\mathfrak S_n\)-isotypic component. The lower chain space \(C_{d-2}\) has \(d-1\) occupied blocks and \(m\) free vertices. On its exact-width-\(m\) sector, every local vector is pure channel \(q\): its local two-row shape is \((m+q-j,j)\), whose first row must be at most \(m\), forcing \(j=q\). This uses ordinary restriction of a Specht module and the accepted local channel decomposition.

Consequently every lower vector in that sector is a cycle. Its global disjointness operator is \(-(d-1)I\), so its Laplacian is

\[
\Delta_{d-2}=(C+d-1)I=LI.
\tag{4}
\]

Since \(\partial\Delta=\Delta_{d-2}\partial\), equation (4) gives \(A^2=LA\) on \(E_m\). Therefore

\[
P=\frac AL
\tag{5}
\]

is the orthogonal projection onto \(\operatorname{im}\partial^*\) in \(E_m\), with

\[
\Delta P=LP,\qquad BP=0.
\tag{6}
\]

This does not assert that \(P\) commutes with \(J\). The interaction between these operators is precisely what produces (2).

## Positive correction

On a local \(q\)-subset fiber of size \(m\), let \(P_0\) be the orthogonal constant-channel projection. The accepted affine inequality on mean-zero vectors extends to the whole fiber as

\[
aJ_{\rm loc}+bI-K_{\rm loc}+rP_0\succeq0.
\tag{7}
\]

Indeed, the constant-channel eigenvalues of \(J_{\rm loc},K_{\rm loc}\) are \(qs,c\); the definition of \(r\) makes (7) zero on that channel. All other channel inequalities are the previously proved ones.

For the local inclusion maps \(i_\tau\), the full-chain identities are

\[
\sum_\tau i_\tau i_\tau^*=dI,
\qquad
\sum_\tau i_\tau P_0i_\tau^*=\frac AC,
\qquad
\Delta=A+cI-K_{\rm glob}.
\]

Summing (7) therefore gives the positive operator

\[
F=\Delta+aJ-(c-bd)I-\left(1-\frac rC\right)A
\succeq0.
\tag{8}
\]

On \(E_m\), equations (1), (5), and (6) yield

\[
PFP
=\kappa P-aP(qsI-J)P
\preceq\kappa P.
\tag{9}
\]

The last step uses the accepted whole-chain bound \(J\preceq qsI\) at width at most \(s+q\). The constant \(\kappa\) is positive: counting a fixed \(q\)-set and all its single-vertex exchanges gives \(C\ge1+qs\), while \(a\ge1\) implies \(b\ge a\). Hence

\[
C\left(b+\frac rC\right)
=b(C-1)+c-aqs
\ge(b-a)qs+c>0.
\tag{10}
\]

For every vector \(v\), positivity of \(F\) and (9) imply

\[
\|PFv\|^2\le\kappa\langle v,Fv\rangle.
\tag{11}
\]

To verify this without an invertibility assumption, apply Cauchy–Schwarz for the positive form \(F\) to \(v\) and the unit vector in the direction of \(PFv\); the latter belongs to \(\operatorname{im}P\). When \(PFv=0\), (11) is immediate.

If \(v\) is a cycle, then \(Pv=0\) and \(P\Delta v=0\), so \(PFv=aPJv\). Also

\[
\|PJv\|^2=\frac1L\|\partial Jv\|^2.
\tag{12}
\]

Substituting these facts and (8) into (11) proves (2). Setting \(\Delta h=0\), equivalently imposing both the cycle equation and \(K_{\rm glob}h=ch\), proves (3).

## An actual family with zero correction

Let \(V_t\) be the oriented perfect-\(q\)-matching representation on \(qt\) vertices. For every \(d\ge2\), define

\[
\nu=(q^{d-2},q-1,1),\qquad
\mu=(m,q^{d-2},q-1,1),\qquad
\alpha=(q+2,q^{d-2},q-2).
\tag{13}
\]

The \(\mu\)-isotypic component of \(C_{d-1}\) is nonzero, whereas the same isotypic component of \(C_{d-2}\) is zero. It follows that every vector in the former is a cycle and

\[
P=0,\qquad \partial Jv=0
\tag{14}
\]

there. For (14), only preservation of the entire isotypic component by equivariance is needed.

Here are occurrence and absence proofs valid for all \(d\), without a finite scan. Sign twist of \(V_t\), followed by Schur–Weyl duality, has the same Schur multiplicities as \(\operatorname{Sym}^t(\Lambda^q W)\). Oddness of \(q\) makes the sign from permuting \(q\)-blocks cancel the orientation sign. On a \(q\)-dimensional \(W\), this polynomial module is just \(\det(W)^t\). Therefore the only constituent of \(V_t\) with first row at most \(q\) is \((q^t)\). In particular \(\nu\) is absent from \(V_{d-1}\).

By Pieri, a \(\mu\) of first row exactly \(m\) can occur in

\[
C_{d-2}
=\operatorname{Ind}_{\mathfrak S_{q(d-1)}\times\mathfrak S_m}^{\mathfrak S_n}
(V_{d-1}\boxtimes\mathbf1)
\]

only by removing a horizontal \(m\)-strip from \(\mu\). There are exactly \(m\) columns, so one must remove the bottom box of every column. The unique resulting partition is \(\nu\), proving the lower absence.

For upper occurrence, the two-block decomposition contains \((q+2,q-2)\) in \(V_2\): in the Pieri decomposition of two symmetric \(q\)-powers, \((2q-j,j)\) has block-interchange sign \((-1)^j\), and \(j=q-2\) is odd. Equivalently, \(\operatorname{Sym}^2(\Lambda^q W)\) contains a highest-weight vector of weight

\[
(2^{q-2},1^4).
\]

Take \(\dim W\ge q+2\), and multiply this vector by the \((d-2)\)-th power of the highest-weight element \(e_1\wedge\cdots\wedge e_q\). The symmetric algebra is an integral domain, so the product is a nonzero highest-weight vector of weight

\[
(d^{q-2},d-1,d-1,1,1)=\alpha'.
\]

Thus \(\alpha\) occurs in \(V_d\). Finally, \(\mu/\alpha\) is a horizontal \(s\)-strip: its boxes occupy top-row columns \(q+3,\ldots,m\), column \(q-1\) of row \(d\), and column \(1\) of row \(d+1\). Pieri proves the claimed nonzero \(\mu\)-component in \(C_{d-1}\), including \(d=2\).

On the chosen \((\mu,\alpha)\)-summand, the content formula also gives

\[
J=qs-q-2-2d.
\tag{15}
\]

Indeed the strip content is \(\binom m2-\binom{q+2}2+(q-1-d)-d\); subtracting \(\binom s2\) gives (15). The entire \(\mu\)-component is a cycle space with zero correction, but no assertion is made here that it contains a harmonic vector. Its upper boundary map remains relevant. This family limits a proposed lower bound on all cycles; it neither supplies homology nor disproves the desired width exclusion.

## Scalar and diagonal coclosed corrections

Another proposed route is to prove, on bounded-width cycles,

\[
K_{\rm glob}\preceq \eta J+\beta I+\gamma\Delta,
\qquad \eta>0,\qquad
\beta<c-\eta qs.
\tag{16}
\]

Since \(K_{\rm glob}=cI-\Delta\) on cycles, (16) is exactly

\[
(1+\gamma)\Delta
\succeq(c-\beta)I-\eta J.
\tag{17}
\]

The right side is strictly positive at width at most \(m\). On any fixed nonzero finite-dimensional cycle sector, existence of a finite \(\gamma\) satisfying (17) is therefore equivalent to absence of harmonic vectors: necessity follows on the kernel of \(\Delta\), and sufficiency follows from its positive minimum eigenvalue if that kernel is zero. Existence of an unspecified scalar correction restates the target instead of supplying a certificate.

Moreover, for \(\gamma>-1\), (16) is equivalent to the ordinary affine inequality

\[
K_{\rm glob}\preceq
\frac{\eta}{1+\gamma}J+
\frac{\beta+\gamma c}{1+\gamma}I.
\tag{18}
\]

Its useful width margin is exactly the original margin divided by \(1+\gamma\). Thus proving (16) only through a local affine majorant and the same Johnson bound does not add information. This does not exclude an independently proved operator estimate incorporating other harmonic constraints.

The actual width-\(s+1\) cycle family in the accepted channel source has

\[
J=\ell-(q-1)d,\qquad
K_{\rm glob}=\ell,\qquad
\Delta=c-\ell,
\qquad \ell=s-q+1.
\]

Applying (16) to it forces

\[
\gamma\ge
\frac{\eta(q-1)d+(1-\eta)\ell-\beta}{c-\ell}.
\tag{19}
\]

In particular, no \(d\)-independent scalar \(\gamma\) works for fixed useful \(\eta,\beta\) on all bounded-width cycles.

For completeness, the actual coclosed equations at upper matchings \(M=[B_1,\ldots,B_{d+1}]\) are

\[
z_M(v)=\sum_{i=1}^{d+1}(-1)^{i-1}
v([B_1,\ldots,\widehat{B_i},\ldots,B_{d+1}])=0.
\]

If a proposed equivariant certificate uses only a diagonal sum \(\sum_M w_M|z_M(v)|^2\), averaging it over \(\mathfrak S_n\) makes every weight equal: upper matchings form one orbit and orientation changes disappear in the absolute square. The averaged term is a scalar multiple of

\[
\sum_M|z_M(v)|^2=\|\partial^*v\|^2
=\langle v,\Delta v\rangle
\qquad(\partial v=0).
\tag{20}
\]

For an invariant target inequality, the averaging preserves a valid certificate. Such a diagonal correction therefore reduces to the scalar case above. Off-diagonal couplings between different upper equations are not covered by this limitation.

## Remaining harmonic input

Equation (3) is the new necessary condition at exact width \(s+q\). Its derivation uses the true lower projection and the harmonic equation, retaining the positive cost of the component of \(Jh\) outside the cycle space. The family (13) shows why a uniform positive cost on all target-width cycles cannot be assumed.

An all-degree width exclusion would still require a quantitative incompatibility between \(K_{\rm glob}h=ch\), the width restriction, and the actual cycle equations, or another estimate that controls the sectors where the correction vanishes. Neither the scalar correction nor diagonal weights on individual coclosed equations supply that missing statement. This note does not extend (2) to widths strictly below \(s+q\), and it does not infer the full bounded-width vanishing needed by the Veronese bridge.
