# Lower Gaussian chaos of the odd-current square

Status: the Gaussian chaoses zero, two, and four of $V_8^2$ have full-space operator $L^p$ norm $O_p(L^{-2})$ for every fixed finite $p$. This gains a full power over the available $O(L^{-1})$ bound for the entire positive square. The proof uses its Gaussian derivative frame and does not compress an internal Clifford projection to an energy. The remaining problem is the sixth Gaussian chaos. This derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The [odd-current note](odd-transfer-current.md) fixes

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad M=\binom L4,\qquad
d_i=\partial_iG,\qquad H_{ij}=\partial_jd_i,
$$

and

$$
V=V_8=-2\mathsf P_8\sum_{i,j}d_iH_{ij}d_j.
\tag{1}
$$

Here $V$ is Hermitian, has Clifford degree eight, and is pure third Gaussian chaos. The symbols $\partial_i$ in (1) are exterior derivatives; below $\partial_{g_I}$ denotes an ordinary Gaussian-coordinate derivative. Clifford degree projection is $\mathsf P_s$, and Gaussian chaos projection is $\Pi_k$.

## Statement

For every fixed $1\le p<\infty$,

$$
\boxed{\quad
\left\|\sum_{|I|=4}(\partial_{g_I}V)^2\right\|_{L^p(\mathrm{op})}
=O_p(L^{-2}),
\qquad
\|\Pi_k(V^2)\|_{L^p(\mathrm{op})}=O_p(L^{-2})
\quad(k=0,2,4).
\quad}
\tag{2}
$$

In particular,

$$
\boxed{\quad
\|V^2-\Pi_6(V^2)\|_{L^p(\mathrm{op})}=O_p(L^{-2}).
\quad}
\tag{3}
$$

All these estimates hold on the full spin space. They therefore remain valid under every random source compression, including broad coherent bands and exact eigenspaces, without a union bound.

## Sparse derivative frame

The existing derivative estimates give

$$
\|d_{\mathrm{col}}\|_{L^q}=O_q(1),\qquad
\|H\|_{L^q}=O_q(L^{-1/2})
\tag{4}
$$

for every fixed finite $q$. Fixed Clifford degree projections are completely bounded on bounded-degree polynomials, including rectangular columns, with constants independent of $L$; see [fourth-chaos-operator.md](fourth-chaos-operator.md).

Set

$$
b_i=\mathsf P_5\sum_jH_{ij}d_j.
$$

Then

$$
\|b_{\mathrm{col}}\|_{L^q}
\le C\|H\|_{L^{2q}}\|d_{\mathrm{col}}\|_{L^{2q}}
=O_q(L^{-1/2}).
\tag{5}
$$

Every $b_i$ is Hermitian: its coefficients are real and its Clifford degree is five. Consequently its row and column norms agree. At top Clifford degree, a degree-two factor commutes with a degree-three factor. Using $H_{ij}=-H_{ji}$ therefore also gives

$$
\mathsf P_5\sum_i d_iH_{ij}=-b_j.
\tag{6}
$$

Differentiate (1) at the first endpoint, middle vertex, and second endpoint. Write the three resulting coefficient columns, before the common factor $-2$, as $A_I^{\ell}$, $A_I^m$, and $A_I^r$. Each derivative of $d_i$ vanishes unless $i\in I$, and otherwise is a signed $M^{-1/2}$ times the degree-three Clifford monomial on $I\setminus\{i\}$. The highest-degree projection in (1) consequently gives

$$
A_I^{\ell}
=M^{-1/2}\mathsf P_8
\sum_{i\in I}\pm\Gamma_{I\setminus\{i\}}b_i.
\tag{7}
$$

There are four summands. For arbitrary operator factors $B_i$, finite-term Cauchy–Schwarz and unitarity of the Clifford monomials imply

$$
\sum_I\left(\sum_{i\in I}\pm\Gamma_{I\setminus\{i\}}B_i\right)^\dagger
\left(\sum_{i\in I}\pm\Gamma_{I\setminus\{i\}}B_i\right)
\le4\binom{L-1}{3}\sum_iB_i^\dagger B_i.
\tag{8}
$$

