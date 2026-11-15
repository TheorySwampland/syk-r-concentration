# A protected family of critical zero states

Research date: 2026-11-15. Status: the conditional local-integrability theorem below is proved as a research derivation, pending independent review. It applies to explicitly constructed quartic-flat states at every sufficiently large target \(N\). It does not prove that any Hamiltonian in their annihilator has a simple zero, does not treat all critical states, and does not establish general finiteness of \(c_N\).

## Result

For every \(N=8k+2\) with \(k\ge9\), there is an explicit positive-parity pure state \(\psi_N\) such that

\[
\langle\psi_N,Q_A\psi_N\rangle=0
\qquad (|A|=4),
\tag{1}
\]

with the following property:

**If a full quartic Hamiltonian \(H(J^0)\) has \(\psi_N\) as a simple zero eigenvector, then the corresponding eigenvalue branch has real Hessian rank at least \(4000\) in the full coefficient space.**

Consequently there is a coefficient neighborhood of \(J^0\) whose contribution to the mean spectral mass in \([-t,t]\) is \(O(t)\). Such a simple zero cannot itself produce the central-density divergence under investigation.

The mechanism is not a dimension estimate in the full exponentially large Hilbert space. The complete quartic annihilator of these states splits into independent even block Hamiltonians. A fixed \(26\)-Majorana invariant slice then retains the useful Hessian rank bound, regardless of the number or size of the remaining blocks.

## Code block

The extended binary Golay code \(G_{24}\) used and checked in [density geometry](density-geometry.md) is an even self-dual \([24,12,8]\) code. Its exact construction and weight enumerator are already recorded there and in [golay-quartic-flat.py](golay-quartic-flat.py).

We also use a self-contained length-\(32\) construction. Let \(R_{32}\) be the evaluation vectors on \(\mathbb F_2^5\) of all multilinear Boolean polynomials of degree at most two. There are \(1+5+10=16\) independent monomial functions, so the code has dimension \(16\).

For two such polynomials \(f,g\), their product, reduced using \(x_i^2=x_i\), has degree at most four. The sum over \(\mathbb F_2^5\) of each monomial of degree below five is even. Thus the mod-two inner product of their evaluation vectors is zero. Dimension \(16\) now makes the code self-dual.

