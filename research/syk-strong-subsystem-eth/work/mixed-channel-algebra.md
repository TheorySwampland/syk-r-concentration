# Cubic-channel variance of the mixed cavity bath

Status: exact decomposition and high-probability bounds for the mixed quadratic-quartic terms. These statements supply algebraic input for extending the pure-bath channel argument. They do not themselves prove a singular-value estimate for the realized cubic coupling. The derivations have not received independent review.

## Setup

Let $L=N-2$, $M=\binom{L+2}{4}$, and write

$$
H_0=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad
K=M^{-1/2}\sum_{|J|=2}h_J\Gamma_J,
\qquad
A_\sigma=H_0+\sigma K,\quad \sigma\in\{-1,1\}.
$$

The two real standard Gaussian coefficient families are independent. All Clifford monomials are Hermitian involutions. Let $\tau$ be the full normalized bath trace; for sufficiently large $L$, all low-degree squared-norm identities below also hold within either parity sector.

The cubic conjugation channel acts on even Clifford degree $s$ by

$$
\Sigma_3(B_s)=\lambda_sB_s,
\qquad
\lambda_s=1-\frac{6s}{L}
+\frac{12s(s-1)}{L(L-1)}
-\frac{8s(s-1)(s-2)}{L(L-1)(L-2)}.
$$

Define

$$
q_H=\tau H_0^2,\qquad R_H=P_4(H_0^2),\qquad
q_K=\tau K^2,
$$

$$
T_2=P_2\{H_0,K\},\qquad T_6=P_6\{H_0,K\}.
$$

Clifford multiplication and symmetrization give the exact degree decompositions

$$
H_0^2=q_HI+R_H+P_8(H_0^2),\qquad
K^2=q_KI+P_4(K^2),\qquad
\{H_0,K\}=T_2+T_6.
$$

For the last identity, intersection sizes zero and two commute and give degrees six and two; intersection size one anticommutes and cancels.

## Exact orthogonal variance

Put $\mathcal V_\sigma=\Sigma_3(A_\sigma^2)-\Sigma_3(A_\sigma)^2$. Since $\Sigma_3(A_\sigma)=\lambda_4H_0+\sigma\lambda_2K$,

$$
\boxed{\begin{aligned}
\mathcal V_\sigma={}&
(\lambda_8-\lambda_4^2)H_0^2
+(1-\lambda_8)q_HI+(\lambda_4-\lambda_8)R_H\\
&+(\lambda_4-\lambda_2^2)K^2
+(1-\lambda_4)q_KI\\
&+\sigma\left[
(\lambda_6-\lambda_4\lambda_2)\{H_0,K\}
+(\lambda_2-\lambda_6)T_2
\right].
\end{aligned}}
$$

In particular, the apparently order-$L^{-1}$ mixed term multiplies only the small degree-two contraction $T_2$. The coefficient of the full anticommutator has an additional cancellation:

$$
\lambda_6-\lambda_4\lambda_2
=-\frac{96(L^3-22L^2+135L-198)}
{L^2(L-2)(L-1)^2}
=-\frac{96}{L^2}+O(L^{-3}),
$$

$$
\lambda_2-\lambda_6
=\frac{24(L-10)(L-7)}{L(L-1)(L-2)}
=\frac{24}{L}+O(L^{-2}).
$$

The pure quadratic coefficient is

$$
\lambda_4-\lambda_2^2
=-\frac{48(L^3-14L^2+55L-54)}
{L^2(L-2)(L-1)^2}
=-\frac{48}{L^2}+O(L^{-3}).
$$

Also $1-\lambda_4=24/L+O(L^{-2})$. The first line of the boxed formula is exactly the pure-quartic orthogonal variance of $H_0$.

## Size of the quadratic contraction

The contraction has the explicit coefficient expansion

$$
T_2=\frac2M
\sum_{\substack{|I|=4,\ |J|=2\\J\subset I}}
g_Ih_J\,\Gamma_I\Gamma_J.
$$

Distinct pairs $(I,J)$ give orthogonal products of the two independent Gaussian families. There are $6\binom L4$ such pairs, so

$$
\boxed{\quad
\mathbb E\|T_2\|_{2,\tau}^2
=\frac{24\binom L4}{M^2}.
\quad}
$$

For a Hermitian quadratic operator, canonical antisymmetric-matrix diagonalization gives

$$
\|T_2\|_{\mathrm{op}}^2\le\frac L2\|T_2\|_{2,\tau}^2.
$$

Consequently,

$$
\mathbb E\|T_2\|_{\mathrm{op}}^2
\le\frac{12L\binom L4}{M^2}
=\frac{288+o(1)}{L^3}.
$$

