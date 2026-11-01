# Generic injection on the complete second-depth label-two channel

Date: 2026-11-01. Status: a complete uniform derivation for every $h\ge4$, pending independent review. The theorem removes the entire critical $M_{2,2}$ body channel, with no coefficient-rank or shadow restriction and with all symplectic multiplicities retained. It does not establish full second-compound exactness or RC.

The [entry](../ENTRY.md) was reread in full after Owner resumed the exploration. The proof continues the saved [matched spectrum](second-depth-spectrum.md), using the new [actual normal theorem](second-depth-normal.md), [kernel-spin gap](second-depth-gap.md), and [quadrupole repair](quadrupole-repair.md). The closed spectrum and boundary calculations were not rerun. Only one costly symbolic process ran at a time; all new calculations kept the representation parameters symbolic.

## Actual statement

Put $n=2h\ge8$, $q=2h+1$, and $U=\operatorname{Sym}^{n}\mathbb C^2$. Keep the fixed actual body two-forms $x,y,z$, and let $\Omega_g$ be an invertible relative coefficient recombination of the actual alternating spin net

$$
\Omega_0=xF-yH-zE.
$$

The complete critical source and target are

$$
(M_{2,2})_2=S_2\otimes V_2,\qquad (M_{2,2})_4,
\qquad
\dim(M_{2,2})_2=\dim(M_{2,2})_4=18.
$$

The source contains spins $3,2,1,1$, including both spin-one copies. The target is the actual finite body quotient. All matrices below use its perfect Frobenius pairing from $Q^2(2xx^{\mathsf T}-QI)$; no independent target or abstract generic matrix is substituted.

**Theorem.** For every integer $h\ge4$,

$$
\boxed{
\Lambda^2\Omega_g:
\Lambda^2U\otimes(M_{2,2})_2
\longrightarrow
\Lambda^2U^*\otimes(M_{2,2})_4
\quad\text{is injective for generic }g.}
\tag{1}
$$

The physical symplectic factor is

$$
W_h=V_{\operatorname{Sp}_{2h+2}}(2^{h-3},1^2).
\tag{2}
$$

Tensoring (1) with the entire factor (2) is part of the theorem. Since every relative witness is an actual ternary alternating net, (1) also supplies a nonempty open in the full actual-net parameter space.

The range $h=3$ is not claimed here. In that range this body module is the retained primitive channel of the relative spin family.

## The complete matched kernel is localized

Write

$$
H=h(h+1),\qquad B=T(T+1).
$$

The matched spectrum retains every total-spin multiplicity and every representation boundary. All odd-spin blocks are invertible for $h\ge4$. Its odd stable factor is

$$
3B^2-(9H+18)B+6H^2+28H;
$$

the exact integer-root exclusion is included in the spectrum theorem.

The only stable kernel candidates have even total spin

$$
4\le T\le n-4
$$

and satisfy

$$
\boxed{
\begin{aligned}
R(H,B)={}&3B^4-(27H+48)B^3
+(84H^2+250H+156)B^2\\
&-(102H^3+420H^2+280H+144)B\\
&+36H^4+240H^3+288H^2-224H=0.
\end{aligned}}
\tag{3}
$$

The full stable highest matrix has size ten. No multiplicity-one conclusion is inferred merely from this irreducible determinant factor.

Every actual representation boundary is also controlled. The only boundary kernel in the active range is

$$
n=16,\qquad T=16.
\tag{4}
$$

It is the depth-two case of the already proved [top-resonance theorem](top-resonance-pairing.md). In particular it is not supplied by evaluating a stable matrix with an absent auxiliary summand.

Thus (3) and (4) exhaust the full matched kernel of this channel. There is no remaining unclassified source before the normal argument.

## The actual full-cokernel normal is nonzero at every stable root

Use the actual axial family

$$
\Omega_a=xF-a yH-zE,
$$

whose ordinary-compound derivative at $a=1$ is

$$
K'_{\mathrm{ax}}=-xyFH+2y^2HH+yzHE.
\tag{5}
$$

Let $M(n,T)$ be the saved complete stable highest Frobenius matrix, with its stated nonzero auxiliary row normalization. Let $M'_{\mathrm{ax}}(n,T)$ pair the full derivative (5) with the same Weyl-translated highest test vectors. The actual cofactor is

