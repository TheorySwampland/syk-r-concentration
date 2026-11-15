# Fourth-chaos grade twelve and its central lift

Status: the degree-twelve Clifford component of the sixth current's fourth Gaussian chaos is nonzero. Its exact invariant decomposition is obtained below by a finite integer contraction count, and it can be removed by an operator that is negligible after broad-central compression at scale $L^{-2}$. Fresh degree-eight graph counts identify two additional nonzero connected graphs. The companion [operator proof](sixth-fourth-chaos-operator.md) controls all of them and closes the fourth Gaussian chaos. The new argument awaits independent review.

The completed combination of these component estimates is the [uniform sixth-current concentration theorem](sixth-current-concentration.md). That record is authoritative for the final broad-central limit; statements below about separate components describe this note’s proof scope.

The [entry](../ENTRY.md) was read in full. Use the notation of [sixth-current-lower-chaos.md](sixth-current-lower-chaos.md):
$M=\binom L4$, $d_i=\partial_iG$, $x_i=[G,d_i]$, $y_i=[G,x_i]$, $Q_3=\sum_i y_i^\dagger y_i$, and $R=\mathsf P_4(G^2)$. Let $\Pi_4$ denote Gaussian chaos and $\mathsf P_s$ Clifford degree. Statements below apply for sufficiently large $L$, on the full Clifford algebra before parity restriction.

## Exact degree-twelve identity

Define

$$
\alpha_L=-\frac{64(L^2-13L-170)}{M},
\qquad
\beta_L=\frac{384L^2-384L-73984}{M}.
$$

Then

$$
\boxed{\quad
\mathsf P_{12}\Pi_4Q_3
=\alpha_L\mathsf P_{12}(G^4)
+\beta_L\mathsf P_{12}(RG^2).
\quad}
\tag{1}
$$

In particular, this component is not identically zero. The right-hand operators are already pure fourth Gaussian chaos at Clifford degree twelve: contracting any pair of their four Gaussian coefficients leaves at most two quartets and hence Clifford degree at most eight.

### Exhaustive invariant reduction

After one Gaussian pair is contracted, the fourth-chaos coefficient is an orthogonally covariant symmetric fourth-degree polynomial in a four-form, with output an alternating twelve-form. The construction uses only Clifford multiplication, contraction of Majorana indices, and the metric on four-forms; it introduces no Levi-Civita tensor.

There are sixteen unpaired input indices and twelve alternating output indices. The four remaining input indices must be paired by two metric contractions. A contraction within one four-form vanishes. Up to permutation of the four identical factors, the possible two-edge graphs are:

* Two disjoint edges.
* A two-edge path and one isolated vertex.
* Two parallel edges and two isolated vertices.

The disjoint-edge tensor vanishes: it factors through $\sum_i(\partial_iG)\wedge(\partial_iG)$, and each three-form squares to zero in the exterior algebra. The other two tensors span the possible maps. They are independent, as the two coefficient witnesses below show. This argument is an exhaustive contraction classification, not a selection of likely leading graphs. Repeated numerical labels in the contracted tensor are included automatically.

The operators $\mathsf P_{12}G^4$ and $\mathsf P_{12}(RG^2)$ form a basis of these two maps. It therefore suffices to determine their two scalar coefficients.

### Finite coefficient certificate

Choose four distinct quartets with fourteen-label union. For a contracted quartet $K$, separate its labels into the fourteen-label union and its fresh complement. The coefficient depends only on the retained subset and the fresh-label count. All retained subsets of sizes zero through four are enumerated in the retained [exact script](sixth_fourth_grade_probe.py).

The script computes $y_i=-\tfrac12\operatorname{ad}_G^3\gamma_i$. For each unordered triple of quartet labels it sums the distinct orderings, with nested commutator coefficient $-4$ and exact Clifford multiplication sign. It then uses $Q_3=-\sum_i y_i^2$. Contracting $g_K^2$ has weight one when $K$ is distinct from the four residual quartets; if it equals one of them, the resulting cubic Gaussian factor supplies Wick weight three. This enumerates every one-pair contraction.

