# Orientation criterion

This note addresses whether orthogonal invariance can upgrade a uniform bound on fermionic covariance into one-mode strong ETH. It provides a sufficient entropy criterion strictly weaker than uniform covariance operator-norm decay, and an obstruction to replacing that hypothesis by a small Frobenius norm. These are derived results, not a proof or counterexample for the quartic proposition; independent review remains outstanding.

The later [common-envelope criterion](common-correlation-envelope.md) extends the covering argument by replacing a uniform operator-norm error with a common positive residual envelope of trace $o(N)$. It also gives an exterior-power version for every fixed subsystem. Neither the entropy bound here nor the new envelope bound has been proved for the iid eigenstate family.

## Covariance and random orientation

For a normalized parity eigenstate define the real antisymmetric covariance matrix

$$
\Gamma(\psi)_{ab}=\langle\psi,i\gamma_a\gamma_b\psi\rangle
\quad(a\ne b),\qquad\Gamma(\psi)_{aa}=0.
$$

The Gram matrix $(\langle\gamma_a\psi,\gamma_b\psi\rangle)_{ab}=I-i\Gamma$ is positive semidefinite. Complex conjugation gives $I+i\Gamma\geq0$, hence $\|\Gamma\|_{\mathrm{op}}\leq1$. Since odd local observables have zero expectation in a parity eigenstate,

$$
\left\|\rho_{\{1\}}-I_2/2\right\|_1
=|\langle Z_1\rangle|=|\Gamma_{12}|.
$$

Let $\mathcal C_N$ be the family of these matrices for all positive-parity central-band eigenstates. The selected spectrum is simple almost surely, as proved in [the obstruction note](obstruction-route.md), so this is a finite family of at most $D_N=2^{N/2-1}$ matrices almost surely. An independent Haar $R\in SO(N)$ can be implemented by a parity-preserving spin unitary. The quartic Gaussian Hamiltonian is invariant in law under this transformation, while the covariance family becomes $R\mathcal C_NR^T$. Thus one may condition on the entire original Hamiltonian and add this independent random orientation.

For any fixed real antisymmetric $\Gamma$ with $\|\Gamma\|_{\mathrm{op}}\leq L$, let $u,v$ be the first two rows of $R$. Conditional on $u$, $v$ is uniform on the unit sphere in $u^\perp$, and $\Gamma u\perp u$. Sphere-coordinate moments therefore give

$$
\Pr_R\!\left[|u^T\Gamma v|>t\right]
\leq2\exp\!\left[-\frac{(N-1)t^2}{2L^2}\right].
\tag{1}
$$

For completeness, a coordinate $Y$ of a uniform sphere point in dimension $d$ has $\mathbb EY^{2p}=(2p-1)!!/[d(d+2)\cdots(d+2p-2)]$. The resulting moment-generating function is at most $\exp(s^2/(2d))$, and Chernoff's bound proves (1) with $d=N-1$. Also

$$
\mathbb E_R|u^T\Gamma v|^2
=\frac{\|\Gamma\|_F^2}{N(N-1)}.
\tag{2}
$$

The second moment (2) controls each eigenstate separately; an exponential maximum requires more information.

## Subexponential covariance entropy is sufficient

Let $\mathcal N(\mathcal C_N,\delta)$ be the minimum size of a $\delta$-net of $\mathcal C_N$ in operator norm, with centers selected from the family. Suppose that for every fixed $\delta>0$,

$$
\frac1N\log\bigl(1+\mathcal N(\mathcal C_N,\delta)\bigr)
\xrightarrow{\Pr}0.
\tag{3}
$$

Then the one-mode strong ETH conclusion follows, provided the central band is nonempty with probability tending to one.

Indeed, condition on $\mathcal C_N$ and choose a $\delta$-net of size $M_N$. A unit-vector bilinear form changes by at most $\delta$ when its matrix changes by that operator-norm amount. Since every center is a contraction, (1) gives

$$
\Pr_R\!\left[
\max_{\Gamma\in\mathcal C_N}|(R\Gamma R^T)_{12}|>\varepsilon
\ \middle|\ \mathcal C_N\right]
\leq2M_N\exp\!\left[-\frac{N-1}{2}(\varepsilon-\delta)^2\right]
\tag{4}
$$

