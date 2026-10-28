# Integrability of the actual common-radical primitive

Date: 2026-10-28. Status: the secondary class, coefficient derivative identity, literal annihilator restriction, and transport interpretation below are proved. They give a concrete linear-syzygy and mixed-transport target. They do not exclude those syzygies or prove a primitive injection. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The frozen [primitive continuation](radical-primitive-continuation.md) supplies the intrinsic map $\kappa$ and its actual primitive formula. This note works directly with local sections of the old-even common radical under full coefficient variation. It does not repeat the generator-gap law or replace the coefficient actions by unrelated matrices.

## Local actual setup

Let $q\ge5$ be odd and let C lie in a nonempty full-coefficient open of even-dimensional RC coefficients. Write

$$
N=2p+q-1,\qquad t=p+q-1,\qquad
A=H_C^p,\quad J=H_C^{p+1},
\qquad S=\operatorname{Soc}(H_C)^{t-1}=G_1^*.
$$

Shrink the open so that all cohomology ranks and the common-radical rank are constant. Thus

$$
P_0(C)=\{a\in A:aA=0\text{ literally}\}
$$

is a vector bundle. The lower gap below p is retained. Put $\mathcal B=E_{q-1}$, where $E=\Lambda V$, and write $\overline A=A/P_0$.

For $a\in P_0$, every $B\in\mathcal B$ has an actual primitive

$$
\boxed{C\rho_a(B)=Ba,\qquad \rho_a(B)\in E_{p-1}.}
\tag{1}
$$

It is unique modulo a C-boundary because $H_C^{p-1}=0$. A fixed local linear section of C-multiplication makes these primitives linear in a and B. Changing the section does not change any cohomology class below.

Let $a(C)$ be a local section of $P_0(C)$, with a local cycle lift. For an actual coefficient direction $\Delta\in E_q$, denote its derivative by $a_\Delta$. Then

$$
Ca_\Delta=-\Delta a,
\qquad
B a_\Delta=\Delta\rho_a(B)+C\partial_\Delta\rho_a(B).
\tag{2}
$$

The second equation differentiates the same boundary identity (1); the old coefficient C occurs at every occurrence.

## The secondary coefficient class

Define

