# A gap free bound on quartic response chaos

Status: convex Ky Fan sums give an explicit upper bound on the weighted high-chaos tail in the exact quartic-source identity. The argument uses only globally Lipschitz eigenvalues and positive Hessians after Gaussian smoothing, so no microscopic inverse-gap integrability is assumed. The bound has an exponential central-rank cost and does not prove strong ETH. The derivation has not received independent review.

The subsequent [adjacent-cut cancellation](adjacent-cut-cancellation.md) removes the common positive Hessian measure before smoothing and replaces $B_j$ by a smaller row-susceptibility budget, retaining singular curvature. It also proves that $B_j$ is optimal within the convex spectral-function decomposition used here. The original formulas remain valid, but the reduced measure budget is the current target.

The [entry](../ENTRY.md) was reread in full. Notation follows [quartic-source-noise-identity.md](quartic-source-noise-identity.md): $M=\binom N4$, the selected sector has dimension $D$, $\lambda_1\le\cdots\le\lambda_D$, and

$$
a_{I,j}=\sqrt M\,\partial_I\lambda_j,
\qquad
v_{j,p}=\|\lambda_j^{[p]}\|_{L^2(\gamma_M)}^2.
$$

Here $j$ is deterministic and $I$ is one fixed quartic support. Almost-sure spectral simplicity identifies $a_{I,j}$ with the exact diagonal of $\Gamma_I$. Its absolute value is at most one.

## The positive cumulative budget

For $0\le r\le D$, put

$$
f_r(J)=-\sum_{i=1}^r\lambda_i(J),
\qquad f_0=f_D=0,
\qquad
B_j=\mathbb E f_j+\mathbb E f_{j-1}.
\tag{1}
$$

The identity $f_D=0$ follows from the tracelessness of every selected-sector quartic monomial for $N\ge10$. Each $f_r$ is convex, globally Lipschitz, positively homogeneous of degree one, and invariant under the signed coefficient permutations induced by special orthogonal Majorana transformations. Consequently $\mathbb E f_r\ge0$ and $B_j\ge0$.

Let $P_s$ be the Gaussian Ornstein–Uhlenbeck semigroup,

$$
P_sF(J)=\mathbb E_{J'}F(e^{-s}J+\sqrt{1-e^{-2s}}J').
$$

For every $s>0$, $F_{r,s}=P_sf_r$ is smooth and convex. Its Hessian $Q_{r,s}=\nabla^2F_{r,s}$ is positive semidefinite. The exact integrated trace identity is

$$
\boxed{\mathbb E\operatorname{Tr}Q_{r,s}=e^{-2s}\mathbb E f_r.}
\tag{2}
$$

Indeed, Gaussian integration by parts, gradient commutation, and the first-chaos action of $P_s$ give

$$
\begin{aligned}
\mathbb E\Delta P_sf_r
&=\mathbb E[J\cdot\nabla P_sf_r]
=e^{-s}\mathbb E[J\cdot P_s\nabla f_r]\\
&=e^{-2s}\mathbb E[J\cdot\nabla f_r]
=e^{-2s}\mathbb E f_r.
\end{aligned}
$$

The last equality is Euler homogeneity almost everywhere. The original $f_r$ is globally Lipschitz, so these weak first-derivative manipulations are valid. Only the smoothed function is differentiated twice.

The coefficient symmetry makes $\mathbb E(Q_{r,s})_{II}=M^{-1}\mathbb E\operatorname{Tr}Q_{r,s}$. Positivity gives the pointwise bound

$$
|Q_{r,s}e_I|^2\le(Q_{r,s})_{II}\operatorname{Tr}Q_{r,s}.
$$

Cauchy–Schwarz and (2) therefore imply

$$
\mathbb E|Q_{r,s}e_I|
\le\frac{e^{-2s}}{\sqrt M}\mathbb E f_r.
\tag{3}
$$

