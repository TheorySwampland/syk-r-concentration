# The bottom-zero coupled family survives the complete third normal

Date: 2026-10-28. Status: the whole-family third repair below is proved from the saved scalar inverse and the operator-support argument; independent review pending.

For every $q\ge5$, the exponential bottom-zero coupled family in [full collision kernel reduction](collision-kernel-closure.md) lies in the kernel of the complete third normal. Every one of its leading classes admits an actual source jet through order three. The proof removes all surviving third rows simultaneously and uses independent explicit field preimages; it does not impose the already-obstructed single-chain ansatz.

This is a structural closure step for an entire additional kernel family, not a new rank gain. No all-order kernel or RC conclusion is claimed.

## Coupled leading source

Use the actual augmented mixed family with $|C|=q$, $|D|=2q$ and centered directions v,w. Write $F_C=f_v$, $F_D=f_w$, $M_C=f_{v^2}$, $M_D=f_{w^2}$.

Choose the C string beginning in degree zero and normalize its first three vectors by

$$
c_0=1,\qquad F_Cc_1=c_0,\qquad F_Cc_2=c_1.
\tag{1}
$$

Let $z\in P_q(T_D)\cap\ker F_D^3$, and put

$$
d_2=z,\qquad d_1=F_Dz,\qquad d_0=F_D^2z.
\tag{2}
$$

The actual second-normal graph $\Gamma_q(z)$ has a free middle coordinate on $c_0d_2$ and four coordinates on the middle/highest copies of $c_1d_1$ and $c_2d_0$. These four coordinates are fixed by the actual C²/CD inverse at target capacities $(q,4)$. The complete construction and its first-normal admissibility are proved in the linked kernel reduction.

The leading graph is nonzero modulo the jointly killed tensor module precisely on the quotient represented by the exact D interval $[q-2,q]$. That family has dimension $2^{q-1}-1$. The present statement is linear in z and includes every such coupled class.

At the base, choose old-image inverses that preserve the separate C/D primitive indices and add no unnecessary old-kernel component. All their scalar string entries depend only on q. This is the same equivariant choice used in the saved normal calculations.

## The D-bottom moment identity

Let $L_D$ be the ordinary D raising operator and

$$
H_w=\sum_{a\in D}w_a(1-2z_af_a).
$$

The all-power image theorem in [shared moment repair](shared-moment-repair-chain.md) gives

$$
\boxed{M_Dd_0=M_DF_D^2z=0.}
\tag{3}
$$

This also follows without the geometric input. On $P_q(T_{2q})$, the primitive weighted Euler operator is zero: $H_w=-L_DF_D$. Its third-power commutator, applied to $F_D^3z=0$, gives (3).

Three D fields will contain every surviving third coefficient:

$$
\mathcal S(z)=\operatorname{span}\{d_0,\ M_Dd_1,\ H_wd_0\}
\subset P_{q-2}(T_D).
\tag{4}
$$

All are ordinary primitive and killed by $F_D$. For the third field, use

$$
[f_D,H_w]=-2F_D,\qquad [F_D,H_w]=-2M_D
$$

together with $F_Dd_0=M_Dd_0=0$.

They also all have primitive $F_D$ preimages killed by $F_D^2$:

$$
\begin{array}{c|c}
\text{Target field}&\text{Primitive preimage}\\ \hline
d_0&d_1\\[2pt]
M_Dd_1&M_Dz\\[2pt]
H_wd_0&\dfrac23\widehat H_{q-1}d_1+\dfrac43M_Dz.
\end{array}
\tag{5}
$$

Indeed $F_D^2M_Dz=M_Dd_0=0$, and the degree-$(q-1)$ primitive identity gives

$$
F_D\widehat H_{q-1}d_1
=\frac32H_wd_0-2M_Dd_1.
\tag{6}
$$

This proves every assertion in (5) using the same actual w.

## A bounded-weight operator lemma

The following normal-ordering observation controls the full coefficient, including all old-image source lifts.

On the D block use the operators

$$
Z_a=\sum w_i^a z_i,\quad
F_a=\sum w_i^a f_i,\quad
H_a=\sum w_i^a(1-2z_if_i).
$$

