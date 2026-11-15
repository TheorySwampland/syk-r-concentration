# Actual scope of quotient positivity

Date: 2026-11-15. The entry was reread in full. Status: actual quartic examples show that definiteness of the annihilator compression on the Spin quotient is not automatic. The obstruction extends to every target size \(N=8k+2\) with \(k\ge9\). These examples have large eigenvalue Hessian rank and bounded local central density, so they do not refute the sufficient low-rank criterion or the SYK density assertion.

The exact base construction and its integer certificate are in [quotient compression obstruction](quotient-compression-obstruction.md). The complementary [real-form rank theorem](quotient-moment-identity.md) controls every simple zero in the complete product-code annihilators used below. This note explains the geometric obstruction, extends it across sizes, and records what remains unresolved.

The later [indefinite curvature theorem](indefinite-curvature-average.md) needs only one quotient compression of rank at least two at a rank-one critical point; its form may be indefinite. The remaining first-variation obstruction is therefore a common rank-one square or zero compression space, not failure of definiteness alone. The same certified flat tangent also generates the [non-Spin core family](non-spin-core-family.md), with Hessian rank at least \(4000\) at every simple member outside finitely many angles.

## A flat-state tangent supplies a positive-semidefinite obstruction

Use the notation of [balanced critical averaging](balanced-critical-average.md): \(H_0\psi=0\) is a simple critical zero of the full actual quartic pencil,

\[
\mathcal A_\psi=\{K\in\mathcal V_4:K\psi=0\},\quad
W=\mathcal V_4\psi,\quad
R=(H_0|_{\psi^\perp})^{-1},\quad
E=RW\cap W^{\perp_{\mathbb R}}.
\tag{1}
\]

Write \(\mu(v)=(\langle v,Q_Av\rangle)_A\), and let \(E_{\mathrm{spin}}\subset E\) be the projected Spin tangent.

Suppose a twice differentiable curve of normalized quartic-flat states satisfies

\[
\psi(0)=\psi,\qquad \psi'(0)=v\in\psi^\perp.
\tag{2}
\]

Differentiating every quartic expectation once gives \(v\in W^{\perp_{\mathbb R}}\). For any \(K\in\mathcal A_\psi\), differentiating twice gives

\[
0
=
2\langle v,Kv\rangle
+
2\operatorname{Re}\langle\psi''(0),K\psi\rangle
=
2\langle v,Kv\rangle.
\tag{3}
\]

Consequently, if also

\[
H_0v\in W,\qquad v\notin E_{\mathrm{spin}},
\tag{4}
\]

then \([v]\ne0\) in \(E/E_{\mathrm{spin}}\), but

\[
\overline q_K([v],[v])=0
\quad\text{for every }K\in\mathcal A_\psi.
\tag{5}
\]

The nonzero rank-one matrix associated with \([v]\) is a positive-semidefinite separation certificate. In particular, no annihilator compression can be strictly positive or negative definite on the quotient.

A stronger and particularly transparent certificate is

\[
v\in E\setminus E_{\mathrm{spin}},\qquad \mu(v)=0.
\tag{6}
\]

After normalizing \(v\), the real great circle

\[
\psi_\theta=\cos\theta\,\psi+\sin\theta\,v
\tag{7}
\]

is exactly quartic-flat: both diagonal expectation terms vanish, and the mixed real term vanishes because \(v\perp_{\mathbb R}W\). Thus (6) exhibits an actual non-Spin deformation of the flat-state variety, not merely an abstract semidefinite dual vector.

## An actual simple-zero instance

Take the Golay \(24\)-Majorana stabilizer state with a final parity pair, so \(N=26\). Supports below are hexadecimal bit sets, with bit zero denoting Majorana one. The exact construction uses

\[
S:\ \mathtt{0x1f25},\qquad
A:\ \mathtt{0x125},\qquad
C:\ \mathtt{0x27}.
\tag{8}
\]

Here \(S\) is a stabilizing octad, \(A\subset S\) is a tetrad, and \(C\) is a tetrad with

