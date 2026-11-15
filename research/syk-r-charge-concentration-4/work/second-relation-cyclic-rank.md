# Exact cyclic rank at the second binary relation

Date: 2026-11-15. Status: the exact roots-of-unity rank formula and its uniform injective range below are proved algebraically, pending independent review. Three exceptional patterns concern this particular cyclic witness; they are not generic multiplication obstructions. No implication about the full repaired matrix is asserted.

The [entry](../ENTRY.md) was read in full. The actual binary Cartan presentation in [the binary reduction](body-binary-reduction.md) and its complete resolution, obtained from [the middle quotient](body-middle-quotient.md), are accepted inputs. No finite parameter enumeration or numerical rank is used. The Markdown style skill is applied to this note.

## The actual second-relation multiplication

Let $c\ge3$, $s\ge1$, and let $T=\mathbb C[x,Y]$. Consider

$$
\mu_G:(\mathcal C_{2c,s})_{c+2}
\xrightarrow{\ G\ }(\mathcal C_{2c,s})_{2c+2},
\qquad G\in T_c.
\tag{1}
$$

The source is free because $c+2\le2c$. The first relation is the Cartan embedding

$$
\Delta_{2c+1,s}:
\operatorname{Sym}^{2c+s+1}\mathbb C^2
\hookrightarrow T_{2c+1}\otimes\operatorname{Sym}^s\mathbb C^2.
$$

The complete binary resolution is

$$
0\to T(-2c-s-2)^{2c+1}
\to T(-2c-1)^{2c+s+2}
\to T^{s+1}\to\mathcal C_{2c,s}\to0.
\tag{2}
$$

Since $s\ge1$, there is no syzygy among the relations in degree $2c+2$. Thus every relation in that degree is uniquely

$$
R=x\Delta_{2c+1,s}A+Y\Delta_{2c+1,s}B,
\qquad A,B\in\operatorname{Sym}^{N}\mathbb C^2,
\quad N=2c+s+1.
\tag{3}
$$

Consequently the kernel of (1) is exactly the space of pairs $(A,B)$ for which (3) is divisible, componentwise, by $G$. Division then produces the unique free source of (1).

The source and target dimensions are $(c+3)(s+1)$ and $(2c+1)(s-1)$. Hence the necessary condition for injectivity is

$$
\boxed{(c-2)s\ge3c+4.}
\tag{4}
$$

This condition alone is not used as a rank theorem.

## Polarization gives the exact node equations

Suppose $G$ has distinct affine roots $[x:Y]=[1:t_i]$. Write $A(z)=A(1,z)$ and $B(z)=B(1,z)$, both of degree at most $N$. At a root $t_i$, evaluating (3) in the first pair of variables gives the polarization of $A+t_iB$ with that first pair fixed at $(1,t_i)$.

Its vanishing is equivalent to a projective zero of multiplicity at least $s+1$ of the homogeneous polynomial $A+t_iB$ at that point. Indeed, the polarized coefficients are all order-$s$ directional derivatives; the Euler identity recovers the lower derivatives. Therefore divisibility of (3) by $G$ is exactly

$$
\boxed{
A^{(j)}(t_i)+t_iB^{(j)}(t_i)=0,
\qquad0\le j\le s,
\quad\text{for every }i.
}
\tag{5}
$$

The factor $t_i$ in (5) is held constant while differentiating. Replacing it by the variable $z$ before differentiating would change the actual relation map.

## Fourier decomposition is a Vandermonde decomposition

Choose the literal cyclic witness

$$
G=Y^c-x^c,
\qquad t_i^c=1.
\tag{6}
$$

All roots are distinct and nonzero. In the original convention $Y=2y$, its linear factors are nonzero scalar multiples of $x+t_i^{\rm body}y$, with $t_i^{\rm body}=-2/t_i$. Thus (6) is an actual distinct-nonzero-node choice.

Expand $A(z)=\sum_{k=0}^Na_kz^k$ and $B(z)=\sum_{k=0}^Nb_kz^k$. Multiply the equation of derivative order $j$ in (5) by $t_i^j$ and Fourier transform over the $c$ roots. For each residue $r\pmod c$ the resulting equations are

$$
\boxed{
\sum_{\substack{0\le k\le N\\ k\equiv r\pmod c}}
a_k(k)_j
+
\sum_{\substack{0\le k\le N\\ k\equiv r-1\pmod c}}
b_k(k)_j=0,
\qquad0\le j\le s,
}
\tag{7}
$$

where $(k)_j=k(k-1)\cdots(k-j+1)$, including $(k)_0=1$.

The two sets of integers in one block are disjoint because $c\ge3$. The block is therefore an ordinary polynomial-evaluation matrix: its rows are the falling-factorial basis of polynomials of degree at most $s$, evaluated at distinct integer nodes. If its number of columns is $n_r$, its exact rank is $\min(s+1,n_r)$. This follows directly from the usual Vandermonde determinant after the unitriangular change from monomials to falling factorials.

Let

$$
M_r=\#\{0\le k\le N:k\equiv r\pmod c\},\qquad
n_r=M_r+M_{r-1}.
$$

All Fourier blocks use disjoint coefficients. Hence the exact multiplication-kernel dimension at (6) is

$$
\boxed{
\dim\ker\mu_{Y^c-x^c}
=\sum_{r=0}^{c-1}\max(n_r-s-1,0).
}
\tag{8}
$$

No replacement of the Cartan relation map by an unrelated matrix is involved.