Assign parameter weight a to each of them and exterior-degree shifts $+1,-1,0$, respectively. The ordinary operators $L_D=Z_0$ and $f_D=F_0$ have weight zero. Their exact commutators are

$$
[F_a,Z_b]=H_{a+b},\quad
[F_a,H_b]=-2F_{a+b},\quad
[H_a,Z_b]=-2Z_{a+b}.
\tag{7}
$$

Primitive projectors and normalized unweighted string lifts use only weight-zero operators and scalar degree factors. The actual coefficient derivatives are formed from the weighted multiplication operators and these projectors. Old-image inverses are scalar on each fixed primitive field. Consequently a field occurring after the old-image corrections is still a sum of words in (7), with the same total parameter-weight bound.

Consider a word acting on the ordinary primitive z, then projected to primitive degree $q-m$, and suppose its D parameter weight is at most $m+1$. Move ordinary $f_D$ to the right and $L_D$ to the left by (7). The former kills z, and the latter is removed by the final primitive projection. A remaining positive-index Z would require at least $m+1$ positive-index F factors to achieve degree shift $-m$, giving weight at least $m+2$. It is therefore absent. At most one positive-index H factor can remain. Up to scalar degree factors, the only possibilities are

$$
\boxed{F_D^mz,\qquad F_D^{m-1}M_Dz,\qquad
H_wF_D^mz.}
\tag{8}
$$

A scalar first moment times $F_D^mz$ is zero because w is centered. Higher scalar moments exceed the weight bound. Reordering H and F introduces only the second term of (8). This proves the lemma without treating Boolean deletion as a product derivation.

## Support of the complete third coefficient

The old middle/highest sources have total primitive index q. A third coefficient can lower that total by at most three. At total index $q-3$, all three steps must be primary lowerings. Every source field in (1)–(2) has total primary height two, so such a contraction is zero: if the C factor survives a C lowering of order a, the D factor receives at least three F lowerings on z.

At total index $q-2$, a three-step path cannot raise either primitive index: one raising step would require three lowering steps in addition. Hence a target C index r can only come from an initial C index $l\in\{0,1,2\}$ with $r\le l$. The D target degree is $q-2-r$, so its net lowering from z is $m=r+2$.

The initial D field is $F_D^lz$, and reaching C index r requires at least $l-r$ C variations. Thus the total D parameter weight, including those l initial F factors, is at most

$$
l+3-(l-r)=r+3=m+1.
$$

The bounded-weight lemma applies to the complete corrected coefficient. For $r\ge1$, all three fields in (8) vanish: $F_D^{r+2}z=0$, and

$$
F_D^{r+1}M_Dz=M_DF_D^{r+1}z=0
$$

by $F_D^3z=0$ or (3). Therefore the only surviving total-index-$(q-2)$ target is

$$
(0,q-2),
$$

and its D field belongs to (4). Its C factor is constant. This remains true for all contributions of the first and second old-image lifts, because their indices and parameter weights were retained in (7)–(8).

The remaining possible parity target at total index $q-1$ causes no omitted obstruction. In odd q its old cokernel is already removed by the full first normal. In even q, the distance from the three initial indices to that parity pair exceeds three unless the C index rises by one from the last source position while the D index drops by two. That only possible edge has the factor $F_D^2d_0=0$. The corresponding second-order parity output is inaccessible or has the factor $M_Dd_0=0$, so the first two lifts can be chosen through the old image without introducing an extra boundary source. All total-index-q targets are already in the old image.

Thus the complete third obstruction is supported only in the four-dimensional scalar old cokernel at capacities $(q,4),$ tensored with $\mathcal S(z)$.

## Global second-normal repair

For $q\ge5$, the actual four C²/CD columns at capacities $(q,4)$ are invertible by the asymmetric extension in [the interior symbol theorem](interior-mixed-symbol.md). For any field $a\in\mathcal S(z)$, choose the primitive preimage $b$ in (5), so

$$
F_Db=a,\qquad F_D^2b=0,\qquad F_Da=0.
$$

