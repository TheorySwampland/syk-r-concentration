# The invariant scalar next kernel and its canonical intersection

Date: 2026-11-15. Status: the complete one-site boundary extension, exact canonical-next antisymmetry intersection, and reduced-normal statement below have uniform derivations. The full invariant scalar channel is not asserted to be generically exact modulo its incoming image.

The [entry](../ENTRY.md) was reread in full. This note treats the excluded scalar boundary $s=h+1$ separately, using the actual scalar Jacobi matrix from [the one-site calculation](scalar-one-site-vector.md) and the retained polynomial Pfaffian resolution. No finite physical parameter enumeration or numerical rank certificate is used.

## The complete invariant scalar channel

Let $h\ge2$, $U=R_h$, $Q=x_1^2+x_2^2+x_3^2$, and

$$
A=A_{h+1}=\mathbb C[x_1,x_2,x_3]/\operatorname{Ann}(Q^{h+1}).
$$

The actual critical, middle, and target degrees are $h,h+1,h+2$. The first two are the full polynomial spaces $S_h,S_{h+1}$, while the target is the quotient by its complete harmonic relation $\mathcal H_{h+2}$.

Use the irreducible spin-$h$ alternating net $\Omega$ and its signed Pfaffian vector $P$, whose components form a basis of $\mathcal H_h$. Its grade-three polynomial resolution gives

$$
\ker(\Omega:U\otimes S_h\to U\otimes S_{h+1})
=\mathbb CP,
\tag{1}
$$

$$
\ker(\Lambda^2\Omega:S_h\otimes\Lambda^2U\to
S_{h+2}\otimes\Lambda^2U^*)
=P\wedge U.
\tag{2}
$$

The right side of (1) is total spin zero; the right side of (2) is total spin $h$ and has dimension $2h+1$. Write

$$
\mathcal K=\ker[\Lambda^2\Omega:
\Lambda^2U\otimes S_h\to\Lambda^2U^*\otimes A_{h+2}],
\qquad \mathcal C=P\wedge U\subseteq\mathcal K.
\tag{3}
$$

The space $\mathcal C$ is the full incoming canonical image. The distinction between (2) and (3) is essential: an element of $\mathcal K$ may have a nonzero harmonic polynomial product.

Although the full critical first factor has the kernel (1), its action in one auxiliary slot is injective on the antisymmetric critical source:

$$
\boxed{\Omega_B:\Lambda^2U\otimes S_h
\longrightarrow U_A\otimes U_B\otimes S_{h+1}
\text{ is injective}.}
\tag{4}
$$

Indeed a vector in its kernel has the form $v_A P_B$ with constant $v\in U$, by applying (1) row by row. Auxiliary antisymmetry would require $v\otimes P=-P\otimes v$. Since the coefficient values of $P$ span $U$, this forces $v=0$. Thus the map $X\mapsto y_X=\Omega_BX$ still embeds the entire actual compound kernel into its next-kernel parameter space.

## Every next-kernel constituent

Let

$$
N=\ker[\Omega:U\otimes A_{h+1}\to U\otimes A_{h+2}].
$$

The middle Frobenius metric is the positive sphere metric, up to the common factor $(2h+3)!$. The exact angular equation is therefore

$$
N=\ker\left[\operatorname{pr}_{S_h}
(\mathbf J_h\cdot n):U\otimes S_{h+1}\to U\otimes S_h\right].
\tag{5}
$$

In total one-site spin $j$, the adjacent angular coefficient remains

$$
t_L^2=
\frac{[(h+j+1)^2-L^2][L^2-(h-j)^2]}
{4(4L^2-1)}.
\tag{6}
$$

For every odd $j=1,3,\ldots,2h+1$, the source has one more allowed angular summand than the target. The recurrence

$$
y_{h+1}=1,\qquad
y_{L-2}=-\frac{t_L}{t_{L-1}}y_L
\tag{7}
$$

