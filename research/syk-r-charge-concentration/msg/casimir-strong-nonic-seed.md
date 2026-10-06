# A strong nonic seed from an invariant four-form

Date: 2026-10-06. Status: exact rational construction with a modular determinant certificate, frozen for fresh independent review. The parent researcher proposed the Casimir four-form family and the weight-zero reduction. Lacia implemented the bounded probe, identified the uncorrected defect, and constructed the invariant four-form correction below. Those contributors are not uninvolved reviewers of this source. No immutable input or previously accepted artifact was changed.

## Statement

There is a rational covariant twelve-form $F$ on $V=\operatorname{Sym}^{20}\mathbb Q^2$ such that

$$
B_F:\Lambda^6V\times\Lambda^6V\longrightarrow\mathbb Q,
\qquad B_F(x,y)=F(x\wedge y),
$$

is nondegenerate. Consequently an actual rational nonic form $C\in\Lambda^9V$ has an invertible critical map

$$
C\wedge-:\Lambda^6V\longrightarrow\Lambda^{15}V,
$$

and is strong: its principal exterior cohomology is supported in degrees $7,\ldots,14$. The same statements hold on a nonempty full coefficient Zariski-open subset over $\mathbb C$.

This is a new strong seed at $(q,N)=(9,21)$, inside the already accepted RC range. It is not by itself a new RC dimension or an all-dimensional theorem. Further consequences require the accepted depth and extension bridge separately.

## Rational construction

Let $v_i=x^{20-i}y^i$, $0\le i\le20$, and let $\epsilon_i$ be its dual basis. Use the usual $\mathfrak{sl}_2$ operators

$$
hv_i=(20-2i)v_i,
\qquad ev_i=i v_{i-1},
\qquad fv_i=(20-i)v_{i+1},
$$

with out-of-range vectors zero. The invariant symmetric form is

$$
g(v_i,v_j)=\delta_{i+j,20}\frac{(-1)^i}{\binom{20}{i}}.
$$

Its invariance follows directly from the ratio $g(v_i,v_{20-i})/g(v_{i-1},v_{21-i})=-i/(21-i)$. Thus $h,e,f$ act by skew operators relative to $g$. Define the actual covariant two-forms

$$
\Omega_a(u,v)=g(au,v),\qquad a=h,e,f,
$$

and the Casimir four-form

$$
\Psi=\Omega_h\wedge\Omega_h+4\Omega_e\wedge\Omega_f.
$$

The map $a\mapsto\Omega_a$ is equivariant: $b\cdot\Omega_a=\Omega_{[b,a]}$. Since $[h,e]=2e$, $[h,f]=-2f$, and $[e,f]=h$, applying either $e$ or $f$ as an exterior derivation to $\Psi$ gives zero. It has weight zero and is invariant.

For a weight-zero covariant four-form $\eta$, define

$$
\Pi_0\eta=\sum_{j=0}^{34}\frac{(-1)^j}{j!(j+1)!}\,f^j e^j\eta.
$$

Here $e,f$ act on covectors and then by derivation on the exterior algebra. Explicitly,

$$
e\epsilon_i=-(i+1)\epsilon_{i+1},
\qquad
f\epsilon_i=-(21-i)\epsilon_{i-1}.
$$

Set

$$
\eta=\epsilon_0\wedge\epsilon_1\wedge\epsilon_{19}\wedge\epsilon_{20},
\qquad
\Theta=\Psi+\Pi_0\eta,
\qquad
\boxed{F=\Theta^3.}
$$

These formulas specify the entire rational witness without searching over coefficients. The starting monomial $\eta$ has weight zero because its index sum is $40$.

## Projector proof

Every weight of $\Lambda^4V^*$ is even, and its largest weight is $68=20+18+16+14$. Its irreducible constituents therefore have highest weights $2l$ with $0\le l\le34$. On the weight-zero line of $\operatorname{Sym}^{2l}\mathbb Q^2$, the operator $f^j e^j$ acts by

$$
\frac{(l+j)!}{(l-j)!}\quad(0\le j\le l),
$$

and is zero for $j>l$. Hence $\Pi_0$ acts there by

$$
\sum_{j=0}^{l}(-1)^j\binom lj\frac{\binom{l+j}{j}}{j+1}.
$$

For $l=0$ this is one. For $l>0$, rewrite the second factor as $\binom{l+j}{l-1}/l$. It is a polynomial of degree $l-1$ in $j$. Its alternating $l$th finite difference is zero, proving that the displayed sum vanishes. Complete reducibility in characteristic zero now shows that $\Pi_0$ is the projection from the weight-zero space onto the invariant subspace. In particular, $\Theta$ and $F$ are invariant.

## Weight-zero reduction

