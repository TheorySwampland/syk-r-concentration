# Degree-four generation: construction barrier and theorem scope

## Status

Frozen at the quota stop on 2026-10-29. This note does **not** prove or disprove the requested generic surjectivity. It records a uniform obstruction to a natural split construction and the exact scope of the primary results checked. The separate pair-block construction in ambient dimension \(2q\) belongs to the branch lead; it is not duplicated here.

Work throughout over \(\mathbb C\). Let

\[
q\geq5\text{ be odd},\qquad n=2q+3,\qquad
m=\binom q2,\qquad E=\Lambda W,\quad\dim W=n.
\]

The unresolved statement is that a generic \(m\)-plane \(D\subset E_2\) satisfies

\[
\mu_D:D\otimes E_2\longrightarrow E_4,
\qquad d\otimes u\longmapsto d\wedge u,
\qquad \operatorname{coker}\mu_D=0.                 \tag{1}
\]

The generators here are fully independent two-forms. No additional structure of a coefficient matrix is imposed.

## Dimension count

Surjectivity is an open condition on \(\operatorname{Gr}(m,E_2)\), because (1) is a morphism of vector bundles of fixed ranks. A single uniform construction with a surjective map would therefore suffice.

There is a canonical injective relation space

\[
\Lambda^2D\longrightarrow D\otimes E_2,
\qquad d\wedge e\longmapsto d\otimes e-e\otimes d.
\]

Its image lies in \(\ker\mu_D\), since two-forms commute. Consequently the elementary necessary dimension inequality is

\[
m\binom n2-\binom m2\geq\binom n4.                 \tag{2}
\]

It holds throughout the requested range. The difference is

\[
\Delta(q)=\frac{5q^4-6q^3-65q^2-54q}{24}.
\]

With \(t=q-5\geq0\), this is identically

\[
\Delta(q)=20+\frac{673}{12}t+\frac{595}{24}t^2
             +\frac{47}{12}t^3+\frac5{24}t^4>0.
\]

This is only a dimension check. In particular, it does not rule out additional syzygies or establish maximal rank. The scalar polynomial identities above were checked symbolically; no exterior multiplication matrix was evaluated.

## Split-construction barrier

**Proposition.** Suppose \(W=A\oplus B\), with \(a=\dim A\), \(b=\dim B\), and \(a+b=n\). Consider a construction using only relations internal to the two blocks,

\[
D=D_A\oplus D_B,
\quad D_A\subset\Lambda^2A,
\quad D_B\subset\Lambda^2B,
\]

and requiring

\[
(\Lambda A/(D_A))_2=0,
\qquad (\Lambda B/(D_B))_3=0.                       \tag{3}
\]

Then

\[
\dim D\geq m+q=\binom{q+1}{2}>m.                  \tag{4}
\]

Thus the proposed strategy of producing a tensor product with top degrees at most one and two cannot fit the relation budget, even if the degree-three multiplication in the second factor has maximal possible rank.

**Proof.** The first condition in (3) forces

\[
\dim D_A=\binom a2.
\]

For \(b\geq1\), the second condition forces the map

\[
D_B\otimes B\longrightarrow\Lambda^3B
\]

to be surjective. Hence

\[
\dim D_B\geq\frac1b\binom b3
              =\frac{(b-1)(b-2)}6.
\]

Using \(b=n-a\), these necessary inequalities give

\[
\begin{aligned}
\dim D
&\geq\frac{a(a-1)}2+\frac{(b-1)(b-2)}6\\
&=\frac23\left(a-\frac n4\right)^2
      +\frac{n^2}{8}-\frac n2+\frac13\\
&\geq m+q-\frac1{24}.
\end{aligned}
\]

Since \(\dim D\) is an integer, (4) follows. If \(b=0\), then \(D=\Lambda^2W\), and (4) holds directly. This proves the proposition. \(\square\)

The proposition concerns this specified internal-block construction. It is not a lower bound for arbitrary mixed two-form relations and is not a counterexample to (1).

## Primary theorem scope

* Moreno-Socías–Snellman, **Theorem 5.2**, proves maximal rank for multiplication by one generic even-degree form in an exterior algebra; Theorem 5.3 gives the corresponding principal-ideal Hilbert series. This does not control the successive maps after quotienting by other two-forms. Applying the principal theorem repeatedly would require a new maximal-rank statement in each intermediate quotient. [Primary paper, p. 415](https://www.maths.tcd.ie/EMIS/journals/HHA/volumes/2002/n2a18/v4n2a18.pdf#page=7).

* Fröberg–Löfwall, **Theorem 10.2 and its proof**, provides a uniform range with degree-three vanishing using the two-block monomial construction. In our notation that explicit construction uses
  \[
  \binom{q+2}{2}+\binom{q+1}{2}=(q+1)^2
  \]
  two-form relations, which is greater than \(m\). Their Theorem 10.1 also proves that an unrestricted exterior analogue of the cubic maximal-rank statement fails. Consequently that analogue cannot be used as an established theorem. [Primary paper, §10, pp. 251–253](https://www.maths.tcd.ie/EMIS/journals/HHA/volumes/2002/n2a10/v4n2a10.pdf#page=25).

* Fröberg–Lundqvist, **§5, Questions 5.2–5.3**, presents the general exterior cubic maximal-rank extension and a comparison with square-free commutative quotients as questions, rather than theorems. The survey gives no uniform degree-four theorem at the relation count in (1). This statement describes the checked source; it does not assert that no later theorem exists. [Author survey, pp. 9–10](https://arxiv.org/pdf/1711.01232#page=9).

In particular, the negative degree-four coefficient predicted by a naive generic Hilbert-series calculation is not a verified route to (1).

## Remaining gap

A complete proof still needs either a uniform witness in the full dimension (2q+3), or a proved bound eliminating every possible nonzero degree-four cokernel class for a generic (m)-plane. The parent branch's witness in dimension \(2q\) cannot be extended by adjoining three free exterior generators: that operation tensors its quotient with a three-generator exterior algebra and introduces additional degree-four summands. Mixed relations involving the extra directions require a separate argument.

No finite parameter enumeration, exterior rank certificate, or claim about RC is made here.
