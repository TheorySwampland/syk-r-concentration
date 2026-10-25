# Primitive mixed coefficient family

Date: 2026-10-25. Author: Lacia research team. Status: an exact mixed-block calculation and an actual coefficient-rank bound, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

This note studies the linear part of the actual even-Gram radical equation after a coefficient tail has made its quadratic part vanish. Both mixed terms are retained. They sometimes cancel exactly, but an explicit family of positive contraction levels survives with a uniform scalar formula.

## Setup

Let $p\ge3$, let $U=V\oplus Y$ be symplectic of dimension $6p+10$, and write

$$
m=\dim V=3p+5,
\qquad
L=\sum_{i=1}^m x_i y_i.
\tag{1}
$$

For an even source $a\in\Lambda^{2p}U/\mathbb CL^p$ and an actual even coefficient $\delta\in\Lambda^{2p+4}U$, use

$$
L^{p-1}R_\delta(a)
=\Pi_{L^{p-1}P_U^{2p+6}}(\delta a).
\tag{2}
$$

The actual Gram radical equation is $\delta R_\delta(a)=0$. Its mixed coefficient operator at $\beta$ is

$$
N^\beta_a(\gamma)
=\gamma R_\beta(a)+\beta R_\gamma(a).
\tag{3}
$$

The second summand in (3) cannot generally be omitted.

## Affine tail

Let

$$
\mathscr F_h(V)=(V)^{2p-h}\cap\Lambda^{2p}U,
\qquad 0\le h\le p-1.
\tag{4}
$$

Decompose coefficients by their $V$-degree. If $a$ has a source layer of $Y$-degree $s\le h$, then a product

$$
\gamma_iR_{\gamma_j}(a_s)
$$

has $V$-degree $p+1-s+i+j$. Thus

$$
i+j>2p+4+h
\quad\Longrightarrow\quad
\gamma_iR_{\gamma_j}(a)=0
\quad(a\in\mathscr F_h(V)).
\tag{5}
$$

In particular, on the full coefficient tail

$$
\mathcal T_I=\bigoplus_{i\ge I}
\Lambda^iV\otimes\Lambda^{2p+4-i}Y,
\qquad 2I>2p+4+h,
\tag{6}
$$

one has $\gamma R_\gamma(a)=0$ identically. For any fixed lower coefficient $\beta$, the actual radical equation at $\delta=\beta+\gamma$ is therefore the affine equation

$$
\beta R_\beta(a)+N^\beta_a(\gamma)=0.
\tag{7}
$$

This cutoff is smaller than the cutoff required for literal annihilation $\gamma a=0$. Its gain comes with the second mixed term in (3).

## Exact source and coefficient family

Put $t=p-h\ge1$. Partition the Darboux indices into disjoint sets $A,H,C,D$ of sizes

$$
|A|=t+1,
\quad |H|=t-1,
\quad |C|=p+h+5,
\quad |D|=h.
\tag{8}
$$

For a set $S$, let $x_S$ and $y_S$ denote the ordered exterior products. Take

$$
a=L^h x_Ax_H,
\qquad
\beta=y_Hy_C.
\tag{9}
$$

Then $a\in\mathscr F_h(V)$ has degree $2p$, while $\beta$ is a pure-$Y$ coefficient of degree $2p+4$.

For $0\le k\le t+1$, choose

$$
J\subset C,\quad |J|=|C|-k,
\qquad
K\subset A,\quad |K|=k,
$$

and set

$$
\gamma_{J,K}=x_Jy_Hy_K.
\tag{10}
$$

These coefficients have $V$-degree

$$
i=p+h+5-k.
\tag{11}
$$

Let $\mathcal G_k$ be their span. Its dimension is

$$
\dim\mathcal G_k
=\binom{p+h+5}{k}\binom{t+1}{k}.
\tag{12}
$$

**Theorem.** For every $k\ge1$ in the stated range, the actual mixed map is injective on this coefficient subspace:

