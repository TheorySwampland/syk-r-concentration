# Collective binary-pencil row residual

Date: 2026-10-23. Author: Lacia research team.

Status: an exact capacity obstruction and coefficient-dependent reduction. The odd projection necessarily has collective relations among three independent multipliers, even when every nonzero individual multiplier is injective. The equations below retain the actual principal boundary, the same extension coefficient, and the actual multiplier corrections. They do not establish exclusion of the remaining collective relations.

The unit [entry](../ENTRY.md) was reread in full. No finite parameter instance, enumeration, numerical rank calculation, or substitution of generic matrices is used.

## Setup

Let \(q\ge5\) be odd, set

\[
m=3q-2,
\qquad \dim R=m,
\qquad V=R\oplus\mathbb Cz,
\qquad s=\frac{q-3}{2}.
\]

Choose \(\gamma\in\Lambda^qR\) such that

\[
\Gamma:=m_\gamma:\Lambda^{q-1}R
\xrightarrow{\sim}\Lambda^{2q-1}R
\tag{1}
\]

is an isomorphism. Multiplication by \(\gamma\) is then injective in every degree at most \(q-1\): a nonzero element in a lower degree can be multiplied to a nonzero element of degree \(q-1\), so any lower kernel would give a kernel in (1). Write

\[
H_\gamma^r
=\frac{\ker(m_\gamma:\Lambda^rR\to\Lambda^{r+q}R)}
{\gamma\Lambda^{r-q}R}.
\]

The odd-pencil coefficient theorem supplies choices of \(\gamma\) for which every nonzero binary multiplier \(A_f=f(\overline\omega_0,\overline\omega_1)\), of binary degree \(s\), is injective from \(H_\gamma^q\) to \(H_\gamma^{2q-3}\). The capacity and reduction below apply to any \(\gamma\) satisfying (1); individual multiplier injectivity is used only when excluding coefficient rank one.

## Odd capacity

Top-wedge duality and (1) give

\[
\begin{aligned}
a:=\dim H_\gamma^q
&=\binom mq-\binom m{q-2}-1,\\
b:=\dim H_\gamma^{2q-3}
&=\dim H_\gamma^{q+1}
=\binom m{q+1}-\binom m{q-3}-m.
\end{aligned}
\tag{2}
\]

For the first equality, multiplication by \(\gamma\) in degree \(q\) is surjective, being dual to its injective map in degree \(q-2\), and its incoming image is \(\mathbb C\gamma\). For the second, use duality between cohomological degrees \(2q-3\) and \(q+1\); the outgoing map in degree \(q+1\) is dual to the injective map in degree \(q-3\), and its incoming image has dimension \(m\).

Put \(C=\binom{3q-2}{q}\). The elementary ratios

\[
\frac{\binom m{q-2}}C=\frac{q-1}{2(2q-1)},
\qquad
\frac{\binom m{q+1}}C=\frac{2(q-1)}{q+1},
\qquad
\frac{\binom m{q-3}}C
=\frac{(q-1)(q-2)}{2(2q-1)(2q+1)}
\]

give the exact factorization

\[
\boxed{\displaystyle
3a-b
=\binom{3q-2}{q}
\frac{(3q-1)(q^2+12q+5)}
{2(q+1)(2q-1)(2q+1)}
+3q-5>0.
}
\tag{3}
\]

Every factor is positive for \(q\ge5\). Hence, for any three multipliers, the odd row map

\[
(H_\gamma^q)^3\longrightarrow H_\gamma^{2q-3},
\qquad ([a_i])\longmapsto\sum_{i=1}^3 A_i[a_i]
\tag{4}
\]

has kernel dimension at least (3).

Suppose additionally that \(A_1,A_2,A_3\) are linearly independent and every nonzero element of their span is individually injective on \(H_\gamma^q\). A nonzero tuple of coefficient rank one would have \([a_i]=c_i[a]\), so (4) would give

