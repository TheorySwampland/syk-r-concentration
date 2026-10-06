# Accepted result

The full fixed `conj:RC` remains unresolved. This file records results established in this research unit; imported coverage remains separately documented in the [input guide](../input/README.md).

The new concentration result is **$q=9$ in dimensions 28 and 29**, giving every $9\le N\le29$ together with the imported short range. Its complete proof and independent certificate replay are recorded in result 6 below. The next uncovered nonic dimension is 30.

## 1. Linear universal cycle

Let $V=\mathbb C^N$, let $q\ge1$ be odd, and let $0\le p<N-q$. If a complex-linear map $T:\Lambda^qV\to\Lambda^pV$ satisfies $C\wedge T(C)=0$ for every $C$, then

\[
T(C)=C\wedge\beta
\]

for a unique fixed $\beta\in\Lambda^{p-q}V$, with the negative-degree exterior power interpreted as zero. Thus every coefficient-linear universal cycle in this range is a boundary. The strict range matters; the review supplies a counterexample at $(N,q,p)=(6,3,3)$ outside it.

The [complete proof](../work/linear-universal-cycle.md), SHA-256 `1956ee8c9b88358b343817dc8711e702509743854b964a5e55f500975ee9ba6e`, passed a [fresh independent full review](../msg/linear-cycle-review.md) with no mathematical correction. The argument isolates monomial coefficients and then propagates them along an elementary connected disjointness graph. No finite numerical experiment is used to infer a universal assertion.

Every requested lower GCW degree satisfies the theorem's range. If generic cohomology fails there, clearing denominators of a rational cycle and splitting by coefficient degree gives a nonboundary homogeneous polynomial cycle. The constant component is zero, and the linear component is a boundary. Consequently a possible generic defect requires coefficient degree at least two.

This is a restriction on potential obstructions, not a new concentration range. It leaves higher coefficient degrees uncontrolled and does not settle RC or GCW.

## 2. Polynomial universal cycle in exterior degree q

Let $q\ge3$ be odd, $d\ge1$, and $N\ge2q+d$. Every homogeneous polynomial map $T:\Lambda^q\mathbb C^N\to\Lambda^q\mathbb C^N$ of coefficient degree $d$ satisfying $C\wedge T(C)=0$ identically is

\[
T(C)=f(C)C,
\]

where $f$ is a unique homogeneous scalar polynomial of degree $d-1$. The [complete proof](../work/polynomial-universal-cycle.md), SHA-256 `0ad1a476a71d782819b672ec71bc91c0563de9f4b7e9a33cd54d98be32197ce0`, passed a [fresh independent full review](../msg/polynomial-cycle-review.md) without mathematical correction.

The proof first shows a general support statement: if a coefficient-degree-$d$ universal cycle has exterior degree $p$ and $N\ge p+q+d$, every exterior monomial in a coefficient component contains some entire $q$-set appearing among that component's coefficient factors. For $p=q$, the component on $e_I$ is divisible by $c_I$. Comparing coefficients makes the resulting quotients equal along a disjointness graph. The graph remains connected after deleting all edges that could admit competing complementary-pair contributions; a direct common-neighbor count handles repeated coefficient factors as well.

At the first uncovered degree-$q$ layer, $N=3q+1$, all coefficient degrees $d\le q+1$ are covered. Since this dimension is even, degree $q$ lies in a required nonzero-index residue strictly below the central window. Any generic defect there must therefore have a nonboundary polynomial representative with a homogeneous component of coefficient degree at least $q+2$.

The theorem supplies no upper bound on the coefficient degree needed by a generic kernel. It does not extend the accepted RC dimension range.

## 3. Veronese reformulation and general polynomial bound

The universal coefficient complex has an exact description by stable Veronese Koszul homology. Dualizing a coefficient-degree-$d$, exterior-degree-$p$ term and twisting by $\det V$ gives

\[
\operatorname{Sym}^d(\Lambda^qV)\otimes\Lambda^{N-p}V.
\]

