# Projected loop identity

Date: 2026-11-15. The entry and current continuation record were read in full. This note proves that the radial covariance is negligible in the complete microscopic loop hierarchy, derives a general adaptive projection identity, and identifies the remaining information needed after the radial and cubic-trace directions are removed. It does not assume microscopic ETH or a Sine limit.

## Convention

Use $H=M^{-1/2}\sum_AJ_AQ_A$, $M=\binom N4$, $D=2^{N/2-1}$, and $\tau=D^{-1}\operatorname{Tr}$. Adopt the stationary-window scaling

\[
b=\pi Dd_N,\quad h_i(w)=(b\lambda_i-w)^{-1},\quad
R_w=(bH-w)^{-1},\quad s(w)=\operatorname{Tr}R_w.
\]

Assume throughout the estimates that $d_N$ is bounded above and below by positive constants and $a_N>0$. The exact identities do not require these bounds. For $p\ge1$ put

\[
F_{\boldsymbol w}=\prod_{r=2}^p s(w_r),\qquad
F_{\boldsymbol w}^{(r)}=\prod_{\substack{\ell=2\\\ell\ne r}}^p s(w_\ell),
\qquad \mathcal R=\max_{1\le r\le p}|s(w_r)|.
\]

The symbol $F_{\boldsymbol w}$ is a resolvent product. The cubic trace will be denoted $F_3=\tau H^3$ in this note.

## A radial-removal estimate at microscopic resolution

Let $R^2=\tau H^2$. Projection onto the radial coefficient vector $J/|J|$ gives

\[
T^{\rm rad}_{ij}=\frac{\lambda_i^2}{MR^2}\delta_{ij},\qquad
K^{\rm rad}_{ij}=\frac{\lambda_i\lambda_j}{MR^2}.
\tag{1}
\]

Define its full loop contribution

\[
\begin{aligned}
\mathcal L_{\rm rad}
=\frac D{a_N}\bigg[&\sum_{i,j}T^{\rm rad}_{ij}h_i(w_1)h_j(w_1)F_{\boldsymbol w}\\
&+\sum_{r=2}^p\sum_{i,j}K^{\rm rad}_{ij}h_i(w_1)h_j(w_r)^2F_{\boldsymbol w}^{(r)}\bigg].
\end{aligned}
\tag{2}
\]

For every fixed $p$ and compact $K\subset\mathbb C\setminus\mathbb R$,

\[
\boxed{\qquad
\sup_{w_1,\ldots,w_p\in K}
\frac{\mathbb E|\mathcal L_{\rm rad}|}{1+\mathbb E\mathcal R^{p+1}}
\le\frac{C_{p,K}}{a_NM}
\qquad}
\tag{3}
\]

for all sufficiently large $N$. Thus radial removal is justified directly in the normalized microscopic loop criterion when $a_N$ is bounded below. This estimate controls the absolute value of the complete radial contribution, so no signed Ward cancellation is needed for this direction.

### Proof

Polynomial division gives the exact identities

