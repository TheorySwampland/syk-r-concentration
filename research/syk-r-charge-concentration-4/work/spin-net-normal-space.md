# The actual normal space to the relative spin-net family

Date: 2026-11-01. Status: a complete infinitesimal representation calculation and an explicit family of transverse actual nets. No new compound injection or RC conclusion is claimed. The unit [entry](../ENTRY.md) was read in full; no finite parameter instance or numerical rank calculation is used.

The accepted [axial scalar-channel theorem](../../syk-r-charge-concentration-3/work/spin-compound-anisotropy.md) already removes the matched scalar Pell resonance. The accepted [relative compound theorem](../../syk-r-charge-concentration-3/work/spin-compound-relative-module.md) also shows that every invertible relative recombination of the irreducible spin plane retains a specified noncanonical kernel. The calculation here identifies actual directions outside that entire relative family.

## Convention and actual tangent map

Write $R_j=\operatorname{Sym}^{2j}\mathbb C^2$ for spin $j$, so $\dim R_j=2j+1$. Fix an integer $h\ge2$, set $U=R_h$, and let

$$
\rho:\mathfrak{sl}_2\longrightarrow\operatorname{End}(U)
$$

be the irreducible representation. Since $h$ is integral, $U$ has a nondegenerate invariant symmetric form $b$. Let $X^\dagger$ denote the adjoint with respect to $b$. The three operators $E,H,F$ are $b$-skew-adjoint, with $[H,E]=2E$, $[H,F]=-2F$, and $[E,F]=H$.

Put $A=\mathfrak{sl}_2\cong R_1$. The framed space of actual alternating nets, after the fixed identification by $b$, is

$$
\mathcal T=\operatorname{Hom}(A,\mathfrak{so}_b(U))
\cong R_1\otimes\Lambda^2U.
\tag{1}
$$

The base point is the spin inclusion $\Omega_0(a)=\rho(a)$. Auxiliary coordinate change $g\in\operatorname{GL}(U)$ acts on the alternating forms by pullback. In the operator identification, this is

$$
\Omega(a)\longmapsto g^\dagger\Omega(a)g.
$$

Its actual tangent map is therefore

$$
\boxed{\tau(X)(a)=X^\dagger\rho(a)+\rho(a)X.}
\tag{2}
$$

Thus a skew-adjoint $X$ gives $[\rho(a),X]$, while a selfadjoint $X$ gives $\{\rho(a),X\}$. These are congruence tangents of actual alternating matrices; they are not arbitrary endomorphism substitutions in a compound.

## The framed infinitesimal stabilizer is zero

Under the diagonal $\operatorname{SL}_2$ action,

$$
\operatorname{End}(U)=\bigoplus_{j=0}^{2h}R_j,
\qquad
\mathfrak{so}_b(U)=\bigoplus_{\substack{1\le j\le2h-1\\j\text{ odd}}}R_j.
\tag{3}
$$

For clarity, this transpose parity can be seen without a sign convention imported from a tensor identification. The operator $E^j$ is a highest vector of weight $2j$ in $\operatorname{End}(U)$, and $(E^j)^\dagger=(-1)^jE^j$. Each spin appears once, so the whole spin-$j$ summand has this adjoint parity.

**Lemma.** The map $\tau$ is injective.

**Proof.** It is $\operatorname{SL}_2$-equivariant, and the source decomposition (3) is multiplicity-free. It suffices to show that it is nonzero on every summand. On an odd-spin summand it is the commutator map. If all commutators vanished, Schur's lemma would make the operator scalar, which is impossible in a nonzero odd-spin summand.

For an even spin $j\le2h-2$, use its highest vector $E^j$. Then

$$
\tau(E^j)(E)=2E^{j+1}\ne0.
\tag{4}
$$

This also covers $j=0$. For the last even spin $j=2h$, the same expression is zero, but $\{F,E^{2h}\}$ is nonzero: applied to a lowest-weight vector it equals $FE^{2h}$, which is nonzero, since $F$ does not kill the highest-weight vector. Thus every irreducible summand has nonzero image and hence injective image. Their images have distinct spin, proving the lemma. $\square$

In particular the congruence orbit of the framed inclusion has dimension $(2h+1)^2$ and has no infinitesimal stabilizer.

## Normal representation modulo auxiliary congruence

Clebsch–Gordan applied to (1) gives

$$
\mathcal T=
\bigoplus_{\substack{1\le j\le2h-1\\j\text{ odd}}}
\bigl(R_{j-1}\oplus R_j\oplus R_{j+1}\bigr).
\tag{5}
$$

Every odd spin in $1,3,\ldots,2h-1$ appears once, the endpoint even spins $0,2h$ appear once, and every even spin $2,4,\ldots,2h-2$ appears twice. The injective tangent (2) removes one copy of every spin $0,\ldots,2h$. Therefore

$$
\boxed{
\mathcal N_{\rm aux}:=\mathcal T/\tau(\operatorname{End}U)
\cong\bigoplus_{k=1}^{h-1}R_{2k}.}
\tag{6}
$$

Its dimension is $(h-1)(2h+1)$, equal to $3h(2h+1)-(2h+1)^2$.

There is a concrete representative for the highest line of every summand in (6). For an even integer $K$ with $2\le K\le2h-2$, define

$$
\boxed{
D_K(F)=E^{K-1},\qquad D_K(H)=D_K(E)=0.}
\tag{7}
$$

The output is skew-adjoint because $K-1$ is odd. Under the action

