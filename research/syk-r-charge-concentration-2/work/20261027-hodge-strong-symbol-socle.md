# Hodge strong-symbol socle vanishing

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform same-family proof of the actual strong-symbol statement for every odd \(q\ge9\), awaiting independent review. For a generic compact-real primitive coefficient of Hodge type \((s+1,s+1)\), every compatible linear symbol is vector-Koszul, and the indicated penultimate socle vanishes. The proof uses the new [deleted Hodge injection](20261027-deleted-hodge-primitive-injection.md) and the authoritative [full Hodge coefficient injection](20261027-hodge-coefficient-forced-injection.md). It does not prove that every raw infinity solution satisfies the strong-symbol condition, and it does not assert this socle theorem for \(q=5,7\).

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used.

## Statement

Let

\[
q=2s+3,\qquad s\ge3,\qquad n=3s+3,
\qquad W=X\oplus Y,\qquad \dim X=\dim Y=n,
\]

with symplectic form \(L\) of Hodge type \((1,1)\). Put

\[
E=\Lambda W,\qquad D=L^s,\qquad F=E/(D),
\qquad \mathcal A=P^{s+1,s+1}_L W.
\tag{1}
\]

Write \(K\) for conjugation in a real Darboux basis compatible with the compact Hodge splitting. Thus \(KX=Y\), \(KL=L\), and the real form \(\mathcal A^K\) is Zariski dense in \(\mathcal A\). Since the rotation weight of \(\mathcal A\) is zero, this is also the compact-real even coefficient family used in the full forced theorem.

**Theorem.** There is a nonempty Zariski-open set \(\mathcal A^\circ\subset\mathcal A\), meeting \(\mathcal A^K\), such that for every \(\alpha\in\mathcal A^\circ\),

\[
\boxed{\qquad
\operatorname{Soc}\bigl(E/(D,\alpha)\bigr)_{4s+1}=0.
\qquad}
\tag{2}
\]

Equivalently, let \(t\in F_{4s+1}\) and let \(u:W\to F_{2s}\) be a linear family satisfying the actual strong-symbol equation

\[
vt=\alpha u(v)\quad\text{in }F_{4s+2}
\qquad(v\in W).
\tag{3}
\]

Then there is \(w\in E_{2s-1}\) such that

\[
\boxed{\qquad t=\alpha w\text{ in }F,
\qquad u(v)=vw\text{ in }F_{2s}\quad(v\in W).
\qquad}
\tag{4}
\]

The coefficient open can be intersected with the established same-family full forced open. No replacement of the actual exterior coefficient by unrelated matrices is used.

## Fixed pure-Hodge vector

Fix a nonzero \(e\in X\), choose its symplectic dual \(f\in Y\), and write

\[
W=V\oplus\langle e,f\rangle,
\qquad L=L_V+ef,
\qquad \dim V=6s+4.
\]

After quotienting by \(e\), write the coefficient and a source as

\[
\bar\alpha=A+fB,\qquad \bar u=u_0+fu_1,
\]

where \(A\in\Lambda^{s+1,s+1}V\) and \(B\in\Lambda^{s+1,s}V\). Restrict temporarily to the linear primitive subfamily

\[
A\in P_V^{s+1,s+1},\qquad B\in P_V^{s+1,s}.
\tag{5}
\]

Every such pair is the restriction of the actual global primitive coefficient \(A+fB\in\mathcal A\). In particular this restricted map from global coefficients onto the two slots in (5) is surjective.

The quotient \(\Lambda V/(L_V^s)\) has top degree \(4s+1\), equal to \(L_V^{s-1}P_V^{2s+3}\). The condition \(\alpha u\in(e,D)\) therefore has only one possibly nonzero component after this deletion:

\[
Au_1+Bu_0=0
\quad\text{in }\Lambda^{4s+1}V/(L_V^s).
\tag{6}
\]

