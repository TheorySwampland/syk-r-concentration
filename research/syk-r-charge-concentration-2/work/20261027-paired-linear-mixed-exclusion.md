# Mixed exclusion of a paired linear leading term

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform exclusion of every full linear kernel whose leading term has paired coefficient vectors, with no pairedness assumption on its constant-in-$v$ coefficient. The proof is complete below and awaits independent review. It also identifies a nonempty odd coefficient open where this exclusion and ordinary degree-$(q-4)$ multiplication injection hold simultaneously. General nonpaired linear leading terms remain unresolved.

The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## Statement

Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,\quad L=\sum_i z_i,
$$

and put

$$
D=L^s,\qquad
M=(D:\Lambda^{2s+3}W\longrightarrow\Lambda^{4s+3}W)^{-1},
\qquad
B=\Lambda^{2s}W/\mathbb CD,
\quad B_0=(T_n)_s/\mathbb CL^s.
$$

Here $T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2)$ and $B_0\subset B$ is the paired subspace. For the actual coefficients, retain

$$
\begin{aligned}
C_v&=(v\alpha)M(v\alpha),\\
B_{\beta,v}&=\beta M(v\alpha)+(v\alpha)M\beta,\\
A_\beta&=\beta M\beta,\\
T_{\tau,v}&=\tau^2A_\beta-\tau B_{\beta,v}+C_v.
\end{aligned}
\tag{1}
$$

**Theorem.** There are nonempty coefficient opens, with $\alpha$ diagonal, on which

$$
\boxed{
u(\tau,v)=\tau u_0+u_1(v),\qquad
u_0\in B,\quad u_1\in W^*\otimes B_0,\qquad
T_{\tau,v}u=0
\quad\Longrightarrow\quad u_0=u_1=0.
}
\tag{2}
$$

More explicitly, a nonempty diagonal rank-open condition on real $\alpha$ and the odd coefficient condition (12) below suffice. All other singleton types of $\beta$ may be arbitrary. The resulting injection is open in the full complex coefficient family with $\alpha$ diagonal.

The hypothesis on $u_1$ describes the branch excluded by the theorem. It is not inferred from the constant infinity-radical reduction.

## Mixed row with one deleted index

