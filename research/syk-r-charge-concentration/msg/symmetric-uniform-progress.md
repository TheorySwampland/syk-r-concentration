# Symmetric uniform progress

Date: 2026-10-06. This note investigates a uniform mechanism for the symmetric critical certificates at \(p=q+1\), \(N=3q+2\), with odd \(q\geq3\). The [symmetric determinant proof](symmetric-critical-proof.md) and retained certificate metadata were inspected. No old certificate was replayed and no large computation was performed.

## Result

There is a uniform positive graph theorem: after exhausting two disjoint colors, the exactly \(N\) isolated vertices are the proposed ones, and the entire remaining nonisolated graph has a perfect \(2\)-matching. This follows from an explicit symmetric-chain construction, not a numerical matching computation.

The construction extends through a third disjoint color, retaining the same \(N\) isolated vertices and again leaving a perfect \(2\)-matchable nonisolated graph. Thus the natural two-color and three-color starting points have no Hall deficiency beyond the unavoidable \(N\) vertices.

This does not yet provide a nonzero determinant coefficient. A separate all-\(q\) local example inside the actual two-color remainder shows exact cancellation among terms with the same repeated-color monomial. The remaining challenge is the color refinement, rather than the uncolored existence of a spanning doubled-edge/odd-cycle cover.

## Two-color graph

Let

\[
[N]=A\sqcup B\sqcup Z,\qquad
|A|=|B|=q,\quad |Z|=q+2.
\]

Exhaust colors \(A\), then \(B\), in the graph of \((q+1)\)-subsets. The exact surviving family is

\[
\{I:|I|=q+1,\ I\cap A\neq\varnothing,\ I\cap B\neq\varnothing\}
\ \cup\
\{I:A\subset I,\ |I|=q+1\}.
\tag{1}
\]

Its isolated vertices are precisely

\[
A\cup\{v\}\quad(v\notin A),
\qquad
B\cup\{a\}\quad(a\in A).
\tag{2}
\]

They are distinct and number \(2q+2+q=N\). The nonisolated remainder \(H\) consists of the vertices with

\[
1\leq |I\cap A|\leq q-1,\qquad
1\leq |I\cap B|\leq q-1.
\tag{3}
\]

The complete elementary verification, counts, and independent review are retained in [the sector proof](symmetric-sector-structure.md).

## Uniform perfect 2-matching

Consider the ranked poset

\[
\mathcal P=
\bigl(2^A\setminus\{\varnothing,A\}\bigr)
\times
\bigl(2^B\setminus\{\varnothing,B\}\bigr)
\times 2^Z,
\tag{4}
\]

with rank given by subset size. It is stable under complementation in \([N]\), and its rank-\(p\) elements are exactly \(H\).

A Boolean lattice has a symmetric-chain decomposition. Removing the bottom and top elements from the unique chain containing them leaves a symmetric-chain decomposition of each truncated factor in (4). Products preserve symmetric-chain decompositions: decompose products of individual chains, which are rectangles, into symmetric chains by successively removing the lower row and rightmost column. The sector proof supplies the rank details of this elementary construction.

For every \(I\in H\), follow its chain upward to the unique element \(Y\) of rank \(N-p\), and define

\[
\pi(I)=[N]\setminus Y.
\tag{5}
\]

The upward map is a bijection between ranks \(p\) and \(N-p\); complementation is a bijection back to rank \(p\). Thus \(\pi\) is a bijection of \(H\). Since \(I\subseteq Y\), its image is disjoint from \(I\). Hence (5) gives a perfect matching in the bipartite double cover of \(H\).

By the normalization proved in [the symmetric determinant proof](symmetric-critical-proof.md), this yields a spanning cover of \(H\) by doubled edges and simple odd cycles. This proves Hall's inequality for every subset of \(H\) and completely removes uncolored matching deficiency at this stage.

The cardinality of \(H\) is odd for odd \(q\), so an ordinary perfect matching is impossible and at least one odd cycle is necessary. The argument produces the correct kind of cover for the symmetric determinant, but says nothing yet about repeated edge colors in its monomial.

## Third disjoint color

Choose a \(q\)-subset \(D\subset Z\), and write \(Z=D\sqcup T\) with \(|T|=2\). Exhaust color \(D\) next.

