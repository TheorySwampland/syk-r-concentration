# Coefficient connection and the actual exterior action

Date: 2026-10-07. Author: Lacia, `/root/coefficient_cycle_constraints`. Status: terminal exploratory handoff. An independent contributor checked the contraction sign, connection independence, actual quotient, annihilator, radial-only tangent statement, and curvature identity; root also read the complete note and found no defect. This is bounded contributor checking, not a canonical-result acceptance review. The unit entry, input guide, fixed `conj:RC`, accepted universal-cycle and Veronese results, current route checkpoint, and the [principal-resolution test](principal-resolution-mechanism.md) were read. The Markdown style skill is applied. No finite rank computation, coefficient-degree search, source replay, or new concentration case is used.

The new constraint is intrinsic variation of the actual cohomology as a module over the fixed exterior algebra. It is visible after quotienting the actual incoming boundaries, whereas generic matrix ranks do not see it. A natural proposed strengthening of coefficient differentiation—an integrable connection preserving that exterior action—is impossible already on the complete nonzero coefficient family at $N=q+1$. The contradiction persists after taking cohomology. Unlike the earlier strict chain-level obstruction, radial coefficient variation is trivial after this quotient; precisely the nonradial directions obstruct module triviality in this example.

This does not establish the moving lower edge. The calculation isolates what ordinary coefficient flatness loses and rules out one overly strong replacement premise.

## Actual cohomology family

Let $E=\Lambda V$, let $q\ge3$ be odd, and let $\mathscr U\subset E^q$ be an open set on which every multiplication rank is constant. Write

\[
d_C=M_C,\qquad
\mathscr H_C^p=\frac{\ker(d_C:E^p\to E^{p+q})}{d_CE^{p-q}}.
\]

The kernels and boundary images are vector subbundles on $\mathscr U$, so the graded quotient $\mathscr H$ is a vector bundle. The fixed exterior multiplication operators induce a graded algebra action

\[
\rho_C:E\longrightarrow\operatorname{End}(\mathscr H_C).
\tag{1}
\]

All module statements below concern this quotient. In particular, they do not replace the boundary image by a fixed subspace, or treat a rational kernel as cohomology before dividing by its incoming image.

For $\lambda\in V^*$, exterior contraction satisfies the chain identity

\[
\iota_\lambda d_C+d_C\iota_\lambda=M_{\iota_\lambda C}.
\tag{2}
\]

Indeed, $\iota_\lambda(C\alpha)=(\iota_\lambda C)\alpha-C\iota_\lambda\alpha$ because $q$ is odd. Thus, if $C\alpha=0$,

\[
(\iota_\lambda C)\alpha=C\iota_\lambda\alpha
\tag{3}
\]

is an actual incoming boundary. Consequently

\[
\rho_C(\iota_\lambda C)=0.
\tag{4}
\]

This is the contraction, or Jacobian, annihilator relation. It holds for every $C$, independently of genericity. By comparison, differentiation of a local cycle in every degree-$q$ coefficient direction gives $E^q\mathscr H_C=0$ on $\mathscr U$.

## Forced module variation

Choose any degree-preserving connection $\nabla$ on $\mathscr H$ locally on a rank chart; flatness is not required. For a constant coefficient direction $B\in E^q$ and a fixed $a\in E$, define

\[
\Theta_B(a)=[\nabla_B,\rho(a)].
\tag{5}
\]

This commutator is an endomorphism, not a differential operator, because $\rho(a)$ is linear over coefficient functions. It is the covariant derivative of the exterior action. It obeys

\[
\Theta_B(ab)=\Theta_B(a)\rho(b)+\rho(a)\Theta_B(b).
\tag{6}
\]

There is no parity sign in (6), since the parameter derivative has exterior degree zero.

**Proposition.** At every $C\in\mathscr U$,

\[
\boxed{\quad
\Theta_B(\iota_\lambda C)=-\rho_C(\iota_\lambda B).
\quad}
\tag{7}
\]

