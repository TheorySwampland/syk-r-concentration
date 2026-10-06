# Septic extension on thirteen and fifteen auxiliary variables

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: analytic criterion and combinatorial resource count only. The parent requested these exact criteria and torus sizes while the eleven-variable witness undergoes complete review. No coefficient candidate, matrix entry, rank calculation, or determinant trial has been generated for either auxiliary dimension. The existing `conormal_counterexample` contributor is checking the algebra separately. Any future arithmetic requires the parent's further authorization and a separate retained certificate with fresh independent reconstruction and whole-source review.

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

The support $K$ has weight zero because the row and column have opposite weights. Formula (10) uses the same actual coefficient in every occurrence and across every string length. No coefficient values have yet been selected.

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

The first $s=13$ row and middle $s=15$ row overlap the separately certified eleven-variable consequences if that complete source is accepted. The new targets are then $N=32,36$ from $s=13$ and $N=38$ from $s=15$. These are prospective implications only. This note neither certifies a triple nor promotes any additional dimension.
