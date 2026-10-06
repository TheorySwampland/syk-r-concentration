# Complete review of the strong quintic25 criterion and companion reduction

Date: 2026-10-06. Reviewer: Lacia (`/root/critical_pfaffian/q9_schur_criterion`). **PASS without correction for all three frozen sources below.** The exact physical extension criterion, the necessary four-quadratic condition and its smaller alternating model, and the spin-two repair with its conditional completion argument are valid. No strong25 witness or new RC dimension follows without the existence hypotheses that the sources explicitly leave unresolved.

## Source binding and independence

The entire three-source package was read and checked after its freeze. The recomputed hashes are:

| Source in `msg/` | SHA-256 |
| --- | --- |
| [strong-quintic25-progress.md](strong-quintic25-progress.md) | `9bfc2ba4f68d1dd78e7dd606ba1aa64f44957502baf3b23ae09d3c4bb3c094da` |
| [strong-quintic25-four-quadratic-reduction.md](strong-quintic25-four-quadratic-reduction.md) | `8f8c2efd5936544c14350a640284fd9284335060e60d472439712ade41ed0456` |
| [strong-quintic25-spin-two-repair.md](strong-quintic25-spin-two-repair.md) | `5ba7a8f55e8e572aaf2d64f1363b0dcf9465ea973461f2f9fa785606203cad36` |

This reviewer did not derive, draft, or perform a pre-freeze component check of these sources. Previous reviews of other critical-degree and seed-bridge sources are disclosed background, not contributions to this package. Fresh narrow checks were delegated after freeze to `strong25_fourq_review` and `strong25_spin_review`; both returned PASS without correction. Their supplementary checks supported the audit, while this reviewer read and checked the complete package and its assembly. The contributors' earlier component checks are not counted as independent acceptance.

The following direct input and completed review were read in full, and their current hashes were checked. Paths beginning with `work/` are relative to `input/upstream/`.

| Input or review | SHA-256 |
| --- | --- |
| `work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md` | `cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3` |
| `work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md` | `57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8` |
| `work/strong-hyperplane-jordan-audit.md` | `ce559bbf8071972b54e7c737c8dbae1c192ec6d36e3c7e0a132fc01f3c8b7f73` |
| `work/quintic21-uniform-quotient-avoidance-rank-fourteen.md` | `1cf3019f0418388c71798d9c7a75f7413e6470af1596cfac7b6c5b3bd64968c3` |
| `work/quintic21-uniform-quotient-avoidance-rank-fourteen-fresh-review.md` | `304f5dba5e976ef32052921f94ab162b83b80e72ea5b63f345ea7988fcd112de` |
| `msg/quintic38-odd-auxiliary-parity.md` | `34c40e71c9aec0a9fc2dd8f79fc01c179eeca1405c67fa17def27291b556a11b` |
| `msg/quintic38-odd-auxiliary-parity-review.md` | `cd293a93f137ad9fbf0a87722a27b08dc61a8817d97826e176a38547ff30fb27` |

The hyperplane document is itself the accepted independent Jordan audit. Strong21 existence and the historical finite certificates underlying the inherited quadratic property are used at their accepted scope. They were not replayed. The accepted RC38 bridge, including its actual thirteen-variable cubic input, remains conditional on a new strong25 seed.

The three archive comparisons in the main source and their complete acceptance reports were also read and hash-checked:

| Context source in `work/` | Source SHA-256 | Complete review and SHA-256 |
| --- | --- | --- |
| `quintic-four-spectator-fixed-cone-and-gauge-primary.md` | `11b3030377d6ae5194e054689bd4e4f526186db7753eb2cedc758761c8d33bf4` | `quintic-four-spectator-fixed-cone-and-gauge-primary-fresh-review.md`: `d833b7f827c9ac4f122187584d1b48cb46dd0feae1e243b1cd98b96632080c5c` |
| `strong-quintic-quadratic-port-primitive-secondary-criterion.md` | `caf954dd2a426a4ce408cc03abb387eaf24f7649fc1785836b416591d851514c` | `strong-quintic-quadratic-port-primitive-secondary-criterion-fresh-review.md`: `705fbaa85e042096a8226b6f323a50026982ed2c2f68eba18e85e9a5502f3c5b` |
| `strong-quintic21-two-auxiliary-quotient-skew-reduction.md` | `5b17894914eb9b82ff77df23ddef17f302c508806fb8d37ccbc98168190e5cce` | `quintic21-three-reductions-fresh-review.md`: `b523a4c47a8f47932988157d09196b7ac5d67ea4642cf12b1f7177764bea2fd4` |

