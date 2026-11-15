# Adaptive transfer limit and regulator bound

Date: 2026-11-15. The entry, coherent-endpoint note, and fixed-grade transfer law were reread for this batch. This note proves that the actual adaptive field $W$ has the same annealed transfer limit as a deterministic quartic monomial. The proof keeps the coupling dependence of $W$ throughout. It also gives a polynomial-regulator bound for the full coherent first-loop transform.

The subsequent [adaptive-transfer rate](adaptive-transfer-rate.md) makes the moment count uniform in order and proves Kolmogorov error \(O((\log\log N)^{-1/2})\). Its proof separately controls the random normalization and does not assume uniform inverse moments.

## Adaptive transfer law

Use

\[
H=M^{-1/2}\sum_AJ_AQ_A,\quad
B_4=P_4(H^2),\quad W=B_4-aH,\quad
a=\tau H^3/\tau H^2,
\]

\[
X=\tau W^2,\qquad y=\mathbb E\tau B_4^2=\frac{2\ell}{M},
\qquad \ell=6\binom{N-4}{2}.
\]

Define the probability measure

\[
\omega_N^W
=\mathbb E\frac1{DX}\sum_{i,j}|W_{ij}|^2
\delta_{\sqrt N(\lambda_j-\lambda_i)}.
\tag{1}
\]

Then

\[
\boxed{\qquad \omega_N^W\Longrightarrow\mu_4,\qquad}
\tag{2}
\]

where $\mu_4$ is the deterministic quartic transfer law in [liouvillian-limit.md](liouvillian-limit.md). For every fixed $n\ge1$,

\[
\boxed{\quad
\int x^{2n}\,\omega_N^W(dx)
=16^nC_{4,n}+O_n(N^{-1}).
\quad}
\tag{3}
\]

The constants are allowed to depend on the fixed moment order. No uniform-in-order remainder is asserted. In particular, the limiting second and fourth moments are $64$ and $13312$; this identifies the fourth moment that was previously bounded only from above in coherent-transfer.md.

## Why radial subtraction disappears from transfer moments

For $n\ge1$,

\[
\operatorname{ad}_H^{2n}(W)=\operatorname{ad}_H^{2n}(B_4),
\qquad
\tau H\operatorname{ad}_H^{2n}(B_4)=0.
\]

Thus, pathwise,

\[
\tau W\operatorname{ad}_H^{2n}(W)
=\tau B_4\operatorname{ad}_H^{2n}(B_4)
=\tau\bigl|\operatorname{ad}_H^n(B_4)\bigr|^2\ge0.
\tag{4}
\]

Only the random denominator $X$ remains to be treated after the Gaussian polynomial calculation. The numerator does not require an approximation of $W$ by an independent monomial.

## Seeded Wick count

Expand the two copies of

\[
B_4=M^{-1}\sum_{|A\cap B|=2}J_AJ_BQ_AQ_B
\]

in $\tau B_4\operatorname{ad}_H^{2n}(B_4)$. Call their ordered quartic pairs the left and right seeds. Every seed has two distinct labels, intersection size two, union size six, and output Clifford support of size four. There are $M\ell$ choices for the right seed.

There are $2n+4$ Gaussian factors, hence $n+2$ Wick pairs. First consider assignments in which distinct Wick pairs receive distinct quartic labels. Assign the right seed first. Every previously unseen label occurring in a nonzero commutator must meet the current Clifford support in odd size, so it introduces at most three new Majorana indices.

### Leading pairing

If the two left seed labels are paired directly with the two right seed labels, there are two pairings. After this matching, the commutator process begins and ends at the quartic monomial $Q_AQ_B$, up to its harmless real sign. Its four active support vertices evolve by exactly the fixed-grade $p=4$ recipe.

The two seed intersection vertices are already known but inactive. A leading new commutator label cannot use them: it must use one active old vertex and three entirely fresh vertices. Consequently the number of assignments for a leading symbolic recipe is

\[
M\ell\prod_{j=0}^{n-1}\binom{N-6-3j}{3}.
\]

