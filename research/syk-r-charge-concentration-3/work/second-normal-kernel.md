# Peeling the complete second normal along graded strings

Date: 2026-10-28. Status: the string reduction, peeling theorem, and transfer formula below are proved from the saved actual symbol; uniform vanishing of the remaining transfer kernels is open. Independent review is pending.

This note continues [collision kernel closure](collision-kernel-closure.md). The latter retains the complete bare-source graph elimination, the first-normal parity constraints, every boundary target, and the exact middle/highest band operator $\Phi_q$. The present result makes that operator substantially smaller: on each pair of graded weighted-lowering strings, every coupled kernel is determined by at most four bottom coefficients, and throughout the interior by at most two. No physical exterior matrix is assembled.

The known jointly killed tensor module is exactly the total-height-zero/one part of this string decomposition. The height-two calculation below proves that it is strictly smaller than the actual second-normal kernel for every $q\ge5$. It produces explicit coupled kernels from the actual six-column symbol, without replacing that symbol by a generic matrix. Higher-height kernels remain governed by the explicit two-dimensional transfer system below.

## Graded interval

For the fixed actual generic C and D directions, decompose the graded primitive spaces into graded Jordan strings for $F_C=f_v$ and $F_D=f_w$. Write one pair of intervals as

$$
I_C=[\ell_C,u_C],\qquad I_D=[\ell_D,u_D].
$$

Choose string bases $e_r,f_t$ with $F_Ce_r=e_{r-1}$ and $F_Df_t=f_{t-1}$ whenever the lower degree remains in its interval, and zero otherwise. The source of total primitive degree q has the common string height

$$
h=q-\ell_C-\ell_D.
\tag{1}
$$

Its C-index interval is

$$
L=\max(\ell_C,q-u_D),\qquad
U=\min(u_C,q-\ell_D).
\tag{2}
$$

The target of total primitive degree $q-2$ has C indices

$$
L'=\max(\ell_C,q-2-u_D),\qquad
U'=\min(u_C,q-2-\ell_D).
\tag{3}
$$

All scalar string factors in a nonzero quadratic contraction are one in this normalization. The actual first-normal source constraints remain imposed at the parity boundary; they only replace an available two-copy or one-copy source by its indicated subspace.

At target C index r, put

$$
a_r=q-2r,\qquad b_r=4+2r,
\quad a_r+b_r=q+4.
$$

Let $C_{q,a},M_{q,a},D_{q,a}$ denote the actual C², CD, and D² scalar column matrices after the old-image quotient, in the source normalization of [the full interior symbol](interior-mixed-symbol.md). Then the exact band equation on this pair is

$$
\boxed{D_{q,a_r}x_r+M_{q,a_r}x_{r+1}+C_{q,a_r}x_{r+2}=0.}
\tag{4}
$$

The vector $x_i$ consists of the available middle/highest coefficients at degree i. Missing source copies and indices outside (2) are zero. The scalar boundary maps at $a=0,1,2,3,4$ retain their actual source counts and are not replaced by nonexistent interior columns.

## What the tensor submodule means on a pair

For a source monomial $e_i\otimes f_{q-i}$, let

$$
u=i-\ell_C,\qquad v=q-i-\ell_D,\qquad u+v=h.
$$

It is jointly killed by $F_C^2,F_CF_D,F_D^2$ precisely when $u+v\le1$. The quadratic images of different bigrades do not cancel in the definition of the joint kernel: each of the three contractions maps a given source bigrade into its unique target bigrade.

Consequently the jointly killed tensor module, taken inside the actual first-normal source, is the entire available source when $h=0$ or $h=1$, and is zero when $h\ge2$. Its interior restriction is exactly the module in [quadratic collision kernel](quadratic-collision-kernel.md). The phrase “available source” includes the imposed parity constraints, so it does not reintroduce a boundary source removed by the first normal. Equation (4) can still have coupled cancellations at height at least two.

## Peeling theorem

**Theorem.** On any fixed pair of strings, a nonzero kernel of the actual band operator has a nonzero coefficient at C degree $\ell_C$ or $\ell_C+1$. In particular, if $L\ge\ell_C+2$, the band is injective.

**Proof.** Let m be the least C index with $x_m\ne0$. If $m\ge\ell_C+2$, the target row $r=m-2$ exists: its C string degree is in the interval, and its D degree equals the source D degree. In that row every earlier source coefficient is zero, so (4) reduces to