These comparisons correctly identify earlier conditional criteria, including the physical first-order size $965625$, the retained primitive secondary operator, and the true two-auxiliary boundary quotient. None supplies the new determinant or invariant baseline. The earlier $SO_3$ construction mentioned by the spin companion is motivation only; its different representation is not imported as a premise.

Verification was analytic, with SHA-256 checks and a short standard-library binomial/Euler calculation under `uv run python`. No exterior differential matrix, coefficient trial, numerical rank computation, character-count program, historical replay, source edit, aggregate edit, or commit was performed. The Markdown style skill was used for this report. Only this new report was written.

## Accepted input and critical dimension

The accepted inheritance package supplies an actual strong quintic $D$ on $V_{21}$, together with an actual quadratic $L$ for which $L:H_D^9\to H_D^{11}$ is injective. It does not merely supply generic GCW in a neighboring dimension. The old cohomology dimensions are

\[
(\dim U_0,\dim U_1,\dim U_2,\dim U_3)
=(171875,278125,278125,171875),\qquad U_i=H_D^{9+i}.
\]

Volume duality gives the surjection $L:U_1\to U_3$. Hence $R=\ker(L:U_1\to U_3)$ has dimension $106250$. With $t=x_1x_2x_3$, the differential for $F=D+tL$ transfers exactly: two perturbing insertions repeat an auxiliary variable. It removes rank $171875$ at each end of each of the two possible maps. Thus the source's full support and profile

\[
\operatorname{supp}H_F\subseteq[10,14],\qquad
(621875,1628125,2012500,1628125,621875)
\]

are correct. The integer calculation independently reproduced these values.

On 25 variables, strongness requires support in $[11,14]$, with profile $(2250000,3640625,3640625,2250000)$. Its critical degree-ten exterior space has dimension $3268760$. Lower exactness makes the incoming image have dimension $\binom{25}{5}-1=53129$, leaving a symmetric quotient of dimension $3215631$. All three numbers are correct. An assertion of full invertibility on the exterior space would be false because that incoming image is radical; none of the reviewed criteria makes that assertion.

## Exact extension pairing

For a class $r\in R$, choose old representatives with $D\beta=Lr$, where $|\beta|=7$. Direct multiplication gives

\[
(D+tL)(r+t\beta)=t(Lr-D\beta)=0.
\]

If $\beta$ changes by a degree-seven cycle, $H_D^7=0$ makes that change a boundary; multiplying its primitive by $t$, with the appropriate sign, gives an $F$-boundary. Replacing $r$ by $r+D\gamma$, where $|\gamma|=5$, and replacing $\beta$ by $\beta+L\gamma$, changes the lift by $F\gamma$. Thus the lift is canonical on cohomology. The other summands are the literal classes $\alpha x_i$ for $\alpha\in U_0$. The auxiliary filtration or exact transfer then gives

\[
H_F^{10}=R\oplus(U_0\otimes X).
\]

This is an actual quotient identification, including the incoming $F\Lambda^5$; the missing old degrees eight and seven provide no extra summands.

Every term in the allowed quartic $A=\sum P_i x_i+\sum Q_i\chi_i+vt$ has positive auxiliary degree. It kills every correction $t\beta$. The resulting pairing on $H_F^{10}$ is therefore literal. It descends because $A$ commutes with the odd $F$, and an $F$-boundary pairs to zero against an $F$-cycle. With old coordinates first, its three blocks are exactly

