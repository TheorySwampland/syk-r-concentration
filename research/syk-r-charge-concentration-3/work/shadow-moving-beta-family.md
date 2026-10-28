# Moving equality flags with a pencil of beta supports

Date: 2026-10-28. Status: the bilinear family below is an exact exterior equality model. It is not an actual pencil-kernel or Cartan-survivor construction.

The full equality theorem in [shadow-space-equality.md](shadow-space-equality.md) determines a flag for each coefficient-dependent critical subspace. It does not make those flags constant as the coefficient varies. The following family shows a specific additional possibility that a subsequent actual response classification must retain.

## A bilinear decomposable family

Fix a \(p\)-plane \(R\subset W^*\), a nonzero volume \(\nu\in\Lambda^pR\), and independent vectors \(h_1,h_2\) modulo \(R\). Let

$$
K=\Lambda^{p-1}R\oplus\mathbf k^2,
\qquad k=(\gamma,c_1,c_2),
$$

and define

$$
\boxed{
\lambda_1(k)=h_1\wedge\gamma+c_1\nu,\qquad
\lambda_2(k)=h_2\wedge\gamma+c_2\nu.}
\tag{1}
$$

Both maps are linear in \(k\). Every combination

$$
s\lambda_1(k)+t\lambda_2(k)
=(sh_1+th_2)\wedge\gamma+(sc_1+tc_2)\nu
\tag{2}
$$

is decomposable or zero. If \(\gamma\ne0\), it is a top-minus-one form on the \(p\)-space \(R\), hence decomposable; it divides \(\nu\), so (2) retains its common \((p-1)\)-factor. If \(\gamma=0\), the assertion is immediate.

For generic \(k\), the two forms in (1) are independent and their supports intersect in the \((p-1)\)-plane supporting \(\gamma\). Consequently

$$
L(k)=\operatorname{span}\{\lambda_1(k),\lambda_2(k)\}
$$

has the minimal shadow

$$
\boxed{\dim\partial L(k)=2p-1.}
\tag{3}
$$

The equality flag varies with \(k\).

## Neither a fixed alpha space nor a fixed beta space

Each row in (1) has the full beta image

$$
\operatorname{im}\lambda_i=\Lambda^p(R+\mathbf k h_i),
\qquad\dim\operatorname{im}\lambda_i=p+1.
$$

These two beta supports are different. Their total support has dimension \(p+2\), so their combined image is not contained in a fixed beta space on a \((p+1)\)-plane.

Nor is their total image alpha. A full beta space has no common positive-degree factor: the intersection of the supports of all its nonzero forms is zero. In particular the family is not of the fixed-factor form

$$
\rho_{p-2}\wedge a_i\wedge b(k)
$$

with one nonzero \((p-2)\)-form \(\rho_{p-2}\).

For each fixed \([s:t]\), however, (2) has a beta support

$$
R+\mathbf k(sh_1+th_2).
$$

Thus this is genuinely a pencil of beta supports. It cannot be removed from a bilinear Grassmannian classification by assuming that the two rows share one beta support.

## The ineffective critical direction can also be retained

In the actual range \(p=2s\ge4\), choose \(R\) isotropic for the dual symplectic form. Every space \(R+\mathbf k(sh_1+th_2)\) then has restricted symplectic rank at most two. Therefore

$$
\omega^s|_{R+\mathbf k(sh_1+th_2)}=0
$$

and every form in (1)--(2) annihilates the actual critical relation \(D=\omega^s\).

Thus the \(D\)-annihilation condition alone does not eliminate this moving equality family. The additional actual conditions involving both first-layer coefficients, the joint source lifts, the constant first obstruction, and the Cartan equation remain necessary.

No choice satisfying all those actual conditions is constructed here. The contribution is the explicit bilinear exterior family and the resulting distinction between pointwise equality classification and classification of a whole coefficient-dependent response.
