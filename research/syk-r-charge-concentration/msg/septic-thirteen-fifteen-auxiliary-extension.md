# A septic auxiliary torus certificate and retained candidate

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: the sole fifteen-variable candidate passed all seventy-seven blocks; the sole thirteen-variable candidate failed one of its fifty-six blocks. Both complete outcomes are retained without reseeding. This entire source and both outputs are frozen for independent reconstruction and a fresh whole-source review. The full analytic criterion, combinatorial count, and deterministic rules were written before either trial; both outputs bind that pretrial source. The parent requested the extension and proposed its uniform old-seed application scope. The author and `conormal_counterexample` independently checked the algebra; the author counted torus multiplicities by subset enumeration and the contributor independently counted them by dynamic programming. Their exact dimensions and resource totals agree. The parent read the complete criterion and authorized precisely one actual shared-coefficient trial for each dimension, with every opposite-weight block retained. These participants are contributors, not fresh reviewers.

## Result

The declared actual triple on fifteen auxiliary variables satisfies all three exact invertibility criteria below over the rationals. Therefore every strong depth-two septic on $2m+5$ old variables has an actual extension with

$$
\operatorname{supp}H_F\subseteq[m+7,m+13]
\quad\text{on }2m+20\text{ variables}.
$$

This is the closed GCW interval. The separately accepted old seeds on seventeen, nineteen, and twenty-three variables yield generic GCW, and hence fixed-parameter RC, at $N=32,34,38$ with respective support $[13,19]$, $[14,20]$, $[16,22]$. The first application uses the newly accepted strong-seventeen/depth premise. Dimension thirty-four overlaps the eleven-variable construction; the new applications supplied by this source are thirty-two and thirty-eight. Promotion of these conclusions requires acceptance of this complete source and its independent arithmetic reconstruction.

The thirteen-variable candidate has determinant zero modulo $65521$ in its length-three, weight-zero block of size $92$; its other fifty-five blocks have nonzero determinants. That is a retained modular failure only. It neither proves characteristic-zero singularity of this candidate nor an obstruction to the entire thirteen-variable family, and it supplies no dimension-thirty-six conclusion.

## Exact old-seed criterion

Let $D\in\Lambda^7V$ be strong of quadratic depth two, where

$$
\dim V=2m+5,\qquad\operatorname{supp}H_D\subseteq[m,m+5].
$$

For the same physical quadratic $L$, the homogeneous strings have centers $m+2,m+3$ and possible bottom/length types

$$
(m,3),(m+1,3),(m+1,2),(m+2,2),(m+2,1),(m+3,1).
\tag{1}
$$

These are exactly the accepted old premises bound in [the eleven-variable source](septic-eleven-auxiliary-extension.md). The new strong-seventeen premise has its independent passing review. Strong depth two at dimensions nineteen and twenty-three is already assembled and completely reviewed in [the eight-variable source](odd-q-eight-auxiliary-extension.md). No compatibility among their particular seed formulas is required.

Take $s\in\{13,15\}$, $\dim X=s$, and choose one actual common triple

$$
\sigma\in\Lambda^7X,\qquad\rho\in\Lambda^5X,\qquad\Psi\in\Lambda^3X.
$$

Set

$$
F=D+\sigma+L\rho+L^2\Psi.
\tag{2}
$$

The accepted one-even-operator theorem gives its exact model on each old string:

$$
R_r\otimes\Lambda X,\qquad R_r=\mathbf C[t]/(t^r),\quad |t|=2,
\qquad\delta=\sigma+t\rho+t^2\Psi.
\tag{3}
$$

The constant old-parity scalar is irrelevant to injectivity. Every auxiliary term has positive degree, so the exact model theorem applies to the entire displayed differential.

Put $a=(s-9)/2$, so $a=2,3$ respectively. The required lower GCW endpoint in physical dimension $N=2m+s+5$ is $m+(s-1)/2=m+a+4$. To eliminate all degrees through $m+a+3$, the largest offset for a length-$r$ string is

$$
d_r=r+a,
\tag{4}
$$

because its smallest possible bottom is $m+3-r$. Thus the three maximal source spaces are

$$
E_{r,s}=\bigoplus_{i=0}^{r-1}t^i\Lambda^{d_r-2i}X,
\tag{5}
$$

omitting negative exterior degrees. Retaining every component, the literal maps are

