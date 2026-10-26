# Actual kernel curves with both derivative edge signs

Date: 2026-10-27. Author: Lacia.

## Result and limitation

For every $p\ge2$, there are real primitive coefficients $\eta$ of rotation weights $\pm1$ and exact same-coefficient secondary kernel curves whose first derivative has either of the two edge channels in [secondary-corrected-conjugation-sign.md](secondary-corrected-conjugation-sign.md#kernel-support-and-an-actual-derivative), with the other channel zero. The full cycle equations hold along these curves. Each complete derivative is a nonzero isotropic class modulo the secondary radical for the corrected Hermitian pairing.

The coefficients have a real linear factor $u$, and $\eta u=0$. They therefore fail the ordinary lower gap. These constructions show that the actual cycle and kernel equations alone do not imply derivative definiteness; an argument on the generic coefficient open must use additional information, such as the lower gap. They do not prove failure of definiteness on that open, or place the base point in the maximum-rank open of all symplectic forms.

The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Uniform primitive completion

Set

$$
q=2p+5,\qquad \dim W=6p+12=2n,\qquad n=3p+6.
$$

Use the rotation splitting $W=X\oplus Y$ and real Darboux conjugation $\kappa$ from the preceding note. In particular $\kappa$ interchanges $X,Y$ and fixes $L$. Split the symplectic space as

$$
W=D\oplus F\oplus U,
\qquad
\operatorname{rank}D=1,\quad
\operatorname{rank}F=2p+1,\quad
\operatorname{rank}U=p+4,
\qquad L=L_D+L_F+L_U.
\tag{1}
$$

Here rank means half the dimension. Choose $x\in X_D$, $y=\kappa x\in Y_D$, and put $u=x+y$. Let $c$ be the product of all $2p+1$ generators of $X_F$. Then

$$
\kappa u=u,\qquad L_Du=0,\qquad L_Fc=0,
\qquad \deg c=q-4.
\tag{2}
$$

For $b\in\{0,2\}$, take a real primitive form $\xi\in P_U^{b,b}$ and define

$$
z=L_U^{2-b}\xi\in E_U^{2,2},
\qquad m=p+2-b,\qquad \ell=p+4-2b.
$$

For $b=0$ take $\xi=1$. There is an explicit real primitive completion

$$
\alpha=\sum_{j=0}^{m}a_j L_F^jL_U^{m-j}\xi,
\qquad a_0=1,
\qquad
a_{j+1}=-a_j\frac{(m-j)(\ell-m+j+1)}{(j+1)(2p+1-j)}.
\tag{3}
$$

All denominators are nonzero: $m\le2p+1$ for $p\ge2$. The usual contraction identity

$$
\Lambda L^j\beta=j(\operatorname{rank}V-\deg\beta-j+1)L^{j-1}\beta
$$

for primitive $\beta$ shows term by term that the recurrence in (3) cancels $\Lambda_F+\Lambda_U$. Thus

$$
\alpha\in P_{F\oplus U}^{p+2,p+2},
\qquad \kappa\alpha=\alpha,
\qquad \alpha c=cL_U^p z.
\tag{4}
$$

The last identity follows because every term with $j>0$ vanishes after wedging $c$.

Set

$$
\boxed{\eta=u\alpha=x\alpha+y\alpha.}
\tag{5}
$$

The form is nonzero, real and primitive on $W$. Its two components have bidegrees $(p+3,p+2)$ and $(p+2,p+3)$ and are exchanged by $\kappa$. Primitivity follows from (3) and the absence of the distinguished pair from $\alpha$. In particular this is the same actual mixed-Hodge coefficient family as in the preceding note, with the additional specialization to a common real factor.

## Exact same-coefficient curve

Let $A\in E_U^2$ be real, and set $L(t)=L+tA$. For real $t$ sufficiently close to zero this is symplectic. Since $\dim U=2p+8$, central Lefschetz gives an isomorphism

$$
J_U(t)=(L_U+tA)^p:E_U^4\longrightarrow E_U^{2p+4}.
$$

Define

$$
z(t)=J_U(t)^{-1}(L_U^p z),
\qquad d(t)=u c z(t).
\tag{6}
$$

These are exact kernel curves for the fixed coefficient (5) and fixed source $c$:

$$
\boxed{
L(t)^p d(t)=\eta c,
\qquad \eta d(t)=0.
}
\tag{7}
$$

Indeed the $L_D$ and $L_F$ terms vanish against $uc$, so the first equation reduces to the definition of $J_U(t)$. The second follows from $u^2=0$. The coefficient is not required to remain primitive for $L(t)$: the complex and its coefficient are fixed throughout.

Put $\dot d=d'(0)$. Differentiating (6) gives the literal inverse formula

$$
\dot d=-puc\,(L_U^p)^{-1}L_U^{p-1}Az.
\tag{8}
$$

Both $d(0)$ and $\dot d$ are actual $\eta$-cycles. The equation $\eta\dot d=0$ is thus retained, rather than imposed only after projection to a Hodge component.

## Positive edge channel

Take $b=0$, $z=L_U^2$, and any nonzero $M\in\Lambda^2X_U$. Use the real direction

$$
A=M+\kappa M.
\tag{9}
$$

Because $Az=L_U^2A$, equation (8) becomes $\dot d=-pucL_UA$. Its component of $Y$ degree one is

$$
\boxed{(\dot d)_1=-pL(xcM).}
\tag{10}
$$

Here $xcM$ is a nonzero pure $X$ primitive form of degree $2p+4$. In the notation of the preceding edge formula, $\alpha_1=0$ and $\alpha_2=xcM\ne0$. Consequently

$$
B_L((\dot d)_1,\kappa(\dot d)_1)
=p^2(p+2)!\,\|xcM\|^2>0.
\tag{11}
$$

## Negative edge channel

Choose five distinct pair indices $a,b,c_1,d,e$ in $U$, which is possible since its rank is $p+4\ge6$. Put

$$
\beta=x_ax_by_{c_1}y_d,
\qquad z=\beta+\kappa\beta,
\qquad M=x_{c_1}x_e,
\qquad A=M+\kappa M.
\tag{12}
$$

The form $z$ is real and primitive of bidegree $(2,2)$, so this is the case $b=2$ of (3). The product $M\kappa\beta$ is zero, while $M\beta$ has exactly one full Darboux pair. Thus

$$
\Lambda_U^2(Mz)=0,
\qquad \Lambda_U(Mz)\ne0.
$$

In its Lefschetz decomposition,

$$
Mz=\gamma_0+L_U\gamma_1,
\qquad
\gamma_0\in P_U^{4,2},\quad
0\ne\gamma_1\in P_U^{3,1},
\qquad \gamma_1=\frac1p\Lambda_U(Mz).
\tag{13}
$$

The primitive degree-six part has Lefschetz length $p-2$, so $L_U^{p-1}\gamma_0=0$. Formula (8), and the fact that the $\kappa M$ contribution cannot enter $Y$ degree one, therefore give

$$
\boxed{(\dot d)_1=-p xc\gamma_1.}
\tag{14}
$$

This is primitive of bidegree $(2p+5,1)$. Thus $\alpha_2=0$ and $\alpha_1=xc\gamma_1\ne0$, giving

$$
B_L((\dot d)_1,\kappa(\dot d)_1)
=-p^2p!\,\|xc\gamma_1\|^2<0.
\tag{15}
$$

Both edge examples now arise from the full exact equations (7), for one real coefficient in each construction.

## Nonzero isotropic quotient derivative

At the base point let $K_L$ be the radical of $B_L$ on $H_\eta^{q+1}$. Equivalently, a cycle represents $K_L$ when $L^p d$ is an $\eta$-boundary. Every such output has zero component of $Y$ degree one: all components of $\eta E^{q-4}$ have both bidegrees at least $p+2$, whereas $L^p d_1$ has $Y$ degree $p+1$. The ambient map $L^p:E^{q+1}\to E^{2q-4}$ is an isomorphism on its Hodge blocks. Also, $\eta W$ has only rotation weights $0,\pm2$, so changing a cycle representative cannot change this edge component.

The nonzero edges (10) and (14) therefore prove

$$
\boxed{[\dot d]\ne0\quad\text{in }H_\eta^{q+1}/K_L.}
\tag{16}
$$

Nevertheless the full derivative has zero corrected Hermitian value. Both $\dot d$ and $\kappa\dot d$ are divisible by the same real $u$, so

$$
\boxed{B_L(\dot d,\kappa\dot d)=0.}
\tag{17}
$$

Ordinary conjugation preserves the fixed complex and $K_L$, so (17) is also the value of the induced Hermitian form on the nonzero quotient class (16). Thus the full actual kernel equations admit nonzero isotropic derivatives of exact kernel curves, with either sign in the forced edge. This is stronger than an ambient exterior-operation example. Its essential limitation is equally concrete: the same real factor supplies $0\ne u\in\ker(\eta\wedge-)$ in degree one, so the ordinary lower-gap hypothesis is unavailable.
