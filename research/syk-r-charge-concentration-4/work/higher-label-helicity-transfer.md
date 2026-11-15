# The full higher-label contraction has a small helicity transfer

Date: 2026-11-15. Status: the cutoff-removal identity on retained total body spins, complete helicity raising matrix, and direct finite scalar sums below have uniform derivations, pending independent review. They retain the newly appearing extreme helicities and the final total-body-spin cutoff. No all-label scalar raising-adjoint identity or sign theorem is claimed.

The [entry](../ENTRY.md) was reread in full after resumption. Inputs are the [complete higher-label inclusion](higher-label-next-embedding.md), [spherical source raising theorem](higher-label-spherical-source.md), [closed source spectrum](higher-label-source-spectrum.md), and [constrained spherical inverse](body-spherical-inverse.md). No finite physical-parameter enumeration or numerical rank certificate is used.

The subsequent [coherent sign theorem](higher-label-eventual-sign.md) proves common Gram and vector signs when $h+1\ge18(s+c)(s+c+1)$, without evaluating the full signed sum below. These exact helicity formulas remain available for its complementary physical range; the canonical primitive zero is retained.

## The actual scalar target

Fix $s\ge0$, $c\ge1$, $h\ge\max\{2,s+2c-1\}$, and put

$$
m=s+c,\qquad
j=h+s-2a,\qquad0\le a\le s,
\qquad H=h(h+1),\qquad J=j(j+1).
$$

The parameter is $R=Q^af_j$, where $f_j$ has unit spherical norm. The same real harmonic Pfaffian coordinates $P_b$ are sphere orthonormal. Let

$$
T_c=\mathcal J_{h+m}F_R,
\qquad
v_c^b=P_bT_c,
\qquad
u_c^b=\Pi_m v_c^b.
\tag{1}
$$

Here $F_R$ is the full rank-$c$ source and $\Pi_m$ is the componentwise polynomial cutoff from the proved inclusion. The complete actual one-site contraction is computed from $u_c$ and the reciprocal spherical weight $W_{s,c}^{-1}$.

## Exact removal of the orbital cutoff within each retained spin

Fix a total body spin $L\le m$. Use the full parity-$m$ tensor-harmonic block of the inverse theorem:

$$
\mathcal V_L=\mathcal E_L\oplus\mathcal O_L,
\qquad
\mathcal R_L=\ker(P_{\mathcal E_L}W_L|_{\mathcal E_L}).
$$

The accepted exact dimension argument gives

$$
W_L\mathcal R_L=\mathcal O_L,
\qquad W_L^{-1}\mathcal O_L=\mathcal R_L.
\tag{2}
$$

Write the complete unprojected source in this block as

$$
z_L=\pi_Lv_c=u_L+o_L,
\qquad
u_L\in\mathcal E_L\cap\mathcal R_L^\perp,
\quad o_L\in\mathcal O_L.
$$

The constraint on $u_L$ is the actual full Cartan-annihilator theorem. It is not imposed on an arbitrary tensor field. Equation (2) gives

$$
\langle u_L,W_L^{-1}o_L\rangle=0,
\qquad
\langle o_L,W_L^{-1}o_L\rangle=0,
$$

because the first pairs the relation annihilator with the relation, and the second pairs the omitted orbital space with a relation contained in the allowed space. Symmetry gives the other cross term. Therefore

$$
\boxed{
\langle z_L,W_L^{-1}z_L\rangle
=\langle u_L,W_L^{-1}u_L\rangle
\qquad(L\le m).
}
\tag{3}
$$

The same identity holds after polarization and after tensoring the auxiliary index. Thus the actual scalar contraction may use the unprojected product source in every retained total-spin block:

$$
\boxed{
w_L=\sum_b\int_{\mathbb S^2}
(\pi_Lv_c^b)^{\mathsf T}W_{s,c}^{-1}(\pi_Lv_c^b)\,d\sigma,
\quad0\le L\le m.
}
\tag{4}
$$

The total-spin cutoff remains essential. For $L>m$, the actual polynomial annihilator vanishes, but no identity in (2)–(3) asserts that the unprojected norm in (4) vanishes. Such spins are excluded from the scalar sums below.

## Normalized helicity coordinate

Let $\tau^{(r)}_\mu(\omega)$ be the unit generator-spin-$r$ tensor of helicity $\mu$ along $\omega$. Couple it with a unit-normalized spin-weighted spherical harmonic of total spin $j$ and opposite frame phase. This gives the orthonormal helicity basis for the spin-$j$ multiplicity space of rank-$r$ tensor fields, indexed by $-r\le\mu\le r$. The physical bound implies $j\ge c$, so no intermediate helicity is absent.

