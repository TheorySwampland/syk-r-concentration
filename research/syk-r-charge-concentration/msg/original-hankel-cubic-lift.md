# Original Hankel multiplier: a cubic kernel lift

Research handoff, 2026-10-08. For $d=3$, the original joint multiplication map with squared Vandermonde coefficients is invertible for generic distinct nodes. One exact formal deformation proves this. In particular, the [universal ballot corank-one obstruction](ballot-square-specialization-obstruction.md) does not extend to the original algebra.

No all-$d$ theorem or enlargement of the accepted RC range is claimed.

## Original map

Let

\[
R=\mathbb Q[z_1,\ldots,z_8]/(z_1^2,\ldots,z_8^2),\qquad L=\sum_i z_i,
\]
\[
G(t)=\sum_{|U|=3}\Delta(t_U)^2z_U,\qquad
M(t)=[\mu_{L^3},\mu_{G(t)}]:R_2\oplus R_2\longrightarrow R_5.
\]

Both sides have dimension $56$. Rows are the lexicographically ordered five-subsets $T$ of $[8]$. Columns are two consecutive copies of the lexicographically ordered two-subsets $S$: the $L^3$ block first, then the $G$ block. The entries are

\[
M_{T,(0,S)}=6\,\mathbf1_{S\subset T},\qquad
M_{T,(1,S)}=\mathbf1_{S\subset T}\Delta(t_{T\setminus S})^2.
\tag{1}
\]

For $m_j=\sum_i t_i^jz_i$, Cauchy–Binet also gives

\[
G=\det(m_{a+b})_{0\le a,b\le2}
=m_0m_2m_4+2m_1m_2m_3-m_0m_3^2-m_1^2m_4-m_2^3.
\tag{2}
\]

This moment formula supplied an independent reconstruction of the certificate below.

## One formal deformation

Use precisely

\[
t_i=i\quad(1\le i\le7),\qquad t_8=8+\varepsilon,\qquad
M(\varepsilon)=M_0+\varepsilon M_1+O(\varepsilon^2).
\tag{3}
\]

The first block of $M_1$ is zero. Its second-block entry vanishes unless $T\setminus S=\{i,j,8\}$, in which case it is

\[
2(j-i)^2(8-i)(8-j)(16-i-j).
\tag{4}
\]

At $\varepsilon=0$, reflection $i\mapsto9-i$ preserves $L$ and $G$. Its eigenspace dimensions on $R_2$ are $(16,12)$: four two-subsets are fixed. No five-subset is fixed, so the target eigenspace dimensions are $(28,28)$. The source dimensions are $(32,24)$, forcing $\operatorname{rank}M_0\le52$ over characteristic zero. Exact elimination modulo $32003$ gives rank $52$, which also proves the opposite characteristic-zero inequality. Thus $\operatorname{rank}_{\mathbb Q}M_0=52$, and $\det M(\varepsilon)$ has order at least four.

## Compressed certificate

All values in this section lie in $\mathbb F_{32003}$. Perform Gauss–Jordan elimination on $M_0$ in the order (1), always choosing the first available nonzero pivot row, normalizing that pivot, and eliminating its column in every other row. Let $E$ be the resulting row transformation and $R_0=EM_0$.

The pivot columns are $0,\ldots,51$, using zero-based indexing, and

\[
R_0=\begin{pmatrix}I_{52}&B\\0&0\end{pmatrix},
\qquad \det E=2594.
\]

Choose the right kernel basis and left kernel basis

\[
K=\begin{pmatrix}-B\\ I_4\end{pmatrix},
\qquad C=E_{\{52,53,54,55\},:}.
\]

They satisfy $M_0K=0$ and $CM_0=0$. The induced first-order map from the kernel to the cokernel is

\[
W=CM_1K=
\begin{pmatrix}
2990&30233&20385&31939\\
23816&24678&31599&20956\\
248&30992&11650&16127\\
27187&19456&3438&12829
\end{pmatrix},
\qquad
\det W=8184\ne0.
\tag{5}
\]

The source shear