A stronger fixed-constant bound holds with failure exponential in $L^2$. To see this, condition on the physical quadratic coefficients $k_J=h_J/\sqrt M$, so $q_K=\sum_Jk_J^2$. For a fixed output pair $S$, the coefficient of $\Gamma_S$ in $T_2$ is

$$
t_S=\frac2{\sqrt M}
\sum_{\substack{|J|=2\\J\cap S=\varnothing}}
\epsilon_{S,J}\,k_Jg_{S\cup J},
\qquad \epsilon_{S,J}\in\{-1,1\}.
$$

Thus $t=(t_S)$ is a conditional real Gaussian vector. Its covariance $\mathcal C_K$ satisfies

$$
\operatorname{Tr}\mathcal C_K
=\frac{4\binom{L-2}{2}}{M}\,q_K,
\qquad
\|\mathcal C_K\|_{\mathrm{op}}\le\frac{24}{M}\,q_K.
$$

For the second bound, test the adjoint coefficient map on a vector $(a_S)$. For each quartic support $I$, its sum has six terms. Cauchy–Schwarz gives

$$
\sum_{|I|=4}\left|
\sum_{\substack{S\subset I\\|S|=2}}
\epsilon_{S,I\setminus S}a_Sk_{I\setminus S}
\right|^2
\le6\sum_{S,J:\,S\cap J=\varnothing}|a_S|^2|k_J|^2
\le6q_K\|a\|_2^2.
$$

The conditional Gaussian Euclidean-norm bound and the coefficient chi-square bound therefore imply, for $x,y>0$,

$$
\begin{aligned}
\Pr\Bigg[
\|T_2\|_{\mathrm{op}}>&
\frac{2\sqrt{L/2}}M
\left(\sqrt{\binom L2}+\sqrt{2y}\right)
\left(\sqrt{\binom{L-2}{2}}+\sqrt{12x}\right)
\Bigg]\\
&\le e^{-x}+e^{-y}.
\end{aligned}
$$

Taking $x,y$ proportional to $L^2$ proves, for fixed absolute constants $C,c>0$,

$$
\boxed{\quad
\Pr\bigl[\|T_2\|_{\mathrm{op}}>CL^{-3/2}\bigr]
\le2e^{-cL^2}.
\quad}
$$

The same conditional estimate also gives the moment bound

$$
\bigl(\mathbb E\|T_2\|_{\mathrm{op}}^{2p}\bigr)^{1/(2p)}
\le\frac{C\sqrt L}{M}(L+\sqrt p)^2,
\qquad p\ge1.
$$

In particular, the right side is $CL^{-3/2}$ for all $p\le cL^2$, including the range $p\le L$.

## Size of the remaining mixed terms

The scalar quadratic square is a coefficient chi-square:

$$
q_K=\frac{\chi^2_{\binom L2}}M,
\qquad
\mathbb E q_K=\frac{\binom L2}{M}
=\frac{12}{(L+1)(L+2)}.
$$

With failure at most $e^{-cL^2}$, $q_K\le C/L^2$. The deterministic canonical-form inequality then gives

$$
\|K\|_{\mathrm{op}}^2\le\frac L2q_K\le\frac CL,
\qquad
\|P_4(K^2)\|_{\mathrm{op}}\le\|K\|_{\mathrm{op}}^2+q_K\le\frac CL.
$$

It follows that the pure quadratic part of the channel variance has norm at most $C/L^3$ on this event.

The ordinary Gaussian matrix-series tail for $H_0$ gives $\|H_0\|_{\mathrm{op}}\le C\sqrt L$ with failure at most $e^{-cL}$, since its matrix variance is $\binom L4/M$ times the identity and the bath dimension is exponential in $L$. Hence

$$
\|(\lambda_6-\lambda_4\lambda_2)\{H_0,K\}\|_{\mathrm{op}}
\le CL^{-2},
$$

whereas

$$
\|(\lambda_2-\lambda_6)T_2\|_{\mathrm{op}}
\le CL^{-5/2}.
$$

Combining the events yields the global operator estimate

$$
\boxed{\quad
\max_{\sigma=\pm1}
\left\|\mathcal V_\sigma-
\bigl[\Sigma_3(H_0^2)-\Sigma_3(H_0)^2\bigr]\right\|_{\mathrm{op}}
\le CL^{-2}
\quad}
$$

with failure at most $Ce^{-cL}$. This bound holds before choosing a state or a spectral window. It isolates the quadratic perturbation at a smaller order than the leading $L^{-1}$ orthogonal variance used in the channel argument.
