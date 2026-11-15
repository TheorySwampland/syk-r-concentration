# Nonlinear contraction obstruction

Date: 2026-11-15. This note proves an algebraic obstruction to treating all nonlinear collective-mode contractions as small in fixed-$q=4$ SYK. It does not refute microscopic universality. The calculation identifies a specific sign average that remains of order one, including at fixed nonzero external Clifford grade.

## Result

Let $M=\binom N4$ and let $A_1,\ldots,A_r$ be independent uniform quartic subsets of $[N]$. For even subsets define the commutation character

\[
\chi(A,B)=(-1)^{|A\cap B|}.
\]

Fix an even external subset $\mu$ of cardinality $p$. Set

\[
F_{r,N}(\mu)=\mathbb E\left[
\prod_{1\le i<j\le r}\chi(A_i,A_j)
\prod_{i=1}^r\chi(A_i,\mu)
\right].
\]

Write

\[
\kappa_p=\mathbb E_A\chi(A,\mu),\qquad
\alpha=\mathbb P(\chi(A_1,A_2)=-1)
=\frac{4\binom{N-4}{3}+4\binom{N-4}{1}}M.
\]

Then, uniformly in $\mu$,

\[
\boxed{\quad
|F_{r,N}(\mu)-\kappa_p^r|
\le2\binom r2\alpha.\quad}
\]

For fixed $r$ and $p$, this implies $F_{r,N}(\mu)\to1$. A direct bound gives the slightly broader statement

\[
0\le1-F_{r,N}(\mu)
\le\frac{16r(r-1)+8rp}{N}.
\]

Thus $F_{r,N}(\mu)\to1$ whenever $r^2+rp=o(N)$, not merely when $r,p$ are fixed. In particular, at any fixed nonlinear order $r=2k$ and fixed nonzero external grade, this coefficient is not of order $M^{-k}$.

## Sign-average proof

Let $C=\prod_{i<j}\chi(A_i,A_j)$ and $E=\prod_i\chi(A_i,\mu)$. Both take values in $\{\pm1\}$. If all quartic pairs commute, then $C=1$. Therefore

\[
|\mathbb E[CE]-\mathbb E[E]|
\le\mathbb E|C-1|
\le2\sum_{i<j}\mathbb P(\chi(A_i,A_j)=-1)
=2\binom r2\alpha.
\]

Independence of the $A_i$ gives $\mathbb E[E]=\kappa_p^r$. This proves the first bound without assuming independence between different commutation events.

For the second bound, a product sign can be negative only if at least one of its factors is negative. Each pair has anticommutation probability at most its expected intersection size, $16/N$. Each external factor has negative-sign probability at most $4p/N$. A union bound proves the displayed estimate. Fixed quartic sets mostly commute, so their signs cannot be modeled as independent unbiased signs in this calculation.

## Exact first nonlinear coefficient

For $r=2$, averaging first over the second quartic subset gives

\[
\boxed{\quad
F_{2,N}(\mu)
=\frac1M\sum_{|A|=4}\chi(A,\mu)\kappa_{|A\triangle\mu|}
=\frac1M\sum_{j=0}^4(-1)^j\binom pj\binom{N-p}{4-j}\kappa_{p+4-2j}.
\quad}
\]

Terms with impossible intersections are zero. This formula uses the same $\kappa_s$ for all even grades $s$, with $\kappa_s=\kappa_{N-s}$.

At $\mu=\varnothing$ the expression reduces exactly to

\[
F_{2,N}(\varnothing)=\kappa_4=1-2\alpha\longrightarrow1.
\]

The same nonvanishing phenomenon occurs for a genuine massive external mode: for fixed $p>0$,

\[
F_{2,N}(p)=1-\frac{16(p+2)}N+O_p(N^{-2}).
\]

To obtain this expansion, use $\kappa_s=1-8s/N+O_s(N^{-2})$ in the first exact formula, together with $\mathbb P(A\cap\mu\ne\varnothing)=O_p(N^{-1})$. Thus the identity external mode is not responsible for the obstruction.

There is a second useful exact expression. Define

\[
w_j=\frac{\binom4j\binom{N-4}{4-j}}M,\qquad
k_s(p)=\frac1{\binom Ns}\sum_{\ell=0}^s(-1)^\ell\binom p\ell\binom{N-p}{s-\ell}.
\]

Conditioning on $|A_1\cap A_2|=j$ makes their symmetric difference uniform among $(8-2j)$-subsets. Therefore

\[
F_{2,N}(p)=\sum_{j=0}^4(-1)^jw_jk_{8-2j}(p)
=\kappa_p^2-2\left[w_1k_6(p)+w_3k_2(p)\right].
\]

For example $k_s(2)=1-4s(N-s)/[N(N-1)]$, so the degree-two coefficient is explicitly rational in $N$.

## Relation to the proposed nonlinear estimate

