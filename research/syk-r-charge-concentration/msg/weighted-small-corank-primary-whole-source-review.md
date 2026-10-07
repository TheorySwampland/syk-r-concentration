# Weighted small-corank whole-source review

Date: 2026-10-07. Reviewer: Lacia, `/root/primary_deformation_review`. Verdict: **PASS for the complete frozen source, with the linear coefficient-space interpretation of $Q$ stated below.**

The complete [weighted contributor source](weighted-small-corank-primary-contributor.md) was read and independently checked at SHA-256 `713375b9ea19dd16829fcbf1cec9b5c4db9dbb9dfd1d6041048ecca4c5256251`. This reviewer did not participate in its derivation, drafting, or contributor checks. The transferred-$t$ argument and monomial degeneration were checked independently, together with every other section. No numerical trial, matrix construction, certificate replay, frozen source edit, aggregate edit, or commit was performed. The Markdown style skill is applied.

The source proves qualitative separation by the full weighted coefficient family for every existing strong block with $r\le3$, and in its additional stated ranges for arbitrary $r$. Combined with an independently supplied corank-one endpoint, this gives an actual jointly injective primary pair. It supplies no such endpoint witness uniformly and no new RC range. These conclusions are separate from the finite cubic theorem reviewed in [the primary-deformation report](two-primary-deformation-and-weighted-endpoint-review.md).

## Coefficient-space precision

In the abstract incidence statement (8), $Q\subseteq\mathcal B^{q-2}$ must be a linear coefficient space or linear subspace. Its evaluation map then has a rank, and the coefficients annihilating a fixed class form a linear subspace of the claimed codimension. This is the interpretation already implicit in those expressions. It is not a theorem for an arbitrary nonlinear coefficient family based only on a rank of its linear span. Every application in the source uses $Q=\Lambda^{q-2}V$ or $Q=\mathcal B^{q-2}$ and satisfies this requirement. No mathematical conclusion or frozen source change is needed under this explicit interpretation.

The algebraically closed characteristic-zero field specified at the start is sufficient for the projective incidence argument. All classwise hypotheses are consequently hypotheses on geometric points, not only on rational classes of a nonclosed field.

## Strong cone and small endpoint

For $\delta=D+zA$, with $z$ on the left, multiplication is

$$
\delta(a+zb)=Da+z(Aa-Db).
$$

The incoming cone map is $A:H_D^{p-q}\to H_D^{p-1}$; the outgoing map is $A:H_D^p\to H_D^{p+q-1}$. The strong width $q-2$ makes all such degree-$(q-1)$ actions zero. Thus the short exact sequence (4), its endpoint identifications, and the good support band for every actual $A$ are valid. No canonical splitting in middle degrees is assumed.

At the bottom choose $Db=Aa$; the lift $a+zb$ is closed. Since $z^2=0$, $(zE)(a+zb)=zEa$ literally. The top endpoint injection is faithful, so this formula gives exactly the induced primary action, including all incoming quotients and independently of the choice of primitive.

In the next cone $\Gamma=\delta+xB$, the full degree-$\ell$ cokernel term vanishes because both $H_\delta^{\ell-q}$ and $H_\delta^{\ell-1}$ are zero. Thus $H_\Gamma^\ell$ is the actual kernel of the primary $B$. The source does not replace cohomology with chain-level kernels when $\ell\ge q$.

For a fixed kernel $K_B$ and linear coefficient space $Q$, each nonzero class gives an annihilator fiber of codimension at least $e_0$. Projectivizing $K_B$ gives total incidence dimension at most $\dim Q+\dim K_B-1-e_0<\dim Q$. Proper projective projection makes the bad image closed. Therefore an open nonempty set of actual $E$ restricts injectively to $K_B$. For a one-dimensional kernel this reduces exactly to separation of that line; for a zero kernel no extra coefficient is needed.

The accepted multivector theorem on $N=s-1$ exterior variables gives the pure exterior evaluation bound

$$
N-\ell-q+3=\ell-2r+3.
$$

