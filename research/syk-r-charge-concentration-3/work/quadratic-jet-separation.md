# Quadratic transport and its derivation kernel

Date: 2026-10-28. Status: the actual transport factorization and the derivation obstruction below are proved. They identify a precise limitation of blanket quadratic faithfulness and a restricted actual branch that is excluded. Generic injectivity of the full second obstruction remains unresolved.

The leading quadratic term of the second-jet obstruction is controlled by one uniquely determined coefficient transport. Its vanishing cannot force that transport to be zero without using its actual factorization: every degree-zero derivation on the critical exterior component produces a vector-Koszul boundary in the quadratic potential. For such a derivation to be an actual transport, it must be conformal symplectic and satisfy a strong simultaneous image condition through the same base. The scalar branch is excluded on a nonempty actual coefficient open.

## Actual transport on the first free invisible branch

Use the exact setup of [joint-column-separation.md](joint-column-separation.md) and [second-jet-compatibility.md](second-jet-compatibility.md). In particular,

$$
P=(\Lambda^{2s}W/\mathbb CD)\oplus
(\Lambda^{2s-1}W)^{\oplus2}\oplus\Lambda^{2s-2}W,
\qquad D=L_W^s,
$$

$$
\mathcal A=\Lambda^{2s}W\oplus
(\Lambda^{2s+1}W)^{\oplus2}\oplus\Lambda^{2s+2}W,
$$

$$
\mathcal E=\Lambda^{2s-1}W\oplus
(\Lambda^{2s}W)^{\oplus2}\oplus\Lambda^{2s+1}W,
$$

$$
\bar T=(\Lambda W/(D))_{4s}/CZ,\qquad
J:P\hookrightarrow\bar T\oplus\bar T,
\qquad Jp=(Ap,Bp).
$$

Assume the inherited base injection and common-constant-kernel vanishing. Write $\alpha=(g_f)_g$ and $\beta=(-g_e)_g$, so $F_\alpha=A$, $F_\beta=B$.

Let $k=xu_0+yu_1\ne0$ be an actual linear pencil kernel satisfying

$$
Au_0=0,\qquad Au_1+Bu_0=0,\qquad Bu_1=0.
\tag{1}
$$

Suppose it is invisible to every corrected free first direction:

$$
\Gamma_k(\theta)=[(F_\theta u_0,F_\theta u_1)]=0
\quad(\theta\in\mathcal A).
\tag{2}
$$

Because $J$ is injective, (2) defines a unique linear transport

$$
\boxed{
T_k:\mathcal A\longrightarrow P,
\qquad
J T_k(\theta)=(F_\theta u_0,F_\theta u_1).}
\tag{3}
$$

The same actual $A,B$ and base quotient are used for every $\theta$. The pencil equations give the useful normalization

$$
\boxed{T_k(\alpha)=-u_0,\qquad T_k(\beta)=-u_1.}
\tag{4}
$$

For example, $J(-u_0)=(0,-Bu_0)=(Au_0,Au_1)$, which proves the first equality; the second is analogous. In particular, $T_k$ is nonzero and its image contains the independent vectors $u_0,u_1$.

Set

$$
R_0=\Lambda W/(D,a_0,b_0,c_0,d_0).
$$

Every coefficient direction in the defining ideal of $R_0$ acts trivially on $\bar T$. Equation (3) and injectivity of $J$ therefore show that $T_k$ factors through

$$
\boxed{
(R_0)_{2s}\oplus(R_0)_{2s+1}^{\oplus2}
\oplus(R_0)_{2s+2}.}
\tag{5}
$$

This retains more than the $D$ quotient. For instance, the two middle inputs kill $DW$ and $\mathbb C a_0$, and the last input kills $D\Lambda^2W+a_0W+\mathbb Cb_0+\mathbb Cc_0$.

## Exact highest quadratic term

For $\tau\in\mathcal E$ and $v\in W$, write $v\tau=(v\tau_g)_g\in\mathcal A$. On the branch (2), the linear part of the unique first correction from the second-jet theorem is

$$
\boxed{\mathsf B^{\mathrm{lin}}_\tau(v)=-T_k(v\tau).}
\tag{6}
$$

Indeed the free transverse coefficient variation contributes the negative of the paired evaluation $(F_{v\tau}u_0,F_{v\tau}u_1)$, while the correlated source derivative contributes the negative of $J\mathsf B^{\mathrm{lin}}_\tau(v)$. Their sum must vanish; (3) gives (6).

Consequently the highest quadratic term of the actual second obstruction is, up to its fixed overall sign,

$$
\boxed{
\mathcal P_k(\tau)=
\left[\sum_g\tau_g\,T_{k,g}(v\tau)\right]
\in C_1(R_0)_{4s-1}.}
\tag{7}
$$

This is the full same-parameter transport: $T_{k,g}(v\tau)$ can depend on all four components of $\tau$. Replacing it by an independently chosen source map or by four unrelated transports changes the problem.

Its polarized form is

$$
\mathcal P_k(\tau+\sigma)-\mathcal P_k(\tau)-\mathcal P_k(\sigma)
=\left[\sum_g\tau_gT_{k,g}(v\sigma)
+\sigma_gT_{k,g}(v\tau)\right].
\tag{8}
$$

The quotient in (7)--(8) is the exact Cartan quotient of the same $R_0$. The separate Euler obstruction in [line-base-euler.md](line-base-euler.md) prevents replacing it by an unproved full linearity assertion.

## A complete derivation kernel before the base quotient

Let $\delta$ be any degree-zero derivation of $\Lambda W$, determined by an endomorphism of $W$. Consider the pure critical transport

