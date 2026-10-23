# Conormal and witness continuation

Date: 2026-10-23. This general-theory batch follows [the annihilator continuation](continuation-20261022-annihilator.md) and commit 8584d02. The [entry](../ENTRY.md) was read in full. The exact all-$q$, all-$N$ RC proposition is still neither proved nor refuted. Established RC coverage is unchanged. No finite exterior instance, enumeration, or numerical multiplication-rank certificate was produced.

## Conormal product

The [cross-product theorem](conormal-cross-product-cap.md) supplies a new estimate directly on coefficient rank strata. Put

$$
n=3q+1,\qquad M=\binom nq,\qquad
\eta=\frac{q+1}{2q+1},\qquad
\alpha=\frac{\dim\operatorname{Ann}(\beta)^q}{M}.
$$

On a constant-rank stratum $X$, the actual degree-$q$ and degree-$(q+1)$ kernel product lies in the conormal space. Their dimensions are linked by top-wedge duality. A rectangular disjointness estimate then gives

$$
\operatorname{codim}X\ge M
\left[\alpha(1-\eta+\eta\alpha)
-\frac\eta{\sqrt2}(1-\alpha)
\sqrt{\alpha(1-\eta+\eta\alpha)}\right]_+.
$$

The estimate is proved for arbitrary pairs of exterior subspaces by a common monomial degeneration and the complete incidence-filtration spectrum. It does not replace the two kernels by independently chosen spaces. The conormal deduction does not assume a lower-degree gap.

For every odd $q\ge5$, raw kernel fraction at least $1/5$ forces codimension greater than $2n$. This absorbs the entire two-plane Grassmannian cost. Consequently one nonempty full coefficient open on dimension $3q+3$ has

$$
h_{C\bmod U}^q+1<M/5
\quad\text{for every two-plane }U.
$$

This improves the preceding restriction-core cap, whose asymptotic raw fraction was $2/9$. The nonlinear formula also yields an eventual fraction $2/\sqrt3-1+\varepsilon$ for every fixed $\varepsilon>0$.

The subsequent [shadow theorem](conormal-shadow-cap.md) gives a stronger explicit result for every odd $q\ge51$:

$$
h_{C\bmod U}^q+1\le T_q:=M-\binom{3q-1}{q+1},
\qquad
\frac{T_q}{M}=\frac{q^2+12q+5}{3(q+1)(3q+1)}\longrightarrow\frac19.
$$

The proof deletes at most $c\binom{2q+1}{q}$ leading supports from the kernel family when its conormal product has dimension $c$. The remaining family is cross-intersecting with the dual kernel family. Complementing the first family and applying the exact Kruskal–Katona shadow bound gives the cap. For $c\le2n$, the deletion fraction is exponentially small, and an explicit uniform scalar inequality proves the threshold $q\ge51$.

The note also gives the full implicit shadow inequality and its continuous density optimization. An abstract product-zero exterior pair attains limiting kernel fraction $1/9$ with the required two dimensions. Thus beating that fraction requires more principal-annihilator or quotient-regularity structure; the abstract pair is not an RC counterexample.

## Cubic kernel product

The [cubic kernel-product note](cubic-kernel-product-bound.md) strengthens the leading part of the one-cubic-annihilator reduction. Write $p=q-1$, $A=\binom{3p+1}{p}$, and let a leading triple stratum have dimension $t$ and common-annihilator map rank $r$. There is a kernel dimension $k$ with

$$
F_p(k)\le r,\qquad t\le r+3k-F_p(k),
\qquad
F_p(k)=\left[\frac{(3p+1)k^2/A-pk}{p+1}\right]_+.
$$

The actual opposite-incidence fiber has dimension $a-r$, and is retained in this count. Eliminating $k$ gives an explicit square-root/linear inequality. On the previous positive relaxation direction it restricts $t/A$ to at most

$$
X_p=\frac{(4p+3)^2(5p+4)}{12(p+1)^2(3p+1)}
\longrightarrow\frac{20}{9}.
$$

The direction at $t=A$ survives with strict slack. Thus this new nonlinear constraint excludes a substantial range of leading dimensions but does not establish the cubic deficit. A joint restriction involving the same middle corrections or their final affine Schur action remains necessary.

## Fixed-generator quotient

The [Schubert-line note](fixed-syzygy-schubert-line.md) keeps one actual square-zero three-space $W=\langle\beta,h,u\rangle$ fixed before varying the quotient. On $\operatorname{Gr}(2,T)$, its degree-$(q-2)$ quotient relation bundle, twisted by the tautological determinant, embeds into the fixed vector space $S_q(T,W)$. Its fibers are precisely the intersections with two-factor coefficient stars. This avoids choosing unrelated generator triples after quotienting.

Along a Schubert line determined by a flag $A_1\subset A_3$, put $R=T/A_3$. The actual generator coefficients give a linear pencil $P(s,t)$, and the generic quotient relation dimension is exactly

$$
s_{q-3}(R,W_R)+\operatorname{nullity}_{\mathbb C(s/t)}P(s,t).
$$

All first transverse coefficients are retained in $P$. The formula concerns the kernel of the restricted map and distinguishes it from sheaf pullback at rank-jump points. Constant-star intersection and vanishing global sections do not control negative-degree kernel summands of this pencil.

With $e=\binom{3q+1}{q-1}$ and $K_q=\binom{3q-1}{q-1}$, the $M/5$ cap improves the sufficient adjacent-syzygy condition to

