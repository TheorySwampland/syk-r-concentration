# Global three-plane normal incidence

Date: 2026-10-27. Author: Lacia research team.

Status: an intrinsic three-symbol formulation of the full denominator problem, an exact identification of the rank-normal map with the complete enhanced scalar equation space, and a stronger global incidence criterion. The required uniform numerical lower bound on this normal map remains open.

The unit entry was reread in full. No exterior instance, enumeration, numerical rank calculation, or repeated review is used.

## Intrinsic parameter

Put

\[
p=2m+1,\qquad \dim H=3p+1,
\qquad X=\Lambda^pH,
\qquad Y=\Lambda^{p-1}H,
\]

and write \(b=\dim X\), \(c=\dim Y\). For \(t\in Y\), let

\[
D_t=\omega t\wedge-:X\longrightarrow X^*.
\]

The target identification uses top exterior pairing on \(H\). Each \(D_t\) is alternating. The set of \(\alpha\in Y\) for which \(D_\alpha\) is invertible is nonempty, since it contains \(\alpha=\omega^m\).

Let

\[
\mathcal G\subset\operatorname{Gr}(3,Y)
\]

be the open set of three-symbol spaces containing an invertible denominator. If \(W\in\mathcal G\), choose a basis \((\alpha,a_1,a_2)\) with \(D_\alpha\) invertible and define

\[
A=D_\alpha^{-1}D_{a_1},\qquad
B=D_\alpha^{-1}D_{a_2},\qquad
C=[A,B],\qquad K=\ker C.
\]

The [principal-cycle transport identity](symplectic-triple-pencil-transport.md) proves that

\[
\boxed{\kappa(W)=\operatorname{rank}C}
\tag{1}
\]

is independent of this basis and of the chosen invertible principal denominator inside \(W\). Thus the full parameter is a three-plane in \(Y\); the earlier special slice consists of those three-planes containing \(\omega^m\).

## Actual Koszul block

This intrinsic rank has a direct exterior description. In the chosen frame, form

\[
\mathscr K_W=
\begin{pmatrix}
0&D_{a_2}&-D_{a_1}\\
-D_{a_2}&0&D_\alpha\\
D_{a_1}&-D_\alpha&0
\end{pmatrix}:X^3\longrightarrow(X^*)^3.
\tag{2}
\]

The block matrix is symmetric because its entries \(D_t\) are alternating. Eliminating the two blocks coupled by \(D_\alpha\) gives

\[
\boxed{\operatorname{rank}\mathscr K_W=2b+\kappa(W).}
\tag{3}
\]

Its kernel is the actual degree-\(p\) Koszul syzygy space for the three even multipliers \(\omega\alpha,\omega a_1,\omega a_2\). It always contains

\[
(\alpha\ell,a_1\ell,a_2\ell),\qquad \ell\in H.
\tag{4}
\]

These vectors are independent as \(\ell\) varies. Indeed, if \(\alpha\ell=0\) for nonzero \(\ell\), then \(D_\alpha\) kills the nonzero degree-\(p\) forms divisible by \(\ell\), contradicting invertibility. Therefore

\[
\kappa(W)\le b-\dim H.
\tag{5}
\]

In particular, proving that a generic three-symbol space has maximal possible rank \(b-\dim H\) is exactly the actual syzygy assertion that (4) supplies the whole generic kernel of (2). Equation (3) does not presume this assertion.

## The complete restricted equation space

For a coefficient \(\beta\in K\), write

\[
u=A\beta,\qquad v=B\beta.
\]

The three complete product pencils are

\[
\omega\beta u=0,
\qquad \omega\beta v=0,
\qquad \omega uv=0.
\tag{6}
\]

The first two are the full scalar radical equations and the third is the even-coefficient enhancement. Pairing each exterior-valued equation with every element of \(Y\) gives a linear space of actual quadrics on \(K\). Denote it by

\[
\mathcal Q_W\subset\operatorname{Sym}^2K^*,
\qquad k(W)=\dim\mathcal Q_W,
\]

and let

\[
h(W)=\operatorname{codim}_K V(\mathcal Q_W).
\tag{7}
\]

