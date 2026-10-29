# The normalized cubic symbol and its principal repair

Date: 2026-10-28. Status: the exact cubic raising identities, the large-p principal repair, its compatibility with every incoming cubic class, and the endpoint repair formula below are proved. No Jacobian primitive or vanishing of the surviving cubic quotient is established. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The [normalized polarization](jacobian-polarization-transfer.md), the [higher-contraction differential](jacobian-higher-contraction.md), and the all-first-failure bottom-cycle identities in [active-cycle-integrability.md](active-cycle-integrability.md) are inputs. All contractions and primitives use the same actual full generic C. No finite parameter instance or numerical rank is used.

The new large-p conclusion is concrete. The normalized odd cubic symbol becomes literally C-closed after a Jacobian boundary correction when $p\ge q+4$, and that corrected symbol is C-exact when $p\ge q+5$. Its U-raise is a Jacobian boundary. These properties survive the complete incoming ambiguity $[C^{[3]}a]$, rather than removing that ambiguity.

## Setup and the actual cubic symbol

Assume

$$
q\ge5\text{ odd},\qquad N=2p+q+1,\qquad p\ge q+1,
\qquad H_C^{<p}=0,
\tag{1}
$$

and work on the full generic coefficient open where the stated bottom-cycle identities hold. Top-wedge duality gives $H_C^{>N-p}=0$, with

$$
N-p=p+q+1.
\tag{2}
$$

For actual bottom cycles $\alpha,\beta\in\Lambda^pV$, retain their actual primitive

$$
\alpha\beta=0,
\qquad C\zeta=0,
\qquad
(\iota_i\alpha)\beta=(\iota_iC)\zeta,
\qquad m:=\deg\zeta=2p-q.
\tag{3}
$$

Use the notation

$$
D_r=C^{[r]},\qquad d=M_{D_1},\qquad
U=\sum_i x_i\iota_{y_i},\qquad L=\sum_i y_i\iota_{x_i},
$$

and write C for $C(x)$. The normalized family is

$$
Z(t)=\alpha(x+t y)\beta(x-t y)-2tP_t\zeta,
\qquad P_t=D_1+t^2D_3+t^4D_5+\cdots.
\tag{4}
$$

Its cubic coefficient is

$$
\tau=Z_3=z_3-2D_3\zeta
\in\Lambda^{2p-3}V_x\otimes\Lambda^3V_y,
\qquad d\tau=0.
\tag{5}
$$

The incoming cubic ambiguity is retained throughout:

$$
\tau\longmapsto\tau+D_3a,
\qquad a\in\operatorname{Ann}_E(\mathcal J_C)^m,
\qquad \mathcal J_C=(\iota_iC).
\tag{6}
$$

An arbitrary Jacobian boundary $dh$ is also immaterial to the initial Jacobian class. Neither type of correction is omitted below.

## Exact raising identities

Polarization gives

$$
U\gamma^{[r]}=(\deg\gamma-r+1)\gamma^{[r-1]},
\qquad L\gamma^{[r]}=(r+1)\gamma^{[r+1]},
\qquad [U,d]=qM_C.
\tag{7}
$$

In particular $UD_2=(q-1)D_1$ and $UD_3=(q-2)D_2$.

The coefficient $z_3$ of the unnormalized product satisfies

$$
Uz_3=2\bigl(\alpha\beta^{[2]}-\alpha^{[2]}\beta\bigr).
$$

Apply L to the two literal identities $\alpha^{[1]}\beta=d\zeta$ and $\alpha\beta^{[1]}=-d\zeta$ from (3). Their difference yields

$$
Uz_3=-4D_2\zeta-2d\zeta^{[1]}.
$$

After subtracting the actual cubic boundary tail in (5), this becomes

$$
\boxed{
U\tau=-2\bigl(d\zeta^{[1]}+qD_2\zeta\bigr).
}
\tag{8}
$$

Polarizing $C\zeta=0$ twice also gives

$$
C\zeta^{[2]}+d\zeta^{[1]}+D_2\zeta=0.
$$