Put $W=\Lambda^6V$. Its weights are all even, so every irreducible constituent has even highest weight and contains a weight-zero line. Since $F$ is invariant, the radical of $B_F$ is an $\mathfrak{sl}_2$ submodule. Any nonzero radical would therefore contain a nonzero weight-zero vector.

The weight-zero restriction has no extraneous radical: $h$-invariance says that a vector of weight zero pairs only with weight zero. Thus

$$
\operatorname{rad}(B_F|_{W_0})=\operatorname{rad}(B_F)\cap W_0.
$$

It suffices to check the restriction to $W_0$. An ordered basis is given by

$$
v_{i_1}\wedge\cdots\wedge v_{i_6},
\qquad
0\le i_1<\cdots<i_6\le20,
\qquad
i_1+\cdots+i_6=60.
$$

There are $1636$ such basis vectors, compared with the full dimension $\binom{21}{6}=54264$.

## Exact modular certificate

The [deterministic verification script](casimir-fourform-probe.py) constructs $\Omega_h,\Omega_e,\Omega_f$ from the displayed rational formula, forms $\Theta$ and $\Theta^3$ by signed exterior multiplication, enumerates the weight-zero basis in lexicographic order, and computes the determinant modulo the prime $65521$. It also checks that both $e$ and $f$ annihilate the four-form correction modulo this prime; the characteristic-zero projector proof above supplies invariance independently of those assertions.

The recorded [certificate](casimir-q9-strong21-certificate.json) is reproduced by

```sh
uv run --with python-flint python research/syk-r-charge-concentration/msg/casimir-fourform-probe.py --case 21 6 --inspect --repair-invariant4
```

The decisive values are

$$
\dim W_0=1636,
\qquad
\det(B_{\Theta^3}|_{W_0})\equiv6611\pmod{65521}\ne0.
$$

The corrected four-form has $207$ nonzero coefficients modulo the prime, and its cube has $8148$. The script's `invariant_fourform_repair` entry with `projected_monomial` equal to `[0,1,19,20]` is the specified witness. The earlier uncorrected ranks and the optional kernel diagnostics in the same output are not premises of the proof.

There are no denominator poles at this prime. The entries of $g$ have denominators $\binom{20}{i}$, whose prime factors are at most $20$. Every projector denominator is $j!(j+1)!$ with $j\le34$, whose prime factors are at most $35$. All exterior operations and matrix assembly use only additions and multiplications after those inversions. Therefore reduction modulo $65521$ is defined for every rational coefficient, and a nonzero modular determinant proves that the rational determinant is nonzero. The representation argument then proves nondegeneracy of the full $54264$-dimensional pairing in characteristic zero.

The script uses the primal representation only for optional kernel diagnostics and uses the dual representation for the actual four-form projection. Its wedge sign counts inversions between two disjoint index masks, giving the coefficient of their increasing union. The middle pairing is symmetric because the source degree is six. Every diagonal entry in the chosen monomial basis is zero because a basis six-vector wedges with itself to zero; this does not force degeneracy of the full symmetric matrix.

## Strongness and scope

Choose a volume covector $\mathrm{vol}$ on $V$. There is a unique $C\in\Lambda^9V$ satisfying

$$
\mathrm{vol}(C\wedge x\wedge y)=F(x\wedge y)
\quad\text{for all }x,y\in\Lambda^6V.
$$

Perfect exterior pairing identifies the critical wedge map of $C$ with $B_F$, so it is invertible. If a nonzero vector of degree $r<6$ were killed by $C$, some wedge to degree six would remain nonzero and would also be killed, a contradiction. Thus the maps are injective through degree six. Their dual maps are surjective in degrees fifteen through twenty-one. There are no incoming boundaries in the injective range, and cohomology is consequently supported in degrees seven through fourteen. Nonvanishing of the critical determinant is a polynomial open condition in the full nonic coefficient space and contains the constructed rational witness.

Only this fixed seed is certified. No uniform claim in $N$, no general success claim for powers of invariant four-forms, and no claimed equivalence with the adjacent Laughlin family is made. The uncorrected Casimir cube has a modular defect; retaining the explicit projected correction is essential to this witness.

## Frozen artifact

| Artifact | SHA-256 |
| --- | --- |
| `casimir-fourform-probe.py` | `c10d38cd9dc3dda373b0c6c9ee0a8f16873f989a97a777bc3b07137166a6addf` |
| `casimir-q9-strong21-certificate.json` | `6166dc959d5137c42c174a35ca0c77e62ae5f4d294972ec8f77e60c7b7f05482` |

The elapsed time in the JSON is historical metadata and need not match on replay. The mathematical output must match. Fresh review remains separate from this author-generated certificate.
