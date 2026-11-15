# The evaluated part of the complete depth-zero normal

Date: 2026-11-15. Status: the normal decomposition and scalar-shift evaluation below have complete uniform algebraic derivations, pending independent review. The one-site vector term is explicit. A single weighted critical-lift term remains, and its exclusion from the stated exceptional value is not proved.

Subsequent closure on the same date: [the exact skew-insertion theorem](depth-zero-skew-insertion.md) proves that this weighted term is identically zero. The [all-label injection theorem](depth-zero-all-label-injection.md) completes the resulting generic depth-zero argument. The formulas and conditional sign criteria below are retained as derivations; their former nonvanishing gap is no longer open.

The [entry](../ENTRY.md) was read in full. The inputs are the [actual critical lift and normal](depth-zero-crossed-normal.md), [invariant normal identity](depth-zero-formal-normal.md), [formal crossed obstruction](depth-zero-formal-crossing.md), and the new [one-site vector contraction](depth-zero-one-site-vector.md). The derivation keeps both labels arbitrary and performs no finite physical-parameter rank computation.

## Fixed normalization

Let $c\ge2$, $h\ge2c-1$, $H=h(h+1)$, and let $T$ be a selected integral crossed root. Put $t=T(T+1)$ and

$$
F_c(H)=\prod_{r=0}^c[H-r(r+1)].
$$

Use two auxiliary spin-$h$ copies $A,B$, the full critical body $B_-$, middle body $B_0$, and target body $B_+$. Let $w_T$ be a nonzero highest vector in the parameter space $R_h\otimes R_h$, with auxiliary exchange eigenvalue

$$
e=(-1)^T.
$$

The unique actual critical lift is normalized by

$$
\Omega_BX=Y_Aw_T=:y.
\tag{1}
$$

Write its auxiliary exchange sign as $\sigma$; the selected roots have $\sigma=-1$. Set $\eta=\sigma e$. Exchange of (1) gives the exact second first-factor identity

$$
\Omega_AX=\eta Y_Bw_T.
\tag{2}
$$

Let $Q_A,Q_B$ denote the complete algebraic transpose rows in the formal-crossing note, with their fixed factorial Frobenius normalization. Thus

$$
Q_A Y_Bw_T=Q_BY_Aw_T=(c!)^2P_c^h(t)w_T=0.
\tag{3}
$$

There is a unique full product cokernel row $L$, on the highest target space, normalized by

$$
\boxed{L\Omega_B=Q_A.}
\tag{4}
$$

Indeed the next $B$ map is surjective and its kernel is the complete line $Y_Bw_T$. Equation (3) therefore allows $Q_A$ to factor uniquely through that map. The resulting $L$ annihilates the product because $Q_A\Omega_A=0$. It is nonzero because $Q_A$ is nonzero. The same reasoning applies at physical representation boundaries, since the actual first-factor rank and complete cokernel statements are already established there.

The nondegenerate source-target Frobenius pairing identifies this one-dimensional product cokernel with the dual of the critical kernel and preserves auxiliary exchange. Hence $L\tau=\sigma L$. Using $Q_A\tau=eQ_B$ on the highest space gives

$$
\boxed{L\Omega_A=\eta Q_B.}
\tag{5}
$$

This algebraic normalization avoids changing the answer by an unspecified sign from a chosen dual highest vector. The normal's nonvanishing is independent of that normalization.

## Complete normal and its evaluated term

Retain the invariant operators

$$
U_A=\mathbf J_A\cdot\mathbf J_{\rm tot},\qquad
U_B=\mathbf J_B\cdot\mathbf J_{\rm tot},\qquad
D=U\cdot\partial_E,
$$

$$
V=\Omega_A+\Omega_B+(c+1)D,
\qquad W=U_A\Omega_B+U_B\Omega_A.
$$

Define a scalar $\delta$ by the actual critical lift:

$$
\boxed{Q_AU_ADX=\delta\,w_T.}
\tag{6}
$$

This is well-defined because the composition is invariant and its output highest space is one dimensional. It includes every body component of $X$.

The [one-site vector theorem](depth-zero-one-site-vector.md) gives

$$
Q_AJ_{A,i}Y_A=\gamma_c(h)J_{A,\mathrm{par},i},
\qquad
\gamma_c(h)=(c!)^2\frac{(c+1)F_c(H)}H.
\tag{7}
$$

The total operator intertwines through $Y_A$. On two equal parameter spins,
$\mathbf J_{A,\mathrm{par}}\cdot\mathbf J_{\rm tot}=t/2$.
Therefore

$$
\boxed{Q_AU_AY_Aw_T=\frac{t\gamma_c(h)}2\,w_T.}
\tag{8}
$$

The complete invariant normal identity, applied to the normalized row (4), is

