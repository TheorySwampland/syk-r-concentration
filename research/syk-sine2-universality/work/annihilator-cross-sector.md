# Cross-sector lifting in the actual annihilator

Date: 2026-11-15. The entry was reread in full. Status: this note proves finite-dimensional Schur criteria and an exact two-octad construction using genuine quartic directions. It does not assert that the criteria hold at every stabilizer state or every critical zero.

## Purpose

The [peeling investigation](annihilator-peeling.md) found a sixteen-state Reed–Muller terminal compression whose nontrivial graph is bipartite with parts of sizes nine and six. Its rank is at most twelve, independently of edge phases. This rank obstruction belongs to that compression: actual quartic annihilators can couple it to previously removed sectors.

The criteria below retain those couplings and their shared coefficients. They do not replace a Pauli matching by independent edge variables.

## Base decomposition

Let \(\mathcal A_\psi\) be the complete real quartic annihilator of a state \(\psi\), and work inside a fixed retained Hilbert space containing \(\psi\). Let \(P\) project onto a terminal stabilizer sector and \(Q=I-P\). Suppose an actual \(H_0\in\mathcal A_\psi\) has block form

\[
H_0=
\begin{pmatrix}
B&0\\
0&D
\end{pmatrix}_{P\oplus Q},
\qquad D\text{ invertible}.
\tag{1}
\]

If the working space is a compression rather than the whole selected parity sector, all matrices in this criterion mean their compressions, and its simple-zero conclusion applies to that working space. The earlier peeling recursion is needed to lift such a certificate back to a larger space.

Write

\[
\ker B=\mathbb C\psi\oplus Z,
\qquad
Y=P\mathcal H\ominus(\mathbb C\psi\oplus Z),
\]

and let \(B_Y\) be the invertible restriction to \(Y\).

This setup can arise from an actual peeling prefix. Its sum \(K\) annihilates the terminal space \(P\mathcal H\), and suitable hierarchical coefficients make its restriction to \(Q\) invertible. Surviving terminal annihilator generators preserve \(P\). Adding a sufficiently small terminal sum therefore gives (1). The terminal matrix \(B\) may retain a nontrivial kernel \(Z\).

Choose an actual \(C\in\mathcal A_\psi\) with

\[
PCP=0.
\tag{2}
\]

For a stabilizer-sector compression, a generator \(Q_A(I-S_d)\) satisfies (2) whenever \(A\) anticommutes with at least one processed stabilizer. It is a genuine cross-sector direction. Set

\[
X=QCP,\qquad L=QCQ,\qquad H(t)=H_0+tC.
\]

Every \(H(t)\) remains an actual quartic annihilator.

## Quadratic lifting criterion

The following condition is sufficient:

\[
\boxed{
G_Z=P_ZX^*D^{-1}XP_Z
\text{ is invertible on }Z.
}
\tag{3}
\]

Under (3), \(H(t)\) has simple zero at \(\psi\) for all sufficiently small nonzero real \(t\).

To prove this, eliminate the invertible \(Q\) block. The exact effective matrix on \(P\) is

\[
F(t)=B-t^2X^*(D+tL)^{-1}X.
\tag{4}
\]

Then eliminate the still-invertible \(Y\) block. On \(Z\) the result starts with

\[
-t^2G_Z+O(t^3).
\]

The vector \(\psi\) decouples exactly throughout, since every actual coefficient direction annihilates it. Consequently, if \(z=\dim_{\mathbb C}Z\),

\[
\det(H(t)|_{\psi^\perp})
=(-1)^z t^{2z}
\det D\,\det B_Y\,\det G_Z
+O(t^{2z+1}).
\tag{5}
\]

Thus (3) explicitly supplies a nonzero coefficient of the determinant polynomial in actual Hamiltonian coefficients. If \(Z=\{0\}\), the assertion reduces to the already invertible base case.

A useful sufficient condition for (3) is injectivity of \(X|_Z\) together with definiteness of the inverse form \(D^{-1}\) on its image. Injectivity alone is insufficient: \(D^{-1}\) is generally indefinite, and its restriction can be degenerate.

For several actual directions \(C_i\), one may set \(C(s)=\sum_i s_iC_i\). The matrix in (3) is a quadratic matrix polynomial in the shared real parameters \(s_i\). A nonzero determinant at one actual parameter choice proves the criterion. A collection of separately nonzero matrix entries or an enlarged graph does not by itself establish it.

## Higher-order test

For \(j\geq0\), define

\[
G_j=X^*D^{-1}(LD^{-1})^jX.
\]

These are Hermitian. Expanding (4) gives

\[
F(t)=B-t^2G_0+t^3G_1-t^4G_2+O(t^5).
\]

After eliminating \(Y\), the exact effective matrix on \(Z\) has expansion

\[
\begin{aligned}
S_Z(t)
={}&-t^2(G_0)_{ZZ}+t^3(G_1)_{ZZ}\\
&-t^4\left[
(G_2)_{ZZ}
+(G_0)_{ZY}B_Y^{-1}(G_0)_{YZ}
\right]+O(t^5).
\end{aligned}
\tag{6}
\]

The term involving \(B_Y^{-1}\) is necessary; examining only returns through \(Q\) would miss it.

Several finite certificates follow.

