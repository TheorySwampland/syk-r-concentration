# Four-column compatibility net

Date: 2026-10-23. Author: Lacia research team.

Status: proved compatibility-rank restriction, rank-three classification, and ambient Koszul lifting on a nonempty parameter open; not independently reviewed. Neither four-column separation nor RC is proved.

Subsequent progress: the [high-rank criterion](high-rank-compatibility-criterion.md) uses literal compatibility and a stronger divisible-cycle injection to exclude every rank from one through four, as well as rank five with a decomposable relation. The remaining alternatives are zero compatibility, rank five with a nondegenerate relation, and rank six. The argument below records the earlier net classification and its actual residual construction.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation was used. This note continues [tangent column separation](symplectic-tangent-column-separation.md), retaining the actual division primitives rather than treating their Koszul differences as zero.

## Actual setup

Let
\[
q=2s+3\ge5,\qquad m=3q-1=6s+8,\qquad n=m/2=3s+4,
\qquad E=\Lambda W.
\]
Choose an independent quartet of quadrics \(Q_1,Q_2,Q_3,Q_4\in E^2\), with \(Q_1=\omega\) symplectic, and put \(\mathcal L=\operatorname{span}\{Q_i\}\). The quartet can be chosen on a nonempty open with the properties below:

* Every nonzero \(Q\in\mathcal L\) has corank at most two.
* The Pfaffian surface in \(\mathbb P(\mathcal L)\) is smooth.
* The middle homology of the ambient complex
  \[
  E^{q-4}\xrightarrow{h\mapsto(Q_1h,Q_2h)}
  (E^{q-2})^2
  \xrightarrow{(b_1,b_2)\mapsto Q_1b_2-Q_2b_1}
  E^q
  \]
  vanishes.

Existence and simultaneous openness are proved below. The smooth-Pfaffian refinement and its uniform consequence for every three-subspace of \(\mathcal L\) are proved in [distinct-pencil Koszul exactness](distinct-pencil-koszul-exactness.md). Fix such a quartet. The [corank-two row theorem](corank-two-row-injectivity.md) applies uniformly to its projective three-parameter family. Intersect its nonempty coefficient open with the lower-gap open and, for \(q\ge7\), the [almost-Lefschetz open](symplectic-almost-lefschetz.md). For every resulting \(\beta\in E^q\),
\[
\boxed{\quad Q:H_\beta^q\longrightarrow H_\beta^{q+2}
\text{ is injective for every }0\ne Q\in\mathcal L.\quad}
\tag{1}
\]
Indeed, the corank-two theorem gives injectivity of \(Q^s\) on \(H_\beta^q\); a class killed by \(Q\) is killed by \(Q^s\). Its fixed-family version covers \(q=5\) as well.

Let \([a]\in H_\beta^{q+1}\) lie in the common kernel of the four actual columns \(\omega^{s-1}Q_i\), and set \(c=\omega^{s-1}a\). There are unique primitives
\[
Q_i c=\beta b_i,
\qquad b_i\in E^{q-2},
\tag{2}
\]
because multiplication by \(\beta\) is injective in degree \(q-2\). Define
\[
k_{ij}=Q_i b_j-Q_j b_i\in\operatorname{Ann}(\beta)^q,
\qquad \kappa_{ij}=[k_{ij}]\in H_\beta^q.
\tag{3}
\]
Their literal Koszul identities are
\[
Q_i k_{jk}-Q_j k_{ik}+Q_k k_{ij}=0.
\tag{4}
\]
Changing \(a\) by \(\beta v\) changes \(b_i\) by \(Q_i\omega^{s-1}v\), so every \(k_{ij}\), and hence every \(\kappa_{ij}\), is unchanged. The compatibility tensor is therefore a well-defined linear function of the actual common-kernel class.

## Exclusion of compatibility rank one and two

Let \(F=\mathbb C^4\) with basis \(\varepsilon_1,\ldots,\varepsilon_4\), and write
\[
\kappa=\sum_{i<j}\varepsilon_i\varepsilon_j\otimes\kappa_{ij}
\in\Lambda^2F\otimes H_\beta^q.
\]
Its coefficient rank is \(r=\dim\operatorname{span}\{\kappa_{ij}\}\). Equation (4) says \(\delta_Q\kappa=0\), where \(\delta_Q=\sum_i\varepsilon_i\wedge Q_i\).

