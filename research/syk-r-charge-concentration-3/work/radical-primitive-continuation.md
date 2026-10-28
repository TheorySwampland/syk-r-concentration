# The primitive target and its quadratic obstruction

Date: 2026-10-28. Status: the intrinsic obstruction map, its nonresonant isomorphism, and the exact resonant condition below are proved. They identify the primitive target in the actual weighted Koszul complex. They do not establish $\dim P_0\le\dim G_1$ or a single-coefficient primitive injection. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full after resumption. The accepted [generic generator gap](generic-generator-gap.md), at checkpoint `28623f0`, is used as input without audit. The previous [primitive defect note](radical-primitive-defect.md) is left unchanged. This continuation concerns odd $q\ge5$ and uses no finite parameter ranks or abstract Frobenius replacements.

## Accepted setup and notation

Let $C\in\Lambda^qV$ be an actual even-dimensional RC coefficient, with

$$
N=2p+q-1,\qquad t=N-p=p+q-1,
\qquad H=\operatorname{Ann}(C)/(C),
\qquad A=H^p,\quad J=H^{p+1}.
$$

The accepted generator-gap theorem now supplies generation in degrees p and $p+1$ directly. Put

$$
G_1=J/(VA),\qquad
S=\operatorname{Soc}(H)^{t-1}=G_1^*,\qquad
P_0=\{a\in A:aA=0\text{ literally}\}.
\tag{1}
$$

Here $\dim G_1$ is a primitive multiplicity; it is not the generator-gap integer called g in the accepted note.

Let $R=\operatorname{Sym}(V^*)$ with coordinate functions $z_i$ dual to a basis $e_i$ of V. Write

$$
\mathcal D=\sum_i z_i(e_i\wedge-),\qquad d=C\wedge-.
$$

The actual weighted normal form from the accepted note says that $(R\otimes\Lambda V,d+\mathcal D)$ has one-dimensional homology, in weight N only, where each $z_i$ has weight $q-1$ and each exterior variable has weight one. All uses of this normal form below retain polynomial primitives and the incoming C-boundary quotient.

Define the space of quadratic bottom annihilators

$$
Z_2(A)=\ker\left(
\operatorname{Sym}^2(V^*)\otimes A
\xrightarrow{\ \mathcal D\ }
\operatorname{Sym}^3(V^*)\otimes J
\right).
\tag{2}
$$

Thus an element of $Z_2(A)$ is a homogeneous quadratic polynomial family $a(v)$ of actual bottom classes satisfying $v a(v)=0$ in cohomology. It need not have a fixed linear annihilator as v varies.

## The intrinsic first obstruction

Take $s\in S$ and choose a cycle representative x of degree $t-1=p+q-2$. Since s is in the socle, choose

$$
x_1\in\operatorname{Sym}^1(V^*)\otimes\Lambda^{p-1}V,
\qquad \mathcal D x+d x_1=0.
\tag{3}
$$

The first obstruction is the quadratic bottom class

$$
\boxed{\kappa(s)=[\mathcal D x_1]\in Z_2(A).}
\tag{4}
$$

It is a C-cycle because $d\mathcal D=-\mathcal Dd$ and $\mathcal D^2=0$. Its class belongs to (2) for the same reason. A different choice of $x_1$ differs by a C-cycle in physical degree $p-1$, hence by a C-boundary by the lower gap. This changes (4) by a boundary. Changing x by $d\eta$ can be compensated by changing $x_1$ by $\mathcal D\eta$, leaving $\mathcal D x_1$ unchanged. Therefore (4) is intrinsic and linear.

The accepted socle lifting argument proves

$$
\boxed{\kappa:S\hookrightarrow Z_2(A).}
\tag{5}
$$

Indeed if (4) is zero, all further obstruction degrees are below p. Polynomial C-primitives then extend $x+x_1$ to a full $(d+\mathcal D)$-cycle of weight $t-1<N$. Weighted exactness makes it a boundary, and its polynomial-degree-zero component says that x is a C-boundary.

## Every quadratic annihilator is an obstruction away from resonance

**Theorem.** If $p\ne q-1$, then

$$
\boxed{\kappa:G_1^*\xrightarrow{\sim}Z_2(A).}
\tag{6}
$$

**Proof.** Let $\alpha\in Z_2(A)$ and choose a coefficientwise C-cycle representative

$$
\alpha_2\in\operatorname{Sym}^2(V^*)\otimes\Lambda^pV.
$$

Since its class is killed by $\mathcal D$, choose $\alpha_3$ with $d\alpha_3=-\mathcal D\alpha_2$. Its physical degree is $p-q+1$. All subsequent obstruction degrees are strictly below p, so the lower gap supplies further polynomial primitives. The procedure terminates when the physical degree becomes negative. It gives a full cycle

$$
\widetilde\alpha=\alpha_2+\alpha_3+\cdots
$$

of weight

$$
w=p+2(q-1).
\tag{7}
$$

When $p\ne q-1$, this weight differs from $N=2p+q-1$. Hence $\widetilde\alpha=(d+\mathcal D)z$ for a polynomial element z of weight $w-q=t-1$. Write $z=z_0+z_1+\cdots$ by polynomial degree. Since $\widetilde\alpha$ begins in polynomial degree two, its first three equations are