$$
(a\cdot D)(a')=[\rho(a),D(a')]-D([a,a']),
$$

one checks $E\cdot D_K=0$ and $H\cdot D_K=2K D_K$. Hence it is a highest vector of total spin $K$. Its values lie in the auxiliary operator summand $R_{K-1}$.

Its class in (6) is nonzero. The only possible congruence preimage of this highest vector would be a multiple of $E^K$. But (4) gives a nonzero value at the domain vector $E$, whereas $D_K(E)=0$. Equivalently, $\tau(E^K)$ has a nonzero component in the auxiliary operator spin $K+1$, while (7) has none. Thus (7) represents the actual surviving normal spin.

## Removing the already explored relative family

The tangent of coefficient recombination $\Omega_0\circ g$, $g\in\operatorname{GL}(A)$, is

$$
\rho\circ\operatorname{End}(A),
\qquad\operatorname{End}(A)=R_0\oplus R_1\oplus R_2.
\tag{8}
$$

Its scalar part is already an auxiliary scaling tangent. Its spin-one part is already an auxiliary commutator tangent. Its spin-two highest vector is exactly $D_2$, and is nonzero in (6) by (7). Consequently the tangent quotient transverse to the entire relative spin-net family, allowing auxiliary congruence as well, is

$$
\boxed{
\mathcal N_{\rm rel}
:=\frac{\mathcal T}
{\tau(\operatorname{End}U)+\rho\circ\operatorname{End}(A)}
\cong\bigoplus_{k=2}^{h-1}R_{2k}.}
\tag{9}
$$

Its dimension is $(h-2)(2h+3)$. This is a transverse-space statement, not an assertion that relative coefficient changes preserve the body-module rank. General relative $\operatorname{GL}_3$ recombination changes the actual problem and can remove special matched kernels; it is included in the denominator only to distinguish new directions from that already studied family.

In particular the two-parameter diagonal family

$$
\Omega_{a,b}=xF-a yH-b zE
$$

has only one essential parameter when $a\ne0$. Multiply it by $1/a$ and use an auxiliary torus conjugation satisfying $F\mapsto aF$, $E\mapsto a^{-1}E$. The result is

$$
xF-yH-\frac{b}{a^2}zE.
\tag{10}
$$

The body coordinates remain fixed. Thus adding both displayed diagonal parameters does not supply a new direction beyond the axial family.

For $h\ge3$, the first direction in (9) is represented by the literal actual net

$$
\boxed{\Omega_t=x(F+tE^3)-yH-zE.}
\tag{11}
$$

It leaves the relative family already at first order. More generally $xE^{K-1}$ supplies the highest direction of each even normal spin $K\ge4$ in (9). These nets remain alternating for every $t$. The representation decomposition was performed at $t=0$; no Borel invariance of a nonzero deformed net is assumed.

## Actual compound derivative and its remaining obligation

Let $M_d\to M_{d+2}$ be any fixed actual body multiplication channel, retaining all source relations and multiplicities. Write

$$
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes M_d\longrightarrow\Lambda^2U^*\otimes M_{d+2}.
$$

For an actual net direction $D$, the derivative is literally

$$
\boxed{
\dot K_D(u\wedge v\otimes m)
=\bigl(Du\wedge\Omega_0v+\Omega_0u\wedge Dv\bigr)m.}
\tag{12}
$$

Products of body coefficients in (12) are taken in the given module; no repeated coefficient is made independent. The first normal map is

$$
\nu(D):\ker K_{\Omega_0}\longrightarrow\operatorname{coker}K_{\Omega_0},
\qquad a\longmapsto[\dot K_Da].
\tag{13}
$$

Auxiliary congruence tangents are killed by (13). Indeed congruence changes $K$ by invertible source and target transformations, so its derivative has the form $A_{\rm out}K+KA_{\rm in}$, which is zero from kernel to cokernel. Thus (13) factors through $\mathcal N_{\rm aux}$.

It need not factor through $\mathcal N_{\rm rel}$: relative coefficient changes can have a nonzero first normal on matched special classes. To use (9), one must separately retain whatever directions in the relative family still act on the chosen kernel, or work with a specific kernel family already proved to persist along that family.

For a leading kernel vector $a$, a first-order lift $a+ta_1$ along $\Omega_0+tD$ exists precisely when $\nu(D)a=0$. Equations (7), (11), and (13) therefore give concrete new normal tests, beginning with total spin four. Their ranks on the positive-label kernel, their higher lifting equations, and the actual eta incidence have not been determined here. The transverse-space calculation alone supplies no second-compound injection or RC theorem.

For the narrower coefficient-rank problem, the source correction must also retain its determinantal tangent. Put $A=\Lambda^2U$, $B=M_d$, and let a rank-$r$ source $a\in A\otimes B$ have auxiliary and body coefficient spaces $K_a\subset A$, $S_a\subset B$. At this smooth rank-$r$ point of the rank-at-most-$r$ cone $\Sigma_r$,

$$
T_a\Sigma_r=K_a\otimes B+A\otimes S_a.
\tag{14}
$$

A first-order lift that remains in $\Sigma_r$ therefore exists precisely when

$$
\boxed{[\dot K_Da]=0
\quad\text{in}\quad
\frac{\Lambda^2U^*\otimes M_{d+2}}
{K_{\Omega_0}(T_a\Sigma_r)}.}
\tag{15}
$$

The quotient in (15) can detect more than the full cokernel in (13). Auxiliary congruence remains harmless because it preserves coefficient rank and its induced source correction lies in (14). General relative coefficient changes are again not discarded. At a source of lower rank than the determinantal bound, the smooth tangent formula (14) does not apply and the relevant tangent cone must be retained. Neither quotient has been evaluated on the remaining positive-label rank-three locus here.