The equivariant transformed source has real amplitudes $z^{(r)}_\mu$ in this basis. Choose the consistent phases described below, and initialize

$$
\boxed{
z^{(0)}_0=C_{h,s,a},
\qquad
C_{h,s,a}=2^{h+s}a!\left(\frac32\right)_{h+s-a}.
}
\tag{5}
$$

This is the literal Fischer conversion of the original scalar parameter. It is independent of the final generator label.

Let $\mathcal L_r$ denote the orbital Casimir $-\Delta_S$ on rank-$r$ tensor fields of fixed total spin $j$. Its helicity matrix has entries

$$
\boxed{
(\mathcal L_r)_{\mu\mu}=J+r(r+1)-2\mu^2,
}
\tag{6}
$$

$$
\boxed{
(\mathcal L_r)_{\mu+1,\mu}
=(\mathcal L_r)_{\mu,\mu+1}
=-\sqrt{(r-\mu)(r+\mu+1)(j-\mu)(j+\mu+1)}.
}
\tag{7}
$$

All other entries are zero. One obtains (6)–(7) from
$\mathbf L=\mathbf J_{\rm total}-\mathbf J_{\rm gen}$:
the radial orbital component is zero, the radial total and generator components both have helicity $\mu$, and the two ladder products give the displayed square roots. Phases may be chosen to make these neighboring entries negative for every rank simultaneously.

Multiplication by $\omega$ followed by the orthogonal STF projection is a rectangular diagonal matrix $N_r$ from rank $r$ to rank $r+1$:

$$
\boxed{
(N_r)_{\mu\mu}=n_{r,\mu}
=\sqrt{\frac{(r+1)^2-\mu^2}{(r+1)(2r+1)}},
\qquad -r\le\mu\le r.
}
\tag{8}
$$

Its two extreme output rows are zero. Formula (8) is the actual spin-$r$ tensor times the helicity-zero unit vector, projected to the highest spin $r+1$. Equivalently it is the normalized coefficient
$\langle r,\mu;1,0\mid r+1,\mu\rangle$.
The same phase convention makes (8) positive while retaining (7).

## The complete rectangular raising matrix

For the step from rank $r$ to rank $r+1$, put

$$
t=s+r+1,\qquad \ell=t+r+1=s+2r+2.
$$

The proved spherical source operator gives the exact helicity matrix

$$
\boxed{
\mathcal D_r
=[H-t(t+1)]N_r
+tN_r\mathcal L_r-(t+1)\mathcal L_{r+1}N_r.
}
\tag{9}
$$

To derive (9), use the componentwise commutator

$$
[-\Delta_S,\omega_i]
=2\omega_i-2(\nabla_S)_i.
$$

After STF projection, it expresses the tensor gradient as
$N_r-(\mathcal L_{r+1}N_r-N_r\mathcal L_r)/2$.
Substitution into the actual spherical raising operator gives (9), with the Laplacian acting on the tensor's orbital dependence throughout.

All nonzero entries of (9) simplify explicitly. Its diagonal is

$$
\boxed{
(\mathcal D_r)_{\mu\mu}
=n_{r,\mu}\,[H-J-\ell(\ell+1)+2\mu^2].
}
\tag{10}
$$

The two neighboring entries from an input helicity $\mu$ are

$$
\boxed{
\begin{aligned}
(\mathcal D_r)_{\mu+1,\mu}
&=(\ell-\mu)
\sqrt{\frac{(r+\mu+1)(r+\mu+2)(j-\mu)(j+\mu+1)}
{(r+1)(2r+1)}},\\
(\mathcal D_r)_{\mu-1,\mu}
&=(\ell+\mu)
\sqrt{\frac{(r-\mu+1)(r-\mu+2)(j+\mu)(j-\mu+1)}
{(r+1)(2r+1)}}.
\end{aligned}}
\tag{11}
$$

The complete source is therefore determined by the finite recurrence

$$
\boxed{z^{(r+1)}=\mathcal D_rz^{(r)},\qquad0\le r<c,}
\tag{12}
$$

with the scalar initial vector (5). This is the same complete transformed source as the closed $c+1$-orbital formula, now in a $2r+1$-dimensional helicity multiplicity space.

The new extreme helicities are explicitly retained:

$$
\begin{aligned}
(\mathcal D_r)_{r+1,r}
&=(t+1)\sqrt{2(j-r)(j+r+1)},\\
(\mathcal D_r)_{-r-1,-r}
&=(t+1)\sqrt{2(j-r)(j+r+1)}.
\end{aligned}
\tag{13}
$$

