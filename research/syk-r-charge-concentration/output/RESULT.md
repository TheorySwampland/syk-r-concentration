# Accepted result

The full fixed `conj:RC` remains unresolved. This file records results established in this research unit; imported coverage remains separately documented in the [input guide](../input/README.md).

Storage update, 2026-10-08: Owner authorized deletion of the generated q5/q7 vector banks, Gram and mask binaries, matrix caches, and native build outputs, including their Git history. Fixed inputs, executable recipes, mathematical proofs, reviews, and lightweight verification/provenance records remain. The [second cleanup](../work/evidence-cleanup-20261008/report.json) additionally removes duplicate upstream material and generated JSON arrays/logs. Upstream evidence is now cited at its fixed commit; the [citation ledger](../work/evidence-cleanup-20261008/citation-migration.json) records link-only changes to historical proof/review documents and their pre-migration hashes. Statements below about completed checks describe the historical verification; they do not claim that deleted replay data still exist. The [cleanup manifest](../work/storage-cleanup-20261008/deletion-manifest.json) identifies the removed files. The q7 critical computation remains incomplete due resource limits; no missing determinant or independent reconstruction is accepted.

The new concentration results are **$q=5$ in dimensions 38, 40, 53, and 55**, **$q=7$ in dimensions 24, 26 through 39, and 41**, and **$q=9$ in dimensions 28 through 31 and 33, 35, 37, 39, 41, 43**. Together with the imported range, these give every $5\le N\le41$, plus $43,45,47,49,51,53,55$, for quintics; every $7\le N\le39$, plus $41$, for septics; and every $9\le N\le31$, plus $33,35,37,39,41,43$, for nonics. Complete certificate proofs and independent reconstruction are recorded in results 6, 10–12, and 57; the other extensions are results 27, 30–32, 35–36, 38, 40–41, 43, and 45. The next uncovered dimensions are 42 for quintics, 40 for septics, and 32 for nonics.

A separate new strong nonic seed at $N=21$ has an explicit rational construction and an independently verified determinant; see result 24. This strengthens the available seed data inside the established concentration range.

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

There is also an exact monomial obstruction threshold for the complete interval family containing every $q$-subset of each consecutive $R$-site window. A basis vector $e_S$ is harmonic precisely when every actual support meets both $S$ and its complement. For full interval support this requires $R-q+1\le |S\cap W|\le q-1$ in every window. If $q\le R\le2q-3$, periodic words of weight $R-q+1$ give nonboundary classes in degree $p=t(R-q+1)$ at $N=tR$ for every coefficient choice. Every even $t$ with $t(2q-2-R)>q$ violates the required RC profile in a nonzero-index residue. This excludes an all-dimensional construction at that fixed range, without claiming failure in every sufficiently large dimension or failure of full-space generic RC.

At $R=2q-2$, the harmonic basis vectors are exactly periodic words of weight $q-1$. For $N=aR+r$ they number $\binom rk\binom{R-r}{q-1-k}$ in degree $a(q-1)+k$, with $\max(0,r-q+1)\le k\le\min(r,q-1)$. They all satisfy $|2p-N|\le q-1$, so this monomial obstruction leaves the threshold family open. These are not complete cohomology dimensions. The [complete support proof](../msg/local-band-harmonic-support.md), SHA-256 `2a4a69d086dda1af53a15e3266bbf2c5ccaf7ab38fff7db85cdaa2411392a7e3`, and the [endpoint transfer calculation](../msg/local-band-construction.md), SHA-256 `66f57d6277f53d73772d9b0e096dd578baf0d82eab0836c0314c0c67c70dc320`, passed a [fresh complete independent review](../msg/local-band-review.md). The transfer source retains the actual incoming quotient and exhibits a nonzero quadratic correction for every odd $q\ge3$. Iteration still needs control of the resulting boundary modules and multiplication maps; no new RC case follows.

For odd $q\ge3$ and any linear quotient $V\twoheadrightarrow\overline V$ with kernel dimension $r$, the first nonzero actual cohomology degree $b(C)=\min\{p:H_C^p\ne0\}$ obeys

\[
b(\overline C)\le b(C)\le b(\overline C)+r.
\]

In particular, $C$ in the exterior ideal generated by an $r$-dimensional linear subspace has $b(C)\le r$, with actual incoming boundaries removed. This is an explicit consequence of the archived one-variable cone sequence. If the ordered scalar coefficients have the form $c_I=\lambda(\prod_{i\in I}X_i)$ for a symmetric $q$-linear feature functional, then $C$ belongs to the ideal generated by the feature rows, so $b(C)\le\dim\operatorname{span}\{X_i\}$.

For $c_I=\det(A_I)^2$ with $A$ a $q\times N$ matrix, the features $X_i=a_i a_i^{\mathsf T}$ give $b(C)\le q(q+1)/2$. Every member therefore fails GCW for $N>q(q+2)$ and violates the required fixed-RC profile at every even $N$ in that range. Moment-curve columns sharpen the bound to $b(C)\le2q-1$ and the threshold to $N>5q-2$. This includes strictly positive coefficients whose associated commuting polynomial is real stable. More generally, a symmetric coefficient polynomial of degree at most $D$ in each node variable gives $b(C)\le D+1$. The [complete proof](../msg/positive-coefficient-family.md), SHA-256 `d7b50495e920908459ada510d3ca5a309c40af4a3732440c5c70e9e91bc1349c`, passed a [fresh independent whole-source review](../msg/positive-coefficient-family-review.md). These special-family exclusions neither refute generic RC nor exclude growing feature rank; the odd-dimensional conclusion is GCW failure, with no automatic fixed-RC inference.

The growing principal-minor family $C_q(L)=\sum_{|I|=q}\det(L_I)e_I$, with $L$ an $N\times N$ symmetric matrix, escapes any containing-ideal dimension bound depending only on $q$. For every odd $q\ge3$ and $N\ge q$, a nonempty Zariski-open set of matrix parameters meets real positive definite matrices with every entry nonzero and has $H^p=0$ for $p<\lfloor N/q\rfloor$. A disjoint odd-cycle specialization gives the exact tensor cohomology, and the pencil $L_0+tI$ transfers these vanishings to every sufficiently large real $t$. This is the existing disjoint-volume slope, not central concentration. Conversely, every positive definite matrix tridiagonal in the stated order gives $\ell\wedge C_q(L)=0$ for $\ell=\sum_iL_{ii}e_i$, hence $b(C_q(L))=1$ and GCW failure when $N>q+2$, including fixed-RC profile failure at even $N$. The [complete proof](../msg/growing-principal-minor-family.md), SHA-256 `63a7e129ac60d5ecf4d99c695fddb2306d3b679ca223db5a3dc9bd8d88cd9ed4`, passed [fresh whole-source review](../msg/growing-family-whole-review.md). The full dense family remains undecided; its natural doubled-Gaussian coefficient projection supplies no multiplication identity for the physical differential.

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

The endpoint at $(27,9)$ remains either zero or two; the certificate does not distinguish them. Generic degree-nine vanishing persists for all $N\ge28$. This certificate alone does not settle the next moving-window requirement, degree ten at $N=30$; result 12 supplies that subsequent step. Full universal RC remains open.

## 7. Saturation in the first incoming layer

For $q\le p<2q$ strictly below the GCW window, the image of the universal incoming map is saturated over the coefficient polynomial ring. The proof strengthens the existing injection incidence estimate to codimension at least two for its rank-drop locus, then uses coprime maximal minors and Cramer's rule. Thus universal cohomology is torsion-free throughout this layer: generic vanishing is equivalent to vanishing in every coefficient degree, and to the corresponding stable Schur-width exclusion.

The [full argument](../work/veronese-saturation.md), SHA-256 `09ac6735487290e3df06a3e5949d953a73fe4a0be1b52c63d1d782b23f1ea8b5`, passed [fresh independent review](../msg/veronese-saturation-review.md). A single finite sufficient-and-necessary coefficient degree is $\binom Np-\binom N{p-q}-1$. Its vanishing is not proved. Together with the boundary-free degrees, the formulation covers every lower GCW degree when $N\le5q$; it does not assert GCW throughout that range.

## 8. A conditional cone criterion from nonsingular multiplication

For a nonsingular bilinear map $\mu:K\otimes A\to E$ and fixed $0\ne c\in K$, a generic $a\in A$ induces an injection $K/\mathbb Cc\to E/\mu(c,A)$. No bound on $\dim K$ relative to $\dim A$ is needed. The proof uses finiteness of the induced Segre projection and bounds the parameter locus where the quotient coefficient action has small rank.

The [complete theorem and physical application](../work/regular-kernel-cone.md), SHA-256 `68acd07a73abf6a180175d5997b4143f23ca8102d5a52479db17028d68cbdd55`, passed [fresh full review](../msg/regular-kernel-review.md). Applied to $K=\operatorname{Ann}^q(B)$ on $3q$ variables, it gives GCW at $3q+1$ if every nonzero member of $K$ is injective on $\Lambda^{q-1}V$. This complete-kernel regularity is an open condition, but its generic existence for all higher odd $q$ remains unproved. The result supplies a sufficient mechanism, not an unconditional extension.

## 9. A semistable excluded family

For every odd $q\ge5$, the sum of three disjoint volume $q$-forms is semistable under $\mathrm{SL}_{3q}$ and has a nonzero degree-$(q-1)$ annihilator. Thus lower noninjectivity does not imply instability. Nevertheless, a generic degree-$q$ kernel avoids the whole projective orbit of that form: the incidence image has codimension at least $3\binom{2q}{q}-6q^2-6>0$.

The [complete proof](../work/semistable-lower-kernel.md), SHA-256 `7a4dc1abe9a2a272249e5f5d80601956862a4a9195a710337739ebe2bb8c06e8`, passed [whole-source independent review](../msg/semistable-lower-kernel-review.md). It rules out a proposed blanket instability filter while excluding this particular counterfamily generically. Other lower-noninjective strata, and the complete-kernel regularity premise, remain uncontrolled.

## 10. Symmetric certificate and septic concentration through dimension twenty-five

Generic GCW and the exact fixed RC statement hold for $q=7$ and every $7\le N\le25$. Dimension 24 is new relative to the imported range. The [complete assembly](../msg/septic-strong23-concentration.md), SHA-256 `17bc569555601893f9beed1cd4dde27ac1448bb888ce385421c75e9fa9c741b7`, passed a [fresh full review](../msg/septic-symmetric-review.md). That review resolves the pending status in the frozen assembly's introductory paragraph.

At $N=q+2p$ with even $p$, the actual top-wedge matrix on $\Lambda^pV$ is symmetric. Exhausted coefficient colors force transpositions in a determinant monomial, while a tail with distinct edge colors can use doubled edges and odd cycles. Reversing an odd cycle gives an equal contribution, so the complete coefficient is $\pm2^c$ for $c$ odd cycles. The [full proof](../msg/symmetric-critical-proof.md) passed [independent mathematical review](../msg/symmetric-critical-proof-review.md).

| $(N,q,p)$ | Matrix dimension | Certified principal minor size | Exact monomial coefficient | Generic endpoint cohomology |
| --- | ---: | ---: | ---: | ---: |
| $(17,5,6)$ | 12376 | 12359 | $+2$ | $h^6=h^{11}=0$ |
| $(23,7,8)$ | 490314 | 490291 | $+2$ | $h^8=h^{15}=0$ |

The [independent verifier and report](../msg/symmetric-critical-review.md) checked every prefix exhaustion, every residual edge color, the disjoint tail components, the exact omissions, and the exterior signs without reading the generator. The septic certificate exhausts 2371 colors and finishes with 389 doubled edges and a 61-cycle; the 23 omitted vertices are exactly the final isolated set. Generic incoming rank is 23, witnessed separately by a sum of two disjoint volume forms. Intersecting these opens proves that the entire middle kernel is the incoming boundary image. The quintic entry is an alternative certificate for an already accepted result.

Intersecting the new septic endpoint open with the imported GCW23 open gives strong support $9\le p\le14$, with polynomial

\[
P_{23,7}(t)=571781(t^9+t^{14})+1041348(t^{10}+t^{13})+1309574(t^{11}+t^{12}).
\]

One spectator gives support $[9,15]$ at dimension 24, and two give $[9,16]$ at dimension 25. Full coefficient-space openness and the fixed index lemma give generic GCW and RC. Dimension 25 was already accepted independently. This certificate and spectator argument do not establish degree-nine vanishing at dimension 26; result 11 supplies that subsequent step. No uniform exhaustion or tail-cover theorem proving all RC is claimed.

## 11. Higher Pfaffian and septic concentration through dimension twenty-seven

Generic GCW and the exact fixed RC statement hold for $q=7$ and every $7\le N\le27$. The new dimensions are 26 and 27. The [complete assembly](../msg/septic-second-boundary-concentration.md), SHA-256 `e9e3a2cef37942e71ac8c3cf16ef387e6d5334749b2c7c86938d1251564b4026`, passed a [fresh full review](../msg/septic-second-boundary-review.md), resolving the frozen source's pending-acceptance language.

The new certificate treats the alternating degree-nine matrix on 25 variables, whose vertices are nine-subsets and coefficient colors are seven-subsets. A 4809-color exhaustion prefix and a distinct-color ordinary matching tail retain 2,042,674 of its 2,042,975 vertices. The prescribed Pfaffian monomial occurs exactly once, with coefficient $\pm1$. The [independent replay](../msg/higher-critical-q7-review.md) checked all 116,906,790 complement partitions, the complete residual graph, all 968 tail pairs, and the exact 301 omissions. Odd-cycle determinant tails are not used for this alternating matrix.

The incoming degree-two map has generic rank 300, witnessed directly by a sum of three disjoint seven-volume forms. On the common open, incoming boundaries and alternating parity force

\[
r_9(25,7)=2042674,\qquad h^9(25,7)=h^{16}(25,7)=1.
\]

This positive endpoint pair is allowed by its zero-index residue. The [reviewed higher-boundary criterion](../msg/septic-second-boundary-criterion-review.md) verifies every hypothesis of the imported rank-seven coefficient-action theorem: the preceding GCW24/25 lower gaps, a nonempty open of good line quotients, and a uniform degree-one quotient gap obtained by avoiding two-plane ideals. A generic actual six-form coefficient kills the one-dimensional endpoint in a one-variable cone. The resulting support is $[10,16]$ at dimension 26; a spectator gives $[10,17]$ at dimension 27. Full-space openness and Euler indices give the stated fixed RC conclusions.

The next septic gap is dimension 28, where degree ten must vanish. This result does not control that degree or settle universal RC. The same reviewed criterion also supplies a conditional nonic threshold of at most 38 omitted vertices at $(N,p)=(29,10)$; no nonic minor is inferred from the septic certificate.

## 12. Nonic concentration through dimension thirty-one

Generic GCW and the exact fixed RC statement hold for $q=9$ and every $9\le N\le31$. Dimensions 30 and 31 are new. The [complete assembly](../msg/nonic-second-boundary.md), SHA-256 `3e511bd835c0ff2f6b89f02737495eaec61aab50e5b86439d263274ecd41972f`, passed a [fresh full independent review](../msg/nonic-second-boundary-review.md), resolving its frozen pending-review status.

The new symmetric determinant certificate concerns the actual degree-ten multiplication matrix on 29 variables, of size 20,030,010. Its 31,238-color exhaustion prefix and distinct-color tail retain a principal minor of size 20,029,980. The tail contains 2940 doubled edges and two odd cycles, of lengths 135 and 11. Their complete monomial coefficient is exactly $-4$. The [independent verifier and report](../msg/nonic-symmetric-review.md) checked every exhaustion, the entire residual graph, all exterior signs, and the exact 30 omitted vertices without reading the generator. No dense matrix or numerical rank estimate was used.

The incoming degree-one map has generic rank 29, so the certificate proves

\[
h^{10}(29,9)=h^{19}(29,9)\le1.
\]

The value remains either zero or one; symmetry imposes no skew-parity equality. On a common open with the accepted GCW28/29 and the required quotient gaps, the imported rank-nine coefficient theorem supplies an actual eight-form acting injectively on this endpoint. A one-variable cone gives support $[11,19]$ at dimension 30, and a spectator gives $[11,20]$ at dimension 31. Full coefficient-space openness and the fixed Euler indices prove the two RC instances.

The next nonic gap is dimension 32, requiring degree-eleven vanishing. This finite certificate does not prove that vanishing, a strong dimension-29 witness, or universal RC.

## 13. Uniform graph coverage and an actual cancellation barrier

For every odd $q\ge3$, put $p=q+1$ and $N=3q+2$. In the critical support graph, exhaust two disjoint coefficient colors $A,B$. Exactly $N$ vertices are isolated: $A\cup\{v\}$ for $v\notin A$ and $B\cup\{a\}$ for $a\in A$. Every other vertex belongs to a spanning disjoint union of doubled edges and odd cycles. The same conclusion holds after exhausting a third disjoint color. Thus the prefix and uncolored cover together reach exactly $\binom Np-N$ vertices, the desired endpoint-rank target.

The proof uses a symmetric-chain decomposition of a product of truncated Boolean lattices. Sending a rank-$p$ set up its chain to rank $N-p$, then taking its complement, gives a bijection to disjoint neighbors. The [complete construction](../msg/symmetric-uniform-progress.md), with its [sector proof](../msg/symmetric-sector-structure.md) and [sign analysis](../msg/symmetric-chain-sign.md), passed a [fresh whole-source review](../msg/symmetric-uniform-review.md).

This cover does not certify a nonzero determinant. For every odd $q$, an actual induced six-cycle in this residual graph has three repeated opposite-edge colors. Its four determinant terms have one common monomial and coefficients $-1,-1,+1,+1$, summing to zero. The uncolored coverage problem is therefore solved for this prefix, but a uniform shared-coefficient noncancellation argument remains missing. Neither a rank lower bound nor a new RC range follows from this graph theorem.

## 14. A uniform restriction on irregular kernel members

Fix odd $q\ge3$, let $V=\mathbb C^{3q}$, and let $K=\operatorname{Ann}^q(B)$ have generic dimension $k$. There is a nonempty full coefficient open on which every nonzero $\alpha\in K$ that fails injection on $\Lambda^{q-1}V$ has its own endpoint nullity $s=\dim\operatorname{Ann}^q(\alpha)$ satisfying

\[
s\ge\max\left\{\frac12\binom{2q}{q}+2,\ k+q+1,\ 2q+1\right\},
\qquad s\equiv\binom{3q}{q}\pmod2.
\]

More generally, if $K^2=0$, $B$ is injective in degree $1\le t<q$, and $0\ne\eta\in\operatorname{Ann}^t(\alpha)$, then

\[
\dim\operatorname{Ann}^q(\alpha)-k
\ge\dim\bigl((B\eta)\Lambda^{q-t}V\bigr)
\ge\binom{2q-t}{q-t}.
\]

The [complete derivation](../msg/kernel-geometry-progress.md), SHA-256 `4af171de2d49057762cec41a2da8928fb816aa596f9673d75f2c8841b5e38fbd`, passed [fresh whole-source review](../msg/kernel-geometry-review.md), with a subsequent typography-only change checked without repeating the audit. The generic cutoff combines the imported lower-injection codimension bound with incidence over each actual nullity stratum. Its fibers have dimension $s$, not $k$; no general-position assumption or addition of unrelated codimensions is used.

Large remaining nullities are not excluded. With $L=\operatorname{Ann}^q(\alpha)$, $R=\operatorname{Ann}^{q-1}(\alpha)$, and $T=\operatorname{Ann}^{q+1}(\alpha)$, the additional inequality $\dim(L^2+RT)\ge\dim L$ on relevant strata would suffice for generic avoidance, but is unproved. Complete kernel regularity and the conditional cone premise in result 8 remain open.

## 15. The exact first-row obstruction layer

For odd $q\ge3$, every $s\ge2q$, and every coefficient degree $d\ge0$, each Schur constituent $\mathbf S_\mu$ of the stable Veronese homology $\mathcal K_{d,s}^{(q)}$ satisfies $\mu_1\ge s+q$. Apply the accepted injection theorem at physical degree $q-1$ and dimension $s+q-1$, where the universal kernel is a submodule of a free module, then use the reviewed bridge. This excludes all smaller first rows in every coefficient degree simultaneously.

At the first boundary, $s=2q+1$ and physical dimension $N=3q+1$, the only retained possible partitions are

\[
\mu=(3q+1,\nu),\qquad |\nu|=q(d-1).
\]

