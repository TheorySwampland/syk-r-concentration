# Exact literature interface for the rectangle map

Date: 2026-10-28. Status: the fixed-row Dunkl identity, its differential defect, and the projective base-locus calculation below are proved. No external theorem currently supplies full rectangle injectivity. The unit entry was reread in full; no finite parameter enumeration or numerical rank calculation was used.

The [binary-form companion note](binary-form-theorem-bridge.md) gives two further exact interfaces: a doubled-alphabet lift with a uniform width obstruction, and a normalization lift of every complete descended row equation to the first determinantal equation space of the binary-square locus. Those statements retain the actual coefficient source. The power-map theorem was already cited in the pinned cache; its discovery is not counted as new progress here.

## Fixed row as a continued Dunkl average

Let $n\ge2$, let $Y=(Y_1,\ldots,Y_n)$, and put

$$
\mu_r(Y)=\frac{e_r[Y\sqcup Y]}{\binom{2n}{r}},\qquad 0\le r\le2n.
$$

The full source is the actual symmetric rectangle

$$
V_n=\mathbb C[X_1,\ldots,X_{n+1}]^{S_{n+1}}_{\deg_{X_i}\le n}.
$$

For $P\in V_n$, write $P(Y,x)=\sum_{r=0}^{n}c_r(Y)x^r$. Thus

$$
\Psi P=\sum_{r=0}^{n}c_r(Y)\mu_r(Y).
\tag{1}
$$

Use the type-$A_{n-1}$ Dunkl convention

$$
T_i^{(\kappa)}=\partial_{Y_i}+\kappa\sum_{j\ne i}\frac{1-s_{ij}}{Y_i-Y_j},
\qquad T_i^{(\kappa)}V_\kappa=V_\kappa\partial_{Y_i}.
$$

