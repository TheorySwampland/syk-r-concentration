# Rank profile and conormal of the fixed compression

Date: 2026-10-27. Author: Lacia research team. Status: exact rank and conormal statements, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

This note adds two actual structures to the [fixed compression](affine-tail-fixed-compression.md). First, the secondary rank of every decomposable coefficient is determined exactly by the symplectic rank of its support. Its unequal-flag rank profile gives a lower bound for the generic fixed compression. Second, the kernel and covector kernel of that compression obey literal mixed-product identities. Enlarging the middle form through an upper triangular family supplies an additional output-product constraint, with the same covector kernel for both constraints. None of these results assumes a common factor in an arbitrary source of the compressed kernel.

## Setup

Let

$$
q=2p+5,\qquad k=2p+1,\qquad
N=6p+12=2n,\qquad n=3p+6,
\qquad p\ge1,
\tag{1}
$$

and let $W=V\oplus Y$ be a Lagrangian splitting for the symplectic bivector $X$. Write $E^d=\Lambda^dW$. Initially set $H_0=X^p$, and define

$$
d_\eta(c)=H_0^{-1}(\eta c),\qquad
M_\eta(c)=\eta d_\eta(c),\qquad
B_\eta(a,c)=\int_W(\eta a)d_\eta(c).
\tag{2}
$$

The inverse is the actual isomorphism
$H_0:E^{2p+6}\to E^{4p+6}$. The form $B_\eta$ is symmetric on $E^k$ and has the same rank as $M_\eta$.

Use the source flags

$$
F_r=(V)^{k-r}\cap E^k
=\bigoplus_{j=0}^r\Lambda^{k-j}V\otimes\Lambda^jY,
\qquad 0\le r\le k.
\tag{3}
$$

For the affine tail, fix $0\le r\le p-1$ and put

$$
I=\left\lfloor\frac{q+r}{2}\right\rfloor+1,
\qquad
\mathcal T_I=\bigoplus_{i\ge I}\Lambda^iV\otimes\Lambda^{q-i}Y,
\qquad
\eta=b+\gamma,
\tag{4}
$$

where $b$ has coefficient indices $i<I$ and $\gamma\in\mathcal T_I$. If

$$
r+s+4<I,
\tag{5}
$$

the scalar block $B_\eta|_{F_s\times F_r}$ is independent of $\gamma$. Denote its matrix by

$$
Q_{b;r,s}:F_r\longrightarrow F_s^*.
\tag{6}
$$

The rank profile below concerns this actual block, not an independent multiplication model.

## Decomposable coefficient rank

**Theorem.** Let $\eta\in E^q$ be nonzero and decomposable. Suppose its $q$-dimensional support has symplectic rank $2t$, where $0\le t\le p+2$. Then

$$
\boxed{
\operatorname{rank}M_\eta=
\begin{cases}
0,&t=0,1,\\[2mm]
\displaystyle\binom{2p+2t+2}{2t-4},&2\le t\le p+1,\\[3mm]
\displaystyle\binom{4p+6}{2p}-1,&t=p+2.
\end{cases}}
\tag{7}
$$

Thus the rank-one calculation at $t=2$ in the earlier note is the first case of a complete rank profile on decomposable coefficient orbits.

Choose Darboux coordinates in which

$$
\eta=z_Py_A,
\qquad z_i=x_iy_i,
\qquad |P|=t,
\qquad |A|=q-2t,
\qquad P\cap A=\varnothing.
\tag{8}
$$

Let $R$ be the symplectic space on all remaining pairs. At each index in $A$, the coefficient has torus weight $-1$. A nonzero scalar pairing uses $\eta$ twice, so both source arguments must contain $x_A$. If $t<2$, this requires more than $k=q-4$ factors, proving the first case of (7).

For $t\ge2$, put

$$
h=t-2,\qquad
f=|A|+|P|=2p+3-h,\qquad
m=\tfrac12\dim R=p+h+3.
\tag{9}
$$

After the necessary factor $x_A$ is removed, the remaining source degree is $2h$. Any source term using a factor on $P$ is annihilated by $\eta$. Hence the only source block that can contribute is