$$
\mathcal D(n,T)=
\operatorname{tr}\bigl(\operatorname{adj}M(n,T)\,M'_{\mathrm{ax}}(n,T)\bigr).
\tag{6}
$$

This construction retains both body spin-one copies, the full target quotient, and every actual repeated coefficient. It does not assume that an axial derivative preserves the matched highest subspace.

The [normal theorem](second-depth-normal.md) computes (6) exactly. After removing its explicitly nonzero physical prefactor and putting $N=n(n+2)$, it reduces the remaining polynomial modulo $R(N/4,T(T+1))$. The resultant of the primitive quartic and the primitive reduced normal is

$$
\begin{aligned}
495338913792\;&T^4(T-4)^5(T-3)(T-1)^9(T+1)^4\\
&{}\times(T+2)^9(T+4)(T+5)^5F_4(T)F_{22}(T),
\end{aligned}
\tag{7}
$$

where

$$
F_4(T)=T^4+2T^3-41T^2-42T+224.
$$

The same theorem retains exact certificates for every factor:

* $F_4$ has no integer root, by a fixed mod-five Bézout identity with $T^5-T$.
* Every coefficient of $F_{22}(u+4)$ is strictly positive, so $F_{22}(T)>0$ for all real $T\ge4$.
* Among the explicit linear factors, the only even $T\ge4$ is $T=4$. At that value the exact common divisor in $N$ is
  $$
  9(N-48)(N-24)(N-8),
  $$
  which has no root in the active range $N=n(n+2)\ge80$.

Consequently,

$$
\boxed{
R(N/4,T(T+1))=0
\quad\Longrightarrow\quad
\mathcal D(n,T)\ne0
}
\tag{8}
$$

throughout the physical stable range.

At a determinant zero, a nonzero cofactor (6) implies corank exactly one: every adjugate entry would vanish at corank at least two. Its nonzero value then pairs the actual right kernel with the actual left cokernel. By the full Frobenius symmetry this is a nonzero self-projection of the normal on the corresponding complete kernel representation. The row normalizations are invertible and independent of $a$, so they do not alter that conclusion.

Equation (8) therefore proves both required facts: each stable kernel spin has highest multiplicity one, and its reduced relative spin-two normal coupling is nonzero in the **full** compound cokernel. No scalar class before a further connecting quotient is used.

For the boundary (4), the top-resonance normal theorem already supplies an injective full-cokernel normal on its entire spin-sixteen representation, with all physical multiplicities.

## All distinct kernel spins are separated

The [gap theorem](second-depth-gap.md) computes the exact adjacent-spin resultant

$$
\begin{aligned}
&\operatorname{Res}_H
\bigl(R(H,T(T+1)),R(H,(T+2)(T+3))\bigr)\\
&\quad=
1492992(T-1)^2(T+1)^2(T+2)^2(T+4)^2(2T+3)^4F_{16}(T).
\end{aligned}
\tag{9}
$$

A fixed mod-eleven Bézout certificate shows that $F_{16}$ has no integer root. Hence the two quartics have no common root in $H$ for any integer $T\ge2$, even before imposing that $H=h(h+1)$.

Every stable matched kernel spin is even. Thus distinct stable kernel spins have distance greater than two. The boundary spin in (4) is separated as well: at $n=16$ every stable candidate is at most $n-4=12$, and the intervening boundary spin $n-2=14$ has already been proved invertible. All upper boundaries are also retained.

We have therefore proved for the **whole** matched kernel

$$
\boxed{
\text{highest multiplicity one},\qquad
T\ge4,\qquad
|T-T'|>2\quad(T\ne T').
}
\tag{10}
$$

The quartic has at most four nonnegative spin candidates at a fixed $h$; the possible boundary adds only the separately controlled summand. No enumeration of their integer solutions is needed.

## One actual direction repairs the entire kernel

Relative coefficient recombination decomposes into scalar, spin-one, and spin-two tangent directions at the matched net. The scalar tangent only rescales the matched map, and the spin-one part is an auxiliary coordinate-change tangent. Both give zero from the kernel to the full cokernel.

On each multiplicity-one kernel representation $G_T\cong R_T$, (8) supplies a nonzero equivariant spin-two self-normal. Under an invariant identification $G_T^*\cong G_T$, this is a nonzero scalar multiple of the standard quadrupole space.

The [quadrupole repair theorem](quadrupole-repair.md) supplies the actual pencil

$$
A_\epsilon=
3J_z^2-T(T+1)I+\frac{\epsilon}{2}(J_+^2+J_-^2)
\tag{11}
$$

whose determinant is not identically zero for every integer spin except three. All spins in (10) are even and at least four, so that exception is absent.

A relative spin-two normal can couple two kernel representations only if their spins differ by at most two. The complete gap (10) therefore removes every cross term between distinct kernel representations. No hidden neighboring summand or repeated highest multiplicity remains.

For each of the finitely many kernel spins, the determinant in (11) is a nonzero polynomial in the **same** parameter $\epsilon$. Choose one value outside the finite union of their zero sets. The resulting single relative-net direction $D_\epsilon$ then has an invertible full first normal on the entire matched kernel. All occurrences of the coefficient direction are shared; no separate perturbation is assigned to each kernel summand.

The physical symplectic multiplicity (2) is paired by its own nondegenerate invariant form, and the normal acts as the preceding operator tensored with its identity. The full multiplicity is therefore repaired simultaneously.

## Actual generic injection

Use the one actual line

$$
\Omega_t=\Omega_0+tD_\epsilon
$$

selected above. Split the complete matched source and target into an invertible complementary block and its kernel/cokernel. The exact Schur complement on the latter begins with $t\nu_{D_\epsilon}$, where the first normal is invertible. Thus the determinant of the full square channel matrix is not the zero polynomial in $t$.

For generic complex $t$, the relative coefficient recombination remains invertible, and the entire channel is injective. This proves (1). Invertible recombination retains the height-three Pfaffian condition; other already established rank opens containing the matched point can be intersected without changing the proved nonzero determinant.

The same determinant supplies a nonempty Zariski-open set in the full actual-net parameter space. It gives a simultaneous statement about every source tensor in this complete body channel, without any coefficient-rank or shadow bound.

## Scope and record

The theorem removes the weighted nullity for the entire physical type $V_{\operatorname{Sp}_{2h+2}}(2^{h-3},1^2)$ from the full raw-kernel budget. The polynomial matrices and resultants used here are recorded in the linked spectrum, normal, and gap notes, with reproducible exact scripts and all structural boundaries. They are fixed representation multiplicity calculations, not numerical exterior ranks at sampled physical models.

Other body channels, the global coefficient-span dimension bound, eta cohomology, incoming images, spectator terms, higher compounds, and the all-dimensional RC proposition remain separate. The actual-net open in (1) is not asserted to be the RC open in the full coefficient space $\Lambda^q\mathbb C^N$.
