# Independent rational check of two cubic conormal failures

This note independently checks two actual cubic forms supplied by the conormal-counterexample investigation. It uses a fresh exterior-algebra implementation and exact rational nullspaces, rather than the discoverer's finite-field rank code.

Let $\dim V=9$, and use $e_{ijk}=e_i\wedge e_j\wedge e_k$. For each form $\alpha$, define

$$
R=\operatorname{Ann}^2(\alpha),\quad L=\operatorname{Ann}^3(\alpha),\quad T=\operatorname{Ann}^4(\alpha),\quad Q=L^2+RT.
$$

## Exact result

| Form | $\dim R$ | $\dim L$ | $\dim T$ | $\dim Q$ | $\dim RL$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\alpha_6=2e_{478}-2e_{167}-2e_{157}-2e_{125}+2e_{123}+e_{236}$ | 1 | 30 | 91 | 28 | 8 |
| $\alpha_5=e_{123}+e_{145}+e_{267}+e_{189}+e_{289}$ | 1 | 22 | 91 | 21 | 0 |

Thus both forms rigorously contradict the unrestricted pointwise inequality $\dim Q\ge\dim L$. The six-term form additionally disproves the assertion that failure of this inequality forces every $B\in L$ to be lower-irregular: an explicit lower-regular witness is certified below. They do not contradict that inequality on the intended locus requiring both lower regularity and globally maximal middle rank.

The computation is preserved in [conormal_product_check.py](../work/conormal_product_check.py), with literal exact output in [conormal-product-check.json](../work/conormal-product-check.json). Reproduction command:

```sh
uv run --with sympy python research/syk-r-charge-concentration/work/conormal_product_check.py
```

The script constructs signed wedge multiplication in the full nine-dimensional exterior algebra, obtains $R,L,T$ by rational nullspaces, and computes the rank of every basis product spanning $L^2+RT$. Hence it checks the literal exterior-product definition and performs no cohomology quotient or boundary subtraction.

## Reachability of the six-term form

The exact kernel is $R=\langle e_{27}\rangle$. The form is supported on $H=\langle e_1,\ldots,e_8\rangle$, and $V=H\oplus\langle z=e_9\rangle$. Therefore every $B\in L$ has the form

$$
B=\gamma+tze_{27},\qquad \gamma\in\Lambda^3H.
$$

This follows by separating the $z$-degree in $B\alpha=0$: the coefficient of $z$ is in $\operatorname{Ann}^2_H(\alpha)=\langle e_{27}\rangle$.

Pair multiplication by $B$ in degree three with the top exterior product on $V$, and split its source as

$$
\Lambda^3V=\Lambda^3H\oplus z\Lambda^2H,
\qquad (\dim\Lambda^3H,\dim\Lambda^2H)=(56,28).
$$

The resulting alternating matrix has block form

$$
\begin{pmatrix} A&C\\-C^{\mathsf T}&0\end{pmatrix},
\qquad \operatorname{rank}A\le\operatorname{rank}(e_{27}:\Lambda^3H\to\Lambda^5H)=\binom63=20.
$$

The off-diagonal part has rank at most $2\cdot28=56$, so every $B\in L$ satisfies

$$
\boxed{\operatorname{rank}(B:\Lambda^3V\to\Lambda^6V)\le76<80.}
$$

The value $80$ is the globally maximal cubic middle rank in dimension nine used by the parent investigation. Consequently this example is unreachable from that maximal-rank locus. The block argument was supplied by the parent investigation and checked here directly.

Nevertheless, $L$ does contain lower-regular forms. A concrete integer witness is

$$
\boxed{B=2e_{123}-2e_{125}+2e_{145}-2e_{157}+e_{236}+e_{247}+e_{456}+2e_{478}.}
$$

Direct signed exterior multiplication gives $\alpha_6B=0$. For multiplication $B:\Lambda^2V\to\Lambda^5V$, take all 36 source columns in the lexicographic order of increasing pairs, and take the following 36 target rows, in their displayed order:

```text
12345 12346 12347 12348 12349 12356 12357 12358 12359
12367 12368 12369 12378 12379 12389 12456 12457 12458
12459 12467 12478 12479 12567 12568 13456 13457 13458
13459 13478 14567 14578 23456 23457 23478 24567 24578
```

The exact determinant of this square minor is

$$
268435456=2^{28}\ne0.
$$

Thus $B$ has lower multiplication rank exactly $36=\dim\Lambda^2V$. The preserved script computes the product $\alpha_6B$ and this specified determinant directly; the JSON records the witness coefficients, row order, determinant, and derived rank. The existence of this witness implies that lower-regular forms constitute a nonempty Zariski-open subset of $L$.

## Reachability of the five-term form

Here the exact rational calculation gives

$$
R=\langle e_{12}\rangle,\qquad e_{12}L=0.
$$

In particular, every $B\in L$ has the nonzero degree-two annihilator $e_{12}$. Hence no $B\in L$ is lower-regular. This already excludes the intended reachable locus, independently of its middle-rank requirement.

## Boundary

The unrestricted conormal inequality is false, even in dimension nine, and its failure does not by itself force lower-irregularity throughout $L$. Neither displayed failure disproves the inequality under the combined global-maximal-rank and lower-regular reachability hypotheses, and neither is an RC counterexample.
