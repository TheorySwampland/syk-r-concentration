# Character-line restriction from the next Schur coefficient

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: new structural partial result submitted for independent review. It uses actual global maximality of exterior multiplication. It neither proves the reachable conormal inequality nor changes an RC range.

The accepted [commuting-operator source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md), [its independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-independent-review.md), the separate [small-product theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-reachable-jump-small-products.md), and the [mixed-jet correction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-mixed-physical-jets-correction.md) were inspected to distinguish this next coefficient from existing first-order covariance and commutativity. A targeted search of the critical-endpoint sources found no existing character-collinearity statement; no literature novelty is asserted.

## Statement

Work over \(\mathbb C\), let \(q\ge3\) be odd, \(\dim V=3q\), and put \(W=\Lambda^qV\). Fix a volume functional and write

\[
\tau(x,y,z)=\operatorname{top}(xyz).
\]

This is an alternating trilinear form on \(W\). Suppose \(B\in W\) has globally maximal middle multiplication rank. Put

\[
K=\operatorname{Ann}^q(B),\qquad U=W/K,
\qquad \omega([x],[y])=\tau(B,x,y).
\]

The accepted operator theorem supplies \(K^2=0\), a nondegenerate alternating form \(\omega\) on \(U\), and commuting \(\omega\)-self-adjoint operators \(S_\kappa\), \(\kappa\in K\), characterized by

\[
B S_\kappa[x]=\kappa x,\qquad S_B=1.
\]

The notation on the left means multiplication by any lift of the quotient vector. Let

\[
U=\bigoplus_i U_i
\]

be the joint primary decomposition of the generated commutative operator algebra, and let \(\lambda_i\in K^*\) be its distinct characters. They satisfy \(\lambda_i(B)=1\); the primary summands are pairwise \(\omega\)-orthogonal and nondegenerate. Nilpotent primary parts are permitted throughout.

The following assertions hold.

* If \(i,j,\ell\) are distinct and their characters are not collinear in the affine hyperplane \(\{\lambda:\lambda(B)=1\}\), then

    \[
    \tau(\widetilde U_i,\widetilde U_j,\widetilde U_\ell)=0.
    \tag{1}
    \]

    Here each tilde is an arbitrary linear lift into \(W\). The trilinear pairing on three distinct primary blocks is independent of these choices.

* If \(i\ne j\), \(u\in U_i\), \(v\in U_j\), and \(\widetilde u,\widetilde v\) are any lifts, then

    \[
    \widetilde u\widetilde v=B\widetilde z
    \tag{2}
    \]

    for a unique \(z\in U\). Its joint-primary components can be nonzero only on the affine line through \(\lambda_i,\lambda_j\):

    \[
    z\in\bigoplus_{\lambda_\ell\in\operatorname{Aff}(\lambda_i,\lambda_j)}U_\ell.
    \tag{3}
    \]

Changing either input lift changes \(z\) by an element of \(U_i+U_j\), so (3) is independent of the lift choices. Since every character takes value one on \(B\), affine noncollinearity of three characters is equivalent to their linear independence in \(K^*\).

## Cubic Schur identity

Choose one linear complement of \(K\) in \(W\) and identify it with \(U\). Fix a coefficient direction \(\delta\in U\). The contraction pairing of \(B+t\delta\), in the ordered decomposition \(U\oplus K\), has block form

\[
\begin{pmatrix}
J+tH_\delta&tR_\delta\\
-tR_\delta^{\mathsf T}&0
\end{pmatrix}.
\tag{4}
\]

Here \(J\) is the matrix of \(\omega\), \(H_\delta\) is the alternating matrix of \((u,v)\mapsto\tau(\delta,u,v)\), and the lower-right block is zero because \(K^2=0\). The \(\kappa\)-column of \(R_\delta\) is the covector

\[
u\longmapsto\tau(\delta,u,\kappa)
=\omega(S_\kappa\delta,u).
\]

Thus if \(Z_\delta\) has columns \(S_\kappa\delta\), then \(R_\delta=-JZ_\delta\).

For formal \(t\), the upper-left block is invertible. Global maximality forces its Schur complement to vanish identically:

\[
t^2R_\delta^{\mathsf T}(J+tH_\delta)^{-1}R_\delta=0.
\tag{5}
\]

Indeed the upper-left block already has the globally maximal rank, so a nonzero Schur complement over \(\mathbb C(t)\) would raise the rank of this actual coefficient pencil. Expanding (5), the coefficient of \(t^3\) is, up to the displayed common convention, \(Z_\delta^{\mathsf T}H_\delta Z_\delta\). Therefore

