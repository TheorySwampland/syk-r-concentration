# Veronese bridge handoff

The complete derivation is frozen in [work/veronese-bridge.md](../work/veronese-bridge.md), initially submitted for independent review with SHA-256 4163ed0c0591260bd93ad0057318ea1dd0b35c13fb5a24c6724efeb13d266a9c.

For the universal exterior coefficient module, coefficient-degree-\(d\) cohomology at physical degree \(p\), after duality and determinant twist, is obtained from the stable Veronese Koszul homology

\[
\mathcal K_{d,N-p}^{(q)}
=H\!\left(
\Lambda^{d+1}\operatorname{Sym}^q\otimes\operatorname{Sym}^{N-p-q}
\to
\Lambda^d\operatorname{Sym}^q\otimes\operatorname{Sym}^{N-p}
\to
\Lambda^{d-1}\operatorname{Sym}^q\otimes\operatorname{Sym}^{N-p+q}
\right)
\]

by retaining only Schur partitions of width at most \(N\), transposing them, and evaluating on \(\mathbb C^N\). The proof verifies the maps by purely odd evaluation, including the odd-\(q\) signs.

For \(p=q\) and \(N>q\), the universal cohomology module is torsion-free because the coordinate vector \(\mathcal C\) generates a saturated submodule. Thus generic vanishing is equivalent to vanishing in every coefficient degree. A Cramer-rule argument further reduces this to the single degree \(D=\binom Nq-2\).

At \(N=3q+1\), all lower degrees except \(q\) are already covered by accepted injection. Therefore RC is equivalent to absence of width-\(\le3q+1\) Schur summands in \(\mathcal K_{D,2q+1}^{(q)}\). The stable Koszul multiplicities also equal Specht multiplicities in reduced homology of the complete \(q\)-uniform matching complex on \(qD+2q+1\) vertices.

The missing assertion is precisely that width exclusion. No new concentration range or known theorem establishing it is claimed. In higher physical degree, universal torsion can occur, so generic exactness must instead be tested by localization or the exact weighted Hilbert-growth formula in the full note.
