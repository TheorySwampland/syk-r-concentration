# Septic third-prefix symbolic check

Date: 2026-10-06. This checks the three-color prefix at \(q=7\), \(p=10\), \(N=27\). The exhaustion counts, exact isolate description, and incoming-rank interpretation were independently derived by a delegated checker. No computational trial or certificate replay was run.

## Partition and count

Write

\[
\Omega=A\sqcup B\sqcup D\sqcup T,\qquad
|A|=|B|=|D|=7,\qquad |T|=6.
\]

Vertices are ten-subsets, and an edge has color equal to the seven-element complement of its two disjoint endpoints. Exhaust colors \(A,B,D\) in that order.

The respective numbers of exhausted edges are

\[
e_A=\frac12\binom{20}{10}=92378,
\]

\[
e_B=\frac12\left(\binom{20}{10}-2\binom{13}{3}\right)=92092,
\]

\[
e_D=\frac12\left(\binom{20}{10}-4\binom{13}{3}
+2\binom63\right)=91826.
\tag{1}
\]

For \(B\), both endpoints must meet \(A\); among ten-subsets of \(\Omega\setminus B\), exclude zero and full \(A\)-degree. Each excluded family has size \(\binom{13}{3}\).

For \(D\), both endpoints must have \(A\)- and \(B\)-degrees between one and six. The four excluded families each have size \(\binom{13}{3}\). Their only nonempty pairwise intersections are full \(A\)/zero \(B\) and zero \(A\)/full \(B\), each of size \(\binom63\). This proves the third formula.

## Permanent isolate

The exact isolate families after the prefix are

\[
\mathcal I_A=\{A\cup S:S\subset\Omega\setminus A,\ |S|=3\},
\]

\[
\mathcal I_B=\{B\cup S:S\subset\Omega\setminus B,\ |S|=3,\
S\cap A\neq\varnothing\},
\]

\[
\mathcal I_D=\{D\cup S:S\subset\Omega\setminus D,\ |S|=3,\
S\cap A\neq\varnothing,\ S\cap B\neq\varnothing\}.
\tag{2}
\]

They are disjoint because a ten-subset cannot contain two complete seven-blocks. Their sizes are

\[
|\mathcal I_A|=\binom{20}{3}=1140,
\]

\[
|\mathcal I_B|=\binom{20}{3}-\binom{13}{3}=854,
\]

\[
|\mathcal I_D|=\binom{20}{3}-2\binom{13}{3}+\binom63=588.
\]

Their total is therefore

\[
\boxed{2582=\binom{27}{3}-7^3.}
\tag{3}
\]

The first family becomes isolated after color \(A\), because every remaining vertex meets \(A\). After the second exhaustion, every remaining vertex either meets \(B\) or contains \(A\); a vertex in \(\mathcal I_B\) meets both possibilities. The same argument at the third step, retaining the previous permanent isolates, makes \(\mathcal I_D\) isolated.

Every other survivor belongs to

\[
\mathcal H=
\{I:|I|=10,\ 1\leq |I\cap A|,|I\cap B|,|I\cap D|\leq6\}.
\tag{4}
\]

There are no further isolates. For \(I\in\mathcal H\), choose one coordinate from each of \(A\setminus I,B\setminus I,D\setminus I\), then choose any seven of the other fourteen coordinates in \(\Omega\setminus I\). Their union \(J\) is a disjoint ten-subset meeting all three blocks. It cannot contain a full block because \(I\) meets that block, so \(J\in\mathcal H\). This construction also gives at least \(\binom{14}{7}\) neighbors after fixing the three initial choices.

## Incoming rank

Set \(C_0=v_A+v_B+v_D\), using the three coordinate volumes. In degree three,

\[
\boxed{
\ker(C_0\wedge:\Lambda^3V\longrightarrow\Lambda^{10}V)
=A\wedge B\wedge D,\qquad
\operatorname{rank}=2925-343=2582.
}
\tag{5}
\]

Indeed, a source triple gives zero precisely when it meets all three blocks. Otherwise its nonzero output terms contain a full block. Any ten-subset contains at most one full seven-block, so it identifies both the volume summand and the source triple that produced it. Consequently distinct nonzero source columns have disjoint row supports and are independent.

Equivalently, assign each nonzero source triple to its first missing block in the order \(A,B,D\). The corresponding output coordinate lies in the matching family (2). Projection of \(C_0\Lambda^3V\) onto these isolated coordinates is an isomorphism.

Thus the \(343\)-dimensional discrepancy from full generic incoming rank is structural. The target of at most \(2932\) omitted vertices allows exactly

\[
2932-2582=350=343+7
\]

additional omissions beyond this prefix.

## Forced residual deficit

The cohomology of \(C_0\) is the actual exterior module

\[
H=R_A\otimes R_B\otimes R_D\otimes\Lambda T,
\qquad R_X=\bigoplus_{j=1}^{6}\Lambda^jX.
\]

Its degree-three part is \(A\otimes B\otimes D\), and its degree-ten basis is (4). Let \(a_i,b_i,d_i,t_i\) denote the corresponding coordinate basis, and take the explicit seven-form

\[
F=t_1t_2t_3t_4t_5t_6(a_1+b_1+d_1)
+t_1t_2t_3t_4t_5a_2b_2.
\tag{6}
\]

The induced map \(F:H^3\to H^{10}\) is injective. Its spectator-degree-six component has three distinct large-block multidegrees, so its kernel is

\[
\ker(a_1\wedge|_A)\otimes
\ker(b_1\wedge|_B)\otimes
\ker(d_1\wedge|_D)
=\mathbb C(a_1b_1d_1).
\]

The spectator-degree-five component in (6) is nonzero on that line. Every nonzero term used here stays below full degree in all three large blocks, so this is a calculation on actual cohomology representatives.

For generic unrestricted \(F\), the induced incoming rank is therefore \(343\). Since \(F\) has odd degree, its induced action squares to zero. Hence the residual symmetric map \(F:H^{10}\to H^{17}\) has corank at least \(343\) on a nonempty open set of coefficients. Polynomial minors extend the resulting rank bound to every \(F\):

\[
\operatorname{rank}(F:H^{10}\to H^{17})
\leq\dim H^{10}-343.
\tag{7}
\]

Thus a nonsingular determinant on the entire nonisolated residual is impossible. A certificate approaching the generic incoming target must leave these additional \(343\) dimensions, with at most seven more allowed by the stated omission budget. Equation (7) is a rank obstruction for the repeated-color matrix, not a claim of an unsigned matching deficiency.