$$
LVWX=L\left[
U_A\Omega_B\bigl(\Omega_B+(c+1)D\bigr)
+U_B\Omega_A\bigl(\Omega_A+(c+1)D\bigr)
\right]X.
\tag{9}
$$

The first summand equals $t\gamma_c(h)/2+(c+1)\delta$ by (1), (4), and $[U_A,\Omega_B]=0$. The two summands agree: they are exchanged by $\tau$, while $X$ and $L$ have the same exchange sign. Consequently

$$
\boxed{LVWX=\left[t\gamma_c(h)+2(c+1)\delta\right]w_T.}
\tag{10}
$$

The actual projected axial scalar is therefore

$$
\boxed{
\nu_T^{\rm ax}
=\frac{2}{(T+1)(2T+3)}
\left[t\gamma_c(h)+2(c+1)\delta\right].
}
\tag{11}
$$

All prefactors are nonzero in the selected-root range $T\ge c+2$. The traceless spin-two normal differs by the already established nonzero factor three and its conventional highest-spin normalization. Thus actual self-normal nonvanishing is equivalent to

$$
\boxed{
\delta\ne-(c!)^2\frac{tF_c(H)}{2H}.
}
\tag{12}
$$

Equation (12) is an exact residual condition. It is not an inequality already supplied by the positivity of (7).

## The unweighted critical lift is also explicit

The scalar shift is used here only as an algebraic identity. It is not an allowed alternating-net deformation. Put

$$
\Omega_A^{(a)}=\Omega_A-aD,
\qquad
Q_A^{(a)}\Omega_A^{(a)}=0.
$$

Differentiation at $a=0$ gives

$$
\dot Q_A\Omega_A=Q_AD.
\tag{13}
$$

Define $\alpha$ by $Q_ADX=\alpha w_T$. Applying (13) to the actual lift and using (2) yields

$$
Q_ADX=\eta\dot Q_AY_Bw_T.
$$

The exact unequal-shift fused trace evaluates this derivative. If

$$
D_c(a,b;t)=\det(tI-J_c(a,b))
$$

is the retained continuant from [the compression theorem](depth-zero-casimir-compression.md), then

$$
\boxed{
\alpha=\eta(c!)^2\,
\left.\partial_aD_c(a,0;t)\right|_{a=0}.
}
\tag{14}
$$

The continuant is symmetric in $a,b$ by reflection, so either shift placement gives the same displayed derivative at zero. Its normalization is the literal constant $(c!)^2$; no derivative of an unknown kernel gauge enters (14). A shift-dependent rescaling of $Q_A$ contributes a multiple of $Q_AY_B$, which is zero at the root.

In particular the scalar projection of $DX$ is no longer an unspecified critical inverse. It is a known derivative of the explicit $c\times c$ compression determinant. The insertion of $U_A$ in (6) remains additional data.

## The remaining body-vector insertion

Put

$$
U_{\rm b}=\mathbf J_{\rm b}\cdot\mathbf J_{\rm tot},
\qquad Q_AU_{\rm b}DX=\beta w_T.
\tag{15}
$$

The exact intertwining identity for the full row is

$$
Q_A(\mathbf J_A+\mathbf J_{\rm b})
=\mathbf J_{A,\mathrm{par}}Q_A.
$$

After contraction with total angular momentum and application to $DX$, this proves

$$
\boxed{\delta+\beta=\frac t2\alpha.}
\tag{16}
$$

Equations (10), (14), and (16) give the alternative complete normal

$$
\boxed{
LVWX=
\left[t\gamma_c(h)+(c+1)t\alpha-2(c+1)\beta\right]w_T.
}
\tag{17}
$$

Both terms $\gamma_c(h)$ and $\alpha$ on the right are now explicit uniform functions of $c,h,t$. The remaining $\beta$ is the body-vector-weighted response of the unique actual critical lift.

There is a useful exact check on why a crossed vector evaluated only on the next kernel cannot replace it. For every scalar shift $a$, the next-kernel intertwining identity at site $B$ gives

$$
\boxed{
Q_A^{(a)}J_{{\rm b},i}Y_B
=[Q_A^{(a)}Y_B,J_{B,i}].
}
\tag{18}
$$

The right side is the commutator of the known crossed polynomial with one external auxiliary vector. Contracting with $\mathbf J_{\rm tot}$ gives zero, because
$\mathbf J_B\cdot\mathbf J_{\rm tot}=\mathcal T_{AB}/2$
and the crossed polynomial is a function of $\mathcal T_{AB}$. Equation (18) therefore determines that next-kernel contraction completely, but its vanishing does not imply $\beta=0$: the input in (15) is $DX$, not $Y_Bw_T$.

The exact obstruction can equivalently be stated as

