# The inverse system of the diagonal cross Pfaffian algebra

Date: 2026-11-01. Status: a complete uniform scalar inverse-system formula and two scalar Lefschetz consequences, pending independent review. The formula retains every actual parameter correlation in the rank-two star net. It does not identify a positive body Cartan module with the scalar algebra or prove a compound rank statement.

The [entry](../ENTRY.md) was read in full. The actual alternating matrix, constant-rank proof, and signed maximal Pfaffians are those of [diagonal-cross-pfaffian.md](diagonal-cross-pfaffian.md). No physical parameter rank or finite physical instance is calculated here.

## The actual algebra and its rectangular subscheme

Let $S=\mathbb C[x,y,z]$, $f_i=x+t_i y$, with distinct $t_0,\ldots,t_{h-1}$ and nonzero $a_0,\ldots,a_{h-1}$. Retain the actual Pfaffians

$$
p_i=(-1)^i z^{h-i}\prod_{\ell<i}f_\ell
\quad(0\le i\le h),
$$

$$
q_j=(-1)^{h+1}y\sum_{k=0}^j(-z)^{j-k}a_k
\left(\prod_{\ell<k}f_\ell\right)
\left(\prod_{\ell>j}f_\ell\right)
\quad(0\le j<h).
\tag{1}
$$

Put $J=(p_0,\ldots,p_h)$, $I=J+(q_0,\ldots,q_{h-1})$, $R=S/J$, and $A=S/I$. The actual constant-rank theorem gives $\operatorname{ht}I=3$. Its linear alternating resolution is

$$
0\longrightarrow S(-2h-1)
\longrightarrow S(-h-1)^{2h+1}
\longrightarrow S(-h)^{2h+1}
\longrightarrow S\longrightarrow A\longrightarrow0.
\tag{2}
$$

Thus $A$ is Artin Gorenstein of socle degree

$$
s=2h-2,
\tag{3}
$$

and has no relation below degree $h$.

The rectangular Hilbert–Burch resolution is

$$
0\longrightarrow S(-h-1)^h
\longrightarrow S(-h)^{h+1}
\longrightarrow J\longrightarrow0.
\tag{4}
$$

For $r_i=h-i$, its saturated projective scheme is the disjoint union of transverse curvilinear jets

$$
\boxed{J=\bigcap_{i=0}^{h-1}(f_i,z^{r_i}).}
\tag{5}
$$

Indeed its only support points are $P_i=[-t_i:1:0]$. Locally there, $p_h$ gives $f_i$ times a unit and $p_i$ gives $z^{r_i}$ times a unit. Every other generator lies in the resulting local ideal. The saturated ideal in (4) has degree $h(h+1)/2=\sum_i r_i$, so these local ideals account for its whole scheme.

Dehomogenizing at $y=1$ gives

$$
B:=R[y^{-1}]_0
\cong\bigoplus_{i=0}^{h-1}B_i,
\qquad B_i=\mathbb C[z]/(z^{r_i}),
\tag{6}
$$

where a homogeneous polynomial $r$ is sent to $r(-t_i,1,z)$ in the $i$th component. The evaluation map $R_d\to B$ is an isomorphism for every $d\ge h-1$.

At $d=h-1$, this has an elementary interpolation proof: the coefficient of $z^k$ is a binary polynomial of degree $h-1-k$, and it is evaluated at exactly the $h-k$ nodes $-t_i$ with $i<h-k$. The distinct-node Vandermonde matrix is square and invertible. Higher degrees follow by multiplication by $y$ or from (4).

## The explicit residue functional

Define

$$
D_i=\prod_{\ell\ne i}(t_\ell-t_i),\qquad
A_{k,i}=\prod_{\ell<k}(t_\ell-t_i),
$$

$$
s_i(z)=\sum_{k=0}^i(-z)^{i-k}a_kA_{k,i}.
\tag{7}
$$

The constant coefficient $s_i(0)=a_iA_{i,i}$ is nonzero. Its reciprocal therefore makes sense in $B_i$. Put

$$
w_i(z)=\frac{(-1)^i}{D_i s_i(z)}\pmod{z^{r_i}}.
\tag{8}
$$

For $r\in S_s$, define