$$
C_{q,a_{m-2}}x_m=0.
$$

The actual C² scalar map is injective on the available middle/highest copies. When both copies exist this is the proved invertible two-copy coordinate matrix in [highest mixed second](highest-mixed-second.md). At the even C-top boundary only the middle copy exists, and its nonzero scalar is the established single-column calculation. Restricting either map by a first-normal condition preserves injectivity. Thus $x_m=0$, a contradiction. $\square$

It follows that restriction to the first two C levels is injective on the band kernel. Its dimension is therefore at most four, including all non-factor original tensors after multiplication by the corresponding string multiplicities.

There is a stronger interior statement.

**Theorem.** Suppose $h\ge2$ and $q-2\ell_C\ge5$. Then restriction to the C-bottom coefficient $x_{\ell_C}$ is injective on the band kernel. In particular the kernel has dimension at most two, and if $L>\ell_C$ it is zero.

**Proof.** Assume the C-bottom coefficient is zero. The preceding theorem leaves only the possibility of a first nonzero coefficient at $\ell_C+1$. The row $r=\ell_C$ then contains only

$$
M_{q,q-2\ell_C}x_{\ell_C+1}
+C_{q,q-2\ell_C}x_{\ell_C+2}.
$$

The mixed contraction on the first term is nonzero because its C distance from the bottom is one and its D distance is $h-1\ge1$. The C² contraction on the second term is likewise present whenever that source exists. The actual C² and CD columns are jointly independent by the uniform four-column determinant, including its asymmetric $b\ge3$ extension. A missing string endpoint or source copy only removes columns from this independent set. Therefore both coefficients vanish. The earlier peeling argument now removes every later coefficient. $\square$

The remaining small-capacity case $q-2\ell_C\le4$ is confined to a C interval of length at most three. It must use the explicit clipped boundary maps; no interior determinant is specialized across a missing highest source.

## Two-dimensional transfer

Suppose the source contains its C-bottom degree, so $L=\ell_C$, and write

$$
a=q-2\ell_C,\qquad b=4+2\ell_C.
$$

Whenever the target capacity is at least five, the four-column matrix $(M_{q,a}\ C_{q,a})$ is invertible. Define the two actual transfer matrices by

$$
\boxed{
\begin{pmatrix}P_{q,a}\\Q_{q,a}\end{pmatrix}
=-(M_{q,a}\ C_{q,a})^{-1}D_{q,a}.}
\tag{5}
$$

They use the saved common-coefficient symbol, not a generic band matrix. On an interior target row, (4) is exactly

$$
x_{r+1}=P_{q,a_r}x_r,\qquad
x_{r+2}=Q_{q,a_r}x_r.
\tag{6}
$$

Combining two adjacent rows yields

$$
\boxed{
E_{q,a}x_r=0,\qquad
E_{q,a}=Q_{q,a}-P_{q,a-2}P_{q,a}.}
\tag{7}
$$

The second row additionally fixes $x_{r+3}=Q_{q,a-2}P_{q,a}x_r$. Thus the actual eight-by-eight transfer on four successive two-copy sources is invertible exactly when $E_{q,a}$ is invertible. Explicitly that transfer is

$$
\begin{pmatrix}
D_{q,a}&M_{q,a}&C_{q,a}&0\\
0&D_{q,a-2}&M_{q,a-2}&C_{q,a-2}
\end{pmatrix}.
\tag{8}
$$

The equivalence follows by using the first row's proved $(M\ C)$ inverse and then the corresponding inverse in the next row. It does not require either P or D to be invertible.

For a longer interval define

$$
T_0=I,\qquad
T_k=P_{q,a-2(k-1)}\cdots P_{q,a-2}P_{q,a}.
$$

Every full interior row imposes

$$
\boxed{E_{q,a-2k}T_kx_{\ell_C}=0.}
\tag{9}
$$

In addition, $T_kx_{\ell_C}$ must obey the actual source-copy condition at that degree and vanish when it is outside the string interval. The last clipped rows at capacity below five are imposed directly using (4). These are exact finite-dimensional conditions on at most two initial coefficients, independent of the exponential dimensions of the original primitive spaces.

## Height two gives additional actual kernel

