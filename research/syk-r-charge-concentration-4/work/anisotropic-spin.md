# Anisotropy and the rank of the persistent harmonic source

Date: 2026-11-01. Status: the parameter reduction and harmonic-source coefficient-rank bound below have complete symbolic derivations, pending independent review. The known relative harmonic kernel has coefficient rank at least $h$, so it does not obstruct rank-three exclusion when $q=2h+1\ge9$. No full positive-label rank-three exclusion or RC theorem is established.

The [entry](../ENTRY.md) was reread in full. The predecessor [bare anisotropy theorem](../../syk-r-charge-concentration-3/work/spin-compound-anisotropy.md), [adjacent primitive injection](../../syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md), [full axial normal calculation](../../syk-r-charge-concentration-3/work/spin-compound-all-channel.md), and [persistent relative harmonic source](../../syk-r-charge-concentration-3/work/spin-compound-relative-module.md) are used as established inputs. Their completed channels are not re-proved here.

## Diagonal rescaling has one essential parameter

Let $U=\operatorname{Sym}^{2h}\mathbb C^2$ carry its invariant symmetric bilinear form. The standard $E,F,H$ are skew-adjoint for that form, and hence define actual alternating matrices. Consider

$$
\Omega_{a,b}=xF-a yH-b zE,\qquad a\ne0.
$$

Multiply the whole net by $a^{-1}$ and conjugate $U$ by a torus element whose adjoint action is $F\mapsto aF$, $E\mapsto a^{-1}E$, $H\mapsto H$. The result is exactly

$$
\boxed{xF-yH-\frac b{a^2}zE.}
\tag{1}
$$

These operations preserve the actual alternating-net condition and change the ordinary compound by invertible source and target transformations. The body coordinates and their full relations are held fixed. Thus the proposed two-parameter diagonal deformation contains only one essential relative parameter and does not enlarge the accepted axial architecture. In particular it cannot remove the relative harmonic source that persists for every invertible coefficient recombination.

Equation (1) does not grant a Borel symmetry to a fixed anisotropic net. The rank argument below uses a different equivariant construction on a free body source, for which the symmetry is explicitly retained.

## Actual persistent source

Put $q=2h+1$, $S=\mathbb C[x,y,z]$, and let $g\in\operatorname{GL}(S_1)$ be an invertible relative coefficient change. Let $\Omega_g$ be the corresponding irreducible spin net, with signed Pfaffians $P_{g,i}$, and define the **full ambient** Pfaffian gradients

$$
\alpha_{g,i}=\left.\nabla_{\Omega}P_i\right|_{\Omega_g}
\in\Lambda^2U\otimes S_{h-1}.
\tag{2}
$$

The derivative in (2) is taken with respect to all skew matrix entries before restricting to the three-dimensional net. It is not merely a derivative with respect to $x,y,z$.

Let $Q_g^{\mathrm{sc}}$ be the dual quadratic defining the scalar Pfaffian harmonics, and let $Q_B$ be the body dual quadratic. The accepted persistent parameter space is

$$
\mathscr H_g=
\ker Q_g^{\mathrm{sc}}(\partial)|_{S_{h+1}}
\cap\ker Q_B(\partial)|_{S_{h+1}}.
\tag{3}
$$

For $F\in\mathscr H_g$, express its derivatives uniquely in the Pfaffian basis,

$$
\partial_aF=\sum_i c_{ia}P_{g,i},
$$

and let $\xi_a$ be the three bottom body generators in the channel $M_{h-1,2}$. The actual source is

$$
\mathcal C_F=\sum_{i,a}c_{ia}\alpha_{g,i}\,\xi_a.
\tag{4}
$$

The predecessor proves that (4), tensored with the full symplectic multiplicity $V_{\operatorname{Sp}_{2h+2}}(1,1)$, injects into the actual ordinary second-compound kernel. In this channel the source is literally $S_{h-1}\otimes V_2$: its first Cartan relation begins in degree $h$. Hence every coefficient-rank assertion below is made in the actual source before any relation appears. No body relation is silently removed.

## Uniform rank bound

**Theorem.** For every $h\ge2$, every invertible $g$, and every nonzero source in the full persistent subspace

$$
V_{\operatorname{Sp}_{2h+2}}(1,1)\otimes\mathscr H_g,
$$

the coefficient flattening between $\Lambda^2U$ and the full body space has rank at least $h$.

The proof first establishes a stronger purely linear statement on the full scalar-harmonic space

$$
\mathcal H_{h+1,g}=\ker Q_g^{\mathrm{sc}}(\partial)|_{S_{h+1}},
$$

without imposing the body harmonic equation. Formula (4) remains a well-defined free-source tensor there, because each derivative of a scalar-harmonic $F$ is scalar harmonic of degree $h$, and the Pfaffians form a basis of that space. Such tensors need not be raw compound cycles unless the additional body equation holds.

### Reduction to a coherent harmonic

For $g=1$, the space $\mathcal H_{h+1,1}$ is the irreducible spin-$(h+1)$ module. Polarization, expansion in the equivariant Pfaffian basis, and the full ambient gradient in (2) are equivariant under the diagonal auxiliary $\operatorname{SL}_2$. The target is the free tensor space $\Lambda^2U\otimes S_{h-1}\otimes V_2$, with its corresponding linear action on each flattening factor.

