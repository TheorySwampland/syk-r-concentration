# Source support under the actual collision Schur recursion

Date: 2026-10-28. Status: the current-module filtration, exact old-image growth law, and companion-state law below are proved. A proper fixed source module closed under the complete recursion is not established. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full for this continuation. The completed [Möbius resolvent proof](mobius-collision-resolvent.md) remains frozen. This note turns its multiplier support into a statement about a specified actual old-image inverse. It retains every coefficient of the common H,G family and explicitly distinguishes the forced old-image lift from the free old-kernel coordinates required by later normal quotients.

## The current module of the leading parameter

Work over the field $K=\mathbb C(v,w)$ of the same generic mixed direction. On the $2q$-site D block let

$$
\mathfrak u_D=\operatorname{span}_K\{f_i,h_i,z_i:i\in D\},
\qquad h_i=1-2z_if_i.
$$

For a subspace $Z\subset K_3(w)=\ker(F_w^3|P_q(T_D))$, define

$$
\boxed{
\mathcal J_r(Z)=\operatorname{span}_K
\{O_1\cdots O_s z:0\le s\le r,\ O_i\in\mathfrak u_D,\ z\in Z\}.}
\tag{1}
$$

Here $\mathcal J_0(Z)=Z$. This is a filtration of actual correlated D fields, not a direct sum of independently chosen copies of primitive modules. In particular mixed words such as $h_if_jz$ are retained. Coordinate-deletion fields and their ordinary raising strings alone are not assumed to exhaust (1).

Each $\mathcal J_r$ is stable under the global D $\mathfrak{sl}_2$. Indeed z is a spin-zero vector, so a global generator acting on a word in (1) is the sum of its commutators with the individual factors. Each commutator remains in $\mathfrak u_D$. The same argument proves

$$
\mathfrak u_D\mathcal J_r\subset\mathcal J_{r+1},
\qquad
\mathcal J_r\text{ has only D spins at most }r.
\tag{2}
$$

Thus its D primitive indices are at least $q-r$. Ordinary primitive projectors, degree projections, and all D string operations preserve $\mathcal J_r$.

Let S be the actual source $E\oplus P_q(T_{3q})$, with $E=\ker(f^3|(T_{3q})_{q+1})$, and let T be the four actual target rows. Define $S_r$ and $T_r$ by intersecting each relevant graded component with $T_C\otimes\mathcal J_r(Z)$ and retaining C primitive indices at most r. Their primitive-pair envelope is therefore

$$
0\le i_C\le r,\qquad q-r\le j_D\le q.
\tag{2a}
$$

The actual leading graph $\Gamma_q(Z)$ is contained in $S_2$, because its C indices are zero, one and two and its D factors are $z,F_wz,F_w^2z$.

## An old-image inverse that preserves the module

At the base, $G_0=\pi_q(X^q)$ and $H_0=LG_0$ are polynomials in the two unweighted raising operators. The actual old map

$$
A_0:S\longrightarrow T
$$

is block diagonal in the separate C/D primitive indices. On each primitive multiplicity space it is the identity on the primitive field tensored with its saved scalar string matrix.

Choose a complement to the kernel and image of each such scalar matrix, and let

$$
U:T\longrightarrow S,
\qquad A_0U=P_{\mathrm{im}},\quad UA_0=P_{\mathrm{src}},
\tag{3}
$$

be the resulting partial inverse, extended by zero on the chosen old cokernel. All choices are made in the scalar string factor. This is the same type of equivariant inverse used in the completed normal calculations; it adds no old-kernel component.

Because $\mathcal J_r$ is a global D submodule, its primitive multiplicity subspaces are preserved by the identity factor of (3). Consequently

$$
\boxed{A_0S_r\subset T_r,\qquad UT_r\subset S_r.}
\tag{4}
$$

This is a statement about the actual old-image inverse, stronger than an index-only support statement. It does not require $\mathcal J_r$ to be invariant under the D permutation group.

## All-order multiplier growth

Take the genuine affine mixed curve $a_C(t)=c+tv$, $a_D(t)=d+tw$, with the fixed nonzero base values from the collision construction. Write

$$
A(t)=A_0+\sum_{m=1}^{D}t^mA_m,
\qquad D=q+1.
\tag{5}
$$

Every $A_m$ is the actual shared-coefficient augmented map; no row coefficient is independently varied.

**Theorem.** For all $r\ge0$,

$$
\boxed{
A(t)S_r\subset T_{r+2}\otimes_KK[t],
\qquad
A_mS_r\subset T_{r+\min(m,2)}\quad(m\ge1).}
\tag{6}
$$

For the first assertion, the exact primitive-projector resolvent has D multiplication factor $P_D\exp(W_b)$, where b is fractional linear in the actual w. For a word O of length at most r,

$$
e^{W_b}Oz=(\operatorname{Ad}_{e^{W_b}}O)e^{W_b}z.
$$

