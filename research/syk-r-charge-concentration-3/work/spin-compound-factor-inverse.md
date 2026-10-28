# Matrix inverse system for every spin Pfaffian factor

Date: 2026-10-28. Status: the cofactor identity, exact matrix inverse system, actual scalar-algebra image, and relative transport below are proved for every factor $0\le i\le h-1$. Independent review pending. No complete exterior body-Tor rank or RC conclusion is asserted.

The unit [entry](../ENTRY.md) was reread in full. This is a distinct extension of [the first-factor inverse system](spin-compound-inverse-system.md). It retains the actual first presentation and pure resolution of every $M_i$ in [the factor construction](spin-compound-factor.md). The scalar algebra is used as an ambient module for explicit matrix images; it does not replace the higher factors.

## The cofactor inverse

Let $U$ have dimension $2h+1$, fix its volume, and let $\Omega$ be a skew form. Write $P_\Omega\in U$ for the signed Pfaffian kernel vector. For $0\le i\le h-1$, the actual first map of the factor is

$$
D_i(\Omega):
\Lambda^{i+1}U^*\longrightarrow\Lambda^iU,
\qquad
D_i(\Omega)=
\iota_{\Omega^{h-i}/(h-i)!}\circ\star,
\tag{1}
$$

where the volume identification $\star$ has domain degree $i+1$ and target degree $2h-i$. Fixed volume signs can be absorbed into $D_i$ without changing the factor.

Let $L_\Omega$ be exterior multiplication by $\Omega$ on forms, let $\iota_\Omega$ contract multivectors by it, and let $\Omega^\#:U\to U^*$ be the skew linear map. Define the homogeneous degree-i polynomial map

$$
\boxed{
\mathscr R_i(\Omega)=
\sum_{j=0}^{\lfloor i/2\rfloor}
\frac{(-1)^j}{j!(h-i+1)_j}\,
L_\Omega^j
\circ\Lambda^{i-2j}\Omega^\#
\circ\iota_\Omega^j:
\Lambda^iU\longrightarrow\Lambda^iU^*.}
\tag{2}
$$

The convention is $\mathscr R_0=1$. The rising factorial in (2) is nonzero throughout the stated range.

This is different from the primitive middle map $K_i$: its denominator is $(h-i+1)_j$, whereas $K_i$ has denominator $(h-i+2)_j$. In particular,

$$
\mathscr R_1=\Omega^\#,\qquad
\mathscr R_2=\Lambda^2\Omega^\#
-\frac1{h-1}\,\Omega\otimes\Omega.
\tag{3}
$$

The distinction is essential. The map in (2) is invertible on the full exterior power of the nondegenerate symplectic quotient, including its trace components.

## The exact cofactor identity

On the rank-$2h$ locus, split $U=\mathbb Ce_0\oplus V$ with kernel line $\mathbb Ce_0$, and write $P_\Omega=p e_0$. The form on V is symplectic. Let $\Lambda_\Omega$ be its inverse contraction, with $\Lambda_\Omega\Omega=h$.

Write a degree-i form on V as $L_\Omega^a\pi_{i-2a}$ with $\pi_{i-2a}$ primitive, and put $A=h-i+1$. On this component the degree-i cofactor operation, after the skew identification $\Lambda^i\Omega^\#$, has eigenvalue

$$
\varepsilon_i p\,(-1)^a\frac{(A)_a}{a!},
\tag{4}
$$

where $\varepsilon_i$ is one fixed nonzero volume sign independent of a. One direct derivation is the symplectic-star identity

$$
\star_{\rm sp}(L^a\pi_k)
=(-1)^{k(k+1)/2}
\frac{a!}{(h-k-a)!}\,L^{h-k-a}\pi_k.
$$

Apply it after $L^{h-i}/(h-i)!$. With $k=i-2a$, its coefficient becomes
$(-1)^{k(k+1)/2}(h-i+a)!/[a!(h-i)!]$.
The parity difference from the a-independent sign is a, giving (4).

After the same skew identification, (2) is the operator

$$
\sum_j\frac{(-1)^j}{j!(A)_j}L^j\Lambda^j.
$$

Its eigenvalue on $L^a\pi_{i-2a}$ is

$$
\begin{aligned}
\sum_{j=0}^a
\frac{(-1)^j}{j!(A)_j}
\frac{a!}{(a-j)!}(A+a)_j
&={}_2F_1(-a,A+a;A;1)\\
&=\boxed{(-1)^a\frac{a!}{(A)_a}.}
\end{aligned}
\tag{5}
$$

