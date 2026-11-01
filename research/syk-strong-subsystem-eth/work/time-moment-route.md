# Gaussian time-moment route

Status: a uniform Gaussian commutator estimate and a quantitative limitation of the absolute Wick expansion have been derived. The estimate retains the moment order and requires no truncation of Gaussian couplings. A stronger supplied Jacobian theorem controls analytic regularity on the natural $\sqrt N$ time scale; it is distinguished below from the shorter range of the new generic estimate. Neither result proves decay of a long-time average or the target strong subsystem statement. The derivations have not received independent review.

The complete entry and current [research report](../output/report.md) were read before this second batch. The target remains the supremum over exact central-band eigenstates. This note develops the [finite-time moment interface](moment-interface.md) rather than replacing that target by an operator-growth statement.

## Uniform commutator moment

Let $A$ be a Hermitian unitary Clifford monomial with even support size $s\ge2$. Put $M=\binom N4$, use the variance-one quartic Hamiltonian

$$
H=M^{-1/2}\sum_{|B|=4}J_B\Gamma_B,
$$

and write $\tau_+$ for the normalized positive-parity trace. For every pair of integers $r,p\ge1$,

$$
\boxed{
\mathbb E\tau_+\bigl|\operatorname{ad}_H^r(A)\bigr|^{2p}
\le (2pr-1)!!
\left(\frac{16(s+2r)}N\right)^{pr}.
}
\tag{1}
$$

Here $\operatorname{ad}_H(X)=[H,X]$, and no relation between $r,p,N$ is imposed. The constants are deliberately coarse; their advantage is explicit uniformity.

### Path count

A commutator of a quartic monomial with a Clifford monomial of even support $T$ is zero unless the two supports intersect oddly. In the nonzero case it is twice a unit-modulus multiple of the monomial on their symmetric difference. An odd intersection has size one or three, so every nonzero step changes the support size by $+2$ or $-2$.

A nested commutator of length $r$ can consequently be represented as a path of $r$ interaction labels, starting at the support of $A$, with every intermediate support having size at most $s+2r$. The coefficient of each nonzero path has modulus $2^rM^{-r/2}$ times its Gaussian coupling product.

Expand the $2p$ factors in the positive moment on the left of (1). Adjoint signs have modulus one; all $2p$ paths still start at $A$ and have length $r$. Apply Gaussian Wick pairing to the $2pr$ coupling slots. There are $(2pr-1)!!$ pairings.

Fix one pairing and scan the paths successively, resetting the starting support to that of $A$ at the beginning of each path. When a Wick-pair label is encountered for the first time, the current support is already determined by previously encountered labels. The new quartet must intersect this support oddly. For a fixed set $T$, a uniformly chosen quartet intersects $T$ with probability at most $4|T|/N$ by a union bound. Therefore each first occurrence has at most

$$
\frac{4(s+2r)}N M
$$

possible labels. There are $pr$ first occurrences. At the second occurrence the label is forced; if its commutator vanishes, discard that term. Coincident labels belonging to different Wick pairs are allowed in this count and only increase the upper bound. The final normalized trace has modulus at most one.

Multiplying the path factors, label counts and Wick-pairing count gives

$$
(2pr-1)!!\,2^{2pr}M^{-pr}
\left(\frac{4(s+2r)}N M\right)^{pr},
$$

which is (1). This proof uses the interaction geometry at every first occurrence and is valid for genuinely Gaussian, time-independent disorder.

### Norm form

Define the joint disorder/Schatten norm

$$
\|X\|_{2p,\mathrm{av}}
=\left(\mathbb E\tau_+|X|^{2p}\right)^{1/(2p)}.
$$

Since $(2pr-1)!!\le(2pr)^{pr}$, (1) implies

$$
\|\operatorname{ad}_H^r(A)\|_{2p,\mathrm{av}}
\le\left(\frac{32pr(s+2r)}N\right)^{r/2}.
\tag{2}
$$