\[
\left(\sum_i c_iA_i\right)[a]=0,
\]

contradicting that individual injectivity. Therefore every nonzero kernel tuple in (4) has coefficient rank two or three. These are actual cohomological row relations: chosen cycle representatives satisfy \(\sum_iA_i a_i=\gamma b_0\) for an actual \(b_0\in\Lambda^{q-3}R\).

Thus the odd projection alone cannot be a collective row witness. The capacity statement holds for every \(q\ge5\). Independent triples in a binary degree-\(s\) space require \(s\ge2\), and four independent powers require \(s\ge3\); these correspond to \(q\ge7\) and \(q\ge9\), respectively. No pairwise zero-product assertion about the unavoidable tuples follows from dimension alone.

For two projected columns, the same ratios give

\[
b-2a
=C\frac{3q^3-28q^2-3q+4}{2(q+1)(2q-1)(2q+1)}-3q+4.
\]

This is negative throughout \(5\le q\le9\). Indeed, writing \(q=9-r\), with \(0\le r\le4\), the numerator is

\[
-104-r(222-53r+3r^2)<0,
\]

because \(222-53r\ge10\). Thus an odd pair row cannot be injective in that range, regardless of the choice of its actual multipliers.

The difference is strictly positive for every \(q\ge11\). Put \(P=3q^3-28q^2-3q+4\), \(D=2(q+1)(2q-1)(2q+1)\), and \(r=q-11\). Then

\[
24P-D=2(32r^3+716r^2+4101r+1116)>0,
\]

so \(P/D>1/24\). Since \(m=3q-2\ge31\) and \(3\le q\le m/2\),

\[
C\ge\binom m3
=\frac{m(m-1)(m-2)}6
>24(m-2)=24(3q-4).
\]

Consequently \(b-2a>C/24-(3q-4)>0\). The pair-row problem is therefore dimensionally possible for odd \(q\ge11\); this calculation supplies no actual pair-row injection by itself.

## Canonical source lift

Fix arbitrary actual coefficients

\[
\beta=\gamma+z\delta,
\qquad \delta\in\Lambda^{q-1}R,
\qquad
D_i=A_i+zC_i,
\]

where \(A_i\in\Lambda^{q-3}R\) is even and \(C_i\in\Lambda^{q-4}R\) is odd. For a \(\gamma\)-cycle \(a\in\Lambda^qR\), define

\[
T_\delta(a)=\Gamma^{-1}(\delta a),
\qquad
h_\delta(a)=a+zT_\delta(a).
\tag{5}
\]

Since

\[
\beta(a+zu)=\gamma a+z(\delta a-\gamma u),
\]

(5) is a \(\beta\)-cycle. Replacing \(a\) by \(a+t\gamma\) replaces (5) by \(h_\delta(a)+t\beta\). Conversely, every \(\beta\)-cycle of degree \(q\) has this form by (1). Thus projection gives an isomorphism

\[
H_\beta^q\xrightarrow{\sim}H_\gamma^q
\tag{6}
\]

for every \(\delta\), with the explicit inverse (5).

## Actual row residual

Let

\[
K_A=\ker\left[(H_\gamma^q)^r
\xrightarrow{\ (a_i)\mapsto\sum_iA_i a_i\ }
H_\gamma^{2q-3}\right],
\qquad 1\le r\le4.
\]

Choose cycle representatives \(a_i\) of a tuple in \(K_A\). There is a unique actual coefficient \(b_0\in\Lambda^{q-3}R\) satisfying

\[
\sum_i A_i a_i=\gamma b_0,
\tag{7}
\]

because multiplication by \(\gamma\) is injective in degree \(q-3\). Set

\[
\mathcal R_{\delta,C}(a)
=\sum_i A_iT_\delta(a_i)+\sum_iC_i a_i-\delta b_0
\in\Lambda^{2q-4}R.
\tag{8}
\]

