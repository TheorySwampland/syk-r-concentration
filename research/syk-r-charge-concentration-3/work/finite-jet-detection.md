# An explicit finite family of second normal detectors

Date: 2026-10-28. Status: proved below, with independent review pending. This result applies to the bare boundary source in the [second collision normal](collision-family.md). It concerns joint detection by several derivatives, and does not prove that a single member of the projected-power family is injective.

For every integer $s\ge1$, there are $5s$ explicit centered weight vectors on $4s$ sites for which the squared weighted lowering operators jointly inject the entire primitive space $P_{s+1}$. Consequently the corresponding $5s$ actual corrected second normals jointly detect the collision source $P_s(T_{2s})\otimes P_{s+1}(T_{4s})$. The construction uses no finite-instance rank computation.

## Boolean setup

Write

$$
T_m=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
f_i z_I=\begin{cases}z_{I\setminus\{i\}},&i\in I,\\0,&i\notin I,\end{cases}
\qquad f=\sum_i f_i,
$$

and put $P_j(T_m)=\ker(f:(T_m)_j\to(T_m)_{j-1})$. The $f_i$ commute and square to zero. For a weight vector $w$, let $f_w=\sum_iw_if_i$.

If $\eta$ is primitive, then replacing $w$ by $w-t\mathbf1$ does not change $f_w^2\eta$, since $f\eta=0$ and $f$ commutes with every $f_w$. Thus arbitrary weights can be centered after specifying them.

## Four site construction

On one block of four sites, use the five vectors

$$
w^{(1)}=e_1+e_3,\quad w^{(2)}=e_1+e_4,\quad
w^{(3)}=e_2+e_3,\quad w^{(4)}=e_2+e_4,\quad
w^{(5)}=e_1+e_2+e_3-e_4.
\tag{1}
$$

Their squared lowering operators span the same space as

$$
f_1f_3,\ f_1f_4,\ f_2f_3,\ f_2f_4,\ f_1f_2-f_3f_4.
\tag{2}
$$

Indeed the first four squares are twice the first four operators, and half the last square is

$$
f_1f_2+f_1f_3-f_1f_4+f_2f_3-f_2f_4-f_3f_4.
$$

Let $K$ be their joint kernel on the full four-site algebra. Its homogeneous pieces are exactly

$$
K_0=\mathbb C,\qquad K_1=\operatorname{span}(z_1,z_2,z_3,z_4),\qquad
K_2=\mathbb C\eta,\quad \eta=z_1z_2+z_3z_4,\qquad K_j=0\ (j\ge3).
\tag{3}
$$

For degree two, (2) kills the four cross-pair coefficients and equates the two remaining coefficients. In degree three or four, every monomial contains a cross pair. For each fixed pair, deleting it is injective on the span of monomials containing it, so no cancellation can retain a coefficient. This proves (3) directly.

The local lowering $f_B=f_1+f_2+f_3+f_4$ preserves $K$, with

$$
f_B\eta=L_B=z_1+z_2+z_3+z_4,\qquad f_BL_B=4.
\tag{4}
$$

Thus $K$ is the direct sum of the three-term string $\mathbb C\{1,L_B,\eta\}$ and the three-dimensional primitive subspace of $K_1$. Every string has degree center one. For an explicit $\mathfrak{sl}_2$ structure, set

$$
e_B(1)=L_B/2,\quad e_B(L_B)=2\eta,\quad e_B(\eta)=0,
$$

and let $e_B$ vanish on $\ker(f_B:K_1\to K_0)$. Together with $h_B=[f_B,e_B]$, these satisfy $h_B|_{K_j}=(2-2j)\mathrm{id}$, $[h_B,e_B]=-2e_B$, and $[h_B,f_B]=2f_B$.

## Tensor construction

Partition the $4s$ sites into $s$ four-site blocks, and use the five vectors (1), supported in each block separately. The joint kernel of these $5s$ squared operators on $T_{4s}$ is exactly

$$
K^{\otimes s}.
\tag{5}
$$

This follows by taking the kernel of each block map tensored with the identity on all other blocks. The diagonal operators $e=\sum_Be_B$, $f=\sum_Bf_B$, and $h=\sum_Bh_B$ give (5) an $\mathfrak{sl}_2$ structure with $h=2s-2j$ in degree $j$. Every irreducible string is centered at degree $s$. Therefore

$$
\ker f\cap(K^{\otimes s})_j=0\qquad(j>s).
\tag{6}
$$

Center each weight in (1) over all $4s$ sites by subtracting its mean. On a global primitive vector this leaves its squared lowering unchanged. Equations (5)--(6) prove the promised injection

$$
\boxed{
P_{s+1}(T_{4s})\longhookrightarrow
\bigoplus_{a=1}^{5s}P_{s-1}(T_{4s}),\qquad
\eta\longmapsto\bigl(f_{\widehat w^{(a)}}^2\eta\bigr)_a.}
\tag{7}
$$

The target is primitive because each weighted lowering commutes with $f$. More generally, the same family jointly detects $P_j(T_{4s})$ for every $j>s$ for which that space is nonzero.

## Capacity bound

Write $\mu_m(j)=\binom mj-\binom m{j-1}$ in the primitive range. Any $k$ squared lowering detectors giving the injection in (7) must satisfy

$$
k\ge\left\lceil\frac{\mu_{4s}(s+1)}{\mu_{4s}(s-1)}\right\rceil
=\left\lceil\frac{(2s-1)(3s+1)(3s+2)}{s(s+1)(2s+3)}\right\rceil.
\tag{8}
$$

The ratio is strictly less than nine and tends to nine. For $s\ge17$ it exceeds eight, because the numerator of its difference from eight is

$$
2s^3-31s^2-29s-2
=2(s-17)^3+71(s-17)^2+651(s-17)+372>0.
$$

Thus at least nine detectors are necessary for $s\ge17$, while (7) supplies $5s$. No optimality claim is made for this upper bound.

## Actual second normal consequence

In the notation of [collision-family.md](collision-family.md), the parameter there is even, $q=2s$; this $q$ is an auxiliary Boolean parameter and is not the odd interaction order of RC. The corrected second normal on

$$
\mathcal Z_q^{\mathrm{bdry}}=P_s(T_{2s})\otimes P_{s+1}(T_{4s})
$$

is a nonzero fixed cokernel line tensored with $\mathrm{id}\otimes f_w^2$, after removing the full first-normal target line. The scalar independence of those two lines is the nonzero determinant displayed in that note. Taking the further quotient by the full first-normal line is valid even for a special direction whose first normal is not onto.

Tensoring (7) by $P_s(T_{2s})$ therefore proves that the $5s$ explicit actual second normals have zero common kernel on $\mathcal Z_q^{\mathrm{bdry}}$. Their nonzero values survive both the old-image quotient and this further fixed first-normal quotient.

This is a finite certificate for joint detection of every fixed vector in that source. It does not combine the target copies into one actual coefficient specialization. A single squared lowering is dimensionally unable to inject this source once $s\ge2$, and a moving kernel may evade all individual choices. The unresolved collision determinant requires control of that motion and of the other primitive source types. Universal RC remains unresolved.
