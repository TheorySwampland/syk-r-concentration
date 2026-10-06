# The derivative auxiliary family

Date: 2026-10-06. Author: Lacia (`generic_obstruction`), with independent contributor derivation by `conormal_counterexample`. Status: frozen for a fresh audit. This follows the parent's proposal to test $F=D+\sum_i x_i\iota_iD$ at the nonic dimension-$32$ and septic dimension-$28$ gaps. It is separate from the frozen [two-operator model](two-operator-model-progress.md). No rank calculation, accepted-certificate replay, or new concentration dimension is claimed.

The exact two-direction mechanism is already in the archive. The useful extension recorded here is the all-direction coordinate formula, together with an unconditional obstruction when all old coordinate contractions are used. That obstruction does not settle the proposed smaller families.

## Prior mechanism

Let $D\in\Lambda^qV$, with $q$ odd, and let $\iota_1,\iota_2$ be contractions by covectors. The even multiplication operators $Q_i=\iota_iD$ have degree $q-1$. They act as zero on $H_D$, because

$$
D\iota_i+\iota_iD=\mu_{Q_i}
$$

as operators on $\Lambda V$. Their secondary commutator is nevertheless the ordinary action of the double contraction:

$$
[D,\iota_1\iota_2]
=Q_1\iota_2-Q_2\iota_1-\mu_{\iota_1\iota_2D}.
\tag{1}
$$

Consequently its induced secondary action is multiplication by $\iota_1\iota_2D$. This identity appears in `input/upstream/work/secondary-genericity.md`, section 9. The complete coordinate-shear version, including the transformed independent $(q-2)$-form coefficient, appears in `input/upstream/work/adjacent-two-auxiliary-critical-skew-reduction.md`, section 4, and its independent review, section 5. Those portions were read and their signs checked here.

Thus two Jacobian directions shift an already available $(q-2)$-form action. They do not produce an independent operation beyond that coefficient. This also explains the tiny volume-cubic example in `two-operator-cubic-counterexample.md`: it is an explicit nonformality example, while its derivative mechanism was already known in the archive. For odd $q>3$, the separate uniform counterexample using two quadratics is not a pair of first derivatives, since those derivatives have degree $q-1>2$.

The reviewed `msg/bgg-global-structure.md` gives a generic cubic example where double contraction acts nontrivially. Its existence does not imply that the action has the rank needed by either larger-degree gap.

## Exact coordinate normal form

Let $X=\langle x_1,\ldots,x_k\rangle$ be auxiliary, and extend the contractions $\iota_i$ to kill every $x_j$. Define the even degree-zero derivation

$$
A=\sum_{i=1}^k x_i\iota_i
$$

on $\Lambda(V\oplus X)$. Each summand squares to zero and the summands commute: anticommuting the auxiliary generators and the contractions supplies two cancelling signs. Hence

$$
e^A=\prod_i(1+x_i\iota_i)
$$

is exactly the coordinate shear $v\mapsto v+\sum_i x_i\iota_i(v)$, with the auxiliary generators fixed. Consider the actual odd form

$$
F=D+\sum_i x_i\iota_iD=(1+A)D.
$$

The inverse shear gives the exact identity

$$
\boxed{
e^{-A}F
=D+\sum_{r=2}^{\min(k,q)}(-1)^{r-1}(r-1)
\sum_{i_1<\cdots<i_r}
x_{i_1}\cdots x_{i_r}\,
\iota_{i_r}\cdots\iota_{i_1}D.
}
\tag{2}
$$

Indeed the coefficient of $A^r$ in $e^{-A}(1+A)$ is $(-1)^{r-1}(r-1)/r!$ for $r\ge1$, so the linear coefficient vanishes. Also

$$
\frac{A^rD}{r!}
=\sum_{i_1<\cdots<i_r}
x_{i_1}\cdots x_{i_r}\,
\iota_{i_r}\cdots\iota_{i_1}D.
$$

For two directions, (2) is $D-x_1x_2\iota_2\iota_1D$, in agreement with (1) and the archived coordinate calculation. For more directions, every coefficient in (2) is a fixed polarization of the same $D$. None is independently variable.

Equation (2) is a chain-level normal form. Passing to $H_D$ still requires transfer. For a contraction satisfying $dh+hd=1-ip$, write its perturbation as $E_2+E_3+\cdots$, indexed by auxiliary degree and interpreted as actual multiplication operators. The first transferred components, with this homotopy convention, are

$$
\begin{aligned}
\delta_2&=pE_2i,\\
\delta_3&=pE_3i,\\
\delta_4&=pE_4i-pE_2hE_2i.
\end{aligned}
\tag{3}
$$

The signs and auxiliary factors are included in the multiplication operators $E_r$. Formula (3) follows by successively correcting an old cycle by $-hEi+hEhEi-\cdots$; the finite auxiliary filtration makes the series finite. Starting at degree four, ordinary action of the displayed derivatives alone is therefore not a complete model. No vanishing of the extra term in (3) is asserted.

## Full-frame obstruction

Suppose $k=n=\dim V$, and take $\iota_i$ to be a complete coordinate contraction frame dual to $e_1,\ldots,e_n$. Euler's identity gives

