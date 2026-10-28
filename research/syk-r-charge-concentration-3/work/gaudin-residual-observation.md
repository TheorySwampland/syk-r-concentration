# Canonical tail recursion for the residual observation

Date: 2026-10-28. Status: the canonical-pivot identity, full length-block recursion, and terminal pentadiagonal structure below are proved; independent review pending. They do not determine the two residual inverse observations or prove \(\gamma_{p-1}\ne0\).

The uniform partial-channel inverse bound and the positive first corrected mixed source for \(p\ge7\) are accepted from [gaudin-mixed-channel-elimination.md](gaudin-mixed-channel-elimination.md). This note retains their complete inverse correction and organizes the remaining observation in the original actual operator.

## The mixed deletion changes only the first remaining block

Use the orthonormal parameter-\(1/2\) Jack basis in degree \(p\), with

\[
b=(1^p),\quad h=(2,1^{p-2}),\quad
j=(3,1^{p-3}),\quad k=(2,2,1^{p-4}),
\quad F=\{j,k\}.
\]

Let \(C\) denote the principal compression of the full actual \(T=T_{p-1}\) to all partitions except \(b,h\). Let \(Z_0\), \(U_0\), \(V_0\), \(K_0=U_0V_0^{\mathsf t}\), and \(g_0=U_0v_h\) be the exact mixed residual and packet of the preceding note.

Then

\[
\boxed{Z_0=C-\iota_F K_0\iota_F^{\mathsf t}.}
\tag{1}
\]

Indeed, the first removed column channel is supported at \(b,h\), so it vanishes after this compression. The two mixed channels have their left and right vectors supported at \(b,h,j,k\); after removing \(b,h\), both are supported entirely on \(F\). No deeper-tail entry changes.

Write the remaining space as \(F\oplus H\), and decompose the original principal compression as

\[
C=
\begin{pmatrix}
A&B\\
E&H_0
\end{pmatrix}.
\]

Every block here is an actual block of \(T\). Define the canonical tail Schur pivot

\[
D=A-BH_0^{-1}E.
\]

All the displayed inverses exist by the accepted accretivity bound. Equations (1) and block inversion give

\[
G=(Z_0^{-1})_{F,F}=(D-K_0)^{-1},
\]

\[
(e_a^{\mathsf t}Z_0^{-1})_F=L\,G,
\qquad
L=-e_a^{\mathsf t}H_0^{-1}E,
\tag{2}
\]

where \(a=(p)\) is the row endpoint, lying in \(H\) in the range under discussion.

The corrected source from the previous note is
\(\Phi=\operatorname{adj}(I+K_0G)g_0\). Its complete contraction with the residual observation simplifies exactly:

\[
\boxed{
L\,G\,\Phi
=
\frac{\det D}{\det(D-K_0)}
\,L\,D^{-1}g_0.
}
\tag{3}
\]

To prove (3), use
\(G(I+K_0G)^{-1}=(G^{-1}+K_0)^{-1}=D^{-1}\).
Both \(D\) and \(D-K_0\) are tail Schur complements of strictly accretive actual operators; their real determinants are positive. Thus the scalar multiplier in (3) is positive.

Consequently, all mixed deletion corrections can be absorbed into the canonical pivot of the original principal compression. The precise next cone question is whether \(D^{-1}g_0\) has a controlled sign, together with the sign of the deeper observation \(L\). The already proved positivity of \(\Phi\) alone does not answer that question: the residual observation in (2) still contains \(G\).

## The full original matrix is upper block-Hessenberg by length

Let

\[
\mathcal V_d
=\operatorname{span}\{\widehat J_\lambda:
\lambda\vdash p,\ \ell(\lambda)=p-d\},
\qquad 0\le d\le m:=p-1.
\]

The first and last spaces are one-dimensional. Write \(T_{ij}\) for the actual block from \(\mathcal V_j\) to \(\mathcal V_i\).

Horizontal-strip removal loses at most one whole row; the two subsequent vertical-strip additions in \(E_r=e_r[2X]\) do not decrease row count. Therefore

\[
\boxed{T_{ij}=0\quad\text{if }i>j+1.}
\tag{4}
\]

Every remaining entry is nonnegative. Define the raw adjacent-level Pieri block

\[
B_i=T_{i,i-1}\qquad(1\le i\le m).
\]

For each \(i\), let \(C_i\) be the full principal tail of the original \(T\) on
\(\mathcal V_i\oplus\cdots\oplus\mathcal V_m\), and let

\[
D_i
=
T_{ii}
-T_{i,>i}\,C_{i+1}^{-1}\,T_{>i,i},
\qquad D_m=T_{mm}.
\tag{5}
\]

The column \(T_{>i,i}\) is supported only on \(\mathcal V_{i+1}\), by (4). All \(D_i\) are the actual tail Schur pivots, with every upper block and inverse correction retained.

They obey the same lower accretivity bound as the tails:

\[
\boxed{\operatorname{Re}D_i\ge\varepsilon_p I,
\qquad\|D_i^{-1}\|\le\varepsilon_p^{-1}.}
\tag{6}
\]

For a vector \(x\in\mathcal V_i\), insert
\((x,-C_{i+1}^{-1}T_{>i,i}x)\)
into the quadratic form of \(C_i\). Its quadratic form is \(x^*D_ix\), and its norm is at least \(\|x\|\). This proves (6).

