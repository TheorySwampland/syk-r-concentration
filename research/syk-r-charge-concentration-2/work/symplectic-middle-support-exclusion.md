# Support exclusion for the middle primitive parameter

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform quadratic-incidence deduction, not independently reviewed. The theorem excludes a substantial geometric stratum from every symplectic middle kernel of a generic coefficient. It does not prove that the extra kernel vanishes or establish RC.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior-complex instance, enumeration, or numerical rank certificate was used. This note continues the actual middle operator in [the Lefschetz-center note](cohomology-lefschetz-center.md), retaining its coefficient dependence throughout.

## Statement

Let \(q\ge5\) be odd, let \(\dim W=m=3q-1\), and put

\[
r=q-2,\qquad s=\frac{q-3}{2},\qquad D=\omega^s
\]

for a symplectic two-form \(\omega\). The ambient map \(D:\Lambda^{q+1}W\to\Lambda^{2q-2}W\) is an isomorphism. Define

\[
S_{\beta,\omega}(b)=\beta D^{-1}(\beta b),
\qquad b\in\Lambda^rW.
\tag{1}
\]

The support dimension of a form is the least dimension of a subspace whose exterior algebra contains it.

**Theorem.** For every odd \(q\ge9\), there is a nonempty Zariski open set of \(\beta\in\Lambda^qW\) such that, for every symplectic \(\omega\),

\[
\boxed{\quad
0\ne b\in\ker S_{\beta,\omega}
\quad\Longrightarrow\quad
\dim\operatorname{supp}(b)\ge\frac{3q-5}{2}.
\quad}
\tag{2}
\]

This applies to all representatives of a nonzero class in \(\ker S_{\beta,\omega}/DW\), including after adding an arbitrary element of \(DW\). The open set can be intersected with the lower-gap and almost-Lefschetz opens, so the conclusion applies to the primitive parameters of the remaining lower-centered cohomology strings.

There is also a stronger asymptotic threshold: for all sufficiently large odd \(q\), one generic coefficient open satisfies, for every symplectic \(\omega\),

\[
\boxed{\quad
0\ne b\in\ker S_{\beta,\omega}
\quad\Longrightarrow\quad
\dim\operatorname{supp}(b)>\left\lfloor\frac{25q}{16}\right\rfloor.
\quad}
\tag{2a}
\]

The explicit range \(q\ge9\) pertains to (2); no explicit onset is claimed for the stronger threshold (2a).

The proof is a coefficient-fiber argument. For a fixed parameter \(b\), first fix \(\beta b\); then the second equation in (1) becomes linear in the remaining coefficient directions. A separate dimension bound treats the case where that linear map can have small rank.

## General incidence bound

Fix a subspace \(U\subset W\) of dimension \(d\), where

\[
r\le d\le2q-3,
\]

and a nonzero \(b\in\Lambda^rU\). Set

\[
\begin{aligned}
k&=d-r+1=d-q+3,\\
R(q,d)&=\binom{3q-d-5}{2q-d-3},\\
E(q,d)&=\sum_{j=0}^{3}
\binom d{r+j}\binom{m-d}{3-j},\\
C(q)&=\binom{2q+1}{q}.
\end{aligned}
\tag{3}
\]

A binomial coefficient outside its degree range is zero. The zero locus in coefficient space defined by \(S_{\beta,\omega}(b)=0\) has codimension at least

\[
\boxed{\quad
\kappa(q,d)=\min\{R(q,d),\ C(q)-E(q,d)\}.
\quad}
\tag{4}
\]

This lower bound is uniform in \(U,b,\omega\). A negative right side simply gives no information.

More generally, choose an integer \(1\le h\le r\), put \(u=d-h+1\), and define

\[
\begin{aligned}
R_h(q,d)
&=\sum_{i=k}^{\min(u,q)}
\binom ui\binom{2q-2-u}{q-i},\\
E_h(q,d)
&=\sum_{i=h}^{\min(d,q+1)}
\binom di\binom{m-d}{q+1-i},\\
\kappa_h(q,d)
&=\min\{R_h(q,d),\ C(q)-E_h(q,d)\}.
\end{aligned}
\tag{4a}
\]

