# Coefficient incidence for the alternating quadratic corner

Date: 2026-11-15. Status: the exact coefficient-rank decomposition, lower bounds, literal dual syzygy, and repaired affine incidence below have complete derivations, pending independent review. They retain the actual body cohomology and every source satisfying the fixed non-top equations. No complete interior injection or RC theorem is claimed.

The [entry](../ENTRY.md) was reread in full. Inputs are the [highest coefficient description](odd-volume-interior-relation.md#highest-coefficient-visible-to-the-interior-map), the [three-source coefficient-rank theorem](cubic-curl-coefficient-rank.md), and the actual exterior cohomology pairing. The three-source theorem is a theorem for arbitrary bilinear maps, so its use here does not import a cubic endpoint assumption. No finite physical parameter calculation is used.

## Exact inactive-row decomposition

Let $L$ have dimension $n\ge3$, and fix a bilinear action

$$
\mu:\mathcal B\otimes A\longrightarrow T,
\qquad \phi_a(b)=\mu(b,a).
$$

For a fixed tuple $a=(a_1,\ldots,a_n)\in L\otimes A$, define

$$
F_a:\Lambda^2L^*\otimes\mathcal B\longrightarrow L^*\otimes T,
\qquad
(b_{ij})\longmapsto\left(\sum_j\phi_{a_j}(b_{ij})\right)_i,
\quad b_{ji}=-b_{ij}.
\tag{1}
$$

Put

$$
r=\dim\langle a_1,\ldots,a_n\rangle,
\qquad
t=\dim\bigl(\mathcal B\langle a_1,\ldots,a_n\rangle\bigr).
$$

For $r>0$, choose exterior coordinates so that $a_1,\ldots,a_r$ are independent and the other coefficients vanish. Edges between two active positions contribute only to the first $r$ output rows. For each $i>r$, its edges to the active positions contribute only to row $i$, and their image is precisely the actual collective image $\mathcal B\langle a_1,\ldots,a_r\rangle$. These edge sets are independent for distinct $i$. Edges between two inactive positions act by zero. Therefore

$$
\boxed{\operatorname{rank}F_a=(n-r)t+
\operatorname{rank}F_{(a_1,\ldots,a_r)}.}
\tag{2}
$$

This is a direct-sum statement about actual coefficient variables. It does not presume independent positions for the body images.

## Uniform rank gain

Assume that every nonzero $b$ in the coefficient span of $a$ satisfies

$$
\operatorname{rank}\phi_b\ge m\ge1.
\tag{3}
$$

For $r=1$, formula (2) gives the exact rank

$$
\operatorname{rank}F_a=(n-1)t\ge(n-1)m.
\tag{4}
$$

For $r=2$, the active map has one coefficient input and is the joint evaluation $b\mapsto(\phi_{a_2}(b),-\phi_{a_1}(b))$. Writing its rank as $s$, one has

$$
\operatorname{rank}F_a=(n-2)t+s.
\tag{5}
$$

Both $t,s$ are at least $m$. They cannot both equal $m$: that would put the whole two-dimensional slice pencil between a fixed $m$-dimensional coefficient quotient and a fixed $m$-dimensional image, with every nonzero pencil member invertible. Its positive-degree homogeneous determinant has a projective zero over $\mathbb C$, contradicting (3). Since $n\ge3$, this proves

$$
\boxed{r=2:\qquad\operatorname{rank}F_a\ge(n-1)m+1.}
\tag{6}
$$

For $r\ge3$ and $m\ge2$, first use the internal coefficient edges among positions $1,2,3$. Their three-row map is the same skew coefficient map as the accepted three-source curl theorem, up to fixed exterior coordinate changes. Its rank is at least $2m+2$.

For each additional active row $i=4,\ldots,r$, allow the edge $(i,1)$. Projection to these additional output rows gives independent maps $\phi_{a_1}$ of rank at least $m$. The already selected three-row image has zero projection there. The dimension of the combined image is consequently at least

$$
2m+2+(r-3)m=(r-1)m+2.
$$

Adding the inactive rows in (2) gives

$$
\boxed{r\ge3, m\ge2:\qquad
\operatorname{rank}F_a\ge(n-1)m+2.}
\tag{7}
$$

The extra rows can have arbitrary correlated contributions in the first output row; projecting to their independent output rows is what justifies the rank addition. No vanishing of those other contributions is assumed.

There is a useful refinement retaining the maximum slice rank $R$ on the span. Choose $a_1$ with that rank and include it in the selected independent triple. Its three-row map has rank at least $2R$ by the two independent star output blocks, as well as at least $2m+2$. The same construction yields

$$
\boxed{r\ge3:\quad
\operatorname{rank}F_a\ge(n-r)t+
\max\{(r-1)R,(r-3)R+2m+2\}.}
\tag{8}
$$

Thus $R\ge m+1$ supplies a larger gain on higher-rank tuples. The constant-rank slice case is retained by (7); no unproved higher-dimensional constant-rank classification is used.

## Literal exterior-product annihilator

In the physical application,

$$
n=q,\qquad\dim W=2p+1,\qquad
A=H_c^{p-1},\qquad T=H_c^{p+1},\qquad
\mathcal B=\Lambda^2W.
$$

Top duality identifies $T^*$ with $H_c^p$. For a test tuple $z=(z_1,\ldots,z_q)\in L\otimes H_c^p$, pairing the $(i,j)$ coefficient in (1) gives

$$
\operatorname{top}\!\left(\beta_{ij}
(a_jz_i-a_iz_j)\right).
$$

The pairing between $\Lambda^2W$ and $\Lambda^{2p-1}W$ is perfect. Therefore the full dual kernel is exactly

$$
\boxed{(\operatorname{im}F_a)^\perp
=\{(z_i):a_jz_i=a_iz_j\text{ literally for every }i<j\}.}
\tag{9}
$$

The products in (9) are literal exterior forms, not classes in an additional quotient. They are independent of cycle representatives: a boundary factor $c u$ multiplied by any $c$-cycle is literally zero. This identity retains the same body coefficient in every product.

In coordinates with $a_i=0$ for $i>r$, each inactive test $z_i$ must annihilate all active $a_j$. The active test tuple retains every pairwise syzygy in (9). Thus the exact decomposition (2) also follows by duality from the decomposition into inactive common annihilators and the active product-syzygy space.

## Affine interior incidence with every repair

Now fix $c,C_1,\ldots,C_{q-3}$ and vary the independent component $\eta=C_{q-2}$. By the complete transfer formula, it occurs only in the corner

$$
S_1=L\otimes H_c^{p-1}\longrightarrow
T_{q-1}=\Lambda^{q-1}L\otimes H_c^{p+1}=:T_{\rm top}.
$$

Thus the actual interior family is

$$
M_\eta=M_0+j_{\rm top}F_\eta\pi_1,
\tag{10}
$$

where $F_\eta$ is multiplication by the alternating matrix of actual quadratic coefficients, and evaluation at a tuple $a$ is the map $F_a$ in (1).

First impose every fixed non-top equation:

$$
Z_*:=\ker\!\left[S\xrightarrow{M_0}T
\longrightarrow T/T_{\rm top}\right].
$$

On this fixed source the remaining family is a top-valued affine map

$$
G_\eta=M_0|_{Z_*}+F_\eta\pi_1|_{Z_*},
\qquad\ker M_\eta=\ker G_\eta.
\tag{11}
$$

It is $Z_*$, rather than the kernel of one full specialization of $M$, that retains every source available to the coefficient incidence.

Define

$$
K_0=\ker(\pi_1|_{Z_*}),\qquad
F_*=K_0\cap\ker M_0,\qquad
J_0=M_0(K_0)\subseteq T_{\rm top},\qquad
P=\pi_1(Z_*).
\tag{12}
$$

The space $F_*$ lies in every kernel in (11). Quotienting it out makes the fixed restriction on $K_0/F_*$ injective. Choose a section of $Z_*\to P$. After cancelling the corresponding $K_0/F_*$ source against $J_0$, the remaining map is

$$
\overline G_\eta:P\longrightarrow T_{\rm top}/J_0,
\qquad
\overline G_\eta(a)=G_{\rm base}(a)+F_\eta(a)\pmod{J_0}.
\tag{13}
$$

Its kernel measures precisely the extra kernel beyond $F_*$. The equation at a fixed nonzero tuple $a$ is empty or has actual coefficient codimension

$$
\boxed{\rho(a)=\dim\frac{\operatorname{im}F_a+J_0}{J_0}.}
\tag{14}
$$

This is the full repair quotient. Replacing it by $\operatorname{rank}F_a$ would ignore the fixed invisible-source repairs into $J_0$.

For example, if (3) holds for every nonzero class in $A$, define

$$
\lambda_1=(q-1)m,\qquad
\lambda_2=(q-1)m+1,\qquad
\lambda_r=(q-1)m+2\quad(r\ge3),
\tag{15}
$$

with $m\ge2$ when the last case is used. Equations (4), (6), and (7) give $\rho(a)\ge\max(0,\lambda_r-\dim J_0)$ on coefficient-rank-$r$ tuples. Hence a sufficient condition for the generic kernel to equal $F_*$ is

$$
\dim\{[a]\in\mathbb P(P):\operatorname{rank}_{L,A}a=r\}
<\lambda_r-\dim J_0
\tag{16}
$$

for every nonempty rank stratum. The exact criterion can instead use the actual solvable strata of (14), which may be stronger. These are projective moving-source incidence bounds, not a count for one fixed tuple.

## A uniform residual bound

Let $z_*=\dim Z_*$ and $f_*=\dim F_*$. Suppose every nonzero projected tuple has coefficient-evaluation rank at least $\lambda$; (15) permits $\lambda=(q-1)m$ without a source-rank restriction.

At a maximum-rank point of the affine family (11), its first-normal equation gives

$$
\operatorname{im}F_{\pi_1(a)}\subseteq\operatorname{im}G_\eta
\qquad(a\in\ker G_\eta).
$$

This follows by differentiating a local moving kernel section in each independent coefficient direction. If the kernel lies in $K_0$, it equals $F_*$. Otherwise it contains a vector with nonzero projected tuple, so the displayed inclusion forces $\operatorname{rank}G_\eta\ge\lambda$. Therefore

$$
\boxed{f_*\le\dim\ker M_\eta
\le\max\{f_*,z_*-\lambda\}
\quad\text{for generic actual }\eta.}
\tag{17}
$$

In particular,

$$
z_*-f_*\le(q-1)m
\quad\Longrightarrow\quad
\ker M_\eta=F_*
\quad\text{generically}.
\tag{18}
$$

When $F_*=0$, this is a sufficient full-interior injection criterion. The argument neither estimates $z_*$ or $f_*$ uniformly nor proves that the literal syzygy space (9) is minimal for the actual body action. Those remain genuine geometric constraints. The later volume resolvent still has its full role whenever an interior kernel survives.

## Actual quadratic-action substitution

The companion [quadratic-action floor](volume-quadratic-action-floor.md) proves, on the full generic concentrated-body open,

$$
m=p+3\quad(q\ge5,\ p\ge q+1),
\qquad
m=p+4\quad(q\ge5,\ p\ge q+2).
$$

These are actual multiplication ranks on $H_c^{p-1}$, simultaneous over every nonzero class. Substituting them into (15) gives the fixed-source coefficient floors

$$
\operatorname{rank}F_a\ge
(q-1)m+\begin{cases}
0,&r=1,\\
1,&r=2,\\
2,&r\ge3.
\end{cases}
\tag{19}
$$

In particular the complete repaired interior criterion (18) has threshold $(q-1)(p+3)$ throughout the first-failure range, and $(q-1)(p+4)$ beyond its first wall. These thresholds do not assert that the unknown source dimension $z_*-f_*$ is small enough. The coefficient-rank gains in (19) remain available for the more precise incidence (16), with the same actual repair image $J_0$ retained.
