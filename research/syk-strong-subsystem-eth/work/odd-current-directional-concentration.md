# Directional concentration of the odd current

Status: the odd current has a stronger derivative bound in each coefficient direction than the norm obtained from its summed Gaussian derivative frame. This gives tails at speed $L^3$ for a fixed source column, outside a common event of probability $e^{-cL^2}$. In particular every coefficient-independent family of $e^{CL}$ source vectors has all current columns of order $L^{-1}$ with exponentially high probability. A coherent version holds on coefficient-independent subspaces of dimension $o(L^2)$. None of these source objects may be selected from the realized Hamiltonian without an additional argument. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Use

$$
G(g)=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad H_{ij}(g)=\partial_j\partial_iG(g),
\qquad d_i(g)=\partial_iG(g),
\qquad M=\binom L4,
$$

and the Hermitian odd current

$$
V(g)=V_8(g)=-2\mathsf P_8\bigl(d(g)_{\rm row}H(g)d(g)_{\rm col}\bigr).
\tag{1}
$$

The physical exterior derivatives in this notation are distinct from differentiation along a real Gaussian coefficient direction $h\in\mathbb R^M$.

## Coefficient-direction derivative

For every deterministic coefficient vector $g$ and direction $h$,

$$
\boxed{
\|\partial_hV(g)\|
\le C L^{-1/2}\|H(g)\|^2\|h\|_2.
}
\tag{2}
$$

Here $\partial_hV(g)=\left.\frac d{ds}V(g+sh)\right|_{s=0}$. Constants are independent of $L,g,h$. The [growing-moment proof](odd-current-gaussian-moment.md) gives the deterministic Hessian estimate

$$
\|H(h)\|\le\sqrt{\frac{6L}{M}}\,\|h\|_2
\le C L^{-3/2}\|h\|_2.
\tag{3}
$$

It follows by applying the scalar quadratic Clifford bound to each Hessian entry and then using the Frobenius norm of the matrix of entry norms. The same proof applies to every direction $h$, not just Gaussian coefficients. The exterior Euler identity gives

$$
\|d(g)_{\rm col}\|=\|d(g)_{\rm row}\|
\le\frac{\sqrt L}{3}\|H(g)\|,
\tag{4}
$$

and likewise for $d(h)$. Row and column norms agree since every $d_i$ is anti-Hermitian.

Differentiate the three factors in (1). Complete boundedness of the fixed Clifford projection and actual row-block-column multiplication give

$$
\begin{aligned}
\|\partial_hV(g)\|
\le C\bigl(&\|d(h)\|\|H(g)\|\|d(g)\|
+\|d(g)\|^2\|H(h)\|\bigr)\\
\le{}&CL\|H(h)\|\|H(g)\|^2.
\end{aligned}
$$

Substituting (3) proves (2). This estimates a single direction in Euclidean coefficient space. It is stronger than the direct bound $\|\partial_hV\|\le\|\sum_I(\partial_{g_I}V)^2\|^{1/2}\|h\|_2$, whose known typical scale is $L^{-1}$.

## A common convex event

There are fixed $C_H,c_H>0$ such that the closed convex set

$$
\mathcal K_L=\{g:\|H(g)\|\le C_H/\sqrt L\}
$$

satisfies

$$
\boxed{
\mathbb P(g\notin\mathcal K_L)\le2e^{-c_HL^2}.
}
\tag{5}
$$

Indeed the supplied Jacobian event bounds a median of $\|H(g)\|$ by $C/\sqrt L$. Equation (3) is its Euclidean Lipschitz bound, of order $L^{-3/2}$. Gaussian Lipschitz concentration at a fixed larger multiple of that median proves (5). This is the same concentration mechanism used for growing Hessian moments, with its tail scale now explicit.

For $g,h\in\mathcal K_L$, integrate (2) on their line segment, which stays inside $\mathcal K_L$. This yields the operator-valued Lipschitz estimate

$$
\boxed{
\|V(g)-V(h)\|\le C L^{-3/2}\|g-h\|_2,
\qquad g,h\in\mathcal K_L.
}
\tag{6}
$$

The good set and its probability are common to every source vector below.

## Fixed column and finite family

Let $v$ be a coefficient-independent unit vector in the spin space. There are absolute positive constants $c,C$ such that, for every $t\ge0$ and all sufficiently large even $L$,

