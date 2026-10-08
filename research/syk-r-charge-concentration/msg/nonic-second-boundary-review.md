# Nonic second-boundary assembly review

Date: 2026-10-06. Reviewer: `/root/pfaffian_review`. Verdict: **PASS** for the complete frozen dimension-30/31 assembly and the bound $h^{10}(29,9)\le1$. The verdict is based on a complete proof review and the independent exhaustive certificate replay identified below. It supplies no endpoint equality at dimension 29 and no result at dimension 32.

## Frozen source

The reviewed main source is [nonic-second-boundary.md](nonic-second-boundary.md), SHA-256 `3e511bd835c0ff2f6b89f02737495eaec61aab50e5b86439d263274ecd41972f`. Its complete text was read. Its original pending-review wording is preserved; this report and the independent replay settle those stated review obligations without changing the frozen source.

| Artifact | SHA-256 |
| --- | --- |
| [Actual certificate](nonic-symmetric-q9-certificate.json) | `603374399317b304b17d09c4f13a9dc30fa42031e3889295207465a8d4e6656a` |
| [Generator](nonic-symmetric.cpp) | `44843e4c3a3395686b82c7ccde0930fa4cedf18235900d31664b4bcdf3d6a546` |
| [Search record](nonic-symmetric.md) | `e11063a8a828a7107e8890a1d0cc84087e98e7213075c86c20036c2005d2368d` |
| [Independent C++ replay](nonic-symmetric-review.cpp) | `b9862bafc459eaf57055ff8717b5e1d3516470872b9ad591d5b57170ceff1c10` |
| [Replay driver](nonic-symmetric-review.py) | `beefe715c66f3b8a65c32c2fa2d40bed57610324ad5fad7c90be0d644553c106` |
| [Replay output](nonic-symmetric-review.json) | `c1346dfb10e71ff25aaca70dc740d4be83fda339233707fa0a7c6e5cbd56484a` |
| [Complete independent replay report](nonic-symmetric-review.md) | `d09bf6b3e623133d88688bcbfbf87b0543066fbad941e0191d601ea50c6d14cb` |
| [Symmetric determinant proof](symmetric-critical-proof.md) | `e77d025b6027c7ce3a5ba6322de1314112dd286f2827d3c9c20628eb033b96f8` |
| [Second-boundary criterion](septic-second-boundary-criterion.md) | `9ad8d28088318610dde4d3c68e65ffe84f21cde766808f26ba08fce34d4a478b` |
| [Complete criterion review](septic-second-boundary-criterion-review.md) | `8434cff32d4bf8fd610349c03b65af3840618e25b52925e095dca3b339d85f07` |
| [Preceding nonic concentration review](q9-first-boundary-review.md) | `d877c2ea815adf128a5901a4e943448dac128af2bd91f7bf9b68138797358cd4` |
| [Accepted higher-boundary rank-$q$ source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md) | `3a19f79c34c02aa4d83f07d1a4d9872afb974917eb64e2d3c9adcbdd68ce07e5` |
| [Source-bound rank-$q$ review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md) | `a0b7cf2edcd315d43c6cb99b60080f4ac66529af5e14316e5d4d04162de7656e` |

The complete generator, independent replay implementation and driver, replay output and report, determinant proof, criterion, and accepted rank-$q$ source were read. The preceding nonic assembly and its review, the criterion review, and the rank-$q$ source-bound review were already read completely during this review sequence; their frozen bindings were checked again. The accepted old certificates were not replayed. The fixed baseline conjecture and its generic quantifier were checked directly.

A separate mathematical subaudit by `/root/pfaffian_review/invariant_audit` read the complete frozen new assembly, the rank-$q$ source and accepted review, the criterion and fresh review, and the preceding nonic review. It independently passed the incoming rank, line-incidence codimension, common-open intersection, actual boundary quotient, and full cone/spectator-to-RC argument. It found no mathematical objection and made no source changes or duplicate replay.

## Exhaustive certificate

