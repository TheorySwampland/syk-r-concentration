# Coupled compression forced by an actual universal syzygy

Date: 2026-10-28. Status: exact compression identities, a stronger determinantal rank exclusion, and a surviving relative test family. Full actual-base response transversality remains open.

A universal coefficient-linear syzygy forces an equality in coefficient expansion: the entire action on its image has dimension exactly equal to that image dimension and factors through a faithful alternating tensor. The resulting determinantal family of bad coefficient pairs gives a stronger rank cutoff than the earlier one-source evaluation argument. Independently, decomposable coefficient inputs still supply large literal dual test spaces after base division, although the decomposable primitive dual orbit itself has disappeared.

## Actual coefficient space

Use the same $\mathcal A,P,T,C_\gamma Z$ and $\bar T=T/C_\gamma Z$ as [universal-coefficient-syzygy.md](universal-coefficient-syzygy.md). The coefficient degrees are $a_i=(2s,2s+1,2s+1,2s+2)$ and the source degrees are $r_i=4s-a_i$, with $s\ge2$ and $\dim W=N=6s+2$.

Work on a base open where $C_\gamma$ is injective and the full coefficient family has no common source kernel. The latter follows from the inherited existence of one pair with common-column injection. Suppose

$$
L:\mathcal A\longrightarrow P,\qquad
F_\theta L\theta=0\quad\text{for every }\theta.
\tag{1}
$$

Write $U=\operatorname{im}L$ and $r=\dim U$. The zero map is always excluded when discussing $r$ below.

## Faithful alternating compression

Polarization of (1) gives

$$
F_\theta L\eta+F_\eta L\theta=0.
$$

Therefore $\ker L$ acts trivially on $U$, and there is a well-defined alternating map

$$
\beta:\Lambda^2U\longrightarrow\bar T,
\qquad
\beta(L\theta,L\eta)=F_\theta L\eta.
\tag{2}
$$

The actual common-kernel hypothesis strengthens the earlier compression inequality to an equality:

$$
\boxed{
\operatorname{Rad}(\beta)=0,
\qquad
\ker[\mathcal A\to\operatorname{Hom}(U,\bar T)]=\ker L,
\qquad
\operatorname{rank}[\mathcal A\to\operatorname{Hom}(U,\bar T)]=r.}
\tag{3}
$$

Indeed if $u\in U$ is in the common radical of $\beta$, then $F_\theta u=0$ for every coefficient $\theta$, so $u=0$. The map $u\mapsto\beta(u,-)$ is therefore injective, and the coefficient action factors as its composition with the surjection $L:\mathcal A\to U$. This proves all assertions in (3). In particular, $r=1$ is impossible.

Let

$$
J=\operatorname{Ann}_E(D,a_0,b_0,c_0,d_0)_{2s+2}=\bar T^*,
\qquad E=\Lambda W.
$$

Dualizing the coefficient action gives the exact literal product description

$$
\boxed{
\dim\operatorname{span}\{(u_i\lambda)_i:
u\in U,\ \lambda\in J\}=\dim U.}
\tag{4}
$$

The products lie in the corresponding summands of $\mathcal A^*$ under top exterior pairing. The $D$ relations are annihilated by $\lambda$, so no quotient correction is omitted. Thus a sufficient coupled expansion theorem would assert strict inequality in (4) for every nonzero actual source subspace. No such theorem is supplied here.

## A determinantal family of bad coefficient pairs

For a fixed base, let $\mathrm{Bad}_\gamma\subset\mathcal A^2$ be the closed locus of pairs $(\theta_0,\theta_1)$ for which the two quotient maps have a nonzero common source kernel. If (1) holds, then

$$
\{(\theta_0,\theta_1):
\dim\operatorname{span}(L\theta_0,L\theta_1)\le1\}
\subseteq\mathrm{Bad}_\gamma.
\tag{5}
$$

If at least one image is nonzero, choose a nonzero vector $u$ in their common line. Alternation gives $F_{\theta_0}u=F_{\theta_1}u=0$. If both images vanish, every vector in $U$ is killed by both coefficient maps. This proves (5) without a generic-pair substitution.

Since $L$ surjects onto an $r$-space, the locus on the left of (5) has exactly the codimension of rank-at-most-one $r\times2$ matrices, namely $r-1$. Therefore

$$
\boxed{\operatorname{codim}\mathrm{Bad}_\gamma\le r-1.}
\tag{6}
$$

This uses the coupled alternating tensor, rather than only the rank of evaluation at one source vector.

## Uniform stronger rank cutoff

The actual shared-base incidence in [zero-free-rank.md](zero-free-rank.md) proves, on one nonempty base open,

$$
\operatorname{codim}\mathrm{Bad}_\gamma>
1+\frac{3\rho_s}{44},
$$