Consequently an equivalent form of (8) is

$$
\boxed{U\tau=2C\zeta^{[2]}-2(q-1)D_2\zeta.}
\tag{9}
$$

Applying U to $d\tau=0$ and using (8) proves the principal failure exactly:

$$
\boxed{C\tau=2d(D_2\zeta).}
\tag{10}
$$

Thus the original cubic representative is not asserted to be C-closed. Its failure is an explicit Jacobian boundary.

The next two raises are also literal:

$$
\boxed{
U^2\tau=-2(2p+q^2-3q)d\zeta,
\qquad U^3\tau=0.
}
\tag{11}
$$

For the first equality use $U\zeta^{[1]}=m\zeta$ and $C\zeta^{[1]}=-d\zeta$ in (8). The second follows from $U(d\zeta)=qC\zeta=0$. Equation (11) restricts the raising length of this actual representative; it does not turn its Jacobian class into zero.

## A principal repair for sufficiently large p

The form $D_2\zeta$ is a literal C-cycle: C anticommutes with the odd total-degree form $D_2$, and $C\zeta=0$. Its x-degree is $2p-2$ and its y-degree is two.

If $p\ge q+4$, then

$$
2p-2>p+q+1=N-p.
$$

The upper gap (2), applied to each x-coefficient, supplies an actual form

$$
\theta\in\Lambda^{m-2}V_x\otimes\Lambda^2V_y,
\qquad C\theta=D_2\zeta.
\tag{12}
$$

Define the cohomologous cubic symbol

$$
\widetilde\tau=\tau+2d\theta.
\tag{13}
$$

Equations (10) and (12), with $Cd=-dC$, give

$$
\boxed{d\widetilde\tau=0,\qquad C\widetilde\tau=0.}
\tag{14}
$$

Its raise is a Jacobian boundary:

$$
\boxed{U\widetilde\tau=2d(U\theta-\zeta^{[1]}).}
\tag{15}
$$

Indeed $U(d\theta)=qC\theta+d(U\theta)$ cancels exactly the $D_2\zeta$ term in (8). A different choice of $\theta$ changes (13) by a Jacobian boundary; since the difference is a C-cycle, property (15) is preserved as well.

If $p\ge q+5$, the x-degree of $\widetilde\tau$ lies strictly above the same upper endpoint:

$$
2p-3>p+q+1.
$$

Hence one can choose

$$
\boxed{
\widetilde\tau=C\eta_0,
\qquad
\eta_0\in\Lambda^{m-3}V_x\otimes\Lambda^3V_y.
}
\tag{16}
$$

The thresholds differ by one for a reason: (12) concerns x-degree $2p-2$, whereas (16) concerns x-degree $2p-3$. At $p=q+4$, the latter is exactly the upper cohomology endpoint, so (16) is not inferred there.

## Compatibility with the whole incoming cubic image

Take a as in (6). Then $da=0$ literally, and $Ca=0$ because $C\in\mathcal J_C$ by the exterior Euler identity. It follows that

$$
C(D_3a)=0.
\tag{17}
$$

Polarizing $da=0$ once gives

$$
2D_2a+da^{[1]}=0.
\tag{18}
$$

Therefore

$$
\boxed{
U(D_3a)=(q-2)D_2a
=-\frac{q-2}{2}da^{[1]},
\qquad U^2(D_3a)=0.
}
\tag{19}
$$

Thus both properties in (14)–(15) survive adding every incoming $D_3a$. In the range $p\ge q+5$, (17) and the upper gap also make each such incoming representative C-exact. This does not make it a Jacobian boundary or permit its incoming quotient to be discarded.

The full family corrections are explicit. The repair (13) is implemented by

$$
\boxed{Z(t)\longmapsto Z(t)+2t^3P_t\theta.}
\tag{20}
$$

Its odd coefficients change by

$$
Z_3\longmapsto Z_3+2d\theta,\qquad
Z_5\longmapsto Z_5+2D_3\theta,\qquad
Z_7\longmapsto Z_7+2D_5\theta,\quad\ldots.
\tag{21}
$$

