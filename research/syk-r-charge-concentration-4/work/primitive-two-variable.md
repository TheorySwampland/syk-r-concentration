# Primitive propagation through the full two-variable extension

Date: 2026-11-01. Status: the initial-layer factor theorem, next-degree action floor, exact new-bottom description, and propagation theorem below are proved by the displayed derivations; independent review is pending. The bound is on the common kernel of two actual multipliers, not on either individual radical. No uniform bound on that common kernel or complete RC theorem is claimed.

The unit entry was reread in full. Inputs are the accepted [primitive target theorem](../../syk-r-charge-concentration-3/work/primitive-target-generation.md), [lowest-degree factor theorem and actual action floor](../../syk-r-charge-concentration-3/work/radical-action-stratum.md), and the [full secondary formula](all-dimension-secondary.md). The two primary multipliers, the $xyE$ term, and all primitive corrections remain actual throughout. No finite physical-parameter calculation is used.

## Setup

Let $q\ge3$ be odd, let $p\ge1$, and let

$$
\dim W=n=2p+q-1,\qquad
H=H_{C_0},\qquad
\operatorname{supp}H\subseteq[p,p+q-1].
$$

Assume $H$ is generated in degrees $p,p+1$. Write

$$
U=H^p,\qquad J=H^{p+1},\qquad
T=H^{p+q-2}\cong J^*,\qquad
H^{p+q-1}\cong U^*,
$$

and let

$$
P_0=\{u\in U:uU=0\text{ literally}\},\qquad
G_1=J/(WU),\qquad G_1^*=(WU)^\perp\subseteq T.
$$

Fix arbitrary actual even multipliers $B_0,B_1\in\Lambda^{q-1}W$, and put

$$
K=\ker\overline B_0\cap\ker\overline B_1\subseteq U,
\qquad k=\dim K.
$$

Vary the actual odd coefficient $E\in\Lambda^{q-2}W$ in

$$
C=C_0+xB_0+yB_1+xyE,
\qquad \dim(W\oplus\langle x,y\rangle)=n+2.
\tag{1}
$$

Use the sign convention from [the secondary note](all-dimension-secondary.md): if $C_0u=B_0\alpha$ and $C_0v=B_1\alpha$, then

$$
\delta_{B_0,B_1}([\alpha])=[B_0v-B_1u],\qquad
\Theta=\delta_{B_0,B_1}+\overline E:K\to T.
\tag{2}
$$

The exact bottom group is $H_C^p=\ker\Theta$. Suppose for the moment that $\Theta$ is injective, and write

$$
\mathcal I=\Theta(K)\subseteq T,\qquad
J_0=\mathcal I^\perp\subseteq J.
\tag{3}
$$

Then $\dim\mathcal I=k$ and $J_0$ has codimension $k$. The finite two-variable filtration and top duality make the new cohomology concentrated in $[p+1,p+q]$.

## The factor theorem extends through the initial layer

The following extension of the accepted lowest-degree factor theorem is useful for the next generator degree.

**Initial-layer factor theorem.** Let $C_0\in\Lambda^qW$ have $H_{C_0}^j=0$ for $j<p$, without a genericity hypothesis. For

$$
p\le d\le p+q-3
$$

and any linear subspace $L\subseteq W$ of dimension $s$, multiplication by $\det L$ gives a canonical isomorphism

$$
\boxed{
\det L\otimes H_{\overline C_L}^{d-s}(W/L)
\xrightarrow{\sim}
\operatorname{Ann}_{H_{C_0}^d}(L).}
\tag{4}
$$

In particular, for nonzero $a\in H_{C_0}^d$,

$$
\boxed{\dim\{w\in W:wa=0\text{ in }H\}\le d.}
\tag{5}
$$

**Proof.** For one vector $v$, write $C_0=A+vB$ on $W=W'\oplus\mathbb Cv$ and put $M=H_A(W')$. The accepted cone argument from the lower gap gives $M^r=0$ for $r<p-1$. In the cone sequence, the kernel of the map induced by multiplication by $v$,

$$
\iota:M^d\longrightarrow H_{C_0}^{d+1},
$$

