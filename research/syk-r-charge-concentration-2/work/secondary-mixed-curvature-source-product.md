# Mixed secondary curvature and the source product

Date: 2026-10-27. Author: Lacia research team. Status: an exact second-variation identification with a forced-source quotient, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The mixed component of the actual Schur alternating tensor, with one arbitrary $\eta$ direction and one exact gauge direction, records the literal source product $K^2$. Differentiating this component includes the second derivatives of the moving kernel sections, but those second repairs cancel; what remains is precisely the derivative of $K^2$. Removing the forced source slots identifies the detected tensor with $K^2/(HW\cdot K)$. This is a structural identification, not a new annihilator statement or a proof that this quotient vanishes.

## Actual section and its derivative

Let $q\ge29$ be odd, $N=3q-3$, and $E=\Lambda W$. Fix a general full pair $(\eta,H)$ with

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{1}
$$

Work on its constant-rank open. Write

$$
K=\ker(\eta H^{-1}\eta)\subset E^{q-4},
\qquad T=H^{-1}\eta.
\tag{2}
$$

For local source sections $c_i(\eta)\in K_\eta$, with $H$ fixed, put $d_i=Tc_i$. The actual equations and generic conormal identities are

$$
Hd_i=\eta c_i,\qquad \eta d_i=0,
$$

$$
c_id_j+c_jd_i=0,\qquad d_id_j=0.
\tag{3}
$$

The last identity uses the full-$H$ generic open. The source conormal identity and the main mixed-curvature calculation below already hold at a fixed middle-isomorphism $H$ on its maximal-$\eta$-rank open.

For an $\eta$ direction $\theta\in E^q$, denote the actual section derivatives by

$$
a_{\theta,i}=\partial_\theta c_i,
\qquad b_{\theta,i}=\partial_\theta d_i.
$$

They satisfy

$$
Hb_{\theta,i}=\theta c_i+\eta a_{\theta,i},
\qquad
\eta b_{\theta,i}=-\theta d_i.
\tag{4}
$$

For two directions $\theta,\xi$, retain the second repairs as well:

$$
Hb_{\theta\xi,i}
=\theta a_{\xi,i}+\xi a_{\theta,i}+\eta a_{\theta\xi,i},
$$

$$
\eta b_{\theta\xi,i}
=-\theta b_{\xi,i}-\xi b_{\theta,i}.
\tag{5}
$$

In particular the second derivative of the source conormal equation is the literal identity

$$
\begin{aligned}
0={}&a_{\theta\xi,i}d_j
+a_{\theta,i}b_{\xi,j}
+a_{\xi,i}b_{\theta,j}
+c_i b_{\theta\xi,j}\\
&+a_{\theta\xi,j}d_i
+a_{\theta,j}b_{\xi,i}
+a_{\xi,j}b_{\theta,i}
+c_j b_{\theta\xi,i}.
\end{aligned}
\tag{6}
$$

The full-$H$ product equation gives, simultaneously,

$$
b_{\theta\xi,i}d_j
+b_{\theta,i}b_{\xi,j}
+b_{\xi,i}b_{\theta,j}
+d_i b_{\theta\xi,j}=0.
\tag{7}
$$

Neither (6) nor (7) permits discarding the second section derivatives.

## Intrinsic Schur alternating tensor

Use the actual symmetric linearization on

$$
V=E^{q-4}\oplus E^{q+1},
$$

