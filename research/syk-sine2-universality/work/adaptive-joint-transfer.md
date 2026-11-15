# Joint adaptive endpoint and transfer

Date: 2026-11-15. The entry was reread in full. This note proves a quantitative two-variable estimate for the actual $W$-weighted pair measure. It permits conditioning short-transfer estimates on a logarithmically shrinking central energy window. It does not assume independence of $W$ from the Hamiltonian or independence of endpoint energy and transfer at finite $N$.

## Result

Use the pair probability measure

\[
\pi_N^W=\mathbb E\frac1{DX}\sum_{i,j}|W_{ij}|^2
\delta_{(\lambda_i,\lambda_j)},
\quad W=P_4(H^2)-\frac{\tau H^3}{R^2}H,
\quad X=\tau W^2.
\]

For a sampled pair, put $E=\lambda_i$ and $T=\sqrt N(\lambda_j-\lambda_i)$. There are constants $c,C>0$ such that, for all large target $N$ and $0<h,s\le1$,

\[
\boxed{\quad
\pi_N^W\{|E|\le h,\ |T|\le s\}
\le C\left(h+(\log N)^{-1/2}\right)
\left(\sqrt s+(\log\log N)^{-1/2}\right)
+Ce^{-c\sqrt{\log N}}.
\quad}
\tag{1}
\]

The same form holds for intervals centered at arbitrary real energies and transfers, with the same upper-bound constants. The central case is the useful one for the present problem.

In particular, let $h_N\to0$ with $h_N\ge c_0(\log N)^{-1/2}$ and let $s_N\to0$. Then

\[
\boxed{\quad
\pi_N^W\{|T|\le s_N\mid |E|\le h_N\}
\le C_{c_0}\left(\sqrt{s_N}+(\log\log N)^{-1/2}\right)+o(1)
\longrightarrow0.
\quad}
\tag{2}
\]

This includes a mean-spacing transfer window $|\lambda_i-\lambda_j|\le C/D$, for which $s_N=C\sqrt N/D$. The endpoint window in (2), however, is only logarithmically shrinking. Neither (1) nor (2) applies relatively to a polynomially or exponentially shrinking endpoint window.

## Midpoint symmetry and an auxiliary pair measure

Work first with the midpoint $E_c=(\lambda_i+\lambda_j)/2$. Introduce the unnormalized-per-sample but annealed probability measure

\[
\rho_N^B
=\mathbb E\frac1{Dy}\sum_{i,j}|(B_4)_{ij}|^2
\delta_{(E_c,\sqrt N(\lambda_j-\lambda_i))},
\quad y=\mathbb E\tau B_4^2.
\tag{3}
\]

Its total mass is exactly one. Both $\rho_N^B$ and the midpoint version of $\pi_N^W$ are separately symmetric in their two variables: exchange of $i,j$ reverses $T$, and coupling reflection $J\mapsto-J$ reverses both midpoint and transfer while leaving $B_4,W$ unchanged. Thus all moments odd in either variable vanish.

The replacement of $B_4,y$ by $W,X$ is controlled uniformly for characteristic functions. For real $u$ and complex $t$ in a sufficiently narrow fixed strip,

\[
\left|\mathbb E_{\pi_N^W}e^{iuE_c+itT}
-\mathbb E_{\rho_N^B}e^{iuE_c+itT}\right|
\le CM^{-1/2}.
\tag{4}
\]

For the normalization step, the per-sample $W$ weights sum to one. Cauchy–Schwarz, Jensen for those weights, $\|X/y-1\|_2=O(M^{-1/2})$, and the uniform transfer exponential moment from adaptive-transfer-rate.md give (4) for replacing $X$ by $y$. For the numerator step, $W_{ij}=(B_4)_{ij}$ off the diagonal, so the difference is supported on $T=0$. Its total variation is at most

\[
\frac1y\mathbb E\left[2|a|R\sqrt Y+a^2R^2\right]=O(M^{-1/2}),
\quad a=\tau H^3/R^2,\quad Y=\tau B_4^2.
\]

Here $\mathbb E(a^2R^2)=O(y/M)$ and $\mathbb EY=y$. No independence is used in this comparison, and real $u$ contributes only a unit-modulus phase.

## Uniform mixed moment count

Let

\[
b_{N;r,n}=\mathbb E_{\rho_N^B}(E_c^{2r}T^{2n}),
\qquad g_{2r}=(2r-1)!!,
\qquad m_{4,2n}=16^nC_{4,n}.
\]

For $r,n\ge0$ with $1\le r+n\le N/64$,

\[
\boxed{\quad
|b_{N;r,n}-g_{2r}m_{4,2n}|
\le\frac1N[C(r+n+1)]^{r+2n+4}.
\quad}
\tag{5}
\]

At $(r,n)=(0,0)$ both sides have exact mass one. The important feature in (5) is the exponent $r$ for macroscopic-energy moments, as opposed to $2r$. It preserves Gaussian rather than merely exponential moment growth in that variable.