Likewise the incoming correction (6) is implemented by

$$
\boxed{Z(t)\longmapsto Z(t)+tP_ta.}
\tag{22}
$$

Its linear term is zero by $da=0$, while its cubic, quintic, and later coefficients change by $D_3a,D_5a,\ldots$. These are genuine full principal boundaries for every nonzero t. Equations (20)–(22) preserve all later repairs and the actual tensor-square class.

## A raising criterion with its raw endpoint obstruction

Assume now $p\ge q+5$ and choose (16). The equation $d\widetilde\tau=0$ gives $C(d\eta_0)=0$. The commutator (7) yields the exact identity

$$
\boxed{
\widetilde\tau+\frac1q d(U\eta_0)
=\frac1q U(d\eta_0).
}
\tag{23}
$$

In particular, a C-primitive $\eta_0$ with $U(d\eta_0)=0$ would give an actual Jacobian primitive for $\widetilde\tau$. A simultaneous primitive satisfying $d\eta_0=0$ is sufficient. No such simultaneous choice is proved.

There is a precise finite continuation available from the upper gap. Put

$$
R=p-q-5\ge0.
$$

One can choose successive forms $\eta_s$ for $0\le s\le R$ with

$$
\eta_s\in\Lambda^{m-3-s}V_x\otimes\Lambda^{3+s}V_y,
\qquad d\eta_s=C\eta_{s+1}\quad(0\le s<R).
\tag{24}
$$

At each step $d\eta_s$ is a C-cycle. For $s<R$, its x-degree $2p-4-s$ is strictly larger than $N-p$, so the required principal primitive exists. The final unfilled term

$$
\boxed{
\omega_R=d\eta_R
\in\Lambda^{p+q+1}V_x\otimes\Lambda^{p-q-1}V_y,
\qquad C\omega_R=d\omega_R=0
}
\tag{25}
$$

lies exactly at the upper principal-cohomology endpoint. The upper gap no longer supplies another primitive there.
The preceding form has the specific degree $\eta_R\in\Lambda^{p+2}V_x\otimes\Lambda^{p-q-2}V_y$. It is an actual late-degree preimage, but is not asserted to be a C-cycle or a class in the late head.

Define a single candidate Jacobian primitive

$$
B_R=\sum_{s=0}^{R}
\frac{U^{s+1}\eta_s}{q^{s+1}(s+1)!}
\in\Lambda^{m-2}V_x\otimes\Lambda^2V_y.
\tag{26}
$$

The identity $dU^n=U^nd-nqCU^{n-1}$ makes the sum telescope and gives

$$
\boxed{
\widetilde\tau+dB_R
=\frac{U^{R+1}\omega_R}{q^{R+1}(R+1)!}.
}
\tag{27}
$$

All terms in (26) have the required common bidegree. The full family correction is $t^3P_tB_R$; it carries the corresponding $D_3B_R,D_5B_R,\ldots$ into every later odd coefficient.

Formula (27) is a Jacobian primitive criterion with the raw obstruction retained. It proves the cubic symbol is a Jacobian boundary if the displayed raised endpoint form is itself a Jacobian boundary, and in particular if it is zero. It does not replace that statement by C-exactness. Even when many x-generators in $U^{R+1}$ annihilate principal cohomology through $E^{\ge q}H_C=0$, the resulting conclusion is C-exactness of the raised form, which is a different boundary condition.

## Scope of the cubic improvement

For $p\ge q+4$, the cubic class modulo its full incoming ambiguity has a representative annihilated literally by C and d, whose U-raise is a d-boundary. For $p\ge q+5$, that representative is also C-exact. Equations (24)–(27) move the remaining test to an actual endpoint C-cycle with a specified raising operator and retain the corresponding full P-family boundary.

The incoming space $D_3\operatorname{Ann}(\mathcal J_C)^m$ remains in the quotient, and the endpoint class (25) is not proved zero or d-exact. These actual repairs therefore sharpen the location of the possible cubic symbol without asserting that it vanishes, that the quadratic symbol controls it, or that RC has been proved.
