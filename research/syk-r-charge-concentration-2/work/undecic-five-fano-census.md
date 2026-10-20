# Undecic five-Fano census

The proposed \(q=11,n=35\) family has **23,320 coefficients**, **12 merged character orbits**, and maximum wall-block dimension **52,300**. The six old character types have coordinate-star cross arrays of at most **615,032,064 bytes**, or \(0.573\) GiB in float32 storage. These are exact dimension and storage counts; no multiplication matrix or rank calculation was performed.

The calculation is reproducible with [the script](undecic-five-fano-census.py); [the JSON](undecic-five-fano-census.json) retains all integer counts, literal representatives, coordinate categories, and coefficient degree patterns.

## Family

Take five seven-dimensional full Fano regions, whose coordinate charges are the seven nonzero elements of \(\mathbb F_2^3\). The old grading group is

\[
G=(\mathbb F_2^3)^5.
\]

Quotient by \(v=(1,1,1,1,1)\), leaving rank fourteen. The allowed degree-eleven coefficient is the sum of its old charge-zero and old charge-\(v\) components. A quotient character is the pair \(\{\chi,\chi+v\}\).

Use the established local Hilbert polynomials

\[
A(t)=1+7t^3+7t^4+t^7,
\qquad
M(t)=t+3t^2+4t^3+4t^4+3t^5+t^6
\]

for zero and nonzero old local characters. Thus

\[
\dim E^{11}_0=[t^{11}]A(t)^5=10430,
\qquad
\dim E^{11}_v=[t^{11}]M(t)^5=12890.
\]

The old charge-zero coefficient has exactly two local degree patterns, allowing all permutations:

| Sorted local degree | Dimension |
| --- | ---: |
| \((0,0,0,4,7)\) | 140 |
| \((0,0,3,4,4)\) | 10,290 |

The charge-\(v\) coefficient has the nine sorted degree patterns

\[
\begin{gathered}
(1,1,1,2,6),\quad(1,1,1,3,5),\quad(1,1,1,4,4),\\
(1,1,2,2,5),\quad(1,1,2,3,4),\quad(1,1,3,3,3),\\
(1,2,2,2,4),\quad(1,2,2,3,3),\quad(2,2,2,2,3).
\end{gathered}
\]

The JSON gives each pattern's permutation count and coefficient dimension.

## Old character

Under region permutation and the full local linear groups, an old character is classified by its number \(k\) of nonzero regions. Its wall dimension is

\[
d_k=[t^{12}]A(t)^{5-k}M(t)^k.
\]

| \(k\) | Old character count \(\binom5k7^k\) | Literal representative | \(d_k\) |
| ---: | ---: | --- | ---: |
| 0 | 1 | \((0,0,0,0,0)\) | 15,435 |
| 1 | 35 | \((0,0,0,0,1)\) | 25,534 |
| 2 | 490 | \((0,0,0,1,1)\) | 23,533 |
| 3 | 3,430 | \((0,0,1,1,1)\) | 24,015 |
| 4 | 12,005 | \((0,1,1,1,1)\) | 25,001 |
| 5 | 16,807 | \((1,1,1,1,1)\) | 26,150 |

The weighted dimension sum is \(\binom{35}{12}=834451800\).

## Single-region isotropic cut

For an old character with \(k\le4\) nonzero regions, choose one zero-character region and use its local subspace \(I=A^3\oplus A^7\). The degree-twelve source with this local factor has dimension

\[
U_k=7[t^9]A(t)^{4-k}M(t)^k
+[t^5]A(t)^{4-k}M(t)^k.
\]

Because \(I^2=0\), this is an isotropic subspace of the symmetric wall form. It forces raw nullity at least \(\max(0,2U_k-d_k)\).

| \(k\) | \(U_k\) | Forced raw nullity |
| ---: | ---: | ---: |
| 0 | 9,604 | 3,773 |
| 1 | 12,057 | 0 |
| 2 | 10,672 | 0 |
| 3 | 11,386 | 0 |
| 4 | 12,220 | 0 |
| 5 | No zero-character region | 0 |

The separate [support-Hall calculation](undecic-five-fano-support-hall.json) gives the stronger old-type raw-nullity lower bounds

\[
(8575,\ 406,\ 2023,\ 1933,\ 7293,\ 6480)
\]

for \(k=0,\ldots,5\). These supplied bounds show that the old kernels cannot be treated as small perturbative residuals merely because their cross arrays fit comfortably in memory. The mixed orbit support cuts pass in that separate calculation; this is a necessary support condition and does not establish physical rank.

## Merged character

The stabilizer of local character \(1\) has three character types: \(0\), \(1\), and \(O=\mathbb F_2^3\setminus\{0,1\}\). Write their region counts as \((n_0,n_1,n_O)\). Adding \(v\) exchanges \(n_0,n_1\), so choose \(n_0\le n_1\). These choices give twelve orbits.

For \(n_0\ne n_1\), the quotient-character multiplicity is

\[
\frac{5!}{n_0!n_1!n_O!}\,6^{n_O};
\]

for \(n_0=n_1\), divide this expression by two. The two old types are \(k=5-n_0\) and \(k'=5-n_1\), and the merged dimension is \(d_k+d_{k'}\).

In the table, the literal representative \(\chi\) is a five-tuple. Its partner is obtained by adding \(1\) in every region, so \(0\leftrightarrow1\) and \(2\leftrightarrow3\). All target dimensions equal their displayed source dimensions.