Expand $E_c^{2r}$ as $2^{-2r}\sum_{k=0}^{2r}\binom{2r}{k}\lambda_i^k\lambda_j^{2r-k}$. Each summand is a trace with two quadratic $B_4$ seeds, $2n$ commutator factors, and $2r$ external $H$ factors. Its Gaussian coefficient normalization is $N^n/(yM^{r+n+2})$. The midpoint binomial coefficients sum to one, so it suffices to bound each distribution of the external factors uniformly.

Assign the right seed first, with $M\ell$ choices and six known indices. There are $r+n$ further Wick-pair labels. Assign every label occurring in a commutator at its first commutator occurrence; assign the remaining external-only labels afterwards. Let $L=6+4(r+n)$ bound all known indices. A commutator first occurrence has at most $4LM/N$ choices, an unrestricted external occurrence at most $M$, and a label forced to contain two known indices at most $8L^2M/N^2$.

### Index-cost bookkeeping

For a fixed Wick pairing, let $j\in\{0,1,2\}$ be the number of direct left/right seed pairs. Let $e_L,e_R$ be the numbers of left and right seed labels paired to external $H$ positions, and let $m$ be the number of commutator/external pairs. The number of *new* labels first assigned in commutators is

\[
c=n+\frac{m+e_R-e_L}{2}.
\tag{6}
\]

This follows by counting the $2n$ commutator positions; right-seed labels were already assigned, whereas left-seed labels paired with commutators are new there.

When $j<2$, the left seed's intersection-two requirement supplies the following additional index cost $d$ beyond the ordinary commutator cost:

| Seed pairing | Number $e_L$ | Additional cost $d$ |
| --- | ---: | ---: |
| $j=1$ | 0 | 1 |
| $j=1$ | 1 | 2 |
| $j=0$ | 0 | 1 |
| $j=0$ | 1 or 2 | 2 |

For example, a new left-seed label assigned in a commutator already has one required old index, so meeting its seed partner in two old indices costs one additional power of $N^{-1}$. A left-seed label assigned externally has no ordinary overlap requirement; assigning it after its partner costs two powers. If both left-seed labels are external, assign one first and charge the other.

In every case $j<2$, equations (6) and the table give $c+d\ge n+1$. If $j=2$, then $e_L=e_R=0$ and $c=n+m/2$; a nonzero $m$ is even, so it again gives $c\ge n+1$. Thus every mixed seed or mixed commutator/external pairing loses at least one index power compared with the leading count.

The remaining case has $j=2,m=0$. Its leading assignments use three fresh indices at every commutator first occurrence and four fresh indices at every external-only first occurrence. Any collision or additional old index costs another factor $N^{-1}$; a physical label repeated by a distinct Wick pair is included in these bad choices.

For $r+n\le N/64$, $L/N$ is bounded below one. The choice factors for any nonleading assignment, after normalization, are bounded by a constant to the power $r+n$ times $L^{n+1}/N$. There are $(2(r+n)+3)!!$ Wick pairings, and a union over at most $r+n$ bad positions. These bounds give the right side of (5).

### Leading coefficient

For the leading assignments, the two seeds pair directly. The commutator part is exactly the quartic recipe $C_{4,n}$. Each external-only paired label is disjoint from the seed, transfer forest, and other external labels. It therefore commutes with all of them, and the external pairings contribute $g_{2r}$ regardless of where the external factors occur in the trace.

The fresh commutator and external-label factors are

\[
\left(\frac{4N}{M}\right)^n
\prod_{k=0}^{n-1}\binom{N-6-3k}{3},
\qquad
\prod_{k=0}^{r-1}\frac{\binom{N-6-3n-4k}{4}}M.
\]

Their difference from $16^n$ and one, respectively, is bounded by $C(r+n)L/N$ times the limiting product. Together with the preceding bad-assignment bound this proves (5). No growing-order index-partition factor is hidden in the estimate.

## Uniform tails for the mixed Taylor series

The endpoint marginal of $\rho_N^B$ has a uniformly bounded $L^2$ density relative to the mean DOS, by $\mathbb E\tau B_4^4=O(y^2)$. The Wick bound $\mathbb E\tau H^{2k}\le(2k-1)!!$ therefore controls its macroscopic-energy moments. The uniform seeded transfer bound controls its transfer moments. Cauchy–Schwarz under the probability measure $\rho_N^B$ yields

\[
|b_{N;r,n}|
\le C[C(r+1)]^r[C(n+1)]^{2n+1}
\tag{7}
\]

for all $r,n,N$, with analogous bounds for the Gaussian-energy/product-transfer limit. Convexity bounds midpoint moments by endpoint moments.

Consequently their joint characteristic functions are entire in the energy variable and analytic in a fixed transfer strip. Summing (5) over $r+n\le N/64$ gives, for real $u$ and $|t|$ in a fixed sufficiently small complex disk,

