# Algebra for the fourth cubic-channel transfer moment

Status: exact identities and Gaussian contraction coefficients. The later [fourth-chaos operator proof](fourth-chaos-operator.md) and [overlap calculation](fourth-chaos-structure.md) establish the uniform current limit $LJ\to256I$ after central compression. The subsequent [second-degree calculation](second-degree-fourth-transfer.md) and [third-degree remainder proof](cubic-fourth-transfer-limit.md) close the full cubic fourth-moment constant $7680$, uniformly within bounded-energy eigenspaces. The separate fourth-moment upper-bound argument does not require this refinement. The new derivations await independent review.

## Channel identity

Let $G$ be the variance-one quartic Gaussian bath on $L$ Majoranas, and let $\Sigma_3$ be cubic conjugation averaging. Let $\mathcal N$ denote the Clifford degree operator. On the even algebra,

$$
\Sigma_3
=I-\frac6L\mathcal N
+\frac{12}{L(L-1)}\mathcal N(\mathcal N-1)
-\frac8{L(L-1)(L-2)}\mathcal N(\mathcal N-1)(\mathcal N-2).
$$

Thus its degree-$s$ eigenvalue $\lambda_s$ is a cubic polynomial in $s$. In particular,

$$
\lambda_{16}-4\lambda_{12}+6\lambda_8-4\lambda_4+1=0.
$$

Define the exact Clifford components

$$
q=\tau(G^2),\qquad R_4=P_4(G^2),\qquad S_8=P_8(G^2)=G^2-qI-R_4,
$$

$$
A_j=P_j(G^3)\quad(j=0,4,8,12),\qquad
B_j=P_j(G^4)\quad(j=0,4,8,12,16).
$$

The powers have only the displayed degrees. If $G\psi=E\psi$, then the exact fourth transfer moment is

$$
\begin{aligned}
\langle\Sigma_3((G-E)^4)\rangle_\psi
={}&\sum_{j=0,4,8,12}(\lambda_j-\lambda_{16})
\langle B_j\rangle_\psi\\
&-4E\sum_{j=0,4,8}(\lambda_j-\lambda_{12})
\langle A_j\rangle_\psi\\
&+6E^2\left[(1-\lambda_8)q
+(\lambda_4-\lambda_8)\langle R_4\rangle_\psi\right].
\end{aligned}
$$

To obtain this identity, eliminate the highest-degree component of each power using the full power and then use $G\psi=E\psi$. The remaining $E^4$ coefficient vanishes by the displayed fourth finite difference. All coefficients on the right are explicit rational functions of $L$.

## Positive double-commutator term

For a homogeneous Clifford polynomial, let $\partial_i$ denote left exterior contraction by $\eta_i$, realized as the graded commutator. For the even quartic $G$,

$$
d_i=\partial_iG=\frac12[\eta_i,G].
$$

Each $d_i$ is an anti-Hermitian cubic. The degree product rule gives

$$
\mathcal N(G^2)=8G^2+2\sum_i d_i^2,
$$

and hence the exact gradient-square identity

$$
\boxed{\quad \sum_i d_i^2=-4qI-2R_4.\quad}
$$

Put

$$
J=\sum_i[G,d_i]^2.
$$

Each $[G,d_i]$ is Hermitian, so $J\ge0$. The commutator has only degrees $1$ and $5$, and its square has only degrees $0,4,8$. Thus $J$ also has only these three degrees.

For $A=G-E$, the iterated product rule gives

$$
\mathcal N(A^4)=16A^3G
+2\sum_i\sum_{a+b+c=2}A^a d_iA^b d_iA^c.
$$

In an eigenvector of $G$, all terms vanish except the one with $a=c=0$, $b=2$. Since $d_i^\dagger=-d_i$ and $A d_i\psi=[G,d_i]\psi$,

$$
\boxed{\quad
\langle\mathcal N((G-E)^4)\rangle_\psi
=-2\langle J\rangle_\psi.
\quad}
$$

Therefore the first degree-operator contribution to the fourth transfer moment is exactly $12\langle J\rangle_\psi/L$. The remaining contributions involve $\mathcal N(\mathcal N-1)(G-E)^4$ and $\mathcal N(\mathcal N-1)(\mathcal N-2)(G-E)^4$ with their displayed prefactors.

## Gaussian contraction of \(J\)

Write $M=\binom L4$. The exact disorder mean is $\mathbb EJ=j_LI$, where

