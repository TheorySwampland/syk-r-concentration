# Quantitative convergence of the transfer measure

Date: 2026-11-15. Status: a uniform moment estimate and an explicit finite-\(N\) convergence rate, pending independent review. The resulting logarithmic rate is much too weak to identify mean-spacing transition weights.

## Result

Use the fixed-grade annealed transfer measures \(\mu_{N,p}\) and their limits \(\mu_p\) from [Liouvillian limit](liouvillian-limit.md), with fixed \(p\ge1\). Their transfer variable is \(\sqrt N(\lambda_j-\lambda_i)\). Let \(F_{N,p},F_p\) be their distribution functions.

For all sufficiently large \(N\), with constants depending only on the fixed grade,
\[
\boxed{\qquad
\sup_x|F_{N,p}(x)-F_p(x)|
\le C_p(\log\log N)^{-1/2}.
\qquad}
\tag{1}
\]
Consequently, for every \(r>0\),
\[
\boxed{\qquad
\sup_x\mu_{N,p}([x-r,x+r])
\le \sqrt r+C_p(\log\log N)^{-1/2}.
\qquad}
\tag{2}
\]
The right side may be replaced by its minimum with one.

There is also a growing-time statement. Put
\[
\phi_{N,p}(t)=\int e^{itx}\mu_{N,p}(dx),
\qquad
\phi_p(t)=f(t)^p.
\]
For some \(c_p,c'_p>0\), with \(T_N=c_p\log\log N\),
\[
\sup_{|t|\le T_N}|\phi_{N,p}(t)-\phi_p(t)|
\le C_p e^{-c'_p\sqrt{\log N}}.
\tag{3}
\]
These are times for the scaled Liouvillian \(\sqrt N\,\operatorname{ad}_H\), corresponding to Hamiltonian times of order \(\sqrt N\log\log N\).

The proof controls all finite moment orders uniformly in \(N\), then propagates a small-time estimate through a fixed analytic strip. It uses the square-root interval bound for the limit from [Liouvillian regularity](liouvillian-regularity.md). It does not assume a density for that limit.

## Uniform moment bound

Write
\[
m_{N,p,2n}=\int x^{2n}\mu_{N,p}(dx),\qquad
m_{p,2n}=\int x^{2n}\mu_p(dx).
\]
For \(n\ge1\), \(N\ge\max(10,p)\), and \(K=p+3n\),
\[
\boxed{\qquad
0\le m_{N,p,2n},\,m_{p,2n}
\le [32nK]^n.
\qquad}
\tag{4}
\]

Fix one Wick pairing of the \(2n\) commutator positions. Assign its quartic labels in order of their first appearances. In a nonzero commutator, the chosen quartic must intersect the current Clifford support in odd size. It therefore contains at least one current index.

After \(j\) assigned pairs, the union of all known indices has size at most \(p+3j\). This remains true if different pairs receive the same physical label: such a repetition adds no new index. Second occurrences introduce no index. The current support is contained in this union.

For any support \(U\), a union bound gives
\[
\#\{A:|A|=4,\ |A\cap U|\text{ odd}\}
\le |U|\binom{N-1}{3}
=\frac{4|U|M}{N}.
\tag{5}
\]
Thus there are at most \(4KM/N\) label choices at every first occurrence. The coefficient and commutator normalization is \((4N/M)^n\). Each normalized Clifford trace has absolute value at most one. Summing over the \((2n-1)!!\) pairings bounds the moment by
\[
(2n-1)!!(16K)^n\le[32nK]^n.
\]
The same bound holds for the limiting moment by the leading-recipe formula. This proves (4) without a restriction that \(n\) remain small relative to \(N\).

## Uniform error in the fixed-order counting formula

The fixed-order \(O_{p,n}(N^{-1})\) error can be made explicit:
\[
\boxed{\qquad
|m_{N,p,2n}-m_{p,2n}|
\le \frac{7nK}{N}[32nK]^n.
\qquad}
\tag{6}
\]
This bound can be large when \(n\) grows; its role is to sum the Taylor series at a fixed small time.

Call a first occurrence bad if its quartic has at least two indices in the union already known. This includes assigning a physical quartic label previously used by another Wick pair. At such a step, the number of choices is at most
\[
\binom K2\binom{N-2}{2}
\le \frac{8K^2M}{N^2}
\qquad(N\ge10).
\tag{7}
\]
Every nonzero assignment that is not a fresh-three-index recipe has a bad first occurrence. Union-bounding over the \(n\) possible first occurrences, and using (5) for the other choices, bounds their total normalized absolute contribution by
\[
(2n-1)!!\,
n\,\frac{32K^2}{N}(16K)^{n-1}
=\frac{2nK}{N}(2n-1)!!(16K)^n.
\tag{8}
\]

For the good assignments, the exact coefficient of the limiting recipe count \(C_{p,n}\) is
\[
P_{N,p,n}
=\left(\frac{4N}{M}\right)^n
\prod_{j=0}^{n-1}\binom{N-p-3j}{3},
\tag{9}
\]
where the product is zero if a fresh triple cannot be chosen. Each factor, after division by \(16\), lies in \([0,1]\). With \(q=p+3j\), that factor, when nonzero, is
\[
\frac{(N-q)(N-q-1)(N-q-2)}
{(N-1)(N-2)(N-3)}.
\]
Its difference from one is at most \(5q/N\). The same bound is valid when the factor is zero. The product inequality \(1-\prod(1-u_j)\le\sum u_j\) therefore gives
\[
|P_{N,p,n}-16^n|
\le\frac{5nK}{N}16^n.
\tag{10}
\]
Using \(|C_{p,n}|\le(2n-1)!!K^n\), (8) and (10) prove (6).

All multiplicities from coincident Gaussian labels are already included by summing Wick pairings before this count. No assumption of distinct labels is made in the error bound.

## A common analytic strip and a small-time estimate

Let \(b_p=\sqrt{32(p+3)}\). Since \(K\le(p+3)n\), (4) gives
\[
m_{N,p,2n},\,m_{p,2n}\le(b_pn)^{2n}.
\]
For each integer \(k\ge1\), Cauchy–Schwarz then bounds the absolute \(k\)-th moment by \((b_pk)^k\). The elementary estimate \(k!\ge(k/e)^k\) yields, with
\[
h_p=\frac1{2eb_p},
\]
the uniform exponential bound
\[
\int e^{h_p|x|}\,\mu_{N,p}(dx)\le2,
\qquad
\int e^{h_p|x|}\,\mu_p(dx)\le2.
\tag{11}
\]
Thus \(\phi_{N,p}\) and \(\phi_p\) are holomorphic in \(|\operatorname{Im}t|<h_p\), with absolute value at most two on the closed strip of that width.

Their odd moments vanish. Dividing (6) by \((2n)!\) and summing the even Taylor series shows, for a fixed sufficiently small \(r_p>0\),
\[
|\phi_{N,p}(t)-\phi_p(t)|
\le \frac{A_p}{N}|t|^2,
\qquad |t|\le r_p.
\tag{12}
\]
For example, \(r_p=h_p/8\) is more than sufficient. Indeed each summand is bounded by a constant times
\[
\frac{n^2}{N}
\left(\frac{eb_p|t|}{2}\right)^{2n},
\]
which is a convergent geometric series with polynomial coefficients on that disk.

## Propagation along the real axis

Write \(g_N=\phi_{N,p}-\phi_p\), and take \(r=r_p=h_p/8\). Every disk of radius \(4r\) centered on the real axis lies strictly inside the common strip, and \(|g_N|\le4\) there.

Suppose \(|g_N|\le\delta\) on a disk of radius \(r\) centered at a real point. Hadamard's three-circle inequality, as stated in [McMullen's complex-analysis notes, item 19](https://abel.math.harvard.edu/~ctm/home/text/class/harvard/213a/06/html/home/course/course.pdf), at radii \(r,2r,4r\), gives
\[
\sup_{|z-z_0|\le2r}|g_N(z)|\le\sqrt{4\delta}.
\]
The disk of radius \(r\) centered at \(z_0+r\) is contained in that middle disk. Iterating from (12) therefore yields
\[
\sup_{|t|\le T}|g_N(t)|
\le
4\left(\frac{A'_p}{4N}\right)^{2^{-\lceil T/r\rceil}}
\tag{13}
\]
for sufficiently large \(N\); the same argument applies in the negative direction.

Choose
\[
T_N=\frac{r}{2\log2}\log\log N.
\]
Then the exponent \(2^{-\lceil T_N/r\rceil}\) is at least a fixed positive multiple of \((\log N)^{-1/2}\). Equation (13) proves (3).

The loss from analytic continuation is explicit. The argument does not furnish uniform approximation at polynomially growing scaled times.

## Fourier smoothing with a Hölder limiting law

Here is the smoothing step without assuming a bounded limiting density. Let \(F,G\) be distribution functions of probability measures with finite first moments, and suppose the measure of \(G\) has interval concentration \(Q_G(a)\), where \(a\) denotes interval length. Put \(d=\sup|F-G|\).

Use the positive probability kernel
\[
k(x)=\frac{1-\cos x}{\pi x^2},\qquad
k_T(x)=Tk(Tx).
\]
Its Fourier transform is \((1-|t|/T)_+\). Choose a fixed \(L\) so that \(\int_{|x|>L}k(x)\,dx\le1/4\).

If \(F(x)-G(x)\) is near its positive maximum \(d\), monotonicity gives
\[
F(y)-G(y)\ge d-Q_G(2L/T)
\quad\text{for }x\le y\le x+2L/T.
\]
Average around the midpoint using \(k_T\). The mass outside this interval is at most \(1/4\), where the difference is bounded below by \(-d\). A negative maximum is handled by the interval to its left. Consequently
\[
d\le C\left[
\|(F-G)*k_T\|_\infty+Q_G(2L/T)
\right].
\]
Since \(F-G\) is integrable, Fourier inversion gives
\[
\boxed{\qquad
d\le C\int_0^T
\frac{|\phi_F(t)-\phi_G(t)|}{t}\,dt
+C Q_G(2L/T).
\qquad}
\tag{14}
\]

Apply this to \(F_{N,p},F_p\). The limiting interval bound gives \(Q_G(2L/T)\le\sqrt{L/T}\). On \([0,r]\), use (12); on \([r,T_N]\), use (3). Hence
\[
d_{N,p}\le
C_pN^{-1}
+C_p e^{-c'_p\sqrt{\log N}}\log(T_N/r)
+C_p T_N^{-1/2}.
\]
This proves (1), and (2) follows by comparing the two endpoints of an interval.

## Consequence for transition weight and return amplitude

For every positive sequence \(\varepsilon_N\),
\[
\mathbb E\frac1L\sum_{i,j}
|\langle u_i,\Gamma_Su_j\rangle|^2
\mathbf1_{\{|\lambda_i-\lambda_j|\le\varepsilon_N\}}
\le
N^{1/4}\sqrt{\varepsilon_N}
+C_p(\log\log N)^{-1/2}.
\tag{15}
\]
For \(p=4\), this also holds for the averaged quartic transition matrix \(T\).

Combining (3) with the limiting averaged return bound gives
\[
\frac1{T_N}\int_0^{T_N}
|\phi_{N,p}(t)|^2\,dt
\le C_p(\log\log N)^{-1/2}.
\tag{16}
\]
This is an actual finite-\(N\) statement at a growing scaled-time window, rather than an interchange of a fixed-time limit with infinite time.

At a mean-spacing window, the error term in (15) is vastly larger than the expected transition weight. None of these bounds identifies microscopic mobility, the residual contact covariance, or the canonical central density. The adaptive \(W\) transfer measure also requires its own index-counting argument; the uniform constants above have only been proved for a deterministic fixed-grade monomial.