For the rescaled extensive Hamiltonian $K=\sqrt NH$, the factor $N^{-r/2}$ disappears. At fixed $s$ and large $r$, the remaining bound grows like $(Cr\sqrt p)^r$. This factorial growth is important when expanding a time evolution.

## Controlled Taylor range

Set

$$
A(t)=e^{itH}Ae^{-itH},
\qquad A_T=\frac1T\int_0^T A(t)\,dt.
$$

The integral Taylor remainder and unitary invariance of every Schatten norm give

$$
\left\|A(t)-\sum_{j=0}^{r-1}\frac{(it)^j}{j!}\operatorname{ad}_H^j(A)\right\|_{2p,\mathrm{av}}
\le\frac{|t|^r}{r!}\|\operatorname{ad}_H^r(A)\|_{2p,\mathrm{av}}.
$$

Minkowski's inequality is legitimate in the direct integral of the matrix Schatten spaces. Integrating the remainder in time yields

$$
\left\|A_T-\sum_{j=0}^{r-1}\frac{(iT)^j}{(j+1)!}\operatorname{ad}_H^j(A)\right\|_{2p,\mathrm{av}}
\le\frac{T^r}{(r+1)!}\|\operatorname{ad}_H^r(A)\|_{2p,\mathrm{av}}.
\tag{3}
$$

For $r\ge s$, use $s+2r\le3r$ and $r!\ge(r/e)^r$ in (2). With $C=e\sqrt{96}$, this gives the explicit uniform bound

$$
\boxed{
\left\|A_T-\sum_{j=0}^{r-1}\frac{(iT)^j}{(j+1)!}\operatorname{ad}_H^j(A)\right\|_{2p,\mathrm{av}}
\le\frac1{r+1}\left(C T\sqrt{\frac pN}\right)^r.
}
\tag{4}
$$

For example, if $CT\sqrt{p/N}\le\theta<1$, choosing $r\asymp\log N$ gives an arbitrarily high polynomial accuracy by increasing its constant. This is a genuine increasing-$r$, increasing-$p$ control, with all parameters visible.

However, the range justified by this estimate is

$$
T\le c\sqrt{N/p}.
\tag{5}
$$

At the desired moment order $p\asymp N/\log N$, it reaches only $T\lesssim\sqrt{\log N}$. The proposed strong-ETH route requires times much longer than $\sqrt N$. Thus termwise absolute Wick estimates cannot be extrapolated from their controlled range to the required range. This is a limitation of the bound and proof method, not an assertion that the real-time evolution has a singularity or stops existing at (5).

The estimate can be centered at any real time, because $\operatorname{ad}_H^r(A(t_0))=e^{it_0H}\operatorname{ad}_H^r(A)e^{-it_0H}$ has the same Schatten norm. That observation alone does not turn the successive Taylor coefficients into low-degree Gaussian polynomials or provide the missing cancellations in a long-time high moment.

## Stronger supplied Jacobian regularity

The shorter range (5) is not the best available regularity result for every related observable. The supplied [fast-mixing source](../input/arxiv-2610.05953v1/source/main.tex), Corollary `cor:jacobian_high_probability`, lines 1142–1189, proves on one event of probability at least $1-2e^{-N}$ that

$$
\|F_r\|\le(133J)^r\qquad\text{for every }r\ge1,
$$

where $F_r$ is the $N\times N$ matrix of operator blocks

$$
(F_r)_{ji}=\frac{(-1)^r}{2r!}\{\gamma_i,\operatorname{ad}_{H}^{r}\gamma_j\}.
\tag{6}
$$

The source assumes coupling variance $6J^2/N^3$. For the target Hamiltonian set

$$
J=J_N:=\sqrt{\frac{N^3}{6\binom N4}}=\frac2{\sqrt N}(1+O(N^{-1})),
\qquad\kappa_N=133J_N.
$$

The coefficient bound yields, on that same event,

$$
\|D\gamma(z)-I\|
\le\frac{\kappa_N|z|}{1-\kappa_N|z|},
\qquad |z|<\kappa_N^{-1},
\tag{7}
$$

