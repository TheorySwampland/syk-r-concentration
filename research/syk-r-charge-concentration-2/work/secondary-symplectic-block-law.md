# Symplectic block law for the secondary form

Date: 2026-10-25. Author: Lacia.

## Status

This note determines the common radical of each single primitive coefficient family, proves a polarized block-vanishing rule, and gives uniform nonzero witnesses for every allowed diagonal block. A single explicit coefficient also gives a nondegenerate subspace and a symbolic rank lower bound. The bottom block is identified with a primitive-projection Gram form; its underlying multiplication map is generically injective for every odd \(q\ge9\).

These are statements about the actual induced quadratic form after the central inverse. They do not prove generic nondegeneracy. In particular, a family with zero common radical may still have a nonzero radical at every parameter.

The unit entry was read in full. No finite-parameter instance, enumeration, or numerical rank computation is used.

## Decomposition

Let \(p\ge1\), put

\[
q=2p+5,\qquad \dim W=2n=6p+12,
\qquad n=3p+6,
\]

and fix a symplectic bivector \(\omega\). Write \(L\) for multiplication by \(\omega\), \(E^r=\Lambda^rW\), and \(P^r\) for the primitive exterior representation. Each exterior degree has a multiplicity-free Lefschetz decomposition as an \(\operatorname{Sp}(W)\)-representation; the \(P^r\), \(0\le r\le n\), are pairwise nonisomorphic irreducible representations. See, for example, Section 5 of [Donaldson, *Topological Field Theories and formulae of Casson and Meng–Taubes*](https://msp.org/gtm/1999/02/gtm-1999-02-004p.pdf).

Take \(H=\omega^p\). The middle inverse is the literal inverse of

\[
L^p:E^{2p+6}\xrightarrow{\sim}E^{4p+6}.
\tag{1}
\]

The source and effective coefficient space are

\[
A=E^{2p+1}/L^pW
=\bigoplus_{\ell=0}^{p-1}A_\ell,
\qquad A_\ell=L^\ell P^{2p+1-2\ell},
\tag{2}
\]

\[
E^{2p+5}/L^pE^5
=\bigoplus_{i=0}^{p-1}L^iP^{2p+5-2i}.
\tag{3}
\]

The quotient in (3) is valid because the secondary form is unchanged by adding \(H\xi\), \(\xi\in E^5\), as proved in [secondary-kernel-incidence.md](secondary-kernel-incidence.md).

For \(\eta\in E^{2p+5}\), use

\[
T_\eta=(L^p)^{-1}\eta,\qquad
K_\eta=\eta(L^p)^{-1}\eta,
\qquad
b_\eta(c,c')=\int(\eta c)(L^p)^{-1}(\eta c').
\tag{4}
\]

The form \(b_\eta\) is symmetric, its radical is \(\ker K_\eta\), and it descends to \(A\). All inverse operations below occur through (1).

## Polarized vanishing

Write

\[
\eta_i=L^i\theta_i,\qquad
\eta_j=L^j\theta_j,\qquad
c=L^\ell u,\qquad c'=L^{\ell'}v,
\]

with \(u,v,\theta_i,\theta_j\) primitive of their respective odd degrees. Define the polarized coefficient

