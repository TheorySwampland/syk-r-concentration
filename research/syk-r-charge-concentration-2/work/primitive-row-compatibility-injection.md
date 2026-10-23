# Primitive row injection for compatibility

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform theoretical deduction, not independently reviewed. The two row tensors below retain their actual primitive exterior products. They supply the coefficient-rank input for the paired-cube zero-compatibility witness.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior-complex instance, enumeration, or numerical rank certificate was used. The argument extends the scalar-Gram method from [symplectic almost Lefschetz injection](symplectic-almost-lefschetz.md).

## Four-row statement

Let \(s\ge1\), let \(H\) be a symplectic vector space of dimension \(6s+2\), and write \(L\) for multiplication by its symplectic form. Put

\[
r=2s+1,\qquad
\mathcal A=P_H^r,\qquad
\mathcal B=\Lambda^{r-2}H,\qquad
\mathcal T=P_H^{r+1}.
\]

Projection onto the indicated Lefschetz summand, followed by division by its injective power of \(L\), defines

\[
\pi_\gamma:\Lambda^{2r-2}H\longrightarrow\mathcal T,
\qquad
\Lambda^{2r-2}H\twoheadrightarrow L^{s-1}P_H^{r+1}
\xrightarrow{\ L^{-(s-1)}\ }P_H^{r+1}.
\tag{1}
\]

**Theorem.** For a generic actual tuple \((\gamma_0,\ldots,\gamma_3)\in\mathcal A^4\), the row map

\[
\boxed{\quad
\mathcal B^4\longrightarrow\mathcal T,
\qquad (h_i)\longmapsto\sum_{i=0}^3\pi_\gamma(\gamma_i h_i)
\quad\text{is injective}.
\quad}
\tag{2}
\]

Write \(a=\dim\mathcal A\), \(b=\dim\mathcal B\), and \(c=\dim\mathcal T\). The exact rank-stratum slope used to prove this is

\[
\boxed{\quad
\theta_4=\frac ba+\frac{4b}{c}
=1-\frac{2r}{3(r+1)(2r+1)}<1.
\quad}
\tag{3}
\]

## Mixed-row statement

Assume \(s\ge2\), and in addition put

\[
\mathcal A_\delta=P_H^{2s},
\qquad
\mathcal B_\delta=
\Lambda^{2s-4}H/\mathbb C L^{s-2}.
\tag{4}
\]

For \(s\ge3\), define

\[
\pi_\delta:\Lambda^{4s-4}H\longrightarrow\mathcal T,
\qquad
\Lambda^{4s-4}H\twoheadrightarrow L^{s-3}P_H^{2s+2}
\xrightarrow{\ L^{-(s-3)}\ }P_H^{2s+2}.
\tag{5}
\]

For \(s=2\), the source \(\mathcal B_\delta\) is zero, so that part of the map below is absent. Multiplying a representative of \(\mathcal B_\delta\) by \(\delta\in P_H^{2s}\) and applying (5) is well defined: the omitted scalar class gives \(L^{s-2}\delta\), in a different primitive summand.

**Theorem.** For a generic actual tuple

\[
(\gamma_0,\gamma_1,\delta_1,\ldots,\delta_8)
\in\mathcal A^2\oplus\mathcal A_\delta^8,
\]

the mixed row

\[
\boxed{\quad
\mathcal B^2\oplus\mathcal B_\delta^8\longrightarrow\mathcal T,
\qquad
(u,v,z_1,\ldots,z_8)
\longmapsto
\pi_\gamma(\gamma_0u+\gamma_1v)
+\sum_{j=1}^8\pi_\delta(\delta_jz_j)
\quad\text{is injective}.
\quad}
\tag{6}
\]

Let \(a_\delta=\dim\mathcal A_\delta\) and \(b_\delta=\dim\mathcal B_\delta\). Its rank-stratum slope is

\[
\boxed{\quad
\theta_{\rm mix}
=\max\!\left\{\frac ba,\frac{b_\delta}{a_\delta}\right\}
+\frac{2b+8b_\delta}{c}<1.
\quad}
\tag{7}
\]

Nonzero fixed scalar multiples of either primitive projection can be absorbed into its coefficient tuple. Thus the conclusions apply to the normalized projections appearing in the actual coefficient slice.

## Nonzero primitive block

Choose a symplectic basis \(e_i,f_i\) of \(H\), whose symplectic rank is \(3s+1\). The source \(\mathcal B\) decomposes as

\[
\mathcal B=\bigoplus_{j=0}^{s-1}L^{s-j-1}P_H^{2j+1}.
\tag{8}
\]

For its \(j\)-th highest-weight vector, set

\[
h_j=L^{s-j-1}e_1\cdots e_{2j+1}.
\]

Choose \(J\subset\{1,\ldots,2j+1\}\) of size \(j\), and a disjoint set \(T\) of pair indices of size \(2s+1-j\). The coefficient \(\gamma=f_Je_T\) is primitive of degree \(2s+1\). The unpaired product

\[
\rho=e_{\{1,\ldots,2j+1\}\setminus J}e_T
\]

is primitive of degree \(2s+2\). Its symplectic complement has rank \(s-1\). The \(j\) pairs from \(J\), followed by the \(s-j-1\) pairs from \(L^{s-j-1}\), fill this complement. Consequently

\[
\gamma h_j\quad
\text{is a nonzero scalar multiple of }L^{s-1}\rho.
\tag{9}
\]

Thus every irreducible block in (8) couples nontrivially in (1).

For the mixed source,

\[
\mathcal B_\delta=
\bigoplus_{j=1}^{s-2}L^{s-j-2}P_H^{2j}.
\tag{10}
\]

