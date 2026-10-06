# Degree-change mechanism review

Date: 2026-10-06. Reviewer: Lacia, `/root/upstream_map/uniform_eight_fresh_review`. Verdict: **PASS for both complete final sources**, at the hashes below. The transfer source passes without correction. The join/channel source passes after the author added two necessary nondegeneracy assumptions identified during this review. No issue remains.

## Frozen source

Paths are relative to `research/syk-r-charge-concentration/`.

| Complete source | SHA-256 |
| --- | --- |
| `msg/inhomogeneous-degree-transfer-and-homogenization.md` | `68dc4319f105ff73fa8d9c48f24ae21437f5bb11476b9a1d8f210fcff926e388` |
| `msg/degree-raising-join-and-channel-obstruction.md` | `07e4e0039c3196241b60a7fb5d3c10c4ec00d432f24276b8c9db5462f8f4d9cb` |

The earlier join/channel version, `9ecb7e2c3d253cc79bd0afc60b3b80f032eb12c5d14b669e172437b9b8afed8a`, is not the passing source. Its join hypotheses permitted a zero-dimensional factor, for which the displayed linear injection was vacuous but the asserted product class was zero. Its quadratic-channel statement permitted auxiliary dimension zero: at $N=q+2$ the zero form has GCW because the entire exterior algebra lies in the window, while the proposed necessary inequality $n\le c$ fails. The author corrected the join to require $D,E\ne0$ and the quadratic-channel theorem to require $c\ge1$. These are precisely the missing hypotheses. The complete corrected source and its affected proofs were reread.

## Independence and method

This reviewer did not discover, derive, draft, or supply preliminary checks for either new source. Earlier reviews of their accepted dependencies do not constitute contribution to these new arguments. The entire text of both new sources, their mathematical claims, dependency applications, and stated scope were checked analytically.

The existing uninvolved child `string_edge_audit` independently checked the transfer source, including both perturbation directions, localization, truncation, primitive summand, actual example, and necessity of negative-degree terms, and returned PASS at the bound hash. The existing uninvolved child `bounded_block_check` independently audited the join/channel source, confirmed the same boundary defects, reread the complete corrected source, and returned PASS at its final hash. Its uninvolved child independently checked the channel and degree-band arithmetic. The present reviewer also checked all of these arguments independently.

No exterior differential matrix, numerical rank trial, certificate replay, source edit by this reviewer, aggregate edit, or commit was made. All coefficients in the proofs remain actual exterior forms; none is replaced by an independent matrix entry.

## Exact inhomogeneous transfer

Put $e=q-2$. A homogeneous contraction for multiplication by the good lower-order form $E$ has homotopy degree $-e$. Composing this homotopy with multiplication by $C$ raises ordinary exterior degree by two in either order. The perturbation series therefore terminates on the finite exterior algebra. Its component with $k$ occurrences of $C$ has degree

$$
kq-(k-1)e=q+2k-2.
$$

The GCW support of $H_E$ has width at most $q-2$, so every such component is zero. This proves the stated parity-graded homology isomorphism for every actual $C$, and also for every scalar multiple of $C$. It gives no homogeneous degree-$q$ charge profile: the corrected representatives can mix ordinary degrees.

In the reverse transfer, the base differential has degree $q$ and the perturbation has degree $q-2$. The composites with its homotopy lower ordinary degree by two, again making the series finite. The signs $(-1)^{k-1}$ and degrees $q-2k$ in the source follow directly from expanding $(1+H_C^{\mathrm{ctr}}\mu_E)^{-1}$. These terms may have negative ordinary degree. The total transferred homology is controlled by the lower-order collapse; an isolated first component is not.

## Parameter and truncation

For $|t|=2$, multiplication by $C+tE$ has homogeneous degree $q$ over $R=\mathbb C[t]$. After localization, the contraction for $tE$ has homotopy $t^{-1}H_E^{\mathrm{ctr}}$. The perturbation still terminates by its increase in ordinary exterior degree, despite the presence of arbitrarily high positive or negative powers of $t$ in the coefficient ring. The same ordinary-degree support calculation kills every transferred component. Thus the localized homology is the Laurent polynomial extension of $H_E$.

