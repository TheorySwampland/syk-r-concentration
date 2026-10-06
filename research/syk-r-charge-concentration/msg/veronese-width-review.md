# Width refinement independent review

Date: 2026-10-06.

Reviewed source:

* [veronese-width-progress.md](veronese-width-progress.md), SHA-256 **4ae4e01c03b06790a6704163cdf5899841fd1eac82ab2e29a08f01e68a28d177**.
* [veronese-width-literature.md](veronese-width-literature.md), SHA-256 **84c34b1f5a20f0af29ca86a51c9b66ab29a73ba6a10683064a6c63fa10b3af96**.

Verdict: **passes, with no correction affecting the mathematical conclusions**. The all-degree lower bound on the first row, the determinant cancellation, the spectator equivalence, and the dimension filter are correct. The cited Bruns–Conca–Römer result gives the additional bounded-degree vanishing claimed. The negative applicability statements are supported for the inspected sources. One optional terminology refinement concerning the complete-hypergraph source is recorded below.

This review accepts no vanishing or nonvanishing in the remaining boundary-width layer. No new RC instance follows.

The full unit entry, input guide, and fixed conjecture were read in the preceding reviews. Both present sources were read in full. The accepted injection theorem, bridge, and saturation result are inputs and their large certificates were not replayed. The primary-source checks were divided between this reviewer and independent subaudits for Bruns–Conca–Römer and the matching-complex papers. No author consultation or source edit was used.

## All-degree first-row bound

Fix odd \(q\ge3\), \(s\ge2q\), and \(d\ge0\). Set

\[
N_0=s+q-1,\qquad p_0=q-1.
\]

The complementary physical degree in the bridge is exactly \(N_0-p_0=s\). The accepted injection hypothesis holds:

\[
N_0\ge3q-1=q+2p_0+1.
\]

Because \(p_0<q\), the universal cohomology module has no incoming image and is a submodule of a free module over its coefficient ring. Generic injection therefore forces this whole universal kernel to vanish, not merely its generic rank. This implication covers every coefficient degree simultaneously.

The bridge applied in dimension \(N_0\) consequently excludes every stable constituent with \(\mu_1\le N_0\). Since first-row lengths are integers, every constituent satisfies

\[
\mu_1\ge N_0+1=s+q.
\]

There is no finite-degree restriction in this argument. The stable Koszul functor depends on \(d,s,q\), so it can validly be studied by this auxiliary physical pair \((N_0,p_0)\). No equality between cohomology modules over different coefficient rings is being assumed.

The endpoint \(s=2q\) is included: the injection hypothesis is then exactly \(N_0=3q-1\). The proposed stronger gap is separately restricted to \(s>2q\), as it must be. The proof does not exclude width \(3q\) when \(s=2q\).

## First-boundary obstruction module

At \(s=2q+1\), put \(N=3q+1=s+q\). The new lower bound and the bridge's retained-width condition \(\mu_1\le N\) leave precisely

\[
\mu=(N,\nu),\qquad
|\nu|=qd+2q+1-N=q(d-1),\qquad \nu_1\le N.
\]

For \(d=0\), the total size \(2q+1\) is smaller than the required first row \(3q+1\), so the retained set is empty. For \(d\ge1\), the stated partition condition is exact. At \(d=1\), the only possible tail is the empty partition; its multiplicity is zero by the bounded-degree vanishing, so the formula creates no spurious constant obstruction.

Pad \(\nu'\) to \(N\) parts. For each \(1\le j\le N\),

\[
\mu'_j=1+\nu'_j.
\]

The standard determinant shift for polynomial \(GL_N\)-representations therefore gives

\[
\mathbf S_{\mu'}V=\det V\otimes\mathbf S_{\nu'}V.
\]

The determinant factor cancels the bridge's determinant twist on the left. Thus equation (3) gives precisely the \(GL(V)\)-representation \(\mathcal H_{d,q}^*\). The restriction \(\nu_1\le N\) is exactly the condition \(\ell(\nu')\le N\); it is not an additional cutoff imposed before transposition.