A nonzero multilinear polynomial of degree at most \(r\) on \(\mathbb F_2^m\) has at least \(2^{m-r}\) nonzero values. This follows by induction from \(p(x',x_m)=p_0(x')+x_mp_1(x')\): if \(p_1=0\), its weight doubles; if \(p_1\ne0\), each point where \(p_1=1\) contributes exactly one nonzero value among the two choices of \(x_m\). Hence \(R_{32}\) has minimum weight at least eight. It contains the all-ones word, represented by the constant polynomial. In particular it is an even self-dual \([32,16,8]\) code.

For \(k\ge9\), write

\[
k=3+3a+4b,\qquad a,b\ge0.
\tag{2}
\]

Every integer \(k-3\ge6\) has this form: choose \(b\in\{0,1,2\}\) with \(b\equiv k-3\pmod3\) and set \(a=(k-3-4b)/3\). Define

\[
C_N=G_{24}^{\oplus(a+1)}
\oplus R_{32}^{\oplus b}
\oplus\{00,11\}.
\tag{3}
\]

The length is \(24(a+1)+32b+2=8k+2\). The code is even and self-dual of dimension \(N/2\), contains the all-ones word, and has no word of weight four. All code blocks except the final pair have minimum weight at least eight.

Associate commuting Hermitian Majorana stabilizers to independent generators of each block code. Their joint eigenspaces have dimension one. Choose their eigenvalue signs so that every block state, including the final pair, has positive parity. In the fermionic tensor factorization, the resulting state is

\[
\psi_N=\bigotimes_{\beta}\psi_\beta\otimes\psi_{\mathrm{pair}},
\tag{4}
\]

where \(\beta\) ranges over the \(24\)- and \(32\)-Majorana blocks. The absence of a weight-four codeword proves (1), by the same anticommuting-stabilizer argument as in the earlier geometry note.

## Full quartic annihilator

The real coefficient condition matters. For two quartic supports \(A,B\),

\[
\langle Q_A\psi_N,Q_B\psi_N\rangle
=\langle\psi_N,Q_AQ_B\psi_N\rangle
\]

can be nonzero only if the symmetric difference \(A\triangle B\) is a codeword. Its possible weights are \(0,2,4,6,8\). For the code (3), the only nonzero possibilities in this range are:

* Weight two: the final pair.
* Weight eight: a minimum-weight word supported entirely inside one of the larger blocks.

The first possibility has \(|A\cap B|=3\). The quartic monomials anticommute, so \(Q_AQ_B\) is anti-Hermitian and the displayed inner product is purely imaginary. Its **real** part vanishes. Even when the two error vectors are complex proportional, their phases differ by a factor of \(i\), and real Gaussian coefficients cannot cancel them.

The second possibility has \(|A\cap B|=0\). Since the symmetric difference is then \(A\cup B\), both tetrads are contained in the same larger block.

It follows that the real Gram matrix of all quartic error vectors is block diagonal:

\[
\mathcal G
=\left(\bigoplus_\beta \mathcal G_\beta\right)\oplus I_{\mathrm{cross}}.
\tag{5}
\]

Here \(\mathcal G_\beta\) uses the quartics wholly supported in block \(\beta\). The identity summand uses every other quartic, including all cross-block terms and all terms involving the final pair.

Therefore, for real coefficients,

\[
H(J)\psi_N=0
\quad\Longrightarrow\quad
H(J)=\sum_\beta h_\beta,
\qquad h_\beta\psi_\beta=0,
\tag{6}
\]

where each \(h_\beta\) is a quartic Hamiltonian supported entirely inside block \(\beta\). Conversely, every sum in (6) annihilates \(\psi_N\). This is a classification of the annihilator inside the **full** quartic coefficient space, not an assumption imposed after conditioning.

Even Clifford monomials supported on disjoint blocks act as ordinary local operators in the fermionic tensor factorization. Thus the summands in (6) commute and the final pair is acted on trivially.

## Invariant \(26\)-Majorana slice

Select one of the Golay blocks, denoted \(G\), which exists by construction. Keep every other block fixed in its state \(\psi_\beta\), and allow the chosen Golay block together with the final pair to vary subject to their combined parity constraint. This defines a complex subspace

\[
\mathcal S\subset\mathcal H_+,
\qquad \dim_{\mathbb C}\mathcal S=2^{13-1}=4096.
\tag{7}
\]

For a Hamiltonian satisfying (6), \(\mathcal S\) is invariant and

\[
H|_{\mathcal S}=h_G\otimes I_{\mathrm{pair}}
\]

under the parity-constrained identification. Every other \(h_\beta\) annihilates its fixed state. Since \(H\) is Hermitian, \(\mathcal S\) is reducing.

Assume now that the full \(H\) has a simple zero eigenvalue at \(\psi_N\). Then its restriction to \(\mathcal S\) also has a simple zero. The inverse of \(H\) on \(\psi_N^\perp\) preserves \(\mathcal S\cap\psi_N^\perp\), and there equals the inverse of the restricted operator.

All quartic perturbations supported on these \(26\) Majoranas preserve \(\mathcal S\), even though a perturbation need not preserve the product state. Their real tangent rank at \(\psi_N\) is exactly the previously calculated \(N=26\) rank,

\[
r=6095.
\tag{8}
\]

No new rank computation is needed. A codeword relating two supports contained in this slice has no coordinates outside the slice, so the relevant stabilizer relations are precisely those of \(G_{24}\oplus\{00,11\}\). As recorded in [density upper bound](density-upper-bound.md), the rank consists of \(1771\) Golay tetrad-syndrome directions, \(276\) directions using the final pair and two Golay indices, and \(2\binom{24}{3}=4048\) real directions using one final index and three Golay indices.

## Hessian bound

Let \(T_{\mathcal S}\) be this restricted real tangent map. Hellmann–Feynman and (1) make the zero eigenvalue critical in every full quartic direction. Its Hessian restricted to the \(26\)-Majorana coefficient directions is, up to the nonzero normalization factor,

\[
(a,b)\longmapsto
-2\operatorname{Re}
\left\langle T_{\mathcal S}a,
(H|_{\mathcal S\cap\psi_N^\perp})^{-1}T_{\mathcal S}b
\right\rangle.
\tag{9}
\]

The inverse defines a nondegenerate real symmetric bilinear form on a space of real dimension \(2(4096-1)=8190\). Restricting a nondegenerate form on an \(L\)-dimensional space to an \(r\)-dimensional subspace has rank at least \(2r-L\). Equations (8)–(9) therefore give

\[
\operatorname{rank}\operatorname{Hess}\lambda
\ge 2(6095)-8190=4000.
\tag{10}
\]

Restriction cannot increase the rank of a bilinear form, so (10) is also a lower bound for the full coefficient Hessian. The global SYK normalization \(M_N^{-1/2}\) changes its scale but not its rank.

The Morse splitting lemma now supplies at least three nondegenerate quadratic coordinates for the simple eigenvalue branch. Integrating a bounded coefficient density over a compact neighborhood gives \(O(t)\) mass in \(|\lambda|\le t\), by the local criterion already proved in [density upper bound](density-upper-bound.md). Shrink the neighborhood so that all other eigenvalues remain separated from zero. This proves the stated local spectral-mass conclusion.

## Scope

This protects a class of quartic-flat states at every \(N=8k+2\), \(k\ge9\), rather than only a single finite size. It uses both the real coefficient phases and the exact support structure of the full quartic family.

The conclusion also holds for every state in their \(\operatorname{Spin}(N)\) orbit. Spin conjugation preserves positive parity and acts on the full quartic coefficient space by the real orthogonal representation \(\Lambda^4 O\), \(O\in SO(N)\). It therefore preserves criticality, Hessian rank, and the Gaussian coefficient measure. The invariant slice and block decomposition are transported by the same conjugation; they need not remain coordinate-supported in the original Majorana basis.

The assertion remains conditional on a simple zero. The existence of such an annihilating Hamiltonian is not established here. If one exists, its critical zero is harmless for local central-density integrability; if none exists, the state does not create a simple critical-zero stratum.

Neighborhood constants can deteriorate on approach to multiple zeros. This note neither bounds those boundary strata nor classifies quartic-flat states outside the product-code family. Those are still required for a general finite-density theorem.