The same codimension conclusion holds with \(\kappa_h\) in place of \(\kappa\). Taking \(h=r\) recovers (3) and (4). This free cutoff records the tradeoff between the linear rank on a coefficient fiber and the dimension of the exceptional image.

The projective parameter space of pairs \((U,[b])\) has dimension

\[
g(q,d)=d(m-d)+\binom dr-1.
\tag{5}
\]

Thus the coefficient locus admitting a nonzero middle-kernel parameter of support at most \(d\), for a fixed symplectic form, has codimension at least

\[
\kappa(q,d)-g(q,d).
\tag{6}
\]

Allowing every symplectic form reduces this bound by at most

\[
d_\omega=\binom m2-1.
\tag{7}
\]

Whenever \(\kappa(q,d)>g(q,d)+d_\omega\), a common nonempty coefficient open excludes all such parameters for every symplectic form. The same applies to each \(\kappa_h(q,d)\).

## Linear rank on a coefficient fiber

Let \(I_k(U)\) denote the exterior subspace consisting of forms with at least \(k\) factors from \(U\). Since \(b\) already has \(r\) factors from \(U\),

\[
I_k(U)^q\subseteq\operatorname{Ann}(b)^q.
\tag{8}
\]

Suppose \(a\in\Lambda^{q+1}W\) does not belong to \(I_r(U)^{q+1}\). Then

\[
\operatorname{rank}\bigl(
\operatorname{Ann}(b)^q\xrightarrow{\,a\,}\Lambda^{2q+1}W
\bigr)\ge R(q,d).
\tag{9}
\]

To prove this, choose a complement to \(U\) and take the least \(U\)-degree \(h<r\) occurring in \(a\). Scaling \(U\), followed by diagonal changes of basis in \(U\) and its complement, gives a projective degeneration of \(a\) to a degree-\((q+1)\) exterior monomial having exactly \(h\) factors from \(U\). The source \(I_k(U)^q\) is preserved throughout these changes of basis. Multiplication rank can only decrease in the limit.

At least \(d-h\ge k\) basis vectors of \(U\) are absent from this monomial. Fix \(k\) of them. Wedge their volume with every degree-\((q-k)\) monomial supported outside these vectors and the support of \(a\). These source monomials lie in \(I_k(U)^q\), and their products with \(a\) are distinct nonzero monomials. Their number is

\[
\binom{m-(q+1)-k}{q-k}=R(q,d),
\]

which proves (9).

Now consider the linear map

\[
\pi_b:\Lambda^qW\longrightarrow\Lambda^{2q-2}W,
\qquad \beta\longmapsto\beta b,
\]

and write \(r_b=\operatorname{rank}\pi_b\). Every nonzero \(r\)-form degenerates projectively to an exterior monomial. Hence

\[
r_b\ge\binom{m-r}{q}=C(q).
\tag{10}
\]

Fix \(x\in\operatorname{im}\pi_b\), and put \(a=D^{-1}x\). The coefficient fiber over \(x\) is an affine translate of \(\operatorname{Ann}(b)^q\), of dimension \(\dim\Lambda^qW-r_b\). On this fiber, the equation \(S_{\beta,\omega}(b)=0\) is exactly the affine-linear equation

\[
\beta a=0.
\tag{11}
\]

If \(a\notin I_r(U)^{q+1}\), equation (9) makes the fiber dimension at most \(\dim\Lambda^qW-r_b-R(q,d)\). The allowed \(x\)-space has dimension at most \(r_b\). This part of the bad coefficient locus therefore has codimension at least \(R(q,d)\).

If \(a\in I_r(U)^{q+1}\), the possible \(a\)-space has dimension exactly \(E(q,d)\). Since \(D\) is an isomorphism, the corresponding \(x\)-space has dimension at most \(E(q,d)\). Ignoring (11) only enlarges this exceptional incidence, so its dimension is at most

