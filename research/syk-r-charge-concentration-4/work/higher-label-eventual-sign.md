# Uniform one-site signs in the fixed-body range

Date: 2026-11-15. Status: the complete one-site Gram and vector contractions have one common sign in the explicit uniform range below, pending independent review. The proof uses the actual primitive Frobenius sign and a quantitative coherent-state estimate on the full middle kernel. It does not infer signs from same-auxiliary invertibility alone.

The [entry](../ENTRY.md) was reread in full. The actual body, full middle quotient, and matched kernel inclusion remain those of [the higher-label theorem](higher-label-next-embedding.md). The primitive signature is proved in [the primitive Frobenius theorem](body-primitive-frobenius-sign.md). The coherent product estimate is the one derived in [the complete body spin floor](body-coherent-spin-floor.md). No finite physical-parameter enumeration or numerical rank certificate is used.

## Complete sign theorem

Let $s\ge0$, $c\ge1$, $m=s+c$, and let the auxiliary spin satisfy the physical condition $h\ge\max\{2,s+2c-1\}$. Use the actual potential $Q^s\operatorname{Sym}^{2c}R(x)$ and real spherical parameter normalization of the complete next-kernel inclusion. Its parameter spins are

$$
j_a=h+s-2a,\qquad0\le a\le s.
$$

For the full actual embedding $Y_a:R_{j_a}\hookrightarrow R_h\otimes M_m$, let

$$
Y_a^tY_a=\Gamma_a I,
\qquad
Y_a^tJ_{A,i}Y_a=\gamma_aJ_i^{(j_a)},
$$

where the transpose includes the actual middle Frobenius form. Then

$$
\boxed{
h+1\ge18m(m+1)
\quad\Longrightarrow\quad
(-1)^c\Gamma_a>0,\qquad
(-1)^c\gamma_a>0
\quad\text{for every }0\le a\le s.
}
\tag{1}
$$

The condition is simultaneous over the entire next kernel and all its physical multiplicities. In particular it proves eventual common sign for every fixed $(s,c)$. It is stronger than a fixed-body existence statement: the displayed threshold is uniform over all body labels with the same $m$.

The canonical primitive label-two endpoint $c=1$, $h=s+1$ is outside (1). Its known zero vector coefficient is retained and is not contradicted by the theorem.

## Actual compact normalization and primitive sign

Equip the full finite body representation $M=M_{s,2c}$ with its compact $\operatorname{Sp}_4$-invariant Hermitian norm. On the middle body $V=M_m$, write the actual Frobenius Hermitian matrix as $B$ relative to the compatible compact real structure. The primitive-sign theorem gives

$$
\boxed{B=\beta J_0,\qquad\beta=4^m>0,\qquad
J_0^\dagger=J_0,\qquad J_0^2=I.}
\tag{2}
$$

Here $J_0$ is the compact row-swap involution in the harmonic Schur model. It is not the spherical matrix weight acting on free generator-valued polynomials. Formula (2) concerns the actual quotient $M_m$.

Let $L_i:M_m\to M_{m+1}$ be the actual three body multipliers in compact Cartesian normalization, and put

$$
L(n)=\sum_i n_iL_i,
\qquad A(n)=L(n)^\dagger L(n),
\qquad P_n=\ker L(n),
\qquad n\in\mathbb S^2.
$$

The exact primitive signature is

$$
\boxed{J_0|_{P_n}=\epsilon I,
\qquad\epsilon=(-1)^c.}
\tag{3}
$$

Every $P_n$ is the complete middle spin-zero space of the nonnull Lefschetz triple. The same sign acts on all its $s+1$ primitive weights. In particular $P_n$ is $J_0$-invariant, so it has no mixed $B$ block with its compact orthogonal complement.

The normalization agrees with the retained body convention: if $e=L(n)$, then $f=4e^\dagger$ and $[e,f]=H_y$. Thus the compact raising operator is $E=2e$. Every Lefschetz spin is an integer $r\le m$; on its middle weight, the squared singular value of $e$ is $r(r+1)/4$. Therefore