for $0<\delta<\varepsilon$. Take $\delta=\varepsilon/2$ and use (3), then remove the conditioning and use rotational invariance. This proves the assertion.

Condition (3) is strictly weaker than $\max_\psi\|\Gamma(\psi)\|_{\mathrm{op}}\to0$: a subexponential family of matrices of operator norm one, or exponentially many matrices clustered into subexponentially many operator-norm balls, is permitted. No such covariance-entropy estimate is presently established here for quartic SYK.

A simpler sufficient condition is that for every fixed $\delta>0$ the number

$$
K_N(\delta)=\#\{\psi\text{ in the selected eigenbasis}:\|\Gamma(\psi)\|_{\mathrm{op}}>\delta\}
$$

satisfies $N^{-1}\log(1+K_N(\delta))\to0$ in probability. The remaining covariance matrices lie in one ball of radius $\delta$ about zero, while each exceptional matrix can be covered separately. This permits subexponentially many strongly polarized eigenstates in their own optimized fermionic modes.

## Rank two already defeats a Frobenius-only union bound

Take the rank-two antisymmetric matrix $J_2\oplus0$, where $J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Its operator norm is one and its squared Frobenius norm is two. For fixed $0<\varepsilon<1$,

$$
\lim_{N\to\infty}\frac1N
\log\Pr_R\!\left[
|(R(J_2\oplus0)R^T)_{12}|>\varepsilon
\right]
=\log(1-\varepsilon).
\tag{5}
$$

Here is an elementary derivation. With the frame $u,v$ above, set $X=u_1v_2-u_2v_1$. Conditional on $u$, $X=rY$, where $r^2=u_1^2+u_2^2$ and $Y$ is a coordinate of a uniform sphere point in dimension $N-1$, independently of $r$. Therefore

$$
r^2\sim\operatorname{Beta}\!\left(1,\frac{N-2}{2}\right),
\qquad
Y^2\sim\operatorname{Beta}\!\left(\frac12,\frac{N-2}{2}\right).
$$

Writing their values as $x,y$, the joint density is a polynomial-in-$N$ prefactor times

$$
y^{-1/2}[(1-x)(1-y)]^{(N-4)/2}.
$$

On $xy\geq\varepsilon^2$, the arithmetic–geometric mean inequality gives $(1-x)(1-y)\leq(1-\varepsilon)^2$. This proves the exponential upper rate in (5). A small rectangle with $x,y$ just above $\varepsilon$ proves the matching lower rate, followed by letting the rectangle approach $(\varepsilon,\varepsilon)$.

The rate $-\log(1-\varepsilon)$ tends to zero as $\varepsilon\downarrow0$. It therefore cannot absorb a union over $D_N=\exp((\log2)N/2+O(1))$ states for every fixed $\varepsilon>0$, despite the strongest possible nonzero rank bound and the uniform estimate $\|\Gamma\|_F^2=2=o(N)$. A condition on the number or geometry of distinct polarization directions is essential for this strategy.

## Frobenius obstruction can occur in an actual eigenbasis

The preceding failure is not merely an artifact of optimizing over matrices that cannot be state covariances. The following auxiliary construction shows the limitation of an argument using only spin-rotation invariance and a uniform subextensive Frobenius bound. It is **not** a quartic SYK ensemble.

For sufficiently large $N=8k+2$ one can construct a simple-spectrum, parity-preserving Hamiltonian $H_N^0$ and then conjugate it by an independent Haar spin rotation so that:

* Every positive-parity eigenstate has $\|\Gamma\|_F^2\leq2+o(1)$, uniformly.
* All the eigenvalues can be placed inside $[-1,1]$.
* For every fixed $\varepsilon<1-2^{-1/2}$, the maximum one-mode eigenstate discrepancy exceeds $\varepsilon$ with probability tending to one.

The rotated ensemble has spin-rotation invariance and an actual orthonormal eigenbasis with these properties. The construction uses unrestricted even operators, so it gives no counterexample to fixed-degree quartic interactions.

### Construction

