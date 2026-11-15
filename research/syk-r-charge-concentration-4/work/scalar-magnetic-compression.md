# The exact scalar magnetic compression and its inertia bound

Date: 2026-11-15. Status: the complete compact carrier, upper-exit identity, and uniform kernel-multiplicity bound below have complete derivations, pending independent review. In particular, the matched scalar kernel has no total spins zero, one, or two in the stated physical range. The full joint spin-two repair and generic scalar injection remain unresolved.

The [entry](../ENTRY.md) was reread in full. The actual polynomial kernel and Gaussian pairing are those of [the scalar harmonic normal](scalar-gaussian-normal.md). The north-pole coupling identity is the same elementary Clebsch–Gordan permutation used in [the scalar one-site theorem](scalar-one-site-vector.md). No finite physical-parameter enumeration or numerical rank certificate is used.

## The complete scalar block

Fix $h\ge2$ and $1\le s\le h$, put $d=s-1$, and take the scalar body $A_s=\operatorname{apolar}(Q^s)$ with $Q=x_1^2+x_2^2+x_3^2$. The complete critical polynomial source is

$$
\Lambda^2R_h\otimes S_d.
$$

Use Hermitian compact angular momenta and write the matched factors as

$$
\Omega_A=2\mathbf J_A\cdot x,\qquad
\Omega_B=2\mathbf J_B\cdot x.
$$

Multiplying an original real alternating net by $i$ makes this convention and only changes its ordinary compound by a nonzero common scalar. All kernel statements are therefore unchanged.

Restriction to the unit sphere identifies $S_d$ with the actual orthogonal sum

$$
\mathscr H_d=R_d\oplus R_{d-2}\oplus\cdots.
\tag{1}
$$

The complete scalar Frobenius block is, up to the common positive factor $(2s+1)!$, the compression to (1) of the multiplication operator

$$
\mathscr K(n)=4(\mathbf J_A\cdot n)(\mathbf J_B\cdot n).
\tag{2}
$$

Indeed its matrix pairing is the sphere integral of $X(n)^*\mathscr K(n)Z(n)$, which is the actual apolar source-target pairing. No target relation is omitted: the projection in (1) discards exactly the degree-$s+1$ harmonic relation in the product.

## A unitary magnetic-zero carrier

Fix an integer total spin $T\ge0$. Define the finite carrier

$$
\mathscr C_T=
\left(\Lambda^2R_h\otimes R_T\right)_{M=0},
\qquad
\mathbf L=\mathbf J_A+\mathbf J_B+\mathbf J_C,
\tag{3}
$$

where the third factor $C$ has spin $T$. Let $P_{d,T}$ be the orthogonal spectral projection in this carrier onto total spins $L\le d$ with $L\equiv d\pmod2$. Every multiplicity of those spins is retained. In particular, auxiliary coupling $J_{AB}$ is odd and lies in $1,3,\ldots,2h-1$; no stable-range approximation is made.

The spin-$T$ multiplicity space of the original scalar source is unitarily identified with $P_{d,T}\mathscr C_T$. Here is an explicit construction. For an equivariant map

$$
F:R_T\longrightarrow\Lambda^2R_h\otimes\mathscr H_d,
$$

use the normalized Hilbert–Schmidt norm $(2T+1)^{-1}\sum_M\|F|T,M\rangle\|^2$ and define

$$
\boxed{\mathcal U_TF=
\frac1{\sqrt{2T+1}}
\sum_{M=-T}^{T}(-1)^{T-M}
\bigl(F|T,M\rangle\bigr)(e_z)\otimes|T,-M\rangle.}
\tag{4}
$$

The third-spin factor is the standard invariant identification of the dual of the input representation. The sum has magnetic weight zero. To check the map on a complete coupled basis, first couple the two auxiliary spins to $J$, then couple a body harmonic $L$ to total $T$. Sphere-normalized harmonics satisfy $Y_{L\mu}(e_z)=\sqrt{2L+1}\delta_{\mu0}$. The exact permutation identity is

$$
\sqrt{2L+1}\,
\langle JM;L0\mid TM\rangle
=(-1)^{J-M}\sqrt{2T+1}\,
\langle JM;T,-M\mid L0\rangle.
\tag{5}
$$

Thus (4) sends that basis vector to $(-1)^{J+T}|(J,T)L,0\rangle$. These vectors are orthonormal and exhaust the indicated total-$L$ sectors of (3). This proves unitarity and the precise cutoff projection.

At the north pole the multiplier (2) is $4J_{A,z}J_{B,z}$. Evaluation in (4) therefore proves the exact operator identity

$$
\boxed{\mathsf K_T\ \simeq\
P_{d,T} D_T P_{d,T}\big|_{P_{d,T}\mathscr C_T},
\qquad D_T=4J_{A,z}J_{B,z}.}
\tag{6}
$$

Here $\mathsf K_T$ denotes the full scalar matched multiplicity matrix after its harmless common Frobenius normalization. Formula (6) is a genuine Hermitian compression on the same complete source. It is not an identification with an independently chosen Jacobi matrix, and $T$ is an actual integral representation parameter throughout.

## Sole upper exit and absence of the ambient zero mode

