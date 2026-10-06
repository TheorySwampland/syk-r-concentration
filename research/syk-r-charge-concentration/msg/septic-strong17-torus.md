# A torus candidate for a strong septic on seventeen variables

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: the single authorized actual-coefficient trial passed; this complete source is frozen for fresh independent reconstruction and a whole-source audit. The parent proposed testing strong septic existence at dimension seventeen as a sufficient premise for the eighteen-variable length-two auxiliary block. The author proposed and proved the torus reduction before executing the trial. The parent authorized one deterministic candidate, with no dense $6188\times6188$ calculation and no second seed without further analysis. No earlier accepted certificate was replayed. The author and parent are contributors, not fresh reviewers.

All thirty-one blocks below are invertible modulo $65521$. Subject to the separate independent certificate audit, their literal integer coefficient gives a strong septic on dimension seventeen. No additional depth rank was computed; its eventual use is through the accepted full-space depth inheritance theorem.

## Exact critical criterion

Let $V=\mathbf Q^{17}$ with ordered exterior basis $e_0,\ldots,e_{16}$ and top form $e_0\cdots e_{16}$. For an actual septic $S\in\Lambda^7V$, define

$$
B_S(\alpha,\beta)=\operatorname{top}(S\alpha\beta),
\qquad \alpha,\beta\in\Lambda^5V.
$$

Since degree five is odd, this is an alternating bilinear form. Its dimension is $\binom{17}{5}=6188$, which is even. Nondegeneracy is equivalent to

$$
S:\Lambda^5V\xrightarrow{\sim}\Lambda^{12}V.
\tag{1}
$$

An isomorphism in (1) implies injectivity in every degree at most five by multiplying a hypothetical nonzero lower kernel vector by a complementary monomial to degree five. There are no incoming differentials in those degrees. Exterior duality supplies vanishing in every degree at least twelve. Thus (1) implies strong support $\operatorname{supp}H_S\subseteq[6,11]$. Conversely, strongness forces (1), so this is an exact criterion.

## Torus decomposition before computation

Give $e_i$ torus weight $i-8$. The total weight of the volume is zero. Restrict $S$ to the actual weight-zero coefficient space

$$
S=\sum_{\substack{|K|=7\\\sum_{i\in K}i=56}}c_K e_K.
\tag{2}
$$

There are exactly $734$ such seven-subsets. The condition merely specifies a linear family of exterior coefficients. No $\mathfrak{sl}_2$ invariance is imposed.

The weight of a source monomial $e_I$, $|I|=5$, is $w(I)=\sum_{i\in I}i-40$. It ranges from $-30$ to $30$. Since (2) and the volume both have weight zero, $B_S$ pairs weight $w$ only with weight $-w$. The coordinate reversal $i\mapsto16-i$ bijects their monomial bases. Consequently the full alternating form is nondegenerate if and only if the weight-zero block and each of the thirty positive-to-negative blocks is invertible:

$$
B_0:\Lambda^5V[0]\times\Lambda^5V[0]\to\mathbf Q,
\qquad
B_w:\Lambda^5V[w]\times\Lambda^5V[-w]\to\mathbf Q
\quad(1\le w\le30).
\tag{3}
$$

The zero block is alternating. Its dimension is $252$, even; the positive blocks need not be alternating. A nonzero weight contributes the full alternating summand $\begin{psmallmatrix}0&B_w\\-B_w^\mathsf T&0\end{psmallmatrix}$, so invertibility of $B_w$ is both necessary and sufficient. These blocks exhaust the entire source; this does not infer a rank from a weight-zero subspace alone.

The ordered block sizes, at weights $0,1,\ldots,30$, are

$$
(252,249,247,240,233,222,212,197,184,168,154,137,123,107,94,
80,68,56,47,37,30,23,18,13,10,7,5,3,2,1,1).
\tag{4}
$$

They satisfy $252+2\sum_{w=1}^{30}\dim\Lambda^5V[w]=6188$. The counts in (2) and (4) were obtained by enumerating finite subsets only, before any matrix or determinant calculation. The total number of entries across the one-sided blocks in (3) is $591268$, with maximum block size $252$.

## Literal coefficient and sign

All subsets are increasingly ordered, and the bases inside each block use the lexicographic order of their five-tuples. For disjoint five-subsets $I,J$, let $K$ be the seven-element complement of $I\cup J$. Put

