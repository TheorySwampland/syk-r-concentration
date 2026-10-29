# Eta incidence through the actual coefficient-span image

Date: 2026-10-28. Status: the coefficient-span incidence theorem, the uniform small-support and border-rank exclusions, and the precise actual-source interface below are proved. A dimension bound on all remaining actual coefficient-span strata is not proved. No complete even-kernel elimination or RC conclusion is asserted.

The unit [entry](../ENTRY.md) was reread in full. This note refines [the single-coefficient incidence argument](pfaffian-eta-kernel-incidence.md) for the actual second compound. It uses no finite physical instance or numerical exterior rank computation. The fourth-shadow geometry is developed separately in [the fourth-shadow note](eta-fourth-shadow.md); the actual low-rank compound constraint is developed in [the coefficient-stratum note](eta-compound-coefficient-stratum.md).

## The actual source and its coefficient span

Let \(q=2h+1\), let \(\dim U=q\), and put

\[
A=\Lambda^2U,\qquad a=\dim A=\binom q2,\qquad
W=Z\oplus\mathbb Cz,\qquad \dim Z=2q+2,\qquad b=q-1.
\tag{1}
\]

The body is the same quaternionic body \(Z=E\otimes\mathbb C^2\), with \(\dim E=q+1\). The matrix \(\Omega\) is an actual ternary linear alternating net in its fixed body three-space. On the established generic spectator open, the complete remaining raw source is

\[
X_\Omega=
\ker\!\left[
\Lambda^2\Omega:
A\otimes\Lambda^bZ
\longrightarrow
A^*\otimes\Lambda^{b+4}Z
\right].
\tag{2}
\]

This is the actual full kernel. Its canonical-next part, equal to \(P\wedge U\) on the generic-net open for \(q\ge7\), is not substituted for (2). The noncanonical even conductor source remains included.

For \(0\ne x\in A\otimes\Lambda^bZ\), define

\[
S_x=\operatorname{im}\!\left[A^*\xrightarrow{x}\Lambda^bZ\right],
\qquad t(x)=\dim S_x.
\tag{3}
\]

Thus \(S_x\) is independent of the chosen auxiliary basis. The eta equation is exactly

\[
\eta x=0
\quad\Longleftrightarrow\quad
\eta\alpha=0\ \text{for every }\alpha\in S_x.
\tag{4}
\]

In particular, different tensors with the same coefficient span impose identical equations on eta. Counting every such tensor as an independent incidence parameter loses information.

## Exact eta rank

For a coefficient space \(S\subseteq\Lambda^bZ\), set

\[
R(S)=\dim\bigl(S\wedge\Lambda^4W\bigr).
\tag{5}
\]

The rank of the common eta evaluation is precisely \(R(S)\). Indeed the target degree is \(q+b=2q-1\), whose complementary degree in \(W\) is four. Under the perfect top exterior pairing, the transpose of

\[
\Lambda^qW\longrightarrow
\operatorname{Hom}(S,\Lambda^{2q-1}W),
\qquad
\eta\longmapsto(\alpha\mapsto\eta\alpha)
\]

has image \(S\wedge\Lambda^4W\). Thus

\[
\boxed{\operatorname{codim}_{\Lambda^qW}
\{\eta:\eta S=0\}=R(S).}
\tag{6}
\]

The spectator is retained exactly:

\[
\boxed{
R(S)=
\dim(S\wedge\Lambda^4Z)
+\dim(S\wedge\Lambda^3Z).}
\tag{7}
\]

Both summands are direct because the second has the factor \(z\). Equivalently, Hodge duality inside \(Z\) turns (7) into the sum of the fourth and third lower shadows of a \((q+3)\)-form space. Replacing (7) by a fourth shadow in \(Z\) alone discards genuine eta equations.

## Incidence over the coefficient-span image

Fix \(\Omega\). For each \(1\le t\le a\), let

\[
\Sigma_t(\Omega)=
\left\{
S_x\in\operatorname{Gr}(t,\Lambda^bZ):
0\ne x\in X_\Omega,\ t(x)=t
\right\}.
\tag{8}
\]

This is a constructible image. Stratify it further by the integer \(R(S)\):

\[
\Sigma_{t,r}(\Omega)=\{S\in\Sigma_t(\Omega):R(S)=r\}.
\tag{9}
\]

There are finitely many such strata. On each stratum, the eta-annihilator is a vector bundle of rank \(\dim\Lambda^qW-r\). Consequently

\[
\boxed{
\dim\Sigma_{t,r}(\Omega)<r
\text{ for every nonempty stratum}
\quad\Longrightarrow\quad
X_\Omega\cap\ker(\eta\wedge-)=0
\text{ for generic full }\eta.}
\tag{10}
\]

