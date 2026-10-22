# Kernel closure on an incidence component

Date: 2026-10-22. Author: Lacia research team.

Status: uniform exploratory deduction, not independently reviewed. This note restricts which critical rank strata can be the general projection of an actual irreducible zero-product incidence component. It supplies an additional tangent constraint and a uniform bound on their generic kernel dimension. It does not improve the previously established global incidence bound to the required scale.

The unit [entry](../ENTRY.md) was reread in full for this continuation. No finite parameter enumeration, numerical rank calculation, or independent review was performed.

## Setup

Let \(q\ge3\) be odd, and set

\[
W=\mathbb C^{3q},\qquad E=\Lambda^qW,
\qquad M=\binom{3q}{q},\qquad A=M/3.
\]

Write

\[
Z=\{(\alpha,\beta)\in E^2:\alpha\beta=0\},
\qquad
K_\beta=\ker(\beta:E\longrightarrow\Lambda^{2q}W).
\]

Let \(C\) be an irreducible component of the reduced variety \(Z\). Let \(X\) be the closure of its first projection, let \(c=\operatorname{codim}_E X\), and let \(k\) be the generic dimension of \(K_\beta\) on \(X\). At a smooth general point \(\beta\in X\), put

\[
H=T_\beta X,\qquad K=K_\beta,\qquad
t=\dim(K\wedge K).
\tag{1}
\]

Then

\[
\boxed{\quad
K\subseteq H,
\qquad K^3=0,
\qquad K^2\subseteq\beta H.
\quad}
\tag{2}
\]

In particular,

\[
\boxed{\quad
t\le c\le M-k-t,
\qquad k+2t\le M.
\quad}
\tag{3}
\]

Combining this with the established exterior product-shadow bound gives

\[
\boxed{\quad k\le\left\lfloor\frac{5M}{9}\right\rfloor.\quad}
\tag{4}
\]

This bound concerns the generic coefficient on the projection of an actual component. It is not an upper bound for every individual coefficient's critical kernel.

## Full fiber and common projection

The connected group \(\operatorname{GL}_2\) acts on \(Z\) by changing the ordered coefficient pair. For odd \(q\),

\[
(a\alpha+b\beta)(c\alpha+d\beta)
=(ad-bc)\alpha\beta.
\]

A connected algebraic group preserves each irreducible component. In particular, swapping the two coefficients preserves \(C\), so the closures of its two projections are both \(X\).

Shrink to a nonempty open \(X^\circ\subseteq X\) where the critical kernel dimension is constant. The full inverse image of \(X^\circ\) in \(Z\), under the first projection, is the total space of a rank-\(k\) vector bundle. It is irreducible. Its closure contains \(C\), because \(C\) dominates \(X\). Since \(C\) is already a maximal irreducible closed subset of \(Z\), that closure equals \(C\). Consequently the generic fiber of \(C\to X\) is the entire kernel, and

\[
\dim C=\dim X+k=M-c+k.
\tag{5}
\]

The common-projection property now gives

\[
K_\beta\subseteq X\qquad(\beta\in X^\circ).
\tag{6}
\]

Because \(q\) is odd, \(\beta\in K_\beta\). Thus the linear subspace in (6) passes through \(\beta\), and differentiation gives \(K\subseteq H\).

This is a restriction on actual incidence components. An arbitrary critical rank-stratum component need not satisfy (6), and its full incidence can instead lie inside a larger component of \(Z\).

## Tangent product and Lie bracket