| \((n_0,n_1,n_O)\) | Multiplicity | Literal \(\chi\) | Old types \((k,k')\) | Old dimensions | Merged dimension |
| --- | ---: | --- | --- | --- | ---: |
| \((0,5,0)\) | 1 | \((1,1,1,1,1)\) | \((5,0)\) | \(26150+15435\) | 41,585 |
| \((1,4,0)\) | 5 | \((0,1,1,1,1)\) | \((4,1)\) | \(25001+25534\) | 50,535 |
| \((2,3,0)\) | 10 | \((0,0,1,1,1)\) | \((3,2)\) | \(24015+23533\) | 47,548 |
| \((0,4,1)\) | 30 | \((1,1,1,1,2)\) | \((5,1)\) | \(26150+25534\) | 51,684 |
| \((1,3,1)\) | 120 | \((0,1,1,1,2)\) | \((4,2)\) | \(25001+23533\) | 48,534 |
| \((2,2,1)\) | 90 | \((0,0,1,1,2)\) | \((3,3)\) | \(24015+24015\) | 48,030 |
| \((0,3,2)\) | 360 | \((1,1,1,2,2)\) | \((5,2)\) | \(26150+23533\) | 49,683 |
| \((1,2,2)\) | 1,080 | \((0,1,1,2,2)\) | \((4,3)\) | \(25001+24015\) | 49,016 |
| \((0,2,3)\) | 2,160 | \((1,1,2,2,2)\) | \((5,3)\) | \(26150+24015\) | 50,165 |
| \((1,1,3)\) | 2,160 | \((0,1,2,2,2)\) | \((4,4)\) | \(25001+25001\) | 50,002 |
| \((0,1,4)\) | 6,480 | \((1,2,2,2,2)\) | \((5,4)\) | \(26150+25001\) | 51,151 |
| \((0,0,5)\) | 3,888 | \((2,2,2,2,2)\) | \((5,5)\) | \(26150+26150\) | 52,300 |

The multiplicities sum to \(16384=2^{14}\). Their dimension-weighted sum is again \(834451800\). For an executable encoding, use \(\sum_{i=0}^{4}\chi_i2^{3i}\); then \(v=4681\). Both encoded characters of every pair are retained in the JSON.

## Coordinate star

For a chosen coordinate \(e\), let \(W\) contain the degree-twelve basis monomials containing \(e\), and let \(U\) contain those avoiding \(e\). The cross array has shape

\[
B:\quad w\times(d_k-w),
\qquad w=\dim W.
\]

There are three old-character coordinate categories:

* \(Z\): a coordinate in a zero-character region, with \(7(5-k)\) choices.
* \(M\): the coordinate equal to the nonzero local character, with \(k\) choices.
* \(O\): another coordinate in a nonzero-character region, with \(6k\) choices.

Deleting a local coordinate of charge \(a\) gives the following local polynomials for the residual degree-eleven calculation:

\[
\begin{aligned}
D_0(t)&=1+4t^3+3t^4,\\
D_a(t)&=3t^2+4t^3+t^6,\\
D_b(t)&=t+2t^2+2t^3+2t^4+t^5
\quad(b\notin\{0,a\}).
\end{aligned}
\]

Indeed, \(A=D_0+tD_a\), \(M=D_a+tD_0\), and \(M=(1+t)D_b\). For category \(Z\), use \(D_a\) times the other four region polynomials; for category \(M\), use \(D_0\); and for category \(O\), use \(D_b\). Taking degree eleven gives:

| \(k\) | \(Z\): count, \(w\) | \(M\): count, \(w\) | \(O\): count, \(w\) |
| ---: | --- | --- | --- |
| 0 | \(35,\ 5292\) | — | — |
| 1 | \(28,\ 8757\) | \(1,\ 7152\) | \(6,\ 9010\) |
| 2 | \(21,\ 7724\) | \(2,\ 8802\) | \(12,\ 8549\) |
| 3 | \(14,\ 7866\) | \(3,\ 9186\) | \(18,\ 8361\) |
| 4 | \(7,\ 8304\) | \(4,\ 9063\) | \(24,\ 8568\) |
| 5 | — | \(5,\ 9192\) | \(30,\ 8928\) |

Every listed \(w\) is at most \(d_k-w\). The smallest cross array for each old type is:

| \(k\) | Category | \(B\) shape | Float32 bytes | GiB |
| ---: | --- | --- | ---: | ---: |
| 0 | \(Z\) | \(5292\times10143\) | 214,707,024 | 0.200 |
| 1 | \(M\) | \(7152\times18382\) | 525,872,256 | 0.490 |
| 2 | \(Z\) | \(7724\times15809\) | 488,434,864 | 0.455 |
| 3 | \(Z\) | \(7866\times16149\) | 508,112,136 | 0.473 |
| 4 | \(Z\) | \(8304\times16697\) | 554,607,552 | 0.517 |
| 5 | \(O\) | \(8928\times17222\) | 615,032,064 | 0.573 |

Literal coordinate indices are retained in the JSON. These byte counts describe one dense cross array and exclude factors, workspace, and metadata. Counting all 35 coordinate choices for each merged representative gives a largest minimum merged array of \(17856\times34444\), requiring \(2460128256\) bytes, or \(2.291\) GiB. The old-block decomposition therefore has materially smaller cross arrays. Dimension counts do not certify full row rank or identify an admissible star for a rank proof.

## Symmetry

At \(p=12\), the wall pairing

\[
Q_C(\alpha,\beta)=\operatorname{top}(\alpha\wedge C\wedge\beta)
\]

is symmetric. With this convention the merged deformation has blocks

\[
\begin{pmatrix}A&tG\\tG^{\mathsf T}&D\end{pmatrix},
\]

and eliminating an invertible \(D\) gives \(A-t^2GD^{-1}G^{\mathsf T}\). These signs must be used in any later certificate.
