# Independent audit of weighted small-corank primary separation

Date: 2026-10-07. Reviewer: Lacia, `/root/primary_deformation_review/weighted_socle_review`. This is a whole-source analytic review of [the weighted contributor note](weighted-small-corank-primary-contributor.md), frozen at SHA-256 `713375b9ea19dd16829fcbf1cec9b5c4db9dbb9dfd1d6041048ecca4c5256251`. The reviewer did not participate in its derivation. The unit entry, input guide, fixed conjecture, complete contributor note, and all four sources directly listed by that note were read. The earlier ordinary level source was also read. No contributor review was used as evidence. The Markdown style skill is applied. No matrix trial, numerical rank computation, certificate replay, aggregate edit, source edit, or commit was performed.

## Finding

No substantive mathematical defect was found in the frozen source. Its strong-restriction identity, small-kernel incidence criterion, parity obstruction, literal common-radical criterion, transferred full-socle bound, small-degree improvement, and qualitative separation for every strong block with $r\le3$ pass this independent audit.

There is one interpretive qualification to the abstract incidence statement: $Q$ in formula (8) must be a finite-dimensional linear coefficient space, or a specified linear subspace of $\mathcal B^{q-2}$. This is implicit in its use of a linear-map rank, linear fibers, and $\dim Q$. Both actual applications, $Q=\Lambda^{q-2}V$ and $Q=\mathcal B^{q-2}$, satisfy that requirement. No change to the frozen source is needed for those applications.

The conclusion remains conditional. The note constructs neither a strong restriction nor a sufficiently small one-extension endpoint. Qualitative separation quantifies separately over each nonzero bottom class; it does not produce one injective coefficient on the whole bottom. No new physical concentration parameter or unrestricted auxiliary induction follows.

## Parameter and cone check

Write $q=2h+3$, $1\le r\le h+1$, $N=s-1=2k-1$, and $\ell=k-h+r-2$. The algebra

$$
\mathcal B=\mathbf k[t]/(t^r)\otimes\Lambda V
$$

has top degree

$$
\nu=N+2r-2=2\ell+q-2.
$$

Thus the strong interval $[\ell,T]$, with $T=\ell+q-2$, is self-dual. Characteristic zero supplies all divisions and alternating-form parity arguments; algebraic closure is available for the incidence and irreducibility statements. Every coefficient in the proof remains an actual weighted form.

For $\delta=D+zA$, direct multiplication with $z$ written on the left gives

$$
\delta(a+zb)=Da+z(Aa-Db).
$$

The incoming-aware long exact sequence therefore has exactly the terms shown in formula (3). Since $|A|=q-1$ exceeds the strong width $q-2$, its induced action on every old cohomology degree is zero. This proves the short exact sequence (4), with no splitting premise. At the lower endpoint $H_D^{\ell-1}=0$; at the upper endpoint $H_D^{\ell+q-1}=0$. The two identifications (5) are consequently canonical.

For $E\in\mathcal B^{q-2}$, multiplication by the actual even coefficient $zE$ on a lift $a+zb$ is literally $zEa$. This proves (6) independently of $A$ and any primitive. It is valid for all weighted components of $E$, including powers of $t$.

For the further one-variable extension $\Gamma=\delta+xB$, the cokernel term in degree $\ell$ has target $H_\delta^{\ell-1}=0$. Hence (7) identifies $H_\Gamma^\ell$ with the kernel of the primary action, including all original incoming boundaries. The source and target of this primary have equal dimension by even-base Frobenius duality, so calling this dimension its corank is consistent.

## Incidence and restriction check

Let $K=K_B$, and interpret $Q$ as a linear coefficient space. For each $[a]\in\mathbb P(K)$, the coefficient fiber defined by $Ea=0$ has codimension at least $e_0$. The bad incidence is closed in $\mathbb P(K)\times Q$, with dimension at most

$$
\dim Q+\dim K-1-e_0<\dim Q.
$$

Its image in $Q$ is closed because the first factor is projective, and is proper by the dimension estimate. Therefore some actual $E$ makes the two primary maps jointly injective. The $K=0$ and $\dim K=1$ boundary cases are handled correctly.

I independently checked the part of the complete multivector source used here. Quotienting by one vector drops a lower cohomology gap by at most one: the cone sequence forces the quotient groups below $\ell-1$ to vanish by repeated descent through multiplication of degree $q-1$. At a degree $j\le\ell+q-3$, both incoming sources for the wedge inclusions in degrees $j$ and $j+1$ vanish. The second injection makes remaining vector-annihilation conditions descend faithfully under iteration. Thus the simultaneous vector kernel identifies with the corresponding quotient cohomology, including boundaries.

It follows that a nonzero class in degree $j$ has vector annihilator of dimension at most $j$. If $e=N-\ell-q+3>0$, a bottom class admits a nonzero product of $q-3$ vectors, and its final vector image has dimension at least $e$. That image is contained in the pure exterior coefficient image of degree $q-2$. The contributor's substitution is correct:

$$
N-\ell-q+3=\ell-2r+3.
$$

This proves (9) and (10), without assuming $t$ injective. The general proof being used does not depend on the multivector source's separate cubic-nine endpoint premise or cubic-twelve application.

The full-space intersection argument also passes. Strongness of the restriction and the endpoint dimension inequality are open conditions on original finite polynomial complexes. Restriction maps are surjective linear maps. If each open is independently nonempty, their pullbacks meet in the irreducible full coefficient space. This supplies a common tuple only under both existence premises. With common primary kernel zero, the complete two-variable criterion applies for every actual odd coefficient because there is no remaining domain for its secondary obstruction. The secondary has not been discarded on a nonzero kernel.

## Parity and radical check

At $a=\ell-1$, strongness gives exactness in every lower degree. Recursive subtraction of incoming ranks gives precisely

$$
R_a=\sum_{j\ge0}(-1)^j\dim\mathcal B^{a-jq}.
$$

Since $2a+q=\nu$, the central map is square under Frobenius duality. Swapping its two degree-$a$ arguments multiplies $\operatorname{tr}(Duv)$ by $(-1)^a$. If $\ell$ is even, $a$ is odd and this map is alternating, so $R_a$ must be even. For $\ell=2$, $R_1=N$ is odd and strongness is impossible. The separate even-base primary pairing has symmetry $(-1)^\ell$, yielding the stated odd-dimensional alternating corank constraint. These are distinct pairings and the source keeps them distinct.

For formula (13), let $Z=\ker(D:\mathcal B^\ell\to\mathcal B^{\ell+q})$. Perfect cohomology duality says $[Ea]=0$ in degree $T$ exactly when $\operatorname{tr}(Eab)=0$ for all $b\in Z$. Letting $E$ range through all of $\mathcal B^{q-2}$ and using perfect chain pairing makes this equivalent to $ab=0$ literally for every $b\in Z$. The degrees agree because $\nu-(q-2)=2\ell$. Furthermore $(Dc)b=\pm c(Db)=0$ for every cycle $b$, so the literal condition is independent of the representative modulo boundaries. This proves the exact equivalence claimed. The adjacent-primary dual-radical source is a scope comparison; its separate ranks and extra injectivity premises are not imported into this argument.

## Universal polynomial and transferred action check

I independently derived the following before reading the separate focused audit. The latter provides corroboration in [its own limited scope](weighted-primary-transfer-focused-audit.md).

Every term $D_{q-2j}$ has exterior degree at least three because $r\le h+1$. Thus

$$
\eta_i=\sum_{j<r}\frac{t^j\iota_iD_{q-2j}}{q-2j}
$$

is even of total degree $q-1$, has exterior degree at least two, and is fixed by the substitution $z_i\mapsto z_i+\eta_i$. The inverse uses the minus sign. Euler contraction gives $\sum_i e_i\eta_i=D$, proving an actual homogeneous algebra conjugacy between the vector Koszul complex and multiplication by $D+\sum_i z_i e_i$.

The conjugacy is $R_r$-linear, although it need not be $S$-linear. Ordinary Koszul cohomology is $R_r\operatorname{vol}_V$, and the conjugacy fixes $t$ and every $t^j\operatorname{vol}_V$. Since each $\eta_i$ kills the volume literally, every polynomial variable still acts by zero on the conjugated cohomology. Its degree support is exactly $N+2j$ for $0\le j<r$, and its $t$-annihilator is the single line in degree $\nu$. This includes $r=1$.

Choose any homogeneous vector-space contraction. A transferred differential term with $n$ insertions has old-degree shift

$$
q-n(q-1).
$$

All series are finite, because each insertion-homotopy pair lowers old degree. In the strong band the only possible nonlinear term is quadratic, from $T$ to $\ell$. Every entry has positive polynomial degree. A constant vector-socle class below $T$ is therefore a cycle and cannot be a boundary, proving (14) from the universal support degrees.

For the refinement, multiplication by $t$ is an actual chain endomorphism. Under the perturbed inclusion and projection it induces $F=\pi_\omega\mu_t i_\omega$, whose polynomial-degree-$n$ term has $n$ insertions and $n$ homotopies, hence old-degree shift

$$
2-n(q-1).
$$

For a full-socle class $u$ of degree $p\le T-2$, the constant term kills $u$ by assumption, and every positive-degree term lands at or below

$$
p+3-q\le\ell-1,
$$

where the transferred group is zero. Thus its nonzero polynomial cohomology class is killed by the actual $t$ action. It must have degree $\nu$. The section's explicit premise $U\ne0$ implies $\ell\ge0$, so

$$
\nu-(T-2)=\ell+2>0,
$$

giving the contradiction and proving (15). No $R_r$-linear contraction or strictly multiplicative transfer is used. The $U\ne0$ premise must be retained for this socle assertion; when $U=0$, bottom separation itself is simply vacuous.