Since $\lambda_j=f_{j-1}-f_j$ and $P_sa_{I,j}=\sqrt M e^s\partial_IP_s\lambda_j$, equations (2)–(3) prove

$$
\boxed{
\mathbb E|\nabla P_sa_{I,j}|\le e^{-s}B_j,
\qquad s>0.
}
\tag{4}
$$

In particular the exact quartic diagonal has Gaussian bounded variation, with variation at most $B_j$. The subsequent argument can use the smoothed estimate (4) directly and does not require any additional bounded-variation theorem.

## Finite noise regularity

Let $J_t=e^{-t}J+\sqrt{1-e^{-2t}}J'$ and

$$
C_j(t)=\mathbb E[a_{I,j}(J)a_{I,j}(J_t)].
$$

**Proved.** For every $t\ge0$,

$$
\boxed{
0\le C_j(0)-C_j(t)
\le\sqrt{\frac2\pi}\,\arccos(e^{-t})B_j.
}
\tag{5}
$$

For a smooth function $h$, set $X_\theta=\cos\theta\,J+\sin\theta\,J'$ and $Y_\theta=-\sin\theta\,J+\cos\theta\,J'$. At every $\theta$, $X_\theta$ and $Y_\theta$ are independent standardized Gaussian vectors. The fundamental theorem of calculus thus gives

$$
\mathbb E|h(X_\theta)-h(J)|
\le\int_0^\theta\mathbb E|\nabla h(X_u)\cdot Y_u|\,du
=\sqrt{\frac2\pi}\,\theta\,\mathbb E|\nabla h(J)|.
\tag{6}
$$

Apply (6) to $h=P_sa_{I,j}$, for which $|h|\le1$, and take $\theta=\arccos(e^{-t})$. Because $|h(X)-h(Y)|^2\le2|h(X)-h(Y)|$, (4) implies

$$
\frac12\mathbb E|P_sa_{I,j}(J_t)-P_sa_{I,j}(J)|^2
\le\sqrt{\frac2\pi}\,\theta e^{-s}B_j.
$$

Letting $s\downarrow0$ in $L^2(\gamma_M)$ proves (5). The equality between the left side at the limit and $C_j(0)-C_j(t)$ uses stationarity. Nonnegativity also follows from the positive Hermite expansion already established in the source-noise record.

Thus there is a finite-noise continuity estimate for exact diagonal observables without discarding a degeneracy boundary or integrating a squared reduced resolvent.

## Weighted high chaos tail

The exact identity

$$
C_j(0)-C_j(t)
=\sum_{p\ge2}p(1-e^{-(p-1)t})v_{j,p}
$$

turns (5) into a tail bound. For every integer $L\ge1$, set $t=1/L$. Then

$$
\boxed{
\sum_{p\ge L+1}p\,v_{j,p}
\le\frac{2}{\sqrt\pi(1-e^{-1})}\frac{B_j}{\sqrt L}.
}
\tag{7}
$$

Here $1-e^{-(p-1)/L}\ge1-e^{-1}$ for $p\ge L+1$, and $\arccos(e^{-1/L})\le\sqrt{2/L}$. The latter follows from $\log\cos x\le-x^2/2$ on $0\le x<\pi/2$; for $L\ge1$ its application has $x=\sqrt{2/L}<\pi/2$.

This supplies an actual upper bound for the previously unspecified remainder in the source-noise criterion. In particular,

$$
\boxed{
\mathbb E a_{I,j}^2
\le L\operatorname{Var}(\lambda_j)
+C\frac{B_j}{\sqrt L},
\qquad L\ge2.
}
\tag{8}
$$

Choosing an integer $L$ near $(B_j/\operatorname{Var}\lambda_j)^{2/3}$ yields

$$
\mathbb E a_{I,j}^2
\le C\left[
\operatorname{Var}(\lambda_j)
+B_j^{2/3}\operatorname{Var}(\lambda_j)^{1/3}
\right],
\tag{9}
$$

