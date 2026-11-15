# The square-null annihilator and the next terminal parameter

Date: 2026-11-15. Status: the actual quotient, complete initial free window, and length-one parameter identification below have uniform derivations, pending independent review. They retain the extension by the shorter terminal layer. They do not establish the mixed-map rank on that extension.

The [entry](../ENTRY.md) was read in full. The actual [null-annihilator model](null-annihilator-mixed-repair.md), [complete CI branching](body-cross-kernel.md), and [terminal source construction](chain-terminal-source.md) are accepted inputs. The Markdown style skill is applied to this note. No finite physical parameter instance or numerical rank is computed.

## The image of the second null annihilator

Let $M=M_{s,2c}$, with $s\ge0$, $c\ge1$, and put

$$
T=\mathbb C[x,Y],\qquad Y=2y,\qquad
N_1=\operatorname{Ann}_M(z),\qquad
N_2=\operatorname{Ann}_M(z^2),\qquad
B=N_1\cap zM.
\tag{1}
$$

All are actual graded $T$-modules. Commutativity gives the exact equality $B=zN_2$: if $b=zq$ and $zb=0$, then $z^2q=0$. Thus, in every degree,

$$
0\longrightarrow(N_1)_d\longrightarrow(N_2)_d
\xrightarrow{z}B_{d+1}\longrightarrow0.
\tag{2}
$$

There is a particularly simple complete quotient:

$$
\boxed{N_1/B\simeq T/(Y,x^{2c+1}),
\quad\text{with its generator in actual degree }s.}
\tag{3}
$$

To prove (3), restrict the actual body representation to the two commuting null Lefschetz triples for $x,z$. Its complete CI decomposition has factors

$$
R_{m+j,m-j},\qquad c\le m\le s+c,\quad -c\le j\le c.
$$

In a $z$-string of positive length, its top line lies in $zM$. Therefore the quotient in (3) retains exactly the $z$-strings of length one. Such a factor has $m-j=0$, which in the displayed range forces $(m,j)=(c,c)$. Its entire $x$-string is $\operatorname{Sym}^{2c}\mathbb C^2$, with degrees $s,\ldots,s+2c$.

The actual multiplier $Y$ commutes with $z$ and has weight $+1$ under the $z$-Cartan operator. It sends a retained $z$-spin-zero vector to a highest vector of positive $z$-weight, hence into $zM$. Thus $Y$ acts by zero on the quotient. The $x$-action is the full length-$2c+1$ string. This proves the actual module assertion (3), rather than merely its Hilbert function.

## One evaluation condition in the free binary window

The accepted identification is

$$
(N_1)_{s+k}\simeq(\mathcal C_{2c,s})_k,
\qquad (N_1)_{s+k}=T_k\otimes P\quad(0\le k\le2c),
\qquad\dim P=s+1.
\tag{4}
$$

Let $\ell:P\to\mathbb C$ be the nonzero generator functional induced by (3). Choose $p_0\in P$ to be the bottom generator of the actual $z$-spin-zero $x$-string, normalized by $\ell(p_0)=1$, and set $P'=\ker\ell$, of dimension $s$.

Because (3) is a $T$-module quotient, its map in the free window is exactly

$$
\sum_\alpha g_\alpha(x,Y)p_\alpha
\longmapsto\sum_\alpha g_\alpha(x,0)\ell(p_\alpha).
\tag{5}
$$

No unspecified coordinate change is made in the variables. Hence

$$
\boxed{B_{s+k}=T_k\otimes P'
\ \oplus\ YT_{k-1}p_0
\quad(0\le k\le2c).}
\tag{6}
$$

The polynomial space with negative degree is zero. In particular,

$$
\boxed{\dim B_{s+k}=(k+1)(s+1)-1
\quad(0\le k\le2c).}
\tag{7}
$$

The single missing dimension is the quotient evaluation (5). This is not the deletion of a generator chosen independently of the body representation.

There is also an exact division property useful for the node forms. Let $f=x+tY/2$, and suppose $fb$ and $b$ are in the free range of (4). Then

$$
\boxed{fb\in B\quad\Longleftrightarrow\quad b\in B.}
\tag{8}
$$

Indeed, evaluating (5) at $Y=0$ multiplies the proposed quotient by $x$, a nonzerodivisor before the degree-$2c+1$ truncation. Thus divisibility by actual node forms preserves the constraint (6) in the stated free window. It does not justify division after that window.

