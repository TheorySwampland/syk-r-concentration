# Collective-mode sum

Date: 2026-11-15. The result in this note is an exact Clifford-combinatorial estimate, with a complete derivation. Its application to a spectral sigma model remains conditional. In particular, this note does not justify a saddle-point reduction or prove the Sine$_2$ limit.

Subsequent exploration identifies an [order-one nonlinear contraction](nonlinear-obstruction.md) despite the small sum proved here. The quadratic estimate remains valid; it cannot control the complete nonlinear action by itself.

## Result

Let $N=8k+2\ge18$, $M=\binom N4$, and $D=2^{N/2-1}$. Define

\[
\mathcal S(X)=\frac1M\sum_{|A|=4}\Gamma_AX\Gamma_A
\]

on the positive-parity block, where $\Gamma_A=-\prod_{i\in A}\gamma_i$. Its eigenvalues on even Clifford grades are

\[
\kappa_p=\frac1M\sum_{j=0}^4(-1)^j\binom pj\binom{N-p}{4-j}
=\frac{x^4-(6N-8)x^2+3N(N-2)}{N(N-1)(N-2)(N-3)},\qquad x=N-2p.
\]

Use the representatives $p=0,2,\ldots,N/2-1$, each with multiplicity $\binom Np$. They exhaust the block operator space:

\[
\sum_{\substack{0\le p<N/2\\p\text{ even}}}\binom Np=D^2.
\]

The $p=0$ mode is the identity and has $\kappa_0=1$. For the other modes set

\[
\Pi_p(t)=\frac{\kappa_p}{1-\kappa_p-it\kappa_p},\qquad
Q_N=\frac1{D^2}\sum_{\substack{2\le p<N/2\\p\text{ even}}}\binom Np\,\Pi_p(0)^2.
\]

Then

\[
\boxed{\quad Q_N=\frac1M+\frac{12\binom{N-4}{2}}{M^2}+O(N^{-8})
=\frac1M\bigl(1+O(N^{-2})\bigr).\quad}
\]

In particular $Q_N\sim24N^{-4}$. For every real $t$,

\[
\frac1{D^2}\sum_{p>0}\binom Np|\Pi_p(t)|^2\le Q_N.
\]

At microscopic $|t|=O(D^{-1})$, the complex squared sum also has the same leading asymptotic:

\[
\frac1{D^2}\sum_{p>0}\binom Np\Pi_p(t)^2
=Q_N+O(N^3|t|).
\]

The degree-two mode has gap of order $N^{-1}$, but its entire contribution to $Q_N$ is only $O(N^4D^{-2})$. Thus the slowest fixed-grade modes are exponentially negligible in this normalized sum; the leading $N^{-4}$ contribution comes from the aggregate of the many typical grades.

## Block multiplicity

Even Clifford monomials restrict to a basis of the positive-parity operator algebra after identifying complementary index sets. The proportionality between the restrictions of $\Gamma_B$ and $\Gamma_{B^c}$ has a nonzero scalar phase, so it does not affect their covariance eigenvalue. Since quartic $A$ has even cardinality,

\[
(-1)^{|A\cap B|}=(-1)^{|A\cap B^c|},
\]

and $\kappa_p=\kappa_{N-p}$. Here $N/2=4k+1$ is odd, so there is no even middle grade requiring an extra factor of two. Choosing even $p<N/2$ takes exactly one element from every complementary pair. This is why the normalization is $D^2=2^{N-2}$ and not the full Clifford dimension.

Equivalently, let $B$ be uniform among all even subsets of $[N]$. Every complement-invariant function has the same normalized average over $B$ as over the chosen block basis. In particular, if

\[
\langle F\rangle_N=\frac1{D^2}\sum_{\substack{0\le p<N/2\\p\text{ even}}}\binom Np F(\kappa_p),
\]

then $\langle F\rangle_N=\mathbb E[F(\kappa_{|B|})]$.

## Exact moment identity

For an even subset $A$, put $\chi_A(B)=(-1)^{|A\cap B|}$. Averaging over even $B$ gives

