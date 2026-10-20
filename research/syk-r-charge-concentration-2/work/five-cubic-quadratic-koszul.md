# Five-cubic quadratic coefficient calculation

Date: 2026-10-20. Author: Lacia research team.

Status: exact rational rank for one actual coefficient tuple, and a uniform obstruction for its quadratic-polynomial coefficient family. These concern the free associated-graded map. A kernel of this map need not lift to the full exterior wall kernel.

## Result

Let \(E_i\) be the exterior algebra on the \(i\)-th seven-dimensional block, let \(a_i\) be its stable cubic, and put

\[
F_i=E_i/\operatorname{Ann}(a_i),\qquad
\operatorname{Hilb}(F_i;z)=1+7z+21z^2+7z^3+z^4,\qquad
F=\bigotimes_{i=1}^5F_i.
\]

Fix actual quadratic classes \(\omega_i\in(F_i)_2\) satisfying \(\omega_i^2\ne0\) and \(\operatorname{rank}(\omega_i:(F_i)_1\to(F_i)_3)=6\). For

\[
b_i=\prod_{j\ne i}\omega_j,
\]

the actual free Koszul map

\[
\kappa:\Lambda^2\mathbb C^5\otimes F_6
\longrightarrow\Lambda^3\mathbb C^5\otimes F_{14},
\qquad
\kappa(\alpha\otimes f)=
\sum_i(e_i\wedge\alpha)\otimes b_if
\]

has

\[
\dim(\text{source})=\dim(\text{target})=11\,051\,250,
\quad
\operatorname{rank}\kappa=1\,247\,946,
\quad
\dim\ker\kappa=\dim\operatorname{coker}\kappa=9\,803\,304.
\tag{1}
\]

For every tuple of homogeneous quartic polynomials \(b_i(\omega_1,\ldots,\omega_5)\), the same free map satisfies

\[
\boxed{\dim\ker\kappa\ge5\,575\,590.}
\tag{2}
\]

Thus the family using one quadratic per block cannot make this free leading map injective. Statement (2) does not exclude the corresponding full wall family: a leading kernel can be removed by higher filtration components.

## Actual chain decomposition

The required quadratic locus is nonempty by an explicit specialization. On each seven-dimensional block, use the canonical stable cubic

\[
\phi=z\Omega+X+Y,\qquad
\Omega=x_1y_1+x_2y_2+x_3y_3,\qquad
X=x_1x_2x_3,\qquad Y=y_1y_2y_3,
\]

and take \(\omega=\Omega\). Since \(X\Omega=Y\Omega=0\),

\[
\phi\Omega^2=z\Omega^3\ne0.
\]

Thus \(\omega^2\) is nonzero in \(F=E/\operatorname{Ann}(\phi)\). The Gorenstein pairing identifies the rank of multiplication \(\omega:F_1\to F_3\) with the rank of

\[
(u,v)\longmapsto\operatorname{top}(\phi\Omega uv)
=\operatorname{top}(z\Omega^2uv).
\]

This alternating form is nondegenerate on \(U=\langle x_1,y_1,x_2,y_2,x_3,y_3\rangle\) and has radical \(\mathbb Cz\), so its rank is six. The specialization therefore realizes both chain conditions with actual exterior coefficients, and their simultaneous validity is a nonempty open condition.

As a module over \(t_i=\omega_i\), with \(\deg t_i=2\), each \(F_i\) has the following chain decomposition.

| Chain length | Starting degree | Multiplicity |
| ---: | ---: | ---: |
| 3 | 0 | 1 |
| 2 | 1 | 6 |
| 1 | 2 | 20 |
| 1 | 1 | 1 |
| 1 | 3 | 1 |

The length-three chain is \(1,\omega_i,\omega_i^2\). The rank-six map between degrees one and three supplies the six length-two chains and the remaining two odd-degree singleton chains. In degree two, the complement to \(\omega_i\) in the kernel of multiplication to degree four has dimension twenty.

Choosing each chain basis by successive multiplication makes every nonzero \(t_i\)-arrow have coefficient one. Consequently the tensor decomposition describes the action of the actual quadratics, including their shared coefficients. It does not replace multiplication entries by independent variables.

For a tensor chain with capacities \(c_i=\text{length}_i-1\) and total starting degree \(S\), write