Complete boundedness of $\mathsf P_8$ on this coefficient column then yields

$$
\left\|\sum_I(A_I^{\ell})^\dagger A_I^{\ell}\right\|
\le \frac{CL^3}{M}\|b_{\mathrm{col}}\|^2.
\tag{9}
$$

For the right endpoint, move its degree-three Clifford monomial to the left only inside $\mathsf P_8$. The sign is fixed because the remaining total degree is five. Equation (6) reduces the remaining coefficient to $\pm b_j$. Thus (9) holds for $A^r$ as well. This step estimates an actual column and does not replace it by an uncontrolled transpose.

For the middle vertex, the derivative of $H_{ij}$ vanishes unless distinct $i,j\in I$, and otherwise is a signed $M^{-1/2}$ degree-two Clifford monomial on $I\setminus\{i,j\}$. Its degree-two factor can be moved to the left inside $\mathsf P_8$, so

$$
A_I^m
=M^{-1/2}\mathsf P_8
\sum_{\substack{i,j\in I\\i\ne j}}
\pm\Gamma_{I\setminus\{i,j\}}d_id_j.
\tag{10}
$$

The twelve-term Cauchy–Schwarz bound and summation over quartets containing the ordered pair give

$$
\left\|\sum_I(A_I^m)^\dagger A_I^m\right\|
\le\frac{CL^2}{M}
\left\|\sum_{i,j}(d_id_j)^\dagger(d_id_j)\right\|
\le\frac{CL^2}{M}\|d_{\mathrm{col}}\|^4.
\tag{11}
$$

The last inequality follows by summing $i$ first:
$\sum_{i,j}d_j^\dagger d_i^\dagger d_id_j\le\|\sum_i d_i^\dagger d_i\|\sum_jd_j^\dagger d_j$.
Terms with repeated numerical labels may be retained; the alternating tensors already make the invalid assignments zero.

Since $\partial_{g_I}V=-2(A_I^{\ell}+A_I^m+A_I^r)$ is Hermitian, (9)–(11), finite-sum Cauchy–Schwarz, and Hölder give the deterministic frame bound

$$
\left\|\sum_I(\partial_{g_I}V)^2\right\|
\le\frac C M
\left(L^3\|b_{\mathrm{col}}\|^2+L^2\|d_{\mathrm{col}}\|^4\right)
=O_{L^p}(L^{-2}).
\tag{12}
$$

No Gaussian matrix-series inequality is applied here. In particular there is no logarithm of the spin dimension, which would lose the power gained by the coefficient frame.

## Exact Gaussian product identity

Let $\mathcal N_g=-\Delta_g+\sum_Ig_I\partial_{g_I}$ be the Gaussian number operator. It has eigenvalue $k$ on $\Pi_k$. Since $V$ is pure third chaos, $\mathcal N_gV=3V$. The operator-valued product rule is exact in the written order:

$$
\mathcal N_g(V^2)
=(\mathcal N_gV)V+V(\mathcal N_gV)
-2\sum_I(\partial_{g_I}V)(\partial_{g_I}V).
$$

Writing $\mathcal D=\sum_I(\partial_{g_I}V)^2$ gives

$$
\boxed{\qquad
\Pi_k\mathcal D=(3-k/2)\Pi_k(V^2),\qquad k=0,2,4,6.
\qquad}
\tag{13}
$$

The left side vanishes at $k=6$, since every Gaussian derivative of $V$ has degree two. For $k=0,2,4$, its multiplier is respectively $3,2,1$. Fixed-chaos projection is bounded on operator-valued $L^p$ for polynomials of bounded Gaussian degree, by the Ornstein–Uhlenbeck/Vandermonde argument used in [fourth-chaos-operator.md](fourth-chaos-operator.md). Applying it to (12) proves (2) and (3).

The target $\sup_{|E|\le R}\|\sqrt L\,VP_E\|\to0$ is therefore unchanged if its positive square is replaced by $\Pi_6(V^2)$, up to $O_{L^p}(L^{-1})$ after scaling by $L$. This reduction retains the full column $VP_E$; it gives no estimate by itself for the remaining sixth-chaos compression.