\[
\mathbb E_B\chi_A(B)=\mathbf1_{A=\varnothing\text{ or }A=[N]}.
\]

Since $\kappa_{|B|}=M^{-1}\sum_{|A|=4}\chi_A(B)$, its $r$th moment counts ordered $r$-tuples of quartic subsets whose symmetric difference is empty or full. If $4r<N$, the full-set possibility is absent. Consequently,

\[
\mu_1:=\langle\kappa\rangle_N=0,\qquad
\mu_2:=\langle\kappa^2\rangle_N=\frac1M.
\]

For the third moment, fixing $A_1$ leaves $A_3=A_1\triangle A_2$. This has cardinality four exactly when $|A_1\cap A_2|=2$. There are $\binom42\binom{N-4}{2}$ possibilities for $A_2$. Hence, for $N\ge18$,

\[
\boxed{\quad\mu_3=\frac{6\binom{N-4}{2}}{M^2}.\quad}
\]

The fourth moment also has a short exact formula. If $T=A_1\triangle A_2$ has size $2j$, then the number of ordered quartic pairs with this fixed symmetric difference is

\[
r(T)=\binom{2j}{j}\binom{N-2j}{4-j},\qquad 0\le j\le4.
\]

The choices are $A_1\cap T$ and the common part $A_1\cap A_2$, respectively. Pairing two such ordered pairs yields

\[
\boxed{\quad
\mu_4=\frac1{M^4}\sum_{j=0}^4\binom N{2j}
\left[\binom{2j}{j}\binom{N-2j}{4-j}\right]^2
=O(N^{-8}).\quad}
\]

The order follows term by term: each numerator summand is $O(N^8)$, while $M^4$ is of order $N^{16}$. More precisely, $N^8\mu_4\to368064$.

These identities concern the deterministic covariance map. They do not assume anything about SYK eigenvectors or spectral universality.

## Denominator bound

For $2\le p\le N/2$, the probability that a random quartic subset meets a fixed $p$-subset in exactly one element gives

\[
1-\kappa_p
=2\mathbb P(|A\cap B|\text{ odd})
\ge\frac{2p\binom{N-p}{3}}{\binom N4}
\ge\frac{p(N-4)}{(N-1)(N-3)}
\ge\frac{p}{2N}\ge\frac1N.
\]

The last inequalities hold for $N\ge10$. Thus every nonidentity denominator is bounded away from zero at least polynomially. Also $|\kappa_p|\le1$ because it is an average of signs.

For central grades $N/4\le p\le N/2$, write $x=N-2p$, so $|x|\le N/2$. The denominator of the displayed quartic polynomial is at least $N^4/2$ for $N\ge10$. Dropping its negative quadratic term gives

\[
\kappa_p\le\frac18+\frac6{N^2}<\frac12.
\]

The numerator, viewed as a quadratic in $x^2$, has minimum $-6N^2+18N-16\ge-6N^2$. Therefore $\kappa_p\ge-12/N^2>-1/2$. We have proved

\[
|\kappa_p|\le\frac12\qquad(N/4\le p\le N/2).
\]

The complementary grade range has exponentially small normalized multiplicity. A binomial tail bound, followed by conditioning on even parity, gives

\[
\frac1{D^2}\sum_{\substack{0\le p<N/4\\p\text{ even}}}\binom Np
\le4e^{-N/8}.
\]

Indeed the block average equals the even-conditioned binomial law folded around $N/2$, and conditioning increases any probability by at most two. No spectral probability estimate is involved.

## Sum estimate

For real $a<1$,

\[
\frac{a^2}{(1-a)^2}
=a^2+2a^3+\frac{a^4(3-2a)}{(1-a)^2}.
\]

The remainder is nonnegative and is at most $16a^4$ when $|a|\le1/2$. On the noncentral, nonidentity grades, the preceding denominator bound makes its absolute value at most $N^2+3$. The identity mode has normalized weight $D^{-2}$ and contributes $3D^{-2}$ to $\mu_2+2\mu_3$, but is excluded from $Q_N$. Hence