$$
x_A\Lambda^{2h}R.
\tag{10}
$$

This argument applies to both arguments of $B_\eta$, so all other source blocks lie in its radical.

Decompose the surviving block into Lefschetz summands

$$
\Lambda^{2h}R
=\bigoplus_{j=0}^{h}X_R^jP_R^{2h-2j}.
\tag{11}
$$

The range is valid since $m-2h=p-h+3\ge3$. For a primitive vector $u\in P_R^{2h-2j}$, its Lefschetz string has length

$$
\ell=m-(2h-2j)=p-h+3+2j.
$$

Up to a fixed sign and the nonzero factorial $f!$, the product of $\eta$ with $x_AX_R^ju$ is

$$
x^fy^ju,
\qquad x=X_{A\cup P},\quad y=X_R.
$$

The actual middle inverse therefore reduces to multiplication by $(x+y)^p$ in

$$
\mathbb C[x,y]/(x^{f+1},y^{\ell+1}).
\tag{12}
$$

Only the coefficient with $x$-degree zero in the inverse image contributes to the final scalar pairing, because the other argument already contains the full paired volume on $A\cup P$.

Set

$$
a=p-j,\qquad u_0=f-p+j.
$$

Here $0\le j\le h\le p$, so $a\ge0$, and $u_0\le f$. In the corresponding homogeneous bases, the matrix of $(x+y)^p$ is

$$
\left[\binom p{a+v-i}\right]_{0\le v,i\le u_0}.
\tag{13}
$$

The required endpoint coefficient is its opposite-corner inverse entry:

$$
\epsilon_j
=(-1)^{u_0}
\frac{T_{u_0}(p,a-1)}{T_{u_0+1}(p,a)},
\qquad
T_d(p,a)=\prod_{i=0}^{d-1}
\frac{(p+i)!\,i!}{(p-a+i)!\,(a+i)!}.
\tag{14}
$$

