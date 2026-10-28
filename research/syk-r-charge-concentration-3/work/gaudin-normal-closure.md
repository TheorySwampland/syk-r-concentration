# Gaudin closure modulo a lower collision graph

Date: 2026-10-28. Status: the commutator, quotient-elimination criterion, and graph defect below are proved; the actual eventual source-image compatibility remains open. Independent review pending.

This note continues the frozen [normal-recursion termination proof](normal-recursion-termination.md) and the actual [coupled third repair](coupled-moment-third-repair.md). It gives a finite source-invariance condition that would eliminate the entire additional height-two graph, rather than another selected normal coefficient. The condition concerns the true eventual kernel after every old-image lift and lower normal quotient. It is not inferred from a target intertwiner, from intrinsic moment faithfulness, or from the existence of separate primitive preimages.

## A primitive Gaudin commutator

On the Boolean algebra $T_N$, let $f_i$ denote coordinate deletion, $f=\sum_i f_i$, and $P_r=\ker(f|(T_N)_r)$. At distinct weights $w_i$, put

$$
F=\sum_iw_i f_i,
\qquad
G_a=\sum_{b\ne a}\frac{\sigma_{ab}}{w_a-w_b},
\tag{1}
$$

where $\sigma_{ab}$ exchanges sites a and b. Every $G_a$ preserves $P_r$, and F maps $P_r$ into $P_{r-1}$. For $k\ge1$ the exact identity is

$$
\boxed{
[F^k,G_a]|_{P_r}
=-k(N-2r+k+1)f_aF^{k-1}.}
\tag{2}
$$

Here the target Gaudin action in the commutator is the action on $P_{r-k}$ with the same weights; no parameter derivative occurs.

For a direct proof, first use

$$
[F,\sigma_{ab}]=(w_a-w_b)(f_a-f_b)\sigma_{ab},
$$

$$
(f_a-f_b)\sigma_{ab}
=-(f_a-f_b)+2(z_b-z_a)f_af_b.
\tag{3}
$$

If $u\in P_r$, summing (3) over $b\ne a$ gives $-Nf_au+2(r-1)f_au$. The term involving $z_af_a\sum_{b\ne a}f_bu$ is zero because $fu=0$ and $f_a^2=0$. Hence $[F,G_a]u=-(N-2r+2)f_au$. Expand $[F^k,G_a]$ into k commutators, applying the first-power formula successively in degrees $r,r-1,\ldots,r-k+1$. The coefficients sum to $k(N-2r+k+1)$, proving (2).

## Elimination modulo one lower height

Write

$$
K_k(r)=\ker(F^k|P_r),\qquad K_0(r)=0.
$$

**Proposition.** Suppose $1\le k\le r\le N/2$ and a subspace $Z\subset K_k(r)$ satisfies

$$
G_a Z\subset Z+K_{k-1}(r)
\quad\text{for every site }a.
\tag{4}
$$

Then $Z\subset K_{k-1}(r)$.

**Proof.** Apply $F^k$ to (4). Equation (2) implies $f_aF^{k-1}z=0$ for every a and every $z\in Z$, since $N-2r+k+1\ne0$. The vector $F^{k-1}z$ has positive degree $r-k+1$. A positive-degree Boolean vector killed by every coordinate deletion is zero: every monomial coefficient appears in the deletion at any of its occupied sites. Thus $F^{k-1}z=0$. $\square$

In particular, a nonzero Gaudin-invariant subspace cannot be contained in $K_k(r)$ for $k\le r$. Apply the proposition repeatedly to reduce its height to zero. The stronger formulation (4) allows a lower-height error, which is the relevant version for a collision graph quotient.

## The actual height-two graph

Retain $|C|=q$, $|D|=2q$, $q\ge5$, and the same mixed directions v,w used in the collision family. Put $F_D=f_w$ and $F_C=f_v$. Let $c_0=1$, $F_Cc_1=c_0$, $F_Cc_2=c_1$ be the explicit primitive C chain. The complete second-normal graph from [the string reduction, equations (11a)–(11b)](second-normal-kernel.md) is

