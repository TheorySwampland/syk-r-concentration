# The complete drop-four block below the top resonance

Date: 2026-11-01. Status: an exact symbolic determinant proves that the matched spin compound has no kernel in the complete total-spin block two steps below the top label-two resonance, for every positive body depth. Full source and target relations and all symplectic multiplicities are retained. No finite physical instance or numerical exterior rank certificate is used.

The [entry](../ENTRY.md) was reread in full. The [top resonance](spin-top-label-two-resonance.md) occurs at $n=4s+8$ and total spin $T=n+s-2=5s+6$. Its [actual axial normal](top-resonance-pairing.md) is already proved injective on that resonance representation. The present result supplies the complete adjacent lower block required to prevent cancellation through spin $T-2$.

## Actual block and complete highest basis

Fix $s\ge1$, put $n=4s+8$, and let $U=\operatorname{Sym}^n\mathbb C^2$. The same actual compound is

$$
K=\Lambda^2(xF-yH-zE):
\Lambda^2U\otimes(M_{s,2})_s
\longrightarrow
\Lambda^2U^*\otimes(M_{s,2})_{s+2}.
\tag{1}
$$

The source is the full free level $S_s\otimes V_2$, because the first body relation begins in degree $s+1$. The target is its actual finite body-module level, with all relations retained through the Frobenius pairing.

Write $R_J$ for spin $J$. The largest possible diagonal spin in the source is $n+s$. We treat the entire block

$$
\boxed{R_{n+s-4}=R_{T-2}=R_{5s+4}.}
\tag{2}
$$

Put $\Delta=xz-y^2$ and $I=xf^2-2yef+ze^2$. A complete list of body highest covariants is

$$
\begin{aligned}
A_j&=\Delta^j x^{s-2j}e^2,
&L(A_j)&=s-2j+1,\\
B_j&=\Delta^j x^{s-2j-1}(xef-ye^2),
&L(B_j)&=s-2j,\\
C_j&=\Delta^j x^{s-2j-1}I,
&L(C_j)&=s-2j-1.
\end{aligned}
\tag{3}
$$

The $A_j$ require $2j\le s$, and the $B_j,C_j$ require $2j+1\le s$. These covariants give every summand, including the independent coincident-spin pair $A_{j+1},C_j$: this is the decomposition of $\operatorname{Sym}^s(R_1)\otimes R_1$ into spins, with the displayed explicit highest vectors.

The auxiliary highest vector

$$
w_{2a+1}=(u_1v_2-v_1u_2)^{2a+1}(u_1u_2)^{n-2a-1}
$$

has spin $J=n-2a-1$. For a body highest covariant $\gamma$ of spin $L$ and a nonnegative excess $c\le2\min(J,L)$, use the actual Clebsch–Gordan vector

$$
\Gamma(a,\gamma,c)=
\sum_{i=0}^c
(-1)^i\binom ci
\frac{(2L-c+1)^{\overline i}}{(2J)_{\underline i}}\,
F_A^i w_{2a+1}\otimes F_B^{c-i}\gamma,
\tag{4}
$$

where $F_A=F_1+F_2$ and

$$
F_B=2y\partial_x+z\partial_y+f\partial_e.
$$

The coefficient at $i=0$ is one. The raising identity verifies that (4) is highest; its spin is $J+L-c$.

For the drop in (2), the stable ordered basis is the following. Indices are zero-based to match the saved exact matrix.

| Index | $a$ | Body covariant | Excess $c$ |
| ---: | ---: | --- | ---: |
| 0 | 0 | $A_0$ | 4 |
| 1 | 0 | $A_1$ | 2 |
| 2 | 0 | $A_2$ | 0 |
| 3 | 0 | $B_0$ | 3 |
| 4 | 0 | $B_1$ | 1 |
| 5 | 0 | $C_0$ | 2 |
| 6 | 0 | $C_1$ | 0 |
| 7 | 1 | $A_0$ | 2 |
| 8 | 1 | $A_1$ | 0 |
| 9 | 1 | $B_0$ | 1 |
| 10 | 1 | $C_0$ | 0 |
| 11 | 2 | $A_0$ | 0 |

Completeness follows by solving

$$
2a+\operatorname{bodydrop}(\gamma)+c=4,
$$

where the body drops for $A_j,B_j,C_j$ are $2j,2j+1,2j+2$. The auxiliary bound is automatic here; the body validity and excess bounds give the exact low-depth restrictions below. For $s\ge4$, all twelve vectors occur.

## Exact Frobenius matrix

Use the actual body inverse form and auxiliary invariant pairing from [the resonance pairing calculation](top-resonance-pairing.md). In particular, with $Q=XZ-Y^2/4$, the body potential is

$$
Q^s
\begin{pmatrix}
Z^2&-YZ/2&Y^2/4\\
-YZ/2&(XZ+Y^2/4)/2&-XY/2\\
Y^2/4&-XY/2&X^2
\end{pmatrix},
$$

and the Weyl-paired auxiliary norm of $f_i\wedge f_j$ is $1/(\binom ni\binom nj)$. Let $\mathsf w$ be the diagonal Weyl element. For the basis (4), define

