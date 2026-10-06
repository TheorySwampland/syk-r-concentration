# Weighted socle review

Date: 2026-10-06. Reviewer: Lacia, `/root/generic_obstruction/conormal_cubic_review`. Verdict: **PASS for the complete corrected source at the hash below.** The weighted polynomial normal form, polynomial transfer over the actual truncated algebra, vector-socle confinement, dual generation, and separation by ordinary degree-$(q-2)$ exterior coefficients are justified. The conclusion is a zero common kernel for a family of maps, not an injective member of that family and not a successful two-variable induction.

## Complete source binding

The complete final source [Weighted socle and separation by the odd coefficient family](two-variable-weighted-socle.md) was read in full after its correction and its current SHA-256 was checked:

```text
02c31612ae1332bfa9d5b1f8d47eeb8e1fd27bf956eb6992575e5fbb687302de
```

All four complete sources and reviews in its binding were also read in full, and their hashes were checked. Paths in the table are relative to the research unit.

| Source or review | SHA-256 |
| --- | --- |
| `input/upstream/work/all-q-level-primary-critical.md` | `ad549f7f107770d1662d14f1ea5c55e03a79cf76f795dc1e02fc5b909e5b74cf` |
| `input/upstream/work/all-q-level-primary-critical-independent-review.md` | `5dc96f4c1e9ab8a5147b97d5c010244a1b05cc86d2aebc17b454add082288fa0` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |

The earlier ordinary level theorem concerns an actual principal exterior complex supported in a band of width $q-2$, with its explicit lower dimension hypothesis. The new source does not extend its conclusion merely by analogy: it rederives the polynomial complex and analyzes the wider band of width $q-1$ for the actual weighted algebra. The weighted induction source and its passing review supply the pairing convention and application context; they do not assert existence of an injective mixed stack.

The initially assigned source had hash `75fd1becf0f27a4ae01584a7b764187be79266705c244db6da92ee286d7bb8b8`. During review, `/root` identified the arithmetic error in its $r=1$ consequence, and the author changed $s\ge2h-2$ to $s\ge2h$. This is the correct specialization of the unchanged main threshold $s\ge2(h+r-1)$. The author then supplied the final hash above. Acceptance binds the complete corrected source, not the earlier version. The source author, its developmental contributor, and the root correction are not counted as uninvolved review.

## Independence and method

This reviewer did not derive, draft, or developmentally check the new source. A fresh delegated reviewer, `weighted_transfer_audit`, independently read the complete final source and checked the weighted algebra substitution, genuine polynomial transfer with a merely $\mathbf C$-linear contraction, and the constant-cycle support argument. That subreview passed. The present reviewer checked the entire proof and all four complete bound dependencies, including the threshold, duality, generation, ordinary exterior separation, and induction boundary.

The review is analytic. No differential matrix, numerical rank, determinant calculation, or certificate replay was performed. The Markdown style skill was applied. Only this review was written for this assignment; no frozen source, earlier review, aggregate, or certificate was edited, and no commit was made.

## Polynomial normal form

For $0\le j<r\le h+1$, the coefficient degree satisfies $q-2j\ge3$. Each summand

$$
\frac{t^j\iota_i A_{q-2j}}{q-2j}
$$

has even total degree $q-1$ and exterior degree at least two. Thus every $\eta_i$ is an even central element of $A$, and the substitutions $z_i\mapsto z_i\pm\eta_i$, fixing $A$, are mutually inverse homogeneous algebra automorphisms of $S\otimes A$. Their inverses require no series or completion. Euler contraction gives

$$
\sum_i e_i\eta_i=\sum_jt^jA_{q-2j}=\delta.
$$

Consequently the substitution carries multiplication by $\sum_i z_i e_i$ to multiplication by $\delta+\sum_i z_i e_i$. All these multipliers are odd of total degree $q$, so they square to zero in characteristic zero.

The ordinary exterior Koszul homology over $S\otimes R_r$ is $R_r\operatorname{vol}_X$ with every $z_i$ acting by zero. The algebra substitution is not $S$-linear, but this causes no gap: it fixes each $t^j\operatorname{vol}_X$, and each $\eta_i$ kills those representatives because it has positive exterior degree. Conjugation therefore retains both these representatives and the zero $z_i$ action on their classes. The complete universal homology is supported precisely in total internal degrees

$$
s,s+2,\ldots,s+2r-2.
$$

This argument uses the actual polynomial exterior algebra over $R_r$. It does not replace exterior multiplication by abstract maps.

## Polynomial transfer and socle support

A normalized homogeneous contraction of the finite-dimensional $\mathbf C$-complex exists by choosing complements degree by degree. The homotopy has old weighted degree $-q$; extending all contraction maps $S$-linearly is enough. No $R_r$-linear splitting, multiplicative contraction, or formality assertion is needed.

Let $\Delta=\sum_i z_i\mu_{e_i}$. Both homotopy-insertion compositions lower old $A$-degree by $q-1>0$. Since $A$ is bounded in old degree, they are nilpotent on $S\otimes A$ with a uniform finite bound. The perturbation series for the transferred differential and the accompanying chain equivalence therefore consist of genuine polynomials. This establishes equivalence of the actual polynomial complexes, rather than an equivalence only after completion or localization.

A term with $n$ insertions changes old degree by

