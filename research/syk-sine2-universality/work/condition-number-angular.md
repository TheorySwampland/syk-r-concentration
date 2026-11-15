# Angular condition numbers in orthogonal Pauli families

Research date: 2026-11-15. Status: the restrictions and global tensor-family bound below are derived, pending independent review. They do not establish angular \(L^1\) integrability for every orthogonal Pauli pencil or for the full SYK reduction.

The separate [four-path calculation](orthogonal-exception.md) proves angular \(L^1\) integrability for the noncograph anticommutation graph \(P_4\), including all symmetric/skew signatures. It resolves one coupled prime component but does not supply a general graph composition theorem.

## A flat spectral branch is excluded

Let

\[
A(y)=\sum_{i=1}^m y_iC_i,
\qquad
C_i^T=\epsilon_iC_i,\quad C_i^TC_i=I,
\quad C_iC_j=\epsilon_{ij}C_jC_i.
\]

If at least one pair of coefficients anticommutes, then the characteristic polynomial of \(A(y)\) has no eigenvalue that is a linear form in all the independent coefficients \(y_i\), over \(\mathbb C\).

To prove this, put \(P_i=C_i\) for symmetric coefficients and \(P_i=iC_i\) for skew-symmetric coefficients. After the corresponding invertible complex change of coefficient coordinates, the pencil is

\[
H(x)=\sum_i x_iP_i,
\]

with Hermitian involutions \(P_i\), and the same scalar commutation signs. A hypothetical linear eigenvalue \(\ell(x)=\sum_i a_ix_i\) must have \(a_i\in\{1,-1\}\), by restricting to the \(i\)-th coordinate axis. Absorb these signs into the involutions.

For every strictly positive coefficient vector, the eigenvalue \(\sum_i x_i\) then attains the triangle-inequality upper bound for \(H(x)\). If \(v\) is a corresponding unit eigenvector,

\[
\sum_i x_i
=\langle v,H(x)v\rangle
=\sum_i x_i\langle v,P_iv\rangle
\le\sum_i x_i.
\]

Every summand must saturate, so \(P_iv=v\) for every \(i\). Two anticommuting involutions cannot have such a common eigenvector. This proves the claim.

If all coefficients commute, they are simultaneously unitarily diagonalizable because each is normal and its adjoint is a scalar multiple of itself. In that case \(\kappa_*(A)=1\).

This restriction rules out the persistent zero band in the non-Pauli pencil \(xJ+yJ^T\) with a three-step shift \(J\). It does not exclude higher-degree spectral factors or local analytic crossings of branches of an irreducible factor. Those are possible remaining sources of nonintegrable conditioning.

## A restriction on a centered quadratic factor

Suppose the Wick-rotated Hermitian pencil has a spectral factor

\[
\lambda^2-q(x)
\]

with \(q\) a homogeneous quadratic polynomial. Then the anticommutation graph must be complete multipartite: its vertices split into classes whose members commute, and every pair from different classes anticommutes.

Indeed, restricting to one coordinate gives \(q_{ii}=1\). Restricting to two coordinates gives:

* If \(P_i,P_j\) anticommute, \((x_iP_i+x_jP_j)^2=(x_i^2+x_j^2)I\), so \(q_{ij}=0\).
* If they commute, their eigenvalues are among \(\pm x_i\pm x_j\). The two opposite roots of the quadratic factor force \(q(x_i,x_j)=(x_i+x_j)^2\) or \((x_i-x_j)^2\), so \(q_{ij}=1\) or \(-1\).

For real \(x\), all eigenvalues of the Hermitian pencil are real, so \(q(x)\ge0\). Its coefficient matrix is therefore a positive semidefinite correlation matrix. Represent it by unit Gram vectors \(v_i\). A commuting pair has \(|\langle v_i,v_j\rangle|=1\), hence parallel Gram vectors; an anticommuting pair has orthogonal Gram vectors. Parallelism is transitive, giving the stated partition.

This is a necessary condition only for the displayed centered quadratic factor. It is not a classification of all characteristic factors, and it supplies no general condition-number bound by itself.

## Arbitrarily long Jordan chains with integrable conditioning

