# Growing family whole-source review

Date: 2026-10-07. Reviewer: Lacia, `/root/growing_family_whole_review`. **Verdict: PASS for both complete construction notes and the complete cubic component audit, with the scope qualifications below. No mathematical source correction is required.** This reviewer did not develop or draft the reviewed arguments. The Markdown style skill is applied.

## Frozen source

The following three files were read completely. Their SHA-256 hashes were checked before the analytic review and checked again before this report was written.

| Source | SHA-256 | Verdict |
| --- | --- | --- |
| [Growing principal-minor family](growing-principal-minor-family.md) | `63a7e129ac60d5ecf4d99c695fddb2306d3b679ca223db5a3dc9bd8d88cd9ed4` | PASS |
| [Balanced linear ideal family](balanced-linear-ideal-family.md) | `5bf613123e307f6a6676cec41727c33ba3155abaffd945d4f9849fdb78edb0ce` | PASS |
| [Cubic component audit](balanced-linear-ideal-cubic-audit.md) | `74855dacbc7faf856d4c4b38fdcb0fe1b458a32257250545a37e48e5c675bda4` | PASS |

The unit [entry](../ENTRY.md), [input guide](../input/README.md), and [fixed conjecture](../input/conjectures.baseline.tex) were read completely. The review checks the full new deductions, including actual incoming boundaries, parameter-space restrictions, exceptional cases, and the interpretation of GCW and fixed RC. Accepted finite certificates are imported with their accepted scope; no certificate was rerun or independently recertified here. No numerical experiment, coefficient scan, source edit, input edit, aggregate edit, or commit was performed.

## Dependency boundary

The following mathematical dependencies were read completely. The quotient and symmetric-feature arguments were checked directly. The accepted cubic compatibility results are imported, while their applicability to the restricted family and their use in the new construction are checked below. The Gaussian, commuting-pair, and degree-band sources are used to check the stated comparison boundaries, not to infer an obstruction outside their hypotheses.