**Theorem.** Every such compatibility tensor satisfies
\[
\boxed{\qquad r=0\quad\text{or}\quad r\ge3.\qquad}
\tag{5}
\]

For \(r=1\), write \(\kappa=\lambda\otimes h\), with \(\lambda\ne0\) and \(h\ne0\). Choose a nonzero coefficient \(\lambda_{ij}\) and a third index \(k\). The corresponding triangle equation is a nonzero linear combination of the independent \(Q_i\) annihilating \(h\), contrary to (1).

For \(r=2\), write \(\kappa=\lambda\otimes h+\mu\otimes g\), with both pairs independent. The homogeneous Pfaffian quadratic on the pencil \(\mathbb P\langle\lambda,\mu\rangle\) has a zero over \(\mathbb C\), or vanishes identically. Thus the pencil contains a nonzero decomposable member. After a change of basis in \(F\), take \(\lambda=\varepsilon_1\varepsilon_2\), and remove the \(12\)-coefficient of \(\mu\) by changing \(h\). Write the remaining coefficients as \(\mu_{ij}\). The \(134\) and \(234\) triangle equations are
\[
(\mu_{34}Q_1-\mu_{14}Q_3+\mu_{13}Q_4)g=0,
\qquad
(\mu_{34}Q_2-\mu_{24}Q_3+\mu_{23}Q_4)g=0.
\]
By (1), both coefficient quadrics vanish. Independence of the \(Q_i\) forces all remaining coefficients of \(\mu\) to vanish, contradicting independence. Changes of basis in \(F\) only replace the quadrics by another basis of the same \(\mathcal L\), so (1) remains available throughout.

## Classification at compatibility rank three

Suppose \(r=3\), and write
\[
\kappa=\lambda_1\otimes h_1+\lambda_2\otimes h_2+\lambda_3\otimes h_3,
\]
with both triples independent. Put \(K=\langle\lambda_1,\lambda_2,\lambda_3\rangle\subset\Lambda^2F\). The wedge product defines a nondegenerate symmetric form on \(\Lambda^2F\), valued in \(\det F\).

The following table gives all possible normal forms for \(K\); write \(ij\) for \(\varepsilon_i\varepsilon_j\).

| Rank of the restricted wedge form | Basis of \(K\) | Consequence of the triangle equation |
| --- | --- | --- |
| 3 | \(12+34,\ 13-24,\ 14+23\) | A nondegenerate quadratic \(F(Q)\) annihilates all three \(h_j\). |
| 2 | \(12+34,\ 13-24,\ 14\) | \((Q_3+\mathrm iQ_2)(h_1+\mathrm ih_2)=0\), impossible by (1). |
| 1 | \(12+34,\ 13,\ 14\) | \(Q_2h_1=0\), impossible by (1). |
| 0, common factor | \(12,\ 13,\ 14\) | Three closed relations remain, displayed below. |
| 0, common three-space | \(12,\ 13,\ 23\) | \(Q_4h_j=0\) for all \(j\), impossible by (1). |

For completeness, the normal-form classification follows from elementary orthogonal linear algebra. The map \(\operatorname{SL}(F)\to\operatorname{SO}(\Lambda^2F)\) is onto: its differential is injective, both Lie algebras have dimension fifteen, and \(\operatorname{SO}_6(\mathbb C)\) is connected. Witt extension makes three-subspaces with the same restricted rank \(1,2,3\) equivalent. An extension's determinant can be corrected by a reflection in a nonisotropic vector of the orthogonal complement. At rank zero there are the two maximal-isotropic orbits. Explicitly, three independent pairwise wedge-zero decomposable bivectors either share one vector or belong to the exterior square of one three-space. The displayed representatives cover these cases.

Here is the quartic identity in the first row, including its actual matrix. Order the triangle equations as \(123,124,134,234\). In that normal form they are \(M(Q)h=0\), where
\[
M(x)=
\begin{pmatrix}
x_3&-x_2&x_1\\
x_4&-x_1&-x_2\\
x_1&x_4&-x_3\\
x_2&x_3&x_4
\end{pmatrix},
\qquad
M(x)^{\mathsf T}M(x)
=(x_1^2+x_2^2+x_3^2+x_4^2)I_3.
\tag{6}
\]
The even exterior multipliers \(Q_i\) commute. Substitution into this polynomial identity is therefore legitimate and gives
\[
\boxed{\qquad
F(Q)h_j=0\ \text{in }H_\beta^{q+4}\quad(j=1,2,3),
\qquad F(x)=x_1^2+x_2^2+x_3^2+x_4^2.
\qquad}
\tag{7}
\]
In the original quadric coordinates, \(F\) is another nondegenerate quadratic form. No cancellation of a quadric in degree \(q+4\) was used. The rank-two row of the table follows by adding the \(123\) equation to \(\mathrm i\) times the \(234\) equation; the remaining excluded rows follow directly from their displayed triangles.

