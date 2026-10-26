# A lower height bound for the quadratic plane symbol

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform exponential lower bound for the full actual scalar equation system, an exact rank-stratum formula for its height, and exclusions of small-support and low-border-rank coefficient strata from its largest component. Exact height remains open.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Statement

Use the [quadratic plane factorization](symplectic-quadratic-plane-height-obstruction.md):

\[
p=2m+1,\quad m\ge2,\qquad
H=\langle e,f\rangle\oplus H',
\quad \dim H'=6m+2,
\]

\[
z=ef,\qquad \omega=z+\omega',
\qquad a=z\omega^{m-1},
\qquad X=\Lambda^pH.
\]

The full actual coefficient zero set is

\[
Z_a=\{\beta:S_\beta(a,b)=0\text{ for every }b\in\Lambda^{p-1}H\}.
\]

The cited factorization gives independent linear coordinates

\[
(P,A)\in V\oplus E=X,
\qquad V=P_{H'}^p,
\]

\[
E=\omega'\Lambda^{p-2}H'
\oplus e\Lambda^{p-1}H'
\oplus f\Lambda^{p-1}H'
\oplus z\Lambda^{p-2}H',
\]

in which the entire scalar equation system is precisely

\[
\omega AP=0.
\tag{1}
\]

Put

\[
\rho=\dim V
=\binom{6m+2}{2m+1}-\binom{6m+2}{2m-1}.
\]

For \(s,j\ge0\), define

\[
r_{s,j}(m)=
\sum_{k=0}^{2m}
\binom{2m+1}{j-k}
\min\left\{\binom{2m}{k},\binom{2m}{k+2s}\right\},
\tag{2}
\]

where binomial coefficients outside their usual range are zero, and set

\[
R_m=3r_{1,2m}(m)+r_{2,2m-1}(m).
\tag{3}
\]

**Theorem.** The actual full height satisfies

\[
\boxed{
\min(\rho,R_m)\le
\operatorname{codim}_X Z_a
\le\rho.
}
\tag{4}
\]

In particular,

\[
\boxed{
\operatorname{codim}_X Z_a
\ge\binom{4m+1}{2m}.
}
\tag{5}
\]

The lower estimate is of order \(16^m/\sqrt m\). It concerns all scalar equations for the fixed symbol \(a\), not mixed vector-annihilation equations or an independently chosen family of quadrics.

For \(m\ge3\), the part of \(Z_a\) with nonzero \(P\) supported on a subspace of dimension at most \(4m+1\) has codimension strictly greater than \(\rho\). Therefore a component as large as, or larger than, the known component candidate \(\{P=0\}\) cannot have such a nonzero primitive coefficient at its generic point.

## Four independent exterior maps

Let \(L'=\omega'\wedge-\), and write

\[
A=L'\gamma+eu+fv+z\delta,
\qquad
\gamma,\delta\in\Lambda^{p-2}H',
\quad u,v\in\Lambda^{p-1}H'.
\]

Then

\[
\omega AP
=(L')^2\gamma P
+eL'uP+fL'vP+zL'(\gamma+\delta)P.
\tag{6}
\]

Replace \(\delta\) by the independent coordinate \(\gamma+\delta\). The four output components in (6), distinguished by their \(e,f\)-content, are independent. Thus, for fixed \(P\), the linear map

\[
T_P:E\longrightarrow\Lambda^{2p+2}H,
\qquad A\longmapsto\omega AP,
\]

has rank

\[
\begin{aligned}
\operatorname{rank}T_P
={}&\operatorname{rank}\bigl((L')^2P\wedge-:
\Lambda^{p-2}H'\to\Lambda^{2p+2}H'\bigr)\\
&+2\operatorname{rank}\bigl(L'P\wedge-:
\Lambda^{p-1}H'\to\Lambda^{2p+1}H'\bigr)\\
&+\operatorname{rank}\bigl(L'P\wedge-:
\Lambda^{p-2}H'\to\Lambda^{2p}H'\bigr).
\end{aligned}
\tag{7}
\]

The parameter module \(V=P_{H'}^p\) is irreducible for \(\operatorname{Sp}(H')\), and the map \(P\mapsto T_P\) is equivariant. The projective orbit closure of each nonzero \(P\) contains the highest-weight line

\[
P_0=e_1\cdots e_p.
\]

The rank cannot increase in this degeneration. Consequently,

\[
\operatorname{rank}T_P\ge\operatorname{rank}T_{P_0}
\qquad(P\ne0).
\tag{8}
\]

## Exact minimum rank

For the highest-weight form \(P_0\), split

\[
H'=U\oplus F\oplus W,
\qquad
U=\langle e_1,\ldots,e_p\rangle,
\qquad F=\langle f_1,\ldots,f_p\rangle,
\]

where \(W\) is symplectic of dimension \(2m\). Thus \(\dim F=p=2m+1\). Exterior multiplication by \(P_0\) factors through the quotient \(F\oplus W\), and the image of \(\omega'\) in that quotient is exactly \(\omega_W\).

The rank of \((L')^sP_0\wedge-\) on degree \(j\) is therefore the rank of

\[
L_W^s:\Lambda^j(F\oplus W)\longrightarrow
\Lambda^{j+2s}(F\oplus W).
\]

Decompose by the \(W\)-degree \(k\). Symplectic Lefschetz gives maximal rank on each map

\[
L_W^s:\Lambda^kW\longrightarrow\Lambda^{k+2s}W.
\]

Its rank is the minimum of the two binomial dimensions, proving formula (2).

Perfect exterior pairing on \(F\oplus W\), whose dimension is \(4m+1\), identifies the transpose of \(L_W\) in degree \(2m\) with \(L_W\) in degree \(2m-1\). Hence

\[
r_{1,2m-1}(m)=r_{1,2m}(m).
\tag{9}
\]

Equations (7)–(9) prove

\[
\boxed{
\min_{0\ne P\in V}\operatorname{rank}T_P
=\operatorname{rank}T_{P_0}=R_m.
}
\tag{10}
\]

This is an exact minimum over all primitive coefficients, not only decomposable ones. It does not classify the locus on which that minimum is attained.

## Height from the bilinear fiber

Let \(e_E=\dim E\). Over \(P=0\), the whole \(E\)-fiber solves (1). Over any nonzero \(P\), the fiber has dimension

\[
e_E-\operatorname{rank}T_P\le e_E-R_m.
\]

Therefore

\[
\dim Z_a\le
\max(e_E,\rho+e_E-R_m),
\]

which proves the lower bound in (4). The upper bound is supplied by \(\{P=0\}\).

There is also an exact rank-stratum expression. For every attained positive rank \(r\), let

\[
\Sigma_r=\{P\in V\setminus\{0\}:\operatorname{rank}T_P=r\}.
\]

The kernel fibers form a vector bundle on each such locally closed rank stratum. Taking their dimensions gives

\[
\boxed{
\operatorname{codim}_X Z_a
=\min\left(
\rho,\quad
\min_{\Sigma_r\ne\varnothing}
\bigl(\rho-\dim\Sigma_r+r\bigr)
\right).
}
\tag{11}
\]

Thus exact height \(\rho\) would follow from

\[
\dim\Sigma_r\le r
\qquad\text{for every attained rank }r.
\tag{12}
\]

Only ranks \(r<\rho\) require an additional estimate in (12). The argument uses the separated bilinear variables in (1), and does not lose the factor two that appears in a general gradient-incidence estimate for arbitrary quadrics.

## A closed exponential lower bound

Put

\[
C_m=\binom{4m+1}{2m},
\qquad
w_k=\binom{2m}{k}\binom{2m+1}{2m-k}
=\binom{2m}{k}\binom{2m+1}{k+1}.
\]

Vandermonde's identity gives \(\sum_k w_k=C_m\). For \(k<m\), one has \(w_k\ge w_{2m-k}\), so

\[
\sum_{k<m}w_k\ge\frac{C_m-w_m}{2}.
\tag{13}
\]

Also,

\[
\frac{w_{m-1}+w_{m+1}}{w_m}
=\frac{2m}{m+2}\ge1
\qquad(m\ge2).
\]

Thus \(w_m\le C_m/2\). Lefschetz multiplication \(L_W\) is injective for \(k\le m-1\), while its rank at \(k=m\) is a fraction

\[
\alpha_m=
\frac{\binom{2m}{m+2}}{\binom{2m}{m}}
=\frac{m(m-1)}{(m+1)(m+2)}
\ge\frac16
\]

of the source dimension. Dropping all higher-degree contributions from (2), equations (13) and the central estimate give

\[
\begin{aligned}
r_{1,2m}(m)
&\ge\frac{C_m-w_m}{2}+\frac{w_m}{6}\\
&=\frac{C_m}{2}-\frac{w_m}{3}
\ge\frac{C_m}{3}.
\end{aligned}
\tag{14}
\]

Consequently \(R_m\ge C_m\). On the other hand,

\[
\rho=
\frac{3m+3}{4m+3}\binom{6m+2}{2m+1}
>\frac34\binom{4m+2}{2m+1}
=\frac32 C_m.
\tag{15}
\]

Combining (14)–(15) with (4) proves (5).

For scale, every rank in (2) is bounded by its source dimension. Hence

\[
C_m\le R_m\le
3\binom{4m+1}{2m}+\binom{4m+1}{2m-1}
<4C_m.
\tag{16}
\]

The familiar central-binomial estimate gives \(C_m\) of order \(16^m/\sqrt m\). Thus (10) identifies the exponential scale of the minimum fiber rank as well.

## Small support cannot enlarge the maximal component

Let \(\mathcal B_s\subset V\) be the cone of primitive forms supported on a subspace of \(H'\) of dimension at most \(s\). A projective bundle over \(\operatorname{Gr}(s,H')\) parametrizes all \(p\)-forms with this support bound. Therefore

\[
\dim\mathcal B_s
\le s(6m+2-s)+\binom{s}{p}.
\tag{17}
\]

The incidence over its nonzero part has codimension in \(V\oplus E\) at least

\[
\rho+R_m-\dim\mathcal B_s.
\tag{18}
\]

Take \(s=4m+1\). The right side of (17) is

\[
D_m=(4m+1)(2m+1)+C_m.
\tag{19}
\]

For \(m\ge3\), the single summand \(k=m-2\) in \(r_{2,2m-1}\) gives

\[
\begin{aligned}
r_{2,2m-1}(m)
&\ge
\binom{2m+1}{m+1}\binom{2m}{m-2}\\
&\ge m(2m+1)\cdot2m\\
&>(4m+1)(2m+1).
\end{aligned}
\tag{20}
\]

The middle inequality uses only unimodality of binomial coefficients; the last is \(2m^2>4m+1\). Since \(3r_{1,2m}\ge C_m\), equations (19)–(20) imply

\[
R_m>D_m.
\tag{21}
\]

Thus (18) is strictly greater than \(\rho\). This proves the support assertion after (5). It does not assert that \(\{P=0\}\) is a component, or that every component has codimension \(\rho\); it shows that a component of codimension at most \(\rho\) with nonzero generic \(P\) must have generic support dimension at least \(4m+2\).

## Border rank threshold

The same argument treats exterior border rank. Put

\[
g_m=\dim\operatorname{Gr}(p,H')
=p(6m+2-p)=(2m+1)(4m+1).
\]

The cone of \(p\)-forms of exterior border rank at most \(s\) has dimension at most \(s(g_m+1)\); intersecting with the primitive subspace does not increase that dimension. Therefore, whenever

\[
\boxed{s(g_m+1)<R_m,}
\tag{22}
\]

the part of the bilinear zero set over nonzero primitive coefficients of border rank at most \(s\) has codimension strictly greater than \(\rho\). In particular, every component of codimension at most \(\rho\) whose generic primitive coordinate is nonzero must have generic exterior border rank at least

\[
\left\lceil\frac{R_m}{g_m+1}\right\rceil.
\tag{23}
\]

This is a restriction on the primitive coefficient \(P\) within the fixed plane-symbol equations, not an assertion about the border rank of the moving radical symbol.

## Generic quadratic rank stratum

There is a limited extension to larger quadratic symbol strata. Let

\[
a_\theta=\omega^{m-1}\theta,
\qquad \theta\in\Lambda^2H.
\]

For every \(1\le r\le3m+2\), the projective variety of nonzero bivectors of rank at most \(2r\) is irreducible, and its rank-\(2r\) locus is dense. This follows, for example, from parametrizing it by sums of \(r\) decomposable bivectors. It contains the plane bivector \(z=ef\).

The full equations \(S_\beta(a_\theta,b)=0\) are polynomial in \(\theta,\beta\), and their projective coefficient zero sets form a closed subset of

\[
\mathbb P(\Lambda^2H)\times\mathbb P(X).
\]

Upper semicontinuity of the dimension of these projective fibers implies that the lower bound at \(\theta=z\) persists on a nonempty open neighborhood in each rank-at-most-\(2r\) variety. That neighborhood meets its dense rank-\(2r\) locus. Consequently, for a generic quadratic bivector of each fixed rank \(2r\),

\[
\boxed{
\operatorname{codim}_X
\{\beta:S_\beta(a_\theta,b)=0\ \forall b\}
\ge\min(\rho,R_m)\ge C_m.
}
\tag{24}
\]

This is a generic statement on each rank stratum. It is not a uniform estimate at every point of that stratum, and does not control the exceptional subsets needed for a full symbol-incidence argument.

## Remaining height question

The actual bilinear factorization supplies both the known upper bound \(\rho\) and the new exponential lower bound. Formula (11) identifies the remaining question precisely: a component beating the \(P=0\) dimension requires a rank stratum of nonzero primitive coefficients whose dimension exceeds its multiplication rank.

The support and border-rank estimates remove explicit low-complexity coefficient families from that possibility. They do not estimate all higher-support rank strata, establish exact height \(\rho\), or imply bounded endpoint nullity.
