# A primitive node detects every lower null lift

Date: 2026-11-15. Status: the uniform body injection and its consequence for the full old-image normal on the explicit next-terminal residual are proved below, pending independent review. The latter consequence retains its actual shifted-row hypothesis. It does not establish injection of the entire length-one source or full compound.

The [entry](../ENTRY.md) was reread in full. The actual [null-square generator space](null-square-terminal-module.md), complete [CI third-operator action](ci-mixed-body.md), and [head and new-row gluing](next-terminal-head-gluing.md) are accepted inputs. No finite physical parameter instance or numerical rank is used.

## The exact node map

Put $M=M_{s,2c}$, $s\ge0$, $c\ge1$, and $m=s+c$. Let

$$
Q'=\operatorname{Ann}(z^2)_{s-1},\qquad\dim Q'=s.
$$

This is the actual unique lower-lift space with $z:Q'\simeq P'$, where $P'$ is the codimension-one generator space in $\operatorname{Ann}(z)_s$. The assertion below is vacuous when $s=0$.

For every $t\ne0$ and $f=x+ty$, define

$$
\boxed{
J_f:Q'\longrightarrow M_m/fM_{m-1},
\qquad Q\longmapsto[y^{c+1}Q].
}
\tag{1}
$$

Then $J_f$ is injective. The target is the actual middle Lefschetz quotient of dimension $s+1$, with no replacement of its primitive projector.

## Move the node while preserving the entire source

Let $F$ be the actual flavor lowering operator normalized by

$$
[F,x]=2y,\qquad[F,y]=z,\qquad[F,z]=0.
$$

It preserves body degree and commutes with $z$, so it preserves $Q'=\operatorname{Ann}(z^2)_{s-1}$. Thus its exponential restricts to an invertible operator on the complete domain in (1).

Set $\alpha=t/2$ and $g=\exp(\alpha F)$. The literal conjugation identities are

$$
g^{-1}fg=x-\alpha^2z=:f_0,
\qquad
g^{-1}yg=y-\alpha z.
\tag{2}
$$

Consequently (1) has the same rank as

$$
Q'\longrightarrow M_m/f_0M_{m-1},
\qquad Q\longmapsto[(y-\alpha z)^{c+1}Q].
\tag{3}
$$

The forms $x,z$ are the fixed two null coordinates of the accepted CI branching, and $f_0=x-\alpha^2z$ is nonnull because $\alpha\ne0$.

## Source and target in the actual CI branching

The full CI component indexed by $(\mu,j)$ is

$$
R_{\mu+j,\mu-j},\qquad
c\le\mu\le s+c,\quad -c\le j\le c.
$$

The actual normalized basis $b_{i,r}^{\mu,j}$ has body degree $s+c-\mu+i+r$, and multiplication by $x,z$ raises the corresponding exponent by one, with all rectangle boundaries retained.

The complete space $Q'$ has the basis

$$
\boxed{
q_\mu=b_{0,\mu-c-1}^{\mu,c},
\qquad c+1\le\mu\le s+c.
}
\tag{4}
$$

Indeed, a vector of body degree $s-1$ has local degree $\mu-c-1$. Being killed by $z^2$ requires its $z$ exponent to be at least $\mu-j-1$. With nonnegative $x$ exponent and $j\le c$, this forces $j=c$ and $x$ exponent zero. The remaining condition is $\mu\ge c+1$. Thus (4) includes every lower lift, once each.

At the middle degree, the quotient by $f_0$ retains one line exactly in each balanced CI component $(\nu,0)$, $c\le\nu\le s+c$. Every unbalanced component has equal critical and middle dimensions and contributes no cokernel. In the balanced component the quotient line is represented by $z^\nu$, because $x=\alpha^2z$ modulo $f_0$; that class is nonzero.

## The projection matrix is triangular

In the complete third-operator formula, a $y$ step has four possible neighbors: it can change $\mu$ by $+1$ or $-1$ while fixing $j$, or change $j$ by $+1$ or $-1$ while fixing $\mu$. A $z$ step fixes both component indices.

Starting at $j=c$, reaching a balanced component in at most $c+1$ steps requires exactly $c$ left $y$ steps, with no right step. There is at most one remaining step: a $z$ step, an upward $y$ step, or a downward $y$ step. Hence the image of $q_\mu$ in (3) can occur only in balanced components

$$
\nu=\mu-1,\quad\mu,\quad\mu+1.
\tag{5}
$$

The component $\nu=\mu-1$ comes only from $y^{c+1}$, with exactly one downward step and $c$ left steps. In particular it cannot cancel against a term containing $z$ from the expansion of $(y-\alpha z)^{c+1}$.

The actual left and downward coefficients are

$$
L_{\mu,j}=-\frac{c+j}{2(\mu+j)},\qquad
V_{\mu,j}=-\frac{(\mu-c)(\mu+c+1)}
{2(\mu+j)(\mu-j)(\mu-j+1)}.
\tag{6}
$$

Every required path is valid at the CI boundary. Before its downward step, the $z$ exponent is one below the top of the current rectangle; after that step it is exactly the top, and each remaining left step preserves that property. The $x$ exponent is zero throughout. Therefore no path in the following sum is truncated:

$$
\boxed{
\gamma_{\mu,c}
=\sum_{j=0}^c
\left(\prod_{r=j+1}^cL_{\mu,r}\right)
V_{\mu,j}
\left(\prod_{r=1}^jL_{\mu-1,r}\right).
}
\tag{7}
$$

