# The rank-one conformal-block formula and the actual coefficient

Date: 2026-10-28. Status: the primary-source comparison and the uniform weighted-lowering statement below are proved; independent review is pending. The comparison rules out a direct use of the rank-one WZW Selberg formula on the literal projected coefficient. It does not evaluate the dressed boundary scalar or exclude a different conformal-block realization.

The unit [entry](../ENTRY.md) was reread in full. The primary target is the exact two-screening expression in [gaudin-boundary-screening-pair.md](gaudin-boundary-screening-pair.md), with its actual cutoff and finite boundary maps. No finite parameter instance, rank enumeration, proof audit, result-record edit, or commit is used.

## The scalar that requires an evaluation

Let $p\ge2$, $n=p-1$, and retain

$$
\mathcal T_n
=\sum_{r=0}^{n}\frac1{\binom{2n}{r}}
M_{e_r[2X]}D_r^+,
\qquad D_r^+F=[u^r]F[X+u].
\tag{1}
$$

With $q_p=h_p[2X]$, the actual scalar is

$$
\boxed{
\gamma_n
=\langle q_p,\mathcal T_n^{-1}e_p\rangle_{1/2}
=(-1)^p\left\langle
\mathsf V_p(\mathcal T_n^*)^{-1}\mathsf V_p1,
h_{2p}\right\rangle_{1/2}.}
\tag{2}
$$

The finite source is $\{F:F[1]=0\}$, with its actual projector $F\mapsto F-F[1]q_p/(p+1)$; the finite output is the quotient by $\mathbb Ce_p$. A candidate analytic evaluation must retain these operations and the cutoff $r\le n$ in (1). An evaluation of an undressed screening integral is not automatically an evaluation of (2).

## What the primary rank-one theorem evaluates

