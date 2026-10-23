# Scalar block of the paired-cube slice

Date: 2026-10-23. Author: Lacia research team.

Status: an exact uniform block calculation, not independently reviewed. The block is nondegenerate for the base column and therefore supplies no obstruction to full four-column injection. The separate [four-column theorem](paired-cube-column-reduction.md) now proves full ambient boundary alignment for all odd $q\ge5$.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The coefficient slice is the actual slice of [the paired-cube zero-compatibility witness](paired-cube-zero-compatibility-witness.md).

## Four universal cycles

Let

\[
q=2s+3\ge7,\qquad
W=H\oplus U_1\oplus U_2\oplus U_3,
\qquad \dim H=6s+2,\quad \dim U_i=2.
\]

Fix symplectic forms \(x\) on \(H\) and \(\eta_i\) on \(U_i\), and write

\[
\omega=x+\eta_1+\eta_2+\eta_3,
\qquad D=\omega^s.
\]

Use the coefficient family

\[
\beta=x\gamma_0+\sum_{i=1}^3\eta_i\gamma_i
+\sum_\sigma t_\sigma\delta_\sigma,
\tag{1}
\]

where

\[
\gamma_i\in\mathcal P_H^{2s+1},
\qquad \delta_\sigma\in\mathcal P_H^{2s},
\]

and each \(t_\sigma\) selects one vector from each of the three planes. No genericity condition on these coefficients is needed below.

Define

\[
a_0=x^{s+2},\qquad
a_i=\eta_i x^{s+1}\quad(1\le i\le3),
\qquad A=\langle a_0,a_1,a_2,a_3\rangle.
\tag{2}
\]

Every vector in \(A\) is an actual degree-\((q+1)\) \(\beta\)-cycle. The symplectic rank of \(H\) is \(3s+1\), so primitivity gives

\[
x^{s+1}\gamma_i=0,
\qquad x^{s+2}\delta_\sigma=0.
\tag{3}
\]

These identities kill \(\beta a_0\). For \(a_i\), the terms with any \(\gamma_j\) again vanish by (3), while \(t_\sigma\eta_i=0\) because \(t_\sigma\) already contains one vector from \(U_i\). Hence \(\beta a_i=0\).

## Nondegenerate base pairing

Normalize the top-wedge functional by

\[
\operatorname{top}\bigl(x^{3s+1}\eta_1\eta_2\eta_3\bigr)=1.
\]

On degree-\((q+1)\) cycles, the base column has the symmetric pairing

\[
B_D(a,b)=\operatorname{top}(Dab).
\tag{4}
\]

It descends to cohomology: if one factor is a boundary \(\beta v\), moving the odd coefficient \(\beta\) past the even multiplier and the other cycle makes the product zero.

**Theorem.** In the ordered basis (2), the restriction of (4) to \(A\) has matrix

\[
M_s=
\begin{pmatrix}
s(s-1)(s-2)&s(s-1)&s(s-1)&s(s-1)\\
s(s-1)&0&s&s\\
s(s-1)&s&0&s\\
s(s-1)&s&s&0
\end{pmatrix},
\tag{5}
\]

and

\[
\boxed{\qquad
\det M_s=-s^4(s^2-1)\ne0\qquad(s\ge2).
\qquad}
\tag{6}
\]

To compute the entries, expand \((x+\eta_1+\eta_2+\eta_3)^s\), using \(\eta_i^2=0\). The coefficient of \(x^{s-k}\eta_I\), for \(|I|=k\le s\), is the falling factorial \(s(s-1)\cdots(s-k+1)\).

For \(a_0a_0\), the complementary term uses all three \(\eta_i\), giving \(s(s-1)(s-2)\); this entry is zero when \(s=2\). For \(a_0a_i\), it uses the other two planes, giving \(s(s-1)\). For \(a_ia_j\) with \(i\ne j\), it uses the remaining plane, giving \(s\). Finally, \(a_i^2=0\).

The lower-right block in (5) is \(s(J_3-I_3)\), with determinant \(2s^3\). Its Schur complement is

\[
s(s-1)(s-2)-\frac32s(s-1)^2
=-\frac12s(s-1)(s+1).
\]

Their product is (6).

Consequently, the four cycles in (2) give four independent nonboundary classes for every coefficient in (1). If a nonzero combination were a boundary, it would pair to zero with all four cycles, contrary to (6).

Moreover, \(D\) is injective on their cohomology span. The full cohomology source admits the orthogonal direct sum

\[
H_\beta^{q+1}=A\oplus A^{\perp_{B_D}},
\tag{7}
\]

where \(A\) now denotes its embedded cohomology image. This decomposition holds even if the full pairing is degenerate. Every common kernel class of the four columns

\[
\omega^s,\qquad \omega^{s-1}\eta_1,
\qquad \omega^{s-1}\eta_2,
\qquad \omega^{s-1}\eta_3
\]

belongs to \(A^{\perp_{B_D}}\), since it already belongs to the radical of the base pairing.

## Pure scalar sector

The larger eight-dimensional subspace with scalar \(H\)-primitive coefficient is

\[
C=\left\{
\sum_{I\subseteq\{1,2,3\}}c_I\eta_Ix^{s+2-|I|}
\right\}.
\tag{8}
\]

For a vector in this subspace, direct multiplication gives

\[
\beta a
=\eta_1\eta_2\eta_3x^s
\left(
c_{123}\gamma_0+
c_{23}\gamma_1+c_{13}\gamma_2+c_{12}\gamma_3
\right).
\tag{9}
\]

Every degree-three coefficient term in (1) vanishes in this product: a nonempty \(I\) already supplies a paired factor, and the empty \(I\) is killed by the second identity in (3). The other terms vanish beyond the top of the appropriate primitive string unless they occur in (9).

Thus, if \(\gamma_0,\gamma_1,\gamma_2,\gamma_3\) are independent, the cycles that lie entirely in \(C\) are exactly \(A\).

This last assertion does not describe the scalar projection of an arbitrary cycle. Components of positive \(H\)-primitive degree can contribute to and cancel the target in (9). No conclusion about their scalar projections is made.

## Scope

The low-rank pair quadrics and the restricted coefficient slice create the four universal cycles (2), but their base-column block is uniformly nondegenerate. They therefore do not furnish a forced common column kernel. Any remaining kernel must involve the orthogonal complement in (7), whose full sector equations are not settled here.