To prove this, form the incidence of \((S,\eta)\) with \(S\in\Sigma_{t,r}(\Omega)\) and \(\eta S=0\). Its dimension is

\[
\dim\Sigma_{t,r}(\Omega)+\dim\Lambda^qW-r
<\dim\Lambda^qW.
\]

Its image has closure of smaller dimension. The finite union of these closures is proper, and (4) proves (10). Properness of the constructible image (8) is not needed.

There is an exact comparison with the projective-source count. On a constant-rank stratum of the span map, its fiber over \(S\) is an open subset of

\[
\mathbb P\!\left(X_\Omega\cap(A\otimes S)\right).
\tag{11}
\]

The openness is the condition that all of \(S\) is spanned. Thus if this intersection has dimension \(f\), the span image has dimension equal to the corresponding projective-source stratum dimension minus \(f-1\). This is an actual dimension reduction, not an estimate by the ambient determinantal variety.

The criterion still requires a bound on the image (8). An ambient rank-\(t\) tensor dimension, or the dimension of an independently chosen Grassmannian, does not provide that actual bound.

There is now an explicit sharp numerical budget for every possible actual \(t\). Put \(e=q+3\) and write uniquely

\[
t=\frac{\ell(2e+3-\ell)}2+u,
\qquad 0\le u<e+1-\ell.
\]

