# Normal map for a second free-row entry

Date: 2026-10-27. Author: Lacia research team. Status: an exact gauge obstruction and first-normal-map reduction on the actual base radical, awaiting independent review. No rank gain is claimed.

The [unit entry](../ENTRY.md) was reread in full. This note continues the [dependent-pair obstruction](20261027-second-wick-dependent-row-pair.md) and the [full second-block residual](20261027-second-wick-symplectic-incidence.md). It retains the singular pair block and the entire base radical. No finite instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

Put $q=2m+1\ge5$ and $d=q-2$. The body space $B$ has dimension $2q$ throughout. Select one carrier pair, denote its basis vectors by $a_+,a_-$, and put $\omega=\omega_i$. Let $R$ be the remaining carrier space, of dimension $q-2$, with distinguished last carrier $a_0=a_q$. At a dependent free-row pair $(f,0)$, the actual coefficient is
\[
\beta_0=
\begin{pmatrix}
0&\omega&f e_0^{\mathsf T}\\
-\omega&0&0\\
-f e_0&0&\gamma
\end{pmatrix}.
\tag{1}
\]
Here $e_0$ is the coordinate column of $a_0$ in $R$, and $\gamma$ is the remaining odd skew two-form matrix. Turn on the second entry by
\[
\beta_t=\beta_0+t\delta_g,
\qquad
\delta_g=
\begin{pmatrix}
0&0&0\\
0&0&g e_0^{\mathsf T}\\
0&-g e_0&0
\end{pmatrix},
\qquad g\in\Lambda^2B.
\tag{2}
\]

## Stronger gauge obstruction

The dependent-pair obstruction extends to dependence modulo the core form:
\[
\boxed{\qquad
\dim\operatorname{span}\{\omega_i,v_{i,+},v_{i,-}\}\le2
\quad\Longrightarrow\quad
\operatorname{corank}M_2(\beta)\ge q^2-9.
\qquad}
\tag{3}
\]
Indeed, an $\operatorname{SL}_2$ change in the selected carrier pair can make one free entry a scalar multiple of $\omega_i$. A constant shear of $a_q$ by the opposite selected carrier then removes that entry. This shear preserves every other core and free-row entry, since the selected carrier pair has zero core coupling to the other pairs. The resulting coefficient has a dependent free-row pair, so the previously proved bound applies. Carrier congruence preserves the actual second-block rank.

Thus the two free entries must be linearly independent in $\Lambda^2B/\mathbb C\omega_i$ in any successful split-core coefficient. Ordinary independence of the two entries is insufficient. For example, a pair $(\omega_i,g)$ is excluded for every $g$.

## Full first normal form

Let
\[
\mathcal K=\ker M_2(\beta_0),
\qquad
\mathcal N_g(X,Y)
=\left.\frac d{dt}\right|_{t=0}
M_2(\beta_t)(X,Y),\quad X,Y\in\mathcal K.
\tag{4}
\]
This is the first normal form on the complete base radical. If a nondegenerate complement of $\mathcal K$ is eliminated, the first Schur coefficient is exactly (4); its off-diagonal correction begins only at second order. Eliminating the known compound core first gives the same normal form through the actual radical lift. Derivatives of that lift contribute zero because its base vectors lie in the full radical.

The entire map in (4), not just a selected compression, factors as
\[
\boxed{\qquad
\Lambda^2B/\operatorname{span}\{\omega,f\}
\longrightarrow\Lambda^2\mathcal K^*,
\qquad [g]\longmapsto\mathcal N_g.
\qquad}
\tag{5}
\]
For $g=f$, the path $(f,tf)$ is an $\operatorname{SL}_2$ shear of the pair $(f,0)$, preserving its core $J\omega$. For $g=\omega$, the carrier shear $a_q\mapsto a_q+t a_+$ removes the second entry in (2), since $\beta_{-,+}=-\omega$, and changes no other core or free entry. Both are actual congruence paths through $\beta_0$.

The derivative of a congruence path has the form $T^{\mathsf T}M_2(\beta_0)+M_2(\beta_0)T$, which vanishes on $\mathcal K\times\mathcal K$. Since (4) is linear in $g$, this proves (5). In particular, choosing $g$ in the displayed span cannot produce a first-order rank gain.

## A literal kernel and the singular pair block

Let $p$ be the signed maximal-Pfaffian column of $\gamma$, extended by zero on $a_+,a_-$. Its body degree is $q-3$, and choose signs so that
\[
\gamma p=0,\qquad h=p_0=\prod_{j\ne i}\omega_j.
\]
Then
\[
\beta_0p=fh\,a_+,
\qquad
\beta_0a_-=\omega a_+.
\]
Their second compound therefore vanishes. This gives the literal full-kernel subspace
\[
\mathcal K_0
=\{k_b=(a_-\wedge p)b:b\in B\}
\subset\mathcal K.
\tag{6}
\]
On the simultaneous core open where $h:B\to\Lambda^{q-2}B$ is injective, this subspace has dimension $2q$. This injection is a nonempty open condition, as the common symplectic-form specialization demonstrates.

The pair block in the dependent-pair residual cannot be inverted. To see the relevant actual map, first put $f=0$. The mixed carrier sector between the selected two-dimensional pair and $R$ has coefficient $J\otimes(\omega\gamma)$. Its pair block $\mathsf B$ is, up to fixed signs, the Schur residual of
\[
\omega\gamma:
R\otimes\Lambda^{q-2}B
\longrightarrow R^*\otimes\Lambda^{q+2}B.
\tag{7}
\]
The retained carrier core is nonsingular by the product Lefschetz assumptions. The literal vectors $pb$ lie in the kernel of (7); after this core elimination, their last carrier coordinate is $hb$. Hence
\[
hB\subset\ker\mathsf B,
\qquad \dim\ker\mathsf B\ge2q
\tag{8}
\]
on the stated open. The block $\mathsf B$ is independent of $f$ by the dependent-pair covariance argument, so (8) persists at the base point (1). Any further normal-map calculation must retain this kernel along with the smaller second-compound kernel.