with the zero-variance case obtained by sending $L\to\infty$. These estimates are finite-size statements, rather than an assumed spectral-regularity input.

## Removal of the unavoidable radial fluctuation

The full eigenvalue variance contains a known radial contribution. It can be removed before applying the same method. Let $R=|J|$, $m_M=\mathbb E R$, and $\mu_j=\mathbb E\lambda_j$. Define

$$
g_j=\lambda_j-\frac{\mu_j}{m_M}R,
\qquad
d_{I,j}=\sqrt M\,\partial_Ig_j
=a_{I,j}-\frac{\sqrt M\mu_j}{m_M}\frac{J_I}{R},
\qquad
V_j=\mathbb E g_j^2.
\tag{10}
$$

Positive radial homogeneity and independence of radius and direction show that $\mathbb E[g_j\mid R]=0$ and

$$
V_j=\mathbb E\lambda_j^2-\frac{M\mu_j^2}{m_M^2}.
$$

The same coefficient symmetry and Hermite differentiation apply to $g_j$. Since $R$ is convex and homogeneous, adding its Hessian to the preceding positive budget proves

$$
\mathbb E|\nabla P_sd_{I,j}|
\le e^{-s}(B_j+|\mu_j|).
$$

Also $|d_{I,j}|\le K_j:=1+\sqrt M|\mu_j|/m_M$. Repeating (6)–(8), with the inequality $|d-d'|^2\le2K_j|d-d'|$, gives

$$
\boxed{
\mathbb E a_{I,j}^2
\le\frac{\mu_j^2}{m_M^2}
+LV_j
+C\frac{K_j(B_j+|\mu_j|)}{\sqrt L},
\qquad L\ge2.
}
\tag{11}
$$

For completeness, the exact separation on the left is

$$
\mathbb E a_{I,j}^2
=\frac{\mu_j^2}{m_M^2}+\mathbb E d_{I,j}^2.
$$

To see the vanishing cross term, sum it over $I$ and use Euler homogeneity:

$$
\mathbb E\sum_I
\left(\frac{\sqrt M\mu_j}{m_M}\frac{J_I}{R}\right)d_{I,j}
=\frac{M\mu_j}{m_M}\mathbb E\frac{g_j}{R}=0.
$$

Coefficient symmetry makes every coordinate cross term identical. The squared radial term has expectation $\mu_j^2/m_M^2$ because $\mathbb E(J_I^2/R^2)=1/M$. Thus (11) does not require suppressing the unavoidable radial eigenvalue fluctuation before it can be useful.

## The remaining rank cost

The positive budget $B_j$ is finite but large in the bulk. Pointwise Cauchy–Schwarz and $\operatorname{Tr}H=0$ give

$$
f_r\le\sqrt{\min(r,D-r)\operatorname{Tr}H^2}.
$$

Since $\mathbb E\operatorname{Tr}H^2=D$, this yields

$$
B_j\le
\sqrt{D\min(j,D-j)}
+\sqrt{D\min(j-1,D-j+1)}
\le\sqrt2 D.
\tag{12}
$$

For an index at a fixed interior spectral fraction, the supplied Gaussian global law gives a matching order-$D$ positive cumulative budget; the bound therefore retains a real extensive rank scale. No uniform inverse-gap estimate has been used to conceal this cost.

For bounded $\mu_j$, the optimized radial-subtracted estimate can force the fixed-index angular response to vanish if $B_j^2V_j\to0$. At central rank, this requires $V_j=o(D^{-2})$ through this bound. A variance merely of order $D^{-2}$ leaves an order-one estimate. Taking the maximum over exponentially many eigenstates would need a further improvement beyond that fixed-index condition.

The new conclusion is therefore twofold: the weighted chaos tail has a complete gap-free upper bound, and the present convex method pays the adjacent Ky Fan rank budget. Improving that budget, or exploiting cancellation before taking positive Hessian norms, is a concrete next target. Neither the finite-noise bound nor the radial subtraction resolves the original strong subsystem ETH proposition.