The original homology is a finitely generated graded $R$-module: it is the quotient of a kernel in a finite free module over the Noetherian ring $R$. Its graded torsion has homogeneous annihilators, hence is $t$-primary, with cyclic summands $R/(t^e)$ and degree shifts. Localization determines the free rank but loses those summands and the positions of the original free generators.

The short exact sequence given by multiplication by $t^r$ is injective at the chain level. If a quotient cycle has total degree $p$, applying the differential to a lift and dividing by $t^r$ yields a class of degree $p+q-2r$. Consequently the source's exact sequence is precisely

$$
0\longrightarrow \operatorname{coker}\bigl(t^r:H^{p-2r}\to H^p\bigr)
\longrightarrow H^p(\mathcal M/(t^r))
\longrightarrow \ker\bigl(t^r:H^{p+q-2r}\to H^{p+q}\bigr)
\longrightarrow0.
$$

The degrees, incoming boundaries, and kernel/cokernel order are correct. No formality assumption is used.

## Symplectic primitive and actual quintic example

On a positive even-dimensional symplectic auxiliary space, each Lefschetz string is preserved by $C+\omega E$. The nonzero length-one primitive strings in degree $d$ therefore give a preserved direct summand of the original complex, isomorphic up to the harmless tensor sign to copies of the $C$-complex shifted by $d$. Their multiplicity $\binom{2d}{d}-\binom{2d}{d-2}$ is positive. Hence the claimed summand $P^dS\otimes H_C[d]$ survives in actual cohomology. Since

$$
2(p+d)-(N+2d)=2p-N,
$$

GCW for the homogenized form implies GCW for $C$ in the original dimension. This is an exact direct-summand obstruction, not a first-page inference, and holds without either old concentration hypothesis.

The quintic example is an actual simultaneous-open construction. For any fixed symplectic quadratic $Q$ on ten variables, take a Darboux decomposition into a symplectic two-dimensional factor and an eight-dimensional factor. The accepted single-cubic eight-auxiliary corollary at $h=1$ supplies a cubic $E_0$ supported on the latter for which $QE_0$ is injective through degree two. Exterior duality then gives quintic GCW in $[3,7]$. Thus the inverse image of that rank open in the full cubic space is nonempty. The independent cubic GCW open in dimension ten is nonempty by the accepted bound dependency. Both opens are in the same irreducible affine coefficient space, so they intersect.

For $E$ in this intersection, $C=QE$ has GCW and $E$ has cubic GCW. Yet $E$ is a nonzero degree-three $C$-cycle, with no incoming boundary because $3<5$, and multiplication by $E$ kills its class. On twelve variables the same class survives for $(Q+xy)E$, below the required lower endpoint four. This disproves the stated pointwise implication while making no assertion against generic success in the full independent pair space.

The claimed necessity of negative-degree transfer also follows for every normalized homogeneous contraction. Every representative of $[E]\in H_C^3$ is exactly $E$, since degree three has no $C$-boundary. Therefore every transferred component kills $[E]$, and its perturbed inclusion remains $E$. Nevertheless

$$
E=(E+C)(1+Q)^{-1}
$$

is an actual inhomogeneous boundary, where the inverse is a finite even exterior series. The perturbation equivalence forces $[E]$ to be a boundary for the complete transferred differential. With $H_C$ supported in $[3,7]$, an incoming component into degree three can only be $\Delta_3:H_C^4\to H_C^3$ or $\Delta_4:H_C^6\to H_C^3$. At least one is nonzero. Positive-degree components cannot account for the boundary.

## Remaining action premise

The accepted exact two-variable criterion applies to $C+xyE$ with the auxiliary-linear coefficients set to zero. It gives precisely the source's bottom-action equivalence at even old dimension, including all incoming boundaries and its dual upper-edge condition. The example shows that two separate old concentration hypotheses do not force this action to be injective.

For a fixed good $C$, the action-injective locus is open in the full $E$-space. Its intersection with a nonempty lower-order GCW open is nonempty if and only if that action locus itself is nonempty, by irreducibility. This is the exact quantified statement in the source: a lower-order theorem supplies compatibility once the new action exists, but does not prove the existence. The source neither establishes nor refutes an unrestricted mixed two-parameter induction.

## Product class and incoming boundary