$$
\boxed{
\lambda(r)=\sum_{i=0}^{h-1}[z^{r_i-1}]
\bigl(w_i(z)r(-t_i,1,z)\bigr).}
\tag{9}
$$

All reciprocals in this formula are finite truncated series. Every denominator is nonzero under precisely the actual distinctness and nonzero-star hypotheses. The dependence on the $a_k$ is nested through the actual polynomials $s_i$; the weights are not independent detector parameters.

The functional vanishes on $J_s$ by (5). To check the remaining generators, write $\varepsilon=(-1)^{h+1}$. In $B_i$, formula (1) gives

$$
q_j|_{B_i}=0\quad(i>j),
$$

$$
q_j|_{B_i}
=\varepsilon\left(\prod_{\ell>j}(t_\ell-t_i)\right)
(-z)^{j-i}s_i(z)\quad(i\le j).
\tag{10}
$$

For $r\in S_{h-2}$, substitution in (9) cancels $s_i$ and yields

$$
\lambda(q_jr)
=\varepsilon(-1)^j
\sum_{i=0}^j
\frac{[z^{h-1-j}]r(-t_i,1,z)}
{\prod_{0\le\ell\le j,\,\ell\ne i}(t_\ell-t_i)}.
\tag{11}
$$

The coefficient in the numerator is a polynomial of degree at most $j-1$ in the node $-t_i$. Its divided difference on $j+1$ nodes is zero. For $j=0$ the coefficient is already zero. Thus every expression (11) vanishes.

Consequently (9) is the socle functional of the actual quotient $A$, up to a common nonzero normalization. Its nonzero value follows either from the nonzero local weights and $R_s\cong B$, or from the unique highest $Z$ term in the inverse polynomial below. By the Gorenstein pairing from (2), its annihilator is exactly $I$.

## Closed Macaulay inverse polynomial

Let $X,Y,Z$ denote dual variables and write $v^{[m]}=v^m/m!$. Expand the finite series (8) as

$$
w_i(z)=\sum_{m=0}^{r_i-1}w_{i,m}z^m.
$$

Then an explicit generator of the full inverse system is

$$
\boxed{
F(X,Y,Z)=
\sum_{i=0}^{h-1}\sum_{k=0}^{r_i-1}
w_{i,r_i-1-k}\,
Z^{[k]}(Y-t_iX)^{[s-k]},
\qquad \operatorname{Ann}_S(F)=I.}
\tag{12}
$$

For a homogeneous polynomial $r$ of degree $s$, apolar contraction with $Z^{[k]}(Y-t_iX)^{[s-k]}$ equals $[z^k]r(-t_i,1,z)$. Thus (12) is exactly (9), with no factorial ambiguity.

Every summand is supported on the prescribed osculating jet of the dual line $\mathbb C(Y-t_iX)$. This is a correlated jet decomposition, rather than a sum of freely weighted reduced powers. In particular,

$$
\boxed{
\partial_Z^{h-1}F
=\frac{1}{D_0a_0}(Y-t_0X)^{[h-1]},
\qquad \partial_Z^hF=0.}
\tag{13}
$$

The maximal normal derivative is a nonzero pure power. This is an exact structural restriction on this family; it does not by itself determine a positive Cartan-module compound kernel.

## The middle pairing splits into local residue forms

Under the interpolation isomorphism $S_{h-1}\cong B$, the full scalar middle pairing becomes

$$
\boxed{
\langle u,v\rangle
=\sum_{i=0}^{h-1}[z^{r_i-1}]\,w_i(z)u_i(z)v_i(z).}
\tag{14}
$$

Each summand is a nondegenerate local Frobenius form because $w_i(0)\ne0$. Its matrix in $1,z,\ldots,z^{r_i-1}$ is Hankel, with constant nonzero anti-diagonal $w_i(0)$ and zeros beyond that anti-diagonal. Formula (14) gives a direct scalar inverse and duality mechanism for every $h$.

For real parameters, no summand of length at least two is positive definite: multiplication by $z$ is a nonzero nilpotent self-adjoint operator for that form, which is impossible in a positive definite space. Choosing ordered real nodes and positive star parameters does not remove this jet obstruction. A useful restricted definiteness statement would require a separate argument.

