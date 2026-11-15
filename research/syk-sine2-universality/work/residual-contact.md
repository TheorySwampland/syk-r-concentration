# Residual contact geometry

Date: 2026-11-15. The entry was reread in full. This note proves that the three global moment constraints imposed by radial and cubic-trace projection change the unitary microscopic contact target by a negligible amount. It also constructs actual quartic SYK Hamiltonians for which the residual two-level noise frame has rank one. Thus coefficient-fiber ellipticity and Clifford algebra generation do not supply the missing contact identity by themselves.

The later [polynomial-contact theorem](polynomial-contact.md) extends the target correction to every fixed number of polynomial spectral constraints and improves the exceptional-event estimate. [Background cancellation](background-cancellation.md) gives a combined residual loop criterion that retains the explicit coherent real counterterm; neither result establishes the adaptive frame comparison below.

## Notation

Use $M=\binom N4$, $D=2^{N/2-1}$, $H=M^{-1/2}\sum_AJ_AQ_A$, and $\tau=D^{-1}\operatorname{Tr}$. Let $Q$ denote the coefficient-space orthogonal projection that removes the radial direction and the radius-free cubic-trace direction $W$, as defined in [projected-loop.md](projected-loop.md). It is defined almost surely on $X=\tau W^2>0$. The [inverse-moment result](coherent-inverse-moment.md) justifies the fixed-$N$ uncut formulas for sufficiently large $N$; uniform asymptotic estimates are separate.

The residual eigenvalue covariance satisfies

\[
K^Q\mathbf1=K^Q\lambda=K^Q\lambda^2=0.
\tag{1}
\]

Set $b=\pi Dd_N$, where $d_N$ stays bounded above and below by positive constants, and write $h_i(w)=(b\lambda_i-w)^{-1}$ and $s(w)=\sum_i h_i(w)$.

## Moment projection costs no leading contact term

Let $\Pi$ be the Euclidean orthogonal projector in $\mathbb R^D$ onto

\[
\operatorname{span}\{\mathbf1,\lambda,\lambda^2\}.
\]

For any fixed $p\ge2$ and compact $K\subset\mathbb C\setminus\mathbb R$, put $\mathcal R=\max_{1\le r\le p}|s(w_r)|$. Then

\[
\boxed{
\sup_{w_1,\ldots,w_p\in K}
\frac{\mathbb E\left[
\left|\sum_{i,j}\Pi_{ij}h_i(w_1)h_j(w_2)^2\right|
\mathcal R^{p-2}\right]}
{1+\mathbb E\mathcal R^{p+1}}
\le C_{p,K}\left(D^{-1}+M^{-2/(p+1)}\right).
}
\tag{2}
\]

Consequently the target contact matrix $\delta_{ij}$ may be replaced by $\delta_{ij}-\Pi_{ij}$ in the normalized loop criterion. No microscopic eigenvector statement, inverse moment of a spectral Gram matrix, or lower bound on local gaps is needed for this replacement.

### Proof

Write

\[
r=\tau H^2,\qquad F_3=\tau H^3,\qquad a=F_3/r,
\]

\[
f_i=\lambda_i^2-r-a\lambda_i,\qquad
v=\tau H^4-r^2-F_3^2/r.
\]

The vectors $\mathbf1,\lambda,f$ are orthogonal and have squared norms $D$, $Dr$, and $Dv$, respectively. On their regular locus,

\[
\Pi_{ij}=\frac1D+\frac{\lambda_i\lambda_j}{Dr}+\frac{f_if_j}{Dv}.
\tag{3}
\]

Almost-sure simplicity gives $v>0$: a nonzero quadratic polynomial cannot vanish on a spectrum with more than two distinct points.

The exact identities needed for the rank-three contraction are

\[
L_1(w):=\sum_i\lambda_i h_i(w)=\frac{D+ws(w)}b,
\]

\[
L_2(w):=\sum_i\lambda_i^2h_i(w)=\frac{w(D+ws(w))}{b^2},
\]

\[
L_f(w)=L_2(w)-rs(w)-aL_1(w),
\tag{4}
\]

where the second identity uses $\operatorname{Tr}H=0$. Their derivatives give the corresponding sums with $h_i^2$. Thus

