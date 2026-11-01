# Generic injection on the complete scalar depth three channel

Date: 2026-11-01. Status: a complete uniform derivation for every $h\ge4$, pending independent review. The exceptional auxiliary size $h=4$ is included through its full joint normal, with all cross couplings retained. No physical parameter enumeration or numerical exterior-rank certificate is used.

The [entry](../ENTRY.md) was reread in full. This theorem uses the entire scalar body channel $M_{3,0}$, without a coefficient-rank or body-shadow restriction.

## Actual statement

Put $q=2h+1$, $U=\operatorname{Sym}^{2h}\mathbb C^2$, and let $\Omega_g$ be an invertible relative coefficient recombination of the actual spin net $xF-yH-zE$. Then

$$
\boxed{
\Lambda^2\Omega_g:
\Lambda^2U\otimes(M_{3,0})_2
\longrightarrow\Lambda^2U^*\otimes(M_{3,0})_4
\text{ is injective for generic }g,\qquad h\ge4.}
\tag{1}
$$

The source is $S_2$ of dimension six and the target is its actual quotient $S_4/\mathcal H_4$, also of dimension six. Its physical symplectic multiplicity is

$$
W_h=V_{\operatorname{Sp}_{2h+2}}(2^{h-2}).
$$

All of $W_h$ is restored by tensoring (1), so the theorem closes that entire physical channel. A relative witness is an actual ternary net, and the same nonzero determinant supplies a nonempty open in the full net parameter space.

## Complete matched kernel

The [scalar-depth-three spectrum](scalar-depth-three-spectrum.md) computes every stable total-spin block and every representation boundary. For $h\ge5$, all boundaries are invertible. The possible stable kernel representations are exactly the odd roots of its quartic $P(n(n+2),T(T+1))$ and the even roots

$$
T=h,\qquad T(T+1)=2h(h+1)+2,
$$

with only the stated parity and actual representation range retained. Every kernel representation has highest multiplicity one: the actual axial cofactor is nonzero at each determinant zero.

There are finitely many such representations. No assumption about the number of integer quartic solutions is used; the quartic has at most four nonnegative spin candidates, and each even equation has at most one.

## The actual normal is nonsingular on the full kernel

For the actual axial direction, the derivative is

$$
-xyFH+2y^2HH+yzHE.
$$

The spectrum note computes its full Frobenius cofactor against the same actual quotient. Its odd resultant is strictly nonzero for $T\ge3$, and both even-family reductions are nonzero in the present range. Consequently, on each matched kernel representation $R_T$, the self-projection of the full first normal is a nonzero equivariant spin-two tensor.

The scalar part of a relative coefficient change only rescales the matched net and gives zero from kernel to cokernel. The nonzero contribution is therefore a genuine symmetric-traceless relative coefficient direction, not a perturbation of independent compound entries.

The [gap theorem](scalar-depth-three-gap.md), together with the [boundary theorem](scalar-depth-three-boundary.md), gives

$$
T>3,\qquad |T-T'|>2\quad\text{for distinct matched kernel spins},
\qquad h\ge5.
\tag{2}
$$

By Clebsch--Gordan, the actual spin-two normal has no cross terms between distinct representations in (2). On each individual representation its nonzero self-projection is a scalar multiple of the standard quadrupole space, since that tensor type occurs once in $\operatorname{End}(R_T)$.

The [quadrupole repair theorem](quadrupole-repair.md) gives a nonsingular member of that space for every integer spin other than three. One may use

$$
3J_z^2-T(T+1)I+\frac\epsilon2(J_+^2+J_-^2).
$$

For each of the finitely many kernel representations its determinant is a nonzero polynomial in $\epsilon$. Choose one common value away from their finite union of zero sets. This is one actual relative coefficient direction, and it makes the full first normal injective on the entire matched kernel. Tensoring with the full multiplicity $W_h$ preserves that injection.

## The complete exceptional normal

The uniform spectrum and gap eliminations force only one exceptional auxiliary size, $h=4$. Its matched kernel is the complete joint representation

$$
G=R_3\oplus R_4\oplus R_5\oplus R_6\oplus R_7\oplus R_9.
\tag{3}
$$

It cannot be treated by separate quadrupoles: spin three is exceptional, and neighboring representations have nonzero actual cross couplings. The [joint-normal theorem](scalar-depth-three-normal.md) instead retains the full kernel-to-cokernel operator on (3).

Let $A_0$ be the actual weight-zero relative normal. The uniform Clebsch--Gordan and Frobenius formulas reconstruct its matrix on each magnetic weight as a polynomial matrix in that weight. The exact support-band determinants show that its only radical weights are $+4$ and $-4$, each of dimension one. The actual biaxial component is

$$
B=\frac{(\operatorname{ad}E)^2+(
\operatorname{ad}F)^2}{12}A_0,
\qquad A_\epsilon=A_0+\epsilon B.
\tag{4}
$$

On the positive radical, the exact two-neighbor Schur sum through magnetic weights two and six, normalized by the actual Frobenius norm, is

$$
\boxed{\frac{500}{289}\ne0.}
\tag{5}
$$

Reflection gives the same diagonal coefficient on the negative radical. Each $B$ step changes magnetic weight by two, so an off-diagonal path from $+4$ to $-4$ needs at least four steps. The Schur complement therefore has a nonzero scalar multiple of $\epsilon^2 I_2$ as its leading term. Its determinant is not identically zero. Thus one actual relative spin-two normal is invertible on the full joint kernel (3), including spin three and every allowed cross term.

This is an exact representation-theoretic treatment of the sole exception forced by the symbolic spectrum. It does not use a numerical rank certificate for a sampled physical model. Restoring $W_4$ tensors the same nonsingular normal with its entire multiplicity space.

## Transfer to a generic actual net

Split the complete matched source and target into its kernel/cokernel part and an invertible complementary block. Along the chosen actual relative deformation, the exact Schur complement starts with $t\nu$, where $\nu$ is the injective full normal just proved. Its determinant has a nonzero leading coefficient. Therefore the determinant of the actual six-body-dimensional compound is a nonzero polynomial along this relative family.

For generic parameter the relative recombination remains invertible, so it gives an actual net satisfying (1). The nonvanishing determinant defines the required nonempty open in the full actual-net space. No generic rank is inferred solely from a source or target dimension.

## Preserved limitation

The theorem closes a full physical channel for every odd $q\ge9$. It does not establish the full second compound, eta-cohomology exactness, the first wall, or all-dimension RC. Other body channels and the complete corrected differential remain separate obligations.
