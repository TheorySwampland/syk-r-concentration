# A positive-parameter limitation of the cross-chain pairing

Date: 2026-11-01. Status: complete uniform signature and parameter-family derivations, pending independent review. Even with strictly ordered positive nodes and strictly positive star coefficients, the actual scalar Pfaffian algebra need not have $y$ as a strong Lefschetz element. The obstruction holds for every $h\ge5$. It does not assert a defect in a positive Cartan-module compound.

The [entry](../ENTRY.md) was read in full. The actual net and Pfaffians are those of [diagonal-cross-pfaffian.md](diagonal-cross-pfaffian.md); the exact origin algebra and inverse functional are proved in [the interpolation note](diagonal-cross-interpolation.md) and [the inverse-system note](diagonal-cross-inverse.md). No physical-instance rank, finite parameter enumeration, or costly symbolic computation is used.

## The actual real residue pairing

Use the actual parameter region

$$
0<t_0<t_1<\cdots<t_{h-1},\qquad a_i>0.
\tag{1}
$$

Put $r_i=h-i$, $s=2h-2$, and

$$
D_i=\prod_{\ell\ne i}(t_\ell-t_i),\qquad
A_{k,i}=\prod_{\ell<k}(t_\ell-t_i),
$$

$$
s_i(z)=\sum_{k=0}^{i}(-z)^{i-k}a_k A_{k,i},\qquad
w_i(z)=\frac{(-1)^i}{D_i s_i(z)}\pmod{z^{r_i}}.
\tag{2}
$$

The actual socle functional is

$$
\lambda(f)=\sum_{i=0}^{h-1}[z^{r_i-1}]
w_i(z)f(-t_i,1,z).
\tag{3}
$$

It is fixed up to one common nonzero normalization. No component weight is varied independently of the parameters in (1)--(2).

Under the full interpolation isomorphism in degree $h-1$, its middle pairing is the orthogonal direct sum

$$
\bigoplus_{i=0}^{h-1}
\left(\mathbb R[z]/(z^{r_i}),\quad
(u,v)\longmapsto[z^{r_i-1}]w_i(z)u(z)v(z)\right).
\tag{4}
$$

This is the complete middle space, of dimension $\ell=h(h+1)/2$, and retains the origin quotient through the original graded interpolation lattice.

## Exact middle signature

For a real truncated unit $w$ with $w(0)\ne0$, choose the real finite formal square root $v$ of $w/w(0)$ with constant coefficient one. Multiplication by $v$ is an invertible change of basis. Thus its local form is congruent to

$$
(u,v)\longmapsto w(0)[z^{r-1}]u(z)v(z).
$$

The matrix of the latter is $w(0)$ times the reversal matrix of size $r$. Its signature excess is zero for even $r$ and $\operatorname{sgn}w(0)$ for odd $r$.

In the region (1),

$$
\operatorname{sgn}D_i=(-1)^i,
\qquad\operatorname{sgn}A_{i,i}=(-1)^i,
\qquad\operatorname{sgn}w_i(0)=(-1)^i.
$$

The condition that $r_i=h-i$ is odd forces $i\equiv h-1\pmod2$. All odd-length summands therefore have the same signature excess. The exact full signature is

$$
\boxed{
n_+-n_-=(-1)^{h-1}\left\lceil\frac h2\right\rceil,
\qquad
n_++n_-=\frac{h(h+1)}2.}
\tag{5}
$$

In particular, the middle pairing is indefinite for every $h\ge2$, regardless of how the positive parameters are chosen. Multiplying the whole socle functional by a negative scalar only swaps the two indices. Positive nodes and positive star coefficients cannot turn this actual middle form into a positive definite scalar pairing.

This signature obstruction is a limitation of a proposed positivity argument. An indefinite pairing can still be nondegenerate and can support Lefschetz isomorphisms; (5) does not imply a body-compound kernel.

## A positive family with vanishing longest y power

**Theorem.** For every integer $h\ge5$, there are parameters in the region (1) for which the actual algebra still has height-three Pfaffian ideal but

$$
\boxed{y^{2h-2}:A_0\longrightarrow A_{2h-2}\text{ is zero}.}
\tag{6}
$$

The weak Lefschetz and central $y^2$ conclusions of the inverse-system note remain valid at those same parameters.

Set

$$
i=h-3\ge2.
$$

Fix strictly increasing positive nodes $t_0,\ldots,t_i$ and a last node $t_{i+2}>t_i$. For a positive parameter $\delta$ sufficiently small, choose

