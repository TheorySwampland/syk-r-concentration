# The actual joint column test and its quadratic target

Date: 2026-10-28. Status: exact reductions and rank bounds proved below; generic separation remains unresolved. The corrected first transverse test factors through new quadratic polynomial kernels of the actual pencil. Its rank-zero condition also has a literal exterior-product description, with the common base quotient retained.

The unit [entry](../ENTRY.md) was read in full. This note continues the corrected formula in [transverse-separation.md](transverse-separation.md), rather than the unrestricted first normal, which vanishes on the maximal-rank coefficient open. No finite parameter enumeration, numerical exterior rank certificate, or independent audit of the inherited results is used.

## Actual setup

Put $q=2s+3$, $s\ge2$, $m=\dim W=6s+2$, $E=\Lambda W$, and $D=L_W^s$. Let

$$
T=(E/(D))_{4s},\qquad C:Z\hookrightarrow T,\qquad
\overline T=T/CZ,
$$

with the actual base and source from the [line reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/symplectic-line-pencil.md). Write

$$
P=(E_{2s}/\mathbb CD)\oplus E_{2s-1}^{\oplus2}\oplus E_{2s-2},
\qquad
A=\overline F_f,\quad B=-\overline F_e.
$$

The four first-layer coefficient degrees are

$$
(a_a,a_b,a_c,a_d)=(2s,2s+1,2s+1,2s+2),
\qquad r_g=4s-a_g.
$$

Thus the actual coefficient and omitted-coefficient spaces are

$$
\mathcal A=\bigoplus_g E_{a_g},\qquad
\mathcal E=\bigoplus_g E_{a_g-1},
\qquad F_\theta u=\left[\sum_g\theta_gu_g\right]\in\overline T.
$$

Let $S=\mathbb C[x,y]$ and set

$$
N=xA+yB,\qquad
K_j=\ker[N:P\otimes S_j\to\overline T\otimes S_{j+1}].
\tag{1}
$$

For $k=xu_0+yu_1\in K_1$, the three actual equations are

$$
Au_0=0,\qquad Au_1+Bu_0=0,\qquad Bu_1=0.
\tag{2}
$$

Write

$$
J_{A,B}=\{(Ap,Bp):p\in P\},\qquad
\mathcal R=(\overline T\oplus\overline T)/J_{A,B}.
\tag{3}
$$

The corrected free first-jet map is exactly

$$
\widehat E_k:\mathcal E\longrightarrow\operatorname{Hom}(W,\mathcal R),
\qquad
\widehat E_k(\tau)(v)
=\left[\left(\sum_gv\tau_gu_{g,0},\sum_gv\tau_gu_{g,1}\right)\right].
\tag{4}
$$

The common constant kernel $K_0$ is zero on the inherited nonempty open. On this open, a nonzero $k\in K_1$ has linearly independent $u_0,u_1$: a proportional pair in (2) would give a vector in $K_0$.

## Exact evaluation and literal product test

For the fixed ordered pair $(u_0,u_1)$, define

$$
\Gamma_k:\mathcal A\longrightarrow\mathcal R,
\qquad \theta\longmapsto[(F_\theta u_0,F_\theta u_1)].
\tag{5}
$$

Then (4) is its exterior polarization:

$$
\widehat E_k(\tau)(v)=\Gamma_k((v\tau_g)_g).
\tag{6}
$$

Because the vectors $v\wedge\tau_g$ span each $E_{a_g}$,

$$
\boxed{\widehat E_k=0\quad\Longleftrightarrow\quad\Gamma_k=0.}
\tag{7}
$$

Let $E_H\subset\overline T^2$ be the actual coefficient evaluation image on the ordered source plane $H=\operatorname{span}(u_0,u_1)$, and put $e(H)=\dim E_H$. Equations (5)--(7) give the exact statements

$$
\boxed{\operatorname{rank}\Gamma_k
=e(H)-\dim(E_H\cap J_{A,B}),}
\tag{8}
$$

$$
\boxed{\widehat E_k=0
\quad\Longleftrightarrow\quad E_H\subseteq J_{A,B}.}
\tag{9}
$$

Thus rank zero requires $e(H)\le\dim P$ on the common-kernel-free open. Containment in (9), not that dimension inequality alone, is the exact condition.

There is also a dual formulation with no quotient in its equations. Fix a volume on $W$ and put

$$
J=\operatorname{Ann}_E(D,a_0,b_0,c_0,d_0)_{2s+2}.
$$

Top exterior pairing identifies $J=\overline T^*$. Consequently

$$
\mathcal R^*=
\left\{(\lambda_0,\lambda_1)\in J^2:
g_f\lambda_0-g_e\lambda_1=0\text{ for every }g\right\}.
\tag{10}
$$