$$
A(n)|_{P_n^\perp}\ge\tfrac12I,
\qquad
\|L_i\|\le\tfrac12\sqrt{m(m+1)}.
\tag{4}
$$

The lower inequality only uses the nonzero spins $r\ge1$. It remains valid if the spin-one string is absent. Compact coefficient rotations give the same bounds for every real unit $n$.

From (2)–(4), one obtains the pointwise Hermitian inequality on the complete middle body

$$
\boxed{\epsilon B\ge\beta\,[I-4A(n)].}
\tag{5}
$$

Indeed both sides equal $\beta I$ on $P_n$. On $P_n^\perp$, the right side is at most $-\beta I$, whereas $\epsilon B\ge-\beta I$ everywhere by (2). This is a consequence of the proved primitive sign, not a positivity assertion for the whole middle Frobenius form.

## Coherent compression of the actual kernel equation

Let $U_h$ carry its compact Hermitian angular momenta $J_i$. The coherent-state map is

$$
\mathsf T_h(f)=(2h+1)\int_{\mathbb S^2}
|n\rangle\langle n|\otimes f(n)\,d\sigma(n),
\qquad
\mathsf T_h(n_i)=\frac{J_i}{h+1}.
\tag{6}
$$

It is unital and positive for Hermitian matrix symbols. Rectangular symbols are handled by the same Stinespring compression, or by embedding them into a square off-diagonal block.

For the linear symbol $L(n)$, the coherent product estimate gives

$$
\begin{aligned}
0\le\mathsf T_h(A)-\mathsf T_h(L)^\dagger\mathsf T_h(L),\qquad
\left\|\mathsf T_h(A)-\mathsf T_h(L)^\dagger\mathsf T_h(L)\right\|
&\le\frac{(\sum_i\|L_i\|)^2}{h+1}\\
&\le\frac{9m(m+1)}{4(h+1)}.
\end{aligned}
\tag{7}
$$

The first identity is the positive defect $V^*L^*(1-VV^*)LV$ of a compression. The norm bound follows from the exact coordinate-variance estimate in the cited coherent-product derivation; no asymptotic equality is assumed.

Up to the common nonzero net normalization, the actual next first factor is

$$
\Omega_+=\sum_iJ_i\otimes L_i
=(h+1)\mathsf T_h(L).
$$

Thus its entire middle kernel $N_h=\ker\Omega_+$ satisfies

$$
\langle X,\mathsf T_h(A)X\rangle
\le\frac{9m(m+1)}{4(h+1)}\|X\|^2,
\qquad X\in N_h.
\tag{8}
$$

Apply positivity of $\mathsf T_h$ to (5). Since $B$ is a constant body matrix, its Toeplitz image is $I_{U_h}\otimes B$. Combining (5) and (8) gives the quantitative full-kernel bound

$$
\boxed{
\epsilon\langle X,BX\rangle
\ge\beta\left[1-\frac{9m(m+1)}{h+1}\right]\|X\|^2
\qquad(X\in N_h).
}
\tag{9}
$$

In particular the condition in (1) yields

$$
\boxed{\epsilon B|_{N_h}\ge\tfrac\beta2I.}
\tag{10}
$$

Every actual embedded parameter $Y_av$ lies in this full kernel. The real polynomial inclusion has a compatible compact real form, so the Hermitian scalar obtained from (10) is the same real coefficient as its invariant bilinear contraction $\Gamma_a$. Since $Y_a$ is injective, (10) proves the first strict sign in (1) for every parameter spin at once.

It also makes the complete next kernel nondegenerate. The actual critical image is its Frobenius orthogonal complement, so the same-auxiliary composition $\Omega_+\Omega_-$ is an isomorphism in the range (1): a vector in its kernel would map injectively into the zero intersection of that image with $N_h$. This consequence uses the actual first-factor injection and full body duality. It is not an assertion about the ordinary compound on two separate auxiliary slots.