They are nonzero in the physical range. Any proposed raising-adjoint identity must include these rows; the diagonal multiplication map $N_r$ alone would omit them.

There is only one path from the scalar initial vector to either final extreme. Multiplying the complete boundary entries (13) therefore gives the closed endpoint amplitudes

$$
\boxed{
z^{(c)}_{c}=z^{(c)}_{-c}
=C_{h,s,a}\,2^{c/2}(s+2)_c
\sqrt{\frac{(j+c)!}{(j-c)!}}.
}
\tag{13a}
$$

These are nonzero, with the phases fixed in (6)–(8). No interior helicity amplitude is inferred from (13a) alone.

## Direct magnetic scalar sum

The exact inverse weight has helicity eigenvalues

$$
\lambda_\mu^{-1}(s,c)
=(-1)^\mu
\frac{2(m+1-\mu)!(m+1+\mu)!}
{(2m+2)!\,s!\,(m+c+1)!}.
\tag{14}
$$

Because (4) uses the unprojected product within each retained total body spin, its helicity coefficient is the direct product of an ordinary spin-$h$ harmonic and the source's spin-weight-$\mu$ harmonic. The normalized product formula and Clebsch–Gordan orthogonality give

$$
\boxed{
w_L=(2h+1)(2L+1)
\sum_{\mu=-c}^{c}
\lambda_\mu^{-1}(s,c)\,[z^{(c)}_\mu]^2
\begin{pmatrix}h&j&L\\0&\mu&-\mu\end{pmatrix}^{\!2},
\qquad0\le L\le m.
}
\tag{15}
$$

A symbol violating $|\mu|\le L$ or a triangle condition is zero. The real phase convention makes the squared source amplitudes in (15) ordinary real squares; using invariant dual pairs gives the same scalar. The alternating signs of the actual Frobenius contraction remain entirely in (14).

For normalization, multiply a sphere-unit spin-$h$ harmonic by a sphere-unit spin-weight-$\mu$ harmonic of degree $j$. Its projection to total spin $L$ has product coefficient
$\sqrt{(2h+1)(2j+1)/(2L+1)}$
times the two Clebsch–Gordan coefficients for the magnetic row and the row $(0,\mu)$. Summing the squared first coefficient over the auxiliary magnetic index gives $(2L+1)/(2j+1)$. Their product is precisely the prefactor and squared symbol in (15). Thus no unspecified source or recoupling normalization remains.

The complete actual one-site scalars are consequently

$$
\boxed{
\Gamma_a=\sum_{L=0}^{m}w_L,
\qquad
\gamma_a=\frac1{2J}\sum_{L=0}^{m}
[H+J-L(L+1)]w_L.
}
\tag{16}
$$

Equation (16) follows from the same exact Landé identity as before. It retains the full actual embedded next kernel and the final total-spin cutoff. Its summands contain only the finite source recurrence (10)–(12), explicit reciprocal factorial weights (14), and finite angular-momentum coefficients.

## Exact total-spin boundary for the vector scalar

The total-spin sum in the vector contraction can be removed uniformly, without an assumption about the source amplitudes. Fix one helicity $\mu$, and write

$$
f_L^{(\mu)}=\langle h,0;j,\mu\mid L,\mu\rangle,
\qquad S=H+J,
\qquad d=|h-j|,
\qquad p=h+j+1.
$$

The coupled index runs from $L_{\min}=\max(d,|\mu|)$ to $h+j$. In that basis the full operator $J_{A,z}$ is Jacobi, with diagonal and neighboring entries

$$
\boxed{
b_L^{(\mu)}=\frac{\mu[L(L+1)+H-J]}{2L(L+1)},
\qquad
a_L^{(\mu)}
=\frac12\sqrt{
\frac{[(L+1)^2-\mu^2][(L+1)^2-d^2][p^2-(L+1)^2]}
{(L+1)^2(2L+1)(2L+3)}}.
}
\tag{17}
$$

When $\mu=0$, the diagonal is identically zero, including $L=0$. The diagonal is the usual vector projection onto the coupled total spin. The rank-one ladder relations give the neighboring coefficient, with both triangle boundaries displayed. Choose phases so that every interior $a_L^{(\mu)}$ is positive.

The coordinate vector $f^{(\mu)}$ has $J_{A,z}$ eigenvalue zero, so

$$
a_Lf_{L+1}+b_Lf_L+a_{L-1}f_{L-1}=0.
\tag{18}
$$

Superscripts $\mu$ are suppressed temporarily. Define the exact partial Casimir moment

