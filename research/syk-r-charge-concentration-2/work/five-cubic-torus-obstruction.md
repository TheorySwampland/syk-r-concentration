# Five stable cubics and the full torus obstruction

Date: 2026-10-20. Author: Lacia research team.

Status: an exact character census and an unconditional endpoint obstruction for the full \(T^{10}\)-invariant family. This does not obstruct the same five-cubic family with unrestricted coefficients.

## Result

Let \(V=\bigoplus_{i=1}^5V_i\), with \(\dim V_i=7\), and write

\[
a_i=z_i(x_{i1}y_{i1}+x_{i2}y_{i2}+x_{i3}y_{i3})
+x_{i1}x_{i2}x_{i3}+y_{i1}y_{i2}y_{i3}.
\]

The torus \(T_i^2\) gives the seven generators the weights

\[
0,\quad e_1,\quad e_2,\quad -e_1-e_2,\quad
-e_1,\quad -e_2,\quad e_1+e_2,
\]

respectively. Put \(T^{10}=\prod_iT_i^2\). For every invariant \(C\in(\Lambda^{11}V)^{T^{10}}\), not merely those of the form \(C=\sum_i a_i b_i\), multiplication by \(C\) satisfies

\[
\dim H_C^{12}\ge 64\,800.
\tag{1}
\]

Here

\[
H_C^{12}
=\ker(C:\Lambda^{12}V\longrightarrow\Lambda^{23}V)/
C\Lambda^1V.
\]

Thus requiring every degree-eight \(b_i\) to be invariant cannot meet the raw central corank target \(595\): the raw corank is already at least \(64\,800\), without any injectivity assumption. The argument supplies kernel vectors in weight sectors absent from \(V\), so incoming boundaries do not affect the lower bound (1). If \(C:\Lambda^1V\to\Lambda^{12}V\) is injective, the raw corank is at least \(64\,835\), and the raw target \(595\) corresponds to the actual endpoint bound \(\dim H_C^{12}\le560\).

## Character census

For one block, the nineteen distinct weights fall into four classes. The polynomial in the third column gives the multiplicity of any one exact weight of that class in each exterior degree.

| Class | Number of weights | Exterior-degree polynomial |
|---|---:|---|
| Zero | \(1\) | \(P_0=1+t+3t^2+5t^3+5t^4+3t^5+t^6+t^7\) |
| Short | \(6\) | \(P_1=t+2t^2+3t^3+3t^4+2t^5+t^6\) |
| Long | \(6\) | \(P_2=t^2+t^3+t^4+t^5\) |
| Double short | \(6\) | \(P_3=t^3+t^4\) |

The long weights are

\[
\pm(e_1-e_2),\quad\pm(2e_1+e_2),\quad\pm(e_1+2e_2),
\]

and the double short weights are twice the six short weights.

For class counts \(n_0+n_1+n_2+n_3=5\), the dimension of each exact-weight source sector is

\[
d(n_0,n_1,n_2,n_3)
=[t^{12}]P_0^{n_0}P_1^{n_1}P_2^{n_2}P_3^{n_3},
\tag{2}
\]

and the number of such exact weights is

\[
\frac{5!}{n_0!n_1!n_2!n_3!}\,6^{n_1+n_2+n_3}.
\tag{3}
\]

Each \(P_j\) is palindromic around degree \(7/2\), so the target dimension at degree \(23\) equals (2). There is no character-dimension mismatch. The ordinary central pairing is symmetric because its two source arguments have even degree \(12\); pairing a weight with its negative therefore supplies no odd alternating-matrix obstruction by itself.

The [exact census](five-cubic-torus-census.json) contains all \(56\) class-count rows and all local weights. Its principal totals are:

| Quantity | Exact value |
|---|---:|
| Distinct full weights occurring in some degree | \(19^5=2\,476\,099\) |
| Full weights occurring at degree \(12\) | \(2\,312\,803\) |
| Total degree-\(12\) dimension | \(\binom{35}{12}=834\,451\,800\) |
| Zero-weight degree-\(12\) dimension | \(112\,110\) |
| Invariant degree-eight coefficient dimension | \(11\,710\) |
| Five coefficient spaces before their relations | \(58\,550\) |
| All invariant degree-eleven forms | \(71\,490\) |
| Invariant degree-eleven forms in \((a_1,\ldots,a_5)\) | \(38\,590\) |