\[
\boxed{\tau(\delta,S_\kappa\delta,S_\rho\delta)=0
\quad\text{for every }\delta\in U,\quad\kappa,\rho\in K.}
\tag{6}
\]

The coefficient of \(t^2\) recovers the already accepted commutativity relation. Equation (6) retains the next term, including the actual three-form on the chosen complement. No physical mixed-jet correction is discarded.

## Polarization on primary blocks

Fix distinct \(i,j,\ell\), and let \(f\) be the restriction of \(\tau\) to their chosen lifts. On \(U_i\otimes U_j\otimes U_\ell\), write \(X_\kappa,Y_\kappa,Z_\kappa\) for the action of \(S_\kappa\) in the first, second, and third tensor factor respectively. All these operators commute.

Polarizing (6) in one vector from each primary block gives

\[
f\circ D_{\kappa,\rho}=0,
\tag{7}
\]

where

\[
D_{\kappa,\rho}
=(Y_\kappa-X_\kappa)(Z_\rho-X_\rho)
-(Y_\rho-X_\rho)(Z_\kappa-X_\kappa).
\tag{8}
\]

For example, its six terms are

\[
Y_\kappa Z_\rho-Y_\rho Z_\kappa
-X_\kappa Z_\rho+X_\rho Z_\kappa
+X_\kappa Y_\rho-X_\rho Y_\kappa,
\]

exactly the six signed terms obtained by placing the three input vectors in the three slots of (6).

On the tensor product, (8) is a scalar plus a nilpotent operator. Its scalar is

\[
d_{\kappa,\rho}
=(\lambda_j-\lambda_i)(\kappa)(\lambda_\ell-\lambda_i)(\rho)
-(\lambda_j-\lambda_i)(\rho)(\lambda_\ell-\lambda_i)(\kappa).
\tag{9}
\]

To justify the nilpotent assertion, each operator on a primary block is its character scalar plus a member of a commuting nilpotent family. Simultaneous triangularization makes every polynomial with zero scalar part strictly upper triangular on the tensor product. Hence \(d_{\kappa,\rho}\ne0\) makes \(D_{\kappa,\rho}\) invertible.

If the three characters are not collinear, the two differences \(\lambda_j-\lambda_i\) and \(\lambda_\ell-\lambda_i\) are linearly independent, so some \(\kappa,\rho\) make (9) nonzero. Equation (7) then forces \(f=0\), proving (1).

The pairing on distinct blocks is intrinsic: changing one lift by \(a\in K\) changes its value by \(\tau(a,v,w)=\omega(S_av,w)\), which is zero for distinct primary blocks by invariance and orthogonality. Changes in two or three lifts vanish by \(K^2=0\).

## Actual exterior product

For \(u\in U_i\), \(v\in U_j\), \(i\ne j\), and every \(a\in K\), orthogonality gives

\[
\operatorname{top}(a\widetilde u\widetilde v)
=\omega(S_au,v)=0.
\]

The image of multiplication by \(B\) is the annihilator of \(K\) under the perfect top-degree pairing. Thus \(\widetilde u\widetilde v\in\operatorname{im}m_B\), proving the existence and uniqueness in (2). If \(w\in U_\ell\) and \(\lambda_\ell\) lies off the line through \(\lambda_i,\lambda_j\), then (1) gives

\[
\omega(z,w)=\operatorname{top}(B\widetilde z\widetilde w)
=\operatorname{top}(\widetilde u\widetilde v\widetilde w)=0.
\]

Nondegeneracy on each primary block proves (3). Finally, replacing \(\widetilde u\) by \(\widetilde u+a\) adds \(a\widetilde v=B S_av\), an element from \(U_j\) after division by \(B\). Replacing \(\widetilde v\) by \(\widetilde v+a\) similarly changes \(z\) by an element of \(U_i\), with the sign supplied by odd degree. This proves the stated lift invariance.

## Scope

The Schur and polarization argument works for contraction by an arbitrary alternating trilinear form whose coefficient point has globally maximal contraction rank. Its exterior content here is the actual product identity (2), in \(\Lambda^{2q}V\), with the restriction (3) on its quotient representative. It does not assert that the linear operator family \(S(K)\) is closed under multiplication, nor that its primary parts are semisimple.

If there is only one character, or if all characters lie on one affine line, the restriction supplies no vanishing of a triple of distinct blocks. Those possibilities cannot be excluded merely by global maximality: the accepted [nilpotent cubic example](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-actual-nilpotent-operator-counterexample.md) has just one character. No numerical estimate for \(\dim K\), no lower bound for \(\dim(L^2+RT)\), and no improvement of the reachable-incidence codimension follows from the present argument alone.
