# Exterior obstruction to a common line in rank six

Date: 2026-10-23. Author: Lacia research team.

Status: uniform exterior construction, awaiting independent review. The construction below keeps the actual expression \(k_{ij}=Q_i b_j-Q_jb_i\), rather than choosing an arbitrary square-zero space. It satisfies all product identities involving only \(Q_i,b_i,k_{ij},p_{ij}\), has six independent \(k_{ij}\), and has no common linear factor. These properties hold for quartets on a nonempty open, so they are compatible with the prescribed generic quartet conditions.

The construction does **not** provide the actual coefficient and source equations \(\beta b_i=Q_iHa\), \(\beta a=0\), or the accepted generic coefficient conditions. It is therefore an obstruction to a common-line deduction from the stated exterior identities alone, not a physical counterexample or an RC conclusion.

The subsequent [four-column theorem](paired-cube-column-reduction.md) uses the full division equations to exclude all generic nonzero common-column sources, including rank six. The construction here explains why the product identities alone could not yield that conclusion.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior-complex instance, parameter enumeration, or numerical rank computation was performed.

## Statement

Let \(q\ge5\) be odd, let \(W\) be a complex vector space of dimension \(3q-1\), and put \(E=\Lambda W\). There are four forms

\[
b_i\in E^{q-2}\qquad(1\le i\le4)
\]

and a nonempty Zariski open \(\mathcal O\subset(E^2)^4\) such that, for every quartet \(Q=(Q_1,Q_2,Q_3,Q_4)\in\mathcal O\), the forms

\[
k_{ij}=Q_i b_j-Q_j b_i,\qquad
p_{ij}=b_i b_j
\tag{1}
\]

satisfy

\[
\boxed{
\begin{gathered}
p_{ij}=0,\qquad
b_i k_{j\ell}=Q_i p_{j\ell}=0,\qquad
\delta_Qp=0,\\
k_{ij}k_{r\ell}=0,\qquad
\dim\langle k_{ij}:i<j\rangle=6,\\
\operatorname{Ann}_1\langle k_{ij}:i<j\rangle=0.
\end{gathered}}
\tag{2}
\]

Here

\[
\operatorname{Ann}_1 K=\{x\in W:xk=0\text{ for every }k\in K\},
\]

and \(\delta_Q\) is the usual Koszul operator. The triangle identities \(\delta_Qk=0\) also hold, because \(k=\delta_Qb\).

In particular the six-dimensional square-zero space \(K=\langle k_{ij}\rangle\) has no common linear factor. Indeed, for every nonzero vector \(x\), the annihilator of multiplication by \(x\) in an exterior algebra is the principal ideal \((x)\).

The open \(\mathcal O\) intersects any prescribed nonempty open of quartets. After a linear change of \(W\), one can instead fix \(Q_1=\omega\) for an arbitrary symplectic form \(\omega\), and obtain a nonempty open of the remaining three quadrics with all properties in (2).

## Primitive form

Write

\[
r=q-2\ge3,\qquad
W=V\oplus Z\oplus S,
\qquad
\dim V=r,\quad \dim Z=r-1,\quad \dim S=r+6=q+4.
\tag{3}
\]

The dimensions sum to \(3r+5=3q-1\). Choose independent \(v_1,v_2,v_3\in V\), complete them to a basis of \(V\), and choose nonzero volume forms

\[
A=\operatorname{vol}_V\in\Lambda^rV,\qquad
D=\operatorname{vol}_Z\in\Lambda^{r-1}Z.
\]

Set

\[
\boxed{\qquad
b_1=A,\qquad b_2=v_1D,\qquad b_3=v_2D,\qquad b_4=v_3D.
\qquad}
\tag{4}
\]

This same formula includes \(q=5\): then \(r=3\), \(\dim Z=2\), and \(\dim S=9\). No separate finite-degree argument is needed.

The four forms in (4) are independent. The first has \(V\)-degree \(r\), while the others have \(V\)-degree one and their \(V\)-coefficients are independent. Their pairwise products vanish: \(A(v_iD)=0\) because \(v_i\) already occurs in \(A\), and \((v_iD)(v_jD)=0\) because the decomposable positive-degree form \(D\) has square zero. Thus

\[
b_i b_j=0\qquad\text{for all }i,j.
\tag{5}
\]

They have no common linear annihilator even on \(U=V\oplus Z\). The linear annihilator of \(A\) inside \(U\) is \(V\). The linear annihilators of \(v_1D\) and \(v_2D\) are respectively \(\mathbb Cv_1\oplus Z\) and \(\mathbb Cv_2\oplus Z\). Their intersection with \(V\) is zero:

\[
V\cap(\mathbb Cv_1\oplus Z)\cap(\mathbb Cv_2\oplus Z)=0.
\tag{6}
\]

Equations (1) and (5) prove all the product identities in the first line of (2), and every product \(k_{ij}k_{r\ell}\), for **every** quartet of quadrics on \(W\). For example,