\[
\operatorname{top}_V(vrr'),\qquad
\operatorname{top}_V(Q_jr\alpha),\qquad
-\sum_i\epsilon_{ijk}\operatorname{top}_V(P_i\alpha\beta).
\]

For the last expression, moving $x_i$ past the old degree-nine $\alpha$ gives the displayed minus sign. Interchanging $\alpha,\beta$ changes the old product sign and interchanging $j,k$ changes the auxiliary sign, so the total block is symmetric. The first two blocks have the stated positive signs under the same volume convention. The parameter dimension is $3\binom{21}{3}+3\binom{21}{2}+21=4641$. These are actual exterior coefficients, with their shared actions retained.

The ordinary one-variable cone for $C=F+wA$ has the asserted exact sequence with cokernel $A:H_F^{j-5}\to H_F^{j-1}$ and kernel $A:H_F^j\to H_F^{j+4}$. It gives zero below degree ten and gives $H_C^{10}=\ker(A:H_F^{10}\to H_F^{14})$. Perfect cohomology duality in dimension 24 identifies this map with the displayed symmetric pairing. Duality in dimension 25 removes the upper partners. Consequently the determinant condition of size $621875$ is both necessary and sufficient for strongness in the stated slice. No transfer correction is missing: any composition containing both $tL$ and a term of $A$ has auxiliary degree at least four and vanishes.

## Hyperplane profile and necessary quadratic condition

For every nonzero $v$, write $D=B+vT$ on $V=W\oplus\mathbf Cv$. The even quartic $T$ acts homogeneously on $H_B$. A string of length $l$ beginning at $p$ contributes to $H_D$ in degrees $p+1$ and $p+4(l-1)$. Both must be in $[9,12]$. This permits only singletons starting at $9,10,11$, and length-two strings starting at 8. It excludes every longer string. Thus the profile on $W_{20}$ is forced, for every such quotient, to be

\[
(h_B^8,h_B^9,h_B^{10},h_B^{11},h_B^{12})
=(47500,124375,153750,124375,47500).
\]

The independently recomputed residue Euler sums agree. The universal hyperplane quantifier is justified by the string argument, without a generic-hyperplane assumption.

Let $E=H_B^9$. The cone gives a surjection $\pi:U_0\to E$ and an injection $j:E\to U_1$, with $j\pi=\mu_v$. Multiplication by $v:U_1\to U_2$ has rank $153750$; volume duality identifies its kernel with the radical of the vector pairing on all of $U_1$, namely $j(E)$. The quadratic compatibility and the surjection $\pi$ give

\[
R\cap j(E)=j\ker(\bar L:E\to H_B^{11})
=j\ker(\bar L:E\to E^*).
\]

The last map is alternating, since the old source degree is nine and $\bar L$ is even. Its space has odd dimension $124375$, so its kernel is nonzero. If $\gamma$ also lies in the kernels of all three $\bar Q_i$, the vector $j\gamma\in R$ pairs to zero against every $R$ vector and every $U_0\otimes X$ vector. The cubics cannot repair it because their block acts only on $U_0\otimes X$. This proves the necessary simultaneous injection by the four actual quadratics.

Zero cross blocks therefore fail. In particular, $Q_i\in\mathbf CL$ gives zero cross blocks because $Lr=0$ in cohomology for $r\in R$. For $v=0$, zero cross blocks leave all of $R$ radical. The argument proves only these stated subfamily obstructions and the necessary four-quadratic condition. The radical of the vector form restricted to $R$ can be larger than $R\cap j(E)$, and no equality or sufficiency is inferred.

## Smaller alternating model

Assume $\ell=\bar L$ is symplectic on $W_{20}$. Ordinary exterior Lefschetz makes $\ell:\Lambda^9W\to\Lambda^{11}W$ an isomorphism. The notation $\ell^{-1}$ is used only for this map. Define

\[
M=\Lambda^6W/(B\Lambda^1W+\ell\Lambda^4W),\qquad
\tau([\beta],[\delta])=\operatorname{top}_W\bigl((\ell^{-1}B\beta)B\delta\bigr).
\]

The two denominator images are injective and disjoint. Indeed, $B\eta=\ell\gamma$ implies $\ell B\gamma=0$. Here $B\gamma$ has degree nine, where the ambient $\ell$-map is injective, so $B\gamma=0$. Since $H_B^4=0$ and there is no incoming term, $\gamma=0$; then $H_B^1=0$ gives $\eta=0$. Ordinary Lefschetz also injects $\ell$ on degree four. Therefore

\[
\dim M=\binom{20}{6}-\binom{20}{4}-20=33895.
\]

Put $\alpha_\beta=\ell^{-1}(B\beta)$, of degree nine. The pairing is $\operatorname{top}(\alpha_\beta\ell\alpha_\delta)$, so it is alternating. A change $\beta\mapsto\beta+B\eta$ does not change $B\beta$; a change $\beta\mapsto\beta+\ell\gamma$ changes $\alpha_\beta$ by $B\gamma$, which contributes zero by $B^2=0$. Alternation gives descent in the second argument as well. This checks both denominator summands, without treating them as free independent matrix columns.

Perfect exterior duality in degrees fourteen and six makes $[\beta]$ radical precisely when $B\alpha_\beta=0$. Such an $\alpha_\beta$ defines a class in $\ker(\ell:H_B^9\to H_B^{11})$. Every class of that kernel has an equation $\ell\alpha=B\beta$, giving surjectivity. If $\alpha=B\gamma$, then $B(\beta-\ell\gamma)=0$; the vanishing $H_B^6=0$ says $\beta-\ell\gamma\in B\Lambda^1W$, proving injectivity. Thus the claimed radical/kernel isomorphism is exact, including all old boundaries.

It follows that the quadratic kernel has odd dimension at most $33895$, and the quadratic action has rank at least $124375-33895=90480$. This does not give the small corank needed later. The simultaneous availability of bottom-injective $L$ and symplectic quotient $\bar L$ is correctly obtained by intersecting nonempty opens in the full quadratic space for a fixed strong $D$ known to admit the former property. It is not an assertion that every prescribed $L$ has a symplectic image for every $v$.

## Actual coefficient incidence

The stronger pointwise rank input holds for a generic moving strong $D$ on one common full coefficient open. It states that every nonzero $h\in H_D^j$, for $j=9,10,11$, has linear multiplication rank at least $25-j$. The accepted proof obtains this from uniform quotient avoidance over all six-, seven-, and eight-planes; no exceptional class is excluded from its quantifier.

For nonzero $r\in U_1$, its linear rank is at least 15, so choose $z$ with $zr\ne0$. The latter degree-eleven class has linear rank at least 14. These products are actual quadratic products on $r$, proving that its full quadratic evaluation has rank at least 14. For $r=j\gamma$, this transfers exactly to the quotient quadratic evaluation on $\gamma\in E$: products containing $v$ vanish, and the resulting quotient action maps into $U_3$ through the injective cone map $j_{11}:H_B^{11}\to H_D^{12}$. Its injectivity follows from the vanished possible source $H_B^7$. Thus no rank is lost in passing to $W$.

Fix $K=\ker\ell$ with dimension $k\le41$. For each $[\gamma]\in\mathbf P(K)$, requiring three independently selected actual quadratics to annihilate $\gamma$ imposes at least $3\cdot14=42$ independent linear conditions, one set in each coefficient slot. The triple coefficient space has dimension $3\binom{20}{2}=570$. The zero incidence has dimension at most $570+(k-1)-42\le568$. Its projection is closed because $\mathbf P(K)$ is projective, so its complement is a nonempty open of actual triples with zero common kernel on $K$. The same argument is valid for $k=42$, but alternation makes the possible $k$ odd, explaining the stated threshold $41$.

The proof retains the physical quadratic coefficient family. It does not replace the action in one slot by an arbitrary linear map. The bound $k\le41$ is unproved; even if supplied, the resulting joint injection would remain only necessary for the full extension determinant.

## Protected invariant module and physical spin-two direction

For $E=V_6\oplus4V_1$, the positive-weight, zero-weight, and negative-weight dimensions are respectively $10,5,10$. The sum of all positive weights is $1+\cdots+6+4=25$. Hence their wedge $a_+$ is the unique top-weight vector in $\Lambda^{10}E$, is killed by raising, and generates one fixed irreducible $W\cong V_{25}$ of dimension 51. Its opposite extremal vector $a_-$ lies in the same module.

The multidegree component containing one vector from each species is $V_6\otimes V_1^{\otimes4}$. The last four factors have maximum spin 4, so this component has no invariant vector. In particular every invariant quintic has zero coefficient on the wedge $\eta_z$ of the five zero-weight vectors. Every other weight-zero quintic monomial contains both a positive and a negative weight; it therefore annihilates $a_+$, which already contains all positive-weight vectors. Equivariance shows that it kills all of $W$.

The largest weight in $\Lambda^5E$ is $6+5+4+3+2=20$. There is no copy of $V_{25}$ in this incoming source, so an invariant quintic has $W\cap C\Lambda^5E=0$. Thus $W$ embeds in actual $H_C^{10}$, not just the chain kernel, for every invariant coefficient. Duality gives the corresponding degree-fifteen defect. This proves the invariant obstruction without any baseline rank premise.

On the multidegree component of $\eta_z$, only spins 2 through 10 occur. The displayed rational Casimir polynomial is therefore exactly the spin-two projector. Its nonzero value on $\eta_z$ is checked by the equivariant route $V_1^{\otimes4}\to V_4$, followed by the eighth transvectant $V_6\otimes V_4\to V_2$. For zero-weight monomials $x^6y^6$ and $x^4y^4$, only the index-four transvectant term survives; its coefficient is

\[
\binom84\left(\frac{6!}{2!}\right)^2(4!)^2\ne0.
\]

Hence $\eta_2=P_2\eta_z\ne0$. With an invariant positive Hermitian inner product, the projector is orthogonal and the weight basis is orthogonal. The coefficient of $\eta_z$ in $\eta_2$ is therefore a nonzero scalar proportional to $\langle P_2\eta_z,\eta_z\rangle=\|P_2\eta_z\|^2$. The exterior pairing on $a_+,a_-$ detects exactly this coefficient. Thus the actual physical quintic direction $\eta_2$ has nonzero restriction to $W$; nonzero projection alone has not been substituted for nonzero exterior action.

Invariant duality on integer spin $25$ is symmetric. In $\operatorname{End}(V_{25})$, spin two occurs once, so the nonzero weight-zero restriction is a scalar multiple of its quadrupole. The source's normalization checks directly:

\[
[F,[F,E^2]]=2H^2-2(EF+FE)=3H^2-4\mathcal C
=4\bigl(3J_z^2-J(J+1)\bigr).
\]

With $J=25$, this is proportional to $3J_z^2-650$. Every eigenvalue $3m^2-650$, $-25\le m\le25$, is nonzero, already because $650\not\equiv0\pmod3$. The resulting pairing on $W$ is nonsingular. The projector and exterior coefficient are rational in the standard rational representation model. The use of a Hermitian inner product proves nonvanishing over $\mathbb C$; the rational identities then give the stated characteristic-zero coefficient direction.

## Conditional completion with the moving incoming image

The spin companion assumes an actual invariant $C_0$ with all cohomology below degree ten zero and with $H_{C_0}^{10}$ equal to exactly the protected $W$. It does not prove that assumption. Under it, the incoming image $B_0=C_0\Lambda^5E$ has dimension $b=53129$, because its degree-five kernel is the boundary line $\mathbb C C_0$. The full critical pairing has radical $B_0\oplus W$.

Choose a fixed complement $T$ to $B_0$ in $\Lambda^{10}E$ containing $W$. Its dimension is $3215631$. The restriction at $t=0$ has radical precisely $W$: a vector of $T$ orthogonal to $T$ is also orthogonal to $B_0$, since the latter is radical in the full space. A complement $U$ to $W$ in $T$ therefore has nonsingular restriction $A_U$. For the actual linear family $C(t)=C_0+t\eta_2$, the restriction to $T=U\oplus W$ has the block form

\[
\begin{pmatrix}
A_U+tP&tR_1\\
tR_1^{\mathsf T}&tR
\end{pmatrix},\qquad \det R\ne0.
\]

Its determinant has leading term $t^{51}\det(A_U)\det(R)$, which is nonzero. The Schur correction from the off-diagonal blocks starts at order $t^2$, so it cannot cancel that coefficient. This is a fixed minor of the full physical exterior pairing, not an inverse chosen modulo a fictitiously fixed incoming image.

On an open containing $t=0$, the incoming rank is at least $b$. It is at most $b=\dim\Lambda^5E-1$ for every nonzero $C(t)$, because $C(t)^2=0$ puts the nonzero vector $C(t)$ in its degree-five kernel. Thus the incoming rank is exactly $b$ on that open. The actual moving image $B(t)$ lies in the radical of the full critical pairing. The fixed nonzero minor supplies rank at least $\binom{25}{10}-b$, while this moving radical supplies the reverse bound. Equality follows, so the critical radical is exactly $B(t)$ and $H_{C(t)}^{10}=0$.

Every lower cohomology vanishing is open and holds at $t=0$. Intersect their finitely many nonempty opens with the nonzero-minor open in the irreducible parameter line. This gives generic $t$ with all cohomology through degree ten zero; duality then gives support $[11,14]$. If $C_0$ is rational, only finitely many rational parameters are excluded, so a rational successful parameter exists. The argument treats the incoming image as moving throughout and proves precisely the stated conditional completion.

## Final scope

**The complete three-source package passes at the frozen hashes above, without correction.** The first route gives an exact $621875$-dimensional physical determinant, a necessary joint quadratic injection, and an exact $33895$-dimensional alternating reduction. The second gives an explicit nonsingular repair of the protected invariant module and a valid conditional minor argument with every incoming boundary retained.

The required determinant instance, the small-corank bound, and the invariant baseline with exactly the 51-dimensional defect remain unproved. The accepted role-exchanged gluing theorem makes any new strong25 seed sufficient for GCW/RC38, using the inherited quadratic injection and the actual accepted thirteen-variable cubic isomorphism. That implication supplies no missing seed. Neither these sources nor this review establishes strong25, adds a completed RC dimension, or obstructs unrestricted strong25 or universal RC.
