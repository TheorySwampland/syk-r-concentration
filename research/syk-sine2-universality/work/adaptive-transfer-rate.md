# Quantitative adaptive transfer

Date: 2026-11-15. The entry and quantitative-transfer note were reread in full. This note makes the seeded Wick count uniform in order and supplies an explicit convergence rate for the actual normalized $W$ transfer measure. It uses the lower-tail bound for $X$ and Gaussian concentration, without a uniform inverse moment of $X/y$.

## Result

Let $\omega_N^W$ be the probability measure

\[
\omega_N^W
=\mathbb E\frac1{DX}\sum_{i,j}|W_{ij}|^2
\delta_{\sqrt N(\lambda_j-\lambda_i)},
\quad W=P_4(H^2)-\frac{\tau H^3}{R^2}H,
\quad X=\tau W^2.
\]

Write $F_N^W,F_4$ for its distribution function and that of the deterministic quartic limit $\mu_4$. Then

\[
\boxed{\qquad
\sup_x|F_N^W(x)-F_4(x)|
\le C(\log\log N)^{-1/2}
\qquad}
\tag{1}
\]

for all sufficiently large target $N$. Consequently, for every $\epsilon>0$,

\[
\boxed{\quad
\mathbb E\frac1{DX}\sum_{i,j}|W_{ij}|^2
\mathbf1_{|\lambda_i-\lambda_j|\le\epsilon}
\le N^{1/4}\sqrt\epsilon+C(\log\log N)^{-1/2}.
\quad}
\tag{2}
\]

The diagonal contribution is at most $C(\log\log N)^{-1/2}$. These are actual finite-$N$ estimates for the adaptive measure. Their logarithmic error is still far too large after exponential microscopic amplification.

## Uniform seeded moment bound

Use

\[
M=\binom N4,\qquad \ell=6\binom{N-4}{2},\qquad y=2\ell/M,
\]

and define, for $n\ge1$,

\[
Z_n=N^n\tau\bigl|\operatorname{ad}_H^n(B_4)\bigr|^2,
\quad \overline m_{N,2n}=\frac{\mathbb EZ_n}{y},
\quad L_n=6+3n,
\]

\[
\mathcal B_n=\frac12(2n+3)!!(16L_n)^n.
\tag{3}
\]

The exact seeded count gives, uniformly for $n\ge1$ and target $N\ge18$,

\[
\boxed{\quad
0\le\overline m_{N,2n},\ m_{4,2n}\le\mathcal B_n,
\qquad
|\overline m_{N,2n}-m_{4,2n}|
\le\frac{7nL_n}{N}\mathcal B_n,
\quad}
\tag{4}
\]

where $m_{4,2n}=16^nC_{4,n}$. In particular $\mathcal B_n\le Cn^2(Cn)^{2n}$.

### Assignment bound

Expand both quadratic copies of $B_4$ and the $2n$ commutator coefficients. There are $(2n+3)!!$ Wick pairings. Pairings internal to either seed vanish because its two quartic labels must intersect in size two and cannot be equal.

Assign the two right-seed labels first. There are $M\ell$ ordered choices and six known Majorana indices. Every other Wick-pair label must occur at a commutator position before it could first occur in the left seed; a left-only Wick pair has already been excluded. Assign each such label at its first commutator occurrence.

There are $n$ remaining Wick-pair labels. Every nonzero commutator label meets the active support, so each first occurrence adds at most three fresh indices. The union of known indices is bounded by $L_n$, including assignments in which different Wick pairs receive the same physical quartic. A union bound gives at most

\[
L_n\binom{N-1}{3}=\frac{4L_nM}{N}
\]

choices at each first occurrence. The trace has absolute value at most one and the $2n$ commutators contribute $4^n$. Therefore

\[
\overline m_{N,2n}
\le\frac{N^n}{yM^{n+2}}
(2n+3)!!\,M\ell\left(\frac{4L_nM}{N}\right)^n4^n
=\mathcal B_n.
\tag{5}
\]

No smallness condition on $n/N$ was used. The limiting moment bound follows from $|C_{4,n}|\le(2n-1)!!L_n^n$ and is smaller than the same right side.

### Uniform bound on the excluded assignments

Call a first occurrence bad when its quartic contains at least two already known indices. Its number of choices is at most

