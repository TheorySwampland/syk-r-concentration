# The persistent-source normal pairing and a spin-four scalar obstruction

Date: 2026-11-01. Status: complete symbolic derivation of the normal factorization, the vanishing persistent-source pairing, and a scalar-prolongation obstruction injective on the entire matched harmonic source for every $h\ge3$. The full compound normal still requires the explicit connecting quotient below. No full compound injection or RC conclusion is claimed.

The [entry](../ENTRY.md) was read in full. The actual Pfaffian identities, torsion extension, and body pairings from [the next-Tor note](../../syk-r-charge-concentration-3/work/spin-compound-next-tor.md) and [the relative harmonic construction](../../syk-r-charge-concentration-3/work/spin-compound-relative-module.md) are used as established inputs. The [actual normal-space theorem](spin-net-normal-space.md) supplies the transverse spin-four directions. No finite parameter instance or numerical rank calculation is used.

The predecessor [generic first-primitive Tor theorem](../../syk-r-charge-concentration-3/work/spin-net-primitive-jet.md) already establishes generic scalar/body-Tor vanishing for every $h\ge3$. The new contribution here is an explicit actual one-parameter net witness through the matched spin point, its injective first-order normal, and its leading determinant order. No new generic vanishing range is claimed.

## Exact compound normal on the persistent source

Put $q=2h+1$ and let $\mathcal B=\Lambda Z$, with $\dim Z=4h+4$. Write

$$
T=\Lambda^2\Omega:
\Lambda^2U\otimes\mathcal B_{2h}
\longrightarrow
\Lambda^2U^*\otimes\mathcal B_{2h+4}.
$$

Let $P$ be the actual Pfaffian vector and $\alpha_i=\nabla_\Omega P_i$ its full ambient skew-entry gradients. The polynomial identities are

$$
T\alpha_i=P_i\Omega,\qquad
c_\Omega\alpha_i=hP_i,
\tag{1}
$$

where $c_\Omega$ denotes contraction with the actual skew matrix. For a persistent harmonic parameter $F$, retain its actual linear body coefficients $\beta_i(F)$, so

$$
X_F=\sum_i\alpha_i\beta_i(F),\qquad
\sum_iP_i\beta_i(F)=0
\quad\text{in the body module}.
\tag{2}
$$

In particular $TX_F=0$ and $c_\Omega X_F=0$ literally.

Take any actual alternating-net direction $D$ and put $\Omega_t=\Omega+tD$. A dot denotes differentiation at zero, including differentiation of the ambient Pfaffian gradient. Differentiating (1) and then multiplying by the fixed $\beta_i(F)$ gives

$$
\dot T_DX_F
=-T\left(\sum_i\dot\alpha_i\beta_i(F)\right)
+\Omega\,\chi_D(F),
\qquad
\chi_D(F)=\sum_i\dot P_i\beta_i(F).
\tag{3}
$$

The term $\dot\Omega\sum_iP_i\beta_i(F)$ is zero by the actual body relation. Consequently the **full compound normal**, with its cokernel retained, is exactly

$$
\boxed{
\nu_D(X_F)=[\Omega\,\chi_D(F)]
\quad\text{in }\operatorname{coker}T.}
\tag{4}
$$

Equation (4) does not identify $\chi_D(F)$ with an independent scalar coefficient.

## The persistent pairing is identically zero

The even body Frobenius pairing identifies the target of $T$ with the dual of its source, and $T$ is symmetric for this pairing. Hence its cokernel pairs perfectly with $\ker T$. For every actual raw kernel vector $Y$,

$$
\boxed{
\langle Y,\nu_D(X_F)\rangle
=\int_Z (c_\Omega Y)\,\chi_D(F).}
\tag{5}
$$

This follows by pairing (3), using $TY=0$, and then using that contraction by $\Omega$ is adjoint to multiplication by the same $\Omega$.

**Theorem.** For every actual net direction $D$, including every transverse spin-four direction, and every pair of persistent harmonic sources,

$$
\boxed{\langle X_G,\nu_D(X_F)\rangle=0.}
\tag{6}
$$

Indeed $c_\Omega X_G=0$ in (2). This includes every symplectic multiplicity and arbitrary mixtures of the harmonic modes. Thus the square block of the first normal with both source and dual test space restricted to the persistent subspace vanishes identically. It cannot be used as an invertible first-order test.

More generally, the first normal of a persistent source annihilates the entire trace-free subkernel $\ker T\cap\ker c_\Omega$. Any nonzero normal class must pair with the traceful part of the remaining kernel. Vanishing in (6) alone does not prove that the full normal class is zero.

## The exact connecting quotient

Let $A=S/(P)$, $Q_T=\operatorname{coker}_S T$, and $R=Q_T/A(-1)$, where the torsion embedding is $1\mapsto[\Omega]$. In the present physical degree the accepted torsion-extension connecting map is

