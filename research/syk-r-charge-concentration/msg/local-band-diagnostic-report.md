# Local band diagnostic

Date: 2026-10-07. Author: Lacia. Status: terminal exact diagnostic of two predeclared coefficients; no extension of accepted coverage. The Markdown style skill is applied.

Both fixed GF(2) samples in the complete interval family with $R=2q-2$ fail the selected exactness test. This supplies no positive rank witness for that family. It does not establish generic band failure, a characteristic-zero generic defect, or a counterexample to the fixed universal RC conjecture.

## Scope

The only candidates are $(q,N,p)=(3,10,3)$ and $(5,16,5)$. For every permitted support $I=\{i_1<\cdots<i_q\}$ with $i_q-i_1\le 2q-3$, its coefficient is the low bit of the first SHA-256 digest byte of the ASCII string

```text
syk-r-charge-concentration/local-band-diagnostic/v1|q=<q>|N=<N>|I=<i1>,...,<iq>
```

Here the bracketed values are replaced by decimal integers and the dots by the remaining sites, with no spaces. The source fixes this rule before constructing either matrix. Both resulting forms are nonzero. No candidate, seed, field, or dimension was changed after seeing a result. Zero coefficients are allowed in this linear band coefficient space; these samples do not belong to its full-support locus.

The map computed is the actual exterior multiplication $d_C:\Lambda^p\mathbb F_2^N\to\Lambda^{p+q}\mathbb F_2^N$. Exterior generators have square zero; their signs reduce to one in GF(2). Since $p=q$ and $C\ne0$, the actual incoming map from $\Lambda^0$ has rank one, with image spanned by $C$. The retained computation checks $d_C C=0$. Both degrees lie strictly below the closed concentration window: $N-2p=4>3$ and $6>5$, respectively. Consequently the required exactness rank is $\binom Np-1$.

## Result

| $(q,N,p)$ | Permitted / active supports | Matrix size: target by domain | Actual outgoing rank | Required rank | Kernel dimension | Actual $h^p$ over GF(2) | Elapsed time |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $(3,10,3)$ | $22/9$ | $210\times120$ | $83$ | $119$ | $37$ | $36$ | $0.00050$ s |
| $(5,16,5)$ | $336/182$ | $8008\times4368$ | $4000$ | $4367$ | $368$ | $367$ | $0.18203$ s |

Times include coefficient and matrix construction, exact elimination, verification of all retained relations, and kernel inspection. They exclude interpreter startup and artifact serialization. Detailed phase times and runtime metadata are in [the result record](local-band-diagnostic-result.json).

The primary algorithm uses integer bitsets, eliminates columns on their highest nonzero target bit, and retains the domain combination for every pivot or dependency. Every retained pivot is checked against the original matrix. Every kernel dependency multiplies to zero and has a distinct highest domain coordinate, proving its independence. Its count is the domain dimension minus the number of pivots, proving completeness. Thus the reported ranks and kernels are exact. The source includes a separate lowest-bit row elimination for a passing sample; neither fixed sample passed, so this branch was not run.

## Kernel pattern

The cubic kernel contains $15$ coordinate basis cycles. Their images in the actual quotient by $\langle C\rangle$ are independent, leaving $21$ further dimensions represented by nonmonomial cycles. All $15$ coordinate cycles contain site $7$. One short additional representative is

$$
e_{137}+e_{157}.
$$

The quintic kernel contains just one coordinate cycle,

$$
e_{678\,15\,16},
$$

whose class is nonzero, leaving $366$ further quotient dimensions. One short additional representative is

$$
e_{678\,11\,13}+e_{678\,12\,13}.
$$

Here $e_{i_1\ldots i_p}=e_{i_1}\wedge\cdots\wedge e_{i_p}$ with sites in ascending order. Each displayed nonmonomial representative was retained as independent modulo both the incoming vector and all coordinate cycles. The full quotient representatives and complete kernel bases are recorded in the candidate JSON files. Their particular weights and factor patterns depend on the deterministic basis selection and should not be interpreted as a canonical decomposition.

