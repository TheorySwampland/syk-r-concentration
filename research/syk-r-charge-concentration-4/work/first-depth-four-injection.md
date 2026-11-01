# Generic injection on the complete first-depth label-four channel

Date: 2026-11-01. Status: complete uniform derivation for every $h\ge4$, pending independent review. The entire critical $M_{1,4}$ body channel is generically injective, without a coefficient-rank or shadow restriction and with its full physical symplectic multiplicity. This is a channel theorem, not a complete second-compound or RC theorem.

The [entry](../ENTRY.md) was reread in full after resumption. The proof combines the exact [complete body quotient](first-depth-four-body.md), [matched spectrum](first-depth-four-spectrum.md), [actual normal](first-depth-four-normal.md), [kernel-spin gap](first-depth-four-gap.md), and [quadrupole repair](quadrupole-repair.md). Every calculation keeps the representation parameters symbolic; no finite physical-parameter enumeration is used.

## Actual statement

Put $q=2h+1$, $n=2h\ge8$, and $U=\operatorname{Sym}^n\mathbb C^2$. Keep the fixed actual body two-forms $x,y,z$. Let $\Omega_g$ be an invertible relative coefficient recombination of the actual alternating spin net

$$
\Omega_0=xF-yH-zE.
$$

The complete critical source is

$$
(M_{1,4})_2=(S_2\otimes V_4)/V_8
\cong R_3\oplus R_2\oplus R_2\oplus R_1\oplus R_0.
\tag{1}
$$

The source and actual target $(M_{1,4})_4$ each have dimension 21. The full Cartan relation $V_8$, both repeated spin-two copies, and all target multiples remain in this quotient. Its perfect Frobenius pairing comes from the actual inverse potential $Q\operatorname{Sym}^4\operatorname{adj}$, where $Q=XZ-Y^2/4$.

**Theorem.** For every integer $h\ge4$,

$$
\boxed{
\Lambda^2\Omega_g:
\Lambda^2U\otimes(M_{1,4})_2
\longrightarrow
\Lambda^2U^*\otimes(M_{1,4})_4
\quad\text{is injective for generic }g.}
\tag{2}
$$

The theorem includes tensoring with the entire physical multiplicity

$$
W_h=V_{\operatorname{Sp}_{2h+2}}(2^{h-4},1^4).
\tag{3}
$$

Every relative witness is an actual alternating net, so (2) also supplies a nonempty open in the full actual-net parameter space.

## The complete matched kernel

Write $H=h(h+1)$ and $B=T(T+1)$. The matched spectrum retains all total-spin multiplicity spaces and every representation boundary. All even-spin blocks are injective. Their only nontrivial stable factor is

$$
B^2-(3H+14)B+2H^2+24H+24,
$$

whose discriminant $(H-6)^2+64$ cannot be a square in the physical range. The complete boundary determinants are separately nonzero in the even-spin range.

The only stable candidates have odd total spin $3\le T\le n-3$ and satisfy

$$
\boxed{
F(H,B)=B^3-(7H+12)B^2+(14H^2+54H+36)B
-6H^3-72H^2-72H=0.}
\tag{4}
$$

Their complete highest multiplicity matrix has dimension eleven. The sole additional boundary candidate is

$$
n=24,\qquad T=23,
\tag{5}
$$

in its actual eight-dimensional highest multiplicity block. The missing auxiliary summands at that boundary are not retained from the stable matrix.

Spin three is absent because

$$
F(H,12)=-6(H-6)(H^2-10H+12)\ne0\qquad(H\ge20).
$$

The low-spin boundary excludes spin one. The upper three total spins $n+2,n+1,n$ are injected by the already established fixed-spin higher-label theorem: their highest tensors have coefficient rank at most one, two, and three respectively. Thus (4)--(5) exhaust the complete matched kernel, and every kernel spin is at least five.

## Every surviving spin has a nonzero actual self-normal

For the actual family $\Omega_a=xF-a yH-zE$, the literal compound derivative is

$$
K'_{\mathrm{ax}}=-xyFH+2y^2HH+yzHE.
\tag{6}
$$

Let $M,M'_{\mathrm{ax}}$ be the full matched highest Frobenius matrix and its actual derivative pairing. The [normal theorem](first-depth-four-normal.md) evaluates