$$
n-q(n-1)=q-n(q-1).
$$

For $n=1$, this is the usual degree-one vector action on cohomology. For $n=2$, the shift is $-(q-2)$; in the band $[\ell,\ell+q-1]$, its only possible source degrees are $\ell+q-2$ and $\ell+q-1$. For $n\ge3$, the downward shift is at least $2q-3>q-1$, so no term fits the band. Every surviving matrix entry has positive polynomial degree in the $z_i$.

If a nonzero vector-socle class $u\in H^p$ has $p\le\ell+q-3$, its constant polynomial representative is killed by the linear term, and no higher transferred term can start in its degree. It is a cycle. It cannot be a boundary, since every boundary lies in $(z_1,\ldots,z_s)(S\otimes H)$, whose intersection with the constant summand is zero. The transferred equivalence preserves total internal degree: the polynomial degree $n(q-1)$ precisely compensates the old-degree decrease. Therefore $p$ must belong to the universal homology degrees above. This proves the source's unrestricted exceptional-support statement (2).

## Threshold

The asserted condition $s=2k\ge2(h+r-1)$ is equivalent to $k\ge h+r-1$. Under it,

$$
\ell+q-3=k+h+r-2\le2k-1=s-1.
$$

Every possible socle degree below the top two is then strictly below the smallest exceptional universal degree $s$. Thus only $\ell+q-2$ and $\ell+q-1$ remain. Taking the maximum permitted $r=h+1$ gives the sufficient simultaneous threshold $s\ge4h$. At $r=1$, the correct specialization is $s\ge2h$. At $q=3$, $h=0$ and $r=1$, so the condition imposes no positive lower bound on $s$.

The threshold example satisfies every hypothesis used for its stated purpose. With $r=2$, $h\ge1$, $k=h$, one has $\ell=0$, $s=2h$, and top algebra degree $s+2=q-1$. Hence every degree-$q$ multiplier is zero, and actual cohomology is the entire algebra, supported in $[0,q-1]$. Its class $\operatorname{vol}_X$ is killed by all vectors and has degree $q-3$, below both allowed top degrees. This disproves a uniform reduction of the main socle threshold by two. The source restricts this example's stated purpose to the socle assertion and does not use it as an additional induction claim.

## Frobenius generation

The coefficient of $t^{r-1}\operatorname{vol}_X$ is a perfect pairing on $A$ of top weighted degree

$$
\nu=s+2r-2=2\ell+q-1.
$$

Associativity and graded commutation identify the transpose of multiplication by $\delta$ with the complementary multiplication map, up to sign. The orthogonal complement of the image is therefore the complementary kernel; after quotienting by the actual incoming boundaries, the pairing on $H$ remains perfect. This retains the cohomological convention needed even when the band bottom is large enough to have incoming maps.

For the same reason, the annihilator of $XH$ under this pairing is the simultaneous kernel of all vector actions. Hence the graded dual of $H/XH$ is the vector socle in complementary degrees. The complements of $\ell+q-2$ and $\ell+q-1$ are $\ell+1$ and $\ell$. Thus $H/XH$ is confined to those two degrees. The augmentation ideal of the finite exterior algebra $\Lambda X$ is nilpotent, so graded Nakayama gives generation by $H^\ell\oplus H^{\ell+1}$. No unital cohomology algebra or $R_r$-linear contraction is required for this module argument.

## Ordinary coefficient separation

For a nonzero $u\in H^\ell$, consider all products of basis vectors acting nontrivially on $u$, including the empty product. Their lengths are bounded by $s$, so a maximal length exists. The image of a maximal product is killed by every basis vector: multiplication by a repeated factor is zero, and multiplication by an additional factor would contradict maximality. Its degree is therefore one of the top two socle degrees. The length is at least $q-2$.

Any chosen $q-2$ factors from that nonzero product already act nontrivially on $u$; otherwise multiplying by the remaining factors would give zero. Their product is an actual decomposable element of $\Lambda^{q-2}X$. It follows that

$$
\bigcap_{E\in\Lambda^{q-2}X}\ker\bigl(\mu_E:H^\ell\to H^{\ell+q-2}\bigr)=0.
$$

In particular, the proof establishes separation by ordinary exterior coefficients, without using powers of $t$. Since those coefficients form a subspace of the allowed weighted space $A^{q-2}$, enlarging the family preserves the zero common kernel. Zero or negative-degree bottom spaces cause no exception: the assertion is then vacuous.

The detecting coefficient may depend on $u$. A family of maps with zero common kernel need not contain an injective map. The fixed-base cubic derivative obstruction in the bound induction source is consistent with this distinction: every individual linear action can have a kernel although the entire vector family separates classes. No quantifier exchange appears in the proof.

## Accepted scope

The complete corrected source proves the exceptional socle-degree restriction under actual cohomology support, the top-two socle and bottom-two generation conclusions at the stated threshold, and common-kernel separation by the actual ordinary odd coefficient family. It does not estimate small-evaluation-rank strata, produce a uniformly injective odd action, control the independent primary coefficients together with their actual secondary correction, or prove nonemptiness of the injective bottom-stack open. The exact secondary operation from the bound induction criterion remains present.

No further correction is required at the accepted hash. No new concentration dimension, unrestricted auxiliary induction, or RC result follows from this review.