$$
\delta:
\operatorname{Tor}_1^S(R,\mathcal B)_{2h+4}
\longrightarrow
(A\otimes_S\mathcal B)_{2h+2}
=:\mathcal A.
\tag{7}
$$

Its actual formula is

$$
[(Y,\psi)]\longmapsto
[\psi-c_\Omega Y/h],
\qquad
\left(T-\frac1h\Omega c_\Omega\right)Y+\Omega\psi=0,
\tag{8}
$$

with all gradient boundaries retained as in the cited next-Tor note. Tensoring the same torsion extension gives the injection

$$
\boxed{
\mathcal A/\operatorname{im}\delta
\hookrightarrow\operatorname{coker}T,
\qquad [\chi]\longmapsto[\Omega\chi].}
\tag{9}
$$

Therefore (4) is equivalent to the exact factorization

$$
\boxed{
X_F\longmapsto[\chi_D(F)]\in\mathcal A
\longmapsto[\chi_D(F)]\in\mathcal A/\operatorname{im}\delta.}
\tag{10}
$$

A nonzero scalar class in $\mathcal A$ is not yet a nonzero full compound normal. The missing quotient in (10) is precisely the actual connecting image, not a freely chosen quotient or an incoming term that can be omitted.

Equivalently, if $\mathcal T=c_\Omega(\ker T)$ denotes the actual trace image, then (5) says that (9) is detected by the pairing with $\mathcal T$. The full normal vanishes exactly when $\chi_D(F)$ annihilates that image. This formulation is compatible with every source and target relation.

## Actual net normal and scalar inverse-form tangent

At the matched spin net, the scalar algebra has inverse form $\Phi_0=Q^{h-1}$, where Cartesian coefficient coordinates may be chosen so that $Q=x_1^2+x_2^2+x_3^2$. The inverse-form tangent map induces an isomorphism

$$
\frac{\operatorname{Hom}(R_1,\Lambda^2U)}
{\text{auxiliary congruence tangent}}
\longrightarrow
S_{2h-2}/\mathbb C Q^{h-1}.
\tag{11}
$$

Here both sides have the already identified decomposition $R_2\oplus R_4\oplus\cdots\oplus R_{2h-2}$.

To see injectivity directly, suppose an actual net tangent changes the inverse form only by a scalar. The degree-$h$ Pfaffian ideal then has zero tangent, so $\dot P=AP$ for a constant matrix $A$. Every such basis change is induced by auxiliary congruence: the Pfaffian transformation law has derivative

$$
A=(\operatorname{tr}X)I-X,
$$

an invertible linear map on constant endomorphisms when $q>1$. After removing this congruence tangent, $\dot P=0$. Differentiating $\Omega P=0$ and using skew symmetry gives $P^{\mathsf T}\dot\Omega=0$. Exactness of the actual linear Pfaffian syzygy module therefore gives $\dot\Omega=\Omega B$ for a constant matrix $B$. Its skew symmetry says $B^{\mathsf T}\Omega=\Omega B$, and hence

$$
\dot\Omega=\frac12(B^{\mathsf T}\Omega+\Omega B)
$$

is again an auxiliary congruence tangent. Thus (11) is injective; its equal source and target dimensions make it an isomorphism. The height-three Pfaffian condition is open around the spin net, so the inverse form and its tangent are defined there.

In particular a genuine spin-four normal maps nontrivially to the inverse-form component $Q^{h-3}\mathcal H_4$. We may normalize its scalar tangent as

$$
\dot\Phi=H_4(\partial)Q^{h+1},
\qquad H_4\in\mathcal H_4.
\tag{12}
$$

This differs from $Q^{h-3}H_4$ by a nonzero scalar. Thus (12) describes actual transverse net directions, not an enlargement of their scalar tangent space.

## The complete scalar spin-four formula

Choose the harmonic-complement gauge for the changing degree-$h$ Pfaffian generators: a matched generator $P\in\mathcal H_h$ has $\dot P\in Q S_{h-2}$. Basis changes add only harmonic degree-$h$ terms and do not change its class in $\mathcal A$.

For the normalized tangent (12), the actual annihilation equation

$$
(P+t\dot P)(\partial)(Q^{h-1}+t\dot\Phi)=0\pmod{t^2}
$$

gives

$$
\boxed{
\dot P=
-\frac{4h(h+1)}{2h-1}\,
Q\left[
\sum_i x_i(\partial_iH_4)(\partial)P
-\frac{3Q}{2h-3}H_4(\partial)P
\right].}
\tag{13}
$$

A derivation retaining both harmonic levels is as follows. For harmonic $Y_\ell$,

