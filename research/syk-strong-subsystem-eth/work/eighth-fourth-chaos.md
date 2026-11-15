# Fourth Gaussian chaos of the eighth current

Status: the fourth Gaussian chaos of the eighth current is negligible at scale $L^{-3}$ after compression to any fixed broad central band. A connected-support coefficient bound reduces its Clifford-degree-eight part to the completed four-vertex graph estimates. Two explicit central lifts handle Clifford degrees twelve and sixteen. No new coefficient enumeration or previously completed diagnostic was run. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. Retain

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad M=\binom L4,
\qquad z_{4,i}=-\frac12\operatorname{ad}_G^4\gamma_i,
\qquad Q_4=\sum_i z_{4,i}^2.
$$

Write $\Pi_k$ for Gaussian chaos projection and $\mathsf P_s$ for Clifford degree. Let

$$
q=\tau G^2,\qquad R=\mathsf P_4(G^2),\qquad
S_8=G^2-qI-R,
\qquad P_A=\mathbf1_{[-A,A]}(G).
$$

For every fixed $A<\infty$,

$$
\boxed{\quad
\|P_A(\Pi_4Q_4)P_A\|_{L^2(\mathrm{op})}
=O_A(L^{-7/2}).
\quad}
\tag{1}
$$

This is uniform on the full coherent broad band, not only on individual eigenstates. The other Gaussian chaoses of $Q_4$ are outside this note's scope.

## Coefficient bound by residual connectivity

Every nonzero monomial in a current column $z_{4,i}$ has a connected intersection graph of its four quartets, containing the root label $i$. The first commutator requires its quartet to contain $i$; each subsequent nonzero commutator intersects the support obtained so far. In $z_{4,i}^2$, the two branches meet at $i$, so all eight quartet occurrences have connected intersection graph. Identifying the paired quartets in a Wick contraction preserves this property.

The fourth Gaussian chaos leaves four unpaired quartets and two summed paired quartets. At fixed Clifford output degree, its coefficient is an orthogonally covariant symmetric polynomial in four four-forms, constructed from metric contractions and exterior multiplication. No Levi-Civita tensor occurs. Thus it is a finite sum of loopless multigraph contractions on the four residual vertices; a contraction within one alternating four-form vanishes. If the output degree is $s$, the graph has $(16-s)/2$ edges, with multiplicity, and maximum degree four.

Let a residual contraction graph have $c$ connected components. Choose distinct labels for its edges and free output slots. The fixed residual components then have disjoint label unions. The two summed quartets must join those $c$ components into one connected set family. More generally, adding $p$ four-element sets to $c$ fixed components in a connected configuration introduces at most

$$
4p-(c+p-1)=3p-c+1
$$

new labels. One way to see this is to collapse each fixed component to one node in the set-label incidence graph: connecting $c+p$ nodes consumes at least $c+p-1$ incidences beyond the first appearance of a new label. For $p=2$, the bound is $7-c$.

Every word coefficient is bounded by $CM^{-4}$, and the root sum has at most $32$ choices once the supports are fixed. Consequently the coefficient of a fixed fourth-chaos Wick monomial is bounded by $CL^{7-c}M^{-4}$. The normalized four-form graph itself has coefficient scale $M^{-2}$. Its deterministic multiplier therefore satisfies

$$
\boxed{\qquad
|\lambda_{\mathcal G,L}|\le C L^{7-c}M^{-2}
=O(L^{-1-c}).
\qquad}
\tag{2}
$$

All word, Wick, orientation, and root multiplicities are bounded constants. Repeated paired quartets or coincidences with residual quartets reduce the fresh-label count and obey the same bound.

The component-dependent estimate applies to the invariant graph coefficients themselves. On the distinct-label pattern just chosen, every contraction yielding the prescribed output must follow exactly the graph edges. Its nonzero coefficient extracts that graph tensor with an integer normalization independent of $L$. A graph with a sign-reversing symmetry is the zero tensor and may be omitted. Hence no dimension-dependent basis inversion is used in (2). As in the retained [four-vertex operator proof](sixth-fourth-chaos-operator.md), repeated numerical labels are already included in the resulting tensor identities.

## The two high Clifford degrees

Put