The surviving isotropic common-factor net has the exact relations
\[
Q_3h_1=Q_2h_2,
\qquad Q_4h_1=Q_2h_3,
\qquad Q_4h_2=Q_3h_3.
\tag{8}
\]
These are not linear annihilator relations. The uniform pair theorem reduces this case to one exceptional primitive and one residual form, as proved below; it does not make the classes in (8) vanish.

One may also choose the generic quartet so that \(\operatorname{Sym}^2\mathcal L\to E^4\) is injective. This is a nonempty open condition: with five disjoint Darboux pair monomials \(y_1,\ldots,y_5\), the four quadrics \(Q_i=y_i+y_5\) have ten independent quadratic products. The coefficients of \(y_i y_j\), \(i<j\le4\), detect the six mixed products, and those of \(y_i y_5\) then detect the four squares. Thus the multiplier in (7) can be required to be a nonzero actual quartic. Injectivity of each \(Q^j\) does not establish injectivity of this general \(F(Q)\).

## Ambient pair exactness

The pair exactness used in the setup has a uniform witness. Split \(W\) into three symplectic blocks of ranks
\[
n_1=s+2,\qquad n_2=n_3=s+1,
\]
with symplectic forms \(\Omega_i\). Set
\[
\omega=\Omega_1+\Omega_2+\Omega_3,
\qquad Q=\lambda_1\Omega_1+\lambda_2\Omega_2+\lambda_3\Omega_3,
\]
where the three scalars are distinct. Tensoring the three Lefschetz-string decompositions expresses \(E\) as a direct sum of shifted modules
\[
T=\mathbb C[u_1,u_2,u_3]/(u_1^{a_1+1},u_2^{a_2+1},u_3^{a_3+1}),
\qquad 0\le a_i\le n_i,
\]
where \(u_i\) raises exterior degree by two and the primitive base degree is \(p_0=n-\sum_i a_i\).

Give the \(u_i\) polynomial degree one and let \(P=\mathbb C[u_1,u_2,u_3]\). The two linear forms representing \(\omega,Q\) form a regular sequence in \(P\). Modulo them, each \(u_i\) becomes a nonzero multiple of one variable \(t\), since the \(\lambda_i\) are distinct. Compute
\[
H_1(K(\omega,Q;T))
=\operatorname{Tor}_1^P(T,P/(\omega,Q))
\]
using instead the complete-intersection resolution of \(T\). After this substitution it is the Koszul complex over \(\mathbb C[t]\) on three powers of \(t\). Sort the string lengths as \(A\le B\le C\). Graded column operations replace the generators \(t^{A+1},t^{B+1},t^{C+1}\) by one nonzero differential and two zero differentials. Its first homology is
\[
\mathbb C[t]/(t^{A+1})(-B-1)
\ \oplus\
\mathbb C[t]/(t^{A+1})(-C-1).
\]
Thus its first possible internal degree is \(B+1\). In the Koszul complex on \(\omega,Q\), a relation of coefficient degree \(j\) has internal degree \(j+1\). Translating back to exterior degree, every nonzero relation class has coefficient degree at least
\[
p_0+2B=n-A+B-C
\ge n-C
\ge n-\max_i n_i
=2s+2=q-1.
\tag{9}
\]
There is therefore no pair Koszul homology in coefficient degree \(q-2\), proving the required exactness. This is a calculation for all possible strings, not a finite exterior-instance computation.

Exactness of this fixed finite-dimensional complex is open in the pair of quadrics, so the witness gives a nonempty open. Independently, the projective locus of two-forms of corank at least four has codimension six. A general projective three-space of quadrics avoids it and meets the smooth Pfaffian hypersurface transversely, giving the first two setup conditions. These nonempty opens, the nondegeneracy of \(Q_1\), independence of the quartet, and the optional quadratic-product injection above intersect in the irreducible parameter space of ordered quartets. Fixing a quartet in this intersection and then choosing \(\beta\) on the common coefficient open establishes the simultaneous setup.

