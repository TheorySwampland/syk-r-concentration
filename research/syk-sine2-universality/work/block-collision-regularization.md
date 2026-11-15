# Virtual rank at an actual block-code collision

Date: 2026-11-15. The entry was reread in full. Status: the virtual-rank hypothesis from the previous double-collision theorem is now verified for actual Golay/Reed–Muller block sums. Every isolated double resonance of globally simple local blocks with a nonzero quartic transition has bounded local mean spectral density, including real-rank-one even–even transitions. The conclusion is local in the full coefficient space. Rank-zero transitions, higher global multiplicities, and local blocks that themselves have multiple zeros are not all covered.

## Result

Let

\[
\psi=\bigotimes_{j=1}^{a+b}\psi_j\otimes\psi_{\mathrm{pair}},
\qquad N=24a+32b+2,
\]

be a prescribed-sign product stabilizer state of
\(G_{24}^{\oplus a}\oplus\mathrm{RM}(2,5)^{\oplus b}\oplus\{00,11\}\).
Write an actual Hamiltonian in its complete real quartic annihilator as

\[
H_0=\sum_{j=1}^{a+b}h_j,
\qquad h_j\psi_j=0.
\tag{1}
\]

The block decomposition in (1) follows from the complete annihilator calculation in [real-form rank](quotient-moment-identity.md); it is not an additional restriction of the allowed perturbation space.

Assume every \(h_j\) has a unique zero on its full block spinor space. Nonzero block weights can be absorbed into \(h_j\). Suppose the global zero space has dimension two,

\[
\ker H_0=\operatorname{span}_{\mathbb C}\{\psi,\phi\},
\qquad \langle\psi,\phi\rangle=0.
\tag{2}
\]

If at least one actual quartic direction has a nonzero transition,

\[
\langle\psi,A\phi\rangle\neq0
\quad\text{for some }A\in\mathcal V_4,
\tag{3}
\]

then a full coefficient neighborhood \(\mathcal U\) of \(H_0\) contributes bounded mean spectral density uniformly near zero. For every bounded nonnegative density supported compactly inside a sufficiently small such neighborhood,

\[
\int_{\mathcal U}
\operatorname{Tr}\mathbf1_{[E-t,E+t]}(H(J))\,f(J)\,dJ
\le C t
\tag{4}
\]

for nearby \(E\) and sufficiently small \(t>0\). Constants are local; no uniformity in \(N\) or near a larger collision is asserted.

The main new estimate is on the genuine virtual form. Let \(P\) be the projection onto (2), \(Q=I-P\), and

\[
R=(QH_0Q|_{Q\mathcal H_+})^{-1}.
\]

There is a real space of actual quartics satisfying \(PBP=0\) on which

\[
G(B,C)=\operatorname{Re}\langle QB\psi,R\,QC\psi\rangle
\tag{5}
\]

has rank at least

\[
\boxed{5495a+2263b-2.}
\tag{6}
\]

Thus the two nondegenerate virtual directions required by [rank-one virtual regularization](rank-one-virtual-regularization.md) always exist here. This avoids assuming any nondegeneracy of the smaller odd–odd \(V_1\otimes V_1\) inverse compression considered in that note.

## A reducing single-block space avoids the other zero

For each block \(j\), fix all other blocks in their prescribed zero states, allow block \(j\) to vary, and choose the final-pair parity to preserve total positive parity. This gives a reducing subspace \(\mathcal S_j\) containing \(\psi\). On it,

\[
H_0|_{\mathcal S_j}=h_j
\]

under the parity-constrained identification. The hypothesis on the local zero therefore implies

\[
\ker(H_0|_{\mathcal S_j})=\mathbb C\psi.
\tag{7}
\]

Put \(\mathcal E_j=\mathcal S_j\cap\psi^\perp\). The spaces \(\mathcal E_j\) are mutually orthogonal, reducing, and contain no zero vector of \(H_0\). Every global zero orthogonal to \(\psi\), including \(\phi\), is consequently orthogonal to every \(\mathcal E_j\). Indeed, the projection of a global zero onto a reducing \(\mathcal S_j\) is a zero of its restriction, hence a multiple of \(\psi\).

