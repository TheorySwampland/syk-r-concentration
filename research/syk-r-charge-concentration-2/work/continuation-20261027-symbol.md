# Strong symbol and collective rank continuation

Date: 2026-10-27. Author: Lacia research team.

The exact [Physics Atlas #39 proposition](../input/39-syk-r-charge-concentration.md) remains **neither proved nor refuted**. The objective still covers every odd $q\ge3$, every $N\ge q$, and the full complex coefficient spaces. This batch proves the strong-symbol socle theorem on the actual Hodge coefficient family for every odd $q\ge9$, determines every nonprincipal endpoint centralizer, and obtains an unconditional positive-fraction bound for the secondary rank. It also identifies the full primitive curvature with the raw quadratic-generator dual and gives exact reductions for the remaining critical Wick blocks. No complete RC range is added. These results await independent review.

The [unit entry](../ENTRY.md) was reread in full. Work stayed in this unit, used no finite exterior instance, enumeration, or numerical rank certificate, and kept independent review to the requested minimum. The preceding state is the [Hodge and constant-block continuation](continuation-20261027-hodge.md).

## Strong symbol

Put $q=2s+3$, $s\ge3$, $\dim W=6s+6$, and $E=\Lambda W$. Fix a compact Hodge splitting $W=X\oplus Y$ with $\dim X=\dim Y=3s+3$ and symplectic form $L$ of type $(1,1)$. The [strong-symbol theorem](20261027-hodge-strong-symbol-socle.md) proves that a nonempty open in the actual primitive coefficient space $\mathcal A=P_L^{s+1,s+1}$ satisfies

$$
\boxed{\operatorname{Soc}\bigl(E/(L^s,\alpha)\bigr)_{4s+1}=0.}
\tag{1}
$$

The open meets the compact-real coefficient form and can be intersected with the established same-family forced-kernel open. Equivalently, if $F=E/(L^s)$ and a linear family $u:W\to F_{2s}$ satisfies

$$
vt=\alpha u(v)\quad\text{in }F_{4s+2},
\qquad t\in F_{4s+1},
\tag{2}
$$

then there is a single $w\in E_{2s-1}$ with

$$
\boxed{t=\alpha w,\qquad u(v)=vw\text{ in }F.}
\tag{3}
$$

The [deleted Hodge injection](20261027-deleted-hodge-primitive-injection.md) supplies the key new input. After deleting a pure vector $e\in X$ and its dual partner, the remaining space has Hodge dimensions $3s+2$, and one actual coefficient restricts to the independent primitive slots

$$
A\in P^{s+1,s+1},\qquad B\in P^{s+1,s}.
$$

Their joint top multiplication map on

$$
\Lambda^{2s-1}V\oplus
\bigl(\Lambda^{2s}V/\mathbb CL_V^s\bigr)
$$

is generically injective for every $s\ge3$. Nonzero actual couplings and a strict coefficient-Gram inequality prove this without replacing the coefficient slots by arbitrary matrices. Consequently $\alpha u\in(e,L^s)$ forces $u\in eE_{2s-1}+\mathbb CL^s$.

A finite cubic interpolation set of pure vectors gives divisibility on all of $X$ and all of $Y$. Partial vector-Koszul exactness then gives $u(x)=xw_X$ and $u(y)=yw_Y$. The exact edge annihilators are

$$
\operatorname{Ann}_X(F_{4s+1})
=L^{s-2}\Lambda^{2s+5}X,\qquad
\operatorname{Ann}_Y(F_{4s+1})
=L^{s-2}\Lambda^{2s+5}Y.
\tag{4}
$$

Their Hodge bidegrees cannot occur in $\alpha E_{2s-1}$, so they contribute no residual term. This proves (1)--(3). Frobenius duality also gives, for $J=\operatorname{Ann}_E(L^s,\alpha)$,

$$
\boxed{J_{q+2}=WJ_{q+1}\qquad(q\ge9\text{ odd}).}
\tag{5}
$$

The two smaller values $q=5,7$ are outside this deleted-injection estimate. More importantly, (1) closes the previously isolated strong-symbol quotient; it does not show that arbitrary raw linear infinity data satisfy (2).

## Raw symbol and sign

For the raw equation, write $P(v)=C_\alpha u_1(v)$. Its retained condition is $\alpha\rho_vP(v)=0$, with the same $v$ in both factors. The [Gaussian symbol calculation](20261027-hodge-linear-symbol-gram-table.md) gives, at odd total rotation weight $t$,

$$
Q_t(P)
=-t\bigl(\|P_X\|^2-\|P_Y\|^2\bigr)
-\|\varepsilon_0P\|^2-\|D_JP\|^2.
\tag{6}
$$

Every actual raw solution satisfies $Q_t(P)=0$. The complete spectrum on the primitive symbol space is

| Symbol summand | Eigenvalue |
| --- | ---: |
| Two strong-symbol primitive graphs | $0$ |
| Orthogonal higher primitive graph | $-(2s+5)$ |
| Orthogonal lower primitive graph | $-(4s+5)$ |
| Pure $X$-input hook | $-t$ |
| Pure $Y$-input hook | $+t$ |

The higher graph is absent at $s=1$. For every $s\ge2$, an explicit actual compact-real primitive Hodge coefficient produces both signs after pullback by $C_\alpha$. The signs persist on a real neighborhood meeting the known multiplication-injective open. Thus the necessary quadratic identity (6) does not become definite merely by imposing actual coefficient multiplication or its injectivity.

This is an obstruction to that positivity argument, not a nonstrong raw solution. The remaining target is the implication from the complete raw or mixed pencil equations to (2), with their same coefficients retained.

## Full endpoint equation space

Use endpoint notation $p=2m+1$, $\dim H=6m+4$, $Y=\Lambda^{2m}H$, $a_0=\omega^m$, and

$$
J_a=(\omega^{m+1}\wedge-)^{-1}(\omega a\wedge-)
\quad\text{on }\Lambda^pH.
$$

The [same-level centralizer theorem](symplectic-same-level-centralizer.md) proves the exact statement

$$
\boxed{\{b\in Y:[J_a,J_b]=0\}
=\operatorname{span}(a_0,a)
\qquad(a\notin\mathbb Ca_0).}
\tag{7}
$$

Its highest-symbol component has no decomposable kernel: a ratio of two Plücker sections with zero horizontal derivative on the isotropic Grassmannian is constant, because the horizontal distribution and its brackets generate the tangent bundle. A uniform exterior coefficient shows that the actual commutator has a nonzero component in precisely that representation. The established distinct-level argument then removes lower symbols.

For every nonprincipal $a$, the entire scalar system $S_\beta(a,b)=0$ therefore has exactly $\dim Y-2$ independent quadrics. This equation count alone does not determine its height. The [quadratic-plane calculation](symplectic-quadratic-plane-height-obstruction.md) proves a strict failure of complete-intersection height for the actual symbol $a=ef(\omega')^{m-1}$. An invertible linear coefficient decomposition $\beta=P+A$ with $P\in P_{\omega'}^pH'$ changes the full system into

$$
\omega AP=0.
\tag{8}
$$

It vanishes on the linear space $P=0$, whose codimension is

$$
\boxed{\rho_m
=\frac{m+1}{3m+2}\binom{6m+4}{2m+1}
<\dim Y-2\qquad(m\ge2).}
\tag{9}
$$

This small symbol family is already excluded from the generic radical by earlier incidence results. It shows why a full proof must compare actual equation height with symbol-stratum dimension, rather than infer height from (7).

## Secondary source annihilation

Put $N=3q-3$, $E=\Lambda W$, and retain the actual middle isomorphism $H:E^{q+1}\to E^{2q-4}$ and secondary map

$$
S_{H,\eta}=\eta H^{-1}\eta:E^{q-4}\to E^{2q+1}.
$$

Let $K=\ker S_{H,\eta}$, $\tau=\operatorname{rank}S_{H,\eta}$, and let $\mathcal D_1$ be the literal first primitive correction. The [source-annihilation theorem](secondary-source-annihilator-shadow-bound.md) proves

$$
\boxed{K\mathcal D_1=0,\qquad
E^{q-1}\mathcal D_1\subseteq K^\perp,\qquad
\dim K^\perp=\tau.}
\tag{10}
$$

The identity follows from the actual source conormal relation $cd'+c'd=0$. In a correction $z=\sum_i v_id_i+\eta b$ with $\sum_i v_ic_i=Hb$, both boundary terms cancel exactly after multiplication by any $c\in K$. It holds for generic actual pairs and for generic $\eta$ at a fixed symplectic-power $H$.

Set

$$
B=\binom{N}{q-4},\quad
\Gamma_q=3B-\binom{N}{q-3}+\binom N2-9.
$$

The established cubic cohomology shadow gives $\dim\mathcal D_1\ge\max(0,\Gamma_q-3\tau)$. Exterior Kruskal--Katona applied to (10) gives the collective inequality

$$
\boxed{
\operatorname{Sh}_{2q-5,q-4}
\bigl(\max(0,\Gamma_q-3\tau)\bigr)\le\tau.
}
\tag{11}
$$

Unlike the earlier corrected-shadow bound, this eliminates the unknown correction dimension between two proved inequalities. Its uniform consequences include

$$
\boxed{
\tau\ge\binom{N-6}{q-4}\quad(q\ge29\text{ odd}),\qquad
\tau\ge\binom{N-5}{q-4}\quad(q\ge53\text{ odd}).
}
\tag{12}
$$

The full implicit inequality also proves

$$
\liminf_{\substack{q\to\infty\\q\text{ odd}}}
\frac{\tau}{B}\ge t_*=0.16679079456\ldots,
\qquad
t_*=\left(\frac{1-3t_*}{64}\right)^{\log(3/2)/\log3}.
\tag{13}
$$

The defining root is unique in $(0,1/3)$. This is a positive fraction of the complete source, not secondary minimality; $K=HW$ remains unproved.

Two separate calculations delimit possible ways to remove the remaining correction. The [coordinate rigidity theorem](stationary-coordinate-rigidity.md) shows that, for one generic $\eta$ and uniformly in $H$, a coordinate motion combined with the exact gauge $\eta\mapsto\eta+H\tau$ can fix $\eta$ only while scaling $H$. It does not classify other stationary directions. The [corrected conjugation calculation](secondary-corrected-conjugation-sign.md) proves that ordinary conjugation gives an indefinite actual cohomology pairing, even inside one bidegree. Its edge derivative retains one positive and one negative primitive channel. Globally positive ambient conjugation preserving all cycles is also impossible because nonzero boundaries would be null. Positivity on harmonic representatives or on the actual derivative span is still open.

## Full curvature and moving relation

For a balanced $\gamma\in\Lambda^qR$, $\dim R=3q-2$, and a nonzero column class $[b]\in H_\gamma^{q+1}$, use its full cohomological annihilator $\mathfrak a_b=\operatorname{Ann}_E([b])$. The [full-annihilator theorem](20261027-full-annihilator-and-raw-curvature.md) proves that all primitive relation curvature is generated in degree $q$. That generating space is exactly

$$
\boxed{
U_b=V_b
=\operatorname{span}\{x\Gamma^{-1}(xGb):
x\in R,\ G\in E_{q-3}\}
\cong(\mathcal P_b)_2^*,
}
\tag{14}
$$

where $\Gamma=\gamma\wedge:E_{q-1}\to E_{2q-1}$ and $\mathcal P_b$ is the actual raw factor module. Moreover

$$
\boxed{V_b\not\subseteq\mathbb C\gamma.}
\tag{15}
$$

The degree bound on the next relation module is essential: if every curvature value were scalar-principal, its scalar map would extend over the free module in a negative degree and would vanish. Frobenius extension of the resulting primitive map would then make $b$ a boundary. Equation (15) gives a nonzero cohomology value; it does not assert $V_b\cap\mathbb C\gamma=0$.

The [projected relation calculation](20261027-projected-relation-image-size.md) shows why counting all compensating directions cannot settle the moving incidence. With $J$ the multiplier kernel, $A=\operatorname{Ann}(\gamma)^q$, $C=A\cap\operatorname{Ann}(b)^q$, and $\widehat B=bA$, the actual projected map satisfies

$$
\boxed{\operatorname{coker}\nu_b=JA/JC,\qquad
\operatorname{rank}\nu_b=r\dim J-\dim(JA/JC).}
\tag{16}
$$

Its cokernel differs from the corresponding cohomological motion quotient by a literal boundary correction of dimension between zero and $r$. In the current conditional actual interval $q(q-3)+1\le r\le q^2-9$, odd $q\ge9$, one already has

$$
\operatorname{rank}\nu_b>\dim E_q.
\tag{17}
$$

Thus its ambient dimension cannot be bounded by a small polynomial or used to defeat all coefficient motion. The needed question is whether the specific curvature in (14) survives on $\ker\nu_b$, or fails to factor through the motion directions permitted by the actual incidence. Equations (14)--(17) supply no projected $9\rho$ estimate.

The [absorption support refinement](actual-absorption-image-plane-support-20261027.md) strengthens a different actual constraint. For odd $q\ge19$ in the established rank interval, nonzero absorption forces an exact-rank $j\le3$ relation family of affine dimension at least $j(2q-2)+1$. If, additionally, the fraction-field saturation of the raw module has no degree-one vectors, the rank-two image planes are dense when the first-colon dimension is $2q$, and a rank-two or rank-three image-plane family has codimension at most two when it is $2q+1$. These give actual raw generic-rank bounds $2q-3$ and $2q-5$, respectively. The degree-one saturation hypothesis is unproved and is retained explicitly; these conditional constraints do not exclude absorption.

## Critical split core

For $q=2m+1$ and body dimension $2q$, the [split-core reduction](20261027-critical-split-core-schur.md) takes one actual skew matrix of two-forms

$$
\beta=\begin{pmatrix}K&v\\-v^{\mathsf T}&0\end{pmatrix},
\qquad
K=\operatorname{diag}(J\omega_1,\ldots,J\omega_m).
$$

Here $J$ is the standard two-by-two alternating matrix. One nonempty open in the core forms makes every compound core block nonsingular. The entire remaining $s$th Wick block is the exact quadratic Schur pencil

$$
\boxed{S_s=D_s+B_s^{\mathsf T}A_s^{-1}B_s,\qquad
\operatorname{corank}M_s=\operatorname{corank}S_s.}
\tag{18}
$$

Every inverse is an ordinary inverse between specified exterior degrees. Formal inversion of body forms would incorrectly erase the retained commutator. Each odd Schur pencil has its fixed canonical vector, independent of the free row $v$.

The [first-block theorem](20261027-first-wick-primitive-commutator.md) identifies the exact common radical over all free-row choices:

$$
\bigcap_v\ker S_1(\omega,v)
=\bigcap_{i=1}^m\omega_i\Lambda^{q-3}B.
\tag{19}
$$

It also disproves a reduction of the primitive commutator to the Lie bracket of the associated symplectic self-adjoint endomorphisms. The common radical in (19) is not the asserted radical of one generic member.

For the [second block](20261027-second-wick-symplectic-incidence.md), the exact full Gram map is $\Xi\mapsto\Xi\beta$ into the trace symplectic space. It is injective throughout the split-core open for every free row. After projection away from the nonsingular core, its corrected residual map is still injective, and

$$
\operatorname{corank}M_2
=\dim\bigl(\operatorname{im}N_{K,v}
\cap(\operatorname{im}N_{K,v})^\perp\bigr).
\tag{20}
$$

The remaining issue is the symplectic radical of this actual embedded image. The existing constant bound for the high odd block is retained, but no small-corank $M_1$ or $M_2$ witness, and no full critical seed, is obtained.

## Paired coefficient restriction

The [primitive paired harmonic theorem](20261027-primitive-paired-harmonic-kernel-cap.md) works inside the same restricted coefficient space used by the compact paired constant witness. For $p=s+1$, let $a=\dim\mathcal P_p$, $c=\dim\mathcal P_{p+1}$, and $\kappa=ac/(a+c)$. One generic primitive paired coefficient injects every selected sum of source harmonic pieces whose total dimension is at most $\kappa$. In particular, it injects the entire $L$-divisible reduced prefix for every $s\ge1$, and separately the highest harmonic piece for $s\ge5$. Their possible image intersection remains unproved.

The [generic power detection theorem](20261027-generic-power-normal-detection.md) also moves beyond the preceding moment-plane obstruction. For $p\ge3$, the actual coefficient-to-normal map at the bottom source $w_0=A^{p-2}$ has rank at least $\binom{3p-1}{p-3}+1$, and a generic second power $B^p$ detects this source. It does not detect every source with that one power or prove normal-map injection.

The earlier [full even primitive note](20261027-full-even-primitive-injection.md) has been reconciled with the preceding corank-two row theorem: its full-source injection is an independent derivation of an already established result. The newer Hodge restriction and deleted-map compatibility are the additional same-family inputs used in (1); the repeated unrestricted injection is not counted as another removed obstruction.

## Remaining target

The strongest new closure is (1): for odd $q\ge9$, the actual strong-symbol residual on the successful forced-coefficient family vanishes. The immediate fixed-column target is now the raw-to-strong implication, with the mixed odd coefficient retained if needed. The endpoint route has the exact full equation count and needs stratified height. The secondary route has the collective rank inequality (11) and still needs minimality or the final off-center pairing. The balanced route needs the specific curvature obstruction on admissible kernel motion. The critical route needs nondegeneracy of the lower quadratic Schur pencils.

All these remaining statements concern the original actual coefficients. None follows merely from the equation count, a zero common radical, an injective Gram embedding, or a nonzero curvature value. The universal RC proposition remains the unchanged goal.