For the corrected join hypotheses, $D$ and $E$ live on disjoint factors and are nonzero, so $DE\ne0$. Oddness gives $F(DE)=0$. The only source degree capable of producing a degree-$(Q+1)$ boundary is one. Writing its element as $v+w$ gives all three bidegree components in the source; their signs follow by placing the old factor before the new factor.

If $A,B\ne0$, the two outer components force $Dv=Ew=0$, whence $v=w=0$ by the stated injections. If $A=0$, the middle equality implies $E=Bw$, and then $Ew=0$ again forces $w=0$, contradicting $E\ne0$. If $B=0$, the analogous equality $D=-Av$ gives $Dv=0$ and the contradiction $D=0$. Both coefficients zero gives the zero differential directly. Thus no choice of $A,B$ removes the nonzero product class.

The strict off-window condition is exactly $Q+1<(M-Q)/2$, or $M>3Q+2$. For even $M$, all residue indices are nonzero. For odd $M$, the class is in residue one, whose index is zero precisely when

$$
1\equiv (M-Q)/2\pmod Q,
\qquad\text{equivalently}\qquad M\equiv Q+2\pmod{2Q}.
$$

The source correctly omits a fixed-parameter RC conclusion in this exceptional residue while retaining the GCW failure. Substituting $a=q$, $b=3$ gives $Q=q+2$ and the threshold $N+c>3q+8$. The old GCW hypotheses imply the needed linear injections at $N\ge q+3$ and $c\ge6$, since degree one then lies strictly below each lower endpoint and has no incoming boundary. Additional mixed terms are outside this product-class proof's scope.

## Quadratic channel bound

For $n=N-q\ge2$ and $c\ge1$, the pure-new degree $c-1$ and pure-old degree $n+1$ spaces are nonzero. Their outgoing products vanish, and every boundary has positive degree in the opposite factor. They therefore inject into actual cohomology. Their necessary lower-window inequalities give exactly $n\le c\le n+4$.

For $c=n+u$, the lower endpoint is $n+(u-2)/2$. The largest integer strictly below it is respectively $n-2,n-1,n-1,n,n$ for $u=0,1,2,3,4$. These pure-old spaces have no incoming boundaries even when their total degree exceeds the differential degree. Their literal targets have old degrees $N-2,N-1,N-1,N,N$ and auxiliary degree two, yielding every row of the source's table.

All four factorial ratios are correct and exceed one for $q\ge3,n\ge2$. For clarity, the first-row ratio and the even-output first-row ratio simplify to

$$
R_0=\frac{\binom{N-2}{q-2}}{6\binom{q+2}{4}},
\qquad
R_1=\frac{\binom{N-1}{q-2}}{3\binom{q+1}{3}}.
$$

Even output dimension permits only $u=1,3$, and the displayed ratio $R_3/R_1>1$ is correct. Therefore both boxed necessary bounds follow with their exact constants. At $q=3$ the even-output bound is $N-1\le12$, giving $N\le13$; at $q=5$ it is $\binom{N-1}{3}\le60$, giving $N\le9$. The source correctly treats them only as necessary conditions. Since the left side grows with $N$ at every fixed $q\ge3$, arbitrarily many quadratic channels do not make this bidegree family cofinal.

## General degree-band bound

Under $1\le b\le d<Q/2$, $N\ge Q-b+2$, and $c\ge d$, both protected degrees $c-b+1$ and $N-Q+d+1$ lie within their respective exterior algebras and give nonzero spaces. Every outgoing product exceeds a factor dimension. Every incoming boundary has positive degree in the opposite factor. The resulting window inequalities are exactly

$$
N-Q+2b-2\le c\le N-Q+2d+2.
$$

The chosen source degree $p=N-Q+b-2$ is nonnegative. At the smallest allowed $c$, the lower endpoint is already $p+1$, so $p$ is strictly forbidden throughout this interval. Its component of auxiliary degree $j$ has old degree $N+b-j-2$, giving the target dimension $\binom N{j-b+2}\binom cj$ and the source dimension $\binom N{Q-b+2}$. Thus the full inequality includes every allowed bidegree component and requires no channel-rank hypothesis.

