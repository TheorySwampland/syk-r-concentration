# Two-plane division separates the line-kernel escape

Date: 2026-10-22.

Status: exact conditional normal-rank inequality, an exact decomposition of line-kernel growth, and an unconditional obstruction to extending the uniform quotient gap by one more plane. No upper bound for the secondary rank or new RC vanishing is proved. The unit entry was reread in full; no finite parameter example or rank computation was performed.

## Two-plane cone

Let \(q\ge5\) be odd, \(U=W\oplus\mathbb Cx\oplus\mathbb Cy\), \(\dim U=3q+1\), and write

\[
\beta=b+x\gamma+y\delta+xy\epsilon,
\]

where the coefficient degrees on \(W\) are respectively \(q,q-1,q-1,q-2\). Assume

\[
b:\Lambda^{q-1}W\longrightarrow\Lambda^{2q-1}W
\quad\text{is injective}.
\tag{1}
\]

All smaller source degrees are then injective as well. Write \(H_b^j\) for actual cohomology, with the incoming image retained. Define

\[
C_0=\ker\bigl(\gamma:H_b^q\to H_b^{2q-1}\bigr)
\cap\ker\bigl(\delta:H_b^q\to H_b^{2q-1}\bigr).
\tag{2}
\]

For \([p]\in C_0\), there are unique \(u,v\in\Lambda^{q-1}W\) satisfying

\[
bu=\gamma p,\qquad bv=\delta p.
\]

The actual secondary map is

\[
\sigma:C_0\longrightarrow H_b^{2q-2},
\qquad
\sigma([p])=[\gamma v-\delta u+\epsilon p].
\tag{3}
\]

Its displayed representative is a cycle: multiplying by \(b\) gives \(\gamma\delta p-\delta\gamma p=0\). If \(p\) changes by a multiple of \(b\), then \(u,v\) change by the corresponding multiples of \(\gamma,\delta\), and the representative changes by a boundary. Thus (3) is well-defined.

For a degree-\(q\) form

\[
P=p+xu+yv+xyw,
\]

the literal product is

\[
\beta P
=bp+x(\gamma p-bu)+y(\delta p-bv)
+xy(bw+\gamma v-\delta u+\epsilon p).
\tag{4}
\]

Consequently reduction to \(W\) identifies

\[
\boxed{\qquad H_\beta^q\cong\ker\sigma.\qquad}
\tag{5}
\]

The injectivity in (1) makes the corrections \(u,v,w\) unique whenever they exist. It also makes reduction on the raw degree-\(q\) kernels injective: a cycle whose leading \(\langle x,y\rangle\)-degree is positive would have a nonzero coefficient killed by \(b\) in a degree at most \(q-1\). After quotienting the incoming lines \(\mathbb C\beta\) and \(\mathbb Cb\), the same argument proves (5).

## Actual normal-rank inequality

Choose \(a\in\operatorname{Ann}(\beta)^q\setminus\mathbb C\beta\), and let \(\alpha=a\bmod\langle x,y\rangle\). By the injectivity just noted, \([\alpha]\ne0\) in \(H_b^q\). Define

\[
r_a=\operatorname{rank}\left[
\Lambda^qU\xrightarrow{\ a\ }
\Lambda^{2q}U/\beta\Lambda^qU
\right],
\tag{6}
\]

\[
R_{a,S}=\operatorname{rank}\left[
\Lambda^{q-2}W\xrightarrow{\ \alpha\ }
\Lambda^{2q-2}W/b\Lambda^{q-2}W
\right],
\qquad S=\langle x,y\rangle.
\tag{7}
\]

Then

\[
\boxed{\qquad
r_a\ge R_{a,S}-\operatorname{rank}\sigma.
\qquad}
\tag{8}
\]

To prove it, let \(D_a\subset\Lambda^qU\) be the division domain in (6), of codimension \(r_a\), and put

\[
L_S=\{\eta\in\Lambda^{q-2}W:xy\eta\in D_a\}.
\]

Then \(\operatorname{codim}L_S\le r_a\). For \(\eta\in L_S\), choose an actual primitive \(P\) with

\[
\beta P=a(xy\eta)=xy\alpha\eta.
\]

In (4), the exterior degrees zero and one in \(S\) force \([p]\in C_0\) and determine \(u,v\). The exterior degree two equation gives

\[
[\alpha\eta]=\sigma([p])\in H_b^{2q-2}.
\tag{9}
\]

A different primitive changes \(P\) by a degree-\(q\) cycle of \(\beta\), whose base class lies in \(\ker\sigma\) by (5); it therefore leaves (9) unchanged. The image of the action (7), restricted to \(L_S\), lies in \(\operatorname{im}\sigma\). Hence

\[
R_{a,S}\le\operatorname{codim}L_S+\operatorname{rank}\sigma
\le r_a+\operatorname{rank}\sigma,
\]