$$
Y_\ell(\partial)Q^m
=2^\ell(m)_\ell Q^{m-\ell}Y_\ell.
$$

Thus $P(\partial)\dot\Phi=2^h(h+1)!\,H_4(\partial)(QP)$. Write

$$
R_P=H_4(\partial)P,\qquad
T_P=\sum_i x_i(\partial_iH_4)(\partial)P.
$$

Then $\Delta T_P=8R_P$, and

$$
H_4(\partial)(QP)=Q R_P+2T_P.
$$

The catalectic map $\dot P\mapsto\dot P(\partial)Q^{h-1}$ has nonzero constants

$$
C_1=2^{h-1}(h-1)!(2h-1),\qquad
C_2=2^{h-2}(h-1)!(2h-1)(2h-3)
$$

on $Q\mathcal H_{h-2}$ and $Q^2\mathcal H_{h-4}$, respectively. Splitting $T_P$ into these harmonic levels and applying their inverses simplifies to (13). When $h=3$, the second harmonic level is absent and the same formula holds with $R_P=0$.

The persistent body channel is $M_{h-1,2}$. At its middle degree the first body relation is $\nabla\mathcal H_{h+1}$, already contained in $\mathcal H_h\otimes R_1$. Therefore its scalar quotient is exactly

$$
\mathcal A_{(1,1)}
=\frac{S_h\otimes R_1}
{\mathcal H_h\otimes R_1}
\cong Q S_{h-2}\otimes R_1.
\tag{14}
$$

For $F\in\mathcal H_{h+1}$, define

$$
R=H_4(\partial)F,\qquad
S_i=(\partial_iH_4)(\partial)F,\qquad
T=x\cdot S.
$$

Applying (13) to the derivatives of $F$ gives the scalar normal in the **actual quotient** (14):

$$
\boxed{
\chi_{H_4}(F)=
-\frac{4h(h+1)}{2h-1}\,
Q\left[
\nabla T-S-\frac{3Q}{2h-3}\nabla R
\right].}
\tag{15}
$$

This formula is still upstream of the further connecting quotient (10).

## A single transverse direction detects every scalar harmonic parameter

Let $W$ be the vector in brackets in (15). Since $\operatorname{div}S=4R$, $\Delta T=8R$, and $R$ is harmonic of degree $h-3$,

$$
\operatorname{div}W=\frac{2(h+3)}{2h-3}R,
\qquad
x\cdot W=(h-2)T-\frac{3(h-3)}{2h-3}QR.
$$

For $h\ge3$, these identities prove the exact kernel criterion

$$
\boxed{
\chi_{H_4}(F)=0
\quad\Longleftrightarrow\quad
(\partial_iH_4)(\partial)F=0
\quad(i=1,2,3).}
\tag{16}
$$

Indeed $W=0$ first forces $R=0$, then $T=0$, then $S=0$; the converse is immediate.

Choose the explicit harmonic quartic

$$
H_4=x_1^4+x_2^4+x_3^4-\frac35Q^2.
\tag{17}
$$

It is harmonic because $\Delta(\sum_i x_i^4)=12Q$ and $\Delta Q^2=20Q$. Since $F$ is already harmonic, (16) becomes precisely

$$
Q(\partial)F=0,\qquad
\partial_i^3F=0\quad(i=1,2,3).
\tag{18}
$$

The graded algebra

$$
\mathbb C[x_1,x_2,x_3]/(Q,x_1^3,x_2^3,x_3^3)
$$

is zero in every degree at least four. Here is a direct symbolic check. In the cubic-truncated ring, multiplication by $Q$ sends the three mixed degree-two monomials $x_ix_j$ to the three degree-four monomials $x_ix_jx_k^2$ with $k$ the complementary index. On the remaining degree-two basis $x_1^2,x_2^2,x_3^2$, its target is the span of $x_1^2x_2^2,x_1^2x_3^2,x_2^2x_3^2$, and its coefficient matrix has zero determinant nowhere: it is the fixed matrix with columns $(1,1,0)$, $(1,0,1)$, $(0,1,1)$, of determinant $-2$. Thus multiplication by $Q$ surjects from degree two to degree four. Degree four generates all higher graded pieces, proving the assertion. This is a fixed three-variable ideal calculation, not a finite physical $(q,N)$ rank certificate.

Apolar duality now makes (18) zero in every degree at least four. Since $\deg F=h+1\ge4$, (15) is injective:

$$
\boxed{
\chi_{H_4}:\mathcal H_{h+1}
\hookrightarrow\mathcal A_{(1,1)}
\qquad(h\ge3).}
\tag{19}
$$

Tensoring with every symplectic multiplicity retains this injection.

