# Nonic Casimir seed review

Date: 2026-10-06. Reviewer: `/root/pfaffian_review`. Verdict: **PASS** for the complete rational construction, the independent modular replay, and the actual strong nonic conclusion at $N=21$.

The independently reconstructed weight-zero matrix has dimension $1636$ and determinant $6611$ modulo the prime $65521$. Exact characteristic-zero invariance and representation theory then prove that the full $54264$-dimensional critical pairing is nondegenerate. This yields a rational nonic form with cohomology supported in degrees $7,\ldots,14$, and a nonempty strong open in the full nonic coefficient space. It supplies a new strong seed inside the existing RC range; depth or extension consequences require their separate bridge.

## Frozen binding

| Artifact | SHA-256 |
| --- | --- |
| [Complete rational proof](casimir-strong-nonic-seed.md) | `9b409e559dbc8570267934c74a8bf89217c0797d25cf09e47d381b94ef0be2ba` |
| [Author generator](casimir-fourform-probe.py) | `c10d38cd9dc3dda373b0c6c9ee0a8f16873f989a97a777bc3b07137166a6addf` |
| [Author certificate](casimir-q9-strong21-certificate.json) | `6166dc959d5137c42c174a35ca0c77e62ae5f4d294972ec8f77e60c7b7f05482` |
| [Independent rational reconstruction](nonic-casimir-review.py) | `acb66d770e9213ae1ed7aedce5f5a1b92b45cd32b00e518894036fd7c9963fdb` |
| [Independent modular elimination](nonic-casimir-review.cpp) | `6d7cfdcbaeec8a92d0ba5e4ccaadbbf23a2041af31882325fce22cca22bfea5b` |
| [Retained independent output](nonic-casimir-review.json) | `3ce7c855802d09ddbce9397cc1afb37d8bae62bed65d399afb996aac50b0bd52` |

The complete proof, generator, and certificate were read. The independent implementation neither imports nor runs the author generator and uses no external matrix library. It reconstructs the specified corrected form directly, without the author's repair search or uncorrected-kernel computation. Exactly one fresh replay of the new witness was run. No accepted source was edited, no additional reviewer thread was created, and no commit was made.

## Rational normalization

For $V=\operatorname{Sym}^{20}\mathbb Q^2$ with the stated monomial basis, the operators satisfy the usual $\mathfrak{sl}_2$ relations. The invariant metric coefficients

$$
g_i=\frac{(-1)^i}{\binom{20}{i}}
$$

satisfy $g_i/g_{i-1}=-i/(21-i)$, which is precisely the raising-operator skewness identity; lowering and weight skewness follow as well. The reconstruction computes $\Omega_a(v_i,v_j)=g(av_i,v_j)$ over $\mathbb Q$ for every basis pair and verifies antisymmetry on the full $21\times21$ table. Thus these are actual covariant two-forms with the stated normalization.

Equivariance $b\Omega_a=\Omega_{[b,a]}$ follows from skewness of $b$ for $g$. Consequently the coefficient $4$ in

$$
\Psi=\Omega_h^2+4\Omega_e\Omega_f
$$

is correct: raising sends the first term to $-4\Omega_e\Omega_h$ and the second to $+4\Omega_e\Omega_h$; lowering cancels similarly. There is no missing factorial normalization in the ordinary exterior products.

The dual actions used for the correction are also correct: $e\epsilon_i=-(i+1)\epsilon_{i+1}$ and $f\epsilon_i=-(21-i)\epsilon_{i-1}$. The independent code sorts general replaced coordinate tuples and computes their permutation sign, rather than assuming the adjacent replacements have positive sorting sign.

## Projection and invariance

The maximum weight in $\Lambda^4V^*$ is $68$, attained at indices $17,18,19,20$. All weights are even. Each characteristic-zero irreducible constituent therefore has highest weight $2l$ with $l\le34$, and the proposed sum through $j=34$ includes every possible nonzero term.

On a weight-zero vector of $\operatorname{Sym}^{2l}$, the eigenvalue of $f^je^j$ is $(l+j)!/(l-j)!$. Multiplication by $(-1)^j/[j!(j+1)!]$ gives the scalar sum in the source. For $l>0$, its remaining factor is $\binom{l+j}{l-1}/l$, a polynomial of degree $l-1$ in $j$; the alternating $l$th finite difference vanishes. At $l=0$ the sum is one. This proves that $\Pi_0$ is the invariant projection on the weight-zero space.

The independent reconstruction uses exact fractions throughout this step. It verifies that raising power 35 of the seed is zero, and that both raising and lowering annihilate $\Psi$, the projected correction, and their sum $\Theta$ exactly over $\mathbb Q$. Every support has index sum 40, establishing weight-zero invariance too. The exact support counts are $117$ for $\Psi$ and $207$ for both the correction and $\Theta$.

Thus $F=\Theta^3$ is invariant over characteristic zero before any modular reduction. The proof does not infer rational invariance from a modular zero or require modular semisimplicity.

## Pole check

The modulus $65521$ was independently checked prime by trial division through its square root. Every metric denominator has prime factors at most 20, and every projector denominator is a product of factorials through $35!$. Therefore no rational operation in the witness has a pole at this prime.

The exact reconstruction strengthens this bookkeeping check: the least common multiple of the reduced denominators of $\Theta$ is