The projective locus where the tensor (4) has coefficient rank at most $h-1$ is consequently closed and invariant. If nonempty, its Borel fixed point must be the unique highest line in the irreducible parameter module. Thus it suffices to show rank at least $h$ for one coherent null power, chosen below as $F=z^{h+1}$. This is a rank argument on the complete free-source map; it does not assume equivariance of the anisotropic raw kernel.

An arbitrary $g$ is removed by the invertible change of polynomial coordinates $u=gX$, together with the corresponding invertible change in the three gradient-generator coordinates $\xi_a$. The chain rule gives precisely these changes in (4). They act only by invertible transformations on its body flattening factor, while the auxiliary Pfaffian gradient is transported from the same actual spin net. Thus coefficient rank is unchanged, and the $g=1$ rank bound proves it for every relative $g$.

### A triangular Pfaffian cofactor

Take the usual basis $v_i=u^{2h-i}v^i$ of $U$, indexed by $0\le i\le2h$, and normalize the invariant form by

$$
\langle v_i,v_j\rangle=b_i\,\delta_{i+j,2h},
\qquad b_i=\frac{(-1)^i}{\binom{2h}{i}}.
$$

The alternating matrix of $xF-yH-zE$ has nonzero entries only on the three antidiagonals

$$
i+j=2h-1,\quad 2h,\quad 2h+1,
$$

with coefficients proportional respectively to $x,y,z$. Delete index zero, and split the remaining indices as $1,\ldots,h$ and $2h,2h-1,\ldots,h+1$. Its principal alternating matrix has block form

$$
\begin{pmatrix}A&T\\-T^{\mathsf T}&0\end{pmatrix},
\tag{5}
$$

where $T$ is upper triangular with at most two superdiagonals. More precisely,

$$
T_{ii}=c_i z,\qquad
T_{i,i+1}=d_i y,\qquad
T_{i,i+2}=e_i x,
\tag{6}
$$

and every displayed diagonal coefficient $c_i$ and first-superdiagonal coefficient $d_i$ is nonzero. Directly from $Fv_j=(2h-j)v_{j+1}$, $Hv_j=(2h-2j)v_j$, and $Ev_j=jv_{j-1}$, one may take

$$
c_i=-(2h+1-i)b_i,\qquad d_i=2(h-i)b_i.
$$

The Pfaffian of (5) is a fixed nonzero sign times $\det T$, since every index in the second half must be paired across the split. Hence the corresponding signed Pfaffian coordinate is

$$
P_0=\kappa_h z^h,\qquad\kappa_h\ne0.
\tag{7}
$$

The cross-block components of its full ambient gradient include all cofactors of $T$, including derivatives with respect to entries that vanish after the net restriction. In particular they include, up to fixed nonzero signs,

$$
G_j=(\det T)(T^{-1})_{1,j+1},
\qquad0\le j\le h-1.
$$

After setting $x=0$, the matrix $T$ is upper bidiagonal, and therefore

$$
\boxed{
G_j\big|_{x=0}
=(-1)^j
\frac{\left(\prod_{i=1}^{h}c_i\right)\left(\prod_{i=1}^{j}d_i\right)}
{\prod_{i=1}^{j+1}c_i}
\,y^jz^{h-1-j}\ne0.}
\tag{8}
$$

The empty product is one. These $h$ restrictions are linearly independent monomials. Thus the polynomial coefficient space of $\alpha_0$ has dimension at least $h$.

For the coherent parameter $F=z^{h+1}$, only its $z$ derivative is nonzero, and (7) makes (4) a nonzero scalar multiple of $\alpha_0\xi_z$. Multiplication by the fixed free generator $\xi_z$ does not change coefficient rank. Equation (8) therefore proves rank at least $h$ for the coherent parameter and completes the Borel argument.

Finally, for a nonzero tensor involving arbitrary symplectic multiplicities, apply a functional to that multiplicity factor that leaves a nonzero parameter $F$. This cannot increase coefficient rank, and the resulting source has rank at least $h$. The same lower bound therefore holds before projection. $\square$

## Consequence and limit

For $h\ge4$, the entire known persistent relative-harmonic subspace has coefficient rank at least four. Its unavoidable existence under anisotropic or full relative $\operatorname{GL}_3$ changes therefore does **not** preclude a rank-three exclusion for the actual relative-spin family. This conclusion includes mixtures of all four relative harmonic modes and every symplectic multiplicity; it is not merely a rank bound on each coherent generator separately.

The result does not classify every source in the same body channel or allow an arbitrary decomposition of an unknown source into a persistent part plus another part with controlled rank. Such terms could cancel within one body component. It also does not exclude rank-three sources in other positive labels or prove anisotropic rank-three injection. The new [normal-space theorem](spin-net-normal-space.md) identifies actual directions outside relative coefficient recombination for testing those remaining sources.

No finite $(q,N)$ instance, numerical rank certificate, or independent proof review was used.