The displayed equalities are literal exterior identities. The scalar $D$ quotient in the first source component introduces no extra relation in (10), since every $\lambda_i$ annihilates $D$ already.

Pairing (5) with (10), and varying the four coefficient components separately, proves

$$
\boxed{\widehat E_k=0\quad\Longleftrightarrow\quad
u_{g,0}\lambda_0+u_{g,1}\lambda_1=0
\text{ for every }g\text{ and every }(\lambda_0,\lambda_1)\in\mathcal R^*.}
\tag{11}
$$

For example, the product for component $g$ has degree $m-a_g$ and pairs perfectly with the unrestricted coefficient space $E_{a_g}$. This proves the reverse implication as well as necessity. It does not assume that the literal relation in (11) is absent.

## Exterior shadow rank bound

The rank in (4) can be controlled without discarding the actual quotient. Under the top-pairing identification, let

$$
\mathcal L_k=\operatorname{im}\Gamma_k^*
\subseteq\bigoplus_g\Lambda^{a_g}W^*,\qquad h_k=\dim\mathcal L_k.
$$

Equation (6) gives the exact contraction-shadow identity

$$
\boxed{\operatorname{rank}\widehat E_k
=\dim\operatorname{span}\{\iota_v\ell:v\in W,\ \ell\in\mathcal L_k\}.}
\tag{12}
$$

Contraction acts on every component with the same vector. In particular, the dimensions of separate component shadows must not be added without an independence argument.

**Theorem.** For every actual tuple with $C$ injective and every $k\in K_1$,

$$
\boxed{\operatorname{rank}\widehat E_k
\ge\left\lceil\frac{2s}{4s+3}\,h_k\right\rceil.}
\tag{13}
$$

If the map is nonzero, its rank is at least $2s$. Combining (8) and (13) gives

$$
\operatorname{rank}\widehat E_k
\ge\left\lceil\frac{2s}{4s+3}
\max\{e(H)-\dim P,0\}\right\rceil.
\tag{14}
$$

**Proof.** Give $W^*$ an auxiliary positive Hermitian form, and use the exterior forms on the direct sums. Let $Q$ be the orthogonal projector to $\mathcal L_k$, and let $\mathcal S$ be its contraction shadow. For an orthonormal basis, write $c_i=\iota_{e_i}$. Then

$$
\operatorname{tr}\left(\sum_i c_iQc_i^*\right)
=\operatorname{tr}\left(Q\sum_i c_i^*c_i\right)
\ge2s\dim\mathcal L_k.
$$

The first operator has image in $\mathcal S$. Also

$$
0\le\sum_i c_iQc_i^*\le\sum_i c_ic_i^*
\le(4s+3)\operatorname{id},
$$

because its component of degree $a_g-1$ has scalar $m-a_g+1\le4s+3$. Taking traces proves (13).

If $\mathcal L_k\ne0$, select a nonzero component $\omega\in\Lambda^{a_g}W^*$ of one of its vectors. The image of $v\mapsto\iota_v\omega$ has dimension at least $a_g$: quotienting $W$ by its kernel places the nonzero $a_g$-form on a space of that dimension. Projection of $\mathcal S$ contains this image. Hence $\dim\mathcal S\ge a_g\ge2s$. Finally $\dim J_{A,B}\le\dim P$, which yields (14). $\square$

These are conditional quantitative bounds in terms of the actual evaluation image. No lower bound for $h_k$ on every nonzero actual line kernel is supplied by the proof.

## The quadratic target forced by generic constant rank

The target of (5) becomes smaller on the full family's maximal-rank coefficient open. Let

$$
\mathcal C=\operatorname{coker}
[N:P\otimes S(-1)\to\overline T\otimes S],
\qquad\mathcal C_1=\mathcal R,
$$

where a pair $(t_0,t_1)$ is identified with $xt_0+yt_1$. Define

$$
\mathcal Q_2=K_2/(xK_1+yK_1).
\tag{15}
$$

**Theorem.** At maximal actual coefficient rank of the three-row map,

$$
\boxed{\operatorname{im}\Gamma_k
\subseteq\operatorname{Soc}(\mathcal C)_1
\cong\mathcal Q_2.}
\tag{16}
$$

Consequently the whole free map (4) takes values in $\operatorname{Hom}(W,\mathcal Q_2)$ under this identification with the fixed coordinates $x,y$. If there is no new quadratic polynomial kernel generator, the corrected free first test is identically zero.

**Proof of the containment.** Set

$$
\gamma=xF_\theta u_0+yF_\theta u_1.
$$