An \(H\)-vertex \(I\) disjoint from \(D\) lies in \(A\sqcup B\sqcup T\). Its partner for color \(D\) is the complement of \(I\) in that \(2q+2\)-set. By (3), both its \(A\)-degree and \(B\)-degree remain strictly between zero and \(q\), so that partner also belongs to \(H\). Consequently this color deletes exactly all vertices of \(H\) disjoint from \(D\).

No isolated vertex from (2) is deleted, since an isolated vertex has no surviving edge of any color. The new nonisolated candidate family is therefore

\[
H'=
\left\{I:|I|=q+1,\
1\leq |I\cap A|,|I\cap B|,|I\cap D|\leq q-1\right\}.
\tag{6}
\]

The upper bound for the \(D\)-degree follows automatically from meeting both \(A\) and \(B\). This is rank \(p\) of

\[
\mathcal P'=
\bigl(2^A\setminus\{\varnothing,A\}\bigr)
\times
\bigl(2^B\setminus\{\varnothing,B\}\bigr)
\times
\bigl(2^D\setminus\{\varnothing,D\}\bigr)
\times 2^T.
\tag{7}
\]

The same symmetric-chain construction gives a perfect \(2\)-matching of \(H'\). In particular there are no new isolated vertices. The original \(N\) isolates are still the complete isolated set after this third exhaustion.

Let

\[
M=\binom{3q+2}{q+1},\qquad
L=\binom{2q+2}{q+1}.
\]

For reference, the number of deleted vertices in the three successive stages is

\[
L,\qquad L-2q-4,\qquad L-4q-4.
\]

Equivalently,

\[
|H'|
=[t^{q+1}]\bigl((1+t)^q-1-t^q\bigr)^3(1+t)^2
=M-3L+3q+6.
\tag{8}
\]

The equality of the two counts follows by expanding the displayed generating function. Together with the \(N\) isolates, it gives the same total residual size as the three exhaustion stages.

The three-block form (7) is a uniform, relatively simple starting point for a further color argument. No continuing sequence preserving the perfect \(2\)-matching and making its color monomial certifiably nonzero has been established.

## Actual cancellation barrier

The independent [sign audit](symmetric-chain-sign.md) validates the symmetric-chain coverage and constructs the following obstruction to a naive coefficient argument.

Partition the ground set as

\[
[N]=T_0\sqcup X\sqcup Y\sqcup\{a,b,c\},
\qquad |T_0|=q-1,\quad |X|=|Y|=q.
\]

The six vertices

\[
X\cup\{a\},\ X\cup\{b\},\ X\cup\{c\},
\quad
Y\cup\{a\},\ Y\cup\{b\},\ Y\cup\{c\}
\]

induce a six-cycle. Its three colors \(T_0\cup\{a\}\), \(T_0\cup\{b\}\), \(T_0\cup\{c\}\) each occur on opposite edges. One can choose the initially exhausted disjoint colors as

\[
A=\{x_1,\ldots,x_{q-1},y_1\},
\qquad
B=\{x_q,y_2,\ldots,y_q\},
\]

so that all six vertices lie in the actual nonisolated remainder \(H\).

After row and column sign changes, the \(3\times3\) cross block is skew-symmetric. Its determinant is zero, so the principal \(6\times6\) symmetric determinant vanishes identically. More explicitly, the two doubled-edge matchings and two oriented six-cycles all yield the same monomial

\[
c_{T_0+a}^2c_{T_0+b}^2c_{T_0+c}^2,
\]

with coefficients proportional to

\[
-1-1+1+1=0.
\]

Row, column, or color sign changes preserve this cancellation. Thus the existence of a perfect \(2\)-matching does not imply same-monomial sign coherence even inside the precise residual graph under investigation.

This local example does not prove that a particular full symmetric-chain monomial vanishes; other edges can change its coefficient problem. It does identify a concrete trade that a uniform coefficient certificate must resolve or avoid.

## Scope

The graph-level coverage now uniformly reaches exactly \(M-N\) vertices after the natural prefix. The incoming wedge map has generic rank \(N\), witnessed already by \(C=e_A+e_B\): the two disjoint supports show that \(C\wedge v=0\) forces \(v=0\). Therefore \(M-N\) is the desired symmetric endpoint rank, not an arbitrary numerical target.

However, attaining that uncolored coverage does not prove that any corresponding principal determinant polynomial is nonzero. The unresolved step is a uniform noncancellation mechanism, such as a further exhaustion sequence yielding a sufficiently large distinct-color tail, or a direct coefficient argument that survives repeated-color trades. No uniform endpoint rank theorem or full RC theorem is claimed.
