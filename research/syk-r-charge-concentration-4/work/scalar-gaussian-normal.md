# The exact scalar normal as a harmonic Gaussian pairing

Date: 2026-11-15. Status: the complete kernel model, injective harmonic projection, Gaussian first-normal identity, and matched kernel-spin floor below have uniform derivations, pending independent review. They concern entire scalar body channels. They do not prove generic injection on every such channel.

The [entry](../ENTRY.md) was read in full. The actual scalar body is the apolar algebra of a quadratic power, as in [the scalar Lefschetz comparison](scalar-lefschetz-limit.md). The polynomial second-compound kernel is the accepted [grade-three Pfaffian resolution](../../syk-r-charge-concentration-3/work/spin-compound-cokernel.md). No finite physical parameter enumeration or numerical rank is used.

## Full scalar source and Frobenius pairing

Take a positive real quadratic form $Q=x_1^2+x_2^2+x_3^2$ and the complex apolar body $A_s=\mathbb C[x_1,x_2,x_3]/\operatorname{Ann}(Q^s)$, $s\ge1$. The critical source is the full $S_{s-1}$, and the target is the actual quotient $(A_s)_{s+1}$. Let $U$ have odd dimension $2h+1$, with a fixed real orthogonal form, and let $\Omega(x)$ be a real alternating linear net. Write

$$
K(x)=\Lambda^2\Omega(x),\qquad
\mathcal V_s=\Lambda^2U\otimes S_{s-1}.
$$

The ordinary compound $K(x)$ is symmetric under auxiliary transpose. If $\xi$ is a standard three-dimensional real Gaussian vector, the actual Frobenius matrix is

$$
\boxed{\mathcal B_\Omega(X,Z)
=2^s s!\,\mathbb E[X(\xi)^{\mathsf T}K(\xi)Z(\xi)].}
\tag{1}
$$

This follows by differentiating the Gaussian moment identity for $Q^s$. It identifies the entire quotient target with the dual of the entire source. Thus the kernel of the original scalar compound is exactly the radical of (1). A complex change of quadratic coordinates transports this model to the discriminant convention in the physical body decomposition.

Let $\mathcal H_d$ be the degree-$d$ harmonic polynomial space. The degree-$(s+1)$ apolar annihilator is exactly $\mathcal H_{s+1}$. Equivalently, Gaussian orthogonality to every homogeneous polynomial of degree $s-1$ kills precisely all lower harmonic components. Consequently

$$
\boxed{X\in\ker\mathcal B_\Omega
\iff F_X:=KX\in\Lambda^2U^*\otimes\mathcal H_{s+1}.}
\tag{2}
$$

Equation (2) retains the full polynomial product, rather than declaring the actual quotient to be a free polynomial target.

## Two injective harmonic maps

Assume the net's maximal Pfaffians generate an ideal of grade three and have degree $h$, and assume $s\le h$. The accepted polynomial resolution gives

$$
\ker(K:S\otimes\Lambda^2U\to S\otimes\Lambda^2U^*)
=P\wedge(S\otimes U).
\tag{3}
$$

In particular there is no nonzero polynomial source kernel below degree $h$. Let $\pi_{s-1}$ denote projection onto the highest harmonic component in the Fischer decomposition $S_{s-1}=\mathcal H_{s-1}\oplus Q S_{s-3}$. Both maps

$$
\boxed{
X\longmapsto F_X,\qquad
X\longmapsto x_X:=\pi_{s-1}X
}
\tag{4}
$$

are injective on the actual scalar compound kernel.

The first assertion follows directly from (3), since $s-1<h$. For the second, suppose $X=QZ$. Equation (2) makes $QKZ$ harmonic. The harmonic subspace has zero intersection with the ideal $(Q)$, so $KZ=0$. Equation (3) then gives $Z=0$, since its degree $s-3<h$. Negative polynomial degrees are interpreted as zero. Hence

$$
\dim\ker\mathcal B_\Omega\le\binom{2h+1}{2}(2s-1).
\tag{5}
$$

The two maps in (4) are linked by the actual highest-harmonic operator

$$
F_X=\pi_{s+1}Kx_X.
\tag{6}
$$

Indeed the discarded source is divisible by $Q$, so its product has zero highest-harmonic projection. The lower source coefficients are still uniquely determined by their actual quotient equations: the map $Z\mapsto\pi_{\rm low}(QKZ)$ is injective by the same argument. No arbitrary harmonic source is asserted to admit such a repair.

## Actual relative deformation and complete first normal

Let $G$ be an arbitrary real $3\times3$ matrix, and deform the original net by

$$
\Omega_t(x)=\Omega((I+tG)x).
\tag{7}
$$

For old kernel vectors $X,Z$, differentiating (1) gives the actual kernel-to-cokernel first normal. Change variables $\eta=(I+tG)\xi$ in the Gaussian integral. The derivative of its density is $\eta^{\mathsf T}G\eta-\operatorname{tr}G$. The derivatives of $X((I+tG)^{-1}\eta)$ and $Z((I+tG)^{-1}\eta)$ remain in the old source and therefore pair to zero against the old kernel. The trace term also multiplies the old zero pairing. Thus

$$
\boxed{\mathcal N_G(X,Z)
=2^s s!\,\mathbb E[(\xi^{\mathsf T}G\xi)
X(\xi)^{\mathsf T}F_Z(\xi)].}
\tag{8}
$$

Only the symmetric part of $G$ occurs. Its scalar part gives zero: multiplication by $Q$ does not change angular harmonic degree, whereas $F_Z$ has degree $s+1$ and $X$ has angular degree at most $s-1$. Let $G_0$ be the traceless symmetric part. Lower source harmonics also give zero, since multiplying them by a quadratic cannot reach degree $s+1$. Therefore