\[
\dim\Lambda^qW-r_b+E(q,d)
\le\dim\Lambda^qW-C(q)+E(q,d).
\]

The two cases prove (4). This uses the same actual coefficient \(\beta\) in both occurrences of (1); no matrix entry or boundary space has been varied independently.

For (4a), split instead at \(a\in I_h(U)^{q+1}\). Outside this exceptional space, the monomial degeneration leaves at least \(u=d-h+1\) unused vectors of \(U\). Fix \(u\) of them and count every degree-\(q\) source monomial using at least \(k\) of these fixed vectors and otherwise avoiding the support of \(a\). Their independent nonzero products are counted by \(R_h(q,d)\). The exceptional \(a\)-space has dimension \(E_h(q,d)\). The identical coefficient-fiber argument proves the refined bound.

## Uniform support threshold

Write

\[
q=2s+3,\qquad s\ge3,
\]

and choose

\[
d=\frac m2-3=3s+1,
\qquad r=2s+1.
\]

For brevity put

\[
\begin{aligned}
B_s&=\binom{3s+1}{s},\\
R_s&=\binom{3s+3}{s+2},\\
C_s&=\binom{4s+7}{2s+3},\\
P_s&=27s^2+69s+33.
\end{aligned}
\tag{12}
\]

Equations (5) and (7) give

\[
g(q,d)+d_\omega=B_s+P_s.
\tag{13}
\]

We will prove

\[
C_s-E(q,d)>R_s>B_s+P_s.
\tag{14}
\]

The first candidate in (4) will consequently be the smaller one, and the bad coefficient locus for all symplectic forms will have positive codimension at least

\[
\boxed{\quad
\binom{3s+3}{s+2}-\binom{3s+1}{s}
-27s^2-69s-33>0.
\quad}
\tag{15}
\]

First,

\[
\frac{R_s}{B_s}=9-\frac{12}{s+2}>6.
\tag{16}
\]

Also \(B_{s+1}/B_s>3\), whereas \(P_{s+1}/P_s<2\) for \(s\ge3\). The latter inequality follows from \(27s^2+15s-63>0\). Thus \(P_s/B_s\) decreases and is at most \(161/40<5\) at its endpoint. This proves \(R_s>B_s+P_s\).

For the other inequality, the adjacent-binomial ratios give

\[
\frac{\binom d{r+j}}{\binom dr}\le2^{-j}
\qquad(0\le j\le3).
\]

Consequently, with \(M=3s+7\),

\[
\frac{E(q,d)}{B_s}
\le F_s:=\binom M3+\frac12\binom M2+\frac14M+\frac18.
\tag{17}
\]

Put \(Z_s=C_s/B_s\). The exact successive ratio for \(C_s\) is

\[
\frac{C_{s+1}}{C_s}
=4\left(2-\frac1{2s+5}\right)
\left(2-\frac1{2s+6}\right)
\ge\frac{161}{11},
\]

while \(B_{s+1}/B_s<27/4\). Therefore

\[
\frac{Z_{s+1}}{Z_s}>\frac{644}{297}>2.
\tag{18}
\]

Each binomial term in \(F_s\), upon increasing \(M\) by three, grows by a factor at most

\[
\frac{\binom{19}{3}}{\binom{16}{3}}=\frac{969}{560}<2.
\]

Indeed, the largest ratio occurs for degree three and decreases with \(M\ge16\). Thus \(F_{s+1}<2F_s\). At the scalar endpoint, \(Z_3=\binom{19}{9}/\binom{10}{3}>700\) and \(F_3=4993/8<625\). It follows from (18) that \(Z_s-F_s>9\) throughout \(s\ge3\). Combining this with (17) and \(R_s/B_s<9\) gives

\[
C_s-E(q,d)>9B_s>R_s.
\]

This completes (14). These are uniform binomial inequalities; no exterior matrix has been instantiated.

## Projection over the symplectic parameter