At fixed $Q,b,d$, the interval allows only finitely many offsets $c-N$. The right side is uniformly $O(N^{2d-b+2})$ over those offsets, while the left has degree $Q-b+2$. The strict inequality $Q>2d$ proves eventual failure. This is a fixed-interaction-degree statement, not a bound uniform as $Q$ changes.

The stated pure-bidegree corollary also has no bounded-factor escape. For positive fixed degrees summing to odd $Q$, label the smaller degree as auxiliary. In the range of the theorem its conclusion applies with one summand. If the old dimension remains below the theorem's threshold, its top pure-old exterior class still survives, and GCW forces $c\le N+Q$; hence total ambient dimension remains bounded. Vanishing coefficient spaces give the zero differential, which can have GCW only when total dimension is at most $Q$. Thus the corollary indeed excludes unbounded total ambient dimension, not merely unbounded old dimension under an unstated extra hypothesis.

The examples of auxiliary degrees one and two at odd target degree at least five, and degrees two and three at odd target degree at least seven, satisfy $Q>2d$. At target degree five with auxiliary degrees two and three, that comparison does not apply. The source correctly limits its alternative product-class conclusion to the displayed two-term join.

## Dependency and scope

The following complete direct sources and complete bound reviews were read in this review chain and their relevant applications checked here. Their hashes were recomputed and agree with the listed values. The archived comparison sources do not supply unproved premises to the direct new obstruction arguments.

| Source or review | SHA-256 |
| --- | --- |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |
| `msg/eight-auxiliary-single-cubic-corollary.md` | `d6aa1c50bfc893e3f219edc69221d2aaa69a322df80f5d215d74867703cbbcd7` |
| `msg/bounded-primitive-block-injection-review.md` | `7f66e977fd2683a1a4b4af768a811987a9862e3dc9d6bcab9f2a1547c2e9ece2` |
| `msg/odd-q-ten-auxiliary-extension.md` | `e6026bb1743e04633386b20d73f388057c33e3002614bdce55bfda016f21b1cc` |
| `msg/odd-q-ten-auxiliary-extension-review.md` | `6e080e633df8be6ff009e0c91175b1d0122943215e91bcddeef62aab5b48813a` |
| `input/upstream/work/degree-raising-six-variable-joint-annihilator.md` | `0a76e1f042e880139326e6af4bf9d36c97f2c70a89dff354b6ff9417b9f7e615` |
| `input/upstream/work/degree-raising-six-variable-joint-annihilator-independent-review.md` | `ec3c7973487c5d69a0f73ede56d323e0214de86a20c1c2f0dad04f90ca7b68b5` |
| `input/upstream/work/higher-primary-symplectic-degree-raise-obstruction.md` | `7191d8e0480a3a82deda5c3fc67a51535e3a00dd1a040cf6ec3a5ac44472cccf` |
| `input/upstream/work/higher-primary-symplectic-degree-raise-matrix-review.md` | `ce5644c73bae3e02c8abb9de8bb3f368eb56726c1ade92f435e5a2c99662b936` |
| `msg/power-degree-recursion-progress.md` | `9b0828543169c07d8938947e68401cd9319af1d22af8db9218b980c2d3dcfa4d` |
| `msg/power-degree-recursion-review.md` | `bf826b429ceb776de37b2385cbe4e99eceaae44471e77a273e4953467c8f1275` |
| `input/upstream/work/critical-three-auxiliary-endpoint-reduction.md` | `0edb39cec1e5d741d3ba2823aa420838218b4c019bb76da9918bc0edfa5d6b05` |
| `input/upstream/work/critical-three-auxiliary-endpoint-independent-review.md` | `febcb8a0727faf43496ddbec0e3a8a77f03bae84daea33c00e8bc7d2e9b48182` |
| `input/upstream/work/cubic-contraction-descent.md` | `d5537d1a5e37dde1a75a1b5c5a235ace0d58db6eeb8fc87eac4920485a771883` |

The first source proves exact inhomogeneous statements and precise limitations of the proposed homogenization inference. The second excludes specified join and bidegree families as cofinal GCW constructions, including their use to obtain all even-dimensional RC by that route. Neither conclusion is a counterexample in the full generic coefficient space, a successful degree-raising recursion, an exclusion of every unrestricted mixed induction, or a new accepted RC dimension. Both final sources preserve the target's full quantifiers and pass as stated.