$$
\boxed{\mathcal N_G(X,Z)
=2^s s!\,\mathbb E[(\xi^{\mathsf T}G_0\xi)
x_X(\xi)^{\mathsf T}F_Z(\xi)].}
\tag{9}
$$

This is the full five-dimensional relative normal family on the complete kernel. It is symmetric in $X,Z$ because it is the derivative of the symmetric actual matrix (1), even though its harmonic expression does not display that symmetry term by term. It is a mixed pairing between two different injective images (4); it is not a positive squared norm.

Equivalently, define $C_G:\mathcal H_{s-1}\to\mathcal H_{s+1}$ by $C_Gf=\pi_{s+1}[(x^{\mathsf T}G_0x)f]$. Then (9) pairs $C_Gx_X$ with the actual image $F_Z$. This fixes a complete harmonic formulation of the normal rank problem without a primitive inverse.

## A uniform lower bound on matched kernel spin

Specialize to the irreducible spin-$h$ net and set $d=s-1$. For estimates use Hermitian compact angular momenta $\mathbf J_A,\mathbf J_B$ and $\Omega_A=2\mathbf J_A\cdot x$, $\Omega_B=2\mathbf J_B\cdot x$. Multiplication of the original real alternating net by the fixed scalar $i$ only rescales its compound and does not change its kernel.

For homogeneous polynomials of degree $d$, let $F_d$ denote the Hermitian Fischer norm squared and $G_d$ the Gaussian norm squared. Orthogonal harmonic decomposition gives

$$
\boxed{F_d(X)\le G_d(X)\le C_dF_d(X),
\qquad C_d=\binom{d+\tfrac12}{\lfloor d/2\rfloor}.}
\tag{10}
$$

To see the exact comparison, on a summand $Q^k\mathcal H_{d-2k}$ the ratio of Gaussian to Fischer norms is $\binom{d+1/2}{k}$. This follows from the radial Gaussian moment and the identity $\|Q^kH_\ell\|_F^2=4^kk!(\ell+3/2)_k\|H_\ell\|_F^2$. The ratio increases over $0\le k\le\lfloor d/2\rfloor$, giving (10). These are exact integrals, not random samples.

Put $R=\mathbf J_A\cdot x$, whose Fischer adjoint is $R^*=\mathbf J_A\cdot\partial$. With orbital angular momentum $\mathbf L=-i,x\times\partial$, the actual oscillator commutator is

$$
[R^*,R]=h(h+1)+\mathbf J_A\cdot\mathbf L.
$$

At polynomial degree $d$, all orbital spins are at most $d$. Since $h\ge s>d$, angular-momentum addition gives $\mathbf J_A\cdot\mathbf L\ge-(h+1)d$. Therefore

$$
\|RX\|_F^2\ge(h+1)(h-d)\|X\|_F^2,
\qquad
\boxed{\|\Omega_AX\|_G^2
\ge\frac{4(h+1)(h-d)}{C_d}\|X\|_G^2.}
\tag{11}
$$

Now let $X$ be a nonzero actual antisymmetric kernel vector of total spin $T$. Equation (2) gives $\langle X,KX\rangle_G=0$. Commutation of the two auxiliary factors and their Hermiticity imply

$$
\|(\Omega_A+\Omega_B)X\|_G^2
=\|\Omega_AX\|_G^2+\|\Omega_BX\|_G^2
=2\|\Omega_AX\|_G^2.
$$

The last equality uses auxiliary antisymmetry. Every auxiliary total spin occurring in $X$ is at most $T+d$, because its body angular spin is at most $d$. Pointwise, $\|\mathbf J_{A+B}\cdot x\|\le(T+d)|x|$ on those components. Homogeneity also gives $\mathbb E[|\xi|^2\|X(\xi)\|^2]=(2d+3)\|X\|_G^2$. Combining these statements with (11) proves

$$
\boxed{(T+s-1)^2\ge
\frac{2(h+1)(h-s+1)}{(2s+1)C_{s-1}}.}
\tag{12}
$$

This is a uniform necessary spin bound, independent of a determinant-root classification. In particular it excludes every kernel spin with $T(T+1)\le s(2h-s+1)$ whenever

$$
\boxed{h>2s(2s+1)C_{s-1}+s-1.}
\tag{13}
$$

Indeed under the opposite spin inequality, $(T+s-1)^2\le2s(2h-s+1)+2(s-1)^2=4sh-2s+2$. Substitution in (12) contradicts (13). This sufficient cutoff is deliberately coarse; it is an algebraic bound uniform in both parameters, not a list of computed cases.

Combining (13) with the [exact scalar self-normal theorem](scalar-normal-positive-range.md) gives a further complete consequence: under (13), every matched scalar kernel's self-spin normal is nondegenerate. The exceptional quadrupole spin three is absent there, since the excluded low-spin interval contains it. This statement includes arbitrary self-spin multiplicity. It leaves the couplings between distinct kernel spins unchanged and therefore is not yet a full joint-normal or generic-injection theorem.

## Remaining rank requirement

Equations (2), (4), and (9) give a complete actual harmonic normal problem. Equation (12) further constrains the matched kernel's total spins. They do not make the mixed form (9) definite or prove a nonsingular member of its five-dimensional family. Same-spin normal nondegeneracy, where established by a one-site calculation, still has to be combined with the complete inter-spin couplings or an adequate gap theorem before it yields a full generic channel theorem. The invariant scalar channel $s=h+1$ is outside the injective polynomial range used here and remains separate.