$$
dz_0=0,\qquad
\mathcal Dz_0+dz_1=0,\qquad
\mathcal Dz_1+dz_2=\alpha_2.
$$

Thus $[z_0]\in S$ and $\kappa([z_0])=\alpha$. This proves surjectivity; (5) gives injectivity. $\square$

The result is about the quadratic polynomial kernel in (2), not about the kernel of multiplication by one fixed vector. A nonzero fixed-vector kernel can require polynomial families of higher degree; no converse to generic-vector injectivity is inferred.

## The actual resonant correction

Suppose $p=q-1$, so $N=3q-3$ and the weight in (7) equals N. The lift of $\alpha$ can then carry the one surviving weighted Koszul class. Its class is independent of all further lift choices: a difference beginning in polynomial degree three has every physical degree below p and can be removed coefficientwise by C-boundaries.

This gives an exact sequence

$$
0\longrightarrow G_1^*
\xrightarrow{\ \kappa\ }Z_2(A)
\xrightarrow{\ \mathrm{res}\ }\mathbb C,
\tag{8}
$$

where the last map need not be onto. Its image has the following exact coefficient criterion. Put $I=\operatorname{Ann}_E(C)$. Then

$$
\boxed{
\dim\operatorname{coker}\kappa
=\epsilon_C,
\qquad
\epsilon_C=
\dim\frac{\mathbb CC+V I_{q-1}}{V I_{q-1}}
\in\{0,1\}.}
\tag{9}
$$

**Proof.** Fix a nonzero top form $\Omega$. Its class generates the weighted homology: the normal-form automorphism fixes polynomial-degree-zero exterior elements. A representative of this class can begin in polynomial degree two exactly when there are $u_0,u_1$ with

$$
Cu_0=\Omega,\qquad
\mathcal D u_0+Cu_1=0,
\qquad \deg_Eu_0=N-q=t-1.
\tag{10}
$$

Indeed subtracting $(d+\mathcal D)(u_0+u_1)$ from $\Omega$ then leaves the quadratic cycle $-\mathcal D u_1$. Conversely, any quadratic representative homologous to a nonzero multiple of $\Omega$ yields (10) by comparing polynomial degrees zero and one.

The second equation in (10) is solvable exactly when every vector multiple of $u_0$ is a C-boundary in degree t. Top duality identifies this with

$$
u_0 I_{q-1}=0\quad\text{literally}.
$$

There are no incoming boundaries in degree $q-1=p$. Frobenius ideal duality now says that an element $u_0\in\operatorname{Ann}(E I_{q-1})_{N-q}$ pairs nontrivially with C exactly when C is nonzero in $(E/E I_{q-1})_q$, equivalently $C\notin V I_{q-1}$. This is precisely $\epsilon_C=1$. Rescaling $u_0$ gives the first equation of (10), proving the criterion. The kernel statement in (8) follows from the same boundary comparison as in the proof of (6). $\square$

Thus the possible extra line is determined by an actual minimal-generator condition on $\operatorname{Ann}(C)$ at degree q. It is not an unconditional one-dimensional exception, and the coefficient's own C-boundary is never counted as a class of A.

## The primitive D map in obstruction coordinates

Return to arbitrary p. For $a\in P_0$ and an actual $D\in E_{q-2}$, the product Da lies in $S=G_1^*$. Since every $B\in E_{q-1}$ kills a in cohomology, choose coefficientwise primitives

$$
C\rho_a(B)=Ba,
\qquad
\rho_a(B)\in E_{p-1}.
$$

The lower gap makes $\rho_a(B)$ unique modulo a C-boundary. In terms of the universal vector $v=\sum_i z_i e_i$, formula (4) becomes

$$
\boxed{
\kappa(Da)(v)=-[v\rho_a(vD)]\in A,}
\tag{11}
$$

with the sign fixed by (3). The expression is a homogeneous quadratic family of bottom classes, and its vector multiple is zero literally. Its value depends on the same actual C, D, and a at both occurrences of v; it is not an independently assigned quadratic matrix.

Since $\kappa$ is injective, primitive repair is equivalent to injectivity of the actual map

$$
\boxed{P_0\longrightarrow Z_2(A),\qquad
a\longmapsto\bigl(v\mapsto-[v\rho_a(vD)]\bigr).}
\tag{12}
$$

At resonance its image lies in $\ker\mathrm{res}$, so the possible extra line in (9) provides no extra primitive target. In the nonresonant case, (6) identifies the target exactly with $G_1^*$.

Collective faithfulness of all D on $P_0$ gives an injection into the tensor of the coefficient dual with $Z_2(A)$, but this does not imply that a single coefficient D makes (12) injective. Nor does it prove the dimension inequality $\dim P_0\le\dim G_1$.

The exact colon sequence from [radical-primitive-defect.md](radical-primitive-defect.md#a-primitive-syzygy-sequence-for-each-actual-d) remains the quantitative defect formula:

$$
0\to\left[\frac{(K:D)\cap I}{K}\right]_{p+1}
\to G_1\xrightarrow{D}P_0^*
\to\left[\frac I{K+DI}\right]_t\to0,
\qquad K=(C)+E I_p.
\tag{13}
$$

Equations (11)--(12) supply an actual weighted-Koszul realization of its dual map. A further rank or incidence theorem for these shared primitives is still required to determine the sign of the primitive defect or separate the full common radical.
