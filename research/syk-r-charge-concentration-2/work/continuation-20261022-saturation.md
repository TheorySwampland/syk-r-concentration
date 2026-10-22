# Coefficient-saturation continuation

Date: 2026-10-22. This is the third general-theory batch on this date, following [the principal-transfer record](continuation-20261022-principal.md) and commit 304d0ba. The [entry](../ENTRY.md) was reread in full. The complete RC proposition remains neither proved nor refuted, and the research objective remains active. No finite-parameter enumeration or numerical rank computation was performed.

## Main advance

The [coefficient extension theorem](coefficient-hartogs-bgg-transfer.md) strengthens the preceding quadratic BGG pairing. Fix odd $q\ge7$, $N=3q+3$, and let $R$ be the physical coefficient ring. Let $U$ be the open on which the entire lower gap through degree $q$ holds. Its complement has codimension at least

$$
L=\binom{q+2}{q}.
$$

Universal principal cohomology is supported in $[q+1,2q+2]$ over this open even when the dimensions within that interval jump. The weighted spectral sequence therefore defines a regular quadratic isomorphism on all of $U$:

$$
\mathcal H^{2q+2}|_U
\longrightarrow
\mathcal B^{q+4}_2|_U,
\qquad \deg_c=-1.
$$

Here $\mathcal B^j_m$ is universal linear BGG homology in auxiliary degree $m$, while $c$ denotes the independent physical coefficient variables. No locally free contraction onto the surviving cohomology is assumed. Taking reflexive hulls over $R$ gives

$$
(\mathcal B^{q+4}_2)^{**}
\cong(\mathcal H^{q+1})^*\otimes\det V\,(1).
$$

Thus divisorial poles do not obstruct the proposed degree descent. The remaining issue is whether the extended sections have polynomial BGG representatives.

An unavoidable central module proves that this issue is real in the actual principal family. Put $K=\mathcal B^{q+5}_2$. Tracking the additional grading $t=\deg_c+\deg_x$ gives

$$
K^{**}\cong R(2)\otimes\det V,
\qquad
K/\operatorname{tors}_R K\cong I(2)\otimes\det V,
$$

where $I$ is a nonzero proper homogeneous ideal, $I\subseteq\mathfrak m_c^{q+1}$, and $V(I)$ lies in the lower-gap bad locus. Its hull has a generator in coefficient degree $-2$, while the polynomial module vanishes through degree $q-2$. The latter bound follows from the recorded stable Veronese bridge and the directly checked range of Raicu's matching-complex theorem.

All actual cohomology modules used as terms in this part of the BGG complex are reflexive. Their homology $K$ nevertheless fails reflexivity in high codimension. This excludes a blanket inference from termwise reflexivity and a large good open. It does not prove that the paired target $\mathcal B^{q+4}_2$ has the same failure in every case.

## Actual upper-torsion image

The [upper-torsion image theorem](upper-torsion-image.md) studies the products that obstruct polynomial primitives. On the larger coefficient open $U_2$ where multiplication by $C$ is injective in exterior degrees one and two, it proves

$$
V\otimes\mathcal H^{2q+2}
\longrightarrow
\mathcal Q:=\mathcal H^{2q+3}
\quad\text{is surjective}.
$$

The fiber-dual statement is the elementary socle injection $H_C^q\hookrightarrow V^*\otimes H_C^{q+1}$. Its proof retains actual incoming boundaries and uses degree-two injection to force a division map to be scalar. A sum of three disjoint $q$-volumes with three spectators lies in $U_2$ and has nonzero $H_C^q$, so $\mathcal Q|_{U_2}$ is nonzero. This is a uniform symbolic family, not a finite rank test.

Consequently the collective ideal $\bigcap_zJ(z)$ equals $\operatorname{Ann}\mathcal Q$ on $U_2$, and suitable homogeneous top sections detect its full support. The upper torsion is therefore present in the actual image relevant to the quadratic lift.

The source may itself contain coefficient torsion. Changing a top representative by such a class preserves its generic class but can change $J(z)$. The note gives a local criterion for the aggregate image of this source torsion and proves that every nonzero $[\eta]\in H_C^q$ has $\dim V[\eta]\ge N-q=2q+3$ on $U_2$. A sufficiently small locally free torsion-free quotient then makes the aggregate torsion image surjective.

That is weaker than correcting one representative. With $T$ the coefficient-torsion source and $\Psi(z)=(e_i z)_i$, simultaneous correction requires $\Psi(M)=\Psi(T)$, not merely surjectivity of $V\otimes T\to\mathcal Q$. The necessary fiber condition and the possible failure of image base change are recorded explicitly. No simultaneous-adjustment theorem is asserted.

## Geometric continuation