The independent replay by `/root/symmetric_critical/symmetric_certificate_review` uses immutable support masks and a coordinate-indexed membership bitmap, independent of the generator's colex position table and mutable swap-with-last list. For each prefix color it either enumerates every complementary unordered pair or scans the complete surviving support list. It buffers deletion until the entire current color has been counted, compares the exact declared count, and checks that endpoints are not repeated. Thus deletion cannot hide an uncounted same-color edge.

The replay inspected $1823172208$ complementary pairs and $446203428$ live-list entries. All $31238$ positive prefix stages passed, with total edge count $10011977$. It then reconstructed the entire graph on the $6056$ residual vertices, found $87639$ edges, and checked uniqueness of every residual edge color. This is the required induced-graph condition, stronger than uniqueness only among the selected tail edges.

The tail consists of $2940$ doubled edges and two vertex-disjoint simple odd cycles of lengths $135$ and $11$. Every support has ten coordinates, every selected edge joins disjoint supports, every selected color has nine coordinates, and no tail color repeats a prefix color. The union covers $6026$ vertices. Its complement is exactly the certificate's 30 omitted vertices, which are also exactly the isolated vertices of the complete residual graph. Consequently the claimed double-cover optimum has an immediate upper bound from the isolated set; optimality is not needed for determinant nonvanishing.

The replay checks exterior signs from the actual ordered supports. The prefix transposition contribution is $(-1)^{10011977}=-1$, the doubled-edge contribution is $(-1)^{2940}=1$, and each odd-cycle edge-sign product is $+1$. A separate short calculation in this assembly review expanded each odd-cycle edge into its complete 29-coordinate permutation and counted inversions directly; it independently recovered both $+1$ products. Therefore the exact prescribed determinant coefficient is

$$
(-1)^{10011977+2940}\,2^2\,(+1)(+1)=-4.
$$

The exhaustive replay was not duplicated during this assembly audit. Its complete implementation and exact output were checked, and the independent sign calculation served a distinct, small verification purpose.

## Actual matrix and cohomology

For $q=9$, $p=10$, $N=29$, the pairing $[B\wedge x\wedge y]_{\mathrm{top}}$ is symmetric, since $(-1)^{p^2}=1$. Top-wedge duality identifies its rank with multiplication $B:\Lambda^{10}V\to\Lambda^{19}V$. Its entries use the original shared complement coefficients; no independent edge variables are substituted.

The determinant proof applies exactly to this certificate. A selected prefix color with $m_i$ current edges has maximum determinant exponent $2m_i$. Attaining that exponent forces both directed entries of every such edge, hence the corresponding transpositions. Every removed prefix endpoint is retained in the final principal support, so omission of final survivors does not change this exhaustion argument. After the prefix, global residual color uniqueness forces precisely the doubled-edge and odd-cycle support of the tail monomial. The two orientations of each odd cycle add because the matrix is symmetric.

Thus the actual principal minor has size

$$
2\cdot10011977+6026=20029980
=\binom{29}{10}-30
$$

and is a nonzero integer polynomial. It supplies a nonempty open in the full coefficient space with outgoing rank at least $20029980$.

The separate incoming-rank argument is valid. For $B=e_A+e_D$ with disjoint nine-sets $A,D$, supports $A\cup\{v\}$ detect every coordinate $v\notin A$ of a potential degree-one annihilator; supports $D\cup\{v\}$ detect the remaining coordinates. No cross-term can produce these supports, because a nine-set disjoint from $A$ cannot fit inside $A\cup\{v\}$. Hence degree-one multiplication is injective at this witness and on a nonempty full coefficient open. Its rank is 29.

The incoming-rank and outgoing-minor opens intersect by irreducibility. Since $B^2=0$, the cohomology formula gives

$$
h_B^{10}=20030010-r_1(B)-r_{10}(B)\le1.
$$

Duality gives the same bound in degree 19. The symmetric matrix has no alternating-rank parity restriction. The certificate leaves generic $h^{10}=h^{19}$ equal to either zero or one; it does not decide between them.