$$
T(\theta)_a=\delta(\theta_a),\qquad
T(\theta)_b=T(\theta)_c=T(\theta)_d=0,
\tag{9}
$$

and zero dependence on the noncritical input components. For now this is an ambient transport, not an assertion that it satisfies (3).

**Theorem.** The quadratic potential of (9) is zero in the ambient Cartan quotient, for every $s\ge2$ and every $\tau$.

Only the critical omitted form $\tau_a\in\Lambda^{2s-1}W$ contributes. It has odd degree, so $\tau_a^2=0$. Since $\delta$ has degree zero,

$$
\begin{aligned}
\tau_a\delta(v\tau_a)
&=\tau_a\delta(v)\tau_a+\tau_a v\delta(\tau_a)\\
&=-\delta(v)\tau_a^2-v\tau_a\delta(\tau_a)\\
&=-v\bigl(\tau_a\delta(\tau_a)\bigr).
\end{aligned}
\tag{10}
$$

This is a vector-Koszul boundary before quotienting by $D$ or by any base coefficient. Its class is therefore also zero in $C_1(R_0)_{4s-1}$.

Thus an argument that derives $T_k=0$ solely from vanishing of the quadratic potential is false for unrestricted transports. The invisible family includes all linear vector fields on $W$, not only a scalar identity or a low-rank skew operator. This is a failure mechanism for a proposed proof method; no nonzero actual generic line kernel is constructed by it.

## What actual factorization forces on that family

Suppose a pure critical transport of the form (9) does satisfy the actual factorization (3). Then it descends to the critical quotient $\Lambda^{2s}W/\mathbb CD$. Taking the ineffective coefficient direction $\theta_a=D$ in (3) gives

$$
\delta D\in\mathbb CD.
$$

Since $D=L_W^s$,

$$
\delta D=sL_W^{s-1}\delta L_W.
$$

Multiplication by $L_W^{s-1}$ is injective on $\Lambda^2W$ in this range. Hence

$$
\boxed{\delta L_W\in\mathbb CL_W.}
\tag{11}
$$

The underlying endomorphism is conformal symplectic. Therefore an arbitrary vector field from (10) cannot simply be declared an actual transport.

Write $\alpha_a=a_f$ and $\beta_a=-a_e$ for the critical first-layer coefficients. Equations (4) force

$$
u_{a,0}=-\delta\alpha_a,\qquad
u_{a,1}=-\delta\beta_a,
\qquad u_{g,i}=0\quad(g\ne a).
\tag{12}
$$

Using (3) on an arbitrary critical $\theta\in\Lambda^{2s}W$, and the even degree of these forms, gives

$$
\boxed{
\delta(\alpha_a\theta)\in CZ,
\qquad
\delta(\beta_a\theta)\in CZ
\quad\text{inside }T=(\Lambda W/(D))_{4s}.}
\tag{13}
$$

Equation (11) makes the action of $\delta$ on $T$ well defined. The base in (13) is exactly the original $CZ$; it is not replaced by an independently chosen subspace. These simultaneous image conditions are the concrete remaining burden for the nonscalar derivation branch.

## Exclusion of scalar transport

The scalar branch of (9) is excluded on a nonempty actual coefficient open for every $s\ge2$.

Suppose the induced action of $\delta$ on the critical quotient is $t\operatorname{id}$. Then (12) gives $u_{a,0}=-t\alpha_a$. The first pencil equation in (1) implies

$$
t[\alpha_a^2]=0\in\bar T.
$$

For any fixed injective base $C$, the condition $[\alpha_a^2]\ne0$ is a nonempty Zariski open. Indeed, squares of even $2s$-forms span $T$: polarization expresses products as combinations of squares, and products of degree-$2s$ exterior forms span degree $4s$. Since $CZ$ is a proper subspace of $T$, it cannot contain every such square.

Thus $t=0$ on that open, and (12) then gives $k=0$. Intersecting with the inherited nonempty coefficient opens retains a nonempty full actual coefficient open.

The same argument does not remove a nonscalar conformal symplectic $\delta$. Its annihilation of the two product spaces in (13) is stronger than vanishing of three scalar products, but has not been proved impossible here.

## Relation to the binary raising operation

The effective first free target is

$$
\operatorname{Soc}(\operatorname{coker}N)_1
\cong K_2/(xK_1+yK_1),\qquad N=xA+yB,
$$

as proved in [joint-column-separation.md](joint-column-separation.md). The first-free-invisible condition (2) kills every such first coefficient action.

Consequently, for any coefficient-field-linear raising operations on the new-generator quotients whose first action is this $\Gamma$, every ordinary second iterate also vanishes on the class of $k$: the second operation is being applied to zero. Therefore a nonzero class (7), if established, cannot be inferred merely from that ordinary binary second iterate. Its construction retains the uniquely determined nullhomotopy $T_k$ in (3), and its target is the $W$-Cartan quotient of $R_0$, not the quotient of new cubic binary-pencil generators.

No identification between those two targets is asserted. An actual bridge would have to preserve the common source lift and explain the effect of its nullhomotopy, rather than identifying two quadratic expressions by their degree alone.

## Remaining separation step

The precise open question is whether the actual transport conditions (3)--(5), together with the pencil equations, exclude every nonzero transport whose quadratic class (7) vanishes identically. The derivation calculation proves that unrestricted quadratic faithfulness cannot answer it. It also supplies the concrete necessary conditions (11)--(13) for one whole invisible family, while the scalar subfamily is eliminated.

Even nonvanishing of (7) for every fixed nonzero $k$ would still have to be combined with a coefficient-incidence or moving-kernel argument to produce one omitted coefficient tuple that detects every relevant line kernel. The exact first and second compatibility conditions retain that requirement. No finite exterior instance or numerical rank computation is used in this note.