The exact counts are as follows, before multiplication by $M^{-3}$. Here $n=L-14$.

| Residual overlap | Coefficient of the fourth-chaos Wick monomial | Coefficient in $M^2G^4$ | Coefficient in $M^2RG^2$ |
| --- | --- | --- | --- |
| Two-edge path plus isolated vertex | $79872-8192n-1024\binom n2$ | $8$ | $0$ |
| Double edge plus two isolated vertices | $-223232-18432n$ | $-24$ | $-4$ |

The finite enumeration is a polynomial certificate for all $L$, not a fit at selected dimensions. Connectivity allows at most two fresh labels in the path case and one in the double-edge case. All fresh-label choices are counted exactly by the indicated binomial factors. Solving the displayed two-by-two system gives (1).

The [retained integer data](sixth-fourth-grade-probe.json) also include shared labels of multiplicity three and four. For example, the triple-label/internal-pair configuration has coefficient
$-30720-32768(L-13)-2048\binom{L-13}{2}$,
and the same coefficients $\alpha_L,\beta_L$ reproduce it exactly. Disjoint-edge and triple-label/pendant configurations cancel after summation over $K$. These additional cases are checks on the finite contraction implementation; the spanning argument above is what makes the two basis counts complete.

Reproduce this new count with:

    uv run --no-project python research/syk-strong-subsystem-eth/work/sixth_fourth_grade_probe.py

No matrix diagonalization is involved.

## A useful factor of the Hamiltonian

Put

$$
V_8=\mathsf P_8\sum_i d_i x_i.
$$

The leading Clifford part of $x_i$ is
$-2\mathsf P_5\sum_jd_jH_{ij}$, where $H_{ij}=\partial_jd_i$. Moving the quadratic factor past a cubic changes only lower degree. Hence

$$
V_8=-2\mathsf P_8(d_{\rm row}H d_{\rm col}),
\qquad
\|V_8\|_{L^p(\mathrm{op})}=O_p(L^{-1/2})
\tag{2}
$$

for every fixed $p$, by the established Hessian and gradient-column bounds. The operator $V_8$ is Hermitian and is pure third Gaussian chaos: an internal Gaussian pair contraction would leave only one quartet, which cannot produce Clifford degree eight.

The number-operator product rule gives an exact identity

$$
\boxed{\quad
\mathsf P_{12}G^4
=6\mathsf P_{12}(RG^2)-2\mathsf P_{12}(GV_8).
\quad}
\tag{3}
$$

To derive it, use
$\mathcal N(G^4)=16G^4+2\sum_i\sum_{a+b+c=2}G^ad_iG^bd_iG^c$.
At degree twelve, reordering the six words gives
$6(\sum_i d_i^2)G^2+4G\sum_i d_ix_i$.
The lower-current commutators introduced by these reorderings have degree at most ten. Substitute $\sum_i d_i^2=-4qI-2R$ and compare degree twelve on both sides. The finite basis diagnostic also verifies (3).

The leading $L^{-2}$ coefficients of $RG^2$ cancel in (1) after using (3):

$$
\mathsf P_{12}\Pi_4Q_3
=\frac{4608L-8704}{M}\mathsf P_{12}(RG^2)
+\frac{128(L^2-13L-170)}{M}\mathsf P_{12}(GV_8).
\tag{4}
$$

This exposes a Hamiltonian factor rather than a small full-space norm for the second term.

## Centrally negligible lift

Let

$$
F_4=\Pi_4\left(\frac12\{G,V_8\}\right).
$$

It is Hermitian, has only Clifford degrees four, eight, and twelve, and has the same degree-twelve part as $GV_8$. Define

$$
E_L=
\frac{4608L-8704}{M}\mathsf P_{12}(RG^2)
+\frac{128(L^2-13L-170)}{M}F_4.
\tag{5}
$$