\[
b_i k_{j\ell}=Q_j b_i b_\ell-Q_\ell b_i b_j=0.
\tag{7}
\]

The only properties still requiring a quartet open are independence of the six \(k_{ij}\) and absence of a common linear annihilator.

## Witness for the two open conditions

Keep the fixed four forms (4). Choose independent quadrics \(Q_1,Q_2,Q_3,Q_4\in\Lambda^2S\), with \(Q_1\) of rank at least four. Such a choice exists since \(\dim S=q+4\ge9\): choose a quadric of rank four and extend it to four independent elements of \(\Lambda^2S\).

This quartet is used only to prove that two polynomial open conditions are nonempty. It is not asserted to satisfy the later generic conditions on the full quartet.

The six \(k_{ij}\) belong to

\[
\langle b_1,b_2,b_3,b_4\rangle\otimes
\langle Q_1,Q_2,Q_3,Q_4\rangle
\subseteq\Lambda^rU\otimes\Lambda^2S.
\]

Both displayed sets are bases of their four-dimensional spans. The rule

\[
e_i\wedge e_j\longmapsto b_j\otimes Q_i-b_i\otimes Q_j
\]

is the standard injective alternating inclusion into the tensor product after these basis identifications. Consequently the six forms \(k_{ij}\), \(i<j\), are independent.

Now suppose \(xk_{ij}=0\) for all pairs. Write \(x=u+s\), with \(u\in U\), \(s\in S\). Since every \(k_{ij}\) has bidegree \((r,2)\), the terms \(uk_{ij}\) and \(sk_{ij}\) have distinct bidegrees \((r+1,2)\) and \((r,3)\). They therefore vanish separately.

The equation \(uk_{ij}=0\) gives

\[
(u b_j)\otimes Q_i-(u b_i)\otimes Q_j=0.
\tag{8}
\]

Independence of \(Q_i,Q_j\) forces \(u b_i=u b_j=0\). Applying this to all pairs and using (6) gives \(u=0\).

The equation \(sk_{ij}=0\) similarly gives

\[
b_j\otimes(sQ_i)-b_i\otimes(sQ_j)=0
\tag{9}
\]

up to a common harmless sign. Independence of \(b_i,b_j\) implies \(sQ_i=sQ_j=0\). In particular \(sQ_1=0\).

Multiplication \(S\to\Lambda^3S\) by a quadric of rank at least four is injective. To see this, if \(s\ne0\) and \(sQ_1=0\), split off the line \(\mathbb Cs\). The exterior decomposition forces \(Q_1=s\wedge t\), which has rank at most two, a contradiction. Thus \(s=0\). This proves

\[
\operatorname{Ann}_1K=0
\tag{10}
\]

at the witness quartet.

## Generic quartet and a fixed symplectic member

For the fixed \(b_i\) in (4), consider the two linear maps

\[
\begin{aligned}
A_Q:\Lambda^2\mathbb C^4&\longrightarrow E^q,
&e_i\wedge e_j&\longmapsto k_{ij},\\
B_Q:W&\longrightarrow(E^{q+1})^6,
&x&\longmapsto(xk_{ij})_{i<j}.
\end{aligned}
\tag{11}
\]

Their entries depend polynomially, in fact linearly, on the quartet. The preceding witness proves both maps injective at one point. Their simultaneous injectivity locus \(\mathcal O\) is therefore a nonempty Zariski open in the irreducible affine space \((E^2)^4\).

The identities (5) and (7), and \(K^2=0\), hold throughout that affine space. They continue to hold on \(\mathcal O\), proving (2). Moreover \(\mathcal O\) intersects every other prescribed nonempty quartet open. In particular, the generic conditions already established for the quartet, such as the relevant low-degree polynomial-multiplication injections and pair Koszul exactness, do not conflict with this construction.

To impose \(Q_1=\omega\), first intersect \(\mathcal O\) with the nonempty open where \(Q_1\) is symplectic. Choose a point \(Q^*\) in this intersection. There exists \(g\in\operatorname{GL}(W)\) sending \(Q_1^*\) to the prescribed \(\omega\). Replace the four fixed forms by \(g b_i\). The injectivity locus for this transformed tuple meets the affine slice \(Q_1=\omega\), because it contains \(gQ^*\). Its intersection with that slice is a nonempty open of the remaining three quadrics. It therefore intersects every prescribed nonempty open in that slice as well.

Thus the special split-quartet witness proves a statement about generic full quartets; no genericity is inferred directly from the witness itself.

## A nonzero square-zero auxiliary source

The counterfamily can also satisfy the source product conditions without supplying the actual division equations. Choose a nonzero decomposable three-form \(\sigma\in\Lambda^3S\), and set

\[
a=A\sigma\in E^{q+1}.
\tag{12}
\]

The disjoint \(V\)- and \(S\)-supports give \(a\ne0\). The construction (4) gives \(Ab_i=0\), so