## Common-factor residual

In the common-factor normal form, put \(U=\langle Q_2,Q_3,Q_4\rangle\). The three classes \(\kappa_{23},\kappa_{24},\kappa_{34}\) vanish. Write their literal representatives as \(k_{ij}=t_{ij}\beta\). The \(234\) triangle, injectivity of multiplication by \(\beta\) on \(E^2\), and independence of \(Q_2,Q_3,Q_4\) give \(t_{23}=t_{24}=t_{34}=0\). Thus
\[
Q_i b_j=Q_j b_i\qquad(2\le i,j\le4)
\]
holds in the exterior algebra itself.

By [distinct-pencil Koszul exactness](distinct-pencil-koszul-exactness.md), every three-dimensional subspace \(U\subset\mathcal L\) contains a pair \(P,R\) with the required ambient exactness, and \(P\) can be chosen symplectic. Extend the linear rule \(Q_i\mapsto b_i\) to \(U\). Pair exactness gives
\[
b_P=Ph,\qquad b_R=Rh
\qquad(h\in E^{q-4}).
\]
For every \(Q\in U\), the literal relation \(Pb_Q=Qb_P\), followed by ambient injectivity of \(P\) on \(E^{q-2}\), gives \(b_Q=Qh\). Set
\[
r=c-\beta h,\qquad b=b_1-Q_1h.
\]
The full remaining data then satisfy
\[
\boxed{\qquad
Ur=0,\qquad \beta r=0,\qquad \beta b=Q_1r,
\qquad \kappa_{1j}=-[Q_jb]\quad(j=2,3,4).
\qquad}
\tag{10}
\]
The common primitive on \(U\) is unique, because \(P\) is injective on \(E^{q-4}\). If \(r=0\), then \(\beta b=0\), and the lower gap forces \(b=0\); this contradicts compatibility rank three. Thus a common-factor net necessarily supplies a nonzero special residual \(r\). The identity \(\beta b=Q_1r\) does not assert that \(b\) is a cycle. No argument here excludes this residual or changes the three classes \(-[Q_jb]\) into boundaries.

## Zero compatibility and the remaining alternative

If all \(\kappa_{ij}\) vanish, then \(k_{ij}=t_{ij}\beta\) for constants \(t_{ij}\). Equation (4) and injectivity of multiplication by \(\beta\) in degree two give
\[
t_{jk}Q_i-t_{ik}Q_j+t_{ij}Q_k=0.
\]
Independence of the \(Q_i\) forces every \(t_{ij}=0\). Thus the actual primitives, not merely their cohomology classes, satisfy \(Q_i b_j=Q_j b_i\).

Pair exactness now gives \(b_1=Q_1h\), \(b_2=Q_2h\) for one \(h\in E^{q-4}\). For \(i=3,4\),
\[
Q_1(b_i-Q_i h)=0.
\]
Ambient Lefschetz injectivity of \(Q_1=\omega\) in degree \(q-2\) gives \(b_i=Q_i h\) as well. Consequently
\[
\boxed{\qquad c-\beta h\in\bigcap_{i=1}^4\operatorname{Ann}_E(Q_i)^{2q-4}.\qquad}
\tag{11}
\]
This residual form is also a \(\beta\)-cycle. The common primitive \(h\) is unique because \(\omega\) is injective on \(E^{q-4}\). Under a boundary change \(a\mapsto a+\beta v\), it changes by \(\omega^{s-1}v\), so the residual form in (11) is canonical. If that residual is zero, almost-Lefschetz boundary alignment makes \([a]=0\); for \(q=5\), this is the identity-factor case. Thus the zero-compatibility part of the column kernel injects into the indicated space of literal joint-annihilator \(\beta\)-cycles.

Every remaining nonzero common-column class therefore has either a nonzero ambient residual of the form (11), or compatibility rank at least three. At rank three its net is either the common-factor net with residual (10), or a nondegenerate net forcing the quartic annihilation (7). Neither the ambient residual, the common-factor residual, nor the quartic kernel is excluded here. These are restrictions on the same actual primitives and coefficient; they do not establish four-column separation or a new RC range.