$$
\left(2+\frac{q-2}{2q+2}\right)s_{q-2}
<2e-2K_q-\frac{2M}{5}-5(3q+1)+4.
$$

Its exponential margin is $7M/45$, compared with the earlier $M/9$. No bound meeting it has been proved. The strong quotient-gap hypotheses of the filtration remain essential in addition to the new cap.

The sharper shadow cap replaces $M/5$ by $T_q$ and triples the old exponential margin exactly:

$$
2e-2K_q-2T_q=3(2e-4K_q)
=\frac{q^2-9q-4}{(q+1)(3q+1)}M.
$$

For odd $q\ge53$, the sufficient target simplifies to $s_{q-2}\le\binom{3q-1}{q-2}$ on one quotient, or collective multiplication rank at least twice that binomial. The proof retains the linear Grassmannian and relation costs. This is substantially weaker than collective injection, but is still unproved. The FKN threshold supplying the stronger quotient hypotheses remains an additional, not explicitly extracted, lower bound on $q$.

The final pencil reduction isolates a smaller obstruction. Put $D=\binom{3q-1}{q-2}$ and split its kernel as $\bigoplus_i\mathcal O(-a_i)$. Its image is a quotient of a trivial bundle and a subsheaf of a sum of $\mathcal O(1)$, so $\sum_i(a_i+1)\le\dim Z_{q-2}$. If $j_d$ counts the indices $a_i=d$, this gives

$$
s_{q-2}(T/L,W_L)_{\mathrm{gen},\ell}
\le D-\frac{5D}{2(3q-1)}+
\frac{3j_0+2j_1+j_2}{4}.
$$

Thus it suffices to bound $3j_0+2j_1+j_2$ by $10D/(3q-1)$ on one flag. Minimal polynomial kernel degrees at least three are automatically harmless for this criterion. The missing bound concerns short relations of the actual pencil. Their polynomial degrees in the Schubert coordinates cannot be equated with exterior quadratic or cubic annihilator degrees without an additional argument.

The weighted count is exactly $h^0((\ker P)(2))$, the kernel dimension of the explicit four-by-three block coefficient map in the Schubert note. Every repetition of $P_0,P_1$ is retained. Even a constant pencil relation has an additional transverse lifting obstruction in $\operatorname{Ann}(W_R)^{2q-4}$ modulo the original boundary and primitive-change images. That ambient space is dual to $\operatorname{coker}M_2$, so the existing exterior quadratic-column exclusions do not remove the obstruction. This identifies a precise limitation of the proposed shortcut without changing the sufficient short-relation target.

## Moving symplectic coefficient

The [column-separation theorem](moving-symplectic-column-separation.md) proves

$$
\bigcap_{\omega\text{ symplectic}}
\ker\left(\omega^{(q-3)/2}:H_\beta^{q+1}\to H_\beta^{2q-2}\right)=0
$$

for the actual lower-regular coefficient $\beta$ on $3q-1$ variables. Its colon formulation retains the boundary space: if $a\Lambda^{q-3}\subset\beta\Lambda^{q-2}$, unique primitives preserve decomposable-volume divisibility and must be multiplication by one fixed vector. Thus $a$ is a boundary. No square-zero assumption is required.

The resulting finite separating-tuple bound is $1+\binom{3q-1}{q-2}-(3q-1)$, still too large for the four carrier coefficients. A symmetric-operator example demonstrates that common-kernel vanishing and the existing single-multiplier rank fraction alone do not give four-member separation.

Fixing a first symplectic power gives an exact primitive parameterization of its remaining kernel. Quadratic variants with one fixed symplectic factor share the kernel of that factor's cohomology action. No vanishing or square-zero exclusion for this shared kernel is established. The separate row map still has its original transformed-boundary alignment constraint.

## Remaining target

The first uniform missing physical group remains $H_C^{q+1}$ on dimension $3q+3$. The universal RC proposition and all its quantifiers remain intact. The new bounds reduce the range of possible quotient obstructions and give exact formulations of two remaining joint-rank problems. They supply neither a complete full-coefficient proof nor a generic counterexample.

The most concrete continuation targets are the short polynomial kernel generators of the same-generator Schubert pencil, the rank-three cubic correction family, and four-coefficient separation together with the constrained row injection in the explicit witness family. A quotient cap or individual multiplier theorem cannot be substituted for any of those collective assertions.

## Resource checkpoint

Owner requested continued work until the weekly allowance reached about one percent, followed by completion of the current natural batch and a goal pause. The account reading reached that threshold after the deductions above were recorded. This batch is the handoff for that requested pause; the research objective remains unresolved, rather than completed or mathematically blocked.

On resumption, read the entry in full and retain the complete RC objective. The sharpest new quotient cap is the explicit $T_q$ bound for odd $q\ge51$, while the $M/5$ cap covers every odd $q\ge5$. The next concrete collective target is the bounded quadratic polynomial-kernel dimension in the fixed-generator Schubert note, under its original strong quotient hypotheses. No finite-instance computation is needed to resume that route. All deductions in this batch remain research results awaiting independent review.

The subsequent [principal restriction continuation](continuation-20261023-principal.md) resumes the full objective, improves the raw quotient cap to $M/27$, weakens the transverse common-kernel target, and records the single symplectic row theorem and global polynomial transfer refinement. It supersedes this paragraph's strongest-cap and immediate-target summary.
