# Character-line review

Date: 2026-10-06. Reviewer: Lacia (`linear_cycle_review`), uninvolved in the construction. **Pass** for the cubic Schur identity, the vanishing on noncollinear primary characters, and the resulting support of actual cross-block exterior products. This review binds the complete [character-line source](conormal-character-line.md) at SHA-256 `2c4e5e9c6843a4d545dff9c1a42f934b2c2514ef5e8807b9343ed9b75493b338`. No source correction is required. No kernel-dimension bound, conormal inequality, incidence improvement, or new RC range follows from this partial theorem alone.

## Dependency and hypothesis

The source was read in full. Its [commuting-operator input](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md), [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-independent-review.md), [abstract-scope clarification](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-abstract-scope-clarification.md), [small-product theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-reachable-jump-small-products.md), [mixed-jet correction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-mixed-physical-jets-correction.md), and [single-character nilpotent example](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-actual-nilpotent-operator-counterexample.md) were also read in full. The existing rank certificates are accepted inputs and were not rerun. No numerical computation is needed for the new theorem.

The required open condition is global maximality of the actual map $m_B^q$ over the whole coefficient space $W=\Lambda^qV$. A maximum within a special coefficient family would not justify the proof. The stated hypothesis supplies the full maximal-rank open and hence the accepted identities $K^2=0$, the quotient operators $S_\kappa$, their symplectic self-adjointness, and their commutativity. Lower regularity is not needed for this structural result and is not silently assumed.

The characters of the generated unital algebra restrict to distinct linear forms on $K$: equality on all generators would imply equality on that algebra. Since $S_B=1$, all satisfy $\lambda_i(B)=1$. The primary projections are polynomials in commuting self-adjoint operators, so the primary summands are pairwise orthogonal and individually nondegenerate. These facts hold for primary blocks with nonzero nilpotent parts.

## Schur coefficient and sign

Use the matrix convention $\omega(u,v)=u^{\mathsf T}Jv$ on the chosen complement. If $z_\kappa=S_\kappa\delta$, then the upper-right column evaluates as
\[
\tau(\delta,u,\kappa)=\tau(\kappa,\delta,u)
=\omega(z_\kappa,u)=u^{\mathsf T}(-Jz_\kappa).
\]
The first equality is a three-cycle of an alternating trilinear form and has positive sign. Thus $R=-JZ$ exactly as stated, and $R^{\mathsf T}=Z^{\mathsf T}J$. The lower-right block is zero for every $t$ because the literal products of two elements of $K$ vanish.

Let $r=\dim U=\operatorname{rank}m_B^q$. The upper-left block $J+tH$ is invertible over $\mathbb C(t)$ because its constant term is invertible. Global maximality gives rank at most $r$ for the entire pencil over $\mathbb C(t)$: any larger nonzero minor would be nonzero at some complex value of $t$, contradicting the global maximum. Block elimination gives rank $r$ plus the rank of
\[
t^2R^{\mathsf T}(J+tH)^{-1}R.
\]
This matrix must therefore vanish identically. Expanding the inverse, its first two coefficients are
\[
t^2R^{\mathsf T}J^{-1}R-t^3R^{\mathsf T}J^{-1}HJ^{-1}R
=-t^2Z^{\mathsf T}JZ+t^3Z^{\mathsf T}HZ.
\]
In particular, the cubic coefficient has the positive sign under the source's convention. Its $(\kappa,\rho)$ entry is precisely
\[
\tau(\delta,S_\kappa\delta,S_\rho\delta)=0.
\]
The quadratic coefficient is consistent with the already accepted commutativity relation. All coefficient directions in the chosen complement are available; the argument is not confined to an orbit tangent or a physical derivation. Consequently it invokes no incorrect propagation of first-order covariance and discards none of the mixed-jet exterior correction.

The complement is arbitrary. Applying the same block argument after any change of complement proves the same identity using its lifts. The intrinsic assertions about distinct blocks and product support are checked separately below, so no choice-dependent three-form on the entire quotient is asserted.

## Polarization and nilpotent part

Take $u\in U_i$, $v\in U_j$, and $w\in U_\ell$ with the three indices distinct. The coefficient of $abc$ in the cubic identity with $\delta=au+bv+cw$ is the restriction $f$ applied after
\[
Y_\kappa Z_\rho-Y_\rho Z_\kappa
-X_\kappa Z_\rho+X_\rho Z_\kappa
+X_\kappa Y_\rho-X_\rho Y_\kappa.
\]
These are the six signed permutations of the three input vectors. The signs come from alternating $\tau$ back into the order $(U_i,U_j,U_\ell)$. Expanding the displayed operator $D_{\kappa,\rho}$ in the source gives exactly these terms; the two same-factor terms cancel by commutativity. Thus $f\circ D_{\kappa,\rho}=0$ has no missing symmetrization or sign.

