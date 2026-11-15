# Interior relation criterion for every odd interaction degree

Date: 2026-11-15. Status: the exact transferred block, sufficient propagation criterion, and highest-coefficient description below have complete derivations, pending independent review. They extend the cubic plane relation criterion to every odd interaction degree. No general injection theorem for the retained interior map, and no new RC range, is claimed.

The [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) were read in full. The accepted first-failure setup is used as in [the quotient-plane theorem](all-dimension-plane.md). The companion [volume reduction](odd-volume-reduction.md) works directly on the body exterior algebra in every dimension. Here the body is first contracted to its actual predecessor cohomology, so that the free scalar volume coefficient can be separated from every positive-exterior-degree source. No finite parameter computation is used.

## Concentrated body and exact transfer

Write

$$
q=2h+1,\qquad N=2p+q+1,\qquad
V=L\oplus W,\qquad \dim L=q,\quad\dim W=2p+1.
\tag{1}
$$

At a possible first generic RC failure in dimension $N$, every smaller dimension is concentrated. Choose a full generic body coefficient $c\in\Lambda^qW$ and put $H=H_c$. Its support satisfies

$$
\operatorname{supp}H\subseteq[p-h,p+h+1].
\tag{2}
$$

Choose a volume $\nu$ of $L$ and retain all independent components of the full coefficient:

$$
C=c+\sum_{r=1}^{q-1}C_r+f\nu,
\qquad C_r\in\Lambda^rL\otimes\Lambda^{q-r}W.
\tag{3}
$$

Fix a graded vector-space contraction $(I,P,s)$ of the actual body complex onto $H$, with $d_cs+sd_c=1-IP$ and $s^2=sI=Ps=0$. Extend it over $\Lambda L$ with the usual exterior signs. If $T_r$ denotes multiplication by $C_r$, including $T_q=f\nu\wedge-$, the transferred differential is the finite operator

$$
D=P T(1+sT)^{-1}I=\sum_{i=1}^qD_i,
\qquad T=\sum_{r=1}^qT_r,
\tag{4}
$$

where $D_i$ increases $L$-degree by $i$ and body degree by $q-i$. Explicitly,

$$
D_i=\sum_{k=1}^i(-1)^{k-1}
\sum_{r_1+\cdots+r_k=i\atop r_j\ge1}
P T_{r_1}sT_{r_2}s\cdots sT_{r_k}I.
\tag{5}
$$

The sum terminates because every perturbation increases $L$-degree. Formula (4) is a homotopy equivalence of the full complexes, including their incoming boundaries. In particular, $D_i$ depends only on $C_1,\ldots,C_i$, and its dependence on $C_i$ is exactly the literal induced multiplication $PT_iI$; every remaining summand uses lower components. A term containing $T_q$ and another perturbation has $L$-degree greater than $q$. Therefore

$$
D_q=f\nu\otimes\operatorname{id}_H+\widetilde D_q,
\tag{6}
$$

with $\widetilde D_q$ independent of $f$. The scalar is an actual independent coefficient of the original form.

## Complete bottom block

In total degree $p$, the transferred source is

$$
U\oplus S,\qquad U=H^p,\qquad
S=\bigoplus_{r=1}^h\Lambda^rL\otimes H^{p-r}.
\tag{7}
$$

There is no incoming transferred source in degree $p-q$, since $p-q<p-h$. The total-degree-$p+q$ target is

$$
T\oplus(\Lambda^qL\otimes U),\qquad
T=\bigoplus_{t=h}^{q-1}\Lambda^tL\otimes H^{p+q-t}.
\tag{8}
$$

Fixing $\nu$ identifies its last summand with $U$. All remaining body degrees lie outside (2). The full degree-$p$ differential consequently has the exact block form

$$
\boxed{
\mathcal A_f=
\begin{pmatrix}
B&M\\
f\operatorname{id}_U+K&R
\end{pmatrix}:
U\oplus S\longrightarrow T\oplus U.
}
\tag{9}
$$

Here the block from $S_r$ to $T_t$ is $D_{t-r}$, with $D_j=0$ for $j\le0$; $B$ uses the $D_t$ on $U$; $R$ uses $D_{q-r}$ on $S_r$; and $K$ is the top coefficient of $\widetilde D_q|_U$. These are the actual transferred maps (5), not independently chosen replacements. They give

$$
\boxed{H_C^p\simeq\ker\mathcal A_f.}
\tag{10}
$$

Since $1\le r\le h$ and $h\le t\le q-1$, every nonzero interior block has $t-r\le q-2$. Thus

$$
\boxed{M\text{ depends only on }c,C_1,\ldots,C_{q-2},}
\tag{11}
$$

and is independent of both $C_{q-1}$ and $f$. This does not discard those components from $B,K,R$.

## Uniform sufficient criterion

If $M:S\to T$ is injective for one concentrated $c$ and one choice of $C_1,\ldots,C_{q-2}$, then $\mathcal A_f$ is injective for generic $f$, for every fixed choice of $C_{q-1}$.