The [full spectator shadow formula](eta-fourth-shadow.md#sharp-spectator-minimum-throughout-the-actual-rank-range) gives

\[
\boxed{
R(S)\ge B_q(t):=
\binom{e+3}{6}-\binom{e+3-\ell}{6}
+\binom{e+2-\ell}{5}-\binom{e+2-\ell-u}{5},
\qquad 1\le t\le\binom q2.}
\tag{11a}
\]

This is the exact minimum over arbitrary coefficient spaces inside the actual \(Z\), with the spectator retained. Thus \(\dim\Sigma_t(\Omega)<B_q(t)\) is a convenient sufficient form of (10). The refined \(r\)-stratification can still be stronger when the actual equations exclude numerical minimizers.

## Dependence on the net

Let \(G\) be an irreducible finite-type space of actual nets, restricted to the common established opens. Define the relative \(\Sigma_{t,r}\subseteq G\times\operatorname{Gr}(t,\Lambda^bZ)\) by the same actual kernel (2). Suppose its generic fiber dimension over \(G\) is at most \(d_{t,r}\).

If

\[
d_{t,r}<r
\tag{12}
\]

for every nonempty stratum over the generic net, the bad incidence has dimension strictly less than \(\dim G+\dim\Lambda^qW\). Hence generic \((\Omega,\eta)\) satisfies the desired raw injection. The net dimension is present on both sides of this comparison and does not have to be added to (12).

A different assertion, one eta working simultaneously for every net in a prescribed family, would require the stronger bound

\[
\dim G+d_{t,r}<r.
\tag{13}
\]

These two quantifiers are distinct. The physical generic-pair argument needs (12), together with its actual common-open hypotheses.

The zero set of \(\Lambda^2\Omega x\) and \(\eta x\) in the full projective source is closed. Therefore once the generic-pair incidence has smaller dimension, projective projection also gives the expected nonempty open of good pairs. No coefficient-dependent source is removed by fixing it before the incidence.

## Uniform exclusion of small exterior support

The source-span condition can be pruned before using any compound equation. For generic full eta, no nonzero alpha of body degree \(b=q-1\) and essential support at most \(q+3\) is eta-closed:

\[
\boxed{
\eta\alpha=0,\quad
0\ne\alpha\in\Lambda^{q-1}Z
\quad\Longrightarrow\quad
\dim\operatorname{supp}(\alpha)\ge q+4.}
\tag{14}
\]

Here the essential support is the smallest vector subspace \(H\subseteq Z\) with \(\alpha\in\Lambda^bH\). To prove (14), parameterize every forbidden alpha by

\[
H\in\operatorname{Gr}(q+3,Z),
\qquad
[\alpha]\in\mathbb P(\Lambda^{q-1}H).
\]

The projective parameter space has dimension at most

\[
(q+3)(q-1)+\binom{q+3}{4}-1.
\tag{15}
\]

Every nonzero alpha has eta-evaluation rank at least

\[
R_0=\binom{q+4}{4}.
\tag{16}
\]

This is the established monomial-degeneration bound, and applies to all alpha in (15). The difference between (16) and (15) is

\[
\binom{q+3}{3}-(q+3)(q-1)+1
=\frac{(q+3)(q^2-3q+8)}6+1>0.
\tag{17}
\]

Thus the incidence of eta-closed alpha in this projective family cannot dominate eta space. The conclusion holds simultaneously for every alpha in that family, and hence for every actual coefficient span \(S_x\). It is not a statement only about a selected coefficient of a selected source.

## Uniform exclusion of small Grassmann border rank

There is a complementary global pruning. Let \(\sigma_s\) be the \(s\)-th secant variety of the decomposable \(b\)-form Grassmannian in \(\mathbb P(\Lambda^bZ)\), including its tangent and higher limiting points. Its dimension is at most

\[
s\bigl(b(\dim Z-b)+1\bigr)-1
=s(q^2+2q-2)-1.
\tag{18}
\]

Using the same rank bound (16), generic eta avoids every nonzero alpha in \(\sigma_s\) whenever

\[
s(q^2+2q-2)\le\binom{q+4}{4}.
\tag{19}
\]

In particular, put

\[
s_q=\left\lfloor
\frac{\binom{q+4}{4}}{q^2+2q-2}
\right\rfloor.
\]

Then every nonzero coefficient in any eta-closed actual source satisfies

\[
\boxed{\operatorname{border\,rank}_{\mathrm{Gr}}(\alpha)>s_q.}
\tag{20}
\]

The proof uses the projective secant parameter space and the same incidence calculation; it does not identify exterior flattening rank with secant rank. Condition (20) is a border-rank statement in its own right.

For \(q\ge5\), (19) holds for \(s=2\). Thus every coefficient-span family containing a decomposable form, a secant sum of two decomposable forms, or a tangent degeneration of such a sum is uniformly eta-excluded. This removes, in particular, the beta equality locus and the secant/tangent pencil loci in the fourth-shadow classification. A general high-rank coefficient space need not meet those loci.

## What remains actual

Equations (10) and (12) are sufficient incidence criteria for the full raw source, with its coefficient dependence retained. Equations (14) and (20) delete concrete geometric strata uniformly. They do not bound the dimension of the remaining \(\Sigma_{t,r}(\Omega)\).

The completed [actual coefficient-stratum theorem](eta-compound-coefficient-stratum.md), using [the body rank-two exclusion](spin-body-rank-two-exclusion.md), proves the stronger statement

\[
\boxed{\Sigma_1(\Omega)=\varnothing
\quad\text{for generic actual nets and odd }q\ge9.}
\tag{20a}
\]

It retains every auxiliary bivector, including bivectors depending on the net. The body theorem first forces the auxiliary quadratic span of any rank-one source to have dimension at most three. A nondecomposable auxiliary bivector would then give a basepointfree quadratic map of degree four on the coefficient plane. Its spanning generic fiber forces a fixed image annihilated by every Pfaffian vector, contradicting the actual Pfaffian span. For a decomposable bivector, the nonzero alternating-scalar branch is the Pfaffian length-two case. The zero alternating-scalar branch reduces either to a nonsingular body square or to a compression pair \(A_2,H_3\) with \(\Omega_iA_2\subset H_3\subset A_2^\perp\). The latter actual-net incidence has codimension at least \(q-8>0\). The theorem does not replace the three correlated matrices by independent compound coefficients.

There is a useful immediate shadow consequence. Work on the eta open from (14), so any span containing a decomposable coefficient is already excluded. Every remaining two-dimensional coefficient subspace has first lower shadow at least \(2(q+4)+1\): the smaller beta, secant, and tangent first-shadow strata all contain decomposable vectors. The sharp numerical iteration in the fourth-shadow note therefore gives

\[
\boxed{
R(S)\ge C_q:=
\binom{q+4}{4}+\binom{q+3}{4}
+\binom{q+1}{3}+\binom q3
}
\tag{20b}
\]

for every remaining coefficient space \(S\) of dimension at least two, by choosing any two-dimensional subspace. For the individual rank-\(t\) incidence budget one may consequently use

\[
\boxed{R(S)\ge\max\{B_q(t),C_q\}}
\tag{20c}
\]

after the uniform decomposable-coefficient pruning. In particular, a complete actual raw-kernel bound \(\dim X_\Omega\le C_q\) would now suffice for generic eta injection, as would the stronger and more flexible span-image inequalities (10) with (20c). No such complete raw-kernel bound is asserted.

All symplectic body types remain present until an actual-net argument removes them. In particular, if a surviving raw channel had dimension exceeding the total eta target

\[
\dim A\cdot\dim\Lambda^{2q-1}W
=\binom q2\binom{2q+3}{4},
\tag{21}
\]

eta could not be injective on that channel for any choice of eta. The span-image refinement cannot overcome this elementary obstruction. Its purpose is to improve the quartic single-coefficient threshold for intermediate actual strata, not to replace the missing high-type theorem.

For odd \(q\ge9\), a proof of (12) for every remaining actual stratum would combine with the saved cubic primitive theorem to give the desired second-compound injection on eta cohomology. The incoming eta target boundary remains that of the primitive theorem. The present note does not claim the remaining incidence inequalities.