$$
\begin{aligned}
T_{1,s}:&\ \Lambda^{a+1}X\longrightarrow\Lambda^{a+8}X,
&&\alpha\longmapsto\sigma\alpha,\\
T_{2,s}:&\ \Lambda^{a+2}X\oplus t\Lambda^aX
\longrightarrow\Lambda^{a+9}X\oplus t\Lambda^{a+7}X,
&&(\alpha,\beta)\longmapsto(\sigma\alpha,\rho\alpha+\sigma\beta),\\
T_{3,s}:&\ \Lambda^{a+3}X\oplus t\Lambda^{a+1}X\oplus t^2\Lambda^{a-1}X
\longrightarrow\Lambda^{a+10}X\oplus t\Lambda^{a+8}X\oplus t^2\Lambda^{a+6}X,
&&(\alpha,\beta,\gamma)\longmapsto
(\sigma\alpha,\rho\alpha+\sigma\beta,\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
\tag{6}
$$

Their full source dimensions and parities are

| Auxiliary dimension | Length $r$ | Source | Dimension | Pairing |
| --- | --- | --- | --- | --- |
| $13$ | $1$ | $\Lambda^3X$ | $286$ | Alternating |
| $13$ | $2$ | $\Lambda^4X\oplus t\Lambda^2X$ | $793$ | Symmetric |
| $13$ | $3$ | $\Lambda^5X\oplus t\Lambda^3X\oplus t^2X$ | $1586$ | Alternating |
| $15$ | $1$ | $\Lambda^4X$ | $1365$ | Symmetric |
| $15$ | $2$ | $\Lambda^5X\oplus t\Lambda^3X$ | $3458$ | Alternating |
| $15$ | $3$ | $\Lambda^6X\oplus t\Lambda^4X\oplus t^2\Lambda^2X$ | $6475$ | Symmetric |

If all three maps for a fixed $s$ are injective for one shared triple, lower-offset injection follows by auxiliary right-wedging, as in the eleven-variable argument. The highest tested offset is $5$ or $6$, below $7$. In fact the highest possible incoming physical degree is $m+a+3-7=m+a-4<m$, the old bottom. Therefore all tested cohomology has no incoming boundary.

The exact model kills degrees through $m+a+3$. Actual exterior duality then gives

$$
\boxed{\operatorname{supp}H_F\subseteq
\left[m+\frac{s-1}{2},\ m+\frac{s+11}{2}\right],}
\tag{7}
$$

the exact closed septic GCW. One actual triple satisfying the criterion yields a nonempty full physical coefficient open by rank semicontinuity. The bound is conditional until such a triple has been certified and reviewed.

## Frobenius pairing and complete torus reduction

Let $\lambda_{r,s}$ extract $t^{r-1}e_0\cdots e_{s-1}$. The Frobenius top degree is

$$
s+2(r-1)=7+2d_r.
$$

Thus the square pairing

$$
B_{r,s}(u,v)=\lambda_{r,s}(u\delta v)
\tag{8}
$$

represents (6) through perfect source/target duality. It is symmetric for $d_r$ even and alternating for $d_r$ odd. Each map in (6) must be invertible, not merely maximal rank on a quotient. In particular the $t^2X$ and $t^2\Lambda^2X$ components in the last rows of the table cannot be dropped.

Give $e_j$ torus weight $j-(s-1)/2$ and give the scalar $t$ weight zero. Restrict all three actual auxiliary forms to weight-zero coefficients, namely supports $K$ satisfying

$$
\sum_{j\in K}j=|K|\frac{s-1}{2}.
\tag{9}
$$

This is only a one-dimensional torus restriction; no $\mathfrak{sl}_2$ invariance is asserted. The top auxiliary volume also has weight zero. Consequently (8) pairs source weight $w$ only with weight $-w$. Coordinate reversal gives equal multiplicities at opposite weights.

Every weight must be included. It is sufficient to retain the zero-weight block and one positive-to-negative block for every positive weight. Their opposite blocks are their transposes with the global symmetry sign. The full pairing is invertible if and only if all these retained square blocks are invertible. The zero-weight alternating blocks must have even dimension; the counts below meet that necessary condition. This parity check does not prove nonsingularity.

For a future independently reconstructible certificate, order source basis labels $(i,I)$ first by $t$ power and then by lexicographic exterior support, within the specified weight. Pair rows of weight $w$ with columns of weight $-w$. If $I\cap J\ne\varnothing$ or $i+j>r-1$, the entry is zero. Otherwise set

$$
k=r-1-i-j,\qquad K=\{0,\ldots,s-1\}\setminus(I\cup J).
$$

Then $|K|=7-2k$ and the entry is precisely

$$
\epsilon(I,K,J)c_{|K|,K}.
\tag{10}
$$

The support $K$ has weight zero because the row and column have opposite weights. Formula (10) uses the same actual coefficient in every occurrence and across every string length. The exact deterministic coefficient values for the two authorized candidates are specified below, before either trial.

## Combinatorial size and resource estimate

The retained [weight-count script](septic-odd-auxiliary-weight-count.py) enumerates exterior subsets and their weights only. Its [output](septic-odd-auxiliary-weight-count.json) contains no coefficient values or matrix entries and explicitly records that no matrix or rank trial was performed. All opposite multiplicities, total dimensions, and parity counts are checked combinatorially.

| Auxiliary dimension | Allowed septic / quintic / cubic coefficients | Number of retained blocks | Largest block | Retained entry count |
| --- | --- | --- | --- | --- |
| $13$ | $94/73/18$, total $185$ | $16+19+21=56$ | $92$ | $73536$ |
| $15$ | $289/141/25$, total $455$ | $23+26+28=77$ | $303$ | $1005680$ |

At $s=13$, the zero-weight sizes at lengths one, two, three are $18,49,92$, with alternating, symmetric, alternating pairings. At $s=15$ they are $69,166,303$, with symmetric, alternating, symmetric pairings. Every alternating zero block is even dimensional. The largest block of each length is the zero-weight block; the full nonnegative-weight size lists are retained in the JSON.

Using modular entries in $0,\ldots,65520$, all retained entries require exactly $147072$ or $2011360$ bytes as raw unsigned 16-bit arrays. Their comma-delimited decimal JSON payload is at most $441216$ or $6034080$ bytes before bases, coefficients, hashes, and metadata. A largest single dense raw block requires $2\cdot92^2=16928$ or $2\cdot303^2=183618$ bytes. These are exact representation bounds, not bounds on interpreter or elimination-library memory.

The sum of cubed block dimensions, an upper arithmetic scale for ordinary dense elimination, is $4958930$ for $s=13$ and $220901048$ for $s=15$. A future builder can construct and eliminate one block at a time while retaining its bounded output. No matrix of the full dimensions $1586$ or $6475$ is needed. Actual time and peak process memory would have to be measured in a separately authorized run; none is claimed here.

## Application boundary

If the corresponding criterion succeeds and its whole assembly passes independent review, the accepted old seeds give

| Auxiliary dimension | Old strong dimension | New dimension | Closed GCW support |
| --- | --- | --- | --- |
| $13$ | $17$ | $30$ | $[12,18]$ |
| $13$ | $19$ | $32$ | $[13,19]$ |
| $13$ | $23$ | $36$ | $[15,21]$ |
| $15$ | $17$ | $32$ | $[13,19]$ |
| $15$ | $19$ | $34$ | $[14,20]$ |
| $15$ | $23$ | $38$ | $[16,22]$ |

The fifteen-variable rows are certified by the retained successful candidate, subject to independent reconstruction and whole-source review. The thirteen-variable rows remain conditional on another proof: this task's sole candidate failed and was preserved. The complete criterion and its old-seed scope were fixed before the trial.


## Exact candidate and retention rule

The prime is $65521$. For each $s\in\{13,15\}$, retain only the actual weight-zero supports (9) in each degree $\ell\in\{7,5,3\}$, and put every other exterior coefficient equal to zero. For a retained increasing support $K$, let $M=\sum_{j\in K}2^j$. Use the ASCII strings

```
septic-auxiliary-torus-v1:13:3213:<degree>:<mask>
septic-auxiliary-torus-v1:15:3815:<degree>:<mask>
```

for $s=13$ and $s=15$ respectively. Decimal integer fields have no padding or trailing newline. Interpret the first eight SHA-256 digest bytes big-endian and reduce modulo $200$ to a residue $z$. The coefficient is $z-100$ if $z<100$, and $z-99$ otherwise. Thus all $185$ or $455$ allowed coefficients are nonzero integers between $-100$ and $100$, and the same actual triple supplies every block at its dimension.

The generator `septic-odd-auxiliary-torus.py` accepts exactly one auxiliary dimension per execution. It uses (10), keeps all positive-to-negative blocks and the zero-weight block at all three string lengths, verifies each zero block's required symmetry, and retains the source degree, full ordered row/column labels, every modular entry, each determinant and packed entry-array hash, all actual coefficients, elapsed time, peak process memory, and source/generator hashes. Each candidate has its own JSON file, `septic-auxiliary13-torus.json` or `septic-auxiliary15-torus.json`. Existing output causes an immediate refusal to repeat that candidate. No dense full-size matrix is allocated.

A nonzero determinant for every retained block proves that the complete pairing is nonsingular over the finite field; the integer coefficient and entry recipe then proves each integer determinant is nonzero. The literal common triple consequently satisfies (6) over the rationals and complex numbers. The successful fifteen-variable candidate therefore supplies (7) and the fixed-parameter RC consequence in its three application rows. The same fixed auxiliary witness applies separately to each old seed. The failed thirteen-variable candidate has been preserved without another coefficient choice.

## Bound accepted premise

| Source or complete review | SHA-256 | Role |
| --- | --- | --- |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` | Exact one-even-operator model |
| `msg/nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` | Complete passing model review |
| `msg/odd-q-eight-auxiliary-extension.md` | `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4` | Accepted full strong-depth premise assembly at nineteen and twenty-three |
| `msg/odd-q-eight-auxiliary-extension-review.md` | `48df4f614dc400d01fd401ff09a5a23df6272355eab0353ad50ca7f712f77a79` | Complete passing premise review |
| `msg/septic-strong17-torus.md` | `05555622cbe3fb1a327da2eedf630874b1cc26ce070d99581be91e6d23ae9d52` | Independently certified strong-seventeen open |
| `msg/septic-eighteen-two-string-progress.md` | `16e86581f8f51be95c21f9a2b62b414ba88b1c5c2ec486435c4d947e211b7c86` | Exact inherited-depth specialization at seventeen |
| `msg/septic-strong17-review.md` | `856b17d8a3c8a4bd831684a603ede0bea5a0a56501206621809abc938e11e33e` | Passing independent strong-seed reconstruction and whole-source depth audit |

For the successful fifteen-variable application, dimension thirty-two uses the new strong-seventeen/depth premise and dimension thirty-eight uses the previously accepted strong-depth premise at twenty-three. The accepted premise sources and complete reviews were read for the earlier eleven-variable assembly. Their transitive certificates are not replayed here. The eleven-variable auxiliary certificate itself is not a mathematical premise for these thirteen- and fifteen-variable criteria or applications.

## Complete retained outcome

Both authorized candidates were executed exactly once. Every coefficient, ordered basis, modular matrix entry, and block determinant is retained in its separate JSON. No additional seed or dense full pairing was used.

| Auxiliary dimension | Outcome | Passed / total blocks | Largest block | Retained entries | Measured seconds | Peak process bytes | JSON bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $13$ | One modular determinant vanishes | $55/56$ | $92$ | $73536$ | $0.035792$ | $33046528$ | $379588$ |
| $15$ | Pass | $77/77$ | $303$ | $1005680$ | $0.377825$ | $45907968$ | $3069491$ |

The fifteen-variable zero-weight determinants for lengths one, two, three are respectively $18641$, $40901$, $60461$ modulo $65521$, and every positive-to-negative block determinant is nonzero. All those blocks, not just the zero-weight restriction, are necessary and are retained. For thirteen variables, the corresponding zero-weight determinants are $41285$, $28233$, $0$; every positive-weight block determinant is nonzero. No rank or characteristic-zero upper bound is inferred from the single modular zero.

| Artifact | SHA-256 |
| --- | --- |
| `septic-odd-auxiliary-torus.py` | `933309b3a9cb0dc8c69f365896868b143df76dc323b1e65d6a692bb7db9f2017` |
| `septic-auxiliary13-torus.json` | `20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6` |
| `septic-auxiliary15-torus.json` | `f48ae6192fc38ff4902f4132ca34564b2fb5e7f48226c13754d9124c43edc530` |
| Pretrial version of this source, bound in both JSONs | `2e1992de7017e21f9005909d4408b5d8f362225b876e5f15302c03a203fee068` |

The final source hash differs from the pretrial hash because it includes this exact outcome and scope update. The generator and both retained outputs are unchanged after execution. The separately retained terminal logs record all block determinants as each trial ran. The measured times and memory are observations of those executions, not asymptotic guarantees.