\[
\left|\phi_N^B(u,t)-e^{-u^2/2}\phi_4(t)\right|
\le\frac C N(1+|u|^8)e^{Cu^2}+e^{-cN},
\quad |u|\le c_0\sqrt{\log N}.
\tag{8}
\]

One can see the summability explicitly: up to constants exponential in $r+n$, $(r+n+1)^{r+2n}$ is bounded by $(r+1)^r(n+1)^{2n}$. Also $(2r)!\ge r!r^r$, so the energy sum is bounded by a polynomial times $e^{Cu^2}$, while the transfer sum is geometric for small $|t|$. The tails with $r+n>N/64$ are bounded by (7): either the energy factorial tail has $r$ of order $N$ with $u^2=O(\log N)$, or the transfer geometric tail has $n$ of order $N$. Both are exponentially small.

Choose $c_0$ small enough. Equation (8), together with (4), is then at most $CN^{-1/2}$ uniformly for those real $u$ on the fixed transfer disk.

## Quantitative joint factorization

For real $u$, the exact midpoint characteristic function is uniformly bounded on the common transfer strip, because the energy phase has modulus one. Apply the same three-circle propagation as in quantitative-transfer.md, now with $u$ as a parameter. There are $U_N=c_0\sqrt{\log N}$ and $T_N=c_1\log\log N$ such that

\[
\boxed{\quad
\sup_{|u|\le U_N,\ |t|\le T_N}
\left|\mathbb E_{\pi_N^W}e^{iuE_c+itT}
-e^{-u^2/2}\phi_4(t)\right|
\le Ce^{-c\sqrt{\log N}}.
\quad}
\tag{9}
\]

For the endpoint $E=E_c-T/(2\sqrt N)$, shift $t$ by $-u/(2\sqrt N)$. After slightly reducing $T_N$, (9) remains valid with $E$ in place of $E_c$: the limiting characteristic function is Lipschitz, and $U_N/\sqrt N$ is negligible compared with the displayed error. This is a proved finite-frequency joint factorization, not a premise about finite-$N$ independence.

## Positive rectangle majorant

Use the positive kernel

\[
k(x)=\frac{1-\cos x}{\pi x^2},\qquad k_U(x)=Uk(Ux),
\]

whose Fourier transform is supported in $[-U,U]$. Choose a fixed $L_0$ so that $c_*=\int_{-L_0}^{L_0}k>0$. If $I$ is an interval, then

\[
G_{I,U}=c_*^{-1}\bigl(\mathbf1_{I+[-L_0/U,L_0/U]}*k_U\bigr)
\]

is nonnegative and at least one on $I$. Its Fourier transform has support $[-U,U]$ and $L^1$ norm bounded by $C[1+\log(1+U|I|)]$.

For energy and transfer intervals of half-widths $h,s\le1$, use the product of these majorants with $U_N,T_N$. Fourier inversion and (9) compare its expectation under the actual pair law with its expectation under the product law. The error is still $Ce^{-c\sqrt{\log N}}$, absorbing the harmless logarithms.

Under the product law, the Gaussian density bound gives $\mathbb EG_{I,U_N}(G)\le C(h+U_N^{-1})$. The uniform square-root interval bound for $\mu_4$ gives $\mathbb EG_{J,T_N}(T)\le C(\sqrt s+T_N^{-1/2})$. Their product proves (1).

## Conditioned central window

The actual endpoint marginal is $\mu_N^W$. The profile and upper bounds in coherent-endpoint.md imply, for $h_N\to0$ with $h_N\ge c_0(\log N)^{-1/2}$,

\[
\mu_N^W([-h_N,h_N])=(2\rho_G(0)+o(1))h_N.
\tag{10}
\]

The smooth-window profile extends to these scales because $yh_N^{-5}\to0$ and the ordinary mesoscopic law is valid well below them. Approximating an indicator by smooth functions, using the uniform endpoint interval bound near its two boundaries, gives (10).

Divide (1) by (10). Since $h_N+U_N^{-1}\le C_{c_0}h_N$ and the exponential comparison error divided by $h_N$ still vanishes, this proves (2).

## Remaining gap

This estimate couples the central endpoint and small transfer under the actual adaptive pair weights. It improves an unconditional short-transfer theorem to a conditional theorem on logarithmically shrinking central windows. It uses neither a false independence assumption nor a deterministic-observable replacement for $W$.

For a polynomial endpoint width $h=N^{-\delta}$, the additive resolution $U_N^{-1}$ is larger than $h$, so (1) no longer gives a useful relative conditional estimate. The later [Poisson-conditioned theorem](poisson-conditioned-transfer.md) overcomes this polynomial endpoint limitation by leaving the endpoint resolvent unexpanded and using positivity; it reaches fixed $\delta<1/3$. Mean-spacing endpoint conditioning and the full residual contact hierarchy remain open.