for complex as well as real $z$. The source states the summed result for real imaginary-time parameters, but its displayed coefficient norm bound proves the complex extension directly by the triangle inequality. Taking $z=-it$ therefore gives a regularity estimate for the real-time Jacobian through $|t|<c\sqrt N$, independently of a Schatten exponent.

One direct consequence for a bare Majorana is rigorous in normalized Hilbert–Schmidt norm. Let

$$
X_{r,j}=\frac{(-1)^r}{r!}\operatorname{ad}_H^r\gamma_j.
$$

This is odd, and its Clifford derivative $\partial_iX=(\gamma_iX+X\gamma_i)/2$ equals $(F_r)_{ji}$. Orthogonality of Clifford degrees gives

$$
\|X_{r,j}\|_2^2
\le\sum_i\|\partial_iX_{r,j}\|_2^2
\le\|F_r\|^2.
$$

The last inequality follows from the operator norm of a block row of $F_r$. Hence $\|X_{r,j}\|_2\le\kappa_N^r$ on the source event, and the Majorana Taylor tail is bounded by a geometric series for $|t|<\kappa_N^{-1}$.

An operator-norm estimate for $X_{r,j}$ without an $N$-dependent loss does not follow merely by deleting the Clifford derivative from (6); that would require an additional gradient-to-function inequality. No such implication is assumed here. The source nevertheless supplies a substantially better analytic starting point than the generic absolute Wick estimate. It gives control and stability of a Jacobian, rather than attenuation of $A_T$ after many natural-time intervals. Repeated real-time conjugations preserve operator norm exactly, so regularity alone does not accumulate decay.

## A useful short-time check

The first commutator admits a somewhat sharper bound. Let

$$
u_{N,s}=\frac{s\binom{N-s}{3}+\binom s3(N-s)}{\binom N4}
=\frac{4s}N+O_s(N^{-2}).
$$

Only the $u_{N,s}M$ quartic terms anticommuting with $A$ contribute. Applying the same Wick bound directly to this Gaussian matrix series gives, for every $p\ge1$,

$$
\mathbb E\tau_+|[H,A]|^{2p}
\le(2p-1)!!(4u_{N,s})^p.
\tag{8}
$$

For $p=1$ this is equality. Duhamel then yields

$$
\|A_T-A\|_{2p,\mathrm{av}}
\le\frac T2\|[H,A]\|_{2p,\mathrm{av}}
\le C_sT\sqrt{p/N}.
\tag{9}
$$

At second order, the exact small-$T$ expansion provides a consistency check. Write $C_H=[H,A]$. Since $A^2=I$,

$$
A_T^2=I-\frac{T^2}{12}C_H^\dagger C_H+O(T^3)
$$

for fixed $N$ and a fixed realization. Consequently, for fixed $p,N$,

$$
\mathbb E\tau_+(A_T^{2p})
=1-\frac{p\,u_{N,s}}3T^2+O_{p,N}(T^4).
\tag{10}
$$

The odd disorder terms vanish by $J\mapsto-J$. The remainder notation in (10) is not uniform in $p,N$ and is not used as a long-time estimate. It shows explicitly why an omitted moment-order factor would be misleading even at the first nontrivial Taylor coefficient.

## Collision limit of the disjoint-support approximation

The first batch's fixed-polynomial spectral calculation used the fact that a fixed collection of independent quartic supports is pairwise disjoint with probability $1-O_r(N^{-1})$. Its dependence on the number of supports can be made explicit.

For $r\le N/4$, the probability that $r$ independent uniform quartic supports are pairwise disjoint is exactly

$$
P_{N,r}=\prod_{j=0}^{r-1}\frac{\binom{N-4j}{4}}{\binom N4}.
$$

When $r=o(N)$,

$$
\log P_{N,r}
=-\frac{8r(r-1)}N
+O\!\left(\frac{r^3+r^2}{N^2}\right).
\tag{11}
$$

