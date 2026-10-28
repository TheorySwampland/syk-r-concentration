# Second-compound variation through the first matrix kernel

Date: 2026-10-28. Status: the first-matrix quotient socle theorem, bottom-generator consequence, and exact alternating-lift reduction below are proved. They do not prove second-compound injection. The final coefficient-variation obligation remains active.

The unit [entry](../ENTRY.md) was reread in full. This note uses the proved [lower-range first-compound injection](pfaffian-matrix-lower-range.md) as an input. It does not revisit the isotropic resonance, axial repair, or body representation decomposition. All entries remain actual exterior two-forms, and every incoming eta boundary is retained.

## Setup and exact primitive

Let $q\ge7$ be odd, $\dim W=n=2q+3$, $\dim U=q$, and $M=H_\eta(W)$ for full generic $\eta\in\Lambda^qW$. Let $\Omega$ be the alternating matrix of independent generic actual two-forms. The input theorem is

$$
\Omega:U\otimes M^b\hookrightarrow U^*\otimes M^{b+2}
\qquad(b\le q).
\tag{1}
$$

Use a fixed coordinate identification of $U$ and $U^*$ solely for matrix notation. A second-compound kernel vector is an alternating matrix $a=(a_{ij})$ with entries in $M^{q-1}$ such that

$$
\Omega a\Omega=0\quad\text{in }M^{q+3}.
\tag{2}
$$

The minus sign between (2) and the convention $\Omega a\Omega^{\mathsf T}$ does not affect its kernel. Since $q-1<q$, every $a_{ij}$ has a unique literal exterior representative, with $\eta a_{ij}=0$. Equation (2) means exactly

$$
\boxed{\Omega a\Omega=\eta\gamma,\qquad
\gamma\in\Lambda^2U\otimes\Lambda^3W.}
\tag{3}
$$

The three-form matrix $\gamma$ is unique because generic eta multiplication is injective on $\Lambda^3W$ in this range. It is alternating because the left side is alternating. It is not set to zero in this argument. The kernel in (2) is precisely $\operatorname{Tor}_1^R(Q_2,M)_{q+3}$ by [the exact compound identification](pfaffian-third-residual.md).

## No early socle in the first matrix quotient

Define the graded exterior modules

$$
K_\Omega^d=\ker\bigl(\Omega:U\otimes M^d\to U^*\otimes M^{d+2}\bigr),
\qquad
C_\Omega^d=\operatorname{coker}\bigl(\Omega:U\otimes M^{d-2}\to U^*\otimes M^d\bigr).
\tag{4}
$$

The following matrix version of the even-multiplier quotient lemma is a consequence of (1):

$$
\boxed{\operatorname{Soc}_{\Lambda W}(C_\Omega)^d=0
\qquad(d\le q).}
\tag{5}
$$

To prove this, choose $x\in U^*\otimes M^d$ representing a socle class. For each $v\in W$ there is a unique $y(v)\in U\otimes M^{d-1}$ with

$$
vx=\Omega y(v).
\tag{6}
$$

Uniqueness follows from (1), and makes $y(v)$ linear in $v$. Wedging (6) by $v$ and using (1) in degree $d$ gives $v y(v)=0$ in $M^d$. If $d<q$, this is literal because there is no incoming eta boundary. If $d=q$, it initially says $v y(v)=c(v)\eta$, componentwise. Wedging by $v$ and using injectivity of $\eta:W\to\Lambda^{q+1}W$ forces $c(v)=0$, so it is again literal.

The degree-one Koszul division identity now gives $y(v)=va$ for a fixed $a\in U\otimes\Lambda^{d-2}W$. Since every $y(v)$ is an eta cycle, every $v$ annihilates $\eta a$. Its degree is below $\dim W$, so $\eta a=0$. Thus $a$ represents a class in $U\otimes M^{d-2}$. Finally, (6) says $x-\Omega a$ is in the socle of $U^*\otimes M$ in degree $d$, which is zero by the accepted low socle theorem. The degrees below two follow directly from the same low-degree vanishing. This proves (5).

There is also a literal polynomial version of (5). Let $A=S_\eta\otimes P_\beta$ be the polynomial ring in all independent coefficients, use the actual universal eta cohomology, and define the same cokernel over $A$. The universal form of (1) makes every $y(v)$ in (6) unique over $A$. For $d<q$ it is a polynomial tuple of literal cycles. At $d=q$, the equation $c(v)v\eta=0$ over the polynomial domain $A[v]$ again forces $c(v)=0$. Koszul division holds over this coefficient ring, and the universal low socle vanishing follows from torsionfreeness in degrees at most $q$. Thus

$$
\boxed{\operatorname{Soc}_{\Lambda W}(\mathcal C_\Omega)^d=0
\quad(d\le q)}
\tag{7}
$$