\[
b_{i,j}(c,c')
=b_{\eta_i+\eta_j}(c,c')-b_{\eta_i}(c,c')-b_{\eta_j}(c,c').
\]

Then

\[
\boxed{
i+j+\ell+\ell'\ge2p-1
\quad\Longrightarrow\quad
b_{i,j}(A_\ell,A_{\ell'})=0.
}
\tag{5}
\]

To prove this, put \(S=i+j+\ell+\ell'\). In the first polarized term, the two arguments of the middle pairing have visible \(L\)-powers \(i+\ell\) and \(j+\ell'\). Their sum is \(S\). If \(S\ge2p-1\), at least one power is at least \(p\). Self-adjointness lets us apply the inverse in (1) to that argument, giving

\[
\int L^{S-p}\theta_i u\theta_j v.
\tag{6}
\]

The second polarized term similarly becomes

\[
\int L^{S-p}\theta_j u\theta_i v.
\tag{7}
\]

Since \(u,\theta_i,\theta_j\) all have odd degree, (6) and (7) have opposite signs. Their sum is zero.

For example, the bottom block \(A_{p-1}=L^{p-1}P^3\) depends only on the square of the primitive coefficient \(\eta_0\). Every polarized term involving a coefficient index \(i\ge1\) vanishes on \(A_{p-1}\times A_{p-1}\).

## Literal radical

Fix one coefficient index \(0\le i\le p-1\), and let

\[
\eta=L^i\theta,\qquad \theta\in P^{2p+5-2i}.
\]

Every source \(c=L^{p-i}z\), \(z\in E^{2i+1}\), satisfies

\[
\eta c=L^p(\theta z),\qquad
T_\eta c=\theta z,\qquad
K_\eta c=L^i\theta^2z=0.
\tag{8}
\]

Consequently the following subspace is in the radical for every \(\theta\):

\[
R_i=
\frac{L^{p-i}E^{2i+1}}{L^pW}
=\bigoplus_{\ell=p-i}^{p-1}A_\ell.
\tag{9}
\]

The sum is empty when \(i=0\). In particular, the coefficient family \(\eta=L^{p-1}\theta_7\) annihilates every source summand except \(A_0=P^{2p+1}\). When \(p\ge2\), that family cannot witness nondegeneracy on all of \(A\).

## Sharp diagonal witness

For a fixed coefficient index \(i\), the diagonal block on \(A_\ell\) is the zero polynomial covariant exactly when

\[
i+\ell\ge p.
\tag{10}
\]

The vanishing direction follows from (8). To prove the converse, assume

\[
s=i+\ell\le p-1,\qquad t=p-s\ge1,
\]

and put

\[
d=2p+5-2i,\qquad r=2p+1-2\ell,\qquad m=d+r-t=n-s.
\]

Choose a Darboux basis \(x_1,y_1,\ldots,x_n,y_n\), with

\[
\omega=\sum_{\nu=1}^n x_\nu y_\nu,\qquad
\int\prod_{\nu=1}^n x_\nu y_\nu=1.
\]

Set

\[
\theta=x_1\cdots x_d+y_1\cdots y_d,
\]

\[
u=y_1\cdots y_t\,x_{d+1}\cdots x_m,\qquad
u'=x_1\cdots x_t\,y_{d+1}\cdots y_m.
\tag{11}
\]

The coefficient \(\theta\) is primitive, and \(u,u'\) are primitive of degree \(r\), because each displayed monomial contains at most one vector from each symplectic pair. Let \(c=L^\ell u\), \(c'=L^\ell u'\).

The opposite coefficient monomial vanishes on each source. The remaining products have \(t\) full pairs and the \(2p+6\) singleton factors

\[
X=x_{t+1}\cdots x_m,\qquad
Y=y_{t+1}\cdots y_m.
\]

The complementary pair set has \(p\) elements: \(t\) fixed pairs and \(s\) unused pairs. Hence

\[
\eta c=\pm\frac{s!}{p!}L^pX,\qquad
\eta c'=\pm\frac{s!}{p!}L^pY.
\tag{12}
\]

Indeed, \(L^s\) fills the \(s\) unused pairs with coefficient \(s!\), whereas \(L^pX\) fills all \(p\) complementary pairs with coefficient \(p!\). Applying the literal inverse (1) now gives

\[
\boxed{
b_{L^i\theta}(L^\ell u,L^\ell u')
=\pm\frac{(s!)^2}{p!}\ne0.
}
\tag{13}
\]

Thus every diagonal block not forced to vanish by (10) is a nonzero quadratic covariant. This statement does not assert that the block is generically invertible.

## Exact common radical

The preceding results determine the radical common to an entire primitive coefficient family:

\[
\boxed{
\bigcap_{\theta\in P^{2p+5-2i}}
\operatorname{rad}(b_{L^i\theta}|_A)
=
R_i
=\bigoplus_{\ell=p-i}^{p-1}A_\ell.
}
\tag{14}
\]

The intersection is \(\operatorname{Sp}(W)\)-stable. By the multiplicity-free irreducible decomposition (2), it is a sum of some of the \(A_\ell\). Equation (8) includes every summand on the right. For each remaining \(\ell\), the witness (13) shows that \(A_\ell\) is not contained in the intersection. This proves equality.

In particular,

\[
\bigcap_{\theta\in P^{2p+5}}
\operatorname{rad}(b_\theta|_A)=0.
\tag{15}
\]

This removes a fixed invariant source subspace as an explanation for generic degeneracy in the primitive coefficient family. It does not exclude a radical that moves with \(\theta\).

## Pointwise rank witness

A single coefficient used in (11) gives a larger nondegenerate subspace. Fix \(i\), put \(d=2p+5-2i\), and split \(W=F\oplus U\), where \(F\) consists of the first \(d\) symplectic pairs. Then

\[
\dim U=2p+4i+2,\qquad
\theta=x_1\cdots x_d+y_1\cdots y_d,\qquad
\eta=L^i\theta.
\tag{16}
\]

For each \(0\le\ell\le p-i-1\), set

\[
s=i+\ell,\qquad
t=p-i-\ell,\qquad
h=p+i-\ell+1.
\]

The primitive representation \(P_U^h\) has Lefschetz length

\[
\tfrac12\dim U-h=s.
\]

For every \(t\)-subset \(I\subseteq\{1,\ldots,d\}\), consider the two source spaces

\[
L^\ell y_I P_U^h,\qquad
L^\ell x_I P_U^h
\quad\subseteq A_\ell.
\tag{17}
\]

These are independent subspaces. For \(u\in P_U^h\), the relation \(L_U^{s+1}u=0\) shows that only the term \(L_I^tL_U^s\) survives when \(L^p\) is applied to \(x_{F\setminus I}u\). Therefore

\[
T_\eta(L^\ell y_Iu)
=\pm\frac{s!}{p!}x_{F\setminus I}u,
\qquad
T_\eta(L^\ell x_Iu)
=\pm\frac{s!}{p!}y_{F\setminus I}u.
\tag{18}
\]

The same-\(x\) and same-\(y\) pairings vanish because two complements \(F\setminus I\) overlap: \(d-2t=5+2\ell>0\). A mixed pairing with different \(I,J\) also vanishes, since the remaining unpaired \(x\) and \(y\) factors cannot be completed by symplectic pairs. For \(I=J\), the mixed pairing is a nonzero signed multiple

\[
\pm\frac{s!}{p!}\int_U L_U^suv.
\tag{19}
\]

The primitive pairing in (19) is nondegenerate. Thus the direct sum of (17) over \(I\) is nondegenerate. The subspaces for distinct \(\ell\) are mutually orthogonal: the fixed form is \(\operatorname{Sp}(U)\)-invariant, while the primitive types \(P_U^h\) are distinct irreducible representations.

We obtain the uniform pointwise rank bound

\[
\boxed{
\operatorname{rank}K_{L^i\theta}
\ge
2\sum_{\ell=0}^{p-i-1}
\binom{2p+5-2i}{p-i-\ell}
\left[
\binom{2p+4i+2}{p+i-\ell+1}
-
\binom{2p+4i+2}{p+i-\ell-1}
\right].
}
\tag{20}
\]

For the requested degree-seven primitive summand, \(i=p-1\), only \(\ell=0\) occurs. The nondegenerate subspace is \(F\otimes P_U^{2p}\subseteq P_W^{2p+1}\), and

\[
\boxed{
\operatorname{rank}K_{L^{p-1}(x_1\cdots x_7+y_1\cdots y_7)}
\ge
14\left[
\binom{6p-2}{2p}
-
\binom{6p-2}{2p-2}
\right].
}
\tag{21}
\]

All constructions are uniform in \(p\). The rank bound concerns an explicit family and its displayed nondegenerate subspace; it is not a full-rank claim on \(A\).

## Bottom primitive Gram form

Assume \(p\ge2\). By (5), the restriction to
\(A_{p-1}=L^{p-1}P^3\) depends only on the primitive coefficient
\(\theta=\eta_0\in P^{2p+5}\). Define

\[
\mathcal A_\theta:P^3\longrightarrow P^{2p+8},
\qquad
\mathcal A_\theta u=\pi_{\mathrm{prim}}(\theta u).
\tag{22}
\]

The target degree is at most \(n\), because \(p\ge2\). Its primitive pairing is

\[
Q_{\mathrm{prim}}(\alpha,\beta)
=\int L^{p-2}\alpha\beta.
\]

It is a nondegenerate symmetric bilinear form. The exact bottom-block identity is

\[
\boxed{
b_\eta(L^{p-1}u,L^{p-1}v)
=-Q_{\mathrm{prim}}(\mathcal A_\theta u,\mathcal A_\theta v).
}
\tag{23}
\]

To prove it, write the Lefschetz decomposition
\(\theta u=\sum_{j\ge0}L^j\alpha_j(u)\), where
\(\alpha_j(u)\in P^{2p+8-2j}\). The primitive term \(\alpha_0(u)\) has Lefschetz length \(p-2\), so \(L^{p-1}\alpha_0(u)=0\). On the remaining terms the actual inverse in (1) gives

\[
(L^p)^{-1}\bigl(L^{p-1}\theta u\bigr)
=\sum_{j\ge1}L^{j-1}\alpha_j(u).
\]

Primitive orthogonality therefore gives

\[
b_\theta(L^{p-1}u,L^{p-1}v)
=\sum_{j\ge1}\int
L^{p-2+2j}\alpha_j(u)\alpha_j(v).
\tag{24}
\]

Since \(\theta\) is odd, \((\theta u)(\theta v)=0\). Multiplying this equality by \(L^{p-2}\) and applying the same primitive orthogonality shows that the sum in (24), with \(j=0\) included, is zero. The omitted term is precisely the right side of (23) with its minus sign.

## Generic injection into the primitive target

**Theorem.** For every \(p\ge2\), equivalently every odd \(q\ge9\), the map \(\mathcal A_\theta\) in (22) is injective for generic \(\theta\in P^q\).

For \(0\ne u\in P^3\), consider the coefficient map
\(F_u:P^q\to P^{q+3}\), \(F_u(\theta)=\pi_{\mathrm{prim}}(\theta u)\).
Its rank is minimized at the highest-weight vector \(u_0=x_1x_2x_3\). Here is a direct justification. Irreducibility of \(P^3\) implies that the span of the orbit of any nonzero \(u\) is all of \(P^3\), so some translate has a nonzero highest-weight coordinate. A regular dominant one-parameter subgroup then degenerates its projective class to \([u_0]\). The rank loci of the equivariant family \(F_u\) are closed and \(\operatorname{Sp}(W)\)-invariant, and rank cannot increase under this degeneration. Thus

\[
\operatorname{rank}F_u\ge\operatorname{rank}F_{u_0}
\qquad(u\ne0).
\tag{25}
\]

Split off the first three symplectic pairs:
\(W=F\oplus U\), with \(\dim F=6\) and
\(M:=\dim U=6p+6\). For every \(\theta\in P_U^q\), the form \(\theta u_0\) is primitive in \(W\), because the contractions on \(F\) and \(U\) both vanish. Multiplication by \(u_0\) is injective on the exterior algebra of \(U\). Therefore (25) gives the uniform bound

\[
\operatorname{rank}F_u\ge R:=\dim P_U^q
=\binom M{2p+5}
\frac{(6p+7)(2p-2)}{(4p+3)(4p+2)}.
\tag{26}
\]

The displayed fraction exceeds \(1/3\) for \(p\ge2\): three times its numerator minus its denominator is
\(20(p-2)^2+66(p-2)+4>0\). Since \(9\le2p+5\le M/2\), binomial unimodality yields

\[
R>\frac13\binom M9\ge\frac13\binom M6.
\tag{27}
\]

For all \(M\ge18\), the elementary product bound

\[
\frac{\binom M6}{\binom{M+6}3}
=
\frac{\prod_{j=0}^{5}(M-j)}
{120(M+6)(M+5)(M+4)}
\ge
\frac{(3/4)(2/3)^2\,15\cdot14\cdot13}{120}
=\frac{91}{12}>3
\tag{28}
\]

follows by bounding the three increasing ratios
\(M/(M+6),(M-1)/(M+5),(M-2)/(M+4)\) and the remaining three factors. Hence \(R>\binom{M+6}3>\dim P_W^3\).

Put \(s_0=\dim P_W^3\). For every \([u]\in\mathbb P(P_W^3)\), the linear condition \(F_u(\theta)=0\) has codimension at least \(R>s_0\) in \(P_W^q\). The corresponding projective incidence therefore satisfies

\[
\dim\{(\theta,[u]):F_u(\theta)=0\}
\le\dim P_W^q-R+s_0-1
<\dim P_W^q.
\tag{29}
\]

Its projection to \(P_W^q\) is closed because the source direction is projective. It is consequently a proper closed subset, proving generic injectivity. All bounds are uniform in \(p\), with no finite-instance rank calculation.

For generic \(\theta\) in this range, the remaining radical of the bottom restriction in (23) is therefore identified with

\[
\operatorname{im}\mathcal A_\theta
\cap
(\operatorname{im}\mathcal A_\theta)^{\perp_{Q_{\mathrm{prim}}}}.
\tag{30}
\]

Injectivity of \(\mathcal A_\theta\) does not force this intersection to vanish. The image can have a degenerate restricted bilinear form inside a nondegenerate ambient space. Thus the theorem removes the primitive-multiplication kernel as a source of bottom-block degeneracy, while the image pairing and the coupling to the other source blocks remain to be controlled. No conclusion of zero leading \(H\)-Hilbert rank is drawn.