$$
j_L=\frac{64}{L}
+\frac{32+48\binom{L-4}{3}+96\binom{L-4}{2}+16(L-4)}{M}
=\frac{256}{L}+O(L^{-2}).
$$

A useful exact Wick decomposition is

$$
\boxed{\quad
J=j_LI+2j_L(q-1)I+c_{4,L}R_4+c_{8,L}S_8+J^{[4]},
\quad}
$$

where $J^{[4]}$ is the fourth homogeneous Gaussian chaos of $J$, and

$$
c_{4,L}=\frac{8(L^3-6L^2-L+42)}{M}
=\frac{192}{L}+O(L^{-2}),
$$

$$
c_{8,L}=\frac{64(L-8)(L+3)}{M}
=\frac{1536}{L^2}+O(L^{-3}).
$$

Here normal ordering concerns the Gaussian coefficients, not Clifford degree.

The coefficients can be derived without matrix diagonalization. For quartic supports $I,K$, write

$$
[G,d_i]=M^{-1}\sum_{I,K}g_Ig_K\,C_i(I,K).
$$

If $r=|I\cap K|$, the symmetric coefficient is

$$
C_i(I,K)=
\begin{cases}
(\mathbf1_{i\in K}-\mathbf1_{i\in I})\,\eta_i\Gamma_I\Gamma_K,
&r\ \text{odd},\\
-2\mathbf1_{i\in I\cap K}\,\eta_i\Gamma_I\Gamma_K,
&r\ \text{even}.
\end{cases}
$$

This includes $C_i(I,I)=-2\mathbf1_{i\in I}\eta_i$. Squaring, summing over $i$, and pairing the Gaussian variables gives the mean above. The four-cross-contraction term in the second chaos is

$$
2M^{-2}\sum_K\sum_i\{C_i(I,K),C_i(K,J)\},
$$

in addition to the terms using the mean of $[G,d_i]$. For fixed even $r=|I\cap J|$, split $K$ among $I\setminus J$, $J\setminus I$, $I\cap J$, and the exterior, with occupancies $(a,b,c,d)$ summing to four. The scalar count multiplying $\Gamma_I\Gamma_J$ is

$$
\begin{aligned}
S_r=\sum_{a+b+c+d=4}
&\binom{4-r}{a}\binom{4-r}{b}\binom rc
\binom{L-8+r}{d}\\
{}\times\bigl[
&(d+r-c)\mathbf1_{a+c,\ b+c\ {\rm odd}}
+2a\mathbf1_{a+c\ {\rm even},\ b+c\ {\rm odd}}\\
&+2b\mathbf1_{a+c\ {\rm odd},\ b+c\ {\rm even}}
+4c\mathbf1_{a+c,\ b+c\ {\rm even}}
\bigr].
\end{aligned}
$$

The resulting second-chaos coefficient is $(8r\binom{L-1}{3}+4S_r)/M$. At $r=0$ this gives $c_{8,L}$; at $r=2$ it gives $c_{4,L}$; at $r=4$ it gives $2j_L$. Odd intersections do not contribute to the Hermitian second-chaos operator. This supplies a finite combinatorial derivation of the displayed coefficients.

## Scope of the isolation

For a central eigenvector, $\langle S_8\rangle_\psi=E^2-q-\langle R_4\rangle_\psi$. Thus a bound $R_4=o_{\Pr}(1)$ in operator norm makes all explicit nonscalar Wick terms in $L\langle J\rangle_\psi$ negligible, uniformly for bounded $E$, leaving the fourth-chaos term:

$$
L\langle J\rangle_\psi
=256+L\langle J^{[4]}\rangle_\psi+o_{\Pr}(1).
$$

The scalar $q$ concentrates at one because it is a normalized coefficient chi-square. The later [operator estimate](fourth-chaos-operator.md) proves $\mathbb E\|J^{[4]}\|_{\mathrm{op}}^2=O(L^{-3})$. Combined with the [quartic-square bound](quartic-square-channel.md), it yields $P_R(LJ-256I)P_R=O_{L^2(\mathrm{op})}(L^{-1/2})$ for each fixed central band $[-R,R]$, as detailed in [fourth-chaos-structure.md](fourth-chaos-structure.md). This isolates a contribution $3072$ to the rescaled fourth cubic transfer moment. The [completed continuation](cubic-fourth-transfer-limit.md) supplies the second contribution $4608$ and proves that the third contribution vanishes, yielding the total $7680$. Fine spectral-channel mass decay does not follow from these two even moments.
