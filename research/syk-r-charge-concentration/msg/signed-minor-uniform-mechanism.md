# Signed minor uniform mechanism

Date: 2026-10-07. Status: terminal bounded test. The unit entry, input guide, and complete fixed RC statement were read. The Markdown style skill is applied. No numerical rank scan, parameter sweep, certificate replay, or aggregate edit was performed.

The direct route did not produce a uniform noncancelling minor construction. A small arithmetic extension of the archived principal-minor parity observation does survive the actual incoming quotient: throughout the symmetric critical family, **every target-size minor, including nonprincipal minors, has even integer coefficients**. Consequently no choice of genuine coefficient weights can isolate one raw determinant term at that target size. This concerns an allowed zero-index endpoint, not a rank required by fixed RC or GCW.

## Actual quotient obstruction

Fix odd $q\ge3$ and set

$$
N=3q+2,\qquad p=q+1,\qquad
M=\binom Np=2\binom Nq,\qquad r=M-N.
$$

Work first over $R=\mathbb Z[c_S:|S|=q]$, with universal exterior form $C=\sum_Sc_Se_S$. In increasing support bases put

$$
T_C:V\longrightarrow\Lambda^pV,\quad v\longmapsto C\wedge v,
\qquad
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}}.
$$

Since $p$ is even, $A_C$ is a symmetric $M\times M$ matrix. Its diagonal is zero because every support basis monomial squares to zero. The relation $C^2=0$ holds over $R$ and gives $A_CT_C=0$. All these matrices retain the same variable $c_S$ wherever that coefficient occurs.

Reduce over $K=\mathbb F_2(c_S)$. The incoming matrix has rank $N$ over $K$. Indeed, choose two disjoint $q$-sets $A,B$ and specialize $C=e_A+e_B$. The $N$ rows

$$
\mathcal I=
\{A\cup\{v\}:v\notin A\}
\sqcup
\{B\cup\{a\}:a\in A\}
$$

of $T_C$ give a signed permutation matrix on its $N$ columns. This is invertible over every field, including characteristic two.

Thus the actual incoming image has dimension $N$, and $A_C$ descends to an alternating bilinear form on

$$
Q_K=\Lambda^pK^N/\operatorname{im}T_C,
\qquad \dim Q_K=r.
$$

Here $M$ is even and $N$ is odd, so $r$ is odd. An alternating form has even rank over any field. Therefore

$$
\operatorname{rank}_K A_C\le r-1.
\tag{1}
$$

Every $r\times r$ minor consequently vanishes in $\mathbb F_2[c_S]$. Equivalently, for **every** row set and column set of cardinality $r$,

$$
\det (A_C)_{I,J}\in2\mathbb Z[c_S].
\tag{2}
$$

This proof assumes neither characteristic-zero exactness nor the desired outgoing rank. The incoming image was removed before the odd-dimensional alternating-form obstruction was applied.

The statement also has a literal quotient-matrix version. Localize at the incoming minor $P_{\mathcal I}=\det(T_C)_{\mathcal I}$, whose reduction modulo two is nonzero. The incoming image is then a direct summand and its quotient is free of odd rank $r$. In any basis obtained over this localization, the descended symmetric form has diagonal in $2R[P_{\mathcal I}^{-1}]$, because

$$
v^{\mathsf T}A_Cv=2\sum_{i<j}(A_C)_{ij}v_iv_j.
$$

Its determinant vanishes modulo two. Clearing these denominators preserves the divisibility assertion. An arbitrary characteristic-zero basis change can divide by two and hide this visible divisibility, so (2) is not a claim about arbitrary rescaled formulas.

## Consequence for coefficient weight

Expand one of the minors in (2) in its original exterior entries:

$$
\det (A_C)_{I,J}
=\sum_{\gamma}a_\gamma c^\gamma,
\qquad
a_\gamma=\sum_{\sigma:\,\gamma_\sigma=\gamma}\epsilon_\sigma,
\qquad \epsilon_\sigma\in\{1,-1\}.
$$