There is a useful global test family in which the Jordan block size is unbounded but the angular condition number is integrable. It exhibits explicitly why independent reverse coefficients matter.

Let

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
K=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\]

and let \(X_r,K_r\) act on the \(r\)-th factor of \((\mathbb R^2)^{\otimes\ell}\). Consider

\[
A=\sum_{r=1}^{\ell}(a_rX_r+b_rK_r),
\tag{1}
\]

with all \(2\ell\) coefficients independent centered Gaussians. Every coefficient matrix is orthogonal and symmetric or skew-symmetric. Within a factor the two coefficients anticommute, and different factors commute.

Write

\[
u_r=a_r+b_r,\qquad v_r=a_r-b_r.
\]

The local factor is

\[
A_r=\begin{pmatrix}0&u_r\\v_r&0\end{pmatrix}.
\]

Outside the Gaussian-null set \(u_rv_r=0\), it has a diagonalization with condition number

\[
k_r=
\left(
\frac{\max(|u_r|,|v_r|)}
{\min(|u_r|,|v_r|)}
\right)^{1/2}.
\tag{2}
\]

For example, conjugation by
\(\operatorname{diag}(\sqrt{|u_r|},\sqrt{|v_r|})\)
turns \(A_r\) into a scalar multiple of a real symmetric or real skew-symmetric orthogonal matrix, depending on the sign of \(u_rv_r\). The remaining diagonalization is unitary.

Tensoring these diagonalizers diagonalizes the sum (1), including at accidental coincidences between sums of different local eigenvalues. Hence

\[
\kappa_*(A)\le\prod_{r=1}^{\ell}k_r.
\tag{3}
\]

When \(a_r,b_r\) have equal variance, \(u_r,v_r\) are independent Gaussians of equal variance. For \(0<p<2\),

\[
\begin{aligned}
\mathbb E k_r^p
&\le
\mathbb E\left|\frac{u_r}{v_r}\right|^{p/2}
+
\mathbb E\left|\frac{v_r}{u_r}\right|^{p/2}\\
&=
\frac{2\Gamma((2+p)/4)\Gamma((2-p)/4)}{\pi}\\
&=
2\sec\left(\frac{\pi p}{4}\right).
\end{aligned}
\tag{4}
\]

Independence across factors gives the all-parameter bound

\[
\boxed{\quad
\mathbb E\kappa_*(A)^p
\le
\left[
2\sec\left(\frac{\pi p}{4}\right)
\right]^\ell<\infty,
\qquad 0<p<2.
\quad}
\tag{5}
\]

If the two variances within a factor differ, \((u_r,v_r)\) is a nonsingular correlated Gaussian pair. Polar coordinates give the same range \(p<2\), with a finite variance-dependent constant, because each angular coordinate-axis singularity has exponent \(p/2<1\).

At the parameter point \(u_r=1,v_r=0\) for every \(r\), the matrix is a sum of \(\ell\) commuting raising operators. Its nilpotency index is \(\ell+1\): the \(\ell\)-th power is a nonzero multiple of their product, while the next power vanishes. Thus high Jordan order alone is not an obstruction. The simultaneous exceptional point has independently varying reverse directions \(v_1,\ldots,v_\ell\), and (3) contains a separate locally integrable square-root factor for each.

Combining (5) at any \(1<p<2\) with [the all-regulator scalar-shift bound](scalar-shift-density.md) gives uniform integrability, and hence finite central density, for an independent Gaussian scalar shift of (1). This is a condition-number result for a family already amenable to commuting/anticommuting spectral recursion; it is evidence for a mechanism, not a new proof for the full quartic commutation graph.

## Remaining issue

The missing all-family step is a replacement for the tensor-product diagonalizer in (3) when the commutation graph has genuinely coupled prime components. The absence of a global linear spectral branch eliminates one exact repeated-variable mechanism, but does not bound the projector norms near every remaining exceptional stratum.

A proof still needs either angular \(L^1\) control of \(\kappa_*\), with all stratum intersections included, or a direct bound on the scalar-shift Poisson averages that can remain valid when \(\kappa_*\) is not integrable. No such result for the full orthogonal Pauli family is claimed here.