Thus the disjoint-support event has probability tending to one only in the range $r=o(\sqrt N)$. At $r\asymp N/\log N$ its probability instead tends to zero exponentially in $N/\log^2N$. Whenever a proposed high-moment expansion reaches Wick orders comparable to $p\asymp N/\log N$, the fixed-order disjoint-support approximation is therefore unavailable. An argument must retain and resum the interaction-overlap graph. Equation (11) is not a no-go theorem for all diagrammatic methods; it identifies the step at which this particular fixed-order simplification ceases to be valid.

## Degree information needed by hypercontractivity

Use the full normalized trace for Clifford degree projections $Q_s$, and let $\mathcal N$ be the Clifford number operator. Carlen–Lieb hypercontractivity, documented in [the focused source note](operator-growth-source.md), gives

$$
\|e^{-t\mathcal N}B\|_q\le\|B\|_2,
\qquad e^{-2t}\le(q-1)^{-1}.
$$

Applying this to $B=e^{t\mathcal N}A_T$, with $e^{2t}=q-1$, gives the precise weighted interface

$$
\|A_T\|_q^2\le W_q,
\qquad W_q:=\sum_{s=0}^N(q-1)^s\|Q_sA_T\|_2^2.
\tag{12}
$$

In particular, $\tau|A_T|^{2p}\le W_{2p}^p$. Passing to the positive-parity moment costs at most a factor two. A sufficient quenched bound for the high-moment strategy is $W_{2p}\le N^{-2\alpha}$ with probability tending to one. A sufficient annealed bound, by Minkowski, is

$$
\sum_{s=0}^N(2p-1)^s
\left(\mathbb E\|Q_sA_T\|_2^{2p}\right)^{1/p}
\le N^{-2\alpha}.
\tag{13}
$$

For $p=CN/\log N$, this would suppress the exponential sector dimension when $2\alpha C>(\log2)/2$. An explicit sufficient degree envelope is

$$
\|Q_sA_T\|_2
\le N^{-\alpha}(2p-1)^{-s/2}b_s,
\qquad\sum_sb_s^2\le1,
$$

with the analogous $L^{2p}$-in-disorder version for (13).

This is far stronger than moving weight to large operator size. To see the distinction, take any even Clifford monomial $\Gamma_{S_N}$ with $|S_N|\to\infty$. Every fixed-degree projection eventually vanishes, but $\Gamma_{S_N}^2=I$ and every normalized even Schatten moment equals one. This is a counterexample to that inference, not a counterexample inside the random quartic ensemble. Moreover, each actual $A(t)$ is a Hermitian involution with norm one: only cancellation between different times can make $A_T$ small.

## Source boundary and next input

The focused [operator-growth source note](operator-growth-source.md) records the actual normalization and moment dependence of Chen's random-Hamiltonian commutator bound and Lucas's SYK size-transition theorem. Their available estimates are upper speed limits for operator growth. They do not prove relaxation of the quenched time average. At the high moment order required here, the Chen estimate loses its useful range before the natural $\sqrt N$ time scale; the quoted Lucas theorem uses Rademacher couplings and does not supply a Gaussian relaxation theorem.

The new bound (1) avoids Gaussian truncation and states a valid uniform increasing-order result. Its failure to reach the desired time is quantitative, while the supplied Jacobian estimate (7) shows that a more structured comparison can reach finite natural times. A successful continuation needs a signed or positive resummation of integrated multi-time correlations, or a degree-resolved estimate as strong as (13), after $T/\sqrt N\to\infty$. Neither an OTOC upper bound, Jacobian regularity, nor a fixed-order moment asymptotic supplies that decay information.

Third-batch update: [dynamical-limit.md](dynamical-limit.md) develops the rooted two-point expansion with an explicit finite-order error, a global limiting-measure argument, and analytic propagation. It gives an annealed second-moment relaxation estimate at $T=c_s\sqrt N\log\log N$. It does not establish the high-moment dependence required by (13) or the eigenstate supremum.