$$
\boxed{
\beta\ne\frac t2\alpha+(c!)^2\frac{tF_c(H)}{2H}.
}
\tag{19}
$$

No estimate excluding the right side of (19) has been established. The positive ratio $\gamma_c(h)/\Gamma_c(h)>1/2$ and the signed body-vector contractions in the one-site theorem do not control an arbitrary critical-lift response. The actual first-factor equation, full target, and complete cokernel remain necessary to any proposed estimate.

## A precise positivity criterion

The known scalar $\alpha$ has a Jacobi interpretation, but that interpretation does not supply a positive metric for the weighted lift. Choose the real symmetric square-root realization of $J_c(a,b)$ near $(a,b)=(0,0)$. If $v$ is a real eigenvector of $J_c$ at the selected root $\lambda_j=t$, then the actual parity theorem gives $\eta=-(-1)^T=-\operatorname{sgn}P_c^{h\prime}(t)$. The determinant derivative in (14) therefore reads

$$
\boxed{
\alpha=(c!)^2\left|P_c^{h\prime}(t)\right|
\frac{v^{\mathsf T}(\partial_aJ_c)(0,0)v}{v^{\mathsf T}v}.
}
\tag{20}
$$

The derivative expectation in (20) has not been proved positive here. Positive definiteness of $J_c$ itself and simplicity of its roots do not determine that derivative's sign.

There is a direct way to state the stronger positivity property that would suffice. In the complete total-spin-$T$ middle space, let $\Pi_{J,L}$ project onto auxiliary total spin $J$ and body spin $L$. The tensor $DX$ has only odd auxiliary $J$ and $1\le L\le c$; the scalar row transfer $D$ preserves body spin and the critical body contains no spin zero. Define real weights, in the fixed real highest normalization, by

$$
Q_A\Pi_{J,L}DX=w_{J,L}\,w_T.
\tag{21}
$$

Only the triangle-compatible pairs occur, and each such pair has one total-spin-$T$ coupling. On that component,

$$
U_{\rm b}=u_{J,L}I,
\qquad u_{J,L}=\frac{t+L(L+1)-J(J+1)}2.
$$

Consequently the complete unweighted and weighted responses are exactly

$$
\boxed{\alpha=\sum_{J,L}w_{J,L},\qquad
\beta=\sum_{J,L}u_{J,L}w_{J,L}.}
\tag{22}
$$

If all the weights (21) were nonnegative, then for $T\ge c$ the triangle inequality $J\ge T-L$ would imply

$$
u_{J,L}\le L(T+1)\le c(T+1),
\qquad
\delta\ge(T+1)(T/2-c)\alpha.
\tag{23}
$$

In particular **nonnegativity of every actual weight (21) would prove self-normal nonvanishing for $T\ge2c$**: equation (23) gives $\delta\ge0$, whereas $t\gamma_c(h)>0$. For $c+2\le T<2c$, the same weight hypothesis would suffice together with the explicit scalar inequality

$$
T\gamma_c(h)>(c+1)(2c-T)\alpha.
\tag{24}
$$

These are conditional criteria. Nonnegativity of the weights is not inferred from (20), even if its single sum were positive. The weights are mixed contractions of $Y_A$ with $DX$ under the actual Frobenius row, rather than squared compact norms of projections of one vector. The middle-body Frobenius involution has the alternating body-spin signs $(-1)^{c-L}$ retained in [the curvature note](depth-zero-normal-curvature.md).

There is also an operator obstruction to applying a spectral bound with the natural lift pairing without further work. Up to its fixed complementary-pairing sign, that pairing has the form $\langle\Omega_BZ,DW\rangle$. Although $D$ commutes with $U_{\rm b}$, its $U_{\rm b}$-adjoint defect contains $[U_{\rm b},\Omega_B]D$. The literal commutator is

$$
\boxed{
[U_{\rm b},\Omega_B]
=2\sum_{i,j}J_{B,j}[J_{{\rm b},i},S_j]J_{{\rm tot},i}.
}
\tag{25}
$$

The body-vector commutators are nonzero; thus this is not an identity that vanishes on the full critical space. Neither a compatible positive metric nor self-adjointness in that metric is supplied by the scalar determinant derivative. A proof that the particular kernel weights (21) are nonnegative remains possible, but would be a new result about the actual critical lift. The current obstruction does not assert that those particular weights have a negative member.

## Consequence and next target

The one-site vector term and the scalar projection of the critical $D$-lift have been removed from the list of unevaluated quantities. The all-label actual normal reduces precisely to the weighted term (15), with the exceptional value (19) explicit. Proving its strict exclusion at every selected root would combine with the accepted root gap and quadrupole repair to establish every physical depth-zero channel. That exclusion, all-label injection, and the full RC proposition remain unresolved.
