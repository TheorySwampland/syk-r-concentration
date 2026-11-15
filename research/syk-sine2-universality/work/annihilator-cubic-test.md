# Annihilator tests for persistent product nodes

Date: 2026-11-15. The entry was reread in full. Status: this note proves eigenstate-specific criteria excluding a persistent indefinite rank-two zero branch, and an actual quartic construction satisfying one criterion. It does not classify all critical zero states or prove general finiteness of \(c_N\).

The later [annihilator Schur-rank estimate](annihilator-schur-rank.md) permits an extra compressed kernel of dimension \(z\), giving witness rank at least \(m-2z\), and extends the construction to specified nonmonomial stabilizing involutions.

## Fixed-state notation

Use the unnormalized real quartic space

\[
\mathcal V_4=\operatorname{span}_{\mathbb R}\{Q_A:|A|=4\}
\]

on positive parity. The global factor \(M^{-1/2}\) does not affect the ranks, zero sets, or local integrability statements below.

Fix a normalized quartic-flat state \(\psi\), and define its complete real quartic annihilator

\[
\mathcal A_\psi=\{K\in\mathcal V_4:K\psi=0\}.
\tag{1}
\]

Let \(H\in\mathcal A_\psi\) have a simple zero at \(\psi\). Set

\[
R=(H|_{\psi^\perp})^{-1},\qquad
Ta=\left(\sum_Aa_AQ_A\right)\psi,\qquad
W=\operatorname{im}_{\mathbb R}T.
\]

Quartic flatness makes \(Ta\) complex-orthogonal to \(\psi\). The real eigenvalue Hessian is

\[
\mathcal B_H(a,b)=-2\operatorname{Re}\langle Ta,RTb\rangle.
\tag{2}
\]

Write \(\mathcal R_H=\ker\mathcal B_H\). In particular, every coefficient direction in \(\mathcal A_\psi=\ker T\) belongs to \(\mathcal R_H\).

## A third-order test using the eigenstate equation

Suppose \(\mathcal B_H\) has rank two and is indefinite. If there are \(a\in\mathcal R_H\) and \(K\in\mathcal A_\psi\) such that

\[
\boxed{
\langle RTa,KRTa\rangle\neq0,
}
\tag{3}
\]

then the eigenvalue branch has a bounded local spectral density. In particular it is not analytically equivalent to a persistent product \(xy\) with unused residual parameters.

To prove this, put \(A=\sum_Aa_AQ_A\) and \(v=RTa\). The perturbation \(V=sA+tK\) obeys \(V\psi=sTa\), because \(K\psi=0\). At a critical simple zero, the third-order eigenvalue term is

\[
\lambda_3(V)=\langle RV\psi,V\,RV\psi\rangle.
\]

Hence

\[
\lambda_3(sA+tK)
=s^3\langle v,Av\rangle+s^2t\langle v,Kv\rangle.
\tag{4}
\]

Both directions lie in the Hessian radical, so the quadratic term vanishes on this plane. Under analytic Morse splitting, the cubic jet of the residual germ on the Hessian radical agrees with this restricted cubic jet: the correction to the eliminated nondegenerate coordinates starts at order two and first affects degree four. Thus (3) makes the residual analytic germ nonzero.

The [rank-two integration argument](full-quartic-critical.md) now applies. The normal form is \(xy+h(w)\) with \(h\not\equiv0\); averaging its logarithmic two-variable density against the nonconstant analytic residual gives a bounded local density.

This test uses the actual equation \(K\psi=0\) inside the complete quartic space. It does not follow merely from a lower bound on the number of vectors \(Q_A\psi\).

### Necessary compression constraint for a persistent node

Define

\[
E_H=RT(\mathcal R_H)\subset\psi^\perp.
\]

Equation (2) implies \(E_H\subset W^{\perp_{\mathbb R}}\). A persistent product node must satisfy

\[
\operatorname{Re}\langle v,Kw\rangle=0
\quad
\text{for every }v,w\in E_H,\ K\in\mathcal A_\psi.
\tag{5}
\]

Indeed, otherwise real polarization supplies a vector violating (3). Thus every annihilating quartic must have zero real quadratic compression to the entire inverse-tangent radical.

In coefficient terms, let

\[
\mu(v)=\bigl(\langle v,Q_Av\rangle\bigr)_A.
\]

For each \(v\in E_H\), condition (5) requires

\[
\mu(v)\in(\ker T)^\perp=\operatorname{im}T^*,
\tag{6}
\]

and the same condition holds for the polarized expectation vectors. This is a higher-order constraint on an actual critical eigenstate and its inverse-Hamiltonian tangent vectors. Neither (5) nor (6) has been shown impossible for every full quartic critical state.

## One witness controls a complete annihilator

There is a useful criterion that does not require estimating (3) separately at every candidate point.

**Fixed-state criterion.** Suppose there is one \(\widetilde H\in\mathcal A_\psi\) with a simple zero at \(\psi\) and eigenvalue Hessian rank at least three. Then no simple-zero member \(H\in\mathcal A_\psi\) can have a persistent indefinite rank-two product branch.

The proof is algebraic. Choose a fixed complex basis of \(\psi^\perp\), and let

\[
\Delta(H)=\det(H|_{\psi^\perp}).
\]

On the linear coefficient space \(\mathcal A_\psi\), \(\Delta\) is a polynomial and is nonzero at every simple-zero member. The entries of (2) are real rational functions of those coefficients, with common denominator \(\Delta\), by the adjugate formula. Therefore every three-by-three Hessian minor has a polynomial numerator.

