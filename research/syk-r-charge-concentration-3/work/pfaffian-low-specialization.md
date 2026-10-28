# Low cohomology of the actual Pfaffian form

Date: 2026-10-28. Status: the degree-zero-through-two vanishing and the dimensions of the natural degree-q and degree-$(q+1)$ class spaces below have complete proofs. Exhaustiveness in those two degrees, and vanishing in every degree below q, remain open. No flat base change is assumed.

The unit [entry](../ENTRY.md) was reread in full. The coefficient in this note is $\Psi(\beta)$ alone, with $\eta=0$, on $U\oplus W$, where $\dim U=q=2h+1$ and $\dim W=2q+3$. The entries $\beta_{ij}$ are arbitrary actual two-forms on W. All Pfaffian components remain present, and no finite parameter rank calculation is used.

## The natural class space

Write

$$
P_k=\frac{1}{k!}\Omega^k\omega_U,
\qquad\Psi=\sum_{k=0}^hP_k.
$$

The actual polynomial identities $P_kP_l=0$ are proved in [the family constraint note](pfaffian-family-obstruction.md). Hence every $P_k$ is a degree-q cycle and every $P_kv$ is a degree-$(q+1)$ cycle.

Generically the $P_k$ are nonzero, and their U degrees are distinct. The only incoming degree-q line is $\mathbb C\Psi$. Thus they give exactly h independent classes in their natural span:

$$
\dim\left(\sum_k\mathbb CP_k\big/\mathbb C\Psi\right)=h.
\tag{1}
$$

Put $n=\dim W=2q+3$. On a nonempty generic open, $P_k:V\to\Lambda^{q+1}V$ is injective for every $k\ge1$, and $P_0$ is injective on W and zero on U. A uniform witness is $W=X_q\oplus T_{q+3}$ and $\beta_{ij}=x_ix_j$. Then

$$
P_k=(2k-1)!!\sum_{|I|=2k}\epsilon_Iu_{I^c}x_I.
$$

Independent X monomials show that the common U annihilator is zero for $k\ge1$. The common X annihilator is zero because $2k<q$, and multiplication by a nonzero vector from T cannot kill a nonzero form supported on $U\oplus X$.

The spaces $P_kU$ have distinct even U degrees, while $P_kW$ have distinct odd U degrees. Their sum is direct. The incoming map $\Psi:V\to\Lambda^{q+1}V$ is injective on this open. Therefore the natural cycle space gives an injected subspace of actual cohomology of dimension

$$
\boxed{
\dim\left(\sum_kP_kV\big/\Psi V\right)
=h(2q+3)+(h-1)q.}
\tag{2}
$$

Equations (1)--(2) are lower bounds on the full actual groups, not equalities with them. The witness used to establish independence of these specific classes is not asserted to have the desired low-degree cohomology profile.

## Exact normal form at physical degree two

The [polynomial Gaussian normal form](pfaffian-third-residual.md) is valid before and after actual two-form substitution. It separates a contractible pair and leaves

$$
K\otimes\Lambda W,
\qquad K=\bigoplus_{k=1}^{q-1}\Lambda^kU,
$$

with the compound differential $\mathcal N_\beta$. At physical degree two its source is exactly

$$
(U\otimes W)\oplus\Lambda^2U.
$$

The two corresponding operators are, up to fixed nonzero signs and volume identifications,

$$
\begin{aligned}
B:&\quad U\otimes W\longrightarrow
\Lambda^{q-1}U\otimes\Lambda^3W,\\
\Lambda^2B:&\quad\Lambda^2U\longrightarrow
\Lambda^{q-2}U\otimes\Lambda^4W.
\end{aligned}
\tag{3}
$$

Their target U degrees differ, so the two source pieces cannot cancel. Both maps are generically injective by the following uniform arguments.

## The vector-coefficient skew map

View the first map in (3) as

$$
(x_1,\ldots,x_q)\longmapsto
\left(\sum_j\beta_{ij}x_j\right)_{i=1}^q.
$$

For a fixed nonzero tuple x, choose its U basis so $x_1\ne0$. Vary only the entries $\beta_{i1}$ for $i\ge2$, and project the output to rows $i\ge2$. These independent variations give the direct sum of $q-1$ copies of multiplication by $x_1$ on $\Lambda^2W$. Hence coefficient evaluation at x has rank at least