determines one kernel line, with every internal divisor nonzero. For a positive even $j$, the retained source and target multiplicities agree and the bidiagonal determinant from (6) is nonzero. At $j=0$, the source is absent and the target has one copy: this is the cokernel dual to (1), not an additional next-kernel constituent. Consequently

$$
\boxed{N=\bigoplus_{a=0}^{h}R_{2h+1-2a}.}
\tag{8}
$$

Its dimension is $(h+1)(2h+3)$. Equivalently, the polynomial Pfaffian sequence in degree $2h+1$, followed by Fischer duality and the actual middle catalecticant inverse, gives the complete inclusion

$$
\boxed{S_{2h+1}\xrightarrow{\sim}N,
\qquad R\longmapsto\Phi_{h+1}^{-1}P(\partial)R.}
\tag{9}
$$

No formal negative-spin term is appended to (8). The failed surjectivity of the next first factor is already accounted for by its separate trivial cokernel.

## Exact scalar signs and the sole vector zero

Normalize each embedding $Y_j$ by (7), with the middle sphere metric and a unit compact parameter vector. Its scalar Gram is

$$
\Gamma_j=\sum_L|y_L|^2>0.
$$

The boundary telescope used in the scalar one-site theorem remains valid in this enlarged range. Its only change is that the upper exit is an actual zero at $j=1$. It gives

$$
\boxed{
\gamma_j=
\frac{[(h+j+1)^2-(h+2)^2][(h+2)^2-(h-j)^2]}
{4(2h+3)j(j+1)},
\quad j=1,3,\ldots,2h+1.
}
\tag{10}
$$

For completeness, the telescope uses the full magnetic-zero operator $Z=J_{h,z}$ on $R_h\otimes R_j$ and the identity

$$
[Z,[Z,\mathcal L^2]]
=\mathcal L^2-h(h+1)-j(j+1)+2Z^2.
$$

The vector (7) has only the exit $Zy=t_{h+2}|h+2\rangle$. Its expectation gives $\gamma_j=(2h+5)t_{h+2}^2/[j(j+1)]$, which is exactly (10). When $j=1$, the ambient triangle ends at $L=h+1$, so this exit is zero and the same identity gives $\gamma_1=0$; no nonexistent angular level is inserted.

It follows that

$$
\boxed{\gamma_j>0\quad(j=3,5,\ldots,2h+1),
\qquad\gamma_1=0.}
\tag{11}
$$

The unique $R_1$ in (8) is literally

$$
\boxed{N_{m can}=P\,S_1.}
\tag{12}
$$

Indeed $P\ell$ is killed by the full polynomial first factor for every linear form $\ell$, and these vectors form a nonzero spin-one submodule. Multiplicity one in (8) identifies it with the whole lowest constituent. Its zero vector coefficient is consistent with (10), rather than an indication that the scalar Gram degenerates.

## Exact canonical-next antisymmetry intersection

The actual first image has no additional class supported in (12):

$$
\boxed{
\Omega_B\mathcal K\cap
(N_{{\rm can},A}\otimes U_B)
=\Omega_B\mathcal C.
}
\tag{13}
$$

To prove it, write such an image as

$$
y_{ab}=P_a\beta_b(x),\qquad
\beta\in U\otimes S_1,
\qquad y=\Omega_BX, X\in\mathcal K.
$$

The middle degree is a full polynomial space, so these are literal polynomial equations. Multiplying in the $B$ slot by $P^{\mathsf T}$ gives

$$
P_a(P^{\mathsf T}\beta)=0
\quad\text{for every }a.
$$

Hence $P^{\mathsf T}\beta=0$. Exactness of the polynomial Pfaffian resolution at linear coefficient degree gives $\beta=\Omega v$ for a constant $v\in U$. But

$$
\Omega_B(P\wedge v)=P_A(\Omega v)_B=y.
$$

The injectivity (4) forces $X=P\wedge v$. The converse is immediate. This proves (13) on the complete actual image, with both the crossed condition and the antisymmetric lift retained.