Moreover, the value on the left is independent of the choice of connection.

**Proof.** The argument of $\rho$ in (4) varies linearly with $C$. Differentiate the identically zero endomorphism section $\rho_C(\iota_\lambda C)$ along $B$. The ordinary product rule gives

\[
0=\Theta_B(\iota_\lambda C)+\rho_C(\iota_\lambda B).
\]

If $\nabla$ is changed to $\nabla+K$, then $\Theta_B(a)$ changes by $[K_B,\rho_C(a)]$. At $a=\iota_\lambda C$ this commutator is zero by (4). $\square$

Thus the variation of the action on its contraction annihilators cannot be removed by changing the vector-space trivialization. The right-hand side can be nonzero even though every matrix rank and every cohomology dimension is locally constant.

Let

\[
J_C=\operatorname{Ann}_E(\mathscr H_C),
\qquad
\mathcal P_C=\{B\in E^q:\iota_\lambda B\in J_C^{q-1}
\text{ for every }\lambda\in V^*\}.
\tag{8}
\]

If the module deformation along $B$ is trivial to first order, then

\[
B\in\mathcal P_C.
\tag{9}
\]

Here first-order triviality means an isomorphism of graded $E$-modules from the actual cohomology over $C+\varepsilon B$, $\varepsilon^2=0$, to the constant module $\mathscr H_C\otimes\mathbb C[\varepsilon]/(\varepsilon^2)$, reducing to the identity at $\varepsilon=0$. Such an isomorphism supplies a trivialization with $\Theta_B(a)=0$ for every fixed $a\in E$, so (7) proves (9). Membership in $\mathcal P_C$ is only a necessary condition in general.

In particular, if a connection preserved the fixed action in every coefficient direction, then

\[
E^{q-1}\mathscr H_C=0.
\tag{10}
\]

For every degree-$(q-1)$ exterior monomial $a$ one can choose a basis vector outside its support, obtaining $a=\iota_\lambda B$ for an actual $B\in E^q$; here $N\ge q$. Equation (7) then proves (10). This consequence holds without assuming that the proposed connection is flat.

## Full generic counterexample to strict compatibility

Take $N=q+1$. Every nonzero $q$-form is decomposable. Write

\[
V=U\oplus\mathbb Cz,\qquad \dim U=q,
\qquad C=\operatorname{vol}_U.
\]

Every nonzero coefficient has the same ranks: multiplication has rank one in source degrees zero and one and vanishes in every higher source degree. Hence the entire punctured coefficient space is a common maximal-rank open.

The actual cycle and boundary spaces are

\[
\operatorname{Ann}_E(C)=\Lambda^{\ge1}U\otimes\Lambda(z),
\qquad
(C)=\mathbb CC\otimes\Lambda(z).
\]

Therefore the cohomology, with its actual $E$-module action, is

\[
\mathscr H_C\cong
\left(\bigoplus_{a=1}^{q-1}\Lambda^aU\right)\otimes\Lambda(z).
\tag{11}
\]

**Lemma.** Its degree-$(q-1)$ annihilator and the space (8) are

\[
J_C^{q-1}=\Lambda^{q-1}U,
\qquad \mathcal P_C=\mathbb CC.
\tag{12}
\]

**Proof.** Every element of $\Lambda^{q-1}U$ kills (11): after multiplying by a positive-degree $U$ factor, the result either vanishes or is a multiple of $C$, hence a boundary, with or without the $z$ factor.

Conversely, decompose an arbitrary degree-$(q-1)$ form as $a+zb$, with $a\in\Lambda^{q-1}U$ and $b\in\Lambda^{q-2}U$. If $b\ne0$, choose $u\in U$ with $bu\ne0$. Its product with the class of $u$ has nonzero component $zbu\in z\Lambda^{q-1}U$. In degree $q$, the incoming boundary is precisely $\mathbb CC$, so $zbu$ survives the quotient. The contribution $au$ is already a boundary. Hence $a+zb$ does not annihilate the module. This proves the first equality.