$$
\boxed{
\operatorname{rank}\bigl(N^\beta_a|_{\mathcal G_k}\bigr)
=\binom{p+h+5}{k}\binom{t+1}{k}.
}
\tag{13}
$$

The coefficient of $\beta x_Ax_Jy_K$ in the two terms of (3), measured relative to its nonzero coefficient in $\gamma_{J,K}R_\beta(a)$, is

$$
\boxed{
1+(-1)^{t+1}\frac{(h+1)_k}{(p+1)_k},
}
\tag{14}
$$

where $(u)_k=u(u+1)\cdots(u+k-1)$ and $(u)_0=1$. For $k=0$, this scalar vanishes exactly when $t$ is even.

If in addition

$$
2k<h+6,
\tag{15}
$$

then the entire block $\mathcal G_k$ lies in the affine tail (6). A pure-$Y$ coefficient satisfies $\beta R_\beta=0$ on every source: on a source layer of $Y$-degree $s$, its product has $Y$-degree $3p+9+s>m$. Thus (7) becomes exactly $N^\beta_a(\gamma)=0$. Hence the actual coefficient pencil

$$
\delta=\beta+\gamma,\qquad \gamma\in\mathcal G_k
\tag{16}
$$

has $a$ in its Gram radical only at $\gamma=0$, for every $k\ge1$ satisfying (15).

## Primitive coefficient lemma

The calculation reduces to the paired-coordinate algebra. Let $z_i=x_i y_i$ on $r+2k$ symplectic pairs, with $r=p-1$. The $z_i$ commute and satisfy $z_i^2=0$. Let $S$ have size $r+k$, and let $K\subset S$ have size $k$. Project $z_S$ to the top of the primitive degree-$2k$ string and divide by $L^r$. Then the coefficient of $z_K$ in the resulting primitive vector is

$$
\boxed{\frac{k!}{r!(r+2)_k}.}
\tag{17}
$$

To prove this, let $\Lambda$ be symplectic contraction and let $P_k$ denote the primitive projector at paired degree $k$. Its standard contraction recurrence gives

$$
P_k=\sum_{j=0}^k
\frac{(-1)^jL^j\Lambda^j}{j!(r+2)_j}.
\tag{18}
$$

Indeed the coefficients in (18) are determined by $\Lambda P_k=0$ and the coefficient of the identity being one. On a primitive degree-$2k$ vector, $\Lambda^rL^r=(r!)^2$, so the operation in (17) is $(r!)^{-2}P_k\Lambda^r$.

Now

$$
\Lambda^r z_S=r!\,e_k(z_S),
$$

where $e_k(z_S)$ is the sum of all degree-$k$ squarefree monomials on $S$. The coefficient of $z_K$ in $P_ke_k(z_S)$ is

$$
\begin{aligned}
\sum_{j=0}^k(-1)^j\binom kj
\frac{(r+1)_j}{(r+2)_j}
&=(r+1)\int_0^1 x^r(1-x)^k\,dx\\
&=\frac{k!}{(r+2)_k}.
\end{aligned}
\tag{19}
$$

This proves (17). In particular, the coefficient is positive before the exterior reordering signs are inserted.

## Mixed calculation

Put $z_0=x_Ay_C$. In $a\beta$, every Lefschetz factor outside $D$ vanishes because it repeats either an $x$ already in $x_Ax_H$ or a $y$ already in $y_Hy_C$. Thus, up to the common exterior ordering sign,

$$
a\beta=h!\,z_{H\cup D}z_0.
$$

All pairs outside $H\cup D$ already have one factor in $z_0$. Therefore this product is precisely a nonzero multiple of $L^{p-1}z_0$, and

$$
R_\beta(a)=\pm\frac{h!}{(p-1)!}\,z_0.
\tag{20}
$$

In $a\gamma_{J,K}$, the surviving Lefschetz factors come from $D\cup(C\setminus J)$. After removing the common unpaired factors, its paired part is

