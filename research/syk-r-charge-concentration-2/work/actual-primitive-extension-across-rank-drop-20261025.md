# Actual primitive extension across every rank drop

Date: 2026-10-25. Author: Lacia research team. Status: actual extension theorem, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The actual primitive equation gives more than pointwise divisibility. Its balanced inverse constructs a regular bundle map across every contraction rank-drop locus, including nonreduced divisors. In generic contraction nullity one, a second bundle argument also removes the kernel degree and base-locus assumptions. The resulting division theorem applies whenever the generic contraction nullity is at most one, at arbitrary multiplier rank.

## Actual setup

Let $q\ge5$ be odd, let $\dim R=m=3q-2$, and let $\gamma\in\Lambda^qR$ be balanced. Put

\[
\ell=q-3,
\qquad
\Gamma=\gamma\wedge:
\Lambda^{q-1}R\xrightarrow{\sim}\Lambda^{2q-1}R.
\]

For a nonzero class $b\in H_\gamma^{q+1}$ choose an actual cycle representative $\widetilde b$ and set

\[
J=\ker\left[\Lambda^\ell R\xrightarrow{b}H_\gamma^{2q-2}\right],
\qquad B=J^\perp\subset\Lambda^\ell R^*,
\qquad r=\dim B=\rho(b).
\]

The unique primitive map is

\[
F\widetilde b=\gamma P(F),
\qquad P:J\longrightarrow\Lambda^{\ell+1}R.
\tag{1}
\]

For every $v$ and $F\in J$, equation (1) gives the literal identity

\[
\boxed{\qquad
vP(F)=-\Gamma^{-1}(vF\widetilde b).
\qquad}
\tag{2}
\]

The sign follows from $v\gamma=-\gamma v$. In particular, every relation among the products $vF$ is inherited by the products $vP(F)$. The identity holds over arbitrary coefficient extensions, including a local discrete valuation ring. Thus divisibility of $vF$ by any power of a local parameter implies divisibility of $vP(F)$ by the same power.

## Global obstruction map

Let $X=\mathbb P(R)$ and let $\mathcal Q$ be the tautological quotient bundle. Define

\[
\mathcal E=\Lambda^\ell\mathcal Q,
\qquad
\mathcal T=\Lambda^{\ell+1}\mathcal Q,
\qquad
\mathcal F=\Lambda^{\ell+2}\mathcal Q(1).
\]

Wedge multiplication by the tautological vector gives an exact sequence

\[
0\longrightarrow\mathcal T
\xrightarrow{\ j\ }
\Lambda^{\ell+2}R\otimes\mathcal O_X(1)
\longrightarrow\mathcal F
\longrightarrow0.
\tag{3}
\]

Its fiberwise injection is represented by $[u]\mapsto v\wedge u$. Formula (2) defines a global bundle map

\[
\Xi:\mathcal E\longrightarrow
\Lambda^{\ell+2}R\otimes\mathcal O_X(1),
\qquad [F]\longmapsto-\Gamma^{-1}(vF\widetilde b).
\tag{4}
\]

This is well defined: changing $F$ by a form divisible by $v$ does not change $vF$. Its composition with the quotient in (3) is

\[
\Psi:\mathcal E\longrightarrow\mathcal F.
\tag{5}
\]

The actual equation (2) says that $\Psi$ vanishes on the image of $J\otimes\mathcal O_X$ in $\mathcal E$. Moreover, on that image, $\Xi$ is precisely $j$ applied to the projected primitive $P$.

## Generic nullity zero

Suppose contraction

\[
\mathsf C(v):B\longrightarrow\Lambda^{\ell-1}R^*,
\qquad\lambda\longmapsto\iota_v\lambda
\tag{6}
\]

is generically injective. The projected image of $J$ in $\mathcal E$ is then generically all of $\mathcal E$. Hence (5) vanishes generically and therefore identically.

Exactness of (3) makes (4) factor through a global map $\mathcal E\to\mathcal T$. The established quotient-bundle Hom calculation gives

\[
H^0\bigl(X,\mathcal Hom(\Lambda^\ell\mathcal Q,
\Lambda^{\ell+1}\mathcal Q)\bigr)=R.
\]

Consequently this map is multiplication by one vector $u\in R$. For $F\in J$, the form $P(F)-Fu$ projects to zero modulo every vector. Since its degree is less than $m$, it is zero. Thus

\[
\boxed{\qquad P(F)=Fu\quad(F\in J).\qquad}
\tag{7}
\]

No condition on the contraction rank-drop locus or on $r$ enters this argument.

## Generic nullity one

Suppose now that the generic kernel of (6) is one-dimensional. As in the [polynomial kernel-line criterion](fixed-column-contraction-kernel-line.md), its polynomial kernel has a primitive homogeneous generator

\[
\lambda(v)\in\operatorname{Sym}^d(R^*)\otimes B,
\qquad \iota_v\lambda(v)=0,
\qquad d\ge1.
\]