$$
V_8=\mathsf P_8\sum_i d_i[G,d_i],\qquad d_i=\partial_iG,
\qquad F_4=\Pi_4\frac{\{G,V_8\}}2.
$$

The retained [central-lift identity](sixth-fourth-chaos-lift.md) gives

$$
\|V_8\|_{L^p(\mathrm{op})}=O_p(L^{-1/2}),
\qquad
\|P_AF_4P_A\|_{L^2(\mathrm{op})}=O_A(L^{-1/2}),
\tag{3}
$$

and the exact identity

$$
\mathsf P_{12}G^4
=6\mathsf P_{12}(RG^2)-2\mathsf P_{12}(GV_8).
\tag{4}
$$

The polynomial $V_8$ is pure third Gaussian chaos and its three-quartet contraction graph is the connected two-edge path.

At output degree sixteen, no metric contraction remains between the four residual four-forms. The unique invariant is their exterior fourth power. At degree twelve, there are two edges. The disjoint-edge graph vanishes, since a single contraction of two identical four-forms is the exterior square of an odd three-form. The two surviving graph types are the two-edge path with one isolated vertex and the double edge with two isolated vertices. Their tensors are respectively fixed nonzero multiples of $\mathsf P_{12}(GV_8)$ and $\mathsf P_{12}(RG^2)$.

It follows exactly that there are deterministic real coefficients $\alpha_L,\beta_L,\gamma_L$ such that

$$
\begin{aligned}
\mathsf P_{16}\Pi_4Q_4&=\alpha_L\mathsf P_{16}G^4,\\
\mathsf P_{12}\Pi_4Q_4&=\beta_L\mathsf P_{12}(GV_8)
+\gamma_L\mathsf P_{12}(RG^2).
\end{aligned}
\tag{5}
$$

Their component counts are respectively four, two, and three. Thus (2) gives

$$
|\alpha_L|=O(L^{-5}),\qquad
|\beta_L|=O(L^{-3}),\qquad
|\gamma_L|=O(L^{-4}).
\tag{6}
$$

No exact coefficient evaluation is needed for the estimate. These bounds apply in the graph basis displayed in (5), rather than in a basis that mixes connected-component types.

## A central fourth-power lift

The pure fourth Gaussian chaos of $G^4$ has bounded broad-central norm:

$$
\boxed{\qquad
\|P_A\Pi_4(G^4)P_A\|_{L^p(\mathrm{op})}=O_{A,p}(1)
\qquad}
\tag{7}
$$

for every fixed finite $p$. Indeed, signed-permutation covariance and real Hermiticity give

$$
\Pi_2(G^4)=a_L(q-1)I+b_LR+c_LS_8,
\qquad |a_L|+|b_L|+|c_L|=O(1).
\tag{8}
$$

For the bound on these coefficients, fix the two residual quartets. One paired quartet is summed, giving at most $M$ choices with word coefficient $CM^{-2}$. Relative to the normalized quadratic coefficient $M^{-1}$, this is $O(1)$. Wick multiplicities are bounded. The scalar mean $\mathbb EG^4$ is also $O(1)$: its three Wick pairings are averages of products of Clifford unitaries, each of norm one. It is scalar by the same symmetry.

Now $G^4=\Pi_4(G^4)+\Pi_2(G^4)+\mathbb EG^4$, while

$$
\|P_AG^4P_A\|\le A^4,
\qquad q=O_{L^p}(1),\quad
\|R\|_{L^p}=O_p(L^{-1/2}),\quad
\|P_AS_8P_A\|_{L^p}=O_{A,p}(1).
$$

These facts prove (7). The Gaussian projection is taken before compression throughout this argument.

Define the pure-fourth-chaos Hermitian lift

$$
E_L=\alpha_L\Pi_4(G^4)
+(\beta_L+2\alpha_L)F_4
+(\gamma_L-6\alpha_L)\mathsf P_{12}(RG^2).
\tag{9}
$$

Equations (4)–(5) give

$$
\mathsf P_{16}E_L=\mathsf P_{16}\Pi_4Q_4,
\qquad
\mathsf P_{12}E_L=\mathsf P_{12}\Pi_4Q_4.
\tag{10}
$$

The last term is pure fourth Gaussian chaos: a pair contraction leaves at most two quartets and hence Clifford degree at most eight. Also, bounded fixed-degree Clifford projection and Hölder give

