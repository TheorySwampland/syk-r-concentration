# Scalar Lefschetz does not control the ordinary compound

Date: 2026-11-01. Status: the scalar positivity argument below is complete; its compound obstruction is an accepted predecessor result. The comparison identifies the precise limit of importing scalar Lefschetz results into the matrix problem. It is not a generic RC counterexample and does not rule out using additional generic inverse-form data.

The [entry](../ENTRY.md) was reread in full. The general compressed inverse-system dictionary was already proved in [pfaffian-net-inverse-system.md](../../syk-r-charge-concentration-3/work/pfaffian-net-inverse-system.md), and is used as an input. No finite physical-parameter enumeration or numerical rank computation is performed.

## A positive scalar algebra in every size

Let $d\ge1$, choose a real positive quadratic form $Q(y)=y_1^2+y_2^2+y_3^2$, and form the complex apolar algebra

$$
A_d=\mathbb C[x_1,x_2,x_3]/\operatorname{Ann}(Q^d),
\qquad x_i=\partial_{y_i}.
$$

**Lemma.** Every nonzero real linear form $\ell$ is a strong Lefschetz element of $A_d$.

Here is a direct proof retaining every graded level. Let $\xi$ be a standard real Gaussian vector. Its moment identity is

$$
\mathbb E[(\xi\cdot y)^{2d}]=(2d-1)!!\,Q(y)^d.
$$

For real homogeneous polynomials $f,g$ of degree $k\le d$, differentiating this identity gives

$$
\begin{aligned}
B_{\ell,k}(f,g)
&=(fg\ell^{2d-2k})(\partial_y)Q(y)^d\big|_{y=0}\\
&=2^d d!\,\mathbb E\!\left[f(\xi)g(\xi)\ell(\xi)^{2d-2k}\right].
\end{aligned}
\tag{1}
$$

The form is positive definite: for $f\ne0$, its squared polynomial is nonzero on a nonempty open set, and the nonzero linear form vanishes on a set of Gaussian measure zero. The even weight in (1) is positive elsewhere. Thus $B_{\ell,k}(f,f)>0$.

In particular there is no annihilator in degrees $k\le d$, since an annihilating $f$ would make (1) zero. The scalar algebra is compressed, and its apolar Frobenius pairing pairs degrees $k$ and $2d-k$ perfectly. Equation (1) is exactly the matrix of

$$
\ell^{2d-2k}:(A_d)_k\longrightarrow(A_d)_{2d-k}
$$

against that pairing. Positive definiteness over the real form makes its complex determinant nonzero. The map is therefore an isomorphism for every $k\le d$, proving strong Lefschetz. This proves an entire family symbolically; the Gaussian identity is not a sampling argument.

## The same scalar data permit a genuine compound kernel

For the irreducible spin-$h$ alternating net, the accepted [factor inverse-system theorem](../../syk-r-charge-concentration-3/work/spin-compound-factor-inverse.md) identifies its scalar Pfaffian algebra with $A_{h-1}$, after a complex change of the nondegenerate quadratic coordinates.

Nevertheless the ordinary second compound on the scalar primitive body channel has an exact spin-$J$ eigenvalue proportional to

$$
J(J+1)-2h(h+1),\qquad J\text{ odd}.
$$

The predecessor [matched-spin resonance theorem](../../syk-r-charge-concentration-3/work/pfaffian-spin-resonance.md) exhibits an infinite admissible family

$$
(2J_m+1)+(2h_m+1)\sqrt2=(1+\sqrt2)^{4m+3},
\qquad m\ge1,
$$

for which that eigenvalue is zero. It retains the complete symplectic multiplicity, the actual body multiplication, and the ordinary compound. Its stronger first-wall family obstruction is not needed for the present comparison.

Thus every scalar algebra in this resonant family has the strong Lefschetz property, with the positive scalar multiplication matrices (1), while its specified actual ordinary compound has a nonzero kernel. Scalar Hilbert function, scalar Frobenius nondegeneracy, and scalar strong Lefschetz therefore do not imply ordinary compound injection for an arbitrary actual height-three net.

This is a restricted-family statement. The matched spin net is special in the full net parameter space, and its failure does not preclude generic injection. In particular this argument does not contradict the newer generic coefficient-rank-four theorem: the resonant fixed witness is not required to lie in that generic open.

## The data that a general inverse-form argument must retain

For a height-three net with scalar inverse form $\Phi$, the predecessor gives actual matrix potentials

$$
\mathscr R_i(\Omega(\partial))\Phi
$$

and actual image modules over $A_\Phi$. The cofactor matrix and $\Phi$ are correlated. The ordinary second-compound cokernel is not the scalar algebra; its extension by the higher image factor and the derived body tensor remain present.

Consequently a useful new scalar-to-matrix theorem would have to control those cofactor image modules or their actual connecting maps. An ordinary Lefschetz theorem for $A_\Phi$ alone does not provide that input, as the preceding family proves. Degenerating $\Phi$ to a convenient form while choosing $\Omega$ independently would change the matrix problem.

The [weighted-nullity formulation](compound-dimension.md) and [full primitive-next graph](compound-resolution.md) retain the needed matrix data. The present note supplies no additional upper bound on their actual nullities.
