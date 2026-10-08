# Relation-preserving first-boundary descent

Date: 2026-10-08. Author: /root/linear_u_koszul_construction/jet_lift_audit. Independent component contributor: /root/linear_u_koszul_construction/jet_lift_audit/representation_filtration. Status: completed contributor derivation with a complete author read; independent whole-source review remains pending at Owner's requested pause. This note supplies a conditional scalar-descent theorem, not a new exactness witness.

For an odd exterior differential with finite-dimensional relation-preserving matrix coefficients, this note proves the uniform inequality \(h^q\ge h^0\). More strongly, if the coefficient matrices have a common invariant line with nonzero scalar character \(\chi\), their degree-\(q\) cohomology has dimension at least \(h_\chi^q\). Consequently an exact matrix representation with a common line already contains an exact scalar character. No initial invertibility assumption is needed.

This covers simultaneously triangularizable coefficients, in particular commuting coefficients. General representations reduce, after a generic central scalar shift, to the unresolved case of an exact irreducible representation of dimension greater than one. The relations genuinely admit such higher-dimensional irreducible representations; the example given below is not exact and therefore is not a counterexample to general scalar descent.

## Setup

Let \(q\ge1\) be odd, let \(N\ge q\), and write \(V=\mathbb C^N\). The application of interest is \(q\ge5\), \(N=3q+1\), but the descent statements hold in the larger stated range. Put
\[
u=\binom Nq,\qquad M=\mathbb C^d,\qquad d\ge1.
\tag{1}
\]
For every increasing \(q\)-set \(S\), let \(X_S\in\operatorname{End}(M)\), and define
\[
D_{X,p}:\Lambda^pV\otimes M\longrightarrow
\Lambda^{p+q}V\otimes M,\qquad
D_{X,p}(\alpha\otimes v)=\sum_{|S|=q}(e_S\wedge\alpha)\otimes X_Sv.
\tag{2}
\]
Exterior powers outside the physical degree range are zero.

Fix a total order on the \(q\)-sets, and write \(e_Se_T=\epsilon(S,T)e_{S\cup T}\) for disjoint \(S,T\). We assume the relation-preserving conditions
\[
R_K(X)=
\sum_{\substack{S\sqcup T=K\\ |S|=|T|=q\\ S<T}}
\epsilon(S,T)[X_S,X_T]=0
\qquad (|K|=2q).
\tag{3}
\]
As proved in the accepted [uniform positivity and rank source](uniform-positivity-and-rank-progress.md), these conditions are equivalent to \(D_X^2=0\) on the full physical exterior algebra. Equivalently, \(M\) is a finite-dimensional module over
\[
\mathscr R_{N,q}
=\mathbb C\langle x_S:|S|=q\rangle/
\bigl(R_K(x):|K|=2q\bigr).
\tag{4}
\]
No commutativity of the individual matrices is assumed.

Denote the resulting cohomology dimensions by
\[
h^p(M)=\dim H^p(D_X),\qquad
r_0=\operatorname{rank}D_{X,0},\qquad
r_q=\operatorname{rank}D_{X,q}.
\]
At the first boundary,
\[
h^0(M)=d-r_0,\qquad
h^q(M)=du-r_0-r_q.
\tag{5}
\]
For a scalar coefficient vector \(\chi=(\chi_S)\), put \(C_\chi=\sum_S\chi_Se_S\) and write \(h_\chi^p\) for the cohomology dimension of multiplication by \(C_\chi\).

## Central shift and universal bound

For any scalar vector \(c=(c_S)\), the central shift
\[
X_S(t)=X_S+t c_S I_M
\tag{6}
\]
preserves every relation (3), because it leaves every commutator unchanged. It also preserves exactly the common invariant subspaces of the coefficient family.

Choose \(c\ne0\), and fix \(S_0\) with \(c_{S_0}\ne0\). The polynomial \(\det(X_{S_0}+t c_{S_0}I_M)\) has degree \(d\) and nonzero leading coefficient. Thus this coefficient matrix is invertible for all but finitely many \(t\). For such \(t\), the stacked column \(D_{X(t),0}\) is injective. The actual complex relation then gives
\[
\operatorname{rank}D_{X(t),q}\le d(u-1).
\tag{7}
\]
Every minor of size \(d(u-1)+1\) is a polynomial in \(t\) and vanishes for all but finitely many values, so it vanishes identically. Specializing at \(t=0\) proves the same rank bound for the original representation, even when its incoming column is not injective:
\[
\boxed{\operatorname{rank}D_{X,q}\le d(u-1),
\qquad h^q(M)\ge h^0(M).}
\tag{8}
\]
If the indicated minor size exceeds a matrix dimension, the rank bound is automatic; the argument has the same conclusion.

In particular, exactness at the first boundary forces both ranks:
\[
H^q(M)=0
\quad\Longrightarrow\quad
r_0=d,\qquad r_q=d(u-1).
\tag{9}
\]
This strengthens the incoming-rank conditional bound in the accepted source. It is a bound on the relation-preserving locus, not a statement about unrestricted free substitutions or raw noncommutative rank.

