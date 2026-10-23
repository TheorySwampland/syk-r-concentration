# Nondegenerate compatibility exclusion

Date: 2026-10-23. Author: Lacia research team.

Status: proved exclusion of the nondegenerate compatibility-rank-three case for every odd \(q\ge5\); not independently reviewed. The isotropic common-factor case and compatibility rank at least four remain outside this theorem. No new RC range is claimed.

The unit [entry](../ENTRY.md) was reread in full. This note continues the [four-column compatibility analysis](four-column-compatibility-net.md) and uses [distinct-pencil Koszul exactness](distinct-pencil-koszul-exactness.md). No finite exterior instance, enumeration, or numerical rank computation was used.

## Statement

Put
\[
q=2s+3\ge5,\qquad m=3q-1=2n,\qquad E=\Lambda W,
\qquad \dim W=m.
\]
Fix a four-dimensional space \(\mathcal L\subset E^2\) such that every nonzero member has corank at most two and the Pfaffian surface
\[
S=\{[Q]\in\mathbb P(\mathcal L):\operatorname{Pf}(Q)=0\}
\]
is smooth. Such four-spaces form a nonempty open, as established in the linked notes. The degree of \(S\) is \(n=(3q-1)/2>2\).

Let \(b:\mathcal L\to E^{q-2}\) be linear and set
\[
k(P,R)=P b_R-R b_P\in E^q.
\tag{1}
\]

**Ambient theorem.** If some basis \(Q_1,Q_2,Q_3,Q_4\) of \(\mathcal L\) satisfies
\[
k_{12}=k_{34},\qquad k_{13}=-k_{24},\qquad k_{14}=k_{23},
\tag{2}
\]
then there is one \(h\in E^{q-4}\) such that
\[
\boxed{\qquad b_Q=Qh\quad(Q\in\mathcal L).\qquad}
\tag{3}
\]
In particular, every \(k(P,R)\) vanishes.

The normal form (2) is the nondegenerate three-plane normal form from the compatibility classification: its coefficient plane is spanned by \(12+34,13-24,14+23\), and the restricted wedge pairing has rank three. The theorem is an ambient statement about the actual primitives. It does not require injectivity of a quartic on principal cohomology.

**Actual compatibility consequence.** Fix \(\mathcal L\) as above and choose \(\beta\in E^q\) generically. Suppose actual primitives satisfy
\[
Q_i c=\beta b_i,
\qquad k_{ij}=Q_i b_j-Q_j b_i,
\qquad \kappa_{ij}=[k_{ij}]\in H_\beta^q.
\tag{4}
\]
Then a compatibility tensor of coefficient rank three cannot have a nondegenerate coefficient plane. Under the hypotheses of the preceding compatibility analysis, its only remaining rank-three type is the isotropic common-factor plane.

## Removal of scalar boundary corrections

For the fixed four-space \(\mathcal L\), put
\[
I_q=\mathcal L E^{q-2}\subseteq E^q.
\]
The elementary dimension bound is
\[
\dim I_q\le4\binom m{q-2}
=\frac{2q-2}{2q+1}\binom mq
<\binom mq.
\tag{5}
\]
Thus \(\beta\notin I_q\) is a nonempty coefficient open. It can be intersected with the other coefficient opens used in the compatibility analysis. A stronger uniform ideal-avoidance statement is treated separately in [four-quadric ideal avoidance](four-quadric-ideal-avoidance.md); only (5) for fixed \(\mathcal L\) is needed here.

Every actual \(k_{ij}\) lies in \(I_q\). Since \(q\) is odd, \(\beta^2=0\), and the boundaries in degree \(q\) are exactly \(\mathbb C\beta\). Consequently the quotient map
\[
I_q\cap\operatorname{Ann}(\beta)^q\longrightarrow H_\beta^q
\]
is injective whenever \(\beta\notin I_q\). Every constant linear relation among the \(\kappa_{ij}\) therefore holds literally among the \(k_{ij}\).

In particular, the nondegenerate rank-three normal form can be imposed as (2) in the exterior algebra itself. Applying the ambient theorem forces all \(k_{ij}=0\), contradicting coefficient rank three. This proves the actual compatibility consequence once the ambient theorem is established.

## Reduced intersection with a quadric

**Geometric lemma.** A smooth surface of degree \(n>2\) in \(\mathbb P^3\) meets every smooth quadric surface in a reduced curve.

Let \(T\subset\mathbb P^3\) be a smooth quadric. A smooth surface \(S\) of degree greater than two cannot contain \(T\): otherwise its defining polynomial has the quadric as a factor, and the resulting hypersurface is singular where its components meet. Thus \(S\cap T\) is a divisor on \(T\).