If $\ell$ is even, the possible degree $T-1$ is even, while all exceptional degrees $N+2j$ are odd. Combining (14) and (15) therefore confines the full socle to $T$. A maximal weighted-degree monomial acting nontrivially on a nonzero bottom class reaches that socle, and its degree is $T-\ell=q-2$. This proves (17) with actual weighted coefficients.

## Small-degree and remaining-range check

For $\ell=0$, the algebra top is $q-2$, so $D=0$ and the unique top monomial detects the scalar bottom. For $\ell=1$, the top is $q$, and strongness forces $D$ to be nonzero in that one-dimensional top. The bottom is $V$, with $N=q-2r+2\ge3$. For a nonzero vector $v$, the allowed subspace $t^{r-1}\Lambda^{N-2}V$ has multiplication image of dimension $N-1$. The $\ell=2$ case is excluded by parity.

For $\ell=3$ outside the positive restriction bound, $r\ge3$, hence $q\ge7$ and $N=q+6-2r\ge7$. There are no bottom incoming boundaries. Strongness makes $D$ injective on $\mathcal B^1$, and duality gives $\operatorname{codim} Z=N$. Any nonzero $\alpha\in Z$ annihilating all of $Z$ would therefore have multiplication rank on $\mathcal B^3$ at most $N$.

To check the degeneration carefully, the torus independently scaling $t$ and the exterior basis acts by algebra automorphisms of the truncated weighted algebra. Distinct monomials have distinct characters. Choosing integer weights with a unique least weight on the finite support of $\alpha$, and dividing by that least scalar power, gives a polynomial one-parameter family whose nonzero members have the same multiplication rank as $\alpha$ and whose special member is a nonzero monomial. Rank can only decrease at that special member. This is an algebraic degeneration argument, not a rank trial.

A pure three-monomial has disjoint multiplication images from $\Lambda^3V$ and $tV$, of total dimension

$$
\binom{N-3}{3}+N-3>N
$$

for every $N\ge7$. A monomial $tv$ has image dimension at least $\binom{N-1}{3}>N$ from $\Lambda^3V$ alone. Both contradict the preceding upper bound. This proves the $\ell=3$ separation claim through (13).

The general rank formula (19) is also exact. For $t^j\operatorname{vol}_I$, a domain monomial with $t$-power $b$ contributes precisely when $j+b<r$ and its exterior support is disjoint from $I$. There are

$$
\binom{N-\ell+2j}{\ell-2b}
$$

such monomials, and different $b$ have different target $t$-powers. Summing gives (19), with the usual zero convention. If $\ell<q$, the same strongness/duality argument gives $\operatorname{codim}Z=\dim\mathcal B^{\ell-2}$; strict domination by every possible initial-monomial rank is consequently a valid sufficient criterion.

Finally, positive quantitative separation holds when $\ell\ge2r-2$. Even $\ell$ is covered by (17), and $0\le\ell\le3$ by the preceding cases. With $U=0$ treated vacuously, these cases cover every strong block for $r\le3$. Their only uncovered range is exactly

$$
r\ge4,\qquad \ell\text{ odd},\qquad 5\le\ell\le2r-3.
$$

The displayed $q=5,r=2,N=3$ example is correct: pure exterior degree-three coefficients kill the bottom, but the allowed coefficients $tV$ separate it. The example does not refute full weighted separation.

## Source binding

The following complete direct sources were read; their observed hashes match the contributor's bindings. This audit independently checks the arguments used from them, rather than relying on their contributor checks or promoting their unrelated applications.

| Source | SHA-256 | Audit use |
| --- | --- | --- |
| [Weighted contributor](weighted-small-corank-primary-contributor.md) | `713375b9ea19dd16829fcbf1cec9b5c4db9dbb9dfd1d6041048ecca4c5256251` | Complete reviewed source |
| [Two-variable criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Exact bottom kernel and conditional closure |
| [Multivector restriction](multi-vector-restriction-and-cubic-twelve-repair.md) | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` | Incoming-aware restriction and pure exterior evaluation bound |
| [Weighted socle](two-variable-weighted-socle.md) | `02c31612ae1332bfa9d5b1f8d47eeb8e1fd27bf956eb6992575e5fbb687302de` | Universal polynomial construction and degree-transfer method |
| [Adjacent primary dual radical](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-primary-dual-radical-reduction.md) | `509dedb2bd72adab26a480c656b726110927b30e92575db826028986f55a4d6f` | Full source read for scope comparison; no imported rank premise |

The complete [ordinary level source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-q-level-primary-critical.md) was also read to verify the historical polynomial-method comparison. Its separate fusion criterion is not a premise of the weighted theorem. The [focused transfer audit](weighted-primary-transfer-focused-audit.md) is an independent corroborating review of the universal and transferred-$t$ parts only; the present review covers the whole frozen contributor source.
