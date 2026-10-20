# An actual support obstruction to the enlarged double-star pairing

Date: 2026-10-20. Author: Lacia research team.

Status: a new obstruction to a specified structured witness family, with exact finite certificates. It does not prove or refute RC. The argument has not received a separate independent mathematical review.

The subsequent [symmetry-breaking construction](symmetry-breaking-route.md) lifts all 180 endpoint isolates in the actual quotient with an explicit nondegenerate pairing. It does not supply an absolute upper bound on the remaining kernel; the obstruction below still applies when both coefficients preserve the full group.

## Result

Let \(G=K_2\mathbin{\mathrm{join}}C_5\), let \(U\) have the 32 oriented-edge coordinates of \(G\), and put \(W=U\oplus\mathbb Cz\). Retain the full residual double-star diagonalizable group

\[
H=\ker\chi_{\nu_5}\cap\ker\chi_{\nu_6},
\qquad
\nu_5=6e_5-e_6-\sum_{i=0}^4e_i,\quad
\nu_6=6e_6-e_5-\sum_{i=0}^4e_i.
\]

The order-seven component of \(H\) is included. For arbitrary

\[
\beta\in(\Lambda^{11}W)^H,\qquad
\theta\in(\Lambda^9W)^H,
\qquad B=\beta+xy\theta\in\Lambda^{11}(W\oplus\mathbb Cx\oplus\mathbb Cy),
\]

the degree-twelve multiplication map has

\[
\operatorname{corank}\bigl(B:\Lambda^{12}\mathbb C^{35}
\longrightarrow\Lambda^{23}\mathbb C^{35}\bigr)\ge734.
\tag{1}
\]

Thus the whole common-\(H\)-invariant two-auxiliary family misses the raw threshold \(595\) supplied by the cubic-star action theorem. This conclusion does not assume critical injection, contact coefficients, or genericity inside this family.

For nonzero \(\beta\), the proof also gives

\[
d=\dim H_\beta^{11}\ge181.
\tag{2}
\]

If \(\beta\) satisfies the critical degree-ten injection, its actual endpoint pairing has \(e\ge370\). This conditional statement retains the incoming quotient; the unconditional raw bound (1) does not need it.

The conclusion requires both coefficients to retain \(H\). It does not exclude an \(H\)-invariant \(\beta\) paired with an unrestricted \(\theta\), coefficients breaking \(H\), a different auxiliary architecture, or a witness meeting a stronger action threshold.

## Complete character and coordinate convention

Order the undirected edges as

\[
(0,1),(1,2),(2,3),(3,4),(4,0),
(5,0),(6,0),(5,1),(6,1),\ldots,(5,4),(6,4),(5,6).
\]

Each listed edge supplies its listed orientation followed by its reverse. These are coordinates \(0,\ldots,31\); coordinate \(32\) is \(z\). A nonnegative integer mask records the corresponding exterior monomial.

For a root weight \(w=(w_0,\ldots,w_6)\), its complete \(H\)-character is

\[
\bar w=(w_1-w_0,w_2-w_0,w_3-w_0,w_4-w_0,
(w_5-w_0)\bmod7).
\tag{3}
\]

The kernel of this map is exactly \(\mathbb Z\nu_5+\mathbb Z\nu_6\). Indeed, vanishing of the first four coordinates makes the five cycle coordinates equal; the last coordinate is precisely the remaining divisibility condition for an integral combination of the two star weights. Hence (3) does not replace \(H\) by its connected component.

Cycle rotations and reflections, exchange of vertices \(5,6\), and simultaneous reversal of every arc preserve the graph and the star lattice. Their action generates the finite monomial orbits used below. Simultaneous reversal identifies opposite-character dimensions.

## A compact certificate for the critical kernel

The [self-contained certificate](graph-pairing/isolate-certificate.py) gives eleven representative monomials \(z\alpha\), with \(\deg\alpha=10\).