Indeed choose $\dim S$ rows of $M$ supporting a nonzero maximal minor, and include all $\dim U$ rows of the bottom block in (9). The resulting square minor of $\mathcal A_f$ has leading coefficient, as a polynomial in $f$, equal up to sign to that nonzero minor of $M$, multiplying $f^{\dim U}$. It therefore cannot vanish identically. When $U=0$, the assertion is simply injection of $M$.

This proves the first-failure criterion

$$
\boxed{
\ker M=0\text{ at one actual predecessor witness}
\quad\Longrightarrow\quad
\text{no generic first failure at }N=2p+q+1.
}
\tag{12}
$$

The rank witness gives a nonempty full-coefficient open where $H_C^p=0$. Intersect it with the inherited generic vanishings below $p$ and above its dual degree, which hold by the previous two-dimensional extension argument. This rules out the hypothesized first failure. The proof does not assert that every coefficient at the particular fixed-body witness already has all those other vanishings.

For $q=3$, one has $h=1$, $S=L\otimes H^{p-1}$, and the only nonzero block of $M$ is

$$
D_1:L\otimes H^{p-1}\longrightarrow\Lambda^2L\otimes H^{p+1}.
$$

Writing $C_1=\sum_i x_iB_i$, its kernel is exactly the three-direction relation $B_i a_j=B_j a_i$ from [the cubic plane criterion](all-dimension-plane.md). Thus (12) recovers that criterion. For larger $q$, it uses a $q$-dimensional added space and the scalar top component; it does not require the unproved injection of a degree-$(q-3)$ body multiplier needed by a direct extension of the three-dimensional plane argument.

## Exact correction when the interior kernel is nonzero

For generic $f$, the operator $fI_U+K$ is invertible. Eliminating the $U$ source in (9) gives

$$
\boxed{
H_C^p\simeq\ker\left[M-B(fI_U+K)^{-1}R:S\to T\right].
}
\tag{13}
$$

All source corrections remain inside this Schur complement. In particular, $\ker M\ne0$ is a necessary condition for a first failure but is not sufficient.

Putting $z=f^{-1}$, the exact formal expansion is

$$
M-zB(I_U+zK)^{-1}R
=M-\sum_{j\ge0}(-1)^jz^{j+1}BK^jR.
\tag{14}
$$

A formal persistent source $a(z)=\sum_{n\ge0}z^na_n$ must satisfy

$$
Ma_0=0,\qquad
Ma_n=\sum_{j=0}^{n-1}(-1)^jBK^jR\,a_{n-1-j}
\quad(n\ge1).
\tag{15}
$$

The first obstruction is therefore the actual normal

$$
\ker M\longrightarrow\operatorname{coker}M,
\qquad a\longmapsto[BRa].
\tag{16}
$$

If (16) is injective, the same leading-minor argument after cancelling a complementary full-rank block of $M$ proves generic injection in (13). At higher order, the repair vectors $a_1,a_2,\ldots$ in (15) cannot be omitted. Detection by the separate operators $BK^jR$ on one fixed $a_0$ does not itself establish generic injection.

## Highest coefficient visible to the interior map

The independent component

$$
\eta:=C_{q-2}\in\Lambda^{q-2}L\otimes\Lambda^2W
\tag{17}
$$

enters $M$ only through the block

$$
S_1=L\otimes H^{p-1}\longrightarrow
T_{q-1}=\Lambda^{q-1}L\otimes H^{p+1}.
\tag{18}
$$

To prove this, (5) shows that its only occurrence in $D_i$ for $i\le q-2$ is the literal term $PT_{q-2}I$ in $D_{q-2}$. A block of $M$ with $t-r=q-2$ and $1\le r$, $t\le q-1$ necessarily has $r=1,t=q-1$. Every correction containing $C_{q-2}$ and another positive component has order at least $q-1$ and is outside $M$.

Under $\Lambda^{q-1}L\simeq L^*\otimes\det L$, the map $x\mapsto\eta\wedge x$ is an alternating $q\times q$ matrix with entries in $\Lambda^2W$. Indeed its pairing on $x,y\in L$ is the coefficient of $\nu$ in $\eta\wedge x\wedge y$, which changes sign under exchanging $x,y$. Thus (18) is an arbitrary alternating coefficient matrix whose entries act by their actual quadratic multiplication

$$
H^{p-1}\xrightarrow{\ \beta\ }H^{p+1}.
\tag{19}
$$

The entries of that matrix are independent quadratic forms in the coefficient space; the resulting linear maps in (19) remain constrained by the same predecessor $c$.

There is no scalar odd-size determinant argument for injection. Conversely, the usual Pfaffian kernel identity supplies no compulsory source in (18): every maximal Pfaffian has body degree $q-1$, so its canonical image into $L\otimes H^{p-1}$ would start in $H^{p-q}$, which is zero by (2). This removes only that canonical source; noncanonical kernel classes and all lower-coefficient couplings remain possible.

## Remaining target

The new all-$q$ sufficient target is injection of the complete map $M$ in (9), including every term (5) of order at most $q-2$. A weaker route is injection of its actual normal (16), or control of the full repaired recurrence (15). None is proved uniformly here. The free scalar volume removes the unshifted source only through the exact Schur complement; it does not turn the remaining transferred coefficients into arbitrary matrices.