The transport theorem identifies these spaces by linear congruence when the principal denominator is changed inside \(W\). In particular, \(k(W)\) and \(h(W)\) are intrinsic. All forms descend through the forced coefficient subspace \(\alpha H\), but their height in \(K\) is unchanged by taking that quotient.

## Exact normal-map identity

There is a canonical rank-normal map at \(W\), represented in the selected frame by

\[
\mathcal N_W:T_W\mathcal G
=\operatorname{Hom}(W,Y/W)
\longrightarrow\operatorname{Sym}^2K^*.
\]

It differentiates the symmetric commutator form and restricts the result to its kernel. A change of frame changes this map only by a nonzero scalar and a congruence on \(K\), so its rank is well defined.

**Normal-map theorem.** Its image is exactly the complete actual equation space:

\[
\boxed{\operatorname{im}\mathcal N_W=\mathcal Q_W.}
\tag{8}
\]

**Proof.** Normalize the chosen denominator so that its operator is \(I\), and put \(T=D_\alpha^{-1}D_t\). Variations of the three frame vectors give the following operators, up to signs that do not change their span:

\[
\begin{array}{c|c}
\text{varied frame vector}&\text{variation on the old kernel}\\ \hline
a_1&[T,B]\vert_K\\
a_2&[A,T]\vert_K\\
\alpha&-(ATB-BTA)\vert_K.
\end{array}
\tag{9}
\]

Using the alternating form \(D_\alpha\), their scalar quadratic forms are respectively the pencils obtained by testing \(\omega\beta v\), \(\omega\beta u\), and \(\omega uv\) against \(t\). As \(t\) varies through all of \(Y\), they give precisely (6).

Variations inside the frame space \(W\) have zero restriction to \(K\). This follows either from exact principal transport or directly from the commutator identities for \(I,A,B\). Therefore (9) factors through \(\operatorname{Hom}(W,Y/W)\), and its image remains the full space in (6). This proves (8). \(\square\)

## Rank-stratum codimension

Let \(\mathcal A\subset\mathcal G\) be a smooth locally closed stratum on which \(\kappa(W)=\kappa\) is constant. A tangent variation inside this stratum has zero bilinear restriction to the kernel of the symmetric matrix: differentiate local kernel sections of the constant-rank family. Hence

\[
T_W\mathcal A\subseteq\ker\mathcal N_W.
\]

If \(k(W)=k\) on the stratum, then

\[
\boxed{
\dim\mathcal A\le3c-9-k.
}
\tag{10}
\]

There is also a pointwise version. At a point of rank exactly \(\kappa\), eliminate a nondegenerate \(\kappa\)-dimensional block of the symmetric matrix. The local equations for rank at most \(\kappa\) are the entries of its Schur complement on the old kernel. Their linearization is precisely \(\mathcal N_W\). Hence the Zariski tangent codimension of this determinantal locus is \(k(W)\), and its local codimension is at least \(k(W)\). This does not require the rank locus itself to be smooth.

The scalar equation space therefore has two separate geometric effects. Its common-zero height cuts the coefficient fiber, and its span dimension bounds the dimension of the commutator-rank parameter stratum. This does not add heights of different equation systems or assume independent matrices; both statements follow from the same actual normal map (8).

## Full endpoint incidence

Consider the full quadratic-factor family

\[
\eta_{\alpha,\beta}=\omega(\beta+z\alpha),
\qquad (\alpha,\beta)\in Y\oplus X,
\]

and let \(d\) be its generic endpoint corank. Work on the open set where \(D_\alpha\) is invertible and the full endpoint rank is maximal. The kernel graph identifies the radical with a \(d\)-dimensional symbol space containing \(\alpha\).

If \(d\ge3\), every two-plane in its quotient by \(\mathbb C\alpha\) determines a three-symbol space \(W\), and maximal-rank differentiation gives all the actual conditions

\[
\beta\in K_W,
\qquad \beta\in V(\mathcal Q_W).
\]

The resulting incidence dominates the full coefficient space and has dimension at least

\[
b+c+\dim\operatorname{Gr}(2,d-1)
=b+c+2d-6.
\tag{11}
\]

