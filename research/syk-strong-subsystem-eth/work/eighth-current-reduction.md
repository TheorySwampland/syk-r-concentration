# Eighth current with its positive odd-current correction

Status: every Gaussian chaos of the eighth current is controlled uniformly on fixed broad central bands. The resulting limit retains one explicit positive term: $L^3Q_4=10485760I+3840L V_8^2+O_{L^2}(L^{-1/2})$ after broad-band compression. Thus scalar eighth-current concentration is reduced to the same full odd-current column already isolated in the cubic sixth-transfer theorem. No scalar limit or strong subsystem ETH conclusion is claimed without that additional estimate. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. This note combines the completed highest-chaos theorem with the new mean, second-, fourth-, and sixth-chaos estimates. No previously completed graph or coefficient calculation was rerun.

## Broad central theorem

Let $G$ be variance-one quartic Gaussian SYK on $L$ Majoranas. Set

$$
z_{4,i}=-\frac12\operatorname{ad}_G^4\gamma_i,
\qquad Q_4=\sum_i z_{4,i}^2,
\qquad d_i=\frac12[\gamma_i,G],
\qquad V_8=\mathsf P_8\sum_i d_i[G,d_i].
$$

The operator $V_8$ is Hermitian and pure third Gaussian chaos. For every fixed $A<\infty$, put $P_A=\mathbf1_{[-A,A]}(G)$. Then

$$
\boxed{\quad
\left\|P_A\left(L^3Q_4-10485760I-3840L V_8^2\right)P_A\right\|_{L^2(\mathrm{op})}
=O_A(L^{-1/2}).
\quad}
\tag{1}
$$

This estimate includes arbitrary coherent vectors in the broad band. The positive term is

$$
P_AV_8^2P_A=(V_8P_A)^\dagger(V_8P_A),
\tag{2}
$$

so it retains transitions outside the band. It is not replaced by $(P_AV_8P_A)^2$.

The same random operator remainder controls every exact eigenspace in that band. Writing $P_E$ for the entire eigenspace at energy $E$,

$$
\boxed{\quad
\sup_{E\in\operatorname{spec}(G)\cap[-A,A]}
\left\|P_E\left(L^3Q_4-10485760I-3840L V_8^2\right)P_E\right\|
=O_{L^2,A}(L^{-1/2}).
\quad}
\tag{3}
$$

An empty supremum is zero.

## Gaussian component proof

The ordinary degree-eight polynomial $Q_4$ has Gaussian chaoses $0,2,4,6,8$. The completed estimates are:

| Gaussian component | Established estimate |
| --- | --- |
| $\Pi_0Q_4$ | $(10485760L^{-3}+O(L^{-4}))I$ |
| $\Pi_2Q_4$ | $\|P_A\Pi_2Q_4P_A\|_{L^2}=O_A(L^{-7/2})$ |
| $\Pi_4Q_4$ | $\|P_A\Pi_4Q_4P_A\|_{L^2}=O_A(L^{-7/2})$ |
| $\Pi_6Q_4$ | $P_A\Pi_6Q_4P_A=3840L^{-2}P_AV_8^2P_A+O_{L^2,A}(L^{-7/2})$ |
| $\Pi_8Q_4$ | $\|\Pi_8Q_4\|_{L^2(\mathrm{op})}=O(L^{-7/2})$ |

The [mean calculation](eighth-current-mean.md) uses the retained rooted moment recurrence, whose fourth value is $a_4=640$. Thus $16^4a_4/4=10485760$. It also identifies the exact constant Gaussian column regression $\Pi_0z_{4,i}=-2j_L\gamma_i/L$, where $j_LI=\mathbb EQ_2$. That regression is retained; its square is not the entire current mean.

The [second-chaos proof](eighth-current-second-chaos.md) gives the exact invariant form

$$
\Pi_2Q_4=4m_{4,L}(q-1)I+b_{4,L}R+b_{8,L}S_8,
$$

where $q=\tau G^2$, $R=\mathsf P_4G^2$, $S_8=G^2-qI-R$, and $m_{4,L}I=\mathbb EQ_4$. Connected-support counting gives $b_{4,L}=O(L^{-3})$ and $b_{8,L}=O(L^{-4})$. The known bound $R=O_{L^p}(L^{-1/2})$ and bounded central $G^2$ then give the stated rate.

The [fourth-chaos proof](eighth-fourth-chaos.md) controls the four-vertex contraction graphs and constructs explicit central lifts for Clifford degrees twelve and sixteen. It leaves no positive or unestimated term.

The [sixth-chaos proof](eighth-sixth-chaos.md) treats all six-vertex invariant components. Two separate three-vertex paths produce $\Pi_6\mathsf P_{16}(V_8^2)$. A new exact one-pair Wick calculation gives its multiplier

$$
\frac{320\binom{L-20}{2}+O(L)}{\binom L4}
=3840L^{-2}+O(L^{-3}).
\tag{4}
$$

Its leading coefficient is positive. All other top-degree components have a bounded central Hamiltonian lift or sufficient tensor decay. The [residual graph proof](eighth-sixth-residual-graph.md) treats the remaining Clifford degrees. In particular, the only connected degree-twelve graph that fails the available grouped score has zero leading Wick coefficient, separately for each of the eighteen possible retained labels of the paired quartet. This supplies its missing power.

Finally, the retained [odd-current square reduction](odd-tree-square-reduction.md) gives

