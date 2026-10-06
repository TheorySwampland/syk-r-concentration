# Uniform block factor obstruction

This note gives a rigorous obstruction to low-slice perturbations of the three-block reference form. It does not obstruct an unrestricted perturbation, nor does it establish or refute RC.

## Setup

Work over a field of characteristic zero. Let odd \(q\geq3\), write \(q=2s+1\), and let

\[
V=A\oplus B\oplus D\oplus T,
\qquad \dim A=\dim B=\dim D=q,
\qquad \dim T=2.
\]

Choose nonzero block volume forms and set \(C_0=\operatorname{vol}_A+\operatorname{vol}_B+\operatorname{vol}_D\). The cohomology of wedge multiplication by \(C_0\) is

\[
H=R_A\otimes R_B\otimes R_D\otimes\Lambda T,
\qquad R_X=\bigoplus_{i=1}^{q-1}\Lambda^iX.
\]

Every representative with positive degree in all three large blocks is \(C_0\)-closed. Among these representatives, a term having degree \(q\) in any large block is exact: remove that block's volume to obtain a preimage; the other two volume terms annihilate the preimage because its other large-block degrees remain positive. Thus on these representatives, cohomology projection simply deletes terms with a full large block.

Every exterior form induces a multiplication operator on \(H\). For a perturbing \(q\)-form \(F\), the map under consideration is

\[
M_F:H^{q+1}\longrightarrow H^{2q+1}.
\]

The two spaces have equal dimension, by complementing every block degree and the spectator degree. The question addressed here is whether this map can be invertible when \(F\) has a small space of common linear slice factors.

## Obstruction

**Proposition.** Let \(W\subset V\) have dimension \(k\), where \(1\leq k\leq q-2\). If \(F\in W\wedge\Lambda^{q-1}V\), then \(M_F\) is singular. More precisely,

\[
0\neq (\Lambda^kW)\,H^{q+1-k}
\subseteq \ker M_F.
\]

Here the left side means the image of exterior multiplication by any nonzero generator of the one-dimensional space \(\Lambda^kW\).

**Proof.** Fix a basis adapted to the four summands and write a nonzero generator as

\[
\alpha=\sum_{|I|=k}c_I e_I.
\]

Choose \(I\) with \(c_I\neq0\), and write \(i_A,i_B,i_D,i_T\) for its block counts. Since \(i_X\leq k\leq q-2\), every large block has at least two coordinates outside \(I\). We can therefore choose a disjoint coordinate set \(J\) of size \(q+1-k\) satisfying

\[
1\leq j_X\leq q-1-i_X \quad(X=A,B,D),
\qquad 0\leq j_T\leq2-i_T.
\]

Indeed, initially choose one coordinate in each large block. This uses three coordinates, no more than \(q+1-k\). The available total capacity after imposing the upper bounds is

\[
\sum_{X=A,B,D}(q-1-i_X)+(2-i_T)
=3q-1-k\geq q+1-k,
\]

so fill to the required size. The resulting monomial \(x=e_J\) lies in \(H^{q+1-k}\). All terms of \(\alpha\wedge x\) have positive degree in every large block because \(x\) does. Its coefficient on the valid residual monomial \(e_{I\cup J}\) is \(\pm c_I\neq0\): for this fixed \(J\), the only contributing support of \(\alpha\) is \((I\cup J)\setminus J=I\). Thus \([\alpha\wedge x]\neq0\) in \(H^{q+1}\).

Every element of \(W\) wedges to zero with \(\alpha\). Since \(F\in W\wedge\Lambda^{q-1}V\), we have \(F\wedge\alpha=0\), even before passing to cohomology. Consequently \(M_F[\alpha\wedge x]=0\), proving the claim. \(\square\)

## Consequence

