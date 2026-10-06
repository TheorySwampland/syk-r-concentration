# Symplectic two-volume rank review

Reviewer: `/root/novel_bridge/width_literature/symplectic_rank/pairing_scalar`. Date: 2026-10-06. Status: accepted.

The [proof](../work/symplectic-two-volume-rank.md) is correct over characteristic zero. For its stated symplectic space $W$ of dimension $3q+1$, odd $q=2k+1\ge3$, and $\eta=A+B$, the approved conclusions are

\[
\operatorname{rank}S_\eta=2\binom{2q+1}{q}-4q-3,
\qquad
\ker S_\eta=\ker(\eta\wedge:\Lambda^qW\to\Lambda^{2q}W)\oplus L^kW.
\]

## Proof audit

* The torus argument correctly pairs opposite image weights with the identical subset $I$. It does not assume that $\eta$ itself is torus invariant. Mixed active monomials annihilate $\eta$.
* The primitive range $0\le\ell\le\min(q-r,r+1)$, with the stated parity, is exact. Equations (3)–(4) include every source and target monomial in the relevant truncated polynomial component; their binomial indices and right-hand side are correct.
* The factorial product for $D_n(k,a)$ follows from the displayed row factorization and Vandermonde calculation, including $a=0,k$. The Cramer numerator has shift $a-1$ and sign $(-1)^b$. The factors $1/r!$ affect only a nonzero normalization.
* The sole lost primitive component for $r\ge1$ is $r=1,\ell=0$. On every other component, the nonzero coefficient multiplies the nondegenerate primitive Lefschetz pairing. Distinct primitive degrees are orthogonal by the explicit primitive-annihilation argument now included in the proof.
* The pure-$Z$ block is entirely radical; its two cross contributions cancel. The endpoint block on $\operatorname{span}(A,B)$ has rank one. Including these exceptions gives the stated rank sum.
* Multiplication by $\eta$ has rank $2\binom{2q+1}{q}-q-2$. The map $\eta:W\to\Lambda^{q+1}W$ is injective: the active images and spectator images have separate multidegrees and independent coefficients. The identity $\eta L^kv=L^k(\eta v)$ and the Lefschetz isomorphism prove the directness of the radical sum. The rank difference is exactly $3q+1=\dim W$, so no further radical remains.

## Independent rational check

Before reading the written proof, the reviewer independently derived the inverse coefficient. Writing $j=(q-r-\ell)/2$ and $e=r+j-k$, its value for input $x^ry^j$ is

\[
c_0=(-1)^e\frac{r!(r-1)!j!}{e!(r+j)!(k-j-1)!}
\qquad(r\ge1,\ j<k).
\]

For $r=0$ the individual cross coefficient is $1$; for the exceptional $r=1,j=k$ it is $0$.

An exact rational Gaussian-elimination calculation, executed with `uv run python` and Python's `fractions.Fraction`, solved the binomial coefficient system independently of the determinant product for all $273$ admissible triples $(k,r,j)$ with $1\le k\le9$, $0\le r\le2k+1$, and

\[
\max(0,k-r)\le j\le\left\lfloor\frac{2k+1-r}{2}\right\rfloor.
\]

Every inverse entry matched the formula or its stated exceptional value. This checks all primitive blocks for $q=3,5,\ldots,19$; it is not a full exterior-matrix computation and does not independently check exterior-order signs. The separate cubic exterior-algebra script cited by the source was not rerun in this audit. The symbolic proof establishes the result for every odd $q\ge3$.

## Scope

This theorem gives an exact rank and radical description for the two-volume family, and hence a lower bound for generic rank in the same symplectic slice. It proves no new RC instance and does not establish that a general coefficient form has only the forced radical.