The [square-zero scheme calculation](square-zero-component-germ.md) replaces a proposed smoothness test with an exact local description. Let $p=q+1$ be even, $\dim W=3p$, and write $\alpha=xD+A$ relative to a hyperplane. The equations $\alpha^2=0$ are $DA=0$ and $A^2=0$. On a generic constant-rank coefficient open, the accepted cycle-product identity makes the second equation identically zero on the kernel vector bundle defined by the first.

The full scheme on that open is therefore the smooth total space of this vector bundle. A unique rational component $Y$ contains the entire linear-factor locus $L$, and

$$
\dim Y=\dim L+h_C^{q+1},
\qquad
\dim L=\binom{3p-1}{p-1}+3p-1.
$$

An extra wall class would give genuine factorless deformations in a larger reduced component. Generic smoothness or reducedness alone cannot remove it. The missing estimate remains $\dim Y\le\dim L$ at this particular ambient dimension.

The [odd-product strength theorem](square-zero-odd-strength.md) adds an eventual component result with the exterior degree fixed. The finite equivariant parametrization theorem of Bik–Draisma–Eggermont–Snowden reduces every natural exterior-valued covariant to a wedge polynomial in exterior-power inputs. A square-zero such polynomial lies in the ideal of odd-degree inputs, proving a uniform bound on odd-product strength at each fixed even degree $p$.

There is a stronger dimension consequence. A degree-$(p-1)$ input can appear only multiplied by a degree-one covariant. The square-zero identity forces all such degree-one covariants to be proportional and forces the remaining output to share that factor. Therefore factorless points in the finite parametrization come from inputs of degrees at most $p-2$. This gives an upper bound $O_p(n^{p-2})$ on their dimension. The explicit factorless family $xyA+xzB+yzD$ supplies the matching lower bound $3\binom{n-3}{p-2}$.

Consequently the factorless locus has dimension $\Theta_p(n^{p-2})$, while the linear-factor locus has dimension $\binom{n-1}{p-1}+n-1$. The latter is the unique largest reduced component for every sufficiently large $n$ at fixed $p$. The proof supplies no effective threshold, so it does not establish the required inequality at $n=3p$. It also does not give a balanced-product decomposition; degree-one terms remain permitted.

The [contraction-rigidity note](uniform-wall-contraction-centroid.md) is an auxiliary result. For odd $q\ge5$, a concise coefficient on $\mathbb C^{3q}$ with injectivity below degree $q$ has scalar centroid; its first-contraction-space map is immersive projectively. This moving map is distinct from the middle-kernel map, which is constant on its kernel leaves. No stronger kernel dimension or incidence estimate was obtained from it.

The local-band route produced no closed family of actual boundary complexes. Its transfer calculations retained shared coefficients, but did not establish a uniform witness or a new charge-window theorem. No additional obstruction catalogue or numerical pipeline was added for that route.

## Remaining question

The first uniform missing group remains $H_C^{q+1}$ at $N=3q+3$. The established RC parameter coverage is unchanged, and all-dimensional propagation remains a separate requirement.

* The coefficient route now needs a property specific to the paired module $\mathcal B^{q+4}_2$ that proves its generic vanishing or controls its polynomial saturation. Reflexive terms, codimension-one extension, and generic support alone are insufficient.
* The representative route needs simultaneous tuple-image control after allowing coefficient-torsion corrections. Aggregate multiplication surjectivity and a bound on the generic rank do not supply the required local statement.
* The geometric route needs a dimension bound for the component containing the linear-factor locus at $\dim W=3(q+1)$. Its smoothness and rationality are already compatible with a defect. The new fixed-degree eventual component theorem suggests a quantitative target, but its ineffective threshold cannot be substituted for $3(q+1)$.
* The zero-product component estimate and a constructive multitype boundary transfer remain open. Neither the centroid rigidity nor index-level recurrence information closes those gaps.

## Evidence and state

All new claims are research derivations awaiting review. The entry prioritizes exploration; no independent review of the batch or inherited dependency chain was commissioned, and unchanged numerical certificates were not replayed. The weighted Koszul normal form and finite transfer are explicitly credited to the earlier local record; the new assertions concern regular coefficient extension, actual saturation, the upper-torsion image, and the component geometry.

The batch modifies research records within this unit. Input files, the older unit, repository instructions, and retained large artifacts were left unchanged. The original universal objective remains active.

All delegated tasks reached a terminal state before this record was finalized. The two component notes and the three coefficient/centroid notes are preserved with their distinct scopes; none is used to claim new RC parameter coverage.

The subsequent [effective-component continuation](continuation-20261022-effective.md) makes the leading square-zero input branches quantitative at dimension $3p$, adds moving-quotient cycle restrictions, and factors the simultaneous torsion question through a principal hook module. Its remaining rank-one and lower-input cases are explicit; the universal objective is still unresolved.