$$
\boxed{
\mathbb P\left\{\|Vv\|>2\sqrt{t_L}+t\right\}
\le2e^{-cL^3t^2}+2e^{-cL^2},
\qquad t_L=\mathbb E\tau V^2=O(L^{-2}).
}
\tag{7}
$$

To prove it, the scalar function $f_v(g)=\|V(g)v\|$ is $CL^{-3/2}$-Lipschitz on $\mathcal K_L$. Its nonnegative McShane extension to all coefficient space has the same Lipschitz constant and agrees with $f_v$ on that set. The [exact covariance](odd-current-trace.md) gives

$$
\mathbb E f_v^2=\langle v,\mathbb EV^2v\rangle=t_L.
$$

Markov's inequality makes $\mathbb P\{f_v\le2\sqrt{t_L}\}\ge3/4$. Intersecting with (5) shows that a median of the extension is at most $2\sqrt{t_L}$ for sufficiently large $L$. Gaussian concentration of that extension proves (7), with the common exceptional set in (5) added once.

More generally, for any deterministic family $v_1,\ldots,v_N$ of unit vectors,

$$
\boxed{
\mathbb P\left\{\max_{1\le j\le N}\|Vv_j\|>2\sqrt{t_L}+t\right\}
\le2N e^{-cL^3t^2}+2e^{-cL^2}.
}
\tag{8}
$$

Only the first concentration term incurs the union bound; (5) is one event shared by every extension. Orthogonality of the vectors is unnecessary. A random family independent of the coefficients satisfies the same bound by conditioning on that family.

For example, for each fixed $s<\infty$ and $N\le e^{sL}$, there are constants depending on $s$ such that

$$
\mathbb P\left\{\max_j\|Vv_j\|>C_s/L\right\}
\le C_s e^{-c_sL}.
\tag{9}
$$

Thus all columns in any fixed energy basis of an independent Hamiltonian satisfy $L\|Vv_j\|^2=O(L^{-1})$ simultaneously. This example does not apply to the energy basis of $G(g)$ itself.

## Coherent subspace version

Let $S$ be a fixed complex subspace of dimension $r$, and let $P_S$ be its orthogonal projector. A $1/2$-net of its unit sphere has at most $5^{2r}$ points, and $\|VP_S\|$ is at most twice the maximum column norm on that net. Equation (8) therefore yields, for every $u\ge1$,

$$
\boxed{
\mathbb P\left\{
\|VP_S\|>C\left(L^{-1}+\frac{\sqrt{r+u}}{L^{3/2}}\right)
\right\}
\le2e^{-u}+2e^{-cL^2}.
}
\tag{10}
$$

Constants absorb the fixed net size. The same statement holds for an independent random subspace. Taking $r=o(L^2)$ and choosing $u\to\infty$ with $u=o(L^2)$ proves

$$
\sqrt L\,\|VP_S\|\longrightarrow0
\quad\text{in probability}.
\tag{11}
$$

For a deterministic family of subspaces, replace $r$ in (10) by the largest dimension plus the logarithm of their number, up to an absolute constant. This is a coherent source statement, but its source choice remains independent of the quartic coefficients.

## Adaptive spectral response remains

The exact-source target has a projector $P_E(g)$ depending on the same coefficients as $V(g)$. Neither (7) nor (10) can be conditioned on that projector: conditioning changes the Gaussian law used in their proof.

The missing term is already visible locally at a simple eigenvalue. For a smooth normalized eigenvector $\psi_j(g)$ and $a_j=\langle\psi_j,V^2\psi_j\rangle$, write $R_j=(E_j-G)^{-1}(I-P_j)$. In a coefficient direction $h$, put $G_h=\partial_hG$. Differentiation gives

$$
\partial_h a_j
=2\operatorname{Re}\langle V\psi_j,(\partial_hV)\psi_j\rangle
+2\operatorname{Re}\langle V^2\psi_j,R_jG_h\psi_j\rangle.
\tag{12}
$$

The first term enjoys (2); the second retains the reduced resolvent and is not bounded by (6). Small spectral gaps prevent a uniform Lipschitz extension argument for the actual exact-source columns. The correlated resolvent and dephasing identities in the companion work retain this response explicitly.

The new theorem therefore separates two issues quantitatively: coefficient-independent columns are uniformly small even for families as large as an entire fixed spin basis, while the desired central eigenspace columns still require control of their adaptive spectral response. No conclusion about $\sup_E\sqrt L\|VP_E(g)\|$ or strong subsystem ETH is inferred.