| Representative mask | Orbit size |
| ---: | ---: |
| 4296365349 | 20 |
| 4296365350 | 10 |
| 4296365353 | 10 |
| 4296370725 | 20 |
| 4296370729 | 20 |
| 4296447270 | 10 |
| 4316026264 | 10 |
| 4316113556 | 10 |
| 4317336960 | 10 |
| 5440416261 | 40 |
| 5440449028 | 20 |

These are 180 different monomials in 180 distinct nonzero \(H\)-characters. For each representative, the certificate counts every \(H\)-invariant exterior monomial supported on its unused arc coordinates. Its degree-eleven count is zero. Consequently

\[
\beta(z\alpha)=0
\quad\text{for every }\beta\in(\Lambda^{11}W)^H.
\tag{4}
\]

Terms of \(\beta\) containing \(z\) vanish immediately; the exhaustive zero count handles every remaining coefficient, including all permitted star weights. Symmetry proves (4) for each entire orbit. This is a literal common annihilator statement, not a numerical rank sample or a relaxation with independent matrix entries.

For nonzero \(\beta\), the incoming line \(\mathbb C\beta\) has trivial character and is independent of these 180 vectors. The critical top pairing is alternating, and its size

\[
\binom{33}{11}=193536720
\]

is even. Its kernel therefore has even dimension, at least \(182\), and removal of the incoming line proves (2).

The [exact JSON record](graph-pairing/isolate-certificate.json) includes every representative's weight, orbit size, and complete invariant-complement polynomial. The larger [isolate enumeration](graph-pairing/critical-isolate.cpp) and [record](graph-pairing/critical-isolate.txt) explain discovery: complete character blocks through size \(2048\) contain exactly these 180 isolated rows. The compact certificate independently establishes the required common annihilators without enumerating those blocks.

## The actual central wall block

Write \(V=W\oplus\mathbb Cx\oplus\mathbb Cy\). The top pairing for multiplication by \(B\) on \(\Lambda^{12}V\) splits into a vertical block

\[
x\Lambda^{11}W\oplus y\Lambda^{11}W
\]

and an orthogonal central block

\[
\mathcal C=\Lambda^{12}W\oplus xy\Lambda^{10}W
=\Lambda^{12}U\oplus z\Lambda^{11}U
\oplus xy\Lambda^{10}U\oplus zxy\Lambda^9U.
\tag{5}
\]

There is no cross pairing between these blocks: the complement of a vertical and a central source would require exactly one of \(x,y\), whereas \(B\) contains either neither or both. The vertical block has kernel dimension exactly twice the critical kernel dimension of \(\beta\).

For a character \(\lambda\), put

\[
a_\lambda=\dim(\Lambda^{12}U)_\lambda,\quad
x_\lambda=\dim(\Lambda^{11}U)_\lambda,\quad
z_\lambda=\dim(\Lambda^{10}U)_\lambda,\quad
y_\lambda=\dim(\Lambda^9U)_\lambda.
\]

Within (5), the subspace \(z\Lambda^{11}U\oplus zxy\Lambda^9U\) pairs to zero with itself. Hence the complete central block in character \(\lambda\) has kernel dimension at least

\[
c_\lambda=\max(0,x_\lambda+y_\lambda-a_\lambda-z_\lambda).
\tag{6}
\]

This is a raw pairing bound, requiring no lower exactness. The [exact character calculation](graph-pairing/endpoint-census.cpp) gives

\[
\sum_\lambda c_\lambda=210:
\quad170\text{ characters have }c_\lambda=1,\quad
20\text{ have }c_\lambda=2.
\tag{7}
\]

Its [saved output](graph-pairing/endpoint-census-H.txt) uses the complete character (3).

There are also 180 literal universal central kernel vectors \(z\alpha\), now with \(\deg\alpha=11\). Six orbit representatives and the complete dimensions of their characters are:

| Representative mask | \((a_\lambda,x_\lambda,z_\lambda,y_\lambda)\) | Monomial orbit size | Character count | Vectors per character |
| ---: | --- | ---: | ---: | ---: |
| 4316026265 | \((22,12,2,1)\) | 20 | 20 | 1 |
| 5440432645 | \((3,4,0,0)\) | 40 | 20 | 2 |
| 5440449029 | \((3,3,0,0)\) | 40 | 40 | 1 |
| 5442282006 | \((24,12,3,1)\) | 20 | 20 | 1 |
| 5442284052 | \((27,15,3,1)\) | 40 | 40 | 1 |
| 5442808336 | \((24,12,3,1)\) | 20 | 20 | 1 |