$$
t_{i+1}=t_i+\delta<t_{i+2}.
\tag{7}
$$

For $k\le j$, define positive products

$$
b_{k,j}=\prod_{\ell<k}(t_j-t_\ell)>0.
$$

The actual polynomial in (2) has the exact sign decomposition

$$
s_j(z)=(-1)^j P_j(z),\qquad
P_j(z)=\sum_{k=0}^{j}a_k b_{k,j}z^{j-k},
\tag{8}
$$

so every coefficient of $P_j$ is positive. Also put $d_j=|D_j|$. Formula (3), applied to $y^s$, becomes

$$
\lambda(y^s)=\sum_{j=0}^{h-1}
\frac{(-1)^j}{d_j}[z^{h-j-1}]\frac1{P_j(z)}.
\tag{9}
$$

Fix the earlier $a_0,\ldots,a_{i-1}$ positive. In $P_i$, write its constant, linear, and quadratic coefficients as

$$
B_0=a_i b_{i,i},\qquad
B_1=a_{i-1}b_{i-1,i},\qquad
B_2=a_{i-2}b_{i-2,i}.
$$

Because $i\ge2$, all three are present. Choose $a_i>0$ large enough that

$$
B_0B_2>B_1^2.
\tag{10}
$$

All these quantities are independent of $\delta$. Since $r_i=3$,

$$
[z^2]\frac1{P_i(z)}
=\frac{B_1^2-B_0B_2}{B_0^3}<0.
\tag{11}
$$

The factor $d_i$ is exactly $\delta\widehat d_i$, with $\widehat d_i>0$ independent of $\delta$. Therefore the $i$th term of (9) is

$$
\frac{(-1)^{i+1}K}{\delta},
\qquad
K=\frac{B_0B_2-B_1^2}{\widehat d_iB_0^3}>0.
\tag{12}
$$

Every earlier term $j<i$ stays bounded as $\delta\to0^+$. Its support node remains separated from the colliding pair, and its reciprocal polynomial depends only on $a_0,\ldots,a_j$ and earlier nodes.

Choose the next star coefficient by

$$
a_{i+1}=\delta^{-2}>0.
\tag{13}
$$

That component has $r_{i+1}=2$. Its constant coefficient is

$$
P_{i+1}(0)=a_{i+1}b_{i+1,i+1}
=\delta^{-1}\widehat b(\delta),
\qquad\widehat b(0)>0,
$$

while its linear coefficient tends to a finite positive value. Also $d_{i+1}=\delta\widehat d(\delta)$ with $\widehat d(0)>0$. Since

$$
[z]\frac1{P_{i+1}(z)}
=-\frac{[z]P_{i+1}(z)}{P_{i+1}(0)^2},
$$

the entire $(i+1)$st contribution to (9) is $O(\delta)$.

Let $P$ denote the sum of (9) through index $i+1=h-2$. Equations (12)--(13) give

$$
\boxed{P=\frac{(-1)^{i+1}K}{\delta}+O(1).}
\tag{14}
$$

It follows that $P$ is nonzero with sign $(-1)^{i+1}$ for sufficiently small positive $\delta$.

The last component, indexed by $i+2=h-1$, has length one. Its exact contribution is

$$
\frac{C}{a_{h-1}},\qquad
C=\frac{(-1)^{h-1}}
{\left(\prod_{\ell<h-1}(t_\ell-t_{h-1})\right)^2}.
\tag{15}
$$

Its sign is $(-1)^{h-1}=(-1)^i$, opposite to (14). Therefore

$$
\boxed{a_{h-1}=-C/P>0}
\tag{16}
$$

is an allowed nonzero star coefficient and makes (9) exactly zero. This proves (6). The nodes are strictly positive and distinct, and every star entry is strictly positive. The actual height-three theorem therefore applies throughout this construction.

The asymptotic parameter $\delta$ proves a uniform nonempty family for arbitrary $h\ge5$; no finite list of physical models or numerical rank certificate is involved.

## Consequence for the current body route

The exact interpolation and residue model gives a concrete scalar duality mechanism and exposes genuine restrictions of the osculating family. It also rules out two shortcuts even in the ordered-positive region: the scalar middle form is never positive definite when $h\ge2$, and strong Lefschetz for the distinguished regular parameter is not uniform when $h\ge5$.

These observations do not imply that every net in this family is defective on a positive Cartan body channel, nor do they rule out a generic useful pairing. The critical ordinary-compound map still requires the actual noncommuting body transport and its primitive correction. The scalar residue functional cannot replace that map or eliminate its origin terms.

No process remains live and no commit was made.