The two C² sources $c_2\otimes a$ and the two CD sources $c_1\otimes b$ produce a prescribed arbitrary four-coordinate string vector on $c_0\otimes a$. Their collateral outputs vanish:

* C² sources have $F_Da=0$, so neither their CD nor D² row survives.
* CD sources have $F_C^2c_1=0$ and $F_D^2b=0$, so only their required CD row survives.

Every such source also satisfies the full first-normal condition. At the only possible odd boundary among these source indices, its D field is in $\ker F_D$; all other indices are nonboundary. Hence these are genuine second-normal image columns, not freely selected target equations.

Apply this inverse separately to the three fields in (4). It cancels the entire third old-cokernel vector and introduces no component in another target pair. Any remaining old-image term is removed by the ordinary old source inverse. Any first-normal image in an odd parity target is removed at the corresponding jet order and cannot change the total-index-$(q-2)$ calculation.

Therefore

$$
\boxed{N_3\Gamma_q(z)=0\quad\text{for every }z\in P_q(T_{2q})\cap\ker F_D^3,\ q\ge5.}
\tag{9}
$$

Equivalently, every leading graph has an actual source jet

$$
x(t)=\Gamma_q(z)+t x_1+t^2x_2+t^3x_3,
\qquad \mathfrak A(t)x(t)=O(t^4),
\tag{10}
$$

for the same simultaneous C/D direction. The repairs are linear in z and rational on the fixed direction open. No common D chain is imposed across different source copies.

## A finite intrinsic target for the entire coupled family

The coupled parameter module itself has a short exact shared-moment filtration. This supplies a concrete target for an actual intertwining, although it does not assert that the collision normals realize that filtration.

Write $F_a=f_{w^a}$ and $K^{(h)}_j=\bigcap_{a=0}^{h-1}\ker F_a\cap(T_{2q})_j$. The exact all-power image theorem gives the canonical isomorphism

$$
\boxed{
\frac{P_q\cap\ker F_1^3}{P_q\cap\ker F_1^2}
\ \xrightarrow[\quad F_1^2\quad]{\ \sim\ }\ K^{(3)}_{q-2}.}
\tag{11}
$$

Indeed $F_1^2P_q\cap\ker F_1$ is precisely $\ker F_2$ inside $K^{(2)}_{q-2}$, and any preimage of such a bottom automatically lies in $\ker F_1^3$. Thus the graph quotient is represented without a chosen upward chain by its bottom $d_0$.

A general dimension consequence of the saved all-moment recurrence is useful here. For integers $j\ge1$, $c\ge3$, and $N=2j+c$, one has, at every distinct weight vector,

$$
\boxed{
\dim K^{(c+2)}_j=0,\qquad
\dim K^{(c+1)}_j=1,\qquad
\dim K^{(c)}_j=j+1.}
\tag{12}
$$

To prove this, use the exact recurrence in [shared moment repair](shared-moment-repair-chain.md), with

$$
\epsilon_{h,j,\ell}
=\max\left\{0,1+\left\lfloor
\frac{c-(h-1)\ell}{h}\right\rfloor\right\}.
$$

For $h\ge c+2$ every exponent is zero, so the recurrence gives $H_h(j)=H_{h+1}(j)$; descending from $H_N(j)=0$ proves the first identity. For $h=c+1$, the only nonzero exponent is $\epsilon_{h,j,1}=1$. Rank-nullity therefore gives

$$
H_{c+1}(j)=H_{c+3}(j-1).
$$

The right side has the same form with $(j,c)$ replaced by $(j-1,c+2)$. The degree-one value is $H_{N-1}(1)=1$ by Vandermonde rank. This proves the second identity. For $h=c$, the condition $c\ge3$ again leaves only $\epsilon_{h,j,1}=1$, and the recurrence becomes

$$
H_c(j)=1+H_{c+2}(j-1).
$$

Induction, starting from $H_{N-2}(1)=2$, proves the third identity. The restriction $c\ge3$ is essential to this last simplification; it is not an assertion about the smaller-capacity cases.

Apply (12) with $j=q-2$ and $c=4$. Together with the already-proved dimension in (11), this gives

