# Growing-order control near the local-law boundary

Date: 2026-11-15. The entry was reread in full. This note supplies uniform cumulant and resolvent-word bounds and uses them to reach an explicit logarithmic endpoint height. The argument uses finite expansions and an actual characteristic-function estimate; it does not continue a formal series to microscopic scales.

The subsequent [annealed crossover theorem](annealed-crossover.md) proves that the actual mean exponential transform has its nearest complex zero at distance \(\Theta(\sqrt N)\), and identifies a non-Gaussian limiting logarithm at that scale. Thus the cumulant-logarithm radius has an actual-model obstruction. This does not exclude stronger decay along real time, and it does not extend the endpoint regulator proved here.

## Result

Set

\[
\eta_N=\frac{(\log N)^2}{\sqrt N}.
\]

For bounded real energies, $\eta_N\le\operatorname{Im}z\le1$, and a fixed sufficiently small complex transfer disk $|t|\le t_*$, the actual adaptive insertion satisfies

\[
\boxed{\quad
|\mathcal F_N(z,t)-m_N(z)\phi_4(t)|
\le C\frac{(\log N)^3}{N}.
\quad}
\tag{1}
\]

Here $\mathcal F_N$ is the $W/X$ endpoint-resolvent and even-transfer insertion from [Poisson-conditioned transfer](poisson-conditioned-transfer.md), $m_N=\mathbb E\tau(H-z)^{-1}$, and $\phi_4$ is the quartic transfer limit. All constants are independent of $N,z,t$ in the stated ranges; constants for conditioning may depend on the fixed bounded real-energy range. The target sequence is $N=8k+2$, with $M=\binom N4$, $H=M^{-1/2}\sum_AJ_AQ_A$, and normalized positive-block trace $\tau$. Consequently its Poisson-conditioned transfer law obeys

\[
d_{\rm K}(\omega_{N,z}^{P},\mu_4)
\le C(\log\log N)^{-1/2}
\tag{2}
\]

uniformly at these heights. Sharp central-window short-transfer estimates hold for $h\ge C_0\eta_N$, with a fixed sufficiently large $C_0$. This is smaller than every fixed power $N^{-1/2+\epsilon}$, although it remains above the $N^{-1/2}$ boundary.

The proof does not invoke the pinned mean expansion with an unquantified growing order. Instead, a connected-graph cumulant bound gives actual Gaussian decay of the mean spectral characteristic function up to times of order $\sqrt N$. This controls the growing collection of mean resolvent powers needed below.

## Uniform cumulant bound

Let $\kappa_j$ be the classical cumulants of the mean spectral probability measure $\mathbb E\tau\delta_H$. Write $\alpha=\alpha_{N,4}$ for the probability that two independent uniform quartic labels anticommute. Then, for every $m\ge2$,

\[
\boxed{\quad
|\kappa_{2m}|
\le(2m-1)!!\,2^{m-1}m^{m-2}\alpha^{m-1}.
\quad}
\tag{3}
\]

This is uniform in the cumulant order and $N$. Odd cumulants vanish and $\kappa_2=1$.

### Connected Wick graph

For a Wick pairing of $2m$ positions, attach an independent uniform quartic label to each chord. Reordering paired Clifford matrices shows that its normalized trace is the product of commutation signs over crossing chord pairs. Write each sign as $1+f_{ab}$, where $f_{ab}=0$ for noncrossing pairs and, for crossing pairs,

\[
f_{ab}=-2\mathbf1_{Q_{A_a}Q_{A_b}=-Q_{A_b}Q_{A_a}}.
\]

Expanding the product gives graphs on the $m$ chords. Grouping these graphs by connected components is exactly the classical moment-cumulant decomposition: each component carries its endpoint positions, and its label average is independent of the other components. Therefore $\kappa_{2m}$ is the sum of connected graph weights, over all $(2m-1)!!$ Wick pairings.

For completeness, the needed tree bound follows from an elementary breadth-first tree partition. Root a connected graph at vertex one and choose the smallest preceding-level neighbor as each vertex's parent. For a resulting tree $T$, all graphs producing that tree form an interval $T\subset G\subset R(T)$: allowable extra edges join equal levels, or adjacent levels without changing the chosen smallest parent. Hence

\[
\sum_{G\text{ connected}}\prod_{e\in G}f_e
=\sum_{T\text{ tree}}\prod_{e\in T}f_e
\prod_{e\in R(T)\setminus T}(1+f_e).
\]