Write $D=D_N$ and $K=\lfloor D/N^4\rfloor$. Choose $K$ oriented two-planes, represented by rank-two antisymmetric matrices $T_j=u_jv_j^T-v_ju_j^T$. The associated bilinear involution is $B_j=i\gamma(u_j)\gamma(v_j)$, and its $+1$ projector $P_j=(I+B_j)/2$ has rank $D/2$ in positive parity. The normalized state $2P_j/D$ has covariance exactly $T_j$: this follows from orthogonality of the bilinear Clifford monomials in the sector trace.

Choose vectors successively, taking $\psi_j$ from

$$
S_j=\operatorname{ran}P_j\cap\operatorname{span}\{\psi_1,\ldots,\psi_{j-1}\}^{\perp}.
$$

Its dimension is at least $D/2-K$. The normalized projector onto $S_j$ differs from $2P_j/D$ in each norm-one observable expectation by $O(K/D)=O(N^{-4})$: deleting at most $K$ dimensions changes its normalized trace by at most twice the deleted fraction divided by the surviving fraction. A Haar vector in $S_j$ differs from this normalized-projector expectation by at most $N^{-4}$ for every bilinear observable, simultaneously for all $j$, with probability tending to one. Indeed each failure probability is bounded by $C\exp(-cD/N^8)$, whereas there are only $O(DN^2)$ events. Thus

$$
\|\Gamma(\psi_j)-T_j\|_F=O(N^{-3})
\qquad(1\leq j\leq K).
$$

Complete these vectors with a Haar orthonormal basis of their orthogonal complement. The normalized projector onto that complement has every bilinear expectation $O(K/D)=O(N^{-4})$, because the full-sector trace is zero. The same concentration and union bound show that every completing vector has covariance Frobenius norm $O(N^{-3})$. Hence an orthonormal basis with the asserted uniform Frobenius bound exists for any prescribed collection of planes.

The concentration estimate used here follows directly by writing a Haar vector as $g/\|g\|$ with independent complex Gaussian coordinates. After diagonalizing the compressed observable, its centered quadratic form is a sum of centered independent exponential variables with bounded coefficients. The elementary exponential moment bound gives tail $C\exp(-cdt^2)$ in dimension $d$ for $0<t<1$; the denominator obeys the same type of concentration. Independence between the chosen basis vectors is unnecessary for the union bound.

Finally take the prescribed planes independently Haar. For any fixed external rotation $R$, the $K$ variables $|(RT_jR^T)_{12}|$ are independent with tail probability from (5). Since

$$
\frac1N\log K\longrightarrow\frac{\log2}{2},
$$

their maximum exceeds any fixed $\varepsilon<1-2^{-1/2}$ with probability tending to one. Averaging over the plane collection shows there is a deterministic collection with the same high-probability property under the external Haar rotation. A diagonal choice over an increasing sequence of thresholds approaching $1-2^{-1/2}$ gives one deterministic sequence of collections valid for every fixed smaller threshold. The $O(N^{-3})$ covariance approximation does not affect any strict threshold below this value. Give the resulting orthonormal basis arbitrary distinct eigenvalues in $[-1,1]$ to define $H_N^0$ on positive parity, and extend it arbitrarily on negative parity. This completes the countermodel.

## Why the quadratic control fails the sufficient criterion

In the free model the covariance matrices in the normal-mode basis are

$$
\Gamma_s=\bigoplus_{j=1}^{N/2}s_jJ_2.
$$

They have operator norm one, squared Frobenius norm $N$, and mutual operator-norm distance exactly two whenever the occupation signs differ. A net of radius less than one therefore needs one center for every selected occupation state. The central band contains exponentially many such states: conditional on the singular values, the sign-sum central limit theorem applies because the largest normalized coefficient tends to zero, and restricting the product of signs to a prescribed parity does not change the limiting Gaussian law. Its covariance entropy is consequently of order $N$, not $o(N)$.

The [sharp quadratic control](obstruction-route.md) proves the stronger direct statement $\Delta_{N,1}^{(2)}\to1/2$ in probability. The entropy obstruction identifies the geometric reason that a common random orientation cannot suppress every occupation-sign choice. For quartic SYK, the useful unresolved question is whether interacting eigenstates force the covariance family to collapse in operator norm or in the weaker entropy sense (3).
