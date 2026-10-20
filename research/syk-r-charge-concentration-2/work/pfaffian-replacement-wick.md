# Pfaffian replacement and Wick decomposition

Date: 2026-10-20. Author: Lacia research team.

Status: complete direct derivation, not independently reviewed. The unit's `ENTRY.md` was read in full. The construction below has an exact block decomposition, but also a permanent kernel which excludes it from the current nonic small-corank target. No new RC parameter is established.

## Family

Let \(q\) be odd, let \(p\ge q\), and write

\[
V=A\oplus B,\qquad \dim A=q,\quad \dim B=2p.
\]

Choose an oriented basis \(a_1,\ldots,a_q\) of \(A\), arbitrary actual two-forms
\(\beta_{ij}\in\Lambda^2B\) for \(i<j\), and extend them by
\(\beta_{ji}=-\beta_{ij}\), \(\beta_{ii}=0\). Put

\[
D=\sum_{i<j}\beta_{ij}\,\iota_{a_j^*}\iota_{a_i^*},
\qquad
C=\exp(D)\operatorname{vol}_A
  =\sum_{r=0}^{(q-1)/2}C_r,
\qquad
C_r=\frac{D^r}{r!}\operatorname{vol}_A.
\tag{1}
\]

The operator \(D\) lowers \(A\)-degree by two and raises \(B\)-degree by two. Thus it preserves total exterior degree, is nilpotent, and (1) is an actual homogeneous \(q\)-form. The component \(C_r\) has bidegree \((q-2r,2r)\). Its coefficients are the appropriate Pfaffians of the same matrix \(\beta\).

This is not a fixed-auxiliary quadratic fermionic Gaussian of the earlier [linear-factor theorem](../../syk-r-charge-concentration/msg/gaussian-pfaffian-factor-reduction.md). Its formal auxiliary exponent contains two auxiliary variables and a physical two-form, hence has total degree four. Nor is (1) in general the even part of a single full shear, which is treated separately in [sheared volume rank](sheared-volume-rank.md).

## Exact Wick block

Use the top-wedge pairing of actual multiplication by \(C\) on \(\Lambda^pV\):

\[
\mathcal B_C(x,y)=\operatorname{top}_V(Cxy).
\]

Its rank equals the rank of \(C:\Lambda^pV\to\Lambda^{p+q}V\), since \(\dim V=2p+q\). Define the invertible degree-preserving operator

\[
W=\exp(-D):\Lambda^pV\longrightarrow\Lambda^pV.
\tag{2}
\]

Then the congruent form \((x,y)\mapsto\mathcal B_C(Wx,Wy)\) is block diagonal for the decomposition

\[
\Lambda^pV=\bigoplus_{s=0}^{q}
 \Lambda^sA\otimes\Lambda^{p-s}B.
\tag{3}
\]

For sorted \(s\)-subsets \(I,J\subset[q]\), and
\(u,v\in\Lambda^{p-s}B\), its \(s\)-block is

\[
\boxed{
\mathcal B_C\!\left(W(a_Iu),W(a_Jv)\right)
 =
(-1)^{(p-s)s+s(s-1)/2}
\operatorname{top}_B\!
 \left(\det(\beta_{ij})_{i\in I,j\in J}\,uv\right).
}
\tag{4}
\]

Changing the convention for the total volume can multiply every block by one common sign. The displayed sign uses \(A\) before \(B\) and the product \(Cxy\). Blocks of different \(s\) pair to zero.

In particular, if \(M_s(\beta)\) denotes the actual form on
\(\Lambda^sA\otimes\Lambda^{p-s}B\) whose entries are the determinant forms in (4), then

\[
\boxed{
\operatorname{rank}(C:\Lambda^pV\to\Lambda^{p+q}V)
=\sum_{s=0}^{q}\operatorname{rank}M_s(\beta).
}
\tag{5}
\]

This retains all products and relations among the original two-form coefficients. It does not replace the blocks by independent matrices.

To prove the formula, first work over a commutative coefficient ring containing the even elements \(\beta_{ij}\). Define the fermionic expectation on \(\Lambda A\) by

\[
E_\beta(a_I)=
\begin{cases}
\operatorname{Pf}(\beta_I),& |I|\text{ even},\\
0,& |I|\text{ odd}.
\end{cases}
\]

Expansion of (1) gives
\(\operatorname{top}_A(Cf)=E_\beta(f)\). The finite Wick identity is

\[
E_\beta\!\left((Wa_I)(Wa_J)\right)
=
\begin{cases}
(-1)^{s(s-1)/2}\det(\beta_{ij})_{i\in I,j\in J},
  & |I|=|J|=s,\\
0,& |I|\ne|J|.
\end{cases}
\tag{6}
\]

Here is a direct combinatorial proof. Expanding \(W=\exp(-D)\) sums partial pairings internal to each argument with the sign \((-1)^{\text{number of pairs}}\), together with their exterior reordering signs. Applying \(E_\beta\) completes the pairing. For a fixed complete pairing containing \(h>0\) internal pairs, summing over which internal pairs were already selected by the two copies of \(W\) gives \((1-1)^h=0\). Thus only pairings joining every index of \(I\) to an index of \(J\) remain. They require equal cardinalities. The sum of their exterior signs is the determinant, with the common ordering sign \((-1)^{s(s-1)/2}\). This proof also allows repeated labels between \(I\) and \(J\); these are separate positions in the two arguments, and \(\beta_{ii}=0\).

