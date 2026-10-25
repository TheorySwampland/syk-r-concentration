# Parity after enlarging the endpoint carrier

Date: 2026-10-25. Author: Lacia research team.

Status: a new representation-parity obstruction beyond the previously treated carrier range, awaiting independent review. It excludes a uniformly bounded endpoint nullity for the one-body family with carrier dimension \(q+4\). It leaves a sparse sequence of interaction orders outside this parity argument and constructs no coefficient on that sequence.

The unit entry was reread in full before this exploration. No finite exterior instance, enumeration, numerical rank calculation, or review of a completed result is used.

## Statement

Let \(q=2s+1\ge5\), and write

\[
R=H\oplus U,
\qquad \dim H=2h=2q-8,
\qquad \dim U=d=q+4=2s+5.
\]

Let \(x\in\Lambda^2H\) be symplectic and allow every actual coefficient

\[
\eta\in\bigl(\mathbb C[x]\otimes\Lambda U\bigr)^q.
\tag{1}
\]

For each integer \(1\le t\le s-1\) such that \(\binom{s+1}{t}\) is odd, put

\[
p=q-3-2t.
\]

**Theorem.** Every coefficient in (1) satisfies

\[
\boxed{
\dim\ker\!\left[
\eta:\Lambda^{q-2}R\longrightarrow\Lambda^{2q-2}R
\right]
\ge
\dim P_H^p
=\binom{2h}{p}-\binom{2h}{p-2}.
}
\tag{2}
\]

Here \(P_H^p\) is the primitive degree-\(p\) symplectic representation, and a binomial coefficient with negative lower index is zero.

If \(q\ge9\) and \((q+1)/2\) is not a power of two, one can choose \(t\) so that \(p\ge2\), and the bound in (2) grows with \(q\). Thus the entire family (1) cannot have endpoint nullity bounded independently of \(q\).

## Complete primitive component

Set \(k=q-2=h+2\). The coefficient (1) and the endpoint pairing

\[
B_\eta(a,b)=\int_R\eta ab,
\qquad a,b\in\Lambda^kR,
\]

are invariant under \(\operatorname{Sp}(H)\), acting trivially on \(U\). This pairing is alternating because \(k\) is odd.

For \(p=h-j\), the complete source isotypic component of \(P_H^p\) is

\[
P_H^p\otimes M_j,
\qquad
M_j=
\bigoplus_{a=0}^{\min(j,\lfloor(j+2)/2\rfloor)}
x^a\Lambda^{j+2-2a}U.
\tag{3}
\]

Indeed, the primitive string is \(P_H^p,xP_H^p,\ldots,x^jP_H^p\), and total source degree \(h+2\) leaves carrier degree \(j+2-2a\).

Take \(j=2t-1\), so \(p=h-2t+1=q-3-2t\) is even. The primitive representation then has a symmetric invariant form. Its multiplicity form induced by the alternating endpoint pairing is therefore alternating. Formula (3) gives

\[
\dim M_{2t-1}
=\sum_{u=0}^{t}\binom{d}{2u+1}.
\tag{4}
\]

If this number is odd, the multiplicity form has a nonzero radical. The complete isotypic component is orthogonal to all other primitive types, so its radical gives a literal full endpoint kernel of dimension at least \(\dim P_H^p\).

## The parity calculation

Over \(\mathbb F_2\),

\[
(1+z)^{2s+5}=(1+z)(1+z^2)^{s+2}.
\]

Thus

\[
\binom{d}{2u+1}\equiv\binom{s+2}{u}\pmod2.
\]

The partial-binomial identity modulo two gives

\[
\sum_{u=0}^{t}\binom{s+2}{u}
\equiv\binom{s+1}{t}\pmod2,
\tag{5}
\]

as is also seen by dividing the generating function \((1+z)^{s+2}\) by \(1-z=1+z\). Equations (4) and (5) prove (2).

If \(s+1\) is not a power of two, take \(t\) to be the least power of two occurring in its binary expansion. The factorization

\[
(1+z)^{s+1}=
\prod_{a:\,\text{binary digit }a\text{ is }1}(1+z^{2^a})
\quad\text{in }\mathbb F_2[z]
\]

shows that \(\binom{s+1}{t}\) is odd. Since \(s+1\) has another nonzero binary digit, \(s+1\ge3t\). For \(s\ge4\), this choice satisfies \(1\le t\le s-2\), so \(2\le p\le h-1\).

The primitive dimension in (2) is unbounded in this range. For example,

\[
\binom{2h}{p}-\binom{2h}{p-2}
=\binom{2h}{p}
\frac{2(h-p+1)(2h+1)}{(2h-p+2)(2h-p+1)}
\ge\frac{\binom{2h}{2}}{h+1}
\ge h.
\tag{6}
\]

Hence the stated choice gives nullity at least \(q-4\).

## The remaining sequence

If \(s+1\) is a power of two, every \(\binom{s+1}{t}\) with \(1\le t\le s-1\) is even. Thus all alternating multiplicity spaces in (3) have even dimension, and this particular parity obstruction vanishes.

Equivalently, the remaining orders are \(q=2^{a+1}-1\). No maximal-rank assertion for the actual multiplicity maps is made at those orders. Absence of a parity defect does not prove invertibility, and no uniform bounded-nullity construction follows from it.