$$
\sum_{i=1}^n e_i\iota_iD=qD.
$$

Put $y_i=x_i+e_i/q$, so $x_i=y_i-e_i/q$. This is an invertible shear fixing the old space, and in these coordinates

$$
F=\sum_{i=1}^n y_i\iota_iD.
\tag{4}
$$

Every term now has old degree $q-1$ and auxiliary degree one. Every purely old form of degree $p=n-q+2$ is a cycle, because its product with each $\iota_iD$ has old degree $n+1$. None is a boundary: every nonzero differential output has positive $y$-degree. Therefore

$$
\boxed{
h_F^{n-q+2}\ge\binom n{q-2}.
}
\tag{5}
$$

For odd $q\ge5$ and $n\ge q$, this degree lies strictly below the closed concentration window at ambient dimension $2n$:

$$
n-q+2<n-\frac{q-1}{2}
=\left\lceil\frac{2n-q}{2}\right\rceil.
$$

Thus using a full derivative frame always fails GCW in that range, for every old $D$. At $q=3$ the two displayed degrees coincide, so this argument gives no off-window obstruction; that boundary is essential.

## Scope at the proposed gap

The proposed cases use only partial contraction frames:

| Degree $q$ | Old dimension | Auxiliary dimension | Old strong support | Required new lower endpoint |
| --- | --- | --- | --- | --- |
| $9$ | $25$ | $7$ | $[9,16]$ | $12$ |
| $7$ | $23$ | $5$ | $[9,14]$ | $11$ |

Neither case has the full frame needed in (4). If an absorption identity analogous to (4) were available, its purely old cycles would have degree $n-q+2=18$. That degree lies inside the nonic window $[12,20]$, but outside the septic window $[11,17]$; in the septic case duality would also give an off-window class in degree $10$. Thus such a hypothetical absorption would obstruct the septic partial family, but the full-frame identity does not establish it.

In fact complete absorption by an auxiliary shear fixing the old variables is impossible for the stated strong inputs. Such a shear would have the form $x_i=y_i-v_i$ with $v_i\in V$ and would require $D=\sum_i v_i\wedge\iota_iD$. This places $D$ in the exterior ideal generated by $W=\operatorname{span}(v_i)$, whose dimension $r$ is at most $k$. A nonzero top form of $W$ then annihilates $D$. Its degree satisfies $r\le k<q$ and $r<9$ in both cases, so it is a nonzero old cohomology class below the strong bottom: there is no incoming differential in degree $r<q$. This contradicts strongness. Hence the particular absorption argument proving (5) cannot be applied to either proposed strong partial frame; it supplies no actual obstruction there.

The degree-two auxiliary coefficient in (2) has old degree $q-2$. On the stated strong cohomology it can act only from the old bottom $9$ to the old top, respectively $16$ or $14$. In particular it vanishes on old degree $10$. Higher auxiliary coefficients can reach old degree $10$: the third derivative has degree $q-3$, so it can map $H_D^{10}$ to the old top. Their actual transferred maps remain correlated, and (3) shows where further corrections enter.

No rank condition for these correlated maps has been proved here. Nor is there a structural argument showing that a forbidden endpoint must survive for the two partial frames. The precise remaining task is to prove injectivity of the full transferred differential in total degree $11$ for the nonic family, or total degree $10$ for the septic family, together with the required lower-degree vanishing. Coordinate normal form (2) alone does not provide either conclusion.

## General even degree

The free-model proof in `two-operator-model-progress.md` works unchanged for two commuting operators of positive even degrees $d_1,d_2$. Replace the first syzygy shifts $2-q$ by $d_1-q,d_2-q$, the second by $d_1+d_2-2q$, and the secondary degree by $d_1+d_2-q$. The same leading-variable argument proves exactness over $\mathbf k[t,u]$, now with $|t|=d_1$, $|u|=d_2$.

For first derivatives, $d_1=d_2=q-1$, so the secondary degree is $q-2$, and (1) explicitly identifies that datum. For three or more independent operators, the length-two free model is no longer sufficient; (2) remains an exact actual-form description regardless of the number of directions.

## Source boundary

| Source | SHA-256 | Use |
| --- | --- | --- |
| `input/upstream/work/secondary-genericity.md` | `c63da6d2d72a8ce040680da7349d1e398550c9c5fcd61e737406c4df2b61dbb7` | Existing section-9 identity; relevant section read |
| `input/upstream/work/adjacent-two-auxiliary-critical-skew-reduction.md` | `7a5d3ddd6cd693fbc18b3f3ac25e4f20fac71c7bd44fb785c3ff866643043112` | Complete source read; existing two-direction coordinate formula |
| `msg/bgg-global-structure.md` | `82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021` | Relevant higher-derivative example read; no inference of a larger-degree rank bound |
| `msg/bgg-global-structure-review.md` | `fd38937d76a0c4fe91fbb9e9952c9b165a42c00f3166612ea5531d9610e3dfcb` | Existing review recorded, not replayed |

The all-direction derivation and the full-frame bound are contributor-checked. A fresh complete audit of this note remains pending. The separate two-operator theorem has its own review lifecycle and was not edited for this investigation.