## Universal weak and central Lefschetz properties of y

The quotient by $y$ is particularly simple:

$$
\boxed{A/(y)\cong\mathbb C[x,z]/(x,z)^h.}
\tag{15}
$$

Indeed all $q_j$ contain $y$, while $p_i\bmod y=(-1)^iz^{h-i}x^i$. Combining (15) with the symmetric Hilbert function from (2) shows that multiplication by $y$ has maximal rank in every degree. Thus $y$ is a weak Lefschetz element throughout the actual parameter family.

There is also the stronger central statement, valid for every $h\ge2$:

$$
\boxed{y^2:A_{h-2}\xrightarrow{\sim}A_h.}
\tag{16}
$$

To prove it, regard $U=S_{h-2}$ as a subspace of $B$ by dehomogenized evaluation. Then $\dim B=h(h+1)/2$ and $\dim U=h(h-1)/2$. By (11), the space

$$
Q=\operatorname{span}\{q_0|_B,\ldots,q_{h-1}|_B\}
$$

lies in the orthogonal complement of $U$ for (14).

The dehomogenized $q_j(x,1,z)$ have total degree at most $h-1$. Their top homogeneous parts are

$$
\varepsilon\sum_{k=0}^j(-z)^{j-k}a_kx^{h-1-j+k}.
\tag{17}
$$

In the ordered binary basis $x^{h-1-j}z^j$, these form a triangular matrix with nonzero diagonal $\varepsilon(-1)^ja_0$. Since evaluation is injective through total degree $h-1$, they are independent modulo $U$. Therefore $\dim Q=h$, $Q\cap U=0$, and nondegeneracy of (14) gives $Q=U^\perp$.

The restriction of (14) to $U$ is consequently nondegenerate. It is exactly the scalar pairing $(u,v)\mapsto\lambda(y^2uv)$, proving (16).

These statements concern the actual scalar Pfaffian algebra. They do not replace the noncommuting normalized multiplication operators in a positive body Cartan module.

## Strong Lefschetz is not uniform over all star parameters

For every $h\ge3$, the actual parameter family contains a nonempty hypersurface on which

$$
y^{2h-2}:A_0\longrightarrow A_{2h-2}
$$

vanishes, despite (15)--(16). This is a uniform symbolic obstruction to asserting strong Lefschetz for every allowed star coefficient.

Indeed (9) gives

$$
\lambda(y^{2h-2})
=P(a_0,\ldots,a_{h-2})+\frac{C}{a_{h-1}},
\qquad
C=\frac{(-1)^{h-1}}
{\left(\prod_{\ell<h-1}(t_\ell-t_{h-1})\right)^2}\ne0.
\tag{18}
$$

The first term is not the zero rational function. Its $i=h-2$ contribution has the nonzero term

$$
\frac{(-1)^{h-2}a_{h-3}A_{h-3,h-2}}
{D_{h-2}a_{h-2}^{2}A_{h-2,h-2}^{2}},
$$

while every earlier residue is independent of $a_{h-2}$. Thus $P\ne0$ on a nonempty open of the allowed earlier parameters. Choosing

$$
a_{h-1}=-C/P
\tag{19}
$$

keeps every star entry nonzero and makes (18) zero. All nodes remain distinct, so the actual net retains height three. This construction uses arbitrary $h\ge3$ and no physical-instance enumeration.

The later [positive-parameter construction](diagonal-cross-positive.md) shows that for every $h\ge5$ the hypersurface (19) also meets the region of strictly ordered positive nodes and strictly positive star coefficients. That construction uses a uniform adjacent-node limit with exact parameter scaling. It does not rule out a generic strong Lefschetz theorem or a theorem on a further constrained subfamily.

## Remaining interface

The concrete gain is the exact jet algebra, the correlated residue functional (9), the inverse polynomial (12), and the scalar properties (15)--(16). The formulas expose the true parameter dependence and provide literal inverses for the scalar middle pairing.

Positive body Cartan modules $M_{s,2c}$ carry additional matrix-valued inverse potentials and full source/target relation spaces. A transfer from (12) or (14) to their actual ordinary-compound map remains to be proved. No such transfer, generic compound injection, or RC conclusion is claimed here.
