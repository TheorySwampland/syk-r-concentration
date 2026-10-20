# Every seven-vertex root graph misses the cubic-star target

Date: 2026-10-20. Author: Lacia.

Status: a new exact finite obstruction to a construction family, awaiting independent review. It follows from complete character counts and literal zero blocks, without evaluating any multiplication matrix. It is not a counterexample to generic RC.

## Result

Let $G$ be any simple graph on seven vertices with sixteen edges. Let $U$ have one coordinate for each oriented edge, so $\dim U=32$. Give the coordinate for $i\to j$ the root-torus character $e_i-e_j$, and put $W=U\oplus\mathbb Cz$, with $z$ of trivial character. Let

\[
\beta\in(\Lambda^{11}W)^T,\qquad
\theta\in(\Lambda^9W)^T.
\]

Add two trivial-character variables $x,y$, and set $B=\beta+xy\theta$ on the resulting 35-dimensional space. Then

\[
\operatorname{corank}\bigl(
B:\Lambda^{12}\mathbb C^{35}\longrightarrow
\Lambda^{23}\mathbb C^{35}
\bigr)\ge884.
\tag{1}
\]

In particular, no such pair meets the sufficient raw corank target 595 from the [cubic-star theorem](higher-star-route.md). Both coefficients being invariant is essential to the central-block part of the proof. The argument imposes no lower-degree exactness or vector-injection hypothesis on $\beta$.

## Character notation

For a root character $\lambda$, write

\[
A_\lambda=\dim(\Lambda^{12}U)_\lambda,\quad
X_\lambda=\dim(\Lambda^{11}U)_\lambda,\quad
Z_\lambda=\dim(\Lambda^{10}U)_\lambda,\quad
Y_\lambda=\dim(\Lambda^9U)_\lambda.
\]

Reversing every directed edge identifies each character space with its opposite, so all four dimensions are unchanged under $\lambda\mapsto-\lambda$. The top exterior power of $U$ has trivial character.

Define the nonnegative integers

\[
D=\sum_\lambda\max(0,Z_\lambda-X_\lambda),\qquad
E=\sum_\lambda\max(0,X_\lambda+Y_\lambda-A_\lambda-Z_\lambda).
\tag{2}
\]

All graphs in the census have $X_0>Z_0$ and even $D$.

## Vertical block

The critical pairing for $\beta$ on

\[
\Lambda^{11}W=\Lambda^{11}U\oplus z\Lambda^{10}U
\]

is alternating. Two vectors in its second summand have zero pairing. At character $\lambda$, that summand can pair only with the opposite-character $\Lambda^{11}U$ space. Thus it gives at least $\max(0,Z_\lambda-X_\lambda)$ kernel dimensions.

Every counted positive deficit is nontrivial because $X_0>Z_0$. For nonzero $\beta$, the additional kernel vector $\beta$ has trivial character and is independent of these directions. The total alternating matrix size $\binom{33}{11}=193536720$ is even, so its kernel dimension is even. Since $D$ is even,

\[
\dim\ker(\beta:\Lambda^{11}W\to\Lambda^{22}W)\ge D+2.
\tag{3}
\]

For $\beta=0$, (3) is immediate from the whole source space.

In the wall source, the vertical space

\[
x\Lambda^{11}W\oplus y\Lambda^{11}W
\]

has top-wedge pairing given by the two opposite off-diagonal copies of the critical $\beta$ pairing. It is orthogonal to the remaining source summands. Hence it contributes at least $2D+4$ raw kernel dimensions, with no incoming boundary subtracted.

## Central block

The other source summands are

\[
\Lambda^{12}W\oplus xy\Lambda^{10}W
=
\underbrace{\Lambda^{12}U\oplus xy\Lambda^{10}U}_{J}
\underbrace{z\Lambda^{11}U\oplus zxy\Lambda^9U}_{I}.
\]

The subspace $I$ is isotropic for the actual $B$ pairing: both factors contain $z$. Its $\lambda$-space can pair only with $J_{-\lambda}$. Therefore its contribution to the central raw kernel is at least

\[
\max(0,\dim I_\lambda-\dim J_{-\lambda})
=\max(0,X_\lambda+Y_\lambda-A_\lambda-Z_\lambda).
\]

Summing and adding the orthogonal vertical block gives the unconditional bound

\[
\operatorname{corank}(B)\ge2D+4+E.
\tag{4}
\]

This is a statement about literal matrix zeros and complete character spaces. It does not infer scalar rank from a maximum matching or from independent matrix entries.

## Complete finite census

Every graph in the theorem is the complement of a five-edge simple graph on seven vertices. The [NetworkX Graph Atlas](https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html) contains all graphs through seven vertices, up to isomorphism. Its seven-vertex, five-edge slice has 21 members.

The [input generator](graph-catalog-input.py) records all 21 complementary edge lists in [the input record](graph-catalog-input.json). It reuses the already completed $K_7-C_5$ count, rather than recalculating it. For the other 20 graphs, the [new C++ engine](graph-catalog-census.cpp) computes the complete character generating product

\[
\prod_{\{i,j\}\in E(G)}
(1+t\,e^{e_i-e_j})(1+t\,e^{e_j-e_i})
\]

through degree twelve. The omitted root coordinate is recovered from the sum-zero condition. Each retained coordinate ranges between minus and plus its vertex degree, so the state box includes every exterior monomial. The engine rejects any nonzero partial state escaping this box.

The [twenty exact outputs](graph-catalog-census.jsonl) all have the checked totals

\[
\begin{array}{c|rrrr}
\text{degree}&9&10&11&12\\
\hline
\text{total}&28048800&64512240&129024480&225792840.
\end{array}
\]

These are $\binom{32}{j}$ for the indicated degrees. The engine uses 64-bit unsigned multiplicities.

Among the 20 new records, the minimum of $2D+4+E$ is 884. It occurs at Atlas complement index 234, whose original graph degree sequence is $(1,5,5,5,5,5,6)$, with

\[
D=220,\qquad E=440,\qquad2D+4+E=884.
\]

All other new graphs have $D\ge348$, already giving a vertical raw lower bound at least 700. For the reused $K_7-C_5$ case, the [previous record](graph-root-character-census.json) gives $D=462$; its vertical lower bound is 928. Together these 21 cases prove (1).

The count is complete for the stated graph class. It makes no assertion about multigraphs, larger root spaces, nontrivial auxiliary characters, or coefficients that break the root-torus symmetry.

## Reproduction

From the repository root:

```sh
uv run --no-project sage -python research/syk-r-charge-concentration-2/work/graph-catalog-input.py --output /tmp/syk-r2-catalog-input.json --engine-input /tmp/syk-r2-catalog-input.txt
c++ -O2 -std=c++17 research/syk-r-charge-concentration-2/work/graph-catalog-census.cpp -o /tmp/syk-r2-catalog
/tmp/syk-r2-catalog < /tmp/syk-r2-catalog-input.txt > /tmp/syk-r2-catalog-output.jsonl
```

No large physical matrix was allocated. These exclusions indicate that a successful construction at this target must change the symmetry or auxiliary architecture, rather than choose another seven-vertex, sixteen-edge simple graph within the same setup.