\[
\boxed{\qquad a^2=0,\qquad ab_i=0,\qquad ak_{ij}=0.\qquad}
\tag{13}
\]

These hold for every quartet. They persist under the linear change used to fix \(Q_1=\omega\). Thus adding a literal nonzero square-zero source and these mixed product identities still does not force a common line. No relation \(\beta a=0\) or \(\beta b_i=Q_iHa\) has been established for this auxiliary source.

## Triple primitive product

There is a separate necessary identity for the actual rank-six branch which uses only the already established closed-product equation. Let \(b_1,\ldots,b_4\) be any odd degree-\((q-2)\) forms, put \(p_{ij}=b_i b_j\), and assume

\[
Q_i p_{jk}-Q_jp_{ik}+Q_kp_{ij}=0.
\tag{14}
\]

Then every quadric in the quartet annihilates every triple primitive product:

\[
\boxed{\qquad Q_i b_j b_k b_\ell=0
\quad\text{for all }i,j,k,\ell.\qquad}
\tag{15}
\]

If \(i\in\{j,k,\ell\}\), multiply the corresponding equation (14) by \(b_i\); all other terms contain \(b_i^2=0\). Repeated indices within the triple also give zero. For four distinct indices, use the ordered set \(1,2,3,4\) and put

\[
A_i=(-1)^{i-1}Q_i
b_1\cdots\widehat{b_i}\cdots b_4.
\]

Multiplying each equation (14) by its missing \(b\), and reordering the odd factors, gives

\[
A_2+A_3+A_4=0,\quad
A_1+A_3+A_4=0,\quad
A_1+A_2+A_4=0,\quad
A_1+A_2+A_3=0.
\tag{16}
\]

For example, the \(234\) equation multiplied on the right by \(b_1\) is the negative of the first displayed equation, and the \(123\) equation multiplied by \(b_4\) is the last one. The coefficient matrix is \(J-I\); its eigenvalues are \(3\) and \(-1\), so it is invertible over \(\mathbb C\). Therefore all \(A_i\) vanish, proving (15).

The triple products are also unchanged by the Koszul gauge

\[
b_i'=b_i+Q_i u,\qquad u\in E^{q-4}\text{ odd}.
\]

Terms with two occurrences of \(u\) vanish. Moving the single \(u\) to the left in the remaining terms gives

\[
b_i'b_j'b_k'-b_i b_j b_k
=u\bigl(Q_i p_{jk}-Q_jp_{ik}+Q_kp_{ij}\bigr)=0.
\tag{17}
\]

In particular, the actual source boundary change \(a\mapsto a+\beta v\) has \(u=Hv\), so every triple primitive product is a literal boundary-invariant quantity.

These identities do not prove triple-product vanishing. Their degree is \(3q-6=m-5\), outside the low-degree injection range. In fact, for every quartet the joint annihilator at that degree has the dimension lower bound

\[
\begin{aligned}
\dim\bigcap_i\operatorname{Ann}(Q_i)^{m-5}
&\ge\binom m5-4\binom m3\\
&=\binom m3\,\frac{(m-3)(m-4)-80}{20}>0,
\qquad m=3q-1\ge14.
\end{aligned}
\tag{18}
\]

This is only a dimension bound on the ambient joint annihilator; it does not assert that an actual primitive triple product realizes one of its nonzero elements. In the counterfamily (4), all triple products already vanish because all pair products vanish.

## Limitation for the actual source

For the actual compatibility problem one additionally requires the same coefficient and source to satisfy

\[
\beta a=0,\qquad
c=Ha,\qquad
\beta b_i=Q_i c,\qquad
H=\omega^{(q-5)/2},
\tag{19}
\]

on the accepted generic coefficient open. That open includes the relevant injections of \(\beta\) and \(\beta P\), and it permits the persistent coefficient differentiations used in [the actual product identity](actual-compatibility-product-identity.md).

No \(\beta,a\) satisfying (19) and those conditions is supplied here; in particular, no such \(\beta\) has been found for the auxiliary source (12). The construction does not establish \(\beta k_{ij}=0\) for a generic coefficient, so it does not produce cohomology classes of compatibility rank six. The equation \(\beta p_{ij}=0\) is automatic for every \(\beta\) because \(p_{ij}=0\), but this gives none of the missing division equations. Taking \(a=0\) instead would require \(\beta b_i=0\), contradicting the accepted lower-gap injection because the \(b_i\) are nonzero.

The precise conclusion is that generic quartet conditions, the origin \(k=\delta_Qb\), the triangle identities, and all known product identities involving only \(Q,b,k,p\) do not force a common linear factor. The auxiliary source (12) also satisfies the additional product conditions (13). A common-line theorem for the actual rank-six branch would have to use additional consequences of the same \(\beta,a\) in (19), or other coefficient-dependent information absent from this construction. The triple-product identities (15) and (17) give further actual necessary structure but do not settle that missing bridge.