Conjugation by $e^{W_b}$ preserves the local space $\mathfrak u_D$, as in the explicit formula

$$
e^{W_b}f_ie^{-W_b}=f_i-b_ih_i-b_i^2z_i.
$$

The Möbius theorem gives $F_b^3z=0$. Therefore $e^{W_b}z$ lies in $\mathcal J_2$: it is the exact sum of z, a global raising of $F_bz$, and a global raising of $F_b^2z$. The conjugated word then puts the result in $\mathcal J_{r+2}$. Outside global raising factors preserve this module by (2), so the actual primitive projection does also.

The fixed coefficient operator $\mathscr R$ preserves the fractional linear D-weight locus. Its derivatives change only the coefficient vectors of the local current operators, not their number. Hence this argument applies to all actual multipliers $H,fH,f^2H,G$. The source operations f and $f^2$ likewise preserve $\mathcal J_r$.

The upper D degree is then $q+r+2$. The four target total degrees are $2q+2,2q+1,2q,2q+1$, so their respective C primitive indices are at most

$$
r,\quad r+1,\quad r+2,\quad r+1.
\tag{6a}
$$

This proves the first statement in (6), including the C restriction in (2a), for all four rows simultaneously.

There is a complementary order bound. The coefficient of $t^m$ in any actual multiplier is homogeneous of degree m in the direction variables v,w. A monomial of those variables names at most m D sites. Outside those named sites its Boolean coefficient is invariant under all D permutations, since the base D weights are equal. It is therefore a polynomial in Y and the coordinate multipliers at the named sites. Each named coordinate is square-free, so at most m local current factors are required; all Y factors preserve $\mathcal J_r$. This argument remains valid after the coefficient projections and $\mathscr R$ construction, which are permutation equivariant. The same named-site argument on C expresses its coefficient using X and at most m C local currents. Each such current changes the C spin, and hence the C primitive index, by at most one. Thus $A_mS_r\subset T_{r+m}$. Intersecting this bound with the first assertion of (6) gives the stated $\min(m,2)$ bound.

In particular every exact old-image transition satisfies

$$
\boxed{-UA_m:S_r\longrightarrow S_{r+\min(m,2)}.}
\tag{7}
$$

A word of h such transitions applied to the leading graph is contained in $S_{2+2h}$. If its total parameter order is n, the sharper containment is $S_{2+\min(n,2h)}$. The primitive multiplicity relations inherited from Z remain part of these spaces.

## Exact Schur module and free kernel coordinate

Put $\Delta(t)=A(t)-A_0$ and $Q=I-A_0U$. Since $UA_0$ is the projection off $K_0=\ker A_0$, every exact source field has a unique old-kernel coordinate $k(t)$ and satisfies

$$
x(t)=k(t)-U\Delta(t)x(t),
\qquad k(t)\in K_0\otimes_KK[[t]].
$$

Thus the complete old-image elimination is

$$
\boxed{
x(t)=E(t)k(t),\qquad E(t)=(I+U\Delta(t))^{-1},
\qquad \mathcal S(t)k(t)=0,}
$$

$$
\mathcal S(t)=Q\Delta(t)E(t)|_{K_0}.
\tag{8}
$$

The inverse exists formally and rationally because its value at zero is the identity. Equation (8) retains all four actual rows. It is equivalent to $A(t)x(t)=0$ and makes no normal truncation.

The smallest source space generated from the leading graph by the chosen old-image inverse is

$$
\boxed{
\mathcal M_\Gamma
=\sum_{h\ge0}\sum_{m_1,\ldots,m_h\ge1}
(-UA_{m_h})\cdots(-UA_{m_1})\Gamma_q(Z).}
\tag{9}
$$

The hth word layer is contained in $S_{2+2h}$ by (7). In particular the canonical section $E(t)\Gamma_q(z)$ has its order-n coefficient in $S_{n+2}$. Formula (9) is an actual correlated operator module, not a free replacement for its coefficients.

The remaining normal quotient is essential. A true extension of a leading $\Gamma_q(z)$ permits

$$
k(t)=\Gamma_q(z)+t k_1+t^2k_2+\cdots,
\qquad k_i\in K_0,
\tag{10}
$$

and these free coordinates can cancel later values of $\mathcal S(t)$. They are not assumed to lie in $\mathcal M_\Gamma$ or in one fixed $S_r$. Consequently a nonzero residual on the canonical section alone is not a rank certificate. Showing that all useful coordinates in (10) may be confined to a proper controlled module remains a separate obligation.

## A support-preserving companion inverse

The exact companion pencil has source coordinates $x_0,\ldots,x_{D-1}$ and rows

$$
\mathcal L_0x=
\left(A_0x_0+\sum_{m=1}^{D-1}A_mx_m, x_1,\ldots,x_{D-1}\right),
$$

$$
\mathcal L_1x=
\left(A_Dx_{D-1},\ -x_0,\ldots,-x_{D-2}\right).
\tag{11}
$$