## Exact injectivity criterion

Write

$$
s+2=ac+b,\qquad0\le b<c.
\tag{9}
$$

Since $N+1=(a+2)c+b$, $M_r=a+3$ for $0\le r<b$ and $M_r=a+2$ otherwise. Thus

$$
\boxed{
\max_r n_r=4+2a+\min(b,2),
}
\tag{10}
$$

and the cyclic witness is injective if and only if

$$
\boxed{s+1\ge4+2a+\min(b,2).}
\tag{11}
$$

Assume now the necessary dimension condition (4). In terms of (9), it says

$$
a(c-2)+b-5\ge\frac{2b}{c}.
\tag{12}
$$

The left side is an integer. For $b=0$ or $b=1$, (12) already implies (11). For $b\ge2$, failure of (11) under (12) is exactly

$$
2\le b\le c/2,
\qquad a(c-2)+b=6.
\tag{13}
$$

Solving this integer equation symbolically gives precisely the following patterns:

* $a=0$: $b=6$, so $s=4$ and $c\ge12$.
* $a=1$: $c=6$, $b=2$, so $s=6$.
* $a=2$: $c=4$, $b=2$, so $s=8$.

There is no solution with $a\ge3$: for $c\ge4$ the left side in (13) is at least $3(c-2)+2>6$, while $c=3$ is incompatible with $2\le b\le c/2$.

We have therefore proved the uniform actual witness theorem:

$$
\boxed{
\begin{gathered}
c\ge3,\quad(c-2)s\ge3c+4,\\
(c,s)\notin\{(4,8),(6,6)\}
\quad\text{and not }(s=4,\ c\ge12)\\
\Longrightarrow\quad\mu_{Y^c-x^c}\text{ is injective}.
\end{gathered}}
\tag{14}
$$

Injectivity is an open rank condition in the degree-$c$ coefficient space. Thus (14) also proves generic injectivity of (1) throughout its stated range, and the open intersects the distinct-nonzero-root locus.

Convenient complete uniform subranges are $c\ge7,s\ge5$; $c\ge5,s\ge7$; $c=4,s\ge9$; and $c=3,s\ge13$. These follow directly from (4) and (14), without instance computations.

## The cyclic exception is explicit

In (13), precisely the residues $1,\ldots,b-1$ have $n_r=s+2$; all other blocks have $n_r\le s+1$. Therefore the exact cyclic nullities are

$$
\boxed{
\dim\ker\mu_{Y^c-x^c}=
\begin{cases}
1,&(c,s)=(4,8)\text{ or }(6,6),\\
5,&s=4,\ c\ge12.
\end{cases}}
\tag{15}
$$

Each surviving block has an explicit one-dimensional coefficient kernel. If $\mathcal N_r$ is its set of $s+2$ distinct integer nodes, assign the coefficient at node $\nu$ the weight

$$
\omega_\nu=\left(\prod_{\mu\in\mathcal N_r,\mu\ne\nu}(\nu-\mu)\right)^{-1}.
\tag{16}
$$

The coefficient belongs to $A$ or $B$ according to its residue in (7). The interpolation identity $\sum_\nu\omega_\nu p(\nu)=0$ for $\deg p\le s$ proves that (16) is the complete block kernel. Via (3), division by $G$ gives its actual multiplication source.

Equations (15)–(16) describe failure of this cyclic specialization. They do not establish a generic kernel in those patterns. A different actual product or a deformation of (6) could remove it.

## Consequence for the complete shifted row

Let $M=M_{s,2c}$, $m=s+c$, and $N_z=\operatorname{Ann}_M(z)$, so that $(N_z)_{s+j}\simeq(\mathcal C_{2c,s})_j$. Consider actual vectors

$$
R_0,\ldots,R_c\in M_{m+2},\qquad
f_jR_j+zR_{j-1}=0\quad(0\le j\le c),
\qquad R_{-1}=R_c=0.
\tag{17}
$$

Assume the parameter range (14) and choose $f_0,\ldots,f_{c-1}$ in the resulting injective product open; choose the final form distinct from them. The last equation puts $R_{c-1}$ in $(N_z)_{m+2}$, of binary degree $c+2$. Left propagation gives $(\prod_{i=0}^{c-1}f_i)R_{c-1}=0$ in binary degree $2c+2$. The theorem therefore kills $R_{c-1}$.

Descend from right to left. If $R_{j+1}=0$, the next equation gives $zR_j=0$, so $R_j$ is again in the same piece $(N_z)_{m+2}$. Left propagation gives $(\prod_{i=0}^{j}f_i)R_j=0$. This prefix divides the same fixed product $G=\prod_{i=0}^{c-1}f_i$, hence $GR_j=0$. Injectivity of $G$ on that fixed piece kills $R_j$. No degree shift or claim of injectivity for a smaller product is required.

Consequently the full shifted row satisfies

$$
\boxed{R_0=\cdots=R_c=0}
\tag{18}
$$

for the stated actual product open. The proof retains the second relation and both endpoints. It applies in particular when the rows are further constrained to actual images of powers of $z$.

This is a row theorem. Passing from it to a complete repaired matrix still requires the actual support and auxiliary skew coupling, including the defects in recovering a coefficient from one linear multiplier. The homogeneous second-leakage counterspace in [the tail obstruction](second-leakage-tail-obstruction.md) prevents an automatic inference that every full repair lies in $\operatorname{Ann}(z^2)$. No full mixed-normal or RC conclusion is asserted here.
