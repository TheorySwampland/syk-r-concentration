# A fixed-grade energy-transfer limit

Date: 2026-11-15. Status: an annealed transition-measure limit derived by fixed-order Wick counting, pending independent review. This is a limit at energy-difference scale \(N^{-1/2}\), not at the exponentially small eigenvalue spacing.

The later [first-return recursion](liouvillian-recursion.md) proves that every surviving leading recipe has positive sign and gives a closed Volterra equation. [Liouvillian regularity](liouvillian-regularity.md) derives an atomless square-root interval bound; [quantitative transfer](quantitative-transfer.md) gives an explicit logarithmic finite-\(N\) convergence rate. None supplies the microscopic covariance comparison.

## Result

Let \(\Gamma_S\) be a Hermitian unitary Clifford monomial of fixed grade \(p=|S|\), and let \(\tau\) be normalized trace on the full spinor space. For even \(p\), one may instead use the selected parity block in the target subsequence. Put
\[
\mathscr L_N=\sqrt N\,\operatorname{ad}_{H_N},
\qquad \operatorname{ad}_H(X)=HX-XH.
\]
The annealed spectral measure of this self-adjoint operator on matrix Hilbert space, tested against \(\Gamma_S\), is the probability measure
\[
\mu_{N,p}
=\mathbb E\,\frac1L\sum_{i,j}
|\langle u_i,\Gamma_Su_j\rangle|^2
\delta_{\sqrt N(\lambda_j-\lambda_i)}.
\tag{1}
\]
Here \(L\) is the dimension of the chosen trace space. It is symmetric. Its moments are
\[
\int x^{2n}\mu_{N,p}(dx)
=N^n\mathbb E\tau\!\left[
\Gamma_S^*\operatorname{ad}_H^{2n}(\Gamma_S)
\right].
\tag{2}
\]

For each fixed \(p\), there is a unique symmetric probability measure \(\mu_p\) such that
\[
\mu_{N,p}\Longrightarrow\mu_p.
\tag{3}
\]
It has finite exponential moments in a neighborhood of zero. Its moments are given by the finite signed counting rule below. Moreover,
\[
\boxed{\qquad \mu_p=\mu_1^{*p}.\qquad}
\tag{4}
\]
This is ordinary convolution of independent scalar probability laws.

In particular, for a fixed quartic observable,
\[
\int x^2\,d\mu_4=64,\qquad
\int x^4\,d\mu_4=13312,\qquad
\int x^6\,d\mu_4=5029888,\qquad
\int x^8\,d\mu_4=2909274112.
\tag{5}
\]
The first two values agree with the transition-moment identities in [microscopic route](microscopic-route.md). The limit is not Gaussian: its standardized fourth moment is \(13/4\).

There is also an annealed joint limit. Retain the initial energy in (1):
\[
\zeta_{N,p}
=\mathbb E\,\frac1L\sum_{i,j}
|\langle u_i,\Gamma_Su_j\rangle|^2
\delta_{(\lambda_i,\sqrt N(\lambda_j-\lambda_i))}.
\]
Then
\[
\boxed{\qquad
\zeta_{N,p}\Longrightarrow
\rho_{\rm G}(E)\,dE\otimes\mu_p.
\qquad}
\tag{6}
\]
The limiting transfer is independent of the macroscopic Gaussian energy in this annealed sense. No uniform conditioning on a shrinking energy interval is asserted.

## Leading Wick recipe

Write \(M=\binom N4\) and \(H=M^{-1/2}\sum_AJ_AQ_A\). The Hermitian quartic generators obey
\[
Q_A^2=I,\qquad
Q_AQ_B=(-1)^{|A\cap B|}Q_BQ_A.
\]
If the current Clifford support is \(U\), then
\[
[Q_A,\Gamma_U]=0\quad\text{when }|A\cap U|\text{ is even},
\]
and otherwise it equals \(2Q_A\Gamma_U\), with new support \(A\triangle U\). The phase convention of the Hermitian monomial does not affect the scalar signs after every quartic label is paired.

Expand (2), and apply Wick's rule to its \(2n\) Gaussian coefficients. Encode a perfect matching of the \(2n\) ordered commutator positions by a word in which every label occurs twice, numbered in order of first appearance. The following finite recipe defines an integer \(C_{p,n}\).