This is a \(\gamma\)-cycle. Indeed, the first and last terms cancel after multiplication by \(\gamma\), by (7), and \(\gamma C_i a_i=0\) since \(\gamma a_i=0\).

Writing a possible principal boundary as \(b=b_0+zb_1\), one has

\[
\begin{aligned}
\sum_iD_i h_\delta(a_i)
&=\sum_iA_i a_i
+z\left(\sum_iA_iT_\delta(a_i)+\sum_iC_i a_i\right),\\
\beta(b_0+zb_1)
&=\gamma b_0+z(\delta b_0-\gamma b_1).
\end{aligned}
\]

Consequently the full row relation is equivalent to (7) together with

\[
\mathcal R_{\delta,C}(a)\in\gamma\Lambda^{q-4}R.
\tag{9}
\]

Replacing \(a_i\) by \(a_i+t_i\gamma\) changes \(b_0\) by \(\sum_i t_iA_i\) and changes (8) by \(-\gamma\sum_i t_iC_i\). Hence (8) defines a well-defined linear map

\[
\boxed{\quad
\mathcal O_{\delta,C}:K_A\longrightarrow H_\gamma^{2q-4},
\qquad a\longmapsto[\mathcal R_{\delta,C}(a)].
\quad}
\tag{10}
\]

Under (6), the full collective row kernel is exactly \(\ker\mathcal O_{\delta,C}\). For a fixed tuple, (8) is linear in the same actual coefficients \(\delta,C_1,\ldots,C_r\); there is no independent boundary or independently varying target for each column.

For actual powers in a fixed lifted pencil, write

\[
\omega_\nu=\overline\omega_\nu+z\alpha_\nu,
\qquad
Q_i=a_i^{\mathrm{par}}\omega_0+b_i^{\mathrm{par}}\omega_1,
\qquad D_i=Q_i^s.
\]

Then the corrections in (8) are specifically

\[
A_i=\overline Q_i^s,
\qquad
C_i=s(a_i^{\mathrm{par}}\alpha_0+b_i^{\mathrm{par}}\alpha_1)
\overline Q_i^{s-1}.
\tag{11}
\]

They are constrained by the same two pencil corrections \(\alpha_0,\alpha_1\).

## Product commutator

Put \(B=\Lambda^{q-1}R\). For each \(q\)-form \(a\), define the actual wedge-and-division operator

\[
K_a=\Gamma^{-1}\circ m_a:B\longrightarrow B.
\tag{12}
\]

In particular, \(K_\gamma=1\) and \(T_\delta(a)=K_a\delta\). The symmetric nondegenerate form

\[
\langle x,y\rangle_\gamma
=\operatorname{top}(\gamma xy)
\]

makes every \(K_a\) self-adjoint, since \(\langle K_ax,y\rangle_\gamma=\operatorname{top}(axy)=\langle x,K_ay\rangle_\gamma\).

For two \(\gamma\)-cycles \(a,b\), direct multiplication gives

\[
h_\delta(a)h_\delta(b)
=ab+z\bigl((K_a\delta)b-a(K_b\delta)\bigr).
\]

Applying \(\Gamma^{-1}\) to the coefficient of \(z\) gives the exact commutator identity

\[
\Gamma^{-1}\bigl((K_a\delta)b-a(K_b\delta)\bigr)
=[K_b,K_a]\delta.
\tag{13}
\]

Therefore the pairwise zero-product condition upstairs is precisely

\[
\boxed{\qquad
a_i a_j=0,
\qquad [K_{a_j},K_{a_i}]\delta=0
\quad\text{for every }i<j.
\qquad}
\tag{14}
\]

Both conditions are independent of the representatives modulo \(\mathbb C\gamma\): products with \(\gamma\) vanish on cycles, and adding a scalar multiple of the identity to \(K_a\) does not change its commutators.

There is also a useful compatibility of the two residuals. Under (7) and (14), the actual form in (8) satisfies