\[
\sum_i\lambda_i h_i(w)=\frac{D+ws(w)}b,
\qquad
\sum_i\lambda_i h_i(w)^2=\frac{s(w)+ws'(w)}b,
\]

\[
\sum_i\lambda_i^2h_i(w)^2
=\frac{D+2ws(w)+w^2s'(w)}{b^2}.
\tag{4}
\]

Writing $\eta_K=\inf_{w\in K}|\operatorname{Im}w|>0$, the Nevanlinna identity yields

\[
|s'(w)|\le\sum_i|h_i(w)|^2
=\frac{|\operatorname{Im}s(w)|}{|\operatorname{Im}w|}
\le\eta_K^{-1}|s(w)|.
\tag{5}
\]

Substitution of (4) into (2) gives the pathwise bound

\[
|\mathcal L_{\rm rad}|
\le\frac{C_{p,K}}{a_NMR^2}
\left(\mathcal R^{p-1}+D^{-1}\mathcal R^p\right).
\tag{6}
\]

The fixed inverse moments of $R^2=M^{-1}\chi_M^2$ are bounded for large $M$. Hölder with exponents determined by $p+1$ therefore bounds the expectation of (6), divided by $1+\mathbb E\mathcal R^{p+1}$, uniformly in the unknown resolvent moments. This proves (3). No local law at height $D^{-1}$ is used.

## General adaptive projection theorem

Let $P(J)$ be a real symmetric matrix field on coefficient space, with sufficient differentiability and integrability for Gaussian integration by parts. It may be an orthogonal projector or a smooth cutoff times one. Define

\[
(\operatorname{div}P)_B=\sum_A\partial_{J_A}P_{AB},
\qquad
\mathcal B_P=\frac1{\sqrt M}\sum_B\bigl[(PJ)_B-(\operatorname{div}P)_B\bigr]Q_B.
\tag{7}
\]

The projected covariances are

\[
T^P_{ij}=\frac1M\sum_{A,B}P_{AB}
\langle u_i,Q_Au_j\rangle\langle u_j,Q_Bu_i\rangle,
\]

\[
K^P_{ij}=\frac1M\sum_{A,B}P_{AB}
\langle u_i,Q_Au_i\rangle\langle u_j,Q_Bu_j\rangle.
\tag{8}
\]

Then the complete signed contraction satisfies

\[
\boxed{
\begin{aligned}
\mathbb E\bigg[&\sum_{i,j}T^P_{ij}h_i(w_1)h_j(w_1)F_{\boldsymbol w}\\
&+\sum_{r=2}^p\sum_{i,j}K^P_{ij}h_i(w_1)h_j(w_r)^2F_{\boldsymbol w}^{(r)}\bigg]
=-\frac1b\mathbb E[\operatorname{Tr}(\mathcal B_PR_{w_1})F_{\boldsymbol w}].
\end{aligned}}
\tag{9}
\]

Its normalization in the stationary-window hierarchy is obtained by multiplying both sides by $D/a_N$.

To prove (9), apply Gaussian integration by parts to the vector with components

\[
f_A(J)=\sum_BP_{AB}(J)\operatorname{Tr}(Q_BR_{w_1})F_{\boldsymbol w}.
\]

Move the derivative of $P$ to the left, and use

\[
\partial_{J_A}R_w=-\frac b{\sqrt M}R_wQ_AR_w.
\]

The derivative of the first trace gives $T^P$, while derivatives of the other resolvent traces give $K^P$. The factors of $M$ and $b$ then give (9). Derivatives of the adaptive projection are essential; dropping them amounts to changing the identity.

For $P=I$, $\mathcal B_P=H$, and (9) reduces to the original exact loop hierarchy. For $P=0$, both sides vanish. The theorem is consequently an exact decomposition tool, not a universality theorem by itself.

## Radial and cubic-trace projection

Retain the notation

\[
F_3=\tau H^3,\quad a=F_3/R^2,\quad
W=B_4-aH,\quad X=\tau W^2,
\]

and the coefficient vector $V$ from [translation-ward.md](translation-ward.md), satisfying $dH[V]=W$, $V\cdot J=0$, and $|V|^2=MX$. Define, where $X>0$,

\[
P_0=\frac{JJ^\top}{MR^2},\qquad
P_1=\frac{VV^\top}{MX},\qquad Q=I-P_0-P_1.
\tag{10}
\]

The projectors $P_0,P_1$ have orthogonal ranges. Their drift matrices are explicit:

\[
\mathcal B_{P_0}=\left(1-\frac{M-1}{MR^2}\right)H,
\tag{11}
\]

\[
\mathcal B_{P_1}=-\frac{Z_W}{MX},
\qquad
Z_W=VW-(S_N+V\log X)W,
\quad S_N=(M+1)F_3/R^2.
\tag{12}
\]

Indeed $\operatorname{div}P_0=(M-1)J/(MR^2)$; differentiating $VV^\top/(MX)$ gives (12). Thus the residual drift is

\[
\boxed{\quad
\mathcal B_Q=\frac{M-1}{MR^2}H+\frac{Z_W}{MX}.
\quad}
\tag{13}
\]

To avoid assuming inverse moments of $X$, take the smooth cutoff $\chi_N=\chi(X/x_N)$ used in the Ward note and replace $Q$ by $Q_\chi=I-P_0-\chi_NP_1$. It obeys $0\le Q_\chi\le I$, and

\[
\boxed{\quad
\mathcal B_{Q_\chi}=\frac{M-1}{MR^2}H
+\frac{\chi_NZ_W+(V\chi_N)W}{MX}.
\quad}
\tag{14}
\]

The plus sign before the cutoff derivative follows from differentiating $\chi_NP_1$ and then subtracting it from the identity covariance. Equation (9) with (14) is a globally legitimate cutoff version. The subsequent [inverse-moment theorem](coherent-inverse-moment.md) supplies every fixed inverse moment at sufficiently large fixed $N$, permitting an uncut identity. Its constants are not uniform in $N$. The later [coherent-cutoff estimate](coherent-cutoff.md) instead removes the cutoff from the bounded covariance contractions with an error $a_N^{-1}e^{-cN^2+O_p(N)}$.

## What the residual diffusion preserves

On the regular locus $X>0$, the divergence-form Gaussian generator

\[
\mathscr L_Qf=\frac12\operatorname{div}(Q\nabla f)
-\frac12J\cdot Q\nabla f
\tag{15}
\]

is symmetric in Gaussian measure. It has diffusion covariance $Q$ and drift $(\operatorname{div}Q-QJ)/2$. Since

\[
Q\nabla R^2=0,\qquad Q\nabla F_3=0,
\tag{16}
\]

both $R^2$ and $F_3$ have zero generator and zero quadratic variation. Any diffusion realizing this generator before leaving its regular domain therefore preserves both quantities exactly. This calculation is local to the regular domain. The later [regular-fiber argument](regular-fiber.md) proves that almost every Gaussian initial point lies on an entire compact regular fiber, and therefore establishes global existence on its connected component. It gives no uniform quantitative mixing rate.

The same fact is visible in the residual eigenvalue covariance:

\[
\boxed{\quad K^Q\mathbf1=K^Q\lambda=K^Q\lambda^2=0.\quad}
\tag{17}
\]

For example,

\[
K\lambda^2=(D/M)\operatorname{diag}B_4,
\]

while the radial and $W$ pieces give $(D/M)a\lambda$ and $(D/M)\operatorname{diag}W$, respectively. Their sum exhausts this vector. Thus removing the coherent directions produces a diffusion on moment fibers, rather than an independent isotropic Gaussian remainder.

At a regular value of $(R^2,F_3)$, coarea makes the invariant conditional measure explicit. The Gram determinant of its two gradients is

\[
\det\begin{pmatrix}
\|\nabla R^2\|^2&\nabla R^2\cdot\nabla F_3\\
\nabla R^2\cdot\nabla F_3&\|\nabla F_3\|^2
\end{pmatrix}
=\frac{36R^2X}{M^2}.
\tag{18}
\]

Consequently, on the fiber $R=r$, $F_3=f$, its density relative to induced surface measure is proportional to $M/(6r\sqrt X)$. The Gaussian weight is constant on that fixed-radius fiber. The geometric weight and the curvature drift in (13) must be retained in any argument based on conditioning or projected dynamics.

## Higher polynomial flow

For finitely many smooth global statistics $f_1,\ldots,f_m$, collect their coefficient gradients as columns of a matrix $A(J)$ and let $G=A^\top A$. On the locus where $G$ is invertible,

\[
P=A G^{-1}A^\top,
\qquad Q=I-P
\tag{19}
\]

removes exactly these directions. Equations (7)–(9) apply without alteration. The residual Gaussian divergence-form generator preserves every $f_j$ because $Q\nabla f_j=0$.

For spectral polynomial statistics $f_j=\tau H^{j+1}$,

\[
\nabla f_j=\frac{j+1}{\sqrt M}
\bigl(\tau(Q_AH^j)\bigr)_A.
\]

Thus the removed matrix direction is $P_4(H^j)$, not generally the commuting polynomial $H^j$. Higher-chaos projections do not automatically act as smooth spectral translations or deformations. Their drift differentiates $G^{-1}$ and the adaptive directions, and hence requires quantitative lower bounds on the Gram matrix as well as resolvent-weighted drift estimates. This specifies the cost of extending the two-mode removal; Gaussian Dirichlet symmetry alone does not pay it.

## The remaining Cauchy–Schwarz loss

The projection structure does give rigorous bounds, but their size does not close the microscopic contact estimate. For any real symmetric $0\le Q\le I$, set

\[
x_A(w)=\operatorname{Tr}(Q_AR_w),\qquad
y_A(v)=\operatorname{Tr}(Q_AR_v^2).
\]

Then

\[
\sum_{i,j}K^Q_{ij}h_i(w)h_j(v)^2
=\frac1M x(w)^\top Qy(v).
\]

Clifford Bessel bounds give

\[
\sum_A|x_A(w)|^2\le D\sum_i|h_i(w)|^2,
\qquad
\sum_A|y_A(v)|^2\le D\sum_i|h_i(v)|^4.
\]

Therefore

\[
\boxed{\quad
\left|\frac D{a_N}\sum_{i,j}K^Q_{ij}h_i(w)h_j(v)^2\right|
\le\frac{D^2}{a_NM}
\sqrt{\sum_i|h_i(w)|^2\sum_i|h_i(v)|^4}
\le\frac{C_KD^2}{a_NM}\mathcal R.
\quad}
\tag{20}
\]

After multiplication by the other resolvent factors and normalization by $1+\mathbb E\mathcal R^{p+1}$, this only yields a coefficient of order $D^2/(a_NM)$. It grows exponentially for polynomial mobility. Positivity has controlled signs but has not selected the unitary contact term.

Similarly $0\le T^Q_{ij}\le T_{ij}$ entrywise, the row sums of $T^Q$ are at most one, and symmetry gives

\[
\left|\frac D{a_N}\sum_{i,j}T^Q_{ij}h_i(w)h_j(w)\right|
\le\frac D{a_N}\sum_i|h_i(w)|^2
\le\frac{C_KD}{a_N}\mathcal R.
\tag{21}
\]

The bound loses the microscopic scale even before comparison with $s(w)^2$. Removing two or finitely many coefficient directions does not improve these estimates by an exponential factor. A useful estimate must use correlations of the adaptive resolvent gradients with the projected covariance, or exploit signed cancellation in (9), beyond positivity and Bessel inequalities.

## Consequence for the loop criterion

Equation (3) closes the radial part of the microscopic covariance removal with an explicit rate. Equations (9) and (14) remove the $W$ part exactly at the level of signed identities and identify the residual drift, including all cutoff terms. They also show why it is incorrect to replace the residual with a new unconstrained Gaussian ensemble: it preserves the radius and cubic trace and lives on their weighted moment fibers.

The subsequent [coherent-drift estimate](coherent-drift.md) bounds the $W$ direction-variation drift in operator norm; [resolvent mass](resolvent-mass.md) reduces its remaining contribution to real background mixed moments. The residual adaptive contractions at nonreal unfolded arguments of order one remain open. Cauchy–Schwarz and the projected Gaussian Dirichlet form provide (20)–(21), whose exponential losses are explicit. The [residual-contact note](residual-contact.md) removes the three spectral moment constraints from the target with negligible error and identifies the remaining adaptive frame estimate. The exact projection theorem cannot itself supply this spectral information.