For $0\le a\le p$, the product is the determinant of the binomial matrix in (13) and is strictly positive. The determinant identity and its condensation proof are recorded in the [primitive-tail calculation](secondary-primitive-tail-nondegeneracy.md#inverse-endpoint-coefficient). When $a=0$, the numerator determinant with index $-1$ is zero for $u_0\ge1$, since its first row is zero.

It follows that $\epsilon_j\ne0$ whenever $j<p$. Its remaining scalar pairing is a nonzero multiple of

$$
(u,u')\longmapsto\int_R X_R^{\ell}uu',
\tag{15}
$$

which is nondegenerate on $P_R^{2h-2j}$. Distinct primitive summands in (11) are inequivalent symplectic representations, so they have no cross terms. Consequently the form on (10) is nondegenerate when $h<p$.

The only remaining case is $h=p$. Then precisely the summand $j=p$, namely $\mathbb CX_R^p$, has zero endpoint coefficient. Every other summand is nondegenerate. Thus the radical inside (10) is exactly the line $\mathbb Cx_AX_R^p$. Counting dimensions proves (7).

## Unequal flag rank profile

Use the normal form (8) relative to the fixed splitting $W=V\oplus Y$. The coefficient has $V$-degree $t=h+2$.

**Corollary.** For $0\le h\le p$, the exact rank on the two flags is

$$
\boxed{
\operatorname{rank}\bigl(B_\eta|_{F_s\times F_r}\bigr)
=\sum_{j=\max(0,2h-s)}^{\min(2h,r)}
\binom{p+h+3}{j}\binom{p+h+3}{2h-j}
-\mathbf1_{\{h=p,\ r\ge p,\ s\ge p\}}.
}
\tag{16}
$$

An empty sum is zero. Indeed, a vector in (10) has $Y$-degree $j$ exactly when its $R$ part belongs to

$$
\Lambda^{2h-j}V_R\otimes\Lambda^jY_R.
$$

The induced form is invariant under $\operatorname{GL}(V_R)$, with $Y_R$ transforming contragrediently. It pairs this block only with the block of $Y$-degree $2h-j$. The nondegeneracy just proved makes that pairing perfect, except for the one scalar radical at $h=j=p$. Intersecting the two flag ranges gives (16).

Under the affine-tail condition (5), every coefficient used in (16) lies in the lower coefficient space: its index satisfies $h+2\le p+2<I$. The maximal-rank open of $Q_{b;r,s}$ therefore obeys the uniform bound

$$
\boxed{
\operatorname{rank}Q_{b;r,s}
\ge
\max_{0\le h\le\lfloor(r+s)/2\rfloor}
\sum_{j=\max(0,2h-s)}^{\min(2h,r)}
\binom{p+h+3}{j}\binom{p+h+3}{2h-j}.
}
\tag{17}
$$

Condition (5) gives $r+s<2p$, so the exceptional case $h=p$ is absent from (17). Each term in the maximum is supplied by one actual coefficient at the fixed $H_0=X^p$. The ranks are not added across different witnesses, since summing coefficients also introduces mixed terms.

This lower bound reduces the fixed source dimension available for repairs by the same amount, through the exact rank splitting in the [fixed-compression theorem](affine-tail-fixed-compression.md#unequal-flag-compression). It imposes no factor condition on a source remaining in that kernel.

## Covector kernel at the fixed middle form

Let $b$ lie in the maximal-rank open of $Q_{b;r,s}$ at $H_0=X^p$, and write

$$
K_R=\ker Q_{b;r,s}\subset F_r,
\qquad
K_L=\ker Q_{b;r,s}^{\mathsf T}\subset F_s,
\qquad
m_Q=\operatorname{rank}Q_{b;r,s}.
\tag{18}
$$

These are the kernel and the covector kernel of the fixed block, rather than necessarily radicals of the full secondary form.

**Proposition.** For every $\eta=b+\gamma$ over this lower coefficient, every $c\in K_R$, and every $a\in K_L$,

$$
\boxed{a\,d_\eta(c)+c\,d_\eta(a)=0\quad\text{in }E^{N-q}.}
\tag{19}
$$

Extend $a,c$ locally as kernel sections over the maximal-rank open and differentiate $B_b(a,c)=0$ in a lower coefficient direction $\theta$. The source-section derivatives vanish because $a,c$ are in the two kernels. Self-adjointness of the middle inverse gives

$$
0=\int_W\theta\bigl(a\,d_b(c)+c\,d_b(a)\bigr).
\tag{20}
$$

Coefficient directions in $\mathcal T_I$ also pair to zero, now for all $a\in F_s,c\in F_r$: this is exactly the degree condition (5). Thus (20) holds against the full coefficient space $E^q$, and exterior duality proves (19) at $\gamma=0$.

The same degree condition makes each product $aH_0^{-1}(\gamma c)$ and $cH_0^{-1}(\gamma a)$ zero. Therefore (19) holds for every tail, with its actual $d_\eta$.

In particular the collective mixed-product map

$$
F_s\longrightarrow\operatorname{Hom}(K_R,E^{N-q}),
\quad
a\longmapsto\bigl[c\longmapsto a\,d_\eta(c)+c\,d_\eta(a)\bigr]
\tag{21}
$$

factors through $Q_{b;r,s}^{\mathsf T}$ and has rank at most $m_Q$. The same covector kernel works simultaneously for every $c\in K_R$. When $r\le s$, one has $K_R\subset K_L$; hence (19) includes $c\,d_\eta(c)=0$ for every $c\in K_R$.

The corresponding product identity for the full generic radical was recorded in [secondary-kernel-incidence.md](secondary-kernel-incidence.md#generic-radical-product-identity). Here it holds for the larger fixed-compression kernels, without assuming that their members are killed by the full secondary map.

## Upper triangular middle form

There is an actual enlargement of the middle-form family that preserves all the preceding flag cutoffs. Let

$$
\mathcal H^{\uparrow}
=\bigoplus_{j=p}^{2p}\Lambda^jV\otimes\Lambda^{2p-j}Y,
\qquad
H=H_p+H_{>p},
\tag{22}
$$

and require the balanced component $H_p$ to be a middle isomorphism. This is a nonempty open condition, since $X^p$ is such a component.

Multiplication followed by $H_p^{-1}$ makes

$$
A=H_p^{-1}H_{>p}:E^{2p+6}\longrightarrow E^{2p+6}
$$

strictly increase $V$-degree. It is nilpotent, and

$$
\boxed{H^{-1}=(1+A)^{-1}H_p^{-1}}
\tag{23}
$$

is a finite Neumann series. In particular, $H$ is automatically a middle isomorphism and its inverse lowers $V$-degree by at most $p$.

It follows that $\gamma H^{-1}\gamma|_{F_r}=0$ for the same tail (4), and that $B_{H,b+\gamma}|_{F_s\times F_r}$ is independent of $\gamma$ under (5). Both actual mixed terms remain in the affine pencil. Write its fixed block as $Q_{H,b;r,s}$, and set

$$
d_{H,\eta}(c)=H^{-1}(\eta c).
$$

Choose $(H,b)$ in the maximal-rank open of this enlarged family, and define $K_R,K_L,m_Q$ from that block as in (18). The proof of (19) applies without change, since the triangular inverse can only increase the $V$-degrees used in the vanishing argument.

Define the fixed output-product ideal piece

$$
\mathcal I_V
=(V)^{2p+7}\cap E^{4p+12},
\qquad
\overline E=E^{4p+12}/\mathcal I_V.
\tag{24}
$$

**Theorem.** At such a generic $(H,b)$, for every tail $\gamma$, every $a\in K_L$, and every $c\in K_R$,

$$
\boxed{
a\,d_{H,\eta}(c)+c\,d_{H,\eta}(a)=0,
\qquad
d_{H,\eta}(a)d_{H,\eta}(c)\in\mathcal I_V,
\qquad \eta=b+\gamma.
}
\tag{25}
$$

For the new assertion, differentiate the fixed block in an arbitrary direction $\Phi\in\mathcal H^{\uparrow}$. The source-section derivatives again vanish. The inverse derivative gives

$$
0=-\int_W\Phi\,d_{H,\eta}(a)d_{H,\eta}(c).
\tag{26}
$$

A degree-$(4p+12)$ product can have $V$-degree only between $p+6$ and $n$. The directions of $V$-degree $j=p,\ldots,2p$ in (26) test perfectly all product components of $V$-degree

$$
n-j=p+6,\ldots,2p+6.
$$

Their vanishing is precisely membership in $\mathcal I_V$, proving (25). This argument applies to every tail because the fixed-block identity holds throughout the upper triangular middle-form family.

Equivalently, the two constraints have one common covector kernel. The collective map

$$
\begin{aligned}
\mathfrak J_{H,\eta,K_R}:F_s
&\longrightarrow
\operatorname{Hom}\bigl(K_R,E^{N-q}\oplus\overline E\bigr),\\
a&\longmapsto
\left[c\longmapsto
\left(a\,d(c)+c\,d(a),\ [d(a)d(c)]\right)\right]
\end{aligned}
\tag{27}
$$

factors through $Q_{H,b;r,s}^{\mathsf T}$. Therefore

$$
\boxed{\operatorname{rank}\mathfrak J_{H,\eta,K_R}\le m_Q.}
\tag{28}
$$

This is a joint bound, rather than separate bounds that could add to $2m_Q$. Both components of (27) are independent of the tail. For the product component, a mixed term involving a tail contribution has $V$-degree at least

$$
2p+2+I-r-s>2p+6,
$$

and thus lies in $\mathcal I_V$; the term with two tail contributions does too.

## Scope

The exact coefficient rank classification (7) and flag profile (16) hold at the fixed symplectic power $H_0=X^p$. They give the generic compression rank bound (17) there. The mixed-product identity (19) also holds on the maximal-rank lower-coefficient open at that fixed middle form.

The additional output-product condition in (25), and hence the joint bound (28), are proved on the maximal-rank open of the enlarged upper triangular $H$ family. That open need not contain the particular point $H=X^p$. No specialization of this extra condition back to that point is assumed.

These are actual coefficient-dependent restrictions on kernels and outputs, with no common source factor premise. They can be vacuous when the relevant kernel or covector kernel is zero. No sufficient lower bound for the collective map (27), no nondegenerate full principal witness, and no new full thick-source exclusion are established here.