The accepted [critical tangent constraint](uniform-wall-critical-codimension.md#tangent-constraint), applied on a constant-rank open in \(X\), gives

\[
\operatorname{top}(HKK)=0,
\qquad
H\subseteq(K^2)^\perp,
\qquad c\ge t.
\tag{7}
\]

Since \(K\subseteq H\), this also proves \(K^3=0\).

There is an additional consequence of the tangent inclusion. On a smooth constant-rank open in \(X\), the kernels form a vector subbundle of \(TX\). Extend \(u,v\in K\) to local sections \(f,g\) of that subbundle. They are therefore tangent vector fields on \(X\), so their Lie bracket is tangent as well.

The section identity at a variable coefficient \(\theta\in X\) is \(\theta g(\theta)=0\). Differentiation along \(f\) gives

\[
\beta D_f g=-uv.
\]

Interchanging \(f\) and \(g\), and using odd exterior degree, gives

\[
\beta D_g f=-vu=uv.
\]

Hence

\[
\boxed{\quad
\beta[f,g]_{\beta}=-2uv.
\quad}
\tag{8}
\]

The bracket is in \(H\), and the characteristic is zero, so (8) proves \(K^2\subseteq\beta H\). The restriction of multiplication by \(\beta\) to \(H\) has kernel exactly \(K\), because \(K\subseteq H\). Therefore

\[
t\le\dim\beta H=\dim H-k=M-c-k.
\tag{9}
\]

Together with (7), this proves (2) and (3).

## Symplectic form of the constraint

Let \(\overline E=E/K\), with its nondegenerate alternating form

\[
B(\bar a,\bar b)=\operatorname{top}(\beta ab).
\]

The equality \(K^3=0\) means that \(K^2\subseteq\operatorname{im}\mu_\beta\), because the latter image is the annihilator of \(K\) under top-wedge duality. Thus

\[
P=\mu_\beta^{-1}(K^2)/K\subseteq\overline E
\]

is well-defined and has dimension \(t\). The bracket identity gives \(P\subseteq H/K\), while (7) gives \(P\subseteq(H/K)^{\perp_B}\). Consequently

\[
\boxed{\quad
P\subseteq(H/K)\cap(H/K)^{\perp_B}.
\quad}
\tag{10}
\]

In particular, \(P\) is isotropic. The first bracket of kernel directions therefore lies in the radical of the symplectic form restricted to the projected tangent space. This is stronger than merely knowing \(K^3=0\).

## Quantitative consequence and exact gap

The established product-shadow estimate is

\[
t\ge\max\{0,k-A,2k-M\}.
\tag{11}
\]

If \(k<A\), (4) is automatic. Otherwise, (3) and \(t\ge k-A\) give

\[
k+2(k-A)\le M,
\qquad
3k\le M+2A=5M/3,
\]

which proves (4).

However, (7) and (11) still give only

\[
\dim C=M-c+k\le M+A=4M/3.
\tag{12}
\]

The extra restriction (3) does not lower the maximum in (12). Thus (4) rules out some large-kernel strata as generic projections of incidence components without proving the desired estimate \(\dim Z\le M+3q-1\).

One precise sufficient strengthening is now visible: at the general point of every relevant component projection, prove

\[
\dim K_\beta^2\ge\dim K_\beta-3q+1.
\tag{13}
\]

Together with (7), this would give the target. The additional hypotheses available for this restricted problem are the full-fiber property (6), the tangent/bracket conditions (2), and the symplectic condition (10). Equation (13) is not established here. In particular, the dominant component still requires control of its square-zero generic kernel, where the left side of (13) is zero.

## Other route assessed

A primary-literature search identifies \(Z\) with the zero-pair variety defining geometric rank of the exterior volume tensor. Its balanced flattenings and alternating structure recover \(\operatorname{GR}\ge2M/3\), the same scale as (12). Tight support also gives maximal asymptotic subrank, but geometric rank is neither submultiplicative nor supermultiplicative, so that tensor-power result does not supply the required additive loss \(3q-1\) for one copy. These comparisons do not add a stronger incidence estimate. See [Derksen, stable rank](https://arxiv.org/abs/2002.08435), [Christandl–Vrana–Zuiddam, tight-support theorem](https://arxiv.org/abs/1609.07476), and [Kopparty–Moshkovitz–Zuiddam, geometric rank](https://arxiv.org/abs/2002.09472).

For the alternative ambient dimension \(3q+2\), the direct tangent-normal space is \(K_\beta^q\operatorname{Ann}^{q+2}\beta\). Controlling its dimension could give the codimension needed for every-line restriction. The basic cross-annihilation estimate does not reach that target, and no new bound for this different normal space is asserted here.