It already applies to a subspace of the allowed weighted coefficients and requires no injectivity of $t$. Therefore source (10) is a valid quantitative sufficient condition. Joint primary injectivity makes the domain of the actual secondary-plus-odd obstruction zero in the exact two-variable criterion. Arbitrary actual odd coefficients, including zero, then work.

Restriction of the full coefficient tuple to the odd base is surjective. The strong support condition and the small endpoint inequality are open for the original finite polynomial complexes. If their separate opens are nonempty, their pullbacks intersect in the same irreducible affine coefficient space. This proves the conditional moving-base assertion while preserving both nonemptiness premises.

## Parity and literal radical

At $a=\ell-1$, the Frobenius relation is $2a+q=\nu$. Exactness below $\ell$ recursively forces outgoing rank $R_a=b_a-b_{a-q}+b_{a-2q}-\cdots$. The critical pairing has symmetry $(-1)^a$. Hence even $\ell$ requires even $R_a$. In particular $\ell=2$ has $R_1=N$, an odd positive dimension, and no strong block. This condition differs from the symmetry $(-1)^\ell$ of even-base primary pairings; neither parity statement is confused with the other or with a sufficient existence condition.

For the exact common-radical test, $T=\ell+q-2$ is complementary to $\ell$ under degree $\nu=2\ell+q-2$ cohomology duality. Therefore $[Ea]=0$ for every allowed $E$ is equivalent to $\operatorname{tr}(Eab)=0$ for every $E\in\mathcal B^{q-2}$ and every cycle $b\in Z$. The perfect chain pairing between $\mathcal B^{q-2}$ and $\mathcal B^{2\ell}$ makes this equivalent to $ab=0$ literally for every $b\in Z$.

A boundary times a cycle is literally zero: $(Dc)b=\pm c(Db)=0$. Thus changing cycle representatives does not alter their product in the chain algebra. In particular the common-radical criterion is valid with the complete incoming quotient $D\mathcal B^{\ell-q}$, even at large $\ell$. A product merely representing zero cohomology would not suffice; the source correctly requires a literal zero.

## Universal polynomial complex

For every allowed $j<r\le h+1$, $q-2j\ge3$. The translation coefficient

$$
\eta_i=\sum_{j<r}\frac{t^j\iota_iD_{q-2j}}{q-2j}
$$

has even total degree $q-1$ and exterior degree at least two. It is central, and $z_i\mapsto z_i\pm\eta_i$, fixing $\mathcal B$, are mutually inverse homogeneous algebra substitutions. Euler contraction gives $\sum_i e_i\eta_i=D$. Thus they conjugate the vector Koszul differential and the displayed perturbed differential.

The Koszul cohomology is $R_r\operatorname{vol}_V$. The substitution fixes $t$, each $t^j\operatorname{vol}_V$, and its total degree. Although it is not $S$-linear, every $\eta_i$ kills those representatives, so every original $z_i$ also acts by zero on the conjugated cohomology. The resulting graded $R_r$-module is exactly $R_r\operatorname{vol}_V$, in degrees $N+2j$.

Choose a normalized homogeneous contraction as graded vector spaces. Its homotopy has old weighted degree $-q$. Extending it $S$-linearly is sufficient. An insertion followed by a homotopy lowers old degree by $q-1>0$, so every perturbation series terminates uniformly on the bounded old algebra. The resulting equivalence is polynomial, not merely formal after completion.

The transferred differential term with $n$ vector insertions changes old degree by $q-n(q-1)$. The strong band allows the linear vector action and a quadratic term starting only at $T$; higher terms cannot fit the band. All differential entries have positive polynomial degree. A nonzero vector-socle class below $T$ is consequently a constant transferred cycle, and cannot be a boundary because every boundary lies in the polynomial maximal ideal times the free module. Its degree must be one of $N,N+2,\ldots,N+2r-2$. This proves (14).

## Transferred multiplication by $t$