Suppose an irreducible curve \(C\) occurs in that divisor with multiplicity at least two. At a general point of \(C\), the derivative of the defining equation of \(S\) along \(T\) vanishes. The conormal lines of \(S\) and \(T\) therefore coincide there. Let \(\nu:\widetilde C\to C\) be the normalization. Smoothness of both surfaces makes their pulled-back conormal lines subbundles of \(\nu^*\Omega_{\mathbb P^3}^1\), with no zero fiber. Their generic equality implies equality everywhere, giving
\[
\nu^*\mathcal O_C(-n)\cong\nu^*\mathcal O_C(-2).
\tag{6}
\]
Taking degrees yields \((n-2)\deg C=0\), a contradiction. The divisor is therefore reduced.

Identify \(T\cong\mathbb P^1\times\mathbb P^1\). For either ruling, a general fiber meets this reduced divisor transversely in \(n\) distinct points. Indeed, exclude its finitely many fiber components, singular points, and ramification values of the nonconstant component projections; over characteristic zero those projections are generically separable. Thus a general line in either ruling has \(n\) distinct Pfaffian roots.

## A ruling of literal zero relations

Assume (2) and define a new basis of \(\mathcal L\) by
\[
A=Q_1+\mathrm iQ_2,\qquad B=Q_3-\mathrm iQ_4,
\qquad C=Q_3+\mathrm iQ_4,\qquad D=Q_1-\mathrm iQ_2.
\tag{7}
\]
For \([s:t]\in\mathbb P^1\), set
\[
P_{s,t}=sA+tC,
\qquad R_{s,t}=sB-tD.
\tag{8}
\]
The three identities (2) give
\[
k(A,B)=k(C,D)=0,
\qquad k(C,B)=k(A,D)=-2\mathrm i\,k_{12}.
\]
Hence
\[
\boxed{\qquad k(P_{s,t},R_{s,t})=0\qquad([s:t]\in\mathbb P^1).\qquad}
\tag{9}
\]

The projective lines \(\mathbb P\langle P_{s,t},R_{s,t}\rangle\) form a ruling of a smooth quadric surface. Explicitly, their points have coordinates
\[
[x_A:x_B:x_C:x_D]=[su:sv:tu:-tv],
\]
which describe the Segre quadric \(x_Ax_D+x_Bx_C=0\). The geometric lemma shows that a general such line has distinct Pfaffian roots.

For those parameters, distinct-pencil exactness at coefficient degree \(q-2\) applies to (9). It supplies
\[
b_{P_{s,t}}=P_{s,t}h_{s,t},
\qquad b_{R_{s,t}}=R_{s,t}h_{s,t},
\qquad h_{s,t}\in E^{q-4}.
\tag{10}
\]

## Constancy of the primitive

Every nonzero \(P\in\mathcal L\) acts injectively on \(E^{q-4}\). To see this, split off its kernel and apply ordinary symplectic Lefschetz injectivity on its support. The symplectic rank is at least \(n-1\), and
\[
q-4\le n-2.
\]
The same degree bound holds for every summand arising from the kernel factors.

Since \(A,C\) are independent, \(P_{s,t}\ne0\) for every \([s:t]\). Multiplication by this family therefore defines a fiberwise injective vector-bundle map
\[
\Phi:E^{q-4}\otimes\mathcal O_{\mathbb P^1}
\longrightarrow E^{q-2}\otimes\mathcal O_{\mathbb P^1}(1),
\qquad h\longmapsto P_{s,t}h.
\tag{11}
\]
Its cokernel is a vector bundle. The linear family \(b_{P_{s,t}}\) is a global section of the target bundle. By (10), its image in the cokernel vanishes on a dense open, and hence everywhere. It has a unique global lift
\[
h\in H^0\!\left(\mathbb P^1,E^{q-4}\otimes\mathcal O\right)=E^{q-4}.
\tag{12}
\]
Thus the primitive is constant. The second equation in (10) holds on a dense open with this same \(h\); equality of global sections extends it to every parameter. Comparing coefficients of \(s,t\) in the two equations gives
\[
b_A=Ah,\qquad b_B=Bh,\qquad b_C=Ch,\qquad b_D=Dh.
\tag{13}
\]
This proves (3) and the ambient theorem.

The proof uses the actual zero relations and the generic coefficient condition (5). It does not infer cohomological quartic injectivity from ambient multiplication. The common-factor branch is separately excluded by [quadratic divisible-cycle injection](quadratic-divisible-cycle-exclusion.md). The combined [high-rank criterion](high-rank-compatibility-criterion.md) leaves ranks zero, five with a nondegenerate relation, and six; the general zero-compatibility residual remains open.
