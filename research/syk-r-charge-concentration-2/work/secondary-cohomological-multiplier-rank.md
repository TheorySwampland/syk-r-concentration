# Secondary cohomological multiplier rank

Date: 2026-10-27. Author: Lacia.

Status: a quadratic coefficient-slice rank bound for every nonzero degree-$(q+1)$ cohomology class, with a scheme-level refinement, awaiting independent review. It applies to the actual symmetric middle-coefficient family on $3q-3$ variables. The result does not bound the moving radical of a generic member or prove secondary minimality.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The proof adapts the geometric normalization from the [balanced rank theorem](20261027-complete-grassmannian-rank-and-wronskian-band.md) to the different secondary dimension and multiplier degree; it retains the lower-gap hypotheses needed for that adaptation.

## Statement

Let $q\ge7$ be odd, let $\dim W=N=3q-3$, and put

$$
E=\Lambda W,\qquad t=q-5,\qquad M=H_\eta,\qquad C=M^{q+1}.
$$

Here $\eta\in E^q$ is the actual odd coefficient. For $0\ne d\in C$, define

$$
\rho_\eta(d)=
\operatorname{rank}\left[E^t\xrightarrow{\ d\ }M^{2q-4}\right].
\tag{1}
$$

**Theorem.** On one nonempty full coefficient open, independent of $d$,

$$
\boxed{\rho_\eta(d)\ge(q-5)(q+1)+1
\qquad(0\ne d\in M^{q+1}).}
\tag{2}
$$

This includes every nonzero extra secondary output class, but does not require that $d$ arise from the first equation for any specified middle form.

## Coefficient open

Impose the established lower gap

$$
\eta:E^{q-2}\hookrightarrow E^{2q-2}.
\tag{3}
$$

