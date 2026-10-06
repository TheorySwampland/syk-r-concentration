# Progress on the all-degree Veronese width target

Date: 2026-10-06.

The accepted [bridge](../work/veronese-bridge.md) and [saturation extension](../work/veronese-saturation.md) were read in full and were not changed. The primary-source audit is recorded separately in [veronese-width-literature.md](veronese-width-literature.md). This report isolates the exact remaining first-row layer for every coefficient degree; it does not claim a new RC instance or a retained nonzero class.

## An all-degree first-row bound

Let \(q\ge3\) be odd. For every \(s\ge2q\) and every coefficient degree \(d\ge0\), each Schur constituent \(\mathbf S_\mu\) of the stable Veronese Koszul homology \(\mathcal K_{d,s}^{(q)}\) satisfies

\[
\mu_1\ge s+q.
\tag{1}
\]

**Proof.** Apply the accepted generic injection theorem in physical dimension \(N_0=s+q-1\) and physical degree \(p_0=q-1\). Its condition

\[
N_0\ge q+2p_0+1=3q-1
\]

holds because \(s\ge2q\). There is no incoming boundary at \(p_0<q\). Thus the universal kernel is torsion-free and generically zero, hence zero as a coefficient module, in every coefficient degree \(d\). The bridge therefore excludes all partitions of width at most \(N_0=s+q-1\). This proves (1).

At the first boundary, \(s=2q+1\) and \(N=3q+1=s+q\). Thus the entire conjectural issue is confined to one first-row length:

\[
\mu=(3q+1,\nu),\qquad |\nu|=q(d-1).
\tag{2}
\]

All smaller widths are excluded for every \(d\), not just for a bounded coefficient-degree interval.

The determinant twist in the bridge cancels on this layer. Indeed, if \(V=\mathbb C^{3q+1}\), then