$$
\|\mathsf P_{12}(RG^2)\|_{L^2(\mathrm{op})}
\le C\|R\|_{L^6}\|G\|_{L^6}^2
=O(L^{1/2}).
\tag{11}
$$

Combining (3), (6), (7), and (11) proves

$$
\boxed{\qquad
\|P_AE_LP_A\|_{L^2(\mathrm{op})}=O_A(L^{-7/2}).
\qquad}
\tag{12}
$$

## Clifford degree eight

The degree-eight residual graphs have four vertices and four edges. Their complete classification and normalized tensor bounds are already proved in [sixth-fourth-chaos-operator.md](sixth-fourth-chaos-operator.md). Equation (2) supplies one additional factor $L^{-1}$ compared with that sixth-current argument.

For completeness, the bounds needed here are:

| Residual graph class | Component count $c$ | Pure fourth-chaos tensor norm | Multiplier from (2) | Contribution |
| --- | ---: | ---: | ---: | ---: |
| Connected four-edge graph | 1 | $O(L^{-3/2})$ | $O(L^{-2})$ | $O(L^{-7/2})$ |
| Two double-edge components | 2 | $O(L^{-1})$ | $O(L^{-3})$ | $O(L^{-4})$ |
| Three-vertex component and an isolated vertex | 2 | $O(L^{-1/2})$ | $O(L^{-3})$ | $O(L^{-7/2})$ |
| Four parallel edges and two isolated vertices | 3 | $O(L^{-1})$ | $O(L^{-4})$ | $O(L^{-5})$ |

The other $2+2$ edge partition, with multiplicities one and three, vanishes by odd exterior-square antisymmetry. The connected triangle-pendant tensor also vanishes; the other four connected shapes have the stated bound. All these statements concern complete tensor contractions, including repeated numerical labels.

Thus

$$
\boxed{\qquad
\|\mathsf P_8\Pi_4Q_4\|_{L^2(\mathrm{op})}
=O(L^{-7/2}).
\qquad}
\tag{13}
$$

The retained connected-graph proof also gives

$$
\|\mathsf P_8F_4\|_{L^2(\mathrm{op})}=O(L^{-3/2}),
\qquad
\|\mathsf P_4F_4\|_{L^2(\mathrm{op})}=O(L^{-2}),
\qquad \mathsf P_0F_4=0.
\tag{14}
$$

The lower-grade pieces of $\Pi_4(G^4)$ satisfy the elementary support bound

$$
\|\mathsf P_s\Pi_4(G^4)\|_{L^2(\mathrm{op})}
=O(L^{-4+s/2}),\qquad s=0,4,8.
\tag{15}
$$

Indeed, four quartets with output degree $s$ have union size at most $(16+s)/2$. Wick orthogonality gives Hilbert–Schmidt square $O(L^{-8+s/2})$, and the supplied fixed-even-degree coefficient inequality costs $L^{s/4}$ in norm. Equations (6), (9), and (14)–(15) show that every Clifford degree at most eight introduced by $E_L$ is $O(L^{-9/2})$ or smaller.

## Scalar and degree-four component

Ignoring the component count only weakens (2): the two paired quartets introduce at most six fresh labels. Every residual coefficient of $\Pi_4Q_4$ is therefore bounded by $CL^6M^{-4}$. The four residual quartets have union size at most $(16+s)/2$, so

$$
\mathbb E\|\mathsf P_s\Pi_4Q_4\|_{2,\tau}^2
\le C_sL^{8+s/2}L^{12}M^{-8}
=O(L^{-12+s/2}).
$$

For $s=0,4$, the fixed-degree coefficient inequality gives

$$
\|\mathsf P_0\Pi_4Q_4\|_{L^2(\mathrm{op})}=O(L^{-6}),
\qquad
\|\mathsf P_4\Pi_4Q_4\|_{L^2(\mathrm{op})}=O(L^{-4}).
\tag{16}
$$

The difference $\Pi_4Q_4-E_L$ has only degrees zero, four, and eight by (10). Equations (13)–(16) bound its full-space norm by $O(L^{-7/2})$. Combining this with the broad-central lift (12) proves (1). No non-scalar positive remainder is discarded.