For \(a_Iu\) and \(a_Jv\), every term of \(Wa_J\) has \(A\)-degree congruent to \(|J|\) modulo two. Moving \(u\) past that term therefore contributes the fixed sign \((-1)^{(p-|I|)|J|}\). Equation (6) now gives (4), including the zero cross blocks. Since \(W\) is invertible, it also proves (5).

The \(s=0\) block is the nonsingular top pairing on \(\Lambda^pB\), exactly the first monomial pivot in the [second-order matching calculation](second-order-colored-matching.md). Formula (4) completes its Schur elimination simultaneously for this family. For odd \(q\), the \(s=q\) block vanishes because \(\det\beta=0\) for an odd skew-symmetric matrix over a commutative ring.

## Mutual annihilation of the layer

The layers in (1) satisfy the stronger universal identities

\[
\boxed{C_rC_t=0\qquad
0\le r,t\le(q-1)/2.}
\tag{7}
\]

These identities are not a consequence of the individual odd squares alone.

For a proof, replace the \(\beta_{ij}\) temporarily by independent commuting variables \(z_{ij}\), and work over the fraction field of their polynomial ring. The generic odd skew matrix has rank \(q-1\). A linear change of basis of \(A\) therefore puts its contraction bivector into a form supported on \(q-1\) basis directions. The one unused basis vector remains a factor of every
\(D^r\operatorname{vol}_A\). Hence all products in (7) vanish over that field.

Each coefficient of such a product is a polynomial in the \(z_{ij}\), so its vanishing over the fraction field proves the polynomial identity. Substitution \(z_{ij}\mapsto\beta_{ij}\) into the commutative even subalgebra of \(\Lambda B\) proves (7) for arbitrary actual two-forms. No inverse of a nilpotent exterior coefficient is used.

It follows that every layer separately supplies cycles:

\[
C_r\Lambda^{p-q}B\subset
\ker(C:\Lambda^pV\to\Lambda^{p+q}V).
\tag{8}
\]

Their \(A\)-degrees are distinct, so these subspaces form a direct sum.

## Permanent raw-kernel bound

For every member of the family (1),

\[
\boxed{
\dim\ker(C:\Lambda^pV\to\Lambda^{p+q}V)
\ge
\frac{q+1}{2}\binom{2p}{p-q}.
}
\tag{9}
\]

First prove this on a dense parameter open. For each \(r\), the map

\[
C_r:\Lambda^{p-q}B\longrightarrow
\Lambda^{q-2r}A\otimes\Lambda^{p-q+2r}B
\tag{10}
\]

is injective on a nonempty open. To see that all these opens are nonempty simultaneously, choose
\(\beta_{ij}=h_{ij}\omega\), where \(h\) is a scalar skew matrix of rank \(q-1\) and \(\omega\) is a nondegenerate two-form on \(B\). Then
\[
C_r=\eta_r\omega^r
\]
for a nonzero \(\eta_r\in\Lambda^{q-2r}A\). Symplectic Lefschetz multiplication by \(\omega^r\) is injective on \(\Lambda^{p-q}B\), because
\[
(p-q)+r\le p.
\]
Thus (10) is injective for every \(r\) at this one specialization.

On the resulting dense open, (8) and the distinct \(A\)-degrees give exactly the lower bound in (9). Kernel dimension is upper semicontinuous in the two-form parameters, so the same lower bound holds at every specialization. Equivalently, all minors exceeding the allowed rank vanish on a dense open of the irreducible parameter space, hence vanish identically.

At the present nonic matrix \(q=9,p=11,n=31\), (9) gives

\[
\dim\ker C\ge5\binom{22}{2}=1155.
\tag{11}
\]

The sought raw-kernel bound is \(919=465+454\), retaining the \(465\)-dimensional incoming space. Therefore arbitrary two-form Pfaffian completions (1) cannot provide that witness. This excludes the full completion, not only separable or low-rank choices of \(\beta\).

At \(q=11,p=12,n=35\), the same argument gives only
\[
\dim\ker C\ge6\binom{24}{1}=144,
\]
which does not exclude the raw target \(595\). No estimate sufficient for that target follows from (5) here.

## First perturbation barrier

The mutual-annihilation identity also constrains deformations outside the Pfaffian family. Put \(t=p-q\), and let

\[
K=\sum_{r=0}^{(q-1)/2} C_r\Lambda^tB
\subset\ker B_C.
\]

For every actual \(q\)-form perturbation \(H\), the first perturbing bilinear form vanishes on \(K\times K\):

\[
B_H(C_ru,C_tv)
=\operatorname{top}(C_ru\,H\,C_tv)=0.
\tag{12}
\]

Indeed, reordering the factors exposes \(C_rC_t=0\). This applies to arbitrary \(H\), not only to another Gaussian replacement tensor.

Thus a direct restriction of the first perturbation cannot remove the displayed forced block. It can still couple \(K\) to other directions in the old radical. After eliminating a nondegenerate complement \(F\) of the old radical, the leading quadratic correction on \(K\) is the actual expression

\[
-B_H(K,F)(B_C|_F)^{-1}B_H(F,K).
\tag{13}
\]

Couplings to the remaining radical must also be retained. Neither (12) nor (13) asserts that \(K\) remains a kernel under perturbation; they identify why a first-order rank addition on \(K\) alone is invalid.

## Scope

The Wick decomposition is an exact rank reduction for a structured coefficient family and provides a complete treatment of its colliding Schur returns. The mutual-annihilation identity imposes an additional permanent kernel and eliminates this family at the current nonic target.

The obstruction concerns the Pfaffian relations among the replacement layers. Independent higher replacement tensors need not obey (7). Breaking those relations, or establishing usable ranks for the determinant-form blocks at a different target, remains outside the result.