* Begin with \(p\) distinct root vertices, all in the current support.
* At the first appearance of a quartic label, choose one vertex in the current support and join it to three entirely fresh vertices. These four vertices are that label's hyperedge. Toggle its four vertices in the current support.
* At its second appearance, the same hyperedge must have odd intersection with the current support. Otherwise discard the recipe. If the intersection is odd, toggle it.
* Reduce the final ordered product of quartic generators by pairing equal labels. A pair crossing contributes a minus sign precisely when the two corresponding hyperedges intersect in an odd number of vertices. Multiply these signs and sum over all surviving recipes and perfect matchings.

Set \(C_{p,0}=1\). Each fresh triple is unordered; its internal symbolic vertex labels are merely a device for retaining future attachment choices.

Then, for every fixed \(p,n\),
\[
\boxed{\quad
\int x^{2n}\,\mu_{N,p}(dx)
=16^nC_{p,n}+O_{p,n}(N^{-1}).
\quad}
\tag{7}
\]

## Why other index patterns vanish

A new quartic label in a nonzero nested commutator must meet the current support, and hence the union of all indices already seen. It can introduce at most three fresh indices. With \(n\) distinct paired labels, at most \(p+3n\) distinct indices occur.

The maximal case has exactly one old index at every first appearance. That old index must be in the current support. It is exactly the recipe above. If even one first appearance uses two or more old indices, the number of assignments is \(O_{p,n}(N^{3n-1})\). If two distinct Wick pairs receive the same quartic label, there are at most \(n-1\) distinct labels and still fewer free indices. All of these contributions are bounded in absolute value using the commutator factor \(2^{2n}\) and unit-modulus Clifford traces.

After the normalization \(N^nM^{-n}=O_n(N^{-3n})\), the excluded patterns contribute \(O_{p,n}(N^{-1})\). There are finitely many Wick matchings and equality patterns at fixed order, so no large-order summation is hidden in this estimate.

For each surviving symbolic recipe the number of physical assignments of fresh triples is exactly
\[
\prod_{j=0}^{n-1}\binom{N-p-3j}{3}.
\]
Its commutator and coefficient normalization is \((4N/M)^n\). Hence the leading prefactor tends to
\[
\left(\frac{4N}{M}\right)^n
\prod_{j=0}^{n-1}\binom{N-p-3j}{3}
=16^n+O_{p,n}(N^{-1}),
\]
proving (7).

When every Gaussian label is paired, its complete Clifford product is a scalar multiple of the identity. Thus the same Wick calculation applies in either parity block for even \(p\). For odd \(p\), which changes parity, the full spinor trace is the convention used here.

## Moment determinacy and weak convergence

An absolute bound on the number of recipes is
\[
|C_{p,n}|
\le(2n-1)!!\prod_{j=0}^{n-1}(p+3j).
\tag{8}
\]
Indeed, at the \(j\)-th fresh-label step the support is contained in at most \(p+3j\) vertices. Each second occurrence has no attachment choice. Signs can only reduce the absolute sum.

The right side gives
\[
16^n|C_{p,n}|\le (C_pn)^{2n}.
\tag{9}
\]
The second moment in (7) gives tightness of \(\mu_{N,p}\). Higher even moments in the same formula give uniform integrability of every fixed lower moment. Every subsequential limit therefore has exactly the moments \(16^nC_{p,n}\).

