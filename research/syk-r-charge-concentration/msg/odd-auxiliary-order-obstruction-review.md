# Odd auxiliary order obstruction review

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian/q9_schur_criterion`). Status: **PASS**, complete analytic review of the frozen source below. No correction is required.

## Source and independence

The complete [odd auxiliary order obstruction](odd-auxiliary-order-obstruction.md) was read and checked at SHA-256 `a1f34fa4d47e474ce2eb871023f2fa55283a074670cfc0102bd6bde84bd518da`. This review covers every claim in that version, including the higher-order tables, the nonic nineteen-variable prerequisite, the smaller symplectic obstruction, and the separate torus-size calculation.

The reviewer did not contribute to the source, its discovery, or its proof writing. The disclosed prior contributors are `/root/upstream_map`, `/root/critical_pfaffian`, and `/root/critical_pfaffian/invariant_test`. Their checks are not counted as independent review. Two newly delegated, uninvolved reviewers checked narrower parts: `/root/critical_pfaffian/q9_schur_criterion/odd_auxiliary_count_review` checked every component dimension, all-order parity set, multiplicity, and torus count; `/root/critical_pfaffian/q9_schur_criterion/odd_auxiliary_closure_review` checked closure, the exact model and shift argument, and the nonic strong/depth prerequisite. Both passed. The present reviewer separately checked the complete mathematical argument and owns this whole-source conclusion.

No exterior matrix, coefficient candidate, determinant, rank trial, or earlier certificate replay was performed. The only computational check was binomial arithmetic and independent exterior-subset counting. No source, accepted aggregate, or commit was changed. The Markdown style skill is applied.

The accepted dependency bindings were rechecked unchanged:

| Source | Source SHA-256 | Complete review SHA-256 |
| --- | --- | --- |
| [Uniform one-quadratic model](odd-q-quadratic-model-reduction.md) | `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef` | `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0` |
| [Even-auxiliary stability](odd-q-larger-auxiliary-extension.md) | `0a8e625aaaed60cabcbbfc5c5cbd38985ddf11a762820674af4afe476dd35673` | `6b8af5316fc969a5296682ebb5c36f4890708cb644cee9f78585a6bfec99e23a` |
| [Nonic seed and exact-operator assembly](nonic-seed-bridge.md) | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| [General depth theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md) | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |
| [Eleven-variable septic witness](septic-eleven-auxiliary-extension.md) | `d4849dec68eb0da259cf75e15890049b0af096d255dd03af46feb2ef4f9658ab` | `55d802260b71efecc3fb8edf46ad83e673a5cb9db144ff2da9e34698dd95abe5` |

The uniform model and even-stability sources and their complete reviews were read in full. The nonic assembly and the relevant depth theorem and review arguments were checked for the exact imported hypotheses. The eleven-variable source and its complete review were checked as context; its positive certificate is not a premise of the negative theorem. No fifteen-variable positive certificate is imported.

## Exact family and excluded degree

For $q=2h+3\ge7$, $n=2m+q-2$, and an actual strong full-depth pair $(D,L)$, the accepted uniform theorem supplies the complete paired strings with bottoms $m+j,m+j+1$, length $r=h+1-j$, and strictly positive common multiplicity $a_j(m)$, for $0\le j\le h$. Its positivity theorem applies for every $m\ge1$ in the source, rather than only for a finite collection of seeds.

Every term of the displayed family has total degree $q$. The range $0\le\ell\le\min(h,k-1)$ includes every possible auxiliary coefficient of degree at least three on $X$ of dimension $s=2k+1$. In particular $A_s$ appears when $h\ge k-1$, equivalently $q\ge s$. The sole possible degree-one term is $L^{h+1}\eta_1$.

The accepted exact one-operator theorem applies to this entire family, since the same actual $L$ supplies each even old factor and every perturbing coefficient has positive auxiliary degree. On a string it gives

$$
R_r\otimes\Lambda X,\qquad R_r=\mathbf C[t]/(t^r),\qquad
\delta_h=\sum_{\ell=0}^{\min(h,k-1)}t^{h-\ell}A_{2\ell+3}.
$$

The linear term is zero because $r\le h+1$. The single old-parity sign on a string multiplies the whole differential and changes no kernel. No claim about a finite truncation of a transfer series is needed.

The ambient dimension $N=2m+q+2k-1$ is even. Its integer GCW is exactly $[m+k,m+q+k-1]$, and its last excluded lower degree is $p_-=m+k-1$. The uniform smaller-model identity requires support $[k,k+q-2]$ on dimension $q-3+s$. Ordinary GCW there is $[k-1,k+q-1]$, so it would be insufficient by one degree at each end.

For a lower-bottom string at deficit $j$, the source at $p_-$ is

$$
E_{h,j}=\bigoplus_{i=0}^{\min(h-j,\lfloor d_j/2\rfloor)}t^i\Lambda^{d_j-2i}X,
\qquad d_j=k-1-j.
$$

The Frobenius top is $s+2(r-1)=q+2d_j$. Thus the degree-$d_j+q$ target is perfectly dual to this entire source. Exchanging homogeneous $u,v$ in the trace pairing $[t^{r-1}\operatorname{vol}_X](u\delta_hv)$ gives sign $(-1)^{d_j^2+2qd_j}=(-1)^{d_j}$. The map is alternating when $d_j$ is odd, with dimension exactly the sum in source equation (7). An odd dimension therefore forces a kernel for every actual coefficient tuple.

For $k=5,6,7$ and every $q\ge7$, the physical incoming degree satisfies $p_--q=m+k-1-q<m$. Hence no incoming class in the exact model can kill these kernels. Independent strings contribute additively. Exterior duality gives the equal defect at $N-p_-=m+q+k$, also one degree outside GCW. This establishes source equation (8), including its stated lower-bound rather than exact-defect scope.

## Complete component and parity check

The source formula above was checked for every permissible $j$. A component $t^i\Lambda^{d_j-2i}X$ first occurs when $h\ge j+i$. The following table records the complete source evolution; the dimensions at the last stage remain fixed for all later $h$.

| $s$ | $j$ | Source at $h=2$, or at first occurrence | Every later addition |
| ---: | ---: | --- | --- |
| 11 | 0 | $\Lambda^4X\oplus t\Lambda^2X\oplus t^2\mathbf C$, $386$ | None |
| 11 | 1 | $\Lambda^3X\oplus tX$, $176$ | None |
| 11 | 2 | $\Lambda^2X$, $55$ | $t\mathbf C$ at $h=3$, total $56$ |
| 11 | 3 | $X$, $11$, at $h=3$ | None |
| 11 | 4 | $\mathbf C$, $1$, at $h=4$ | None |
| 13 | 0 | $\Lambda^5X\oplus t\Lambda^3X\oplus t^2X$, $1586$ | None |
| 13 | 1 | $\Lambda^4X\oplus t\Lambda^2X$, $793$ | $t^2\mathbf C$ at $h=3$, total $794$ |
| 13 | 2 | $\Lambda^3X$, $286$ | $tX$ at $h=3$, total $299$ |
| 13 | 3 | $\Lambda^2X$, $78$, at $h=3$ | $t\mathbf C$ at $h=4$, total $79$ |
| 13 | 4 | $X$, $13$, at $h=4$ | None |
| 13 | 5 | $\mathbf C$, $1$, at $h=5$ | None |
| 15 | 0 | $\Lambda^6X\oplus t\Lambda^4X\oplus t^2\Lambda^2X$, $6475$ | $t^3\mathbf C$ at $h=3$, total $6476$ |
| 15 | 1 | $\Lambda^5X\oplus t\Lambda^3X$, $3458$ | $t^2X$ at $h=3$, total $3473$ |
| 15 | 2 | $\Lambda^4X$, $1365$ | $t\Lambda^2X$ at $h=3$, total $1470$; $t^2\mathbf C$ at $h=4$, total $1471$ |
| 15 | 3 | $\Lambda^3X$, $455$, at $h=3$ | $tX$ at $h=4$, total $470$ |
| 15 | 4 | $\Lambda^2X$, $105$, at $h=4$ | $t\mathbf C$ at $h=5$, total $106$ |
| 15 | 5 | $X$, $15$, at $h=5$ | None |
| 15 | 6 | $\mathbf C$, $1$, at $h=6$ | None |

Only $j=1,3$ have odd tested degree for $s=11$. The first has dimension $176$ for all $h\ge2$; the second is the odd eleven-dimensional source beginning at $h=3$. On the latter, terms with $\ell<3$ vanish by the $t$ truncation, the $\ell=3$ term is $t^{h-3}A_9$, and terms with $\ell>3$ vanish after multiplication by $x\in X$ by exterior degree. Thus source equation (9) is exact even when $A_{11}$ is present.

For $s=13$, the alternating rows $j=0,2,4$ have dimensions $1586$ throughout, $286\to299$ at $h=3$, and $13$ from $h=4$, respectively. For $s=15$, the alternating rows $j=1,3,5$ have dimensions $3458\to3473$ at $h=3$, $455\to470$ at $h=4$, and $15$ from $h=5$. All scalar additions to the other rows have also been retained in the table; odd dimension alone is not an obstruction for their symmetric pairing.

It follows exactly that

| $s$ | $h=2$ | $h=3$ | $h=4$ | Every $h\ge5$ |
| ---: | --- | --- | --- | --- |
| 11 | $\varnothing$ | $\{3\}$ | $\{3\}$ | $\{3\}$ |
| 13 | $\varnothing$ | $\{2\}$ | $\{2,4\}$ | $\{2,4\}$ |
| 15 | $\varnothing$ | $\{1,3\}$ | $\{1\}$ | $\{1,5\}$ |

This is an all-$h$ conclusion: the truncation bound exhausts every component, including the final scalar at $s=15,j=6,h=6$, which cannot change the alternating-row set. It is not an extrapolation from finitely many numerical ranks. Consequently the source's precise lower bounds are

$$
h_F^{m+4}=h_F^{m+q+5}\ge a_3(m)>0\qquad(s=11,\ q\ge9),
$$

$$
h_F^{m+5}=h_F^{m+q+6}\ge
\begin{cases}a_2(m),&q=9,\\a_2(m)+a_4(m),&q\ge11,\end{cases}
\qquad(s=13),
$$

$$
h_F^{m+6}=h_F^{m+q+7}\ge
\begin{cases}a_1(m)+a_3(m),&q=9,\\a_1(m),&q=11,\\a_1(m)+a_5(m),&q\ge13,\end{cases}
\qquad(s=15).
$$

All indices and strictly positive multiplicities agree with the accepted uniform theorem. The empty septic sets prove no positive witness by themselves.

## Stability comparison and closure

The exact source-stability hypothesis is $r_0=h_0+1-j>\lfloor d_j/2\rfloor$. Under this hypothesis the old source contains every possible component of degree $d_j$. Setting new coefficients to zero gives $\delta_h=t^{h-h_0}\delta_{h_0}$. Every surviving old output power remains below the new truncation exponent, while every old discarded power remains discarded, so the target shift is injective on the old target. The required source identification fails when new components enter.

At septic $h_0=2$, the $s=11$ rows $j=0,1$ satisfy this condition, $j=2$ does not, and $j=3$ is absent. At $s=15$, lengths $3,2,1$ fail the strict inequality for respective degrees $6,5,4$. These are the actual odd-auxiliary source degrees; the comparison does not substitute the different even-auxiliary tested degree. New coefficient choices cannot fix the later alternating blocks, since their required nonsingularity loci are empty. Source stabilization and intersection of finitely many open conditions cannot change that fact.

For fixed $q,m$, existence of one old strong full-depth pair makes the good locus a nonempty open in the irreducible full $(D,L)$ parameter space. Strongness fixes the cohomology dimensions, and the depth injections are open on those cohomology bundles. The good locus times the full auxiliary coefficient space is therefore dense.

For every parameter value, including bad old pairs,

$$
h_F^p=\dim\Lambda^p(V\oplus X)-\operatorname{rank}d_{p-q}(F)-\operatorname{rank}d_p(F).
$$

The rank sum is the rank of a polynomial block-diagonal matrix. Thus a fixed lower bound on $h_F^p$ is closed and extends from the dense good product to the entire same structured family. This argument preserves the positive multiplicity constant computed on the good locus. It does not assert a string decomposition or absence of incoming boundaries at a bad pair. If good-pair existence is unknown, the closure conclusion is conditional; the obstruction for any supplied good pair remains valid.

## Nonic nineteen-variable prerequisite

For $q=9,n=19$, the strong bottom is $m=6$ and the required support is $[6,13]$. The critical map $D:\Lambda^5\mathbf C^{19}\to\Lambda^{14}\mathbf C^{19}$ has no incoming source and is alternating of even size $\binom{19}{5}=11628$. Its nonsingularity is equivalent to strongness: lower kernels would survive suitable right-wedging to degree five, and exterior duality removes the upper forbidden degrees. The even size permits this criterion but supplies no existence proof.

The accepted seventeen-variable nonic pair has cohomology bottom five, critical source degree four, and depth three. These distinct degrees are used correctly. Adding two variables gives $d=1,h=3$, with $d+2h=7\le q-1=8$. At target bottom six, the three weighted cones have sources $6,7,8$, powers $3,2,1$, and spectator cokernel targets $3,2,1$, all below the actual old bottom five. The accepted depth theorem therefore provides a nonempty common depth open. Conditional on independent strong nineteen-variable existence, it intersects the strong target open and the open of rank-eighteen quadratics. One actual pair then has all three injections in source equation (16). No depth property of a particular prospective torus witness is inferred.

This premise uses the independently accepted seventeen-variable pair and does not require a newer twenty-one-variable seed. It does not prove the missing nineteen-variable strong seed.

## Nonic thirteen-auxiliary obstruction

At $h=3,k=6$, the four complete primitive critical sources have dimensions $(1586,794,299,78)$. The $j=2$ source is $\Lambda^3X\oplus tX$, so its $299$-dimensional pairing is alternating for every coefficient tuple. Direct alternating-binomial Euler arithmetic at $q=9,n=19$ gives

$$
(h^6,h^7,h^8,h^9)=(23256,49419,75411,92358),
$$

$$
(a_0,a_1,a_2,a_3)=(23256,26163,25992,16947).
$$

For example these four cohomology dimensions are respectively $\binom{19}{6}-\binom{19}{4}$, $\binom{19}{7}-\binom{19}{3}$, $\binom{19}{8}-\binom{19}{2}$, and $\binom{19}{9}-\binom{19}{1}-1$. Their successive differences are the listed multiplicities. The resulting physical dimension is $32$, its required GCW is $[12,20]$, and the precise obstruction is $h_F^{11}=h_F^{21}\ge25992$. Its extension to every old coefficient choice retains the independent old-seed existence premise.

The smaller model has a six-dimensional symplectic factor and thirteen auxiliary variables. Its primitive multiplicities are

$$
\binom6j-\binom6{j-2}=(1,6,14,14),\qquad j=0,1,2,3.
$$

Its complete degree-five source dimension is indeed

$$
1586+6\cdot794+14\cdot299+14\cdot78=11628.
$$

Multiplication by $C'=A_9+\omega A_7+\omega^2A_5+\omega^3A_3$ preserves each primitive string copy. Its fourteen copies of the odd $299$ block therefore give at least fourteen independent degree-five kernel vectors for every restricted coefficient choice. Since $5<9$, no boundary enters. This directly proves singularity for that restricted nineteen-variable family, even though the total alternating source size is even. It does not prove singularity for unrestricted nineteen-variable nonics.

## Separate torus count

Independent subset enumeration with weights $-9,-8,\ldots,9$ gives exactly $2934$ weight-zero nine-subsets. Five-subset weights range from $-35$ to $35$, with symmetric multiplicities. The complete nonnegative list is

$$
\begin{aligned}
&(414,414,408,402,390,379,362,346,325,306,283,262,\\
&238,217,194,174,152,134,115,99,83,70,57,47,37,30,\\
&23,18,13,10,7,5,3,2,1,1).
\end{aligned}
$$

It satisfies $c_0+2\sum_{w=1}^{35}c_w=11628$. For a weight-zero coefficient, the critical pairing has entries only between opposite source weights because the top volume also has weight zero. It therefore suffices for a future torus criterion to retain one square block for each positive weight and the zero block, thirty-six in all. The zero block is alternating of even size $414$; every nonzero-weight block must also be nonsingular for a successful certificate.

The largest size is $414$, and direct sums over the retained list give

$$
\sum_{w=0}^{35}c_w^2=1821813,\qquad
\sum_{w=0}^{35}c_w^3=627028503.
$$

Two-byte entry arrays consequently require $3643626$ bytes. The source correctly presents this as a raw representation size, not a process-memory or runtime bound. The subset calculation generated no coefficient values or exterior-matrix entries and evaluated no rank or determinant. These counts alone do not establish a torus witness.

## Conclusion

The frozen source passes in full. For each $s=11,13,15$ and every odd $q\ge9$, an unavoidable odd-dimensional alternating primitive block obstructs GCW for the complete one-quadratic family built from an actual strong full-depth old pair. Conditional on nonempty old good locus, the stated quantitative bound extends to every coefficient choice in that same family. All permitted higher auxiliary coefficients and the linear term have been accounted for.

The proposed nonic nineteen-variable seed plus thirteen-auxiliary route cannot close dimension thirty-two through this family, even if the separate strong seed exists. The smaller restricted symplectic model fails for the same exact block reason. Unrestricted nineteen-variable strong existence, constructions with additional independent old operators, and universal RC remain unresolved by this source. The accepted septic eleven-variable witness is compatible with the result; septic fifteen-variable success is unnecessary to every negative conclusion.