There is also an elementary cycle proof of the inequality in (8). Fix \(S_0\), write \(X_0=X_{S_0}\), and define
\[
W=\{v\in M:X_TX_0^r v=0
\text{ for all }T\ne S_0\text{ and all integers }r\ge0\}.
\tag{10}
\]
The space \(W\) is \(X_0\)-invariant. Every \(e_{S_0}\otimes v\), \(v\in W\), is a degree-\(q\) cycle: the \(S_0\)-term wedges \(e_{S_0}\) with itself, and every other coefficient kills \(v\). Moreover, for \(w\in W\),
\[
D_{X,0}w=e_{S_0}\otimes X_0w.
\]
Hence there is a well-defined linear map
\[
W/X_0W\longrightarrow H^q(M),\qquad
[v]\longmapsto[e_{S_0}\otimes v].
\tag{11}
\]
It is injective. If \(e_{S_0}\otimes v=D_{X,0}n\), comparison of exterior coefficients gives \(X_0n=v\) and \(X_Tn=0\) for all \(T\ne S_0\). Since \(v\in W\), these equations imply \(X_TX_0^r n=0\) also for every \(r\ge1\), so \(n\in W\) and \(v\in X_0W\). Finally,
\[
\dim(W/X_0W)=\dim\ker(X_0|_W)=h^0(M).
\tag{12}
\]
The last equality holds because membership in \(W\) supplies all the other common-kernel equations at \(r=0\). Conversely, every common-kernel vector lies in \(W\). Thus (11) independently proves \(h^q(M)\ge h^0(M)\).

## Submodule and shift

Let \(L\subset M\) be a common invariant subspace and \(Q=M/L\). Tensoring the short exact sequence \(0\to L\to M\to Q\to0\) with each physical exterior power gives a short exact sequence of complexes. The beginning of its long exact sequence in the residue-zero strand is
\[
0\to H^0(L)\to H^0(M)\to H^0(Q)
\to H^q(L)\to H^q(M)\to H^q(Q)\to H^{2q}(L).
\tag{13}
\]
If \(H^0(Q)=0\), then \(H^q(L)\to H^q(M)\) is injective. The precise condition is
\[
H^0(Q)=0
\quad\Longleftrightarrow\quad
\bigcap_S X_S^{-1}(L)=L.
\tag{14}
\]
One invertible coefficient matrix, or one invertible scalar linear combination of the coefficient matrices, implies (14): its induced endomorphism of every invariant quotient is invertible. More generally, absence of the trivial character as a composition factor implies (14) for every invariant quotient. Here the trivial character means that all \(x_S\) act by zero; other one-dimensional characters are not excluded.

When \(H^q(M)=0\), equation (8) gives \(H^0(M)=0\), and (13) sharpens to the canonical identification
\[
\boxed{H^q(L)\simeq H^0(M/L).}
\tag{15}
\]
Thus unconditional descent to the original submodule does not follow merely from the long exact sequence. The quotient common kernel is the precise obstruction at this step.

For any fixed central direction \(c\), both matrices \(D_{X(t),0}\) and \(D_{X(t),q}\) have polynomial entries in \(t\). Choose a nonzero minor witnessing each of their ranks at \(t=0\), omitting a factor for a zero rank. Outside the finitely many zeros of these minors, both ranks are at least their original ranks. Consequently
\[
h^q(M_t)\le h^q(M)
\qquad\text{for all }t\text{ in a nonempty Zariski-open subset of }\mathbb A^1.
\tag{16}
\]
This is the needed upper semicontinuity statement, with an explicit minor proof. In particular, if \(H^q(M)=0\), then \(H^q(M_t)=0\) for generic \(t\). By taking \(c\ne0\), one may simultaneously require an individual coefficient to be invertible. At such a parameter, (13) gives
\[
H^q(L_t)=0
\qquad\text{for every common invariant subspace }L\subset M.
\tag{17}
\]
The common invariant subspaces are unchanged by (6); only their coefficient actions have shifted.

## Original common-character descent

Suppose \(L=\mathbb C v\) is a common invariant line, with
\[
X_Sv=\chi_Sv.
\tag{18}
\]
If \(\chi\ne0\), shift in the specific direction \(c=\chi\). The character of the same line in \(M_t\) is \((1+t)\chi\). For generic \(t\), an individual coefficient matrix is invertible, so (13) gives an injection
\[
H^q_{(1+t)\chi}\hookrightarrow H^q(M_t).
\]
For \(t\ne-1\), multiplying every scalar differential by \(1+t\) changes neither its kernel nor its image. Thus \(h^q_{(1+t)\chi}=h_\chi^q\). Combining this fact with (16) proves the quantitative descent bound
\[
\boxed{\chi\ne0\quad\Longrightarrow\quad
h^q(M)\ge h_\chi^q.}
\tag{19}
\]
This concerns the original character, not merely an unrelated scalar coefficient chosen during deformation.