The terminating binomial identity in (5) is also obtained by expanding the finite product $(1-z)^a$ and comparing its A-weighted coefficients. Thus (5) is the inverse of (4), apart from the fixed factor $\varepsilon_i p$.

If an input to (1) has no $e_0^*$ factor, its image contains $e_0$; every term of (2) kills that component. If the input is $e_0^*\wedge\alpha$, equations (4)–(5) apply. Therefore the rank-open identity is

$$
\boxed{
\mathscr R_i(\Omega)D_i(\Omega)
=\varepsilon_i\,\iota_{P_\Omega}.}
\tag{6}
$$

Both sides are polynomial in the same skew entries, of degree h. Hence (6) holds identically by polynomial continuation. Normalize the fixed volume sign if an equality with $\varepsilon_i=1$ is desired.

The same calculation gives

$$
\boxed{
\ker\mathscr R_i(\Omega)
=\ker\Lambda^i\Omega^\#
=P_\Omega\wedge\Lambda^{i-1}U
}
\tag{7}
$$

at rank $2h$ for $i\ge1$, and $\mathscr R_i^{\mathsf T}=(-1)^i\mathscr R_i$. The last equality also follows termwise in (2). No primitive component is discarded in (4)–(7).

## The actual spin plane and matrix potential

Now take the actual integer-spin plane
$\Omega(x)=\rho_h(x)$ on $U=\operatorname{Sym}^{2h}\mathbb C^2$. Choose compact real orthogonal coordinates with

$$
Q(x)=x_1^2+x_2^2+x_3^2,\qquad
\Omega(x)^{\mathsf T}=-\Omega(x)
\quad(x\in\mathbb R^3).
$$

The Pfaffian coordinates $P(x)$ are the degree-h harmonic basis for Q. Let $V_i=\Lambda^iU$ and abbreviate
$\mathscr R_i(x)=\mathscr R_i(\Omega(x))$.
Set

$$
t_i=2h-i-2,\qquad
\boxed{
\mathcal T_i(y)=
\mathscr R_i(\partial_y)\,Q(y)^{h-1}.}
\tag{8}
$$

Here the differential operator is obtained entrywise from the homogeneous degree-i polynomial matrix $\mathscr R_i(x)$. The potential has degree $t_i$ and transpose parity $(-1)^i$.

For homogeneous vectors $F\in S_d\otimes V_i$ and $G\in S_{t_i-d}\otimes V_i$, define the apolar pairing by

$$
\mathcal B_{i,d}(F,G)
=\left.\sum_{\alpha,\beta}
(F_\alpha G_\beta)(\partial_y)
(\mathcal T_i)_{\alpha\beta}(y)\right|_0.
\tag{9}
$$

The scalar Gaussian moment formula, now in total degree $2h-2$, gives

$$
\boxed{
\mathcal B_{i,d}(F,G)
=C_h\int_{\mathbb S^2}
F(x)^{\mathsf T}\mathscr R_i(x)G(x)\,d\sigma(x),
\quad
C_h=2^{h-1}(h-1)!(2h-1)!!\ne0.}
\tag{10}
$$

This is an exact coefficient identity. All moment coefficients are finite sums of Kronecker-delta pairings; no numerical integral is needed.

## The true relation and the full socle

The first presentation of $M_i$ is precisely the spin restriction of (1), with relation degree $h-i$. Take $F=D_i(\Omega(x))v$ for a constant $v\in\Lambda^{i+1}U^*$ and $G\in S_{h-2}\otimes V_i$. By (6) and transpose parity,

$$
F(x)^{\mathsf T}\mathscr R_i(x)G(x)
=\text{a fixed sign}\cdot
(\iota_{P(x)}v)^{\mathsf T}G(x).
\tag{11}
$$

The right side pairs degree-h harmonic coordinates with polynomials of degree $h-2$, so its spherical integral is zero. Equations (9)–(11) show that the full actual presentation image annihilates $\mathcal T_i$. Therefore there is a graded surjection

$$
M_i\longrightarrow
N_i:=(S\otimes V_i)/\operatorname{Ann}\mathcal T_i.
\tag{12}
$$

Here the annihilator means the left matrix apolar relation module, as in the first-factor note.

It remains to show that (12) has no additional quotient. Let $c\in V_i$ be a constant in the left kernel of (9). Test it against the complementary-degree vector

$$
G(x)=Q(x)^{h-i-1}\,
\mathscr R_i(x)^{\mathsf T}\overline c.
\tag{13}
$$

The exponent is nonnegative for every $i\le h-1$, and $\deg G=2(h-i-1)+i=t_i$. On the real sphere, (10) gives