## The complete initial free window of the square-null annihilator

For each $p'\in P'$, there is a unique vector $q'\in M_{s-1}$ such that $zq'=p'$. Existence follows from (2) and $P'=B_s$. Uniqueness follows because $(N_1)_{s-1}=0$. Write $Q'$ for this $s$-dimensional actual lift space.

Also choose $q_*\in M_s$ with

$$
zq_*=Yp_0.
\tag{9}
$$

Such a lift exists by (6), and its freedom is exactly addition of an element of $P=(N_1)_s$. All these lifts lie in $N_2$.

For every $-1\le k\le2c-1$, the complete graded piece has the direct decomposition

$$
\boxed{
(N_2)_{s+k}
=(T_k\otimes P)
\oplus(T_{k+1}\otimes Q')
\oplus T_kq_*.
}
\tag{10}
$$

The products in (10) are the literal $x,Y$ multiplications. To prove spanning, apply $z$ to a proposed vector. Its image lies in $B_{s+k+1}$, which has the free description (6). Subtract the corresponding products of $Q'$ and $q_*$. The difference lies in $(N_1)_{s+k}$ and is the first summand of (10). For independence, applying $z$ to a relation first separates the two independent summands in (6); the remaining relation is zero by the free description (4). The argument includes $k=-1$, when only $Q'$ is present.

Consequently

$$
\boxed{\dim(N_2)_{s+k}=(2k+3)(s+1)-1
\quad(-1\le k\le2c-1).}
\tag{11}
$$

These generators generate globally. Indeed, put $B'=TP'+TYp_0$. The quotient $N_1/B'$ is generated by $p_0$, with $Yp_0=0$ and $x^{2c+1}p_0=0$; the latter holds in the actual retained $x$-string. It maps onto the full quotient (3), so it is exactly that quotient and $B'=B$. Lifting these generators through (2) shows that $P,Q',q_*$ generate all of $N_2$.

In particular $N_2$ has $s$ independent generators in degree $s-1$ and $s+2$ in degree $s$, with no relations through actual degree $s+2c-1$. Its first relation occurs in degree $s+2c$ and has dimension $s+2c+1$. For the last count, the free generator space in that degree has dimension

$$
(2c+2)s+(2c+1)(s+2),
$$

whereas (2), the exact binary Cartan Hilbert function, and the vanishing of the quotient (3) above degree $s+2c$ give

$$
\dim(N_2)_{s+2c}=(2c+1)(2s+1).
$$

Their difference is $s+2c+1$. The free range (10) proves that no earlier relation was missed. No form for this first relation is substituted into an actual mixed-map calculation here.

## The next terminal parameter modulo the detected shorter layer

Put $d=s+c-1$ and $l=h-1$. A length-one terminal source, together with an arbitrary length-zero source, has exactly

$$
p_i=0\ (i<l),\qquad
p_l=zq=b,\qquad
p_h=r-f_lq,
\tag{12}
$$

where $q\in(N_2)_{d-1}$ and $r\in(N_1)_d$. The first-factor equation is literal: $f_lp_l+zp_h=0$.

Changing the lift $q$ by $n\in(N_1)_{d-1}$ leaves $b=zq$ unchanged and changes only the final coordinate by $-f_ln\in(N_1)_d$. Thus it changes only the shorter terminal source. Conversely, if $b=0$, the source in (12) belongs to that shorter layer. Therefore

$$
\boxed{
K_z^{\le1}/K_z^{0}\simeq B_d,
\qquad\dim B_d=c(s+1)-1.
}
\tag{13}
$$

Here $K_z^{\le1}$ denotes the actual subspace generated by terminal lengths zero and one, and $K_z^0$ is the length-zero subspace. The canonical CI sources of length one exhaust $B_d$: their independent initial coefficients have the same dimension $D_1=c(s+1)-1$, as follows directly from the complete terminal count. The zero case $s=0,c=1$ has no length-one source and is included.

Tensoring (13) with the untouched auxiliary $Y$ factor retains $h[c(s+1)-1]$ possible new mixed inputs. Their actual mixed output still contains the shared lift $q$ and the old source $r$. The choice of lifts in (10) changes that output only by the old length-zero image, but the full quotient by that image must still be taken before asserting a new rank.

The note supplies this actual parameter and free window. It does not infer injection of the length-one mixed quotient, the longer terminal family, or the full compound.