\[
Q=\begin{pmatrix}I_{52}&-B\\0&I_4\end{pmatrix}
\]

has determinant one, and $EM_0Q=\operatorname{diag}(I_{52},0_4)$. The Schur complement of the top block of $EM(\varepsilon)Q$ is $\varepsilon W+O(\varepsilon^2)$. Hence

\[
[\varepsilon^4]\det M(\varepsilon)
\equiv 8184\cdot2594^{-1}
\equiv22235\pmod{32003}.
\tag{6}
\]

The original determinant is an integer polynomial. The characteristic-zero rank bound gives vanishing below order four, while (6) proves that its fourth-order coefficient is nonzero. Its order is therefore exactly four, and $M(\varepsilon)$ is invertible over $\mathbb Q(\varepsilon)$.

Consequently $\det M(t_1,\ldots,t_8)$ is not the zero polynomial. Invertibility holds on a nonempty Zariski-open subset of the distinct-node locus. This is a statement about this specific Hankel multiplier, beyond the previously reported existence of arbitrary mixed-product multipliers at $d=3$.

The [dependency-free reproducer](original-hankel-cubic-lift.py) constructs only $M_0$ and its formal derivative (4), checks both nullspace identities, and reproduces (5)–(6). Run it with

~~~text
uv run python research/syk-r-charge-concentration/msg/original-hankel-cubic-lift.py
~~~

No second node tuple, scalar parameter evaluation, or parameter scan is used.

## Uniform interpretation

For general $d\ge2$, let $n=3d-1$, $b=\binom n{d-1}$, and denote the original joint determinant by

\[
D_d(t)=\det[\mu_{L^d},\mu_{G(t)}],\qquad
G(t)=\sum_{|U|=d}\Delta(t_U)^2z_U.
\]

At a collision $t_i=t_j$, the transposition of these variables preserves both multipliers. Comparing its source and target eigenspace dimensions forces corank at least

\[
a_d=\frac1{2d-1}\binom{3d-3}{d-1}.
\]

For example, the excess in the positive eigenspace is half the source-minus-target trace:

\[
\frac12\left[
2\left(\binom{n-2}{d-1}+\binom{n-2}{d-3}\right)
-\left(\binom{n-2}{d}+\binom{n-2}{d-2}\right)
\right]=a_d.
\]

Binomial coefficients outside their usual range are zero. Thus $(t_i-t_j)^{a_d}$ divides $D_d$, and unique factorization gives

\[
D_d(t)=\Delta(t)^{a_d}S_d(t).
\tag{7}
\]

Permutation signs show that $S_d$ is symmetric: a transposition changes $D_d$ by $(-1)^{\binom{3d-3}{d-1}}=(-1)^{a_d}$. Both factors in (7) are invariant under translating all nodes. Since $D_d$ is homogeneous of degree $b\,d(d-1)=(d-1)a_d\binom n2$, the possibly zero polynomial $S_d$ is homogeneous of degree

\[
\deg S_d=(d-2)a_d\binom n2.
\]

For $d=3$, (6) proves that this symmetric degree-$84$ residual polynomial is nonzero. Formula (7) does not establish nonvanishing for larger $d$.

The reflection argument also persists for odd $d$ on centrally symmetric node tuples. The source has an excess

\[
\binom{(3d-1)/2}{(d-1)/2}
\]

in its positive eigenspace, so the original map is singular there. The cubic computation shows that this defect can disappear immediately under node perturbation. Minimal corank and invertibility of the induced derivative remain unproved in higher degree.

## Boundary

The result is generic nonvanishing of the original squared-Vandermonde joint determinant at $d=3$. It coexists with universal singularity of its selected ballot degeneration and with reflection-forced singularity on special original node tuples.

The all-$d$ Hankel determinant question remains open. Even a uniform affirmative answer would establish the local paired-algebra condition only; the full RC argument would still require the relevant suspension-quotient condition.

An independent reconstruction built $M_0,M_1$ from the six moment terms in (2), independently computed the left and right nullspaces, and recovered the same matrix (5). The author and reviewer hashes and final source review are reported separately.