$$
0=C_h\int_{\mathbb S^2}
\|\mathscr R_i(x)^{\mathsf T}\overline c\|^2\,d\sigma(x).
\tag{14}
$$

Thus $\mathscr R_i(x)c=0$ identically. For $i\ge1$, (7) implies $P(x)\wedge c=0$. The coordinates of P are linearly independent, so $u\wedge c=0$ for every $u\in U$. Since $i<\dim U$, this forces $c=0$. For $i=0$ the same conclusion follows directly from $\mathscr R_0=1$.

Consequently the degree-zero catalecticant has full rank $\dim V_i$. Transpose parity gives the same rank in degree $t_i$, so

$$
\dim(N_i)_{t_i}=\dim V_i.
\tag{15}
$$

The accepted pure resolution of $M_i$ ends in
$S(-(2h+1-i))\otimes V_i$ in homological degree three. Therefore $M_i$ is level: its entire socle is in degree
$(2h+1-i)-3=t_i$, with dimension $\dim V_i$. Any nonzero graded submodule of the finite-length $M_i$ intersects that socle. But (15) makes (12) an isomorphism on the full socle, so its kernel is zero.

We have proved, uniformly for every factor,

$$
\boxed{
M_i\cong
(S\otimes V_i)/
\operatorname{Ann}\!\left[
\mathscr R_i(\partial)Q^{h-1}
\right],
\qquad 0\le i\le h-1.}
\tag{16}
$$

The finite-length and socle argument retains every generator component of $\Lambda^iU$ and every incoming presentation relation. It is not a highest-spin-only calculation.

## Exact image in the scalar algebra

Let $A_h=S/(P)$, with Frobenius functional $\ell_{A_h}$ defined by $Q^{h-1}$. From (8)–(9),

$$
\boxed{
\mathcal B_{i,d}(F,G)
=\ell_{A_h}\bigl(F^{\mathsf T}\mathscr R_i(x)G\bigr).}
\tag{17}
$$

The perfect scalar Frobenius pairing says that the left annihilator in (17) is the preimage of
$\ker\mathscr R_i^{\mathsf T}$ in $A_h\otimes V_i$.
Transpose parity makes this the kernel of $\mathscr R_i$. Hence (16) is also the actual graded image theorem

$$
\boxed{
M_i\xrightarrow{\ \sim\ }
\operatorname{im}\left[
\mathscr R_i(\Omega):
A_h\otimes V_i\longrightarrow A_h(i)\otimes V_i^*
\right],
\qquad [F]\longmapsto\mathscr R_i(\Omega)F.}
\tag{18}
$$

Equation (6) makes this map well-defined directly: its composition with the first presentation has coefficients in the actual ideal $(P)$.

For $i=0$, (18) is $M_0=A_h$. For $i=1$, (8) is a nonzero scalar multiple of $Q^{h-2}\Omega$, and (18) is the previously proved image of $\Omega$ on $A_h\otimes U$. For higher i, the image is taken through the full cofactor inverse (2), including its trace components.

## Relative transport and the remaining exterior problem

For a relative change $g\in\operatorname{GL}_3$, put $\Omega_g(x)=\Omega(gx)$ and $A_g=S/(P(gx))$. The full factor is transported by that same change. Dual variables transform by $u=g^{-\mathsf T}y$, and

$$
\boxed{
\mathcal T_{i,g}(y)=\mathcal T_i(g^{-\mathsf T}y)
=\mathscr R_i(\Omega_g(\partial_y))
\,Q(g^{-\mathsf T}y)^{h-1}.}
\tag{19}
$$

The second expression means entrywise substitution in the polynomial matrix (2). The chain rule gives it exactly. Thus (16)–(18) hold for every invertible relative change, with the actual same $A_g,\Omega_g$.

The fixed exterior body is still the complete direct sum of the Sp(E) multiplicities $M_{a,b}$ and the spectator. Taking the image in (18) need not commute with tensor product or derived tensor. Its kernel, cokernel, and the connecting maps remain part of every body-Tor calculation. In particular, (18) does not assert that $M_i$ is $A_h$ tensored with a constant representation, nor that it has a compatible graded Sp4 extension.

The theorem supplies a uniform explicit algebra and pairing for every higher factor, replacing no actual compound by an independent matrix. The still-open second-compound target is the connecting-map kernel and symmetric residual form in [the next-Tor note](spin-compound-next-tor.md). No body rank, generic anisotropic injectivity, or bound for that residual follows solely from (16)–(19).

No finite physical instance, numerical rank calculation, independent re-review, RESULT edit, or commit was used.