## All coefficient-theorem conditions

The accepted preceding nonic theorem gives GCW28 with support in $[10,18]$ and GCW29 with support in $[10,19]$. Put $r=9$, $t=8$, and $m=1$. The accepted higher-boundary theorem requires $N\ge p+q+1$, $q\ge m+3$, global degree-$r$ exactness, degree-$r$ quotient exactness on a nonempty open of lines, and preceding boundary-degree exactness outside a locus of codimension at least $m+3$. Each condition is supplied:

* $29\ge20$ and $9\ge4$.
* GCW29 implies $H_B^9=0$ and all the old lower vanishing needed for the cone.
* Fixing one line, the surjective map on form coefficient spaces pulls the GCW28 open back to a nonempty open on 29 variables. Quotient exactness in degree nine is open as the line varies, so it holds on a nonempty line open. The argument does not presume exactness at every line.
* The only preceding boundary degree is $r-q=0$. For a fixed line, forms divisible by that line have codimension $\binom{28}{9}=6906900$. Their incidence over $\mathbb P^{28}$ has image of codimension at least $6906872>0$. The image is closed by properness of the projective factor. Therefore a generic $B$ has no linear factor, so every line quotient is nonzero and has $H^0=0$. The required line open can be all of $\mathbb P(V)$, whose empty complement meets the codimension-four condition. The stronger two-plane avoidance from the common criterion is unnecessary in this degree-zero case.

All these are nonempty opens in the same irreducible full space $\Lambda^9\mathbb C^{29}$. They intersect the incoming and minor opens, so one fixed $B$ satisfies the complete hypotheses together with $h=\dim H_B^{10}\le1$. The accepted theorem then gives rank at least nine for every nonzero cohomology class under the actual coefficient action

$$
\Lambda^8V\longrightarrow H_B^{18},\qquad
\eta\longmapsto[\eta\alpha].
$$

The boundary quotient is the actual space $B\Lambda^9V$. Products of cycles remain cycles. There is no replacement by an unrelated quotient or independent boundary bundle.

## Cone, spectator, and genericity

If $h=0$, there is no class to remove. If $h=1$, the coefficient annihilator of its sole projective class is a linear subspace of codimension at least nine. Thus a coefficient $\eta$ exists that is injective on the whole $H_B^{10}$; no unjustified passage from classwise rank to simultaneous injectivity is made.

For $F=B+z\wedge\eta$, the displayed literal differential and exact sequence in the main source have the correct signs and degree shifts. When $j<10$, both $H_B^{j-1}$ and $H_B^j$ vanish, so $H_F^j=0$. For $j=10$, $H_B^9=0$ and the coefficient action is injective, so $H_F^{10}=0$. Duality on 30 variables removes all $j\ge20$. The resulting support $[11,19]$ is exactly the set of integer points in the closed window $[10.5,19.5]$.

Adding one spectator gives support $[11,20]$, the closed window in dimension 31. At each dimension, vanishing in every forbidden degree is a Zariski-open condition in the full coefficient space. The constructed actual form lies in their finite intersection, proving that this intersection is nonempty and dense. The generic conclusion therefore applies to the full form space, beyond the structured cone or spectator family.

Finally, in each nonzero-index residue the closed window contains exactly its unique central degree. Euler–Poincare gives the prescribed absolute-index multiplicity there and zero elsewhere. This is precisely the fixed `conj:RC`. At dimension 31 the zero-index residue remains outside the RC requirements, as the baseline stipulates.

## Accepted scope

The new conclusions are generic GCW and fixed RC at $(30,9)$ and $(31,9)$, and generic $h^{10}(29,9)=h^{19}(29,9)\le1$. With the previously accepted range this gives every $9\le N\le31$ for $q=9$. The assembly is internally complete and requires no correction. It does not prove endpoint vanishing at dimension 29, concentration at dimension 32, or the universal conjecture.
