# A uniform terminal source in the repaired chain

Date: 2026-11-15. Status: the explicit all-label source construction, exact dimension, and consequent mixed-rank obligation below have complete derivations, pending independent review. The constructed subspace is not asserted to exhaust the repaired first-factor kernel at positive depth, and no full-compound kernel is inferred without its mixed equation.

The [entry](../ENTRY.md) was reread in full. The actual chain and its source recurrence are those of [the repaired recurrence](repaired-chain-recurrence.md). The complete CI branching in [the body cross-kernel theorem](body-cross-kernel.md) is accepted as an actual decomposition for the two commuting null body multipliers. The [diagonal primitive factor](star-diagonal-primitive-factor.md) supplies the exact mixed quotient and the full source repair. No physical parameter instance or numerical rank is computed.

## A literal polynomial chain

Let $M=M_{s,2c}$, $s\ge0$, $c\ge1$, set

$$
d=s+c-1,\qquad \mathcal B=M_d,\qquad
f_i=x+t_i y,
$$

and let $L:Y\to X$ be the actual rectangular matrix with

$$
L u_i=f_i e_i+z e_{i+1},\qquad
\dim X=h+1,\quad \dim Y=h.
$$

Its critical first-factor kernel is

$$
K_z=\{(p_0,\ldots,p_h)\in X\otimes\mathcal B:
f_i p_i+zp_{i+1}=0\text{ in }M_{d+1}\}.
\tag{1}
$$

Fix $0\le r\le\min(d,h)$ and choose

$$
q\in M_{d-r},\qquad z^{r+1}q=0.
\tag{2}
$$

Write $j_0=h-r$. Define an actual source by

$$
\boxed{
p_i=0\quad(i<j_0),\qquad
p_{j_0+k}=(-1)^k z^{r-k}
\left(\prod_{\ell=j_0}^{j_0+k-1}f_\ell\right)q
\quad(0\le k\le r).
}
\tag{3}
$$

Every coefficient in (3) has body degree $d$. The equation preceding the support is $zp_{j_0}=z^{r+1}q=0$; every later equation cancels by commutativity of the literal body multipliers. Thus (3) lies in $K_z$ for arbitrary nodes, including coincident or zero nodes. There is no inverse, localization, or separately chosen coefficient in this construction.

If every node is nonzero, each $f_i:M_d\to M_{d+1}$ is injective. The last coordinate consequently determines every first-factor source uniquely, by backward use of (1). In this nonzero-node family every nonzero source constructed in (3) therefore has $p_h\ne0$ and supplies a nonzero star source in the accepted Schur chart.

## Count with the complete actual body branching

The accepted restriction to the commuting $x,z$ Lefschetz factors is

$$
M_{s,2c}\big|_{\mathfrak{sl}_2\oplus\mathfrak{sl}_2}
=\bigoplus_{m=c}^{s+c}\ \bigoplus_{j=-c}^{c}
\operatorname{Sym}^{m+j}\mathbb C^2\otimes
\operatorname{Sym}^{m-j}\mathbb C^2.
\tag{4}
$$

Each summand has multiplicity one and is the actual raising module

$$
\mathbb C[x,z]/(x^{m+j+1},z^{m-j+1})
$$

with its grading shifted so that the full critical body degree $d$ is CI degree $m-1$. In this summand a $z$-annihilated vector of critical degree exists exactly when $j\ge1$, and it is the line represented by

$$
b_{m,j}=x^{j-1}z^{m-j}.
\tag{5}
$$

For every $0\le r\le m-j$, choose the actual lower vector

$$
q_{m,j,r}=x^{j-1}z^{m-j-r}\in M_{d-r}.
\tag{6}
$$

It satisfies $z^{r+1}q_{m,j,r}=0$ and $z^rq_{m,j,r}=b_{m,j}\ne0$. Inserting (6) in (3) gives one nonzero terminal chain for every triple

$$
c\le m\le s+c,\qquad 1\le j\le c,\qquad
0\le r\le\min(h,m-j).
\tag{7}
$$