The same compact certificate counts all invariant monomials on each unused arc complement. Both degree-nine and degree-eleven counts are zero, proving

\[
\beta(z\alpha)=\theta(z\alpha)=0.
\tag{8}
\]

It also checks that the 160 characters across these six orbits are disjoint and outside all vector characters. Thus their monomial vectors are independent kernel vectors of the actual central block.

Only the second row overlaps a positive contribution in (6): it replaces one forced dimension by two in each of 20 characters. Every other row has \(c_\lambda=0\). Therefore (8) adds

\[
20+20+40+20+40+20=160
\]

dimensions beyond (7), giving

\[
\dim\ker(B|_{\mathcal C})\ge210+160=370.
\tag{9}
\]

The [central support calculation](graph-pairing/central-support.cpp) and [record](graph-pairing/central-support.txt) retain the initial discovery in all complete central blocks of size at most \(256\). An entry is permitted exactly when the two monomials are disjoint after reversing the second one's arcs. Their complement then has auxiliary support \(0,z,xy\), or \(zxy\), exactly as allowed by \(B=\beta+xy\theta\). Maximum support matching gives a rank upper bound for every actual coefficient tuple. All 160 improvements over (7) were subsequently identified as the literal vectors (8), so the small orbit certificate suffices for this improvement.

For \(\beta\ne0\), combining the vertical kernel bound \(2\cdot182\) with (9) gives (1). If \(\beta=0\), the entire vertical block is zero, so (1) is immediate.

## Incoming quotient and endpoint scope

When \(\beta\) has critical degree-ten injection, the known exact two-auxiliary calculation identifies the total central raw corank with \(33+e\). It is important not to subtract all 33 incoming dimensions from the 370 directions above.

Every character used in (7) and (9) occurs in a complete central block of size at most \(256\). None is a character of \(W\). For any arc coordinate, multiplying that coordinate by five complete edge pairs chosen from the other fifteen edges supplies at least \(\binom{15}{5}=3003\) distinct degree-eleven monomials in its character. The trivial character has at least \(\binom{16}{5}=4368\) degree-ten monomials. Thus vector characters have central block size greater than \(256\). The compact certificate additionally checks this exclusion directly for every orbit in (8).

The incoming \(\beta W\) therefore has zero component in every counted character. On the critical injection locus, central raw kernel and actual endpoint corank agree characterwise there, proving \(e\ge370\). Neither this endpoint interpretation nor the injection hypothesis is used in (1).

For the distinct parallel-edge root-torus family, the same dimension formula (6) gives \(160\), as recorded in [its output](graph-pairing/endpoint-census-parallel.txt). This strengthens its old endpoint dimension obstruction but does not exclude its mixed witness family under the threshold \(595\). No structural upper bound or actual witness for that remaining family is established here.

## Reproduction

The compact universal-annihilator certificate requires only Python's standard library:

```sh
uv run research/syk-r-charge-concentration-2/work/graph-pairing/isolate-certificate.py
```

The character count uses small integer arrays:

```sh
c++ -O2 -std=c++17 research/syk-r-charge-concentration-2/work/graph-pairing/endpoint-census.cpp -o /tmp/syk-r2-endpoint-census
/tmp/syk-r2-endpoint-census quotient
/tmp/syk-r2-endpoint-census parallel
```

The retained discovery programs can also be compiled as C++17. Invoke `critical-isolate quotient 2048` or `central-support quotient 256`. They enumerate exterior monomials and retain only the indicated complete small character blocks; they do not allocate any of the formerly identified large central coefficient matrices.

The result directs further graph work toward symmetry breaking, the distinct parallel-edge family, or another construction. It supplies no upper bound for unrestricted coefficients and no new unconditional RC parameter.
