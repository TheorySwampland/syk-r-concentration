# Opposite-weight Schur component check

Date: 2026-10-06. Author: Lacia (`conormal_counterexample`). Status: passing contributor audit of the analytic plan, conditional on its stated certificate premises. The complete [Schur plan](septic-thirteen-opposite-weight-schur-plan.md) was read at verified SHA-256 `3e81d6686943d1fb9209ce6d69e9fae6238b742d88c83935da4125b222d53178`. No matrix entry, inverse, determinant, rank, or bilinear-table entry was calculated. The frozen [torus-obstruction note](septic-thirteen-torus-obstruction-progress.md) was not modified. This is a contributor check, not a fresh whole-source review.

## Inverse and sign

With $A=A_w$ and the ordered complementary space $E_w\oplus E_{-w}$, the original pairing and inverse are

\[
J=\begin{pmatrix}0&A\\-A^{\mathsf T}&0\end{pmatrix},
\qquad
J^{-1}=\begin{pmatrix}0&-A^{-\mathsf T}\\A^{-1}&0\end{pmatrix}.
\]

The row from the ordered kernel $K=(\alpha,\beta)$ is $R=(bP_-,aP_+)$. In kernel-first order the complementary column is $-R^{\mathsf T}$, so the Schur term has the positive sign

\[
0-RJ^{-1}(-R^{\mathsf T})=RJ^{-1}R^{\mathsf T}
=ab\bigl(P_+A^{-1}P_-^{\mathsf T}-P_-A^{-\mathsf T}P_+^{\mathsf T}\bigr).
\]

Thus both the inverse and plan equation (6) are correct. The upper-right entry is exactly

\[
s_w=(P_+)_{\alpha}A^{-1}(P_-)_{\beta}^{\mathsf T}
-(P_+)_{\beta}A^{-1}(P_-)_{\alpha}^{\mathsf T},
\]

because transposing the second scalar does not change it. No reversal of a retained basis or hidden sign convention is needed.

The first-order kernel restriction is zero. At second order a coupling from $K$ reaches only $E_w$ or $E_{-w}$, so only this original block inverse enters. Two perturbations of the same nonzero weight cannot return to weight zero. Corrections to the complementary inverse enter only in higher order. These observations justify the asserted completeness of the $ab$ coefficient.

## Nonempty open argument

Assume the full original radical is exactly $K$, as stipulated in the plan. A rational complementary subspace then has nondegenerate original pairing. If $s_w\ne0$, specialization $a=b=\varepsilon$ gives the effective two-dimensional kernel pairing

\[
\varepsilon^2
\begin{pmatrix}0&s_w\\-s_w&0\end{pmatrix}
+O(\varepsilon^3).
\]

Its determinant starts with $\varepsilon^4s_w^2$. Multiplication by the complementary determinant, nonzero at zero, proves that the full length-three determinant is a nonzero polynomial on the actual coefficient pencil.

The length-one and length-two determinant polynomials are nonzero at zero by the imported premises. The union of the zero sets of these three nonzero univariate polynomials is finite. A rational parameter outside that finite set therefore gives one shared actual triple satisfying all three criteria. This is a valid existence argument and requires no evaluation of a new full pairing. Its concentration consequence remains conditional on proving $s_w\ne0$ and accepting all certificate and old-seed premises through the required complete review.

## Weight-fifteen specification

The complement of $\alpha=e_4e_5e_6e_7e_8$ has weights $\{-6,-5,-4,-3,3,4,5,6\}$. The largest cubic weight is uniquely $4+5+6=15$. The largest quintic weight is uniquely $-3+3+4+5+6=15$. A septic on this complement omits one of its eight coordinates, so its absolute weight is at most six. Sign reversal gives the unique negative-weight counterparts. Therefore all four displayed directions are correct:

\[
\begin{aligned}
\nu_{+,3}&=t^2e_{10}e_{11}e_{12},&
\nu_{-,3}&=t^2e_0e_1e_2,\\
\nu_{+,5}&=t e_3e_9e_{10}e_{11}e_{12},&
\nu_{-,5}&=t e_0e_1e_2e_3e_9.
\end{aligned}
\]

Their torus weights are respectively $15,-15,15,-15$, their weighted degree is seven, and every support is disjoint from $\alpha$. They are exactly the coefficient monomials of these two extreme weights that are disjoint from $\alpha$.

The degree-three source at weight $15$ consists of the unique triple $(4,5,6)$ of coordinate weights. The degree-five source consists of seven monomials: starting from the maximal weights $(2,3,4,5,6)$, the total deficit must be five; weakly decreasing deficits correspond to the seven partitions of five. No $t^2X$ source can have weight $15$. Thus the complete source has dimension $7+1=8$, and weight reversal gives the same dimension at $-15$.

The [retained execution log](septic-auxiliary13-torus.log) records, for length three and weight fifteen, dimension `8` and determinant `46224` modulo `65521`. This audit read those recorded values; it did not reconstruct or recalculate that determinant. Subject to acceptance of its certificate, the recorded nonzero modular determinant gives the rational inverse used above.

The plan's literal tuple-sign entry rule agrees with $B_\nu(u,v)=\lambda(u\nu v)$, including the required equality of total $t$ power to two. Thus the proposed four-entry table specifies actual coefficient directions rather than independent matrix perturbations.

## Diagnostic boundary

A nonzero entry of the proposed $2\times2$ bilinear table is sufficient for the stated pencil argument. Vanishing of all four entries would not rule out a repair, including a repair at these same weights $\pm15$: a coefficient monomial intersecting $\alpha$ has zero $\alpha$ row but can still contribute a $\beta$ row to the Schur scalar. The table deliberately restricts both directions to monomials disjoint from $\alpha$. It is not an exhaustive test of every direction at weight fifteen, of other weights, or of higher-order repair.

No correction to the displayed inverse, Schur sign, scalar, or nonempty open argument is required. The last observation is a scope clarification for interpreting a possible zero table; no table value or successful repair is claimed.
