# Cubic sixth transfer with its positive current correction

Status: the full cubic sixth-transfer algebra is now controlled uniformly on exact central eigenspaces, but its scalar limit is not yet closed. The result is the explicit positive correction law
$L^3\Sigma_3((G-E)^6)=2297856I+960L K_3^\dagger K_3+o(1)$
after eigenspace compression. The correction cannot be dropped from the known even-current limits. Its normalized trace vanishes, while its worst central column remains uncontrolled. These new derivations await independent review.

The [entry](../ENTRY.md) was read in full. This is the authoritative summary of the second- and third-degree sixth-transfer batch. The original strong subsystem ETH target remains unresolved.

## Exact-eigenspace theorem

Let $G$ be variance-one quartic Gaussian SYK on even $L$, and define

$$
d_i=\frac12[\gamma_i,G],\qquad
x_i=[G,d_i],\qquad
K_3=\sum_i d_ix_i.
$$

Let $P_E$ denote the whole eigenspace at $E$. For every fixed $R<\infty$,

$$
\boxed{\quad
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\left\|
L^3P_E\Sigma_3((G-E)^6)P_E
-2297856P_E
-960L P_EK_3^\dagger K_3P_E
\right\|
=O_{L^2}(L^{-1/2}).
\quad}
\tag{1}
$$

An empty supremum is zero. The estimate includes every vector in each relevant eigenspace. It is not asserted for a coherent source window spanning distinct eigenvalues: the proof moves factors of $G-E$ to an exact eigenspace boundary.

Equivalently, with the Hermitian pure-third-chaos degree-eight current
$V_8=\mathsf P_8K_3$,

$$
\boxed{\quad
\sup_{|E|\le R}
\left\|
L^3P_E\Sigma_3((G-E)^6)P_E
-2297856P_E
-960L P_EV_8^2P_E
\right\|
=O_{L^2}(L^{-1/2}).
\quad}
\tag{2}
$$

Here and below a supremum over $E$ is restricted to the spectrum. The replacement is justified by the exact regression and remainder estimate in [odd-transfer-current.md](odd-transfer-current.md); it is not an energy substitution inside a Clifford projection.

## The three contributions

On the even algebra,

$$
\Sigma_3
=I-\frac6L\mathcal N
+\frac{12}{L(L-1)}\mathcal N(\mathcal N-1)
-\frac8{L(L-1)(L-2)}
\mathcal N(\mathcal N-1)(\mathcal N-2).
\tag{3}
$$

Set $A=G-E$ and use
$Q_1=\sum_i d_i^\dagger d_i$,
$J=\sum_i x_i^2$,
and $Q_3=\sum_i[G,x_i]^\dagger[G,x_i]$.
The completed estimates are:

| Degree contribution | Exact-eigenspace result | Rescaled cubic contribution |
| --- | --- | --- |
| First | $P_E\mathcal N(A^6)P_E=-2P_EQ_3P_E$, with $L^2Q_3\to37888I$ centrally | $454656P_E+O_{L^2}(L^{-1/2})$ |
| Second | $L P_E\mathcal N(\mathcal N-1)(A^6)P_E=122880P_E+80L P_EK_3^\dagger K_3P_E+O_{L^2}(L^{-1/2})$ | $1474560P_E+960L P_EK_3^\dagger K_3P_E+O_{L^2}(L^{-1/2})$ |
| Third | $P_E\mathcal N(\mathcal N-1)(\mathcal N-2)(A^6)P_E=-46080P_E+O_{L^2}(L^{-1/2})$ | $368640P_E+O_{L^2}(L^{-1/2})$ |

The first row is the [uniform sixth-current theorem](sixth-current-concentration.md). The second is proved by [exact disjoint-word algebra](sixth-second-degree-algebra.md) and its [remainder estimate](sixth-second-degree-remainder.md). The third is the [fermionic matching calculation](third-degree-sixth-transfer.md), using the new [all-order derivative-current flattening theorem](derivative-current-flattening.md).

For the second row, the leading operator before inserting the known current limits is

$$
P_E\bigl[60\{Q_1,J\}+80K_3^\dagger K_3\bigr]P_E
+O_{L^2}(L^{-3/2}).
$$

The positive square survives the exact eighteen-word reduction. The mixed-current anticommutator estimates bound ordering errors; they do not cancel this square.