For diagonal $\alpha$ and paired $u$, use the explicit rows from the [paired mixed-separation theorem](20261027-paired-mixed-separation.md#explicit-mixed-row). For each index $i$, put $V_i=[n]\setminus\{i\}$ and define

$$
u_i=u|_{V_i},\qquad
t_i=(L_{V_i}^s)^{-1}(\alpha|_{V_i}\,u_i)
\in(T_{V_i})_{s+1}.
\tag{3}
$$

For $U\subset[n]$ of size $s+2$, define $B_U\in(T_U)_1$ by

$$
L_U^s B_U=\alpha|_U.
$$

The inverse maps in these definitions are the fixed central Boolean Lefschetz isomorphisms. For $i\notin U$, set

$$
d_{i,U}^\alpha(u)=B_Uu|_U-t_i|_U\in(T_U)_{s+1}.
\tag{4}
$$

The mixed matrix $\mathsf M_U^\alpha(u)$ has rows given by the top pairings with these forms. Thus

$$
\mathsf M_U^\alpha(u)=0
\quad\Longleftrightarrow\quad
d_{i,U}^\alpha(u)=0\quad(i\notin U).
\tag{5}
$$

Each of these maps kills $D$.

**Deleted-index detector.** On a nonempty open of the diagonal coefficient space, for every index $j$ one has

$$
\boxed{
u\in B_0,\quad
\mathsf M_U^\alpha(u)=0
\text{ for every }U\subset[n]\setminus\{j\},\ |U|=s+2
\quad\Longrightarrow\quad u=0.
}
\tag{6}
$$

To prove this, first fix $j$ and consider only its row in (4). On the fixed quotient

$$
(T_{V_j})_s/\mathbb CL_{V_j}^s,
$$

the map obtained by stacking all $d_{j,U}$ is injective at a distinct nonzero power coefficient $\alpha=A^{s+1}$. Indeed, the [descent on each deleted pair](20261027-paired-mixed-separation.md#descent-on-each-deleted-pair) uses only the rows with that fixed index: varying the extra element of $U$ gives

$$
L_{V_j}N_\mu u_j=sL_{\mu,V_j}u_j,
$$

and its strengthened linear quotient lemma on $3s+2$ variables gives $u_j\in\mathbb CL_{V_j}^s$. The stacked map is linear in $\alpha$, so its injection continues to a nonempty rank-open condition on arbitrary diagonal coefficients. Intersect these conditions for every $j$, and also impose the [diagonal injection on nonzero singleton sectors](20261027-diagonal-singleton-primitive-injection.md). The resulting open is nonempty.

Suppose now that the left side of (6) holds. The row $i=j$ gives

$$
u|_{V_j}=cL_{V_j}^s.
$$

Subtract $cD$ and write $u=z_jw$, with $w\in(T_{V_j})_{s-1}$. For $i\ne j$ and every $U$ avoiding both $i$ and $j$, equation (4) reduces to $t_i|_U=0$. Every degree-$(s+1)$ monomial avoiding $i,j$ is contained in one such $U$ of size $s+2$. Therefore $t_i$ is divisible by $z_j$:

$$
t_i=z_j b_i,
\qquad b_i\in(T_{[n]\setminus\{i,j\}})_s.
$$

The defining equation (3), after cancelling the displayed $z_j$, becomes

$$
\alpha|_{[n]\setminus\{i,j\}}\,w|_{z_i=0}
=L_{[n]\setminus\{i,j\}}^s b_i.
\tag{7}
$$

This is exactly the kernel equation for $C_\alpha$ on the two-singleton source

$$
e_ie_j\,w|_{z_i=0}\in\Lambda^{2s}W.
$$

Its injection forces $w|_{z_i=0}=0$ for every $i\ne j$. Every degree-$(s-1)$ monomial of $w$ omits at least one such index, so $w=0$. This proves (6). The proof also covers $s=1$, when $w$ has degree zero.

## Local weight two

Let $H=(\mathbb C^\times)^n$ be the diagonal torus of the product of the pairwise $\operatorname{SL}_2$ groups, with weights $+1$ on $e_i$ and $-1$ on $f_i$ at pair $i$. Every weight of $B$ has each local coordinate in $\{-1,0,1\}$. Since $\alpha$ is diagonal, the map

$$
u_0\longmapsto(v\longmapsto C_vu_0)
\in\operatorname{Sym}^2W^*\otimes\Lambda^{4s+6}W
\tag{8}
$$

is $H$-equivariant. Its image therefore has no torus weight with local coordinate $+2$ or $-2$.

Put $r=2s+1$ and $m=s+2$. The high-singleton part of an arbitrary actual $\beta$ is

$$
\beta^{[r]}=
\sum_{|S|=r}\beta_S,
\qquad
\beta_S=\sum_\sigma h_{S,\sigma}c_{S,\sigma},
\qquad c_{S,\sigma}\in F_U:=(T_U)_1,
\quad U=S^c.
\tag{9}
$$

Here $\sigma\in\{+,-\}^S$ records the singleton orientation. Every weight of this block has support exactly $S$ and values $\sigma_i$ there.

Write the paired leading term as

$$
u_1(v)=\sum_j\left(x_{j,+}(v)a_{j,+}
+x_{j,-}(v)a_{j,-}\right),
\qquad a_{j,\pm}\in B_0,
\tag{10}
$$

where $x_{j,+}$ is the coordinate function of $f_j$ and $x_{j,-}$ is that of $e_j$. Their torus weights are respectively $+1$ and $-1$ at $j$.

The coefficient of $\tau$ in the full equation is

$$
C_vu_0=B_{\beta,v}u_1(v).
\tag{11}
$$

Fix $S$, $j\in S$, and an orientation $\sigma$ with $\sigma_j=\varepsilon\in\{+,-\}$. The term

$$
x_{j,\varepsilon}(v)
B_{h_{S,\sigma}c_{S,\sigma},v}(a_{j,\varepsilon})
$$

has torus weight $2\varepsilon$ at $j$ and weight $\sigma_i$ at every $i\in S\setminus\{j\}$. The left side of (11) has no such weight by (8). No other coefficient $a_{k,\pm}$ contributes to it: producing weight two at $j$ requires $k=j$. The remaining weights identify $S$ and $\sigma$ exactly.

This weight also determines the singleton count of the relevant $\beta$ block. Hence arbitrary other singleton types of $\beta$ cannot contribute. The selected term must vanish by itself. Multiplication by the nonzero coordinate polynomial $x_{j,\varepsilon}$ is injective, so

$$
B_{h_{S,\sigma}c_{S,\sigma},v}(a_{j,\varepsilon})=0
\qquad\text{for every }v.
$$

By the exact constant block formula $\operatorname{id}_{V_S}\otimes\mathsf M_U$, this says

$$
\mathsf M_U^\alpha(a_{j,\varepsilon})\,
c_{S,\sigma}=0.
$$

This argument retains the symmetrized vector slots in (11). Their possible collision is absent in the selected local-weight-two component.

## Strengthened orientation condition

Impose the following condition on the actual high-singleton coefficient:

$$
\boxed{
\operatorname{span}
\{c_{S,\sigma}:\sigma_j=\varepsilon\}=F_U
\qquad
(|S|=r,\ j\in S,\ \varepsilon\in\{+,-\}).
}
\tag{12}
$$

It is stronger than the full flattening used for constant sources, because each one-coordinate orientation fiber must already span the entire multiplicity space.

This condition is nonempty for every $s\ge1$. Order $S=\{i_1<\cdots<i_r\}$ and $U=\{u_1<\cdots<u_m\}$. As before, let $h_{S,k}$ have $f$ at $i_k$ and $e$ at the other positions of $S$, and let $\overline h_{S,k}$ have every singleton orientation reversed. Then

$$
\boxed{
\widehat\beta=
\sum_{|S|=r}\sum_{k=1}^m
\bigl(h_{S,k}+\overline h_{S,k}\bigr)z_{u_k}
}
\tag{13}
$$

satisfies (12). Since $r\ge m$ and $r\ge3$, all these orientation pairs are distinct within each $S$. For every fixed $j$ and every $k$, exactly one member of the pair has either prescribed orientation at $j$. Thus each fiber contains all basis coefficient vectors $z_{u_k}$.

Condition (12) is therefore a nonempty Zariski-open condition on the high-singleton projection of $\beta$, and also on the full odd coefficient space. Formula (13) witnesses only this orientation condition; it is not asserted to have no ordinary annihilator or to eliminate all linear kernels.

Under (12), the conclusion of the preceding section gives

$$
\mathsf M_U^\alpha(a_{j,\varepsilon})=0
\qquad\text{whenever }j\notin U.
$$

The deleted-index detector (6) yields $a_{j,\varepsilon}=0$ for all $j,\varepsilon$. Consequently

$$
\boxed{
u_1\in W^*\otimes B_0,\quad
C_vu_0=B_{\beta,v}u_1(v)
\quad\Longrightarrow\quad u_1=0,
}
\tag{14}
$$

with $u_0$ arbitrary in $B$. This implication uses neither the infinity equation for $u_1$ nor the quadratic coefficient $A_\beta$.

## Full linear conclusion

Choose $\alpha$ real in the preceding diagonal open, including the nonzero-singleton injection condition. For a full kernel in (2), equation (14) gives $u_1=0$. The next coefficient equations give

$$
C_vu_0=0,\qquad B_{\beta,v}u_0=0.
$$

The real diagonal infinity-radical reduction makes $u_0$ paired. For a paired constant source, distinct singleton types of $\beta$ have distinct output types in the mixed map. Thus its high-singleton projection alone gives $\mathsf M_U^\alpha(u_0)=0$ for every $U$, using even the weaker full flattening implied by (12). Equation (6) then gives $u_0=0$. This proves (2).

Equivalently, the stacked full coefficient equations are injective on the fixed source

$$
B\oplus(W^*\otimes B_0).
$$

Their entries are polynomial in the actual coefficients. The real diagonal witness therefore proves a nonempty complex rank-open conclusion in the diagonal-$\alpha$, full-$\beta$ family. No constancy of a kernel dimension under coefficient continuation is needed.

## Ordinary-annihilator intersection

The old obstruction $\operatorname{Ann}(\beta)^{q-4}\hookrightarrow\ker T_1$ can be removed simultaneously with condition (12). The requisite nonempty coefficient open is already supplied by a stronger established result.

The [maximal-power proof, equation (6) and full coefficient continuation](odd-maximal-power-rank.md#full-coefficient-and-boundary-alignment), proves generic injection of the actual map

$$
\Phi_{\beta,\alpha}:
(\Lambda^{q-3}W/\mathbb CD)\oplus\Lambda^{q-4}W
\longrightarrow L^{s-1}P^{q+1},
\qquad
(u,\xi)\longmapsto\pi(\alpha u-\beta\xi).
\tag{15}
$$

Restricting any injective specialization to its second summand proves that

$$
\pi\circ(\beta\wedge-):
\Lambda^{q-4}W\longrightarrow L^{s-1}P^{q+1}
$$

is injective for at least one actual $\beta$. Its injection is a rank-open condition depending only on $\beta$, hence defines a nonempty open of the full odd coefficient space. In particular, ordinary multiplication by $\beta$ is injective in that degree. This deduction uses the proved direct-sum injection (15); it does not infer separate $\beta$ injection from a joint $\gamma=\beta+z\alpha$ multiplication condition alone.

Intersect this nonempty odd coefficient open with (12). The intersection is nonempty because the full odd coefficient space is irreducible. Thus one may work simultaneously with

$$
\boxed{
\operatorname{Ann}(\beta)^{q-4}=0,
\qquad
\text{the paired-leading exclusion (2).}
}
\tag{16}
$$

Arbitrary additional singleton coefficient types are available in this intersection. Their addition does not disturb the local-weight-two argument, whose weights select exactly the block (9).

## One singleton infinity type

There is also a restricted consequence for a nonpaired leading term. Retain a real coefficient in the preceding diagonal open. Assume that $u_1$ solves the actual infinity equation and belongs to one isotypic component $V_{\{j\}}$ from the [local representation reduction](20261027-diagonal-linear-infinity-intersection.md#one-pair-test). Its values on the input pair $\langle e_j,f_j\rangle$ are paired, while its values on another input pair $\langle e_i,f_i\rangle$ have source singleton set $\{i,j\}$.

Suppose this $u_1$, together with arbitrary $u_0\in B$, satisfies the mixed equation (11). In its coefficient at a square of a vector coordinate from pair $j$, only the paired inside value of $u_1$ occurs. Select local weight $+2$ or $-2$ at $j$ as before. The left side cannot contribute, and (12) forces

$$
d_{j,U}^\alpha(F)=0\qquad(U\subset V_j,\ |U|=s+2),
$$

where $F$ denotes either paired inside coefficient and $V_j=[n]\setminus\{j\}$ retains its index-set meaning from (3). The fixed-row injection used in proving (6) gives $F|_{z_j=0}=cL_{V_j}^s$, or

$$
F=z_jw\pmod{\mathbb CD}.
$$

Evaluation at the inside value is injective on this actual infinity type by the [single-pair reconstruction theorem, equation (8)](20261027-single-pair-linear-infinity-reconstruction.md#reconstruction). Its actual-image projection formula determines every outside primitive coefficient from $C_\alpha F$; if the inside value is zero, injection on the two-singleton sectors kills all outside values. No injection assumption on the paired inside map is needed. Equivalently, the [deletion quotient, equation (12)](20261027-single-pair-linear-infinity-reconstruction.md#deletion-quotient) already embeds this infinity type modulo the forced vector-Koszul subspace into the quotient detected by the fixed row above.

The forced family $u_1(v)=v\xi$, with $\xi$ in the one-singleton sector at $j$, realizes every inside value $z_jw$ and satisfies the actual infinity equation. Subtracting it and using the preceding evaluation injection proves

$$
\boxed{
u_1\in\mathcal I_\alpha\text{ of type }V_{\{j\}},\qquad
C_vu_0=B_{\beta,v}u_1(v)
\quad\Longrightarrow\quad
u_1(v)=v\xi
\text{ for some }
\xi\in\langle e_j,f_j\rangle\otimes(T_{[n]\setminus\{j\}})_{s-1}.
}
\tag{17}
$$

Thus the mixed equation removes the quotient of an isolated one-singleton infinity type by its vector-Koszul subspace. The hypothesis excludes higher odd singleton types: their coefficient weights may interact with the selected $\beta$ block, so (17) is not a classification of a general leading term.

## Remaining branch

The theorem removes the full paired-coefficient branch of a linear leading term, including all linear multiples of a paired constant primitive kernel vector. It does not say that every actual linear infinity solution belongs to this branch. The nonpaired components in the [actual linear infinity intersection](20261027-diagonal-linear-infinity-intersection.md), and their mixed and quadratic compatibility with the same $\beta$, remain to be eliminated.

In particular, (16) removes the previously identified ordinary annihilator obstruction without promoting the explicit orientation witness (13) to a full raw linear-kernel witness. Generic degree-one kernel vanishing and RC remain open.
