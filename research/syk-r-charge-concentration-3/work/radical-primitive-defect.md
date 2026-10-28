# The actual primitive defect as a linked ideal quotient

Date: 2026-10-28. Status: the linked-ideal realization, primitive syzygy sequence, and generic coefficient normal equation below are proved. They identify the exact defect relevant to $\dim P_0\le\dim G_1$. They do not establish that inequality for every generic RC coefficient. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. This note concerns the old even coefficient in the common-variable construction. It coordinates with the level-module and propagation proof in [primitive-target-generation.md](primitive-target-generation.md#the-old-primitive-submodule), which is reused rather than reconstructed. All ideals and products below come from the same actual coefficient C; no abstract Frobenius module is substituted.

## The actual ideal pair

Let $q\ge3$ be odd, let $N=2p+q-1$ be even, and let $C\in E_q$, $E=\Lambda V$, be an RC coefficient. Put

$$
t=N-p=p+q-1,\qquad
H=H_C,\quad A=H^p,\quad J=H^{p+1}.
$$

Assume H is generated over E by A and J. Write

$$
I=\operatorname{Ann}_E(C),\qquad
K=(C)+E I_p,\qquad
L=\operatorname{Ann}_E(K).
\tag{1}
$$

These definitions use the full literal cycle space $I_p$, so they require no choice of cycle representatives for A. Since C has odd degree, $(C)\subseteq I$. Because I is an ideal, $K\subseteq I$. Consequently

$$
(C)\subseteq L\subseteq I.
$$

Define the two actual quotient modules

$$
Q=I/K=H/(EA),\qquad M=L/(C)\subseteq H.
\tag{2}
$$

The module M consists exactly of classes whose products with A vanish literally. Indeed an element of L annihilates C and $I_p$; conversely a C-cycle annihilating the bottom cohomology classes annihilates $I_p$, since every boundary already multiplies every cycle to zero.

Frobenius ideal duality gives a perfect pairing

$$
\boxed{Q^d\times M^{N-d}\longrightarrow\mathbb C,
\qquad([u],[v])\longmapsto\operatorname{top}(uv).}
\tag{3}
$$

The pairing descends because $vK=0$ and $uC=0$. Its nondegeneracy is the ideal identity $\operatorname{Ann}(\operatorname{Ann}J)=J$ in the exterior Frobenius algebra, applied to the inclusions $K\subseteq I$ and $\operatorname{Ann}I=(C)$. Thus (3) is an actual ideal realization of the degree-reversed duality between M and Q.

Let

$$
P_0=\{a\in A:aA=0\text{ literally}\},\qquad
G_1=J/(VA),\qquad b=\dim P_0,\quad g=\dim G_1.
$$

Since $K_p=I_p$ and $K_{p+1}=(C)_{p+1}+V I_p$, one has

$$
\boxed{Q^{p+1}=G_1,\qquad Q^t=P_0^*,\qquad M^p=P_0.}
\tag{4}
$$

Two-degree generation says that Q is generated in its single bottom degree $p+1$. The saved level-module argument therefore gives

$$
M^{t-1}=\operatorname{Soc}(M)^{t-1}=G_1^*,
\qquad M^t=0,
\tag{5}
$$

and no socle in other degrees. The proposed primitive inequality is thus exactly

$$
\boxed{b-g=\dim M^p-\dim\operatorname{Soc}(M)\le0.}
\tag{6}
$$

Equivalently, it asks that the top dimension of the actual quotient $Q=\operatorname{Ann}(C)/((C)+E I_p)$ not exceed its number of minimal generators. Equations (1)--(5) identify this quotient inside the original exterior algebra; they do not establish the sign in (6).

## A primitive syzygy sequence for each actual D

Let $D\in E_{q-2}$ be an actual odd coefficient. Multiplication by D on M gives

$$
D:P_0=M^p\longrightarrow M^{t-1}=G_1^*.
\tag{7}
$$

Under (3), its transpose, up to the harmless exterior sign, is

$$
D:Q^{p+1}=G_1\longrightarrow Q^t=P_0^*.
\tag{8}
$$

Define the actual colon and quotient modules

$$
S_D=\frac{(K:D)\cap I}{K},\qquad
T_D=\frac{I}{K+D I},\qquad
(K:D)=\{u\in E:Du\in K\}.
\tag{9}
$$

The ideals in (9) contain the indicated denominators. The kernel and cokernel of (8) give the exact sequence

$$
\boxed{
0\longrightarrow S_D^{p+1}
\longrightarrow G_1
\xrightarrow{\ D\ }P_0^*
\longrightarrow T_D^t
\longrightarrow0.}
\tag{10}
$$

In particular the precise primitive dimension defect is

$$
\boxed{
b-g=\dim T_D^t-\dim S_D^{p+1},}
\tag{11}
$$

independently of the chosen actual D. Moreover,

$$
\boxed{(T_D^t)^*\cong\ker(D:P_0\to G_1^*),
\qquad
(S_D^{p+1})^*\cong\operatorname{coker}(D:P_0\to G_1^*).}
\tag{12}
$$

Thus $T_D^t$ is the full primitive failure of repair, while (11) is only its dimension imbalance relative to the primitive syzygies. Even if $b\le g$, the space $T_D^t$ can remain nonzero for the actual coefficient family; the dimension inequality is necessary, not sufficient, for primitive repair.

To see the retained coefficient equation explicitly, choose cycle lifts $a_i\in I_p$ of a basis of A. A primitive class $[j]\in G_1$ lies in $S_D^{p+1}$ exactly when

$$
\boxed{
Dj=C u+\sum_i B_i a_i,
\qquad
u\in E_{p-1},\quad B_i\in E_{q-1}.}
\tag{13}
$$

The class j is taken modulo $K_{p+1}=(C)_{p+1}+V I_p$. This is an actual coefficient syzygy among D, C, and the old bottom cycles. No independent entries are introduced for repeated occurrences of any coefficient.

If $b>g$, equation (11) forces $T_D^t\ne0$ for every D, giving the known obstruction to every common-variable column at this C. Proving $b\le g$ generically would amount to controlling the difference in (11) for the actual linked ideal pair. The definition of maximal coefficient rank by itself does not control that sign.

## The primitive tangent restriction

Choose D at maximal rank in its actual family (7). Put

$$
U=\ker(D:P_0\to G_1^*),\qquad
W=\ker(D:G_1\to P_0^*)=S_D^{p+1}.
$$

For every coefficient direction $D'\in E_{q-2}$, maximal rank gives

$$
D'U\subseteq D(P_0).
$$

Pairing with W and varying the full actual coefficient $D'$ yields

$$
\boxed{u w=0\text{ literally for all }u\in U,\ [w]\in W.}
\tag{14}
$$

This literal product is well defined on the primitive class w because $uA=0$ also makes $u(VA)=0$, while boundaries multiply all cycles to zero. The implication follows from the perfect ambient pairing of degrees $2p+1$ and $q-2$.

Equation (14) keeps the primitive syzygy space appearing in (10), instead of replacing the target by an arbitrary g-dimensional space. It does not force U to vanish unless that syzygy space is sufficiently large or further actual product restrictions are supplied.

## Generic variation of the old coefficient

There is also an exact first normal equation from varying C itself. Work on a nonempty full-coefficient open on which the RC ranks, the two-degree generation ranks, and the dimension of $P_0$ are constant. These conditions give vector bundles for A and its common radical.

The literal product defines a bundle map

$$
F_C:A\longrightarrow\operatorname{Hom}(A,E_{2p}),
\qquad F_C(a)(b)=ab,
\qquad \ker F_C=P_0.
\tag{15}
$$

For an arbitrary actual coefficient direction $\Delta\in E_q$, choose local cycle lifts a,b and their first variations satisfying

$$
C\dot a=-\Delta a,\qquad C\dot b=-\Delta b.
\tag{16}
$$

For $a\in P_0$, the normal derivative of (15) is the intrinsic class

$$
\Theta_\Delta(a)
=\left[b\longmapsto\dot a\,b+a\,\dot b\right]
\in\operatorname{coker}F_C.
\tag{17}
$$

Changing $\dot a$ by a cycle adds an element of $\operatorname{im}F_C$, and changing $\dot b$ by a cycle adds zero because $a\in P_0$. The expression is also independent of boundary representatives: it is the derivative of the well-defined literal product bundle map. Thus (17) retains the actual variation of the kernel and boundary subspaces rather than treating A as fixed while C changes.

Constant generic rank of (15) gives

$$
\boxed{\Theta_\Delta(P_0)=0\qquad(\Delta\in E_q).}
\tag{18}
$$

Equivalently, each a can be extended as a local section of $P_0$, and differentiating its zero product with every local bottom section gives the vanishing in (18). This is the actual coefficient normal equation; contraction or coordinate-change directions alone would not comprise its full set of directions.

For a factored direction $\Delta=vB$, with $v\in V$ and $B\in E_{q-1}$, the common-radical condition supplies a primitive $\alpha_B\in E_{p-1}$ such that

$$
Ba=C\alpha_B.
$$

One may then take $\dot a=v\alpha_B$ in (16), and (18) states

$$
\boxed{
\left[b\longmapsto v\alpha_B b+a\dot b\right]
=0\text{ in }\operatorname{coker}F_C,
\qquad C\dot b=-vBb.}
\tag{19}
$$

All q-form coefficient directions are spanned by such factored directions. Equation (19) is therefore a concrete primitive identity against the full coefficient tangent space. It is an equality modulo the actual bottom product map, not a declaration that its individual summands vanish.

## Remaining defect

The sign of (6) has not been forced. The useful exact target is the linked-ideal difference (11), or equivalently the primitive cokernel in (10). The generic coefficient identity (18)--(19) imposes additional compatibility on that actual module, but no map injecting $P_0$ into $G_1^*$ has been constructed from it.

The separate [primitive target propagation theorem](primitive-target-generation.md) retains $P_0=0$ under its explicit repair and separation hypotheses. The present note does not replace those hypotheses or assert a uniform radical bound. It identifies the old-even primitive defect and the actual coefficient equations that any further generic exclusion must use.