In particular the sole vector-zero parameter does not create a new noncanonical source in this invariant scalar channel. The result concerns its intersection with the full image, not the radical of a restricted canonical Gram submatrix.

## The moving canonical bundle and the quotient normal

For any actual net deformation $\Omega_t$, the polynomial Pfaffian identity gives

$$
(\Lambda^2\Omega_t)(P_t\wedge v)=0.
$$

Near the matched net, these vectors form the full rank-$(2h+1)$ canonical incoming bundle. Differentiating and pairing with any old kernel vector shows that its full first normal annihilates $\mathcal C$ in both slots:

$$
\boxed{\mathcal N(\mathcal C,\mathcal K)=0.}
\tag{14}
$$

This holds for arbitrary actual net variations, not only relative coefficient recombinations. Thus the correct normal problem is on $\mathcal K/\mathcal C$ and its full dual cokernel. Requiring an invertible normal on all of $\mathcal K$ would contradict the persistent incoming image.

There is also an exact quotient harmonic model. By the scalar apolar relation,

$$
X\in\mathcal K\quad\Longleftrightarrow\quad
F_X=(\Lambda^2\Omega)X\in\Lambda^2U^*\otimes\mathcal H_{h+2}.
$$

Equation (2) makes $X\mapsto F_X$ injective on $\mathcal K/\mathcal C$. The top harmonic map is injective into the quotient by $\mathcal C$ as well:

$$
\boxed{
\mathcal K/\mathcal C\hookrightarrow
(\Lambda^2U\otimes\mathcal H_h)/\mathcal C,
\qquad [X]\longmapsto[\pi_hX].
}
\tag{15}
$$

Indeed $\mathcal C$ is componentwise harmonic. If $\pi_hX\in\mathcal C$, subtract that canonical vector and write the result as $QZ$. Its product is both harmonic and divisible by $Q$, hence zero. The polynomial compound kernel has no source of degree $h-2$, so $Z=0$.

For a relative symmetric traceless direction $G$, the complete scalar Gaussian normal still reads

$$
\mathcal N_G(X,Z)
=2^{h+1}(h+1)!\,
\mathbb E\!\left[(\xi^{\mathsf T}G\xi)
(\pi_hX)(\xi)^{\mathsf T}F_Z(\xi)\right].
\tag{16}
$$

Equation (14) makes (16) a well-defined mixed pairing on the two quotient images above. It is not a positive norm and does not make its five-dimensional family generically nonsingular by itself.

## The high-spin reduced normal modulo the incoming image

The scalar Ward calculation requires no full-source critical injection to establish its bilinear identity. Its first image on the antisymmetric source is injective by (4). Thus the actual self-normal in total spin $T\ge1$ is the restriction, by the same congruence, of the diagonal multiplicity form

$$
G_T=\operatorname{diag}_{j=1,3,\ldots,2h+1}
\left\{\frac{\gamma_j}{2}
[T(T+1)+j(j+1)-h(h+1)]\right\},
\tag{17}
$$

with only admissible coupling coordinates retained. Suppose

$$
\boxed{T(T+1)>h(h+1)-12.}
\tag{18}
$$

Every $j\ge3$ entry is then positive by (11), while the $j=1$ entry is zero. Restriction to the real actual parameter subspace preserves this semidefinite form, with radical exactly its intersection with the $j=1$ coordinates. By (13), that radical is precisely the canonical multiplicity line at $T=h$, and is zero at every other $T$.

Consequently the reduced self-normal on $\mathcal K/\mathcal C$ is nondegenerate throughout (18). This statement retains the entire multiplicity space and the moving canonical kernel. It does not repair the exceptional spin three by a quadrupole and does not delete cross-spin normal blocks.

The remaining invariant-scalar problem includes the lower-spin range, the actual coupling of nearby quotient-kernel spins, and possible higher-order repairs. Equations (13)–(18) separate those obligations from the canonical incoming image without assuming that the latter exhausts the matched or generic kernel.