The tensor $D_T$ is the product of two rank-one magnetic components. It can change total body spin $L$ by at most two. It preserves the parity of $L$: rotation by $\pi$ about a transverse axis sends both $J_{A,z}$ and $J_{B,z}$ to their negatives and leaves their product fixed.

Consequently, if $u\in\ker\mathsf K_T$, then

$$
\boxed{D_Tu\text{ lies entirely in total spin }L=d+2=s+1.}
\tag{7}
$$

All lower spins of the same parity are killed by the actual kernel equation, and no larger output is reachable. This is the compact form of the complete harmonic-product condition; it retains every source repair.

There is also an exact exclusion essential to the inertia argument:

$$
\boxed{P_{d,T}\mathscr C_T\cap\ker D_T=0.}
\tag{8}
$$

Indeed a vector in that intersection corresponds under (4) to an equivariant polynomial source $X$ for which the complete sphere multiplier (2) is zero, not only its finite compression. Homogeneity makes $\Omega_A\Omega_BX=0$ as a polynomial identity. The matched Pfaffian net has grade-three Pfaffian ideal, and its polynomial second-compound kernel begins in degree $h$, as retained in the scalar harmonic note. Since $d=s-1<h$, the source must be zero. Thus no zero eigenvector of the ambient multiplication operator can be inserted as a spurious finite-body class.

## Exact positive inertia in each parity sector

Let $R=\exp(-i\pi L_y)$ on the magnetic-zero carrier. On a total-spin-$L$ magnetic-zero vector it has eigenvalue $(-1)^L$. Hence $P_{d,T}\mathscr C_T$ lies in the $R$-eigenspace of eigenvalue $(-1)^d$. The operator $D_T$ commutes with $R$.

In the uncoupled magnetic basis of (3), $D_T$ is diagonal with eigenvalue $4m_Am_B$, subject to

$$
m_A+m_B+m_C=0,\qquad |m_A|,|m_B|\le h,\qquad |m_C|\le T.
$$

Auxiliary antisymmetry removes every state with $m_A=m_B$. A positive eigenvalue therefore corresponds to a distinct positive pair $1\le a<b\le h$ with $a+b\le T$, or its simultaneous negative. The transverse half-turn interchanges these two states. They supply exactly one positive eigenvector in each $R$ parity, independently of their fixed common phase. Therefore the positive inertia of $D_T$ on either parity sector is precisely

$$
\boxed{p_{h,T}=
\#\{(a,b):1\le a<b\le h,\ a+b\le T\}
=\sum_{a=1}^{h-1}\max\{0,\min(h,T-a)-a\}.}
\tag{9}
$$

When $T\le h+1$, the upper cutoff on $b$ is inactive and the count simplifies to

$$
\boxed{p_{h,T}=\left\lfloor\frac{(T-1)^2}{4}\right\rfloor
\quad(1\le T\le h+1),\qquad p_{h,0}=0.}
\tag{10}
$$

For example, the formula follows by counting $a=1,\ldots,\lfloor(T-1)/2\rfloor$ and the allowed $b=a+1,\ldots,T-a$. It is a uniform integer count, not a list of evaluated physical cases.

## Kernel multiplicity bound

Every vector $u$ in the kernel of the compression (6) has $\langle u,D_Tu\rangle=0$. Project such vectors onto the positive spectral subspace of $D_T$ in their fixed parity. This projection is injective on $\ker\mathsf K_T$. For if its positive component were zero, the equality of the quadratic form would force the negative component to be zero as well. The vector would then belong to the ambient radical, excluded by (8).

Thus the complete highest multiplicity of spin $T$ in the actual matched scalar kernel satisfies

$$
\boxed{\dim\ker\mathsf K_T\le p_{h,T}.}
\tag{11}
$$

In particular,

$$
\boxed{\mathcal K_{T=0}=\mathcal K_{T=1}=\mathcal K_{T=2}=0,
\qquad \dim\ker\mathsf K_3\le1.}
\tag{12}
$$

The spin-three statement bounds its highest multiplicity, so its total isotypic dimension is at most seven before physical symplectic tensoring. It does not remove the exceptional quadrupole block when that spin actually occurs. The absence of spins zero through two is unconditional in $h\ge2$, $1\le s\le h$, and does not use the large-$h$ Gaussian spin floor.

## Relation to the remaining gap problem

The actual carrier (6) and exit (7) give a finite exact spectral target with all boundaries included. The [classical cluster theorem](scalar-classical-cluster.md) separately computes the Gaussian quadratic comparison pencil and its Chebyshev root clusters. No equality between that comparison and (6) at finite $h$ is claimed. In particular, repeated comparison roots require a genuine bound on the splitting of actual Casimir parameters before they imply separation of integral total spins.

The inertia bound controls low-spin absence and possible multiplicity; it does not locate all remaining scalar kernel spins, remove couplings between adjacent spins, or prove a nonsingular joint normal. The invariant scalar channel $s=h+1$ is excluded because its polynomial source reaches the Pfaffian kernel degree and invalidates (8). A continuation can use (6) to seek an actual Casimir localization or a direct coupled-normal theorem without dropping that distinction.
