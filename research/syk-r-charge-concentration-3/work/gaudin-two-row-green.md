# Oscillating Green coefficients in the actual two-row tail

Date: 2026-10-28. Status: the fixed-distance Green limit and the resulting inverse-sign obstruction below are proved; independent review pending. They do not determine a boundary-to-interior observation at distance proportional to \(p\), and do not decide \(\mathcal O_2g_0\) or \(\gamma_{p-1}\).

This uses the complete actual two-row operator dictionary in [gaudin-two-row-operator.md](gaudin-two-row-operator.md) and the canonical tail organization in [gaudin-residual-observation.md](gaudin-residual-observation.md). Every \(r\le4\) channel and the actual rank-one boundary Schur correction are retained.

## The two actual growing matrices

Use monic Jack functions \(P_{(a,b)}\) at parameter \(1/2\). Let \(A_p\) be the principal block of the actual \(T_{p-1}\) on partitions with at most two rows, including the row endpoint \((p)\). Index its basis by

\[
s=0,1,\ldots,\lfloor p/2\rfloor,
\qquad \lambda(s)=(p-s,s).
\]

Let \(C_p\) be its principal compression to \(s\ge1\), and let

\[
D_p=(A_p)_{s,t\ge1}
-(A_p)_{s\ge1,0}(A_p)_{00}^{-1}(A_p)_{0,t\ge1}.
\tag{1}
\]

Thus \(D_p\) is the canonical two-row tail Schur pivot used in the full length-block recursion. Its rank-one correction is supported in the first two rows and columns. Both \(C_p\) and \(D_p\) have bandwidth two.

The theorem below applies to both matrices. It concerns the complete growing matrix, whose dimension is \(\lfloor p/2\rfloor\).

## Uniform smallness of the full perturbation

In the accepted dictionary, multiplication by \(S=x+y\) and its stable Fock adjoint \(S^*\) have at most two nonzero entries per row and column. Their coefficients lie in \([0,1]\). Multiplication by \(P=xy\) and its adjoint \(P^*\) have at most one such entry. Consequently, in the monic Jack coordinate infinity norm,

\[
\|S\|_\infty,\|S^*\|_\infty\le2,
\qquad
\|P\|_\infty,\|P^*\|_\infty\le1,
\tag{2}
\]

between every applicable pair of homogeneous spaces.

The exact operator is

\[
A_p=
\sum_{r=0}^{\min(4,p-1)}
c_r E_r(S,P)q_r(S^*,P^*),
\qquad
c_r=\binom{2p-2}{r}^{-1},
\]

with

\[
\begin{aligned}
(E_0,E_1,E_2,E_3,E_4)
&=(1,2S,S^2+2P,2SP,P^2),\\
(q_0,q_1,q_2,q_3,q_4)
&=(1,2S,3S^2-2P,4S^3-6SP,5S^4-12S^2P+3P^2).
\end{aligned}
\]

The triangle inequality and (2) give the explicit uniform bound

\[
\boxed{
\|A_p-I\|_\infty
\le16c_1+84c_2+176c_3+131c_4=O(p^{-1}).
}
\tag{3}
\]

For the asymptotic regime below \(p\ge5\), so all four displayed terms are present. The bound keeps their full coefficients and does not truncate the operator.

Principal compression gives the same \(O(p^{-1})\) bound for \(C_p-I\). Also \((A_p)_{00}\ge1\), since the actual Jack diagonal is at least one. The two endpoint coupling vectors have norms \(O(p^{-1})\), so the correction in (1) has infinity norm \(O(p^{-2})\). Therefore

\[
\boxed{\|D_p-I\|_\infty=O(p^{-1}).}
\tag{4}
\]

The constants in (3)--(4) do not grow with matrix dimension. In particular, the Neumann expansion for either full matrix converges for all sufficiently large \(p\).

## The actual interior coefficients

Take \(p=4m\) and \(s=m+j\), where \(j\) is any fixed integer. Along every fixed number of ladder steps from this site, both row lengths and the Jack gap tend to infinity. The actual ladder coefficients in the dictionary then approach one, with error \(O(p^{-1})\).

To read the leading bands, let \(z\) record the difference between the two row degrees. The \(r=1\) normal product has limiting Laurent symbol

\[
4(z+2+z^{-1}),
\]

and the \(r=2\) normal product has limiting symbol

\[
3z^2+16z+22+16z^{-1}+3z^{-2}.
\]

Since

\[
c_1=\frac1{2p}+O(p^{-2}),\qquad
c_2=\frac1{2p^2}+O(p^{-3}),
\]

and the full \(r=3,4\) terms are \(O(p^{-3})\) and \(O(p^{-4})\), respectively, the actual bands obey

\[
\begin{aligned}
(C_p)_{s,s}&=1+\frac4p+O(p^{-2}),\\
(C_p)_{s,s\pm1}&=\frac2p+O(p^{-2}),\\
(C_p)_{s,s\pm2}&=\frac{3}{2p^2}+O(p^{-3}).
\end{aligned}
\tag{5}
\]

