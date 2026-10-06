# An invariant obstruction in dimension fifteen

Date: 2026-10-06. Author: Lacia. This scope lemma explains why the invariant four-form method used for the new nonic seed cannot give a strong septic seed on $V=\operatorname{Sym}^{14}\mathbb C^2$. It concerns this prescribed representation and invariant coefficient family, rather than the generic unrestricted septic form. No accepted artifact or immutable input was modified.

## Statement

For every invariant $C\in(\Lambda^7V)^{\mathrm{SL}_2}$, there is a nonzero invariant cubic $D\in\Lambda^3V$ with

$$
C\wedge D=0,
\qquad
D\wedge V\subset\ker(C\wedge-:\Lambda^4V\longrightarrow\Lambda^{11}V),
\qquad
\dim(D\wedge V)=15.
$$

In particular, no invariant septic form in this representation is a strong seed. The conclusion applies to every invariant covariant eight-form under volume duality, including every square of an invariant four-form and every corrected member of that family.

## Invariant multiplicity

In the basis $v_i=x^{14-i}y^i$, $0\le i\le14$, the weight of $v_i$ is $14-2i$. A degree-$d$ exterior basis vector indexed by $i_1<\cdots<i_d$ has weight $14d-2\sum_j i_j$. Let

$$
a_{d,s}=[t^dz^s]\prod_{i=0}^{14}(1+tz^i).
$$

The weight-zero and weight-minus-two dimensions are respectively $a_{d,7d}$ and $a_{d,7d+1}$. All irreducible constituents have even highest weight. A trivial constituent contributes one to weight zero and zero to weight minus two, while each nontrivial constituent contributes one to both. Complete reducibility therefore gives

$$
\dim(\Lambda^dV)^{\mathrm{SL}_2}=a_{d,7d}-a_{d,7d+1}.
$$

The required exact integer counts are

| $d$ | $a_{d,7d}$ | $a_{d,7d+1}$ | Invariant multiplicity |
| --- | ---: | ---: | ---: |
| $3$ | $25$ | $24$ | $1$ |
| $5$ | $141$ | $141$ | $0$ |

They can be checked directly by the following complete enumeration, with no rank computation or external package:

```sh
uv run python - <<'PY'
from collections import Counter
from itertools import combinations
for degree in (3, 5):
    count = Counter(map(sum, combinations(range(15), degree)))
    print(degree, count[7 * degree], count[7 * degree + 1])
PY
```

Equivalently, the same counts follow from the coefficient recurrence $a^{(r)}_{d,s}=a^{(r-1)}_{d,s}+a^{(r-1)}_{d-1,s-r}$ for the product through index $r$, initialized by the empty product. Thus $\Lambda^3V$ contains a one-dimensional invariant subspace and $\Lambda^5V$ has no invariant. The determinant representation of $V$ is trivial for $\mathrm{SL}_2$, so perfect exterior pairing identifies $\Lambda^{10}V$ with $(\Lambda^5V)^*$. Its invariant subspace is consequently zero as well.

## Forced cubic and kernel

Choose a nonzero invariant $D\in\Lambda^3V$. For every invariant $C\in\Lambda^7V$, the product $C\wedge D$ is an invariant vector in $\Lambda^{10}V$, hence is zero. This proves the cubic annihilator.

The map

$$
V\longrightarrow\Lambda^4V,
\qquad v\longmapsto D\wedge v,
$$

is equivariant because $D$ is invariant. It is nonzero: choose a nonzero coordinate coefficient of $D$ and any basis vector outside its three-element support; the corresponding four-element output coefficient cannot cancel. Since $V$ is irreducible, this equivariant map is injective. Its fifteen-dimensional image is killed by $C$ because $C\wedge D=0$.

There are no incoming boundaries in degrees three or four for a septic differential. Thus every invariant $C$ has $h_C^3\ge1$ and $h_C^4\ge15$. The closed window at $(q,N)=(7,15)$ starts at degree four, so the cubic lies outside it. Degree three is not the omitted zero-index endpoint residue, which is degree four modulo seven; these particular invariant coefficients also fail the pointwise RC profile. This is consistent with the existence of non-invariant strong septic seeds and does not refute the generic fixed conjecture.

The new nonic construction uses $V=\operatorname{Sym}^{20}\mathbb C^2$, where this particular invariant cubic is absent. Its frozen proof and certificate are unchanged by this separate scope lemma.
