# Uniform two-form pencil obstruction

Date: 2026-10-06. This note checks a full-complex obstruction proposed by the parent branch. It is separate from the earlier [three-block first-order analysis](uniform-block-determinant.md): the cycles here are cycles of the actual coupling and are proved nonboundary. The argument passed [independent review](uniform-twoform-pencil-review.md). The unit entry, input orientation, and fixed conjecture were read, and the Markdown style skill is applied. No new computation, accepted-certificate replay, input edit, or commit was performed.

## Statement

Let \(q=2s+1\geq3\) be odd and work over \(\mathbb C\). Fix

\[
V=W\oplus Z,\qquad \dim W=2q,\qquad \dim Z=q+2,
\qquad N=3q+2,\qquad p=q+1.
\]

Choose arbitrary two-forms \(\Omega_1,\Omega_2\in\Lambda^2W\) and arbitrary independent coefficient forms

\[
G_{ij}\in\Lambda^{q-2i-2j}Z
\qquad(i,j\geq0,\ i+j\leq s).
\]

Define the actual odd coupling

\[
C=\sum_{\substack{i,j\geq0\\i+j\leq s}}
\Omega_1^i\Omega_2^jG_{ij}\in\Lambda^qV.
\tag{1}
\]

Allowing independent \(G_{ij}\) enlarges the family in which coefficients with equal total \(i+j\) are required to coincide, so the conclusion also covers that smaller family.

**Theorem.** For every datum in (1), including degenerate two-forms,

\[
\operatorname{rank}(C\wedge-:\Lambda^{q+1}V\longrightarrow\Lambda^{2q+1}V)
\leq \binom{3q+2}{q+1}-(3q+2)-2^q,
\tag{2}
\]

and therefore

\[
h_C^{q+1}=h_C^{2q+1}\geq2^q.
\tag{3}
\]

For a pair admitting the common two-plane decomposition used below, the direct cycle construction gives the more detailed bound

\[
h_C^{q+1}\geq
2^q\dim\ker\!\left(G_{00}\wedge-:Z\longrightarrow\Lambda^{q+1}Z\right).
\tag{4}
\]

Thus two freely chosen two-forms, even with every allowed mixed power and arbitrary spectator coefficients, cannot yield a strong endpoint witness at \(N=3q+2\). These degrees are allowed zero-index endpoints of GCW; the theorem does not refute RC or GCW and does not obstruct an unrestricted coupling.

## Common two-plane decomposition

A nonempty Zariski-open set of pairs \((\Omega_1,\Omega_2)\) admits a decomposition

\[
W=\bigoplus_{\ell=1}^{q}U_\ell,\qquad \dim U_\ell=2,
\]

\[
\Omega_1=\sum_{\ell=1}^{q}e_\ell f_\ell,\qquad
\Omega_2=\sum_{\ell=1}^{q}\lambda_\ell e_\ell f_\ell,
\qquad U_\ell=\langle e_\ell,f_\ell\rangle.
\tag{5}
\]

Here is a proof including the semisimplicity step. Regard the bivectors as alternating bilinear forms on \(W^*\). On the open set where \(\Omega_1\) is nondegenerate, define \(S\) by

\[
\Omega_2(x,y)=\Omega_1(Sx,y).
\]

Alternation makes \(S\) self-adjoint for \(\Omega_1\). Its characteristic polynomial is a nonzero scalar multiple of

\[
\det(\Omega_2-t\Omega_1)
=\operatorname{Pf}(\Omega_2-t\Omega_1)^2.
\]

Require the degree-\(q\) Pfaffian polynomial to have distinct roots. Its discriminant defines a nonempty open condition, as demonstrated by the pair (5) with distinct \(\lambda_\ell\). Each generalized eigenspace of \(S\) then has dimension two.

Generalized eigenspaces for distinct eigenvalues are orthogonal for \(\Omega_1\): a power of \(S-\lambda I\) annihilates one and is invertible on the other, and self-adjointness moves that power across the pairing. Therefore each generalized eigenspace is nondegenerate. On a two-dimensional alternating space, a self-adjoint operator is scalar: the equation \(S^{\mathsf T}J=JS\) forces its off-diagonal entries to vanish and its diagonal entries to agree. Thus there are no nontrivial Jordan blocks on these generalized eigenspaces. Choosing symplectic bases and passing to the dual basis of \(W\) proves (5).

This argument is also present, for a different application and dimension, in the upstream [two-symplectic-power corollary](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/tensor-square-counterexample/two-symplectic-powers-uniform-intersection-corollary.md). The common decomposition is the overlapping ingredient; the cycle and boundary calculation below is a different conclusion.

## Actual cycle subspace

For a pair with decomposition (5), let

\[
K=U_1\otimes\cdots\otimes U_q
\subset\Lambda^qW.
\tag{6}
\]

The inclusion wedges the factors in increasing plane order. Its image consists of the exterior multidegree with exactly one vector from every plane, so it is injective and \(\dim K=2^q\).

Every plane volume \(e_\ell f_\ell\) annihilates \(K\). Consequently

\[
\Omega_1K=\Omega_2K=0.
\tag{7}
\]

Let

\[
\phi_G=G_{00}\wedge-:Z\longrightarrow\Lambda^{q+1}Z.
\]

Its paired matrix on \(Z\) is

\[
b_G(u,v)=[G_{00}\wedge u\wedge v]_{\mathrm{top},Z}.
\]