Multiplication by $t$ is an actual even chain endomorphism of the polynomial complex. If $i_\omega,\pi_\omega$ are the perturbed chain maps, the composite $\pi_\omega\mu_t i_\omega$ induces its actual action under the transferred cohomology isomorphism. A term of polynomial degree $n$ has $n$ vector insertions and $n$ homotopies; its old-degree shift is

$$
2-n(q-1).
$$

This count does not require $t$ to commute with the selected homotopy. Nor must the transferred operator satisfy all multiplication identities strictly on chains; its induced action on cohomology agrees with the actual one, which is all the proof uses.

Let $u$ be a nonzero full-socle class of degree $p\le T-2$. As above it is a nonzero constant cohomology class of the transferred polynomial complex. The constant part of the transferred $t$ action is the ordinary induced $t$ action and kills $u$. For $n\ge1$ the output degree satisfies

$$
p+2-n(q-1)\le T-q+1=\ell-1,
$$

so every positive-polynomial term also vanishes. Hence the corresponding nonzero class in $R_r\operatorname{vol}_V$ is killed by $t$. Its $t$-socle is the single degree $N+2r-2=\nu$. But $p\le T-2<\nu$ when $U\ne0$ and hence $\ell\ge0$. This contradiction proves full-socle support in $\{T-1,T\}$. For $r=1$, multiplication by $t$ is zero, and the same statement remains valid because the whole one-dimensional polynomial cohomology has degree $\nu=N$.

If $\ell$ is even, $T-1$ is even whereas $N+2j$ is odd. Combining the two socle restrictions therefore puts the full socle in degree $T$. For any nonzero bottom class, choose a weighted basis monomial of maximal degree whose product with that class is nonzero. Its image is killed by $V$ and $t$, hence lies in degree $T$. The monomial has degree $T-\ell=q-2$, providing an actual detecting coefficient. This proves (17) without exchanging classwise separation for existence of one injective coefficient.

The positive restriction bound covers $\ell\ge2r-2$. At odd $\ell$ the only remaining socle degree below $T$ can be $T-1=N+2j$, where $j=r-(\ell+3)/2$. This is possible only in the stated smaller range. The parity and index arithmetic are consistent.

## Small degree and degeneration

For $\ell<0$ the bottom is zero and separation is vacuous. For $\ell=0$, the top algebra degree is $q-2$, so $D=0$ and the top monomial detects the scalar bottom. For $\ell=1$, the top degree is $q$; strongness forces the nonzero top multiplier $D=t^{r-1}\operatorname{vol}_V$ up to scalar. The bottom is $V$, and $N=q-2r+2\ge3$. Multiplication by $t^{r-1}\Lambda^{N-2}V$ on any nonzero vector has rank $N-1$ into the degree-$q-1$ group, with no target boundary. The case $\ell=2$ was excluded by parity.

At $\ell=3$, only $r\ge3$ remains outside the positive bound. Then $q\ge2r+1\ge7$ and $N=6+q-2r\ge7$. Since $\ell<q$, the bottom has no incoming boundary. Strongness gives injectivity of $D$ on $\mathcal B^1$, and Frobenius duality gives $\operatorname{codim}Z=N$ in $\mathcal B^3$.

If a nonzero $\alpha\in Z$ annihilated $Z$ literally, multiplication by $\alpha$ on $\mathcal B^3$ would have rank at most $N$. Scale $t$ and the exterior basis independently by a one-parameter torus with generic integer weights. After multiplying by a scalar power of the parameter, its unique initial monomial is a limit of scalar multiples of automorphic images of $\alpha$. For nonzero parameter the multiplication rank is unchanged; specialization cannot increase rank. No deformation of $D$, or preservation of its strongness during this auxiliary degeneration, is required.

A degree-three monomial is either a pure exterior triple or $tv$. In the first case its images from $\Lambda^3V$ and $tV$ have distinct powers of $t$ and total dimension $\binom{N-3}{3}+N-3>N$ for $N\ge7$. In the second case its image from $\Lambda^3V$ alone has dimension $\binom{N-1}{3}>N$. Both contradict the required upper bound, proving separation by the exact radical test.

