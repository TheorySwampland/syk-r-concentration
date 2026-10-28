# A channelwise long-cycle observation for the residual inverse

Date: 2026-10-28. Status: the conserved vector, its exact Jack support, and the corrected residual identities below are proved; independent review pending. They do not determine the remaining off-diagonal signs.

The long power sum is fixed by every actual channel separately. This supplies a signed harmonic constraint on the mixed residuals and a canonical Schur reduction. Its signs are relevant: the two entries carrying the positive mixed source have opposite harmonic signs.

## The vector fixed by every channel

Let \(p=n+1\ge2\), and use the degree-\(p\) Fock space with parameter \(1/2\). Write

\[
q_r=h_r[2X],\qquad E_r=e_r[2X],\qquad
d_r=M_{q_r}^*=h_r^\perp.
\]

An actual Jack channel indexed by \(c=(r,\nu)\), \(1\le r<p\), \(|\nu|=p-r\), has vectors

\[
u_c=M_{E_r}J_\nu,\qquad v_c=M_{q_r}J_\nu
\]

in orthonormal Jack normalization. Its actual positive scalar weight is
\(c_r=\binom{2p-2}{r}^{-1}\).

Put \(\psi=p_p\). Then, channel by channel,

\[
\boxed{\langle v_c,\psi\rangle_{1/2}
=\langle u_c,\psi\rangle_{1/2}=0.}
\tag{1}
\]

For the first equality, \(d_rp_p=0\) for \(0<r<p\), since
\(p_p[X+x]=p_p(X)+x^p\). For the second, both factors of \(E_rJ_\nu\) have positive degree, so their product belongs to the square of the positive-degree ideal of the free polynomial ring
\(\mathbb C[p_1,p_2,\ldots]\). It has no \(p_p\) monomial. Power sums are orthogonal for the Fock form, proving (1).

Consequently, for every retained or fractional channel operator

\[
Z=I+\sum_c t_cc_r\,u_cv_c^*,\qquad 0\le t_c\le1,
\]

one has

\[
\boxed{Z\psi=Z^*\psi=\psi.}
\tag{2}
\]

The [all-subset accretivity theorem](gaudin-mixed-channel-elimination.md) gives a common positive lower bound for these \(Z\). Thus their inverses exist, and the same vector is fixed by both inverse operators.

In particular \(\mathbb C\psi\) is an orthogonally reducing line. Its contribution to the full endpoint pairing is explicit:

\[
\boxed{
\langle q_p,Z^{-1}e_p\rangle_{1/2}
=\frac{(-1)^{p-1}}p
+\langle q_p^\perp,(Z|_{\psi^\perp})^{-1}e_p^\perp\rangle_{1/2},
}
\tag{3}
\]

where

\[
q_p^\perp=q_p-\frac2p\,p_p,\qquad
e_p^\perp=e_p-\frac{(-1)^{p-1}}p\,p_p.
\]

Indeed \(\|p_p\|^2=p/2\), \(\langle q_p,p_p\rangle=1\), and
\(\langle p_p,e_p\rangle=(-1)^{p-1}/2\). The second term in (3) is retained; the nonzero first term alone does not decide the pairing.

## Exact support in the Jack basis