The following complete height-two calculation is more decisive than generic invertibility of a long transfer: some extra coupled kernels are unavoidable.

If $h=2$ and both strings have length at least three, the three source positions are

$$
(\ell_C,\ell_D+2),\quad
(\ell_C+1,\ell_D+1),\quad
(\ell_C+2,\ell_D),
$$

while the only target position is $(\ell_C,\ell_D)$. Thus there is exactly one target row of (4). Whenever all three source positions have both copies and $a=q-2\ell_C\ge5$, the actual map is the saved four-by-six symbol and has rank four. Its kernel has dimension exactly two. The jointly killed module is zero because $h=2$.

Its complete kernel is explicit. With the normalization (5), any two-component vector u gives

$$
\boxed{x_{\ell_C}=u,\qquad
x_{\ell_C+1}=P_{q,a}u,\qquad
x_{\ell_C+2}=Q_{q,a}u.}
\tag{10}
$$

There is no second target row imposing (7), because the target height is zero. Consequently a proposed proof that every height-at-least-two block is injective is false, even though a generic two-row transfer can be invertible.

### C bottom zero

For every $q\ge5$, the C primitive module has exactly one string $[0,\lfloor q/2\rfloor]$. Indeed the inherited weighted-power theorem gives rank one for $F_C^{\lfloor q/2\rfloor}:P_{\lfloor q/2\rfloor}\to P_0$.

Take a D string $[q-2,q]$. Its multiplicity is

$$
\boxed{2^{q-1}-1.}
\tag{11}
$$

To see this, count its top-degree vectors by

$$
\dim\ker(F_D^3|P_q)-\dim\ker(F_D^2|P_q).
$$

The confined walks have endpoint zero and ceilings two and one, respectively. Their counts are $2^{q-1}$ and one. Since q is the largest D primitive degree, these are exactly the strings with bottom $q-2$ and top q.

The source has five columns: the middle-only copy at $i=0$, followed by the middle/highest copies at $i=1,2$. Its only target has capacities $(a,b)=(q,4)$. The asymmetric C²/CD determinant proves rank four, hence a one-dimensional coupled kernel. No first-normal constraint removes a column: the only possible odd boundary coincidence is $q=5,i=2$, where the D vector is at its string bottom and is killed by $F_D$.

Therefore the actual middle/highest second kernel contains at least $2^{q-1}-1$ independent directions outside the jointly killed tensor module for every $q\ge5$.

This family has an explicit same-weight source graph, without choosing an unspecified Jordan basis. Put $s=\lfloor q/2\rfloor$, pair $2s$ C sites, and define

$$
e_s=\frac{\prod_{r=1}^s(z_{a_r}-z_{b_r})}
{s!\prod_{r=1}^s(v_{a_r}-v_{b_r})},\qquad
e_k=F_C^{s-k}e_s.
$$

Disjoint-support deletion gives $f_Ce_k=0$, $F_Ce_k=e_{k-1}$, and $e_0=1$. Let $\mathbf p(q)$ and $\mathbf q(q)$ be the first columns of $P_{q,q}$ and $Q_{q,q}$ in (5). For every $z\in\ker(F_D^3|P_q(T_D))$, put

$$
\boxed{
\Gamma_q(z):\quad
x_0=z\text{ in the middle copy},\qquad
x_1=\mathbf p(q)\,(e_1\otimes F_Dz),\qquad
x_2=\mathbf q(q)\,(e_2\otimes F_D^2z).}
\tag{11a}
$$

The four-column inverse is valid at $(a,b)=(q,4)$ by the asymmetric theorem. The r=0 row cancels by its defining equation. Every later row contains $F_D^3z$ or a C lowering beyond the degree of $e_1$ or $e_2$, and is zero. Thus (11a) is an actual leading second-normal kernel graph. Moreover

$$
\boxed{\Gamma_q^{-1}(\mathcal J_{\rm mh})
=\ker(F_D^2|P_q(T_D)).}
\tag{11b}
$$

The reverse inclusion follows from the quadratic contractions; the forward implication follows already from its middle-only i=0 component. Hence (11a) realizes the full quotient in (11) faithfully. It does not assert an all-order kernel field: ordinary first and second old-image source corrections must still be attached before its next obstruction is computed.

### C bottom one