Multiplying (3) by $L^3$ gives the sum in (1). Replacing the finite-$L$ prefactors by their limits contributes only $O_{L^2}(L^{-1})$, because $L\|K_3^\dagger K_3\|$ is bounded in fixed disorder moments. The three scalar constants sum to

$$
454656+1474560+368640=2297856.
$$

## Uniform lower and upper bounds

The positive correction gives an actual one-sided improvement over an unspecified sixth-moment bound. There are nonnegative random errors $r_L=O_{L^2}(L^{-1/2})$ such that simultaneously for all $|E|\le R$,

$$
\boxed{\quad
(2297856-r_L)P_E
\le L^3P_E\Sigma_3((G-E)^6)P_E
\le(3280896+r_L)P_E.
\quad}
\tag{4}
$$

For the upper bound, operator row-column Cauchy–Schwarz gives

$$
K_3^\dagger K_3\le\|Q_1\|J.
$$

The full bound $Q_1=4I+O_{L^p}(L^{-1/2})$ and the central limit $LJ=256I+O_{L^2}(L^{-1/2})$ imply

$$
L P_EK_3^\dagger K_3P_E
\le(1024+O_{L^2}(L^{-1/2}))P_E
$$

with one uniform scalar error. Thus the extra constant is at most
$960\cdot1024=983040$,
and $2297856+983040=3280896$.

These bounds do not prove that the correction saturates either endpoint.

## What is still needed for the scalar limit

Equation (1) shows that the proposed uniform scalar limit is equivalent to

$$
\boxed{\quad
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\|\sqrt L\,K_3P_E\|\longrightarrow0
\quad\text{in probability}.
\quad}
\tag{5}
$$

By [odd-transfer-current.md](odd-transfer-current.md), this is equivalently the same column bound for $\sqrt L\,V_8P_E$. It is a positive column problem, stronger than controlling the diagonal compression $P_EK_3P_E$ alone.

The [subsequent square decomposition](odd-tree-square-reduction.md) further reduces it to $\sup_{|E|\le R}\|L P_E\mathcal T_{16}P_E\|\to0$, where $\mathcal T_{16}=\Pi_6\mathsf P_{16}(V_8^2)$; the removed terms have full operator norm $O_{L^p}(L^{-2})$. This confines the missing contribution to one explicit disconnected tree tensor, without discarding the positive full-column criterion from which it arose.

The currently proved statements are

$$
\Pi_1K_3=(j_L/2)G,\qquad
\left\|K_3-(j_L/2)G-V_8\right\|_{L^p(\mathrm{op})}=O(L^{-1}),
$$

and

$$
\mathbb E\,\tau(K_3^\dagger K_3)=O(L^{-2}),
\qquad
\|K_3\|_{L^p(\mathrm{op})}=O(L^{-1/2}).
$$

Thus the correction in (1) vanishes in normalized trace and for a fraction tending to one of any energy eigenbasis. It may still affect exceptional eigenstates. No estimate proving (5), and no counterexample disproving it for the quartic iid ensemble, has been obtained.

The known single-Majorana even transfer moments do not settle this odd-current square. Treating the three roots as independent scalar increments would implicitly discard exactly the operator in (5). The present calculation retains it.

## Record and scope

The second-degree coefficient count enumerates all ninety ordered pair insertions and retains its exact word table in [sixth-second-degree-words.json](sixth-second-degree-words.json), generated by [sixth_second_degree_words.py](sixth_second_degree_words.py). The analytic current and anticommutator estimates control the noncommutative remainder separately. The third-degree matching proof requires no new numerical simulation.

All computations in this batch have finished. The result reduces the full cubic sixth limit to one specified positive current and supplies uniform bounds, but it does not establish that scalar limit or the original all-eigenstate subsystem theorem.

The later [Majorana-column projection](odd-current-majorana-projection.md) improves the positive-square cap from $1024$ to $768$, even on a broad coherent central band. It sharpens the upper constant in (4) to $3035136$; the lower constant and the exact correction law are unchanged. The [joint trace law](odd-current-joint-trace-law.md) and [correlated smooth-filter estimate](odd-current-weighted-energy.md) identify its central averaged scale, while the maximum in (5) remains open.