[Xu, Theorem 2.1](https://arxiv.org/abs/2004.08727), in the published [Journal of Approximation Theory version](https://doi.org/10.1016/j.jat.2021.105649), gives the simplex formula for $V_\kappa f(Y_i)$ when $\kappa>0$. Summing that formula over $i$ cancels its distinguished simplex coordinate. With $p_0=n$ and $p_r(Y)=\sum_iY_i^r$ for $r\ge1$, it gives

$$
\frac1nV_\kappa p_r
=\frac{r!}{(n\kappa)_r}[t^r]\prod_{i=1}^{n}(1-tY_i)^{-\kappa}.
\tag{2}
$$

Here $(a)_r=a(a+1)\cdots(a+r-1)$ is the rising factorial. To check the normalization, the averaged simplex density is the probability Dirichlet density with all parameters $\kappa$. Expanding $(\sum_i t_iY_i)^r$ and using its monomial moment gives

$$
\frac{r!}{(n\kappa)_r}\sum_{a_1+\cdots+a_n=r}
\prod_i\frac{(\kappa)_{a_i}}{a_i!}Y_i^{a_i},
$$

which is exactly the right side of (2).

For $r\le2n$, this rational expression has no pole at $\kappa=-2$: none of the factors of $(-2n)_r$ is zero. At that parameter the generating product is $\prod_i(1-tY_i)^2$, whose degree-$r$ coefficient is $(-1)^re_r[Y\sqcup Y]$. Since $(-2n)_r=(-1)^r(2n)!/(2n-r)!$, equation (2) proves

$$
\boxed{
\left.\frac1nV_\kappa p_r\right|_{\kappa=-2}=\mu_r,
\qquad
\Psi P=\frac1n\sum_{r=0}^{n}c_r(Y)
\left.V_\kappa p_r\right|_{\kappa=-2}.}
\tag{3}
$$

The notation at $\kappa=-2$ means the pole-free continuation of these specified vectors. The proof neither needs nor asserts regularity of the complete intertwiner at that parameter. All coefficient functions $c_r(Y)$ remain outside the intertwiner in (3). Moving them inside would change the operator and would discard their dependence on the retained roots.

## Exact second-order defect

On symmetric polynomials, the Dunkl Laplacian is

$$
\Delta_\kappa^{(n)}
=\sum_i\partial_{Y_i}^2
+2\kappa\sum_{i<j}\frac{\partial_{Y_i}-\partial_{Y_j}}{Y_i-Y_j}.
\tag{4}
$$

The quotients in (4) are polynomial on this domain. The intertwining relation applied to $p_r$ for positive $\kappa$, followed by rational continuation in (2), gives the actual moment identity

$$
\boxed{\Delta_{-2}^{(n)}\mu_r=r(r-1)\mu_{r-2}}
\qquad(0\le r\le2n),
\tag{5}
$$

where the right side is zero for $r=0,1$.

Because the interaction term of (4) is first order on symmetric products, its product rule has the same mixed term as the ordinary Laplacian. Applying it to every term of (1) yields

$$
\boxed{
\begin{aligned}
\Delta_{-2}^{(n)}\Psi P
={}&\Psi\bigl((\Delta_{-2,Y}^{(n)}+\partial_x^2)P\bigr)\\
&+2\sum_{i=1}^{n}\sum_{r=0}^{n}
(\partial_{Y_i}c_r)(\partial_{Y_i}\mu_r).
\end{aligned}}
\tag{6}
$$

Equation (6) holds for every $P$ in the complete source, and indeed for every polynomial symmetric in $Y$ with the required distinguished-variable degree bound. It retains all mixed derivatives of the coefficient functions.

In particular the fixed map does not intertwine the same-parameter Dunkl Laplacians in successive particle numbers. This is visible uniformly on the actual source $P(X)=p_2(X)$. One has

$$
\Psi p_2(X)=p_2(Y)+\mu_2(Y),
\qquad
\Delta_\kappa^{(m)}p_2=2m\bigl(1+\kappa(m-1)\bigr).
$$

Using (5), direct substitution gives

$$
\boxed{
\bigl(\Delta_{-2}^{(n)}\Psi-\Psi\Delta_{-2}^{(n+1)}\bigr)p_2
=8n\ne0.}
\tag{7}
$$

This excludes that specific Laplacian-intertwining identification for every $n\ge2$. It does not exclude a different operator with additional coefficient or boundary corrections. In particular (3) is an exact ordered moment identity, not a conjugacy to an invertible operator on the whole source.

## Projective boundary of the truncated square row

Write

$$
A(z)=\sum_{i=0}^{n}a_i z^i,\qquad A(z)^2=\sum_{r=0}^{2n}b_r z^r.
$$

The complete square system $b_0,\ldots,b_{2n}$ has no common projective zero. In contrast, the actual fixed row uses only $b_0,\ldots,b_n$. Its reduced projective base locus is exactly

$$
\boxed{
V(b_0,\ldots,b_n)_{\mathrm{red}}
=V(a_0,\ldots,a_{\lfloor n/2\rfloor})
\cong\mathbb P^{\lceil n/2\rceil-1}.}
\tag{8}
$$

Indeed, if $a_j$ is the first nonzero coefficient, the first nonzero coefficient of $A^2$ is $b_{2j}=a_j^2$. Thus $b_0=\cdots=b_n=0$ if and only if $2j>n$, proving (8). No assertion that the defining scheme is reduced is made.

Consequently the truncated coefficient system does not globally generate $\mathcal O_{\mathbb P^n}(2)$. The complete square-system presentation used in [Raicu–Sam–Weyman–Yang, Section 3.2](https://arxiv.org/html/2602.15175v2#S3.SS2) cannot be changed to this truncated row while retaining its line-bundle cokernel and constant-rank hypotheses. On the monic chart $a_0=1$, the row has $b_0=1$ and is surjective; the obstruction is a genuine projective boundary that a global cohomology argument would have to control.

## Remaining bridge

The precise usable statements are (3), (6), and the [normalization/minimal-equation equivalence](binary-form-theorem-bridge.md). The complete descended source remains imposed throughout. No Jack eigenbasis, same-parameter Dunkl restriction, positive Dirichlet measure at $-2$, or abstract Hermite isomorphism has been substituted for the actual map.

Full rectangle injectivity still requires showing that the complete source cannot satisfy the coupled fixed-row equation. The new identities supply exact correction terms and exact external-theorem boundaries; they do not prove that equation has zero kernel, the projected-power determinant is nonzero, or RC holds.
