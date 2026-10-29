# The boundary of the persistent eta symbol

Date: 2026-10-28. Status: the whole-range common-factor construction below is proved. It shows that the full body-ideal inclusion, eta-cycle equations, and the literal quadratic persistent-section identity do not by themselves exclude any possible coefficient rank. The construction is not asserted to lie in the actual compound kernel or to arise as a persistent leading section.

The unit [entry](../ENTRY.md) was reread in full. This note uses the actual full-ideal source inclusion from [the adjacent primitive theorem](spin-compound-adjacent-primitive.md) and the exact scope of [the derived compound identity](pfaffian-derived-compound.md). It uses no finite physical instance or numerical matrix rank.

## The retained condition

Let \(q\ge9\) be odd, let \(\dim U=q\), and put

\[
A=\Lambda^2U,\qquad a=\binom q2,\qquad
W=Z\oplus\mathbb Cz,\qquad \dim Z=2q+2.
\tag{1}
\]

Keep the actual ternary body space

\[
\mathcal L=\operatorname{span}(B_+,B_0,B_-)
\subset\Lambda^2Z.
\]

On the proved generic-net open, every raw second-compound source has all coefficients in the summed ideal

\[
I=\mathcal L\,\Lambda^{q-3}Z.
\tag{2}
\]

This is the sum of three images, not the image of a common scalar factor. The construction below deliberately uses one subspace of that actual ideal; it does not replace (2) by an equality with that subspace.

For a polynomial or rational kernel section over the full independent-entry family, the accepted variation theorem gives the literal identity

\[
a\Omega a=0\quad\text{in}\quad
\operatorname{Mat}(U)\otimes\Lambda^{2q}W.
\tag{3}
\]

The coefficients of \(a\) have even exterior degree \(q-1\). For two such sections the polarized identity is

\[
a\Omega b+b\Omega a=0.
\tag{4}
\]

If a genuine section approaches a special ternary net as
\(a(t)=t^r(a_r+t a_{r+1}+\cdots)\), its first nonzero coefficient satisfies \(a_r\Omega_0a_r=0\). This is a necessary condition on that leading limit. The statement does not impose (3) on every vector of the special raw kernel.

## An actual body subspace with one vector factor

Choose a nonzero \(v\in Z\). The actual mixed body form \(B_0\) is nondegenerate on \(Z\). Define

\[
I_v=v\wedge B_0\wedge\Lambda^{q-4}Z
\subset I\cap\Lambda^{q-1}Z.
\tag{5}
\]

The image of \(B_0\) in the odd-dimensional quotient \(Z/\mathbb Cv\) has rank \(2q\). Choose a decomposition of that quotient into a symplectic \(2q\)-space and its one-dimensional radical. Ordinary Lefschetz injection on both summands gives

\[
\overline B_0:
\Lambda^{q-4}(Z/\mathbb Cv)
\hookrightarrow
\Lambda^{q-2}(Z/\mathbb Cv).
\tag{6}
\]

The relevant symplectic degrees are \(q-4\) and \(q-5\), both below the injective endpoint \(q-1\). Wedging with \(v\) identifies the quotient exterior space with the subspace having factor \(v\). Therefore

\[
\boxed{\dim I_v=\binom{2q+1}{q-4}.}
\tag{7}
\]

No source representative or choice of a body-ideal decomposition is discarded in this dimension computation.

## A large eta-closed subspace for every eta

For any \(\eta\in\Lambda^qW\), set

\[
F_v(\eta)=I_v\cap\ker(\eta\wedge-).
\tag{8}
\]

Every eta product of an element of \(I_v\) still has the factor \(v\). Thus the image is contained in

\[
v\wedge\Lambda^{2q-2}(W/\mathbb Cv),
\]

whose dimension is \(\binom{2q+2}{4}\). Consequently

\[
\boxed{
\dim F_v(\eta)\ge
\binom{2q+1}{q-4}-\binom{2q+2}{4}.}
\tag{9}
\]