If \(H^q(M)=0\), equation (8) first gives \(H^0(M)=0\), so the character of every common invariant line is nonzero. Equation (19) then proves
\[
\boxed{
H^q(M)=0\text{ and }M\text{ has a common invariant line}
\quad\Longrightarrow\quad
H^q_\chi=0
\text{ for that original line character }\chi.
}
\tag{20}
\]
At \(N=3q+1\), this is exactly the desired scalar first-boundary condition \(\ker(C_\chi\wedge-:\Lambda^qV\to\Lambda^{2q}V)=\mathbb C C_\chi\). Such a witness would yield generic scalar exactness in this degree by the usual nonvanishing-minor open condition. The present note constructs no exact matrix witness.

Simultaneously triangularizable coefficient families have a common invariant line, so (20) applies. In particular, commuting complex matrices have such a line: repeatedly restrict to an eigenspace of one matrix, which the others preserve, until all generators have a common eigenvector. Therefore commuting or triangularizable amplifications cannot provide a first-boundary exactness witness without already supplying a scalar one.

The same conclusion holds if the commutator ideal of the finite-dimensional image algebra \(A\subseteq\operatorname{End}(M)\) is nilpotent. Indeed, let \(J\) be the two-sided ideal generated by the commutators and choose a minimal nonzero \(A\)-invariant subspace \(L\). If \(JL=L\), then \(J^rL=L\) for every \(r\), contradicting nilpotence; hence \(JL=0\). The commutative algebra \(A/J\) acts on \(L\), so a common eigenvector and minimality show that \(L\) is a line. This verifies the hypothesis of (20) directly.

## Irreducible gap

For a general exact finite-dimensional representation, choose a minimal nonzero invariant subspace \(L\). Apply a generic nonzero central shift as above. The restriction to \(L_t\) is still irreducible because central shifts preserve invariant subspaces, and (17) gives \(H^q(L_t)=0\). Thus an arbitrary finite-dimensional exact witness reduces to an irreducible exact witness after a central shift. If that irreducible space has dimension one, (20) already gives scalar descent. The unresolved possibility is an irreducible exact witness of dimension greater than one.

For a semisimple representation, the complex is the direct sum of the complexes of its simple summands, so exactness holds on each summand. This again supplies scalar descent when a one-dimensional summand occurs. It does not turn a higher-dimensional simple summand into a character.

The relation algebra does have higher-dimensional irreducible representations, even with an invertible coefficient. To see this in the target range, choose two distinct overlapping \(q\)-sets \(S,T\), take \(d\ge2\), and set
\[
X_S=P=\operatorname{diag}(\lambda_1,\ldots,\lambda_d),
\qquad X_T=Q,\qquad X_U=0\quad(U\ne S,T),
\tag{21}
\]
where the \(\lambda_i\) are distinct and nonzero and \(Q\) is the permutation matrix of a single \(d\)-cycle. Every relation (3) vanishes: its nonzero commutator would have to involve \(S,T\), but that pair is not disjoint. The matrix \(P\) is invertible. A \(P\)-invariant subspace is spanned by a subset of its distinct-eigenvalue coordinate lines, and invariance under the transitive cycle \(Q\) forces a nonzero such subspace to be all of \(M\). Therefore this representation is irreducible and has no common line.

This example is not exact. Choose a physical basis vector \(\ell\) in \(S\cap T\). Every coefficient form contains \(\ell\), so all of
\[
\ell\wedge\Lambda^{q-1}(V/\mathbb C\ell)\otimes M
\]
lies in \(\ker D_{X,q}\), with dimension \(d\binom{N-1}{q-1}\). The invertible coefficient \(P\) makes the incoming rank \(d\), hence
\[
h^q(M)\ge d\left[\binom{N-1}{q-1}-1\right]>0
\qquad(N=3q+1,\ q\ge3).
\tag{22}
\]
Thus (21) proves only that the relation and invertibility hypotheses do not force a common line. It is not a counterexample to scalar descent from an exact representation. Central shifts preserve its irreducibility, but this note establishes no exactness for those shifts.

Finally, (13) does not imply that every composition factor of an exact module is exact: the connecting map from \(H^q(Q)\) into \(H^{2q}(L)\) remains available. Nor does the generic exactness in (16) prove exactness at an arbitrary degeneration or at a semisimplification; the minor argument gives an open condition, not a closed one. These are specific missing steps, not claims that general scalar descent is false.

## Scope and verification

The bounded archive comparison read the complete accepted [uniform positivity and rank source](uniform-positivity-and-rank-progress.md) and its [whole-source review](uniform-positivity-and-rank-review.md). That source establishes the relation algebra and the incoming-aware rank deficit and explicitly leaves scalar descent open. The present note adds the arbitrary-representation bound (8), its direct cycle realization (11), and the original common-character inequality and descent (19), (20).

No unrestricted noncommutative full-rank statement is used to infer a scalar rank. No rank scan, certificate replay, aggregate edit, or modification of a previously frozen source was performed. The proofs use polynomial minors, an explicit cycle injection, and the long exact sequence of the actual relation-preserving exterior complex.

The central-shift argument, the direct cycle injection, the common-character inequality, and the irreducible representation example received independent component checks. The result supplies no new generic RC case and no counterexample to RC. The remaining mathematical task for arbitrary matrix witnesses is a valid descent or a separate obstruction for exact irreducible representations of dimension greater than one.