For every $q\ge7$, the number of C strings with bottom one and length at least three is

$$
\operatorname{rank}(F_C^2:P_3\to P_1)
-\operatorname{rank}(F_C^3:P_3\to P_0)
=(q-1)-1=q-2.
\tag{12}
$$

Both surjections are in the inherited uniform weighted-power range. The number of D strings with bottom $q-3$ and length at least three is

$$
\operatorname{rank}(F_D^2:P_{q-1}\to P_{q-3})
-\operatorname{rank}(F_D^3:P_{q-1}\to P_{q-4}).
$$

The exact walk formula turns this difference into the number of length-$2q$ walks from zero to two of ceiling four minus the corresponding ceiling-three count. The two-step transition matrices on even heights are respectively

$$
\begin{pmatrix}1&1&0\\1&2&1\\0&1&1\end{pmatrix},
\qquad
\begin{pmatrix}1&1\\1&2\end{pmatrix}.
$$

Their relevant entries are $3^{q-1}$ and the Fibonacci number $\mathrm F_{2q}$. Consequently the exact D multiplicity is

$$
\boxed{3^{q-1}-\mathrm F_{2q}>0.}
\tag{13}
$$

Positivity for $q\ge3$ follows from
$\mathrm F_{2q+2}=3\mathrm F_{2q}-\mathrm F_{2q-2}$ and the scalar initial condition at $q=2$.

Each such pair of strings has total source height two and all six source copies at $i=1,2,3$. Its only target has capacities $(q-2,6)$, so the actual symbol has rank four and kernel dimension two by (10). At $q=7$, the source $i=3$ is the odd boundary, but its D vector lies at its string bottom; both copies satisfy the first-normal condition. For larger q all three sources are nonboundary.

### Combined conclusion

The two families have different C-string labels, so their coupled kernels are in direct sum. They also meet the jointly killed tensor module trivially, because that module has string height at most one. If $\mathcal J_{\rm mh}$ denotes that module inside the actual first-normal middle/highest source and $\Phi_q$ is the complete band after the bare graph elimination, then

$$
\boxed{
\dim(\ker\Phi_q/\mathcal J_{\rm mh})\ge2^{q-1}-1
\qquad(q\ge5),}
\tag{14}
$$

and

$$
\boxed{
\dim(\ker\Phi_q/\mathcal J_{\rm mh})
\ge(2^{q-1}-1)+2(q-2)(3^{q-1}-\mathrm F_{2q})
\qquad(q\ge7).}
\tag{15}
$$

All multiplicities use one common pair of generic directions. Equation (10), or its middle-only first-coordinate restriction in the bottom-zero family, supplies the actual source graphs. This proves that propagating higher moments only on the previously known tensor submodule cannot close the complete remaining kernel.

## Exact right boundary conditions

The clipped right rows give additional complete source conditions, not merely lower rank bounds.

### Odd q

Let $q=2s+1\ge5$. Write the first-normal boundary source as

$$
x_s=(v,-\mu(q)v/\nu(q)+k),\qquad F_Dk=0,
\tag{16}
$$

using the established middle/highest normalization. The extreme target has C capacity one and D capacity $q+3$. Its old source has only the lowest even column, whose two odd rows are zero. On the graph parameter v, the last odd row of the corrected D² coefficient, after removing the common nonzero $g_0$, is

$$
\boxed{
\frac{q^2(103q^5+242q^4+160q^3-7q^2-50q-16)}
{96(q+1)(q+2)(q+3)(2q+1)}\,
(1\otimes F_D^2)v.}
\tag{17}
$$

Its scalar is positive for $q\ge5$: the three negative terms in the numerator are at most $73q^3$ for $q\ge1$, while its positive terms are at least $505q^3$. The highest-only source k is killed here by $F_D^2k=0$. No C² or CD source can reach this extreme pair. Hence the capacity-one row is zero exactly when

$$
(1\otimes F_D^2)v=0.
\tag{18}
$$

Formula (17) uses the actual first-D source correction saved in [the odd mixed calculation](odd-mixed-second.md), followed by $\mathfrak A_{DD}x+\mathfrak A_Dx_D$. It does not test the uncorrected multiplier. The old odd rows being zero makes this an intrinsic old-cokernel coordinate without an extra inverse.

