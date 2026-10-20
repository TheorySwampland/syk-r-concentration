# One Fano sign factor already obstructs the wall

Status: complete universal obstruction for the stated invariant coefficient family. This excludes every earlier product family retaining even one full Fano sign factor, regardless of the coefficients or symmetry imposed on the other coordinates. No wall matrix computation is used.

## Theorem

Let

\[
V=W\oplus R,\qquad \dim W=7,\quad \dim R=24.
\]

Index a coordinate basis of \(W\) by the seven nonzero characters of

\[
G=(\mathbb Z/2)^3,
\]

and let \(G\) act trivially on \(R\). For every invariant physical nine-form \(C\in(\Lambda^9V)^G\),

\[
\boxed{h_C^{11}\ge239782},
\qquad
\boxed{\dim\ker(C:\Lambda^{11}V\to\Lambda^{20}V)\ge240247}.
\tag{1}
\]

Both bounds greatly exceed the sufficient wall allowances \(455\) for cohomology and \(920\) for raw kernel. They apply to all invariant nine-forms, not only coefficients in a cubic-generated ideal.

## Local invariant character

The zero-character part of \(\Lambda W\) has Hilbert polynomial

\[
A(t)=1+7t^3+7t^4+t^7.
\tag{2}
\]

Indeed, a pair of distinct nonzero binary characters cannot sum to zero. A three-element zero-sum subset is a Fano line, of which there are seven. Complementation gives seven zero-sum four-element subsets and no five- or six-element zero-sum subsets. The empty and full coordinate sets have charge zero.

Every nonzero character has the same local polynomial

\[
B(t)=t+3t^2+4t^3+4t^4+3t^5+t^6.
\tag{3}
\]

The equality of these seven polynomials follows from the transitive action of \(\operatorname{GL}_3(\mathbb F_2)\) on nonzero characters. It can also be checked by complementing coordinate subsets.

The XOR of all seven coordinate charges is zero. Thus \(G\) acts trivially on the top exterior power of \(V\), and top exterior multiplication pairs each character space with itself.

## A large isotropic source

Let \(S=(\Lambda^{11}V)_0\), where the subscript denotes the zero character. Decompose it by degree in \(W\):

\[
S=T_0\oplus T_3\oplus T_4\oplus T_7,
\qquad
T_j=(\Lambda^jW)_0\otimes\Lambda^{11-j}R.
\]

Their dimensions are

| Local degree \(j\) | Dimension of \(T_j\) |
| ---: | ---: |
| 0 | \(\binom{24}{11}=2496144\) |
| 3 | \(7\binom{24}{8}=5148297\) |
| 4 | \(7\binom{24}{7}=2422728\) |
| 7 | \(\binom{24}{4}=10626\) |

The complete zero-character source therefore has dimension \(10077795\).

For a volume form on \(V\), define the wall pairing

\[
\mathcal B_C(u,v)=[Cuv]_{\mathrm{top}},
\qquad u,v\in S.
\]

The subspace

\[
P=T_3\oplus T_7
\]

is isotropic for **every** invariant \(C\). Two local-degree-three factors would require a local-degree-one coefficient to reach the top degree seven in \(W\), but (2) has no such invariant. Every other product of two elements of \(P\) already has local degree greater than seven.

Consequently the map \(P\to S^*\) induced by the pairing factors through \((S/P)^*\). Hence

\[
\begin{aligned}
\dim(\ker C\cap P)
&\ge \dim P-\dim(S/P)\\
&=
7\binom{24}{8}+\binom{24}{4}
-\binom{24}{11}-7\binom{24}{7}\\
&=240051.
\end{aligned}
\tag{4}
\]

This is a bound on the actual physical wall map. An invariant coefficient preserves character, and the top pairing is perfect between the full zero-character source and target, so a vector in the radical just found is a genuine multiplication kernel vector.

The zero-character incoming source is only

\[
(\Lambda^2V)_0=\Lambda^2R,
\qquad \dim(\Lambda^2V)_0=\binom{24}{2}=276.
\]

Subtracting the largest possible incoming image from (4) gives the unconditional bound