$$
\boxed{
\Omega_a(B,B')=
[B\rho_a(B')-B'\rho_a(B)]
\in H_C^{t-1}=J^*.}
\tag{3}
$$

This is alternating in B and $B'$ and linear in a. It is a C-cycle because the two even coefficients commute. Changing a primitive by a C-boundary changes (3) by a boundary. Changing a by $C\gamma$ changes its primitives by $B\gamma$, whose contribution cancels in (3). Thus $\Omega_a$ is intrinsic.

For $v\in V$ and $B'\in\mathcal B$, the difference

$$
a_{vB'}-v\rho_a(B')
$$

is a C-cycle. Its class modulo $P_0$ defines

$$
\boxed{
u_{v,B'}(a)=
[a_{vB'}-v\rho_a(B')]mod P_0
\in\overline A.}
\tag{4}
$$

This normal derivative is independent of the local section of $P_0$ extending a: changing that section changes the derivative by a class in $P_0$. It is also independent of the boundary lift. If a is changed by $C\gamma$, its derivative gains $(vB')\gamma+C\partial_{vB'}\gamma$, while $v\rho_a(B')$ gains $(vB')\gamma$; the remaining term is a boundary. Thus (4) is intrinsic and linear in a, v, and $B'$.

Substitute (4) into (2) with $\Delta=vB'$. It gives the exact actual normal equation

$$
\boxed{
B\,u_{v,B'}(a)=-v\,\Omega_a(B,B')
\quad\text{in }H_C^t=A^*,\qquad B\in\mathcal B.}
\tag{5}
$$

The action on $\overline A$ is well defined because every B kills $P_0$. Unlike the target identification for $\kappa$, equation (5) uses extension of a as a common-radical section under arbitrary coefficient directions.

## The actual linear kernel section

Alternation in (3) gives

$$
\boxed{
B u_{v,B}(a)=0,\qquad
B u_{v,B'}(a)+B'u_{v,B}(a)=0.}
\tag{6}
$$

Consequently, for each a and v, the linear map $B\mapsto u_{v,B}(a)$ is a degree-one polynomial kernel section of the full actual even action. More precisely, define

$$
\mathcal T_C=
\left\{f\in\operatorname{Hom}(\mathcal B,\overline A):
Bf(B)=0\text{ for every actual }B\in\mathcal B\right\}.
\tag{7}
$$

The polarized equation in (6) is equivalent to the defining equation in (7). The derivatives give a canonical linear map

$$
\boxed{P_0\otimes V\longrightarrow\mathcal T_C,
\qquad a\otimes v\longmapsto(B\mapsto u_{v,B}(a)).}
\tag{8}
$$

This is a syzygy space for the actual Frobenius family on $\overline A$, whose common radical is zero by definition. The fact that its common radical is zero does not itself prove $\mathcal T_C=0$.

Equation (5) also gives an exact equivalence, for a fixed a:

$$
\boxed{
u_{v,B'}(a)=0\text{ for all }v,B'
\quad\Longleftrightarrow\quad
\Omega_a(B,B')\in S\text{ for all }B,B'.}
\tag{9}
$$

Indeed S is the common kernel of all vector actions on $H_C^{t-1}$, and the joint B action is injective on $\overline A$. Thus the class of $\Omega_a$ modulo S is precisely the remaining mixed normal obstruction.

In particular, an actual theorem excluding the linear syzygies (7) would imply the right side of (9) for every $a\in P_0$. This is a sufficient new target, not an established generic rank assertion. As a special conditional case, if the generic B radical equals $P_0$, then (6) forces the linear section to vanish on a nonempty B-open, hence identically. No uniform endpoint selector is inferred from that conditional case.

## A literal annihilator restriction on the secondary class

Let $R_B=\ker(B:A\to A^*)$. Pair (5) with any $r\in R_B$. The left side pairs to zero by Frobenius symmetry, so

$$
\operatorname{top}(v\Omega_a(B,B')r)=0
\qquad(v\in V).
$$

The product $\Omega_a(B,B')r$ is a literal form of degree $N-1$, independent of cycle representatives. Its pairing with every vector is zero, hence the form itself is zero. Interchanging B and $B'$ gives

$$
\boxed{
\Omega_a(B,B')(R_B+R_{B'})=0
\quad\text{literally}.}
\tag{10}
$$

Equivalently,

$$
\Omega_a(B,B')\in
\bigl(VR_B+VR_{B'}\bigr)^\perp\subseteq J^*.
$$

This retains the full actual radicals, rather than only $P_0$. In particular every secondary class annihilates $P_0$ literally. It need not annihilate all of A; the latter is exactly membership in the primitive socle S.

## Koszul polarization and the vertical primitive action

For an actual $D\in E_{q-2}$, the accepted primitive formula is

$$
\kappa(Da)(v)=-[v\rho_a(vD)].
$$

The coefficient direction $v(vD)$ is zero, so (4) gives

$$
\boxed{u_{v,vD}(a)=\kappa(Da)(v)\bmod P_0.}
\tag{11}
$$

More generally, $vwD+wvD=0$ and hence

$$
\boxed{
u_{v,wD}(a)+u_{w,vD}(a)
=\kappa(Da)(v+w)-\kappa(Da)(v)-\kappa(Da)(w)
\bmod P_0.}
\tag{12}
$$

The kernel of the wedge map

$$
V\otimes E_{q-1}\longrightarrow E_q
$$

is the image of $\operatorname{Sym}^2V\otimes E_{q-2}$ under $vw\otimes D\mapsto v\otimes wD+w\otimes vD$. This is the first ordinary exterior Koszul relation; it can also be checked on coordinate monomials. Therefore (12) proves the exact descent criterion

$$
\boxed{
u_a:V\otimes E_{q-1}\to\overline A
\text{ factors through }E_q
\quad\Longleftrightarrow\quad
\kappa(Da)\in\operatorname{Sym}^2(V^*)\otimes P_0
\text{ for every }D.}
\tag{13}
$$

If $\mathcal T_C=0$, equations (8), (11), and (13) imply this primitive invariance. The converse need not follow from these equations: descent to coefficient directions allows a nonzero normal derivative on $E_q$ itself. Thus the polarized $\kappa$ restriction measures only one part of the full mixed obstruction $\Omega\bmod S$.

## Exact transport with one fixed B

There is a concrete transport behind (4). Fix B and take $r\in R_B(C)$, represented by a cycle r with

$$
Br=C\rho_r(B).
$$

For a vector parameter $z\in V$, put $C_z=C+zB$. On the open where the lower gap remains valid, define

$$
\boxed{r_z=r+z\rho_r(B).}
\tag{14}
$$

Then

$$
C_z r_z=0,\qquad B r_z=C_z\rho_r(B).
\tag{15}
$$

Indeed $C(z\rho)=-zC\rho$, while the repeated z term is zero. Thus (14) maps $R_B(C)$ to $R_B(C_z)$ and leaves the primitive $\rho_r(B)$ unchanged. Its inverse uses $-z$, and successive parameters add.

The map is independent of representatives. Replacing r by $r+C\gamma$ and its primitive by $\rho+B\gamma$ changes (14) by $C_z\gamma$. Replacing $\rho$ by $\rho+C\eta$ changes (14) by $zC\eta=-C_z(z\eta)$, again a boundary. Hence this is a canonical additive transport on the pullback family over the vector parameter z.

If $V\to E_q$, $z\mapsto zB$, is injective, it identifies that pullback with the actual coefficient slice $C+VB$. The transport is then a flat connection on its kernel bundle, and (4) is exactly the normal derivative of $P_0$ inside this flat bundle. Such B form a nonempty open: a symplectic power $B=\omega^{(q-1)/2}$ has injective vector multiplication since $N\ge q+1$.

For a degenerate B, that identification must not be made. A vector with $zB=0$ acts vertically on the fixed fiber by $r\mapsto r+z\rho_r(B)$. For $B=vD$ and $z=v$, its action on a common-radical class is

$$
a\longmapsto a-\kappa(Da)(v).
\tag{16}
$$

Thus (11)--(13) identify the precise failure of this vertical action to preserve $P_0$. The primitive obstruction is not erased by treating a zero coefficient direction as zero transport.

For one injective B-slice, the induced covariant derivatives commute because the transports (14) add. For two different B-slices, the derivative $u_{w,B'}(a)$ need not even belong to $R_B$: equation (5) measures its failure by $-w\Omega_a(B,B')$. Membership for all w is equivalent to $\Omega_a(B,B')\in S$. This is the precise obstruction to combining the natural single-slice transports on the common radical.

## A further full-coefficient primitive identity

There is also a literal constraint using all C-directions. For $a,a'\in P_0$, differentiate

$$
\operatorname{top}(B a(C)a'(C))=0
$$

in an arbitrary direction $\Delta\in E_q$. Use $Ca_\Delta=-\Delta a$, $Ca'_\Delta=-\Delta a'$, and the two boundary identities in (1). The result is

$$
\operatorname{top}\!\left(
\Delta\,[\rho_a(B)a'+(-1)^p a\rho_{a'}(B)]
\right)=0
\qquad(\Delta\in E_q).
$$

The bracket has degree $2p-1=N-q$, so perfect ambient top pairing proves

$$
\boxed{\rho_a(B)a'+(-1)^p a\rho_{a'}(B)=0
\quad\text{literally for all }a,a'\in P_0, B\in E_{q-1}.}
\tag{17}
$$

When p is even, this includes $a\rho_a(B)=0$. The identity is independent of primitive choices because a C-boundary times a cycle is zero. It is a constraint on the actual first primitives, beyond the original zero product $P_0A=0$.

## Remaining actual obstruction

The new information is the secondary class (3), its full-radical annihilator (10), the degree-one kernel section (7)--(8), and the primitive product identity (17). The quotient $\Omega\bmod S$ is the exact obstruction appearing in the normal coefficient derivative, while the polarized $\kappa$ map is its restriction to the first Koszul coefficient relations through (12).

A proof that the actual syzygy space $\mathcal T_C$ vanishes would force $\Omega$ into S and make all quadratic primitive obstructions $P_0$-valued. Such a proof is not supplied here. Even that invariance would require a further rank argument to obtain one D injecting $P_0$ into $G_1^*$. No sign for the primitive dimension defect, endpoint bound, or all-dimensional RC conclusion is claimed.
