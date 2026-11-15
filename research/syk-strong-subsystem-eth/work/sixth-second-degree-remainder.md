# Second degree remainder for the sixth transfer moment

Status: the second falling-factorial degree term is reduced to its exact disjoint-contraction polynomial with an $O(L^{-3/2})$ central-eigenspace remainder. Combining the accompanying algebra gives a positive extra term $80K^\dagger K$, where $K=\sum_i d_i[G,d_i]$. Its removal is a separate current estimate; the scalar limit $122880/L$ is not asserted here. These new derivations await independent review.

The [entry](../ENTRY.md) was read in full. This note uses the established all-order Jacobian bounds, scalar four-form flattening estimate, and central current limits. It does not repeat completed matrix diagnostics.

## Setup

Let $G$ be variance-one quartic SYK on $L$ Majoranas and let $\mathcal N$ be Clifford degree. Write

$$
A=G-E,\quad d_i=\partial_iG,\quad
x_i=[G,d_i],\quad y_i=[G,x_i],\quad
H_{ij}=\partial_jd_i,
$$

$$
S=\sum_i d_i^2=-Q_1=-4qI-2R,\quad
R=\mathsf P_4(G^2),\quad
J=\sum_i x_i^2,\quad
K=\sum_i d_ix_i.
$$

All statements compressed by $P_E$ refer to the entire exact eigenspace at $E$. Bounds are uniform for $|E|\le R_0$ with fixed $R_0$.

For every fixed nonnegative integer $r$ and fixed finite moment order, the existing commutator-column theorem gives

$$
\|(\operatorname{ad}_G^r d_i)_i\|_{\rm col}
=\|(\operatorname{ad}_G^r d_i)_i\|_{\rm row}
=O(L^{-r/2}).
\tag{1}
$$

The row and column equality follows because all entries have the same adjoint type. In particular, $Q_3=\sum_i y_i^\dagger y_i=O(L^{-2})$ in full operator norm in every fixed disorder moment.

## Higher Hessian current

The pair-indexed Hessian column satisfies, for every fixed $r$,

$$
\boxed{\quad
\|(\operatorname{ad}_G^rH_{ij})_{i,j}\|_{\rm col}
=\|(\operatorname{ad}_G^rH_{ij})_{i,j}\|_{\rm row}
=O(L^{-r/2})
\quad}
\tag{2}
$$

in every fixed disorder moment. This requires no new block-Jacobian theorem for the differentiated Hessian.

Let $F_{ij,ab}=\partial_b\partial_aH_{ij}$ be the scalar fourth derivative of $G$. Quadratic Clifford reconstruction gives
$H_{ij}=\tfrac12\sum_{a,b}F_{ij,ab}\gamma_a\gamma_b$.
The scalar two-versus-two flattening obeys $\|F\|=O(L^{-1})$; a direct proof using its bounded coefficient-incidence covariance and scalar Gaussian sphere nets is included in [sixth-middle-graph-bound.md](sixth-middle-graph-bound.md).

The coefficient matrix $F$ commutes with physical spin operators. Thus

$$
(\operatorname{ad}_G^rH)_{\rm pair,col}
=\tfrac12F\,
(\operatorname{ad}_G^r(\gamma_a\gamma_b))_{\rm pair,col}.
$$

Leibniz and the single-Majorana current bounds give

$$
\|(\operatorname{ad}_G^r(\gamma_a\gamma_b))_{a,b}\|_{\rm col}
\le C_rL^{1-r/2}.
$$

Multiplication by $F$ and Hölder prove (2), without an independence assumption.

## Exact disjoint-contraction term

For $\ell_1+\ell_2+\ell_3=2$, put

$$
\begin{aligned}
\mathcal B_E=8\sum_{i,j}\sum_{\ell_1+\ell_2+\ell_3=2}
\bigl[&
d_iA^{\ell_1}d_iA^{\ell_2}d_jA^{\ell_3}d_j\\
&-d_iA^{\ell_1}d_jA^{\ell_2}d_iA^{\ell_3}d_j\\
&+d_iA^{\ell_1}d_jA^{\ell_2}d_jA^{\ell_3}d_i
\bigr].
\end{aligned}
\tag{3}
$$

This has eighteen words. The exact product-rule expansion yields

$$
\boxed{\quad
P_E\mathcal N(\mathcal N-1)(A^6)P_E
=P_E\mathcal B_EP_E+\mathcal R_E,
\qquad
\left\|\sup_{E\in\operatorname{spec}(G)\cap[-R_0,R_0]}
\|\mathcal R_E\|_{\mathrm{op}}\right\|_{L^2}
=O_{R_0}(L^{-3/2}).
\quad}
\tag{4}
$$

Each remainder below is controlled by the same finite collection of full-space current norms, so the displayed supremum needs no energy-index union bound.

### Counting the disjoint contractions

The degree product rule inserts a pair of exterior derivatives with coefficient $2$ and its graded sign. Two disjoint insertions select four of the six factors and a pairing of those four positions. The two insertion orders give coefficient $8$. The three pairings have signs $+,-,+$ according to whether the pair arcs are disjoint, crossing, or nested. Compression by $P_E$ discards any remaining $A$ at an outer endpoint. The two undifferentiated $A$ factors therefore occupy the three inner gaps, giving precisely (3).

### Terms with at most one contraction edge

The term with no contraction vanishes after exact eigenspace compression. Expanding the six factors as $G-E$, it is a sixth finite difference applied to a polynomial of degree at most two in the number of $G$ factors.