For a general monomial $t^j\operatorname{vol}_I$ of weighted degree $\ell$, inputs with $t$ power $b$ survive exactly when $b+j<r$ and their exterior support avoids $I$. Different $b$ give different output powers of $t$. Thus the exact rank is the sum in (19), with binomial coefficients interpreted as zero outside their range. For $\ell<q$, strongness and duality give $\operatorname{codim}Z=\dim\mathcal B^{\ell-2}$. Strict domination by every allowed monomial rank is consequently a valid sufficient criterion. The source correctly does not assert that domination uniformly.

For $r\le3$, the positive bound covers $\ell\ge2r-2$, and the remaining nonnegative degrees are covered by the small-degree argument. The even-$\ell$ theorem handles all even bottoms for general $r$. The remaining unproved range is therefore exactly the listed possibility $r\ge4$, odd $5\le\ell\le2r-3$. This is an argument boundary, not a counterexample.

The example $q=5,r=2,N=3,D=t\operatorname{vol}_V$ has strong support $[1,4]$. Pure exterior cubic coefficients kill the bottom $V$, while the allowed family $tV$ separates it through $t\Lambda^2V$, with no incoming degree-four boundary. The example correctly separates a failure of pure exterior detection from a failure of the full weighted family.

## Dependency and scope

The unit entry, input guide, frozen baseline, and the complete bound sources and accepted reviews were read. Current source hashes were checked. The preceding main review records the complete cone, restriction, and finite-premise dependency chain; this review adds the entire weighted-polynomial chain and adjacent-primary comparison below.

| Source or review | SHA-256 | Used scope |
| --- | --- | --- |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Exact complete bottom obstruction |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` | Accepted weighted cone and open scope |
| `msg/multi-vector-restriction-and-cubic-twelve-repair.md` | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` | Evaluation rank bound |
| `msg/two-variable-kernel-fiber-and-restriction-review.md` | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` | Accepted restriction theorem |
| `msg/two-variable-weighted-socle.md` | `02c31612ae1332bfa9d5b1f8d47eeb8e1fd27bf956eb6992575e5fbb687302de` | Actual polynomial substitution and transfer |
| `msg/two-variable-weighted-socle-review.md` | `0b8a0038d1f5bd7affc39dc0de564b4083f240a9399589fce3455b6406fc5103` | Accepted polynomial method and its limits |
| `input/upstream/work/all-q-level-primary-critical.md` | `ad549f7f107770d1662d14f1ea5c55e03a79cf76f795dc1e02fc5b909e5b74cf` | Ordinary antecedent of the polynomial method |
| `input/upstream/work/all-q-level-primary-critical-independent-review.md` | `5dc96f4c1e9ab8a5147b97d5c010244a1b05cc86d2aebc17b454add082288fa0` | Its actual-principal-form scope |
| `input/upstream/work/adjacent-primary-dual-radical-reduction.md` | `509dedb2bd72adab26a480c656b726110927b30e92575db826028986f55a4d6f` | Prior Frobenius radical treatment; no imported rank premise |

The stronger socle and small-degree arguments are valid independently of the older wider-band threshold. Their consequence is separation of individual nonzero classes by a family of actual weighted coefficients. In the small-endpoint mechanism this can remove a one-dimensional primary kernel; it does not produce that kernel or an injective coefficient on the whole bottom. Strong odd existence and a sufficiently small one-extension endpoint remain independent premises. No uniform auxiliary induction or additional physical concentration parameter follows.

The fresh delegated reviewer `/root/primary_deformation_review/weighted_socle_review` independently checked the complete frozen source and saved [a whole-source audit](weighted-small-corank-primary-independent-audit.md). Its fresh child saved [a focused transfer audit](weighted-primary-transfer-focused-audit.md), limited to the universal polynomial and transferred-$t$ argument. Both returned PASS with the same scope distinctions; the whole-source audit also records the linear interpretation of $Q$. The present reviewer completed an independent check of every section before reading both reports in full. They corroborate this verdict and are not substitutes for the complete audit above.
