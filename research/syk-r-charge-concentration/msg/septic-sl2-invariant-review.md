# Septic invariant obstruction review

Date: 2026-10-06. Reviewer: Lacia. **Accepted.** The [scope lemma](septic-sl2-invariant-obstruction.md) correctly proves that every invariant septic on $V=\operatorname{Sym}^{14}\mathbb C^2$ has a common invariant cubic annihilator and a fifteen-dimensional degree-four kernel. The conclusion concerns this prescribed invariant coefficient family, not generic unrestricted septics.

## Source

The reviewed source SHA-256 is

```text
95269a81b849e119e15a675d144faa99e5a72dbb2edc1c85c016347ccad0b6a3
```

The source hash was independently checked before review. The source, input directory, and frozen Casimir seed artifacts were not modified.

## Independent weight count

The source enumerates subsets by sums of basis indices. This review instead used integer dynamic programming directly on representation weights. Starting with the empty exterior monomial, it processes each weight once and updates exterior degree in descending order. Thus every exterior basis monomial is counted exactly once, with no possibility of reusing the current basis vector.

The resulting counts are:

| Representation | Exterior degree | Weight zero | Weight minus two | Invariant multiplicity | Total dimension |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\operatorname{Sym}^{14}$ | 3 | 25 | 24 | 1 | 455 |
| $\operatorname{Sym}^{14}$ | 5 | 141 | 141 | 0 | 3,003 |
| $\operatorname{Sym}^{14}$ | 10 | 141 | 141 | 0 | 3,003 |
| $\operatorname{Sym}^{20}$ | 3 | 50 | 50 | 0 | 1,330 |

Weight-plus-two and weight-minus-two counts also agreed. In characteristic zero, each irreducible constituent has even highest weight. A nontrivial such constituent contributes one to both weight zero and weight minus two; a trivial constituent contributes only to weight zero. Their difference therefore equals the invariant multiplicity. This establishes the claimed $25-24$ and $141-141$ counts independently. Degree ten was checked directly as well as by exterior duality. The final row independently verifies the source's statement that the particular invariant cubic obstruction is absent for the nonic construction's representation.

The complete count can be reproduced without external packages:

```sh
uv run python - <<'PY'
from collections import defaultdict

def exterior_weight_multiplicity(highest, max_degree):
    table = [defaultdict(int) for _ in range(max_degree + 1)]
    table[0][0] = 1
    for weight in range(-highest, highest + 1, 2):
        for degree in range(max_degree, 0, -1):
            for old_weight, count in tuple(table[degree - 1].items()):
                table[degree][old_weight + weight] += count
    return table

for highest, degrees in [(14, (3, 5, 10)), (20, (3,))]:
    table = exterior_weight_multiplicity(highest, max(degrees))
    for degree in degrees:
        zero = table[degree][0]
        minus_two = table[degree][-2]
        assert minus_two == table[degree][2]
        print(highest, degree, zero, minus_two,
              zero - minus_two, sum(table[degree].values()))
PY
```

The recorded execution completed successfully. No multiplication matrix or matrix-rank computation was used.

## Mathematical implication

Fix a nonzero invariant $D\in\Lambda^3V$; the same $D$ works for every invariant septic $C$. Since the wedge map is equivariant, $C\wedge D$ is an invariant vector of $\Lambda^{10}V$. The independently verified absence of such invariants forces $C\wedge D=0$.

The map $v\mapsto D\wedge v$ from $V$ to $\Lambda^4V$ is equivariant. It is nonzero: choose a nonzero coefficient of $D$ on a three-subset $S$ and a basis vector $v_j$ outside $S$. In $D\wedge v_j$, the coefficient on $S\cup\{j\}$ comes from that single coefficient of $D$, so it cannot cancel. Irreducibility of $V$ now makes the map injective. Consequently,

$$
\dim(D\wedge V)=15,
\qquad D\wedge V\subset\ker(C\wedge-:\Lambda^4V\to\Lambda^{11}V).
$$

The determinant representation of $\mathrm{SL}_2$ on $V$ is trivial, so volume duality identifies invariant septics with invariant covariant eight-forms equivariantly. The same obstruction therefore applies to all invariant covariant eight-forms, including squares and corrected squares of invariant four-forms. It is broader than an obstruction to the uncorrected Casimir square alone.

## Cohomological scope

There are no incoming boundaries in degrees three or four for $q=7$. Thus every invariant septic has $h_C^3\ge1$ and $h_C^4\ge15$. At $(N,q)=(15,7)$, the closed central window is $[4,11]$, so degree three is outside it. Its residue contains degrees three and ten, has Euler index

$$
\chi_3=\binom{15}{3}-\binom{15}{10}=455-3003=-2548\ne0,
$$

and has unique central degree ten. Therefore these particular invariant coefficients fail the pointwise RC profile in a nonzero-index residue. The omitted zero-index residue is degree four modulo seven, so the cubic obstruction does not rely on the endpoint exception.

The proof excludes this entire invariant family as a source of strong septic seeds and explains its nongeneric cohomological defect. It neither excludes non-invariant seeds nor contradicts the fixed conjecture's generic quantifier. No issue was found in the reviewed lemma. No commit was made by this reviewer.