\[
|A\cap C|=3,\qquad |S\cap C|=3,\qquad
A\triangle C=\mathtt{0x102}.
\tag{9}
\]

Let \(\phi=Q_C\psi\). The [saved certificate](quotient-compression-certificate.json) gives an actual quartic \(H_{\mathrm b}\) such that

\[
H_{\mathrm b}\psi=H_{\mathrm b}\phi=0,\qquad
[H_{\mathrm b},S]=0,
\tag{10}
\]

and its \(S=+1\) compression has a simple zero at \(\psi\). The latter assertion is certified by a nonzero \(2047\)-dimensional complementary minor modulo \(257\), in a \(2048\)-dimensional sector.

The two zero vectors in (10) lie in opposite \(S\) sectors. Therefore the quartic completion

\[
H_*
=
H_{\mathrm b}+tQ_A(I-S)
\tag{11}
\]

has a globally simple zero at \(\psi\) whenever \(2t>\|H_{\mathrm b}\|\). The positive sector is unchanged; on the negative sector the added operator is \(2tQ_A\), an invertible involution times \(2t\).

For the saved integer certificate, the coefficient absolute sum is \(2034\). Taking \(t=2035\) gives a negative-sector gap of at least \(2036\).

Moreover,

\[
H_*\phi=2tQ_AQ_C\psi.
\tag{12}
\]

Because the tetrads in (9) overlap in three indices, \(Q_AQ_C\) is, up to a real sign, the skew-Hermitian quadratic monomial on the two indices in \(A\triangle C\). Set

\[
v=i\phi.
\tag{13}
\]

Multiplying that quadratic by the two final Majoranas gives an actual Hermitian quartic whose action on \(\psi\) is, up to a real sign, \(iQ_AQ_C\psi\). Equation (12) therefore proves \(H_*v\in W\).

The remaining facts are exact stabilizer identities.

* Conjugation by the Pauli monomial \(Q_C\) preserves the quartic space and only changes monomial signs. Hence \(\mu(v)=\mu(Q_C\psi)=0\).
* The only weight-two stabilizer is the final pair, and there are no stabilizers of weight four or six. For a quartic \(Q_B\), the real overlap \(\operatorname{Re}\langle iQ_C\psi,Q_B\psi\rangle\) vanishes: commuting quartics have a real expectation of their product, while an anticommuting product has degree two or six and zero expectation. The degree-two product cannot be the final pair because \(C\) is wholly in the first block.
* For any quadratic Spin generator \(X\), the product \(Q_CX\) has degree two, four, or six. Its expectation vanishes by the same support condition. Thus \(v\) is complex-orthogonal, and therefore real-orthogonal, to every projected Spin tangent. Its norm is one, so its quotient class is nonzero.

Together these facts establish (6) at the actual full-quartic simple critical point \(H_*\). This tests and disproves unrestricted quotient definiteness in the model itself.

## Extension to every sufficiently large target size

Let the first block be the \(24\)-Majorana Hamiltonian \(h_*\) obtained by identifying the \(N=26\) positive-parity space with the full \(24\)-Majorana spinor space in (11). Append any number of further certified Golay \(24\)-Majorana or Reed–Muller \(32\)-Majorana blocks, then a final parity pair. The resulting size is

\[
N=24a+32b+2,\qquad a\ge1,\quad b\ge0.
\tag{14}
\]

Let \(h_j\) be a local quartic Hamiltonian with a unique zero \(\psi_j\) on the full block spinor space. Such Hamiltonians are supplied by the existing [Golay certificate](stabilizer-rank-witness.md) and [Reed–Muller certificate](rm32-rank-lift.md). Put

\[
H(w)=w_1h_*+\sum_{j=2}^{a+b}w_jh_j.
\tag{15}
\]

Choose real weights outside the finite union of hyperplanes on which a nonzero tuple of local eigenvalues sums to zero. Also require \(w_1\ne0\). Then (15) has a unique zero at the product of the local zero states; the final pair fixes its total parity.