* A single ansatz \(F=\ell\wedge\omega^s\) always gives a singular residual map, even when \(\omega\) has maximal rank. The special case \(\ell=0\) is immediate; otherwise take \(W=\langle\ell\rangle\).
* More generally, every ansatz

    \[
    F=\sum_{j=1}^{r}\ell_j\wedge\omega_j^s,
    \qquad r\leq q-2,
    \]

    is singular, regardless of the ranks or mutual positions of the two-forms. Use \(W=\operatorname{span}\{\ell_1,\ldots,\ell_r\}\), whose dimension is at most \(r\); the zero-dimensional case gives \(F=0\). The same statement holds with arbitrary \((q-1)\)-forms in place of \(\omega_j^s\).
* If \(q\geq5\), every perturbation in the spectator ideal \(T\wedge\Lambda^{q-1}V\) fails. Its kernel contains the whole nonzero sector \(R_A\otimes R_B\otimes R_D\) of degree \(q-1\), multiplied by \(\Lambda^2T\).
* A sum of perturbations supported separately in \(A,B,D\) induces the zero operator: every degree-\(q\) form on a large block is proportional to its volume, which annihilates every positive-degree representative on that block.

Thus an invertible perturbation expressed as a sum of linear-factor terms requires at least \(q-1\) independent linear factors. This is only a necessary condition.

## Saturated block obstruction

**Proposition.** If \(F\in X\wedge\Lambda^{q-1}V\) for one complete large block \(X\in\{A,B,D\}\), then the residual nullity is at least \(q^3\).

For example, when \(X=D\), every term of \(F\) has positive \(D\)-degree. It therefore kills the entire source sector

\[
A\otimes B\otimes\Lambda^{q-1}D\otimes\Lambda^0T
\subset H^{q+1}.
\]

Every product either vanishes in the exterior algebra or reaches the full \(D\)-degree \(q\), which is exact. The displayed sector has dimension \(q\cdot q\cdot\binom q{q-1}=q^3\). Permuting the three large blocks proves the other cases.

This conclusion goes beyond the low-dimensional factor-space proposition: the complete block has dimension \(q\). In particular, a sum \(\sum_{j=1}^q d_j\wedge\eta_j\), with every \(d_j\in D\) and arbitrary \((q-1)\)-forms \(\eta_j\), still cannot give an invertible residual map.

## Quantitative special case

Suppose \(F=\ell\wedge\eta\), where \(\eta\in\Lambda^{q-1}V\), and the projection of \(\ell\) to \(T\) is nonzero. A change of spectator basis, allowing a spectator vector to be shifted by a vector of \(A\oplus B\oplus D\), fixes \(C_0\) and puts \(\ell\) in a spectator direction. Consequently

\[
\dim\bigl(\ell H^q\bigr)
=[z^q]\bigl((1+z)^q-1-z^q\bigr)^3(1+z)
=\binom{3q+1}{q}-3\binom{2q+1}{q}+3(q+1).
\]

This is a lower bound on \(\dim\ker M_F\). The simplification holds because a factor \(z^q\) in one large block would need at least degree one from each of the other two blocks, and therefore cannot contribute at degree \(q\).

For comparison,

\[
\dim H^{q+1}
=\binom{3q+2}{q+1}-3\binom{2q+2}{q+1}+3(q+2).
\]

## Boundary of the argument

The proof requires \(k\leq q-2\), so that the multiplier has degree at least three and may have positive degree in every large block. It does **not** extend automatically to \(k=q-1\). A degree-two multiplier cannot belong to \(H\), whose smallest nonzero degree is three.

Projecting an arbitrary \(\alpha\wedge x\) onto residual monomials is not a substitute: on arbitrary cochains the projection is not an exterior-module map, because a discarded term with block degree zero can acquire positive block degree under multiplication. Thus \(F\wedge\alpha\wedge x=0\) need not imply that \(F\) kills the projection. Any strengthening at \(k=q-1\) needs a separate cocycle or cancellation argument.

No case search, accepted-certificate replay, input edit, or commit was used for this note.