\[
h_{C,0}^{11}\ge240051-276=239775.
\tag{5}
\]

No incoming-injection hypothesis is needed for (4) or (5).

## Actual incoming injection

There is an invariant coefficient whose incoming map on all of \(\Lambda^2V\) is injective. For completeness, choose a Fano cubic

\[
\phi=\sum_{\{a,b,c\}\ \mathrm{a\ Fano\ line}} e_a e_b e_c
\]

in \(W\), with all line coefficients one and each triple written in increasing coordinate order.

Its degree-two multiplication map is an isomorphism

\[
\phi:\Lambda^2W\longrightarrow\Lambda^5W.
\]

For a fixed nonzero character \(v\), the degree-two character space has basis given by the three disjoint coordinate pairs \(\{a,a+v\}\). These pairs partition the six coordinates different from \(v\). The top pairing on this three-dimensional space has zero diagonal; each off-diagonal entry is the nonzero coefficient of the complementary Fano line, up to sign. Its determinant is \(2abc=\pm2\). There are seven such blocks. Injection in degrees zero and one follows as well: a nonzero degree-one kernel vector would yield a nonzero degree-two kernel vector after wedging with a suitable independent vector.

Choose two disjoint seven-dimensional coordinate subspaces of \(R\), with analogous cubics \(\phi'\) and \(\phi''\). Since \(G\) acts trivially there, these are invariant. Then

\[
C_0=\phi\phi'\phi''
\]

is an actual invariant nine-form. On each tensor multidegree summand of \(\Lambda^2V\), its three local factors act injectively in degrees at most two. Distinct source multidegrees have distinct target multidegrees. Thus

\[
\operatorname{rank}(C_0:\Lambda^2V\to\Lambda^{11}V)=465.
\tag{6}
\]

This also follows from the earlier [incoming construction](nonic-finite-character-incoming.md). Equation (6) supplies a nonempty Zariski-open incoming-injection locus in the full invariant coefficient space.

## The seven remaining character parities

For every nonzero character \(\chi\), (3) gives

\[
\dim(\Lambda^{11}V)_\chi
=[t^{11}]B(t)(1+t)^{24}
=10656360,
\tag{7}
\]

an even number. Its incoming source has dimension

\[
\dim(\Lambda^2V)_\chi=24+3=27.
\tag{8}
\]

Here the \(24\) terms use the unique coordinate of character \(\chi\) in \(W\) and one coordinate of \(R\); the other three are coordinate pairs in \(W\) summing to \(\chi\).

The wall pairing is alternating because its source degree eleven is odd. On the open locus from (6), its incoming radical in each nonzero character has dimension \(27\). The quotient alternating space has odd dimension

\[
10656360-27,
\]

so each of the seven nonzero characters contributes at least one additional cohomology class. Together with (5), this gives

\[
h_C^{11}\ge239775+7=239782
\]

on that open locus.

Equivalently, the zero-character raw kernel has dimension at least \(240051\), and each nonzero-character raw kernel has even dimension at least \(28\). Therefore

\[
\dim\ker C_{11}\ge240051+7\cdot28=240247.
\]

Both bounds extend to the entire invariant coefficient space. Raw kernel dimension is upper semicontinuous. Cohomology dimension is upper semicontinuous as well, since it is the fixed source dimension minus the two relevant matrix ranks. The lower-bound conditions are closed and contain a nonempty open subset of an irreducible linear coefficient space. This proves (1).

## Consequence for the construction

The conclusion already permits completely arbitrary dependence on the other twenty-four coordinates. Removing spectator parity, projecting only the other full Fano factor, or adding a further finite charge constraint cannot remove this obstruction while the displayed \(G\)-action on \(W\) remains.

In particular every one-row refinement screened in [the rank-twelve menu](nonic-finite-cross-refinement-route.md) remains a subfamily of a family covered by this theorem. Those refinements are now all excluded for this stronger reason, including the profiles left unresolved by the earlier bounded gates.

A finite-grading continuation must remove the full Fano sign factor from **every** seven-dimensional block. Reducing both to projected pair-charge gradings is one possible change, but this theorem gives no wall-kernel upper bound for that larger family.