$$
46642347584632800,
$$

with prime divisors $2,3,5,7,11,13,17,19,23,29,31$. It is coprime to $65521$. Cubing and the volume-dual conversion introduce no new prime denominators. Consequently the constructed modular form is precisely the reduction of the rational witness, and nonzero determinant modulo this prime proves rational nonvanishing.

## Independent exterior reconstruction

The replay reduces the exactly reconstructed rational $\Theta$ only after its invariance checks. It forms $\Theta^3$ by summing unordered triples of pairwise disjoint four-supports, multiplying each term by six. This factor is correct because degree-four factors commute, while any repeated or overlapping monomial support gives zero. Sorting the concatenated twelve-coordinate word gives the exterior sign. This differs from the author's repeated sparse multiplication.

The construction examines $77311$ disjoint triples and obtains $8148$ nonzero twelve-form coefficients modulo the prime. It then enumerates all six-subsets of $\{0,\ldots,20\}$ with index sum 60, finding $1636$ in lexicographic order.

The matrix is reconstructed by splitting each nonzero twelve-support into complementary six-supports, retaining the splits of weight zero. Thus it does not use the author's loop over pairs of matrix-basis masks. Every upper-triangle entry occurs at most once after the twelve-form coefficient has been assembled. All other entries are zero by literal exterior support.

For every one of the $132939$ nonzero upper-triangle entries, the replay also constructs the complementary nine-support and checks the entry again as the top coefficient of the resulting nonic form wedged with the two six-vectors. All those checks pass. This verifies the covariant-to-nonic volume identification and its signs on the complete nonzero part of the retained matrix. Symmetry follows from $(-1)^{6\cdot6}=1$; monomial diagonals are zero because the supports repeat.

The retained output records the exact rational coefficient digest and the digest of the complete sparse matrix input. They are respectively

```text
a3aaf45a67dac4ebdc8544bebcd895b5508bd4f8b73c2e1f3b6191b7942e18b6
d7c14e6768326aa0768bd9686ae71db052396dce61ec0e63ea7b26fc8d24d29c
```

## Independent determinant

The C++ verifier uses ordinary modular row elimination, with row swaps tracked in the determinant and pivot inverses checked explicitly. All products use integer arithmetic within the stated bounds. It imports no author routine and no FLINT or other matrix implementation. Two hand-computable nonsingular and singular matrices check the elimination conventions before the new matrix is processed.

The full independent replay returned

$$
\operatorname{rank}(B_F|_{W_0})=1636,
\qquad \det(B_F|_{W_0})=6611\pmod{65521}.
$$

Only after this reconstruction and elimination does the driver compare the result with the frozen author output. The determinant, weight-zero dimension, corrected four-form support, and twelve-form support all agree. The complete run took approximately 5.56 seconds on the review host; this time is metadata, not proof evidence. The uncorrected Casimir ranks and optional kernel diagnostics were not replayed and are not premises of this verdict.

Reproduce with the standard library and a C++17 compiler:

```sh
uv run python research/syk-r-charge-concentration/msg/nonic-casimir-review.py
```

## Full representation argument

The passage from the small block to the full pairing is valid. Since the weights of $V$ are even, all weights of $W=\Lambda^6V$ are even. Therefore every characteristic-zero irreducible constituent has even highest weight and contains weight zero. Merely having integral highest weights would not suffice; the needed evenness is explicitly present here.

Invariance makes the radical of $B_F$ a submodule. A nonzero radical would have a nonzero weight-zero vector. Conversely, a weight-zero vector pairs only with weight zero by $h$-invariance, so a vector in the radical of the restricted block is already in the full radical. The modular determinant proves that the rational restricted block is nondegenerate. Complete reducibility in characteristic zero then rules out a nonzero full radical.

Thus the full symmetric pairing on $\Lambda^6V$, of dimension $\binom{21}{6}=54264$, is nondegenerate. No computation of that large matrix and no claim about irreducible modular representations are needed.

## Actual strong conclusion

Fixing a volume with value one on the ordered basis identifies the rational twelve-form with a unique actual nine-vector $C$. Its pairing $\mathrm{vol}(Cxy)$ equals $F(xy)$, so perfect exterior duality makes $C:\Lambda^6V\to\Lambda^{15}V$ an isomorphism.

Any nonzero lower-degree annihilator could be extended by a suitable disjoint monomial to a nonzero degree-six annihilator. Thus multiplication by $C$ is injective through degree six. In the source's phrase about dual maps being surjective in degrees 15 through 21, these are the **target degrees**: the corresponding maps start in degrees 6 through 12. Equivalently, cohomology duality gives $H_C^j=0$ for $j\ge15$ directly from the lower vanishing. There is no incoming boundary in degrees at most six because $q=9$.

The cohomology support is therefore contained in $[7,14]$, strictly inside the closed GCW window $[6,15]$. The full critical determinant is a polynomial in the unrestricted nonic coefficients and is nonzero at this rational witness. Its nonvanishing locus is a nonempty Zariski-open dense subset of the full coefficient space, on which the same strong conclusion holds.

No mathematical correction to the frozen proof is required. This report certifies the corrected invariant-four-form construction and its strong seed at $(N,q)=(21,9)$. It does not certify further depth or extension claims, a new RC dimension, or a uniform theorem about invariant powers or all odd interaction orders.
