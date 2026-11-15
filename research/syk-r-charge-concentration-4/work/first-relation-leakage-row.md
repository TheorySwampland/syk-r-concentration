# The first Cartan relation bounds a complete leakage row

Date: 2026-11-15. Status: the exact endpoint annihilator, injective row parameterization, and uniform vanishing range below have complete derivations, pending independent review. Existence of a row for every admissible endpoint is not asserted. The actual image-of-$z$ restriction is retained.

The [entry](../ENTRY.md) was read in full. The actual null-annihilator presentation in [the first mixed repair boundary](null-annihilator-mixed-repair.md) and the bounded-row lemma in [the terminal tail-star theorem](terminal-tail-star-rank.md) are accepted inputs. No finite physical instance or numerical rank is used. The Markdown style skill is applied to this record.

## The bounded row at the first relation

Let $M=M_{s,2c}$, $s\ge0$, $c\ge1$, put $m=s+c$, and let

$$
N=\operatorname{Ann}_M(z),\qquad
T=\mathbb C[x,Y],\qquad Y=2y.
$$

The actual identification is $N_{s+j}\simeq(\mathcal C_{2c,s})_j$. It is free through binary degree $2c$, and its first relation in degree $2c+1$ is the full Cartan factor

$$
\operatorname{Sym}^{2c+s+1}\mathbb C^2
\hookrightarrow T_{2c+1}\otimes\operatorname{Sym}^s\mathbb C^2.
\tag{1}
$$

Choose distinct nonzero nodes and write $f_j=x+(t_j/2)Y$. Consider the complete row space consisting of

$$
R_0,\ldots,R_c\in M_{m+1},\qquad
f_jR_j+zR_{j-1}=0\quad(0\le j\le c),
\qquad R_{-1}=R_c=0.
\tag{2}
$$

No individual $R_j$ is assumed to lie in $N$. The last equation makes $R_{c-1}\in N_{m+1}$. Put

$$
G=\prod_{i=0}^{c-1}f_i.
$$

Iterating (2) from the left gives

$$
\boxed{
GR_{c-1}=0\quad\text{in }N_{s+2c+1}.
}
\tag{3}
$$

The source in (3) has binary degree $c+1$ and is free, while its target is exactly the first relation degree. This is the first case not covered by polynomial injectivity in the free window.

## Exact divisible part of the Cartan relation

Write $a=2c+1$. Identify the map (1), up to one fixed nonzero normalization, with polarization

$$
\Delta_{a,s}:
\operatorname{Sym}^{a+s}\mathbb C^2
\longrightarrow T_a\otimes\operatorname{Sym}^s\mathbb C^2.
$$

For a homogeneous binary polynomial $F(U,V)$, this is the component of degree $a$ in $(x,Y)$ and degree $s$ in a second pair of variables in its polarized expansion. The complete Cartan presentation fixes this embedding; no independent relation coefficients are introduced.

For any nonzero linear form $f=x+\lambda Y$,

$$
\boxed{
f\mid\Delta_{a,s}F
\quad\Longleftrightarrow\quad
(U+\lambda V)^{s+1}\mid F.
}
\tag{4}
$$

To prove (4), evaluate the first pair at the zero $[-\lambda:1]$ of $f$. The resulting polynomial in the second pair records all order-$s$ directional derivatives of $F$ there. Their vanishing is equivalent to a projective zero of multiplicity at least $s+1$: lower derivatives follow from homogeneity and the Euler identity, and the converse follows by differentiating a factor of multiplicity $s+1$. Vanishing of every coefficient at that point is exactly componentwise divisibility by $f$.

Distinctness of the $f_i$ now gives

$$
\boxed{
G\mid\Delta_{a,s}F
\quad\Longleftrightarrow\quad
\left(\prod_{i=0}^{c-1}(U+(t_i/2)V)\right)^{s+1}\mid F.
}
\tag{5}
$$

Since there are no earlier relations, (3) means exactly that $GR_{c-1}$ is in the Cartan space (1). Multiplication by $G$ is injective in the free polynomial source. Thus the entire endpoint annihilator has the following explicit parameterization:

$$
\boxed{
\ker\bigl(G:N_{m+1}\to N_{s+2c+1}\bigr)
\cong\operatorname{Sym}^{\ell}\mathbb C^2,
\qquad
\ell=2c+s+1-c(s+1)=c+s+1-cs,
}
\tag{6}
$$

where a negative symmetric degree denotes zero. For a parameter $H$ of degree $\ell$, its endpoint is obtained by polarizing

$$
F(U,V)=\left(\prod_{i=0}^{c-1}(U+(t_i/2)V)\right)^{s+1}H(U,V)
$$

and dividing the resulting relation vector by $G(x,Y)$. This division is literal polynomial division inside the free source $T_{c+1}\otimes\operatorname{Sym}^s$, justified by (5).

In particular the exact endpoint-space dimension is

$$
\boxed{A_{s,c}=\max\{0,c+s+2-cs\}.}
\tag{7}
$$

## The endpoint determines the whole actual row

Projection of (2) to $R_{c-1}$ is injective. Indeed, if that coordinate is also zero, the remaining row has length $c$ with both endpoints zero. The accepted bounded-row lemma then applies entirely inside the free binary range and kills every coordinate. Equivalently, one can repeat its proof using the two propagated identities

$$
\left(\prod_{i=0}^{j}f_i\right)R_j=0,
\qquad
z^{c-1-j}R_j=0,
$$

when the final coordinate is zero. Descending through the powers of $z$ places the last nonzero candidate in $N$, where its annihilating product has target degree at most $2c$ and must act injectively.

Consequently

$$
\boxed{
\dim\{\text{complete rows satisfying (2)}\}\le A_{s,c}.
}
\tag{8}
$$

The row space is an actual subspace of the parameter space (6), with at most one compatible row above each endpoint. The remaining compatibility is the existence of its successive lifts through $z$ satisfying every equation in (2). No surjectivity onto (6) is inferred from the dimension calculation.

In particular,

$$
\boxed{
(c-1)(s-1)\ge3
\quad\Longrightarrow\quad
R_0=\cdots=R_c=0.
}
\tag{9}
$$

This is a uniform vanishing theorem for the full bounded row at the first relation, with all endpoints retained. For example, the remaining endpoint bound is $c+2$ at $s=0$, and three at $s=1$; the proof does not erase those low-depth spaces.

## Actual repair restriction

In the terminal-star application the row is $R_j=zP_{ij}$, where $P_{ij}\in M_m$ comes from the actual quadratic repair. Such rows satisfy the additional literal condition

$$
R_j\in zM_m\quad\text{for every }j.
\tag{10}
$$

Thus their endpoint parameters lie in the inverse image, under (6), of

$$
\ker(G|_{N_{m+1}})\cap zM_m.
$$

The proof of (8)–(9) holds before imposing (10), so those conclusions apply to the actual repair rows without dropping the image condition. No dimension for this smaller endpoint intersection, and no existence of its compatible lifted rows, is claimed here.

This result concerns homogeneous leakage rows at one relation boundary. Coupling between different rows, auxiliary skewness, moving-source normals, and longer terminal sources remain separate conditions in a full compound calculation.