\[
\sum_{i,j}\Pi_{ij}h_i(w)h_j(z)^2
=\frac{s(w)s'(z)}D
+\frac{L_1(w)L_1'(z)}{Dr}
+\frac{L_f(w)L_f'(z)}{Dv}.
\tag{5}
\]

On an event where $r,v$ are bounded above and below and $|a|$ is bounded, equations (4)–(5), $b\asymp D$, and $|s'(w)|\le C_K|s(w)|$ give

\[
\left|\sum_{i,j}\Pi_{ij}h_i(w)h_j(z)^2\right|
\le\frac{C_K}{D}(1+\mathcal R^2).
\tag{6}
\]

Such an event has complement of probability $O(M^{-1})$. Indeed $r\to1$ with variance $2/M$, $\mathbb EF_3^2=O(N^{-6})$, and $\tau H^4\to3$ in probability with variance $O(M^{-1})$. The last variance has the elementary bound

\[
\operatorname{Var}(\tau H^4)
\le\frac{16}{M}\mathbb E\sum_A|\tau(Q_AH^3)|^2
\le\frac{16}{M}\mathbb E\tau H^6
\le\frac{240}{M}.
\tag{7}
\]

The first step is Gaussian Poincare, the second Clifford Bessel, and the third follows by bounding the fifteen Wick contractions. Its mean is $2+\kappa_4\to3$. Choose fixed small neighborhoods of $r=1$, $F_3=0$, and $\tau H^4=3$; then $v$ stays near two.

On the complementary event, no inverse Gram bound is used. Since $\|\Pi\|\le1$,

\[
|h(w)^\top\Pi h(z)^2|
\le\|h(w)\|_2\|h(z)^2\|_2
\le C_K\mathcal R.
\tag{8}
\]

Hölder bounds its normalized contribution by $C_K\mathbb P(\mathrm{bad})^{2/(p+1)}$. On the good event, (6) gives $C_{p,K}/D$ after the same normalization. This proves (2). The event was used only to estimate an algebraic expression; no indicator was inserted into a Gaussian IBP formula.

## Exact frame needed for the remaining contact

Define the coefficient map on spectral vectors by

\[
(\mathcal A_Hu)_A=\frac1{\sqrt M}\sum_i u_i\langle u_i^{\rm eig},Q_Au_i^{\rm eig}\rangle,
\]

where $u_i^{\rm eig}$ denotes the $i$th eigenvector; the input $u$ is a vector in $\mathbb C^D$. Then

\[
K^Q=\mathcal A_H^\top Q\mathcal A_H.
\tag{9}
\]

Put $u_w=(I-\Pi)h(w)$ and $v_z=(I-\Pi)h(z)^2$. By (1), the remaining contact defect is exactly

\[
\frac D{a_N}(\mathcal A_Hu_w)^\top Q(\mathcal A_Hv_z)-u_w^\top v_z,
\tag{10}
\]

up to the already negligible correction (2). A restricted-isometry estimate for this adaptive, finite family of resolvent test vectors would therefore suffice. It need not hold on all of $\mathbb R^D$, and finite covariance rank does not prohibit it on a fixed family. The difficulty is that both the vectors and their coefficient frame depend on the same Hamiltonian.

Equation (2) removes a specific algebraic concern: the three exact null directions in (1) do not themselves force a nonunitary microscopic contact term. They also do not force (10) to vanish. The remaining frame estimate is substantive spectral information.

## Two-level frame condition

For orthonormal vectors $u,v$ in the selected parity block, consider the traceless compression of the noise to their span. Its three real Pauli coefficient vectors in coupling space are

\[
\xi_A=\operatorname{Re}\langle u,Q_Av\rangle,\qquad
\upsilon_A=-\operatorname{Im}\langle u,Q_Av\rangle,\qquad
\zeta_A=\frac{\langle u,Q_Au\rangle-\langle v,Q_Av\rangle}{2}.
\]

After coefficient projection $Q$, their $3\times3$ covariance matrix is

\[
\mathcal G_{u,v}=\frac1M
\begin{pmatrix}\xi^\top\\\upsilon^\top\\\zeta^\top\end{pmatrix}
Q
\begin{pmatrix}\xi&\upsilon&\zeta\end{pmatrix}.
\tag{11}
\]

A quantitative nondegeneracy assumption would require $\mathcal G_{u,v}\ge c_N I_3$ in a suitable probabilistic or averaged sense. Approximate isotropy would be stronger. In the eigenbasis of two simple levels,

\[
T^Q_{uv}=(\mathcal G_{u,v})_{11}+(\mathcal G_{u,v})_{22},
\qquad
g^Q_{uv}:=\frac{K^Q_{uu}+K^Q_{vv}-2K^Q_{uv}}2
=2(\mathcal G_{u,v})_{33}.
\tag{12}
\]

An isotropic matrix in (11) gives $T^Q_{uv}=g^Q_{uv}$, the unitary gap ratio. Mere positive definiteness does not identify that ratio, and even pairwise isotropy would not alone prove the full contact hierarchy. The following construction shows that a uniform lower frame bound is false for the actual quartic pencil, even on the regular moment-fiber locus.

## Actual quartic rank-one frame

Let $N=8k+2\ge18$ and $n=N/2\ge9$. In the occupation basis put $Z_j=-i\gamma_{2j-1}\gamma_{2j}$; each $Z_iZ_j$ is a quartic Hamiltonian direction. Consider the diagonal quartic family

\[
H(c)=\sum_{1\le i<j\le n}c_{ij}Z_iZ_j.
\tag{13}
\]

Take $u$ to be the occupation vector with every $Z_j=+1$, and $v$ the vector with the first six signs reversed. Both have positive parity. Every quartic Majorana monomial changes at most four occupation signs. Since $u$ and $v$ differ in six signs,

\[
\langle u,Q_Av\rangle=0\qquad\text{for every quartic }A.
\tag{14}
\]

This holds for the complete quartic family, not merely the diagonal subfamily. Thus $\xi=\upsilon=0$ in (11), before or after coefficient projection. The compressed traceless noise has rank at most one.

The remaining vector $\zeta$ is supported on diagonal edges joining the first six occupation signs to the other $n-6$ signs, and equals one on each such edge. Hence

\[
|\zeta|^2=6(n-6)>0.
\tag{15}
\]

To locate this example at an isolated central pair, write the diagonal energy linear form as $L_z(c)=\sum_{i<j}c_{ij}z_iz_j$. Impose $L_u=L_v=0$. No other positive-parity occupation energy vanishes identically on this codimension-two coefficient subspace. To verify this, suppose its edge-sign vector lies in the span of the edge-sign vectors of $u,v$. Within each of the two groups all edge products would then be the same sign. Since both groups contain a triangle, that sign must be $+1$, and the occupation signs are constant within each group. The only possibilities are $u,v,-u,-v$. Because $n$ is odd, $-u,-v$ have negative parity. Therefore a generic coefficient choice on the constraint subspace makes $u,v$ the only zero-energy vectors in the positive block.

The conditions $X>0$ and $\zeta\notin\operatorname{span}\{J,V\}$ can be arranged simultaneously. An explicit witness within the constraint subspace is

\[
H_*=Z_1Z_2+Z_2Z_3-2Z_1Z_3.
\]

At this point,

\[
R^2=6,\quad F_3=-12,\quad a=-2,\quad
W=-2(Z_1Z_2+Z_2Z_3+Z_1Z_3),\quad X=12.
\tag{16}
\]

Both $J$ and $V$ have support on edges inside the first group, whereas $\zeta$ has support on edges between the groups. Thus its projected norm is unchanged and positive. These are open conditions, so they persist under a small generic perturbation satisfying $L_u=L_v=0$. Such a perturbation isolates the zero pair by the preceding argument.

A further arbitrarily small perturbation can split the pair while remaining on the same fixed-$(R^2,F_3)$ fiber. Use the coefficient vector field $Q(J)\zeta$ in a regular neighborhood of the isolated-pair point. It preserves both statistics and stays within the diagonal family, since $J,V,\zeta$ all have diagonal-edge support there. Its derivative of the gap is $2\zeta^\top Q\zeta/\sqrt M>0$. At the witness the derivative of the pair's center is zero; by choosing the generic isolating perturbation sufficiently close to that witness, this center derivative remains smaller than half the gap derivative. A short flow therefore produces opposite small energies while all other levels stay away from zero. The two resulting eigenvectors are still $u,v$, and the pair is the adjacent pair around the center. It satisfies

\[
T^Q_{uv}=0,\qquad g^Q_{uv}>0,
\tag{17}
\]

with $X>0$. At the original witness the longitudinal covariance is $|\zeta|^2/M$, so the gap covariance is $12(n-6)/M$; nearby regular examples retain strict positivity.

For each fixed $N$, continuity around a simple isolated pair also gives open neighborhoods in the full coefficient space where the ratio $T^Q_{uv}/g^Q_{uv}$ is arbitrarily small. These neighborhoods have positive Gaussian probability. No lower bound uniform in $N$ is asserted for that probability. Therefore (17) disproves a uniform deterministic frame or gap-ratio argument; it does not disprove a high-probability weighted contact estimate or Sine$_2$ universality.

## Why Lie brackets do not supply the missing metric

On a regular fixed-$(R^2,F_3)$ fiber, the columns of $Q$ already span its entire tangent space. The projected diffusion is elliptic in this coefficient-space tangent metric. Any Lie brackets of these fields remain tangent because they annihilate both defining statistics. Thus a bracket argument adds no missing coefficient-space direction: that tangent space is already reached at first order.

Pushing this metric through the nonlinear spectral map is a different issue. At the constructed Hamiltonians, every allowed linear quartic perturbation has the rank-one compression (14), even before restriction to the moment fiber. Lie brackets of coefficient vector fields still have a coefficient tangent vector as their value, and $H(J)$ is affine in those coefficients. They do not turn that instantaneous compression into an isotropic three-dimensional Pauli frame. Nonlinear evolution can change eigenvectors and explore other configurations, but quantifying that mixing and its stationary spectral metric would require a separate argument.

The quartic matrices nevertheless generate the full operator algebra on a parity block: products of quartics sharing three Majorana indices produce every quadratic Majorana monomial, and these generate the even Clifford algebra. Associative algebra generation therefore does not imply completeness of the *linear compressed noise frame*. It concerns products of operators, whereas (11) concerns their first-order coefficient derivatives. Confusing these two notions would incorrectly exclude the explicit example above.

## Remaining target

The global moment-fiber constraints can now be removed from the target contact kernel with the quantitative estimate (2). What remains is the adaptive resolvent-frame estimate (10), or a signed loop argument giving the same contraction without establishing a uniform frame. The projected diffusion's ellipticity on coefficient fibers and the full Clifford operator algebra do not determine this metric. Any successful geometric route must quantify typical spectral submersion and mixing under the actual conditional Gaussian measure, while allowing the rank-deficient configurations exhibited here.