where

$$
R_s=\frac{4^{s-1}}s\operatorname{Cat}_{s+2},\qquad
B_s=\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+3},
\qquad \rho_s=\min\{2R_s,B_s\}.
$$

Combining with (6) gives

$$
\boxed{
\operatorname{rank}L\ge
2+\left\lfloor1+\frac{3\rho_s}{44}\right\rfloor.}
\tag{7}
$$

Since $\rho_s\ge56$ throughout $s\ge2$, the right side is at least six. Hence every universal coefficient-linear map of rank at most five is excluded on this actual base open. The bound is specific to universal maps with the alternating factorization (2); it is not asserted for an arbitrary zero-free-rank transfer that lacks that factorization.

Its asymptotic size is

$$
\frac3{44}\rho_s
\sim\frac{6}{11\sqrt\pi}\frac{16^s}{s^{5/2}}.
$$

This doubles the leading cutoff obtained by using one-source evaluation alone. It does not reach the full possible source rank, which grows on the larger binomial scale $\binom{6s+2}{2s}$.

## A surviving relative test from a decomposable coefficient

Fix a nonzero decomposable coefficient $\theta\in E_{a_j}$ in one input slot $j$, and set

$$
V_\theta=m_j(\theta,P_j)\subset T,
\qquad J_\theta=J\cap\operatorname{Ann}_E(\theta).
\tag{8}
$$

Although generic $J$ contains no decomposable primitive test, the space $J_\theta$ is large. For each output block $i$, put $z_i=L_{ij}\theta$. Polarization against an arbitrary coefficient in slot $i$ gives the necessary containment

$$
\boxed{m_i(\mathcal A_i,z_i)\subseteq C_\gamma Z+V_\theta.}
\tag{9}
$$

The second term contains the response involving $\theta L_{ji}$ and retains that source dependence. Top pairing gives the exact equivalence, for an arbitrary fixed candidate $z\in P_i$,

$$
\boxed{
m_i(\mathcal A_i,z)\subseteq C_\gamma Z+V_\theta
\quad\Longleftrightarrow\quad
z\lambda=0\text{ literally for every }\lambda\in J_\theta.}
\tag{10}
$$

Indeed $J_\theta=(C_\gamma Z+V_\theta)^\perp$. Varying the unrestricted degree-$a_i$ coefficient in the top pairing forces the literal product in (10) to vanish. Its degree is $N-a_i$, so the pairing is perfect. This is a fixed-candidate equivalence, not a proof that all candidates assemble to a universal $L$.

Put $K_s=\binom{6s+2}{2s}$. Decomposability gives

$$
\dim V_\theta\le
\binom{N-a_j}{4s-a_j}
\le\binom{4s+2}{2s}<\frac14K_s.
\tag{11}
$$

For the strict final inequality, the last four factors in the ratio

$$
\frac{\binom{6s+2}{2s}}{\binom{4s+2}{2s}}
$$

are at least $14/10$, $13/9$, $12/8$, $11/7$, whose product is $1001/210>4$; the remaining factors exceed one. These bounds hold for every $s\ge2$.

The inherited base dimensions give $\dim J=b-c>5K_s/4$, since $b=3sK_s/(s+1)\ge2K_s$ and $c/b<3/8$. Consequently

$$
\boxed{\dim J_\theta\ge\dim J-\dim V_\theta>K_s}
\tag{12}
$$

simultaneously for every decomposable coefficient $\theta$ in every slot. Thus the relative test uses a genuinely large surviving subspace of the actual annihilator, not a decomposable dual form that the base has already removed.

## Precise rigidity obligation

A sufficient pointwise statement for the full universal-map exclusion would be

$$
\{z\in P_i:zJ_\theta=0\}
=\begin{cases}
0,&r_i<a_j,\\
\mathbb C[\theta],&i=j=a,
\end{cases}
\tag{13}
$$

uniformly over decomposable $\theta$ on one actual base open. With (13), all negative-degree blocks would vanish, the critical block would preserve every projected decomposable line, and the accepted irreducibility argument would make it scalar. The generic nonvanishing square condition would then remove that scalar.

Equation (13) is not proved. The dimensions in (12) alone do not imply it: multiplication by a fixed low-degree form can have a large kernel in the primitive dual space. Nor does a rank bound before quotienting control (9). A proof must retain the moving sum $C_\gamma Z+V_\theta$, or use the fact that all block candidates arise from the same linear map.

The exact small-product equality (4), determinantal exclusion (7), and abundant literal relative tests (10)--(12) are the new results. The remaining large-rank compression, actual response intersection, and universal RC are unresolved. No finite exterior matrix, numerical rank certificate, or arbitrary-base-subspace assumption is used.