$$
\Gamma_q(z)=
\left(z,\ \mathbf p(q)c_1\otimes F_Dz,\
\mathbf q(q)c_2\otimes F_D^2z\right),
\qquad z\in K_3(q)\subset P_q(T_D).
\tag{5}
$$

The first entry is in the middle copy at C degree zero. The latter two entries are vectors in the middle/highest copies at C degrees one and two. The actual coefficient columns are the first columns of

$$
\begin{pmatrix}P_{q,q}\\Q_{q,q}\end{pmatrix}
=-(\mathrm{CD}\ \mathrm{C}^2)^{-1}\mathrm{D}^2;
\tag{6}
$$

they are fixed by the shared-coefficient second normal, including its first old-image correction. This does not replace them by independently chosen scalar columns.

Let $\mathcal J$ denote the actual jointly killed tensor module in the first-normal source. The proved intersection is

$$
\Gamma_q^{-1}(\mathcal J)=K_2(q),
\qquad
\dim K_3(q)/K_2(q)=2^{q-1}-1.
\tag{7}
$$

Every vector (5) admits a true source jet through order three by the coupled third-repair theorem. This is not yet an exact rational source field.

For $N=2q,r=q$, equation (2) becomes

$$
[F_D^k,G_a^D]=-k(k+1)f_aF_D^{k-1}.
\tag{8}
$$

Consequently any eventual extendable graph parameter space $Z\subset K_3(q)$ satisfying

$$
\boxed{G_a^D Z\subset Z+K_2(q)\quad(a\in D)}
\tag{9}
$$

has zero image in $K_3(q)/K_2(q)$. Thus (9) would eliminate the whole exponential additional graph at once. The eventual parameter space must be defined from the actual all-order source module, allowing lower-graph leading terms and all subsequent old-image lifts. The full companion/Wong construction in the termination note gives an exact algebraic definition over $\mathbb C(v,w)$; truncating to the displayed three source components does not.

## The graph defect that must be absorbed

Extend the formula (5) algebraically to all $z\in P_q(T_D)$. The literal componentwise D-Gaudin action obeys

$$
\boxed{
(G_a^D\Gamma_q-\Gamma_qG_a^D)(z)
=\left(0,
2\mathbf p(q)c_1\otimes f_az,
6\mathbf q(q)c_2\otimes f_aF_Dz\right).}
\tag{10}
$$

This follows directly from (8), remembering that $G_a^D$ acts in the D primitive degree of each component. For $z\in K_3(q)$ one also has

$$
F_D^3G_a^Dz=-12f_aF_D^2z.
\tag{11}
$$

Hence $K_3(q)$ itself is not Gaudin invariant when the quotient in (7) is nonzero. The simple componentwise action does not supply (9). A successful actual closure must absorb (10) through the other coupled source components and their old-image relations, or prove (9) for the smaller eventual parameter space by another identity.

Parameter transport is a different condition. The weighted-power identity implies that $K_k(q)$ is preserved by the KZ connection $\partial_{w_a}-G_a^D/(k+1)$ on its constant-rank open. Indeed $\partial_{w_a}F_D^k+[F_D^k,G_a^D]/(k+1)=0$. The two adjacent spaces here have couplings $1/4$ and $1/3$. Thus a flat connection on $K_3(q)$ does not automatically descend to the quotient by $K_2(q)$, and it does not imply fixed-weight Gaudin invariance (9).

## Remaining source-image identity

The finite test (9) is weaker than the excluded ordinary target intertwiner in [the Dunkl obstruction](dunkl-module-bridge.md). It is also stronger than the available intrinsic moment repair theorems: those construct separate primitive preimages, whereas (9) controls all coupled source rows simultaneously.

The exact next obligation is to show that the stable Wong source module, after projection to (5) modulo its actual lower graph relations, is preserved by every $G_a^D$ in the sense of (9). Equivalently one needs a corrected source action that absorbs (10) and preserves the eventual source-image relation. This identity is not proved here. The note gives its finite elimination consequence and its explicit first graph defect, without promoting either to full determinant nonvanishing or RC.

No finite model instance, numerical exterior rank, or independent audit was used.
