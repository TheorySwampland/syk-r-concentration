# The primitive quadratic symbol in the Jacobian degeneration

Date: 2026-10-28. Status: the full boundary normalization, the canonical quadratic and cubic symbols, the quadratic raising-operator restriction, and the stated spectral-image descriptions are proved below. No rank of these symbol maps is determined. In particular, this note does not assert that the odd Jacobian row vanishes.

The [entry](../ENTRY.md) was reread in full. The [actual Jacobian degeneration](direct-principal-jacobian-degeneration.md) and the [all-first-failure secondary primitive](active-cycle-integrability.md#general-first-failure-scope-of-the-binary-operation) are inputs. The latter's displayed equations (29)--(32), including their boundary corrections, are the facts used below. No independently generic gradient matrix, finite parameter case, or numerical rank is introduced.

## The actual polarized cycle

Assume the first-failure setup

$$
q\ge5\text{ odd},\qquad N=2p+q+1,\qquad
p\ge q+1,\qquad A=H_C^p,
\tag{1}
$$

with full generic coefficients. Let $\alpha,\beta$ be actual bottom cycle representatives. The input supplies literal identities

$$
\alpha\beta=0,\qquad
C\zeta_{\alpha,\beta}=0,\qquad
(\iota_i\alpha)\beta=(\iota_iC)\zeta_{\alpha,\beta},
\qquad \deg\zeta_{\alpha,\beta}=2p-q.
\tag{2}
$$

It also gives $\zeta_{\beta,\alpha}=(-1)^{p+1}\zeta_{\alpha,\beta}$.

For a physical form $\gamma$, define its polarizations by

$$
\gamma(x+ty)=\sum_r t^r\gamma^{[r]}(x,y).
$$

Write $D_r=C^{[r]}$ and use the entire odd potential

$$
P_t=D_1+t^2D_3+t^4D_5+\cdots.
\tag{3}
$$

The literal polynomial form

$$
z(t)=\alpha(x+ty)\beta(x-ty)
=\sum_r t^r z_r,
\qquad
z_r=\sum_{i+j=r}(-1)^j\alpha^{[i]}\beta^{[j]},
\tag{4}
$$

is a $P_t$-cycle. This follows directly from $C(x+ty)\alpha(x+ty)=0$ and $C(x-ty)\beta(x-ty)=0$. For $t\ne0$, it represents the corresponding bottom tensor under the actual Künneth identification.

The literal product identity in (2), polarized with the same sign in both factors, gives

$$
\sum_{i+j=r}\alpha^{[i]}\beta^{[j]}=0
\quad\text{for every }r.
\tag{5}
$$

Consequently

$$
z_0=0,\qquad
z_1=2\alpha^{[1]}\beta=2D_1\zeta_{\alpha,\beta},
\qquad
\boxed{z_2=-2\alpha^{[1]}\beta^{[1]}.}
\tag{6}
$$

The middle equality uses the actual contraction identity in (2), not just the vanishing of a cohomology product.

## Normalize by the whole principal boundary

Set

$$
\boxed{
Z(t)=z(t)-2tP_t\zeta_{\alpha,\beta}.
}
\tag{7}
$$

This is still a $P_t$-cycle in the same nonzero-fiber class. It has no terms of y-degree zero or one. Every odd contraction is retained in (7): its coefficient of degree $r$ is

$$
Z_r=
\begin{cases}
z_r,&r\text{ even},\\
z_r-2D_r\zeta_{\alpha,\beta},&r\text{ odd},
\end{cases}
\tag{8}
$$

with $D_r=0$ when $r>q$. In particular,

$$
Z_2=-2\alpha^{[1]}\beta^{[1]},
\qquad
Z_3=z_3-2D_3\zeta_{\alpha,\beta},
\qquad
Z_5=z_5-2D_5\zeta_{\alpha,\beta}.
\tag{9}
$$

Replacing (7) by subtraction of $2D_1\zeta$ alone would lose the cubic and higher corrections.

## The leading symbols are independent of representatives

Change representatives by $\alpha'=\alpha+Ca$, $\beta'=\beta+Cb$, with $\deg a=\deg b=p-q$. Put $\gamma_\pm=\gamma(x\pm ty)$ and

$$
R_t=a_+\beta_-+(-1)^{p+1}\alpha_+b_-+a_+C_-b_-.
\tag{10}
$$

A direct multiplication, using the two actual cycle equations, gives

$$
z'(t)-z(t)=2tP_tR_t.
\tag{11}
$$

The saved boundary formula for the secondary primitive is exactly

$$
\zeta_{\alpha',\beta'}-\zeta_{\alpha,\beta}
=a\beta+(-1)^{p+1}\alpha b+aCb
=R_0.
\tag{12}
$$

Therefore the normalized representatives satisfy the stronger identity

$$
\boxed{Z'(t)-Z(t)=2tP_t(R_t-R_0).}
\tag{13}
$$

Since $R_t-R_0$ is divisible by $t$, the changes of $Z_2$ and $Z_3$ are respectively $2D_1R_1$ and $2D_1R_2$. They are actual Jacobian boundaries. Both leading symbols thus define canonical bilinear maps on $A\otimes A$ into the corresponding $D_1$-homology groups. This retains the entire representative correction, including the term $aCb$.

## Exchange selects two different tensor symmetries

Exchanging the two bottom inputs in (4) gives

$$
z_{\beta,\alpha,r}=(-1)^{p+r}z_{\alpha,\beta,r}.
\tag{14}
$$

The correction (8) has the same symmetry. Thus the quadratic symbol

$$
\boxed{\nu_C([\alpha],[\beta])=[-2\alpha^{[1]}\beta^{[1]}]}
\tag{15}
$$

has symmetry $(-1)^p$. It is defined on $\operatorname{Sym}^2A$ when $p$ is even and on $\Lambda^2A$ when $p$ is odd. The normalized cubic symbol

$$
\boxed{\tau_C([\alpha],[\beta])=[z_3-2D_3\zeta_{\alpha,\beta}]}
\tag{16}
$$

has the opposite symmetry, $(-1)^{p+1}$.

In particular the secondary primitive $\zeta$ belongs to the cubic symbol's input symmetry, not the quadratic symbol's. A linear correction built only from $\zeta$ and C preserves its input-exchange symmetry and cannot remove (15) in the other channel. This is an exact restriction of the actual polarization, not an assertion that (15) is nonzero.

## A literal raising-operator restriction

Let

$$
U=\sum_i x_i\iota_{y_i},
\qquad
L=\sum_i y_i\iota_{x_i}.
\tag{17}
$$

These are even derivations of the two-copy exterior algebra. Direct polarization gives

$$
U\alpha^{[1]}=p\alpha,
\qquad U\beta^{[1]}=p\beta,
\qquad U D_1=qC(x).
\tag{18}
$$

Using the degree-one identity in (5), the actual representative of (15) satisfies

$$
\boxed{
U Z_2=-2p\bigl(\alpha\beta^{[1]}+\alpha^{[1]}\beta\bigr)=0.
}
\tag{19}
$$

It lies in the explicitly specified primitive polarization subspace

$$
\ker\left[U:
\Lambda^{2p-2}V_x\otimes\Lambda^2V_y
\longrightarrow
\Lambda^{2p-1}V_x\otimes V_y\right].
\tag{20}
$$

Its x-minus-y weight is $2p-4$. No irreducible-decomposition theorem is needed for (19)--(20).

The lowest cycle equation gives $D_1Z_2=0$. Applying U and using $[U,M_{D_1}]=qM_{C(x)}$ then gives the additional literal equation

$$
\boxed{C(x)Z_2=0.}
\tag{21}
$$

Thus the actual quadratic tensor symbol is simultaneously primitive for U and annihilated by the original x-copy principal form and by its first polarization. This restricts its possible location inside the correlated Jacobian homology, but does not compute its rank there.

There is one immediate later-bottom consequence. The x-degree of $Z_2$ is $2p-2$, while the first-failure support ends at $p+q+1$. If $p\ge q+4$, then $2p-2>p+q+1$, so (21) makes every x-coefficient a C-boundary. One can choose

$$
Z_2=C(x)\eta,
\qquad
\eta\in\Lambda^{2p-q-2}V_x\otimes\Lambda^2V_y.
\tag{21a}
$$

This is not a $D_1$-boundary assertion. The equation $D_1Z_2=0$ only gives $C(x)D_1\eta=0$. To kill (15) one would still need an actual Jacobian-Koszul primitive of y-degree one, with $D_1h=Z_2$. Equation (21a) has a different differential and does not supply that lift.

## The quadratic symbol is permanent and has an exact image

Filter the full complex by y-degree. After taking $D_1$-homology, every higher effective differential has odd y-degree increase at least three. The full cycle (7) supplies a compatible completion of (15) for every outgoing higher differential. Concretely, the first two even-channel equations are

$$
D_1z_4+D_3Z_2=0,
\qquad
D_1z_6+D_3z_4+D_5Z_2=0.
\tag{22}
$$

The second equation shows why the quintic contraction cannot be dropped when treating the next transfer. The remaining terms are supplied by the same full polynomial cycle.

No incoming higher differential can reach y-degree two from a nonnegative y-degree. Consequently every nonzero value of $\nu_C$ is a permanent class. Let $\mathcal H=H_P^{2p}\simeq A\otimes A$ at $t=1$, with its descending y-filtration. Equation (7) puts every class in filtration at least two, and every total class is represented by a sum of the polarized tensors (4). It follows that

$$
\boxed{
\operatorname{im}\nu_C\simeq\operatorname{gr}_y^2\mathcal H,
\qquad
\ker\nu_C=F_y^3\mathcal H
\quad\text{under the Künneth identification}.
}
\tag{23}
$$

The kernel statement includes the opposite exchange channel, which already starts in y-degree three. Equation (23) does not make $\nu_C$ injective on its own symmetry channel, and does not prove that its image is nonzero when $A\ne0$.

The y-degree-two special-fiber group is the component with Koszul index $i=N-2$ in the original row of the degeneration note. Through its perfect duality it corresponds to the critical dual-row component $H_2(\mathcal J_C;E)_{3q+1}$. Thus (19)--(23) locate a precise actual tensor image in that component, rather than making a statement about the entire Jacobian row.

## The cubic symbol has a real incoming ambiguity

The odd exchange channel of (7) begins at y-degree three, with symbol (16). Its full outgoing completion uses, in particular, the corrected term $Z_5=z_5-2D_5\zeta$. There is, however, a possible incoming cubic transfer from y-degree zero and total physical degree $2p-q$. That source is exactly

$$
\operatorname{Ann}_E(\mathcal J_C)^{2p-q},
\tag{24}
$$

because a y-free form is a $D_1$-cycle precisely when every actual $J_i=\iota_iC$ annihilates it, and there is no negative-y incoming boundary. Its first transfer is

$$
a\longmapsto[D_3a]
\quad\text{in y-degree three}.
\tag{25}
$$

No higher odd transfer can enter y-degree three from nonnegative degree. Thus the y-degree-three final piece is the image of (16) after passage through the quotient by (25). The possible intersection of $\operatorname{im}\tau_C$ with that incoming image is not discarded or computed.

The absence of final y-degree zero and one, proved by (7), therefore does not mean that their special-fiber groups vanish. They may support outgoing transfers. In particular an elementary nonzero bound for the critical positive odd Jacobian row is consistent with this normalization and is not a contradiction to concentration.

## What remains undetermined

The new structural output is the actual permanent quadratic image (15), (19)--(23), together with the normalized cubic class and its precise incoming source (24). The opposite tensor symmetries explain why the secondary primitive's existing correction removes the linear symbol without removing the quadratic symbol.

No argument here determines whether $\nu_C$ kills a nonzero part of its input symmetry channel, whether all bottom tensors can move to still higher filtration, or how much of (16) is an incoming cubic image. Those are actual correlated multiplication questions. The symmetry restriction and complete boundary normalization do not supply an all-N RC theorem or a generic counterexample.