Here $|1+f_e|=1$. Taking absolute values bounds the connected sum by the tree sum with weights $|f_e|$. For any fixed tree, successively integrating its leaf labels gives exactly $\alpha^{m-1}$ for the anticommutation indicators, since that probability is independent of the fixed parent label. There are at most $m^{m-2}$ labeled trees. This proves (3), including repeated physical labels assigned to distinct Wick chords.

Each fully Wick-paired Clifford word is scalar, so the same argument applies to the selected parity block.

## Pinned profile coefficient and actual Fourier decay

The pinned [Benigni–Cipolloni source](../input/arxiv-2608.03771v3/source/main.tex), Definition `def:thetas` and its following cumulant identity, defines $c_r\alpha^r=-\kappa_{2r+2}$. Equation (3) gives

\[
|c_r|\le(2r+1)!!\,2^r(r+1)^{r-1},
\]

\[
\boxed{\quad
\frac{|c_r|}{(2r+2)!}
\le\frac{(r+1)^{r-1}}{2(r+1)!}
\le\frac{e^{r+1}}{2(r+1)^2}.
\quad}
\tag{4}
\]

Let $M_N(z)=\mathbb E\tau e^{zH}$. The Wick bound on even moments gives an entire function, with absolute series bounded by $e^{|z|^2/2}$. Its logarithm near zero has cumulant series

\[
K_N(z)=\frac{z^2}{2}
+\sum_{r\ge1}\frac{\kappa_{2r+2}}{(2r+2)!}z^{2r+2}.
\]

By (4), this series converges when $e\alpha|z|^2<1$. Its exponential agrees with $M_N$ near zero, and analytic continuation shows $M_N=\exp K_N$ throughout that disk. Thus this is an actual logarithm there, not only a formal cumulant series.

For a sufficiently small absolute $c>0$, (4) gives

\[
|K_N(it)+t^2/2|\le C\alpha t^4\le t^2/4,
\qquad |t|\le c/\sqrt\alpha.
\]

Consequently the mean spectral characteristic function obeys

\[
\boxed{\quad
|\varphi_N(t)|:=|\mathbb E\tau e^{itH}|
\le e^{-t^2/4},\qquad |t|\le c_0\sqrt N,
\quad}
\tag{5}
\]

and, on that interval,

\[
|\varphi_N(t)-e^{-t^2/2}|\le C\alpha t^4e^{-t^2/4}.
\tag{6}
\]

The constants use only $\alpha\asymp N^{-1}$ for fixed quartic interaction. Nothing in (5) controls times beyond $c_0\sqrt N$.

### Formal profile growth, separately

The profile recursion in the pinned source is equivalently the finite-coefficient expansion

\[
\sum_{s\ge0}u^s\Theta_s
=\exp\left[-\sum_{r\ge1}\frac{c_ru^r}{(2r+2)!}\partial_z^{2r+2}\right]m_G.
\tag{7}
\]

This identity is asserted coefficient by coefficient. Gaussian contour shifting gives

\[
|m_G^{(k)}(z)|
\le\frac{k!e^{a^2/2}}{a^{k+1}},\qquad a>0,\quad\operatorname{Im}z\ge0.
\]

Choose $a=\sqrt{k+1}$ and use (4) in the composition sum for (7). It follows that

\[
|\Theta_s^{(k)}(z)|
\le C^{s+k+1}(s+k+1)^{s+k/2}.
\tag{8}
\]

Indeed the coefficient of $u^s$ with $j$ factors in the exponential contains derivatives of order $2s+2j+k$, a factor $1/j!$, and at most $2^s$ ordered compositions of $s$. Their coefficient products are bounded by $C^{s+j}$. The Gaussian derivative bound then contributes at most $C^{s+j+k}(s+k+1)^{s+j+k/2}$ after replacing $s+j+k+1$ by $2(s+k+1)$. Summing $(s+k+1)^j/j!$ for $j\le s$ costs at most $e^{s+k+1}$, which is absorbed into the constant in (8).

For fixed $k$, this is a Gevrey-one bound in $s$. It supplies explicit control of the profile coefficients. It does not, by itself, estimate the difference between the actual mean resolvent and a profile truncated at an order growing with $N$.

## Growing mean-resolvent powers

For $z=E+i\eta$, Fourier-Laplace inversion gives