proving (8).

At a smooth general point of a coefficient component \(X\) with constant relevant ranks, the conormal inequality gives \(\operatorname{codim}X\ge r_a\). If an established lower action theorem applies to the actual quotient and gives \(R_{a,S}\ge B\), then

\[
\operatorname{codim}X\ge B-\operatorname{rank}\sigma.
\tag{10}
\]

This is conditional on that lower action bound and supplies no upper bound for \(\operatorname{rank}\sigma\).

## Decomposition of the line-kernel growth

Consider lines \(L\subset S\), parameterized by \(\mathbb P^1\). The one-variable quotient \(\beta\bmod L\) has the form

\[
b+z(s\gamma+t\delta)
\]

after choosing quotient coordinates. The \(xy\epsilon\) term vanishes. By the one-variable cone and (1),

\[
H_{\beta\bmod L}^q
\cong\ker M(s,t),
\quad
M(s,t)=s\mu_\gamma+t\mu_\delta:
H_b^q\to H_b^{2q-1}.
\tag{11}
\]

Top-wedge duality in dimension \(3q-1\) identifies the target with \((H_b^q)^*\), up to the determinant line. Since \(q\) is odd and \(\gamma,\delta\) have even degree, these are alternating bilinear forms. Thus (11) is an actual skew pencil on the fixed space \(H_b^q\).

Write

\[
c_0=\dim C_0,\qquad s_0=\operatorname{rank}\sigma,
\qquad \kappa=\min_{[s:t]}\dim\ker M(s,t).
\]

The common kernel \(C_0\) is contained in every pencil kernel, so \(\kappa\ge c_0\). Let

\[
j_L=\dim\ker M(s,t)-\kappa\ge0
\]

be the rank-jump contribution at \(L\). Equations (5) and (11) give the exact identity

\[
\boxed{
\rho_L:=h_{\beta\bmod L}^q-h_\beta^q
=(\kappa-c_0)+s_0+j_L.
}
\tag{12}
\]

The three contributions are distinct: generic kernel directions outside the constant common kernel, common-primary classes removed by the secondary map, and special rank jumps of the pencil. The [line-quotient normal inequality](line-quotient-normal-rank.md) subtracts their sum. The two-plane inequality (8) subtracts only the secondary contribution \(s_0\), at the cost of using the source-degree-\((q-2)\) action (7).

Under the uniform two-plane gap, (1) holds for every \(S\). In particular the space in (11) has the fixed dimension

\[
\dim H_b^q
=\binom{3q-1}{q}-\binom{3q-1}{q-1}-1.
\tag{13}
\]

This follows by dualizing the injection in (1) to obtain the outgoing rank in degree \(q\), and subtracting the incoming line. The fixed dimension does not control the three summands in (12) on the scale needed by the incidence target.

## The uniform gap has a sharp geometric depth limit

For any degree-\(q\) coefficient \(\beta\) on dimension \(3q+1\), it is impossible for **every three-plane quotient** to be injective in degree \(q-1\). This assertion does not require genericity or the two-plane hypothesis.

Over \(\operatorname{Gr}(3,U)\), let \(Q\) be the universal quotient of rank \(3q-2\). Multiplication by the projected \(\beta\) is a square bundle map

\[
\Lambda^{q-1}Q\longrightarrow\Lambda^{2q-1}Q,
\tag{14}
\]

because the two exterior degrees are complementary in rank \(3q-2\). Restrict to a Schubert projective line. There

\[
Q\cong\mathcal O^{3q-3}\oplus\mathcal O(1).
\]

The determinant of (14) is consequently a section of \(\mathcal O(e)\), where

\[
e=\binom{3q-3}{q-1}-\binom{3q-3}{q-2}>0.
\tag{15}
\]

Indeed, the two determinants have degrees \(\binom{3q-3}{2q-2}=\binom{3q-3}{q-1}\) and \(\binom{3q-3}{q-2}\). A section of a positive-degree line bundle on \(\mathbb P^1\) either vanishes identically or has a zero. At such a quotient the square map (14) is not injective.

Equivalently, on the physical dimension \(3q+3\), no coefficient can have the degree-\((q-1)\) gap on every five-plane quotient. Thus the new [uniform four-plane quotient theorem](exterior-rank-stratum-fkn-gap.md#uniform-four-plane-quotient-injection) reaches the maximum possible quotient depth for this fixed injection degree. Extending the same hypothesis by one more plane cannot remove the escape in (12).

## Remaining constraint

The two-plane star calculation gives a stronger conditional normal estimate because it removes the varying-kernel and rank-jump contributions in (12). The secondary rank \(s_0\) can still be large, and no bound sufficient for the outstanding large-kernel incidence range is obtained here. The determinant obstruction rules out one natural attempt to strengthen the quotient hypothesis; it does not rule out finer use of the actual secondary map or of the exterior structure of its common kernel.
