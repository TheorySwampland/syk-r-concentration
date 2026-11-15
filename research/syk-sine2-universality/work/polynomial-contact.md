# Removing a fixed number of spectral moment constraints

Date: 2026-11-15. Status: a generalization of the finite-rank correction in residual-contact.md, pending independent review. This controls the change in the unitary target caused by fixed polynomial null directions. It does not identify the actual residual covariance.

## Result

Fix an integer \(r\ge1\). For the actual quartic Gaussian Hamiltonian, let \(\Pi_r\) be the Euclidean orthogonal projection in \(\mathbb R^D\) onto
\[
\operatorname{span}\{\mathbf1,\lambda,\ldots,\lambda^r\}.
\]
Use \(b=\pi Dd_N\), where \(d_N\) stays bounded above and below by positive constants, and set
\[
h_i(w)=(b\lambda_i-w)^{-1},\quad
s(w)=\sum_i h_i(w),\quad
\mathcal R=\max_{1\le j\le p}|s(w_j)|.
\]
For each fixed loop order \(p\ge2\), nonreal compact source set \(K\), and contact index \(2\le j\le p\),
\[
\frac{
\mathbb E\left[\left|
h(w_1)^\top\Pi_r h(w_j)^{\circ2}
\right|\prod_{\ell\ne1,j}|s(w_\ell)|\right]
}{
1+\mathbb E\mathcal R^{p+1}
}
\le
\frac{C_{r,p,K}}D+
C_{r,p,K}\exp[-c_{r,p}M^{1/(2r)}].
\tag{1}
\]
The expectation in the numerator includes the entire product. The transpose denotes a bilinear pairing of complex vectors; the projection itself is real orthogonal.

For \(r=2\), this improves the exceptional-event term in [residual contact](residual-contact.md) from a polynomial estimate to \(e^{-c_pN}\). More generally, every fixed number of polynomial moment constraints changes the microscopic contact target negligibly. No inverse empirical moment-matrix estimate is assumed.

## Concentration of the empirical moment matrix

Write \(m_k=\tau H^k\), and form
\[
G_r=(m_{a+b})_{0\le a,b\le r}.
\]
This is the normalized Gram matrix of the polynomial spectral vectors. Its deterministic Gaussian limit is
\[
G_r^{\rm G}=
\left(\int_{\mathbb R}x^{a+b}\rho_{\rm G}(x)\,dx\right)_{0\le a,b\le r}.
\]
It is strictly positive definite because a nonzero polynomial has positive squared integral under a Gaussian density.

Two elementary estimates suffice. For each fixed \(k\),
\[
\mathbb E m_k\longrightarrow
\int x^k\rho_{\rm G}(x)\,dx,
\qquad
\operatorname{Var}(m_k)\le\frac{C_k}{M}.
\tag{2}
\]
For the first statement, odd expectations vanish. In the Wick expansion of an even moment, each pairing has independently uniform quartic labels. If all distinct labels in that pairing commute, its normalized trace is one. Any pair anticommutes with probability \(O(N^{-1})\), so a union bound over the fixed number of label pairs bounds the difference from the Gaussian pairing count by \(O_k(N^{-1})\). Repeated labels do not cause an error in this argument.

For the variance, Gaussian Poincaré and Clifford orthogonality give
\[
\begin{aligned}
\operatorname{Var}(m_k)
&\le \frac{k^2}{M}
\mathbb E\sum_A|\tau(Q_AH^{k-1})|^2\\
&\le\frac{k^2}{M}\mathbb E\tau H^{2k-2}
\le\frac{C_k}{M}.
\end{aligned}
\tag{3}
\]
The last moment is uniformly bounded by its Gaussian Wick pairing count: the absolute normalized trace of every surviving word is at most one.