Now stratify \(\mathcal G\) into smooth constructible pieces \(\mathcal A_\nu\) on which the rank, equation-space dimension, and coefficient height are constant, and write them as \(\kappa_\nu,k_\nu,h_\nu\). Such a finite refinement may be taken by the usual rank and fiber-dimension stratifications.

Over a three-symbol space, choosing an actual invertible principal vector \(\alpha\in W\) costs three affine dimensions. The coefficient fiber has dimension

\[
b-\kappa_\nu-h_\nu.
\]

Thus, with \(t_\nu=\dim\mathcal A_\nu\), equations (10)–(11) imply

\[
\begin{aligned}
2d-6
&\le\max_\nu(t_\nu+3-c-\kappa_\nu-h_\nu)\\
&\le\max_\nu(2c-6-\kappa_\nu-k_\nu-h_\nu).
\end{aligned}
\tag{12}
\]

Consequently a sufficient global condition is

\[
\boxed{
\kappa(W)+k(W)+h(W)\ge2c-6
\quad\text{on every remaining stratum}
\quad\Longrightarrow\quad d\le3.
}
\tag{13}
\]

One may replace \(h(W)\) by a proved lower bound. For example, if the minimum nonzero symmetric rank in the complete actual space \(\mathcal Q_W\) is \(r(W)\), then

\[
h(W)\ge\min\{k(W),\lceil r(W)/2\rceil\}
\]

by the quadric-height lemma. This remains a statement about one complete restricted equation space.

## Higher-symbol rank stratum

The [nested higher-symbol theorem](symplectic-nested-high-symbol-product-height.md) supplies a concrete application of the parameter estimate, beyond a plane with a quadratic direction. For

\[
W_0=\operatorname{span}(\omega^m,
Z_I\omega^{m-r},Z_Iz_0\omega^{m-r-1}),
\qquad 2\le r<m,
\]

put \(n=6m+2-2r\), and let

\[
G_{m,r}=\left\lceil\min\left\{
\dim P^p(\mathbb C^n),
\frac{2\,\dim P^{p-1}(\mathbb C^n)\binom n{2m-2r+1}}
{\dim P^{p-1}(\mathbb C^n)+\binom n{2m-2r+1}}
\right\}\right\rceil.
\]

That theorem proves actual product height at least \(G_{m,r}\) on the commutator kernel, and gives

\[
\kappa_0=2\left[\binom n{p-2}-\binom n{p-2r-2}\right].
\]

The complete equation space contains that product subsystem, so

\[
h(W_0)\ge G_{m,r},\qquad k(W_0)\ge G_{m,r}.
\]

By the pointwise normal-map statement, the actual global rank locus satisfies

\[
\boxed{
\operatorname{codim}_{W_0}
\{W\in\mathcal G:\kappa(W)\le\kappa_0\}
\ge G_{m,r}.
}
\tag{14}
\]

Thus the retained product equations give both coefficient height and a genuine local parameter-codimension bound on this higher-symbol family. The bound is exponential when \(r=\lfloor m/2\rfloor\), and cubic when \(r=m-1\). The quotient plane has no direction in \(Y_{r-1}\).

This is a local estimate at the stated nested family. It does not bound the dimension of every other component of the same global rank locus. The family remains covered by the paired-symbol exclusion, so (14) is not a global completion of (13).

## Remaining estimate

The special power denominator need not be generic among all even coefficients. The three-plane formulation avoids treating it as such. It makes the denominator, the two radical symbols, and all three product pencils part of one intrinsic parameter and one normal map.

The proved contribution is the extra term \(k(W)\) in (12), obtained from actual rank-stratum codimension. A universal lower bound for \(\kappa+k+h\), or a separate description of the strata where it is small, is not established. At a point where the commutator rank is locally maximal on all of \(\mathcal G\), the normal map and its equation space are zero; those strata must instead be controlled by their commutator rank itself.

Neither (3) nor (8) proves generic Koszul exactness or bounded endpoint corank. They identify two concrete remaining targets: the generic syzygy kernel of (2), and the rank-normal image on its deficient strata.