$$
\boxed{
G_s(i,j)=\frac{2}{(s!)^2}
\langle\mathsf w\Gamma_i,K\Gamma_j\rangle.}
\tag{5}
$$

The source and target degrees are complementary for the actual exterior Frobenius pairing. That pairing is nondegenerate, and $K$ is diagonal-$\operatorname{SL}_2$ equivariant. Consequently $G_s$ is nonsingular exactly when the complete block (2) has zero kernel. Pairing with the full highest basis does not discard an extra target subspace.

Every entry in (5) is a rational function of the formal depth $s$, obtained from the six actual compound coefficients

$$
x^2FF-xyFH-xzFE+y^2HH+yzHE+z^2EE.
\tag{6}
$$

The [symbolic implementation](top_block_symbolic.py) keeps $s$ indeterminate throughout, constructs the vectors (4), applies (6), and extracts the actual Frobenius coefficients. Its equivalent potential normalization is divided by $2(-4)^s(s!)^2$, giving exactly (5). Floating-point coefficients are rejected in every source vector, compound image, and Gram entry.

The complete exact matrix, row factors, and determinant are saved in [top-block-four.json](top-block-four.json). The entries are an algebraic certificate of the uniform calculation; they are not matrices computed at individual physical parameter pairs.

## Uniform stable determinant

Exact elimination over $\mathbb Q(s)$ gives

$$
\boxed{
\begin{aligned}
\det G_s={}&
2^4\,3^{13}\,5^{10}\,
\frac{
(s+1)^{14}(s+3)^4
(2s-3)^4(2s-1)^4(2s+1)^6(2s+3)^2
}{
s^4(s-3)(s-2)(s-1)(s+2)^3
(4s+5)^3(4s+7)^{11}
}\\
&\qquad{}\times
(3s+2)(3s+4)^2(3s+5)
(5s+6)^2(10s+11)^6(10s+13).
\end{aligned}}
\tag{7}
$$

All factors are nonzero for every integer $s\ge4$. The constant equals $249112968750000$.

For a second exact form of the same certificate, remove the nonzero rational row factors recorded in the matrix artifact. The resulting polynomial matrix has determinant

$$
\begin{aligned}
19110297600\;&s^5(s-2)^2(s-1)^4(s+1)^8(s+2)^{11}(s+3)\\
&{}\times(2s-3)^4(2s-1)^4(2s+1)^4(2s+3)^6
(3s+2)(3s+4)^2(3s+5)\\
&{}\times(8s+9)^6(8s+11)^5(8s+13)^{15}(10s+11).
\end{aligned}
\tag{8}
$$

Equations (7)--(8) are identities in the symbolic parameter, not interpolation or parameter sampling.

## Structural low-depth boundary

The stable formula must not be evaluated on absent covariants. The source decomposition (3) and the exact CG bound $c\le2L$ give the following complete surviving bases.

| Depth | Actual highest-space dimension | Retained indices from the table |
| ---: | ---: | --- |
| $s=1$ | 5 | $0,7,9,10,11$ |
| $s=2$ | 9 | $0,1,3,5,7,8,9,10,11$ |
| $s=3$ | 11 | all except $2$ |
| $s\ge4$ | 12 | all |

For example, at $s=1$, the covariants with $j\ge1$ are absent, while $B_0$ at excess three and $C_0$ at excess two also vanish because their spins are too small. They must all be deleted. This explains the five-dimensional boundary without enlarging the actual source.

For each of the first three rows, the [boundary implementation](top_block_boundary.py) first computes the retained principal determinant as a rational identity in $s$, then takes its structural boundary value after cancellation of removable factors. The full rational identities and their polynomial factors are saved in [top-block-four-boundary.json](top-block-four-boundary.json). Their exact nonzero boundary determinants are

$$
\begin{array}{c|c}
s&\det G_s^{\mathrm{actual}}\\ \hline
1&
\displaystyle\frac{2^{16}3^3\,7^7\,23}{11^5}\\[6pt]
2&
\displaystyle-\frac{2^{10}3^{17}5^7\,11^2\,31^6}{7^3\,13^3}\\[6pt]
3&
\displaystyle\frac{2^{40}3^{19}5^9\,7^8\,11\,13^2\,41^6\,43}
{17^3\,19^{11}}.
\end{array}
\tag{9}
$$

These three boundaries are the structural truncations of one uniform highest-space calculation. No physical exterior differential matrix is instantiated or numerically ranked.

## Complete conclusion

The nondegenerate Frobenius pairing, complete basis, and determinants (7)--(9) prove

$$
\boxed{
\ker\!\left(
\Lambda^2(xF-yH-zE)
\big|_{R_{n+s-4}\text{ isotypic block of }\Lambda^2U\otimes(M_{s,2})_s}
\right)=0
\quad(n=4s+8,\ s\ge1).}
\tag{10}
$$

Tensoring with the entire physical symplectic multiplicity preserves this injection. Thus the top resonance representation $R_{T}$ has no neighboring raw kernel in total spin $T-2$ within this body channel. The separate $T-1$ calculation and the already excluded upper neighbors remain distinct inputs when applying the spin-two selection rule to the full axial normal.

This note alone does not classify more distant kernel representations, other body channels, the eta action, or the complete corrected differential. The universal RC proposition remains unresolved.