Evaluation on a purely odd vector space identifies the actual differential with the stable transpose of the ordinary Veronese Koszul differential. Thus universal cohomology is obtained from $\mathcal K_{d,N-p}^{(q)}$ by retaining Schur partitions $\mu$ with $\mu_1\le N$ and evaluating $\mathbf S_{\mu'}V$. Transposition must precede finite-dimensional truncation. The [complete derivation](../work/veronese-bridge.md), SHA-256 `4163ed0c0591260bd93ad0057318ea1dd0b35c13fb5a24c6724efeb13d266a9c`, passed a [fresh full review](../msg/veronese-review.md).

The matching-complex correspondence and vanishing theorem in [Raicu, Theorems 2.1–2.2](https://ems.press/content/serial-article-files/32122?nt=1), then give the stronger general statement

\[
\mathcal H_{d,p}=0\qquad\text{whenever }0\le d\le N-p-q.
\]

In particular, a homogeneous universal cycle in this range is a polynomial boundary of coefficient degree one less, in every physical degree $p$. The reviewer checked the source and index translation explicitly. This supplies a literature-based extension of results 1–2; their elementary proofs remain independent, and no literature novelty is claimed for this vanishing range.

Generic cohomology is the rank of the coefficient module, so in general a nonzero universal class can be torsion and need not yield a generic defect. At $p=q$ and $N>q$, however, the boundary line $S\mathcal C$ is saturated, and the universal cohomology module is torsion-free. Consequently $\mathrm{RC}_{3q+1,q}$ is exactly equivalent to the absence of width-$\le3q+1$ partitions in every $\mathcal K_{d,2q+1}^{(q)}$. It is also equivalent to that exclusion at the single finite degree $d=\binom{3q+1}{q}-2$, by a minor-based bound on polynomial kernel generators.

The width exclusion above the established degree range is unproved. This reformulation does not establish the first boundary for all $q$, or full RC.

## 4. Construction limitation

Every acyclic matching on the complete inclusion graph of $\Lambda^pV\to\Lambda^{p+q}V$ has at most $\binom{N-q}{p}$ matched edges, sharply. Thus it cannot supply the generic degree-one rank required by GCW, or by RC in a nonzero-index residue. This limits raw full-support matching, not the actual matrix rank; sparse support, elimination, and signed sums of determinant terms remain available.

For the commuting-pair family

\[
C=\sum_{i=1}^r x_i f_i(y_1z_1,\ldots,y_mz_m),\qquad q=2k+1,
\]

with each $f_i$ homogeneous of degree $k$ in the pair variables, protected cohomology gives $h_C^{m+a}\ge2^m\binom ra$. It also retains $(x_1\cdots x_r)\Lambda^sW$ for $s<q-1$. The family therefore cannot satisfy GCW when $N=r+2m>3q$. The full argument identifies a nonzero-index offending degree in each parity, so every member also fails the fixed RC profile in that range.

Both complete sources, [matching obstruction](../msg/matching-probe.md) and [commuting-pair obstruction](../msg/novel-bridge.md), passed a [fresh full independent review](../msg/construction-review.md), with the degree-one GCW versus isolated RC distinction clarified. These are limitations of methods and special families, not counterexamples to generic RC.

## 5. Critical Pfaffian certificate

At $N=3q$, the alternating form $A_C(x,y)=[Cxy]_{\mathrm{top}}$ on $\Lambda^qV$ has radical $\operatorname{Ann}^q(C)$, so $h_C^q=\operatorname{corank}A_C-1$. Exhausting successive coefficient colors and repairing a tail whose edge colors are distinct yields a unique Pfaffian monomial. The [complete argument](../msg/critical-pfaffian.md), SHA-256 `75f9dfea2622d003bfaa5dacb8892737e9d5aaa22420779fcef0677cadd282d0`, and both compact certificates passed [fresh independent review and replay](../msg/pfaffian-review.md).

| $(N,q)$ | Certified principal minor size | Unique coefficient | Generic $h_C^q$ |
| --- | ---: | ---: | ---: |
| $(15,5)$ | 3002 | $-1$ | 0 |
| $(21,7)$ | 116278 | $+1$ | 1 |

Skew parity and the universal kernel give the matching upper bound on rank in both cases, so these endpoint multiplicities are exact. The quintic case supplies an alternative to an imported accepted endpoint result; the septic certificate establishes the stated exact endpoint. The reviewed scalar and vector covariant formulas express the same canonical rank problem but do not prove their nonvanishing uniformly.

These two finite certificates alone add no RC dimension. The degree-$q$ endpoint at $N=3q$ has zero index, so a large endpoint there would not itself be a generic RC counterexample.

## 6. Nonic concentration through dimension twenty-nine

GCW and the exact fixed RC statement hold generically for $q=9$ and every $9\le N\le29$. Dimensions 28 and 29 are new relative to the imported accepted range. The [complete assembly](../msg/q9-first-boundary.md), SHA-256 `bbb2abf18562d78c6b2fd96fc28c35a7dadaa50dcd56cff9e058634e4d017052`, passed a [fresh full independent review](../msg/q9-first-boundary-review.md).

The new finite input is a 21,600-color certificate for a principal Pfaffian minor of size 4,686,822 in the actual nine-form multiplication matrix on 27 variables. Every selected color is the same shared physical coupling wherever it occurs. Exhaustion forces exactly one matching with the certified coefficient monomial, whose coefficient is $\pm1$. The [independent verifier and report](../msg/critical-pfaffian-q9-review.md) checked all 525,096,000 candidate complement partitions, the 2,343,411 selected edges, and the exact three omitted vertices. It used no matrix-rank estimate and did not read the generator source.

The resulting generic endpoint bound is $h_B^9\le2$. On the intersection with the accepted principal-image rank-$q$ open, every nonzero endpoint class has coefficient-action rank at least nine. Projective incidence then gives one actual eight-form $\eta$ acting injectively on the entire endpoint. The form $B+z\eta$ on 28 variables has cohomology supported in degrees $10,\ldots,18$. One free spectator gives support in degrees $10,\ldots,19$ on 29 variables. These are precisely the two closed GCW windows; openness in the full coefficient spaces and the exact indices give RC with its prescribed multiplicities.

The endpoint at $(27,9)$ remains either zero or two; the certificate does not distinguish them. Generic degree-nine vanishing persists for all $N\ge28$, but the next moving-window requirement, degree ten at $N=30$, is not settled. Full universal RC remains open.