Each summand has sign $(-1)^{c+1}$ and nonzero magnitude, since $\mu\ge c+1$. Thus $\gamma_{\mu,c}\ne0$. It is the exact coefficient of $z^{\mu-1}$ in the balanced component $(\mu-1,0)$ after applying (3) to $q_\mu$.

The sum also has a closed form:

$$
\boxed{
\gamma_{\mu,c}=
\frac{(-1)^{c+1}(c+1)(2c)!(\mu+c+1)}
{2^{c+1}c!(\mu+1)(\mu)_{c+1}},
\qquad
(\mu)_{c+1}=\mu(\mu+1)\cdots(\mu+c).
}
\tag{8}
$$

For the derivation, each summand in (7) is

$$
\frac{C}{(\mu-j)(\mu-j+1)},\qquad
C=\frac{(-1)^{c+1}(2c)!(\mu-c)(\mu+c+1)}
{2^{c+1}c!(\mu)_{c+1}}.
$$

The remaining sum telescopes to $1/(\mu-c)-1/(\mu+1)$, giving (8).

Select the $s$ target rows $\nu=c,\ldots,s+c-1$ and the $s$ source columns $\mu=c+1,\ldots,s+c$. By (5), no column $\mu$ reaches a row $\nu<\mu-1$. Equation (8) supplies a nonzero entry at exactly that first row. The resulting matrix is triangular with nonzero diagonal. This proves injectivity of (3), hence of the actual node map (1), uniformly in $s,c,t$.

## Consequence for the repaired next-terminal normal

Use the notation of [the explicit residual](next-terminal-tail-residual.md): the old star has $c+1$ consecutive active edges $J$, its last edge is $l$, $I=J\setminus\{l\}$, $F=\prod_{i\in I}f_i$, $G=f_lF$, and the new edge is $n=\min(J)-1$. The leading residual has independent parameters $Q_j\in Q'$ for $j\in I$, with $R_j=zQ_j$.

Assume the actual shifted-row hypothesis in [the complete head gluing](next-terminal-head-gluing.md): multiplication by $F$ is injective from $(N_1)_{m+2}$ to $(N_1)_{s+2c+2}$. Also retain $c\ge2$, $h\ge c+2$, distinct nonzero nodes, and nonzero old active star coefficients. This hypothesis holds on the actual product open supplied by [the second-relation theorem](second-relation-cyclic-rank.md) in its stated parameter range.

That gluing theorem starts from the full corrected normal equation, with arbitrary old $q^{(1)},\rho^{(1)}$ and unrestricted $W^{(1)}$. It forces every preceding head row to vanish, removes the old source correction in the new row, and gives the necessary equations

$$
\boxed{[y u_j^{(0)}]=0\quad\text{in }M_m/f_nM_{m-1}
\quad(j\in I).}
\tag{9}
$$

For the first active edge, $u_j^{(0)}=-(G/f_j)Q_j$. Modulo $f_n=x+t_ny$,

$$
\frac{yG}{f_j}
\equiv
\left(\prod_{i\in J\setminus\{j\}}(t_i-t_n)\right)y^{c+1}.
\tag{10}
$$

The scalar is nonzero because the nodes are distinct. Thus (9) and the injective map (1) force the first $Q_j$ to vanish. At the next edge, the additional term in $u_j^{(0)}$ is proportional to $R_{j-1}=zQ_{j-1}$ and is already zero. Repeating (10) forces every $Q_j=0$.

Consequently the actual first normal is injective on the complete explicit $cs$-dimensional residual, modulo the full old two-layer image and including unrestricted repair. The conditional square-null repair restriction is no longer needed under the stated shifted-row hypothesis.

This implies an actual rank gain of at least $cs$ along the new-edge deformation: split the old source into its kernel and a complement, use the invertible old image block to eliminate the complement, and the first normal contains a nonzero $cs$-column minor. No assumption that the explicit residual exhausts the old kernel enters that rank-gain argument.

## An actual rank bound for the next-layer quotient

Put $p=s+1$. At fixed distinct nonzero nodes satisfying the shifted-product hypothesis, choose the old $(c+1)$-tail star in the nonempty shortest-terminal injection open from [the corrected shortest normal](terminal-corrected-normal.md). That theorem applies within this same tail support. The choice can also have every active star coefficient nonzero, and the explicit $cs$-dimensional residual remains available there.

The old full two-layer map therefore has rank at least $hcp$, the entire dimension of its shortest-terminal source. The corrected normal just proved adds rank at least $cs$, so nonvanishing of a witnessing minor gives

$$
\boxed{\operatorname{rank}\mathcal M_a|_{Y\otimes K_z^{\le1}}
\ge hcp+cs}
\tag{11}
$$

on a nonempty open of the actual full star space. Its intersection with the shortest-terminal injection open is nonempty. On that intersection, quotienting by the complete shortest-terminal image subtracts exactly $hcp$ from the rank. Consequently the actual map (11) of [the next terminal quotient](next-terminal-repair.md) satisfies

$$
\boxed{
\operatorname{rank}\left[
Y\otimes B_1\longrightarrow
\mathscr C/\operatorname{im}(\mathcal M_a|_{Y\otimes N_d})
\right]\ge cs.
}
\tag{12}
$$

The target quotient and all maps in (12) use the same actual star, nodes, and unique exterior-square repair. The old total rank may exceed $hcp$; that possibility only strengthens the lower bound. No equality or full injection of the $h[cp-1]$-dimensional new input is inferred.

The old star may still have other kernel vectors using deeper repairs. Their classification, the remainder of the length-one source, longer terminal layers, and the full Schur operator are separate obligations. Neither the uniform body injection (1) nor this repaired normal theorem is promoted to complete length-one or RC concentration.