Every $a_\gamma$ is even. Since $1\equiv-1\pmod2$, the number of raw determinant permutations in each coefficient-multiset fiber is also even. Every nonempty fiber therefore contains at least two permutations.

For arbitrary weights $w_S$ on the genuine shared coefficients, including weights that are not sums of underlying vertex weights, all permutations in one fiber have weight $\sum_S\gamma(S)w_S$. Thus **no such valuation can produce a unique minimum raw determinant permutation for any target-size row and column choice in this family**. Choosing a different coordinate complement to the incoming image cannot supply such a raw minor.

This does not show that the signed fiber sum is zero. A coefficient $\pm2$, or another nonzero even coefficient, is completely compatible with (2). The surviving constructive task is precisely to prove a nonzero signed sum, possibly after the normalization by two; uniqueness of an uncollected term is too strong.

For the unnormalized polynomial $\Delta_q$ in the archived [actual-quotient factorization](uniform-determinant-progress.md), the same argument yields

$$
\Delta_q\in2\mathbb Z[c_S].
\tag{3}
$$

Indeed, that factorization is $J(A_C)=\Delta_q PP^{\mathsf T}$ with $P=\bigwedge^NT_C$. The incoming coordinate $P_{\mathcal I}$ above has the coefficient $\pm1$ of $c_A^{2q+2}c_B^q$: achieving the maximal $c_A$ exponent forces every column outside $A$, after which the remaining $q$ columns force $c_B$. Hence $P_{\mathcal I}$ is primitive and nonzero modulo two. The factorization gives $\Delta_q\in\mathbb Q[c_S]$, Gauss's lemma gives $\Delta_q\in\mathbb Z[c_S]$, and reduction of $J_{\mathcal I,\mathcal I}=\Delta_qP_{\mathcal I}^2$ modulo two proves (3). No nonvanishing or exact two-adic order of $\Delta_q$ is asserted.

## Scope and archive comparison

Here

$$
p=q+1=(N-q)/2.
$$

This is the lower endpoint of the closed GCW window and lies in the zero-index residue. Characteristic-zero vanishing there is an optional stronger seed condition. Neither fixed RC nor GCW requires that vanishing. In particular, the characteristic-two quotient kernel in (1) is not evidence against either conjecture over $\mathbb C$.

The same parity mechanism gives no obstruction in a required lower degree $N>q+2p$: the relevant exterior-multiplication matrix is rectangular. Replacing it by a symmetric off-diagonal block matrix doubles its rank and imposes no parity constraint on the original rank. No valid lower-window extension was found. For comparison, when $N=2q$ and $p=1$, two disjoint volume colors give an $N$-minor with unique coefficient $\pm1$ of $c_A^qc_B^q$; this degree is strictly below the window for every odd $q\ge3$. Unique-term certificates therefore remain available in some required degrees.

The initial volume-pivot and additive-weight calculations were independently derived, then found already fully covered by the archive. They are not additional results of this test.

* [Raw matching probe](matching-probe.md) already gives the full-support acyclic-matching limitation and the distinction between an exponent vector and its signed coefficient sum.
* [Repeated coefficient labels](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/generic-minors-matching.md) already proves full-star cancellation, balanced-cycle signs, and even coefficients for odd-order **principal** symmetric minors. Equation (2) extends that last observation to every target-size nonprincipal minor by using the actual incoming image.
* [Universal wedge minors](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/generic-minors.md) already supplies exact volume cancellation, its quadratic transferred differential, and literal minor lifting. The [local band calculation](local-band-construction.md) and [boundary closure analysis](local-band-boundary-closure.md) retain the resulting boundary operators; the transfer formula alone does not close an induction.
* [Uniform color weight](uniform-color-weight.md) already supplies a sufficient strict shared-color weight criterion and exact repeated-color obstructions. The [ballot valuation analysis](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/ballot-valuations-and-cancellation.md) gives related divisibility and higher-correction obstructions in its separate determinant model.

One delegated analytical check verified (1)–(3), including the localization caveat. This is not a new whole-source review campaign. The bounded route closes here: no all-size nonzero signed coefficient, required lower-window rank implication, or generic counterexample was obtained.