Then $\mathsf P_{12}E_L=\mathsf P_{12}\Pi_4Q_3$ exactly, while for every fixed broad band $P_{R_0}=\mathbf1_{[-R_0,R_0]}(G)$,

$$
\boxed{\quad
\|P_{R_0}E_LP_{R_0}\|_{L^2(\mathrm{op})}
=O_{R_0}(L^{-5/2}).
\quad}
\tag{6}
$$

For the first term, bounded fixed-degree projection and $\|R\|_{L^p}=O(L^{-1/2})$, $\|G\|_{L^p}=O(\sqrt L)$ give
$\|\mathsf P_{12}(RG^2)\|_{L^2}=O(L^{1/2})$.
Its coefficient is $O(L^{-3})$.

For the second term, the unprojected anticommutator has broad-central norm at most $R_0\|V_8\|=O(L^{-1/2})$. Its only lower Gaussian chaos is second. The one-cross-contraction Wick formula and the connected-support count give

$$
\Pi_2\left(\frac12\{G,V_8\}\right)
=c_{4,L}R+c_{8,L}S_8,\qquad
c_{4,L}=O(L^{-1}),\quad c_{8,L}=O(L^{-2}).
\tag{7}
$$

There is no scalar Clifford component because multiplying degrees four and eight cannot produce degree zero. Only cross contractions with the external $G$ occur, since $V_8$ is pure third chaos. Its three-quartet connected graph has at most three fresh labels when the residual quartets overlap in two labels, and at most two when it must connect disjoint residual quartets. This proves the two bounds in (7), exactly as in the lower-chaos note. Its broad-central norm is $O(L^{-3/2})$, so $\|P_{R_0}F_4P_{R_0}\|_{L^2}=O(L^{-1/2})$. Multiplication by $O(L^{-2})$ completes (6).

The lift does not introduce a new low-degree obstacle. The fourth-chaos degree-four part of $\{G,V_8\}/2$ has normalized Hilbert–Schmidt square $O(L^{-6})$ by the four-quartet union bound, and hence operator norm $O_{L^2}(L^{-2})$. After the coefficient in (5) this is $O(L^{-4})$. The scalar part is zero.

It follows that the remaining fourth-chaos problem can be written as a Clifford-degree-eight estimate for
$\mathsf P_8(\Pi_4Q_3-E_L)$.
The scalar and degree-four parts are already negligible, and the removed degree-twelve part is represented by (5)–(6). The companion [operator proof](sixth-fourth-chaos-operator.md) supplies the degree-eight estimate.

## Fresh connected degree-eight count

For four distinct residual quartets with eight output labels and a twelve-label union, the leading overlap graph has four edges on four vertices. The following new exact counts retain all choices of the paired quartet $K$. Let $n=L-12$; the table lists the coefficient of $\binom n3$, before $M^{-3}$.

| Connected graph | Coefficient of $\binom n3$ |
| --- | --- |
| Four-cycle | $-1536$ |
| Triangle with a pendant | $0$ |
| Double edge with opposite pendants | $-448$ |
| Double edge with both pendants at one endpoint | $-512$ |
| Double edge with a two-edge attached chain | $256$ |

These are the five connected loop-free multigraphs with four vertices, four edges, and vertex degree at most four. The triangle-pendant tensor vanishes. The last two nonzero graphs are additional to those retained by the fourth-current operator proof. They cannot be discarded by a generic connected-graph slogan.

The [complete polynomial data](sixth-fourth-grade8-probe.json) include coefficients for every fresh-label count. Reproduce the new degree-eight count with:

    uv run --no-project python research/syk-strong-subsystem-eth/work/sixth_fourth_grade_probe.py --grade8

Those counts concern $\Pi_4Q_3$ before subtracting the lift (5). The [complete fourth-chaos operator proof](sixth-fourth-chaos-operator.md) accounts for that subtraction, every disconnected contraction, and repeated-label invariant terms. The diagnostic identifies concrete surviving graphs; the operator proof supplies their uniform bounds.
