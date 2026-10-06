# Research record

## 2026-10-06: independent restart

Lacia read the unit's root `ENTRY.md` in full, the input guide, and the complete fixed conjecture. The current worktree started clean at commit `4cfe819`. The objective remains the full proof or strict refutation; the imported partial ranges are not a replacement target.

Independent routes were assigned to universal algebra, generic obstruction, construction and combinatorial methods, critical Pfaffians, and a source-based strategic map. Detailed content is exchanged in `msg/`. Prior accepted computations are not replayed without a new concern.

The source map identifies two central mechanisms: actual physical fusion with retained multiplication data, and incidence estimates for cycles modulo their genuine boundaries. The uniform proof already handles every lower degree $p<q$. At $p=q,N=3q+1$, the unavoidable cycle $C$ is a boundary, so ambient injectivity cannot be the target.

### New derivation

* [Linear universal cycle](linear-universal-cycle.md): a complete classification of coefficient-linear universal cycles when $N>p+q$. Every such cycle has the form $C\wedge\beta$ for fixed $\beta$. The [fresh full review](../msg/linear-cycle-review.md) accepts the complete source without mathematical correction. It is recorded in [accepted result](../output/RESULT.md) and supplies no new RC parameter range.
* [Polynomial universal cycle](polynomial-universal-cycle.md): the higher-degree argument now covers every $d\le N-2q$ in exterior degree $p=q$, and has passed [fresh independent full review](../msg/polynomial-cycle-review.md). At $N=3q+1$, any generic defect requires coefficient degree at least $q+2$. This is accepted as result 2, with no new RC dimension.
* The construction route is recording the exact limitation of acyclic matching on the raw inclusion graph, then examining the relation between the universal coefficient complex and Veronese syzygies.
* The incidence route is working on the missing relative product inequality inside actual endpoint cohomology, rather than replacing that quotient with an ambient product estimate.

### Status

Nine result entries have been accepted into `output/`, including a new concentration range at $q=9$, two exact Veronese formulations, and conditional geometric criteria. The full conjecture remains open, and work is active. Each substantive result must retain its complete derivation and receive independent review before it supports a completion claim.

### Commit

The first natural batch, `cbe278b`, records the research orientation, source map, and reviewed linear-cycle theorem. Evolving concurrent work was kept outside that commit.

The second batch, `288b27a`, records the reviewed polynomial-cycle theorem. The third, `c46949a`, records the reviewed Veronese bridge, construction limitations, and quintic/septic Pfaffian certificates.

The fourth batch, `377b23a`, records the new nonic concentration theorem and all independent certificate and assembly evidence.

## 2026-10-06: new nonic range

The independently replayed nonic certificate leaves three of the 4,686,825 critical basis vertices unmatched and proves $h^9(27,9)\le2$. The [full assembly review](../msg/q9-first-boundary-review.md) accepts the use of the imported rank-$q$ theorem, common generic open, coefficient incidence, actual cone, duality, spectator, and the frozen RC quantifiers. This proves GCW and RC at $N=28,29$, extending the nonic range to $9\le N\le29$.

The stronger one-vertex-omission search did not succeed in its bounded trials. That does not prove a positive endpoint at $N=27$: zero and two remain possible. The first uncovered nonic dimension is now 30, requiring degree-ten vanishing.

### Active continuation

* A symmetric critical-matrix version is being tested first at the known quintic $(N,p)=(17,6)$, then at the septic $(N,p)=(23,8)$. A sufficiently large symmetric minor at the latter would supply a strong witness and address the currently missing septic dimension 24. Distinct-color odd-cycle tails need their own determinant argument; the skew Pfaffian proof cannot simply be reused.
* The reviewed Veronese formulation identifies an exact Schur-width target. Low coefficient degrees are controlled by the existing matching-complex theorem; the needed higher-degree exclusion remains open.
* The regular-kernel cone criterion and its semistable counterfamily analysis retain a separate nonconstructive route. They do not establish generic kernel regularity.