Define its actual partial inverse by

$$
\boxed{
\mathcal U(y_0,y_1,\ldots,y_{D-1})
=\left(U\left[y_0-\sum_{m=1}^{D-1}A_my_m\right],
y_1,\ldots,y_{D-1}\right).}
\tag{12}
$$

Then $\mathcal U\mathcal L_0$ is the source projection whose only missing coordinate is $K_0$ in the first position. Its target remainder is

$$
(I-\mathcal L_0\mathcal U)y
=\left(Q\left[y_0-\sum_{m=1}^{D-1}A_my_m\right],0,\ldots,0\right).
\tag{13}
$$

This explicitly preserves every companion consistency equation. In particular it does not replace the inverse of the companion old matrix by the inverse of $A_0$ on its top row alone.

Set $\sigma_m=\min(m,2)$ and introduce the weighted source and target filtrations

$$
\mathcal V_r=\bigoplus_{m=0}^{D-1}S_{r-\sigma_m},
\qquad
\mathcal T_r=T_r\oplus\bigoplus_{m=1}^{D-1}S_{r-\sigma_m},
\tag{14}
$$

with negative filtration spaces zero. Equations (6) and (12) prove

$$
\mathcal L_0\mathcal V_r\subset\mathcal T_r,
\qquad
\mathcal U\mathcal T_r\subset\mathcal V_r,
\qquad
\mathcal L_1\mathcal V_r\subset\mathcal T_{r+1}.
$$

Therefore the exact chosen companion transition obeys

$$
\boxed{
\mathcal R=-\mathcal U\mathcal L_1:
\mathcal V_r\longrightarrow\mathcal V_{r+1},}
$$

$$
\mathcal R(x_0,\ldots,x_{D-1})
=\left(-U\sum_{m=1}^{D}A_mx_{m-1},\ x_0,\ldots,x_{D-2}\right).
\tag{15}
$$

The embedded leading graph is in $\mathcal V_2$, so its nth forced companion state is in $\mathcal V_{n+2}$. This is a finite support growth law for the true old-image recursion, with the actual higher coefficients retained. More precisely the exact forced-state module is $\operatorname{span}_K\{\mathcal R^n(\Gamma_q(z),0,\ldots,0):n\ge0,z\in Z\}$. Formula (9) is its coefficient-word envelope; separate words in that envelope are not assumed to occur independently in the actual one-parameter Schur sum.

The actual output at a state x is $Q\sum_{m=1}^{D}A_mx_{m-1}$. It must vanish, and the next state may be $\mathcal Rx+(k,0,\ldots,0)$ with arbitrary $k\in K_0$. Thus the eventual Wong restriction still imposes (13) at every stage and permits precisely the kernel controls (10). The support growth law does not remove those controls.

## Why the filtration does not itself terminate the kernel

The filtration is designed to give a valid growth law, not a proper invariant space automatically. Its spin bound becomes vacuous once $r\ge q$, and the full current module is even larger than its spin envelope. In fact, if $Z\ne0$ then

$$
\mathcal J_{2q}(Z)=T_D.
\tag{16}
$$

To prove this, choose one nonzero monomial coefficient of some $z\in Z$. Every matrix unit from that monomial to any target monomial is a tensor product of $2q$ one-site endomorphisms. Each one-site endomorphism lies in $\operatorname{span}\{I,f_i,h_i,z_i\}$. Expanding their product uses at most $2q$ local factors and produces that target monomial from z. Thus (16) is an elementary saturation statement, not an elimination theorem.

Requiring invariance under every individual local current would likewise force a nonzero state space to be the whole D tensor module. The actual transitions in (7) and (15) are correlated combinations of those currents, so this observation does not say that $\mathcal M_\Gamma$ is the whole source. It explains why replacing those combinations by every allowed current word would erase the remaining structure.

There is also a sharper obstruction within the actual resolvent fields. The [distinct-pole theorem](collision-resolvent-pole-obstruction.md) uses one fixed actual affine D-weight family and its conformal vector $R_q\in K_2\subset K_3$. Each individual resolvent lowering squares to zero on $R_q$, but m distinct projector poles generate a full $2^m$-dimensional Boolean module for every $m\le q$. Thus shared weights and individual Möbius nilpotence do not give a fixed bound on the number of nonzero successive resolvent factors. That theorem does not assert that the corresponding words survive the correlated actual Schur sum. It identifies precisely why cancellation among the actual coefficient combinations, or a smaller actual quotient, is required.

The concrete next question is whether the actual Schur operators preserve a proper submodule of (9), after the free old-kernel coordinates and their lower-normal relations have been incorporated. A fixed enlarged primitive rectangle, or a controlled quotient of the current filtration, would answer that question. The present result establishes the exact growth and companion transport needed to formulate that test; it does not supply the missing invariant quotient or a complete collision rank.

No finite model instance, numerical exterior rank, RESULT edit, or commit was used.