$$
L_{D\cup(C\setminus J)}^h z_H z_K.
\tag{21}
$$

The neutral paired coordinate set has size

$$
|H|+|D|+|C\setminus J|+|K|
=p-1+2k.
$$

Expand the $h$th power in (21). There are $\binom{h+k}{h}$ terms, each with coefficient $h!$, and each is supported on an $(r+k)$-set containing $K$. By (17), the coefficient of the prescribed output $x_Ax_Jy_K$ after applying $R$ is, up to its exterior ordering sign,

$$
h!\binom{h+k}{h}\frac{k!}{r!(r+2)_k}
=\frac{(h+k)!}{(p-1)!(p+1)_k}.
\tag{22}
$$

Dividing its magnitude by (20) gives $(h+1)_k/(p+1)_k$. Reordering the blocks in the two exterior products contributes the relative sign $(-1)^{t+1}$. One direct check uses $|H|=t-1$, $|A|=t+1$, and $|A|+|C|=2p+6$: the relative parity is $|A||C|\equiv t+1\pmod2$. This proves (14).

For $k\ge1$, the ratio in (14) is strictly between zero and one because $h<p$. Thus neither parity of $t$ permits cancellation. At $k=0$, the two magnitudes are equal, and they cancel exactly for even $t$.

Finally, distinct pairs $(J,K)$ have distinct diagonal symplectic torus weights. The selected output has weight $+1$ on $A\setminus K$, weight $-1$ on $H\cup(C\setminus J)$, and weight zero on the remaining indices. Consequently all the nonzero images are independent. This proves (13).

Equation (15) is equivalent to $2i>2p+4+h$ after using (11), so (5) gives the actual affine-pencil consequence.

## Coefficient-critical direction

The mixed rank also occurs inside the coefficient kernel of the actual dual Gram. Write $D_a$ for that dual Gram, so that

$$
D_a\gamma=0\quad\Longleftrightarrow\quad aR_\gamma(a)=0.
\tag{23}
$$

Equation (20) shows $aR_\beta(a)=0$, because both factors contain $x_A$. Hence $\beta\in\ker D_a$.

For $1\le k\le t$ and every coefficient in (10), the product $a\gamma_{J,K}$ contains the nonempty unpaired factor $x_{A\setminus K}$. Multiplication and contraction by $L$, and therefore the primitive projection and its division by $L^{p-1}$, preserve this factor: an already present unpaired $x_i$ cannot acquire a $y_i$ through multiplication by $x_i y_i$, and contraction cannot remove it without that $y_i$. Thus $R_{\gamma_{J,K}}(a)$ retains $x_{A\setminus K}$, and multiplication by $a$ repeats that factor. Consequently

$$
\boxed{
\mathcal G_k\subseteq\ker D_a,
\qquad
\operatorname{rank}\bigl(N^\beta_a|_{\ker D_a}\bigr)
\ge\binom{p+h+5}{k}\binom{t+1}{k}
\quad(1\le k\le t).
}
\tag{24}
$$

This identifies actual coefficient-critical directions for the mixed operator used in the joint critical-incidence argument. It is stronger than an unrestricted mixed-map witness, although it still concerns the explicit source and coefficient in (9).

## Scope

The calculation supplies genuine mixed-block ranks below the literal-annihilator cutoff. It also exhibits an exact cancellation at level zero, showing why the second term in (3) cannot be suppressed or replaced by an independent multiplier.

The source in (9) is a highest-weight Lefschetz family. No uniform rank bound over an entire thick Lagrangian filtration is inferred from (13), and no coefficient-incidence theorem for all thick sources follows here. In particular, when $h=p-O(\sqrt p)$, the allowed parameter $t=p-h$ is small and the rank in (13) does not by itself absorb the full filtration's source dimension. General sources with maximal primitive height remain the main unresolved case for this mixed-tail mechanism.
