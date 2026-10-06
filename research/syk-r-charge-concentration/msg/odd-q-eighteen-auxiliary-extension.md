# A fixed eighteen-variable extension at every odd order at least seven

Date: 2026-10-06. Author: `/root/upstream_map`. Status: complete analytic theorem, frozen for fresh whole-source review. The parent requested the uniform lift after the separate nonic and septic eighteen-variable assemblies passed review. The author derived the new scalar repair; the parent and contributor `/root/upstream_map/linear_auxiliary_scope`, with its child `/root/upstream_map/linear_auxiliary_scope/cone_extension`, independently checked the repair, complete deficit list, and finite fixed-tuple argument. These participants are contributors, not fresh reviewers. No rank calculation, numerical probe, certificate replay, immutable input edit, or change to an earlier frozen source was made.

## Statement

There is one fixed tuple on $X=\mathbb C^{18}$,

$$
A_{2j+3}\in\Lambda^{2j+3}X,
\qquad 0\le j\le7,
\tag{1}
$$

such that for every odd $q=2h+3\ge7$ and every actual strong full-depth pair $(D,L)$ at that order, with $\dim V=2m+q-2$, the actual form

$$
\boxed{F=D+\sum_{j=0}^{\min(h,7)}L^{h-j}A_{2j+3}}
\tag{2}
$$

satisfies

$$
\boxed{\operatorname{supp}H_F\subseteq[m+8,m+q+8].}
\tag{3}
$$

This is GCW in dimension $\dim V+18=2m+q+16$, and therefore gives the accepted RC conclusion there. The tuple is independent of $q,m,D,L$. The theorem retains the strong full-depth premise; it does not produce all such old pairs or prove strongness or depth of the output.

The separately frozen uniform twelve-, fourteen-, and sixteen-variable theorem remains unchanged. The new analytic step here is the repair of the additional scalar source in one stable eighteen-variable block. The accepted nonic product certificate and septic strong-seventeen certificate remain imported premises; neither is recomputed.

## Deficit and stable nonic input

The reviewed exact one-quadratic reduction labels a block by

$$
j=h+1-r,
\qquad v_j=2j+3,
\qquad a_j=7-j.
\tag{4}
$$

Here $r$ is its length, $v_j$ its lowest coefficient degree, and $a_j$ the maximal excluded source degree. Only $0\le j\le\min(h,7)$ matters. For $h\ge3$, all $a_j\le7<q$, so there are no incoming model maps in these degrees. Injection at the maximal degree gives every lower injection by right-wedging a hypothetical nonzero kernel to the maximal degree.

At $q=9$, the accepted eighteen-variable nonic assembly gives all four required block injections. Two facts from that proof are used below.

* The longest block has length four and source degree seven, with source components $\Lambda^7X$, $t\Lambda^5X$, $t^2\Lambda^3X$, and $t^3X$. This already contains every component possible at that degree.
* The next block has length three and source degree six. It has an actual witness with its septic coefficient zero, obtained from a quintic-nine-form pair described in the next section.

For the deficit-zero block at every $h\ge3$, set auxiliary coefficients of degree above nine to zero and multiply the accepted differential by $t^{h-3}$. Its new length is $h+1$. The source remains identical, and multiplying each old target power by $t^{h-3}$ embeds it into the new truncated module. Thus the accepted nonic injection proves nonemptiness of the deficit-zero injection open at every higher order. The specialization is only an actual witness; the final tuple need not have those higher coefficients zero.

## An actual quintic-nine-form pair

The accepted nonic eighteen-variable proof establishes a nonempty open of pairs

$$
A\in\Lambda^5X,\qquad C\in\Lambda^9X
$$

with

$$
\ker(A:\Lambda^6X\to\Lambda^{11}X)=AX,
\qquad
P=AC:\Lambda^2X\xrightarrow{\sim}\Lambda^{16}X,
\qquad
C:\Lambda^4X\hookrightarrow\Lambda^{13}X.
\tag{5}
$$

For clarity, the pair-space argument is short. Accepted quintic GCW on eighteen variables has support $[7,11]$, yielding the kernel identity in (5) and surjectivity of $A:\Lambda^9X\to\Lambda^{14}X$. The latter also follows by duality from the accepted degree-four injection. For a symplectic quadratic $\omega$, choose a lift $C$ of $\omega^7$, so $AC=\omega^7$. Lefschetz makes this product an isomorphism on $\Lambda^2X$.