For every fixed neighborhood of \(s=m+j\), \(D_p\) has exactly the same entries: the boundary correction (1) is confined to indices \(1,2\). No uncorrected boundary limit is used.

## Uniform fixed-distance Green theorem

For \(M_p=C_p\) or \(D_p\), every fixed integer \(d\ge0\), and every fixed integer \(j\),

\[
\boxed{
\lim_{\substack{p=4m\\m\to\infty}}
p^d(M_p^{-1})_{m+j,m+j+d}
=
a_d,
\qquad
\sum_{d\ge0}a_dz^d
=\frac1{1+2z+\frac32z^2}.
}
\tag{6}
\]

The same limit holds with the two indices interchanged.

Here is a direct proof. Write \(M_p=I+K_p\). By (3)--(4), the Neumann expansion through order \(d\) has a dimension-uniform remainder

\[
M_p^{-1}
=\sum_{r=0}^{d}(-K_p)^r
+O_\infty(p^{-d-1}).
\tag{7}
\]

A contributing path in a matrix power with \(r\le d\) stays within \(2d\) of its initial site. For all sufficiently large \(m\), it therefore remains in the interior and cannot encounter either endpoint or the rank-one Schur correction.

By (5), a step of size one costs order \(p^{-1}\), a step of size two costs order \(p^{-2}\), and a zero-displacement step costs at least \(p^{-1}\). A path of net displacement \(d\) has order \(p^{-d}\) only when every step is a nonzero monotone step of size one or two. A reversal or a zero step raises its order strictly.

If a monotone path has \(r_1\) unit steps and \(r_2\) double steps, then \(r_1+2r_2=d\), and its contribution after multiplication by \(p^d\) tends to

\[
(-1)^{r_1+r_2}2^{r_1}\left(\frac32\right)^{r_2}.
\]

Summing over their orders proves

\[
a_d=
\sum_{r_2=0}^{\lfloor d/2\rfloor}
(-1)^{d-r_2}
\binom{d-r_2}{r_2}
2^{d-2r_2}\left(\frac32\right)^{r_2},
\]

which is equivalent to (6). The same leading coefficients apply to paths in the reverse direction.

Thus the limit uses the full inverse of the actual growing matrix, not the inverse of a fixed finite window.

## An oscillating sign and a factorization obstruction

The coefficients in (6) satisfy

\[
a_0=1,\qquad a_1=-2,\qquad
a_d=-2a_{d-1}-\frac32a_{d-2}.
\tag{8}
\]

Put \(\varphi=\arctan(1/\sqrt2)\). The exact solution is

\[
\boxed{
(-1)^d a_d
=
\left(\frac32\right)^{d/2}
\frac{\sin((d+1)\varphi)}{\sin\varphi}.
}
\tag{9}
\]

Hence the checkerboard-corrected Green coefficients are not all nonnegative. A concrete symbolic consequence of (8) is

\[
a_5=\frac52>0.
\]

It follows from the full-matrix limit (6) that, for all sufficiently large \(p=4m\),

\[
\boxed{
(D_p^{-1})_{m,m+5}>0,
\qquad
(-1)^5(D_p^{-1})_{m,m+5}<0.
}
\tag{10}
\]

The same holds for \(C_p^{-1}\). This is an infinite symbolic family, not a finite-\(p\) calculation or numerical certificate.

More generally, (9) has infinitely many positive and negative checkerboard-corrected coefficients. For example, \(\varphi/\pi\) is irrational: otherwise \(2\cos(2\varphi)=2/3\) would be a rational algebraic integer, which is impossible. The rotations \((d+1)\varphi\) therefore visit both half-circles. For each fixed displacement with nonzero limiting coefficient, (6) determines the actual eventual sign at that displacement.

In particular, the actual matrix \(D_p\) cannot, for all sufficiently large \(p=4m\), be a finite product of real tridiagonal matrices with nonnegative off-diagonal entries and positive principal minors, in this ordering or a positive diagonal rescaling of it. Each such tridiagonal factor has a checkerboard-nonnegative inverse: its cofactor path is unique, and the remaining principal determinants are positive. Products preserve this property after conjugation by \(\operatorname{diag}((-1)^s)\). Equation (10) contradicts it.

This excludes a natural scalar tridiagonal factorization and its checkerboard Green-function argument for the actual whole terminal block. It does not exclude a signed block factorization, a different non-diagonal basis, or a more specific comparison for the boundary forcing.

## Exact scope of the conclusion

The canonical row observation in the full determinant problem begins at the boundary shapes \((p-1,1),(p-2,2)\), and may need to propagate a distance proportional to \(p\). Formula (6) keeps \(d\) fixed while \(p\) grows. It cannot be substituted into that boundary-distance regime.

Accordingly, this note proves an actual inverse-sign obstruction beyond the negative shifted minor in [gaudin-two-row-operator.md](gaudin-two-row-operator.md), while leaving the required boundary observation unresolved. It makes no claim about \(\mathcal O_2g_0\), \(\gamma_{p-1}\), the full projected-power determinant, or RC. No finite-\(p\) instance, numerical rank, result-record edit, or repository commit is made.