$$
Q_\mu=\sum_{L=L_{\min}}^{m}
[S-L(L+1)]f_L^2.
$$

Then its complete boundary value is

$$
\boxed{
\begin{aligned}
Q_\mu={}&2a_m^2
\left[(2m+3)f_m^2+(2m+1)f_{m+1}^2\right]\\
&+2a_m\mu\,
\frac{(m+1)^2+H-J}{m+1}\,f_mf_{m+1}.
\end{aligned}}
\tag{19}
$$

All quantities on the right are boundary Clebsch–Gordan coordinates and the explicit coefficient (17). The first omitted total spin $m+1$ is retained; it is not set to zero.

Here is a derivation that includes possible magnetic endpoints. Let $C$ denote the diagonal coupled Casimir, $C_L=L(L+1)$, and let $A$ denote the Jacobi matrix (17). On the product vector with auxiliary magnetic weight zero, write

$$
(C-S)f=p_++p_-,\qquad
A(C-S)f=p_+-p_-,
$$

where $p_\pm$ are the coupled coordinates of
$\sqrt{H[J-\mu(\mu\mp1)]}\,|h,\pm1;j,\mu\mp1\rangle$.
They obey $Ap_\pm=\pm p_\pm$. If an endpoint state is absent, its coefficient and the whole vector $p_\pm$ are zero; no division by that coefficient is made.

For two Jacobi eigenvectors, summing the difference of their recurrence equations gives the finite Christoffel–Darboux identity. Applying it to $(f,p_+)$ and $(f,p_-)$, with eigenvalue differences $-1$ and $1$, gives

$$
Q_\mu=a_m[f_{m+1}z_m-f_mz_{m+1}],
\qquad z=ACf.
\tag{20}
$$

The lower boundary term is zero because $a_{L_{\min}-1}=0$. Since $Af=0$, equation (18) gives

$$
\begin{aligned}
z_m&=2(2m+1)a_mf_{m+1}+2m b_mf_m,\\
z_{m+1}&=-2(2m+3)a_mf_m-2(m+2)b_{m+1}f_{m+1}.
\end{aligned}
$$

Finally
$m b_m+(m+2)b_{m+1}
=\mu[(m+1)^2+H-J]/(m+1)$.
Substitution in (20) proves (19). The upper endpoint $m+1=h+j$, when it occurs, is covered by the zero next Jacobi link.

In the full physical range $h\ge m$, every coefficient $S-L(L+1)$ in the defining sum for $Q_\mu$ is strictly positive for $L\le m$. Also $L_{\min}\le m$, and the first coordinate of a nonzero eigenvector of the irreducible Jacobi matrix is nonzero. Thus

$$
\boxed{Q_\mu>0\qquad(-c\le\mu\le c).}
\tag{21}
$$

This positivity concerns the individual partial Casimir moment, not their signed Frobenius combination. Equations (15)–(16) now give the actual vector coefficient with no remaining total-spin sum:

$$
\boxed{
\gamma_a=\frac{2h+1}{2J}
\sum_{\mu=-c}^{c}
\lambda_\mu^{-1}(s,c)\,[z^{(c)}_\mu]^2Q_\mu,
}
\tag{22}
$$

Here $Q_\mu$ is evaluated by the boundary expression (19). The alternating reciprocal weights in (14) remain. No cancellation or sign for their final helicity sum has been assumed.

## Raising-adjoint target and scope

The shared helicities of neighboring generator labels satisfy the exact reciprocal-weight ratio obtained from (14):

$$
\frac{\lambda_\mu(s,c+1)}{\lambda_\mu(s,c)}
=\frac{(2m+4)(2m+3)(s+2c+3)(s+2c+2)}
{(m+2)^2-\mu^2}.
$$

This ratio does not establish an adjoint scalar recurrence, because the complete raising matrix (11) has neighboring helicity entries and the extra rows (13), and the retained total-spin cutoff changes from $m$ to $m+1$.

The label-two scalar telescope suggests a possible higher-order boundary identity, but no such identity is asserted here. Equations (3), (12), and (15) give the exact constrained data to which it would have to apply. In particular the orbital projection has been removed only by its proved relation-space cancellation on $L\le m$, and no unproved vanishing above that cutoff has been used.

The next problem is the remaining signed helicity sum (22), or an actual raising-adjoint identity for these same constrained boundary values. The scalar Gram retains its partial total-spin norm sum in (16). A pointwise norm identity on an unrestricted tensor field, an omission of the new helicities, or replacing the total-spin cutoff by the whole harmonic expansion would answer a different question.