Its nonempty full coefficient open is the same accepted input used in [linear secondary prolongation](secondary-linear-prolongation-exclusion.md#setup). It implies injection in all smaller source degrees: a nonzero lower-degree kernel vector would have a nonzero product reaching degree $q-2$.

Also impose that $\eta$ have no nonzero decomposable literal cycle of degree at most

$$
2t+1=2q-9.
\tag{4}
$$

This is a nonempty open by a direct incidence estimate. For a fixed $k$-plane $S$ with nonzero volume $F$, the equation $\eta F=0$ imposes $\binom{N-k}{q}$ independent linear conditions. Its projective parameter space has dimension $k(N-k)$. Write $a=N-k\ge q+6$. Since $\binom aq/a$ increases with $a$ while $N-a$ decreases, it is enough to check

$$
\binom{q+6}{6}>(2q-9)(q+6).
$$

For $q\ge7$, binomial unimodality gives $\binom{q+5}{5}\ge\binom{q+5}{2}$. Consequently

$$
\begin{aligned}
\binom{q+6}{6}-(2q-9)(q+6)
&=(q+6)\left(\frac16\binom{q+5}{5}-(2q-9)\right)\\
&\ge\frac{q+6}{12}(q^2-15q+128)>0.
\end{aligned}
\tag{5}
$$

The final quadratic has negative discriminant and positive leading coefficient. Proper Grassmannian projection makes each bad coefficient image closed. Removing the finitely many images for $1\le k\le2q-9$, and intersecting with (3), gives one coefficient open for everything below.

## Canonical primitive

Fix $0\ne d\in C$, choose a cycle representative $\widetilde d$, and put

$$
J=\ker(E^t\xrightarrow{\ d\ }M^{2q-4}),
\qquad r=\operatorname{codim}J.
$$

The actual primitives are unique:

$$
F\widetilde d=\eta P(F),
\qquad P:J\longrightarrow E^{t+1}=E^{q-4}.
\tag{6}
$$

Uniqueness and linearity use (3). If $F$ is decomposable with support $S$, then for $x\in S$,

$$
\eta xP(F)=0.
$$

The form $xP(F)$ has degree $q-3$, where (3) is injective. Thus $P(F)=Fu_S$ for a unique vector class $u_S\in W/S$.

For two decomposable multipliers with support $S,T$, multiply their primitive equations to a common volume $v_{S+T}$. Their difference gives

$$
\eta v_{S+T}(u_S-u_T)=0.
$$

If nonzero, the second factor is decomposable of degree at most $2t+1$. Condition (4) therefore gives

$$
u_S-u_T\in S+T.
\tag{7}
$$

Let $X=(\operatorname{Gr}(t,W)\cap\mathbb P(J))_{\mathrm{red}}$. The linear map $P$ gives a regular quotient-bundle section on $X$. For every hyperplane $V\subset W$,

$$
\dim\operatorname{Gr}(t,V)=t(N-1-t)=t(2q+1).
$$

Hence every such hyperplane contains a support from $X$ whenever

$$
r\le t(2q+1).
\tag{8}
$$

The [pair-compatible quotient-section descent](20261027-hyperplane-incidence-primitive-alignment.md#pair-compatible-quotient-section), which is stated for arbitrary Grassmannian dimensions, now supplies one unique vector $u\in W$ with $P(F)=Fu$ on every decomposable member of $J$. Its proof uses the proper hyperplane incidence, equal evaluation on each fiber, and normality of the dual projective space.

Thus under (8),

$$
\boxed{d^\circ=\widetilde d-\eta u}
\tag{9}
$$

is a nonzero canonical cycle representative killed literally by every decomposable multiplier in $J$. The boundary change is legitimate because $t$ is even. This adaptation uses injection only through degree $q-3$, not the balanced middle isomorphism in dimension $3q-2$.

## Complete Grassmannian exclusion

Suppose $r\le t(q+1)$. This lies within (8), so choose the representative (9). Select a nonzero coordinate coefficient of $d^\circ$ on a $(q+1)$-set, and let $U$ be the complementary coordinate space. Then

$$
\dim U=2q-4,
\qquad d^\circ:E^tU\hookrightarrow E^{2q-4}
$$

is injective, by projecting to the component containing that fixed $(q+1)$-set. Therefore $\operatorname{Gr}(t,U)$ is disjoint from $\mathbb P(J)$.

But

$$
\dim\operatorname{Gr}(t,U)
=t(2q-4-t)=t(q+1).
\tag{10}
$$

A complete projective variety of that dimension cannot avoid $r\le t(q+1)$ hyperplanes. This contradiction proves (2).

The argument is uniform over all cohomology classes at the same coefficient. It is not an incidence over independently chosen cycle representatives.

## Scheme and vertex refinement

The same coefficient open gives a stronger statement when

$$
\boxed{r\le t(q+6)=(q-5)(q+6).}
\tag{11}
$$

Keep the full scheme $X=\operatorname{Gr}(t,W)\cap\mathbb P(J)$. The normalized primitive in (6) divides by the tautological volume over $X$ itself: balancedness is unnecessary, since the injection in degree $q-3$ from (3) remains injective under arbitrary scalar base change.

For every $2t$-plane $L$, the map

$$
W/L\longrightarrow E^{q+2t+1},
\qquad \bar v\longmapsto\eta\operatorname{vol}_L v
\tag{12}
$$

is injective by (4). As a constant-rank bundle map, it remains injective on nonreduced bases.

Fix a closed support $S\in X$ and a hyperplane $V\supset S$. A complement of $S$ in $V$ has dimension $N-1-t=2q+1$, so its $t$-plane Grassmannian has dimension $t(q+6)$. Under (11), it contains an actual decomposable multiplier $T$ transverse to $S$. The canonical representative annihilates $T$. Equation (12) then makes the quotient-vector primitive vanish modulo $S+T$ on the whole transverse scheme neighborhood.

Choosing finitely many such anchors inside hyperplanes whose equations form a basis of $S^\perp$ forces their intersection to be $S$. The resulting injective quotient-bundle map kills the entire primitive section. This is the same base-change-stable anchor argument as in [scheme primitive alignment](20261027-scheme-primitive-alignment-and-vertex-defect.md#transverse-anchor-and-scheme-alignment), with the dimensions in (11).

Let $\mathcal A$ be the Plücker ring, $\mathcal B_J=\mathcal A/(J^\perp)$, and $\mathfrak m=(\mathcal B_J)_{>0}$. The residual scalar primitives can consequently lie only in $H^0_{\mathfrak m}(\mathcal B_J)_1$. The literal rank is at least

$$
R'_q=\binom{2q-4}{q-5},
$$

by the same nonzero-coordinate minor. Since the literal image is a cycle space, its quotient by incoming boundaries has exactly rank $r$. Thus

$$
\boxed{
\dim H^0_{\mathfrak m}(\mathcal B_J)_1
\ge\operatorname{rank}P^\circ
=\operatorname{rank}(d^\circ:E^t\to E^{2q-4})-r
\ge R'_q-r.
}
\tag{13}
$$

No general bound on this vertex torsion is asserted. In particular, (13) is not a replacement for the actual rank-stratum estimate.

## Quadratic cycle map

There is an intrinsic interpretation in the symmetric family of [cubic cohomology output injection](cubic-cohomology-output-injection.md#actual-middle-form-pairing). A boundary $\eta v$ annihilates every degree-$(q+1)$ cycle, so literal multiplication defines

$$
\sigma:C\longrightarrow E^{2q+2},
\qquad [d]\longmapsto d^2,
\qquad (d\sigma)_d(e)=2de.
\tag{14}
$$

For $H\in E^t$, top pairing gives

$$
\int_W Hde=\langle Hd,e\rangle_{M^{2q-4},M^{q+1}}.
$$

The target cohomology pairing is perfect. Hence the transpose of $(d\sigma)_d/2$ is precisely the coefficient slice

$$
H\longmapsto\mathfrak b_H(d,-)
$$

of the actual symmetric family. Therefore

$$
\boxed{\operatorname{rank}(d\sigma)_d=\rho_\eta(d)
\ge(q-5)(q+1)+1\qquad(d\ne0).}
\tag{15}
$$

In particular, every nonzero point of the literal square-zero cycle variety has Jacobian rank at least this bound. This is a rank floor at each point, not a bound on the dimensions of its higher rank strata.

## Families detected by a generic middle coefficient

Fix $\eta$ on the preceding open and a closed projective family $Z\subset\mathbb P(C)$ of dimension $D$. If

$$
D<(q-5)(q+1)+1,
$$

then generic actual $H\in E^t$ has no radical direction in $Z$. For a fixed $[d]\in Z$, the equation $\mathfrak b_H(d,-)=0$ has coefficient codimension $\rho_\eta(d)$. Projective incidence therefore gives

$$
\boxed{
\operatorname{codim}_{E^t}
\{H:\mathbb P(\ker\mathfrak b_H)\cap Z\ne\varnothing\}
\ge(q-5)(q+1)+1-D.
}
\tag{16}
$$

The bad image is closed because $Z$ is projective. This nonempty open can be intersected with the middle-isomorphism open.

The same argument works for a projective algebraic family $Z_\eta$ over a coefficient open with fiber dimension at most $D$: the total incidence has the same dimension margin over full pairs $(H,\eta)$. Thus the excluded cohomology family may depend on $\eta$. It cannot depend freely on $H$ in this argument.

For example, every fixed cohomology subspace of vector dimension at most $(q-5)(q+1)+1$ is injected into $C^*$ by a generic middle coefficient. This does not assert nondegeneracy of the pairing restricted to that subspace.

The full radical moves with $H$, and its union need not have the bounded parameter dimension required in (16). Controlling that moving family remains the unresolved secondary problem.