If a persistent product node occurred at \(H_0\), its local analytic normal form would be \(xy\). Every nearby member of \(\mathcal A_\psi\) still has the exact eigenvector \(\psi\), eigenvalue zero, and zero first derivative in every quartic direction. Such matrices lie in the critical set \(x=y=0\), where the Hessian rank is exactly two. All three-by-three minors would consequently vanish on a nonempty open subset of the real linear space \(\mathcal A_\psi\).

Their polynomial numerators would then vanish identically on that whole space. This would force Hessian rank at most two at every simple-zero member, contradicting the assumed witness \(\widetilde H\).

No path through simple-zero matrices is required: polynomial continuation works even when different components are separated by additional zero eigenvalues. This criterion excludes the persistent rank-two case; it does not automatically control rank-zero or rank-one branches.

## An octad construction inside the full quartic space

The preceding witness can be constructed under a concrete compression hypothesis, without assuming that \(\psi\) is a product state or a complete stabilizer state.

Let \(N\geq10\), and suppose that the quartic-flat state \(\psi\) is stabilized by a Hermitian degree-eight monomial \(S\):

\[
S\psi=\psi,\qquad S^2=I.
\]

Write its support as a disjoint union \(C=A\sqcup A'\), with \(|A|=|A'|=4\), and let \(P_\pm=(I\pm S)/2\).

Assume there is \(H_0\in\mathcal A_\psi\) such that

\[
P_+H_0P_+|_{P_+\mathcal H_+}
\quad\text{has a simple zero at }\psi.
\tag{7}
\]

The matrix \(H_0\) need not commute with \(S\). Define

\[
K=Q_A(I-S),\qquad H_t=H_0+tK.
\tag{8}
\]

Since \(S=\pm Q_AQ_{A'}\), the operator \(K\) is the difference or sum of two quartic monomials. It therefore lies in the actual full space \(\mathcal V_4\). It annihilates \(\psi\), vanishes on the \(S=+1\) sector, and equals \(2Q_A\) on the \(S=-1\) sector.

### Simple zero for large \(t\)

On \(\psi^\perp\), use the decomposition

\[
(P_+\mathcal H_+\cap\psi^\perp)\oplus P_-\mathcal H_+.
\]

The matrix \(H_t\) has block form

\[
\begin{pmatrix}
A_0&B\\B^*&C_0+2tQ_A
\end{pmatrix},
\]

where \(A_0\) is invertible by (7). Its Schur complement is

\[
D_t=C_0+2tQ_A-B^*A_0^{-1}B.
\]

Because \(Q_A\) is an involution, \(D_t\) is invertible for sufficiently large \(|t|\), and

\[
(H_t|_{\psi^\perp})^{-1}_{--}
=D_t^{-1}
=\frac1{2t}Q_A+O(t^{-2}).
\tag{9}
\]

Thus \(H_t\) has a simple zero at \(\psi\).

### Six protected tangent directions

Choose \(j\in A'\) and \(k\notin C\). For each of the six two-element subsets \(U\subset A\), set

\[
B_U=U\cup\{j,k\},\qquad v_U=Q_{B_U}\psi.
\]

The vectors \(v_U\) are real-orthonormal. For distinct \(U,V\), their supports intersect in either two or three indices: the intersection-two Gram entry is a signed quartic expectation and vanishes by flatness; the intersection-three entry is purely imaginary. Each has norm one.

Moreover, \(|B_U\cap C|=3\), so \(Q_{B_U}\) anticommutes with \(S\), and \(v_U\in P_-\mathcal H_+\). Multiplication by \(Q_A\) preserves their real span:

\[
Q_Av_U=\pm v_{A\setminus U}.
\tag{10}
\]

The sign is real because the two quartics intersect in two indices. Thus \(Q_A\) acts on this six-dimensional real space by an invertible signed matching of three complementary pairs.

Combining (9)–(10), the eigenvalue Hessian restricted to these six coefficient directions is

\[
-\frac1t
\bigl(\operatorname{Re}\langle v_U,Q_Av_V\rangle\bigr)_{U,V}
+O(t^{-2}).
\tag{11}
\]

Its leading matrix is invertible. For sufficiently large \(|t|\), the full Hessian therefore has rank at least six.

This supplies the witness required by the fixed-state criterion. Under (7), **no simple-zero quartic Hamiltonian with this same eigenvector \(\psi\) has a persistent indefinite rank-two product branch**, whether or not that Hamiltonian commutes with \(S\).

## A direct model corollary

If a simple critical zero \((H,\psi)\) satisfies

\[
S\psi=\psi,\qquad [H,S]=0
\]

for some Hermitian octad monomial \(S\), then condition (7) holds with \(H_0=H\). Consequently that critical point cannot be a persistent indefinite rank-two product node. If its Hessian has rank two and is indefinite, its local spectral density is bounded by the rank-two residual criterion.

This is a statement about actual full-quartic Hamiltonians and perturbations. It does not require a tensor-product eigenstate, and the witness construction uses only two genuine quartic coefficient directions in addition to \(H_0\). Spin conjugation transports the statement to a rotated octad.

## Remaining gap

The octad compression hypothesis has not been proved for every quartic-flat eigenstate. A generic critical state need not be stabilized by any octad, and a simple zero of the full Hamiltonian does not, without further argument, imply simplicity after compression to an octad sector.

More generally, the fixed-state criterion requires one genuine high-Hessian-rank witness in the complete annihilator, and the cubic test requires a nonzero compression in (3). Neither condition has been established universally. Persistent product nodes without such a certificate, lower-Hessian-rank branches, and multiple-zero strata remain part of the full finite-density problem.