## Exact propagation of the row observation

Let \(\mathcal O_i\) be the row-endpoint block of \(C_i^{-1}\), with input in \(\mathcal V_i\):

\[
\mathcal O_i=(e_a^{\mathsf t}C_i^{-1})_{\mathcal V_i}.
\]

Block inversion gives the exact recursion

\[
\boxed{
\mathcal O_m=D_m^{-1},
\qquad
\mathcal O_i=-\mathcal O_{i+1}B_{i+1}D_i^{-1}.
}
\tag{7}
\]

Hence

\[
\boxed{
\mathcal O_i
=(-1)^{m-i}
D_m^{-1}B_mD_{m-1}^{-1}B_{m-1}
\cdots D_{i+1}^{-1}B_{i+1}D_i^{-1}.
}
\tag{8}
\]

Eliminating deeper tails changes the diagonal pivot and upper blocks, but does not change the raw adjacent-level block \(B_{i+1}\). This follows directly from (4); deeper rows have zero block in column \(i\).

For the present residual problem, \(C=C_2\), \(D=D_2\), and \(L=-\mathcal O_3B_3\). Therefore (3) reduces the complete scalar numerator to a positive multiple of

\[
\boxed{\mathcal O_2 g_0.}
\tag{9}
\]

Equations (5)--(9) are a uniform recurrence for the original actual blocks. They do not substitute a free current model, a width restriction, or a dimension-matched operator.

Equivalently, start with \(x_2=g_0\) and propagate forward by

\[
x_{i+1}=B_{i+1}D_i^{-1}x_i.
\tag{10}
\]

The final scalar is
\(\mathcal O_2g_0=(-1)^{m-2}D_m^{-1}x_m\).
Thus a cone preserved by the actual maps \(B_{i+1}D_i^{-1}\), with nonzero final image, would prove the needed noncancellation. Positivity of \(B_i\) and accretivity of \(D_i\) separately do not provide that invariant cone.

## Finite channel support in each fixed-length block

There is further exact locality inside the original blocks. Suppose the output partition has exactly \(\ell\) rows. A nonzero coefficient of \(E_rJ_\nu\) adds at most two boxes per output row, because \(E_r\) is a sum of two successive elementary Pieri operations. Consequently

\[
\boxed{
T_{\mu\lambda}\text{ with }\ell(\mu)=\ell
\text{ uses no channel }r>2\ell.
}
\tag{11}
\]

For a fixed-length block, \(\nu\subseteq\lambda\) and
\(\mu_i\le\nu_i+2\), so \(\mu_i\le\lambda_i+2\) for every row \(i\).
Since source and output both have total degree \(p\), this also gives

\[
-2(\ell-1)\le\mu_i-\lambda_i\le2.
\tag{12}
\]

These are exact channel-support statements, not asymptotic truncations.

For the terminal two-row block, label its basis by

\[
\lambda(s)=(p-s,s),\qquad
1\le s\le\lfloor p/2\rfloor.
\]

Equation (11) restricts the actual operator on this block to \(r=0,1,2,3,4\), and (12) gives

\[
\boxed{
T_{\lambda(s'),\lambda(s)}=0
\quad\text{if }|s'-s|>2.
}
\tag{13}
\]

Thus this full block is pentadiagonal for every \(p\). The statement keeps all its actual entries; it does not assert that the nonzero entries have been evaluated.

Both couplings between the two-row block and the row endpoint are supported only at

\[
(p-1,1),\qquad(p-2,2).
\tag{14}
\]

For output at the row endpoint, \(E_r\) can add at most two boxes total, so \(r\le2\), and the removed lower row has size at most two. For input at the row endpoint, horizontal removal leaves a single row, and \(E_r\) can create a second row of size at most two. This proves (14) in both directions.

It follows that the canonical two-row tail pivot is the actual pentadiagonal block with one rank-one correction supported in its first two rows and columns:

\[
D_{m-1}
=
T_{m-1,m-1}
-
T_{m-1,m}D_m^{-1}T_{m,m-1}.
\tag{15}
\]

The row observation \(\mathcal O_{m-1}\) therefore satisfies an exact five-term interior recurrence, with a forcing and Schur correction confined to the two boundary shapes (14). Deriving a sign theorem for this actual recurrence, or factoring it into operators with a proved variation property, remains a concrete possible entry into (7).

## Signed-harmonic information and the remaining gap

The complementary [long-cycle observation note](gaudin-long-cycle-observation.md) retains the exact channelwise conservation of \(p_p\). Its Jack coordinate vector is supported on partitions \((a,2^b,1^c)\), with alternating signs. At \(j,k\) the signs are opposite. Such conservation supplies relations for the pivots and observations, but is not by itself a positive cone for (10).

The new reduction (3) removes the artificial mixed-packet gauge from the remaining numerator. The unresolved scalar is now (9), with every pivot and adjacent block defined directly from the full original \(T\). Equations (7)--(15) give an exact uniform recursion and an actual terminal band structure; no common sign of the residual observations, nonzero \(\gamma_{p-1}\), full determinant theorem, or RC conclusion is claimed. No finite-\(p\) example, numerical rank, result-record edit, or repository commit is made.