It follows that the global inverse \(R\) preserves each \(\mathcal E_j\) and agrees there with the ordinary local inverse of \(h_j\). A closing global product gap does not affect these selected inverses.

## Reuse of the exact real-form rank

Take the following real coefficient directions, already used in [real-form rank](quotient-moment-identity.md):

* For every block, all quartics supported inside that block.
* For each Golay block, also quartics supported on three of its indices and one of the final-pair indices.

Call their real span \(\mathcal L\). Every selected error vector \(B\psi\) lies in a sum of the \(\mathcal E_j\), so

\[
PB\psi=0,
\qquad B\in\mathcal L.
\tag{8}
\]

The first component vanishes by quartic flatness; the other kernel components vanish by (7).

For completeness, the exact input from the prior note is as follows. The Majoranas on a \(24\)- or \(32\)-Majorana block admit a common real form. The block-state quartic errors are real and lie in its prescribed parity sector. Their real dimensions are respectively \(1771\) and \(17515\). The complementary real parity spaces have dimensions \(2047\) and \(32767\). Restricting a nondegenerate symmetric form on an \(L\)-dimensional real space to an \(r\)-dimensional subspace has rank at least \(2r-L\). Therefore the same-parity virtual ranks are at least

\[
1495\quad\text{and}\quad2263.
\]

For a Golay block, the two choices of final-pair index supply both real phases of the \(2024\) triple-error syndrome directions. They span a real \(4048\)-dimensional subspace of an invertible opposite-parity space of real dimension \(4096\), contributing another \(4000\) ranks. The inverse preserves local parity, so these ranks add to \(5495\).

These are the unchanged rank calculations from the previous note; no code enumeration or certificate was rerun. Their proofs need only invertibility on the indicated local complements, which holds by (7), and do not need global simplicity. Different blocks have orthogonal error images in invariant spaces, so their forms have zero cross terms. Consequently

\[
\operatorname{rank}_{\mathbb R}(G|_{\mathcal L})
\ge R_0:=5495a+2263b.
\tag{9}
\]

## Vanishing compression costs at most two ranks

Equation (8) already kills the \(\psi\)-row and \(\psi\)-column of \(PBP\). At a double zero the only remaining entry is the real scalar

\[
\ell(B)=\langle\phi,B\phi\rangle.
\]

Thus

\[
\mathcal L_0=\{B\in\mathcal L:\ell(B)=0\}
\]

has codimension at most one and satisfies \(PBP=0\) for every \(B\in\mathcal L_0\).

A real symmetric form loses at most two ranks upon restriction to a codimension-one subspace. In coordinates adapted to that subspace, the difference between the full matrix and its restricted matrix extended by zero is supported in one row and one column, hence has rank at most two. Applied to (9), this proves (6).

Since \(R_0-2\ge2\), the restricted real symmetric form has a nondegenerate two-dimensional subspace. Choose its basis as actual quartic combinations \(B_1,B_2\in\mathcal L_0\). They satisfy exactly

\[
PB_iP=0,
\qquad
\det\bigl(\operatorname{Re}\langle QB_i\psi,RQB_j\psi\rangle\bigr)_{i,j=1}^2\neq0.
\tag{10}
\]

No sign condition on this form has been used.

## The independent partner-diagonal direction

The commuting local Hamiltonians have a tensor-product eigenbasis. Because their individual zeros are unique and the global kernel has dimension two, its second zero line can be represented by one product of local eigenvectors, with local energies \(e_j\) satisfying

\[
\sum_j e_j=0.
\]

At least two \(e_j\) are nonzero. Otherwise either the product is \(\psi\), or its total energy is nonzero. If a participating nonzero local eigenspace had dimension greater than one, tensoring its independent vectors with the other factors would produce more than one additional global zero; hence the double-zero hypothesis also removes that ambiguity.