| Dependency | SHA-256 |
| --- | --- |
| [Fixed conjecture](../input/conjectures.baseline.tex) | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |
| [Positive coefficient source](positive-coefficient-family.md) | `d7b50495e920908459ada510d3ca5a309c40af4a3732440c5c70e9e91bc1349c` |
| [Positive coefficient review](positive-coefficient-family-review.md) | `4f77921305c10c73f5763d71bfea2af7330c215e071365a17b619721c4f0f034` |
| [Quotient source](quotient-monotonicity-and-fi-obstruction.md) | `d360a2f0d2cd602d4ad033906ebd2c5b5daeb253bac8cf5835823f9f32bc4dac` |
| [Gaussian source](gaussian-pfaffian-factor-reduction.md) | `878cec7bf807e1abc9a9486aa05c34652f0456a797649bfb4578b4a396849043` |
| [Positivity package review](uniform-positivity-and-rank-review.md) | `10ee7a1d89aba5c94afb720301d0aea1ec7d7a1642a8acc9a1d59efb7ac16a92` |
| [Accepted cubic proof](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |
| [Eleven/fifteen compatibility source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/mixed-11-15-compatibility.md) | `be2aa164a646fad4b5d3412269193d4ad3c2ff9c3dafcb94cb1e9bfcbaeb3bc4` |
| [Eleven/fifteen final review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/mixed-11-15-certificate-final-independent-review.md) | `fa0520edbb86f98696111cf62181ca42efc1549ec9e119a9aafc9471037eecdb` |
| [Unequal fusion source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/unequal-tensor-clique-closure.md) | `b096a17a30c3e0ac1e70a7d8b2614b92576f0aed67977d9dc1af98469bfccc12` |
| [Commuting-pair source](novel-bridge.md) | `3a8290871c16e52a5856489e27fcc8ba1603b11328c11915f9d2e2c5add04c43` |
| [Degree-band source](degree-raising-join-and-channel-obstruction.md) | `07e4e0039c3196241b60a7fb5d3c10c4ec00d432f24276b8c9db5462f8f4d9cb` |

Accepted result 4 was also read for the acceptance boundary of the linear-quotient and finite-feature statements. Historical pending language in an earlier fusion note does not override the later accepted cubic proof and final compatibility review. Conversely, this review does not promote unrelated claims merely because they occur in a dependency file.

## Odd-cycle specialization

For $N=mq+s$, $0\le s<q$, the prescribed block-diagonal zero-diagonal cycle matrix has exactly the stated order-$q$ principal minors. A proper induced subgraph of a cycle is a union of paths and is bipartite. Its odd-order adjacency determinant vanishes, because every nonzero determinant permutation has only even cycles. A support meeting several blocks has an odd intersection with at least one block, unless it includes a zero spectator, which already forces vanishing. Since its total size is $q$, a support containing one full block cannot contain anything else.

On a full odd cycle, a nonzero covering permutation is either an orientation of the full cycle or a cover by transpositions. The second possibility cannot cover an odd number of vertices. The two orientations each have sign $(-1)^{q-1}=1$ and weight $c_a$, giving exactly $2c_a\Omega_a$. The triangle case has the same two distinct permutation terms. Thus equation (3) of the principal-minor source is correct for every odd $q\ge3$.

The cohomology calculation removes the incoming boundary. On each $q$-block, the scalar and volume form constitute one contractible pair; the remaining degrees $1,\ldots,q-1$ have zero differential. Since the interaction degree is odd, the tensor differential on the $a$th factor has the sign $(-1)^{\sum_{b<a}\deg\alpha_b}$. Tensoring the contractible-pair splittings therefore gives

$$
P_H(z)=\big((1+z)^q-1-z^q\big)^m(1+z)^s.
$$

Its first term is $q^m z^m$. The stated equalities $b=m$ and $h^m=q^m$ hold at this specialization, including all incoming images, and are not asserted after deformation.

## Positive definite transfer

For each $p<m$, exactness at $L_0$ gives

$$
r_{p-q}(0)+r_p(0)=\binom Np.
$$

Choose minors realizing these two ranks, interpreting a rank-zero minor as one. Along $L_0+tI$, their product is a polynomial nonzero at $t=0$. Off its finite zero set, both ranks are at least their old values. Oddness gives the opposite bound on their sum through $d^2=0$. Hence their sum remains exactly $\binom Np$. Taking the finite product over the required degrees proves simultaneous exactness outside finitely many complex parameter values.

The real symmetric pencil is positive definite for all sufficiently large positive $t$. Taking $t$ beyond the finitely many real exceptional values proves the stronger pencil claim, namely exactness for every sufficiently large real $t$. This does not require a numerical threshold or determinant evaluation. The same minors in the full symmetric-matrix variables give a nonempty complex Zariski-open set. Its real positive definite points have Euclidean neighborhoods preserving the nonzero minors and positive definiteness. Avoiding the finitely many coordinate hyperplanes in such a neighborhood gives a dense matrix with every entry nonzero. Its principal minors, and therefore all ordered coefficients, are strictly positive.

The accepted quotient inequality $C\in(U)\Rightarrow b(C)\le\dim U$ now excludes any uniform bound depending only on $q$ for the dimension of a containing linear ideal: choose $m$ larger than that bound and use the positive definite witness with $b\ge m$. The containing subspace may depend on the matrix; the argument still applies. No closed-incidence or limiting choice of generators is needed.

This conclusion concerns escape from bounded ideal dimension. The vanishing range remains $p<\lfloor N/q\rfloor$, with the familiar disjoint-volume slope. It supplies neither the missing degrees up to $(N-q)/2$ nor generic central concentration in this matrix family.

## Tridiagonal factor

The matching expansion is valid for every principal submatrix of a symmetric matrix tridiagonal in the original ordered basis. Nonzero permutation cycles are diagonal fixed points and adjacent transpositions. A transposition contributes $-b_i^2$; an unmatched vertex contributes $d_i$.

In the coefficient of $e_J$ in $\ell\wedge C_q(L)$, fix a matching $M$ on the ordered $(q+1)$-set $J$. Each removed vertex must be unmatched, and its extra diagonal factor restores the same scalar weight for every such choice. Each matching edge occupies two consecutive positions of $J$. Deleting all these pairs leaves an even number of positions whose original exterior signs alternate, so their signed sum is zero. A perfect matching contributes no removed-vertex term. Deleting a vertex cannot create an edge absent from the original matrix; the source correctly retains this order restriction.

Thus $\ell\wedge C_q(L)=0$. For positive definite $L$, both $\ell$ and $C_q(L)$ are nonzero. Contraction by a covector $v$ with $v(\ell)=1$ gives $C_q(L)=\ell\wedge\iota_vC_q(L)$. The class of $\ell$ in degree one is nonzero because there is no incoming map there, while $H^0=0$. Consequently $b=1$ exactly.

Degree one is strictly outside the closed window precisely in the asserted range $N>q+2$. For even $N$, every residue has nonzero index, so these specialized coefficients also fail the fixed RC profile. At odd $N$, the retained zero-index caveat is necessary. None of these special coefficients refutes generic RC on the full coefficient space. Orthogonal diagonalization or a permutation of vertices does not justify extending this order-specific identity: the literal assignment of principal minors to ordered exterior coefficients is not being identified with the usual equivariant transformation law of a $q$-form.

## Growing feature and Gaussian projection

For $L=A^{\mathsf T}A$, Cauchy–Binet gives the stated sum of $\binom Nq$ squared-maximal-minor forms. Applying Cauchy–Binet to all order-$q$ principal minors of $A\operatorname{diag}(z)A^{\mathsf T}$ also gives the displayed identity involving $e_q$. Polarizing $q!e_q$ has the correct normalization: comparison of a product of $q$ distinct formal variables cancels exactly one factor $q!$.

The rank-one features $a_i a_i^{\mathsf T}$ are independent when $A$ is invertible, since congruence by $A^{-1}$ and $A^{-\mathsf T}$ sends their linear relation to a diagonal relation. Their feature row space is therefore all of $V$. The finite-feature lemma supplies only the ideal $(V)$ here. The independently established positive definite witnesses exclude a different uniformly bounded ideal representation of the entire family as well.

With all $x$ generators preceding all $y$ generators, moving the $y$ factors in a degree-$2q$ Gaussian term past later $x$ factors contributes $(-1)^{q(q-1)/2}$; the remaining alternating sum is the determinant. This verifies the coefficient formula. Equal-index extraction followed by replacement of matched occupation by one physical generator is a different operation from extracting one fixed auxiliary occupation in the accepted Gaussian source.

The diagonal projection is not an algebra homomorphism: the even matched elements $x_i y_i$ commute, whereas their proposed images $e_i$ anticommute. There is also no general multiplication identity under the natural normalized coefficient projection. For diagonal $L$, write the commuting matched occupations as $z_i=x_i y_i$ and project $z_I$ to $e_I$. Multiplication by its degree-$q$ coefficient gives the same positive insertion weight on either side of a disjoint ordered support in the commuting algebra, while exterior insertion has opposite signs before and after a $q$-set because $q$ is odd. For $N\ge q+1$ these two choices rule out that operator identity.

The accepted reading of “does not intertwine” is this failure of the natural general multiplication identification. It is not an assertion that no separately constructed linear chain map, special degeneracy, or different Gaussian-based construction can exist. The source supplies no such separate construction, and the fixed-auxiliary factorization cannot be imported through this projection alone.

## All-flag cone and transfer

For $C=D+uB$ and a form $v+uw$, oddness of $D$ and evenness of $B$ give

$$
C(v+uw)=Dv+u(Bv-Dw).
$$

Multiplication by $B$ preserves $D$-cycles and $D$-boundaries. Projection to $v$ therefore gives exactly the kernel in equation (4) of the balanced source, while classes represented by $u$ multiples have precisely its cokernel ambiguity. The degrees $p-q$, $p-1$, $p$, and $p+q-1$ are correct.

The sequence implies $b(D)\le b(C)\le b(D)+1$. Starting at $C_0=0$, every increment along any chosen quotient flag is zero or one. If the final bottom is $r$, all $r$ increments must be one, so $b(C_k)=k$ for every stage of every such flag. Conversely, when $b(C_{k-1})=k-1$, the cokernel vanishes at degree $k-1$, and vanishing of that degree is exactly injectivity of the map in equation (6). The upper bound $b(C_k)\le k$ then gives the claimed equivalence. No generic injectivity premise is smuggled into this criterion.

The direct boundary check for $u\alpha$ is valid: a prospective boundary has $Dv=0$ with $\deg v=b+1-q<b$, so $v=Dz$; the remaining equation makes $\alpha=D(Bz-w)$. Iterating this injection under saturation proves survival of the volume of $U$, up to its immaterial ordering sign. A volume cycle without saturation would not suffice.

The filtration model includes all positive $U$-degree coefficients. The $d_j$ have bidegree $(j,q-j)$ and anticommute, since each has odd total degree. The first differential is the cochain Koszul differential for commuting even multiplication operators on $\Lambda W$.

A contraction onto $H(d_1)$ can be chosen by bigraded splittings of cycles and boundaries, with $h^2=hi=\pi h=0$ and $d_1h+hd_1=1-i\pi$. Its bidegree is $(-1,1-q)$. Since $h\delta$ raises $U$-degree by at least one, its inverse series terminates. With this homotopy convention the correct transferred differential is exactly

$$
D=\pi\delta(1+h\delta)^{-1}i.
$$

For $n+1$ insertions, the net bidegree is $(s,q-s)$ with $s=\sum j_a-n$, as claimed. The total degree remains $q$, but $s$ need not be at most $q$. A map into the volume bidegree $(r,0)$ can consequently originate at $(r-s,s-q)$, which requires $s\ge q$. This verifies both cautions: the original coefficient support does not rule out every transferred boundary into the volume, and a pure-$U$ coefficient term alone does not identify an actual full boundary. The cone and transfer statements retain incoming images throughout.

## Cubic zero quotient

The dimension-seven greedy argument is correct on the dual alternating trilinear form. An isotropic $k$-plane imposes at most $\binom k2$ linear equations on the next vector. For $0\le k\le3$, the solution dimension is at least $7-\binom k2>k$, so an isotropic four-plane exists and yields a quotient of dimension four.

The stronger dimension-eleven assertion is also proved, over $\mathbb C$, by the supplied incidence witness. The first three $B_i$ give twelve distinct cubic monomials containing a full pair $12$, $34$, or $56$. The other eight triples contain one element from each pair. Direct exterior multiplication gives the two lists in the source with their stated signs, and these lists cover all eight remaining triples. Thus the normal derivative from $\operatorname{Hom}(U,W)$ onto $\Lambda^3W$ is surjective.

The incidence is the total space of the kernel vector bundle of the quotient map to $\Lambda^3(V/U')$. It is smooth, and the surjective differential at the displayed point makes its projection dominant over $\mathbb C$. The same incidence is closed in the product of coefficient space with a projective Grassmannian, so that projection is proper and has closed image. Its dense image is therefore the entire coefficient space. This proves the assertion for every complex cubic, including nongeneric ones. It does not assert the existence of a real quotient for every real cubic.

The resulting ideal ranks at most three and five apply to every strong seed in dimensions seven and eleven. Since their bottom degrees are three and five and $b\le\ell$ for minimal containing-ideal dimension $\ell$, equality holds there.

## Restricted cubic coherence

An unrestricted nonempty open subset of the fifteen-dimensional strong coefficient space need not meet the required double family. The new argument correctly avoids that inference.

The space

$$
X=\{(D,A,\omega)\in S_7\times S_{11}\times\mathbb A^{49}:F_{D,D}(\omega)\text{ is invertible}\}
$$

is a nonempty open subset of an irreducible product. The intrinsic cohomology maps define the same open condition in overlapping pivot charts. Its projection has image $L_7\times S_{11}$. Every point gives the strong double $B(D,\omega)=D(x)+D(y)+z\omega$.

Each of the additional four required conditions is nonempty open on this same space.

* The condition $A\in L_{11}$ is nonempty because the $A$ factor is unrestricted.
* The edge condition $(D,A)\in E_{7,11}$ meets $L_7\times S_{11}$ by irreducibility of $S_7\times S_{11}$ and nonemptiness of the two opens; surjectivity of the projection supplies its preimage in $X$.
* The condition $B(D,\omega)\in L_{15}$ is nonempty by accepted self-fusion closure applied to a self-compatible seven-dimensional seed. The chosen nonzero fusion parameter can be absorbed into $\omega$, remaining inside $X$.
* The edge condition $(A,B(D,\omega))\in E_{11,15}$ has an actual point in this restricted space. Section 1 of the accepted compatibility source fixes the fifteen-form to the $G_2$ double at fusion parameter one. Section 5 explicitly fixes both physical exterior forms and varies only outer coupling coefficients. The final independent review accepts compatibility for precisely that fixed eleven-form and fixed canonical double.

The final point is stronger than unrestricted nonemptiness of $E_{11,15}$ and is the essential restricted-family input. It is imported as accepted, without replaying its finite arithmetic. The finite intersection of all the nonempty opens in irreducible $X$ is nonempty, so the coherent triple is justified.

The ideals are retained literally: the two copies of a rank-three ideal for $D$ together with $z$ contain $D(x)+D(y)+z\omega$ for every $\omega$. Their sum has dimension seven. Strongness gives bottom seven, so its minimal ideal dimension is exactly seven. No theorem about the generic zero quotient of an arbitrary fifteen-variable cubic is needed.

## Fusion and dimension assembly

For strong inputs in dimensions $n_i=2m_i+1$ with containing subspaces $U_i$ of dimensions $m_i$, every permitted fused coefficient

$$
D_1+D_2+tz\omega
$$

belongs to $(U_1\oplus U_2\oplus\mathbb Cz)$, independently of $t$ and $\omega$. The generating dimension is $m_1+m_2+1$, exactly the bottom degree of a strong output. Hence all parameter choices in accepted finite compatibility closure preserve the required ideal bound; changes of linear coordinates preserve its dimension as well.

The coherent seed triple gives two separate cliques, $\{7,11\}$ and $\{11,15\}$, each with its loops. No $7/15$ edge is used. At a perfect binary tree with $L=2^k$ leaves, their respective scaled dimensions cover every integer in $[2L,3L]$ and $[3L,4L]$. These intervals cover $[2L,4L]$, and successive powers of two meet. Finite closure is used only finitely many times for any requested dimension. Thus every strong dimension $n\equiv3\pmod4$, $n\ge7$, has a witness with minimal containing-ideal dimension $(n-1)/2$. The volume cubic supplies $n=3$. These intermediate strong ideals are not being mislabeled as the final balanced ideals at the same odd dimension.

The final parity assembly is correct, including its endpoint cases.

* For $N\equiv0\pmod4$, a spectator added to the strong $(N-1)$-dimensional form gives bottom and ideal dimension $(N-2)/2$ and support $[r,r+2]$. This includes $N=4$.
* For $N\equiv2\pmod4$, the disjoint sum of a three-volume and a strong $(N-3)$-dimensional form has tensor-product cohomology, bottom $1+(N-4)/2=(N-2)/2$, ideal dimension $r$, and support $[r,r+2]$. The case $N=6$ uses two volumes and does not require a nonexistent smaller strong seed or a compatibility edge involving the three-volume.
* For odd $N\ge5$, a spectator added to the preceding even witness retains bottom and ideal dimension $(N-3)/2$ and gives support in $[r,r+3]$.
* For $N=3$, $r=0$ and the family consists of $C=0$. Its full cohomology lies in the closed window $[0,3]$. Its nonzero-index degrees have the required RC multiplicities; the degree-zero and degree-three groups are in the zero-index residue.

All tensor assertions use the actual exterior differential with its odd-degree signs, so incoming images have already been divided out. A linear coordinate change places the constructed generating subspace at any prescribed $r$-plane $U$. Upper semicontinuity then makes simultaneous vanishing below $r$ a nonempty open condition on the affine space $(U)\cap\Lambda^3V$. The universal ideal bound gives $b\le r$ on that entire space, hence $b=r$ on the open. Duality gives the closed window, and the exact index fact gives the fixed RC cohomology formula in every nonzero-index residue.

## Higher-order scope

The full balanced ideal permits every positive $U$-degree and arbitrary $W$-coefficients. It satisfies neither the common pair-algebra hypothesis of the commuting-pair obstruction nor the restricted band below half the interaction degree in the degree-band obstruction. Their extension to this entire family would contradict the proved cubic construction.

For the pure-$U$-degree-one specialization, the pure-$W$ source in degree $r-1$ has dimension $\binom wq$ and its target has dimension $rw$, with $w=r+q-1$. Any kernel there survives because all boundaries have positive $U$-degree. Thus equation (20) is correct. At $q=3$, its right side is $r(r+2)(r-5)/6$, positive for $r\ge6$. At $q=5$, it is $r(r+4)((r+1)(r+2)(r+3)/120-1)$, positive for $r\ge4$. This demonstrates a failure of that first-page specialization, not of the full family.

No higher-order analogue of the accepted cubic mixed-port fusion is supplied. Equation (19) checks ideal membership only; it cannot establish strong cohomology or compatibility for $q\ge5$. The all-flag criterion and finite transfer are exact reductions, but neither proves their required rank conditions. The higher-order balanced problem remains open.

## Final verdict

**PASS without required source correction.** The principal-minor source proves an unbounded escape from fixed-dimensional ideal obstructions, positive definite and dense realizations of the disjoint-volume vanishing range, and the stated tridiagonal exclusion. It leaves generic central-window exactness in the full dense principal-minor family undecided.

**PASS without required source correction.** The balanced source and its component audit prove, for every $N\ge3$ and every fixed $r$-plane $U$ with $r=\lceil(N-3)/2\rceil$, a nonempty Zariski-open subset of $(U)\cap\Lambda^3\mathbb C^N$ with $b(C)=r$ and cubic GCW. The fixed-double source and literal fusion formula support the ideal-preserving construction. The all-order cone and transfer statements pass, while the positive family theorem is cubic only.

Here genericity in a structured parameter space is distinct from genericity in the full coefficient space. In odd cubic dimensions, the balanced family has nonzero closed-window endpoints because $b=r$; at dimensions congruent to three modulo four it consequently avoids the full-space strong locus. These endpoints do not violate GCW or fixed RC. Neither reviewed construction proves a new RC parameter pair, refutes generic RC, settles the cubic endpoint selector, or proves the full all-odd-$q$ conjecture.