\[
\mathcal R_{\delta,C}(a)a_j=0
\qquad\text{for every }j.
\tag{15}
\]

Indeed, the product terms involving \(C_i\) vanish, and (14) changes \(\sum_iA_i(K_{a_i}\delta)a_j\) into \((\sum_iA_i a_i)K_{a_j}\delta=\gamma b_0K_{a_j}\delta=\delta b_0a_j\), which cancels the last term of (8).

## Contraction gauge

Let \(v\in R^*\) and take \(\delta=\iota_v\gamma\). Contracting \(\gamma a=0\) gives

\[
\gamma\iota_va=(\iota_v\gamma)a,
\qquad K_a\delta=\iota_va.
\tag{16}
\]

Thus

\[
\Gamma[K_b,K_a]\delta=\iota_v(ab).
\]

Every quotient zero-product plane survives these contraction directions in (14). They are coordinate gauge: the exterior algebra automorphism \(1+z\iota_v\) sends \(\gamma\) to \(\gamma+z\iota_v\gamma\).

Contracting the actual row identity (7) also gives

\[
\mathcal O_{\iota_v\gamma,C}(a)
=\left[\sum_i(C_i-\iota_vA_i)a_i\right]
\in H_\gamma^{2q-4}.
\tag{17}
\]

If the multipliers are changed by the same coordinate gauge, so \(C_i=\iota_vA_i\), every projected row relation and every projected pairwise zero product persist upstairs. Thus variation of this type supplies no collective exclusion.

## Remaining map

For fixed actual pencil powers, the unresolved question is whether one can choose \(\gamma,\delta\) so that the simultaneous system

\[
a\in K_A\setminus\{0\},
\qquad
\mathcal O_{\delta,C}(a)=0,
\qquad
a_i a_j=0,
\qquad
[K_{a_j},K_{a_i}]\delta=0
\]

has no tuple of coefficient rank two, three, or four. The capacity obstruction shows that \(K_A\) itself cannot be removed by the odd projection once three independent columns are present. Equations (8), (11), and (14) identify the additional information supplied by the full coefficient and its actual pencil lift.

## Osculating power span

Assume \(s\ge3\), let \(X,Y\) be two actual pencil generators, and choose four distinct scalars \(a_1,\ldots,a_4\). For \(0\le j\le3\), choose constants \(c_{ji}\) satisfying

\[
\sum_{i=1}^4c_{ji}a_i^k=\delta_{jk}
\qquad(0\le k\le3).
\]

They exist by the Vandermonde determinant. Define, for \(t\ne0\),

\[
E_j(t)=\frac1{\binom{s}{j}t^j}
\sum_{i=1}^4c_{ji}(X+ta_iY)^s.
\tag{18}
\]

The binomial expansion gives

\[
E_j(t)=X^{s-j}Y^j+
\sum_{k=4}^s
\frac{\binom{s}{k}}{\binom{s}{j}}
t^{k-j}\left(\sum_i c_{ji}a_i^k\right)X^{s-k}Y^k.
\]

Thus the four-dimensional power span has the Grassmannian limit

\[
\left\langle X^s,X^{s-1}Y,X^{s-2}Y^2,X^{s-3}Y^3\right\rangle.
\tag{19}
\]

The four limiting multipliers are independent by the ambient binary theorem. For \(s=3\), the sum in (18) is empty and the four-dimensional span is already the whole binary cubic space.

On an odd Kronecker pencil, or an even everywhere-singular pencil with corank constantly two, the actual action \(\rho(g_t)\), \(g_t(x)=x,g_t(y)=ty\), implements \(X\mapsto X,Y\mapsto tY\). Apply this exterior algebra automorphism to the coefficient, source representatives, and principal boundary simultaneously. Then make the invertible column change (18), and its inverse-transpose change on the source tuple. For every \(t\ne0\), these operations preserve the literal row equation, all cycle equations, and every pairwise zero product. They also preserve the source coefficient rank for \(t\ne0\).

