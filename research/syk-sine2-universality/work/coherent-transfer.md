# Coherent energy transfer

Date: 2026-11-15. The entry and positive-loop-bootstrap note were reread in full. This note uses the actual quadratic quartic field $W$ to bound its energy-transfer distribution and the positive interval measure. It gives no microscopic density or universality theorem.

The subsequent [coherent-endpoint profile](coherent-endpoint.md) identifies the adaptive endpoint limit as Gaussian and improves the central interval bound to \(C(\sqrt r+N^{-2/5})\). The commutator, interval-length, and endpoint-domination estimates below remain inputs to that result.

## Measure and main bound

Use $M=\binom N4$, $D=2^{N/2-1}$, $H=M^{-1/2}\sum_AJ_AQ_A$, and $\tau=D^{-1}\operatorname{Tr}$. Set

\[
B_4=P_4(H^2),\quad a=\tau H^3/\tau H^2,\quad
W=B_4-aH,\quad X=\tau W^2,
\]

\[
\ell=6\binom{N-4}{2},\qquad y=\mathbb E\tau B_4^2=2\ell/M.
\]

Define the probability measure on pairs of energies

\[
\pi_N=\mathbb E\left[\frac1{DX}\sum_{i,j}|W_{ij}|^2
\delta_{(\lambda_i,\lambda_j)}\right].
\tag{1}
\]

Its two marginals agree; call this endpoint measure $\mu_N^W$. The uncut positive measure $\widehat\nu_N$ from positive-loop-bootstrap.md is the law of $(1-U)E_1+UE_2$, where $(E_1,E_2)\sim\pi_N$ and $U$ is independent uniform on $[0,1]$.

Let $\overline\mu_N=\mathbb E\tau\mathbf1_{dE}(H)$ be the ordinary mean spectral measure. There is an absolute constant $C$, independent of sufficiently large target $N$, such that

\[
\boxed{\quad
\left\|\frac{d\mu_N^W}{d\overline\mu_N}\right\|_{L^2(\overline\mu_N)}\le C.
\quad}
\tag{2}
\]

In particular, $\mu_N^W(I)\le C\sqrt{\overline\mu_N(I)}$ for every Borel set $I$. Combining this actual-model estimate with interval averaging gives, for small $r>0$,

\[
\boxed{\quad
\widehat\nu_N([-r,r])
\le C\bigl(r^{1/3}+\sqrt{\eta_*}\bigr),
\qquad \eta_*=(\log N)^\varepsilon\sqrt{\alpha_{N,4}},
\quad}
\tag{3}
\]

where any fixed $\varepsilon>0$ within the supplied local-law range may be used, after increasing constants. At the background window $r=N^{-2+\delta}$ this gives

\[
\widehat\nu_N([-N^{-2+\delta},N^{-2+\delta}])
\le C\left(N^{-(2-\delta)/3}+N^{-1/4}(\log N)^{\varepsilon/2}\right).
\tag{4}
\]

For $0<\delta<5/4$, the second term dominates. Thus the unresolved central interval mass is polynomially small. The factor $D^2/M$ in the first-loop formula still prevents this estimate alone from making its real background vanish.

## Fourth moment of the coherent field

The key input for (2) is the dimension-free normalized-trace estimate

\[
\boxed{\qquad\mathbb E\tau W^4=O(y^2).\qquad}
\tag{5}
\]

Use the symmetric decoupling from [coherent-drift.md](coherent-drift.md):