\[
\mathbb E\tau G(z)^{2j+1}
=\frac{i^{2j+1}}{(2j)!}\int_0^\infty t^{2j}e^{itz}\varphi_N(t)\,dt.
\tag{9}
\]

Set $T_0=c_0\sqrt N$ and

\[
K_N=\left\lfloor\frac{4\log N}{\log\log N}\right\rfloor.
\]

For $\eta\ge\eta_N$ and $0\le j\le K_N$, (5) controls the part $t\le T_0$ by

\[
\frac1{(2j)!}\int_0^\infty t^{2j}e^{-t^2/4}\,dt
=\frac{\sqrt\pi}{j!}.
\]

For the remaining part, use $|\varphi_N|\le1$. Since $\eta T_0\ge4j$ eventually,

\[
\frac1{(2j)!}\int_{T_0}^\infty t^{2j}e^{-\eta t}\,dt
\le\frac{2T_0^{2j}}{(2j)!\eta}e^{-\eta T_0}
\le e^{-c(\log N)^2}.
\]

The last inequality is uniform in $j\le K_N$: its positive logarithm is at most $O(K_N\log N)$, while $\eta_NT_0$ is of order $(\log N)^2$. Therefore

\[
\boxed{\quad
\left|\mathbb E\tau G(z)^{2j+1}\right|
\le\frac{\sqrt\pi}{j!}+e^{-c(\log N)^2},
\quad 0\le j\le K_N,\quad\eta\ge\eta_N.
\quad}
\tag{10}
\]

Likewise (6) gives

\[
|m_N(z)-m_G(z)|\le C\alpha+2\eta^{-1}e^{-\eta T_0}=O(N^{-1})
\tag{11}
\]

uniformly at these heights and all real $E$. Equations (10)–(11) provide the growing-order mean input actually used below.

## Exact word-depth dependence

The [conjugated-word recursion](conjugated-resolvent-expansion.md) starts a $2l$-unpaired-coupling term with $2l+1$ resolvents and conjugator supports at most $8l$. After $k$ recursion steps, its total coefficient variation is bounded by

\[
\boxed{\quad
\left(\frac{128}{N}\right)^k
(l+\tfrac12)_k(l+1)_k(2l)_k,
\quad}
\tag{12}
\]

where $(a)_k$ is the rising factorial. Indeed the $j$th step has at most $2l+2j+1$ resolvents before replacement and support at most $8l+4j$, so its coefficient bound is

\[
\frac{8(2l+2j+1)(2l+2j+2)(8l+4j)}N.
\]

Multiplying these factors gives (12). This explicitly exhibits factorial-cubed growth; no fixed-depth constant is silently treated as uniform.

## Summation at logarithmic depth

Take a transfer Taylor cutoff $n_*=\lfloor A\log N\rfloor$, where $A$ is a sufficiently large fixed constant, and extract total order through $K=K_N$. Put

\[
u_N=\frac C N\left[(n_*+2)^2+(K+2)^3\right],
\qquad \rho_N=\frac{u_N}{\eta_N^2}.
\tag{13}
\]

For large $N$, $u_N\to0$ and

\[
\rho_N\le\frac C{\log N\,(\log\log N)^3}\to0.
\tag{14}
\]

The [partial-Wick calculation](poisson-conditioned-transfer.md), before any resolvent bound is used, gives the following total coefficient variation for terms leaving $2l$ couplings unpaired, divided by $(2n)!$:

\[
a_n\left[\frac{C(n+2)^2}{N}\right]^l,
\qquad a_n=C^{n+1}(n+2)^2.
\tag{15}
\]

This bound is valid for $n\le n_*$; the known-index union is then $O(\log N)$ and all the index-charge inequalities are uniform. Every word-recursion step at total order at most $K+1$ costs at most $C(K+2)^3/N$, by (12).

Consequently, after summing the transfer series on a sufficiently small disk independent of $N$, the extracted coefficient at total order $j\le K$ has absolute value at most

\[
Cj u_N^j.
\tag{16}
\]

There are at most $j$ choices of initial unpaired order; the factor $a_n$ is summable against $|t|^{2n}$. By (10), all extracted terms together are bounded by

\[
C\sum_{j=1}^K j u_N^j
\left(\frac1{j!}+e^{-c(\log N)^2}\right)=O(u_N).
\tag{17}
\]

The remaining partial-Wick and word-recursion terms are bounded by

