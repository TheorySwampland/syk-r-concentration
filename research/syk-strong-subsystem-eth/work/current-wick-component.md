# Component count for a current Wick contraction

Status: a general coefficient bound tracks the number of connected components left after Gaussian Wick pairing in a fixed-order current. It supplies the coefficients used in the lower-chaos eighth-current estimates. It is a coefficient statement, not an operator bound for an arbitrary disconnected tensor. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The argument extends the component-sensitive count in [sixth-fourth-chaos-operator.md](sixth-fourth-chaos-operator.md).

## Statement

Let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad M=\binom L4,
\qquad z_{r,i}=-\frac12\operatorname{ad}_G^r\gamma_i,
\qquad Q_r=\sum_i z_{r,i}^\dagger z_{r,i}.
$$

Fix $r$ and a positive Gaussian chaos order $2j\le2r$. Put $p=r-j$, the number of Wick pairs removed from the ordinary degree-$2r$ polynomial. In a fixed Clifford grade, express the invariant coefficient of $\Pi_{2j}Q_r$ by contraction graphs on its $2j$ residual four-form inputs. Suppose a nonzero such graph has $c$ connected components, counting isolated vertices. Normalize its tensor using $G$ at each residual vertex, so its coefficient scale is $M^{-j}$.

Then its scalar multiplier $b_{\mathcal G,L}$ satisfies

$$
\boxed{\qquad
|b_{\mathcal G,L}|
\le C_rL^{3p-c+1}M^{-p}
=O_r(L^{-(p+c-1)}).
\qquad}
\tag{1}
$$

If the connected extension described below cannot exist, the coefficient is zero. In particular, with no Wick pairing ($p=0$), only connected residual graphs occur. All statements concern fixed order, so the number of graphs and constants are independent of $L$.

## Connected extension

Every nonzero ordered monomial in $z_{r,i}$ has a connected support graph: its first quartet contains the root $i$, and each subsequent nonzero commutator must meet the support already produced. The two branches in $Q_r$ share the root. Hence the support graph of all $2r$ quartet occurrences is connected. Identifying the two quartets in each Wick pair preserves connectivity.

Choose a canonical coefficient for the residual contraction graph by assigning distinct numerical labels to all its internal edges and all its uncontracted output slots. Distinct connected components then use disjoint sets of labels. Call their union $U$. The $p$ Wick-paired quartet supports must connect these $c$ fixed components.

Regard each residual component as one set and each paired quartet as an additional set. A spanning tree of this connected family has $p+c-1$ edges. Starting at a residual component and adjoining the other sets along the tree shows

$$
\left|\bigcup_{a=1}^pK_a\setminus U\right|
\le4p-(p+c-1)=3p-c+1.
\tag{2}
$$

One way to make this count explicit is to attach a paired quartet along at least one previously present label, allowing at most three new labels, and charge one additional occupied quartet label for every further residual component it joins. An attachment between two already known residual components adds no fresh label. Multiple overlaps and repeated paired quartets can only reduce the count.

Since $U$ has bounded size, (2) gives at most $C_rL^{3p-c+1}$ choices of the paired supports. Every word has coefficient at most $C_rM^{-r}$. Once all supports are fixed, the current root has only a bounded number of choices in their union. Word order, Gaussian Wick multiplicity, and repeated support multiplicity also cost fixed constants. Thus the canonical coefficient is bounded by

$$
C_rL^{3p-c+1}M^{-r}.
$$

Dividing by the normalized residual tensor scale $M^{-j}$ proves (1).

## Invariant interpretation

The current construction uses only exterior multiplication, metric contraction, Gaussian covariance of the quartic tensor, and Majorana multiplication. It introduces no orientation tensor. After Wick pairing, each fixed Clifford grade is therefore a finite sum of loopless metric-contraction graphs on the residual four-form inputs. Contracting two indices within one alternating four-form vanishes.

On the canonical label pattern, every contraction must follow the specified edges. The canonical coefficient therefore extracts the corresponding graph invariant, up to a fixed nonzero integer from permutations and orientations. If a graph symmetry reverses the coefficient sign, that graph tensor is zero and may be omitted. A fourfold edge gives two equal quartet supports; its fixed Hermite multiplicity remains bounded and does not change (1). This is the same extraction argument used in the retained fourth-chaos proof, and avoids a dimension-dependent invariant-basis inversion.

The graph tensor itself sums unrestricted numerical labels. Coincidences between labels on different edges or slots are retained, and alternation removes repetitions forbidden at a vertex. The canonical coefficient determines the invariant scalar; it is not a restriction of the final tensor to pairwise-incidence configurations.

## Eighth-current application

For $Q_4$, the multiplier of a residual graph with $c$ components has the following scale:

| Gaussian chaos | Wick pair count $p$ | Multiplier |
| --- | ---: | --- |
| $\Pi_2$ | 3 | $O(L^{-(c+2)})$ |
| $\Pi_4$ | 2 | $O(L^{-(c+1)})$ |
| $\Pi_6$ | 1 | $O(L^{-c})$ |

Thus the fourth-chaos residual graph bounds have one extra factor $L^{-1}$ relative to the corresponding fourth chaos of $Q_3$. In the sixth chaos, a pair of separate three-vertex paths has $c=2$ and may carry an $O(L^{-2})$ coefficient. Its tensor is proportional to the highest Clifford part of $V_8^2$, whose known norm is $O(L^{-1})$. This counting lemma therefore permits an $O(L^{-3})$ positive correction at the eighth-current scale; it does not justify discarding that correction.

## Low Clifford grade

Ignoring the improvement from extra components gives a useful uniform count. A coefficient in $\Pi_{2j}Q_r$ has size at most $C_rL^{3(r-j)}M^{-r}$. If its Clifford output degree is $s$, the union of its $2j$ unpaired quartets has at most $4j+s/2$ labels. Gaussian Wick orthogonality then gives

$$
\mathbb E\|\mathsf P_s\Pi_{2j}Q_r\|_{2,\tau}^2
\le C_rL^{-2r-2j+s/2}.
\tag{3}
$$

For a fixed even $s$, the supplied Clifford coefficient inequality has norm factor $C_sL^{s/4}$; consequently

$$
\boxed{\quad
\|\mathsf P_s\Pi_{2j}Q_r\|_{L^2(\mathrm{op})}
\le C_{r,s}L^{-r-j+s/2}.
\quad}
\tag{4}
$$

For $r=4$, both Gaussian chaoses four and six are therefore already negligible at scale $L^{-3}$ in Clifford degrees zero and four. Their higher Clifford components require the graph and central-compression arguments separately.