\[
\binom{L_n}{2}\binom{N-2}{2}
\le\frac{8L_n^2M}{N^2}.
\tag{6}
\]

This includes a repeated physical label assigned to a distinct Wick pair. Every mixed seed pairing has a bad first occurrence: if the seeds share one label, the extra left-seed label intersects that known label in two indices; if they share none, the later first occurrence of the two left-seed labels intersects the earlier one in two indices. This is the same exact constraint as in the fixed-order proof, now charged to (6).

Union-bound over the $n$ possible bad steps and use the ordinary assignment bound at the others. The normalized absolute contribution of all bad assignments is at most

\[
\frac{2nL_n}{N}\mathcal B_n.
\tag{7}
\]

All remaining assignments pair the two seeds directly, use distinct physical labels, and attach three fresh indices at each commutator first occurrence. Their exact coefficient is

\[
P_{N,n}C_{4,n},\qquad
P_{N,n}=\left(\frac{4N}{M}\right)^n
\prod_{j=0}^{n-1}\binom{N-6-3j}{3},
\tag{8}
\]

where an impossible fresh choice makes the product zero. After division by sixteen, the $j$th factor is $\binom{N-u}{3}/\binom{N-1}{3}$ with $u=6+3j$. Its deficit from one is at most $5u/N$, also when the factor is zero. Hence

\[
|P_{N,n}-16^n|\le\frac{5nL_n}{N}16^n.
\]

Since $16^n|C_{4,n}|\le\mathcal B_n$, this and (7) prove (4). Coincident Gaussian labels are already covered by Wick summation and the bad-step bound; no uncounted equality-pattern factor is introduced.

## Uniform control of random normalization

For $n\ge1$, radial subtraction cancels exactly from the numerator:

\[
\int x^{2n}\,\omega_N^W(dx)=\mathbb E(Z_n/X).
\tag{9}
\]

The polynomial $Z_n$ is nonnegative and has degree $2n+4$. Gaussian hypercontractivity at $L^3$, followed by interpolation with $L^1$, gives

\[
\|Z_n\|_2\le8^{n+2}\mathbb EZ_n
\le8^{n+2}y\mathcal B_n.
\tag{10}
\]

Explicitly, for degree $d$ one has $\|P\|_3\le2^{d/2}\|P\|_2$ and $\|P\|_2\le\|P\|_1^{1/4}\|P\|_3^{3/4}$, yielding $\|P\|_2\le8^{d/2}\|P\|_1$.

On $X\ge y/16$, use $\|X-y\|_2\le Cy/\sqrt M$ to obtain

\[
\mathbb E\left[Z_n|X^{-1}-y^{-1}|\mathbf1_{X\ge y/16}\right]
\le\frac{C8^{n+2}}{\sqrt M}\mathcal B_n.
\tag{11}
\]

The small-$X$ region requires a uniform exponential estimate rather than a fixed-order norm bound. Put $Y_N=2\sqrt N\|H\|$. The deterministic quartic operator inequality makes $Y_N$ Lipschitz in $J$ with constant $O(N^{-1/2})$, and $\mathbb EY_N=O(N)$. Gaussian concentration therefore gives, for fixed $t>0$,

\[
\mathbb E e^{tY_N}\le\exp(CtN+Ct^2/N).
\]

Together with $\mathbb P(X<y/16)\le Ce^{-cN^2}$, Cauchy–Schwarz implies