This statement does not preserve that rank at \(t=0\): a limiting tuple may have lower rank or enter the boundary space. Nor does a regular even pencil in general carry this parameter action. Formula (18) still defines a formal span degeneration there, but it is not an equivalence of the fixed regular-pencil problem via an ambient change of basis.

## Adjacent polynomial syzygy

There is a concrete exclusion for the entire adjacent polynomial-syzygy module. Let \(\mathcal E=\Lambda W\), let \(X,Y\in\mathcal E^2\), and let \(\beta\in\mathcal E^q\). For any \(r\ge1\), define

\[
\begin{aligned}
\mathcal K_r:(\mathcal E^{q-2})^r&\longrightarrow(\mathcal E^q)^{r+1},\\
(c_0,\ldots,c_{r-1})&\longmapsto
(Yc_0,\,-Xc_0+Yc_1,\,\ldots,\,-Xc_{r-2}+Yc_{r-1},\,-Xc_{r-1}).
\end{aligned}
\tag{20}
\]

The evident endpoint interpretation applies when \(r=1\). If

\[
\beta Y:\mathcal E^{q-2}\longrightarrow\mathcal E^{2q}
\quad\text{is injective},
\]

then

\[
\boxed{\qquad
\operatorname{im}\mathcal K_r\ \cap\
\bigl(\operatorname{Ann}(\beta)^q\bigr)^{r+1}=0.
\qquad}
\tag{21}
\]

Indeed, the cycle equation for the first coordinate gives \(\beta Yc_0=0\), hence \(c_0=0\). The next coordinate then gives \(\beta Yc_1=0\), and successive coordinates give every \(c_i=0\). This argument allows arbitrary \(c_i\), requires no pairwise zero-product condition, and is stronger than excluding a single adjacent Koszul tuple.