$$
S_{\eta,H}((c,d),(c',d'))
=\int\bigl(Hdd'-\eta cd'-\eta c'd\bigr).
\tag{8}
$$

Its radical $\mathcal R$ is the graph of $T$ on $K$. The form induced on $V/\mathcal R$ is nondegenerate. For an $\eta$ direction $\theta$, the derivative of a radical section defines a canonical map

$$
\Gamma_\theta:\mathcal R\longrightarrow V/\mathcal R.
\tag{9}
$$

Changing a local extension changes its derivative by a radical vector, so (9) is well defined. Define

$$
\Omega(\theta,\xi;r_i,r_j)
=\overline S\bigl(\Gamma_\theta r_i,\Gamma_\xi r_j\bigr).
\tag{10}
$$

This is the intrinsic form of the alternating tensor in [secondary-kernel-second-variation.md](secondary-kernel-second-variation.md#alternating-mixed-tensor). It satisfies

$$
\Omega(\theta,\xi;r_i,r_j)
=-\Omega(\xi,\theta;r_i,r_j)
=-\Omega(\theta,\xi;r_j,r_i).
\tag{11}
$$

For example, differentiate $S r_i=0$ twice and pair with $r_j$. Since $S$ depends affinely on $\eta$ and the base radical kills the second section derivative, this gives alternation in $\theta,\xi$. Symmetry of $\overline S$ then gives alternation in the radical slots. Equivalently, (11) is the first $\eta$ derivative of the source conormal equation, paired with a coefficient direction. Its derivative is the second source-conormal relation (6).

The representative $r_{\theta,i}=(a_{\theta,i},b_{\theta,i})$ may be used in (10), but its source component is not generally a member of $K$.

## One gauge slot recovers the source product

For $\tau\in E^5$, let $g_\tau=H\tau\in E^q$. Along the actual gauge line

$$
\eta(t)=\eta+tH\tau,
$$

the secondary map and its source kernel are unchanged. A radical pair therefore extends by

$$
c_i(t)=c_i,\qquad d_i(t)=d_i+t\tau c_i.
\tag{12}
$$

Consequently $\Gamma_{g_\tau}r_j$ is represented by $(0,\tau c_j)$. Substituting this and (4) into (8)--(10) gives

$$
\begin{aligned}
\Omega(\theta,H\tau;r_i,r_j)
&=\int\bigl(Hb_{\theta,i}-\eta a_{\theta,i}\bigr)\tau c_j\\
&=\int\theta c_i\tau c_j
=-\int\theta\tau c_ic_j.
\end{aligned}
$$

Thus

$$
\boxed{\Omega(\theta,H\tau;r_i,r_j)
=-\int\theta\tau c_ic_j.}
\tag{13}
$$

The source repair cancels because of the actual first equation, rather than because it is zero.

Multiplication $E^q\otimes E^5\to E^{q+5}$ is surjective: each exterior monomial of degree $q+5$ can be split into such two factors. Exterior duality pairs $E^{q+5}$ perfectly with $E^{2q-8}$. Therefore the mixed tensor (13), allowing linear combinations of its coefficient pairs, determines the entire literal map

$$
\Lambda^2K\longrightarrow E^{2q-8},
\qquad c_i\wedge c_j\longmapsto c_ic_j.
\tag{14}
$$

In particular, replacing (11) by separate vanishing of its individual mixed terms would incorrectly set this actual product tensor to zero.

## Cancellation of the second repair

Differentiate (13) in another $\eta$ direction $\zeta$, using any actual local radical sections. The result is

$$
\boxed{
\partial_\zeta\Omega(\theta,H\tau;r_i,r_j)
=-\int\theta\tau
\bigl(a_{\zeta,i}c_j+c_i a_{\zeta,j}\bigr).
}
\tag{15}
$$

It is useful to verify this without suppressing the second derivatives. Differentiate the left side using the representative expression

$$
S_{\eta,H}\bigl(r_{\theta,i},(0,\tau c_j)\bigr).
$$

The derivative has three contributions:

$$
\begin{aligned}
&-\int\zeta a_{\theta,i}\tau c_j,\\
&\int\bigl(Hb_{\theta\zeta,i}-\eta a_{\theta\zeta,i}\bigr)\tau c_j
=\int\bigl(\theta a_{\zeta,i}+\zeta a_{\theta,i}\bigr)\tau c_j,\\
&\int\bigl(Hb_{\theta,i}-\eta a_{\theta,i}\bigr)\tau a_{\zeta,j}
=\int\theta c_i\tau a_{\zeta,j}.
\end{aligned}
\tag{16}
$$

The first contribution is the variation of the symmetric form itself. The second contains both second section repairs and uses (5). Its $\zeta a_{\theta,i}$ term cancels the first contribution. Reordering the remaining odd factors gives (15).

Thus this mixed part of the second source-conormal variation records exactly the moving product $K^2$. It does not supply a new literal annihilator. Further derivatives of this mixed component are the corresponding Leibniz derivatives of $c_ic_j$; source derivatives must still be retained.

## Removing the forced source slot

Set

$$
F_0=HW\subset K,\qquad R=K/F_0,
\qquad J_0=F_0K\subset E^{2q-8}.
\tag{17}
$$

Since the source degree is odd, multiplication gives the well-defined quotient tensor

$$
\boxed{
\overline\mu:\Lambda^2R\longrightarrow E^{2q-8}/J_0,
\qquad [c]\wedge[c']\longmapsto[cc'].
}
\tag{18}
$$

Its image is precisely $K^2/(HW\cdot K)$. Let

$$
J_0^\perp\subset E^{q+5}
\tag{19}
$$

be the annihilator under exterior duality. For $\omega\in J_0^\perp$, choose any expression $\omega=\sum_\nu\theta_\nu\tau_\nu$. The combination of mixed curvature values

$$
\sum_\nu\Omega(\theta_\nu,H\tau_\nu;r_i,r_j)
=-\int\omega c_ic_j
\tag{20}
$$

is independent of the expression, vanishes when one source is forced, and descends to $\Lambda^2R$. These combinations detect (18) faithfully: a class in $K^2/J_0$ is zero exactly when all pairings (20) vanish.

An individual pair $(\theta,H\tau)$ need not annihilate $J_0$ or descend to the extra-source quotient. The restriction in (19), imposed after taking linear combinations, is necessary.

If $\dim R=1$, then

$$
\boxed{K^2=HW\cdot K,\qquad \overline\mu=0.}
\tag{21}
$$

Indeed, write $K=HW+\mathbb Cc$. All products involving $HW$ lie in $J_0$, and $c^2=0$ by odd parity. Thus the mixed source-product curvature with its forced slots removed vanishes automatically in extra corank one. It cannot by itself rule out that case or its primitive correction.

## Literal alternating sector

The full-$H$ output product identity is compatible with a nonzero source product. On the gauge plane generated by $\tau,\sigma\in E^5$, sources stay fixed and the first output derivatives are $\tau c_i$ and $\sigma c_i$. The symmetric second-jet expression is

$$
(\tau c_i)(\sigma c_j)+(\sigma c_i)(\tau c_j)=0,
\tag{22}
$$

whereas its alternating counterpart is

$$
\boxed{(\tau c_i)(\sigma c_j)-(\sigma c_i)(\tau c_j)
=-2\tau\sigma c_ic_j.}
\tag{23}
$$

Equation (22) holds by the exterior signs alone and does not imply that either term vanishes. This is an actual coefficient family with unchanged source kernel and explicit output sections. It exhibits the allowed alternating coefficient/source sector directly, rather than replacing it with an independent matrix example.

The result identifies exactly what the mixed second variation sees: the literal source product, or its quotient (18) after the forced slots are removed, together with its derivatives. No vanishing of that product quotient, new annihilator of the higher relation module, non-coordinate stationary coefficient, or upper bound for $\delta_1$ is proved here. Fully nongauge components of the second source-conormal variation remain a separate possible source of information.