* If \((G_0)_{ZZ}=0\) and \((G_1)_{ZZ}\) is invertible, every extra zero is lifted at cubic order.
* If \((G_0)_{ZZ}\) has rank \(r\), and the compression of \((G_1)_{ZZ}\) to its kernel is invertible, then the determinant has a nonzero leading term of order \(t^{2r+3(z-r)}\). The coupling between these two subspaces first affects the latter block at order \(t^4\).
* If both displayed quadratic and cubic matrices vanish, invertibility of the bracket in (6) lifts all extra zeros at order four.

When these tests fail, further Schur elimination must retain all induced terms. A nonzero higher-order matrix entry does not suffice; the remaining effective determinant must be nonzero.

## An exact two-octad return

There is a concrete actual-quartic mechanism behind the cubic case. Let \(S,T\) be commuting Hermitian octad stabilizers, both equal to \(+1\) on \(\psi\). Choose Hermitian quartic monomials \(U,V,R\) satisfying

\[
\begin{gathered}
U,R\text{ have tetrad support inside }\operatorname{supp}S,\\
V\text{ has tetrad support inside }\operatorname{supp}T,\\
\{U,T\}=0,\qquad [R,T]=0,\qquad \{V,S\}=0.
\end{gathered}
\tag{7}
\]

In particular \(U,R\) commute with \(S\), and \(V\) commutes with \(T\). Such support choices are possible when the two octads intersect in two, four, or six indices. Choose an odd intersection with the other octad for \(U,V\), and an even intersection for \(R\).

For a quartic-flat state stabilized by both octads, only intersections two or four are relevant: intersection six makes their product a quartic stabilizer, contradicting flatness. The operator identity below remains valid in the more general algebraic setting.

Each of

\[
K=U(I-S),\qquad
C=V(I-T),\qquad
L=R(I-S)
\]

is a sum or difference of two genuine quartic monomials and annihilates \(\psi\). Put

\[
H(t)=K+t(C+L).
\tag{8}
\]

Let \(P=(I+S)/2\), \(Q=(I-S)/2\). The direction \(C\) is off-diagonal between these sectors, while \(K,L\) vanish on \(P\). The \(Q\) block of (8) is

\[
2(U+tR)|_Q.
\]

Write the Pauli commutation signs as

\[
UR=\varepsilon RU,\qquad RV=\delta VR,
\qquad \varepsilon,\delta\in\{-1,1\}.
\]

For \(|t|<1\),

\[
(U+tR)^{-1}
=\frac{U-\varepsilon tR}{1-\varepsilon t^2}.
\tag{9}
\]

The quadratic return vanishes exactly:

\[
CUC=0.
\]

Indeed, \(U\) anticommutes with \(T\), so \((I-T)U(I-T)=0\). In contrast, since \(R\) commutes with \(T\),

\[
CRC=2\delta R(I-T).
\]

Equations (8)–(9) give the exact Schur complement on \(P\):

\[
\boxed{
F_P(t)
=\frac{\varepsilon\delta\,t^3}{1-\varepsilon t^2}
P R(I-T)P.
}
\tag{10}
\]

This is an exact rational identity, not merely the first nonzero term of an asymptotic expansion. The effective operator vanishes on \(S=T=+1\) and is invertible on \(S=+1,T=-1\), because \(R\) preserves both sectors and is an involution. Hence, for \(0<|t|<1\),

\[
\ker H(t)=\ker(I-S)\cap\ker(I-T).
\tag{11}
\]

The Schur-lifted kernel vectors have no \(Q\) component: \(C\) also annihilates every vector in the joint \(+1\) space.

For comparison, if \(U\) commutes with \(T\), the simpler family \(K+tC\) has exact Schur complement

\[
-\epsilon_{UV}t^2P U(I-T)P,
\]

where \(UV=\epsilon_{UV}VU\). Thus the additional genuine direction \(L\) supplies a cubic lift precisely when the direct quadratic return is canceled by anticommutation.

One explicit support choice is

\[
\begin{aligned}
\operatorname{supp}S&=\{1,\ldots,8\},&
\operatorname{supp}T&=\{5,\ldots,12\},\\
\operatorname{supp}U&=\{1,2,3,5\},&
\operatorname{supp}V&=\{5,9,10,11\},&
\operatorname{supp}R&=\{1,2,5,6\}.
\end{aligned}
\]

Here \(\varepsilon=\delta=-1\), so the scalar in (10) is \(t^3/(1+t^2)\). This verifies the compatibility of the support and commutation hypotheses. The identity itself does not assume a specific numerical realization or independent matrix entries.

## Scope of the certificate

The two-octad construction shows how a forbidden first return can be replaced by an actual third-order return. In a larger terminal kernel, the relevant compression of the resulting effective operator can still be degenerate. Applying the mechanism repeatedly requires checking the full residual determinant, or the explicit tests (3) and (6).

An actual symmetry extending the terminal bipartite grading to the eliminated sector may force these return matrices to vanish. A terminal graph alone cannot decide this: both the inverse form \(D^{-1}\) and genuine cross-sector matrices \(X,L\) are required.

No claim is made here that every quartic-flat state has enough such return directions. The result is a reusable nonvanishing-minor criterion that retains the actual coefficient correlations.