Their determinant twist cancels: the corresponding dual obstruction summand is $\mathbf S_{\nu'}\mathbb C^{3q+1}$. Saturation means a nonzero such universal summand would be a genuine generic defect. No such summand is exhibited or excluded uniformly here.

The [full refinement](../msg/veronese-width-progress.md) and [primary-source audit](../msg/veronese-width-literature.md) passed [fresh complete review](../msg/veronese-width-review.md). The audit additionally transfers [Bruns–Conca–Römer, Corollary 3.7](https://arxiv.org/pdf/0902.2431), which gives full stable vanishing through $d=q+2$ in this strand. Hence the unresolved general coefficient range begins at $d=q+3$, improving the earlier cutoff by one. No literature novelty is claimed for that vanishing theorem.

Excluding the remaining single first-row layer would settle generic degree-$q$ vanishing at the first boundary and, by spectators, in every larger dimension. It would not by itself control all higher physical degrees required by universal RC. The inspected top-homology, fixed-degree stability, and ordinary graph-Laplacian results do not supply this missing exclusion.

## 16. An obstruction to invariant construction families

Let $V=A\otimes U$, with $\dim A=q$ and $\dim U=3$. The complete $\mathrm{SL}(A)$-invariant coefficient family in $\Lambda^qV$ is $\det A\otimes\operatorname{Sym}^qU$. Its common annihilator in exterior degree $p$ is exactly the sum of exterior Cauchy components indexed by partitions of first row three. It first appears in degree three as $\operatorname{Sym}^3A\otimes\det U$. Thus for every odd $q\ge5$, every form in this family has off-window cohomology in a nonzero-index residue. At $q=3$, the separate endpoint block calculation excludes the small-endpoint construction target without asserting an RC failure.

The [complete representation argument](../msg/symmetry-reduction-progress.md), SHA-256 `95d16db4f87e52e83097576520aa9f6d8db43ed84cb5b58951d59f517888fff7`, and its [special-linear](../msg/sl-invariant-family-obstruction.md) and [symplectic](../msg/sp-two-copy-obstruction.md) companions passed [fresh whole-source review](../msg/symmetry-reduction-review.md). Two analogous symplectic families are also excluded for odd $q\ge5$: the three-spectator invariant family has a cubic annihilator, while the two-copy family has an orthogonal irreducible with odd multiplicity, forcing an endpoint kernel larger than the sufficient target. Only the first of those two arguments asserts off-window failure.

The review corrected an overly strong screening condition. A successful family must have no common cycles below degree $q$, but at degree $q$ a nonzero common contribution may fit the allowed endpoint bound after quotienting by the boundary line. Vanishing of the common kernel through degree $q$ is a stronger screen, and passing it does not control kernels that vary with the coefficient. These exclusions concern specified special families, not generic RC.

## 17. Exact symplectic cone reduction

Write $q=2k+1$, $\dim W=3q+1$, and fix a symplectic two-form $\omega$ on $W$. For $C=\eta+z\omega^k$ on $W\oplus\mathbb Cz$, put

\[
R_\eta(v)=\eta\,(\omega^k\wedge-)^{-1}(\eta v),\qquad v\in\Lambda^qW.
\]

The inverse exists from degree $q+1$ to degree $2q$. There is an exact identification

\[
H_C^{q+1}\simeq\ker R_\eta/(\omega^kW+\mathbb C\eta),
\]

and both the residual operator and its boundary space are unchanged by $\eta\mapsto\eta+\omega^k\ell$. The boundary space has dimension $3q+2$ when $\eta\notin\omega^kW$, and dimension $3q+1$ in the exceptional case. On the lower-injective open, the cone sequence gives

\[
h_C^{q+1}=h_\eta^q+\operatorname{nullity}\bigl(\omega^k:H_\eta^{q+1}\longrightarrow H_\eta^{2q}\bigr).
\]

Thus strong success in this slice requires both the old first-gap exactness and a nondegenerate symmetric pairing on actual cohomology. The [complete reduction](../msg/symplectic-cone-progress.md), SHA-256 `66e03c10073a1c12482176b2d6d828aea112037b370993baedca57b75c448678`, passed [fresh full review](../msg/symplectic-cone-review.md), including separate audits of the cone sequence and primitive-block rank proof.

For two disjoint $q$-volume forms $\eta=A+B$ paired by $\omega$, the [symbolic calculation](../work/symplectic-two-volume-rank.md) proves exactly

\[
\operatorname{rank}R_{A+B}=2\binom{2q+1}{q}-4q-3,
\qquad
\ker R_{A+B}=\ker(\eta\wedge-)\oplus\omega^kW.
\]

Two independent proofs give this rank and a rigorous generic rank lower bound by openness. The special homological Lefschetz property does not thereby transfer to generic cohomology, whose dimension changes. Pure holomorphic plus antiholomorphic choices retain positive endpoint cohomology for every odd $q\ge5$, even after the stated shifts. These are obstructions to a strong endpoint witness in an allowed zero-index degree. The unrestricted mixed slice remains unresolved for $q\ge5$; no new RC range or generic counterexample follows.

## 18. The reachability condition in the conormal route

For $\alpha\in\Lambda^q\mathbb C^{3q}$, put $L=\operatorname{Ann}^q\alpha$, $R=\operatorname{Ann}^{q-1}\alpha$, $T=\operatorname{Ann}^{q+1}\alpha$, and $Q=L^2+RT$, with products denoting literal exterior-product spans. The unrestricted assertion $\dim Q\ge\dim L$ is false when cubic forms are included. Two exact cubic examples give $(\dim L,\dim Q)=(22,21)$ and $(30,28)$. The first has a common nonzero quadratic annihilator for every $B\in L$. The second contains a lower-injective $B$, certified by a minor $2^{28}$, but every $B\in L$ has middle rank at most 76, below the accepted global rank 80. Thus lower regularity alone does not rescue the assertion; neither example is reachable from the joint globally maximal-rank, lower-regular open.

The [complete synthesis](../msg/conormal-inequality-progress.md), SHA-256 `3ba9d99c6cf50bdf363d0ce700edf0507e43ce63b9c366bdb56c89e5573ec2cd`, passed [fresh whole-source review](../msg/conormal-synthesis-review.md), incorporating separate analytic reviews of both cubic failures, the reachable control, and the higher-degree pencil. An actually reachable cubic control has $\dim L=\dim Q=46$. Its previously accepted reachability ranks were reused without replay; the new product dimensions have a separate characteristic-zero derivation.

Two uniform positive tests are also established. For $\alpha=v\omega^{(q-1)/2}$ with nondegenerate $\omega$ on a $(3q-1)$-space,

\[
\dim Q=2\dim L-(3q-1)>\dim L.
\]

For the four-term pencil $\alpha=x(a+d)+y(b+d)$, where $a,b,d$ are disjoint $(q-1)$-volume forms, every odd $q\ge5$ satisfies

\[
\dim Q-\dim L\ge\binom{2q}{q}-(8q^2-3q+4)>0.
\]

The first test is itself unreachable from lower-regular $B$. The second shows that the natural higher-degree extension of the cubic failure does not retain that failure. A reviewed hyperplane block-rank bound supplies another conditional reachability filter, requiring a separate global rank comparison. The conormal inequality on all relevant reachable strata remains unproved. These diagnostics refine the premises of result 14; they neither refute generic RC nor add a concentration case.

## 19. A restriction on products between character spaces

At $N=3q$, let $B$ have globally maximal degree-$q$ multiplication rank, $K=\operatorname{Ann}^qB$, and $U=\Lambda^qV/K$. The accepted commuting operators $S_\kappa$ on the symplectic quotient $U$ have joint primary spaces $U_i$ with characters $\lambda_i\in K^*$, normalized by $\lambda_i(B)=1$. The next Schur-complement coefficient proves

\[
\operatorname{top}(\delta\,S_\kappa\delta\,S_\rho\delta)=0.
\]

Polarization implies that the top exterior product of three distinct primary spaces vanishes whenever their characters are not collinear. More precisely, for $u\in U_i$, $v\in U_j$, $i\ne j$, and arbitrary lifts, the actual product satisfies $\widetilde u\widetilde v=B\widetilde z$, where $z$ has primary support only on the affine line through $\lambda_i,\lambda_j$. This conclusion is independent of the lifts and permits nilpotent primary parts.

The [complete derivation](../msg/conormal-character-line.md), SHA-256 `2c4e5e9c6843a4d545dff9c1a42f934b2c2514ef5e8807b9343ed9b75493b338`, passed [fresh full review](../msg/conormal-character-line-review.md). A scalar-plus-nilpotent argument replaces any assumption of diagonalizability. Single-character and collinear-character cases remain possible; this theorem alone gives no kernel-dimension, conormal, or concentration bound.

## 20. A polynomial for the symmetric critical rank

For odd $q\ge3$, put $N=3q+2$, $p=q+1$, $M=\binom Np$, and let $A_C$ be the actual symmetric top-wedge matrix on $\Lambda^pV$. Write $T_C(v)=Cv$, $P(C)=\bigwedge^NT_C$, and let $J(A_C)$ be the signed complementary-minor matrix of size $M-N$. There is a unique polynomial, possibly zero, satisfying

\[
J(A_C)=\Delta_q(C)P(C)P(C)^{\mathsf T},\qquad
\deg\Delta_q=M-3N.
\]

Its existence does not assume maximal outgoing rank: the incoming rank-drop locus has codimension greater than one, so primitive Plücker coordinates remove every possible denominator. Nonvanishing of $\Delta_q$ is exactly generic $H_C^{q+1}=0$. Its relative character is the odd power $(\det g)^{2\binom{N-1}{q-1}-3q}$.

The [complete synthesis](../msg/uniform-determinant-progress.md), SHA-256 `b9338d6c22451df7ba50e4ad26da050bd958b89a2ef7488d2b8a012bc433c138`, passed [fresh full review](../msg/uniform-determinant-progress-review.md). It identifies the determinant after three disjoint color exhaustions as an exact coefficient of $\Delta_q$, equivalently a first-order wedge map on three-volume cohomology. It also proves a sufficient shared-color weight criterion: a spanning doubled-edge/odd-cycle cover selected by strict vertex-potential inequalities has coefficient $\pm2^c$, even with repeated colors.

No uniform feasible weighting or nonzero coefficient is constructed. Reviewed odd-crown cancellations constrain that search, while one- and two-pairing constructions have separate kernel obstructions. The [full two-form pencil argument](../msg/uniform-twoform-pencil-obstruction.md) and its [independent review](../msg/uniform-twoform-pencil-review.md) prove $h_C^{q+1}\ge2^q$ for their entire mixed-power family, including degenerate pencils. Those are allowed endpoint classes in a restricted family, not a generic RC counterexample. The polynomial's uniform nonvanishing remains open.

## 21. An exact chain presentation of the first-row obstruction

Fix $r=3q+1$, $d\ge1$, $n=qd+2q+1$, and split the matching labels into $R\sqcup T$ with $|R|=r$. The exact functor

\[
Q_r(H)=H^{\mathfrak S_R}\Big/\sum_{t\in T}H^{\mathfrak S_{R\cup\{t\}}}
\]

retains precisely the irreducible constituents with first row $r$, replacing each by its tail representation. Applied to matching chains, it gives explicit orbit tuples and trace relations for the remaining obstruction in result 15. Straightening gives spanning tuples with total special-label counts $0,q,2q,3q$ in four consecutive chain degrees. This is a presentation of the physical residue chain, with the desired homology in its second term from the bottom.

The [complete source](../msg/row-boundary-progress.md), SHA-256 `a658a4199bbfe39cc0c6dcb3b6b3ddaf376f8e73cd36bd1c4f606b72cfec4f65`, and both supporting reports passed [fresh whole-source review](../msg/row-boundary-review.md). The construction has an actual differential graded module structure and bounded chain generators. An explicit excess-one comparison has nonzero bounded-width homology in every coefficient degree, so the bound on chain generators does not imply the needed homology vanishing.

The adapted pure-block filling descends as a normalized matching coboundary. Its anticommutator is a positively weighted Laplacian whose kernel is exactly the unresolved homology; its invertibility is not proved. No coefficient-degree vanishing beyond $d\le q+2$, and no new RC case, follows from this presentation.

## 22. Simultaneous exterior realization of the formal profile

For every odd $q\ge3$ and even $N\ge q$, the formal RC profile is realized by an ordinary exterior monomial ideal $L$ with $L^2=0$ and its actual annihilator quotient $\operatorname{Ann}(L)/L$. This quotient has the prescribed dimensions, the actual exterior-module action, and the perfect pairing induced by top wedge. On the same exterior vector space there is a degree-$q$ square-zero linear map with image $L$, kernel $\operatorname{Ann}(L)$, and the adjoint sign of principal multiplication.

The [complete realization](../msg/square-zero-lex-hilbert-realization.md), SHA-256 `34692107694b1ca1c9adad9adbbc25cfa6d2be869b81273f055b809181bb1ce7`, passed [fresh full review](../msg/square-zero-lex-hilbert-realization-review.md). Its [quotient prerequisite](../msg/quantum-exterior-hilbert-realization.md) and [separate review](../msg/quantum-exterior-hilbert-realization-review.md) transfer the Hilbert function of a quantum principal right ideal to an ordinary monomial ideal. Lexification and complementary rank symmetry then give square-zero multiplication and the annihilator quotient.

For $N\ge q+3$, this monomial ideal has one degree-$q$ generator and exactly $q$ additional degree-$(q+1)$ generators. It is nonprincipal. The constructed differential therefore cannot anticommute with every linear wedge operator, an identity that would force multiplication by its value on $1$. The theorem establishes compatibility of the formal profile with all the stated structures, while leaving ordinary principality unresolved. It proves no RC case and does not rule out restrictions specific to principal ideals.

## 23. The exact surplus of the Jacobian socle

For a nonzero odd form $C$, write $I=\operatorname{Ann}(C)$, $J=(\iota_fC:f\in V^*)$, $H=I/(C)$, and $Q=0:_{E/(C)}J$. Contraction makes $JH=0$, so $H\subseteq Q$. Frobenius duality gives a perfect pairing

\[
(Q/H)^p\ \times\ ((C)/(JI))^{N-p}\longrightarrow\mathbb C.
\]

Consequently $Q=H$ holds exactly when $C$ has a linear factor. If it has no linear factor, then $\dim(Q/H)^{N-q}=1$. Such forms constitute a nonempty full coefficient open for $N\ge2q$. At $N>3q$, this surplus lies strictly outside the GCW window, so central support of the whole Jacobian socle is false generically and cannot replace the desired statement about $H$.

The [complete algebraic report](../msg/bgg-global-structure.md), SHA-256 `82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021`, passed [independent full review of its direct claims](../msg/bgg-global-structure-review.md). It also gives a generic cubic example where a second derivative acts nontrivially on cohomology. Neither observation refutes RC. Generic lower-degree vanishing of $Q$ remains a sufficient but unproved stronger target.

The [restart derivation](../msg/jacobian-lower-restart.md), [disjoint-volume calculation](../msg/jacobian-disjoint-volume-and-bootstrap.md), and [ordinary-socle distinction](../msg/jacobian-ordinary-socle-note.md) passed a [complete independent root review](../msg/jacobian-restart-root-review.md), binding their full source hashes. With $D(I)=I+(\iota_fa:a\in I)$, the exact identities are $JI=CD(I)$ and $((Q/H)^p)^*\simeq(E/D(I))^{N-p-q}$. For a sum of $r\ge2$ disjoint $q$-volumes and $s$ spectators,

\[
\operatorname{Hilb}(E/D(I),t)
=(1+t)^s\sum_{j=0}^{r-2}\binom rj
\left(\sum_{a=1}^{q-2}\binom qa t^a\right)^j.
\]

Its surplus starts in degree $2r+q-4$, while $H$ and $Q$ start in degree $r$. A constant-rank quotient argument therefore proves generic $Q_C^p=0$ for $p<\lfloor N/q\rfloor$. This slope does not reach the moving lower edge and adds no RC range. The ordinary module $\operatorname{Soc}(E/J)$ is a different object: an explicit cubic on eight variables gives generic Hilbert series $1+8t+20t^2$ for $E/J$, hence twenty ordinary socle classes in degree two, below $5/2$; the actual lower-$Q$ target nevertheless holds there.

Finally, two disjoint $q$-volumes on $N=2q$ variables have $D(I)=E_{>0}$ and all preceding maps exact before degree two, yet $h_C^2=q^2$. For every odd $q\ge5$ this is below the window. Thus positive-degree contraction generation plus preceding maximal ranks does not force the next exactness. The example refutes that proposed pointwise bootstrap, not generic RC; a further genuinely generic input is still required.

## 24. A rational strong nonic seed

On $V=\operatorname{Sym}^{20}\mathbb Q^2$, let $g(v_i,v_j)=\delta_{i+j,20}(-1)^i/\binom{20}{i}$ and $\Omega_a(u,v)=g(au,v)$ for the standard $\mathfrak{sl}_2$ generators. Write $\Pi_0$ for the exact invariant projection on weight-zero covariant four-forms and set

\[
\Theta=\Omega_h^2+4\Omega_e\Omega_f+
\Pi_0(\epsilon_0\epsilon_1\epsilon_{19}\epsilon_{20}),
\qquad F=\Theta^3.
\]

The pairing $B_F(x,y)=F(x\wedge y)$ on $\Lambda^6V$ is nondegenerate. Volume duality therefore gives an actual rational nonic form $C$ with $C:\Lambda^6V\to\Lambda^{15}V$ invertible. Its cohomology is supported in $[7,14]$, and this strongness holds on a nonempty open of the full nonic coefficient space.

The [complete rational proof](../msg/casimir-strong-nonic-seed.md), SHA-256 `9b409e559dbc8570267934c74a8bf89217c0797d25cf09e47d381b94ef0be2ba`, passed [fresh full review and independent replay](../msg/nonic-casimir-review.md). The invariant projection is proved in characteristic zero. Every constituent of $\Lambda^6\operatorname{Sym}^{20}$ has even highest weight, so any radical must meet weight zero. The $1636$-dimensional restricted matrix has determinant $6611$ modulo the prime $65521$, which has no denominator poles. This proves nondegeneracy of the full $54264$-dimensional pairing.

The independent verifier reconstructs the rational four-form and its invariance, uses a different exterior-cube algorithm and independent modular elimination, and checks all $132939$ nonzero upper-triangle entries against literal nonic multiplication. It repeats no earlier accepted certificate. Only the corrected form is the witness; the uncorrected Casimir cube's exploratory defect is not a premise. This is a new strong seed inside the existing RC range, not a new concentration dimension or a uniform invariant-power theorem.

## 25. Uniform limits of seed families

Let $\dim V=2m+1$, $p=2k\le m+1$, and $F=P(\omega_0,\omega_1)\in\Lambda^{2p}V^*$, where $P$ is any homogeneous polynomial of degree $p$ in two actual two-forms. Its middle pairing satisfies

\[
\operatorname{corank}B_F\ge\binom mk\binom m{k-1}.
\]

The [complete proof](../msg/uniform-seed-progress.md) passed [independent mathematical review](../msg/uniform-seed-binary-review.md). The polynomial radical of a generic skew pencil spans a common isotropic $(m+1)$-space. Its exterior filtration gives the bound by a telescoping binomial identity, and closedness of matrix rank extends it to every pencil and polynomial. A separate argument proves corank at least $\binom{N-s}{p-s}$ for a sum of at most $s\le p$ pure powers of two-forms. Neither family can supply the required strong seed.

Symmetry also imposes restrictions beyond a particular formula. On $V=\operatorname{Sym}^{14}\mathbb C^2$, every invariant septic annihilates the same invariant cubic, giving at least fifteen degree-four kernel vectors. The [scope lemma](../msg/septic-sl2-invariant-obstruction.md), SHA-256 `95269a81b849e119e15a675d144faa99e5a72dbb2edc1c85c016347ccad0b6a3`, passed [independent review](../msg/septic-sl2-invariant-review.md), including separate integer weight counts. This excludes every invariant covariant eight-form in that representation. The cubic obstruction is absent in the representation used by result 24. These are exact restrictions on specified families; they neither refute generic RC nor exclude unrestricted strong seeds.

The uncorrected Casimir four-form has a separately derived [exact spectrum](../msg/casimir-spectrum-obstruction.md), SHA-256 `f9f33938bd9f4785e4ce23763993188cc86eaeb6ceaf10c47b0cbb2f2e1f920d`, accepted by [fresh full review](../msg/casimir-spectrum-review.md). Its degree-two middle pairing fails at the Pell dimensions $N=169,5741,195025,\ldots$; at $N=169$ the kernel has dimension $239$. The same calculation proves that its $k$th exterior power is nonzero exactly when $N\ge4k+3$, and determines its highest-spin eigenvalue. Nonzero powers and one nonzero channel do not imply a nondegenerate full pairing. These exact failures explain why the corrected seed does not justify uniform success of the uncorrected family.

## 26. An exact model for one commuting even operator

Let $(M,d)$ be a finite graded complex with differential of positive odd degree $q$, and let $t$ be a commuting operator of positive even degree $2e$. For actual auxiliary forms $\eta_k\in\Lambda^{q-2ek}X$ of positive degree, the cohomology of the total differential $d+\Gamma_M\sum_k t^k\mu_{\eta_k}$ is isomorphic, in physical degree and as a $\mathbb C[t]$-module, to

\[
H\!\left(H(M,d)\otimes\Lambda X,
\Gamma_H\sum_k t^k\mu_{\eta_k}\right).
\]

The [complete foundation](../msg/nonic-seed-bridge.md), SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`, passed [fresh whole-source review](../msg/nonic-seed-bridge-review.md). Each homogeneous cohomology string $\mathbb C[t]/(t^r)x$ has an explicit two-generator free resolution with $dv=t^ru$. Cycle representatives give a quasi-isomorphism to the original complex. A finite filtration by auxiliary degree preserves the comparison after coupling. This proves the exact model without assuming that a chosen contraction commutes with $t$ or discarding unknown mixed terms. It applies to one even operator and all its powers; the proof does not extend to several independent operators.

Result 24 completes the nonic strong alphabet $9,13,17,21,25$. The accepted depth theorem now gives a nonempty full strong open at dimension 25 with one rank-24 quadratic $L$ satisfying

\[
L^3:H_D^9\hookrightarrow H_D^{15},\qquad
L^2:H_D^{10}\hookrightarrow H_D^{14},\qquad
L:H_D^{11}\hookrightarrow H_D^{13}.
\]

The complete premise assembly is included in the reviewed foundation. Its graded strings have centers 12 or 13 and lengths at most four. The exact model also proves a sharp method limitation: for every strong $D$ on 25 variables, every $L$, and every seven-variable auxiliary tuple, the actual family $D+L^4\tau_1+L^3\Psi_3+L^2\rho_5+L\sigma_7$ has $h^{11}=h^{21}\ge1{,}529{,}361$. In particular the linear auxiliary term does not repair GCW32 in this family. This is a restricted-family obstruction, not a generic counterexample.

## 27. Nonic concentration at dimension thirty-three

Choose the strong depth-three pair $(D,L)$ from result 26 and an eight-dimensional auxiliary space $X$. There exist actual forms $\Psi\in\Lambda^3X$, $\rho\in\Lambda^5X$, and $\sigma\in\Lambda^7X$ such that

\[
F=D+L^3\Psi+L^2\rho+L\sigma
\qquad\text{has}\qquad
\operatorname{supp}H_F\subseteq[12,21].
\]

This proves GCW and fixed RC at $(q,N)=(9,33)$ on a nonempty open of the full coefficient space. The [complete analytic proof](../msg/nonic-eight-auxiliary-extension.md), SHA-256 `ec334ea3983aeac3fa33988aa77ce0b96ff2a422a3b4c5f521a4cdb9c696a8fa`, passed [fresh review of the whole proof and foundation](../msg/nonic-eight-auxiliary-extension-review.md). No new numerical rank certificate is needed.

The exact model reduces every required lower degree to eight graded string types. A strong cubic on seven variables plus a spectator makes $\Psi:\Lambda^2X\to\Lambda^5X$ injective. Choose $\rho$ outside its image with $\rho:X\to\Lambda^6X$ injective, and choose $\sigma\ne0$. All these actual coefficient conditions are simultaneously attainable. The only mixed low-degree map has first component $(\alpha,c)\mapsto\Psi\alpha+c\rho$, which is injective. This removes cohomology through degree eleven, and exterior duality removes degrees from twenty-two onward.

The result adds an isolated dimension; it proves neither 32 nor 34. A spectator only preserves the fixed lower-degree vanishing. For the depth-three old pair, a construction using only positive powers of $L$ leaves at least $781{,}380$ degree-twelve classes for any larger auxiliary space. A pure auxiliary nine-form acts on these singleton strings and is outside that obstruction, so it remains available for further extension.

## 28. Exact support reduction and an even-dimension obstruction

For a strong depth-three nonic pair $(D,L)$ on dimension 25, let $X$ have dimension $s$ and allow every term in the common-quadratic family

\[
F=D+L^4\tau_1+L^3\Psi_3+L^2\rho_5+L\sigma_7+\eta_9.
\]

On a symplectic six-space $(W,\omega)$ define the smaller actual form $C'=\omega^3\Psi_3+\omega^2\rho_5+\omega\sigma_7+\eta_9$. Then

\[
\operatorname{supp}H_F=(9+\operatorname{supp}H_{C'})\cup(10+\operatorname{supp}H_{C'}).
\]

The [complete reduction](../msg/nonic-quadratic-model-reduction.md), SHA-256 `62ae9ee8012487bccd129b5189dafe72d1db393ebcf39c3eb2160d785dfc6b07`, passed [fresh whole-source review](../msg/nonic-quadratic-model-reduction-review.md). Every old string type and every corresponding symplectic primitive type has positive multiplicity. Replacing these multiplicities preserves support and the actual common coefficients. Ambient GCW is therefore equivalent to ordinary GCW for this smaller form when $s$ is even, and to its strong interior support when $s$ is odd. This is an equivalence within the stated coefficient family.

For $s=9$, independent odd alternating blocks on length-four and length-two strings imply

\[
h_F^{12}=h_F^{22}\ge2{,}874{,}609.
\]

The good old pairs form a nonempty full open, and this cohomology lower bound is a closed determinantal condition. It therefore holds for every old $D,L$ and every auxiliary tuple in the displayed dimension-34 family, including its pure auxiliary nine-form and linear term. This excludes that family as a GCW34 witness, without implying a generic counterexample. It adds no concentration dimension.

## 29. A cubic factor with an invertible product map

For every even $N\ge12$ there exist actual forms $\Psi\in\Lambda^3X$ and $\sigma\in\Lambda^{N-7}X$, with $\dim X=N$, such that

\[
\Psi\sigma=\omega^{N/2-2},\qquad
(\Psi\sigma):\Lambda^2X\xrightarrow{\sim}\Lambda^{N-2}X
\]

for a nondegenerate symplectic bivector $\omega$. The corresponding actual pair determinant is a nonzero polynomial. In source degree one, the analogous statement holds for every even $N\ge8$, with $\sigma$ of degree $N-5$ and product $\omega^{N/2-1}$.

The [complete proof](../msg/cubic-septic-product-fourteen.md), SHA-256 `4c8cab61306e605496fedc2f7bb66f544a803036b9ddb39c5bc77531919d2119`, passed [fresh full review](../msg/cubic-septic-product-fourteen-review.md). Explicit concise primitive cubics give a rational local section of nondegenerate annihilating two-forms over a full cubic open. Its intersection with the accepted cubic concentration open makes the symplectic power an actual boundary. Lefschetz then supplies the product isomorphism. At $N=14$ this gives the cubic-septic product needed below. An odd cubic factor precludes injection in source degree at least three, so that extension is not claimed.

## 30. Nonic concentration in three further odd dimensions

The strong depth-three pair of result 26 admits actual auxiliary coefficients for

\[
F=D+\tau_9+L\sigma_7+L^2\rho_5+L^3\Psi_3
\]

with the following support bounds. Each complete proof has a separate fresh whole-source review.

| Auxiliary dimension | Total dimension | Cohomology support | Proof and review |
| --- | --- | --- | --- |
| 10 | 35 | $[13,22]$ | [Proof](../msg/nonic-auxiliary-ten.md); [review](../msg/nonic-auxiliary-ten-review.md) |
| 12 | 37 | $[14,23]$ | [Proof](../msg/nonic-auxiliary-twelve.md); [review](../msg/nonic-auxiliary-twelve-review.md) |
| 14 | 39 | $[15,24]$ | [Proof](../msg/nonic-auxiliary-fourteen.md); [review](../msg/nonic-auxiliary-fourteen-review.md) |

The bound proof hashes are respectively `85d59d30ed8c861dc109d84ccc421e4f2fa4d1c94bfbb34195b4c9c420133fd9`, `01a60cfe5c254e27b66028edb3a353e825dbd5db00573ae7ca91dba05bb0a6ef`, and `c9d5e87d1d17d791f63a976f98045163b917abe4f4da2b1d27ce65d3d4d48c09`.

The exact model reduces the required vanishings to one maximal map for each string length. Each injectivity condition has an analytic witness; their nonempty opens intersect in the same full auxiliary coefficient space. Cubic boundary exactness and an invertible cubic-septic product control the longest strings. The fourteen-variable case uses result 29. Right-wedging propagates maximal-offset injectivity to every smaller required offset, and actual exterior duality gives the upper vanishing. No numerical rank certificate is needed; the optional ten-variable computation is supporting evidence only.

These actual witnesses prove GCW and fixed RC on nonempty full coefficient opens at $(9,35),(9,37),(9,39)$. They do not prove the intervening even dimensions or strongness of these odd-dimensional outputs.

## 31. A uniform eight-variable extension and new septic cases

Let $q=2h+3\ge7$, and let $D$ be strong on dimension $2m+q-2$, with support $[m,m+q-2]$. Suppose the same quadratic $L$ gives injections

\[
L^h:H_D^m\hookrightarrow H_D^{m+2h},\quad
L^{h-1}:H_D^{m+1}\hookrightarrow H_D^{m+2h-1},\quad
L^{h-2}:H_D^{m+2}\hookrightarrow H_D^{m+2h-2}.
\]

Then actual auxiliary forms on an eight-space give

\[
F=D+L^h\Psi_3+L^{h-1}\rho_5+L^{h-2}\sigma_7,
\qquad \operatorname{supp}H_F\subseteq[m+3,m+q+3].
\]

This is GCW on dimension $2m+q+6$. An arbitrary $L^{h+1}\tau_1$ is harmless. The quintic truncation requires only bottom $L$-injectivity and omits $\sigma$; the cubic truncation is the tensor sum $D+\Psi$.

The [complete uniform theorem and application](../msg/odd-q-eight-auxiliary-extension.md), SHA-256 `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4`, passed [fresh whole-source review](../msg/odd-q-eight-auxiliary-extension-review.md). Its five possible low string types are controlled by one actual tuple with $\Psi:\Lambda^2X\to\Lambda^5X$ injective, $\rho\notin\Psi\Lambda^2X$, $\rho:X\to\Lambda^6X$ injective, and $\sigma\ne0$. The exact model includes the pure auxiliary term when $h=2$.

For septics, the independently strong dimension-23 open from result 10 intersects the inherited depth-two open from the accepted dimension-19 seed. Thus one actual pair has $L^2:H_D^9\hookrightarrow H_D^{13}$ and $L:H_D^{10}\hookrightarrow H_D^{12}$. The accepted six-variable theorem and the new eight-variable theorem give respectively support $[11,18]$ at dimension 29 and $[12,19]$ at dimension 31. Both prove new full-space generic GCW and RC. Dimensions 28 and 30 remain unresolved.

## 32. Septic concentration in three further odd dimensions

For a strong depth-two septic pair $(D,L)$ on dimension 23, there exist actual auxiliary tuples for $F=D+\sigma_7+L\rho_5+L^2\Psi_3$ giving

| Auxiliary dimension | Total dimension | Cohomology support |
| --- | --- | --- |
| 10 | 33 | $[13,20]$ |
| 12 | 35 | $[14,21]$ |
| 14 | 37 | $[15,22]$ |

The [complete proof](../msg/septic-larger-auxiliary-extension.md), SHA-256 `fa8207fb2507bb7454248130e443086ab2e60c1e2750bf3e26e60eddfdb51f1b`, passed [fresh whole-source review](../msg/septic-larger-auxiliary-extension-review.md). It checks every maximal map of the three possible string lengths and all lower offsets. The longest-string witnesses work with the nonic nine-form coefficient set to zero. The shorter strings have separate witnesses, including the simultaneous five-form conditions obtained from the symplectic map $\omega^2:\Lambda^5X\to\Lambda^9X$.

Finite intersection of the three injectivity opens gives one actual tuple at each dimension. The exact model, absence of incoming maps in the relevant model degrees, and exterior duality give the displayed windows. These prove full-space generic GCW and fixed RC at $(7,33),(7,35),(7,37)$ without new numerical rank computations. The odd outputs are not asserted strong, and the intervening even dimensions remain open.

## 33. A uniform symplectic model and parity obstruction

Let $q=2h+3$, and suppose $D$ is strong on dimension $2m+q-2$ with full depth $h$ for one quadratic $L$. Every paired string type with starts $m+j,m+j+1$ and length $h+1-j$, $0\le j\le h$, has strictly positive multiplicity. For arbitrary permitted auxiliary coefficients on an $s$-space, put

\[
F=D+\sum_{k=0}^{h+1}L^k\eta_{q-2k},\qquad
C'=\sum_{k=0}^{h}\omega^k\eta_{q-2k},
\]

where $\omega$ is symplectic on a separate $(q-3)$-space. Then

\[
\operatorname{supp}H_F=(m+\operatorname{supp}H_{C'})\cup(m+1+\operatorname{supp}H_{C'}).
\]

The [complete uniform theorem](../msg/odd-q-quadratic-model-reduction.md), SHA-256 `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef`, passed [fresh whole-source review](../msg/odd-q-quadratic-model-reduction-review.md). Alternating residue indices and an explicit positive Pascal recurrence prove that no paired type is missing. The exact one-operator theorem then permits their multiplicities to be replaced by the positive primitive multiplicities of the smaller symplectic exterior algebra.

Ambient GCW is equivalent to ordinary GCW for $C'$ when $s$ is even, and to its strong interior support when $s$ is odd. The first two odd auxiliary counts, one and three, admit witnesses; five auxiliaries always fail within this complete family. More generally, an explicit finite parity criterion on the truncated polynomial/exterior string algebra gives quantitative off-window cohomology bounds for $s=2r+1$, $r\le q$. These bounds extend to every old $D,L$ by determinantal closure whenever a strong full-depth pair exists. In the nonic dimension-36 family they give $h^{13}=h^{23}\ge781{,}380$, even with a pure auxiliary nine-form. These are family obstructions; existence of all required strong seeds or all smaller witnesses remains unproved.

A [complete higher-order specialization](../msg/odd-auxiliary-order-obstruction.md), SHA-256 `a1f34fa4d47e474ce2eb871023f2fa55283a074670cfc0102bd6bde84bd518da`, passed [fresh whole-source review](../msg/odd-auxiliary-order-obstruction-review.md). For every odd $q\ge9$, each of $s=11,13,15$ has a forced odd-dimensional alternating primitive block, even with every higher auxiliary coefficient and the linear term present. Newly appearing vector components obstruct lifting the successful septic witnesses. A hypothetical strong full-depth nonic seed on nineteen variables with thirteen auxiliaries would have $h^{11}=h^{21}\ge25{,}992$ on dimension 32; an even total critical matrix size hides the odd 299-dimensional primitive block. The same bounds extend to all old coefficients in the family when the good old-pair locus is nonempty. No unrestricted ambient obstruction follows.

## 34. An exact two-operator model with its secondary class

Let $(M,d)$ be finite and physically graded, with $d$ of positive odd degree $q$, and let $t,u$ be commuting degree-two operators commuting with $d$. Write $H=H(M,d)$ and $T,U$ for their induced actions. Choose cycle representatives $i$ and homotopies $dA=ti-iT$, $dB=ui-iU$. The class of

\[
\kappa=[tB-uA+AU-BT]
\]

in the quotient of $\operatorname{Hom}^{4-q}(H,H)$ by $[T,b]-[U,a]$, with $a,b$ of degree $2-q$, is intrinsic. It vanishes exactly when $M$ is quasi-isomorphic to its cohomology through module maps preserving both operators and the physical degree.

The [complete theorem](../msg/two-operator-model-progress.md), SHA-256 `6f0b45c937f5792eb91ee9f09476db438c5f2cfbf61396b7f13dd31490498d4e`, and its [exterior counterexample](../msg/two-operator-cubic-counterexample.md) passed [fresh review of both whole sources](../msg/two-operator-model-review.md). Four free copies of $H$ over $\mathbb C[t,u]$, with the usual Koszul maps and one correction $-\kappa$ from the second relation level to the first generator level, give an explicit exact model. Tensoring this model with any positively filtered polynomial auxiliary coupling preserves its quasi-isomorphism to the actual complex. The theorem retains the extra class when it is nonzero; it does not assume primary formality.

For the pair of powers $t^a,u^b$, the compatible secondary coefficient is

\[
\kappa_{a,b}=\sum_{i=0}^{a-1}\sum_{j=0}^{b-1}
T^{a-1-i}U^{b-1-j}\kappa T^iU^j.
\]

The order matters. Actual exterior multiplication can have a nonzero class: $D=abc$, $L=ab$, $K=ac$ act trivially on old cohomology, but $D+xL+yK$ has Hilbert polynomial $t+9t^2+9t^3+t^4$, compared with $3t+9t^2+9t^3+3t^4$ for the primary model. A volume-form construction gives intrinsic rank-two nonformality for every odd $q\ge3$.

High powers of two actual quadratics permit secondary actions in the degrees relevant to the nonic dimension-32 and septic dimension-28 gaps. No useful nonzero component, sufficient rank, or actual simultaneous choice for either application has yet been established. This theorem changes no accepted RC range.

## 35. Nonic concentration at dimension forty-one

On a sixteen-dimensional auxiliary space, there are actual coefficients such that the strong depth-three nonic pair of result 26 extends to

\[
F=D+\tau_9+L\sigma_7+L^2\rho_5+L^3\Psi_3,
\qquad \operatorname{supp}H_F\subseteq[16,25].
\]

This proves full-space generic GCW and fixed RC at $(9,41)$. The [complete assembly](../msg/nonic-auxiliary-sixteen-progress.md), SHA-256 `eb84d30838df1223a8ec1e510d28169315fc2e2f6fc697309c3f49a7ef5cd12e`, passed [fresh whole-source review](../msg/nonic-auxiliary-sixteen-review.md).

The new finite premise is an actual cubic-septic product whose alternating pairing on $\Lambda^3\mathbb C^{16}$ has rank $558$ out of $560$. A cubic radical vector forces corank at least two, so this rank is exact and maximal. The [integer construction](../msg/cubic-septic-product-sixteen.md), SHA-256 `78779b9a61d4c732d5f9814d0af4f81ab53c552328a6fd7a59412a167bc6bb53`, passed [independent reconstruction and whole proof review](../msg/cubic-septic-product-sixteen-review.md). The verifier formed every actual product coefficient without reading or running the generator, then obtained Pfaffian $58540$ and determinant $52258$ modulo $65521$ for the specified principal $558$-minor.

That corank-two condition implies injection of the product on quadratic inputs. The actual nine-form coefficient removes both the remaining longest-string kernel direction and its new scalar input. A separate quintic-nine-form product gives the length-three injection; the other two lengths use analytic exterior injections. Their four opens intersect in one actual tuple, and the exact model and duality give the stated window. No full auxiliary or physical nonic matrix was constructed. This adds only dimension 41; dimension 40 and strongness of the output are not proved.

## 36. Septic concentration at dimension thirty-nine

The strong depth-two septic pair on dimension 23 admits actual coefficients on a sixteen-space for which

\[
F=D+\sigma_7+L\rho_5+L^2\Psi_3,
\qquad \operatorname{supp}H_F\subseteq[16,23].
\]

The [complete assembly](../msg/septic-sixteen-auxiliary-extension.md), SHA-256 `ca1bbe51ca81d774ea70cb90ef31e9e3e02f7be71071c1fc3938ae079018946d`, passed [fresh whole-source review](../msg/septic-sixteen-auxiliary-extension-review.md), proving full-space generic GCW and fixed RC at $(7,39)$.

The product from result 35 and cubic exactness leave exactly one kernel direction when the quintic coefficient is zero. An actual quintic removes it: the accepted strong septic theorem on fifteen variables supplies generic good line quotients, and principal-image reconstruction proves that the residual six-form has a quintic product outside the old image. This is a nonzero action from the kernel to the cokernel, so a first-order maximal minor is nonzero. The length-two map has a separate witness using the accepted strong fifteen-variable seed and its quadratic depth. The three injectivity opens then intersect.

The same already reviewed product certificate is reused without replay. All new repairs and the physical assembly are analytic. This result adds only dimension 39; the first septic gap remains 28, and strongness of the output is not claimed.

## 37. An exact derivative family and its full-frame obstruction

For an odd $q$-form $D$ and auxiliary generators $x_i$, put $A=\sum_i x_i\iota_i$, where the contractions kill the auxiliary space. The actual form $F=(1+A)D$ has the exact coordinate normal form

\[
e^{-A}F=D+\sum_{r=2}^{\min(k,q)}(-1)^{r-1}(r-1)
\sum_{i_1<\cdots<i_r}x_{i_1}\cdots x_{i_r}\iota_{i_r}\cdots\iota_{i_1}D.
\]

The [complete corrected source](../msg/derivative-auxiliary-family.md), SHA-256 `7e5e6e82b0c7fbd4cbd6b4302ed19d26a8fdb8ecb1d47f57b6d4f0e13ac193ce`, passed [fresh whole-source review](../msg/derivative-auxiliary-family-review.md). It retains the higher transfer correction beginning in auxiliary degree four; the displayed coefficients are correlated derivatives of one form.

For a complete contraction frame on an old $n$-space, Euler's identity absorbs the old form into the auxiliary terms. Every purely old $(n-q+2)$-form then gives a nonboundary class, proving $h_F^{n-q+2}\ge\binom n{q-2}$. This is outside the GCW window on $2n$ variables for every odd $q\ge5$. For the strong partial frames proposed at $(q,N)=(9,32)$ and $(7,28)$, the specified complete absorption is impossible: it would force a lower-degree annihilator of the old strong form. Neither partial family has a proved sufficient rank or a proved off-window obstruction.

The same source extends result 34 to commuting operators of any positive even degrees $d_1,d_2$, with secondary degree $d_1+d_2-q$. For two first derivatives this is degree $q-2$, recovering the archived double-contraction action. No new concentration dimension or generic counterexample follows.

## 38. Nonic concentration at dimension forty-three

There are actual auxiliary coefficients on an eighteen-space for which the strong depth-three nonic pair on dimension 25 extends to

\[
F=D+\tau_9+L\sigma_7+L^2\rho_5+L^3\Psi_3,
\qquad \operatorname{supp}H_F\subseteq[17,26].
\]

The [complete assembly](../msg/nonic-auxiliary-eighteen-progress.md), SHA-256 `16792d6644cf48667887849ee57f9dc68ee4d04ca39659a40df6a1af1a996598`, passed [fresh whole-source review](../msg/nonic-auxiliary-eighteen-review.md). It proves full-space generic GCW and fixed RC at $(9,43)$.

The [new actual cubic-septic product](../msg/cubic-septic-product-eighteen.md), SHA-256 `767760e88a0684fbe704f2f253df7eae798d23e2dc71a7b70f750ee02cd88785`, has rank $3042$ on the $3060$-dimensional quartic space, with kernel exactly $\Psi X$. Its [independent reconstruction and whole proof review](../msg/cubic-septic-product-eighteen-review.md) reproduce the incoming 18-minor $270$ and complementary principal 3042-minor $13064$ modulo $65521$, and verify the entire incoming-kernel identity over the integers. The generator was unread until that reconstruction succeeded.

The quartic kernel determines the cubic product kernel. A projective incidence bound then supplies one nine-form removing every residual linear direction simultaneously; a second open condition removes the remaining scalar direction. The shorter strings have separate analytic witnesses. Their four nonempty opens intersect in the full actual tuple space, and the exact model and duality give the stated support. Only the new small product minor was replayed. Neither dimension 42 nor strongness of the odd output follows.

## 39. Exact block closure and bounded lower-degree construction

Under the strong full-depth premise of result 33, put $q=2h+3$, $e=\lceil s/2\rceil-h-1$, and $R_r=\mathbb C[t]/(t^r)$ with $|t|=2$. Ambient GCW is equivalent to

\[
H^a\left(R_r\otimes\Lambda X,\sum_{j<r}t^j\eta_{q-2j}\right)=0
\quad(a<e+r-1,\ 1\le r\le h+1).
\]

The [complete closure source](../msg/one-quadratic-block-closure.md), SHA-256 `94dd658abacb344757b5e60fed7117e0562cfb506b1c6fb3f8220c94c38c54ec`, passed [fresh whole-source review](../msg/one-quadratic-block-closure-review.md). Each condition is open in the same actual coefficient space, so separately proved witnesses may be combined. Incoming boundaries remain part of the condition. A strong seed with a bottom $(q-3)$-form injection closes the first two blocks; a bounded symplectic construction gives another such witness. A common auxiliary line cannot repeat that repair for longer blocks, and a direct common odd factor of degree $q-2$ obstructs GCW once the total dimension reaches $3q-3$.

For even $s=2k$, set $v=q-2r+2$ and $a=k-h+r-3$. The [bounded construction](../msg/bounded-primitive-block-injection.md), final SHA-256 `34a1901f58435e17dec06c052c5ab2f9ac1d789686c83ae33232bf1c68831226`, proves injection through degree $a$ for the actual differential $C_v(\lambda+t)^{r-1}$ when $0\le a<v$ and $k\le v+2$. The latter restriction is unnecessary when $a\le1$ or $r=1$; negative $a$ imposes no condition. Nonzero leading minors of a binomial Hankel matrix justify the elimination, using only scalar inverses and actual symplectic products. The [complete corrected review](../msg/bounded-primitive-block-injection-review.md) also accepts the [single-cubic companion](../msg/eight-auxiliary-single-cubic-corollary.md): one fixed cubic on eight variables gives $F=D+(L+\lambda)^h\Psi$ for every odd order, with support $[m+3,m+q+3]$.

These prove uniform bounded constructions and precise limits, with strong-seed existence still assumed. For $q\ge5$ the longest common-factor block has a nonboundary cubic and fails beyond eight auxiliaries; the length-one case is explicitly excepted because its coefficient is a boundary. No new concentration range or unrestricted closure theorem follows from this result.

## 40. A strong septic seed and concentration at dimension forty-one

There is an explicit integer septic on seventeen variables with strong support $[6,11]$. The [complete seed source](../msg/septic-strong17-torus.md), SHA-256 `05555622cbe3fb1a327da2eedf630874b1cc26ce070d99581be91e6d23ae9d52`, passed [independent reconstruction and complete proof review](../msg/septic-strong17-review.md). Its 734 shared torus-weight-zero coefficients make the full degree-five alternating pairing nondegenerate. Every one of its 31 opposite-weight blocks was independently reconstructed and checked modulo $65521$; the largest has size 252, with determinant 6285. No dense 6188-dimensional matrix was needed, and no special-linear invariance is assumed.

The same review accepts the [complete depth and length-two consequence](../msg/septic-eighteen-two-string-progress.md), SHA-256 `16e86581f8f51be95c21f9a2b62b414ba88b1c5c2ec486435c4d947e211b7c86`. Inheritance from the accepted strong fifteen-variable pair has cutoff $1+2\cdot2\le6$, giving full depth two for a suitable strong seventeen-variable form. With one spectator, an actual quintic then makes $(\alpha,\beta)\mapsto(\sigma\alpha,\rho\alpha+\sigma\beta)$ injective on $\Lambda^6X\oplus\Lambda^4X$, for $\dim X=18$.

This discharges the remaining length-two premise of the [complete dimension-41 criterion](../msg/septic-eighteen-auxiliary-criterion.md), SHA-256 `a524099ccca39b6655d0287886514fbb237ee1d4993785cbda48adfb787bcad6`, with its [whole-source review](../msg/septic-eighteen-auxiliary-criterion-review.md). The product premise is already result 38. The [source-bound completion](../msg/septic41-completion-addendum.md) verifies that both conditions are now established, proving full-space generic GCW and fixed RC at $(7,41)$ with support $[17,24]$.

At the longest string's top offset, the outgoing kernel is exactly the incoming scalar line. A boundary-shadow lemma supplies every lower injection; the proof retains that line as a boundary rather than claiming an impossible outgoing injection. The strong seed is new information within the existing low-dimensional range; dimension 41 is the new RC case. No even-dimensional extension follows from this result alone.

## 41. Septic concentration at dimensions twenty-eight, thirty, and thirty-four

One actual cubic-quintic-septic tuple on eleven auxiliary variables extends every strong depth-two septic pair on $2m+5$ variables to

\[
F=D+\sigma_7+L\rho_5+L^2\Psi_3,
\qquad \operatorname{supp}H_F\subseteq[m+5,m+11].
\]

The [complete source](../msg/septic-eleven-auxiliary-extension.md), SHA-256 `d4849dec68eb0da259cf75e15890049b0af096d255dd03af46feb2ef4f9658ab`, passed [independent reconstruction and whole-source review](../msg/septic-eleven-auxiliary-extension-review.md). Its 957 shared actual coefficients give invertible top-degree pairings for all three primitive lengths: dimensions 55, 176, and 386, with determinants 51876, 46127, and 62038 modulo 65521. The reviewer reconstructed every one of the 182,997 entries before reading the generator and independently obtained Pfaffian 20936 for the alternating middle block.

All required offsets are below seven, so these are injections with no incoming boundary. Right-wedging propagates them to the lower degrees. The exact one-operator model and exterior duality prove the displayed support on $2m+16$ variables. The accepted full-depth pairs on dimensions 17, 19, and 23 therefore prove full-space generic GCW and fixed RC at dimensions 28, 30, and 34, with respective supports $[11,17]$, $[12,18]$, and $[14,20]$.

This closes the former first septic gap at dimension 28. It does not assert strongness or inherited quadratic depth of the even-dimensional outputs, and supplies no unrestricted iteration.

## 42. Fixed auxiliary tuples at every higher odd order

Let $q=2h+3$ and let $(D,L)$ be an actual strong full-depth pair on $2m+q-2$ variables. For $s=2k=10$, there is one fixed tuple of actual auxiliary forms $A_3,A_5,A_7,A_9$ that works for every odd $q\ge3$. For each $s=12,14,16,18$, one fixed tuple $A_3,A_5,\ldots,A_{s-1}$ works for every odd $q\ge7$. In each case,

\[
F=D+\sum_{j=0}^{\min(h,k-2)}L^{h-j}A_{2j+3},
\qquad\operatorname{supp}H_F\subseteq[m+k-1,m+q+k-1].
\]

Each tuple depends only on its auxiliary dimension, independently of the old pair and interaction order. The [complete ten-variable source](../msg/odd-q-ten-auxiliary-extension.md), SHA-256 `e6026bb1743e04633386b20d73f388057c33e3002614bdce55bfda016f21b1cc`, passed [fresh whole-source review](../msg/odd-q-ten-auxiliary-extension-review.md). An explicit cubic-quintic product is invertible on linear inputs, supplying the new analytic ingredient; its proof includes the cubic boundary case.

The [complete twelve-, fourteen-, and sixteen-variable source](../msg/odd-q-larger-auxiliary-extension.md), SHA-256 `0a8e625aaaed60cabcbbfc5c5cbd38985ddf11a762820674af4afe476dd35673`, passed [fresh whole-source review](../msg/odd-q-larger-auxiliary-extension-review.md). Accepted nonic auxiliary maps lift exactly when their tested sources already contain every permitted power of the quadratic variable. The bounded primitive construction covers the remaining lengths, and the separately accepted septic maps handle order seven. All newly appearing scalar inputs are retained.

The [complete eighteen-variable source](../msg/odd-q-eighteen-auxiliary-extension.md), SHA-256 `e929d20d876289e83fa4640d2621cad2b082b1e3b173aa65057944a0cc1d0566`, passed a separate [fresh whole-source review](../msg/odd-q-eighteen-auxiliary-extension-review.md). Its new degree-eleven length-four block has exactly one scalar kernel at a quintic-nine-form baseline. An actual eleven-form outside the old image gives a nonzero first-order maximal minor and removes it. The septic endpoint retains its incoming scalar boundary and uses the accepted lower-shadow lemma; it does not require outgoing injection in relative degree seven.

For each auxiliary dimension, finitely many nonempty coefficient opens suffice: beyond the last tested order, multiplication by a power of the quadratic variable gives an exact inclusion of targets with the same sources. This proves the simultaneous choice without an infinite intersection. The result uses the accepted finite certificates as premises without replay and introduces no new rank computation. It proves conditional generic GCW and fixed RC wherever the old pair exists; it does not supply missing strong seeds, preserve strongness of the output, or establish an iteration.

## 43. Septic concentration at dimensions thirty-two and thirty-eight

One actual cubic-quintic-septic tuple on fifteen auxiliary variables extends every strong depth-two septic pair on $2m+5$ variables to

\[
F=D+\sigma_7+L\rho_5+L^2\Psi_3,
\qquad\operatorname{supp}H_F\subseteq[m+7,m+13].
\]

The [complete source](../msg/septic-thirteen-fifteen-auxiliary-extension.md), SHA-256 `5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358`, passed [independent reconstruction and whole-source review](../msg/septic-fifteen-auxiliary-review.md). The reviewer reconstructed all 455 shared actual coefficients and every one of the 1,005,680 entries across all 77 opposite-weight blocks before reading the author generator. All independently calculated determinants are nonzero modulo 65521. The largest block has size 303; no dense pairing of dimension 6475 was required.

The three complete source spaces have dimensions 1365, 3458, and 6475. Their maximal relative degrees are four, five, and six, below seven, so there is no incoming model boundary. Lower propagation, the exact one-operator model, and exterior duality establish the displayed integer support on $2m+20$ variables. Applying the accepted old pairs on dimensions 17, 19, and 23 proves full-space generic GCW and fixed RC at dimensions 32, 34, and 38, with supports $[13,19]$, $[14,20]$, and $[16,22]$ respectively. Dimension 34 overlaps result 41.

The same source preserves the sole thirteen-variable trial, whose length-three weight-zero determinant vanished modulo 65521 while its other 55 blocks passed. That observation supplies no concentration claim at dimension 36 and was not replayed in this successful-certificate review. The accepted fifteen-variable theorem does not depend on it. No output-depth or unrestricted iteration theorem is asserted.

## 44. Hamiltonian clustering does not control its lowest eigenvalue

For an actual odd form $C$, put $Q=C\wedge-$ and $H=QQ^\dagger+Q^\dagger Q$. Its degree-$p$ kernel is the actual cohomology, including the incoming quotient. With independent circular complex Gaussian coefficients of variance $v$, its exact mean is

\[
\mathbb EH_p=\mu_p I,
\qquad\mu_p=v\left[\binom pq+\binom{N-p}q\right].
\]

For fixed odd $q\ge3$ and $p/N\to\alpha\in(0,1)$, the normalized mean-square spectral deviation is $O_q(N^{-1})$, but

\[
\Pr\!\left(\frac{\|H_p-\mu_pI\|}{\mu_p}\ge\frac{c_q(\alpha)}4\right)\longrightarrow1,
\qquad
c_q(\alpha)=\frac{2^{1-q}\min(\alpha,1-\alpha)^q}{\alpha^q+(1-\alpha)^q}>0.
\]

The [complete Hamiltonian source](../msg/hamiltonian-gap-route.md), SHA-256 `849bd7834fed5a5dc1e9ec5a401cf560689ee0504674e36ba6c3afe05dd2d112`, and its [moment dependency](../msg/hamiltonian-moment-contributor.md) passed [fresh whole-source review](../msg/hamiltonian-gap-route-review.md). A harmonic state of an independent coefficient core has an energy deficit of order $N^q$ under the remaining actual coefficients. Its conditional variance gives failure probability $O(N^{-1})$. The exact sample trace is $\mu_p\|C\|^2/(v\binom Nq)$; centering at that trace or fixing the coefficient norm preserves the obstruction.

The same reviewed source proves that no nonzero odd form with $N>q$ has a Hamiltonian scalar in every charge sector. The actual normal-ordered top Gram coefficient would have to be scalar, but its rank is at most $N<\binom N{q-1}$. A separate dense-sign construction supplies a rigorous quantitative low-filling gap while preserving the shared coefficients, although its guaranteed range is weaker than the elementary disjoint-volume range.

These statements exclude vanishing relative error around a scalar mean as a proof method. They do not show zero-energy states outside the window, exclude a suitable constant relative lower gap, or change the accepted RC range. Divided finite formulas are restricted to positive mean.

## 45. A second-order repair proves septic concentration at dimension thirty-six

The thirteen-variable torus defect in result 43 can be repaired by changing only two cubic coefficients. For the same retained integer triple, set

\[
\Psi(\varepsilon)=\Psi_0+\varepsilon(e_0e_1e_2+e_{10}e_{11}e_{12}),
\qquad \sigma=\sigma_0,\quad\rho=\rho_0.
\]

For all but finitely many rational $\varepsilon$, the three complete auxiliary maps are invertible. The [complete positive proof](../msg/septic-thirteen-schur-repair.md), SHA-256 `c2f8d7c57d4f41ff178c4b51d1e68d9f5faf9206b41bb58345729d382dd80e84`, passed [independent arithmetic reconstruction and whole-source review](../msg/septic-thirteen-schur-repair-review.md).

The prior [exact diagnostic and torus review](../msg/septic-thirteen-torus-obstruction-review.md) establishes rank ninety and nullity two in the 92-dimensional zero block. Its fixed monomial kernel also proves that first-order restriction to the full two-dimensional radical vanishes. The new review independently reconstructs the previously unreviewed 55 nonzero blocks and all 65,072 entries, establishing that this is the entire radical. It imports the accepted zero-block rank without replay.

The two new cubic monomials have weights $-15$ and $15$. Their second-order kernel pairing uses only the already present $8\times8$ opposite-weight block. Independent exact rational solves give a nonzero alternating $2\times2$ Schur form. Thus the full length-three determinant has a nonzero coefficient of $\varepsilon^4$. The shorter maps are unchanged because the cubic term is truncated there. No full perturbed matrix or numerical parameter choice is needed.

The same actual pencil therefore extends every strong depth-two septic pair on $2m+5$ variables to support $[m+6,m+12]$ on $2m+18$ variables. The accepted dimension-23 pair gives full-space generic GCW and fixed RC at $(7,36)$, with support $[15,21]$. The old dimension-17 and dimension-19 pairs also give dimensions 30 and 32, overlapping earlier results. The original torus obstruction remains valid; the repaired pencil leaves that coefficient family.

## 46. Exact auxiliary induction and the obstruction to recycling a strong seed

No complete one-quadratic extension of a strong full-depth odd-order seed by a positive even number of auxiliary variables is strong. This includes every pure auxiliary and linear auxiliary coefficient. The [complete obstruction](../msg/one-quadratic-even-auxiliary-strong-obstruction.md), SHA-256 `3a0cb356d19a808c7af0ed4b273177f3c4e0cbfdfbc21b650007e2d0b347df2e`, passed [fresh whole-source review of the four-source induction package](../msg/even-auxiliary-induction-review.md).

Indeed, result 33 makes the physical support the union of two consecutive shifts of a smaller support. With $s=2k\ge2$, strongness would force the smaller cohomology into $[k,k+q-3]$, only $q-2$ degrees. Its even ambient dimension is $q-3+2k\ge q-1$, where a positive binomial recurrence proves that all $q$ residue indices are nonzero. Every actual smaller form must therefore have cohomology in all $q$ residues, a contradiction. Closedness extends this failure to every old $D,L$ in the same polynomial family whenever a strong full-depth old pair exists. Ordinary GCW is not excluded.

A direct induction in auxiliary dimension has a different exact condition. The [complete weighted two-variable criterion](../msg/two-variable-auxiliary-induction-criterion.md), SHA-256 `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb`, also passed that review. Suppose $U=H(R_r\otimes\Lambda X,\delta)$ is supported in $[\ell,\ell+q-1]$. For actual coefficients of degrees $q-1,q-1,q-2$, set $\delta'=\delta+xB+yC+xyE$. If $(i,\pi,H)$ is a graded contraction of the old complex, the new support is contained in $[\ell+1,\ell+q]$ exactly when the bottom map

\[
u\longmapsto\bigl(\pi Biu,\ \pi Ciu,\ \pi(E+BHC-CHB)iu\bigr)
\]

is injective. This retains the actual secondary action and every incoming boundary. It generalizes the archived two-spectator criterion to all weighted primitive blocks. Separate actual witnesses for each length can be combined by intersecting nonempty opens in the common coefficient space; their existence is not proved.

The reviewed [weighted residue-index analysis](../msg/even-auxiliary-residue-index.md) shows that ordinary block concentration is compatible with every index, abstract square-zero rank budget, and Frobenius parity restriction for every even auxiliary size. Additional centered quadratic-power isomorphisms face genuine parity obstructions, including an infinite class at each fixed odd order. They cannot hold simultaneously in all blocks for any even size from four through eighteen at odd $q\ge7$. The [complete inheritance analysis](../msg/two-variable-quadratic-depth-obstruction.md) separately shows that the natural highest-power cone creates nonzero classes killed by the proposed enlarged quadratic; an explicit cubic example excludes every correction with the same old restriction.

The unrestricted mixed bottom-action condition remains open. These results rule out strong-seed recycling and the specified quadratic-depth strategy, while preserving a precise possible auxiliary induction. They change no accepted concentration range.

## 47. Quintic dimension thirty-eight reduces to a new strong seed

Among the six accepted strong full-depth quintic seed dimensions $5,9,13,15,17,21$, five odd-auxiliary splits at physical dimension 38 fail throughout the complete one-quadratic family. The [complete classification](../msg/quintic38-odd-auxiliary-parity.md), SHA-256 `34c40e71c9aec0a9fc2dd8f79fc01c179eeca1405c67fa17def27291b556a11b`, passed [fresh whole-source review](../msg/quintic38-odd-auxiliary-parity-review.md).

For old dimension $n=2m+3$ and auxiliary dimension $s=2d+3=38-n$, every necessary old string occurs with positive multiplicity. The exact model shows that GCW is equivalent to strongness of the actual auxiliary quintic $\rho$ and an isomorphism $\Psi:H_\rho^d\to H_\rho^{d+3}$ for the same actual cubic $\Psi$. Four splits have an odd-dimensional alternating critical quotient after dividing out the incoming image. The old15/aux23 split instead fails its required singleton strongness, again by odd alternating quotient parity. Only old13/aux25 survives these necessary tests. Its cubic pairing would act on the actual $2{,}250{,}000$-dimensional bottom cohomology; parity permits but does not prove its nonsingularity.

A weaker new premise suffices after exchanging the blocks: existence of any strong quintic on 25 variables. Four-spectator inheritance from the accepted strong21 pair supplies a nonempty full-space open with the required bottom quadratic injection, and this open intersects the assumed strong25 open. The separately accepted thirteen-variable strong quintic and cubic-isomorphism pair then give

\[
F=D_{25}+E_{13}+L_{25}P_{13},
\qquad\operatorname{supp}H_F\subseteq[17,21].
\]

Thus strong25 alone implies generic GCW and fixed RC at $(5,38)$. No cubic isomorphism on the new strong25 cohomology is required in this role-exchanged construction. Result 57 now supplies that premise and accepts the dimension-38 consequence. The classification itself does not obstruct unrestricted quintics.

## 48. A common degree-ten seed criterion

The three strong-seed targets at $(q,N)=(5,25),(7,27),(9,29)$ have an exact common incoming-aware Schur formulation. Write $q=2a+1$, $\dim W=2a+20$, let $L$ be symplectic on $W$, and set $C=zL^a+P$. With $T=(L^a:\Lambda^{10}W\to\Lambda^{10+2a}W)^{-1}$,

\[
S_P(v,w)=\int_W T(Pv)L^aT(Pw),\qquad
J_P=L^a\Lambda^{9-2a}W+P\Lambda^{8-2a}W,
\]

\[
H_C^{10}\cong\operatorname{rad}\overline S_P,
\qquad\overline S_P\text{ on }\Lambda^9W/J_P
=H_P^9\bigl(\Lambda W/(L^a)\bigr).
\]

The [complete transgression source](../msg/common-degree-ten-transgression.md), SHA-256 `bbd5aa88f39964491e5db901fa65fa935082513358cefe0cccb9e85b739e310d`, passed [fresh whole-source review](../msg/common-degree-ten-transgression-review.md). The same actual $P$ occurs twice in the quadratic pairing; the entire incoming image is retained. The primitive source orders are $9,7$ for quintics, additionally $5$ for septics, and additionally $3$ for nonics. The exact shear $P\mapsto P+L^a\ell$ changes neither the operator nor its boundary subspace. No rank-preserving comparison between the three different ambient spaces is proved.

If the highest primitive component of $P$ vanishes, an odd common factor gives actual degree-ten cohomology of dimension at least $117415$, $23409$, and $1511$, respectively, after subtracting every incoming boundary. A special symplectic-horizontal four-form-power family has the stronger bounds $117415$, $343179$, and $657771$. These are failures of stated strong-seed families at an allowed GCW endpoint, not generic RC counterexamples.

The [complete seed bridge](../msg/common-degree-ten-seed-bridge.md), SHA-256 `1d9a9843a5e2a7f7c9bfd4c2a339ff0e0bc62e1824c45c612de3f6133315fb00`, passed its own [fresh whole-source review](../msg/common-degree-ten-seed-bridge-review.md). At all three rows, accepted full-space GCW supplies every other lower vanishing. Hence any actual witness with $H_C^{10}=0$ would give strong support $[11,q+9]$ by full-space openness and duality. The already accepted lower seeds then supply the same-quadratic depth by four-spectator inheritance, giving the conditional consequences:

| Strong seed | Inherited depth | Consequence |
| --- | ---: | --- |
| Quintic25 | 1 | GCW/RC38, support $[17,21]$ |
| Septic27 | 2 | GCW/RC40, support $[17,23]$ |
| Nonic29 | 3 | GCW/RC32, support $[12,20]$ |

The relevant full critical quotient dimensions are $3215631$, $8433360$, and $20029981$, with generic incoming ranks $53129$, $2925$, and $29$. These are distinct from the smaller Schur quotients above. The bridge also proves that every septic $\tau+xyB$ with old dimension 25 has $h^{10}\ge2$: its two singleton auxiliary summands retain the unavoidable odd alternating degree-nine cohomology of $\tau$. A successful cross-order construction must therefore include a degree-one auxiliary term in that split. This package alone supplies no endpoint-exact witness. Result 57 subsequently supplies the quintic witness in a different invariant family and proves its downstream consequence; the septic and nonic endpoints remain unproved.

## 49. Two exact routes to the missing strong quintic seed

Starting from the accepted strong21 pair, form $F=D+x_1x_2x_3L$ on 24 variables. For a further extension $C=F+wA$, with every term of the quartic $A$ containing at least one $x_i$, strong25 is equivalent to nonsingularity of one actual symmetric pairing of size $621875$ on

\[
R\oplus(H_D^9\otimes\langle x_1,x_2,x_3\rangle),
\qquad R=\ker(L:H_D^{10}\to H_D^{12}),\quad\dim R=106250.
\]

The [complete extension source](../msg/strong-quintic25-progress.md), SHA-256 `9bfc2ba4f68d1dd78e7dd606ba1aa64f44957502baf3b23ae09d3c4bb3c094da`, and both companions passed [fresh whole-package review](../msg/strong-quintic25-review.md). Three actual cubics supply its lower diagonal block, three actual quadratics its cross block, and one actual vector its $R$ block. Positive auxiliary degree kills every transferred correction, making this an exact criterion on cohomology, with incoming boundaries retained.

The [four-quadratic companion](../msg/strong-quintic25-four-quadratic-reduction.md), SHA-256 `8f8c2efd5936544c14350a640284fd9284335060e60d472439712ade41ed0456`, proves that zero quadratic cross blocks always fail. For a nonzero vector $v$, the quotient quintic $B=D\bmod v$ has $\dim H_B^9=124375$. Four actual quotient quadratics must jointly inject that odd-dimensional space. When the first quadratic $\ell$ is symplectic, its kernel is exactly the radical of an alternating form on

\[
\Lambda^6(V/\mathbb Cv)\big/\bigl(B\Lambda^1+\ell\Lambda^4\bigr),
\qquad\dim=33895.
\]

An unproved corank bound of at most 41 would let three further quadratics remove that common kernel on the accepted generic strong21 open. Even then the remaining full symmetric pairing would need a nonsingularity proof.

The separate [spin-two repair](../msg/strong-quintic25-spin-two-repair.md), SHA-256 `5ba7a8f55e8e572aaf2d64f1363b0dcf9465ea973461f2f9fa785606203cad36`, gives an explicit physical coefficient direction. On $V_6\oplus4V_1$, every invariant quintic has a protected spin-25 module of dimension 51 in actual $H^{10}$. A rational Casimir projection of the five zero-weight vectors produces a spin-two quintic whose restriction to that module is a nonzero multiple of $3J_z^2-650$, hence nonsingular. If an invariant baseline has exactly that defect and every lower vanishing, the perturbation is strong for generic parameter. A fixed quotient-sized minor has nonzero leading term of order 51, while the incoming image is allowed to move.

Neither a nonsingular instance of the first pairing nor the required invariant baseline is supplied. These reviewed reductions remain unresolved within their stated families. Result 57 proves strong25 using a different invariant family's degree-ten witness and full-space openness, and realizes the downstream consequence of result 47.

## 50. The relative Hamiltonian edge vanishes at an outside charge

For every fixed odd $q\ge3$ and $N\ge2q+1$, there is a deterministic charge $p_N$ with $2p_N-N<-q$ such that the actual Gaussian Hamiltonian satisfies

\[
\mathbb E\frac{\lambda_{\min}(H_{N,p_N})}{\mu_{N,p_N}}
\le\frac{2q(q+1)}{N+q+1},
\]

\[
\Pr\!\left(\frac{\lambda_{\min}(H_{N,p_N})}{\mu_{N,p_N}}\ge\varepsilon\right)
\le\min\left\{1,\exp\!\left(1-\frac{\varepsilon(N+q+1)}{4q(q+1)}\right)\right\}.
\]

Here $\mu_{N,p}=v[\binom pq+\binom{N-p}q]$ for independent circular complex Gaussian coefficients of variance $v>0$. The [complete edge source](../msg/hamiltonian-edge-gap-route.md), SHA-256 `601f7184e4d12625f393aee0dc77254f13e76ab886a32d84c9576d1db5109206`, passed [fresh whole-source review](../msg/hamiltonian-edge-gap-route-review.md).

Take a core of dimension $M=N-q-1$, let $p_N$ be its least generic cohomology degree, and choose a measurable harmonic unit vector with every spectator empty. Nonzero residue indices ensure some core cohomology, and duality gives $p_N\le M/2$. The core Hamiltonian kills the trial state; only coefficients meeting the spectators contribute. Their exact conditional mean is $v[\binom{N-p_N}q-\binom{M-p_N}q]$. Its positive Gaussian coefficient Gram matrix gives the displayed exponential bound, and an $O_{q,a}(\log N/N)$ relative upper edge with probability at least $1-N^{-a}$. No concentration hypothesis locates or supplies this deterministic outside sequence.

Under the separate hypothesis of generic GCW in core dimension $2p$, every prescribed $p\ge q$ with $N-2p>q$ also satisfies

\[
\mathbb E\frac{\lambda_{\min}(H_{N,p})}{\mu_{N,p}}
\le d_{N,p}:=
\frac{\binom{N-p}q-\binom pq}{\binom{N-p}q+\binom pq},
\qquad
\Pr\!\left(\frac{\lambda_{\min}}{\mu}\ge\varepsilon\right)
\le\min\{1,e^{1-\varepsilon/(2d_{N,p})}\}.
\]

Padding a core harmonic state by occupied spectators retains the actual shared coefficients: incoming and outgoing active spectator-support groups are disjoint. For $p=N/2-d$ with fixed $d>q/2$, the expectation bound is $2qd/N+O_{q,d}(N^{-2})$. At fixed bulk filling below one half it instead approaches a positive function.

Thus a positive constant relative lower gap simultaneously over the entire outside region has Gaussian probability tending to zero. This strengthens result 44 to the bottom eigenvalue itself. It does not exclude a positive absolute eigenvalue, a smaller degree-dependent relative gap, or exceptional deterministic coefficients. It proves neither cohomology nonvanishing outside the window nor a new RC case.

## 51. Family separation and exact mixed incidence for auxiliary induction

For the actual weighted block $A=\mathbb C[t]/(t^r)\otimes\Lambda X_s$, $q=2h+3$, $1\le r\le h+1$, suppose its cohomology is contained in $[\ell,\ell+q-1]$, with $s=2k$ and $\ell=k-h+r-2$. If

\[
s\ge2(h+r-1),
\]

the common kernel of all vector actions is confined to the top two degrees. The cohomology is therefore generated as a $\Lambda X$-module in the bottom two degrees, and

\[
\bigcap_{E\in\Lambda^{q-2}X}
\ker(E:H^\ell\to H^{\ell+q-2})=0.
\]

The [complete weighted-socle proof](../msg/two-variable-weighted-socle.md), SHA-256 `02c31612ae1332bfa9d5b1f8d47eeb8e1fd27bf956eb6992575e5fbb687302de`, passed [fresh whole-source review](../msg/two-variable-weighted-socle-review.md). An exact polynomial change of variables identifies the universal vector perturbation with a Koszul complex. Its transferred differential has only linear and quadratic terms in the allowed band. This retains incoming cohomology and requires no contraction over the truncated polynomial ring. The threshold is sufficient for every required length when $s\ge4h$; at $r=1$ it is $s\ge2h$.

Family separation does not supply a single injective coefficient. The [complete common-kernel analysis](../msg/two-variable-common-kernel-progress.md), SHA-256 `a7a94314d08960a19d7ab8ea8302f8718f2b565167f6180614658251209ac345`, passed its own [fresh whole-source review](../msg/two-variable-common-kernel-review.md). It gives exact literal cycle-product formulas for the common kernels and the evaluation ranks. It also proves that every cubic odd-action-only step fails at $s\equiv2\pmod4$, $s\ge6$, for every good old tuple. Vector injection would force a hyperplane restriction with an impossible odd-dimensional alternating critical quotient, including its incoming image.

At $s=6$, every longest weighted block $q=2r+1$ has the same obstruction for coefficients with an exterior linear factor. Nevertheless, for every $r\ge2$ an explicit mixed coefficient

\[
\delta=t^{r-1}(a_1a_2a_3+b_1b_2b_3),\qquad
E=t^{r-2}a_2a_3b_2+t^{r-1}(a_1+b_1)
\]

injects the old bottom into its actual target quotient, retaining the target's incoming line. It advances that individual block to eight auxiliaries; its shorter truncations are not asserted to be good.

The [complete mixed-incidence source](../msg/two-variable-mixed-incidence.md), SHA-256 `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780`, also passed [fresh whole-source review](../msg/two-variable-mixed-incidence-review.md). For a fixed bottom class $a$, let $\rho$ and $\epsilon$ be the ranks of its actual even- and odd-coefficient evaluation maps. Inside the two primary coefficient kernels, let $\eta$ be the codimension where the intrinsic alternating secondary action is solvable by an odd coefficient. Then the exact bad-triple fiber codimension is

\[
2\rho+\epsilon+\eta.
\]

Thus a sufficient condition is that each joint projective class stratum have dimension strictly below this number. A corresponding varying-base criterion and an actual-cohomology tangent-product bound are proved. These retain the constrained secondary operation rather than treating it as an independent map. The required general stratum inequalities remain unproved, so this package supplies neither unrestricted induction nor a new RC dimension.

Three complete positive companions now pass separate fresh whole-source reviews. The [longest-block even port](../msg/longest-weighted-block-even-port.md), SHA-256 `799e83a17957c7a987b42bb86a85dc0ae2a3c3ef7818fd46a1d65d28f0d856fd`, has a [complete review](../msg/longest-weighted-block-even-port-review.md). On the six-variable block above, put $Q=\sum_i a_i b_i$. For every $r\ge2$, the actual even coefficient $(t+Q)^r$ gives an endpoint isomorphism on $U^2=(A\wedge B)\oplus\mathbb Ct$. Its ten-dimensional pairing has invertible nine-dimensional cross block and Schur scalar $r(r-1)(r+1)/2$. A one-primary cone and a free spectator advance this individual block to eight variables. Its new bottom dimension is 35 (27 in the separately treated cubic case), so every subsequent single even primary pairing is alternating and singular. The shorter truncations of this tuple fail; this explicit mechanism does not extend the already accepted all-order eight-auxiliary range.

The [quintic secondary example](../msg/two-variable-secondary-positive-stratum.md), SHA-256 `c77f35ec5a0aed8ed61269da2471a60ab9cd16277a410cce6ebde2c783878c6d`, passes [complete review](../msg/two-variable-secondary-positive-stratum-review.md). For $r=2$, $s=6$, and $a=[t]$, its actual ranks and codimension are $(u,\rho,\epsilon,\eta,\dim\mathcal C_a)=(10,9,19,4,0)$. The secondary remains nonzero after quotienting by every odd action and incoming boundary. The solvable pair locus is exactly two dependent-pair conditions in three dimensions. Here the primary and odd ranks already exceed the pointwise threshold; the example establishes positive secondary codimension but does not need it for that threshold.

The [G2 secondary example](../msg/two-variable-g2-secondary-bound.md), SHA-256 `3311869a6474463e1f3e91ef2984576009f9848d0b5e543b8dfac34beb605663`, passes its [complete review](../msg/two-variable-g2-secondary-bound-review.md). The accepted seven-variable G2 cubic with one free spectator has $u=27$, $\rho=7$, $\epsilon=8$, and $\mathcal C_a=0$ on a dense bottom-class open. A specified Fano-graded class has seven actual two-dimensional determinant channels whose secondary values span five dimensions after all odd actions. Their fibers give $\eta\ge5$; projective semicontinuity extends that bound to a nonempty class open. Thus $2\rho+\epsilon+\eta\ge27$ closes the earlier dense-stratum deficit. Complementary class strata are not settled. A spectator odd coefficient already gives an extension for this base, so this new secondary bound adds no concentration dimension or uniform induction.

The [parameter-dimension obstruction](../msg/two-variable-incidence-dimension-obstruction.md), SHA-256 `5403817a3088f47fa58e5adb58718961500573bb349092dc370e2522824687e4`, now passes [fresh whole-source review](../msg/two-variable-incidence-dimension-obstruction-review.md). The original sufficient inequality cannot hold uniformly without first removing irrelevant coefficient loci or accounting for projection fibers. The bad coefficient fiber contains zero, so $2\rho+\epsilon+\eta\le2\dim P+\dim Q$; dependent primary pairs sharpen this bound. On the dense maximal-evaluation-rank class open, $\mathcal C_a=0$. Every good ordinary cubic block at $s=12$ has $u=243$, while $2\dim P+\dim Q=144$. Thus both the original fixed-base and varying-base dense-stratum tests fail there, irrespective of the actual secondary tensor.

This failure coexists with a successful actual extension: the accepted strong-eleven cubic $D$ with a free spectator $z$ has the required old support, and $D+xyz$ gives the next support $[6,8]$. On the coefficient line $(B,C,E)=(0,0,\lambda z)$, all bad incidence lies over $\lambda=0$ with a 242-dimensional projective fiber. Restricting primary pairs to be independent modulo their global action kernel also removes classes whose primary-kernel quotient has dimension below two. These observations justify refined projection or coefficient-open methods, without proving a general replacement. Only the actual derivative subspace is established as a secondary gauge; primary triviality alone does not justify quotienting the secondary by the full global primary kernel.

## 52. Actual invariant products in the quintic25 family

Let $V=\operatorname{Sym}^{24}\mathbb C^2$ and $A_p=(\Lambda^pV)^{SL_2}$. The actual exterior product maps

\[
A_5\otimes A_4\longrightarrow\Lambda^9V,
\qquad\Lambda^2A_5\longrightarrow\Lambda^{10}V
\]

are injective, with ranks 20 and 10. Here $\dim A_4=4$ and $\dim A_5=5$. The [complete physical-product source](../msg/strong-quintic25-sl2-product.md), SHA-256 `53f9337062aa88274441779908a21c59f734fd26733c463a1ab8ea118abd3fcf`, passed [independent reconstruction and whole-source review](../msg/strong-quintic25-sl2-product-review.md).

Before reading the author generator or output, the reviewer independently reconstructed both source raising charts, all 8418 normalized invariant coefficients, and all 1,613,360 entries of the two physical product maps. The source pivot determinants are 40633 and 39434 modulo 65521. They define actual rational kernel charts over $\mathbb Z_{(65521)}$. The product minors have nonzero determinants 33099 and 6387 in the same field, proving the characteristic-zero injections. Every coefficient, entry, selected row, and determinant agrees between the implementations.

Consequently every nonzero invariant quintic $C\in A_5$ has no invariant quartic annihilator, and its invariant quintic annihilator is exactly $\mathbb CC$. The latter is the actual incoming degree-five boundary line, so

\[
(H_C^4)^{SL_2}=(H_C^5)^{SL_2}=0
\qquad(C\ne0).
\]

The target degree ten in this computation belongs to the differential from degree five; it does not certify the critical outgoing degree-ten map. This product calculation alone does not settle nontrivial irreducible cohomology, full lower exactness, or strong25. Results 53 and 57 subsequently supply full degree-five and degree-ten exactness, and result 57 obtains generic strong25 by full-space openness. The character-count source and preparation note remain; the generated count JSON was removed after recording archival scalar metadata. Both authorized product calculations ran successfully; the review discloses an unused failure branch that would have stopped earlier than the frozen plan, without changing or rerunning the executed evidence.

## 53. Full degree-five exactness for one invariant quintic

For the normalized rational invariant basis of result 52, fix $C=C_0+C_1+C_2+C_3+C_4$ on $V=\operatorname{Sym}^{24}\mathbb Q^2$. Then

\[
\operatorname{rank}(C\wedge-:\Lambda^5V\to\Lambda^{10}V)=53129,
\qquad\operatorname{Ann}^5(C)=\mathbb QC,
\qquad H_C^p=0\quad(0\le p\le5).
\]

The [complete fixed-coefficient source](../msg/strong-quintic25-sl2-degree-five.md), SHA-256 `499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522`, passed [independent reconstruction and whole-source review](../msg/strong-quintic25-sl2-degree-five-review.md). The final review supersedes the source's pre-review status wording. One fixed prime, 65521, and one coefficient tuple were used. All 49 nonsinglet highest-weight source charts and their full-column physical minors pass; the singlet rank four follows from the accepted stored product witness. Their weighted rank sum is 53129, exactly one below $\binom{25}{5}$.

The reviewer froze a separate implementation before receiving the author's selected physical rows. It independently reconstructed all 993492 new chart entries, all 57679 retained physical square-minor entries, and the fixed coefficient. Every entry and determinant agrees. Rational source charts have unit pivot determinants in $\mathbb Z_{(65521)}$, so the physical minors prove characteristic-zero ranks. The proof uses semisimplicity only in characteristic zero. The review reconstructs every retained proof minor, without replaying the author's discarded full images or the old product computation.

Oddness supplies the kernel line $\mathbb QC$, which is exactly the actual incoming image. A nonzero four-form has at least 21 independent vector products, so it cannot annihilate $C$ when the degree-five annihilator is one-dimensional. Wedge extension gives all lower injections. The certificate therefore establishes full cohomology vanishing through degree five, beyond the earlier singlet result.

It supplies the actual degree-ten incoming rank 53129. This package alone supplies no degree-six-through-ten rank or new RC dimension. Result 57 subsequently proves the outgoing rank target 3215631 for this same coefficient and obtains an existential strong25 seed; the fixed coefficient's degree-six-through-nine vanishing remains unproved.

## 54. Restriction and repair of the mixed bottom kernel

Let $A=\mathbf k[t]/(t^r)\otimes\Lambda X$, $\dim X=s$, and let $D\in A^q$ have odd degree $q\ge3$. If $H_D^{<\ell}=0$, then for every $k$-plane $L\subset X$ and $j\le\ell+q-3$, wedge multiplication gives

\[
\det L\otimes H_{D\bmod L}^{j-k}
\cong\bigcap_{v\in L}\ker(v:H_D^j\to H_D^{j+1}),
\qquad H_{D\bmod L}^{<\ell-k}=0.
\]

The wedge inclusion in the next degree is also injective. The [complete restriction and repair source](../msg/multi-vector-restriction-and-cubic-twelve-repair.md), SHA-256 `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214`, passed [fresh whole-source review](../msg/two-variable-kernel-fiber-and-restriction-review.md). The review binds the corrected field scope: the restriction theorem holds over every characteristic-zero field; geometric incidence is stated over an algebraically closed field, and the cubic application over $\mathbb C$. The iterated cone retains both incoming sources and its next-degree injection, so no extra restriction on $k$ is needed.

Consequently every nonzero class in that degree range has vector-annihilator dimension at most $j$. For a bottom class, the full actual odd-coefficient evaluation satisfies

\[
\epsilon(a)=\operatorname{rank}(A^{q-2}\to H_D^{\ell+q-2},\ E\mapsto Ea)
\ge\max\{0,s-\ell-q+3\}.
\]

Choose $q-3$ successive vectors with nonzero product and apply the vector bound to the resulting class. This uses pure exterior coefficients and does not assume injectivity of $t$. If two fixed actual primaries have common bottom kernel $K$ with

\[
\dim K\le s-\ell-q+3>0,
\]

a nonempty open of odd coefficients makes $E+\kappa$ injective on $K$, for the actual fixed secondary map $\kappa$. Each projective class gives an empty affine coefficient fiber or one of codimension at least the displayed bound. This provides a sufficient repair criterion after fixing the primary pair.

At the good cubic twelve-variable block, the bound is seven. A strong cubic on eleven variables plus a spectator admits primaries $zv,zw$ whose common kernel is the degree-three cohomology on a nine-variable quotient. The published generic cubic-nine value is three, including subtraction of its incoming line. Full-space open intersection therefore gives a nonempty open of old tuples and primary pairs with common kernel at most three, and the repair criterion applies. A third independent vector $u$ can instead give an explicit repair: the common kernel becomes degree-two cohomology on an eight-variable quotient, which vanishes on an accepted open; the two secondary products vanish literally by $z^2=0$. The resulting support $[6,8]$ in fourteen variables was already accepted.

The separate [primary-open source](../msg/two-variable-primary-open-incidence.md), SHA-256 `cfb3932349eaabe2e8bab549ccf2970bbd00f0fe48d5ead10095c0b02ae2df63`, passed its own [whole review](../msg/two-variable-primary-open-incidence-review.md). Restricting the primaries to be independent modulo their global action kernel removes every class whose corresponding kernel quotient has dimension below two. On the strong-eleven spectator, generic class evaluation is injective, and this restriction reduces the remaining class-locus bound from 242 to 89. Only the derivative subspace is established as a secondary gauge; the entire global primary kernel is not silently removed from that operation.

Finally, the [componentwise fiber correction](../msg/two-variable-kernel-fiber-correction.md), SHA-256 `a191a8144643894ed14ab5849348e2248b19dd203a2b2e5df2b57c0fa945d6db`, passed the same complete joint review as the restriction theorem. A bad-image component with generic kernel dimension $h$ has a unique dominating incidence component, whose dimension is larger by $h-1$. This correction is valid after choosing a class stratum dense in that full component, not separately on arbitrary class strata. Actual cubic examples have generic bad-component kernel dimension one, so no blanket large-kernel premise follows from module cyclicity.

These results replace the impossible unpruned universal test of result 51 with precise restricted and small-primary-kernel criteria. Uniform existence of the required primary pairs remains unproved. No new concentration dimension or generic counterexample follows from this batch.

## 55. Removal of low residual-degree class strata

In the weighted lower-gap setting of result 54, let $L=\operatorname{Ann}_X(a)$ for a nonzero bottom class, put $k=\dim L$, and set $m=\ell-k$. Exact restriction writes $a=\operatorname{vol}(L)b$, where the reduced class has zero vector annihilator. Its complete actual odd-action rank is the rank of $A_L^{q-2}b$ in quotient cohomology, including the incoming target image.

The complete [low odd-rank source](../msg/low-odd-rank-handoff.md), SHA-256 `ed4dc426e5ea6f6b6116f21b59ac791d2d7dfce96fbe25882cda596da4e0ca32`, passes [fresh whole-source review](../msg/low-odd-rank-handoff-review.md), supplemented by the [joint review](../msg/mixed-stratum-whole-review.md). This supersedes its historical unreviewed status. Class-incidence dimensions are projective throughout.

For $m=0$, the reduced scalar forces $D_L=0$. With $d=s-\ell$, put

\[
e(d)=\sum_{j<r}\binom d{q-2-2j},\qquad
f(d)=\sum_{j<r}\binom d{q-2j}.
\]

The odd evaluation rank is exactly $e(d)$, and the moving-old projective class incidence has dimension $\dim A^q+\ell d-f(d)$. Hence $e(d)+f(d)>\ell d$ removes this stratum on a dense old-and-extension coefficient open, retaining any actual secondary term. The subtraction by the old coefficient-space dimension gives a general fixed-old bound, not a bound for every special old tuple. For the standard parameters $q=2h+3$, $1\le r\le h+1$, $s=2K$, and $\ell=K-h+r-2\ge0$, the strict inequality holds for every $q\ge5$; the cubic estimate has equality only at $s=6,8$.

Residual degree $m=1$ is impossible because a nonzero reduced vector annihilates itself. For $m=2$ and $r\ge2$, consider the branch $b=\omega+ct$ with $c\ne0$. Normalize $c=1$ and put $n=s-k$. Raw degeneration to multiplication by $t$, followed by subtraction of at most the one actual incoming line, gives

\[
\epsilon(a)\ge\sum_{j=0}^{r-2}\binom n{q-2-2j}-1
\ge\binom n3-1
>kn+\binom n2.
\]

Here the standard parameters imply $n\ge k+6$. The right side bounds the full projective class-stratum dimension after normalization. Thus for every fixed good old tuple and every fixed actual primary pair, a dense open of odd coefficients removes this entire branch while retaining its actual secondary operation. This fixed-old conclusion is stronger in scope than the moving-old maximal-annihilator count above.

The separately complete [nearby quintic table](../msg/two-variable-secondary-nearby-stratum.md), SHA-256 `421eab2f3b68530c61fbf524b193b80acbff207307f4ea6f5b50ca6f73c0fa2b`, also passes [fresh whole-source review](../msg/nearby-secondary-table-whole-review.md). On $\mathbb C[t]/(t^2)\otimes\Lambda(V_3\oplus W_3)$ with differential $t(\operatorname{vol}V+\operatorname{vol}W)$, all seven projective bottom strata are accounted for. The secondary codimensions are $4,6,4,0$ for nonzero $t$ coefficient and cross ranks $0,1,2,3$, and zero for all three nonzero cross ranks with zero $t$ coefficient. Every row already satisfies $2\rho+\epsilon\ge18>10=\dim H^2$, so the secondary codimensions are genuine additional information but are not needed for the sufficient incidence test at this base.

The complementary [pure-two-form source](../msg/pure-two-form-stratum-repair.md), SHA-256 `ac5c4b56ee08217dd4efc90bde7efa410d1883c0f57308f31a993b3493c78efe`, passed [fresh whole-source review](../msg/pure-two-form-stratum-repair-review.md). Write $b=\omega$, $n=s-k$, and $\delta=q-2r+2\ge3$, so $n=k+\delta+3$. Zero vector annihilator forces $\operatorname{rank}\omega\ge4$. Degeneration to a rank-four form gives the raw rank polynomial $(1+z)^{n-4}(1+4z+z^2)$ in each $t$ layer. The actual odd target loses at most the one incoming line $\mathbb C D_L$.

For $\delta\ge5$, the resulting odd rank exceeds the projective class parameter bound $kn+\binom n2-1$, so every fixed good old tuple and fixed actual primary pair admit a nonempty open of odd coefficients removing this branch. For $\delta=3$, the additional literal cycle equation $D_L\omega=0$ has codimension $R_\omega(q)$ in the moving old coefficient space. The symbolic inequality

\[
R_\omega(q)+R_\omega(q-2)>kn+\binom n2
\]

then makes the full bad incidence nondominant. This last conclusion concerns a general old tuple, not every special fixed tuple. Together, the reviewed arguments remove every residual degree $m\le2$ in the standard higher-odd blocks, conditional on a nonempty old-good open.

Two further complete sources now cover residual degree three: the [nonzero-$t$ branch](../msg/residual-three-leading-t-incidence.md), SHA-256 `b34790d4f992bb2e993ad5b2f957c6d2fbb67af4df238f1cd4982e121aa8c438`, and the [pure exterior branch](../msg/residual-three-pure-exterior-incidence.md), SHA-256 `44501ef4be7c84a979e4c167aceab877b61813012b4dd4d243d99872ee2c9af4`, passed their separate [leading-$t$ review](../msg/residual-three-leading-t-incidence-review.md) and [pure exterior review](../msg/residual-three-pure-exterior-incidence-review.md). Put $n=s-k$, so $k=n+2r-q-7\le n-8$. The literal cycle equation has old-coefficient codimension $R_b(q)$, and the actual odd target loses at most $n$ dimensions to $D_LA_L^1$. The projective representative dimensions are $\binom n3+n-1$ and $\binom n3-1$, respectively.

For $b=b_3+tv$ with $v\ne0$, zero vector annihilator permits degeneration to $tv+xyz$. Its exact rank polynomial gives the required strict incidence bound at every parameter except one coarse equality, $(q,s,r,\ell)=(5,8,2,3)$. There, the symbolic tensor witness $tv+\operatorname{vol}_{A_3}+\operatorname{vol}_{B_3}$ has degree-two multiplication rank $29$, showing that the minimum-rank-$26$ representative locus has positive codimension and restoring the strict bound. For pure $b\in\Lambda^3Y$, degeneration to a monomial and two positive binomial identities prove the bound whenever $n\ge13$.

Both conclusions concern the moving old-and-extension coefficient space. Together they remove all residual-three classes when $s\ge18$: any unhandled pure quotient would have $n\le12$ and hence $s=n+k\le2n-8\le16$. The pure small-quotient cases and residual degrees at least four remain unproved. No all-class mixed repair, uniform primary-kernel bound, or new RC dimension follows.

## 56. An actual primary pair from a small endpoint

There is a nonempty open of good cubic twelve-variable tuples and pairs of actual quadratic coefficients whose joint action from $H^5$ to $H^7$ is injective. The [complete deformation source](../msg/two-primary-deformation-and-weighted-endpoint.md), SHA-256 `cac228b2151a7917e09b006db9994439e4e374c75fdb1a02676c1cfacaeed406`, passed [fresh whole-source review](../msg/two-primary-deformation-and-weighted-endpoint-review.md).

The published cubic-thirteen endpoint is $h^5=1$, with incoming rank $78$ and outgoing rank $1208$. Intersect its full coefficient open with the pullback of the accepted strong-eleven open. Write the resulting form as $\Gamma=D+zA+xB$. The incoming-aware cone makes $\delta=D+zA$ good on twelve variables and identifies $H_\Gamma^5$ with the one-dimensional kernel of the actual primary $B$. Under the endpoint identifications, the actual quadratic $zv$ acts as vector multiplication by $v$ on $H_D^5$. Result 54 shows that these vector actions have zero common kernel, so one $zv$ moves the kernel line of $B$. The two actual primaries are jointly injective. Every individual primary is alternating on a $243$-dimensional space, so the first one's corank one is minimal.

For this pair, every allowed odd coefficient, including zero, gives support $[6,8]$ after the two-variable extension: the joint primary kernel is already zero. Dimension fourteen was already accepted. The argument establishes an open in the full coefficient space and does not assert success for every good old tuple.

More generally, let $\mathcal B=R_r\otimes\Lambda V$ have $\dim V=s-1$ and top degree $2\ell+q-2$, and assume a nonempty strong support open $[\ell,\ell+q-2]$. If the full two-variable coefficient space has a nonempty open with

\[
h_\Gamma^\ell\le e=\ell-2r+3=s-\ell-q+2>0,
\]

then a good even block admits two jointly injective actual primaries, the second of the form $zE$. The cone identifies the first kernel with $H_\Gamma^\ell$; the coefficient-evaluation bound and projective incidence select one $E$ injective on that kernel. The small endpoint and strong-base existence are separate premises, neither supplied by RC. If $\ell-1$ is odd, the required central differential rank of the strong odd base must also be even; this necessary parity can forbid the premise.

The same source derives the exact restricted cubic pencil $\mu_u\mu_Q^{-1}\mu_A-\mu_w:H_F^4\to H_F^5$, with dimensions $81$ and $162$, retaining all incoming boundaries. Its injectivity is not proved. No new concentration range or uniform induction is inferred from this result.

The separate [weighted separation source](../msg/weighted-small-corank-primary-contributor.md), SHA-256 `713375b9ea19dd16829fcbf1cec9b5c4db9dbb9dfd1d6041048ecca4c5256251`, passed [fresh whole-source review](../msg/weighted-small-corank-primary-whole-source-review.md). The abstract coefficient family in its incidence statement is a linear subspace. For an existing strong block with nonzero bottom, transferring the actual multiplication by $t$ through the polynomial Koszul deformation confines the full $(V,t)$-socle to the top two degrees $\ell+q-3,\ell+q-2$. Parity removes the penultimate degree when $\ell$ is even. A separate literal-product argument and monomial degeneration prove separation at $\ell\le3$.

Together with the quantitative restriction bound, the full actual weighted coefficient family therefore separates every nonzero bottom class whenever $\ell\le3$, $\ell$ is even, or $\ell\ge2r-2$. This covers every strong block with $r\le3$. The remaining range of this argument is odd $5\le\ell\le2r-3$ with $r\ge4$. Separation can remove a supplied one-dimensional primary kernel; it does not select one injective coefficient on the entire bottom or produce the small endpoint. The weighted existence premises remain unresolved.

## 57. A strong quintic25 seed and its concentration consequence

There is a nonempty open of actual quintics on 25 variables with cohomology supported in $[11,14]$. One can simultaneously choose an actual rank-24 quadratic $L$ with $L:H^{11}\hookrightarrow H^{13}$ and $L^2=0$ on cohomology. The accepted thirteen- and fifteen-variable transfer theorems then give new generic GCW and the fixed RC at dimensions **38, 40, 53, and 55**.

The [complete proof](../msg/strong-quintic25-sl2-degree-ten.md), SHA-256 `bce84ae438d706388ab78e7349f2851c53b0a26297e65609ad1279e28306672b`, passes [independent physical reconstruction and whole-source review](../msg/strong-quintic25-sl2-degree-ten-review.md), SHA-256 `53455fbb39b9256ebdb243e5c45bda1da54224529471a60fe9ade2e5c870ddc0`. The final review discharges the source's frozen pending wording. It proves, for the exact rational invariant $C=\sum_{a=0}^4C_a$ of result 53 on $V=\operatorname{Sym}^{24}\mathbb Q^2$,

\[
\operatorname{rank}d_C^{10}=3,215,631,
\qquad \ker d_C^{10}=C\Lambda^5V,
\qquad H_C^{10}=H_C^{15}=0.
\]

All 75 complete highest-weight Gram restrictions have nonzero determinants modulo 65521. The independent verifier checks every retained highest-vector entry and every entry of its raising residual, then reconstructs the literal complement pairing and every full Gram entry. The $p$-integral highest-weight projector lifts each retained bank to actual rational highest vectors with the same reduction; no characteristic-$p$ semisimplicity assumption is used. Nonsingularity gives at least $n_j$ independent highest-weight images of spin $j$, hence weighted rank $\sum_j(2j+1)n_j=3,215,631$. The actual incoming image has accepted dimension 53,129, so $C^2=0$ gives the matching upper bound $\binom{25}{10}-53,129=3,215,631$.

The independent implementation was frozen before access to the author implementation and did not read author Gram entries or determinants until its reconstruction finished. It checked 2,516,169,063 highest-vector entries and 2,396,255,483 raising residual entries, reconstructed 117,387,251 full Gram entries, and compared every one of the 234,913,560 retained upper-triangle bytes. All 75 determinants and 69,529 pivot row/value pairs agree. Integer accumulation and positive binary64 FMA obey proved exact bounds; floating-point agreement is not the exactness argument. The [archival scalar result](../work/evidence-cleanup-20261008/artifact-summary.json) and [comparison](../msg/strong-quintic25-sl2-degree-ten-audit-comparison.json) preserve the historical verification records; generated binary data were later deleted at Owner's instruction. A metadata adapter failure before any physical verifier launch was preserved and separately corrected; the physical reconstruction ran once without a coefficient, candidate, or prime change.

The degree-ten exactness open intersects the already accepted full-space GCW25 open, giving strong support $[11,14]$. Four-spectator inheritance from the accepted strong21 pair supplies a nonempty weighted-vanishing open for one fixed rank-24 quadratic. Its intersection with strong25 gives the asserted same-coefficient injection; support width three implies $L^2=0$. The coefficient on this intersection may differ from the invariant $C$. No new degree-six-through-nine vanishing or quadratic-depth claim for that fixed invariant coefficient is asserted.

The actual thirteen- and fifteen-variable blocks have the already accepted cubic isomorphism and compatible quadratic injection. Their exact transfer retains both quadratic corrections, preserves bottom injection and the square-zero quadratic action, and therefore allows two consecutive blocks even when the intermediate output is not strong. Specializing the accepted transfer theorem to bottom degree 11 gives:

| Auxiliary block | New dimension | Proven support |
| --- | ---: | --- |
| Thirteen variables | 38 | $[17,21]$ |
| Fifteen variables | 40 | $[18,22]$ |
| Thirteen and fifteen variables | 53 | $[24,29]$ |
| Two fifteen-variable blocks | 55 | $[25,30]$ |

Each support is exactly the integer closed quintic window. Actual witnesses and full-space openness give generic GCW, hence the fixed nonzero-index RC profile and Euler multiplicities. Other immediate constructions recover already accepted dimensions 39, 41, 43, and 51. Three or more blocks of this same construction have a nonzero bottom below the required window; the result does not authorize unbounded iteration.

The [retention record](../msg/strong-quintic25-sl2-degree-ten-retention.md) now records the deletion of generated vector banks, Gram triangles, masks, matrix caches, and native outputs at Owner's instruction. Sources, fixed coefficient and selected row inputs, recipes, historical hashes, compact execution summaries, comparisons, and completed independent review remain. Detailed pivot/array JSON and logs have also been removed; the [archival summary](../work/evidence-cleanup-20261008/artifact-summary.json) records the original file identities and scalar outcomes. Future complete physical verification requires regeneration from the frozen recipe and a newly bound executable. No new replay was performed during cleanup, and no further physical computation is pending for this accepted witness. The first uncovered quintic dimension is now 42; the universal conjecture remains unresolved.

## 58. Cubic concentration in a prescribed linear ideal

For every $N\ge3$ and every fixed $r$-dimensional subspace $U\subset\mathbb C^N$, where $r=\lceil(N-3)/2\rceil$, a nonempty Zariski-open subset of

\[
\mathcal L_{U,3}=(U)\cap\Lambda^3\mathbb C^N
\]

has first nonzero actual cohomology degree $b(C)=r$. Exterior duality gives GCW, hence the fixed nonzero-index RC profile. Its minimum containing-ideal dimension also equals $r$, by result 4. This is a property of a restricted witness family in the already accepted cubic range, not a new RC parameter pair.

The [complete proof](../msg/balanced-linear-ideal-family.md), SHA-256 `5bf613123e307f6a6676cec41727c33ba3155abaffd945d4f9849fdb78edb0ce`, and its [cubic component audit](../msg/balanced-linear-ideal-cubic-audit.md) passed [fresh independent whole-source review](../msg/growing-family-whole-review.md), SHA-256 `0d40ae1f3a38582bef44df2ca28c97c8ebb4585c6679e6ba637834f51da41a6d`. Every cubic in seven variables has a zero quotient of dimension four; an explicit surjective incidence derivative proves that every complex cubic in eleven variables has a zero quotient of dimension six. The accepted eleven/fifteen compatibility certificate applies to an actual fixed G2 double, allowing coherent seeds to retain ideal dimensions $3,5,7$. The literal fusion formula preserves the ideal dimension through every accepted compatible fusion, giving strong witnesses with minimal ideal dimension $(n-1)/2$ for all $n\equiv3\pmod4$. Spectators and exact tensor sums give the asserted balanced witnesses in every dimension. No earlier finite certificate is replayed.

At odd $N$, this family has nonzero cohomology at both closed-window endpoints. These lie in the zero-index residue and are permitted by RC; the family does not reproduce the full-space strong profile at $N\equiv3\pmod4$. At $N=3$, the family consists of the zero form, whose entire cohomology lies in the allowed window.

For general odd $q\ge5$, the analogous family with $r=\lceil(N-q)/2\rceil$ remains unresolved. The source's exact quotient-flag criterion and finite transfer retain incoming boundaries and all higher $U$-degree corrections, but supply no higher-order injectivity theorem. Restricting to the first Koszul differential can already create off-window classes, so its cohomology cannot replace that of the full family. Neither the cubic proof nor ideal preservation alone yields an interaction-order extension.

## 59. Higher-order constraint in the balanced ideal

Fix odd $q\ge3$, $N\ge q$, $r=\lceil(N-q)/2\rceil$, and $V=U\oplus W$ with $\dim U=r$ and $\dim W=w$. For the full family $\mathcal L_{U,q}=(U)\cap\Lambda^qV$, saturation $b(C)=r$ forces canonical injections and their dual quotient projections

\[
\det U\otimes\Lambda^a(V/U)\hookrightarrow H_C^{r+a},
\qquad
H_C^{w-a}\twoheadrightarrow\Lambda^{w-a}(V/U),
\qquad 0\le a\le q-2.
\]

Every quotient form in the displayed complementary degree therefore has an actual cycle lift. Iterating the exact quotient cones proves the injections: their incoming source lies strictly below the old bottom. At $a=q-1$ that source reaches the old bottom, so this protection stops. For a fixed nonzero $\nu\in\det U$, the actual relation ideal $K_C=\{\alpha\in\Lambda W:\nu\alpha\in C\Lambda V\}$ consequently vanishes in degrees at most $q-2$. It contains the degree-$(q-1)$ coefficients $B_i$ of $C_1=\sum u_iB_i$, and GCW requires it to fill every degree at least $q$ in even dimension, or at least $q+1$ in odd dimension. No assertion that the $B_i$ generate the ideal is used.

When $r>0$, two descendant spaces pair to zero. Perfect actual cohomology duality gives

\[
\begin{array}{ll}
N=2r+q-1:&h_C^{r+a}\ge\binom wa+\binom w{q-1-a},\quad 1\le a\le q-2,\\[4pt]
N=2r+q:&h_C^{r+a}\ge\binom wa+\binom w{q-a},\quad 2\le a\le q-2.
\end{array}
\]

The exact nonzero-index multiplicities satisfy all these bounds for every admissible $q,r$. A nonnegative two-step walk recurrence and a symbolic Pascal comparison prove this uniformly, including varying $q$; the odd comparison avoids the zero-index endpoints. Thus these central dimension and pairing constraints yield no RC contradiction.

There is also a genuine generic statement about the marked zero quotient. For each fixed odd $q\ge5$ and all sufficiently large $N$, $U$ is an isolated reduced point of the scheme of $r$-planes generating an ideal containing $C$, for generic $C\in\mathcal L_{U,q}$. Put $d=q-1$. The sufficient condition $\binom{w-d}{d}>2dw^2$ allows an explicit support construction for which the actual tangent map $W\otimes U^*\to\Lambda^qW$, $(\ell_i)\mapsto\sum\ell_iB_i$, has independent columns. Its nonempty rank open permits arbitrary higher $U$-degree components. This concerns the marked point only; it neither excludes other quotient components nor supplies concentration.

The [complete constraint source](../msg/balanced-higher-order-obstruction.md), SHA-256 `7a2dda73ce8d4e21c50ce3b4d68fe964bde63c95c067e8b9ffebd6a29440467f`, and the separate [universal linear-syzygy source](../msg/balanced-universal-linear-syzygy.md), SHA-256 `bb55e00fb06f3011403b0adf31f6847c60e0a8e2b9d91da89eed658757aa9338`, passed one [fresh complete review](../msg/balanced-constraint-whole-review.md), SHA-256 `df9f5fa20d661a14e5d1d10bbe2c481be94b12cc6af059c52b8d1acd77f70db6`. The latter source proves, for the universal coefficient $\mathcal C$ over its polynomial ring $S$ and every $p<r$,

\[
\ker(\mathcal C:S_0\otimes\Lambda^pV\to S_1\otimes\Lambda^{p+q}V)=0,
\qquad
\ker(\mathcal C:S_1\otimes\Lambda^pV\to S_2\otimes\Lambda^{p+q}V)
=\mathcal C\Lambda^{p-q}V.
\]

The restricted coefficient family requires an additional exceptional-coefficient argument and connectedness of its restricted disjointness graph; the full-space theorem alone does not imply it. The exact common annihilator is $(\operatorname{vol}_U)+\bigoplus_{p>N-q}\Lambda^pV$. These statements include actual incoming boundaries but control only coefficient degrees zero and one. Higher-degree polynomial cycles, generic survival of the volume, and generic higher-order saturation remain unresolved. No new RC parameter or full-space generic counterexample follows.

## 60. Actual cubic repair and failure of same-property fusion

Under their stated physical input hypotheses, two cubic choices repair the previously isolated endpoint sectors of the mixed quintic candidate. The repair survives quotienting by the primary image, but neither gives a complete strong fusion theorem. Moreover, dimension parity excludes any three-auxiliary operation preserving either of the two proposed input properties, independently of its coefficient formula.

For a strong quintic on $n=2m+3$ variables, write its cohomology as $(A,B,B^*,A^*)$ in degrees $m$ through $m+3$. For every nonzero vector $v$, the actual quotient $D=C\bmod v$ has support $[m-1,m+3]$. Put $D_j=H_D^{m-1+j}$ for $j=0,1,2$. If $L$ is an actual quadratic, $\ell=L\bmod v$, and $K=\ker(L:B\to A^*)$, the cone gives

\[
\ker(v|_K)=v\ker(\ell:D_1\to D_1^*).
\]

The stronger property

\[
L:A\hookrightarrow B^*,\qquad B^*=LA\oplus vK
\]

is equivalent to the two actual quotient isomorphisms $\ell:D_1\to D_1^*$ and $\ell^2:D_0\to D_0^*$. These maps retain all incoming boundaries. A volume quintic $C=v\omega^2/2$ on $\mathbb Cv\oplus W$, with $\dim W=4$ and symplectic $\omega$, supplies an actual example with $L=\omega$ and $K=P^2W$.

Take two strong inputs, actual bottom-injective quadratics $L_i$, and an actual mixed quadratic $\Omega$. The three auxiliary-linear quartics are $\Omega L_2,L_1L_2,\Omega L_1$. The former protected sectors are $U=K_1\otimes A_2$ and $V=A_1\otimes K_2$. When both inputs satisfy the complement property, the cubics $E_{23}=v_1L_2$ and $E_{12}=L_1v_2$ inject these sectors into the distinct subspaces $v_1K_1\otimes L_2A_2$ and $L_1A_1\otimes v_2K_2$. Their sum is disjoint from the primary image, whose middle-bidegree part is $L_1A_1\otimes L_2A_2$. Thus their combined map into the actual primary cokernel is injective, including on two copies of the volume example.

A different repair uses actual cubic isomorphisms $S_i:A_i\to A_i^*$. Assume additionally that the actual compatibility map $\Gamma=\Omega L_1L_2:A_1\otimes A_2\to A_1^*\otimes A_2^*$ is invertible. The primary cokernel then splits as

\[
\operatorname{coker}T\simeq
(K_1\otimes A_2^*)\oplus
\frac{B_1^*\otimes B_2^*}{L_1A_1\otimes L_2A_2}\oplus
(A_1^*\otimes K_2).
\]

The pure cubics $E_{23}=S_2$ and $E_{12}=S_1$ identify $U\oplus V$ with its two outer summands. Changing any higher-auxiliary lift changes the residual only by $\operatorname{im}T$; the exact transfer has no incoming degree at this endpoint. Hence the stated repair cannot be undone by such a lift. The accepted thirteen- and fifteen-variable inputs supply the individual cubic-isomorphism and quadratic-injection premises, but do not supply $\Gamma$ for this candidate. Other primary-kernel sectors and auxiliary-degree-zero source classes remain uncontrolled.

The two input properties cannot each be preserved indefinitely. At quotient dimension $N=n-1$, the index profile $(d_0,d_1,d_2,d_1,d_0)$ obeys

\[
(d_0,d_1,d_2)_{N+2}=(d_0+d_1,d_0+2d_1+d_2,2d_1+2d_2),
\qquad (d_0,d_1,d_2)_4=(1,4,6).
\]

Its parity, the quartic cone isomorphism, and exterior duality imply that strongness with even the weaker injectivity of $v|_K$ requires $n\equiv3,5\pmod{12}$. Two such dimensions plus three give residues $9,11,1$, none permitted. In particular every strong quintic in dimension 21 or 25 fails this one-vector condition for every $L,v$; the relevant quotient middle dimensions are 124375 and 1628125, both odd.

Similarly, the strong profile recurrence $(a,b)_{n+2}=(2a+b,a+3b)$, starting at $(5,10)$, implies that a cubic bottom-to-top isomorphism can occur only at $n\equiv1,3\pmod{12}$. Two such inputs plus three give $5,7,9$, again all excluded. These necessary congruences make no existence claim at the remaining dimensions. They allow a possible exchange of the two different properties along $5\to13\to29\to61$, but neither direction of an exchange theorem is proved.

The [vector repair source](../msg/mixed-fusion-vector-repair.md), SHA-256 `35eed033c49c8bfb2cd86108cee09b48049e447cc0777c0a3628c6454ca29362`, and the [pure-cubic repair source](../msg/mixed-cubic-repair-mechanism.md), SHA-256 `3c638aad5abf576b13441e2088d1151c23cf8f8a3190f91f004adc23a2f40320`, passed one [fresh independent complete review](../msg/mixed-repair-whole-review.md). The quotient cone and constant-rank structure reuse accepted results; the new scope is the explicit repair in the primary cokernel, its quotient-Lefschetz characterization, and the uniform exclusion of same-property closure. All obstructed endpoints lie in allowed zero-index residues. No new RC parameter, full-space generic refutation, or unbounded fusion construction follows.

## 61. Weak fusion and the retained endpoint obstruction

Keeping the allowed zero-index endpoints on both inputs does not provide a weaker recursive substitute for strong fusion. Let $C_0$ be any actual odd $q$-form with bottom cohomology $E=H_{C_0}^M\ne0$, and let $X$ have dimension $0\le s<q$. For every form $F=C_0+\Delta$ whose perturbation has positive auxiliary degree, literal top-auxiliary multiplication gives an injection

\[
E\otimes\det X\hookrightarrow H_F^{M+s}.
\]

After contracting the old complex onto its actual cohomology, all perturbation terms vanish on this sector, and the entire incoming source lies below $M$. The perturbed inclusion on the sector is the original one. Thus the assertion includes every old boundary, every positive auxiliary coefficient, and every higher transfer term; it is stronger than a support-only bottom inequality.

In particular, take two odd-dimensional GCW inputs on $n_i=2m_i+q$ variables, both with nonzero endpoint dimension $\varepsilon_i=h_{C_i}^{m_i}$. For every such fusion with $s<q$,

\[
h_F^{m_1+m_2+s}\ge\varepsilon_1\varepsilon_2,
\qquad
N=2(m_1+m_2)+2q+s,
\qquad
|2(m_1+m_2+s)-N|=2q-s>q.
\]

This degree has nonzero residue index: at even $N$ all indices are nonzero, and at odd $N$ its distance from the zero-index endpoint is $(q-s)/2\in\{1,\ldots,(q-1)/2\}$. Every member of this specified family therefore fails fixed RC, not just strongness. This is a restriction on a proper construction family, not a full-space generic counterexample. For one weak input and one strong input, the standard $s=q-2$ protected class instead lies exactly at the allowed endpoint, so that case remains open.

There is nevertheless a positive actual weak fusion. Use the four-level notation $(B_i,J_i,D_i,T_i)$ for two strong quintics, bottom-injective quadratics $L_i$, and $K_i=\ker(L_i:J_i\to T_i)$. For the mixed candidate with primaries $\Omega L_2,L_1L_2,\Omega L_1$, GCW follows if the actual map $\Gamma=\Omega L_1L_2:B_1\otimes B_2\to T_1\otimes T_2$ is invertible and

\[
\Omega L_2:K_1\otimes B_2\hookrightarrow D_1\otimes T_2,
\qquad
\Omega L_1:B_1\otimes K_2\hookrightarrow T_1\otimes D_2
\]

are injective. The primary maps then eliminate both degrees below the allowed window; higher auxiliary terms cannot cancel their lowest nonzero images. This proves GCW for arbitrary cubic coefficients $E_{12},E_{13},E_{23}$ and top quadratic $Q$. It requires neither invertibility of the full square maps $P,R$ nor endpoint vanishing.

These hypotheses hold analytically on the actual volume-five inputs. In matched symplectic bases $a,b,c,d$ of $W_i$, set

\[
\omega_i=a_ib_i+c_id_i,\quad C_i=v_i\omega_i^2/2,\quad L_i=\omega_i,
\qquad
\Omega=a_1b_2-b_1a_2+c_1d_2-d_1c_2+\lambda v_1v_2,
\quad\lambda\ne0.
\]

Here $\Gamma$ has rank 25 and both restricted maps have rank 25, whereas the full $50\times50$ maps $P,R$ each have rank 40. In fact every full-rank mixed tensor has that latter rank, and polynomial closedness bounds both ranks by 40 for every mixed tensor. Thus the earlier stronger sufficient conditions are impossible at this seed, while the actual thirteen-variable weak family succeeds. With all $E_{ij}=0$, the known literal cycles give $h_F^4=h_F^9\ge50$. Fusing two such copies with three auxiliaries consequently forces $h^{11}=h^{18}\ge2500$ at dimension 29, outside its required window $[12,17]$.

The extra primary kernel caused by the singular $P,R$ can also be repaired. For the same coefficients, the degree-four source with auxiliary degree one has exactly

\[
\mathcal K_1=x_1(K_1\otimes B_2)\oplus x_3(B_1\otimes K_2)
\oplus x_2\bigl(v_1\operatorname{Sym}^2W\oplus v_2\operatorname{Sym}^2W\bigr),
\qquad\dim\mathcal K_1=70.
\]

Choose the actual cubics

\[
E_{23}=v_1\omega_2,\quad E_{12}=\omega_1v_2,\quad
E_{13}=\omega_1a_2+(b_1c_1)b_2+a_1\omega_2+b_1(b_2c_2).
\]

Their secondary map injects the whole $\mathcal K_1$ into the actual 125-dimensional primary cokernel. The new two ten-dimensional images lie in its distinct outer quotients; an explicit six-column calculation proves injectivity after the genuine four-dimensional primary image is removed. Their cross actions lie in images already removed by the first fifty repairs. Thus no endpoint cycle can lead in auxiliary degree one. In contrast, keeping $E_{13}$ invariant under the diagonal symplectic group leaves at least ten literal endpoint classes even with unrestricted $E_{12},E_{23},Q$.

After this repair, a 55-dimensional associated graded source of auxiliary degree zero remains. Its actual tertiary pairing includes $Q$ and the cubic-dependent homotopies. Its nondegeneracy, an output cubic isomorphism, and a recursively preserved exchange are unproved. No arbitrary symmetric matrix or untested determinant replaces that operation.

The [weak-window proof](../msg/weak-window-induction.md), SHA-256 `88612cf62bc43a9660c813e3efaaab24b3ac6bdb8380d5c85a34259f7a394147`, and the [actual compatibility proof](../msg/mixed-compatibility-exchange.md), SHA-256 `fe5680114e4162f9254dcaf561801d0c0a33f8a872e4d73bf4adf4b59a8fc082`, passed one [complete independent review](../msg/weak-mixed-fusion-whole-review.md). The exact cone and the earlier fifty-dimensional literal sector are reused at their accepted scope. No numerical rank trial, old certificate replay, new RC parameter, or universal proof follows from this batch.

## 62. Actual obstruction to a quadratic-coupled block network

Arbitrarily many accepted thirteen- and fifteen-variable quintic blocks cannot give concentration when every mixed coefficient remains in the ideal of their chosen local quadratics. This is an actual cohomology obstruction, independent of the graph of couplings or any first-page transfer approximation.

Let $V=\bigoplus_{i=1}^kV_i$, with $n_i=\dim V_i\in\{13,15\}$, and choose arbitrary $C_i\in\Lambda^5V_i$ and $L_i\in\Lambda^2V_i$. Put $I=(L_1,\ldots,L_k)$, $r_i=(n_i-1)/2$, and $p=\sum_i r_i$. For every actual quintic $F=\sum_iC_i+R$ with $R\in I\cap\Lambda^5V$,

\[
h_F^{p+t}\ge [z^t]\prod_{i=1}^k(\delta_i+\epsilon_i z),\qquad 0\le t\le k,
\qquad
(\delta_i,\epsilon_i)=
\begin{cases}
(339,340),&n_i=13,\\
(886,900),&n_i=15.
\end{cases}
\]

For maximal-rank $L_i$, split $V_i=W_i\oplus\mathbf Cv_i$ with $L_i$ symplectic on $W_i$. The middle primitive space $P_i=\ker(L_i:\Lambda^{r_i}W_i\to\Lambda^{r_i+2}W_i)$ and $v_iP_i$ inject into $A_i=\Lambda V_i/(L_i)$. Intersecting them with the actual $C_i$-kernel and subtracting the full possible incoming boundary space in $A_i$ gives the two stated lower bounds. Their representatives are killed literally by both $C_i$ and $L_i$. Products of those representatives are therefore $F$-cycles, while their images remain independent under the actual quotient chain map to $(\bigotimes_i A_i,\sum_i\overline C_i)$. This detects their nonboundary classes without dropping any higher operation. Closedness of the lower cohomology-dimension bound extends the result to every singular $L_i$.

Since $N=2p+k$, every such form with $k\ge6$ fails fixed quintic RC. At even $k$, degree $p$ is outside the window in a nonzero-index residue. For odd $k$, it has nonzero index unless $k\equiv5\pmod{10}$. In that remaining case $k\ge15$, and the protected degree $p+1$ is still below the window and has nonzero index. Thus the conclusion includes the odd-dimensional exception omitted by fixed RC.

In particular it excludes every directed or complete graph coefficient $\sum_i C_i+\sum_{i\ne j}\lambda_{ij}L_iS_j$ built from these blocks, even when the inputs have all the accepted strongness and cubic-isomorphism properties. It allows arbitrary cubic multipliers on the whole space, not just opposite-block ports. It does not classify $k\le5$, exclude growing block sizes, refute generic RC on the full coefficient space, or extend accepted RC coverage.

The [complete proof](../msg/mixed-block-network.md), SHA-256 `6d692732c1739c3672d68aa5bee0546d5aa2cef634324edf37ab8b7528406bc7`, passed one [complete independent review](../msg/block-network-whole-review.md) without mathematical correction. No numerical rank calculation, coefficient scan, or old certificate replay is used.

## 63. Generic principal image and critical wall restriction

For every odd $q\ge5$ and every $N\ge3q$, put $V=\mathbb C^N$. There is a nonempty Zariski-open set of $C\in\Lambda^qV$ on which, simultaneously for every nonzero $\eta\in\Lambda^{q-1}V$,

\[
\dim\bigl(V\wedge C\wedge\eta\bigr)\ge
\begin{cases}
N-6,&q=5,\\
N-q,&q\ge7.
\end{cases}
\]

Here the left side is the rank of $v\mapsto v\wedge C\wedge\eta$. The open is chosen before $\eta$ and separately for each $(N,q)$. In particular, every such $C\eta$ is nonzero and has at most six independent linear factors for $q=5$, or at most $q$ for $q\ge7$.

The proof combines the accepted dimension bound for actual exterior multiplication rank strata with incidence against the closed cone of forms having at least $a$ independent linear factors. At $N=3q$, take $a=7$ for $q=5$, or $a=q+1$ for $q\ge7$. The excluded coefficient locus has codimension at least 43 in the first case, and at least

\[
\frac1{q+1}\binom{2q}{q}-(q+1)(2q-1)+1>0
\]

in the second. The rank-stratum saving grows faster than both terms of the factor-cone dimension as $N$ increases, proving the stated unbounded extension.

Now specialize to $N=3q$ and also require globally maximal middle rank. Put $K=\operatorname{Ann}^q(C)$ and $k=\dim K$. For $\alpha\in K$, write $L=\operatorname{Ann}^q(\alpha)$, $j=\dim L-k$, and call $\alpha$ lower-irregular if $\operatorname{Ann}^{q-1}(\alpha)\ne0$. The actual commuting operators on $U=\Lambda^qV/K$ satisfy $CT_\alpha[x]=\alpha x$. Let $m_0$ be half the dimension of the generalized zero eigenspace of $T_\alpha$. The following bounds hold:

| Order | Every lower-irregular $\alpha$: $j\ge$ | Additionally $\dim L^2\le j+1$: $m_0\ge$ | Additionally semisimple zero: $j\ge$ |
| --- | ---: | ---: | ---: |
| $q=5$ | $10$ | $9$ | $18$ |
| Odd $q\ge7$ | $2q$ | $2q$ | $4q$ |

For $0\ne\eta\in\operatorname{Ann}^{q-1}(\alpha)$, the image of $V\eta$ in $U$ lies in $\ker T_\alpha$ and has precisely the dimension of $VC\eta$. If $C\eta^2=0$, it is isotropic in the whole symplectic generalized zero eigenspace, giving the multiplicity bound without semisimplicity. Otherwise $\Lambda^2V\,\eta^2\subseteq L^2$ and the elementary exterior rank bound give $j\ge\binom{q+2}{2}-1$, which is sufficient for the same conclusion.

The extra small-product hypothesis holds at a general point of every leaf wall after shrinking to one common coefficient open. Away from other walls, $m_0$ is exactly that wall's normalized Pfaffian multiplicity. At wall intersections it is the sum of zero-character multiplicities. The small-product hypothesis is not asserted at every special lower-irregular point, and generic semisimplicity is not assumed.

The [complete proof](../msg/kernel-leaf-lower-irregular-wall.md), SHA-256 `7e8a109de5f8f7fd6c9001fd566225ab9a4d7558356fdc46a494c9d0fb63fc88`, passed one [complete independent review](../msg/kernel-leaf-lower-irregular-wall-review.md). Large or nilpotent lower-irregular walls remain possible. These restrictions give neither an upper bound on $k$ nor new RC coverage, and the full conjecture remains unresolved.

## 64. Universal coefficient vanishing below the central window

For every odd $q\ge5$, every $p\ge q$, and every $N\ge2p+q+1$, the universal exterior cohomology satisfies

\[
\boxed{\mathcal H_{d,p}=0\qquad(0\le d\le6p-7).}
\]

Here $\mathcal H_{d,p}$ is the coefficient-degree-$d$ homology of multiplication by the universal $q$-form over its polynomial coefficient ring, with the full incoming image included. Thus every homogeneous polynomial cycle in this interval is a polynomial boundary. The result covers every strict lower-window position with $p\ge q$, including $p\ge2q$; its sufficient vanishing argument does not require saturation of the incoming image.

At the first boundary $N=3q+1$, $p=q$, this gives $d\le6q-7$, extending the previously established general interval $d\le q+2$. More generally, put $s=N-p\ge2q+1$ and, for any odd $q\ge3$, define

\[
M=\binom{s-2}{q-2},\qquad
a=\frac{M+1}{(q-2)(s-1)},\qquad b=qa-1>0.
\]

For $d\ge1$, a sharper sufficient condition is

\[
\binom{s}{q}>asp+bd
\quad\Longrightarrow\quad \mathcal H_{d,p}=0.
\]

The proof uses the actual matching-complex Laplacian in the accepted Veronese bridge. On a cycle, every local $q$-subset vector has mean zero. The local disjointness operator $K$ and single-vertex-exchange operator $J$ satisfy $K\le aJ+bI$, proved on their complete explicit spectral decomposition. The exact occupied-support transposition operator, including exchanges between occupied blocks, then gives $J_{\mathrm{glob}}\le s(w-s)I$ on all Specht components of width at most $w$, by Pieri's rule. Consequently the harmonic gap is at least $\binom{s}{q}-as(w-s)-bd$. Taking $w=N=s+p$ yields the criterion. Explicit polynomial inequalities show it remains strictly positive at $d=6p-7$ throughout the stated lower region, including the separate $q=p=5$ boundary.

The companion operator theorem shows that the matching Laplacian itself lies outside the entire represented group algebra $\rho(\mathbb C[\mathfrak S_{qd+s}])$ whenever $q\ge3$, $d\ge2$, and $s\ge2$. A coefficient-one commutator with an equivariant occupied-block exchange operator proves this. It excludes an exact group-algebra formula while leaving the auxiliary operator inequalities used above available. It does not locate a nonscalar multiplicity space at the particular target width.

The [coefficient proof](../msg/matching-laplacian-coefficient-vanishing.md), SHA-256 `f80c887dfcba96e0f3460c19c69e25a1452a4a280b392ae179a0951c115d48e3`, and [operator proof](../msg/matching-laplacian-noncentrality.md), SHA-256 `1c440e54880f870518cbf177a0d8de3cf021c3f25c3e1748ad2e1d459567c6c2`, passed one [complete independent review](../msg/matching-laplacian-whole-review.md) without correction. No rank trial, parameter enumeration, plethysm scan, or certificate replay was needed.

A possible generic obstruction in this region must now yield a nonboundary polynomial class of coefficient degree at least $6p-6$. The positive intercept $b$ is optimal among the local affine majorants considered, so this spectral certificate still loses its positive lower bound as $d$ grows with fixed $q,s,p$. Neither all coefficient degrees nor the bridge's much larger finite Cramer degree is covered. No new RC parameter pair or proof of full RC follows.

## 65. Actual matching-channel compatibility

Let $q\ge5$ be odd, $s\ge2q+1$, and consider the oriented $d$-block chains of $\mathsf M_q(qd+s)$. For every $(d-1)$-block face $\tau$, let $x_\tau$ be the corresponding local vector on the $q$-subsets of its $s+q$ remaining vertices. Denote the local Johnson channel projections by $P_j$.

For every $d\ge2$, the following implication holds without a width hypothesis:

\[
x_\tau\in\operatorname{im}P_2\oplus\operatorname{im}P_q
\quad\text{for every }\tau
\quad\Longrightarrow\quad
P_2x_\tau=0\quad\text{for every }\tau.
\]

Thus the two equality channels of the local affine estimate in result 64 cannot coexist with a positive channel-$2$ component in an actual global cycle. The proof localizes to two occupied blocks, realizes the two slice operators in a three-color Gelfand–Tsetlin multiplicity space, and uses their tridiagonal relation and a quadratic annihilator. The exceptional quintic cases are included explicitly. The restriction $d\ge2$ is necessary for this argument; a one-block channel-$2$ vector is a cycle.

Pure channel $q$ is realizable in every degree: a rectangular polytabloid and Pieri extension give width-$s$ cycles with Laplacian eigenvalue $c_s+d$, where $c_s=\binom sq$. A second actual family, of width $s+1$, has only channels $q-1,q$ and satisfies

\[
J_{\rm glob}=s-q+1-(q-1)d,
\qquad K_{\rm glob}=s-q+1,
\qquad \Delta=c_s-(s-q+1)>0.
\]

Its positive even-channel mass grows linearly with $d$. Consequently no constants $a>0$ and $B$, depending only on $q,s$, can give $K_{\rm glob}\le aJ_{\rm glob}+BI$ on all cycles of width at most $s+q$ for all $d$. Both constructed families are boundaries, so neither is a homological obstruction.

The exact localization identity also fixes the limitation of a minimum-gap argument on links. For $1\le k\le d$ and a global harmonic vector, the average Rayleigh quotient of its $k$-block localizations is

\[
\left(1-\frac{k}{d}\right)c_s.
\]

Each localization is a cycle of no greater width, but need not be harmonic. The second family above, applied at $d=k$, bounds the least local cycle eigenvalue by $c_s-(s-q+1)<c_s$ whenever the permitted width is at least $s+1$. A fixed-link minimum-gap comparison therefore cannot exclude all sufficiently large $d$. More structured local data, growing links, and estimates using harmonicity remain available.

The [complete proof](../msg/matching-channel-compatibility.md), SHA-256 `eed0bb694fb908dafece037504a317239471a26e15f2bdd67e4b4448f5099022`, passed a [complete independent review](../msg/matching-channel-compatibility-review.md) without correction. These are constraints on actual chains and on proposed proof methods. They supply no all-degree harmonic width exclusion, no new RC parameter, and no resolution of the full conjecture.

## 66. Universal lower-gap bootstrap and all-dimensional equivalence

Fix odd $q\ge3$, $p\ge0$, and $N\ge2p+q+1$. Assume that, for every $0\le j\le p-q$, generic cohomology in dimension $2j+q+1$ vanishes in all physical degrees through $j$. No hypothesis is needed when $p<q$. Then the actual universal incoming quotient and cohomology

\[
Q_p=(S\otimes\Lambda^p\mathbb C^N)/\operatorname{im}D_{p-q},
\qquad \mathcal H^p=\ker D_p/\operatorname{im}D_{p-q}
\]

are reflexive over the full polynomial coefficient ring $S$. Consequently

\[
\boxed{h^p_{\rm gen}(N,q)=0
\quad\Longleftrightarrow\quad
\mathcal H^p_d=0\text{ for every }d\ge0.}
\]

The assumptions concern earlier physical degrees only, and do not assume the target generic vanishing. The accepted conormal-shadow theorem makes the outgoing rank-drop ideals in the earlier residue strand have grade at least $i+2$, where $i$ is their reverse homological index. The Buchsbaum–Eisenbud criterion gives a free resolution of $Q_p$. At each prime, unit maximal minors shorten that resolution enough to prove $S_2$ and torsion-freeness. Taking the kernel of the outgoing map then proves reflexivity of $\mathcal H^p$.

For each fixed odd $q$, this proves that **all-dimensional RC is equivalent to vanishing of every universal cohomology module strictly below the central window**, or equivalently to all the corresponding stable Veronese Schur-width exclusions in every coefficient degree. Higher-layer saturation is no longer a separate unproved premise for that global equivalence. The assertion is only about the lower universal window; the converse uses ordinary specialized exterior duality to recover physical GCW.

In particular, accepted cubic GCW now gives the unconditional polynomial result

\[
\boxed{q=3,\quad N\ge2p+4
\quad\Longrightarrow\quad
\mathcal H^p_d=0\quad\text{for every }d\ge0,}
\]

in all physical layers. The current even-dimensional coverage also supplies the following consequences, with coefficient degree unrestricted:

| Order | Universal vanishing | Reflexivity and generic/universal equivalence |
| --- | --- | --- |
| $q=5$ | $p\le17$, $N\ge2p+6$ | $p\le22$, $N\ge2p+6$ |
| $q=7$ | $p\le15$, $N\ge2p+8$ | $p\le22$, $N\ge2p+8$ |
| $q=9$ | $p\le10$, $N\ge2p+10$ | $p\le19$, $N\ge2p+10$ |

All displayed physical degrees are nonnegative. In particular the first potentially failing critical degree at any fixed order has torsion-free universal cohomology, because its earlier critical degrees already satisfy the hypotheses.

The [complete proof](../msg/universal-lower-gap-bootstrap.md), SHA-256 `a57cdc735fccb94c0d7f2d158e0edf30367fb71b03be9e36dd28858f031c51bc`, passed one [complete independent review](../msg/universal-lower-gap-bootstrap-review.md) without correction. This strengthens polynomial exactness and the global reformulation, but adds no generic RC parameter pair. It neither proves the remaining all-degree width exclusions nor resolves the full conjecture.


## 67. Rational pole induction and generalized Laughlin injection

For every odd $q\ge3$ and odd integer $m\ge3$, put $N=m(q-1)+1$ and $V=\operatorname{Sym}^{m(q-1)}\mathbb C^2$. The explicit exterior vector $C\in\Lambda^qV$ whose alternating polynomial is $\Delta_q^m$ satisfies

\[
\boxed{C\wedge-:\Lambda^{q-1}V\longrightarrow\Lambda^{2q-1}V
\quad\text{is injective}.}
\]

Multiplication is consequently injective in every source degree $0\le k\le q-1$. These degrees have no incoming boundary, so $H_C^k=0$ there. The case $m=3$ recovers the accepted adjacent isomorphism at $N=3q-2$; larger odd exponents give an explicit family in arbitrarily large dimensions at fixed order. The controlled physical degree remains $q-1$, so this statement does not provide a cofinal GCW construction or new generic RC parameter coverage.

The proof establishes a separate uniform rational theorem. For $n\ge0$, let $\mathscr R_n=\mathbb C[x_1,\ldots,x_n,\Delta_n^{-1}]^{S_n}$, and define

\[
\mathcal I_{n,m}=
\sum_{M}(2m)^{|M|}
\prod_{\{i,j\}\in M}(x_i-x_j)^{-2}
\prod_{i\text{ unmatched in }M}\partial_i,
\qquad
F_{n,m}=\sum_i(mx_i-x_i^2\partial_i),
\]

where $M$ runs over disjoint matchings and derivatives act on the input. Set $\mathcal I_{0,m}=1$. For every nonzero complex $m$, an $F_{n,m}$-stable subspace of $\mathscr R_n$ annihilated by $\mathcal I_{n,m}$ is zero. No finite-dimensionality or degree bound is imposed.

At a generic pair diagonal, a nonzero symmetric rational vector has an even valuation $r$. Unless $r(r-1)=2m$, its leading coefficient would produce a counterexample in $n-2$ variables: commuting the independent pair-center operator through the binomial expansion isolates the full raising orbit in the remaining variables, and Laurent expansion at infinity retains only diagonal poles. In the resonant case, the even integral root is unique. Dividing the whole subspace by $\Delta_n^r$ removes all poles and gives an ordinary symmetric polynomial module. The exact matching identity identifies its differential with the top Dunkl product at the regular integer parameter $r$. The accepted full-ring ideal-descent theorem applies because its coefficients are $r((r-1)/2-(n-1-j))\ne0$.

For the exterior application, set $p=q-1$. The actual zero-shuffle kernel is stable under $F_{p,D}$ with $D=(m-1)p+1$. Pair its $2p$ coordinates and leave one free coordinate. The highest free-coordinate coefficient of its confluence is, up to a nonzero sign,

\[
\Delta_p^{2m-4}\mathcal I_{p,m}
\bigl(\Delta_p^{-(m-1)}P\bigr).
\]

The transformed kernel is symmetric rational with only diagonal poles and is stable under $F_{p,m}$, since $D-(m-1)(p-1)=m$. The rational theorem therefore kills the actual kernel. Only the forward implication from a zero shuffle to its confluence is used; no injectivity of restriction and no pairing on a fractional-power module are assumed.

The [complete proof](../msg/generalized-laughlin-rational-pole-induction.md), SHA-256 `a4a7b86b2c0eface25705ca10ecd3053d4590309dc5be096af9b32a6506c42e5`, passed one [complete independent review](../msg/generalized-laughlin-rational-pole-review.md) without correction. The reviewer checked the full rational argument, its polynomial dependencies, and the literal exterior map. No matrix experiment or archived certificate replay was needed. This argument does not treat later physical degrees. Result 80 separately proves their eventual exactness for sufficiently large exponents; the full fixed RC objective remains unresolved.

## 68. Exact rational matching resonance

Keep $\mathscr R_n$ and $\mathcal I_{n,m}$ from result 67, with $n\ge1$ and $m\ne0$, but allow an independent raising parameter $a$ in $F_{n,a}=\sum_i(ax_i-x_i^2\partial_i)$. A nonzero $F_{n,a}$-stable subspace killed by $\mathcal I_{n,m}$ exists if and only if

\[
\boxed{(n\text{ odd and }a=0)\quad\text{or}\quad
\bigl(\exists r\in2\mathbb Z\setminus\{0\}:\ r(r-1)=2m,
\ a\in\{0,r,\ldots,(n-1)r\}\bigr).}
\]

This is an exact existence locus, without finite-dimensionality or degree assumptions. Necessity follows from the same diagonal induction and integral gauge as result 67. For sufficiency on the resonant progression, write $a=rj$, $\ell=n-1-j$, and take the orthogonal of $J=(e_{\ell+1},\ldots,e_n)$ in the regular symmetric-polynomial Dunkl pairing. It contains $1$ and is killed by the top Dunkl product. The transpose of $F_{n,-r\ell}$ preserves $J$, because its first descending elementary coefficient vanishes at $\ell+1$. Multiplication by $\Delta_n^r$ gives the required rational stable space. For odd $n,a=0$, constants suffice without resonance.

Möbius covariance gives $\mathcal I_{n,m}F_{n,0}=(F_{n,0}-2e_1)\mathcal I_{n,m}$, so the entire rational kernel is stable. Consequently $\mathcal I_{n,m}$ itself is injective on $\mathscr R_n$ exactly when $n$ is even and no even integral resonance exists. At a resonance, $\Delta_n^r$ is an explicit nonzero kernel vector.

For a physical degree-$k$ source normalized as $\alpha=\Delta_k^mR$, the raising parameter is $a=m(q-k)$. At even $k$ and odd $q,m$, its ratio $a/r$ is a half-integer at resonance, so the scalar criterion always excludes a nonzero stable kernel. The actual first-map shuffle supplies that criterion at $k=q-1$. It cannot supply it for all later cycles: nonzero literal incoming vectors $C\wedge v$ already contradict that interpretation at $k=q+1$. A later-degree application must retain those boundaries in a different operator or quotient.

The [complete source](../msg/rational-matching-resonance.md), SHA-256 `285d40e47ab7d24e6a419383622b2b4f385dde7445992fed401b55b7f678c456`, passed a [complete independent review](../msg/rational-matching-resonance-review.md), including every exceptional parameter, the scalar injectivity equivalence, and the physical boundary example. This adds no generic RC parameter.

## 69. Cubic Laughlin exactness at the first incoming degree

For every odd integer $m\ge5$, put $V_m=\operatorname{Sym}^{2m}\mathbb C^2$ and let $C_m\in\Lambda^3V_m$ have alternant $\Delta_3^m$. Then

\[
\boxed{\ker(C_m\wedge-:\Lambda^3V_m\longrightarrow\Lambda^6V_m)
=\mathbb C C_m,\qquad H_{C_m}^3=0.}
\]

The proof uses a new full-ring rational statement. For any $g\ne0$, set $w_{ij}=g/(x_i-x_j)^2$ and

\[
\begin{aligned}
I&=\partial_1\partial_2\partial_3+w_{12}\partial_3+w_{13}\partial_2+w_{23}\partial_1,\\
K_1&=w_{12}\partial_3\partial_1^2+w_{13}\partial_2\partial_1^2
+\frac{2w_{12}}{x_1-x_2}\partial_3\partial_1
+\frac{2w_{13}}{x_1-x_3}\partial_2\partial_1
+3w_{12}w_{13}\partial_1.
\end{aligned}
\]

Their common kernel in $\mathbb C[x_1,x_2,x_3,\Delta_3^{-1}]^{S_3}$ is exactly the constants. Translation invariance and grading reduce the proof to homogeneous vectors killed by $\sum_i\partial_i$. At a negative even pair valuation $r$, the leading equation makes the leading coefficient constant. Three further coefficients give $3g=(r-1)(r-2)$ and the incompatible relation $(r-4)(r+1)b=0$ with $b\ne0$. Regular homogeneous vectors are constant by divisibility at all three diagonals. Local nilpotence of translation then excludes a remaining degree-one preimage of a constant, proving the full rational statement without a rectangle hypothesis.

For the actual exterior map, write $\alpha=\Delta_3^mR$ and set $g=2m$. The paired coefficient of the six-variable shuffle gives $IR=0$. Its transverse coefficient of degrees $(3,1,1)$ gives $J_1R=0$, with the exact composition identity $6J_1=(\partial_1^2-3(w_{12}+w_{13}))\circ I+2K_1$. Every unbalanced assignment has a complete pair in the $C_m$ block and is divisible by a pair separation to power $m>3$, so it cannot contaminate either coefficient. Thus $K_1R=0$ and $R$ is constant. The surviving line is exactly the actual incoming image.

The [complete proof](../msg/laughlin-cubic-first-boundary-exactness.md), SHA-256 `5cebabdb4b0d465523aebec70875e3619cdcf00c106e547d4cdace9756ebcf36`, passed a [complete independent review](../msg/laughlin-cubic-first-boundary-review.md), covering the exact shuffle normalization, operator composition, every Laurent coefficient and remainder, and full rational translation descent. No new matrix experiment was used.

Together with result 67 this proves $H_{C_m}^k=0$ for $0\le k\le3$, uniformly in odd $m\ge5$. At $m=5,N=11$, duality recovers the already known invariant window witness. Higher degrees remain uncontrolled here: the accepted invariant-cubic obstruction already forces $H_{C_9}^{7},H_{C_9}^{12}\ne0$ at $N=19$, outside its window. Thus the explicit family is not a uniform GCW construction. Full generic cubic RC was already known, and no generic RC coverage is added.

## 70. Uniform Laughlin exactness at the first incoming degree

For every odd $q\ge3$ and every odd integer $m\ge7$ that is not of the form $c(c+1)/2$ with integer $c\ge1$, let $V=\operatorname{Sym}^{m(q-1)}\mathbb C^2$ and let $C_m\in\Lambda^qV$ have alternant $\Delta_q^m$. Then

\[
\boxed{\ker(C_m\wedge-:\Lambda^qV\longrightarrow\Lambda^{2q}V)
=\mathbb C C_m,\qquad H_{C_m}^q=0.}
\]

Together with result 67, this gives $H_{C_m}^k=0$ for every $0\le k\le q$. The right side of the kernel equality is the complete incoming image from degree zero. The exclusion of triangular $m$ and of $m=5$ describes the proof's range, not a failure claim; result 69 separately covers all odd $m\ge5$ when $q=3$.

The proof establishes a rational operator theorem in every odd number of variables. Let $I_S(g)$ be the normal-ordered matching operator with pair coefficient $g/(x_i-x_j)^2$, let $w_{ij}=g/(x_i-x_j)^2$, and define

\[
\begin{aligned}
K_i={}&\sum_{j\ne i}w_{ij}\left(\partial_i^2+
\frac{2}{x_i-x_j}\partial_i\right)I_{[n]\setminus\{i,j\}}(g)\\
&+3\sum_{j<k,\ j,k\ne i}w_{ij}w_{ik}\partial_i
I_{[n]\setminus\{i,j,k\}}(g)\\
&+3\sum_{j<k<l,\ j,k,l\ne i}w_{ij}w_{ik}w_{il}
I_{[n]\setminus\{i,j,k,l\}}(g).
\end{aligned}
\]

For $g\notin\{0,10\}\cup\{c(c+1):c\ge1\text{ an integer}\}$, the common kernel of $I_{[n]}(g)$ and all $K_i$ in $\mathscr R_n$ is exactly the constants. There is no degree bound, rectangle, finite-dimensionality, or raising-stability premise.

At a pair diagonal, nonresonance makes the leading coefficient satisfy the same common-kernel equations in $n-2$ variables. Expanding the pair center at infinity retains only the allowed remaining poles. Induction, followed by translation invariance, makes that leading coefficient constant. For a negative even valuation $r$, the next matching and transverse coefficients force $3g=(r-1)(r-2)$ and $(r^2-1)(r^2-16)=0$, leaving only $r=-4,g=10$, which is excluded. Regular homogeneous vectors are constant by all-pair divisibility. Locally nilpotent translation then proves the assertion for the entire rational ring.

In the actual $2q$-variable exterior shuffle, coefficients linear in every pair separation and cubic in one separation give the two operator families, with their exact nonzero shuffle factor. Since $m\ge5$, unbalanced assignments contain a pair separation to power at least five and do not contribute. The composition identity $6J_i=(\partial_i^2-3\sum_{j\ne i}w_{ij})\circ I_{[q]}+2K_i$ gives the common-kernel equations at $g=2m$. Thus the normalized source is constant and the actual kernel is precisely the incoming line.

The [complete proof](../msg/laughlin-uniform-first-boundary-exactness.md), SHA-256 `de3e1d1c3e469e8f11082cc9b3551f4881d5736cec7b3cb4a2ae71c059507cd2`, passed a [complete independent review](../msg/laughlin-uniform-first-boundary-review.md) without correction. The whole review and its independent component check cover the operator identity, all pole coefficients, parameter exclusions, full rational-ring induction, and literal exterior shuffle. No matrix experiment was used.

This is a uniform explicit-family theorem at physical degree $q$. It does not control all lower-window degrees as $N$ grows, add a full generic RC parameter, or remove the known failure of the invariant cubic family at $N=19$. The original all-order, all-dimension RC objective remains unresolved.

## 71. Faithful diagonal jet for higher Laughlin cycles

Let $q\ge3$ be odd, let $m\ge5$ be odd and nontriangular, and fix $C=\Delta_q^m$. Embed its original polynomial orbitals into $V_D=\mathbb C[z]_{\le D}$, where $D\ge m(q-1)$, and put $N=D+1$. For every $q<p\le N$, define the polynomial-valued first jet

\[
j_t=\iota_{\mathrm{ev}'_t}\iota_{\mathrm{ev}_t}:
\Lambda^pV_D\longrightarrow
\mathcal J_p:=\Lambda^{p-2}V_D\otimes\mathbb C[t]_{\le2D-2}.
\]

Then

\[
\boxed{\ker(C\wedge-:\Lambda^pV_D\to\Lambda^{p+q}V_D)
\cap\ker j=0.}
\]

In the alternating-polynomial realization, $\ker j$ consists exactly of the forms divisible by $\Delta_p^3$. Hence the actual wedge map is injective on this clustering subspace and has the quantitative lower bound

\[
\operatorname{rank}(C\wedge-|_{\Lambda^pV_D})
\ge\binom{N-2p+2}{p},
\qquad q<p\le\left\lfloor\frac{N+2}{3}\right\rfloor.
\]

The subspace is zero beyond the displayed upper limit, so first-jet injectivity there is automatic on the entire source. In particular, the theorem does not give the missing full rank near $p=N/2$. The strict inequality $p>q$ is essential, since $C$ itself has zero first jet.

The matching input extends result 68 to the full rational field: for every characteristic-zero constant field $K$ and $g\notin\{c(c+1):c\ge0\text{ an integer}\}$, the even-variable operator $I_{2a}(g)$ is injective on $K(z_1,\ldots,z_{2a})$, without symmetry or pole restrictions. At a generic pair diagonal its leading coefficient is $(g-r(r-1))I_{2a-2}h$. Induction over arbitrary constant-field extensions, starting with $I_0=1$, proves injectivity.

For the exterior statement, a nonzero cycle with zero first jet would have an exact odd pair valuation $r\ge3$. Specialize the actual target to $q-1$ ordinary pairs, one triple, and the remaining free variables. The coefficient linear in each ordinary separation forces every pair to split. Only one $C$ slot remains, and putting it outside the triple would leave triple order at least $3r$ in the source. The surviving degree-$r$ triple coefficient is the nonzero polynomial $(c-b)^r-(c-a)^r+(b-a)^r$ times $I_{q-1}(2m)$ applied to the nonzero normalized source jet, with its exact shuffle factor. The rational-field theorem gives a contradiction. Slot counting removes any need to assume $r<m$, and no polynomial cutoff enters the proof.

All incoming terms are explicit. Put $c_t=\iota_{\mathrm{ev}_t}C$ and $c_t'=\iota_{\mathrm{ev}'_t}C$. Since $j_tC=0$, every $\beta\in\Lambda^{p-q}V_D$ satisfies

\[
j_t(C\wedge\beta)
=C\wedge j_t\beta+c_t\wedge\iota_{\mathrm{ev}'_t}\beta
-c_t'\wedge\iota_{\mathrm{ev}_t}\beta.
\]

If $\mathcal B_p^{\rm jet}$ is the image of this full map, the proved faithfulness gives an injection $H_C^p\hookrightarrow\mathcal J_p/\mathcal B_p^{\rm jet}$. At $p=q+1$, writing $f(U,t)=C(U,t)$, an actual cycle is a boundary precisely when its normalized first jet is

\[
\frac{j_t\alpha(U)}{f(U,t)}
=\left(\partial_t-m\sum_{u_i\in U}\frac1{t-u_i}\right)v(t)
\quad\text{for one }v\in\mathbb C[t]_{\le D}.
\]

The [complete proof](../msg/laughlin-higher-degree-first-jet-quotient.md), SHA-256 `f51bbeea89c179ef3f08c6daaa0fb61458117df2da8dec4e8727e769aae5df63`, passed a [complete independent review](../msg/laughlin-higher-degree-first-jet-review.md), including every coupled degree-$(q+1)$ equation, both surviving shuffle occupancies, the cardinal incoming formula, and the triple-row normalization. Root read the entire source and review. No matrix trial or certificate replay was used.

Equality of the actual cycle-jet image with the incoming jet image remains unproved. Thus this theorem identifies higher cycles faithfully and retains their true boundary quotient; it does not prove their vanishing, add a full generic RC parameter, or remove the known invariant-cubic failure at $N=19$. The full fixed RC objective remains unresolved.

## 72. Simple cross-pole bound for the next Laughlin boundary

Let $q\ge3$ be odd, let $m\ge9$ be odd and nontriangular, and fix $C=\Delta_q^m$. For every actual degree-$(q+1)$ cycle $\alpha$ in a polynomial cutoff containing $C$, put $U=(u_1,\ldots,u_{q-1})$ and use the first jet from result 71. Then

\[
\boxed{\prod_{i=1}^{q-1}(t-u_i)^{m-1}\mid j_t\alpha(U).}
\]

Consequently $F_\alpha(U,t)=j_t\alpha(U)/C(U,t)$ has at most simple poles along $t=u_i$. The proof uses no separate-degree bound. It does not establish divisibility of the numerator by $\Delta_{q-1}(U)^m$.

The complete paired shuffle retains both the balanced assignments and the assignments omitting one pair from $C$. Colliding two pair centers first proves actual total triple order at least five. An adjacent recurrence then removes two consecutive orders from the first jet, including each possible odd order. Its interior elimination coefficient is

\[
\frac{2\bigl((m+1)(k-4)(k-1)+8(m-5)\bigr)}{k+1}>0.
\]

At the first mixed row $k=m-3$, the balanced forcing must also be included. The resulting coefficient is $m(m-3)(m-5)(m-7)/12\ne0$. In both steps, two gauged odd matching equations close to an even matching equation on the full rational field, forcing the relevant germ to vanish. This proves the exponent $m-1$ without setting the mixed forcing to zero. Higher total triple order does not follow in general, because a factor $\Delta_3^3$ can be invisible to the first normal jet.

The [base triple-germ proof](../msg/laughlin-next-boundary-triple-germ-contributor.md), SHA-256 `7f93170c2b69ff75875993e27177013ee3875a55860a0f141dd4a852b0a5bb9c`, and [complete recurrence and mixed endpoint](../msg/laughlin-next-boundary-simple-pole-contributor.md), SHA-256 `f2247e4fa3b3c31265369e79a18f8019aadb5ed7095f6bd31ce6def52fb544e1`, passed a [fresh whole-source review](../msg/laughlin-next-boundary-simple-pole-review.md). Root read both complete derivations and the review. The restrictions at $m=5,7$ are restrictions of this proof, not asserted failures of the bound.

A separate [physical-lift theorem](../msg/laughlin-next-boundary-image.md), SHA-256 `4c37796c59c11ed50eccaf27f1b8433667f1dad6f1866fd9637e03de4b3aba45`, passed its own [complete independent review](../msg/laughlin-next-boundary-image-review.md). For odd $m\ge5$, set $k=q-1$, $d=mk$, $T=(m+1)k-2$, and $Q=\prod_i(t-u_i)$. Every jet

\[
\Delta_k(U)^mQ^{m-1}G(U,t),\qquad
G\text{ symmetric in }U,\quad \deg_{u_i}G\le1,\quad\deg_tG\le T,
\]

lifts to an actual source in $\Lambda^{q+1}\operatorname{Sym}^d\mathbb C^2$. Its residual space is $\operatorname{Sym}^k\mathbb C^2\otimes\operatorname{Sym}^T\mathbb C^2$. The incoming jets form the injective copy $G_v=Qv'-mQ'v$ of $\operatorname{Sym}^d\mathbb C^2$; the quotient has dimension $(m+1)k^2-2$. Thus even this stronger proposed divisibility and physical jet integrability do not imply the incoming-image condition. The lifted sources are not asserted to be cycles. Neither result proves next-boundary exactness or adds generic RC coverage.

## 73. Highest-source channel in the three-quasihole family

At $N=3q+1$, let $V=\operatorname{Sym}^{3q}\mathbb C^2$, with odd $q\ge3$. Let $L_q\cong\operatorname{Sym}^3\mathbb C^2$ be the specified discriminant-covariant component of the three-quasihole family, and let $M_q\cong\operatorname{Sym}^{A}\mathbb C^2$, $A=q(2q+1)$, be the unique highest irreducible component of $\Lambda^qV$. Then

\[
\boxed{\dim\ker(C\wedge-|_{M_q})\le3\quad\text{for every }0\ne C\in L_q.}
\]

This includes singular binary cubics. For the specified smooth cubic orbit at $q=3,5$, the restricted map is injective on the entire $22$- and $56$-dimensional component, respectively.

The proof relates an actual exterior coefficient condition to positive-coupling Dunkl operators. Writing $C_P=\Delta_q^3P$ and $w_0=v_0\wedge\cdots\wedge v_{q-1}$, it proves

\[
C_P\wedge w_0=0\quad\Longleftrightarrow\quad e_q(T_{\kappa=2})P=0.
\]

The surviving Slater coefficients are exactly Schur coefficients indexed by $(q^q)+\nu$. Their torus pairing is orthogonality to the ideal $e_qR$. A shared orthogonal Jack basis identifies the same orthogonal complement in the nondegenerate Dunkl Fischer pairing. The accepted full-ring ideal descent, with raising parameter three and coupling two, then shows that at least one actual channel is active. It also excludes a nonzero member of the full three-quasihole family annihilating all of $M_q$.

For a smooth cubic and $a\ge4$, the complete kernel table for an equivariant map out of $\operatorname{Sym}^3\otimes\operatorname{Sym}^a$ depends only on its active transvectant orders $S\subset\{0,1,2,3\}$:

| Active order | Fixed-cubic kernel dimension |
| --- | --- |
| None | $a+1$ |
| Order zero, or at least two orders | $0$ |
| Only order one | $1$ if $3\mid a$, otherwise $0$ |
| Only order two | $2$ if $a\equiv1\pmod3$, otherwise $1$ |
| Only order three | $3$ |

For an arbitrary nonzero cubic, any active order gives a differential equation of order at most three at an ordinary point, proving the uniform bound. At $q=3$, a nonzero coefficient activates the Cartan channel. At $q=5$ that channel is absent, but a separate nonzero coefficient activates order one, and $3\nmid55$ gives injection.

The [complete channel source](../msg/three-quasihole-middle-channel.md), SHA-256 `5b7d8609c93778fe56f8cb9c8a7406b92de26631e7e0536231d106b6010b62f3`, and [smooth-cubic criterion](../msg/smooth-cubic-channel-injectivity.md), SHA-256 `9885bc2f318439c50427cb82bd7bbee7fcc733a3a37211f6e80e81fb2415d8e7`, passed a [fresh complete review](../msg/three-quasihole-middle-channel-review.md). The two finite coefficients had already been independently evaluated by two methods and were not replayed in that review. Root read both proofs and the review. The actual incoming line $\mathbb CC\subset L_q$ is disjoint from $M_q$. The other source components remain uncontrolled; this is neither full middle exactness nor a new generic RC case.

## 74. Even Laughlin square and the complete order-six power map

Let $r\ge2$ be even, put $W=\operatorname{Sym}^{3r-3}\mathbb C^2$, and let $A=\Delta_r^3\in\Lambda^rW$. If $R_{t,s}$ denotes the symmetric sum over ordered partitions into $t$ blocks of size $s$, with each summand the product of the squared block Vandermondes, then

\[
\boxed{A^2=c_r\Delta_{2r}R_{4,r/2},\qquad c_r\ne0.}
\]

An elementary cluster lemma proves the identity: the symmetric polynomials in $ts$ variables, separately bounded by degree $2(s-1)$ and vanishing whenever $t+1$ variables coincide, form the line spanned by $R_{t,s}$. Restriction to $t$ equal variables is injective by a degree count, and its forced quadratic divisor reduces the assertion to $s-1$. The actual shuffle $A^2$ has order at least twelve at five coincident variables; division by the full Vandermonde removes ten orders. The accepted nonzero-square theorem supplies the nonzero scalar.

Write $r=2a+2$, so $\dim W=6a+4$. The critical square map is

\[
A^2\wedge-:\Lambda^aW\longrightarrow\Lambda^{5a+4}W.
\]

It is an isomorphism on the unique highest irreducible source component, for every $a\ge0$. The rectangular Schur coefficient of $R_{4,a+1}$ is a strictly positive unitary-torus integral: after centering, all four squared block Vandermondes become a positive product of absolute squares. This gives a nonzero pairing of the two extreme source wedges. The same coefficient proves that the hole-dual form $*A^2$ is not divisible by $\Delta_{2a}^3$ when $a\ge2$.

At $r=6$, the full critical map is an isomorphism:

\[
\boxed{(\Delta_6^3)^2\wedge-:
\Lambda^2\operatorname{Sym}^{15}\mathbb C^2
\xrightarrow{\sim}
\Lambda^{14}\operatorname{Sym}^{15}\mathbb C^2.}
\]

The source is a multiplicity-free sum of eight irreducibles of weights $28,24,\ldots,0$. Two fivefold target clusters and four free coordinates give a necessary linear functional of the actual shuffle, reduced to an eight-variable hafnian. Its double-residue coefficient satisfies

\[
\mathcal L((v-u)^e)=\frac1{24}e(e-2)(e-4)(e-6)(e-11)(e-13)(e-15)(e-17).
\]

It detects four irreducibles; explicit descendants in the other four have nonzero values $3027024$, $1330560$, $476280$, and $120960$. Since the actual kernel is $SL_2$-stable, these eight detections prove that it is zero. Lower source degrees and duality give every square map maximal rank. The accepted first-power theorem and the vanishing target for powers at least three then prove maximal rank for every power of this order-six form.

The [uniform square proof](../msg/even-laughlin-square-critical.md), SHA-256 `198b8bb399ae2bb25500f480166cf1492e1865644242cd3338615885337a9be1`, and [complete order-six proof](../msg/even-laughlin-square-r6-confluence.md), SHA-256 `eb8db7dfe6f77b07aee7150820da7bc59cfca10467b79ad19c14e3fe454e2a37`, passed a [fresh whole-package review](../msg/even-laughlin-square-review.md). The [exact coefficient checker](../work/square-r6-confluence/check_coefficient.py) was run by its author and independently by a contributor; the reviewer inspected its full coverage without another execution. Root read both proofs, the checker, and the review. For even $r\ge8$, the other critical square blocks remain unresolved. No odd-form jet-image equality or new generic RC parameter follows.

## 75. Common physical residue at the next Laughlin boundary

Let $q\ge3$ be odd, let $m\ge9$ be odd and nontriangular, put $d=m(q-1)$ and $C=\Delta_q^m\in\Lambda^q\operatorname{Sym}^d\mathbb C^2$, and let $\alpha$ be an actual degree-$(q+1)$ cycle. Suppose additionally that $\alpha$ has total order at least $m$ at every generic triple collision. Then there is one unique polynomial $v\in\mathbb C[t]_{\le d}$ such that

\[
\boxed{\operatorname*{Res}_{t=u_i}
\frac{j_t\alpha(U)}{C(U,t)}=-m\,v(u_i)
\quad\text{for every }i.}
\]

The triple-order hypothesis holds automatically at $m=9$. Thus this is an unconditional theorem for that exponent and every odd $q\ge3$. Subtracting the actual boundary $C\wedge v$ removes every distinguished-point pole from the normalized cycle jet.

The proof uses $q-2$ ordinary pairs and a five-point cluster in the literal target. At angular degree $2m$, the triple-order hypothesis and slot count force exactly two cluster points into $C$ and three into the source. Exterior multiplication by the nondegenerate angular two-form $(b-a)^m$ is injective on three-forms, including spectators. The leading and first transverse ordinary-pair coefficients therefore give the odd matching common-kernel equations on the normalized angular source. An even matching argument first removes its extra poles at ordinary-coordinate/cluster-center collisions. The accepted odd theorem then applies in its original diagonal-localized domain and makes this source independent of the ordinary variables.

Taking its first normal jet gives a single polynomial residue function $\lambda(s)$. Inversion in the physical rectangle gives $\lambda_{\iota\alpha}(s)=(-1)^{q(q-1)/2}s^d\lambda_\alpha(s^{-1})$, so $\deg\lambda\le d$ and $v=-\lambda/m$ is physical. At $m=9$, result 72 makes every angular component of degree below nine have zero first jet. Such an alternating component would be divisible by $\Delta_3^3$, of degree nine, and must vanish. This proves the required full triple order in that case. For $m\ge11$, lower angular terms divisible by $\Delta_3^3$ can remain invisible, so the additional hypothesis is retained.

The [complete source](../msg/laughlin-next-boundary-residue-contributor.md), SHA-256 `3c43a675890f61576304299c77401ee0fc28ea71d2810a8a77a155b0fa4bc01d`, passed a [fresh whole-source review](../msg/laughlin-next-boundary-residue-review.md), including all 23 equations, complete occupancies, exact operator domains, inversion signs and the unconditional exponent-nine implication. Root read the full source and review. The remaining normalized jet may be nonzero and may still have ordinary-coordinate poles. Neither next-boundary exactness nor new generic RC coverage follows.

## 76. Even Laughlin injection through its own degree

Let $r\ge2$ be even and $m\ge5$ odd and nontriangular. Put $W_0=\mathbb C[z]_{\le m(r-1)}$ and $A=\Delta_r^m\in\Lambda^rW_0$. For every finite-dimensional vector space $V$ containing $W_0$,

\[
\boxed{A\wedge-:\Lambda^kV\hookrightarrow\Lambda^{k+r}V
\quad\text{for every }0\le k\le r.}
\]

This gains one source degree over the earlier even-form theorem and permits arbitrary spectator directions. The range includes $m=5,7$; it makes no degree-$r$ claim for excluded triangular exponents, including $m=3$.

For $\beta$ of degree $r$ in a polynomial cutoff, pairing the $2r$ target coordinates gives exactly

\[
[\epsilon_1\cdots\epsilon_r](A\wedge\beta)(x_1+\epsilon_1,x_1-\epsilon_1,\ldots)
=2^r(-1)^{r(r-1)/2}\Delta_r(x)^{2m}
I_r(2m)\!\left(\frac{\beta(x)}{\Delta_r(x)^m}\right).
\]

Every nonbalanced assignment doubles a pair in $A$ and vanishes at the requested coefficient. Even rational-field injection forces $\beta=0$. Extending a nonzero source monomial propagates injection downward; splitting off the spectator exterior degree proves the arbitrary-enlargement statement.

The [complete source](../msg/even-laughlin-nontriangular-injection.md), SHA-256 `ba9b46985a2f895662569ed1ce8facfe8b1e5bc337933bbb340c031eaf617151`, passed a [fresh independent review](../msg/even-laughlin-nontriangular-injection-review.md). The review corrected one range omission in a separate odd-cycle application: the imported cross-factor cutoff is used only for $m\ge9$. The theorem above and its proof were unchanged. Root read the whole proof, corrected application and review.

For the odd-form problem, the top-orbital contraction of $\Delta_q^m$ is this even form with $r=q-1$, so it injects through degree $q-1$ on the entire original space. The actual two-orbital cycle equation also contains other source components; they cannot be dropped to infer an isolated even-form kernel equation. Result 77 supplies a separate cubic bridge, and result 80 proves the higher-order adjacent-coefficient Koszul statement for sufficiently large exponents. No odd-form exactness or generic RC parameter follows from this injection alone.

## 77. Cubic Laughlin exactness at the next incoming degree

For every odd nontriangular $m\ge13$, put $V=\operatorname{Sym}^{2m}\mathbb C^2$ and $C=\Delta_3^m\in\Lambda^3V$. Then

\[
\boxed{\ker(C\wedge-:\Lambda^4V\longrightarrow\Lambda^7V)
=C\wedge V,\qquad H_C^4=0.}
\]

Together with results 67 and 69, this gives $H_C^k=0$ for every $0\le k\le4$ in the stated range. The right side is the full actual incoming image.

The new algebraic input concerns any three-dimensional space $L\subset\Lambda^2W$ whose every nonzero member has skew rank at least fourteen:

\[
\ker\bigl(L\otimes\Lambda^2W\xrightarrow{\wedge}\Lambda^4W\bigr)
=\Lambda^2L.
\]

Here the right side consists of the Koszul relations $A\otimes B-B\otimes A$. A linear syzygy with three vector coefficients would place a nonzero member of $L$ in a rank-at-most-six subspace. For a quadratic syzygy, contraction by a covector and projection modulo its three contractions lower rank by at most six, so the linear argument forces pointwise contraction containment. An incidence count supplies six independent contractions at a generic pair of covectors; comparing their sum makes the containment coefficients constant. This puts every quadratic coefficient in $L$. The same linear argument excludes a symmetric quadratic relation, leaving exactly the Koszul kernel. Arbitrary spectator directions are permitted.

For odd $m\ge13$, the three coefficient bivectors

\[
A_j(u,v)=(v-u)^m[z^j](1-zu)^m(1-zv)^m,\qquad j=0,1,2,
\]

have minimum nonzero net rank exactly $m+1\ge14$. Their three adjacent anti-diagonals give triangular minors for every linear combination. Nonvanishing of the last anti-diagonal reduces to the impossible divisibility $2m-1\mid15$. This algebraic statement includes triangular $m$; nontriangularity enters the exterior theorem through its accepted jet inputs.

For an actual cycle, set $A(t)=\iota_{\mathrm{ev}_t}C$, $\delta(t)=j_t\alpha$, $\psi=\delta'$, and $\chi=\iota_{\mathrm{ev}_t''}\iota_{\mathrm{ev}_t'}\alpha$. A direct fractional-linear substitution identifies the net $A,A',A''$ with the coefficient net at every finite $t$. Result 72 makes the triple contraction of $\alpha$ vanish, and the full contracted cycle equation is

\[
A\wedge\chi-A'\wedge\psi+A''\wedge\delta=0.
\]

Its complete Koszul relation gives the same scalar $\mu$ in

\[
\delta=\lambda A+\mu A',\qquad
\delta'=\nu A+\mu A''.
\]

Differentiation forces $\lambda=-\mu'$, so $\delta=Av'-A'v$ with $v=-\mu$. A finite pole of $v$ would give an uncancelled higher pole in $Av'$, since $A(t)$ never vanishes. Thus $v$ is polynomial. If $\deg v>2m$, its leading term would exceed the physical jet bound $4m-2$, so $v\in V$. This is exactly the first jet of $C\wedge v$. Result 71 then kills the remaining cycle with zero jet, proving the full image equality.

The [complete proof](../msg/even-laughlin-three-coefficient-r2.md), SHA-256 `73d5829fcc526c13357e696a9e7062439274d8a119d0bc52f83b05c9758382e3`, passed a [fresh whole-source review](../msg/laughlin-cubic-next-boundary-review.md) without correction. The reviewer checked the full rank lemma, incidence, exact coefficient rank, spectator scope, contraction signs, shared scalar and physical cutoff, with an independent rank-component audit. Root read the complete frozen proof and review. No matrix experiment or certificate replay was used.

The rank formula holds at $m=9,11$, but it does not reach the sufficient threshold of this argument; no failure at those exponents is asserted. Result 80 supplies higher-order syzygy and later-degree exactness for sufficiently large exponents by a different construction. The moving central window and full RC remain unresolved. Generic cubic RC was already known, so this explicit-family exactness adds no generic RC dimension.

## 78. Collective exterior strength and bounded Koszul exactness

Fix an even exterior degree $r\ge2$, a tuple size $s\ge1$, and a coefficient cutoff $K\ge0$. The exterior strength of an $r$-form is the minimum number of products of two positive-degree exterior forms summing to it. For an ordered tuple $A=(A_1,\ldots,A_s)$, set

\[
\operatorname{cstr}(A)=\min_{0\ne c\in\mathbb C^s}
\operatorname{str}\!\left(\sum_i c_iA_i\right),\qquad\operatorname{str}(0)=0.
\]

Zero resulting combinations are allowed, so dependent tuples have collective strength zero. There is a finite threshold $S(r,s,K)$, independent of the ambient dimension, such that collective strength above this threshold implies exactness at the middle of

\[
\boxed{\Lambda^2\mathbb C^s\otimes\Lambda^{p-r}V
\xrightarrow{d_2}\mathbb C^s\otimes\Lambda^pV
\xrightarrow{d_1}\Lambda^{p+r}V,\qquad 0\le p\le K,}
\]

where $d_1(e_i\otimes\beta)=A_i\wedge\beta$ and $d_2((e_i\wedge e_j)\otimes\gamma)=e_i\otimes A_j\gamma-e_j\otimes A_i\gamma$. The assertion persists after any finite-dimensional spectator enlargement. In particular, $s=3,K=r$ gives the complete own-degree Koszul relation, including its shared scalar coefficients.

The proof constructs a target tuple on $sr(K+1)$ variables. Each generator is a sum of $K+1$ disjoint $r$-dimensional volumes, and the generators have disjoint supports. Blockwise $\mathfrak{sl}_2$ decomposition makes the first annihilator degree of each generator exactly $K+1$. Tensor Künneth then proves the required Koszul vanishing, with all internal degrees and spectators retained. A common linear specialization to this tuple gives exactness of the original tuple by scaling the quotient kernel and applying semicontinuity to the whole complex.

The common specialization follows from a tuple deduction of Bik–Danelon–Draisma–Eggermont, [Corollary 2.5.4 and Lemma 3.2.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9054888/). For the direct-sum functor $(\Lambda^r)^s$, every exceptional lower-functor image has a nonzero coefficient combination of uniformly bounded exterior strength. Degree-zero parameters and a single common map for the entire tuple are included in the deduction. Thus a sufficiently large collective strength excludes all exceptional images. No effective numerical threshold is extracted.

The [complete bridge](../msg/exterior-strength-koszul-bridge.md), SHA-256 `c27b35dec4820a7b6b8be0532baaab66cbc1fdd1aa3347f75b3da8f2853bc449`, and [tuple-universality deduction](../msg/exterior-collective-strength-universality.md), SHA-256 `dce41952575353f1c3a88c7b0939571cbaf96625c37474551ab012870cc0080b`, passed a [fresh whole-package review](../msg/exterior-strength-koszul-review.md) without correction. Root read both complete sources, the primary statements, and the review. No matrix experiment or certificate replay was used. This theorem alone supplies neither a Laughlin strength estimate nor a new RC parameter.

## 79. Actual even coefficient net and the limit of partial criteria

For even $r\ge2$ and odd $m\ge3$, put $W=\mathbb C[u]_{\le m(r-1)+2}$ and

\[
A_j(U)=\Delta_r(U)^m[z^j]\prod_{a=1}^r(1-zu_a)^m,
\qquad j=0,1,2,\qquad L=\operatorname{span}\{A_0,A_1,A_2\}.
\]

On every finite-dimensional enlargement of $W$, each nonzero member of $L$ wedges injectively through source degree $r-1$, and through degree $r$ if $m$ is nontriangular. When $r\ge4$, there are no nonzero linear-coefficient relations among the three generators. For every even $r\ge2$ and every odd $m\ge3$,

\[
\boxed{\operatorname{Sym}^2L\hookrightarrow\Lambda^{2r}W.}
\]

The translation derivation satisfies $EA_0=0$, $EA_1=-mrA_0$, and $EA_2=-(mr-1)A_1$. Consequently every nonzero net member degenerates projectively to $A_0$, transferring the accepted injection bounds by rank semicontinuity. A linear relation would place an independent net member in the exterior ideal of at most three vectors, contradicting that injection. For quadratic products, total degree separates all but $A_0A_2$ and $A_1^2$. Contraction at the top orbital kills the latter but sends the former to a nonzero scalar multiple of $A_0\Delta_{r-1}^m$. Translation then proves nonvanishing of every remaining product. No nontriangular hypothesis enters this quadratic assertion.

Thus a relation $A_0\chi-A_1\psi+A_2\delta=0$ whose coefficients already belong to $L$ has exactly the Koszul form

\[
(\chi,\psi,\delta)
=a(A_1,A_0,0)+b(A_2,0,-A_0)+c(0,A_2,A_1).
\]

The [complete actual-net proof](../msg/even-laughlin-net-quadratic-independence.md), SHA-256 `e650d4667a248380a7f4a55ada8bf7db2dd865baa4de359c99b353e97cdc54d3`, passed a [fresh whole-source review](../msg/even-laughlin-net-whole-review.md) without correction. Root read the full proof and review. The assertion does not establish membership in $L$ for arbitrary degree-$r$ relation coefficients.

That distinction is necessary in general. For every even $r\ge4$, three-generator examples have arbitrarily long prescribed collective injection and no linear coefficient syzygies, yet possess a non-Koszul own-degree relation. A quartic refinement also has all six scalar quadratic products independent. In that refinement, take disjoint two-planes with volumes $\omega_a$, distinct nodes $t_a$, $B=\sum_a\omega_a$, $\Omega_i=\sum_a t_a^i\omega_a$, and $A_i=B\Omega_i$ for $i=0,1,2$. Symplectic Lefschetz and quadratic interpolation prove the three positive properties. The relation $(\Omega_1\theta,-B\theta,0)$, with $\theta$ occupying one vector in each of two different blocks, has a coefficient outside the generator span and is not Koszul. Increasing the number of blocks makes the injection cutoff arbitrarily large. Every nonzero net member has strength one.

The [complete obstruction](../msg/even-form-veronese-syzygy-obstruction.md), SHA-256 `cbd82a8fb60194865af98b789570371da17e02ee9202c1017ef60c32a6b23013`, passed a [fresh whole-source review](../msg/even-form-veronese-syzygy-obstruction-review.md), including arbitrary spectators and the quartic refinement. Root read both complete files. These examples disprove the sufficiency of the three partial properties, not exactness of the actual Laughlin net or generic RC. No parameter range is added by result 79.

## 80. Common Laughlin quotient and bounded-degree exactness

Fix $r\ge2$, $J\ge0$, and $t\ge1$, and let

\[
V_{m,J}=\mathbb C[u]_{\le m(r-1)+J},\qquad
A_j(U)=\Delta_r(U)^m[z^j]\prod_{a=1}^r(1-zu_a)^m,
\quad 0\le j\le J.
\]

For every sufficiently large odd $m$, there is one surjective linear map

\[
\boxed{\phi_m:V_{m,J}\longrightarrow
\bigoplus_{j=0}^J\bigoplus_{b=1}^t U_{j,b},\qquad
(\Lambda^r\phi_m)(A_j)=\sum_{b=1}^t\operatorname{vol}_{j,b},}
\]

where all $U_{j,b}$ are disjoint $r$-dimensional spaces. The map is an explicit coordinate projection followed by one scalar normalization per block. The threshold depends only on $r,J,t$. This is a common exterior quotient of the actual tuple; no strength hypothesis or abstract universality theorem is needed.

To construct it, select each block's orbitals near $0,m,\ldots,(r-1)m$, with fixed integer offsets summing to its color $j$. Distinct powers of an integer base make every unintended $r$-subset have the wrong total degree, including subsets using multiple orbitals from one band. The coefficient of an intended block is a polynomial in $m$. If its positive proper offset prefixes are $P_1,\ldots,P_{r-1}$, the unique highest-degree contribution transfers only between neighboring variables and places all $j$ coefficient-factor units in the last variable. Its leading coefficient is

\[
\frac{(-1)^{j+\sum_aP_a}}{j!\prod_aP_a!}\ne0.
\]

All finitely many intended coefficients are consequently nonzero for every sufficiently large odd $m$. Their disjoint supports permit all normalizations within one map.

The quotient gives three consequences. First, for every fixed target dimension $n$, the tuple is eventually universal under common linear maps: every ordered tuple in $(\Lambda^r\mathbb C^n)^{J+1}$ is its image. For $n\ge r$, take $t=\binom nr$ and map the block volumes to the basis-volume terms of each requested target form; when $n<r$, every target form is zero. The threshold is independent of the target coefficients.

Second, for even $r$, fix any coefficient cutoff $K$. For every sufficiently large odd $m$, the actual first Koszul homology of $(A_0,\ldots,A_J)$ vanishes through coefficient degree $K$, including after arbitrary finite-dimensional spectator enlargement. This is the complete middle exactness in result 78, with $s=J+1$ and arbitrary exterior coefficients. In particular, $J=2,K=r$ settles the own-degree three-coefficient relation for every fixed even $r$ and all sufficiently large odd exponents, including triangular exponents.

Third, for odd $q\ge3$, put $V_m=\mathbb C[u]_{\le m(q-1)}$ and $C_m=\Delta_q^m$. For each fixed physical cutoff $K$ and every sufficiently large odd $m$,

\[
\boxed{H_{C_m}^p=0\qquad(0\le p\le K).}
\]

The same threshold works after any finite-dimensional spectator enlargement. There is no nontriangular restriction. On one odd-volume block, the differential pairs degree zero with the top volume and leaves cohomology in degrees $1,\ldots,q-1$. Taking $t=K+1$ disjoint blocks makes the minimum cohomology degree $t$. The even Koszul argument uses the analogous block injection and tensor Künneth calculation. In both cases, splitting the quotient and scaling its kernel to zero transfers the spectator-stable target exactness by semicontinuity of the whole complex. Both incoming and outgoing differential ranks are retained, so the odd statement is actual cohomology vanishing even for $p\ge q$.

The [complete quotient proof](../msg/laughlin-common-block-quotient.md), SHA-256 `b836cd23d5f8bd787204f17d3b9dd2cd0ab77842d912ac32b2f0eb0dbb20fb4a`, passed a [fresh whole-source review](../msg/laughlin-common-block-quotient-review.md) without correction. Root read the entire source and review. The review checked all mixed subsets, the unique leading coefficient, one common normalization, target universality, both complexes, spectators, and the exact quantifiers. No numerical rank experiment or certificate replay was used.

A separate quantitative result proves actual collective-strength growth. For $J=2$, every $r\ge2$, every $n\ge2$, and odd

\[
m\ge36r(r-1)(n^{r-1}-1)^2,
\qquad
\boxed{\operatorname{cstr}(A_0,A_1,A_2)
\ge\left\lceil\frac{n}{\binom r{\lfloor r/2\rfloor}}\right\rceil.}
\]

Independent tensor-leg selections isolate an $n$-diagonal for every nonzero coefficient combination. An adjacent-flow term dominates the total absolute remainder when $m\ge8LS^2$, where $L$ is the number of nonadjacent transfer edges and $S$ bounds the offset prefixes. This proves all diagonal entries nonzero. Naslund's [diagonal partition-rank theorem, Lemma 11](https://arxiv.org/pdf/1701.04475), and the exterior shuffle formula then give the displayed bound. The tensor-leg maps in this estimate are not asserted to be one common exterior map. Thus collective strength grows at least as $\Omega_r(m^{1/(2r-2)})$; the abstract threshold in result 78 remains unevaluated.

The [complete quantitative source](../msg/laughlin-quantitative-collective-strength.md), SHA-256 `36ab5e1edc52a7e848bce1870a4354a9c885f6aff84042a7863115ca5123a349`, passed its own [fresh complete review](../msg/laughlin-quantitative-strength-review.md). Root read the proof, the primary partition-rank statement and proof, and the review. The latter also verifies an explicit exponential threshold for the first quotient construction. Result 81 improves that threshold to polynomial growth in the cutoff. These explicit-family results do not establish the moving central window or add a completed generic RC parameter.

## 81. Effective growing Laughlin vanishing range

For odd $q\ge3$, define

\[
D_q=4(q-1)(q-2)(q+1)^{2q-2},\qquad
V_m=\mathbb C[u]_{\le m(q-1)},\qquad C_m=\Delta_q^m.
\]

For every integer $t\ge1$ and every positive odd $m$,

\[
\boxed{m\ge D_qt^{2q-2}
\quad\Longrightarrow\quad H_{C_m}^p=0
\quad\text{for every integer }0\le p<t.}
\]

The conclusion holds after arbitrary finite-dimensional spectator enlargement and includes the full actual incoming image. No nontriangular condition is required. In particular, for odd $m\ge D_q$ it controls every degree

\[
0\le p\le
\left\lfloor(m/D_q)^{1/(2q-2)}\right\rfloor-1.
\]

The proof improves the orbital selection in result 80. A fixed set of integer weights for the bands first forces any degree-compatible $r$-subset to contain exactly one orbital per band. A second positional encoding then forces all of those orbitals to have the same block label and the required color. This excludes every mixed subset while keeping the largest offset prefix polynomial in the number of blocks.

More precisely, for the coefficient tuple of order $r\ge2$, colors $0\le j\le J$, and $t$ blocks per color, put

\[
B=(J+1)t,\qquad
C_r=\sum_{i=0}^{r-2}(r+1)^i,\qquad
S_0=(J+1)(B^{r-1}-1),
\]
\[
S=\bigl(rS_0+(r+1)J+1\bigr)C_r+S_0.
\]

The common block quotient exists for every odd $m\ge4r(r-1)S^2$. The actual coefficient domination estimate from result 80 makes every retained block coefficient nonzero; the same inequality also enforces the strict orbital-separation and physical-cutoff bounds. Since $S=O_{r,J}(t^{r-1})$, this is a polynomial threshold. For even $r$, taking $t=K+1$ gives complete first Koszul exactness through coefficient degree $K$ with this explicit bound.

For odd order, use $r=q,J=0$. Then $S\le(q+1)^{q-1}t^{q-1}$, and applying coefficient domination directly to $\Delta_q^m$ requires only $m\ge4(q-1)(q-2)S^2$. This gives the displayed $D_q$. The common quotient to $t$ odd volumes and the spectator-stable whole-complex degeneration of result 80 prove the cohomology assertion. The cutoff $p<t$ gives exactly the stated integer floor.

The [complete efficient construction](../msg/laughlin-efficient-common-quotient.md), SHA-256 `3505a9c992635a8c0f321a1b4624e0211fb7dc23be1c6ed62bc06f45894a616d`, passed a [fresh whole-source review](../msg/laughlin-efficient-common-quotient-review.md) without correction. The reviewer read both complete dependencies and checked all mixed subsets, both digit arguments, the cases $B=1,J=0,r=2$, every constant, normalization, actual incoming maps, spectators, and the floor. Root read the whole proof and review. No computation, rank scan, or certificate replay was used.

This is a growing vanishing range for the explicit Laughlin family. For fixed $q$ it has order $m^{1/(2q-2)}$, while $\dim V_m=m(q-1)+1$ grows linearly. The central concentration window and full generic RC remain unresolved; accepted generic parameter coverage is unchanged.

## 82. Actual coordinate filling and a stable partition length bound

Let $q\ge3$ be odd, $s\ge q+1$, and $d\ge0$. For the stable Veronese homology $\mathcal K^{(q)}_{d,s}$ of result 3, every surviving partition satisfies

\[
\boxed{\ell(\mu)\le d+q-s+1.}
\]

A nonpositive right side forces zero homology. The bound holds in every coefficient degree and for every multiplicity, before imposing a finite-dimensional width cutoff.

The proof splits the actual transposed complex along one coordinate $E=\mathbb Ce\oplus U$. At fixed $e$-weight $w$, the terms containing $e$ in the exterior factor form a subcomplex; the terms without it form the quotient. At chain index $d$, their row homologies are, up to fixed symmetric tensor factors, $\widetilde{\mathcal K}^{(q)}_{d-w+1,s-1}(U)$ and $\widetilde{\mathcal K}^{(q)}_{d-w,s}(U)$. The cross-row map is retained in the short exact sequence. The primary vanishing theorem for uniform matching complexes gives $\mathcal K^{(q)}_{b,t}=0$ when $t\ge q+b$. The resulting long exact sequence kills every coordinate weight $w\ge d+q-s+2$. Highest weights and stable transposition then give the displayed length bound.

At the maximal weight $d+1$, there is an explicit right inverse. All coefficient factors have the form $e\wedge a$, and the exterior factor already contains $e$. An incoming factor from $\Lambda^qU$ is the only surviving omission; exterior comultiplication splits off that factor and fills the entire weight space. Thus the proof uses actual boundaries rather than a dimension comparison.

At the first physical boundary $N=3q+1$, $p=q$, the stable excess is $s=2q+1$. Combining the accepted exact-width reduction with this theorem leaves only possible shapes

\[
\boxed{\mu=(3q+1,\nu),\quad |\nu|=q(d-1),\quad
\ell(\mu)\le d-q,\quad \ell(\nu)\le d-q-1,\quad \nu_1>q.}
\]

In particular the entire previously identified zero-correction family $(s+q,q^{d-2},q-1,1)$, including every chain multiplicity, consists of upper boundaries. The rectangular tail $(q^{d-1})$ is also excluded. The other shapes satisfying the displayed constraints remain uncontrolled.

The [complete proof](../msg/veronese-extremal-coordinate-filling.md), SHA-256 `3b6bf51d0735aea8b6af513ab71265313fddbc33bfaae3d93b0b16c16be853ee`, passed an uninvolved [whole-source review](../msg/veronese-extremal-coordinate-filling-review.md), SHA-256 `12958b08621f43a77fc8293e0568ed800292c9ce72c784b18c865539096040f1`. Root read the complete proof and review, and directly checked [Raicu, Theorem 2.2 and its proof, pp. 1209–1210](https://ems.press/content/serial-article-files/32122?nt=1). The review verifies both actual row maps, every residual degree, the augmented case, all multiplicities, and the physical excess. No numerical rank experiment or certificate replay was used. This shape exclusion does not extend the accepted finite coefficient interval or prove any new generic RC parameter.

## 83. Cluster obstruction to literal-square contraction

Let $p\ge2$ be even, $m\ge3$ odd, $W=\mathbb C[u]_{\le m(p-1)}$, $n=\dim W$, and $A=\Delta_p^m\in\Lambda^pW$. Regard its literal square $F=A^2$ as a covariant $2p$-form on $E=W^*$. For a codimension-$c$ subspace $H\subset E$, of dimension $N\ge p$, let $T_{F|H}$ be its symmetric middle contraction on $\Lambda^pH$. If some $1\le d\le p$ satisfies

\[
d+c\le n,\qquad
m\left\lfloor\frac{(d-1)^2}{4}\right\rfloor>\binom d2+dc,
\]

then every such restriction satisfies

\[
\boxed{\operatorname{corank}T_{F|H}\ge\binom{N-d}{p-d}>0.}
\]

In the shuffle expression for $A^2$, clustering any $d$ slots forces the indicated minimum vanishing order, by distributing the slots between its two factors. The total order of any $d$ distinct evaluation derivatives through order $d+c-1$ is at most $\binom d2+dc$. Thus the whole $d$th exterior power of that osculating space annihilates $F$. Its intersection with every codimension-$c$ subspace contains a $d$-plane $D$; wedging its volume with $\Lambda^{p-d}(H/D)$ gives the explicit radical subspace and corank.

Taking $d=5$ proves that for even $p\ge6$, the full contraction at $m=3$ has corank at least $\binom{n-5}{p-5}$, and every hyperplane restriction at odd $m\ge5$ has corank at least $\binom{n-6}{p-5}$. In particular, the accepted $A=\Delta_6^3$ on sixteen orbitals has all ordinary power maps of maximal rank, but its literal degree-twelve square has middle contraction corank at least eleven on $\Lambda^6W^*$. The nonsingular contraction supplied by its ordinary square Lefschetz theorem instead concerns the degree-four top dual and source degree two. These are different maps.

The [complete obstruction](../msg/laughlin-square-contraction-obstruction.md), SHA-256 `0e3e252a3127b2123dae3b601570e1ba5d146bc33c650c32e5ed9b81b0cfcc32`, passed a fresh [whole-source review](../msg/laughlin-square-contraction-obstruction-review.md), SHA-256 `9a12d69d73c1f49bd67ee06340577234a65b69ae529340fe20dc4e63ebddea81`. Root read both complete files. The review checked the full contraction identity, all restrictions, exact radical dimension, accepted order-six premise, top-dual translation, and every limitation. No rank experiment or certificate replay was used.

This excludes the proposed literal-square hyperplane construction in the stated range. It leaves higher-codimension restrictions outside the inequality open, as well as unrestricted inverse forms and the uniform interior strong-seed problem. These special-family kernels do not refute generic RC or alter its accepted coverage.

## 84. Refined stable length bound and exact BCR range

For odd $q\ge3$, $d\ge0$, and $s\ge2q$, every stable constituent of $\mathcal K^{(q)}_{d,s}$ satisfies

\[
\boxed{\ell(\mu)\le d+q-s.}
\]

This improves result 82 by one throughout the stated range. Its larger-excess hypothesis matters; result 82 remains valid on its original range $s\ge q+1$.

The precise primary input is [Bruns–Conca–Römer, Corollary 3.7, p. 9](https://arxiv.org/pdf/0902.2431v2): $\mathcal K^{(q)}_{d,s}=0$ for $s\ge d+q$, and, in characteristic zero, also for $d\ge q$ and $s\ge d+q-1$. The latter homological-degree restriction cannot be omitted: the quadratic relations of the Veronese algebra give nonzero $\mathcal K^{(q)}_{1,q}$. The older width narratives abbreviate this restriction, whereas their original cutoff proof and review include it. Their accepted first-boundary range $d\le q+2$ and result 82 are unchanged.

In the actual two-row sequence of result 82, put $r=d-w$. For $w\ge d+q-s+1$, the row $\mathcal K_{r,s}$ vanishes ordinarily. The row $\mathcal K_{r+1,s-1}$ vanishes by the improved clause when $r+1\ge q$; otherwise $s-1\ge2q-1\ge r+1+q$ gives ordinary vanishing. The extremal weight $d+1$ and degree zero follow directly from wedge surjectivity. The long exact sequence kills each indicated coordinate weight, and highest weights give the displayed stable bound, including every multiplicity.

At the first boundary $N=3q+1$, $p=q$, the remaining possible obstruction shapes now satisfy

\[
\mu=(3q+1,\nu),\quad |\nu|=q(d-1),\quad
\ell(\mu)\le d-q-1,\quad \ell(\nu)\le d-q-2,
\quad q<\nu_1\le3q+1.
\]

The [complete refinement](../msg/veronese-bcr-range-refinement.md), SHA-256 `71fff27b091b57a502900ba3e1d2b5e11aa5dc377c60e3b77124b9c1762d46ac`, passed a fresh independent [whole-source review](../msg/veronese-bcr-range-refinement-review.md), SHA-256 `9dbabb8cc57f8b58e66dfb758c92dd4f0b5224d5859cc03debd2b28a38b439d9`. Root read the full source and review and directly inspected the primary corollary and proof. The earlier frozen sources remain intact; this result supplies the explicit scope clarification. No computation, rank scan, or certificate replay was used. The retained shapes remain unresolved, and generic RC coverage is unchanged.

## 85. Conditional septic27 concentration extension

Suppose one actual $C\in\Lambda^7\mathbb C^{27}$ has incoming rank $r_3(C)=2925$ and outgoing rank $r_{10}(C)=8433360$, equivalently $H_C^{10}=0$ on that incoming-rank locus. Then generic GCW and the fixed RC statement hold at

\[
\boxed{N=40,42,43,45.}
\]

Full-space open intersection with accepted GCW27 gives a strong coefficient $D$ of support $[11,16]$. Accepted depth inheritance supplies one rank-26 quadratic $L$ with both $L^2:H_D^{11}\hookrightarrow H_D^{15}$ and $L:H_D^{12}\hookrightarrow H_D^{14}$. The original invariant witness is not required to have these extra properties. Applying the already accepted auxiliary transfers to this same strong full-depth pair gives:

| Auxiliary dimension | Resulting dimension | Support |
| ---: | ---: | --- |
| 13 | 40 | $[17,23]$ |
| 15 | 42 | $[18,24]$ |
| 16 | 43 | $[18,25]$ |
| 18 | 45 | $[19,26]$ |

The fifteen-variable theorem is uniform in the old bottom and applies at eleven, supplying dimension 42. The eighteen-variable theorem retains the actual incoming boundary at relative degree seven; it establishes exactness there rather than outgoing injection. Each resulting interval is the integer closed GCW window, so the full-coefficient-space open and exact Euler indices give RC with its original zero-index clause.

The [complete conditional corollary](../msg/strong-septic27-concentration-corollary.md), SHA-256 `59cde85afcbeb9ca259840effc8acd1c3e609c1e246c47415b974fe9e0652f29`, passed a fresh [whole-source review](../msg/strong-septic27-concentration-corollary-review.md), SHA-256 `7bb8a2960ade31845d9ef78474f7d9736a796ca6991b5574e887cc9d5543dbd0`. The reviewer read all five complete direct premise pairs and the fixed baseline; root read the complete corollary and review. No certificate was replayed.

The septic27 critical premise is not accepted by this result. Its author calculation was stopped due resource limits after 74 completed determinant blocks; its generated banks and matrices were subsequently deleted at Owner's instruction. Spin 10 through 0 and complete independent reconstruction remain unfinished. Accordingly the accepted coverage at the start of this file remains unchanged. Once that premise is independently established, the conditional coverage would be every $7\le N\le43$, plus $45$, with first gap $44$. The transfer outputs have no proved reusable strongness or depth, and this implication does not license iteration or prove universal RC.
