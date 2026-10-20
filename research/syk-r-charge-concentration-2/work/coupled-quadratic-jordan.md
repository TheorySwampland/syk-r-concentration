# Coupled quadratic Jordan construction

Date: 2026-10-20. Status: exact local rational calculation and a finite-field certificate for an actual associated graded coefficient family; the quotient construction and ideal-layer transfer were independently reviewed.

Four explicit quartic polynomials in local quadratic forms give rank at least **7,810,232** on the **8,386,416**-dimensional all-free second-layer Koszul source. The resulting kernel upper bound is **576,184**. Only 217 truncated-polynomial-ring blocks were calculated, with at most 112 rows and 114 columns each.

This is a bound on the specified associated graded block. Its passage to the actual second ideal layer uses the filtration and the other summands in the [graded torsion construction](coupled-cubic-graded-torsion.md). No physical wall matrix was constructed.

## Actual local input

Use the fixed rational cubics from the [local certificate](coupled-cubic-local-certificate.json), on blocks of dimensions \(7,9,9,10\). The nine-variable cubic is reused on two disjoint blocks. Put

\[
G_i=\Lambda U_i/\operatorname{Ann}(a_i),
\qquad
G=G_7\otimes G_9\otimes G_9'\otimes G_{10}.
\]

The local Hilbert vectors are

\[
\begin{aligned}
G_7&:(1,7,21,7,1),\\
G_9&:(1,9,36,80,36,9,1),\\
G_{10}&:(1,10,45,119,119,45,10,1).
\end{aligned}
\]

Choose one fixed quadratic \(\omega_i\) in each local exterior algebra. All their integer coefficients are in the [new record](coupled-quadratic-jordan.json). They were selected once, with the recorded deterministic seeds; there was no seed search. The nine-variable quadratic is also reused on its disjoint copy.

The induced multiplication rank of \(\omega_i^r:G_i^d\to G_i^{d+2r}\) equals the ordinary exterior rank

\[
\operatorname{rank}\left(
a_i\omega_i^r:\Lambda^dU_i
\longrightarrow\Lambda^{d+3+2r}U_i
\right).
\tag{1}
\]

Indeed multiplication by \(a_i\) embeds \(G_i\) into the exterior algebra, with a shift of degree three. Formula (1) therefore computes the actual quotient operator, with its annihilator already removed.

The [program](coupled-quadratic-jordan.py) evaluates all needed ranks in (1) over \(\mathbb Q\). These are new local quadratic-power calculations; the previously certified cubic ranks are reused.

## Exact local graded Jordan string

A string \((d,\ell)\) has basis degrees

\[
d,d+2,\ldots,d+2(\ell-1),
\]

with quadratic multiplication carrying each basis vector to the next. The exact string multiplicities are:

| Local algebra | \((d,\ell)\) | Multiplicity |
| --- | --- | ---: |
| \(G_7\) | \((0,3)\) | 1 |
|  | \((1,1)\) | 1 |
|  | \((1,2)\) | 6 |
|  | \((2,1)\) | 20 |
|  | \((3,1)\) | 1 |
| \(G_9\) | \((0,4)\) | 1 |
|  | \((1,2)\) | 1 |
|  | \((1,3)\) | 8 |
|  | \((2,2)\) | 35 |
|  | \((3,1)\) | 70 |
|  | \((3,2)\) | 1 |
| \(G_{10}\) | \((0,4)\) | 1 |
|  | \((1,3)\) | 9 |
|  | \((1,4)\) | 1 |
|  | \((2,2)\) | 35 |
|  | \((2,3)\) | 9 |
|  | \((3,1)\) | 74 |
|  | \((3,2)\) | 35 |
|  | \((4,1)\) | 74 |

For completeness, if \(r(d,j)\) is the rank of \(\omega^j\) starting in degree \(d\), including \(r(d,0)=\dim G^d\) and zero for an out-of-range source or target degree, the multiplicity of the string starting at \(d\) and ending at \(e=d+2(\ell-1)\) is

\[
r(d,\ell-1)-r(d-2,\ell)
-r(d,\ell)+r(d-2,\ell+1).
\tag{2}
\]

The program applies (2) and checks that the resulting strings recover every local Hilbert vector. In particular the alternating obstructions in the seven- and nine-variable odd-degree chains are retained. No full Lefschetz assumption is made.

## A nearly injective first multiplier

Let

\[
L=\omega_7+\omega_9+\omega_9'+\omega_{10}.
\]

On the tensor product of two strings \((d,\ell)\) and \((e,m)\), multiplication by their sum has strings

\[
(d+e+2j,\ \ell+m-1-2j),
\qquad 0\le j<\min(\ell,m).
\tag{3}
\]

This is the usual elementary tensor rule for two nilpotent raising operators; it follows by identifying each string with an irreducible \(sl_2\) raising module after a diagonal rescaling.

Iterating (3) gives

\[
\dim G^6=1,397,736,
\qquad
\dim\ker(L^4:G^6\to G^{14})=7,059.
\tag{4}
\]

Exactly three global string types contribute to this kernel:

| Start degree | Length | Multiplicity |
| ---: | ---: | ---: |
| 4 | 5 | 9 |
| 6 | 3 | 92 |
| 6 | 4 | 6,958 |