Keep \(Q_C\) in the first block and set

\[
v=iQ_C\psi.
\tag{16}
\]

All other block Hamiltonians annihilate their prescribed zero factors. Hence \(H(w)v=w_1iH_*\phi\). The same quadratic from (12), multiplied by the final pair, is still an actual quartic direction with that action on \(\psi\). Thus \(H(w)v\in W\).

The full product code has no word of weight four or six, and its only weight-two word is the final pair. The support proofs following (13) therefore apply without change: \(v\in W^{\perp_{\mathbb R}}\), \(\mu(v)=0\), and \(v\perp E_{\mathrm{spin}}\). This gives a nonzero rank-one positive-semidefinite obstruction to quotient definiteness at every size (14).

Writing \(N=8k+2\), condition (14) is \(k=3a+4b\) with \(a\ge1\). Every \(k\ge9\) has this form: \(k-3\ge6\), and every integer at least six belongs to the semigroup generated by three and four. Therefore

\[
\boxed{
\text{For every }N=8k+2,\ k\ge9,\text{ actual simple critical zeros exist}
\atop
\text{at which no annihilator compression is definite on }E/E_{\mathrm{spin}}.
}
\tag{17}
\]

The block-sum construction is an existence proof inside the full actual quartic coefficient space. It does not replace the Gaussian ensemble by a block ensemble.

## What the same obstruction says about the eigenvalue jet

Suppose (6) holds, and choose an actual quartic coefficient direction \(B\) with

\[
B\psi=H_0v,
\quad\text{so}\quad RB\psi=v.
\tag{18}
\]

For the simple eigenvalue branch of \(H_0+\varepsilon B\), its linear term is zero by criticality. The quadratic coefficient is

\[
-\langle B\psi,RB\psi\rangle
=-\langle B\psi,v\rangle=0,
\tag{19}
\]

because \(B\psi\in W\) and \(v\in W^{\perp_{\mathbb R}}\); the expression is real. The cubic coefficient is

\[
\langle v,Bv\rangle=0
\tag{20}
\]

by \(\mu(v)=0\). More generally, for \(K\in\mathcal A_\psi\), the cubic perturbation polynomial on \(\varepsilon B+K\) is

\[
\varepsilon^2
\langle v,(\varepsilon B+K)v\rangle=0.
\tag{21}
\]

Thus the failure certificate is a genuine direction in which the second-order response and its first annihilator variation both vanish. The eigenvalue restricted to \(H_0+\varepsilon B\) is \(O(\varepsilon^4)\), without any assertion that its fourth-order coefficient is nonzero. The quartic criterion cannot be repaired merely by assuming that every extra weak direction acquires curvature to first order along some annihilator.

These vanishing statements concern a restricted jet. They do not assert that the entire eigenvalue Hessian is small, that a product node persists, or that full Gaussian averaging diverges.

## Why these examples remain locally integrable

The companion [real-form theorem](quotient-moment-identity.md) proves that every globally simple zero in the complete annihilator of the product-code state in (14) satisfies

\[
\operatorname{rank}_{\mathbb R}\operatorname{Hess}\lambda
\ge5495a+2263b.
\tag{22}
\]

This theorem concerns the complete fixed-state annihilator, not only the displayed block-sum weights. All octad annihilator generators are confined to a single block, so that complete annihilator splits into local block annihilators. The rank contributions then add on mutually orthogonal invariant excitation spaces.

In particular, all the counterexamples in (17) already have rank at least three. Analytic Morse splitting gives bounded local central density from those nondegenerate directions. Failure of quotient definiteness is therefore compatible with local finiteness, even when an extra quotient direction has the vanishing jet (19)–(21).

The rank-zero and rank-one version of the sufficient criterion remains neither proved universally applicable nor disproved by this family. What is ruled out is a proposed all-state positivity identity: actual quartic algebra permits non-Spin flat-state directions that are invisible to every annihilator quadratic form. The full problem still requires control of low-rank critical states outside the protected code family and of multiple-zero strata.