\[
\mathscr Q(J,J')=M^{-1}\sum_{|A\cap B|=2}J_AJ'_BQ_AQ_B,
\qquad B_4=\mathscr Q(J,J).
\]

The convexity of the fourth power of the normalized Schatten-four norm, followed by the independent Gaussian rotation $J_\pm=(J\pm J')/\sqrt2$, gives

\[
\mathbb E\tau B_4^4\le16\,\mathbb E\tau\mathscr Q(J_+,J_-)^4.
\tag{6}
\]

Conditional on $J_+$, this is a Hermitian Gaussian matrix series $\sum_BJ_{-,B}L_B(J_+)$. Its fourth moment obeys

\[
\mathbb E_{J_-}\tau\left(\sum_BJ_{-,B}L_B\right)^4
\le3\tau\left(\sum_BL_B^2\right)^2.
\tag{7}
\]

Indeed two Wick pairings give the right-hand trace directly; the crossed pairing is bounded by the same quantity using $|\operatorname{Tr}(ABAB)|\le\operatorname{Tr}(A^2B^2)$ for Hermitian $A,B$.

The previously established exact conditional variance is

\[
\sum_BL_B^2
=\frac1M\left[36H^2+(\ell-36)R^2I+(\nu_N^{\rm comb}-36)B_4\right],
\]

\[
\nu_N^{\rm comb}=\binom{N-6}{2}+8(N-6)+1.
\tag{8}
\]

Squaring in normalized Hilbert–Schmidt norm and using $\mathbb E\tau H^4\le3$, bounded $\mathbb ER^4$, $\mathbb E\tau B_4^2=y$, and $\ell,\nu_N^{\rm comb}=O(N^2)$ gives

\[
\mathbb E\tau\left(\sum_BL_B^2\right)^2=O(y^2).
\]

Equations (6)–(8) prove the same bound for $B_4$. The subtraction $aH$ is negligible here: the known fixed moments $\|a\|_{L^q}=O_q(N^{-3})$ and bounded moments of $\tau H^4$ give $\mathbb E[a^4\tau H^4]=O(N^{-12})$. The Schatten-four triangle inequality proves (5). Unlike an operator-norm Gaussian-series estimate, this calculation incurs no factor $\log D$.

## Endpoint domination and central interval mass

The coherent-cutoff theorem gives $\mathbb P(X<y/16)\le Ce^{-cN^2}$. On its complement, (5) yields

\[
\mathbb E\left[\frac{\tau W^4}{X^2}\mathbf1_{X\ge y/16}\right]\le C.
\]

On the exceptional event, the deterministic inequality $\tau W^4\le D(\tau W^2)^2=DX^2$ gives a contribution at most $DCe^{-cN^2}$. Therefore

\[
\mathbb E\frac{\tau W^4}{X^2}\le C.
\tag{9}
\]

For any bounded real Borel function $f$, trace Cauchy–Schwarz and then probability Cauchy–Schwarz give

\[
\left|\int f\,d\mu_N^W\right|
=\left|\mathbb E\frac{\tau[W^2f(H)]}{X}\right|
\le C\left(\mathbb E\tau f(H)^2\right)^{1/2}.
\tag{10}
\]

The $L^2$ duality statement (2) follows. This uses no uniform inverse moment of $X/y$.

For an interval $[-r,r]$ and any $s>0$, separate the pair measure into segments of length at least $s$ and shorter segments. The first kind spends at most a fraction $2r/s$ inside the interval. If a shorter segment intersects it, its first endpoint lies inside $[-r-s,r+s]$. Consequently

\[
\widehat\nu_N([-r,r])\le\frac{2r}{s}+\mu_N^W([-r-s,r+s]).
\tag{11}
\]

The mean local law gives $\overline\mu_N([-t,t])\le Ct$ for $\eta_*\le t\le1$. Apply (2) to (11), and choose $s=\max(\eta_*,r^{2/3})$. This proves (3). Only the ordinary mean local law, rather than a microscopic eigenvector estimate, enters this last step.

## Exact commutator identity

There is additional information on the lengths of the intervals. Since $[H,aH]=0$,

\[
C=[H,W]=[H,B_4].
\]

This commutator is a pure degree-six Clifford field and a pure third Gaussian chaos. Its exact squared norm is

\[
\boxed{\quad
\mathbb E\tau(C^*C)
=\frac{32\ell\binom{N-6}{3}}{M^2}.
\quad}
\tag{12}
\]

Here is a direct counting derivation. In $B_4$, a retained ordered pair of quartic labels has intersection size two. Adding the third label from $H$ gives a commutator only when it anticommutes with exactly one member of that pair. If its intersection with the other member also has size two, the contribution cancels against the term obtained by using that other commuting pair inside $B_4$. The surviving unordered triples therefore have pairwise intersection pattern $\{0,1,2\}$. The triple intersection is empty, their union has size nine, and their symmetric difference has size six.

Label the triple so that $|A\cap B|=2$, $A\cap C'=\varnothing$, and $|B\cap C'|=1$. This labeling is unique for each surviving unordered triple. There are

\[
M\ell\,2\binom{N-6}{3}
\]

such triples. The two orderings of the pair in $B_4$ and the commutator each contribute a factor two, so each cubic monomial has coefficient of norm $4M^{-3/2}$. Distinct unordered triples are orthogonal as Gaussian cubic monomials, yielding (12). Repeated coupling labels contribute zero, so no lower Gaussian chaos survives.

The cancellation of the possible Clifford degree-two component also has a symmetry explanation. For any quadratic Clifford generator $L$, $[L,H]$ is quartic, and

\[
\tau L[H,B_4]=\tau[L,H]B_4=\tau[L,H]H^2=0.
\]

Thus the degree-two coefficient vanishes identically, as expected from spin-rotation invariance of the cubic trace.

## Transfer second and fourth moment

Let $\Delta=E_1-E_2$ under $\pi_N$. Set

\[
q_N=\frac{16\binom{N-6}{3}}M=\frac{64}{N}+O(N^{-2}).
\]

Equation (12), together with $y=2\ell/M$, gives $\mathbb E\tau(C^*C)=q_Ny$. Concentration of $X$ and the cutoff tail allow normalization by $X$:

\[
\boxed{\quad
\mathbb E_{\pi_N}\Delta^2
=\mathbb E\frac{\tau(C^*C)}X
=q_N+O(N^{-3})
=\frac{64}{N}+O(N^{-2}).
\quad}
\tag{13}
\]

For clarity, on $X\ge y/16$ the error in replacing $X^{-1}$ by $y^{-1}$ is bounded by a constant times $|X-y|/y^2$. The established estimate $\|X-y\|_2=O(y/\sqrt M)$ and fixed-chaos moments of $C$ make its expectation $O(q_N/\sqrt M)=O(N^{-3})$. On the complement, $\tau|[H,W]|^2/X\le4\|H\|^2$ and the exponentially small probability suffice.

A fourth transfer moment bound distinguishes this spread from an arbitrarily small amount of weight at macroscopic energy difference. Let $D_2=[H,[H,B_4]]$. Its Gaussian chaos decomposition has orders four and two. The second-chaos part is exactly

\[
(D_2)^{[2]}=q_NB_4-t_NB_8,
\qquad t_N=\frac{192(N-8)}M.
\tag{14}
\]

To obtain (14), write the annihilation part of multiplication by $H$ as $M^{-1/2}\sum_A[Q_A,\partial_{J_A}C]$. The first derivative term gives $4\alpha_{N,4}B_4$. The remaining term counts quartic labels meeting one endpoint in two elements and the other in odd size. For endpoints intersecting in two elements the count is

\[
n_2=4\binom{N-6}{2}+4(N-6)+4,
\]

and for disjoint endpoints it is $n_0=24(N-8)$. Hence this remaining term is $-8(n_2B_4+n_0B_8)/M$. The identity $\alpha_{N,4}M-2n_2=4\binom{N-6}{3}$ proves (14).

Put

\[
\alpha_6=\frac{6\binom{N-6}{3}+20(N-6)}M
=\frac{24}{N}+O(N^{-2}).
\]

For any degree-six Clifford matrix, averaging the squared commutator with the quartic directions multiplies its squared Hilbert–Schmidt norm by $4\alpha_6$. Since $C$ is pure third chaos, the Gaussian creation estimate gives

\[
\mathbb E\tau\bigl|(D_2)^{[4]}\bigr|^2
\le16\alpha_6\,\mathbb E\tau(C^*C).
\tag{15}
\]

One direct justification of the factor four from Gaussian creation is to represent $C$ by a symmetric third-chaos tensor: symmetrizing its tensor product with one Gaussian coordinate cannot increase its norm, while the chaos isometry changes $3!$ to $4!$. The additional factor $4\alpha_6$ is the Clifford commutator average.

The two chaos orders are orthogonal, and $B_4,B_8$ are trace-orthogonal. Moreover $\mathbb E\tau B_8^2=2\binom{N-4}{4}/M=:y_8\le2$. Thus

\[
\mathbb E\tau D_2^2
\le y(16\alpha_6q_N+q_N^2)+t_N^2y_8.
\]

Normalize by $X$ as for (13). The exceptional set is controlled by $\tau D_2^2/X\le16\|H\|^4$. This proves

\[
\boxed{\quad
\mathbb E_{\pi_N}\Delta^4
\le\frac{28672+o(1)}{N^2}.
\quad}
\tag{16}
\]

The constant comes from $16\cdot24\cdot64+64^2=28672$; the $B_8$ term is lower order. No claim of sharpness is made.

## Consequence for the interval and diagonal parts

Equations (13)–(16) imply, for every fixed $0<\theta<1$,

\[
\liminf_N\pi_N\left\{\Delta^2\ge\theta\,\mathbb E_{\pi_N}\Delta^2\right\}
\ge\frac{(1-\theta)^2}{7}.
\tag{17}
\]

Also $\pi_N\{|\Delta|>L/\sqrt N\}\le(64+o(1))/L^2$. Thus a nonvanishing portion of the actual $W$ pair weight lives on energy transfers of order $N^{-1/2}$. It is not merely an upper bound on a possibly negligible tail.

Almost-sure simplicity identifies $\Delta=0$ with the diagonal pair contribution. Cauchy–Schwarz with (13)–(16) yields the nontrivial upper bound

\[
\boxed{\quad
\limsup_N\mathbb E\frac{\sum_i|W_{ii}|^2}{DX}\le\frac67.
\quad}
\tag{18}
\]

This does not show that diagonal mass tends to zero. It rules out an asymptotically entirely diagonal interval measure.

The interval law is also close to its endpoint law in a transport metric:

\[
W_2(\widehat\nu_N,\mu_N^W)^2
\le\frac1{12}\mathbb E_{\pi_N}\Delta^2=O(N^{-1}).
\tag{19}
\]

Couple an interval point to its nearer endpoint; each endpoint is selected half the time, and the mean squared distance on a segment is its squared length divided by twelve. Both marginals of $\pi_N$ equal $\mu_N^W$, proving (19).

## Remaining background question

The bounds (2)–(4) use actual SYK algebra to shrink the possible central mass of $\widehat\nu_N$. The commutator calculation separately gives a typical energy-transfer scale and excludes a wholly diagonal explanation. These results do not control the signed transform of the remaining polynomially small central mass after multiplication by $D^2/M$. In particular, the upper bound (4) is still far larger than the exponentially small mass that could produce a finite real background in the earlier construction.

The next useful improvement would need quantitative information on the short-interval component or on the variation of its endpoint-weighted density inside the $N^{-2+\delta}$ window. Repeating global moment estimates alone would not provide that information.