Consequently the product determinant open is nonempty in the full pair space. Intersect it with the quintic-GCW open and the independent nonempty nine-form degree-four injection open, whose short-range cutoff is $18=9+2\cdot4+1$. This gives one pair satisfying (5); the specially chosen lift need not already satisfy the latter condition. Product injection on degree two implies product injection on vectors, by wedging a hypothetical nonzero vector kernel with an independent vector.

The quintic input is an already reviewed premise of the bound nonic source. Its complete review derives it by adding a spectator to the accepted strong quintic on seventeen variables and binds the original existence, final composition review, and root checkpoint. No new quintic existence or finite certificate is asserted here.

## The new scalar repair

On $R_4\otimes\Lambda X$, where $R_4=\mathbb C[t]/(t^4)$ and $|t|=2$, consider the actual degree-eleven differential

$$
\delta_0=tC+t^3A.
\tag{6}
$$

Write its degree-six source as

$$
u=\alpha+t\beta+t^2\gamma+t^3c,
\quad
(\alpha,\beta,\gamma,c)
\in\Lambda^6X\oplus\Lambda^4X\oplus\Lambda^2X\oplus\mathbb C.
$$

Its nonzero rows are

$$
tC\alpha,
\qquad t^2C\beta,
\qquad t^3(A\alpha+C\gamma).
\tag{7}
$$

If these vanish, left multiplication of the last row by $A$ gives $P\gamma=0$, hence $\gamma=0$. The kernel identity in (5) gives $\alpha=Ax$ for some $x\in X$. The first row is then $CAx=-Px=0$, so $x=0$ by product vector injection. The middle row and the last condition in (5) give $\beta=0$. The scalar $c$ never appears. Thus

$$
\boxed{\ker(\delta_0\text{ in degree }6)=\mathbb Ct^3.}
\tag{8}
$$

Choose an actual eleven-form

$$
E\notin A\Lambda^6X+C\Lambda^2X.
\tag{9}
$$

Such forms exist, since

$$
\dim(A\Lambda^6X+C\Lambda^2X)
\le\binom{18}{6}+\binom{18}{2}
=18564+153=18717
<31824=\dim\Lambda^{11}X.
$$

In the actual family

$$
\delta_\varepsilon=\varepsilon E+tC+t^3A,
\tag{10}
$$

the first variation sends the kernel generator $t^3$ to $t^3E$. Every top component of an image vector under (7) lies in the subspace excluded in (9). Therefore $t^3E$ lies outside the full image of the baseline map. This is a nonzero map from its one-dimensional kernel to its cokernel.

Choose a source complement to that kernel and target coordinates giving an invertible minor on the old image. Add a target functional annihilating the old image and nonzero on $t^3E$. The maximal minor using that functional has a nonzero coefficient of $\varepsilon$: it is the old nonzero minor times that functional value, up to a fixed basis sign. Thus (10) is injective in degree six for generic $\varepsilon$. No evaluation of that matrix or minor is needed.

There is no incoming differential in degree six because the differential degree is eleven. This proves a nonempty actual coefficient open for the deficit-one block at $q=11$, including its additional scalar source. Its source contains every possible component of degree six. Multiplication of (10) by $t^{h-4}$ therefore gives the same source injection, followed by target inclusion, for every $h\ge4$ and length $r=h$. At $h=3$, the shorter length-three case is already supplied by the accepted nonic assembly.

## Every remaining block

For $j=2,3,\ldots,7$, the parameters in (4) satisfy

$$
18=v_j+2a_j+1,
\qquad 0\le a_j<v_j,
\qquad 9\le v_j+2.
$$

The reviewed bounded primitive-block theorem consequently supplies an actual witness

$$
C_{v_j}(\lambda+t)^{r-1}
$$

for the required injection at each existing length $r=h+1-j$. Its total degree is $v_j+2r-2=q$, so its coefficients are permitted forms in (1). The complete pairs $(v_j,a_j)$ are

$$
(7,5),(9,4),(11,3),(13,2),(15,1),(17,0).
$$

The theorem applies to the actual length even when that length has not yet acquired all possible source components. Indices $j>h$ are absent. Hence the longest-block lift, the new deficit-one repair, and this list cover every required block for all $q\ge9$.

## Septic boundary exactness

At $q=7$ one must retain an incoming boundary: the longest required source degree is seven, equal to the differential degree. The accepted septic eighteen-variable criterion and its completed premise-discharge addendum provide a nonempty open in the actual cubic-quintic-septic coefficient space with