The resulting polynomial degree is \(q(d-1)\), consistent with the scalar action on \(\mathcal H_{d,q}^*\): the dual coefficient contribution has degree \(qd\), and the dual physical degree contributes \(-q\).

At this physical pair \(N>q\), the accepted saturation theorem makes \(\mathcal H_q\) torsion-free. Hence any nonzero summand retained in equation (3) would remain nonzero after localization and would be a genuine generic obstruction. The report exhibits no such summand. This implication must not be transferred to an arbitrary physical degree without the appropriate torsion analysis.

## Spectator equivalence

For fixed \(q\), first-boundary vanishing at \(N=3q+1\), together with accepted injection below \(q\), provides a form \(B\) for which

\[
H_B^j=0\qquad(0\le j\le q).
\]

A common witness exists because these are finitely many nonempty open rank conditions in the same full coefficient space. Extending \(B\) by zero on any spectator space \(W\) gives

\[
H_{B,\mathrm{extended}}^q
\cong\bigoplus_{i\ge0}H_B^{q-i}\otimes\Lambda^iW=0.
\]

Negative physical degrees contribute zero. Upper semicontinuity then gives generic degree-\(q\) vanishing in every dimension \(N\ge3q+1\). Saturation at physical degree \(q\) applies in each such dimension. Writing \(s=N-q\), the bridge gives the width-\(s+q\) exclusion in equation (4).

Conversely, equation (4) at \(s=2q+1\), together with the proved exclusion of all smaller widths, gives first-boundary vanishing. Thus the proposed stronger first-row bound \(\mu_1\ge s+q+1\) for all \(s>2q\) is indeed equivalent to the first-boundary family, for each fixed odd \(q\). It concerns physical degree \(q\) in larger dimensions; it does not settle the higher physical degrees required by full RC.

## Source applicability

The notation conversion is

\[
\mathcal K^{(q)}_{d,2q+1}
=K^q_{d,0}(2q+1)
=K^q_{d,2}(1).
\]

This follows directly by comparing the three coefficient exponents in the Koszul complex. In the literature, its homological degree is \(d\); its internal polynomial degree is \(qd+2q+1\).