On each primary block, write $S_\kappa=\lambda(\kappa)I+N_\kappa$. The $N_\kappa$ form a commuting nilpotent family and can be simultaneously made strictly upper triangular. Tensoring three such triangular bases makes every lifted nilpotent factor strictly upper triangular, and a polynomial in these factors with zero constant term is nilpotent. Hence
\[
D_{\kappa,\rho}=d_{\kappa,\rho}I+N
\]
with $N$ nilpotent and $d_{\kappa,\rho}$ exactly the determinant of character differences displayed in the source. If $d_{\kappa,\rho}\ne0$, this operator is invertible by a finite geometric series. This step uses no simultaneous diagonalization.

Noncollinearity of the three characters is equivalent to linear independence of $\lambda_j-\lambda_i$ and $\lambda_\ell-\lambda_i$. Independent linear functionals admit two evaluation vectors $\kappa,\rho\in K$ for which this determinant is nonzero. Thus $f=0$. Also, because all three characters take value one on $B$, every linear dependence among them has coefficients summing to zero; affine noncollinearity is consequently equivalent to their linear independence in $K^*$, as stated.

## Lift and actual product

The trilinear restriction on three distinct primary blocks is intrinsic even before invoking noncollinearity. Changing a lift in the first block by $a\in K$ changes the value by
\[
\tau(a,\widetilde v,\widetilde w)=\omega(S_av,w)=0,
\]
because $S_a$ preserves $U_j$ and $U_j\perp U_\ell$. The other one-lift changes have the same conclusion, and terms with two or more changed lifts vanish by $K^2=0$.

For two distinct blocks, the same calculation shows $\widetilde u\widetilde v$ annihilates every $a\in K$ under the perfect top pairing. The image of $m_B^q$ is precisely this annihilator: containment follows from $K=\ker m_B^q$, and the two spaces have the same dimension. Therefore there is a unique quotient class $z\in U$ satisfying
\[
\widetilde u\widetilde v=B\widetilde z.
\]
This is an identity in the actual exterior power $\Lambda^{2q}V$, not merely in a pairing quotient.

For any character $\lambda_\ell$ off the affine line through $\lambda_i,\lambda_j$, the index $\ell$ is distinct from both $i,j$. The established noncollinearity result gives
\[
\omega(z,w)=\operatorname{top}(B\widetilde z\widetilde w)
=\tau(\widetilde u,\widetilde v,\widetilde w)=0
\qquad(w\in U_\ell).
\]
Orthogonality and nondegeneracy on $U_\ell$ force the $U_\ell$ component of $z$ to vanish. This proves the claimed support on the affine character line.

The exact effect of replacing the two input lifts by $\widetilde u+a$ and $\widetilde v+b$, where $a,b\in K$, is
\[
(\widetilde u+a)(\widetilde v+b)-\widetilde u\widetilde v
=a\widetilde v+\widetilde u b
=B\bigl(S_av-S_bu\bigr).
\]
Here $ab=0$, and odd degree gives the minus sign in $\widetilde u b=-b\widetilde u$. Therefore $\Delta z=S_av-S_bu\in U_j+U_i$. Both endpoint characters lie on the stated affine line, proving that its support restriction survives all lift choices.

## Scope decision

The Schur and polarization argument also applies to an arbitrary alternating trilinear form at a globally maximal contraction point. A common radical may destroy injectivity of $\kappa\mapsto S_\kappa$, as the accepted clarification explains, but this new argument does not use that injectivity. The zero tensor gives a zero quotient and vacuous assertions. Thus the narrower abstract comparison made here does not repeat the earlier unqualified injectivity claim. Literal wedge multiplication and the identity in $\Lambda^{2q}V$ are the exterior-specific content of the product conclusion.

The cited nilpotent cubic is an accepted actual globally maximal-rank example with a single joint character, so global maximality alone cannot force several noncollinear characters. The theorem supplies no noncollinear triple when there is one character or when all characters lie on a single affine line. It neither proves that $S(K)$ is closed under operator multiplication nor removes nilpotent primary parts. No incidence estimate or dimension inequality is inferred from those unresolved cases. The frozen source passes with exactly this structural scope.