## Coupling to the entire base radical

Encode a source in $\mathcal K$ by a skew matrix of degree-$d$ body forms, and write it in the same carrier splitting as
\[
Y=
\begin{pmatrix}
0&u&y^{\mathsf T}\\
-u&0&z^{\mathsf T}\\
-y&-z&X
\end{pmatrix}.
\]
Put $y_0=e_0^{\mathsf T}y$ and define the degree-$q$ form
\[
Z(Y)=\omega u+fy_0.
\tag{9}
\]
The complete kernel equation is $\beta_0Y\beta_0=0$. Its $+,-$ entry gives
\[
\omega Z(Y)=0.
\]
Its $+,R$ row is
\[
-fZ(Y)e_0^{\mathsf T}+\omega z^{\mathsf T}\gamma
+f e_0^{\mathsf T}X\gamma=0.
\]
Multiplication of this row by $p$, using $\gamma p=0$ and $p_0=h$, gives the additional exact constraint
\[
\boxed{\qquad
\omega Z(Y)=0,\qquad fhZ(Y)=0
\quad(Y\in\mathcal K).
\qquad}
\tag{10}
\]
These are consequences of the full radical equations, including the equation involving the smaller second-compound block.

With the second-compound convention used in the incidence note, the exact coupling of (6) to an arbitrary vector of the full radical is
\[
\boxed{\qquad
\mathcal N_g(k_b,Y)
=\operatorname{top}_B\bigl(ghb\,Z(Y)\bigr),
\qquad b\in B,\ Y\in\mathcal K.
\qquad}
\tag{11}
\]
A fixed overall Wick-block sign may multiply both sides and has no effect on any kernel statement.

For a direct verification, differentiating the second compound on $a_-\wedge p$ gives
\[
\left.\frac d{dt}\right|_0
\operatorname{Comp}_2(\beta_t)(a_-\wedge p)
=gh\,a_+\wedge(\omega a_-+f a_0).
\]
Pairing this with $Y$ picks precisely $\omega u+fy_0$, proving (11). The body degree is $2+(q-3)+1+q=2q$.

The same expression can be written directly in the residual plus coordinate. The core equation determines
\[
u=-(\omega^2)^{-1}\omega(fy_0),
\qquad
Z(Y)=P_\omega(fy_0),
\qquad
P_\omega=I-\omega(\omega^2)^{-1}\omega.
\tag{12}
\]
The inverse is the fixed-degree core inverse, and $y_0$ must be the plus coordinate of an actual vector in $\mathcal K$. Treating it as an unconstrained body form would change the normal map.

## The remaining exact image

Define
\[
\mathcal J
=\{hZ(Y):Y\in\mathcal K\}
\subset\Lambda^{2q-3}B.
\tag{13}
\]
By (10),
\[
\mathcal J\subset
\ker(\omega:\Lambda^{2q-3}B\to\Lambda^{2q-1}B)
\cap
\ker(f:\Lambda^{2q-3}B\to\Lambda^{2q-1}B).
\tag{14}
\]
Under the perfect pairing of body degrees $3$ and $2q-3$, formula (11) is exactly the map
\[
\boxed{\qquad
B\longrightarrow\mathcal J^*,
\qquad
b\longmapsto\bigl(j\longmapsto\operatorname{top}_B(gbj)\bigr).
\qquad}
\tag{15}
\]
It factors through the class of $gb$ in
\[
\Lambda^3B/(\omega B+fB).
\tag{16}
\]
The dimension and precise image of $\mathcal J$ are not proved here. In particular, (14) is an inclusion, not an identification with an unrestricted common-annihilator space.

The restriction $\mathcal N_g|_{\mathcal K_0\times\mathcal K_0}$ is zero, since the sources in (6) have zero $+$ row and hence $Z=0$. More generally, $\mathcal K_0$ is radical for the restriction of the first normal form to the actual kernel subspace with zero $+$ row. Thus first-order lifting of these $2q$ directions must use full-kernel vectors with nonzero $+$ row; its exact availability is measured by (13)--(15).

There is an actual rank-lifting criterion. If the map (15) has rank $r$, then
\[
\operatorname{rank}\mathcal N_g\ge2r,
\qquad
\operatorname{corank}M_2(\beta_t)
\le\operatorname{corank}M_2(\beta_0)-2r
\quad\text{for generic }t.
\tag{17}
\]
Indeed, choose $r$ vectors of $\mathcal K_0$ and $r$ vectors of the full radical on which the cross pairing is invertible. Since $\mathcal K_0$ is isotropic, their $2r$-dimensional alternating restriction is nondegenerate. Eliminating a nondegenerate complement of the full base radical leaves $t\mathcal N_g+O(t^2)$, so its corresponding leading minor gives (17). No positive lower bound on $r$ is established here.

Finally, a raw second-order compression on $\mathcal K_0$ is insufficient. The uncorrected coefficient there is, up to its fixed sign, $\operatorname{top}(h^2g^2bb')$. At the common-form specialization with $g=\omega$, this is nondegenerate, yet (2) is a carrier-congruence path and its actual rank is constant. The full second Schur correction must cancel the apparent gain. The useful next target is therefore the actual normal map (4), with the exact restriction (15), followed by its complete higher-order Schur correction if needed. No nonsingularity or small-corank conclusion is inferred from the uncorrected compression.