$$
\boxed{
\begin{array}{c|cccc}
\text{Space}&K^{(3)}_{q-2}&K^{(4)}_{q-2}&K^{(5)}_{q-2}&K^{(6)}_{q-2}\\ \hline
\text{Dimension}&2^{q-1}-1&q-1&1&0.
\end{array}}
\tag{13}
$$

Consequently the three successive intrinsic tests $F_3,F_4,F_5$, each restricted to the kernel of the preceding tests, have exact ranks

$$
\boxed{2^{q-1}-q,\qquad q-2,\qquad1.}
\tag{14}
$$

These are tests on the whole exponential coupled parameter module, not just one chosen D string. They retain one actual distinct weight vector throughout.

### Explicit final residual space

The last two spaces in (13) have elementary generators. Put $j=q-2$, $P_w(t)=\prod_{i=1}^{2q}(t-w_i)$, and

$$
u_b=\sum_{i=1}^{2q}\frac{w_i^b}{P_w'(w_i)}z_i.
$$

For $K^{(4)}_j$, use $u_0,\ldots,u_{2j-1}$ and the $j\times(j+1)$ Hankel matrix

$$
\mathcal H_j=(u_{a+b})_{0\le a\le j-1,\ 0\le b\le j}.
$$

Its $j+1$ maximal minors are a basis of $K^{(4)}_j$. Each is annihilated by $F_0,\ldots,F_3$, because those moments annihilate every coordinate $u_b$ in the displayed range. It is squarefree in every $z_i$: changing one $z_i$ changes the Hankel matrix by rank one, so every maximal determinant is affine in that variable. The minors are nonzero and independent because their weighted $u$ degrees are the distinct integers $j^2-k$, where k is the omitted column. Equation (12) then proves that they exhaust the space.

Since $F_4=\partial/\partial u_{2j-1}$ on these coordinates, its kernel is the minor omitting the last column:

$$
\boxed{\mathcal D_j=\det(u_{a+b})_{0\le a,b\le j-1},
\qquad K^{(5)}_j=\mathbb C\mathcal D_j.}
\tag{15}
$$

For the other j maximal minors, the derivatives are the j maximal minors of the $(j-1)\times j$ Hankel matrix with columns $0,\ldots,j-1$. They are nonzero and independent by the same distinct weighted degrees. This directly verifies the second rank in (14).

Finally $F_5$ is $\partial/\partial u_{2j-2}$ on the coordinates occurring in $\mathcal D_j$. That coordinate occurs only in its last diagonal entry, so

$$
\boxed{F_5\mathcal D_j=\mathcal D_{j-1}\ne0.}
\tag{16}
$$

This gives an explicit final residual generator and an explicit detecting intrinsic moment. It supplies no identification of $F_5$ with a surviving actual collision quotient row.

## All-order boundary

The proof uses a special degree-weight inequality at third order. At higher order the normal-ordered field space can contain $F_DF_{w^3}z$ and other words not forced into the span (4). For example, $F_{w^3}d_0$ is still killed by $M_D$ and hence has a primitive third-power preimage from the same top degree by the all-power repair theorem. That field-level fact does not cancel its several coupled string rows automatically.

Equation (10) is therefore a base case for a possible generating-function or invariant source-image construction. A full closure must give an actual simultaneous intertwining for every row, or an equivalent finite invariant-subspace certificate from [normal recursion termination](normal-recursion-termination.md). Repeating individual intrinsic moment tests is insufficient, and no exact rational kernel is asserted by (9)–(10).

Equations (11)–(16) sharpen the target for that missing compatibility: on this entire coupled family it is enough to realize the three successive intrinsic quotients with tests $F_3,F_4,F_5$, including the actual source repairs and all other row components. Their number is fixed, but the collision orders at which they might occur are not bounded here. The determinant valuation obstruction in the linked termination note forbids replacing this distinction by a universal fixed-order closure claim.

No finite model instance or numerical rank certificate was used. The proof consists of the fixed actual scalar inverse, the current-operator commutators (7), support, and the explicit same-weight preimages (5).