\[
Q_N=\mu_2+2\mu_3-3D^{-2}
+O\left(\mu_4+N^2e^{-N/8}\right),
\]

which proves the boxed asymptotic. The proof even gives the explicit one-sided bound

\[
0\le Q_N-\left(\frac1M+\frac{12\binom{N-4}{2}}{M^2}-3D^{-2}\right)
\le16\mu_4+4(N^2+3)e^{-N/8}.
\]

For real $t$,

\[
|1-\kappa_p-it\kappa_p|^2
=(1-\kappa_p)^2+t^2\kappa_p^2\ge(1-\kappa_p)^2,
\]

which proves the uniform absolute-square bound. Finally,

\[
\left|\frac{d}{dt}\Pi_p(t)^2\right|
\le\frac{2|\kappa_p|^3}{(1-\kappa_p)^3}\le2N^3.
\]

Integrating and summing with normalized multiplicities proves the $O(N^3|t|)$ estimate. This error is exponentially small when $|t|=O(D^{-1})$.

## Slow mode and missing numerator

The exact degree-two eigenvalue is

\[
\kappa_2=1-\frac{16(N-4)}{N(N-1)}.
\]

Its multiplicity is $\binom N2$. Its contribution to $Q_N$ is asymptotic to

\[
\frac{N^4}{512D^2},
\]

which is exponentially small. The same conclusion holds for any fixed finite collection of low even grades.

A superficially similar sum behaves differently:

\[
\frac1{D^2}\sum_{p>0}\binom Np\frac1{(1-\kappa_p)^2}=1+O(N^{-4}).
\]

To see this, expand $(1-a)^{-2}=1+2a+3a^2+O(|a|^3)$ on the central grades and use the same tail estimate; $\mu_1=0$, $\mu_2=M^{-1}$, and $\langle|\kappa|^3\rangle_N=O(N^{-6})$. The latter follows directly from the quartic polynomial and the bounded moments of $(N-2|B|)/\sqrt N$ under the even-conditioned binomial law. Thus inverse-gap counting alone leaves an order-one quantity. The numerator $\kappa_p$ in $\Pi_p$ is essential for the vanishing result.

## Physical implication and remaining gap

The propagator is motivated by equations (34), (35), and (39) of [Altland–Bagrets, *Quantum ergodicity in the SYK model*](https://arxiv.org/html/1712.05073). The combinatorial estimate above was derived directly from the exact Clifford map and does not inherit their field-theory approximation.

If a justified spectral reduction produced a massive-mode correction proportional to

\[
\frac{\Delta_N^2}{\gamma_N^2}\sum_{p>0}\binom Np\Pi_p(\omega/\gamma_N)^2,
\qquad \Delta_N=(Dc_N)^{-1},
\]

then its absolute value would be at most $Q_N/(c_N\gamma_N)^2$. Provided $c_N\gamma_N$ stays bounded away from zero, this tends to zero like $N^{-4}$. This answers a concrete concern within that proposed route: the number of modes and the $N^{-1}$ slow gap do not by themselves force an order-one quadratic correction at mean-spacing scale.

The premise remains unproved for the actual eigenvalue process. In particular, this result does not control nonlinear couplings of collective modes, justify any replica continuation or integration contour, identify the exact central density, or establish convergence of all local counting statistics. Some exact $\kappa_p$ are negative, so interpreting $\gamma_N(\kappa_p^{-1}-1)$ as a positive relaxation rate for every mode also requires additional care. The algebraic estimate remains valid for these negative eigenvalues and for zero eigenvalues, for which $\Pi_p(t)=0$ by its nonsingular rational definition.

## Arithmetic check

One exact rational calculation with Python's standard library (`uv run python`) checked $\mu_2$, $\mu_3$, and the pair-counting formula for $\mu_4$ against the complete grade sum at $N=18,26,34,50,82,130$. All identities agreed exactly. Selected values of $MQ_N$ were $1.38658$, $1.15313$, $1.02159$, and $1.00847$ at $N=18,34,82,130$, respectively. This is a small arithmetic check of the formulas; the asymptotic statement follows from the preceding proof.
