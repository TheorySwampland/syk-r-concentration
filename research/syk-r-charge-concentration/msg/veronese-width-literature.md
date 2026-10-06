# Veronese width literature audit

Date: 2026-10-06.

Status: bounded primary-source audit. No located theorem proves the all-coefficient width exclusion. No new RC instance is claimed. The fixed entry, input guide, frozen conjecture, and [bridge](../work/veronese-bridge.md) were read in full. The matching-complex part was checked by a separate agent.

## Exact target

Write \(q\ge3\) odd, let \(d\) denote coefficient degree in the universal exterior complex, and put \(L=qd+2q+1\). In the standard literature notation, the bridge's \(\mathcal K^{(q)}_{d,2q+1}\) is the twisted Veronese syzygy functor \(K^{q}_{d,2}(1)\). Its stable Schur multiplicities equal those in \(\widetilde H_{d-1}(\mathsf M_q(L);\mathbb C)\).

The accepted injection result, used at \(N'=3q\) and \(p'=q-1\), already excludes every width \(\mu_1\le3q\). Thus the genuinely new target is precisely

\[
\mu=(3q+1,\nu),\qquad |\nu|=q(d-1),
\]

for every \(d\). The cited injection result is an input here, not reverified by this audit.

## All-degree scope

* [Raicu, *Representation stability for syzygies of line bundles on Segre–Veronese varieties*, Theorem 5.3, pp. 1203 and 1221](https://ems.press/content/serial-article-files/32122?nt=1), fixes homological degree and varies twists in some factors of a product. The theorem assumes \(r<n\); it does not give the desired one-factor limit with homological degree increasing. The one-factor all-twist vanishing mentioned in Remark 6.5, p. 1225, concerns large coefficient degree relative to homological degree. It does not control fixed coefficient degree \(2q+1\) as \(d\to\infty\).
* Raicu's Theorem 6.4, p. 1225, explicitly describes \(K^q_{d,0}(1)\): start with the Schur decomposition of \(\operatorname{Sym}^d(\operatorname{Sym}^{q-1})\), then prepend a column of height \(d+1\) to each partition. This is a different strand from \(K^q_{d,2}(1)\). No row-removal assertion carrying that formula two strands higher is supplied.
* [Fulger–Zhou, *Asymptotic Schur decomposition of Veronese syzygy functors*, §§2–4](https://arxiv.org/pdf/1209.4007), studies growing Veronese degree at fixed homological degree in strands zero and one, together with growing homological degree in strand zero and a further varying-parameter result in strand one. The statements count Schur types or multiplicities. They do not isolate the required minimal-first-row layer in strand two.
* [Bruns–Conca–Römer, *Koszul homology and syzygies of Veronese subalgebras*, Theorem 3.3, Theorem 3.6, and Corollary 3.7](https://arxiv.org/pdf/0902.2431), controls products of linear cycles and the high coefficient-degree part of Koszul cycles. The proof of Corollary 3.7 requires coefficient degree at least \(d+q-1\). For our fixed coefficient degree \(2q+1\), that condition fails once \(d>q+2\). The product argument provides no Schur-width restriction in this remaining range.

These are scope statements about the inspected results, not claims that the broader methods can never be extended.

## Near-top matching homology

[Shareshian–Wachs, *Top homology of hypergraph matching complexes, p-cycle complexes and Quillen complexes of symmetric groups*, §5](https://arxiv.org/pdf/0808.3114), concerns the top homology of \(\mathsf M_q(kq+1)\). Here \(k=d+2\), so the top simplicial dimension is \(d+1\), whereas the bridge needs \(H_{d-1}=H_{k-3}\), two degrees below top. The general representation formula is conjectural; the proved \(q=3\) case remains a top-homology statement. Thus neither supplies the exact width layer needed here.

The recent paper [Bate–Everitt–Ford–Ramos, *Homology of matching complexes and representations of symmetric groups*, §1.1 and Theorem 3](https://arxiv.org/pdf/2312.13750), computes a different complete-hypergraph matching complex, allowing every nonempty edge size. Its broader asymptotic theorem requires a fibre-closed family. Fixed-\(q\) uniform edges are not closed under arbitrary surjective inverse images, whose cardinalities need not be \(q\). Hence that theorem cannot be applied to this family as stated.

## Laplacian obstruction

[Dong–Wachs, *Combinatorial Laplacian of the matching complex*, Lemma 3.5](https://www.math.miami.edu/~wachs/papers/match.pdf), identifies the ordinary matching-complex Laplacian with the sum of transpositions. This identity is specific to \(q=2\).

Here is a direct obstruction to transferring it to \(q\ge3\). Consider a matching containing two disjoint occupied blocks \(A,B\), each of size \(q\). A transposition exchanging \(a\in A\) with \(b\in B\) produces

\[
A'=(A\setminus\{a\})\cup\{b\},\qquad
B'=(B\setminus\{b\})\cup\{a\}.
\]

For \(q\ge3\), the resulting unordered pair \(\{A',B'\}\) determines that transposition uniquely. Thus the transposition class sum has a nonzero coefficient on this changed matching, with sign determined by the fixed orientation convention. A simplicial Laplacian \(\partial\partial^*+\partial^*\partial\) can change at most one block of a simplex, so its coefficient on this matching is zero. Therefore the two operators differ. The familiar Casimir eigenvalue argument supplies no direct width test in the present setting.

This obstruction rejects the unmodified operator identity; it does not rule out a more elaborate equivariant spectral approach.

## Small correction to the cutoff

Bruns–Conca–Römer Corollary 3.7 gives, over characteristic zero,

\[
H_t(\mathfrak m^c)_{tc+j}=0
\quad\text{if }t\ge c\text{ and }j\ge t+c-1.
\]

Set \(c=q\), \(t=d\), and \(j=2q+1\). Together with the ordinary low-degree bound, this proves the entire stable functor \(\mathcal K^{(q)}_{d,2q+1}\) vanishes for \(d\le q+2\). The theorem holds for every number of polynomial variables, so passing to stable Schur multiplicities is valid. The first coefficient degree not covered by these cited general vanishing results is consequently \(d=q+3\), improving the bridge's recorded \(q+2\) threshold by one.

This correction does not address the requested all-degree width layer and is not a new RC result.

## Low-dimensional filter

If \(\mu_1=3q+1\) and \(|\mu|=qd+2q+1\), then

\[
\ell(\mu)\ge
\left\lceil\frac{qd+2q+1}{3q+1}\right\rceil.
\]

Consequently computations or theorems on an auxiliary \(n\)-dimensional vector space can only detect a target partition if

\[
d\le\left\lfloor\frac{n(3q+1)-2q-1}{q}\right\rfloor.
\]

Ordinary nonvanishing of a low-dimensional Veronese syzygy therefore need not give a target-width constituent, and it cannot cover unbounded \(d\) at any fixed auxiliary dimension. For instance, for \(q=9\) and the updated unresolved range \(d\ge12\), the target length is at least five, so results involving only four variables cannot detect it.

## Remaining step

The audit leaves the exact layer \(\mu=(3q+1,\nu)\), \(|\nu|=q(d-1)\), unexcluded for general odd \(q\) and \(d\ge q+3\). The useful constraint on a next representation-theoretic argument is to work at this width layer while allowing unbounded partition length. Neither scalar graph-matching Laplacians, top matching homology, stability at fixed homological degree, nor unrestricted Veronese nonvanishing currently closes that step.