The centered \(m_k\) is a Gaussian polynomial of degree at most \(k\). Gaussian hypercontractivity yields
\[
\|m_k-\mathbb E m_k\|_{L^q}
\le(q-1)^{k/2}\|m_k-\mathbb E m_k\|_{L^2},
\qquad q\ge2.
\tag{4}
\]
For a precise reference, see the Gaussian polynomial inequality and its tail consequence in [Hsu–Sanford–Servedio–Vlatakis-Gkaragkounis, Fact 24–26](https://proceedings.mlr.press/v178/hsu22a/hsu22a.pdf), Appendix B. Taking \(q\) of order \(M^{1/k}\) in Markov's inequality proves, for each fixed \(\delta>0\),
\[
\mathbb P(|m_k-\mathbb E m_k|>\delta)
\le C_{k,\delta}e^{-c_{k,\delta}M^{1/k}}.
\tag{5}
\]

Consequently there is an event \(\Omega_r\) with
\[
\mathbb P(\Omega_r^c)\le C_re^{-c_rM^{1/(2r)}}
\tag{6}
\]
on which \(\lambda_{\min}(G_r)\ge c_r>0\) and all moments through order \(2r\) are bounded by constants depending only on \(r\). The constants and the lower eigenvalue depend on the fixed degree. No assertion is made when \(r\) grows with \(N\).

## Good-event contact estimate

Let \(\mathsf P\) be the \(D\times(r+1)\) matrix with entries \(\mathsf P_{i,a}=\lambda_i^a\). On \(\Omega_r\),
\[
\Pi_r=\frac1D\mathsf P G_r^{-1}\mathsf P^\top.
\]
Define
\[
q_a(w)=\sum_i\lambda_i^a h_i(w).
\]
For \(a=0\), \(q_0=s\). For \(a\ge1\), polynomial division gives
\[
q_a(w)=
\sum_{\ell=0}^{a-1}
\frac{w^\ell}{b^{\ell+1}}\operatorname{Tr}H^{a-1-\ell}
+\frac{w^a}{b^a}s(w).
\tag{7}
\]
Also
\[
|s'(w)|\le
\sum_i|h_i(w)|^2
=\frac{|\operatorname{Im}s(w)|}{|\operatorname{Im}w|}
\le C_K|s(w)|.
\tag{8}
\]
The empirical moment bounds on \(\Omega_r\), (7), and its derivative show
\[
\|q(w)\|_2+\|q'(w)\|_2\le C_{r,K}(1+|s(w)|).
\]
Thus
\[
|h(w_1)^\top\Pi_r h(w_j)^{\circ2}|
=\frac1D|q(w_1)^\top G_r^{-1}q'(w_j)|
\le\frac{C_{r,K}}D(1+\mathcal R)^2.
\tag{9}
\]
After multiplying by the \(p-2\) other traces and taking expectations, division by \(1+\mathbb E\mathcal R^{p+1}\) bounds the good-event contribution by \(C_{r,p,K}/D\).

## Bad-event estimate without an inverse Gram matrix

For every spectrum, including one where the polynomial vectors are dependent, the orthogonal projection exists and obeys \(\|\Pi_r\|_{\rm op}\le1\). Therefore
\[
\begin{aligned}
|h(w_1)^\top\Pi_r h(w_j)^{\circ2}|
&\le\|h(w_1)\|_2\|h(w_j)^{\circ2}\|_2\\
&\le C_K|s(w_1)s(w_j)|^{1/2}
\le C_K\mathcal R.
\end{aligned}
\tag{10}
\]
Here (8) and the lower bound on imaginary source parts control both Euclidean norms.

Hölder with exponents \((p+1)/(p-1)\) and \((p+1)/2\) gives
\[
\frac{\mathbb E[\mathbf1_{\Omega_r^c}\mathcal R^{p-1}]}
{1+\mathbb E\mathcal R^{p+1}}
\le \mathbb P(\Omega_r^c)^{2/(p+1)}.
\tag{11}
\]
Combining (6), (9), and (11) proves (1). The good-event indicator is used only to bound a previously defined algebraic expression. It is never inserted into a Gaussian integration-by-parts identity.

## Consequence for further coherent projections

Suppose an adaptive coefficient projection removes the gradients of the statistics \(\tau H^{k+1}\), \(1\le k\le r\). The associated diagonal covariance then annihilates the vectors \(\lambda^k\): their coefficient image is a scalar multiple of the corresponding removed gradient. Tracelessness supplies the vector \(\mathbf1\).

Hence its natural contact target is \(I-\Pi_r\). Estimate (1) shows that this target has the same fixed-order normalized microscopic loop contractions as \(I\), up to an error tending to zero. This fact permits further fixed moment projections without creating an algebraic conflict with the unitary contact term.

It does not justify the projection's drift estimates, global diffusion construction, or comparison of its actual covariance to \(I-\Pi_r\). In particular, removing more moments cannot replace the missing adaptive spectral estimate in [background cancellation](background-cancellation.md).