\[
M=\mathbb C[t_1,\ldots,t_5]/(t_1^{c_1+1},\ldots,t_5^{c_5+1}),
\qquad
P(z)=\prod_i(1+z+\cdots+z^{c_i}).
\]

Its exterior-degree-\(d\) component has dimension \([z^{(d-S)/2}]P(z)\). A negative or nonintegral coefficient index means zero.

## Exact small block

For the tuple in (1), a source basis vector \(e_I\otimes t^p\) has \(|I|=2\). Its \(i\)-th image, when nonzero, is

\[
(-1)^{|\{j\in I:j<i\}|}
e_{I\cup\{i\}}\otimes t^{p+\mathbf1-\mathbf e_i}.
\]

The multigrading

\[
\gamma=p-|I|\mathbf1+\mathbf1_I
\]

is preserved. For fixed \(\gamma\), a source mask \(I\) determines its exponent vector uniquely, and the same holds on the target. Every block therefore has at most \(\binom52=10\) columns and \(\binom53=10\) rows.

The [program](five-cubic-quadratic-koszul.py) performs exact integer row operations on these blocks. It groups tensor-chain types under permutation of the five factors, retaining the factor-permutation multiplicity and all local chain multiplicities. This permutation grouping preserves rank because the coefficient tuple is equivariant under simultaneous permutation of \(e_i\) and \(t_i\).

The [record](five-cubic-quadratic-koszul.json) contains all 126 type-count rows and the weighted block histogram. It uses 210 distinct small matrix rank calculations. Its weighted source and target dimensions both equal

\[
10[z^6](1+7z+21z^2+7z^3+z^4)^5=11\,051\,250,
\]

and its weighted rank gives (1). No large matrix or finite-field rank inference is used.

## Uniform obstruction

Every polynomial in the \(t_i\) preserves each tensor-chain summand. For an ordered chain tuple with multiplicity \(w\), every quartic coefficient tuple therefore contributes at least

\[
10w\max\!\left(
[z^{(6-S)/2}]P(z)-[z^{(14-S)/2}]P(z),0
\right)
\]

to the kernel. Summing these contributions gives

\[
2\,995\,750.
\tag{3}
\]

There is an additional contribution when \(S=6\) and \(\sum_i c_i=4\). The source and target chain components are then \(M_0\) and \(M_4\), both one-dimensional. Each \(b_i\) is a scalar multiple of the unique socle vector. The resulting map is therefore

\[
u\wedge-:\Lambda^2\mathbb C^5\to\Lambda^3\mathbb C^5
\]

for a single vector \(u\). Its rank is at most \(\binom42=6\), so its kernel has dimension at least four. These balanced chains contribute nothing to (3), making their contribution additional.

In the order of the five chain types in the table, their multiplicity is:

| Type-count vector | Weighted multiplicity |
| --- | ---: |
| \((0,4,1,0,0)\) | 129,600 |
| \((1,2,0,1,1)\) | 2,160 |
| \((1,2,2,0,0)\) | 432,000 |
| \((2,0,1,1,1)\) | 1,200 |
| \((2,0,3,0,0)\) | 80,000 |

The total is \(644\,960\). Thus

\[
2\,995\,750+4(644\,960)=5\,575\,590,
\]

proving (2). This is a uniform lower bound, not a claim that the generic kernel achieves it.

## Filtration scope

The exact rank in (1) supplies a nonempty open rank condition in the full multiplier parameter space: generically the free map has kernel at most \(9\,803\,304\). If the separate torsion analysis supplies nonempty injectivity opens for all the other graded factors of \((J^2)^{12}\), those opens intersect this rank open in the full irreducible coefficient space. Under that additional input, the filtration gives

\[
\dim\ker\!\left(C:(J^2)^{12}\to E^{23}\right)\le9\,803\,304
\]

generically. The displayed monomial tuple itself is not asserted to lie in those torsion opens.

Neither the uniform lower bound for the free map nor the conditional upper bound on \(J^2\) determines the full central wall kernel. Those are distinct statements requiring the remaining filtration analysis.

## Reproduction

```sh
uv run research/syk-r-charge-concentration-2/work/five-cubic-quadratic-koszul.py
```

The program uses only the Python standard library and writes the linked JSON record.