Choose any \(j\) with \(e_j\neq0\). The actual quartic direction \(h_j\) obeys

\[
\langle\psi,h_j\phi\rangle=0,
\qquad
\langle\phi,h_j\phi\rangle=e_j\neq0.
\tag{11}
\]

It supplies a partner-diagonal direction independent of every nonzero transition direction.

The real rank of the transition map in (3) is either one or two. In rank two, [double-zero regularization](multiple-zero-regularization.md) proves (4) directly. In rank one, change the phase of \(\phi\) to make all transitions real. Equations (3) and (11) give the independent real transition and diagonal coordinates, while (10) supplies the two virtual directions. All hypotheses of [rank-one virtual regularization](rank-one-virtual-regularization.md) now hold. Its determinant degeneration to \(x^2+suv\) and pushforward argument prove (4).

The proof applies to arbitrary sufficiently small perturbations in the full real quartic coefficient space. Nearby Hamiltonians and eigenvectors need not preserve the product state, the stabilizers, or the block decomposition.

## The even–even case

Suppose the additional zero excites exactly two blocks, and each excited local vector has the same block parity as its prescribed zero. A quartic transition must use the grade-\(2+2\) channel. In the common real block representation all such transitions have one real phase.

If that channel is nonzero, the transition rank is one, and (6) verifies the previously missing virtual hypothesis. In particular the conclusion holds for two Reed–Muller blocks without a Golay block, as well as for Golay-containing products.

The virtual directions need not be the grade-\(1+1+2\) directions entering the odd–odd sector. They may instead come from the much larger one-block error spaces. Hence no assertion about the rank of the odd–odd \(V_1\otimes V_1\) compression is required.

## What survives at a higher collision

The virtual-rank calculation itself extends when the global kernel has dimension \(m\ge2\), while every local block still has a unique zero. Put
\(\mathcal K_1=\ker H_0\cap\psi^\perp\).
Equation (8) still holds. Killing the remaining compression now means imposing

\[
\Pi_1B\Pi_1=0,
\qquad \Pi_1:\mathcal H_+\to\mathcal K_1.
\]

This is at most \((m-1)^2\) real linear conditions. Restriction to a codimension-\(c\) subspace loses at most \(2c\) ranks, giving the exact bound

\[
\operatorname{rank}G\big|_{\{B\in\mathcal L:PBP=0\}}
\ge R_0-2(m-1)^2.
\tag{12}
\]

When its right side is positive, (12) supplies actual virtual channels even if the first-order kernel compression is highly deficient. It is not, by itself, a higher-collision density theorem. In particular it does not make the missing \((m^2-1)\)-dimensional first-order map in [higher-cluster regularization](higher-cluster-regularization.md) surjective.

An unweighted determinant estimate cannot be extrapolated from the two-level argument to arbitrary \(m\). The actual large-kernel obstruction in [full density criterion](full-density-criterion.md) shows why determinant multiplicity must be separated from the additive spectral weights.

## Remaining scope and provenance

The isolated-double theorem does not cover a zero transition map, even though the same large virtual-rank estimate still holds. The symbol \(x^2+suv\) used in the existing theorem needs an independent first-order transition coordinate \(x\). A new spectral-weight argument would be needed to exploit the virtual form alone.

It also does not claim that every local-block choice has an isolated double resonance, or that every possible product resonance has a nonzero quartic transition. Local blocks with additional zeros can put extra kernel vectors inside the selected slices and invalidate (7). Arbitrary quartic-flat states outside the stated product-code family remain outside this argument.

The new work is the reducing-slice argument at a global collision, the vanishing-compression rank cost, and their application to the existing local density theorem. The real-form tangent ranks and block-annihilator classification are reused from [real-form rank](quotient-moment-identity.md). The local analytic regularization is reused from the two linked collision notes. No new numerical computation, old certificate replay, or literature search was needed. All new conclusions are research derivations pending any separately commissioned independent review; general finiteness of \(c_N\) remains unresolved.
