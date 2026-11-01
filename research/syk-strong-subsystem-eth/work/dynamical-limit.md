# A slowly growing-time dynamical limit

Status: a complete argument is proposed below for an annealed large-$N$ Liouvillian spectral limit and a positive time-average relaxation estimate at physical times of order $\log\log N$. The argument has not received independent review. It does not control the worst eigenstate or prove the research target. The new estimate concerns the static Gaussian quartic ensemble, without replacing the disorder by a Brownian process.

The complete entry and current report were read before this batch. The proof below develops the rooted Wick expansion beyond the regularity bounds of [the preceding batch](time-moment-route.md).

## Statement

Write $K_N=\sqrt N H_N$ and let $A$ be a fixed Hermitian unitary Clifford monomial of degree $s\ge1$. For an even $s$, use the positive-parity normalized trace $\tau_+$; the same annealed limits can be formulated using the full normalized trace. Define

$$
\mathcal A_t=\frac1t\int_0^t e^{iuK_N}Ae^{-iuK_N}\,du.
$$

Thus $\mathcal A_t$ is the target-normalization time average at time $T=\sqrt N\,t$.

There is a symmetric probability measure $\mu$ such that the disorder-averaged local Liouvillian spectral measure converges to

$$
\mu_s=\mu^{*s}.
\tag{1}
$$

The measure $\mu$ is determined by its moments, has variance $16$, and satisfies the global Stieltjes-transform equation

$$
\boxed{
m_\mu(z)=-\frac1{z+16m_{\mu^{*3}}(z)},
\qquad m_\sigma(z)=\int\frac{d\sigma(x)}{x-z},
\quad\operatorname{Im}z>0.
}
\tag{2}
$$

Its interval masses obey

$$
\sup_a\mu_s([a-\eta,a+\eta])
\le C_0\sqrt\eta,
\qquad C_0=(20/16)^{1/4},\quad\eta>0.
\tag{3}
$$

In particular, for every fixed $t>0$,

$$
\lim_{N\to\infty}\mathbb E\tau_+(\mathcal A_t^2)
=\int\operatorname{sinc}^2(t\omega/2)\,d\mu_s(\omega)
\le C t^{-1/2}.
\tag{4}
$$

Moreover, for a sufficiently small constant $c_s>0$ and $t_N=c_s\log\log N$,