Now write $B=tC+zD$, with $D\in\Lambda^{q-1}U$. For $\lambda\in U^*$ extended by $\lambda(z)=0$,

\[
\iota_\lambda B=t\iota_\lambda C-z\iota_\lambda D.
\]

If every such contraction belongs to $\Lambda^{q-1}U$, all contractions of $D$ vanish, so $D=0$. Conversely, every multiple of $C$ has the required contraction property. $\square$

It follows that the first-order module-trivial directions are **exactly radial**. Necessity follows from (9) and (12). Sufficiency follows because replacing $C$ by $(1+\varepsilon t)C$ leaves both its kernel and its boundary image unchanged.

In fact the graded $E$-module distinguishes all projective coefficients in this family. Its annihilator recovers $\Lambda^{q-1}U$, which recovers $U$, and therefore the line $\mathbb CC$. In particular, there is no action-preserving connection on any nonempty open subset of the full coefficient family: the coefficient tangent space has dimension $q+1$, while only its radial line can be module-trivial. Open subsets of a radial line do admit such connections; the impossibility is specifically for full-dimensional coefficient opens at $N=q+1$.

This is a generic example for its actual $(N,q)$, not a sparse family asserted to be generic in a larger dimension. It does not contradict concentration. All its nonzero cohomology degrees $1,\ldots,q$ lie in the allowed closed window $[1/2,q+1/2]$.

## Integrability and the remaining distinction

Flatness alone is available on a local vector-space frame of $\mathscr H$. It makes no assertion that $\Theta=0$. For constant parameter directions $B,D$ and constant $a\in E$, the exact compatibility identity is

\[
\nabla_B^{\operatorname{End}}\Theta_D(a)
-\nabla_D^{\operatorname{End}}\Theta_B(a)
=[F_\nabla(B,D),\rho(a)],
\tag{13}
\]

where $F_\nabla$ is the curvature. This follows from the commutator Jacobi identity. For a flat connection the two covariant derivatives agree; the individual $\Theta_B$ need not vanish. In a local flat frame, (13) is simply commutation of mixed derivatives of the moving action matrices.

The actual exterior relations also remain valid:

\[
\rho(v)\rho(w)+\rho(w)\rho(v)=0.
\]

Differentiating them gives the corresponding derivation relations (6), automatically satisfied by the actual moving module. Keeping these relations is necessary, but integrability supplies no justification for freezing the action. Equation (7) gives an explicit obstruction to doing so.

The [principal-resolution test](principal-resolution-mechanism.md) already proves that all-order coefficient-transfer vanishing is equivalent to maximal ranks. Its strict chain-level no-go excludes even radial changes because a degree-zero $E$-linear automorphism of the free rank-one module $E$ is scalar. The present calculation is different: it takes the actual incoming quotient first, allows the radial change, and detects every nonradial change in the full generic $N=q+1$ family. Thus its obstruction is intrinsic to the cohomology module, rather than only the free chain module.

For a hypothetical lowest off-window class, (7) and (9) remain valid and constrain the deformation of its exterior descendants. They provide no lower bound on $\rho(E^{q-1})$, no dimension estimate for $J_C^{q-1}$ or $\mathcal P_C$ in the unresolved range, and no contradiction to existence of that class. Imposing a strictly action-preserving connection on such classes would therefore be an additional unproved premise, not a consequence of coefficient genericity. The universal version of that premise has now been disproved.

This pass stops at that exact constraint and impossibility result. It does not propose further low coefficient-degree expansion, a finite rank calculation, or a new GCW/RC claim. A forward use would need a separate principal theorem relating the varying annihilator or the deformation map in (7) to the physical support of $\mathscr H$; ordinary coefficient flatness and abstract self-duality do not supply one.