Both cross-seed Gaussian pairings have the same positive seed normalization. Since $y=2\ell/M$, the normalized leading contribution is

\[
\frac{N^n}{yM^{n+2}}\,(2M\ell)\,4^n
\prod_{j=0}^{n-1}\binom{N-6-3j}{3}\,C_{4,n}
=\left(\frac{4N}{M}\right)^n
\prod_{j=0}^{n-1}\binom{N-6-3j}{3}\,C_{4,n}.
\tag{5}
\]

For fixed $n$, the prefactor tends to $16^n$ with error $O_n(N^{-1})$.

### Mixed seed pairing loses an index

Suppose instead that the left seed is not completely paired with the right seed. Every left seed label not present in the right seed must then occur at a commutator position: pairing the two labels inside the left seed would force them equal, contrary to their intersection size two.

There are two cases.

* If the seeds share exactly one label, the extra left-seed label has intersection size two with that already assigned common label. At its first commutator occurrence it therefore introduces at most two fresh indices, rather than three.
* If the seeds share no label, both left-seed labels first occur among the commutators. The later one has intersection size two with the earlier one and again introduces at most two fresh indices.

There are $n$ distinct labels beyond the two right-seed labels. Thus these mixed pairings use at most $6+3n-1$ free Majorana indices. The normalization $N^n/(yM^{n+2})$ has order $N^{-3n-6}$, so their total contribution is $O_n(N^{-1})$.

The same loss applies if a new commutator label uses two or more old indices for any other reason. If two distinct Wick pairs receive the same physical quartic label, there are at most $n-1$ distinct new labels beyond the right seed, hence at most $6+3(n-1)$ free indices. Such assignments are smaller still. At fixed $n$, there are finitely many Wick and index-equality patterns, and absolute Clifford trace and commutator bounds control each pattern.

This proves

\[
\frac{N^n}{y}\mathbb E\tau B_4\operatorname{ad}_H^{2n}(B_4)
=16^nC_{4,n}+O_n(N^{-1}).
\tag{6}
\]

The argument explicitly includes contractions between the adaptive seed and the Hamiltonian. They are suppressed by the extra overlap constraint; they were not omitted by an independence assumption.

## Random norm normalization

Put

\[
Z_n=N^n\tau\bigl|\operatorname{ad}_H^n(B_4)\bigr|^2.
\]

It is a nonnegative Gaussian polynomial of fixed degree $2n+4$. Equation (6) gives $\mathbb EZ_n=O_n(y)$. Fixed-degree Gaussian moment comparison gives $\|Z_n\|_2\le C_n\mathbb EZ_n=O_n(y)$. For example, combine the $L^4/L^2$ hypercontractive bound with interpolation between $L^1,L^2,L^4$; nonnegativity identifies $\|Z_n\|_1$ with its mean.

On $X\ge y/16$,

\[
\mathbb E\left[Z_n\left|X^{-1}-y^{-1}\right|\mathbf1_{X\ge y/16}\right]
\le\frac{16}{y^2}\|Z_n\|_2\|X-y\|_2
=O_n(M^{-1/2}),
\tag{7}
\]

using the established $\|X-y\|_2=O(y/\sqrt M)$. On the complementary event,

\[
Z_n/X\le N^n(2\|H\|)^{2n},
\]

and the $e^{-cN^2}$ lower-tail bound for $X$ absorbs every fixed polynomial moment. The omitted $Z_n/y$ term is likewise negligible by Cauchy–Schwarz. Replacing $y$ by $X$ in (6) therefore costs $O_n(M^{-1/2})$, proving (3).

The moment bounds imply tightness and uniform integrability at every fixed order. The limiting moments determine $\mu_4$ uniquely by its finite exponential moment. This proves (2).

## Short intervals and diagonal mass

The limiting law $\mu_4$ is atomless and obeys the interval bound from [liouvillian-regularity.md](liouvillian-regularity.md):

\[
\sup_x\mu_4([x-r,x+r])\le\min(1,\sqrt r).
\]