Let \(\widehat J_\lambda\) be the positive orthonormal Jack basis and write
\(\psi_\lambda=\langle\widehat J_\lambda,p_p\rangle_{1/2}\).
The exact specialization formula in [Stanley, Theorem 5.4](https://math.mit.edu/~rstan/pubs/pubfiles/73.pdf) says that the integral-form Jack polynomial has evaluation

\[
\mathcal J_\lambda[1^s]
=\prod_{(i,j)\in\lambda}
\left(s-(i-1)+\frac{j-1}{2}\right).
\]

Let \(a_\lambda=\|\mathcal J_\lambda\|_{1/2}>0\). Differentiating at \(s=0\), and using
\(\langle p_p,p_p\rangle=p/2\), gives

\[
\boxed{
\psi_\lambda
=\frac{p}{2a_\lambda}
\prod_{\substack{(i,j)\in\lambda\\(i,j)\ne(1,1)}}
\left(\frac{j-1}{2}-(i-1)\right).
}
\tag{4}
\]

No coefficient enumeration is used. A second zero factor occurs exactly when the diagram contains \((2,3)\): any later zero-content box \((i,2i-1)\) forces that box as well. Hence

\[
\boxed{
\psi_\lambda=0\iff\lambda_2\ge3.
}
\tag{5}
\]

For every remaining partition, all boxes below the first row lie in columns one or two. Their factors are negative, while every first-row factor in (4) is positive. Therefore

\[
\boxed{
\operatorname{sgn}\psi_\lambda=(-1)^{p-\lambda_1}
\qquad(\lambda_2\le2).
}
\tag{6}
\]

The support is the canonical set

\[
\mathscr F_p=\{\lambda\vdash p:\lambda_2\le2\},
\qquad
|\mathscr F_p|=\left\lfloor\frac{p^2}{4}\right\rfloor+1.
\tag{7}
\]

For the count, separate the column partition and write every other diagram uniquely as
\((a,2^b,1^c)\), with \(a\ge2\) and \(a+2b+c=p\). Summing
\(\lfloor(p-a)/2\rfloor+1\) over \(a\) gives (7).

## A canonical Schur reduction with all corrections

Split the orthogonal Jack basis into \(\mathscr F_p\) and its complement \(\mathscr O_p\). For any actual fractional residual \(Z\) as in (2), form

\[
\boxed{
S_{\mathscr F}
=Z_{\mathscr F\mathscr F}
-Z_{\mathscr F\mathscr O}
Z_{\mathscr O\mathscr O}^{-1}
Z_{\mathscr O\mathscr F}.
}
\tag{8}
\]

The complementary principal factor is invertible by the accepted accretivity estimate. Every inverse entry with both indices in \(\mathscr F_p\), including the row-column endpoint pairing, is the corresponding entry of \(S_{\mathscr F}^{-1}\).

The support statement (5) and the two identities in (2) imply

\[
Z_{\mathscr O\mathscr F}\psi_{\mathscr F}=0,\qquad
\psi_{\mathscr F}^*Z_{\mathscr F\mathscr O}=0,
\]

so the corrected matrix retains both harmonic identities:

\[
\boxed{
S_{\mathscr F}\psi_{\mathscr F}
=S_{\mathscr F}^*\psi_{\mathscr F}
=\psi_{\mathscr F}.
}
\tag{9}
\]

It also retains the same accretivity lower bound. For \(x\) on \(\mathscr F_p\), insert the vector
\((x,-Z_{\mathscr O\mathscr O}^{-1}Z_{\mathscr O\mathscr F}x)\)
into the quadratic form of \(Z\). Its form is that of \(S_{\mathscr F}\), and its norm is at least \(\|x\|\).

Thus (8) is an exact reduction to a canonical set of quadratic size in \(p\). It is not an explicit evaluation of its entries: the full complementary inverse in (8) remains. No rank conclusion follows merely from the reduced size or the known principal factor.

## Identity-column deletion and the remaining row observation

The packet construction deletes all channels entering a chosen input set \(B\), so that the retained matrix has identity columns there. In the order \(B,C=B^c\), write it as

\[
Z=
\begin{pmatrix}
I&A\\
0&Z_C
\end{pmatrix}.
\]

Using (2) gives the exact identities

\[
\boxed{
Z_C\psi_C=\psi_C,\qquad
A\psi_C=0,\qquad
Z_C^*\psi_C=\psi_C-A^*\psi_B.
}
\tag{10}
\]

The last correction is essential: the truncated vector is a right harmonic vector, while the left identity acquires the removed-row term.

For the residual row observation \(\ell=e_{(p)}^*Z_C^{-1}\),

\[
\boxed{\sum_{\lambda\in C}\ell_\lambda\psi_\lambda=\psi_{(p)}.}
\tag{11}
\]

By (5), this sum uses only the retained diagrams in \(\mathscr F_p\). It is a genuine constraint on the full residual, but includes more than the two first mixed-packet coordinates.

## The exact mixed-packet balance

Use the first mixed packet and orthonormal coordinates in
[gaudin-mixed-channel-elimination.md](gaudin-mixed-channel-elimination.md). Let

\[
h=(2,1^{p-2}),\qquad
j=(3,1^{p-3}),\qquad
k=(2,2,1^{p-4}),\qquad F=\{j,k\}.
\]

In the range of the saved mixed-source theorem, \(p\ge7\), the two input channels have lower vectors supported only at \(h,j,k\), and no coordinate at the removed column endpoint. If \(V_0\) is their restriction to \(F\), \(v_h\) their input column at \(h\), \(U_0\) their actual upper vectors on \(F\), and

\[
K_0=U_0V_0^*,\qquad g_0=U_0v_h,
\]

then (1) gives

\[
\boxed{
V_0^*\psi_F=-v_h\psi_h,\qquad
K_0\psi_F=-\psi_h g_0.
}
\tag{12}
\]

Thus the positive mixed source has an exact signed-harmonic description,

\[
g_0=-K_0\psi_F/\psi_h.
\]

But the two coordinates have opposite harmonic signs:

\[
\operatorname{sgn}\psi_j=(-1)^{p-3},
\qquad
\operatorname{sgn}\psi_k=(-1)^{p-2}.
\tag{13}
\]

Consequently neither (11) nor (12) supplies a positive-cone argument for the positive corrected source. The remaining observation still involves an off-diagonal row of the full inverse. The canonical pivot identity in the residual-observation continuation must retain that row and its deeper-tail correction.

## Remaining comparison

The channelwise invariant line is stronger than a single eigenvector of the completed operator: it survives every actual packet deletion. Its exact support supplies the signed constraint (11) and the correction-preserving reduction (8).

The missing step remains a comparison controlling the two residual inverse entries, or a larger variation-diminishing statement compatible with the signs in (6). A positive diagonal denominator, the nonzero harmonic contribution in (3), or the reduced index set in (7) does not establish it. No value or sign of \(\gamma_{p-1}\), new block isomorphism, or full-rank theorem is claimed.

No finite physical instance, numerical rank, parameter enumeration, result-record edit, or repository commit is used.