With one contraction edge, the compressed words are bounded multiples of
$P_Ed_iA^4d_iP_E$ and
$E P_Ed_iA^3d_iP_E$.
The homogeneous degree action can replace at most one of the four remaining $A$ factors by $E$. Splitting the powers between endpoints bounds the first sum by the square of the second current column, $O(L^{-2})$, and the second by the product of first and second current columns, $O(L^{-3/2})$. The subtracted first-degree term is
$P_E\mathcal N(A^6)P_E=-2P_EQ_3P_E=O(L^{-2})$.

### Two edges sharing a vertex

The derivative factors are one $H$ and two $d$ factors, with three remaining $A$ factors. After endpoint compression they have one of the three orders
$HA^p dA^q d$,
$dA^pHA^qd$,
or their reversal, with $p+q=3$.

If the Hessian is at an endpoint, move the adjacent $A^p$ to the outer endpoint and the other $A^q$ to the opposite endpoint:

$$
P_EHA^pdA^qdP_E
=(-1)^pP_E(\operatorname{ad}_G^pH)d
(\operatorname{ad}_G^qd)P_E.
$$

The pair-indexed Hessian column and the complementary two-current row give $O(L^{-(p+q)/2})=O(L^{-3/2})$ by (1)–(2). All index contractions are retained.

If the Hessian is in the middle, move the two powers onto the outer $d$ factors. The resulting block product is bounded by the two current columns and the undifferentiated block Hessian norm $O(L^{-1/2})$, giving the still smaller $O(L^{-2})$ scale.

### Two parallel edges

There are two Hessian factors carrying the same pair of labels and four remaining $A$ factors. The only nonzero endpoint-compressed placement is $H_{ij}A^4H_{ij}$. Split $A^4=A^2A^2$ and move two powers onto each endpoint. Equation (2) at $r=2$ gives a pair-column-square bound $O(L^{-2})$.

These cases exhaust the product rule and prove (4).

## A small degree-four commutator

The remainder in the leading algebra also uses

$$
\boxed{\qquad
\|[G,R]\|_{L^p(\mathrm{op})}=O_p(L^{-1})
\quad\text{for every fixed }p<\infty.
\qquad}
\tag{5}
$$

Here is a direct proof. The exact identity
$\operatorname{Tr}_{\rm aux}H^2=12qI+2R$
gives
$[G,R]=\tfrac12\operatorname{Tr}_{\rm aux}(CH+HC)$,
where $C=[G,H]$ is quartic. The commutator has only Clifford degrees two and six, and it is pure third Gaussian chaos: a Gaussian pair contraction would leave a single quartet, whose Clifford support has degree four.

At degree six, even exterior factors commute and
$\mathsf P_6[G,R]=\mathsf P_6\operatorname{Tr}_{\rm aux}(HC)$.
Using
$C_{ij}=-2\mathsf P_4\sum_kd_kT_{ij,k}$,
this is a three-field tensor of the form $H_{ij}d_kT_{ij,k}$ after top projection. Decouple its three Gaussian fields and condition on the field in $T$. Each quartet coefficient is a fixed finite sum of
$M^{-1/2}H_{ij}\gamma_a d_k$.
Both Gaussian variance orientations are bounded by

$$
\frac{CL}{M}
\left\|\sum_{ij}H_{ij}^\dagger H_{ij}\right\|
\|d_{\rm col}\|^2=O(L^{-3}).
$$

The Gaussian matrix-series factor $\sqrt L$ gives an $O(L^{-1})$ operator bound. Fixed-degree Gaussian decoupling and Clifford projection preserve this scale.

For Clifford degree two, three quartets with symmetric difference of size two have union of size at most seven. Wick orthogonality gives normalized Hilbert–Schmidt square $O(L^7/M^3)=O(L^{-5})$. The deterministic quadratic coefficient bound has norm factor $O(\sqrt L)$, giving operator norm $O(L^{-2})$. Fixed-moment hypercontractivity upgrades this coefficient bound as needed. This proves (5). Consequently
$\delta S=-2[G,R]=O(L^{-1})$ and $(\delta S)^2=O(L^{-2})$.

## Combined second-degree formula

The [exact leading-word algebra](sixth-second-degree-algebra.md) gives, using the mixed-current anticommutator bounds,

$$
P_E\mathcal B_EP_E
=P_E\bigl[80JQ_1+40Q_1J+80K^\dagger K
-40(\delta S)^2\bigr]P_E
+O_{L^2}(L^{-3/2}).
$$

The commutator $[J,Q_1]=2[J,R]$ is $O(L^{-3/2})$ because
$\|J\|=O(L^{-1})$ and $\|R\|=O(L^{-1/2})$.
Combining this with (4)–(5) yields the Hermitian form

$$
\boxed{\quad
P_E\mathcal N(\mathcal N-1)(A^6)P_E
=P_E\bigl[60\{Q_1,J\}+80K^\dagger K\bigr]P_E
+O_{L^2}(L^{-3/2}).
\quad}
\tag{6}
$$

All errors are uniform over central eigenspaces. The known limits $Q_1\to4I$ and $LJ\to256I$ then give

$$
\boxed{\quad
L P_E\mathcal N(\mathcal N-1)(A^6)P_E
=122880P_E+80L P_EK^\dagger KP_E
+O_{L^2}(L^{-1/2}).
\quad}
\tag{7}
$$

The positive extra term is not discarded. To obtain the proposed scalar limit from (7), it remains sufficient and necessary at this error scale to prove
$\sup_{|E|\le R_0}\|\sqrt L\,KP_E\|\to0$
in probability. The established $O(L^{-1/2})$ full norm of $K$ alone does not give that improvement.