Let $d_N^W$ be the Kolmogorov distance between $\omega_N^W$ and $\mu_4$. Weak convergence to a continuous distribution function gives $d_N^W\to0$, without an established rate here. Hence

\[
\sup_x\omega_N^W([x-r,x+r])\le\sqrt r+2d_N^W.
\tag{8}
\]

For every physical transfer window $\epsilon_N=o(N^{-1/2})$,

\[
\boxed{\quad
\mathbb E\frac1{DX}\sum_{i,j}|W_{ij}|^2
\mathbf1_{|\lambda_i-\lambda_j|\le\epsilon_N}
\le N^{1/4}\sqrt{\epsilon_N}+2d_N^W\longrightarrow0.
\quad}
\tag{9}
\]

In particular, almost-sure simplicity and (8) imply

\[
\boxed{\qquad
\mathbb E\frac{\sum_i|W_{ii}|^2}{DX}\longrightarrow0.
\qquad}
\tag{10}
\]

This improves the earlier bound $\limsup\le6/7$. The positive interval measure can consequently be decomposed, for any cutoff $\epsilon>0$, into a short-segment measure of mass at most $N^{1/4}\sqrt\epsilon+2d_N^W$ and a long-segment measure with density bounded by $\epsilon^{-1}$. The diagonal component is included in the short-segment part.

These are annealed statements over all endpoint energies. They do not assert the same relative short-transfer bound conditional on an exponentially small central energy window. Nor does the unknown rate $d_N^W$ control the exponentially amplified first-loop remainder.

## A polynomial-regulator improvement

The endpoint bound already proved in [coherent-endpoint.md](coherent-endpoint.md) supplies a separate quantitative consequence for the actual first-loop transform. It gives

\[
\widehat\nu_N([-r,r])\le C(\sqrt r+y^{1/5}),\qquad 0<r\le1.
\tag{11}
\]

For $0<\eta\le1$, layer integration yields

\[
\int\frac{\widehat\nu_N(dx)}{x^2+\eta^2}
\le C\left(\eta^{-3/2}+y^{1/5}\eta^{-2}+1\right).
\tag{12}
\]

For example, integrate $2r\widehat\nu_N([-r,r])/(r^2+\eta^2)^2$ over $r>0$; the two terms in (11) scale as $\eta^{-3/2}$ and $y^{1/5}\eta^{-2}$, while the tail is bounded by total mass one.

The exact uncut first-loop formula at physical source $z=i\eta$ is

\[
\mathcal C^W_{N,1}(b_Ni\eta)
=\frac{D^2}{a_NMb_N^2}
\int\frac{\widehat\nu_N(dx)}{(x-i\eta)^2}.
\]

Thus

\[
\boxed{\quad
|\mathcal C^W_{N,1}(b_Ni\eta)|
\le\frac C{a_NM}
\left(\eta^{-3/2}+y^{1/5}\eta^{-2}+1\right).
\quad}
\tag{13}
\]

If $a_N$ is bounded below, this tends to zero at every physical height $\eta=N^{-s}$ with $s<11/5$. The generic probability-measure estimate $1/(a_NM\eta^2)$ only reaches $s<2$. Equation (13) therefore improves the regulator range using actual adaptive endpoint structure, without assuming cancellation of a real integration constant.

The source $b_Ni\eta$ still escapes exponentially in unfolded coordinates. Equation (13) cannot be substituted for a bound at fixed unfolded source. It is a first-loop annealed estimate, not a bound for all mixed background moments.

## Remaining local information

The adaptive transfer theorem removes the possibility that a fixed positive fraction of the coherent measure consists of diagonal or much-shorter-than-$N^{-1/2}$ segments. The regulator estimate separately moves a controlled first-loop scale below $N^{-2}$.

An exponentially small exceptional segment mass can still survive the $D^2/M$ amplification, and the transfer theorem does not control conditioning on the central endpoint. The later logarithmic convergence rate is still too weak for this amplification. A substantially sharper two-variable central endpoint/transfer estimate remains necessary for a microscopic loop bound.
