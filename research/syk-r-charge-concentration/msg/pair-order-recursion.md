# Paired order recursion and actual short-range repair

Date: 2026-10-08. Author: Lacia, `/root/jacobian_ideal_witness`. Status: bounded contribution; no fixed-order cofinal recursion or new RC coverage. Root supplied the pure-singleton bottom classes and the critical one-channel cokernel observation; the author checked both. Contributor `/root/jacobian_ideal_witness/jacobian_obstruction_check` independently checked the primary example, lower-order repair, and protected projection. Root subsequently fixed one paired coefficient and computed the two exact minors for the counterexample below; that witness passed a separate independent arithmetic and mathematical check. The other checks are contributor checks, not a fresh whole-source review. No rank scan, coefficient search, old-certificate replay, aggregate edit, or commit was used. The fixed [conjecture](../input/conjectures.baseline.tex), [ENTRY](../ENTRY.md), and [input description](../input/README.md) govern the target; Markdown follows the style skill.

## Actual recursion and scope

On $K$ ordered pairs $V_i=\langle x_i,y_i\rangle$, put $p_i=x_iy_i$, $I=(p_1,\ldots,p_K)$, and

$$
\mathcal B_{K,h}=(I^h)_{2h+1}
=\left\{\sum_{|T|=h}p_T\sum_{i\notin T}\ell_{T,i}:\ell_{T,i}\in V_i\right\}.
$$

Here $h\ge2$ and $q=2h+1$. On adjoining one new pair $x,y$, every member of $\mathcal B_{K+1,h}$ has the unique form

$$
C=D+xF+yG+xyA,
\tag{1}
$$

where $D\in\mathcal B_{K,h}$, $A\in\mathcal B_{K,h-1}$, and $F,G$ are arbitrary degree-$h$ polynomials in the commuting square-zero $p_i$. The [preceding paired-family record](pair-ideal-construction.md) locates this family in the older paired-endpoint work. The standard two-auxiliary transfer criterion is not rederived here.

The bounded test gives two actual positive statements at $K=h+1$: two allowed primary maps can have zero common kernel, and a lower-order GCW coefficient can repair the extension even with both primary maps zero. Thus pair parity alone does not force a primary common kernel. These examples have final dimension $N=q+3$. A paired counterexample at $(K,h)=(4,2)$ then shows that the two old GCW hypotheses do not force a successful bare-$A$ extension. No successful choice rule at arbitrary $K$ follows.

## Literal bottom classes and the critical one-channel gap

For every $h$-element set $T$, define the ordered product

$$
\alpha_T=\prod_{i\notin T}\ell_{T,i}\in E^{K-h}.
\tag{2}
$$

Then $D\alpha_T=0$. A summand with pair support different from $T$ hits an occupied singleton pair and vanishes. A summand with pair support $T$ repeats its singleton factor $\ell_{T,i}$. If every factor in (2) is nonzero, $\alpha_T$ is nonzero and cannot be a boundary: it has no full pair, whereas every $D$-boundary has at least $h$ full pairs. Different $T$ give independent classes. Thus a nonempty coefficient open has at least $\binom Kh$ actual bottom classes of this form.

For $F=\sum_{|S|=h}f_Sp_S$, one has the literal formula

$$
F\alpha_T=f_Tp_T\alpha_T.
\tag{3}
$$

Its right-hand side need not be a nonzero cohomology class. Moreover, for every $T,U$,

$$
\operatorname{top}(\alpha_TF\alpha_U)=0.
\tag{4}
$$

If $T\ne U$, fewer than $h$ pairs are empty in both factors; if $T=U$, the singleton lines repeat. Therefore the span of (2) is totally isotropic for every primary pairing. It need not lie in the radical of any such pairing, as the explicit example below demonstrates.

There is a related exact obstruction to using only the singleton-raising channel $d_+$ of $D$. Set $K=3h+2$ and consider degree $p=K-h-1=q$, just below the GCW window. The source with no full pair has $h+1$ empty pairs. Its $d_+$ target has $h$ full pairs and no empty pair. Their dimensions are equal:

$$
\binom K{h+1}2^{K-h-1}=\binom Kh2^{K-h}.
$$

For a fixed target full-pair set $T$, the singleton tensor space is $\bigotimes_{i\notin T}V_i$. The projected image lies in

$$
\sum_{i\notin T}\ell_{T,i}\otimes\bigotimes_{j\notin T\cup\{i\}}V_j.
$$

Its quotient surjects onto $\bigotimes_{i\notin T}(V_i/\langle\ell_{T,i}\rangle)$, which has dimension at least one. These quotients for distinct $T$ are independent. Hence the indicated square $d_+$ block has nullity at least $\binom Kh$, for every coefficient choice.

This is not a full-complex kernel bound. The same source vectors have a singleton-lowering image, which couples to the raising image of the next full-pair source block. No resulting off-window cohomology class has been established.

## Two primary maps with zero common kernel

Take $K=h+1$, write $p_{\hat i}=\prod_{j\ne i}p_j$, and set