## The alternating sector

Separate the five zero-weight generators \(z_i\), and put \(Z=\operatorname{span}(z_1,\ldots,z_5)\). Write \(E_i=\operatorname{span}(x_{i1},x_{i2},x_{i3},y_{i1},y_{i2},y_{i3})\). For a fixed full weight \(\chi\),

\[
(\Lambda V)_\chi
=\Lambda Z\otimes
\left(\Lambda\left(\bigoplus_iE_i\right)\right)_\chi.
\tag{4}
\]

Consider either of the two class counts

\[
(n_0,n_1,n_2,n_3)=(0,0,4,1)
\quad\text{or}\quad
(1,0,1,3).
\tag{5}
\]

In both cases, the second tensor factor in (4) has minimum degree \(11\) and a one-dimensional space in that degree. Its degree \(12\) component is zero. By complementing within the thirty nonzero-weight generators, it also has a one-dimensional degree-\(19\) component and zero degree-\(18\) component. Choose nonzero generators \(u_\chi\) and \(v_\chi\) of its degree-\(11\) and degree-\(19\) spaces, respectively.

Consequently,

\[
(\Lambda^{12}V)_\chi=u_\chi\Lambda^1 Z,
\qquad
(\Lambda^{23}V)_\chi=v_\chi\Lambda^4 Z.
\tag{6}
\]

Only the part of \(C\) with nonzero-weight-generator degree eight and \(z\)-degree three can contribute to the map in (6). Since both nonzero-weight-generator spaces are one-dimensional, that action is multiplication by some \(\gamma_\chi\in\Lambda^3 Z\):

\[
u_\chi\alpha\longmapsto
\pm v_\chi(\gamma_\chi\wedge\alpha).
\tag{7}
\]

After choosing a volume form on the five-dimensional space \(Z\), the matrix in (7) is represented by

\[
(\alpha,\beta)\longmapsto
[\operatorname{vol}_Z](\alpha\wedge\gamma_\chi\wedge\beta).
\tag{8}
\]

This is alternating: exchanging the two degree-one arguments contributes a minus sign. Therefore its \(5\times5\) matrix has rank at most four. The alternating structure here comes from the residual degree-one multiplication problem in (7), even though the original degree-twelve pairing is symmetric.

There are

\[
5\cdot6^5=38\,880
\]

weights of the first type in (5), and

\[
\frac{5!}{1!\,1!\,3!}\,6^4=25\,920
\]

of the second. Their weight sectors are disjoint. Every weight has at least four nonzero block components, whereas a weight of \(V\) has at most one. Hence all \(64\,800\) forced kernel classes survive the incoming boundary quotient, proving (1).

## Attainment in an individual sector

The rank-four upper bound is attainable with the actual shared exterior coefficients \(C=\sum_i a_i b_i\). For a representative of the first type, choose long-weight generators \(u_i=x_{i1}y_{i2}\) for \(i=1,\ldots,4\), let \(\rho_i=x_{i3}y_{i3}\), and choose the double-short generator \(u_5=x_{51}y_{52}y_{53}\). On this weight module, \(a_i\) acts as \(z_i\rho_i\) for the long blocks and as zero for the double-short block.

Take

\[
b_1=\rho_2\rho_3\rho_4(z_2z_3+z_4z_5),
\qquad b_2=\cdots=b_5=0.
\tag{9}
\]

Then the relevant coefficient is

\[
\gamma_\chi=z_1z_2z_3+z_1z_4z_5,
\]

up to harmless orientation signs. In the ordered basis \(z_1,\ldots,z_5\), (8) is

\[
\begin{pmatrix}
0&0&0&0&0\\
0&0&-1&0&0\\
0&1&0&0&0\\
0&0&0&0&-1\\
0&0&0&1&0
\end{pmatrix},
\tag{10}
\]

which has rank four.