retains arbitrary polynomial dependence on both coefficient families. This statement does not assume that the cokernel itself is torsion-free.

## The exact duality shift and bottom generator range

The perfect top-wedge pairing on the generic module $M$ pairs degrees $d$ and $n-d$. Since $\Omega^{\mathsf T}=-\Omega$, it gives

$$
\boxed{(C_\Omega^d)^*\cong K_\Omega^{n-d},
\qquad n=2q+3.}
\tag{8}
$$

There is no additional shift by two in (8): the dual of the cokernel target in degree $d$ is the kernel source in degree $n-d$. Equation (1) therefore implies

$$
K_\Omega^d=0\quad(d\le q),
\qquad
C_\Omega^d=0\quad(d\ge q+3).
\tag{9}
$$

Dualizing the vector-action maps also gives

$$
\bigl(\operatorname{Soc}(C_\Omega)^d\bigr)^*
\cong
\frac{K_\Omega^{n-d}}{W K_\Omega^{n-d-1}}.
\tag{10}
$$

Combining (5), (9), and (10), one obtains the new generator constraint

$$
\boxed{K_\Omega\text{ is generated as a }\Lambda W\text{-module
in degrees }q+1\text{ and }q+2.}
\tag{11}
$$

This holds over the full generic coefficient field, so arbitrary rational coefficient-dependent sections are included. The perfect-pairing argument does not assert (11) for the unlocalized polynomial module: dualizing a polynomial cokernel can introduce extension issues, and (9) need not hold before localization. The polynomial socle statement (7) is separate and does not discard that distinction.

## A second-compound class is an alternating lift of bottom generators

For a solution of (2), put

$$
T=a\Omega.
\tag{12}
$$

Every column of $T$ is an element of $K_\Omega^{q+1}$, because $\Omega T=0$ in cohomology. Moreover, the map

$$
\boxed{
\ker(\Lambda^2\Omega\text{ on }M^{q-1})
\longrightarrow U^*\otimes K_\Omega^{q+1},
\qquad a\longmapsto a\Omega}
\tag{13}
$$

is injective: if $a\Omega=0$, apply the transpose of (1) to each row of $a$, in degree $q-1$. Thus the second compound asks for alternating matrices in $M^{q-1}$ whose first matrix images are bottom-degree generators of $K_\Omega$. It cannot be tested against an arbitrary high-degree first-matrix kernel.

The exact image condition in (13) is retained. A matrix $T$ must admit a right-division $T=a\Omega$ with $a^{\mathsf T}=-a$ and entries in $M^{q-1}$. If it admits such a division, it is unique by (1). Literal representatives satisfy

$$
\eta T=0,\qquad
\Omega T=\eta\gamma,\qquad
T^{\mathsf T}=\Omega a,
\tag{14}
$$

with the same unique three-form repair from (3). Neither the existence of a division nor the alternating condition follows just from the generator range (11).

The injection (13) is valid for polynomial sections before localization as well, using universal first-compound injection in degree $q-1$. In particular, no nonzero polynomial second-compound section can have all its matrices $a\Omega$ vanish by coefficient-dependent cancellation. What remains is their membership in the bottom kernel, not a hidden failure of the first injection.

## Why the first projected variation is insufficient

Keep eta fixed and differentiate a local kernel section with respect to independent actual two-form entries, in an arbitrary alternating direction $\dot\Omega$. In cohomology this gives

$$
\Omega\dot a\Omega+\dot\Omega a\Omega+\Omega a\dot\Omega=0.
\tag{15}
$$

Passing to the first-matrix cokernel on the left appears to impose $[\dot\Omega T]=0$ in degree $q+3$. But (9) says that this entire cokernel degree is zero. Thus this projection is vacuous. It cannot force $T=0$ or manufacture a first-compound polynomial kernel.

At the literal exterior level the actual identity is instead

$$
\Omega\dot a\Omega+\dot\Omega a\Omega+\Omega a\dot\Omega
=\eta\dot\gamma,
\tag{16}
$$

and eta variation must be taken together with the variation of the cycle equations $\eta a=0$. The nonvacuous paired identities from [the all-compound variation note](pfaffian-derived-compound.md) remain available. For $k=2$ they include the literal quadratic identity $a\Omega a=0$ (up to the fixed nonzero normalization of alternating-matrix coordinates) and the primitive compatibility $\sum_{i<j}a_{ij}\gamma_{ij}=0$. Those identities do not follow from projecting (15) to a zero cokernel and are not replaced by (11).

The active obligation is to combine full independent-entry variation with the unique alternating division in (13), and with (16), strongly enough to produce a forbidden first-compound polynomial kernel or force $a=0$. The bottom-generator theorem alone does neither. No second-compound vanishing or whole-independent-family obstruction is presently claimed.