is $B M^{d-q+1}$. It vanishes because $d-q+1\le p-2$. Likewise $\iota:M^{d-1}\to H_{C_0}^d$ is injective because its incoming space is $B M^{d-q}=0$. Since the action of $v$ on $H_{C_0}^d$ factors as restriction to $M^d$ followed by the first injective map, its kernel is exactly $v\otimes M^{d-1}$.

For a remaining vector $w\in W'$, multiplication of $v\otimes\beta$ by $w$ vanishes precisely when $w\beta=0$ in $M^d$, using the same injectivity. The quotient has lower gap $p-1$, and the degree has changed from $d$ to $d-1$, so the inequality $d\le p+q-3$ persists. Iterating proves (4). The map is the intrinsic wedge-with-$\det L$ map; changes of lifts or complements do not affect it. Applying it to the full linear annihilator proves (5), since negative-degree cohomology vanishes. $\square$

For $q=3$ this theorem covers only degree $p$. For every odd $q\ge5$ it also covers $J=H^{p+1}$, which is the new input below.

## The next-degree product action has a larger floor

Assume now $q\ge5$, and take $0\ne a\in J$. Define the literal product spaces

$$
V_1(a)=\{\star(au):u\in U\}\subseteq\Lambda^{q-2}W^*,
\qquad
V_2(a)=\{\star(aj):j\in J\}\subseteq\Lambda^{q-3}W^*.
\tag{6}
$$

Their actual multiplication relation is $\partial V_1(a)\subseteq V_2(a)$, since $WU\subseteq J$. The coefficient-action rank

$$
\rho_2(a)=\operatorname{rank}\left[
\Lambda^{q-3}W\longrightarrow T,\quad D\longmapsto Da
\right]
$$

equals $\dim V_2(a)$ by top duality.

The full linear annihilator of $a$ is exactly the common contraction annihilator of $V_2(a)$. One inclusion follows from the literal product of a cohomological boundary with a cycle. Conversely, if $v$ contracts every member of $V_2(a)$ to zero, it contracts every member of $V_1(a)$ to zero: all contractions of $\iota_vV_1(a)$ vanish by $\partial V_1(a)\subseteq V_2(a)$, and its degree $q-3$ is positive. Two-degree generation gives

$$
H^{p+q-3}=\Lambda^{q-3}W\,U+\Lambda^{q-4}W\,J.
$$

The two contraction conditions say that $va$ pairs to zero with both summands. Perfect cohomological duality therefore gives $va=0$. Combining this exact annihilator identity with (5) yields

$$
\boxed{\dim\operatorname{Supp}V_2(a)\ge n-(p+1)=p+q-2.}
\tag{7}
$$

**Next-degree floor.**

$$
\boxed{aU\ne0\quad\Longrightarrow\quad\rho_2(a)\ge q-1.}
\tag{8}
$$

Choose $0\ne\Omega\in V_1(a)$. Its first contraction space has dimension equal to the essential support of $\Omega$, at least $q-2$, and lies in $V_2(a)$. If $\rho_2(a)=q-2$, this forces $\Omega$ to be a volume form on a $(q-2)$-space and $V_2(a)=\partial\Omega$. That whole space has support only $q-2$, contradicting (7). This excludes equality and proves (8). The result uses the full product space; a single chosen product is not substituted for it.

## Exact description of the new bottom

Put $A^+=H_C^{p+1}$. A cycle of this degree is represented by

$$
\alpha=a+xu+yv+xyw,
$$

where the old degrees are $p+1,p,p,p-1$, respectively. Its four actual equations are

$$
\boxed{
C_0a=0,\quad C_0u=B_0a,\quad C_0v=B_1a,\quad
C_0w+B_0v-B_1u+Ea=0.}
\tag{9}
$$

Both primary actions on $J$ have target above the old window, so the middle two primitives exist for every old class $a\in J$. The last equation induces a map

$$
J\longrightarrow U^*/(\overline B_0U+\overline B_1U)\cong K^*.
$$

With the conventions in (2), it is the negative transpose of $\Theta$. For the secondary terms this follows by moving $C_0$ between the two chosen primitives in the top pairing; the $E$ terms have the same minus sign because $\deg E=q-2$ is odd and the paired old degrees are $p,p+1$. Hence its kernel is precisely $J_0$.

Define the actual relation space

$$
\mathcal L=
\{(u,v)\in U\oplus U:\overline B_0v-\overline B_1u=0\}.
$$