Every such string contains degree six and ends before degree fourteen. All other strings containing degree six continue to degree fourteen. Thus (4) is an exact rational kernel dimension for this actual first multiplier.

A small kernel for one multiplier does not by itself prove exactness of the four-generator Koszul map. The next calculation treats that coupled map directly.

## Four actual quartic multipliers

Let \(A\) be a four-dimensional formal exterior-generator space with basis \(e_1,\ldots,e_4\). Choose four fixed homogeneous quartic polynomials

\[
P_i(x_1,x_2,x_3,x_4)\in\mathbb Z[x_1,x_2,x_3,x_4]_4,
\]

whose coefficients are all recorded, and set the actual even forms

\[
b_i=P_i(\omega_7,\omega_9,\omega_9',\omega_{10})
\in\Lambda^8V.
\]

The all-free second-layer differential is

\[
\delta_b:\Lambda^2A\otimes G^6
\longrightarrow\Lambda^3A\otimes G^{14},
\qquad
u\otimes\gamma\longmapsto
\sum_i e_i\wedge u\otimes b_i\gamma.
\tag{5}
\]

Its source dimension is \(6\cdot1,397,736=8,386,416\).

The four local quadratic operators preserve each tensor product of local Jordan strings. A tuple of lengths \(\boldsymbol\ell=(\ell_1,\ldots,\ell_4)\), with total starting degree \(D\), identifies this tensor product with

\[
T_{\boldsymbol\ell}
=\mathbb Q[x_1,x_2,x_3,x_4]/
(x_1^{\ell_1},\ldots,x_4^{\ell_4}),
\]

shifted by physical degree \(D\); one polynomial degree is two physical degrees. Only even \(D\le6\) contributes to (5), and the corresponding polynomial source degree is \(r=(6-D)/2\). The restriction of (5) is exactly

\[
\Lambda^2A\otimes(T_{\boldsymbol\ell})_r
\longrightarrow
\Lambda^3A\otimes(T_{\boldsymbol\ell})_{r+4},
\qquad
u\otimes f\longmapsto
\sum_i e_i\wedge u\otimes P_if.
\tag{6}
\]

All repeated appearances of a coefficient of \(P_i\) are retained. The finite matrices in (6) are not independently randomized.

The program groups identical \((\boldsymbol\ell,r)\) and multiplies their ranks by their exact local-string multiplicities. There are 217 nonempty source types. It evaluates the rank of each actual integer matrix modulo \(65521\), using the single recorded polynomial tuple. Every such rank is a lower bound for its rank over \(\mathbb Q\) and \(\mathbb C\).

The exact resulting totals are

\[
\operatorname{rank}\delta_b\ge7,810,232,
\qquad
\dim\ker\delta_b\le576,184.
\tag{7}
\]

The record contains the complete polynomial coefficients, each truncation type, its multiplicity, its row and column counts, and its finite-field rank. The script and prior local-cubic record are pinned by SHA-256 values in that record. The largest finite block has at most 112 rows and at most 114 columns.

## Relation to the actual ideal layer

The [graded torsion construction](coupled-cubic-graded-torsion.md) supplies the complementary one-cohomology-summand rank \(597,348\), and the established third ideal layer supplies rank \(26,032\). The former argument also requires the cubics to lie in a geometric open excluding specified decomposable local ideal elements. That additional open was not checked for the particular stored cubic tuple.

For the combined statement, let both the cubics and the unrestricted \(b_i\in\Lambda^8V\) vary. The cubics range over the irreducible open where their local multiplication ranks equal the certified profile. On this open, the quotient spaces \(G_i^d\), their tensor products, and the layer maps are vector bundles of constant rank. The certificate (7) therefore supplies a nonempty rank open in this joint parameter space. It intersects the nonempty geometric cubic open and the torsion and third-layer rank opens there. This establishes the following generic joint-parameter statement; it does not assert the combined bound for the exact stored cubic tuple.

Under the filtration's triangular projection, the three ranks combine to give

\[
\operatorname{rank}
\left(C:(J^2)^{12}\to E^{23}\right)
\ge
7,810,232+597,348+26,032
=8,433,612.
\tag{8}
\]

Since \(\dim(J^2)^{12}=9,010,001\), this gives

\[
\dim\left(\ker C\cap(J^2)^{12}\right)\le576,389.
\tag{9}
\]

The difference between (7) and (9) is the retained \(205\)-dimensional fixed annihilator in the second layer. The record (7) alone concerns the all-free block; the transfer (8) uses the cited filtration construction.

The residual kernel in (7) remains large, and the lower source layers of the full wall problem are separate. Thus this computation supplies a substantial partial upper bound but does not meet the raw wall target \(595\) or its residual target \(112\).

## Reproduction

Run:

```sh
uv run --no-project sage -python research/syk-r-charge-concentration-2/work/coupled-quadratic-jordan.py --output research/syk-r-charge-concentration-2/work/coupled-quadratic-jordan.json
```

The calculation constructs local exterior maps and the 217 small blocks only. It never allocates the physical \(834,451,800\)-dimensional wall source or a full second-layer matrix.