These sources are linearly independent. Among a nonzero relation, take the largest occurring $r$. Its earliest possible nonzero auxiliary coordinate is $h-r$, and only the sources with that $r$ contribute there. Their initial coefficients are the independent lines (5) in the actual direct decomposition (4), so all their coefficients must vanish. Descending on $r$ proves independence.

Let $K_z^{\mathrm{term}}$ be the span of these specified sources. Its exact dimension, without a lower bound on $h$, is

$$
\boxed{
\dim K_z^{\mathrm{term}}
=\sum_{m=c}^{s+c}\sum_{j=1}^{c}
\bigl(\min(h,m-j)+1\bigr).
}
\tag{8}
$$

In the uniform range $h\ge s+c-1$, every string is retained and (8) simplifies to

$$
\boxed{
\dim K_z^{\mathrm{term}}
=T_{s,c}:=\frac{c(s+1)(s+c+1)}2.
}
\tag{9}
$$

At a fixed terminal length $r$, the number of independent sources is

$$
D_r=\sum_{m=c}^{s+c}\min\{c,\max(m-r,0)\},
\qquad0\le r\le s+c-1,
\tag{10}
$$

and $\sum_rD_r=T_{s,c}$. These counts keep every CI boundary. The third form $y$ can mix the summands in (4), but that does not affect the construction: (3) uses its literal action, and independence is established at the initial coefficients before any such propagation.

For $h\ge s+c$, all constructed sources have $p_0=0$. In depth zero, $T_{0,c}=c(c+1)/2$, and [the exact terminal theorem](depth-zero-terminal-chain.md) proves that this is the whole kernel of the first-coordinate projection when $h\ge c$. Since the subspace constructed here has that dimension and lies in that kernel, the two constructions agree as actual source spaces. No such exhaustion is asserted at positive depth.

## Consequence for the actual mixed block

The exact diagonal factorization identifies

$$
\ker(Q_DT_Y)\cong Y\otimes K_z
\subseteq\ker S_{YY}.
$$

Therefore the full repaired star always retains the specified diagonal radical

$$
\boxed{
Y\otimes K_z^{\mathrm{term}}\subseteq\ker S_{YY},
\qquad
\dim(Y\otimes K_z^{\mathrm{term}})=hT_{s,c}
\quad(h\ge s+c-1).
}
\tag{11}
$$

This gives the uniform bounds

$$
\boxed{
\dim K_z\ge
\max\left\{
\dim\mathcal B-h(s+1),\ T_{s,c}
\right\},
\qquad
\operatorname{rank}S_{YY}\le h(\dim\mathcal B-T_{s,c}).
}
\tag{12}
$$

The first lower bound in (12) is the earlier dimension count; the second comes from actual polynomial sources. In particular, increasing the number of distinct nonzero nodes cannot remove this terminal source. The diagonal block remains singular in every positive body label.

If the complete star Schur operator is injective, its actual mixed block must be injective on the entire space (11). Hence

$$
\boxed{
\operatorname{rank}S_{XY}\ge hT_{s,c}.
}
\tag{13}
$$

Its restriction is precisely the mixed quotient in equations (19)–(22) of the diagonal primitive factor note. Thus (13) does not assert that the sources in (11) survive the full compound. Their mixed output may be nonzero. A source becomes a full kernel vector only after that quotient vanishes and its unique $\Lambda^2Y$ repair is included.

For explicit use in that quotient, a basis vector indexed by $(m,j,r)$ has final coordinate

$$
u=(-1)^r\left(\prod_{\ell=h-r}^{h-1}f_\ell\right)q_{m,j,r},
$$

and its actual top-star contraction is

$$
v=\sum_{k=0}^{r-1}
a_{h-r+k}(-1)^k z^{r-k}
\left(\prod_{\ell=h-r}^{h-r+k-1}f_\ell\right)q_{m,j,r}.
\tag{14}
$$

The empty sum for $r=0$ is zero. Substitution of (14) into that mixed quotient retains the same nodes, star coefficients, and lower body vector throughout. It gives a finite symbolic family on which the remaining mixed-rank obligation can be studied without reconstructing arbitrary first-factor sources.

All statements tensor with the complete physical symplectic multiplicity. They concern the actual repaired chain and do not imply a generic RC counterexample or a full-net rank theorem.