\[
\boxed{\quad
\mathbb E[\mathbf1_{X<y/16}e^{Y_N}]\le Ce^{-c'N^2}
\quad}
\tag{12}
\]

for all sufficiently large $N$. This is a uniform-strip estimate; it does not bound an inverse moment of $X/y$.

On this event, $Z_n/X\le Y_N^{2n}$. Consequently its contribution to (9) is at most $C(2n)!e^{-c'N^2}$. The omitted $Z_n/y$ term is at most $C8^{n+2}\mathcal B_ne^{-c'N^2}$ by (10). Combining with (4) and (11),

\[
\begin{aligned}
|m_{N,2n}^W-m_{4,2n}|\le{}&
\left(\frac{7nL_n}{N}+\frac{C8^{n+2}}{\sqrt M}\right)\mathcal B_n\\
&+Ce^{-c'N^2}\left[8^{n+2}\mathcal B_n+(2n)!\right].
\end{aligned}
\tag{13}
\]

Also $m_{N,2n}^W\le16\mathcal B_n+C(2n)!e^{-c'N^2}$. Thus, for an absolute constant $C$ and all $n\ge1$,

\[
\boxed{\quad
m_{N,2n}^W,m_{4,2n}\le[C(n+1)]^{2n+2},
\qquad
|m_{N,2n}^W-m_{4,2n}|\le N^{-1}[C(n+1)]^{2n+4}.
\quad}
\tag{14}
\]

The zeroth moments both equal one exactly. All series arguments below use this exact probability normalization and (14) only for $n\ge1$.

## Analytic strip and quantitative convergence

The even-moment bound in (14) gives a common nonzero exponential-moment radius. Equivalently, one may sum the good-event cosine-hyperbolic series using (5) and control the bad event by (12). Since $e^{h|x|}\le2\cosh(hx)$, for a fixed sufficiently small $h>0$,

\[
\sup_N\int e^{h|x|}\,\omega_N^W(dx)<\infty.
\tag{15}
\]

The limiting measure has the same bound. Their characteristic functions $\phi_N^W,\phi_4$ are therefore uniformly bounded and analytic in a common strip. Symmetry kills their odd moments, and (14) gives, on a fixed sufficiently small complex disk,

\[
|\phi_N^W(t)-\phi_4(t)|\le CN^{-1}|t|^2.
\tag{16}
\]

Indeed the factorial denominator absorbs the $(n+1)^{2n}$ growth, leaving a convergent geometric series with a fixed polynomial factor in $n$.

The analytic-strip, three-circle propagation, and Fourier-smoothing argument in [quantitative-transfer.md](quantitative-transfer.md) now applies with different absolute constants. Its hypotheses have all been verified for the adaptive measure: common exponential strip, $O(N^{-1})$ approximation near zero, and the limiting square-root interval bound. For $T_N=c\log\log N$ it yields

\[
\sup_{|t|\le T_N}|\phi_N^W(t)-\phi_4(t)|
\le Ce^{-c'\sqrt{\log N}},
\tag{17}
\]

and then (1). Comparing interval endpoints with the limiting bound $\mu_4([x-r,x+r])\le\sqrt r$ proves (2), including the stated diagonal-mass consequence.

## A polynomial lower bound on the diagonal atom

The vanishing diagonal mass does not mean that it is exponentially small. The exact centered spectral polynomial from [coherent mode](coherent-mode.md) is
\[
F_H=H^2-R^2I-aH,\qquad
v_H=\tau F_H^2=\tau H^4-R^4-\frac{(\tau H^3)^2}{R^2}.
\]
Trace orthogonality gives
\[
\tau(WF_H)=X.
\]
In the eigenbasis of \(H\), let \(\operatorname{diag}_H W\) denote the diagonal part. Because \(F_H\) is diagonal there, Cauchy–Schwarz yields
\[
\frac{\tau[(\operatorname{diag}_H W)^2]}{X}
\ge \frac{X}{v_H}.
\tag{18}
\]
The known limits \(X/y\to1\), \(v_H\to2\), and \(N^2y\to144\) imply
\[
\liminf_N N^2\omega_N^W(\{0\})\ge72.
\tag{19}
\]
Indeed almost-sure simplicity identifies the zero-transfer atom with the expected diagonal fraction, and the nonnegative lower bound in (18) holds on events of probability tending to one.

Thus the finite-\(N\) diagonal mass has a polynomial floor even while its limit vanishes. This is consistent with (1), and explains why the transfer limit cannot be used as a uniform inverse-gap estimate or as a reason to omit the coherent covariance from the microscopic loop.

## Scope

The adaptive seeded count has now been made uniform without adding a large index-partition factor: every excluded configuration is charged to a single bad first occurrence. Random normalization is controlled by nonnegative polynomial hypercontractivity and the small-$X$ tail, rather than by a uniform inverse-$X$ estimate.

The resulting rate quantifies actual coherent short-transfer and diagonal weight. It does not give a relative estimate inside a shrinking central endpoint window, and its $(\log\log N)^{-1/2}$ error remains vastly larger than the mean-spacing transition weight. It therefore does not yet cancel the real coherent background at a fixed unfolded regulator.
