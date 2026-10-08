# Fixed septic27 coefficient and incoming certificate

Date: 2026-10-08. Author: Lacia. Status: implementation and conditional certificate proof prepared for independent preflight review. No candidate or physical rank has been executed when this source is assembled. This is a single prescribed candidate, without a parameter search. A successful incoming certificate will not prove the strong seed or its critical degree-ten exactness.

## Rational definition

Let $R=\mathbb Z_{(65521)}$ and $V=\operatorname{Sym}^{26}\mathbb Q^2$, with basis $e_i=x^{26-i}y^i$ for $0\le i\le26$. Use

\[
Ee_i=i e_{i-1},\qquad Fe_i=(26-i)e_{i+1},\qquad
We_i=(-1)^i e_{26-i}.
\tag{1}
\]

The operators act as degree-zero derivations on each exterior power. A degree-$k$ monomial has spin weight $13k-\sum i$. All increasing tuples are ordered lexicographically, with zero-based row indices. Write $T_{k,j}$ for the weight-$j$ space. Its largest spin is $J_k=k(27-k)/2$.

For $j\ge0$, define the rational projector

\[
P_{k,j}=\sum_{a=0}^{J_k-j}
\frac{(-1)^a F^aE^a}{a!(2j+2)_a}.
\tag{2}
\]

On weight $j$, the identity

\[
EF^aE^a=F^aE^{a+1}+a(2j+a+1)F^{a-1}E^a
\tag{3}
\]

makes $EP_{k,j}=0$ by adjacent cancellation; the top term vanishes because $E^{J_k-j+1}=0$. The projector fixes every vector killed by $E$. Every denominator factor for $k=7,j=0$ is at most $71$, and for $k=3$ is at most $72$, hence is a unit in $R$. These are rational identities, so modular representation semisimplicity is not required.

There are $19,138$ weight-zero septic tuples, of index sum $91$. Produce $38,276$ bytes from SHAKE256 of the ASCII string

```text
syk-r-charge-concentration/strong-septic27/c7-invariant-v1
```

followed by one NUL byte. Consecutive byte pairs, interpreted as little-endian uint16 values and reduced to $0,\ldots,65520$, specify an integer vector $v\in T_{7,0}$. The single fixed rational coefficient is

\[
\boxed{C=P_{7,0}v\in\Lambda^7 V.}
\tag{4}
\]

Since a weight-zero highest vector in a characteristic-zero finite-dimensional $\mathfrak{sl}_2$ representation is invariant, $C$ is $SL_2$-invariant. The implementation evaluates (2) modulo the prime, checks that the resulting vector is nonzero, and checks both $EC=0$ and $FC=0$. It also checks $WC=C$. On increasing septic weight-zero monomials, the Weyl sign is $(-1)^{91+\binom72}=1$, so this last test is equality of reflected coefficients. The invariant space has dimension $35$, but no kernel chart, free-coordinate search, or full basis for that space is used.

## Actual incoming map

The relevant incoming differential is

\[
d_C^3:\Lambda^3V\longrightarrow\Lambda^{10}V,
\qquad x\longmapsto C\wedge x.
\tag{5}
\]

Let $w_j=\dim T_{3,j}$ and $b_j=w_j-w_{j+1}$, taking $w_{37}=0$. Character counting gives

\[
J_3=36,\qquad
\sum_j b_j=w_0=85,\qquad
\sum_j(2j+1)b_j=\binom{27}{3}=2925,
\qquad \max_j b_j=5.
\tag{6}
\]

For each $j$ with $b_j>0$, fix exactly $b_j$ integer vectors $v_{j,a}\in T_{3,j}$, $0\le a<b_j$. Their bytes are SHAKE256 of the ASCII string

```text
syk-r-charge-concentration/strong-septic27/d3-highest-v1
```

followed by one NUL byte, uint32 little-endian $j$, and uint32 little-endian $a$. Request $2w_j$ bytes and convert them as above. Set $h_{j,a}=P_{3,j}v_{j,a}$. The program checks every modular highest-weight equation and retains the complete projected banks in row-major order.

Form the actual images $z_{j,a}=C\wedge h_{j,a}$ in the increasing ten-tuple basis of $T_{10,j}$. Each coefficient is formed by the literal exterior product. For disjoint septic and triple supports $S,I$, its sign is