The coordinate defects are directly explained by missing coefficients. For example, every active edge meets $\{1,2,7\}$ in the cubic sample, and every active edge meets $\{6,7,8,15,16\}$ in the quintic sample. Those supports therefore give cycles for the same literal $0/1$ coefficients over any field. They are not multiples of $C$. More generally, all $15$ and $1$ coordinate classes respectively remain independent over characteristic zero: the multiplication of a basis vector has no cancellation between distinct coefficient supports, and $C$ has a nonzero coordinate outside their span. Thus these specific integer lifts also fail exactness, with characteristic-zero cohomology at least $15$ and $1$ respectively. The larger dimensions $36$ and $367$ are asserted only over GF(2).

## Literal sign check

A separate [inspection source](local-band-diagnostic-inspect.py) evaluates the signed integer wedge of each of the two shortest representatives, using the same coefficient files and no new rank computation. This directly verifies a characteristic-zero cycle for each sparse sample; neither identity is inferred from reduction modulo two.

For the cubic sample, the only active disjoint coefficient for $e_{137}$ is $c_{245}=1$, and the only one for $e_{157}$ is $c_{234}=1$. Both products have sign minus, so

$$
C\wedge e_{137}=C\wedge e_{157}=-e_{123457}.
$$

Thus $e_{137}-e_{157}$ is a literal integral cycle. The plus-sign relation recorded over GF(2) instead has integral wedge $-2e_{123457}$.

For the quintic sample, the active disjoint coefficients occur in exactly the following three pairs. Every listed coefficient is one; all other coefficients whose supports are disjoint from the corresponding domain term are zero.

| Coefficient contributing to $C\wedge e_{678\,11\,13}$ | Coefficient contributing to $C\wedge e_{678\,12\,13}$ | Signs in that order |
| --- | --- | --- |
| $c_{9,10,12,14,15}$ | $c_{9,10,11,14,15}$ | $+1,-1$ |
| $c_{9,10,12,14,16}$ | $c_{9,10,11,14,16}$ | $+1,-1$ |
| $c_{10,12,14,15,16}$ | $c_{10,11,14,15,16}$ | $+1,-1$ |

Each pair produces the same target support. Consequently $e_{678\,11\,13}+e_{678\,12\,13}$ is a literal integral cycle. Both displayed characteristic-zero cycles are nonboundaries because the incoming line is spanned by $C$, which has active coefficients outside their two-term supports. The exact signed contributions are preserved in [the inspection record](local-band-diagnostic-inspection.json).

These are local identities of the two fixed sparse coefficients. Their vanishing depends on the stated coefficient zeros and equalities. In particular, the quintic relation pairs three independent coefficient ratios; its existence for this $0/1$ sample does not provide a relation for generic independent band coefficients.

## Interpretation

A passing rank minor over GF(2) would remain nonzero for the integral coefficient lift in characteristic zero, and odd exterior multiplication would supply the matching upper rank bound. Neither test produced that witness. A deficient specialization cannot bound the generic rank above; zero coefficients and reduction modulo two may both lower rank. Even the coordinate defects that lift to characteristic zero belong to these individual sparse samples and do not contradict the reviewed full-support monomial criterion at range $2q-2$.

The bounded diagnostic therefore offers no positive evidence for an all-dimensional exactness construction from this family. It does expose many nonmonomial cycles in the quintic sample after subtracting the actual incoming image. Whether any such mechanism persists under generic coefficients requires a separate analytic argument. No generic obstruction, finite-type boundary closure, or new RC case is proved here, and no random retry or parameter scan is proposed as part of this task.

## Artifact

* [Executable source](local-band-diagnostic-run.py), run with `uv run --no-project python research/syk-r-charge-concentration/msg/local-band-diagnostic-run.py` from the repository root.
* [Result and timing record](local-band-diagnostic-result.json), including the source SHA-256, Python version, and platform.
* [Cubic coefficient and exact kernel](local-band-diagnostic-q3-N10-p3.json).
* [Quintic coefficient and exact kernel](local-band-diagnostic-q5-N16-p5.json).
* [Signed inspection source](local-band-diagnostic-inspect.py) and [its result](local-band-diagnostic-inspection.json), checking two retained relations without recomputing a rank.
* Analytic context: [harmonic support criterion](local-band-harmonic-support.md) and [boundary closure limitation](local-band-boundary-closure.md).

All artifacts are confined to this research unit. Input material was read only. No accepted certificate was replayed and no additional candidate was evaluated.