Next, the capacity-three target has exactly the two incoming D² lines from source index $s-1$ and the CD line from (16). The [completed odd mixed quotient](odd-mixed-second.md) kills those two D² lines and is nonzero on the graph, with field factor $F_C\otimes F_D$. Therefore its vanishing forces

$$
(F_C\otimes F_D)v=0.
\tag{19}
$$

Once (19) holds, the whole CD contribution vanishes, and independence of the two D² string columns forces

$$
(1\otimes F_D^2)x_{s-1,\mathrm m}
=(1\otimes F_D^2)x_{s-1,\mathrm h}=0.
\tag{20}
$$

Conversely, (18)–(20), together with $F_Dk=0$, kill both extreme target rows. Thus they are an exact description of those boundary equations within the full first-normal source.

In a single interval pair, the top graph is consequently removed at D distance at least two. At D distance one, (19) also removes it unless the C distance is zero. At D distance zero, the contraction conditions leave both available top copies. These rules account for the clipped parity source without replacing it by a two-copy interior block.

### Even q

Let $q=2s\ge4$. The first normal already imposes $F_Dx_s=0$ on the middle-only top source. The capacity-zero target is therefore zero at second order. At capacity two the CD contribution of this source is zero as well. The two D² columns from source index $s-1$ are the independent columns of [the complete boundary quotient](mixed-second-quotient.md). Consequently the extreme second-normal equations are equivalent to

$$
\boxed{
F_Dx_s=0,\qquad
F_D^2x_{s-1,\mathrm m}=F_D^2x_{s-1,\mathrm h}=0.}
\tag{21}
$$

All tensor identity factors are understood in (20)–(21). These necessary and sufficient boundary-row conditions are imposed before the remaining lower-index bands are solved.

## Higher transfer boundary

The exact symbolic calculation of (5)–(7), preserved in [the transfer record](second-normal-transfer.json) with [its generator](second-normal-transfer.py), has completed over $\mathbb Q(q,a)$ using the saved six-column matrix. For $a\ge7$, $q-a\ge1$, its determinant is a nonzero rational prefactor times a capacity polynomial $P_E(q,a)$ of degree eleven. Every prefactor and denominator is nonzero in this domain. The polynomial's leading coefficient is

$$
\boxed{[a^{11}]P_E(q,a)
=2(q-2)^4(q+1)^3(q+2)^3(2q+1)(4q+1)^2>0.}
\tag{22}
$$

Consequently, for each fixed admissible q, at most eleven capacities can fail the two-row certificate. A height-at-least-three interval pair with $L=\ell_C$, at least two C levels, and initial capacity $a\ge7$ is therefore injective unless $P_E(q,a)=0$. This statement is independent of how long either string continues: the first two target rows already impose (7).

The remaining short-string blocks at height at least two are explicit as well. When the C interval has one or two levels and $L=\ell_C$, the first target equation uses respectively D² alone or the D²/CD columns. Away from the at-most-nine exceptional capacities of the inherited D-side certificate, these available columns are independent. For height two and three C levels, the exact two-dimensional kernel (10) remains, regardless of the two-row determinant. Capacities below seven retain the clipped boundary conditions (16)–(21) rather than an unavailable two-row inverse.

Thus the structural classification is uniform: the height-zero/one tensor part, explicit height-two coupled graphs, short D-side blocks, and a two-initial-coefficient recurrence confined to a bounded exceptional set of C-bottom capacities. Uniform nonvanishing at every exceptional integer capacity is not claimed.

The completed processes were recovered after the model-capacity interruption; no physical instance was recomputed. The new odd-boundary coefficient is separately preserved in [the boundary record](second-normal-boundary.json) and [its generator](second-normal-boundary.py). The record does not turn a nonzero rational determinant into a universal all-capacity conclusion.

The remaining obligations are concrete:

* Establish a uniform nonvanishing or an exact common-kernel theorem for the matrices in (9), allowing exceptional individual two-row transfers.
* Impose the finite collection of clipped parity/end rows, including the extreme odd graph and the missing highest copies.
* Classify the remaining height-at-least-three interval types. The height-two families already prove strict enlargement beyond the known tensor module, so closure must propagate their coupled source graphs as well.

These statements concern the second-normal kernel. Even complete closure here would still require the remaining higher normal recursion and the full RC implications recorded by the research lead.
