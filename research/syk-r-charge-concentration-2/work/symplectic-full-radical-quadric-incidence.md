# Quadric incidence for the full moving radical

Date: 2026-10-27. Author: Lacia research team.

Status: a sufficient rank-stratum criterion for bounded nullity of the full actual Schur family. The criterion is proved, but the required bounds on actual mixed commutator spaces are not established here.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Actual equation

Retain the notation of the [actual residual family](symplectic-residual-commutator-boundary.md):

\[
X=\Lambda^pH,\qquad Y=\Lambda^{p-1}H,
\qquad a_0=\omega^{(p-1)/2},
\]

\[
S_\beta(a,b)=\frac12\Omega\bigl(\beta,[J_a,J_b]\beta\bigr).
\]

For a fixed symbol \(a\), define the actual linear space of quadratic forms on the same coefficient space \(X\):

\[
\mathcal Q_a
=\left\{q_{a,b}:b\in Y\right\},
\qquad
q_{a,b}(\beta)=\Omega\bigl(\beta,[J_a,J_b]\beta\bigr).
\tag{1}
\]

Because a commutator of two \(\Omega\)-self-adjoint operators is \(\Omega\)-skew-adjoint, the associated bilinear form
\(\Omega(u,[J_a,J_b]v)\) is symmetric. Its rank equals \(\operatorname{rank}[J_a,J_b]\).

The full radical condition is exactly

\[
\boxed{
a\in\ker S_\beta
\quad\Longleftrightarrow\quad
q(\beta)=0\text{ for every }q\in\mathcal Q_a.
}
\tag{2}
\]

These scalar equations are available for every test symbol \(b\), including arbitrary quadratic symbols. By contrast, the stronger vector equation \([J_a,J_b]\beta=0\), obtained by differentiating a maximal-rank family, is only known when both \(a\) and \(b\) belong to its radical. Equation (2) requires no such extra membership condition on \(b\).

Adding a multiple of \(a_0\) to \(a\) does not change \(\mathcal Q_a\), and scaling \(a\) does not change its common zero set. Thus the nonprincipal symbol parameter is

\[
\mathbb P\overline Y,
\qquad \overline Y=Y/\mathbb C a_0.
\]

## A rank bound for a space of quadrics

**Lemma.** Let \(V\) be an \(n\)-dimensional complex vector space, and let \(\mathcal Q\subseteq\operatorname{Sym}^2V^*\) have dimension \(k\). Suppose every nonzero member of \(\mathcal Q\) has rank at least \(r\). Then

\[
\boxed{
\operatorname{codim}_V Z(\mathcal Q)
\ge\min\left(k,\left\lceil\frac r2\right\rceil\right).
}
\tag{3}
\]

In particular, \(r\ge2k-1\) implies that the \(k\) independent quadrics have common zero set of codimension \(k\).

**Proof.** Let \(W\) be an irreducible component of the common zero set of codimension \(h\). If \(h\ge k\), there is nothing to prove. Suppose \(h<k\). At a smooth point of \(W\), all differentials of members of \(\mathcal Q\) annihilate \(T_vW\), so their span has dimension at most \(h\). Hence the projective space of quadratic forms \([q]\in\mathbb P\mathcal Q\) whose differential vanishes at \(v\) has dimension at least \(k-h-1\).

Consider the gradient-relation incidence

\[
\mathcal T=\{(v,[q])\in V\times\mathbb P\mathcal Q:
dq_v=0\}.
\]

Over a dense smooth open of \(W\), its dimension is at least

\[
(n-h)+(k-h-1)=n+k-2h-1.
\]

On the other hand, the fiber over \([q]\) is the kernel of its symmetric matrix and has dimension at most \(n-r\). Thus

\[
\dim\mathcal T\le n-r+k-1.
\]

Comparing the two estimates gives \(2h\ge r\). This proves (3) for every component. \(\square\)

The lemma is applicable to any actual subspace of (1). One need not retain directions of particularly small rank if a suitable subspace has a stronger uniform rank bound. This selects equations already imposed by the full radical condition; it does not replace their coefficients by independent parameters.

## Symbol-stratum criterion

Choose a finite constructible stratification

\[
\mathbb P\overline Y=\coprod_\nu A_\nu,
\qquad t_\nu=\dim A_\nu.
\]

Suppose that, for every \([a]\in A_\nu\), there is an actual subspace

\[
\mathcal W_a\subseteq\mathcal Q_a
\]

of dimension \(k_\nu\), every nonzero member of which has rank at least \(r_\nu\). Put

\[
h_\nu=\min\left(k_\nu,\left\lceil\frac{r_\nu}{2}\right\rceil\right).
\]

The choice of \(\mathcal W_a\) need not be uniform: the fiber estimate uses only its existence at each actual symbol. The incidence itself still uses all of the polynomial equations in (2).

By (3), the fiber in \(X\) over each \([a]\in A_\nu\) has dimension at most \(\dim X-h_\nu\). Consequently

\[
\dim\{(\beta,[a]):[a]\in A_\nu, a\in\ker S_\beta\}
\le\dim X+t_\nu-h_\nu.
\tag{4}
\]

Let \(d\) be the generic corank of the full form \(S_\beta\). If \(d\ge2\), its nonprincipal projective radical has dimension \(d-2\): the forced line is first quotiented out, and then the remaining vector space is projectivized. Over the generic coefficient open, this incidence therefore has dimension \(\dim X+d-2\). Comparing with the finite union of (4) gives

\[
\boxed{
d\le\max\left(1,\ 2+\max_\nu(t_\nu-h_\nu)\right).
}
\tag{5}
\]

Thus a sufficient condition for full generic corank at most three is

\[
\boxed{h_\nu\ge t_\nu-1\quad\text{on every symbol stratum}.}
\tag{6}
\]

For a particular stratum, the stronger inequality \(h_\nu>t_\nu\) excludes that stratum from the generic full radical entirely. These statements concern the full moving radical and do not require it to intersect a prescribed low-degree symbol subspace.

## Remaining estimate

The [small-rank pure Lagrangian pair](symplectic-pure-lagrangian-commutator.md) prevents using one exponential lower bound for every nonzero full-symbol commutator. It does not by itself determine the rank of a selected mixed commutator space \(\mathcal W_a\), nor the dimension of all relevant symbol strata.

For low-dimensional families of highly factored symbols, the actual quadratic test sector may provide enough independent equations for (6), if its nonzero combinations have sufficiently large rank. For generic high symbols, substantially larger test spaces would be required. Those mixed-space dimensions and rank bounds remain unproved; (5) is a criterion for the missing estimate, not a bounded-corank conclusion.