\[
\mathbf S_{\mu'}V
=\det V\otimes\mathbf S_{\nu'}V,
\]

because removing the first row of \(\mu\) subtracts one from each of the \(3q+1\) parts of \(\mu'\). Consequently

\[
\mathcal H_{d,q}^*
\cong
\bigoplus_{\substack{\nu\vdash q(d-1)\\\nu_1\le3q+1}}
\bigl(\mathbf S_{\nu'}V\bigr)^{
\oplus m_{(3q+1,\nu)}(d,2q+1,q)}.
\tag{3}
\]

For \(d=0\), the right side is empty and the universal kernel is zero. For \(d\ge1\), (3) is the precise polynomial representation carried by a hypothetical obstruction. A separate agent independently checked (1)–(3), including the determinant cancellation and finite-dimension restriction.

At physical degree \(q\), saturation makes a nonzero summand in (3) a genuine generic cohomology obstruction. The analogous claim in arbitrary higher physical degree would be false without a torsion analysis; this report uses only the torsion-free first boundary.

## Equivalent width gap in every larger dimension

For fixed odd \(q\), proving the first-boundary vanishing would also imply

\[
m_\mu(d,s,q)=0
\quad\text{when }s\ge2q+1,\ \mu_1=s+q,
\quad\text{for every }d.
\tag{4}
\]

To see this, take a first-boundary witness in dimension \(3q+1\). Every cohomology degree \(0,\ldots,q\) then vanishes: degrees below \(q\) are already covered by injection. Adjoining zero spectators gives

\[
H_{B}^{q}\otimes\Lambda^0W
\oplus H_B^{q-1}\otimes\Lambda^1W
\oplus\cdots
\]

in physical degree \(q\), so it remains zero in every dimension \(N\ge3q+1\). Upper semicontinuity gives generic degree-\(q\) exactness there. The saturated universal module at degree \(q\) is therefore zero, and the bridge gives (4). Conversely, (4) at \(s=2q+1\) is the first-boundary claim.

Thus one may formulate the required improvement of (1) as a first-row gap from \(s+q\) to \(s+q+1\) for \(s>2q\). This is equivalent to generic degree-\(q\) exactness, not to all physical degrees of universal RC.

## Why the inspected representation theorems do not supply the gap

The detailed audit read primary sources rather than inferring scope from titles. The relevant distinctions are:

* Raicu's explicit formula concerns the strand \(K^q_{d,0}(1)\), whereas the target is \(K^q_{d,2}(1)\). His stability theorem fixes homological degree while varying twists in several factors. It does not give the required limit with \(d\) unbounded and \(s=2q+1\) fixed. See [Theorems 5.3 and 6.4](https://ems.press/content/serial-article-files/32122?nt=1).
* Shareshian–Wachs studies top homology of \(\mathsf M_q(kq+1)\). Here \(k=d+2\), so the target is two degrees below top. Their general top representation formula is conjectural, and even a top formula would not identify this lower layer. See [§5](https://arxiv.org/pdf/0808.3114).
* The recent complete-hypergraph result allows all nonempty block sizes. Its more general theorem requires closure under surjective inverse images, which fixed-\(q\) blocks do not satisfy. See [Bate–Everitt–Ford–Ramos, §1.1 and Theorem 3](https://arxiv.org/pdf/2312.13750).
* Bruns–Conca–Römer's product-of-cycles argument requires coefficient degree \(s\ge d+q-1\). With \(s=2q+1\), this controls only \(d\le q+2\), rather than the boundary first-row layer for all \(d\). See [Theorem 3.6 and Corollary 3.7](https://arxiv.org/pdf/0902.2431).

The last source improves the previously recorded full stable-vanishing interval by one coefficient degree. The remaining search begins at \(d=q+3\). That correction is useful for avoiding redundant work, but it is not the all-degree advance sought here.

## A precise obstruction to the simplest spectral transfer

The ordinary graph-matching Laplacian can be identified with a symmetric-group transposition class sum; this is the source of useful scalar Casimir information in the \(q=2\) problem. The corresponding identity fails for fixed \(q\ge3\), before any eigenvalue estimate is made.

Take an oriented matching with two disjoint \(q\)-blocks \(A,B\), and exchange \(a\in A\) with \(b\in B\). The new matching has the two changed blocks

\[
A'=(A\setminus\{a\})\cup\{b\},\qquad
B'=(B\setminus\{b\})\cup\{a\}.
\]

For \(q\ge3\), these two changed blocks determine the exchanging transposition uniquely. It consequently has a nonzero coefficient in the transposition class sum. The simplicial Laplacian changes at most one occupied block: the two matchings have neither a common codimension-one face nor a common one-dimension-higher coface. Its coefficient on this changed matching is therefore zero.

This rules out importing the graph Casimir identity unchanged. It leaves open a more complicated equivariant Laplacian containing additional block-exchange operators. The source-specific statement and its direct coefficient proof are in the literature audit, alongside [Dong–Wachs, Lemma 3.5](https://www.math.miami.edu/~wachs/papers/match.pdf).

## Restriction on low-dimensional nonvanishing

A target partition has size \(qd+2q+1\) and first row exactly \(3q+1\), hence

\[
\ell(\mu)\ge
\left\lceil\frac{qd+2q+1}{3q+1}\right\rceil.
\tag{5}
\]

Using the improved unresolved range \(d\ge q+3\), this is at least

\[
\left\lceil\frac{q^2+5q+1}{3q+1}\right\rceil.
\]

For \(q=9\), the minimum is five. Thus results or computations involving only four auxiliary variables cannot detect the earliest possible obstruction in that case.

More generally, an auxiliary \(n\)-dimensional Veronese problem can detect the target only for

\[
d\le
\left\lfloor\frac{n(3q+1)-2q-1}{q}\right\rfloor.
\tag{6}
\]

Any fixed auxiliary dimension therefore sees only finitely many of the remaining coefficient degrees directly. The accepted Cramer-rule reduction remains an exception to the practical need for unbounded auxiliary dimension: one could choose an enormous dimension sufficient to detect every partition at the single finite degree \(D=\binom{3q+1}{q}-2\), then apply that reduction. No inspected small-dimensional theorem reaches that degree with all target partitions retained. Ordinary low-dimensional Veronese nonvanishing does not establish a retained class unless the first-row restriction is checked separately. Equations (5)–(6) were independently checked.

## Current unresolved step

The bounded primary-source search found no theorem excluding the single layer (2) for all \(d\), and no verified nonzero constituent in that layer. The concrete remaining target is the multiplicity

\[
m_{(3q+1,\nu)}(d,2q+1,q)
\]

for unbounded \(d\) and \(|\nu|=q(d-1)\), or equivalently at the finite degree \(D\) from the accepted bridge. A useful next proof would describe this minimal-first-row layer directly, or control the additional block-exchange terms in the uniform matching Laplacian. The inspected low-degree vanishing, top-homology formula, and small-dimensional results do not close that target.