Projection to the old component in (9) gives the exact sequence

$$
\boxed{0\longrightarrow\mathcal L\longrightarrow A^+
\longrightarrow J_0\longrightarrow0.}
\tag{10}
$$

For $a=0$, the last primitive in (9) exists exactly when $(u,v)\in\mathcal L$. Its ambiguity is old cohomology in degree $p-1$, which vanishes. Incoming boundaries introduce no further quotient of $\mathcal L$: successively removing an old boundary from $a$, then from $u,v$, leaves only this same zero lower group. This proves (10) with all primitive and boundary channels retained. In particular $\dim\mathcal L=\dim U+k$.

There is also an exact literal product formula. For two representatives as in (9), with primes on the second one, the coefficients of their product are

$$
\begin{aligned}
1:&\quad aa',\\
x:&\quad ua'+(-1)^{p+1}au',\\
y:&\quad va'+(-1)^{p+1}av',\\
xy:&\quad aw'+wa'+(-1)^p(uv'-vu').
\end{aligned}
\tag{11}
$$

Products of cycles are unchanged by incoming-boundary representatives. Thus a new common-even-radical class is exactly a class whose four expressions (11) vanish against every bottom class in (10). The $w,w'$ terms are actual primitive terms, not freely chosen independent variables.

For completeness, define the primary response intersection

$$
I_{01}=\overline B_0(\ker\overline B_1)
\cap\overline B_1(\ker\overline B_0)\subseteq U^*.
$$

The two projections of $\mathcal L$ have sum $I_{01}^\perp$: their annihilators are respectively $\overline B_1(\ker\overline B_0)$ and $\overline B_0(\ker\overline B_1)$. Therefore (11) implies that the old projection $a$ of every new radical class satisfies

$$
\boxed{aJ_0=0,\qquad aI_{01}^\perp=0\quad\text{literally}.}
\tag{12}
$$

These are actual product restrictions on the new primitive projection. They do not replace the remaining coefficients in (11).

## Generic primitive separation with the secondary term

Assume $P_0=0$. Let $\mu:W\otimes U\to J$ be multiplication. For every $0\ne a\in K$, the coefficient map

$$
E\longmapsto\mu^*(Ea)
$$

has rank at least $q-1$: its dual image is the full first shadow of the old bottom product space $\{\star(au):u\in U\}$, which contains the contraction space of one nonzero $(q-1)$-form. This is the actual projected-action estimate from the accepted primitive-target theorem.

The equation $\mu^*\Theta(a)=0$ is affine in the same actual $E$. Its codimension is that rank when it is soluble, and it can instead be empty. Thus projective incidence gives

$$
\boxed{
P_0=0,\quad k\le q-1
\quad\Longrightarrow\quad
\mu^*\Theta:K\to(W\otimes U)^*
\text{ injective for generic actual }E.}
\tag{13}
$$

In particular $\Theta$ is injective and

$$
\boxed{\mathcal I\cap G_1^*=0.}
\tag{14}
$$

The secondary term is retained in this affine incidence; it is not required to vanish or to have a prescribed rank.

## Propagation with a small common kernel

**Two-variable primitive propagation theorem.** Let $q\ge5$ be odd. Under the setup above, suppose

$$
\boxed{P_0=0,\qquad
\dim(\ker\overline B_0\cap\ker\overline B_1)\le q-2.}
\tag{15}
$$

Then a generic actual $E$ makes (1) concentrated and gives

$$
\boxed{P_0(C)=0.}
\tag{16}
$$

No upper bound on either individual multiplier radical is assumed.

**Proof.** Choose $E$ on the open (13). It gives concentration and primitive separation (14). Let a new common-even-radical class have representative (9), and denote its old projection in $J$ by the same letter $a$.

Equation (12) gives $aJ_0=0$. Hence every actual coefficient action $Da$, $D\in\Lambda^{q-3}W$, belongs to $J_0^\perp=\mathcal I$. Its rank is at most $k\le q-2$. By (8), this forces $aU=0$.