The pairs \((U,[b])\) form a projective bundle over \(\operatorname{Gr}(d,W)\). For fixed \(\omega\), projecting the closed incidence \(S_{\beta,\omega}(b)=0\) therefore gives a closed coefficient locus. Its codimension is bounded by (6).

Scaling \(\omega\) leaves this incidence unchanged. Symplectic forms up to scale constitute an open subset of \(\mathbb P\Lambda^2W\), of dimension \(d_\omega\). The inverse \(D^{-1}\) varies algebraically on this open, and the bounds above are uniform. The full bad incidence thus has dimension strictly less than \(\dim\Lambda^qW\) by (15). Its image has proper closure. The complementary coefficient open satisfies (2) for every symplectic form.

## Threshold beyond half the ambient dimension

The refined cutoff proves (2a). Take

\[
d=\left\lfloor\frac{25q}{16}\right\rfloor,
\qquad h=\left\lfloor\frac{15q}{16}\right\rfloor.
\tag{19}
\]

These satisfy the degree restrictions for all sufficiently large \(q\). In (4a), \(k=d-q+3\), \(u=d-h+1\), and retaining only the summand \(i=k\) gives

\[
R_h(q,d)\ge\binom uk\binom{2q-2-u}{q-k}.
\tag{20}
\]

Elementary binomial entropy asymptotics give positive constants \(g,\rho,\varepsilon\) such that

\[
\begin{aligned}
\binom dr&=g^{q+o(q)},\\
\binom uk\binom{2q-2-u}{q-k}&=\rho^{q+o(q)},\\
E_h(q,d)&=\varepsilon^{q+o(q)},\\
C(q)&=4^{q+o(q)},
\end{aligned}
\tag{21}
\]

where

\[
\begin{aligned}
g^{16}&=\frac{25^{25}}{16^{16}9^9},\\
\rho^{16}&=\frac{10^{10}22^{22}}{9^9 7^7 15^{15}},\\
\varepsilon^{16}&=\frac{25^{25}23^{23}}{15^{15}10^{10}22^{22}}.
\end{aligned}
\tag{22}
\]

The estimate for \(E_h\) follows by taking its largest summand. Its successive-summand ratio is less than one throughout the tail for sufficiently large \(q\): at the lower endpoint its limiting numerator-to-denominator comparison is strict because

\[
3\cdot\frac{15}{16}-\frac{25}{16}>0.
\]

Thus the first summand determines the exponential rate, while the number of summands is only linear in \(q\). Floors and the fixed degree shifts in (19) likewise affect only the \(o(q)\) terms.

The required gaps are strict:

\[
\left(\frac\rho g\right)^{16}
=\frac{2^{96}11^{22}}{3^{15}5^{55}7^7}
>\frac32,
\qquad
\left(\frac\varepsilon4\right)^{16}
=\frac{5^{25}23^{23}}{2^{64}3^{15}11^{22}}
<\frac12.
\tag{23}
\]

These are exact integer inequalities. Also \(g\le2^{25/16}<4\), directly from \(\binom dr\le2^d\). Hence both \(R_h\) and \(C(q)-E_h\) eventually grow faster than \(\binom dr\). The remaining terms in \(g(q,d)+d_\omega\) are quadratic in \(q\). It follows that

\[
\kappa_h(q,d)>g(q,d)+d_\omega
\]

for all sufficiently large odd \(q\). The same incidence projection proves (2a). The threshold is a uniform consequence of strict exponential rates, rather than an extrapolation from exterior-complex instances.

## Remaining defect

The theorem excludes every parameter supported on a subspace of dimension at most \(m/2-3\) throughout \(q\ge9\), and improves this to \(\lfloor25q/16\rfloor\) for all sufficiently large \(q\). It therefore rules out low-support models for a persistent lower-centered string, even after changing the symplectic form or the representative modulo \(DW\).

Parameters of larger support remain possible. Their annihilator need not contain a comparably large exterior subspace, so the coefficient-fiber rank estimate above no longer exceeds their parameter dimension. The proof does not replace that remaining incidence with a general quadratic matrix problem and does not establish generic minimal corank \(m\).