\[
(-1)^{\operatorname{inv}(S,I)},\qquad
\operatorname{inv}(S,I)=\#\{(s,i)\in S\times I:s>i\}.
\tag{7}
\]

No projection of the image and no critical bilinear form is used. Define the small auxiliary Gram matrix

\[
G_j(a,b)=\sum_{T\in T_{10,j}}z_{j,a}(T)z_{j,b}(T).
\tag{8}
\]

The coordinate dot product in (8) need not be $SL_2$-invariant. It is used only to certify independence of the image vectors of a fixed spin. If every retained $\det G_j$ is nonzero modulo $65521$, then it is nonzero over $R$, so the images are linearly independent over $\mathbb Q$. The selected $h_{j,a}$ are then $b_j$ independent highest vectors and form a basis of the highest multiplicity space in $\Lambda^3V$.

Because (5) is equivariant, its kernel is an $\mathfrak{sl}_2$ subrepresentation. A nonzero kernel in characteristic zero would contain a highest vector in one of the just-tested multiplicity spaces. Independence of every set of images excludes that possibility. Thus the complete passing certificate proves

\[
\boxed{\operatorname{rank}d_C^3=2925.}
\tag{9}
\]

A failed Gram determinant establishes no rank defect: over a finite field a nonsingular image subspace can be isotropic for (8), and a chosen projected bank can itself be dependent. The program records every tested determinant, continues through the prescribed list, and exits unsuccessfully unless their certified weighted rank sum is $2925$. It does not change seeds or try another coefficient.

## Implementation and arithmetic

The [candidate program](strong-septic27-sl2-candidate.cpp) uses exact unsigned integer arithmetic. Its only code dependency is the previously accepted [SHAKE256 implementation](strong-quintic25-sl2-degree-ten-shake.hpp), used read-only. New raising and lowering operators are constructed directly from (1), not taken from the quintic implementation.

For the sparse operators, each gather has at most seven entries with coefficients at most $26$. Accumulation uses uint64. Each modular product in projection, wedge construction, and elimination is less than $65521^2$; addition is reduced immediately. For (8), there are at most $165,821$ target coordinates and all residues are at most $65,520$, giving

\[
\sum_T z_{j,a}(T)z_{j,b}(T)
\le165821\cdot65520^2
=711848062598400<2^{50}<2^{64}.
\tag{10}
\]

The full Gram dot is therefore an exact uint64 integer before modular reduction. There is no floating-point arithmetic in this program. The coefficient array, input highest banks, and complete small Gram matrices are retained. Images are reconstructed by the actual wedge rule when reviewed and need not be stored. Binary arrays contain native little-endian uint32 values; the program statically checks endianness.

The program refuses an existing output directory or artifact. A successful run records the coefficient, $EC=FC=0$ and Weyl checks through enforced conditions, all active spin dimensions and determinants, and a final JSON summary whose `critical_degree_ten_tested` field is false. Execution provenance must bind the exact source, dependency, executable, command, and resulting artifacts before the numerical result is imported.

Compile with:

```sh
clang++ -std=c++20 -O3 -Wall -Wextra -Wconversion research/syk-r-charge-concentration/msg/strong-septic27-sl2-candidate.cpp -o <executable>
```

Execute the single fixed candidate with:

```sh
<executable> --construct-fixed-candidate <new-directory>
```

Compilation and preflight review are distinct from physical execution. The source specifies no repeated trial or parameter search.

## Remaining critical step

If (9) passes and is independently reconstructed, the actual degree-ten incoming multiplicity for this same invariant coefficient is $b_j=m_{3,j}$. The critical symmetric pairing on $\Lambda^{10}V$ then has a known radical subspace of dimension $2925$. The remaining desired rank is

\[
\binom{27}{10}-2925=8433360.
\tag{11}
\]

The [separate static feasibility note](strong-septic27-sl2-degree-ten-feasibility.md) estimates the resources for this new critical calculation. This program proves nothing about that rank, and its success would not imply $H_C^{10}=0$. The [common seed bridge](common-degree-ten-seed-bridge.md), with its accepted review, would apply only after an actual degree-ten exactness certificate passes. Generic RC coverage therefore remains unchanged by the candidate construction and incoming certificate alone.