* [Raicu, Theorem 5.3, Theorem 6.4, and Remark 6.5](https://ems.press/content/serial-article-files/32122?nt=1): the stability theorem fixes homological degree and assumes \(r<n\). The explicit column-addition formula is for \(K^q_{d,0}(1)\). The one-factor large-twist remark gives a bound relative to homological degree. These statements supply neither the strand-two formula nor the required fixed-twist, unbounded-homological-degree width exclusion.
* [Fulger–Zhou, §2–§4](https://arxiv.org/pdf/1209.4007): the cited results concern Schur complexity or multiplicity growth in strands zero and one, with the stated combinations of varying Veronese and homological degree. Their inspected statements do not isolate the required first-row layer in strand two.
* [Shareshian–Wachs, §5](https://arxiv.org/pdf/0808.3114): the general top-homology formulas are Conjectures 5.1 and 5.5, with the cubic case proved in Theorem 5.11. Here \(L=q(d+2)+1\), so \(k=d+2\), top simplicial degree is \(k-1=d+1\), and the requested degree is \(d-1=k-3\). The two-degree mismatch is correct, including the low-degree endpoints.
* [Bate–Everitt–Ford–Ramos, §1.1 and Theorem 3](https://arxiv.org/pdf/2312.13750): their complete-hypergraph model has varying block sizes. Strict wording is “all proper nonempty block sizes after removing the isolated full-set vertex.” Theorem 3 requires fibre closure and fixes homological degree. Fixed-\(q\) blocks fail fibre closure: a surjection duplicating one element of a \(q\)-subset pulls it back to a \((q+1)\)-subset. The optional wording refinement does not affect the reported nonapplicability.

These are bounded checks of the cited statements. They do not exclude future extensions of the methods or assert that every source in the literature has been exhausted.

## Bounded-degree improvement

The independent primary-source audit confirms [Bruns–Conca–Römer, §3, Corollary 3.7](https://arxiv.org/pdf/0902.2431). Over characteristic zero,

\[
H_t(\mathfrak m^c)_{tc+j}=0
\quad\text{for }j\ge t+c,
\]

with the improved threshold \(j\ge t+c-1\) when \(t\ge c\). There is no restriction on the number of polynomial variables. The degree dictionary is

\[
\mathcal K^{(q)}_{d,s}(U)
=H_d(\mathfrak m^q;\operatorname{Sym}U)_{qd+s}.
\]

Taking \(c=q,t=d,j=2q+1\), the baseline covers \(d\le q+1\), and the improvement includes \(d=q+2\). The \(d=0\) endpoint also follows from \(H_0=\operatorname{Sym}U/\mathfrak m^q\). Since the result holds in every auxiliary dimension, it kills the stable functor.

Thus \(0\le d\le q+2\) is a valid full stable-vanishing interval. For \(d>q+2\), this source inequality fails; that failure supplies no nonvanishing conclusion. The remaining range under these cited general bounds starts at \(d=q+3\).

## Laplacian comparison

The source citation is accurate: [Dong–Wachs, Lemma 3.5](https://www.math.miami.edu/~wachs/papers/match.pdf) identifies the ordinary graph-matching Laplacian with the transposition class sum under its oriented-chain convention.

The proposed direct obstruction for uniform blocks of size \(q\ge3\) is valid whenever a simplex contains at least two occupied blocks. After exchanging \(a\in A\) and \(b\in B\), the changed block \(A'\) contains \(q-1>1\) elements of \(A\), whereas \(B'\) contains only one. This identifies which new block came from \(A\), then identifies the lost and gained elements uniquely. The resulting oriented matching therefore receives coefficient \(+1\) or \(-1\) from exactly one transposition in the class sum.

The old and new simplices differ in two vertices of the matching complex. Either composition in \(\partial\partial^*+\partial^*\partial\) deletes and adds at most one vertex, so neither can connect those simplices. Its matrix coefficient is zero. For \(q=2\), the uniqueness argument fails and the two exchanges can cancel, consistently with the graph identity.

This rejects the unchanged operator identity. It establishes no sign, eigenvalue, or width bound for a modified uniform-hypergraph Laplacian.

## Auxiliary-dimension filter

For a target partition, every row has length at most \(N=3q+1\). Therefore

\[
qd+2q+1=|\mu|\le N\ell(\mu),
\]

giving equation (5). A Schur functor can survive on an \(n\)-dimensional auxiliary space only if \(\ell(\mu)\le n\). Combining the inequalities gives equation (6),

\[
d\le\left\lfloor\frac{n(3q+1)-2q-1}{q}\right\rfloor.
\]

This is a necessary detection condition, not a sufficient nonvanishing criterion. At the first uncovered general degree \(d=q+3\), the size is \(q^2+5q+1\). For \(q=9\), it is \(127\), while the first row is \(28\), so the required length is at least \(\lceil127/28\rceil=5\).

The revised source correctly distinguishes direct detection of unbounded \(d\) from the accepted finite-degree reduction. An enormous but fixed auxiliary dimension can detect all partitions at its single finite target degree \(D\); the dimension filter does not obstruct that theoretical route.

## Acceptance boundary

The reports prove the all-degree lower bound \(\mu_1\ge s+q\) for \(s\ge2q\) and identify the exact retained obstruction representation at the first boundary. They also correctly transfer one additional bounded coefficient degree of full stable vanishing.

The multiplicities \(m_{(3q+1,\nu)}(d,2q+1,q)\) remain undetermined in the remaining general range. No vanishing of that entire layer, no retained nonzero constituent, and no new RC parameter pair are established by this review.
