# Outer Hamiltonian powers and the approximate-lift threshold

Status: the exact quintic lift boundary extends to any fixed finite collection of metric-covariant sandwiches of total polynomial degree six, even when several Hamiltonian factors sit outside the inner factor. Such an exact lift must contain an inner factor of operator size at least $c/L$ with uniformly positive probability. The same obstruction persists for an $o_{L^2}(L^{-2})$ remainder, but does not obstruct the $o(L^{-1})$ remainder sufficient for the central-column target. No central decay theorem is proved here. The new deduction awaits independent review.

The [entry](../ENTRY.md) was read in full. Keep

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad M=\binom L4,
\qquad
\mathcal T_{16}=\mathsf P_{16}\Pi_6(V_8^2).
$$

The [two-path reduction](odd-tree-square-reduction.md) gives
$\|V_8^2-\mathcal T_{16}\|_{L^p(\mathrm{op})}=O_p(L^{-2})$.
The desired statement is therefore

$$
\sup_{|E|\le R}L\|P_E\mathcal T_{16}P_E\|\longrightarrow0.
\tag{1}
$$

Here metric covariance has the meaning in the [quintic lift note](odd-current-central-lift-obstruction.md): input four-form indices are contracted with the metric and antisymmetrized into the Clifford output, without an orientation tensor. Polynomial coefficients may depend on $L$. All results concern the full Clifford operator before parity restriction.

## Finite sandwich theorem

Fix $K$ and integers $a_j,b_j\ge0$ with $1\le a_j+b_j\le6$. Suppose

$$
\mathcal T_{16}
=\mathsf P_{16}\Pi_6\left(
\sum_{j=1}^K G^{a_j}B_j(G)G^{b_j}+[G,C(G)]
\right),
\tag{2}
$$

where $B_j$ is metric-covariant of polynomial degree at most $n_j=6-a_j-b_j$, and $C$ has degree at most five. Then constants depending only on the fixed family satisfy

$$
\boxed{\quad
\max_j\|B_j\|_{L^2(\mathrm{op})}\ge c_KL^{-1},
\qquad
\mathbb P\left\{\max_j\|B_j\|\ge c_K'L^{-1}\right\}\ge c_K''>0.
\quad}
\tag{3}
$$

The claim permits arbitrary lower Clifford grades and lower Gaussian chaoses in every $B_j$. It excludes making every inner factor globally $o_{\mathbb P}(L^{-1})$. It does not exclude cancellation between their spectral compressions.

### Coefficient proof

Use the six distinct quartets forming two disjoint three-vertex paths in equation (2) of the [quintic lift note](odd-current-central-lift-obstruction.md). Each path edge has its own repeated label, all other labels occur once, and the union has twenty labels. If $U,U'$ denote the ordered degree-eight products along the paths, the target coefficient is

$$
[g_Ag_Bg_Cg_{A'}g_{B'}g_{C'}]\mathcal T_{16}
=32M^{-3}UU'.
\tag{4}
$$

The commutator in (2) contributes zero by that note's exact coefficient theorem.

Consider one sandwich with $n=6-a-b$ inner inputs. A contribution to (4) selects $n$ of the six distinct quartets for the degree-$n$ homogeneous part of $B$. All other quartets occur in the outer powers of $G$. For the chosen inputs, the inner coefficient must contract precisely the edges of their induced intersection graph: an index appearing twice inside $B$ cannot survive antisymmetrization, while an index appearing only once inside $B$ cannot be contracted there. Boundary edges joining an inner to an outer vertex are contracted only when the outer physical factors are multiplied. Their ordering changes signs but not this forced inner graph.

Any isolated single-edge component in the inner graph vanishes. Its two three-form outputs interchange with a minus sign, whereas the polynomial is symmetric in the two four-form inputs. Since at least one of the six vertices lies outside $B$, every surviving induced graph therefore has one of two forms:

* One intact three-vertex path and some isolated vertices, with $m=2$ inner edges.
* Only isolated vertices, with $m=0$ inner edges.

There is a fixed finite number of assignments and physical orders. Each outer quartet supplies $M^{-1/2}$. Matching (4) consequently forces some inner coefficient to have magnitude at least

$$
c_KM^{-n/2}.
\tag{5}
$$

Its relabeling orbit contains at least $c_KL^{4n-m}$ distinct unordered sets of inner quartets: the $n$ quartets have $4n$ incidences and exactly $m$ repeated labels. Orthogonal covariance preserves the coefficient magnitude, up to the Clifford sign. The associated degree-$n$ Gaussian monomials use distinct coordinates and are mutually orthogonal. Thus

$$
\mathbb E\,\tau(B^\dagger B)
\ge c_KL^{4n-m}M^{-n}
\ge c_KL^{-m}
\ge c_KL^{-2}.
\tag{6}
$$

For $n=0$, the same conclusion follows directly from the forced scalar coefficient; the relabeling orbit has one member. Equation (6) proves the first assertion of (3). For the second, apply the degree-five Banach-valued Gaussian hypercontractive estimate proved in the quintic lift note to the vector $(B_1,\ldots,B_K)$ with norm $\max_j\|B_j\|$, and then apply Paley–Zygmund to its squared norm. All constants are independent of the spin dimension and of $L$.

## What approximation can evade

Suppose a metric-covariant residual $\mathcal E_L$, of Gaussian polynomial degree at most six, is added to the right side of (2). Assume

$$
\|\mathcal E_L\|_{L^2(\mathrm{op})}=o(L^{-2}).
\tag{7}
$$

Then (3) still holds for all sufficiently large $L$. To prove this, write the normalized coefficient of $\mathcal E_L$ on the canonical two-path pattern as
$b_LM^{-3}UU'$.
Its relabeling orbit has at least $cL^{20}$ distinct six-coordinate Gaussian monomials. Orthogonality gives

$$
\|\mathcal E_L\|_{L^2(\mathrm{op})}^2
\ge\mathbb E\tau(\mathcal E_L^\dagger\mathcal E_L)
\ge c|b_L|^2L^{20}M^{-6}
\ge c|b_L|^2L^{-4}.
\tag{8}
$$

Hence (7) implies $b_L=o(1)$, and the lift terms must still supply the nonzero coefficient $32-o(1)$ in (4).

The scale in (7) is essential to this argument. To close (1), it would suffice to produce an operator remainder $o(L^{-1})$, which is larger than the scale detected by (8). Such a remainder can retain the entire two-path coefficient while having Hilbert–Schmidt norm of order $L^{-2}$. Therefore the finite coefficient obstruction leaves precisely the operator improvement sought in the original problem available to an approximate lift; it cannot reject that route by itself.

## Consequence for central cancellation

For an unprojected sandwich, exact-eigenspace compression gives

$$
P_EG^aBG^bP_E=E^{a+b}P_EBP_E.
$$

Adding outer Hamiltonian powers therefore does not, at fixed $|E|\le R$, repair a lift argument whose only estimate on each inner factor is a globally vanishing $o(L^{-1})$ norm: (3) excludes that collection of estimates. This remains a statement about total polynomial degree six. It does not cover larger total degrees, spectral functions, a shrinking energy band, or cancellations between the compressed inner factors. Moreover, any use of (2) as a central lift must still bound the lower Clifford components introduced when its final Clifford projection is removed.

No controlled higher-degree or spectral cancellation has been obtained here. A successful approximate lift may retain the exact two-path coefficient, provided its remainder gains an operator bound that the coefficient's Hilbert–Schmidt scale does not detect.