$$
\epsilon(A,B)=(-1)^{\#\{(a,b)\in A\times B:a>b\}}.
$$

The matrix entry is

$$
\boxed{
B_S(e_I,e_J)
=\epsilon(I,J)\epsilon(I\cup J,K)c_K
}
\tag{5}
$$

when $I\cap J=\varnothing$, and zero otherwise. Indeed moving the degree-seven coefficient past the two degree-five inputs has sign $(-1)^{7(5+5)}=1$, after which the two displayed shuffle signs produce the ordered volume. Interchanging $I,J$ changes the sign by $(-1)^{25}=-1$, as required. If their weights are opposite, their complement automatically satisfies the weight-zero coefficient condition in (2).

The deterministic generator uses one shared nonzero integer $c_K\in\{-100,\ldots,-1,1,\ldots,100\}$ for every allowed $K$. For its bit mask $m_K=\sum_{i\in K}2^i$, form the ASCII string `septic17-torus-v1:1707:<m_K>`. Take the first eight bytes of its SHA-256 digest as an unsigned big-endian integer $a_K$, let $r_K=a_K\bmod200$, and set $c_K=r_K-100$ if $r_K<100$, otherwise $c_K=r_K-99$. The complete integer coefficient array is retained. This specifies one actual rational form, independently of any modular calculation.

All blocks are evaluated modulo the single prime $65521$ using (5). If every determinant is nonzero, the corresponding integer block determinants are nonzero, proving (1) over $\mathbf Q$ and hence in characteristic zero. A zero modular determinant would be inconclusive about characteristic-zero singularity, and would not permit another candidate without the parent's requested analysis.

## Resource and review boundary

The full dense matrix would have $38291344$ entries, requiring about $153.2$ MB even in a bare 32-bit array before any elimination workspace. It is not constructed. The block representation has $591268$ entries, or about $4.73$ MB in bare 64-bit modular storage; the Python representation and recorded output add overhead. The generator records wall time, peak process memory, all coefficient and basis arrays, every literal modular block array, every determinant, and its own source hash. The largest determinant computation is $252\times252$.

The proposed consequence for the eighteen-variable length-two block is kept in the separate `septic-eighteen-two-string-progress.md`. This note does not infer depth from a particular determinant witness: the accepted full-space inheritance theorem supplies depth only after intersecting its nonempty open with independently established strong existence.

## Retained determinant certificate

The one authorized trial returned the following nonzero determinants modulo $65521$:

| Weight | Dimension | Determinant |
| --- | --- | --- |
| $0$ | $252$ | $6285$ |
| $1$ | $249$ | $13769$ |
| $2$ | $247$ | $32276$ |
| $3$ | $240$ | $4467$ |
| $4$ | $233$ | $3067$ |
| $5$ | $222$ | $6068$ |
| $6$ | $212$ | $53808$ |
| $7$ | $197$ | $17827$ |
| $8$ | $184$ | $32851$ |
| $9$ | $168$ | $33442$ |
| $10$ | $154$ | $30549$ |
| $11$ | $137$ | $42003$ |
| $12$ | $123$ | $25686$ |
| $13$ | $107$ | $1492$ |
| $14$ | $94$ | $16652$ |
| $15$ | $80$ | $59372$ |
| $16$ | $68$ | $17774$ |
| $17$ | $56$ | $26217$ |
| $18$ | $47$ | $32179$ |
| $19$ | $37$ | $117$ |
| $20$ | $30$ | $50018$ |
| $21$ | $23$ | $61086$ |
| $22$ | $18$ | $61030$ |
| $23$ | $13$ | $43701$ |
| $24$ | $10$ | $8177$ |
| $25$ | $7$ | $38783$ |
| $26$ | $5$ | $48806$ |
| $27$ | $3$ | $39490$ |
| $28$ | $2$ | $2394$ |
| $29$ | $1$ | $3$ |
| $30$ | $1$ | $47$ |

Thus (3) and (5) certify a nonzero integer critical determinant, proving (1) after acceptance of the computational premise. Its nonvanishing is an open condition in the full affine space $\Lambda^7\mathbf C^{17}$. In particular, this establishes a nonempty full strong coefficient open; it is not a statement restricted to the torus family.

The execution used `uv run --with python-flint python research/syk-r-charge-concentration/msg/septic-strong17-torus.py`. The generator reported $0.297210$ seconds of elapsed trial time and $38862848$ bytes of peak process memory. These are recorded measurements, not asymptotic estimates. The retained JSON has $1518650$ bytes and contains all $734$ signed integer coefficients, every ordered row and column basis, all $591268$ modular entries, and all thirty-one determinants. Each block also has a SHA-256 of its row-major unsigned-16-bit little-endian entry array. No rank or determinant was computed for the full $6188$ matrix.

| Artifact | SHA-256 |
| --- | --- |
| `msg/septic-strong17-torus.py` | `2760b927ef783083214734e15676030442a6d3abe8a81ac2ade771ae9519f171` |
| `msg/septic-strong17-torus.json` | `60536081129fb0da634d38a5e7fe9b191910c6e42de1e996e984e5cdd1ebedae` |

The JSON additionally records the hash of the analytic reduction as it stood before the authorized trial. This final source adds the outcome table and proof consequence, so its final source hash is different and must be bound by the independent review. Independent reconstruction must recover the literal matrices from the declared exterior coefficient and signs, rather than merely trusting the recorded arrays or executing the author's generator.