For the second type, let block one have zero weight, block two have long weight, and blocks three through five have double-short weights. Let \(\Omega_1=x_{11}x_{12}x_{13}y_{11}y_{12}y_{13}\). The actual choice

\[
C=a_2\,\Omega_1(z_1z_3+z_4z_5)
\tag{11}
\]

gives \(\gamma_\chi=z_2(z_1z_3+z_4z_5)\), again of rank four. Block permutations and the local \(G_2\) Weyl actions carry these representatives to every sector counted above. Each rank-four condition is a nonempty Zariski-open condition on the invariant coefficient family. Their finite intersection is nonempty, so generically all \(64\,800\) counted sectors have nullity exactly one. This does not assert an upper bound for the entire endpoint cohomology.

## Other degree-eleven minimum sectors

There are exactly four class-count patterns whose minimum exterior degree is eleven:

| \((n_0,n_1,n_2,n_3)\) | Number of exact weights | Central block dimension | Minimum corank in the cubic-ideal family |
|---|---:|---:|---:|
| \((0,0,4,1)\) | \(38\,880\) | \(5\) | \(1\) |
| \((1,0,1,3)\) | \(25\,920\) | \(5\) | \(1\) |
| \((0,1,2,2)\) | \(233\,280\) | \(6\) | \(0\) |
| \((0,2,0,3)\) | \(77\,760\) | \(7\) | \(0\) |

The last two patterns have additional source directions from the short-weight local module. In particular, its odd dimension seven does not force an alternating matrix. The [small-sector probe](five-cubic-torus-short-sector-probe.py) supplies actual choices \(C=\sum_i a_i b_i\), each with four nonzero monomial coefficients in the \(b_i\), whose \(6\times6\) and \(7\times7\) matrices are signed permutation matrices of determinant \(+1\). The [exact certificate](five-cubic-torus-short-sector-probe.json) records the source and target exterior masks, coefficient masks, and integer matrices.

The probe uses the ordered generators \((z,x,\bar x,y,\bar y,w,\bar w)\) and cubic \(z x\bar x+z y\bar y+z w\bar w+xy\bar w+\bar x\bar y w\). This is diagonally equivalent to the normal form above: identify \((x_1,x_2,x_3,y_1,y_2,y_3)=(x,y,\bar w,\bar x,\bar y,w)\), then change the signs of \(z,\bar x,\bar y\). Thus these certificates belong to the specified five-cubic family after that explicit coordinate change.

## Unrestricted coefficient comparison

If the degree-eight \(b_i\) are unrestricted, multiplication by \(C\) need not preserve the \(T^{10}\) characters, and the obstruction above does not apply.

The elementary common-ideal obstruction is empty at the endpoint. For one stable cubic, the ranks of multiplication from degrees \(0,\ldots,7\) are

\[
(1,7,21,7,1,0,0,0).
\]

Thus

\[
\operatorname{Hilb}\bigl(\Lambda V_i/(a_i)\bigr)
=1+7t+21t^2+34t^3+28t^4.
\tag{12}
\]

For \(I=(a_1,\ldots,a_5)\), the quotient \(\Lambda V/I\) is the tensor product of the five local quotients, so it ends in degree \(20\). In particular,

\[
I_{23}=\Lambda^{23}V,
\qquad
\operatorname{Ann}(a_1,\ldots,a_5)_{12}=0.
\tag{13}
\]

There is no forced endpoint cokernel from the common quotient and no forced endpoint kernel from the common annihilator. The invariant coefficient dimension \(38\,590\) above follows in the same way: the zero-weight local quotient polynomial is \(1+t+3t^2+4t^3+4t^4\), whose fifth power has degree-eleven coefficient \(32\,900\), giving \(71\,490-32\,900=38\,590\).

## Reproduction

Run

```sh
uv run python research/syk-r-charge-concentration-2/work/five-cubic-torus-census.py
```

The [script](five-cubic-torus-census.py) enumerates the \(128\) local exterior monomials, forms the four character polynomials, computes all \(56\) tensor-class counts, checks the degree-\(12\)/degree-\(23\) equality and the total exterior dimension, and writes the [JSON census](five-cubic-torus-census.json). It also computes the signs in (10). No large matrix is assembled.