$$
D=\sum_{i=1}^KX_i,\qquad X_i=x_ip_{\hat i},\qquad Y_i=y_ip_{\hat i},\qquad \Omega=\prod_i p_i.
\tag{5}
$$

This is a nonzero $(2K-1)$-form on $2K$ variables, hence has GCW: only degrees zero and $2K$ are forbidden, and both vanish. Its bottom degree is one, and

$$
Dx_i=0,\qquad Dy_i=\Omega,\qquad
H_D^1=\left\{\sum_i a_ix_i+\sum_i b_iy_i:\sum_i b_i=0\right\}.
\tag{6}
$$

For $F=\sum_i f_ip_{\hat i}$ with every $f_i\ne0$, multiplication into $H_D^{2K-1}=E^{2K-1}/\langle D\rangle$ sends (6) to

$$
\sum_i f_ia_iX_i+\sum_i f_ib_iY_i\pmod{\sum_iX_i}.
$$

It follows exactly that

$$
\ker F_* =\mathbb C\sum_i f_i^{-1}x_i.
\tag{7}
$$

Choose $F,G$ whose reciprocal coefficient vectors are not proportional, for example $f_i=1$, $g_i=i$. Their actual induced maps have zero common kernel, although the span of all $x_i$ is isotropic for both pairings by (4).

There is a direct full-cohomology check for the resulting coefficient, with no transfer assumption. For (1), a linear vector $u+a x+b y$ annihilates $C$ precisely when

$$
Du=0,\qquad Fu=aD,\qquad Gu=bD,\qquad Au+bF-aG=0.
\tag{8}
$$

At $A=0$, the first three equations and (7) force $u=a=b=0$. The nonzero form $C=D+xF+yG$ therefore has injective linear multiplication. Its dimension is $2K+2=q+3$, where only degrees $0,1,N-1,N$ are outside GCW. Nonzero $C$, linear injectivity, and exterior duality prove actual GCW. This verifies an all-$h$ restricted-family construction, not new generic RC coverage.

## Lower-order GCW can actually repair the primary kernel

Keep $K=h+1\ge3$ and use cyclic indices. Define

$$
A=\sum_{i=1}^K y_i\prod_{j\notin\{i,i+1\}}p_j\in\mathcal B_{K,h-1}.
\tag{9}
$$

Multiplication by $A$ is injective on $E^1$. Indeed, if $u=\sum a_ix_i+\sum b_iy_i$ satisfies $Au=0$, its pure-pair output coefficients are, up to sign, $a_ip_{\widehat{i+1}}$. They force every $a_i=0$. The remaining outputs are, up to sign, $b_{i+1}y_iy_{i+1}\prod_{j\notin\{i,i+1\}}p_j$. The cyclic adjacent unordered pairs are distinct for $K\ge3$, so these force every $b_i=0$.

The order of $A$ is $2K-3$, and its dimension is $(2K-3)+3$. The same degree-zero, degree-one, and duality argument proves that $A$ itself has lower-order GCW.

Now take any nonzero $D\in\mathcal B_{K,h}=E^{2K-1}$, and set $F=G=0$ in (1). Equations (8) force $a=b=0$ and $Au=0$, hence $u=0$. Thus

$$
\boxed{C=D+xyA\in\mathcal B_{K+1,h}\text{ has GCW at }N=q+3.}
\tag{10}
$$

Both primary maps vanish, so this is a genuine repair of their whole common kernel by an actual lower-order GCW coefficient. It does not merely check ideal membership or a candidate transferred rank. More generally, any lower-order GCW $A\in\mathcal B_{K,h-1}$ works in (10), because degree one is below its window and has no incoming $A$-boundary.

## A paired failure of bare repair

Now take four old pairs, indexed cyclically by $i=0,1,2,3$, and put

$$
\begin{aligned}
\omega&=p_0+p_1+p_2+p_3,\\
A&=\sum_{i=0}^3\left[
a_ix_i(p_{i+1}-p_{i+2})+
b_iy_i(p_{i+2}-p_{i+3})\right],\\
(a_0,a_1,a_2,a_3)&=(1,2,3,5),\qquad
(b_0,b_1,b_2,b_3)=(7,11,13,17),\\
D&=\omega A,\qquad C=D+xyA=(\omega+xy)A.
\end{aligned}
\tag{11}
$$

These are actual paired coefficients: $A\in\mathcal B_{4,1}$, $D\in\mathcal B_{4,2}$, and $C\in\mathcal B_{5,2}$. Root selected this single coefficient before the exact calculation; there was no coefficient scan. The [construction script](pair-order-boundary-counterexample.py) and [complete integer evidence](pair-order-boundary-counterexample.json) specify the ordered coordinates, all cubic and quintic coefficients, and the ordered row and column lists of two minors:

| Map on the eight old variables | Minor size | Integer determinant |
| --- | ---: | ---: |
| $A:E^2\longrightarrow E^5$ | $28$ | $579892950000$ |
| $D:E^1\longrightarrow E^6$ | $8$ | $303450$ |