$$
\begin{array}{c|c|c}
\text{Length}&\text{Maximal source degree}&\text{Property}\\\hline
1&5&\text{injective}\\
2&6&\text{injective}\\
3&7&\ker\delta=\mathbb C\delta(1),\quad\delta(1)\ne0.
\end{array}
\tag{11}
$$

Here $\delta=A_7+tA_5+t^2A_3$. Its degree-seven kernel is precisely its incoming scalar image, so its cohomology there is zero. The accepted boundary-shadow lemma proves all lower injections from this one-dimensional kernel: a nonzero degree-six cycle has a vector-wedge image of dimension at least two and cannot lie in that kernel line; smaller cycles propagate to degree six. Ordinary propagation from a top injection would be invalid at degree seven and is not used.

The completed source proves (11) in the actual shared coefficient family. Its relative block statements do not depend on the old seed's bottom degree or multiplicities. They therefore apply to every strong full-depth septic pair, and their inverse images in the full space of tuples (1) are nonempty opens. The one incoming line remains part of the exact cohomology model.

## One fixed tuple and physical conclusion

Let

$$
\mathcal P_{18}=\bigoplus_{j=0}^7\Lambda^{2j+3}X.
$$

For each of the finitely many $h=2,3,\ldots,7$, the preceding proofs make every required cohomology-vanishing condition a nonempty open in this same irreducible space. At $h=2$ use (11), including its boundary; at higher $h$ use the injection opens. Their finite intersection is nonempty. Choose a tuple there.

At $h=7$, the length of deficit $j$ is $r_7=8-j=a_j+1$, so its source contains every component possible in degree $a_j$. For all $h\ge7$, no auxiliary coefficient above degree seventeen occurs, and

$$
\delta_h=t^{h-7}\delta_7.
$$

The same source identification and target inclusion preserve every required injection. Thus the chosen tuple works for every $h\ge2$; no infinite intersection is used.

The exact support reduction gives the required lower cohomology vanishing, including the septic boundary quotient. Actual exterior duality supplies the upper bound, yielding (3). Rank semicontinuity in the full physical coefficient space gives generic GCW, and the accepted residue-index implication gives RC whenever the assumed old pair exists. The output is not asserted strong or available for repeated use as a new seed.

## Frozen dependency

* Uniform support: `msg/odd-q-quadratic-model-reduction.md`, SHA-256 `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef`; complete review SHA-256 `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0`.
* Bounded lower-form witness: `msg/bounded-primitive-block-injection.md`, SHA-256 `34a1901f58435e17dec06c052c5ab2f9ac1d789686c83ae33232bf1c68831226`; complete review SHA-256 `7f66e977fd2683a1a4b4af768a811987a9862e3dc9d6bcab9f2a1547c2e9ece2`.
* Complete nonic eighteen-variable map source: `msg/nonic-auxiliary-eighteen-progress.md`, SHA-256 `16792d6644cf48667887849ee57f9dc68ee4d04ca39659a40df6a1af1a996598`; complete review `msg/nonic-auxiliary-eighteen-review.md`, SHA-256 `813dc326bfcdcde76cb0eb31d725476677083a956e0f6f261435a1e57dbcb90d`. Its literal longest-map injection, length-three pair construction, and accepted quintic specialization are the imported conclusions. Its physical nonic seed is not a premise of the abstract lift.
* Complete septic criterion: `msg/septic-eighteen-auxiliary-criterion.md`, SHA-256 `a524099ccca39b6655d0287886514fbb237ee1d4993785cbda48adfb787bcad6`; complete review SHA-256 `3bb93369bc34de7fb234131f37cab3c56ed444a9820c6c848c9f33b1402b09ec`.
* Completed discharge of both septic premises: `msg/septic41-completion-addendum.md`, SHA-256 `d04c057664c234f9162f2479fd10bf7f8f03c77cac86e7b89168386b3ad7fcf4`. This source-bound acceptance imports the independently replayed rank-3042 product and the independently replayed strong-seventeen seed with its complete depth and length-two consequence. Neither transitive certificate is rerun here.

All complete direct proof and review texts were read. Fresh uninvolved whole-source review is required before promotion of this uniform theorem. The result adds a uniform eighteen-auxiliary mechanism under the old-pair hypothesis; it does not establish universal strong-seed existence or unrestricted RC.
