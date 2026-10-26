# Shifted cohomological multiplier rank

Date: 2026-10-27. Author: Lacia.

## Result

Let \(d\ge7\) be odd, let \(\dim W=N=3d+3\), and put \(E=\Lambda W\) and \(t=d-7\). For an actual odd coefficient \(\beta\in E^d\), write

\[
\mathsf H_\beta^a
=\ker(\beta:E^a\to E^{a+d})/\beta E^{a-d}.
\]

**Theorem.** On one nonempty full coefficient open, independent of the class, every nonzero \(z\in\mathsf H_\beta^{d+5}\) satisfies

\[
\boxed{
\operatorname{rank}
\left[E^{d-7}\xrightarrow{\ z\ }\mathsf H_\beta^{2d-2}\right]
\ge(d-7)(d+5)+1.
}
\tag{1}
\]

For \(d=7\), the assertion is the trivial rank-one statement for multiplication by scalars, for every nonzero class if such classes exist. The proof below treats all odd \(d\ge9\) uniformly.

This gives an actual coefficient-slice rank bound for the shifted cohomological pairing underlying the descended form \(\mathcal C_\beta\) in [secondary-lefschetz-schur-descent.md](secondary-lefschetz-schur-descent.md#two-group-coefficient-descent). It does not bound the radical at the fixed symplectic power or construct a coefficient with a sufficiently small pure higher-source radical. The unit entry was reread in full; no finite exterior instance, enumeration, or numerical rank calculation is used.

## Simultaneous quotient injection

For \(d\ge9\), put

\[
m=N-2t=d+17\ge26.
\]

We first construct a nonempty full coefficient open such that multiplication by the quotient coefficient is injective in degree five on every quotient by at most \(2t\) directions.

Fix a \(2t\)-plane \(L\subset W\), and let \(Q=W/L\), of dimension \(m\). For each nonzero \(a\in\Lambda^5Q\), the coefficient-linear map
\(\gamma\mapsto\gamma a\) on \(\Lambda^dQ\) has rank at least

\[
R_d=\binom{m-5}{d}=\binom{d+12}{12}.
\tag{2}
\]

Indeed, the rank loci are closed and \(\operatorname{GL}(Q)\)-invariant. A generic translate and a dominant one-parameter subgroup degenerate any nonzero \(a\) to a decomposable highest vector. At that vector, precisely the coefficients on its complementary coordinates survive, giving the rank in (2).

The rank exceeds the combined source and quotient parameters. Set \(M=m-5=d+12\ge21\). Binomial unimodality gives
\(R_d=\binom M{12}\ge\binom M7\), since both \(12\) and \(M-12=d\) are at least seven. Moreover,

\[
\begin{aligned}
\frac{\binom M7}{\binom{M+5}5}
&=\frac{\prod_{j=0}^{6}(M-j)}
{42\prod_{j=1}^{5}(M+j)}\\
&>\frac{(3/4)^5\,16\cdot15}{42}
=\frac{1215}{896}>\frac43.
\end{aligned}
\tag{3}
\]

To obtain the strict product bound, pair \(M-j\) with \(M+5-j\) for \(0\le j\le4\); every ratio is at least \(17/22>3/4\). The two remaining factors are at least \(16,15\).

Also \(t=m-24\), and
\[
\binom{m-1}{4}
>506(m-24)>30(m-24)
\qquad(m\ge26),
\]
by using \(m-1>m-24\) and the lower bounds \(m-2\ge24\), \(m-3\ge23\), \(m-4\ge22\). Consequently

\[
\frac13\binom m5
=\frac{m}{15}\binom{m-1}{4}
>2tm.
\tag{4}
\]

For a fixed quotient, projective source incidence costs \(\binom m5-1\) dimensions. The moving \(2t\)-plane costs \(2tm\). Equations (2)–(4), together with surjectivity of coefficient restriction, give a bad full-coefficient locus of codimension at least
\[
R_d-\binom m5+1-2tm>0.
\]
The incidence is proper over coefficient space, since its quotient and nonzero-source directions are projective. Its complement is therefore a nonempty open.

Injection in degree five implies injection in every smaller degree. It also supplies injection on a quotient by fewer than \(2t\) directions: extend that quotient kernel to a \(2t\)-plane and take the least degree in the additional quotient directions of any putative annihilator. Its coefficient must be killed by the smaller quotient coefficient in a degree at most five, a contradiction.

Thus one open has

\[
\boxed{
\bar\beta:\Lambda^5(W/L)\hookrightarrow
\Lambda^{d+5}(W/L)
\quad\text{for every }L\subset W,\ \dim L\le2t.
}
\tag{5}
\]

Intersect it with the accepted lower-gap open
\(\beta:E^{d-1}\hookrightarrow E^{2d-1}\), recorded in [upstream-synthesis.md](upstream-synthesis.md#main-result). That open is available because \(N=3d+3>3d\), and it implies injection in all smaller source degrees.

## Descent of the fifth exterior power

We use an extension of the [pair-compatible quotient-section argument](20261027-hyperplane-incidence-primitive-alignment.md#pair-compatible-quotient-section).

Let \(X\subseteq\operatorname{Gr}(t,W)\) be reduced and projective. Suppose a regular section \(u_S\in\Lambda^5(W/S)\) has equal images in \(\Lambda^5(W/(S+T))\) for every \(S,T\in X\). Suppose also that every codimension-five subspace \(V\subset W\) contains a support in \(X\). Then there is a unique \(u\in\Lambda^5W\) whose image at every \(S\) is \(u_S\).

To prove this, let \(G=\operatorname{Gr}(N-5,W)\), with universal rank-five quotient bundle \(\mathcal Q\), and consider the proper incidence of \(S\in X\) contained in \(V\in G\). The section \(u_S\) maps to \(\det(W/V)\). Pairwise compatibility makes this value constant on every fiber over \(G\), and the coverage assumption makes every fiber nonempty.

Its reduced proper image in the total space of \(\det\mathcal Q\) therefore has exactly one point over every point of \(G\). As in the cited argument, the projection is finite and birational, hence an isomorphism because \(G\) is normal. The descended section belongs to
\[
H^0(G,\det\mathcal Q)=\Lambda^5W,
\]
the degree-one Plücker section space. For each fixed \(S\), evaluation on every codimension-five subspace containing \(S\) detects all of \(\Lambda^5(W/S)\), so this global section has the required image \(u_S\). The same evaluations prove uniqueness.

## Canonical boundary normalization

Fix \(0\ne z\in\mathsf H_\beta^{d+5}\), choose a cycle representative \(\widetilde z\), and set

\[
J=\ker(E^t\xrightarrow{\ z\ }\mathsf H_\beta^{2d-2}),
\qquad r=\operatorname{codim}J.
\]

The lower gap gives unique actual primitives

\[
F\widetilde z=\beta P(F),\qquad
P:J\longrightarrow E^{t+5}=E^{d-2}.
\tag{6}
\]

If \(F\) is decomposable with support \(S\), then for each \(x\in S\),
\(\beta xP(F)=0\). The factor \(xP(F)\) has degree \(d-1\), where multiplication by \(\beta\) is injective. Therefore \(P(F)=F u_S\), with a unique \(u_S\in\Lambda^5(W/S)\).

For two supports \(S,T\), multiply their primitive equations to the common volume of \(S+T\). Their difference is
\[
\beta\operatorname{vol}_{S+T}(u_S-u_T)=0.
\]
Equation (5) makes the two fifth exterior forms equal modulo \(S+T\). The division construction gives a regular section of the fifth exterior power of the universal quotient on
\[
X=\bigl(\operatorname{Gr}(t,W)\cap\mathbb P(J)\bigr)_{\rm red}.
\]
Regularity follows from the constant-rank bundle injection
\(\Lambda^5(W/S)\hookrightarrow\operatorname{Hom}(\det S,\Lambda^{t+5}W)\).

For every codimension-five \(V\subset W\),
\[
\dim\operatorname{Gr}(t,V)
=t(N-5-t)=t(2d+5).
\]
Thus \(X\) meets every such Grassmannian whenever \(r\le t(2d+5)\): its equations are at most \(r\) Plücker hyperplanes on that complete projective variety.

Under this rank condition, the preceding descent gives one \(u\in\Lambda^5W\) with \(P(F)=Fu\) for all decomposable \(F\in J\). Since \(t\) is even,

\[
\boxed{
z^\circ=\widetilde z-\beta u\ne0,
\qquad
Fz^\circ=0
\quad\text{for every decomposable }F\in J.
}
\tag{7}
\]

The representative remains a cycle, and it is nonzero because \(z\ne0\).

## Complete Grassmannian bound

Suppose \(r\le t(d+5)\). This is within the range needed for (7). Choose a nonzero coordinate coefficient of \(z^\circ\) on a \((d+5)\)-set, and let \(U\) be its complementary coordinate space, of dimension \(2d-2\).

Multiplication by \(z^\circ\) is injective on \(E^tU\): project each product onto the component containing that fixed coordinate set. Hence \(\operatorname{Gr}(t,U)\) is disjoint from \(\mathbb P(J)\), by (7). But

\[
\dim\operatorname{Gr}(t,U)
=t(2d-2-t)=t(d+5).
\tag{8}
\]

A complete projective variety of this dimension cannot avoid \(r\le t(d+5)\) hyperplanes. This contradiction proves (1) simultaneously for every nonzero cohomology class on the chosen coefficient open.

## Actual middle-coefficient consequence

Exterior duality identifies \(\mathsf H_\beta^{2d-2}\) with
\((\mathsf H_\beta^{d+5})^*\). For an actual even coefficient \(H'\in E^{d-7}\), define
\[
\mathfrak b_{H'}([z],[w])=\int_W H'zw.
\]
The pairing is well-defined and symmetric, since \(d+5\) is even. Its coefficient slice at any nonzero class has rank at least
\[
R=(d-7)(d+5)+1
\]
by (1).

Let \(\mathcal Z\subset\mathbb P(\mathsf H_\beta^{d+5})\) be any fixed closed projective family of dimension \(D<R\). Proper projective incidence gives

\[
\boxed{
\operatorname{codim}_{E^{d-7}}
\{H':\mathbb P(\ker\mathfrak b_{H'})\cap\mathcal Z\ne\varnothing\}
\ge R-D>0.
}
\tag{9}
\]

Thus generic actual \(H'\) excludes every radical direction in this family. The same argument permits a family \(\mathcal Z_\beta\) varying algebraically with \(\beta\), provided its fiber dimension is bounded by \(D\) and it does not depend freely on \(H'\).

The nonempty open in (9) can be intersected with the central-isomorphism open
\(H':E^{d+5}\to E^{2d-2}\). On that open, the actual descended source form is
\[
\mathcal C_{\beta,H'}(c,c')
=\int_W(\beta c)(H')^{-1}(\beta c'),
\qquad c,c'\in E^{d-2}.
\]
The lower-gap injection gives the exact identification

\[
\boxed{
\operatorname{rad}\mathcal C_{\beta,H'}/H'E^5
\xrightarrow{\ \sim\ }
\ker\mathfrak b_{H'},
\qquad
[c]\longmapsto[(H')^{-1}(\beta c)].
}
\tag{10}
\]

Indeed, the source is radical precisely when its displayed output is a \(\beta\)-cycle. Its cohomology class is killed by \(H'\). Conversely, a class killed by \(H'\) has \(H'z=\beta c\), producing such a source. If the output is a boundary \(\beta u\), injectivity of \(\beta\) in degree \(d-2\) gives \(c=H'u\), proving the stated quotient.

For the pure higher-source problem, \(d=q-2\) and \(H'=L^{p-2}\). Equation (10) identifies the actual descended radical there, but the nonempty generic-\(H'\) open in (9) need not contain this specified power. The new rank floor therefore supplies a full-cohomology constraint and a genuine variable-coefficient exclusion; it does not prove a small radical for the fixed power, control the further projected Gram correction, or finish the pure-\(\beta\) repair.