This lower bound is larger than the entire auxiliary coefficient-rank cap \(a\), uniformly for \(q\ge9\). Indeed \(5\le q-4\le q\), so binomial monotonicity gives

\[
\binom{2q+1}{q-4}\ge\binom{2q+1}{5}.
\]

The exact comparison is

\[
\binom{2q+1}{5}-\binom{2q+2}{4}
=
\binom{2q+1}{4}\,
\frac{2(q^2-5q-1)}{5(q-1)}.
\tag{10}
\]

The scalar factor is greater than one, because

\[
2q^2-15q+3
=
2(q-9)^2+21(q-9)+30>0.
\]

Finally,

\[
\frac{\binom{2q+1}{4}}{\binom q2}
=\frac{4q^2-1}{3}>1.
\]

Combining these identities yields

\[
\boxed{\dim F_v(\eta)>\binom q2
\quad\text{for every eta and every odd }q\ge9.}
\tag{11}
\]

This is a uniform scalar argument, not a calculation at selected physical parameters.

## Every coefficient rank survives the retained conditions

All elements of \(F_v(\eta)\) share the vector factor \(v\). Hence

\[
\boxed{F_v(\eta)\wedge F_v(\eta)=0.}
\tag{12}
\]

For any \(1\le t\le a\), choose a \(t\)-plane \(S\subset F_v(\eta)\), independent auxiliary bivectors \(A_1,\ldots,A_t\), and a basis \(\alpha_1,\ldots,\alpha_t\) of \(S\). Then

\[
a_S=\sum_{i=1}^t A_i\otimes\alpha_i
\tag{13}
\]

has coefficient span exactly \(S\), coefficient rank exactly \(t\), and satisfies

\[
\eta a_S=0,\qquad
a_S\in A\otimes I,\qquad
a_S\Omega a_S=0
\tag{14}
\]

for every alternating matrix \(\Omega\) of two-forms. The last assertion follows term by term from (12), and so holds even for full independent entries, not only for the ternary body specialization. The polarized identity (4) likewise holds between every pair of tensors in \(A\otimes F_v(\eta)\).

These are genuinely distinct coefficient spans. For fixed eta they range over

\[
\operatorname{Gr}\bigl(t,F_v(\eta)\bigr),
\qquad
\dim=t\bigl(\dim F_v(\eta)-t\bigr).
\tag{15}
\]

Thus this conclusion does not count multiple tensors imposing identical eta equations. On each constant-rank eta stratum, the spaces \(F_v(\eta)\) form an algebraic kernel bundle, and the relative Grassmann family in (15) dominates that eta stratum. Equation (11) ensures that every requested rank occurs over every eta.

For generic eta, the previously proved support and border-rank pruning still applies to every nonzero element of \(F_v(\eta)\). In particular, these spaces do not evade those theorems by retaining a small-support or low-border-rank coefficient. They instead show that a common vector factor can coexist with broad essential support and large border rank.

## The missing actual condition

The construction does not impose

\[
\Omega a_S\Omega=0,
\tag{16}
\]

or its cohomological version with the unique three-form eta repair. It also does not supply the differentiated source transport needed to realize \(a_S\) as the first term of a full-entry kernel section.

At coefficient rank one, the actual generic-net theorem already excludes every nonzero tensor (13) satisfying (16). The examples above therefore cannot be promoted to actual raw sources even in that simplest rank. At higher rank, cancellation between the correlated compound responses remains the central condition.

The conclusion is precise: the ideal inclusion, eta cycles, and the literal quadratic identity, even with all its polarizations, leave coefficient-span families of every possible rank. A successful bound on the actual \(\Sigma_2\), or on its persistent leading-limit subfamily, must use (16), its retained repair, or genuine source transport in addition to those three necessary conditions.

No actual kernel counterexample, full even-sector obstruction, RC conclusion, RESULT edit, or commit is asserted.