\[
C(K+1)\eta^{-1}\left(\frac{u_N}{\eta^2}\right)^{K+1}.
\tag{18}
\]

For example, initial partial orders $l>K$ form a geometric tail. For $l\le K$, stopping the recursion at total order $K+1$ leaves exactly $2K+3$ resolvents; their coefficients are bounded by $a_nu_N^{K+1}$. Summing over $l$ gives the factor $K$ in (18). This accounts for the entire finite expansion.

At $\eta=\eta_N$, equations (14) and $K=4\log N/\log\log N+O(1)$ give

\[
(K+1)\eta_N^{-1}\rho_N^{K+1}=O(N^{-2}).
\]

The transfer Taylor tail $n>n_*$ is at most $C\eta^{-1}e^{-cn_*}$, which is also $O(N^{-2})$ after choosing $A$ large enough. Hence

\[
\mathcal F_N^B(z,t)=m_N(z)\phi_N^B(t)+O(u_N+N^{-2}).
\tag{19}
\]

The actual $W/X$ replacement costs $O(M^{-1/2}\eta^{-1})$, and $\phi_N^B-\phi_4=O(N^{-1})$ on the fixed disk. At $\eta\ge\eta_N$ these are negligible compared with $C(\log N)^3/N$. This proves (1). All expansions used here are finite at each $N$, with explicit total-variation remainders.

## Conditioning and background consequence

Equation (11), and (1) at $t=0$, bound the actual Poisson endpoint mass above and below on bounded energy ranges. Evaluation at a small imaginary transfer time gives the uniform exponential moment of the positive conditioned transfer law. The [analytic propagation and Hölder smoothing](quantitative-transfer.md) therefore give (2), without changing their proof or inserting an endpoint indicator into IBP. At a noncentral real source, (2) uses the symmetrized law defined in the Poisson-conditioned note; at the central source the actual law is already symmetric.

The endpoint upper count is now $\mu_N^W([-r,r])\le Cr$ for $r\ge\eta_N$. A lower bound $\mu_N^W([-h,h])\ge ch$ follows for $h\ge C_0\eta_N$: evaluate the endpoint Poisson mass at $\varepsilon h\ge\eta_N$, and bound its outside-$h$ contribution by $C\varepsilon$ using dyadic upper counts. Positive Poisson domination then converts (2) to sharp central-window conditional short-transfer estimates.

The interval measure also satisfies

\[
\widehat\nu_N([-r,r])\le C(\sqrt r+\eta_N).
\tag{20}
\]

For loop mobility $a_N\ge a_0>0$, the absolute layer-integral bound for the coherent first loop is at most

\[
\frac C{a_0M}\left[\eta^{-3/2}+\eta_N\eta^{-2}\right].
\]

It consequently vanishes at physical source heights

\[
\eta=N^{-9/4}(\log N)^{1+\epsilon},\qquad \epsilon>0.
\]

This concerns the first-loop transform at an escaping unfolded source. It is not a bound at mean-spacing endpoint resolution.

## Explicit optimal-truncation limitation

The absolute word remainder starting at unpaired order $l$ is majorized by

\[
\eta^{-2l-1}
\left(\frac{128}{N\eta^2}\right)^k
(l+\tfrac12)_k(l+1)_k(2l)_k.
\tag{21}
\]

For fixed $l$ and $A=N\eta^2\to\infty$, Stirling's formula places its least term at $k\asymp A^{1/3}$. Up to fixed-$l$ polynomial factors, the least majorant behaves as $\eta^{-2l-1}\exp[-cA^{1/3}]$. If $A$ is bounded below the first-step constant, every successive factor in this majorant is at least one, so increasing the depth gives no improvement at all.

This is a limitation of the available absolute recursion estimate, not a lower bound on the true error. Cancellations not used in (12) could improve it. The present proof does not cross $N\eta^2=O(1)$.

The pinned stability proof provides a separate warning against formal extrapolation: its recorded induction chooses $c^*_{R+1}\le c^*_R/4$. At a logarithmic height, those admissibility constants alone permit only $R=O(\log\log N)$, and a naive derivative Cauchy bound still carries $\eta^{-k}$. The proof here bypasses that issue with the actual Fourier estimate (5), rather than substituting a growing $R$ into unspecified constants.

The logarithmic power two in the proved height is sufficient, not claimed optimal. No uniform microscopic contact estimate, canonical central boundary value, or Sine$_2$ limit follows from these bounds.
