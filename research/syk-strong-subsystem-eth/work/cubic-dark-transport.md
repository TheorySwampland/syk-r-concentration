# Transport between cubic dark and bright subspaces

Status: this note supplies positive transport estimates for an independent quartic bath. It proves transport through a fixed positive fraction of singular directions, without an energy restriction. It does not prove uniform transport through every direction or the strong ETH proposition. Independent review has not been performed.

## Setup

Use the cubic normalization of [cubic-coupling.md](cubic-coupling.md). Let $X,Y$ be independent normalized Hermitian cubic Gaussian operators on $L$ bath Majoranas, and let

$$
W=\frac i2[X,Y].
$$

Let $H_0$ be an independent variance-one quartic Gaussian Hamiltonian,

$$
H_0=\frac1{\sqrt{M_4}}\sum_{|I|=4}h_I\Gamma_I,
\qquad M_4=\binom L4,
$$

with Hermitian quartic involutions $\Gamma_I$. Overall signs do not affect the calculations. If the actual cavity bath carries a deterministic prefactor $\sqrt{a_0}$, all squared transport quantities below acquire the factor $a_0$.

Work in either bath parity sector and normalize its trace to one. The notation $\tau$ below refers to this sector trace unless otherwise stated. The estimates inherited from the full space change by at most a factor two. Define spectral projections

$$
P_-=1_{(-\infty,-1/2]}(W),
\qquad
P_+=1_{[1/2,\infty)}(W),
\qquad
P_0=I-P_--P_+.
$$

They are independent of $H_0$. The transport operator is $T=P_+H_0P_-$.

## Small quadratic part

The commutator of two cubic monomials is nonzero exactly when their intersection has size zero or two. Therefore

$$
W=W_6+W_2,
$$

where the subscripts denote Clifford degree. Gaussian orthogonality gives the exact full-space identity

$$
\mathbb E\|W_2\|_{2,\tau}^2
=\frac{3(L-3)}{\binom L3}.
$$

Indeed, for each first triple there are $3(L-3)$ second triples sharing two indices. A Hermitian quadratic Majorana operator $A$ obeys

$$
\|A\|_{\mathrm{op}}^2\le\frac L2\|A\|_{2,\tau}^2,
$$

by diagonalizing its real antisymmetric coefficient matrix and applying Cauchy–Schwarz to its $L/2$ canonical coefficients. Consequently,

$$
\boxed{\quad
\mathbb E\|W_2\|_{\mathrm{op}}^2
\le\frac{9(L-3)}{(L-1)(L-2)}.
\quad}
$$

Let $\Sigma_4(A)=M_4^{-1}\sum_I\Gamma_IA\Gamma_I$, and let $\mu_s$ be its eigenvalue on degree $s$. Then

$$
\Sigma_4(W)=\mu_6W+(\mu_2-\mu_6)W_2,
\qquad
\mu_s=1-\frac{8s}L+O_s(L^{-2}).
$$

It follows that

$$
\|\Sigma_4(W)-\mu_6W\|_{\mathrm{op}}=O_p(L^{-3/2}).
$$

This is a uniform operator estimate, stronger than a normalized trace estimate. It does not by itself make the spectral projection $P_-$ an approximate channel eigenoperator.

## Stronger defect moment

For every fixed positive integer $p$, the cubic estimates strengthen to

$$
\mathbb E\tau|Q^2-I|^{2p}=O_p(L^{-p}),
\qquad
\mathbb E\tau|\{X,Y\}|^{2p}=O_p(L^{-p}).
$$

Here the subscript on $O_p$ denotes dependence of its deterministic constant on the integer moment order; it is not probability-order notation in these two displays.

To see this, use convex symmetrization and the Gaussian rotation from the cubic norm proof:

$$
\mathbb E\tau|Q^2-I|^{2p}
\le\mathbb E\tau|\{Q,Q'\}|^{2p}.
$$

Conditional on $Q$, this anticommutator is a Gaussian matrix series with variance

$$
V(Q)=\beta_LQ^2+\delta_LaI,
\qquad
0\le\beta_L\le12/L,
\qquad
0\le\delta_L\le24/L.
$$

The fixed-order Gaussian Schatten moment inequality bounds the conditional moment by $C_p\tau V(Q)^p$. One may take $C_p=(2p-1)^p$ by [Tropp, *Second-Order Matrix Concentration Inequalities*, Proposition 2.3](https://tropp.caltech.edu/papers/Tro16-Second-Order-Matrix-preprint.pdf). The bounded operator-norm moments established in the cubic note then give $C_p'L^{-p}$. The independent anticommutator has exactly the same conditional variance calculation.

Put $A=\{X,Y\}$ and $D_X=X^2-I$, $D_Y=Y^2-I$. Direct expansion gives

$$
W^2-I
=D_XY^2+D_Y-XAY
+\frac12(XYA+AXY)-\frac14A^2.
$$

Schatten Hölder, the preceding defect moments at twice the required order, and bounded operator-norm moments of $X,Y$ therefore imply

$$
\boxed{\quad
\mathbb E\tau|W^2-I|^{2p}\le C_pL^{-p}
\quad\text{for each fixed }p.
\quad}
$$

In particular, with $\delta=\tau P_0$,

$$
\mathbb E\delta
\le\left(\frac43\right)^{2p}\mathbb E\tau|W^2-I|^{2p}
\le C_p'L^{-p}.
$$

The middle subspace thus has a rank fraction smaller than any prescribed inverse power in expectation, by choosing a fixed sufficiently high moment. Also $\tau W=0$ for $L>6$, while

$$
\bigl|\tau\operatorname{sgn}(W)-\tau W\bigr|
\le\tau|W^2-I|.
$$

Hence $\tau P_\pm\to1/2$ in probability. These moment estimates do not establish $\|W^2-I\|_{\mathrm{op}}\to0$.

## Conditional mean transport

The quartic covariance eigenvalue is

$$
\mu_s=
\frac{x^4-(6L-8)x^2+3L(L-2)}{L(L-1)(L-2)(L-3)},
\qquad x=L-2s.
$$

On a fixed parity sector, its largest nonidentity eigenvalue for $L\ge12$ is $\mu_2=\mu_{L-2}$. Thus the Hilbert–Schmidt spectral gap is

$$
\gamma_L=1-\mu_2=\frac{16(L-4)}{L(L-1)}.
$$

For completeness, on nontrivial even degrees $|x|\le L-4$. The numerator is convex as a function of $x^2$, so its maximum occurs at an endpoint. The difference between its value at $(L-4)^2$ and at zero is $(L-4)^2(L-12)(L-2)\ge0$. Restricting to the allowed discrete values cannot increase this maximum. Degrees zero and $L$ represent the same scalar operator within a parity sector.

For any projection $P$ with $r=\tau P$, the channel gap gives

$$
\tau\bigl(P(I-\Sigma_4)P\bigr)\ge\gamma_Lr(1-r).
$$

Applying this with $P=P_-$ and subtracting the middle-subspace contribution gives

$$
\begin{aligned}
\mu_T
&:=\mathbb E_{H_0}\tau(T^\dagger T)
=\tau\bigl(P_-\Sigma_4(P_+)\bigr)\\
&\ge\gamma_Lr_-(1-r_-)-\delta,
\qquad r_-=\tau P_-.
\end{aligned}
$$

Since $r_-\to1/2$ and $\delta=o_p(L^{-1})$, there is an absolute $c>0$ such that $\mu_T\ge c/L$ with probability tending to one over the cubic coupling.

This conditional mean is achieved with strong concentration over the independent bath. As a function of its Gaussian coefficient vector,

$$
\tau(T^\dagger T)=M_4^{-1}h^{\mathsf T}Kh,
\qquad K\ge0,
\qquad\|K\|_{\mathrm{op}}\le1.
$$

The last bound follows from the normalized Hilbert–Schmidt orthogonality of the quartic monomials and contraction by the two projections. A Gaussian quadratic-form lower-tail bound therefore gives

$$
\Pr_{H_0}\left[
\tau(T^\dagger T)\le\frac12\mu_T\,\middle|\,X,Y
\right]
\le\exp\left(-\frac{M_4\mu_T}{16}\right).
$$

On the coupling event just described, this is $\exp(-c'L^3)$. Thus the positive trace transport is a statement about the actual independent bath, rather than only its disorder average.

## Conditional covariance of the transport operator

There is also an operator bound on the Gaussian row and column covariance of $T$. First let $R_Q=i[H_0,Q]$ for a fixed cubic $Q$. Its variance is exactly

$$
\mathbb E_{H_0}R_Q^2
=(1-2\mu_3+\mu_4)Q^2+(1-\mu_4)aI.
$$

Writing $D_4=L(L-1)(L-2)(L-3)$, the coefficients are

$$
\kappa_L=1-2\mu_3+\mu_4
=\frac{16(L^3-6L^2-13L+90)}{D_4},
$$

$$
\zeta_L=1-\mu_4
=\frac{32(L-4)(L^2-11L+36)}{D_4}.
$$

For $L\ge6$, they satisfy $0\le\kappa_L\le16/L$ and $0\le\zeta_L\le32/L$. Since $a\le\|Q\|_{\mathrm{op}}^2$,

$$
\left\|\mathbb E_{H_0}R_Q^2\right\|_{\mathrm{op}}
\le\frac{48}L\|Q\|_{\mathrm{op}}^2.
$$

Expand $i[H_0,W]$ into the four products of $X,Y$ and their commutators with $H_0$. The inequality $(\sum_{j=1}^4A_j)^\dagger(\sum_{j=1}^4A_j)\le4\sum_jA_j^\dagger A_j$ and the preceding variance bound yield

$$
\boxed{\quad
\mathbb E_{H_0}\bigl(i[H_0,W]\bigr)^2
\le v_LI,
\qquad
v_L=\frac{192}L\|X\|_{\mathrm{op}}^2\|Y\|_{\mathrm{op}}^2.
\quad}
$$

Let $K_0=P_+[W,H_0]P_-$. Both its Gaussian row and column covariance are at most $v_LI$. The two spectra of $W_+=P_+WP_+$ and $W_-=P_-WP_-$ lie above $1/2$ and below $-1/2$, respectively. The Sylvester formula gives

$$
T=\int_0^\infty e^{-tW_+}K_0e^{tW_-}\,dt.
$$

To transfer the covariance bound, write the Gaussian coefficient matrices of $K_0$ as $K_j$. For a source vector $u$, Minkowski in the direct sum of the target Hilbert spaces gives

$$
\begin{aligned}
\left(\sum_j\left\|
\int_0^\infty e^{-tW_+}K_je^{tW_-}u\,dt
\right\|^2\right)^{1/2}
&\le\int_0^\infty e^{-t/2}\sqrt{v_L}\,e^{-t/2}\|u\|\,dt\\
&=\sqrt{v_L}\|u\|.
\end{aligned}
$$

The adjoint argument controls the row covariance. Consequently,

$$
\mathbb E_{H_0}(T^\dagger T)\le v_LP_-
\quad\text{and}\quad
\mathbb E_{H_0}(TT^\dagger)\le v_LP_+,
$$

The projections only specify the source and target supports. In particular, on an event of probability $1-e^{-cL}$ where $\|X\|_{\mathrm{op}},\|Y\|_{\mathrm{op}}$ are bounded by a fixed constant, both covariance norms are $O(L^{-1})$ with fixed constants.

## Positive fraction of transported directions

The preceding covariance estimate implies conditional Gaussian Schatten bounds

$$
\mathbb E_{H_0}\tau|T|^{2p}\le C_pL^{-p}
$$

on the same fixed operator-norm event. These bounds can be upgraded from moment control to a high-probability fourth-moment bound. For $F(h)=\tau(T^\dagger T)^2$, Gaussian Poincaré and Bessel's inequality in the orthonormal quartic basis give

$$
\operatorname{Var}_{H_0}F
\le\frac{16}{M_4}\mathbb E_{H_0}\tau|T|^6
\le\frac{C}{M_4L^3}=O(L^{-7}).
$$

Indeed, differentiating $F$ produces $4M_4^{-1/2}$ times the real inner product of a quartic monomial with the off-diagonal matrix $T(T^\dagger T)$, whose squared Hilbert–Schmidt norm is $\tau|T|^6$.

Together with the conditional mean bound $\mathbb E_{H_0}F\le C_4/L^2$, Chebyshev shows $F\le C_4'/L^2$ with conditional failure probability $O(L^{-3})$. Combining this with the trace lower bound gives fixed constants $c_1,c_2>0$ such that, with probability tending to one,

$$
\tau(T^\dagger T)\ge\frac{c_1}L,
\qquad
\tau(T^\dagger T)^2\le\frac{c_2}{L^2}.
$$

If $\theta$ is the normalized number of squared singular values at least $c_1/(2L)$, then

$$
\frac{c_1}L
\le\frac{c_1}{2L}
+\sqrt{\theta\,\tau(T^\dagger T)^2},
$$

and therefore

$$
\boxed{\quad
\theta\ge\frac{c_1^2}{4c_2}.
\quad}
$$

A fixed positive fraction of the sector's singular directions thus pass from the cubic dark subspace to the bright subspace with amplitude at least $c/\sqrt L$. The constants are absolute but not optimized.

The remaining gap is precise: this does not exclude an exceptional collection of weakly transported directions, and it does not place the transported directions in a specified microscopic energy window. Those additional controls are needed before this mechanism can imply the supremum over central-band eigenvectors.