$$
(q-1)\binom{n-1}{2}.
$$

This exceeds the projective source dimension:

$$
\begin{aligned}
(q-1)\binom{2q+2}{2}-\bigl(q(2q+3)-1\bigr)
&=q(2q^2-q-5)\\
&>0\qquad(q\ge3).
\end{aligned}
\tag{4}
$$

The incidence of coefficients and a projective nonzero kernel tuple therefore has dimension smaller than the coefficient space. Projection is closed because the tuple space is projective. This proves generic injectivity of the first map in (3), uniformly in q.

## The constant compound map

The second map in (3) has a uniform actual exterior witness. Choose three scalar odd skew matrices $A_1,A_2,A_3$ of rank $q-1$ with three independent radical lines. Then

$$
\bigcap_{a=1}^3\ker\Lambda^2A_a=0,
$$

because each kernel is $r_a\wedge U$ and a two-vector cannot contain three independent vector factors.

On eight W directions, choose four disjoint exterior pair forms $L_1,L_2,L_3,L_4$ and set $\rho_a=L_a+L_4$ for $a=1,2,3$. The six products $\rho_a\rho_b$, $a\le b$, are independent. Indeed, the three squares are nonzero multiples of $L_aL_4$, and the three mixed products have the additional distinct components $L_aL_b$.

Set $B=\sum_a A_a\rho_a$. If $\Lambda^2B$ kills a constant two-vector, independence of those six products forces each coefficient to vanish; the coefficient of $\rho_a^2$ gives $\Lambda^2A_a$ applied to that vector. The common-kernel identity proves the desired injection. Eight W directions are available for every $q\ge3$. This is a symbolic construction valid for the entire range.

Combining (3)--(4) and intersecting the two nonempty opens proves

$$
\boxed{H_{\Psi(\beta)}^2=0\quad\text{for generic actual }\beta.}
\tag{5}
$$

The same normal form in degree one has only $B:U\to\Lambda^{q-1}U\otimes\Lambda^2W$. Two scalar skew matrices with distinct radical lines and two independent actual two-forms witness its injection. Degree zero is immediate from $\Psi\ne0$. Therefore

$$
\boxed{H_{\Psi(\beta)}^p=0\qquad(p=0,1,2)}
\tag{6}
$$

on one nonempty open, for every odd $q\ge3$. At q three this covers every degree below q; it is not a proof of that whole range for arbitrary q.

## Where the direct incidence estimate stops

The same evaluation argument for

$$
B:U\otimes\Lambda^rW\longrightarrow
\Lambda^{q-1}U\otimes\Lambda^{r+2}W
$$

gives the uniform rank lower bound

$$
(q-1)\binom{n-r}{2}.
\tag{7}
$$

For completeness, multiplication by any nonzero r-form has rank at least $\binom{n-r}{2}$. Choose a nonzero coefficient on an r-set I. Restrict the source columns to two-sets J disjoint from I and the target rows to $I\cup J$. A different such column $J'$ fits in the row $I\cup J$ only when $J'=J$. The restricted matrix is therefore diagonal with that nonzero coefficient, up to signs, proving the bound directly.

For r one, (7) gives (4). Already for r two it is smaller than the unrestricted projective source dimension $q\binom n2-1$. Thus this minimum-rank incidence estimate does not control the entire range $r<q-1$. This failure is not a nonvanishing statement. A stronger proof would have to exploit the dimension of the actual low-rank source strata, the simultaneous row relations, or the rest of the compound differential.

In the full normal complex, the constant scalar Pfaffian kernel generators begin at total physical weight q, but actual specialization can create new kernels. The compound Tor formula in the cited normal-form note records that nonflat term exactly. The present argument does not remove it in every low physical degree.

The central unresolved specialization claim remains: whether all physical cohomology below q vanishes generically and whether (1)--(2) exhaust the two next groups. No uniform extra low class has been found here. Even if exhaustiveness were established, the later $\eta$ primitive repairs would still need to be controlled when returning to $C=\eta+\Psi$.