## The vector correction is uniformly smaller

On one auxiliary slot, let $\mathbf J_{\rm one}=\mathbf J_A+\mathbf J_{\rm b}$. The exact scalar operator is

$$
U_A^{\rm one}=\mathbf J_A\cdot\mathbf J_{\rm one}
=H I+\mathbf J_A\cdot\mathbf J_{\rm b},
\qquad H=h(h+1).
\tag{11}
$$

The actual middle body has flavor spins at most $m$, as proved in the complete spherical-inverse block count. Coupling spin $h$ with a body spin $L\le m$ gives

$$
\|\mathbf J_A\cdot\mathbf J_{\rm b}\|
\le m(h+1)
\qquad(h\ge m).
\tag{12}
$$

This follows directly from its coupled eigenvalues
$[k(k+1)-H-L(L+1)]/2$, which range from $-L(h+1)$ to $hL$.

The matrix $B$ commutes with the body rotations, so (11) is self-adjoint for the actual form. For a compact-unit parameter vector $v\in R_{j_a}$, equivariance gives

$$
\gamma_a j_a(j_a+1)
=\langle Y_av,B U_A^{\rm one}Y_av\rangle.
\tag{13}
$$

Using (2), (10), and (12) in (13), one obtains

$$
\begin{aligned}
\epsilon\gamma_a j_a(j_a+1)
&\ge\beta\left[\frac{h(h+1)}2-m(h+1)\right]\|Y_av\|^2\\
&\ge\boxed{\frac{\beta h(h+1)}4\|Y_av\|^2>0}
\qquad(h\ge4m).
\end{aligned}
\tag{14}
$$

For $m\ge1$, the threshold $h+1\ge18m(m+1)$ implies $h\ge4m$. Every physical $j_a$ in this range is positive. Equation (14) therefore proves the second strict sign in (1), with no assumption on the individual signed body-spin weights of $Y_a$.

The same estimate records a useful relative statement:

$$
\boxed{
\left|j_a(j_a+1)\frac{\gamma_a}{\Gamma_a}-H\right|
\le2m(h+1)
}
\tag{15}
$$

throughout (1). Indeed (12) bounds the difference in (13) by $\beta m(h+1)\|Y_av\|^2$, while (10) bounds $|\Gamma_a|$ below by $\beta\|Y_av\|^2/2$. At fixed $(s,c)$, equation (15) implies $\gamma_a/\Gamma_a=1+O_{s,c}(1/h)$ uniformly over the finitely many $a$.

## Full multiplicity and reduced-normal consequence

The proof acts on the whole $U_h\otimes M_m$ before selecting any one-site parameter spin. Restoring

$$
V_{\operatorname{Sp}_{2h+2}}(2^{h+1-s-2c},1^{2c})
$$

therefore restores every physical multiplicity with the same complete multiplicity-space operator. No coefficient-rank or body-shadow restriction enters the sign theorem.

The [actual Ward reduction](positive-depth-ward-normal.md) has diagonal ambient reduced self-normal entries

$$
\frac{\gamma_a}{2}
[T(T+1)+j_a(j_a+1)-h(h+1)].
$$

Consequently, under (1), every total spin satisfying

$$
T(T+1)>s(2h-s+1)
$$

has a definite reduced self-normal of sign $(-1)^c$, even after restriction to the actual crossed/antisymmetric parameter subspace. The restriction uses its real polynomial structure and then complexification; no free-subspace replacement is made.

The full fixed-body spin floor puts every matched kernel spin in this range for sufficiently large $h$. A separate actual inter-spin gap or joint-normal theorem remains required before assembling one direction on the entire kernel. The sign theorem itself neither drops those blocks nor settles all growing-body channels or the original all-$q$, all-$N$ RC proposition.