For such a limit, Cauchy–Schwarz and (9) imply
\[
\int |x|^k\,d\mu_p\le(C'_pk)^k.
\]
Its exponential series converges for sufficiently small positive parameter. Consequently the moment generating function is analytic near zero and determined by these moments; its probability law is unique. This proves (3) and the asserted exponential integrability.

The argument does not require a closed-form density or an explicit solution of a real-time integral equation.

## Forest decomposition and convolution

Every leading hyperedge attaches to exactly one previously known vertex. Thus the leading hypergraph is a forest with the original \(p\) vertices as its distinct roots. A new edge cannot connect two existing components.

Hyperedges in different components are disjoint, so their quartic operators commute. The odd-intersection test, support update, and pairing sign in one component are unaffected by operations in another component. A component rooted at one original vertex therefore has exactly the single-root counting rule.

If component \(a\) has \(n_a\) paired edges, its \(2n_a\) operations may be interleaved with those of the other components in
\((2n)!/\prod_a(2n_a)!\) ways. This gives the exact finite combinatorial identity
\[
C_{p,n}
=\sum_{n_1+\cdots+n_p=n}
\frac{(2n)!}{(2n_1)!\cdots(2n_p)!}
\prod_{a=1}^p C_{1,n_a}.
\tag{10}
\]
After multiplying by \(16^n\), these are precisely the even moments of a sum of \(p\) independent variables with law \(\mu_1\). The odd moments vanish. Moment determinacy proves (4).

This decomposition does not assume that every Wick matching is noncrossing. Some crossings survive when they join disjoint commuting branches; the signed recipe retains them.

## Joint macroscopic-energy limit

For nonnegative integers \(k,\ell\), the joint moment of \(\zeta_{N,p}\) is
\[
N^{\ell/2}\mathbb E\tau\!\left[
H^k\Gamma_S^*\operatorname{ad}_H^\ell(\Gamma_S)
\right].
\tag{11}
\]
In its Wick expansion, call a pair mixed if one occurrence is among the \(k\) external \(H\)'s and one is among the \(\ell\) commutators. Suppose there are \(m\) mixed pairs.

An external-only pair can introduce at most four free indices. Any pair appearing in a commutator can introduce at most three: assign its label at its first commutator occurrence, where it must meet the current support. Thus the number of free indices is at most
\[
4\frac{k-m}{2}
+3\left(\frac{\ell-m}{2}+m\right)
=2k+\frac{3\ell}{2}-\frac m2.
\]
The coefficient normalization has order \(N^{-2k-3\ell/2}\). Therefore every term with \(m\ge1\) is \(O_{k,\ell,p}(N^{-m/2})\).

If \(m=0\), both \(k\) and \(\ell\) are even. At leading order, every external-only pair uses four entirely fresh indices, disjoint from the transfer forest and from the other external pairs. Its generator commutes with all those other operators, and its paired product contributes one. There are \((k-1)!!\) external pairings. The remaining factor is exactly the transfer moment from (7). Index collisions contribute \(O(N^{-1})\).

Consequently (11) converges to the product of the Gaussian \(k\)-th moment and the \(\ell\)-th moment of \(\mu_p\). The energy marginal is the mean spectral measure, whose Gaussian moments follow from the same fresh-label calculation; the transfer marginal is already controlled. These marginal moment bounds give joint tightness and uniform integrability. The limiting marginals have exponential moments, so Cauchy–Schwarz gives an analytic joint moment generating function near the origin. The mixed moments determine the product law, proving (6).

The error here is \(O_{k,\ell,p}(N^{-1/2})\) in general and \(O_{k,\ell,p}(N^{-1})\) when \(k,\ell\) are both even. The constants depend on the fixed polynomial degrees. They are not uniform estimates for discontinuous tests in shrinking windows.

## Exact calculation record

[liouvillian-moment.py](liouvillian-moment.py) enumerates the finite pairing and attachment recipes with integer arithmetic. It also compares them with the separate component-convolution formula (10). The following command completed successfully:

~~~sh
uv run python research/syk-sine2-universality/work/liouvillian-moment.py
~~~

For \(n=0,1,2,3,4\), the normalized counts \(C_{p,n}\) were:

| Grade \(p\) | Normalized even moment |
| --- | --- |
| \(1\) | \(1,1,4,37,640\) |
| \(2\) | \(1,2,14,194,4472\) |
| \(4\) | \(1,4,52,1228,44392\) |

The actual transfer moment of order \(2n\) is \(16^nC_{p,n}\). No matrix diagonalization, sampling, or asymptotic numerical fit was used.

## Relation to the universality target

For \(p=4\), permutation symmetry makes (1) the same annealed energy-difference measure obtained by averaging the transition weights \(T_{ij}=M^{-1}\sum_A|\langle u_i,Q_Au_j\rangle|^2\). Thus this theorem gives the full weak limit of that covariance's transfer profile at its natural polynomial energy scale, extending the previously known low-order moments.

The joint limit applies to fixed macroscopic energy tests. It does not identify individual matrix elements, condition uniformly on a central interval whose width tends to zero, or determine the contact covariance \(K\). The adaptive observable \(W\) is not a fixed-grade deterministic monomial; its separate estimates are in [coherent transfer](coherent-transfer.md).

In particular, neither (3) nor (6) supplies the residual microscopic frame comparison in background-cancellation.md, the canonical central density, or the Sine₂ point-process limit. The large separation between \(N^{-1/2}\) and \(D^{-1}\) remains.