Take \(z_j=L^{s-j-2}e_1\cdots e_{2j}\), choose \(J\) of size \(j-1\) within these indices, and choose a disjoint \(T\) of size \(2s-j+1\). Then \(\delta=f_Je_T\) is primitive of degree \(2s\), while the unpaired product is again a primitive \(\rho\) of degree \(2s+2\).

The product \(\delta z_j\) has a nonzero inner product with \(L^{s-3}\rho\). In a fixed exterior order, its occupied pair factors occur among those of \(L^{s-3}\rho\), and all contributing terms have the same sign. The standard invariant Hermitian metric makes the Lefschetz summands orthogonal, so this proves nonzero projection in (5). Every block in (10) therefore couples nontrivially.

## Row Gram estimate

Here is the common rank argument. Give the primitive representations invariant Hermitian metrics for a compact symplectic subgroup. Give each coefficient-index space its standard unitary metric. The tensors are equivariant under this compact group and under the relevant unitary changes of coefficient and source indices.

The primitive blocks of each source are pairwise inequivalent. In the mixed tensor, the two source families have opposite parity, so no source block of one family is equivalent to a block of the other. Equations (9) and (10) make every source Gram block positive. Rescale its invariant metric to make the full source Gram operator the identity.

For (2), the coefficient representation \(\mathcal A\otimes\mathbb C^4\) and the target representation \(\mathcal T\) are irreducible under the indicated product groups. Their Gram operators are therefore

\[
G_A=\frac ba I,
\qquad G_T=\frac{4b}{c}I.
\tag{11}
\]

For (6), the coefficient Gram is block scalar, with values \(b/a\) and \(b_\delta/a_\delta\) on its two families. The target Gram equals \((2b+8b_\delta)I/c\). These constants follow by taking traces separately on the source families; their source Grams are the identity.

Let \(Y\) be a smooth affine stratum of source tuples that define coefficient-to-target maps of rank \(R\). Differentiating a local kernel section shows that the tensor vanishes on the tangent space to \(Y\), the coefficient kernel, and the target left kernel. For their three commuting slot projections, the source projection energy is at most the sum of the energies outside the other two kernels. Since the source Gram is the identity,

\[
\dim Y\le
\bigl(\|G_A\|_{\rm op}+\|G_T\|_{\rm op}\bigr)R.
\tag{12}
\]

This gives (3) and (7) as the corresponding slopes. The identity source Gram also implies \(R\ge1\) for every nonzero source tuple.

A projective rank-\(R\) stratum has dimension at most \(\theta R-1\). For a fixed source tuple, its vanishing imposes \(R\) independent linear equations on the actual coefficient space. The incidence of bad coefficients therefore has codimension at least \((1-\theta)R+1\). When \(\theta<1\), projection over the projective source space yields a proper closed bad locus, proving generic row injectivity.

## Dimension comparison

Let \(R_0=\binom{6s+2}{2s+1}=\binom{3r-1}{r}\). Adjacent-binomial ratios give

\[
\frac ba=\frac{r-1}{3(r+1)},
\qquad
\frac bc=\frac{r+1}{3(2r+1)}.
\tag{13}
\]

Their combination is exactly (3), proving the four-row theorem throughout \(s\ge1\).

For the mixed tensor and \(s\ge3\), one has

\[
\frac b{R_0}<\frac14,
\qquad
\frac{b_\delta}{R_0}<\frac1{32},
\qquad
\frac a{R_0}>\frac34,
\qquad
\frac{a_\delta}{R_0}>\frac38.
\tag{14}
\]

For the second bound, each of the five adjacent downward binomial ratios is at most one half, and all but the first are strictly smaller. For the fourth, use

\[
\frac{a_\delta}{R_0}
=\frac12-\frac{\binom{3r-1}{r-3}}{\binom{3r-1}{r}}
>\frac12-\frac18.
\]

Also

\[
\frac c{R_0}=\frac{3(r-1)}{2(r+1)}\ge\frac98
\qquad(r=2s+1\ge7).
\tag{15}
\]

Thus the coefficient contribution in (7) is less than \(1/3\), and its target contribution is less than

\[
\frac{2(1/4)+8(1/32)}{9/8}=\frac23.
\]

This proves the strict inequality in (7). At the symbolic endpoint \(s=2\), the second source family is zero, and (13) gives directly

\[
\theta_{\rm mix}=\frac29+\frac4{11}=\frac{58}{99}<1.
\]

The mixed theorem follows throughout its stated range.

## Shared coefficient open

In the paired-cube construction, the mixed row uses \(\gamma_0\) and \(\gamma_1+\gamma_2+\gamma_3\), while the four-row theorem uses all four \(\gamma_i\). This sharing preserves the conclusion. The linear map

\[
\mathcal A^4\longrightarrow\mathcal A^2,
\qquad
(\gamma_0,\gamma_1,\gamma_2,\gamma_3)
\longmapsto(\gamma_0,\gamma_1+\gamma_2+\gamma_3)
\]

is surjective. The mixed good open therefore pulls back to a nonempty open in the same full affine coefficient slice as the four-row good open. Their intersection, and the intersection with any further proved nonempty coefficient opens in that slice, remain nonempty.

The eight \(\delta_i\) may also be required to be linearly independent. This is another nonempty open: \(P_H^{2s}\) contains the independent isotropic monomials indexed by the \(2s\)-subsets of \(3s+1\) pair indices, already more than eight throughout \(s\ge2\). No occurrence of a shared coefficient is replaced by an independent matrix entry.
