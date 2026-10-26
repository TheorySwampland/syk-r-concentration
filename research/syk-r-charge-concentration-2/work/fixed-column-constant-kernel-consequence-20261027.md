# Fixed-column consequence of constant-kernel vanishing

Date: 2026-10-27. Author: Lacia research team.

Status: exact consequences of the new generic constant-kernel theorem, using the existing socle and Pfaffian descriptions. These deductions do not revisit that theorem's proof. They remove the entire pure-$W$ forced-socle branch and, conditional on generic corank one, reduce the final generator dimension to $0$, $1$, or $3q-2$. Positive-degree polynomial kernels remain unresolved.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## Setup

Let $q=2s+3\ge5$ be odd, write $R=W\oplus\mathbb Cz$ with $\dim W=3q-3$, and fix $D=\Omega^s$ for a symplectic form on $W$. Put

\[
\gamma=\beta+z\alpha,\qquad
X=v+\tau z,\qquad
\beta_h=\tau\beta-v\alpha,
\qquad
M=(D:\Lambda^qW\xrightarrow{\sim}\Lambda^{2q-3}W)^{-1}.
\]

The actual homogeneous secondary matrix is

\[
T_h=\beta_hM\beta_h:
\Lambda^{q-3}W\otimes S\longrightarrow
\Lambda^{2q}W\otimes S(2),
\qquad S=\operatorname{Sym}(R^*).
\]

It kills the constant vector $D$. The [full constant-kernel theorem](20261027-diagonal-mixed-constant-kernel.md), valid for every odd $q\ge5$, gives a nonempty full coefficient open on which

\[
\boxed{\qquad
\{u\in\Lambda^{q-3}W:T_hu=0\text{ identically in }(\tau,v)\}
=\mathbb CD.
\qquad}
\tag{1}
\]

Intersect this open with the established balanced and actual boundary-alignment opens. Their nonempty intersection supplies all hypotheses below. The [diagonal singleton theorem](20261027-diagonal-singleton-primitive-injection.md) is one input to (1); these consequences use the completed full constant-kernel statement, not only the diagonal reduction.

Write $H=H_\gamma$, $A=H^q$, and

\[
G_D=H^{q+2}/R\ker(D:H^{q+1}\to H^{2q-2}).
\]

The existing [socle-curvature sequence](20261025-fixed-column-socle-curvature.md#quadratic-obstruction) is

\[
0\longrightarrow G_D^*
\longrightarrow\mathcal Z_D
\xrightarrow{\sigma_{D,\gamma}}
S_2\otimes\operatorname{Ann}(D)^{2q+1},
\qquad
\mathcal Z_D=\operatorname{Soc}(\Lambda R/(D,\gamma))^{2q-4}.
\tag{2}
\]

Its [pure-$W$ forced subspace](20261025-fixed-column-socle-curvature.md#forced-socle-component) is the injection

\[
U=(\Lambda W/(D))^{q-3}\hookrightarrow\mathcal Z_D,
\qquad [u]\longmapsto[\alpha u],
\qquad
\dim U=\binom{3q-3}{q-3}-1.
\tag{3}
\]

## Removal of the pure forced branch

**Proposition.** Before imposing (1), the exact equality is

\[
\boxed{\qquad
\sigma_{D,\gamma}([\alpha u])=0
\quad\Longleftrightarrow\quad T_hu=0.
\qquad}
\tag{4}
\]

Consequently (1) makes $\sigma_{D,\gamma}$ injective on the entire subspace (3), and

\[
\boxed{\qquad G_D^*\cap U=0\quad\text{inside }\mathcal Z_D.\qquad}
\tag{5}
\]

Indeed, for $w=\alpha u$, the actual linear family in the socle construction is

\[
a_w(X)=M(v\alpha u)-\tau M(\beta u)=-M(\beta_hu),
\qquad
\sigma_{D,\gamma}([w])=X\gamma a_w(X).
\tag{6}
\]

Localize at $\tau\ne0$ and identify $R/\mathbb CX$ with $W$ by substituting $z=-v/\tau$. Then

\[
\overline\gamma=\beta_h/\tau,
\qquad
\overline{a_w}=-M(\beta_hu),
\qquad
\overline{\gamma a_w}=-T_hu/\tau.
\tag{7}
\]

For a nonzero vector $X$, the equality $X\eta=0$ is equivalent to the image of $\eta$ in $\Lambda(R/\mathbb CX)$ being zero. Equations (6)--(7) therefore prove (4) after localization. Both sides are polynomial identities in a free polynomial module, so localization is injective and proves (4) globally. Quotienting by $\mathbb CD$ gives (5).

The same branch is the compatible quadratic family $\xi=\tau^2u$ in the [quadratic infinity-kernel description](20261025-quadratic-infinity-kernel.md#two-compatibility-conditions). Both infinity conditions hold automatically for this family. Its reduced class is now absent. This does not remove a general compatible quadratic kernel, whose coefficients may vary with $(\tau,v)$.

The full forced socle also has a $z\Lambda^{q-4}W$ component. Equation (5) only says that its intersection with $G_D^*$ injects into that remaining component. It does not identify the full forced socle with (3), or eliminate the separate prolongation quotient in the exact socle decomposition.

## Conditional radical-line consequence

Impose, separately, the generic-corank-one hypothesis of the [Pfaffian comparison](20261025-pfaffian-infinity-comparison.md#exact-generator-dimension). For the reduced matrix on $\Lambda^{q-3}W/\mathbb CD$, let $d$ be the degree of its primitive homogeneous kernel generator, and let $\zeta\in\{0,1,2\}$ be the actual normal order at infinity. That theorem gives

\[
G_D^*\cong H^0\bigl(\mathbb P(R),\mathcal O(\zeta-d)\bigr).
\tag{8}
\]

A generator of degree zero would contradict (1). Thus $d\ge1$, and (8) gives

\[
\boxed{\qquad
\dim G_D\in\{0,1,3q-2\},
\qquad
\dim G_D\le3q-2.
\qquad}
\tag{9}
\]

More precisely, the only nonzero possibilities are $d=\zeta$, giving dimension one, and $(d,\zeta)=(1,2)$, giving dimension $\dim R=3q-2$. A kernel generator of degree at least three still forces $G_D=0$, as in the earlier comparison.

Generic corank one is not established by (1). Without that additional hypothesis, the unconditional conclusion is the removal (5) of the pure forced branch. Neither conclusion proves the positive-degree compatible-kernel vanishing, the restricted $9\rho$ product estimate, or a new RC range.