The [independent witness check](pair-order-boundary-counterexample-check.md), read in full, passed both prescribed determinants, all literal identities, the paired-family membership, and the complete cohomological deductions. It rebuilt the forms with sorted coordinate tuples and inversion signs, and used exact Bareiss elimination; the author implementation was neither read nor imported. Its [script](pair-order-boundary-counterexample-check.py) and [output](pair-order-boundary-counterexample-check.json) retain the reconstruction method, prescribed rows, determinants, matrix hashes, and literal checks.

The first is a full-column minor, so the cubic map is injective in degree two. It also forces injectivity in degree one: a nonzero linear annihilator could be multiplied by an independent one-form to give a nonzero degree-two annihilator. Together with $A\ne0$ and exterior duality, this proves cubic GCW on eight variables. The second minor gives quintic linear injectivity, hence quintic GCW on those eight variables. These deductions retain all boundaries; the tested lower degrees have no incoming boundary.

Nevertheless, $C$ fails quintic GCW on ten variables. One has $A\omega^2=0$ directly, without a rank calculation: for a fixed singleton index $i$, its own $p_i$ vanishes on multiplication, and for the other three pair variables

$$
(p_a-p_b)(p_a+p_b+p_c)^2=0
$$

in the commuting square-zero pair algebra. Thus

$$
0\ne\omega-xy\in\ker(C:E^2\longrightarrow E^7),
\qquad C(\omega-xy)=A\bigl(\omega^2-(xy)^2\bigr)=0.
\tag{12}
$$

There is no incoming quintic boundary in degree two, which is below the ten-variable GCW window $[3,7]$. Its residue has index $\chi_2(10,5)=45-120=-75$ and unique center seven, so the same class violates the fixed nonzero-index RC profile for this particular coefficient. This is not a generic counterexample.

The old induced action exhibits exactly the boundary hazard: $[\omega]\ne0$ in $H_D^2$, because $D\omega=0$ and there is no incoming boundary there, but $A\omega=D$ is an actual incoming $D$-boundary in degree five. Thus both old coefficients in (11) have GCW, while the lower-order action fails the required repair. The example excludes the pointwise bare-$A$ implication only; it does not exclude another choice of $A$, nonzero $F,G$, or a successful generic mixed recursion.

## Protected projection and the limit of inheritance

For arbitrary $K$, let $P_D$ be the protected monomial space with fewer than $h$ full pairs and fewer than $h$ empty pairs, as in the preceding record. The monomial splitting $E=P_D\oplus Q_D$ is a splitting of $D$-complexes: $DP_D=0$, while every image of $D$ lies in $I^h\subset Q_D$.

Every allowed $F,G$ kills $P_D$ literally and maps all of $E$ into $I^h\subset Q_D$. Choose the contraction of the old complex compatibly with this splitting, and denote its homotopy by $s_D$. Then

$$
\operatorname{pr}_{P_D}F s_DG=
\operatorname{pr}_{P_D}G s_DF=0.
\tag{13}
$$

Consequently the protected component of the secondary-corrected $A$ action is exactly $\operatorname{pr}_{P_D}A$. No secondary term can be substituted for that component.

Assume now that $D$ has GCW and put $a=K-h$. Since $P_D$ starts in degree $a+1$, its annihilation by $F,G$ does not itself give a common kernel in $H_D^a$. The protected part of the $A$ target in degree $a+2h-1=K+h-1$ has exactly $h-1$ full pairs and no empty pair. An allowed $A$ can reach it from degree $a$ only from the zero-full-pair source component. Thus this protected repair is blind to every class represented by a cycle in $I$.

The short-range repair succeeds because $a=1$, all source vectors have zero full pairs, and the $A$ target lies below the first $D$-boundary degree. For larger $K$, the possible incoming source into that target has degree

$$
(K+h-1)-(2h+1)=a-2.
$$

Lower-order GCW for $A$ gives exactness of its own raw complex at degree $a$; it does not rule out $Au=Dv$, nor does it control the secondary correction in $Q_D$. Example (11) realizes this obstruction with $a=2$, $u=\omega$, and $v=1$, exactly when the target first admits an incoming $D$-boundary. The coupled complement remains the missing step for a successful mixed recursion. The positive constructions, the critical $d_+$ failure, and the protected projection (13) do not settle that remaining choice problem.

The unrestricted inference from two old GCW coefficients to a successful bare-$A$ extension was already disproved in the accepted [inhomogeneous-transfer note](inhomogeneous-degree-transfer-and-homogenization.md), in its section on both old concentration hypotheses. There, a good cubic $A$ on ten variables has a good quintic $D=\omega A$, but the actual bottom class $[A]\in H_D^3$ is killed by multiplication by $A$; the extension $D+xyA$ fails quintic GCW on twelve variables. That source was read in full. Its example is not asserted to lie in the paired family. The new scope of (11)--(12) is an explicit counterexample inside the paired recursion, one step beyond the positive quintic range above, with the failure caused by a nonzero product becoming an old boundary.