Its coordinate polynomials have no common nonconstant factor, so the base locus

\[
Z=\{[v]:\lambda(v)=0\}
\]

has codimension at least two. Contraction zero makes $\lambda$ a bundle map

\[
\sigma:\mathcal E\longrightarrow\mathcal O_X(d).
\tag{8}
\]

On $X^\circ=X\setminus Z$, put $\mathcal E_0=\ker\sigma$. This is a vector bundle. The projected image of $J$ equals $\mathcal E_0$ generically, so $\Psi|_{\mathcal E_0}=0$ on all of $X^\circ$. By (3), $\Xi|_{\mathcal E_0}$ therefore factors through a regular map

\[
\theta:\mathcal E_0\longrightarrow\mathcal T
\quad\text{on all of }X^\circ.
\tag{9}
\]

This directly removes every contraction rank-drop locus away from $Z$. There is no Hartogs step across those loci and no reducedness or multiplicity condition.

There is a further simplification. On $X^\circ$, equation (5) factors uniquely as

\[
\Psi=\tau\sigma,
\qquad
\tau\in H^0\bigl(X^\circ,\mathcal F(-d)\bigr).
\tag{10}
\]

Since $\operatorname{codim}Z\ge2$ and $\mathcal F(-d)$ is locally free, Hartogs extends $\tau$ to all of $X$.

If $d\ge2$, then

\[
H^0\bigl(X,\mathcal F(-d)\bigr)
=H^0\bigl(X,\Lambda^{\ell+2}\mathcal Q(1-d)\bigr)=0.
\tag{11}
\]

For $d=2$, the exterior quotient resolution has acyclic line-bundle terms of twists $-1,\ldots,-(\ell+3)$; here $\ell+3=q\le m-1$. Hence its degree-zero cohomology vanishes. For larger $d$, multiplication by a nonzero homogeneous polynomial of degree $d-2$ injects the indicated section space into the $d=2$ space, proving the same vanishing. Thus $\Psi=0$, and the generic-nullity-zero argument gives (7) on all of $J$.

If $d=1$, polarization of $\iota_v\lambda(v)=0$ supplies an actual constant form $\phi\in\Lambda^{\ell+1}R^*$ with

\[
\lambda(v)=\iota_v\phi.
\tag{12}
\]

Its base locus is $\mathbb P(\operatorname{rad}\phi)$, of codimension at least $\ell+1\ge3$. On its complement, the exact sequence

\[
0\longrightarrow\mathcal E_0\longrightarrow\mathcal E
\xrightarrow{\sigma}\mathcal O(1)\longrightarrow0
\]

and the established vanishing $H^1(X^\circ,\mathcal T(-1))=0$ lift the regular map (9) to $\mathcal E\to\mathcal T$. Hartogs extends that lift globally, and the quotient-bundle Hom calculation again proves (7). This is the same lifting argument as in [constant-primitive division](seed-kernel-line-division-20261025.md), with its rank-drop hypothesis replaced by the actual construction (4).

We have proved the uniform statement

\[
\boxed{\qquad
\dim\ker\mathsf C(v)\le1\text{ generically}
\quad\Longrightarrow\quad
P(F)=Fu\text{ on }J\text{ for one fixed }u.
\qquad}
\tag{13}
\]

There is no assumption on the degree of the polynomial kernel generator, its original base codimension, or the contraction rank-drop locus.

## Rank consequence and scope

Normalize $b_0=\widetilde b-\gamma u$. Equation (7) gives $J\subset\operatorname{Ann}(b_0)^\ell$. Conversely every literal annihilator of $b_0$ represents a cohomological annihilator of $b$, hence belongs to $J$. Thus

\[
J=\operatorname{Ann}(b_0)^\ell,
\qquad b_0\ne0,
\]

and the exterior leading-coefficient minor gives

\[
\boxed{\qquad
\rho(b)\ge R_q:=\binom{2q-3}{q-3}
\quad\text{whenever the generic contraction nullity is at most one}.
\qquad}
\tag{14}
\]

Equivalently, every actual class with $\rho(b)<R_q$ has generic contraction kernel dimension at least two. The bound $R_q$ is exponential in $q$, so this is a structural constraint far beyond the previously isolated interval $\rho\le2q$.

The argument exploits the fixed actual inverse $\Gamma^{-1}$ and the literal equation (1). A general map satisfying only pointwise stutter does not inherit (4), so the geometric hypotheses in the earlier general division theorem are not removed for such maps.

The separate quadratic-factor argument may give a stronger exclusion of small contraction nullity. The new content here is the regular actual extension mechanism: rank-drop divisors, including their multiplicities, cannot obstruct the fixed-column primitive. Higher generic kernel, its saturated quotient bundle, and its extension obstruction still require control. No restricted $9\rho$ conormal bound or new RC case follows from (14) alone.