There is a concrete actual matrix representative. In Cartesian matched coordinates $\Omega=\sum_i x_iJ_i$, one may take $D=\sum_i x_iJ_i^3$, modulo an auxiliary scaling tangent. Its fully symmetric fourth-order tensor is $\sum_iX_i^4$, whose trace-free part is (17); its invariant $Q^2$ part gives a scalar multiple of the original inclusion. Odd powers remain skew-adjoint, so this is an actual alternating-net deformation. Equivariance of (11) identifies its nonzero spin-four class with (17), up to a nonzero normalization.

## The actual scalar Tor disappears on this deformation

Keep the literal family $\Omega_t=\sum_i x_i(J_i+tJ_i^3)$, with its actual Pfaffian vector $P_t$. The height-three Pfaffian condition holds on a nonempty open containing $t=0$. On the primitive two-form body channel, consider

$$
p_t:U\otimes R_1\longrightarrow
\frac{S_h\otimes R_1}{\nabla\mathcal H_{h+1}},
\qquad (\beta_i)\longmapsto\sum_iP_{t,i}\beta_i.
\tag{19a}
$$

At zero, its kernel is the complete $\mathcal H_{h+1}$ relation space and its rank is $4h$. Its first normal from this kernel to the actual cokernel of $p_0$ is exactly (15), since that cokernel is (14). By (19), this first normal is injective on all $2h+3$ kernel dimensions. Splitting an invertible old rank-$4h$ block and taking its Schur complement therefore gives an actual full-column minor with a nonzero leading coefficient of order $t^{2h+3}$. This proves

$$
\boxed{p_t\text{ is injective for generic }t,\qquad h\ge3.}
\tag{19b}
$$

This conclusion uses the entries of the same actual net throughout. No independently variable coefficient matrix is introduced. Tensoring with the complete $V_{\operatorname{Sp}_{2h+2}}(1,1)$ multiplicity preserves injection.

There is no incoming scalar-resolution term in this nontrivial symplectic type at physical degree $2h+2$: that incoming term has body degree zero and hence trivial symplectic type. Consequently (19b) eliminates the entire primitive two-form scalar-Tor contribution there. The accepted degree argument for the other body types uses only the initial Pfaffian degree and the actual body first-relation degrees, so it applies on the same height-three net open: the trivial-type linear syzygies are exactly the incoming Pfaffian matrix, and the other types have not yet reached a body relation. The spectator contributes no first Tor in this degree. Thus, with $A_t=S/(P_t)$ and $W=Z\oplus\mathbb Cz$,

$$
\boxed{
\operatorname{Tor}_1^S(A_t,\Lambda W)_{2h+2}=0
\quad\text{for generic }t,\qquad h\ge3.}
\tag{19c}
$$

The index here is physical body degree, as in the cited relative-source theorem. This is a scalar-Tor statement. A traceful canonical-next compound source and the separate noncanonical-next intersection are not removed merely by (19c). In particular no nondegeneracy of the actual middle Gram form is inferred from the injectivity of (15).

## Complete scalar image and the remaining compound question

For all spin-four directions together, (15) has image

$$
R_{h-1}\oplus R_{h-2}\oplus R_{h-3},
\qquad \dim=6h-9,
\tag{20}
$$

where the final summand is one specified copy when that spin occurs twice in (14). To see the exact combination, put

$$
Y=T-\frac{4Q}{2h-3}R\in\mathcal H_{h-1},
$$

and let $S_{\mathrm{tor}}$ be the toroidal spin-$(h-2)$ component of $S$. Harmonic vector decomposition gives

$$
W=
\frac{h-2}{h-1}\nabla Y-S_{\mathrm{tor}}
+\frac{4xR+(h+2)Q\nabla R}{(2h-3)(h-2)}.
\tag{21}
$$

Each of the three equivariant component maps is nonzero. For example take $H_4=(\ell\cdot x)^4$ and $F=(m\cdot x)^{h+1}$ with two nonproportional null vectors and $\ell\cdot m\ne0$. The fourth derivative detects $R$; $T$ has a nonzero top harmonic component; and $x\cdot\operatorname{curl}S$ is a nonzero multiple of $(x\cdot(m\times\ell))(m\cdot x)^{h-3}$, detecting the toroidal component. Multiplicity one in $R_4\otimes R_{h+1}$ then proves (20).

Equations (19)--(20) decide the complete scalar-prolongation normal for a genuine transverse direction. They do **not** prove injectivity of $\nu_D$ in (4). That stronger statement is exactly

$$
\chi_D(\mathcal H_{h+1})\cap\operatorname{im}\delta=0
\quad\text{inside }\mathcal A.
\tag{22}
$$

The already proved vanishing (6) shows why the further quotient matters: the full first normal cannot be detected by pairing only with the persistent kernel itself. Its interaction with traceful noncanonical kernel classes, or equivalently with the connecting image in (22), remains the actual unresolved step.