When \(\dim W=3q-1\) and \(Y\) is symplectic, the [quadratically divisible-cycle theorem](quadratic-divisible-cycle-exclusion.md#statement) supplies a nonempty coefficient open for this hypothesis. In a fixed regular pencil one can choose a symplectic generator \(Y\). The corresponding odd or everywhere-singular assertion is not supplied by that symplectic theorem and is not assumed here.

## Common-factor homology

For the limiting quartet (19), put

\[
\mathcal C:(\mathcal E^q)^4\longrightarrow\mathcal E^{q+6},
\qquad
\mathcal C(h)=X^3h_0+X^2Yh_1+XY^2h_2+Y^3h_3,
\qquad F=X^{s-3}.
\tag{22}
\]

The actual row in (19) is \(F\mathcal C\), and \(\mathcal C\mathcal K_3=0\) by cancellation. There is an exact sequence of the actual exterior multiplication spaces

\[
\boxed{\quad
0\longrightarrow
\frac{\ker\mathcal C}{\operatorname{im}\mathcal K_3}
\longrightarrow
\frac{\ker(F\mathcal C)}{\operatorname{im}\mathcal K_3}
\xrightarrow{\ \mathcal C\ }
\operatorname{im}\mathcal C\cap\operatorname{Ann}(F)^{q+6}
\longrightarrow0.
\quad}
\tag{23}
\]

The last map is well defined because \(\mathcal C\mathcal K_3=0\). Its kernel is the first displayed quotient, and it is onto by the definition of \(\operatorname{im}\mathcal C\). The first term is the homology of the displayed cubic multiplication complex; it is not assumed to vanish.

Under the hypothesis of (21), projection modulo \(\operatorname{im}\mathcal K_3\) is injective on all literal cycle tuples. Thus every nonzero cycle tuple satisfying the zero row \(F\mathcal C(h)=0\) has a nonzero residual in (23). The adjacent polynomial syzygies have been excluded, while the actual cubic homology and common-factor annihilator image remain.

Equation (23) treats a literal zero row. A principal-boundary equation \(F\mathcal C(h)=\beta b\) with nonzero right side remains additional actual data, governed by (7)–(10) after the odd projection. Neither (21) nor (23) drops this boundary condition or asserts that all exterior row relations are generated by the polynomial adjacent syzygies.

## Odd divisible-cycle parity

The even symplectic hypothesis used in (21) has a genuine obstruction to a direct odd-dimensional analogue. On \(R\) of dimension \(3q-2\), top-degree duality identifies

\[
\gamma Y:\Lambda^{q-2}R\longrightarrow\Lambda^{2q}R
\]

with the square bilinear form

\[
(c,d)\longmapsto\operatorname{top}(\gamma Ycd)
\qquad(c,d\in\Lambda^{q-2}R).
\tag{24}
\]

Since \(q-2\) is odd, (24) is alternating. Therefore this map is necessarily singular whenever \(\binom{3q-2}{q-2}\) is odd, for every choice of \(\gamma\) and \(Y\).

This occurs in the uniform infinite family

\[
q=\frac{2^{2t+1}+1}{3},\qquad t\ge2.
\tag{25}
\]

These are odd integers at least eleven, and \(3q-2=2^{2t+1}-1\). In characteristic two,

\[
(1+x)^{2^{2t+1}-1}=1+x+\cdots+x^{2^{2t+1}-1},
\]

so every binomial coefficient with that upper index is odd. This proves the parity claim without finite-instance computation.

If \(\gamma\) also satisfies (1) and \(Y\) has maximal rank on \(R\), a nonzero kernel element \(c\) in (24) gives a nonzero actual cycle \(Yc\). Ambient Lefschetz injectivity makes \(Yc\ne0\). Its class is not a boundary: if \(Yc=u\gamma\) with \(u\ne0\), multiplying by the odd form \(c\) gives \(\gamma c=0\), contrary to the lower gap. Thus the single-factor odd divisible-cycle exclusion cannot hold throughout (25).

This does not force a common kernel for \(\gamma X\) and \(\gamma Y\), and it is not a counterexample to the two-power row. Paired injection remains a separate question.

## Primitive ambiguity for the odd pair

There is a second obstruction to cancelling the common factor in the osculating pair. Take \(q=2s+3\ge11\), let \(X\) have maximal rank on \(R\), and split

\[
R=H\oplus\mathbb Cz,
\qquad \dim H=6s+6,
\]

with \(X\) symplectic on \(H\). Put \(E=X^{s-1}\). Symplectic Lefschetz theory gives the exact sequence

\[
\boxed{\qquad
0\longrightarrow\mathcal P_H^{q+2}
\longrightarrow\Lambda^{q+2}R
\xrightarrow{\ E\ }\Lambda^{2q-3}R
\longrightarrow0,
\qquad}
\tag{26}
\]

where \(\mathcal P_H^{q+2}\) is the primitive subspace in degree \(q+2\) on \(H\). Indeed, on the summand without \(z\), multiplication by \(X^{s-1}\) is surjective and kills precisely that primitive summand. On the summand containing \(z\), it is the middle Lefschetz isomorphism from degree \(q+1\) to degree \(2q-4\) on \(H\).

The actual osculating-pair equation is

\[
X^{s-1}(Xa+Yb)=\gamma c,
\qquad
\gamma a=\gamma b=0,
\qquad c\in\Lambda^{q-3}R.
\tag{27}
\]

By (26), every ambient right side \(\gamma c\) has a preimage under \(X^{s-1}\), and the full preimage is an affine translate of \(\mathcal P_H^{q+2}\). Consequently, divisibility of the right side by \(X^{s-1}\) alone imposes no restriction on \(c\), and does not imply divisibility of \(c\) by that factor. The actual restriction in (27) is that the preimage must lie in \(X\operatorname{Ann}(\gamma)^q+Y\operatorname{Ann}(\gamma)^q\), with the same cycle representatives and the same boundary coefficient. Neither this primitive ambiguity nor the parity obstruction resolves that paired condition.