The old primitive submodule $M=\operatorname{Ann}_H(U)$ has its entire socle in degree $p+q-2$, where it equals $G_1^*$, by the accepted two-degree generation argument. Since $a\in M$ and $aJ_0=0$, every multiple of $a$ in that socle lies in both $G_1^*$ and $\mathcal I$. Equation (14) makes every such multiple zero. Every nonzero element of the finite exterior module $M$ has a nonzero socle multiple, so $a=0$ in $J$.

Remove its old boundary by an actual $C$ boundary. The remaining representative has $a=0$, and $u,v$ are old bottom cycles. Multiplying it by bottom lifts of all $j\in J_0$ in (10), the $x,y$ coefficients in (11) give $uJ_0=vJ_0=0$. Consequently the complete actual degree-$(q-2)$ images of both $u$ and $v$ are contained in $\mathcal I$ and have dimension at most $k$.

The accepted old action-rank floor is at least $q$ on every nonzero bottom class outside $P_0$. Since $P_0=0$ and $k\le q-2$, this forces $u=v=0$ in $U$. Remove their incoming boundaries as well. The remaining class is represented by $xyw$ with $C_0w=0$ in degree $p-1$, so it is a boundary. The new radical class is zero, proving (16). $\square$

The theorem controls the full new radical, not merely a chosen projection or a generic vector in it. It derives primitive separation from actual $E$ variation; it does not add that separation as an unproved hypothesis.

Vanishing of the new radical is an open rank condition on the fixed concentrated cohomology stratum. Thus the constructed witness transfers both concentration and $P_0=0$ to a nonempty open of the full new coefficient space. In the all-dimension first-failure induction, the accepted [Cartan generator bound](../../syk-r-charge-concentration-3/work/all-dimension-cartan-obstruction.md#a-conditional-moving-bound-on-every-betti-row) gives no generic generator above degree $p+2$ once all smaller dimensions are concentrated. Intersecting the two opens therefore supplies the next full generic seed with two-degree generation and $P_0=0$. No such generator assertion for every individual structured coefficient is needed.

## Zero common kernel, including the cubic case

There is an unrestricted-order special case that does not use (8).

**Zero-common-kernel theorem.** For every odd $q\ge3$, if $K=0$, then every actual $E$ in (1) gives concentration and $P_0(C)=0$.

Indeed $\Theta$ has zero source, so $J_0=J$ and concentration follows. The old projection $a$ of a new radical class satisfies $aJ=0$. Two-degree generation forces $a=0$: the degree complementary to $a\in J$ is generated by $\Lambda^{q-2}W\,U$ and $\Lambda^{q-3}W\,J$, and the first summand is also killed because $WU\subseteq J$ and $q-2\ge1$. Perfect duality then applies.

After removing $a$, the two old bottom components satisfy $uJ=vJ=0$. The same argument, now using the top degree generated by $\Lambda^{q-1}W\,U$ and $\Lambda^{q-2}W\,J$, gives $u=v=0$. The last lower primitive is a boundary as before. This proves the claim for all $E$, retaining its effect on every chosen lift. In particular the cubic case requires no unsupported next-degree factor theorem.

## The precise next primitive obstruction

At $q\ge5$ and $k=q-1$, the generic primitive separation (13)–(14) still holds. The propagation proof can then fail only through a nonzero old projection $a\in J$ with $aU\ne0$. The exact remaining conditions include

$$
\boxed{
\rho_2(a)=q-1,\qquad
\Lambda^{q-3}W\,a=\mathcal I=\Theta(K),\qquad
aI_{01}^\perp=0.}
\tag{17}
$$

The actual representatives must also satisfy (9) and every coupled product equation in (11). In particular the $aw'+wa'$ primitive contribution has not disappeared. A proof excluding the image coincidence in (17), or controlling that remaining product coefficient, would enlarge (15). It is not supplied by ordinary injection of $\Theta$ alone.

There is also a reason the primary response constraint cannot simply be repaired by an independent projected $E$. The accepted tangent-image theorem gives $K I_{01}^\perp=0$ for a generic actual pair. Hence

$$
E K\subseteq\bigl(W I_{01}^\perp\bigr)^\perp\subseteq J^*.
\tag{18}
$$

So projection of $\Theta K$ against $W I_{01}^\perp$ is governed entirely by the actual secondary term. Treating the $E$ contribution there as an arbitrary independent target map would be false. Equations (17)–(18) identify the unremoved term while preserving the genuine propagation range (15).
