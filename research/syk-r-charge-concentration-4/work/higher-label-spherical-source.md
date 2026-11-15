# A spherical raising recurrence for the complete higher-label source

Date: 2026-11-15. Status: the exact Fischer conjugation, all-label source recurrence, and resulting contraction formulas below have uniform derivations, pending independent review. Together with the constrained spherical inverse, they remove the remaining finite quotient solve from the one-site calculation. They do not assign a sign to the higher-label contraction scalars.

The [entry](../ENTRY.md) was reread in full. The complete actual inclusion is [the higher-label next kernel](higher-label-next-embedding.md); the full constrained inverse is [the spherical inverse theorem](body-spherical-inverse.md). The companion [source-spectrum calculation](higher-label-source-spectrum.md) evaluates the same source in its complete $c+1$ orbital components. No finite physical-parameter enumeration or numerical rank certificate is used.

## Componentwise Fischer conversion

Let $\omega\in\mathbb S^2$, let $\nabla_{\!S}$ be the tangential gradient, and let $\Delta_S$ be the spherical Laplacian, with eigenvalue $-\ell(\ell+1)$ on a scalar harmonic of degree $\ell$.

For homogeneous polynomials of degree $n$, retain the exact Fischer-to-sphere operator

$$
\mathcal J_n(Q^aH_\ell)
=2^na!\left(\frac32\right)_{n-a}H_\ell(\omega),
\qquad n=\ell+2a.
\tag{1}
$$

The same operator acts componentwise on Cartesian tensor-valued polynomials. All factors in (1) are nonzero. The tensor trace-free projector has constant coefficients in the tensor indices, so it commutes with $\mathcal J_n$.

There are two useful exact conjugation identities:

$$
\boxed{
\mathcal J_{n+1}\,x_i\,\mathcal J_n^{-1}
=(n+3)\omega_i-(\nabla_{\!S})_i,
}
\tag{2}
$$

$$
\boxed{
\mathcal J_{n+1}\,Q\partial_i\,\mathcal J_n^{-1}
=2(\nabla_{\!S})_i
+\omega_i\bigl[n(n+3)+\Delta_S\bigr].
}
\tag{3}
$$

Both sides act on the restrictions of degree-$n$ polynomials. The derivatives and Laplacian on the right are componentwise when a tensor is present; they are not the Casimir of the tensor's total body spin.

To prove them, take $Q^aH_\ell$ and use

$$
x_iH_\ell=H_{\ell+1,i}^{+}
+\frac{Q}{2\ell+1}\partial_iH_\ell,
\qquad
\Delta H_{\ell+1,i}^{+}=0.
$$

The two output conversion factors divided by the input factor in (1) are respectively

$$
n+\ell+3,
\qquad n-\ell+2.
$$

Substitution gives

$$
\mathcal J_{n+1}(x_iQ^aH_\ell)
=2^na!\left(\frac32\right)_{n-a}
\left[(n+\ell+3)x_iH_\ell-\partial_iH_\ell\right]
$$

on the unit sphere. Using $\partial_iH_\ell=(\nabla_S)_iH_\ell+\ell\omega_iH_\ell$ yields (2). Next use

$$
Q\partial_i(Q^aH_\ell)
=2a\,x_iQ^aH_\ell+Q^{a+1}\partial_iH_\ell.
$$

The same two factor ratios give (3). At $\ell=0$, the gradient term is zero and the formulas retain that endpoint directly.

Subtracting $2k$ times (2) from (3) gives the full raising-operator identity

$$
\boxed{
\mathcal J_{n+1}(Q\nabla-2k x)\mathcal J_n^{-1}
=2(k+1)\nabla_S
+\omega\bigl[(n-2k)(n+3)+\Delta_S\bigr].
}
\tag{4}
$$

## The full tensor source recurrence

Fix $s\ge0$, $c\ge1$, $h\ge\max\{2,s+2c-1\}$, and put

$$
m=s+c,\qquad H=h(h+1),\qquad
R=Q^af_j,\quad j=h+s-2a,\quad0\le a\le s.
$$

For rank $r=0,\ldots,c$, define the actual polynomial intermediate source

$$
F^{(r)}_R
=Q^{s+r+1}\operatorname{STF}_r
\left[\partial^{\otimes r}(Q^{-s-1}R)\right].
$$

Then $F^{(0)}_R=R$, and Leibniz differentiation gives

$$
\boxed{
F^{(r+1)}_R
=\operatorname{STF}_{r+1}
\left[Q\nabla F^{(r)}_R-2(s+r+1)x\otimes F^{(r)}_R\right].
}
\tag{5}
$$

The full trace-free projection kills the traces already removed at the preceding rank, so (5) is exact with every tensor component retained.

The input degree at this step is $n=h+s+r$. Put $t=s+r+1$ and define an operator from rank $r$ to rank $r+1$ by

$$
\boxed{
\mathscr D_t T
=\operatorname{STF}_{r+1}\left[
2(t+1)\nabla_ST
+\omega\otimes
\bigl(H-(t+1)(t+2)+\Delta_S\bigr)T
\right].
}
\tag{6}
$$

Indeed $(n-2t)(n+3)=H-(t+1)(t+2)$, so (4) applied to (5) proves