$$
\|V_8^2-\Pi_6\mathsf P_{16}(V_8^2)\|_{L^p(\mathrm{op})}=O_p(L^{-2}).
$$

Substitution in (4) costs $O(L^{-4})$. The [highest-chaos theorem](eighth-highest-chaos.md) already controls the eighth Gaussian chaos globally. Summing the five rows and multiplying by $L^3$ proves (1).

The reusable [Wick component lemma](current-wick-component.md) states that a $c$-component residual graph in $\Pi_{2j}Q_r$, normalized with its $2j$ Gaussian fields, has coefficient $O(L^{-(r-j+c-1)})$. It explains both the extra decay in the fourth-chaos argument and the allowed $L^{-2}$ coefficient of the two-path square in the sixth chaos. The coefficient count alone supplies no operator smallness for that square.

## Precise scalar-limit criterion

For the broad coherent band, (1) and positivity show that

$$
\|P_A(L^3Q_4-10485760I)P_A\|\longrightarrow0
\quad\Longleftrightarrow\quad
\|\sqrt L\,V_8P_A\|\longrightarrow0
\tag{5}
$$

in probability. For the maximum over exact eigenspaces, (3) instead gives

$$
\boxed{\quad
\sup_{|E|\le A}\|P_E(L^3Q_4-10485760I)P_E\|\longrightarrow0
\quad\Longleftrightarrow\quad
\sup_{|E|\le A}\|\sqrt L\,V_8P_E\|\longrightarrow0.
\quad}
\tag{6}
$$

The suprema in (6) are restricted to the spectrum. The broad-band column condition in (5) is stronger than the exact-eigenspace condition in (6); they are not identified with each other. Neither condition follows from controlling only $P_EV_8P_E$.

The established estimates are $\|V_8\|_{L^p}=O_p(L^{-1/2})$ and $\mathbb E\tau V_8^2=1536L^{-2}+O(L^{-3})$. They make the correction bounded globally and vanishing in normalized trace. They do not prove either column condition. The [central-lift boundary](odd-current-central-lift-obstruction.md) also remains applicable: the positive square cannot be removed by the simplest fixed-degree commutator or globally small anticommutator lift.

Equation (3) provides a uniform one-sided bound. The retained current row-column estimate gives

$$
L P_EV_8^2P_E\le(1024+O_{L^2,A}(L^{-1/2}))P_E
$$

with one scalar error uniform over the relevant eigenspaces, as proved for the same correction in [cubic-sixth-transfer-reduction.md](cubic-sixth-transfer-reduction.md). Consequently there is a nonnegative $r_L=O_{L^2,A}(L^{-1/2})$ such that simultaneously for every $|E|\le A$,

$$
(10485760-r_L)P_E
\le L^3P_EQ_4P_E
\le(14417920+r_L)P_E.
\tag{7}
$$

These bounds do not determine whether the correction vanishes or approaches either endpoint.

## Cancellation between two channel moments

One consequence retains useful moment information without discarding the positive term. Let $\Sigma_1$ and $\Sigma_3$ be the normalized single-Majorana and cubic-Majorana conjugation channels. Define their physical transfer moments at an exact energy $E$ by

$$
\mathcal M_{1,8}(E)=L^4\Sigma_1((G-E)^8),
\qquad
\mathcal M_{3,6}(E)=L^3\Sigma_3((G-E)^6).
$$

Expanding the fourth commutator at $P_E$ gives the exact compression identity

$$
P_E\mathcal M_{1,8}(E)P_E=4L^3P_EQ_4P_E.
$$

The [completed cubic sixth-transfer formula](cubic-sixth-transfer-reduction.md) has scalar term $2297856$ and correction $960L V_8^2$. Since $4\cdot3840=16\cdot960$, the same square cancels in the following combination:

$$
\boxed{\quad
\sup_{|E|\le A}
\left\|P_E\left[\mathcal M_{1,8}(E)
-16\mathcal M_{3,6}(E)-5177344I\right]P_E\right\|
=O_{L^2,A}(L^{-1/2}).
\quad}
\tag{8}
$$

The scalar is $4\cdot10485760-16\cdot2297856=5177344$. These are averaged conjugation-channel moments. Their scalar combination is not a full fixed-probe matrix-moment theorem and does not close either scalar channel moment separately.

## Record

The new finite calculations are retained with compact exact data:

* [Two-path one-pair coefficient](eighth_sixth_tree_coefficient.py) and [data](eighth-sixth-tree-coefficient.json).
* [Connected six-edge residual graph](eighth_sixth_connected_graph.py) and [data](eighth-sixth-connected-graph.json).
* [Denser residual graph family](eighth_sixth_lower_graph.py) and [data](eighth-sixth-lower-graph.json).

All computations are terminal. The new fourth-, sixth-, and lower-chaos notes plus the previously completed eighth-chaos theorem establish (1)–(3). The unresolved step is the specified positive odd-current column, which is shared with the cubic sixth-transfer problem; the original strong subsystem ETH target remains open.

The subsequent [Majorana-column projection](odd-current-majorana-projection.md) improves the positive-square cap to $768$ on the whole broad band. Thus the eighth-current upper constant in (7) improves to $13434880$, with the same scalar error scale and broad-band scope. This proven upper bound, without assuming a scalar eighth limit, supplies the sharper positive [current-dilation defect](current-dilation-defect.md).
