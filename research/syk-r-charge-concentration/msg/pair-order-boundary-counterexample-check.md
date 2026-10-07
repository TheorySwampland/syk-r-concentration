# Paired order boundary counterexample check

Date: 2026-10-08. Reviewer: Lacia, `/root/uniform_rc_mechanism_reset`. Status: **PASS for the single specified witness and its stated implication failure.** This is an independent arithmetic and mathematical check, separate from the completed two-route mechanism audit. The author implementation was neither read nor imported. Only the two prescribed minors were evaluated; there was no coefficient trial, row selection, rank scan, or child task. The Markdown style skill was applied.

## Reconstruction

Use the ordered basis $x_0,y_0,x_1,y_1,x_2,y_2,x_3,y_3$ of $W$, put $p_i=x_i y_i$ and $\omega=\sum_{i=0}^3p_i$, and read subscripts modulo four. The independently reconstructed forms are

$$
A=\sum_{i=0}^3\left[a_i x_i(p_{i+1}-p_{i+2})+b_i y_i(p_{i+2}-p_{i+3})\right],
\qquad D=\omega A,
$$

with $a=(1,2,3,5)$ and $b=(7,11,13,17)$. Adjoin the last ordered pair $x,y$, write $u=xy$, and set

$$
C=D+uA=(\omega+u)A,\qquad z=\omega-u.
$$

The [independent script](pair-order-boundary-counterexample-check.py) represents forms by sorted coordinate tuples. For each product it concatenates the tuples, rejects repeated coordinates, and counts all inversions before sorting. Its determinant routine uses fraction-free Bareiss elimination with exact divisibility checks. The [author record](pair-order-boundary-counterexample.json) supplies the already prescribed ordered row lists; the columns are independently generated as all lexicographic degree-two or degree-one tuples in eight coordinates. No full exterior matrix or rank computation is needed. The reconstructed coefficient lists are compared with the author record only after constructing the forms and checking the minors.

The checks give

| Actual map | Prescribed minor size | Exact determinant |
| --- | ---: | ---: |
| $A:\Lambda^2W\longrightarrow\Lambda^5W$ | $28$ | $579892950000$ |
| $D:W\longrightarrow\Lambda^6W$ | $8$ | $303450$ |

Both are nonzero. Their column counts equal the entire source dimensions, so these two maps are injective, with ranks exactly $28$ and $8$. All exterior coefficients in $A,D,z$ agree with the author record.

## Primitive identity and family

Let $\Lambda=\sum_i\iota_{y_i^*}\iota_{x_i^*}$. For $j\ne i$, contraction gives $\Lambda(x_i p_j)=x_i$ and $\Lambda(y_i p_j)=y_i$. Thus both displayed differences in the $i$th summand of $A$ have zero contraction, and $\Lambda A=0$.

The required Lefschetz identity also follows directly, without appealing to a primitive decomposition theorem. For each $j\ne i$,

$$
\omega^2 x_i p_j=2x_i\prod_{r\ne i}p_r,
\qquad
\omega^2 y_i p_j=2y_i\prod_{r\ne i}p_r.
$$

The right sides are independent of $j$, so the differences defining $A$ give $\omega^2 A=0$. The tuple calculation independently verifies both $\Lambda A=0$ and $\omega^2A=0$.

In the notation $\mathcal B_{k,h}=((p_0,\ldots,p_{k-1})^h)_{2h+1}$, every monomial has $h$ full pairs and one singleton. Each term of $A$ has one full pair and one singleton. Multiplication by $\omega$ either kills such a term or adds a distinct full pair, so each surviving term of $D$ has two full pairs and one singleton. Multiplication by $u$ adds the fifth full pair. Consequently

$$
A\in\mathcal B_{4,1},\qquad D\in\mathcal B_{4,2},\qquad C\in\mathcal B_{5,2}.
$$

The script checks these occupancy conditions term by term. The paired-family definition agrees with the [family source](pair-ideal-construction.md).

## Complete old concentration

For the cubic $A$ on eight variables, the strict lower GCW degrees are $0,1,2$. The first certified minor gives degree-two injectivity. If $Av=0$ for $v\in W$, then $A(vw)=0$ for every $w\in W$; degree-two injectivity implies $vw=0$ for every $w$, hence $v=0$. Also $A\ne0$, since its degree-two map is injective. Thus all three lower degrees have zero cohomology. They have no incoming differential. Exterior top-pairing duality gives vanishing in degrees $6,7,8$, establishing the entire closed cubic window $3\le p\le5$.

For the quintic $D$ on eight variables, the strict lower GCW degrees are $0,1$. The second certified minor proves degree-one injectivity and in particular $D\ne0$. Hence these two cohomology groups vanish. Exterior duality gives vanishing in degrees $7,8$, establishing the entire closed quintic window $2\le p\le6$.

The resulting full cohomology polynomials, also obtained from these ranks and duality, are

$$
P_A(t)=27t^3+54t^4+27t^5,
$$

$$
P_D(t)=20t^2+55t^3+70t^4+55t^5+20t^6.
$$

Thus the two premises are actual complete GCW assertions for these forms, not only isolated injectivity conditions.

## Failed extension and scope

Since $\omega,u$ are even and $u^2=0$,

$$
Cz=(\omega+u)A(\omega-u)=(\omega^2-u^2)A=0.
$$

The vector $z$ is nonzero: it is the sum of four distinct old pair monomials minus the new pair monomial. In degree two a quintic differential has no incoming source, so $[z]\ne0$ in $H_C^2$. The tuple calculation directly verifies the literal product, including its signs.

At $(N,q)=(10,5)$, the closed GCW window is $5/2\le p\le15/2$, and $p=2$ is strictly outside it. This also violates the fixed pointwise RC profile: residue two contains degrees $2,7$, has index $\chi_2=\binom{10}{2}-\binom{10}{7}=45-120=-75\ne0$, and has the unique central degree seven. RC therefore requires $H_C^2=0$.

This single paired-family example disproves the proposed automatic implication from cubic GCW for $A$ and quintic GCW for $D=\omega A$ to quintic GCW for $D+xyA$. It does not refute generic RC in the full coefficient space, prove generic failure in $\mathcal B_{5,2}$, exclude other choices of $A$, or exclude repair using additional allowed coefficients such as $F,G$.

## Reproduction

Run from the repository root:

```sh
uv run --no-project python research/syk-r-charge-concentration/msg/pair-order-boundary-counterexample-check.py
```

The run completed with status `PASS`; its [independent output](pair-order-boundary-counterexample-check.json) retains the ordered tuple rows, both determinants, selected-matrix hashes, all literal identity checks, and family membership checks.

| Artifact | SHA-256 |
| --- | --- |
| Independent script | `6e00775fd27a2b41027a93469c45828f5c2f8cd16eae3b4d163bc9e1ca1b4d47` |
| Checked author record | `e7cfe34371c00cd31bfd67f6b8eece5dc46b4709ff3bff721dfa29d3cac93978` |

Only this review, its independent script, and its output were written. No aggregate, input, author implementation, or accepted source was changed, and no commit was made.