$$
\mathcal J_{h+s+r+1}F_R^{(r+1)}
=\mathscr D_{s+r+1}\mathcal J_{h+s+r}F_R^{(r)}.
$$

The initial conversion scalar is

$$
C_{h,s,a}=2^{h+s}a!\left(\frac32\right)_{h+s-a}.
$$

Consequently the entire actual rank-$c$ source has the exact spherical formula

$$
\boxed{
\mathcal J_{h+m}F_R
=C_{h,s,a}\,
\mathscr D_m\mathscr D_{m-1}\cdots\mathscr D_{s+1}f_j.
}
\tag{7}
$$

The scalar is independent of $c$. Every tensor rank in the ordered product is specified by (6), and the Laplacian acts before multiplication by the displayed $\omega$. Equation (7) is an equality of full tensor fields, not just a highest-weight coefficient. The closed $c+1$-mode formula in the companion source-spectrum note supplies another finite evaluation of its right side.

## Actual low-degree projection and inverse

Let $P_b$ be sphere-orthonormal harmonic coordinates of the same matched Pfaffian vector. Let $\Pi_m$ be componentwise spherical projection onto harmonic degrees $m,m-2,\ldots$, retaining the generator tensor indices. The dual inclusion $G_R=P_h(\partial)F_R$ satisfies the exact identity

$$
\boxed{
(u_R)^b:=\mathcal J_m(G_R^b)
=\Pi_m\left[P_b\,\mathcal J_{h+m}F_R\right].
}
\tag{8}
$$

For any degree-$m$ polynomial tensor $Z$, Fischer adjointness gives
$\langle P_b(\partial)F_R,Z\rangle_F=\langle F_R,P_bZ\rangle_F$.
The exact conversion in the two degrees is precisely (8). The cutoff is part of the actual differential inclusion and is not dropped from the formulas below.

The full relation-annihilator theorem for that inclusion puts $u_R$ in the spherical annihilator of every middle Cartan relation. The [constrained inverse theorem](body-spherical-inverse.md) therefore applies: $W_{s,c}^{-1}u_R$ is again the restriction of a degree-$m$ polynomial tensor, and its class is the actual $Y_R=\Phi_{s,c}^{-1}G_R$. This statement uses the proved equality of relation and omitted-orbital multiplicities; it does not hold merely because $W_{s,c}$ is pointwise invertible.

The reciprocal weights are explicit:

$$
\boxed{
W_{s,c}(\omega)^{-1}
=\sum_{\mu=-c}^{c}\lambda_\mu^{-1}\Pi_\mu(\omega),
\qquad
\lambda_\mu^{-1}
=(-1)^\mu
\frac{2(m+1-\mu)!(m+1+\mu)!}
{(2m+2)!\,s!\,(m+c+1)!}.
}
\tag{9}
$$

Here $\Pi_\mu(\omega)$ is the generator-spin-$c$ magnetic projector along $\omega$. It acts on generator indices, not on auxiliary indices or the parameter harmonic.

## Exact contractions with no quotient solve

Use a sphere-unit parameter harmonic $f_j$, the same real invariant parameter form, and the actual inclusion fixed above. Equations (7)–(9) give the complete one-site Gram directly:

$$
\boxed{
\Gamma_a
=\sum_b\int_{\mathbb S^2}
(u_R^b)^{\mathsf T}W_{s,c}^{-1}u_R^b\,d\sigma.
}
\tag{10}
$$

For the vector scalar, let $\pi_L$ denote projection to total body spin $L$, including both the orbital and generator angular momenta. Define the full signed body weight

$$
w_{a,L}
=\sum_b\int_{\mathbb S^2}
(\pi_Lu_R^b)^{\mathsf T}W_{s,c}^{-1}
(\pi_Lu_R^b)\,d\sigma.
\tag{11}
$$

Only $0\le L\le m$ occur, because the actual middle quotient has no higher body spin. Total-spin covariance makes $W^{-1}$ commute with $\pi_L$. The Landé identity on auxiliary spin $h$, parameter spin $j$, and body spin $L$ then gives

$$
\boxed{
\Gamma_a=\sum_{L=0}^{m}w_{a,L},\qquad
\gamma_a=\frac1{2j(j+1)}
\sum_{L=0}^{m}
[H+j(j+1)-L(L+1)]w_{a,L}.
}
\tag{12}
$$

For a real normalized parameter, a body-spin spherical basis with generator helicity $\mu$ evaluates (11) by squared compact coefficient norms weighted by the explicit signed numbers (9). The equal weights at $\mu$ and $-\mu$ retain the real bilinear contraction. All coefficients are determined by the finite operators (6)–(8), or the companion closed source coefficients, and the standard finite harmonic projections. No unknown embedding, catalecticant inverse, or body relation solve remains in (10)–(12).

The magnetic signs in (9) alternate. The nonzero alternating source coefficients do not by themselves determine the signs of the sums (12), since different orbital components can contribute to the same helicity. The completed scalar and label-two results do not justify omitting that interference at larger $c$.

The remaining higher-label scalar target is now an explicit harmonic-contraction problem. A uniform signed-sum evaluation or raising-adjoint telescope would strengthen (12) to a sign/nonvanishing theorem; that further statement is not proved here. The actual crossed source restriction and inter-spin normal blocks would still remain before any complete compound conclusion.