Indeed, \(Au_0\) has degree \(4s+2\) and is already zero in that quotient. The [deleted injection theorem](20261027-deleted-hodge-primitive-injection.md#deleted-map) proves generic injectivity of the actual map in (6) on

\[
u_1\in\Lambda^{2s-1}V,
\qquad u_0\in\Lambda^{2s}V/\mathbb C L_V^s,
\]

for every \(s\ge3\). It follows that there is a nonempty rank-open condition on the global coefficient \(\alpha\in\mathcal A\) such that

\[
\boxed{\qquad
\alpha u\in(e,D)
\quad\Longrightarrow\quad
u\in eE_{2s-1}+\mathbb CD.
\qquad}
\tag{7}
\]

To see openness without restricting the global coefficient to (5), use the induced multiplication map

\[
E_{2s}/(eE_{2s-1}+\mathbb CD)
\longrightarrow
E_{4s+2}/(eE_{4s+1}+DE_{2s+2}).
\]

It is a fixed finite-dimensional matrix linear in \(\alpha\), and the constructed subfamily proves it has a nonempty injectivity open. An arbitrary primitive \(\alpha\) need not have separately primitive deleted components; this is immaterial to this rank-open conclusion.

The \(\operatorname{GL}(X)\) action transports (7) to any prescribed nonzero vector of \(X\). Interchanging \(X,Y\) proves the same assertion for any prescribed nonzero vector of \(Y\). Each of these is a nonempty open in the same global coefficient space \(\mathcal A\).

## Finite test and reconstruction

Choose a finite set \(\mathcal S_X\subset X\setminus\{0\}\) whose evaluations determine every homogeneous cubic polynomial on \(X\), and similarly choose \(\mathcal S_Y\subset Y\setminus\{0\}\). Such sets exist because these polynomial spaces are finite dimensional and evaluations at all nonzero vectors span their duals. This is symbolic interpolation for arbitrary dimension, not an exterior rank calculation at finitely many values of \(q\).

Intersect the nonempty opens (7) for these finitely many vectors with the authoritative open on which

\[
C_\alpha:F_{2s}\longrightarrow F_{4s+2},
\qquad u\longmapsto\alpha u,
\tag{8}
\]

is injective. The resulting global coefficient open is nonempty because \(\mathcal A\) is irreducible. It meets \(\mathcal A^K\) by Zariski density. Fix \(\alpha\) in this open.

Suppose (3) holds, and choose a fixed linear lift \(\widetilde u:W\to E_{2s}\). For \(x\in\mathcal S_X\), equation (3) implies \(\alpha\widetilde u(x)\in(x,D)\), so (7) gives

\[
x\widetilde u(x)\in\mathbb C xD.
\tag{9}
\]

Define the vector-valued homogeneous cubic polynomial

\[
\mathcal Q(x)=
\bigl(x\widetilde u(x)\bigr)\otimes(xD)
-(xD)\otimes\bigl(x\widetilde u(x)\bigr).
\tag{10}
\]

It vanishes on \(\mathcal S_X\), hence identically on \(X\). Multiplication by \(D\) is injective on \(W\), so \(xD\ne0\) for \(x\ne0\). Consequently \(x\widetilde u(x)\) is proportional to \(xD\) for every \(x\).

In fact the proportionality factor is a linear polynomial \(c_X(x)\). To prove this, pass first to the fraction field of \(\operatorname{Sym}X^*\), obtaining

\[
x\widetilde u(x)=c_X(x)xD.
\]

Because the linear map \(x\mapsto xD\) is injective, choose linear functionals on \(E_{2s+1}\) which send \(xD\) to the respective coordinate functions \(x_i\). Thus every \(c_X(x)x_i\) is polynomial. The coordinates have greatest common divisor one, since \(\dim X\ge2\), so \(c_X\) is polynomial, and homogeneity makes it linear.

Subtract this scalar lift and set

\[
\widetilde u_X(x)=\widetilde u(x)-c_X(x)D.
\]

Then \(x\widetilde u_X(x)=0\) identically. Polynomial vector-Koszul exactness on \(X\) gives

\[
\widetilde u_X(x)=xw_X
\quad\text{for some constant }w_X\in E_{2s-1}.
\tag{11}
\]

For completeness, decompose by the number of \(Y\) factors and apply the wedge Koszul complex of the coordinate regular sequence of \(X\). Every exterior \(X\)-degree appearing in \(\widetilde u_X\) is at most \(2s<n\), so it lies below the only possible top cohomology. Exactness supplies a preimage, and polynomial degree one makes that preimage have degree zero. Thus the preimage is constant, as asserted.

The identical argument on \(\mathcal S_Y\) gives \(w_Y\in E_{2s-1}\). In the quotient,

\[
u(x)=xw_X\quad(x\in X),\qquad
u(y)=yw_Y\quad(y\in Y).
\tag{12}
\]

## Edge annihilator

The penultimate Lefschetz decomposition is

\[
F_{4s+1}
=L^{s-2}P_W^{2s+5}\oplus L^{s-1}P_W^{2s+3}.
\tag{13}
\]

The [penultimate symbol formula](symplectic-penultimate-symbol-rank-20261027.md#sharp-symbol-rank) identifies multiplication by \(x\), after removing the common target factor \(L^{s-1}\), with

\[
L^{s-2}h\longmapsto\frac1{s-1}\iota_x h,
\qquad
L^{s-1}g\longmapsto\pi_{2s+4}(xg).
\tag{14}
\]

**Lemma.** The common annihilators of the two pure Hodge spaces are exactly

\[
\boxed{\begin{aligned}
\operatorname{Ann}_X(F_{4s+1})
&=L^{s-2}\Lambda^{2s+5}X,\\
\operatorname{Ann}_Y(F_{4s+1})
&=L^{s-2}\Lambda^{2s+5}Y.
\end{aligned}}
\tag{15}
\]

Here \(\operatorname{Ann}_X\) means annihilation by every vector of \(X\).

To prove the first equality, use the compact unitary group, or its complexification \(\operatorname{GL}(X)\), which preserves \(X,Y,L\). Each primitive Hodge component \(P^{a,b}\) is irreducible, with highest weight

\[
(1^a,0^{n-a-b},(-1)^b).
\]

The Hodge components of both primitive spaces in (13) are pairwise inequivalent, including between the two spaces because their primitive degrees differ by two. Thus (13) is multiplicity free as a \(\operatorname{GL}(X)\)-module. The kernel of the equivariant common multiplication map

\[
F_{4s+1}\longrightarrow X^*\otimes F_{4s+2}
\]

is the direct sum of exactly those irreducibles on which this map is zero; cancellation between inequivalent summands cannot create an additional kernel.

On \(P^{a,b}\subset P^{2s+5}\), the first map in (14) is zero for all \(x\in X\) precisely when \(b=0\). If \(b>0\), choose a primitive monomial with \(a\) \(X\)-singletons and \(b\) \(Y\)-singletons on disjoint pair indices, and contract one \(Y\)-singleton by its dual \(x\). This gives a nonzero image. Such a monomial exists because \(a+b=2s+5\le n\).

On every \(P^{a,b}\subset P^{2s+3}\), the second map is nonzero: choose the same kind of primitive singleton monomial and then take \(x\) on an unused pair index. There is an unused index because \(2s+3<n\). The product \(xg\) is already primitive and nonzero. This proves that only \(P^{2s+5,0}=\Lambda^{2s+5}X\) survives. Interchanging \(X,Y\) proves the other equality.

The two spaces in (15) have respective Hodge bidegrees

\[
(n,s-2)\qquad\text{and}\qquad(s-2,n).
\tag{16}
\]

## Completion

Equations (3) and (12) give

\[
x(t-\alpha w_X)=0\quad(x\in X),
\qquad
y(t-\alpha w_Y)=0\quad(y\in Y).
\]

By (15), there are \(h_X,h_Y\) in the two edge spaces such that

\[
t=\alpha w_X+h_X=\alpha w_Y+h_Y
\quad\text{in }F_{4s+1}.
\tag{17}
\]

Every Hodge component of \(\alpha E_{2s-1}\) has both indices at least \(s+1\), because \(\alpha\) has type \((s+1,s+1)\). The ideal \((D)\) is Hodge homogeneous, so passing to \(F\) preserves this support restriction. Neither edge bidegree in (16) can occur in \(\alpha E_{2s-1}\), and the two edge bidegrees are distinct. Comparing (17) therefore gives

\[
h_X=h_Y=0,\qquad t=\alpha w_X\quad\text{in }F.
\tag{18}
\]

Finally, for arbitrary \(v\in W\), equation (3) gives

\[
\alpha\bigl(u(v)-vw_X\bigr)=0\quad\text{in }F_{4s+2}.
\]

Injection of (8) yields \(u(v)=vw_X\) in \(F_{2s}\). This proves (4).

Conversely, any socle class in \(E/(D,\alpha)\) of degree \(4s+1\) has a representative \(t\in F_{4s+1}\) with \(Wt\subset\alpha F_{2s}\). Injection of (8) supplies its unique linear family \(u(v)\) satisfying (3). The proved conclusion \(t\in\alpha E_{2s-1}\) makes that socle class zero, proving (2).

## Dual generator consequence

The exterior algebra \(E\) is Frobenius of top degree \(6s+6\). Under its top pairing, the graded dual of \(E/(D,\alpha)\) is the annihilator ideal

\[
J=\operatorname{Ann}_E(D,\alpha).
\]

Duality between the socle quotient and minimal generators gives

\[
\left(\operatorname{Soc}(E/(D,\alpha))_{4s+1}\right)^*
\simeq
\left(J/E_1J\right)_{2s+5}.
\tag{19}
\]

Consequently the theorem also proves

\[
\boxed{\qquad
J_{q+2}=WJ_{q+1},\qquad q=2s+3\ge9.
\qquad}
\tag{20}
\]

This closes the actual strong-symbol image/socle condition in this range on the same full primitive Hodge coefficient family. The remaining application to arbitrary raw infinity data requires a separate implication from the raw equation to (3). The deleted-injection estimate used here leaves the two smaller values \(s=1,2\) open.