[Varchenko, *A Selberg Integral Type Formula for an $sl_2$ One-Dimensional Space of Conformal Blocks*](https://arxiv.org/pdf/0810.3355) defines the genus-zero block in equation (2.2) by a highest-weight condition and a weighted-raising nilpotence condition. Its Theorems 3.1 and 5.1 specialize to level one, $2m$ fundamental representations, and total highest weight zero. They give a one-dimensional block and evaluate a specified horizontal hypergeometric cycle as a nonzero explicit constant times its generator. The integration cycle and the KZ equation are part of that theorem; it is not an arbitrary oscillator matrix-element identity.

To compare with our Boolean carrier, use $M=3p-1$ sites and

$$
T_M=\mathbb R[z_1,\ldots,z_M]/(z_i^2),\qquad
L=\sum_i z_i,\qquad f=\sum_i f_i,
\qquad P_p=\ker(f|(T_M)_p).
\tag{3}
$$

The $sl_2$ raising generator is $f$ in this convention, and its Cartan eigenvalue in degree $p$ is

$$
M-2p=p-1.
\tag{4}
$$

Thus the actual coefficient lives in a highest-weight-$p-1$ multiplicity space, not the weight-zero space of the rank-one theorem. More strongly, the literal projected coefficient fails the required nilpotence condition at every level where that condition is nontrivial.

## The actual projected coefficient has maximal lowering length

For real weights $a=(a_1,\ldots,a_M)$, write

$$
W_a=\sum_i a_i z_i,\qquad
f_a=\sum_i a_i f_i,\qquad
h(a)=\pi_p W_a^p,
\tag{5}
$$

where $\pi_p$ is the actual orthogonal primitive projection. The Boolean coefficient metric makes $f_a$ the adjoint of multiplication by $W_a$.

**Theorem.** If the real weights are pairwise distinct, then

$$
\boxed{
f_a^k h(a)\ne0\quad(1\le k\le p),
\qquad f_a^{p+1}h(a)=0.}
\tag{6}
$$

Choose $p$ disjoint pairs of sites and set

$$
b=\prod_{j=1}^{p}(z_{i_j}-z_{k_j})\in P_p.
$$

The exact primitive test pairing, also recorded in [the geometric Lefschetz note](gaudin-geometric-lefschetz.md), is

$$
\langle h(a),b\rangle
=p!\prod_{j=1}^{p}(a_{i_j}-a_{k_j})\ne0.
\tag{7}
$$

Hence $h(a)\ne0$. For every $1\le k\le p$, adjunction and the actual projection give

$$
\boxed{
\left\langle f_a^kh(a),W_a^{p-k}\right\rangle
=\left\langle h(a),W_a^p\right\rangle
=\|h(a)\|^2>0.}
\tag{8}
$$

This proves the nonzero assertion in (6); the final vanishing follows from Boolean degree. The argument is symbolic for all $p$ and all distinct real weights. In particular the prohibited lowerings do not vanish identically as polynomial functions of complex weights either.

## Consequence for the exact WZW condition

Apply the definition in [Varchenko, equation (2.2)](https://arxiv.org/pdf/0810.3355#page=2) with $M=3p-1$ fundamental factors and degree $p$. Integrability of the output weight requires a positive integer level $\ell\ge p-1$, and the additional condition is

$$
\boxed{f_a^{\ell-p+2}v=0\qquad(v\in P_p).}
\tag{9}
$$

The generator and Cartan conventions in (3)--(4) fix this exponent; no level is inferred from the oscillator OPE alone.

For $p-1\le\ell\le2p-2$, the exponent in (9) lies between $1$ and $p$. Equations (6)--(8) show that $h(a)$ fails the condition at every distinct real configuration. For $\ell\ge2p-1$, the exponent is at least $p+1$, so (9) is automatic on all of $P_p$. In that range the block condition leaves the whole primitive multiplicity space, whose dimension is

$$
\dim P_p
=\binom{3p-1}{p}-\binom{3p-1}{p-1}
=\binom{3p-1}{p-1}>1.
\tag{10}
$$

Consequently there is no admissible level at which this literal coefficient simultaneously belongs to the nontrivial weighted-lowering block and receives a rank-one determination from that condition. At levels where it does belong automatically, the space is not one-dimensional.

This is a statement about the natural Boolean carrier of the actual coefficient. It does not say that no other tensor presentation, additional insertion, or dressed intertwiner could realize the scalar (2). Such a presentation would require an exact comparison with (1)--(2), not just the same $sl_2$ terminology.

## The distinct central conformal kernel

The unit already contains an actual rank-one conformal line in [conformal-kernel.md](conformal-kernel.md). Its carrier has $2s$ sites, primitive degree $s$, and weight zero; its explicit rational generator satisfies $f_a^2R_s=0$. These are different data from (3)--(6). The new comparison does not re-review that line or contradict it.

In particular a Selberg formula for that central line cannot be inserted into (2) without showing that the chosen change of carrier preserves the multiplier, the truncated inverse, and the two finite boundary maps. No such change of carrier is established here.

## Analytic scope and remaining gap

The level-one formula is a genuine primary theorem with a nonzero normalization, but its exact hypotheses are not satisfied by the literal projected-power coefficient. The stronger identity (8) locates the mismatch in the actual weighted lowering, rather than merely comparing dimensions or labels.

The companion [screening evaluation note](gaudin-gamma-screening-evaluation.md) checks the full lattice charges, oscillator modes, and sewing hypotheses for (2). The [Selberg note](gaudin-gamma-selberg.md) treats the actual negative-parameter moment transform and the distinction between its spectral inverse and the inverse of (1). A further [AFLT comparison](gaudin-gamma-aflt-match.md) excludes the natural positive-parameter diagonal Jack match by exact zero patterns. These comparisons do not remove the dressed inverse from the scalar.

The missing analytic input remains a verified theorem for the exact amplitude (2), or an explicitly identified equivalent integral or conformal block retaining the cutoff and finite projections. No uniform evaluation, sign, or nonvanishing of $\gamma_n$ is obtained from the rank-one WZW formula checked here.