$$
\mathcal D(n,T)=\operatorname{tr}\bigl(\operatorname{adj}M\,M'_{\mathrm{ax}}\bigr)
\tag{7}
$$

using exactly the saved quotient and row normalization. Its nonzero physical prefactor times a polynomial in $N=n(n+2),T$ is reduced modulo (4). The primitive resonance and reduced normal have resultant

$$
\begin{aligned}
648\;&T^3(T-5)^2(T-3)(T-2)^5(T+1)^3\\
&\qquad\times(T+3)^5(T+4)(T+6)^2G_{14}(T).
\end{aligned}
\tag{8}
$$

Every coefficient of $G_{14}(u+5)$ is positive, so this factor has no real root with $T\ge5$. The only remaining physical linear candidate is $T=5$; the exact specialized common divisor is

$$
3(N-48)(N-24),
$$

with both roots below $N\ge80$. Therefore (7) is nonzero at every physical stable resonance.

For the boundary (5), the same computation uses its actual eight-dimensional matrix and yields

$$
\mathcal D_{\partial}(24)
=-\frac{940339633593442353385690697148470919168000000}{279841}
\ne0.
\tag{9}
$$

A nonzero cofactor at a determinant zero proves corank exactly one, since every adjugate entry would vanish at corank at least two. The nonzero contraction then pairs the actual right kernel with the actual left cokernel. The complete Frobenius identification turns it into a nonzero self-projection of the normal on the corresponding full kernel representation. No quotient after a missing connecting map is substituted for that cokernel.

Relative coefficient recombination has scalar, spin-one, and spin-two tangent parts. The first rescales the old map and the second is a coordinate-change tangent, so both vanish from kernel to cokernel. Thus (7)--(9) prove a nonzero reduced spin-two self-coupling on every multiplicity-one kernel representation.

## All cross terms are controlled

The [gap theorem](first-depth-four-gap.md) gives the exact identity

$$
\begin{aligned}
&\operatorname{Res}_H\bigl(F(H,T(T+1)),F(H,(T+2)(T+3))\bigr)\\
&\quad=384T^2(T-3)(T+3)^2(T+6)(2T+3)^3P_6(T),
\end{aligned}
\tag{10}
$$

where

$$
P_6(T)=T^6+9T^5-307T^4-1977T^3+3554T^2+19680T+2080.
$$

A fixed mod-nineteen Bézout certificate proves that $P_6$ has no integer root. The sole positive odd linear candidate is $T=3$, and its exact common-Casimir factor is $6(H-6)$, outside $H\ge20$. Distinct stable kernel spins therefore differ by more than two.

The boundary is also separated: at $n=24$, the only possible lower stable neighbor is $T=n-3=21$, and its resonance polynomial equals $-259200$. The upper odd boundary $T=n+1=25$ is already injective. Thus the whole matched kernel is a sum of multiplicity-one representations $R_T$ satisfying

$$
\boxed{T\ge5,\qquad |T-T'|>2\quad(T\ne T').}
\tag{11}
$$

An actual spin-two normal couples two representations only when their spins differ by at most two. Consequently (11) removes every cross term between distinct matched kernel spins. There is no unretained neighboring representation or repeated highest multiplicity.

## One actual direction repairs the entire kernel

On each matched kernel representation $R_T$, the nonzero reduced coupling identifies its self-normal with a nonzero scalar multiple of the standard spin-two operator space. The [quadrupole theorem](quadrupole-repair.md) proves that

$$
A_\epsilon=3J_z^2-T(T+1)I
+\frac\epsilon2(J_+^2+J_-^2)
\tag{12}
$$

has nonzero determinant polynomial in $\epsilon$ for every integer spin except three. The exception is excluded by (11).

There are finitely many kernel representations for each fixed $h$. Choose one value of the same parameter $\epsilon$ outside the finite union of their determinant-zero sets. By (11), the resulting single actual relative direction $D_\epsilon$ has invertible full first normal on their entire direct sum. No independent deformation is assigned to different spins.

The physical factor (3) is paired by its nondegenerate invariant form, and the operator acts as the preceding channel normal tensored with its identity. Hence all of its copies are repaired at once.

Now take the actual line

$$
\Omega_t=\Omega_0+tD_\epsilon.
$$

Split the full square channel map into its matched invertible complement and its kernel/cokernel. The exact Schur complement on the latter begins with $t\nu_{D_\epsilon}$, which is invertible to first order. Therefore the determinant of the entire channel is a nonzero polynomial in $t$. The relative coefficient recombination remains invertible for generic $t$, proving (2).

Invertible recombination retains the actual height-three Pfaffian condition. The resulting nonzero determinant gives a nonempty open in the actual-net parameter space; finitely many already proved rank opens can be intersected with it. The conclusion applies to all source tensors in this complete channel without any coefficient-rank restriction.

## Scope

The theorem removes the entire physical weighted term $V_{\operatorname{Sp}_{2h+2}}(2^{h-4},1^4)$ from the raw-kernel budget. Together with the completed $M_{3,0}$ and $M_{2,2}$ theorems, it leaves $M_{0,6}$ as the remaining channel of relative degree two. That channel requires its own argument.

The global coefficient-span dimension bound, eta cohomology, incoming images, spectator terms, higher corrected compounds, and the all-dimension RC statement are not consequences of (2) alone. The actual-net open proved here is not asserted to be the unrestricted RC open in $\Lambda^q\mathbb C^N$.

All exact matrices, determinant jets, boundary identities, resultants, and certificates are linked from the body, spectrum, normal, and gap notes. These are fixed representation-multiplicity calculations with arbitrary parameters, rather than sampled exterior rank certificates. All computation in this branch has terminated.