In [Altland–Bagrets, *Quantum ergodicity in the SYK model*](https://arxiv.org/html/1712.05073), equation (45) contains the coefficient above with $r=2k$. Expanding each commutation sign of a product gives every pair factor $\chi(A_i,A_j)$ once, together with the external factor $\chi(A_1\triangle\cdots\triangle A_{2k},\mu)$. The accompanying random-sign estimate assigns a size of order $M^{-k}$. The exact calculation here disproves that estimate for fixed external grades. Appendix D first replaces the propagator by its leading covariance eigenvalue, so this observation concerns the resulting explicit coefficient; it does not by itself evaluate the complete nonlinear action with the full propagator.

Nor is the nonvanishing caused by accidentally retaining the internal identity mode. To see this exactly for $k=1$, use the block character calculation below. If both internal identity modes are excluded, the coefficient becomes

\[
F_{2,N}(p)-\frac2M\mathbf1_{p=4}+D^{-2},
\]

for canonical even $p<N/2$, $N\ge10$. It still tends to one at $p=2$ and at every other fixed nonzero grade.

## Block Fourier calculation

For $N=8k+2$, let $G$ be the group of even subsets modulo complementation. Its order is $L=D^2$, where $D=2^{N/2-1}$. The character $\chi$ descends to a nondegenerate bilinear pairing on $G$: the radical of the intersection pairing on even subsets consists precisely of the empty set and the full set. Also $\chi(u,u)=1$ for all $u\in G$.

Let $f$ be the uniform probability on the $M$ distinct quartic classes. Then

\[
\kappa_u=\sum_{a\in G}f(a)\chi(a,u),\qquad
f(a)=\frac1L\sum_{u\in G}\kappa_u\chi(a,u).
\]

Character orthogonality yields Parseval's identity

\[
\frac1L\sum_u\kappa_u^2=\sum_af(a)^2=\frac1M.
\]

On the other hand the bilinear, interacting contraction is

\[
\boxed{\quad
\frac1L\sum_{u,v\in G}\kappa_u\kappa_v\chi(u,v)
=\sum_{a,b}f(a)f(b)\chi(a,b)
=\kappa_4\longrightarrow1.\quad}
\]

For the first equality, insert the Fourier representations and use

\[
\frac1L\sum_{u,v}\chi(a,u)\chi(b,v)\chi(u,v)=\chi(a,b).
\]

The same calculation with external characters gives

\[
\frac1L\sum_{u,v}\kappa_u\kappa_v
\chi(u,v)\chi(u,\mu)\chi(v,\mu)=F_{2,N}(\mu).
\]

Removing the two hyperplanes $u=0$ and $v=0$ subtracts $2f(\mu)$ and adds back $L^{-1}$ for their intersection. This proves the internal-identity exclusion formula above.

Thus a small diagonal squared-mode sum does not control this nonlinear contraction. If $U_{uv}=\chi(u,v)/\sqrt L$, then $U$ is orthogonal and the bilinear contraction is $\kappa^TU\kappa/\sqrt L$. A direct norm estimate only bounds its absolute value by $\sqrt L/M=D/M$, which is useless here. The exact character phases align with the Fourier structure of the quartic covariance and leave an order-one term.

## Fourth moment and general moment

Let $\tau=D^{-1}\operatorname{Tr}_+$ and $H=M^{-1/2}\sum_AJ_A\Gamma_A$. Wick's formula gives three fourth-moment pairings. Two contribute one each. The crossed pairing contributes

\[
\frac1{M^2}\sum_{A,B}\tau(\Gamma_A\Gamma_B\Gamma_A\Gamma_B)
=\frac1{M^2}\sum_{A,B}\chi(A,B)=\kappa_4.
\]

Consequently

\[
\mathbb E\tau(H^4)=2+\kappa_4=3-2\alpha\longrightarrow3.
\]

The covariance satisfies $\mathcal S(I)=I$, so the scalar matrix-Dyson equation based solely on this identity has the variance-one semicircle as its solution, whose fourth moment is two. The crossed contraction is an explicit order-one correction to that scalar mean-field picture.

More generally, for any pairing $\pi$ of $2m$ positions, let $e(\pi)$ be the number of crossings of its chord diagram. Commuting the paired Clifford monomials together shows that its Wick contribution is the expectation of a product of $e(\pi)$ commutation signs. Thus

\[
1-2e(\pi)\alpha
\le \text{contribution of }\pi\le1.
\]

Summing the pairings and using

\[
\sum_{\pi}e(\pi)=\binom{2m}{4}(2m-5)!!
=\frac{m(m-1)}6(2m-1)!!
\]

gives, for fixed $m\ge2$,

\[
0\le(2m-1)!!-\mathbb E\tau(H^{2m})
\le\frac{\alpha m(m-1)}3(2m-1)!!.
\]

Every fixed crossing pattern survives as $N\to\infty$. The leading fixed-order moments are Gaussian, rather than a sum over noncrossing pairings alone. This is a direct algebraic explanation for the failure of an uncorrected semicircular saddle to describe the one-point density.

## Consequence for the research route

The earlier estimate $D^{-2}\sum_{u\ne0}(\kappa_u/(1-\kappa_u))^2\sim M^{-1}$ remains valid. It controls a particular diagonal quadratic sum. It cannot be promoted to small nonlinear error using only covariance moment bounds: the explicit character-coupled contraction above is already of order one before any difficult limit or contour issue appears.

A viable reduction would have to resum or otherwise control these coherent crossing contributions and match the Gaussian one-point profile before estimating the remaining microscopic fluctuation functional. This note establishes neither that such a resummation is impossible nor that the central Sine$_2$ prediction fails. It rules out the specific inference that random-sign cancellation makes every fixed nonlinear coefficient negligible for fixed quartic interaction.