Varying the first actual layer by $\delta A=F_\theta$, $\delta B=0$ sends $k$ under the three-row derivative to $x\gamma$. Varying the second layer sends it to $y\gamma$. The constant-rank identity from [transverse-separation.md](transverse-separation.md) puts both vectors in $\operatorname{im}N_1$. Thus $x[\gamma]=y[\gamma]=0$ in $\mathcal C_2$, which is exactly the socle condition in (16). The base $C$ remains fixed in these variations; after $C$ is quotiented, the three-row rank changes by the constant $3\dim Z$ only.

**Proof of the isomorphism.** If $[t]\in\operatorname{Soc}(\mathcal C)_1$, choose linear source polynomials $p_x,p_y\in P\otimes S_1$ such that

$$
Np_x=xt,\qquad Np_y=yt.
$$

Then $y p_x-x p_y\in K_2$. Changing either lift changes its class by $xK_1+yK_1$, while changing $t$ by $Np$ with constant $p\in P$ changes neither class. Hence

$$
[t]\longmapsto[y p_x-x p_y]
\tag{17}
$$

is well defined. Conversely, write any $k_2\in K_2$ as $y p_x-x p_y$. The identity $yNp_x=xNp_y$, and coprimeness of $x,y$, give $Np_x=xt$, $Np_y=yt$ for a degree-one target polynomial $t$. Finally, if the class in (17) is zero, modify the lifts by elements of $K_1$ to arrange $y p_x=x p_y$. Then $p_x=xp$, $p_y=yp$ for constant $p$, and $t=Np$. This proves bijectivity. $\square$

Writing $h_j=\dim K_j$, the dimension of this new quadratic space is

$$
\boxed{\nu_2:=\dim\mathcal Q_2=h_2-2h_1+h_0.}
\tag{18}
$$

Indeed $xK_1\cap yK_1=xyK_0$. On the inherited $K_0=0$ open, this is $\nu_2=h_2-2h_1$. Together with (8) and (16), every actual generic linear-kernel plane satisfies

$$
\boxed{e(H)\le\dim P+\nu_2,\qquad
\operatorname{rank}\widehat E_k\le m\nu_2.}
\tag{19}
$$

The space $\mathcal Q_2$ is not asserted to vanish or to be nonzero. A nonzero first corrected free obstruction would certify a quadratic kernel class not generated by the existing linear kernels. Formula (17) supplies that class explicitly through actual source lifts.

## A sufficient exterior module mechanism

The zero condition also admits a useful module formulation. Define the actual two-generator exterior module

$$
\mathcal M=E^2\Big/
\left((D,a_0,b_0,c_0,d_0)E^2+
\sum_g E\,(g_f,-g_e)\right).
\tag{20}
$$

It vanishes above degree $4s$, and $\mathcal M_{4s}=\mathcal R$. Equations (7)--(9) say that rank zero is exactly

$$
E_{a_g}\,[u_{g,0},u_{g,1}]=0\text{ in }\mathcal M_{4s}
\quad\text{for every }g.
\tag{21}
$$

If $\mathcal M$ were level with socle in degree $4s$, then every class in (21) would already be zero in $\mathcal M$: any nonzero cyclic submodule has a nonzero socle, and levelness puts it in that top degree. For $g=b,c,d$, the source degree is less than $2s$, while (20) has no relation below degree $2s$. Hence those source components would vanish. For $g=a$, its degree-$2s$ relation space is just

$$
\operatorname{span}\{(D,0),(0,D),(a_f,-a_e)\}.
$$

Modulo the prescribed $D$ quotient, the remaining pair would be $\rho(a_f,-a_e)$. Equation $Au_0=0$ then forces $\rho a_f^2=0$ in $\overline T$. The condition $a_f^2\ne0$ there is a nonempty open for every fixed proper base quotient: squares of even $2s$-forms span $T_{4s}$ by polarization. Therefore, on that open, levelness of (20) would exclude the entire nonzero rank-zero stratum.

Levelness of this particular two-generator module is not proved here. Nor would collective rank-zero exclusion alone show that one omitted coefficient tuple detects every line kernel. For example, an additional bound $\dim K_1\le2s$ would combine with (13) and the nonzero-rank minimum to give the required affine incidence inequality. In general the compatible rank strata and the corrected constant term must still be retained.

## Continuation boundary

The complete gains are the exact evaluation containment (9), literal product criterion (11), actual contraction-shadow rank bound (13), and the quadratic-generator target (16). They expose the specific information required for first-jet separation and prevent the full ambient joint-column quotient from being mistaken for the effective target.

The next step is to bound the actual evaluation image after its intersection with $J_{A,B}$, or to analyze the literal relations in (11), together with the new quadratic generators in (15). The independent second-jet route can also test a line kernel whose first constrained obstruction vanishes. None of these reductions by itself proves four-coefficient levelness or RC.