$$
\boxed{
\mathbb E\tau_+(\mathcal A_{t_N}^2)
\le C_s(\log\log N)^{-1/2}
+C_s e^{-c_s'\sqrt{\log N}}.
}
\tag{5}
$$

Since $\|\mathcal A_t\|\le1$, the right side also bounds $\mathbb E\tau_+|\mathcal A_{t_N}|^{2p}$ for every integer $p\ge1$. It gives convergence to zero of each fixed positive Schatten moment, including in disorder probability by Markov's inequality. It does not give a useful decay of the $2p$th root when $p\asymp N/\log N$.

The same estimate has a positive energy-transfer interpretation. Since $\operatorname{sinc}^2(x/2)$ is bounded below by a positive absolute constant for $|x|\le1$, (5) implies

$$
\mathbb E_J\frac1D\sum_{i,j}|A_{ij}|^2
\mathbf1_{\{|E_i-E_j|\le1/(\sqrt N\,t_N)\}}
\le C_s(\log\log N)^{-1/2}.
\tag{5a}
$$

Thus the positive normalized transition weight in a strip of width $1/(\sqrt N\log\log N)$ tends to zero. This averages over source and target eigenstates; it is not a uniform bound on any individual row or coherent vector. For an independent normalized Gaussian cubic observable, averaging its coefficients reduces the corresponding transition measure to the $s=3$ monomial measure by permutation invariance, so the same averaged conclusion applies to the cubic bath coupling, with its total variance included as a prefactor.

## Positive spectral measure and uniform moment bound

Let $\mathcal L_N=\operatorname{ad}_{K_N}$. Its action on normalized Hilbert–Schmidt space is self-adjoint. The spectral measure with cyclic vector $A$, averaged over disorder, is denoted $\mu_{N,s}$. It is a probability measure because $\tau_+(A^\dagger A)=1$. For even $s$, this is equivalently the positive weighted energy-difference measure

$$
\mu_{N,s}
=\mathbb E_J\frac1D\sum_{i,j}|A_{ij}|^2
\delta_{\sqrt N(E_i-E_j)},
\qquad D=2^{N/2-1}.
$$

For odd $s$, one may use the full trace, or the corresponding source-sector Hilbert–Schmidt space. Only the single-Majorana limit is used as an intermediate construction. Gaussian sign symmetry makes the averaged measure symmetric. Its even moments are

$$
m_{N,s,2r}=\mathbb E\tau_+\bigl(A\mathcal L_N^{2r}A\bigr)
=\mathbb E\|\mathcal L_N^rA\|_{2,+}^2.
$$

The path proof of the previous batch applies to odd as well as even initial degree, because a quartic support anticommutes with a monomial precisely when their intersection is odd. It gives

$$
m_{N,s,2r}\le B_{s,r}:=(2r-1)!![16(s+2r)]^r.
\tag{6}
$$

Every Wick term has each interaction label an even number of times, so its final Clifford support is the initial support. Its trace contribution is a scalar, independent of the parity sector. Thus the annealed moment calculation below applies to the selected sector as well as the full trace.

The estimate is uniform in $N,r$. In particular, with $L_s=8e(s+2)$,

$$
\frac{B_{s,r}}{(2r)!}
=\frac{[8(s+2r)]^r}{r!}\le L_s^r.
\tag{7}
$$

This supplies uniform exponential moments in a fixed neighborhood of zero and a uniform complex strip of analyticity for the characteristic functions.

## Leading rooted path

Expand $\mathcal L_N^{2r}$ and pair its $2r$ Gaussian coupling slots. Scan the paired word from the first commutator to the last. A quartet is called fresh when, at its first occurrence, it contains exactly one previously seen index, this index is in the current active monomial support, and its other three indices have not appeared previously. Repeated occurrences of that quartet are then forced by the Wick pairing.

For fixed $r$, these are precisely the leading assignments. Each first occurrence must contain an active index. A fresh occurrence has three freely chosen new indices and contributes order $N^3$ label choices. A nonfresh first occurrence contains at least two previously seen indices and has only order $N^2$ choices. The coefficient variance is $N/M\asymp24N^{-3}$, where $M=\binom N4$.

Every fresh quartet attaches to one active vertex and creates three new vertices. The resulting incidence graph is a forest rooted at the $s$ initial indices. A nonzero commutator flips the quartet support in the active set. A quartet appearing for a second time is allowed only if its intersection with that active set is odd.

The phase of a paired Clifford word is the product of commutation signs for crossing pairs. The recursive description below shows that surviving fresh paths have no crossing of intersecting interaction supports. Their phases are therefore positive.

### Why the first root edge must close after its children return

Start with one active root index. The first quartet consumes it and creates three active child indices. Consider the second occurrence, or closure, of this first quartet. Removing that quartet from the fresh incidence forest separates the original root component and three child components.

After closure, every subsequent interaction lies entirely in one of these components, including its subsequently created fresh vertices. A later fresh quartet cannot merge two previously existing components, since it has only one old vertex. A quartic interaction in one component commutes with the monomial factors supported in other components.

The final active support must be the original root. Consequently each child component must finish as the identity. A nonzero sequence of Clifford commutators internal to a component cannot turn a nonidentity monomial into the identity: at the final step that would do so, the interaction support would equal the current support, and the commutator would be zero. Therefore each child component must already be the identity immediately after the first quartet closes.

It follows that immediately before this closure each child component is exactly its initial child Majorana. In a fresh incidence tree, that return also means that every edge opened in the child component has closed. Indeed, a nonempty set of open edges has an edge of maximal depth, whose fresh leaf vertices survive in the symmetric difference. It cannot have empty symmetric difference.

Thus the interior of the first root pair consists of three complete child-root histories, arbitrarily interleaved. The remaining word after the first root pair closes is another complete single-root history. This proves the first-return decomposition at arbitrary fixed Wick order, including reuse of interaction labels at their second occurrence and arbitrary interleaving between child components.

### Recurrence

Let $a_r$ be the signed fresh-path count for one root with $r$ Wick pairs, before the scalar normalization $16^r$, and put $a_0=1$. The preceding argument shows that the count is positive and obeys

$$
\boxed{
a_{r+1}=\sum_{k=0}^r a_{r-k}
\sum_{i+j+\ell=k}
\frac{(2k)!}{(2i)!(2j)!(2\ell)!}\,a_i a_j a_\ell.
}
\tag{8}
$$

The multinomial factor interleaves the three child histories. There is no interleaving with the remaining root history, which starts only after the first pair closes.

For $s$ initial roots, their fresh forests never merge. Quartic interactions in distinct root components have disjoint support and commute. Their complete histories can be interleaved arbitrarily, giving

$$
a_{s,r}=\sum_{r_1+\cdots+r_s=r}
\frac{(2r)!}{\prod_{j=1}^s(2r_j)!}
\prod_{j=1}^sa_{r_j}.
\tag{9}
$$

One quartet supplies the factor $4$ from its two commutators and a further factor $4$ from $(N/M)(N^3/6)\to4$. Hence the limiting moments are

$$
m_{s,2r}=16^r a_{s,r}.
\tag{10}
$$

## Finite-order error

The argument also gives a usable error dependence. For fixed $s$, sufficiently large $N$, and $1\le r\le\sqrt N$,

$$
\boxed{
|m_{N,s,2r}-16^ra_{s,r}|
\le\frac{32r(s+r)}N B_{s,r}.
}
\tag{11}
$$

Here is the counting bound behind this estimate. A nonzero paired word has $2r$ steps, each changing the active size by $\pm2$, and returns to the initial support because every quartet occurs an even number of times. It therefore has exactly $r$ increasing steps and active size at most $s+2r$. The set of all previously seen indices has size at most $s+3r$, because each first occurrence contains at least one old active index. A nonfresh quartet must contain an active index and at least one additional previously seen index. Its number of choices is at most

$$
\frac12(s+2r)(s+3r)N^2.
$$

At every other first occurrence retain the coarse bound $b=4(s+2r)M/N$. For $N\ge8$, $M\ge N^4/64$, so the ratio of the nonfresh count to $b$ is at most $8(s+3r)/N$. Summing over the at most $r$ first occurrences, Wick pairings and commutator signs bounds the entire nonfresh contribution by $8r(s+3r)B_{s,r}/N\le24r(s+r)B_{s,r}/N$. This includes assignments in which two different Wick pairs happen to receive the same quartet label. Prefixes whose active size exceeds $s+2r$ cannot complete to a nonzero paired word and are discarded.

For the all-fresh part, every canonical path has exactly

$$
\prod_{j=0}^{r-1}\binom{N-s-3j}{3}
$$

assignments of its fresh triples, independently of its attachment history. Its exact normalization relative to $16^r$ is therefore

$$
d_{N,s,r}
=\prod_{j=0}^{r-1}\left[\frac{N}{4M}\binom{N-s-3j}{3}\right].
$$

Each factor of this product is exactly

$$
\frac{(N-s-3j)(N-s-3j-1)(N-s-3j-2)}{(N-1)(N-2)(N-3)}.
$$

For sufficiently large $N$ and $r\le\sqrt N$ all factors lie in $[0,1]$. The elementary inequality $1-\prod_jx_j\le\sum_j(1-x_j)$ gives

$$
0\le1-d_{N,s,r}
\le\frac{3r(s-1)+(9/2)r(r-1)}{N-3}
\le\frac{8r(s+r)}N.
$$

The fresh count is bounded by $(2r-1)!!(s+2r)^r$, so its normalization error is at most $8r(s+r)B_{s,r}/N$. Combining the fresh and nonfresh contributions proves (11).

## Existence of the limiting measure

The uniform second moment gives tightness of $\mu_{N,s}$, and the uniform higher moments allow passage of every fixed moment along weakly convergent subsequences. Equations (10)–(11) identify those moments. The bound (6) gives

$$
\sum_{r\ge1}m_{s,2r}^{-1/(2r)}=\infty,
$$

so Carleman's criterion makes the limiting measure unique. Thus the whole sequence converges weakly. Equation (9) identifies the limit as the classical convolution $\mu_s=\mu^{*s}$, where $\mu=\mu_1$.

This proves convergence of the annealed autocorrelation at every fixed real time,

$$
\mathbb E\tau_+\bigl(A(t)A\bigr)
\longrightarrow C(t)^s,
\qquad C(t)=\int e^{it\omega}\,d\mu(\omega),
\tag{12}
$$

where $A(t)$ here evolves under $K_N$. No assumption about a generalized-free multi-time process is needed for this two-point statement.

## Global Dyson equation

The moment recurrence can be converted into a global resolvent equation without assuming convergence of an asymptotic power series at infinity. Let $\nu=\mu^{*3}$ and consider the self-adjoint operator

$$
\mathsf K=\begin{pmatrix}
0&4\langle1,\cdot\rangle\\
4\,1&M_x
\end{pmatrix}
\quad\text{on}\quad\mathbb C\oplus L^2(\nu),
$$

where $M_x$ is multiplication by $x$. The off-diagonal perturbation is bounded and rank two, so this is a self-adjoint perturbation of $0\oplus M_x$. The spectral measure $\widetilde\mu$ of the first basis vector has all moments, since $\nu$ does.

Excursions from the first basis vector, or equivalently the Schur-complement expansion at the level of formal moments, give

$$
\widetilde m_{2(r+1)}
=16\sum_{k=0}^r\widetilde m_{2(r-k)}\,\nu_{2k}.
$$

Together with $\widetilde m_0=1$, this is exactly (8) after restoring the powers of $16$. Hence $\widetilde\mu$ and $\mu$ have the same moments. Moment determinacy gives $\widetilde\mu=\mu$. The genuine resolvent Schur complement of $\mathsf K-z$ now proves (2) for every $\operatorname{Im}z>0$.

This equation agrees with the primary physics equation of Roberts–Stanford–Streicher, equation (3.13), after normalization; the exact source comparison is in [the dynamical source note](dynamical-source.md). Here its global measure interpretation follows from the rooted moment argument. Near zero time it is equivalent to

$$
C'(t)=-16\int_0^t C(t-u)C(u)^3\,du,
\qquad C(0)=1.
$$

## Quantitative absence of atoms

Fix $a\in\mathbb R$, $\eta>0$, and write $p=\mu([a-\eta,a+\eta])$. Symmetry gives the same mass in the interval centered at $-a$. Therefore

$$
\nu([a-3\eta,a+3\eta])\ge p^3,
\qquad \nu=\mu^{*3}.
$$

At $z=a+i\eta$, this implies

$$
\operatorname{Im}m_\nu(z)\ge\frac{p^3}{10\eta}.
$$

Equation (2), whose denominator has positive imaginary part, gives

$$
|m_\mu(z)|\le\frac{10\eta}{16p^3}.
$$

On the other hand $p\le2\eta\operatorname{Im}m_\mu(z)$. Combining the last two bounds gives $p^4\le20\eta^2/16$, proving (3) for $s=1$. Convolution with a probability measure cannot increase the maximum mass of an interval of fixed length, so it proves (3) for every $s$.

In particular, $\mu_s$ has no atoms. The square-root interval bound is stronger than that qualitative conclusion and is sufficient for a time-average decay rate.

## Positive relaxation estimate

The exact spectral identity is

$$
\mathbb E\tau_+(\mathcal A_t^2)
=\int\operatorname{sinc}^2(t\omega/2)\,d\mu_{N,s}(\omega).
\tag{13}
$$

For fixed $t$, weak convergence proves the limit in (4). Using $\operatorname{sinc}^2(t\omega/2)\le\min\{1,4/(t^2\omega^2)\}$, split the limiting integral at $|\omega|=1/t$ and then into dyadic shells. Equation (3) gives

$$
\int\operatorname{sinc}^2(t\omega/2)\,d\mu_s(\omega)
\le C_0\left(1+\frac{4\sqrt2}{1-2^{-3/2}}\right)t^{-1/2}.
\tag{14}
$$

This is a genuine decay estimate for a positive time-average moment, rather than an upper bound on how fast an operator can grow. It uses the static-disorder limiting Dyson equation.

## A slowly growing time window

The finite-order bound (11) permits a quantitative, although slow, passage to growing times. Let

$$
F_{N,s}(z)=\int e^{izx}\,d\mu_{N,s}(x),
\qquad F_s(z)=\int e^{izx}\,d\mu_s(x).
$$

Set $a_s=1/(4\sqrt{L_s})$, with $L_s$ from (7). That equation gives

$$
\int e^{a_s|x|}\,d\mu_{N,s}(x)
\le2\int\cosh(a_sx)\,d\mu_{N,s}(x)
\le\frac{32}{15},
$$

and the same bound holds for the limit. Both characteristic functions are analytic in a wider open strip and bounded by $32/15$ on $|\operatorname{Im}z|\le a_s$. Their difference is bounded by $5$ there.

On $|z|\le a_s$, insert (11) in the even Taylor series up to $r=\lfloor\sqrt N\rfloor$. The remaining terms have a geometric tail by (7), and the error sum is bounded by

$$
\frac{32}{N}\sum_{r\ge1}r(s+r)16^{-r}
+2\sum_{r>\lfloor\sqrt N\rfloor}16^{-r}.
$$

Thus $|F_{N,s}-F_s|\le C_s/N$ on that disk. Set $\rho_s=a_s/4$. Every disk of radius $4\rho_s$ centered on the real axis stays in the bounded analytic strip. Hadamard's three-circle inequality gives

$$
M(2\rho_s)\le M(\rho_s)^{1/2}M(4\rho_s)^{1/2}.
$$

A disk of radius $\rho_s$ shifted by $\rho_s$ is contained in the preceding disk of radius $2\rho_s$. After $k$ steps the small-disk bound is at most $5(C_s/(5N))^{2^{-k}}$. At most $\lceil t/\rho_s\rceil$ steps cover $[-t,t]$ in either direction. Consequently, for sufficiently large $N$,

$$
\sup_{|u|\le t}|F_{N,s}(u)-F_s(u)|
\le5\exp\left[-\frac14\log N\,2^{-t/\rho_s}\right]
\tag{15}
$$

Take $t_N=c_s\log\log N$ with

$$
c_s=\frac{\rho_s}{2\log2}=\frac1{32\log2\sqrt{L_s}}.
$$

The right side of (15) is then at most $5e^{-\sqrt{\log N}/4}$.

Finally,

$$
\mathbb E\tau_+(\mathcal A_t^2)
=\frac2{t^2}\int_0^t(t-u)F_{N,s}(u)\,du.
$$

The integral kernel has total mass one. Combining (14)–(15) proves (5). This analytic continuation uses a uniformly bounded characteristic function in a strip, not an uncontrolled continuation of the raw Wick series to long real time.

## Recorded finite combinatorial calculation

The script [rooted_moment.py](rooted_moment.py) independently enumerates the finite canonical fresh-path description, including commutation signs. Its retained output is [rooted-moment.json](rooted-moment.json). Run:

```sh
uv run research/syk-strong-subsystem-eth/work/rooted_moment.py --max-pair 5 --size 1 2
```

The resulting coefficients, after dividing the $2r$th moment by $16^r$, are

| Initial degree | $r=1$ | $r=2$ | $r=3$ | $r=4$ | $r=5$ |
| --- | --- | --- | --- | --- | --- |
| $s=1$ | 1 | 4 | 37 | 640 | 17968 |
| $s=2$ | 2 | 14 | 194 | 4472 | 155696 |

These values agree with (8)–(9). The sixth moment already excludes identifying the single-Majorana limit with $\operatorname{sech}^2(\sqrt8t)$: that ansatz would give coefficient $34$ instead of $37$. The finite computation is useful evidence for the combinatorial description; it is not being used in place of the arbitrary-order first-return argument.

## Remaining strong-ETH gap

Equation (5) proves slow, annealed relaxation of a positive local time-average moment for the actual Gaussian ensemble. It does not supply the estimate needed to absorb $D\asymp e^{(\log2)N/2}$ eigenstates. Even though the same upper bound applies to every $2p$th moment, its $2p$th root tends to one at $p\asymp N/\log N$.

The moment-limit argument above proves a two-point function. It does not establish a generalized-free multi-time limit, uniform control of $2p$-time correlations, or a small operator norm of $\mathcal A_t$. Those are separate statements. A continuation toward strong ETH must retain the dependence on $p$, beyond the two-point limiting measure and beyond the slowly growing-time analytic propagation used here.

Fourth-batch update: [multitime-route.md](multitime-route.md) establishes quantitative scalar CAR and a Pfaffian multi-time approximation in an explicit increasing-word range. It also proves that the central-band compression of the one-mode time average has norm tending to one at a sufficiently small constant times $\sqrt N\log\log N$ in the target normalization. Thus the trace relaxation proved here coexists with almost fully polarized coherent band vectors; the exact eigenstate supremum remains unresolved.
