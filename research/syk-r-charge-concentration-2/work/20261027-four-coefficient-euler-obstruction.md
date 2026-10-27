# Four-coefficient Euler obstruction

Date: 2026-10-27. Author: Lacia research team.

Status: an exact Hilbert-series consequence and an obstruction to full Koszul exactness, awaiting independent review. This result does not refute levelness of the four-coefficient quotient.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. The only coefficient-rank input is the established four-block form of the one-deletion top injection and its lower-degree descent. No finite exterior instance, enumeration, or numerical rank computation is used.

## Quotient and Hilbert function

Let

\[
q=2s+3\ge7,\qquad M=\dim U=3q-5,\qquad
E=\Lambda U,\qquad D=L^s,
\]

where \(L\) is symplectic. Set

\[
F=E/(D),\qquad R=F/(a,b,c,d),\qquad
\deg(a,b,c,d)=(q-2,q-1,q-1,q),
\qquad t=2q-5.
\]

On the established generic four-coefficient open, the [top injection](20261027-forced-socle-in-deleted-joint-quotient.md#the-existing-top-injection) is

\[
F_{q-3}\oplus F_{q-4}^{\oplus2}\oplus F_{q-5}
\hookrightarrow F_t.
\tag{1}
\]

Its lower-degree descent follows by multiplying a lower relation to degree \(t\). The first coefficient shadow is confined to the scalar \(D\) line and the other shadows vanish; the exterior shadow bound removes every lower relation. In the displayed source degrees, \(F_j=E_j\) except that \(F_{q-3}=E_{q-3}/\mathbb CD\).

Thus, with binomial coefficients of negative lower index interpreted as zero,

\[
\boxed{\quad
\dim R_j=
\binom Mj-\binom M{j-q+3}-\binom M{j-q+2}
-2\binom M{j-q+1}-\binom M{j-q}
+\mathbf1_{j=t}
\quad(0\le j\le t),
\quad}
\tag{2}
\]

and \(R_j=0\) above \(t\). The endpoint correction retains the single scalar \(D\) relation in the first source of (1).

For clarity, the target in (1) has dimension

\[
\dim F_t=\binom Mq-\binom M{q-2}.
\]

If \(A=\binom{M+2}{q-3}\), its source has dimension \(A-1\), while

\[
\dim F_t=
\left(2+\frac{2q(q-5)}{3(q-1)(q-2)}\right)A>2A.
\tag{3}
\]

Consequently, top surjectivity is impossible for this specified quotient, independently of the coefficients. This dimension comparison concerns \(U\) of dimension \(3q-5\); it must not be confused with a further vector deletion.

## Positive Euler characteristic

Define \(\chi(R)=\sum_j(-1)^j\dim R_j\). The identity

\[
\sum_{j=0}^{r}(-1)^j\binom Mj=(-1)^r\binom{M-1}{r}
\]

applied to (2), using that \(t\) is odd, gives

\[
\chi(R)=-\left[
\binom{3q-6}{q-1}-\binom{3q-6}{q-2}
-\binom{3q-6}{q-3}-2\binom{3q-6}{q-4}
-\binom{3q-6}{q-5}+1
\right].
\tag{4}
\]

Put \(B=\binom{3q-6}{q-3}\). Direct cancellation of consecutive binomial ratios gives

\[
\binom{3q-6}{q-1}-\binom{3q-6}{q-2}
-B-2\binom{3q-6}{q-4}
=-\frac{B}{q-2}.
\]

Therefore

\[
\boxed{\qquad
\chi(R)=
\frac{\binom{3q-6}{q-3}}{q-2}
+\binom{3q-6}{q-5}-1>0.
\qquad}
\tag{5}
\]

Positivity is uniform: \(1\le q-3<3q-6\) gives \(\binom{3q-6}{q-3}\ge3q-6>q-2\), and the second binomial is positive. No individual parameter value is used.

## Forced interior homology

For any vector \(u\in U\), consider the finite complex \((R,u\wedge-)\), and write its homology in exterior degree \(j\) as \(H_u^j(R)\). Euler characteristic is invariant under passage to homology, so

\[
\sum_{j\text{ even}}\dim H_u^j(R)
-\sum_{j\text{ odd}}\dim H_u^j(R)=\chi(R)>0.
\tag{6}
\]

All even degrees are strictly below the odd top \(t\). Hence

\[
\boxed{\qquad
\sum_{\substack{j<t\\j\text{ even}}}\dim H_u^j(R)
\ge\chi(R)>0.
\qquad}
\tag{7}
\]

This also holds for the generic vector over the fraction field of \(S=\operatorname{Sym}(U^*)\). Therefore the universal-vector complex \((S\otimes R,v\wedge-)\) cannot be exact in every exterior degree below \(t\). Such exactness would survive localization and would instead imply \(\chi(R)=-\dim H_v^t(R)\le0\).

By exterior Frobenius duality, the common annihilator \(J=\operatorname{Ann}_E(D,a,b,c,d)\) consequently cannot have a full \(q\)-linear resolution. This rules out extending the earlier full Koszul-exactness mechanism to the four-coefficient quotient.

## Remaining level question

Equation (7) does not imply a socle below degree \(t\): homology for one vector differs from simultaneous annihilation by every vector. It also does not refute generation of \(J\) in degree \(q\). Thus the possibility that \(R\) is level in degree \(t\) remains open.

That level statement would still be useful. In the [quotient by the contraction image](20261027-symplectic-contraction-penultimate-module.md), the generic-vector fiber is \(R\otimes\Lambda(f)\). In exterior degree \(T=t+1\), the contraction image vanishes: contraction lowers exterior degree, while its source ideal vanishes above \(T\). More directly, after deleting the fixed vector, the original target already equals \(fR_t\), since its coefficient ideal in degree \(T\) is \(f(aF_{q-3}+bF_{q-4}+cF_{q-4}+dF_{q-5})\).

An actual potential evaluates to a pure form \(g\in\operatorname{Ann}(D)_q\). Its fixed-vector normal products therefore vanish exactly when

\[
E_{q-5}g\subseteq(D,a,b,c,d)_t,
\quad\text{equivalently}\quad
g\,\operatorname{Ann}_E(D,a,b,c,d)_q=0.
\tag{8}
\]

Indeed, the tests containing \(f\) give the first condition, while the tests entirely in \(U\) lie above the top of \(F\). The second condition is exterior Frobenius duality, since \(M-t=q\). Global normal vanishing implies this fixed-vector condition; no converse about global polynomial classes is needed here.

Levelness would force \([g]=0\) in \(R_q\), and the [primitive separation theorem](20261027-primitive-separation-and-contraction-exclusion.md) would then force \(g=0\). The Euler obstruction leaves this conditional detection route unresolved while excluding full linearity as its justification.