This is alternating. Since \(\dim Z=q+2\) is odd, \(\dim\ker\phi_G\geq1\).

For every \(k\in K\) and \(z\in\ker\phi_G\), equations (1) and (7) give

\[
C\wedge(kz)=\pm k\,G_{00}z=0.
\tag{8}
\]

Thus \(K\otimes\ker\phi_G\) is a subspace of actual cycles in degree \(q+1\), of dimension \(2^q\dim\ker\phi_G\). There is no truncation or first-order projection in this calculation.

## Boundary exclusion

Project \(\Lambda^{q+1}V\) onto the direct exterior multidegree summand

\[
K\otimes Z
\subset\Lambda^qW\otimes Z
\subset\Lambda^{q+1}V,
\tag{9}
\]

using the plane decomposition of \(W\).

Every incoming boundary is \(C\wedge v\) with \(v\in V\). Its projection to (9) is zero.

* The term \(G_{00}\wedge v\) has \(W\)-degree zero or one, whereas (9) has \(W\)-degree \(q\geq3\).
* Every monomial in a positive power \(\Omega_1^i\Omega_2^j\), \(i+j\geq1\), contains a full two-plane volume. Wedging with \(v\) either preserves that full plane or gives zero; it cannot produce a multidegree that occupies every plane exactly once.

Hence the cycle space in (8), on which the projection (9) is the identity, meets \(CV\) trivially. It injects into \(H_C^{q+1}\), proving (4), and in particular \(h_C^{q+1}\geq2^q\), for every choice of the \(G_{ij}\) over the nonempty open set of two-form pairs.

## Incoming rank witness

To obtain the universal outgoing rank bound (2), it remains to verify that the incoming map is generically injective within this coefficient family. Its rank is not automatically \(N\) merely because \(N\) is an upper bound.

Choose a nondegenerate \(\Omega_1\), a nonzero decomposable \(G\in\Lambda^qZ\), and \(z_0\in Z\) with \(Gz_0\neq0\). The family contains

\[
C_*=G+\Omega_1^s z_0.
\tag{10}
\]

Let \(v=w+u\), \(w\in W\), \(u\in Z\), and suppose \(C_*v=0\). The four contributions have distinct \(W\)-degrees \(1,q,0,q-1\), respectively:

\[
Gw,\qquad \Omega_1^s z_0w,\qquad Gu,\qquad \Omega_1^s z_0u.
\]

Their independence by \(W\)-degree gives \(Gw=0\), hence \(w=0\), since multiplication by the nonzero \(G\) is injective on the disjoint factor \(W\). It also gives \(z_0u=0\), since \(\Omega_1^s\neq0\), so \(u\in\mathbb Cz_0\). Finally \(Gu=0\) and \(Gz_0\neq0\) imply \(u=0\). Thus \(C_*:V\to\Lambda^{q+1}V\) is injective.

Injectivity is a nonempty open condition on the full affine parameter space

\[
\mathcal P=(\Lambda^2W)^2
\times\prod_{\substack{i,j\geq0\\i+j\leq s}}
\Lambda^{q-2i-2j}Z.
\]

This space is irreducible. Its incoming-injective open set therefore meets the nonempty open set of regular pencils from (5).

## Specialization

Write \(M=\binom{3q+2}{q+1}\). On the dense open intersection just obtained, incoming rank is \(N\), and the direct cycle theorem gives

\[
\operatorname{rank}d_C^{q+1}
=M-N-h_C^{q+1}
\leq M-N-2^q.
\]

The entries of \(d_C^{q+1}\) are polynomial in all parameters of (1). Every minor of size \(M-N-2^q+1\) therefore vanishes on a dense open subset of the irreducible parameter space, hence vanishes identically. This proves (2) for every datum, including a pair with degenerate forms, repeated pencil eigenvalues, or nontrivial Jordan structure.

Since the incoming rank is always at most \(N\), (2) then gives

\[
h_C^{q+1}
=M-\operatorname{rank}d_C^1-\operatorname{rank}d_C^{q+1}
\geq 2^q+N-\operatorname{rank}d_C^1
\geq2^q.
\]

Top exterior duality gives the equality at degree \(2q+1\) in (3). One could alternatively propagate just the weaker bound (3) using the polynomial block-diagonal matrix of the incoming and outgoing maps; the explicit injective witness is what also yields the uniform outgoing rank bound.

## Scope

The upstream [two-Darboux-power obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/tensor-square-counterexample/two-darboux-powers-universal-intersection-obstruction.md) proves a positive intersection of two power images in another dimension. Its [extension to all nondegenerate pairs](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/tensor-square-counterexample/two-symplectic-powers-uniform-intersection-corollary.md) supplies the same general pencil decomposition and polynomial-specialization mechanism. Neither source states the full-complex lower bound (3) for the mixed-power family (1); the present singleton sector, odd spectator map, and boundary exclusion are the additional steps.

This excludes the entire displayed family as a source of strong endpoint exactness. It does not imply an off-window cohomology class and adds no RC parameter case. A construction escaping this obstruction must use coefficient directions beyond polynomials in two fixed two-forms on the \(2q\)-dimensional factor, or a different dimension split.

In particular, adding fixed odd \(W\)-degree terms, such as \(\operatorname{vol}_A+\operatorname{vol}_B\) with \(W=A\oplus B\), moves outside (1) and may destroy the cycles. The theorem must not be applied to such a deformation merely because its additional perturbation has the displayed two-form structure.
