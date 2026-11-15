# The first graded stationary recurrence

Status: the first iterated sextic corrector has a deterministic degree-two backstep, but its second-Gaussian-chaos sextic regression splits into two different coefficients. The backstep is $-80B$ with a global $O_{L^p}(N^{-1/2})$ error; the two sextic rates are $224$ and $240$. Central lifts control the other second-chaos invariants, yielding a new stationary representation whose remaining tensor is pure fourth Gaussian chaos. Its degree-six part has vanishing Hilbert–Schmidt size, while its degree-ten part has order-one Hilbert–Schmidt size. No adaptive smallness of that tensor is asserted. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The only new finite calculation consists of sixteen leading one-pair coefficients; no previous diagnostic was rerun. Use

$$
K=\sqrt N G,\qquad \mathcal L=\operatorname{ad}_K,
\qquad B=i\gamma_a\gamma_b\quad(a\ne b),
\qquad \beta_N=\frac{32(N-4)}{N-1}.
$$

The stationary corrector of [fixed-probe-stationary-corrector.md](fixed-probe-stationary-corrector.md) is

$$
Z=-\beta_N^{-1}\mathsf P_6\mathcal L^2B,
\qquad
\sup_E\|P_E(B-Z)P_E\|=O_{L^p}(N^{-1/2}).
\tag{1}
$$

All fixed finite $p$ are allowed below. The retained [quadratic commutator stability](stationary-krylov-control.md) also gives $\|\mathcal L^2Z\|_{L^p}=O_p(1)$; applying a commutator to a small quadratic remainder does not introduce an uncontrolled factor of $\|K\|$.

## The degree-two backstep

The iterated current has only Clifford degrees two, six, and ten. Its degree-two part obeys

$$
\boxed{\quad
\mathsf P_2\mathcal L^2Z=-80B+O_{L^p(\mathrm{op})}(N^{-1/2}).
\quad}
\tag{2}
$$

For the Gaussian fourth chaos, each coefficient has size $O(N^2M^{-2})$, where $M=\binom N4$. Four quartet supports whose final output has degree two have symmetric difference $R\triangle S$, with $R=\{a,b\}$, $|S|=2$. If $r=|R\setminus S|$, their union has at most $8+r$ labels and contains the $r$ fixed labels in $R\setminus S$. Thus at most eight labels are free. Gaussian Wick orthogonality gives squared Hilbert–Schmidt norm $O(N^8N^4M^{-4})=O(N^{-4})$. The quadratic Clifford coefficient inequality costs only $\sqrt N$ in norm, giving $O(N^{-3/2})$ in operator norm.

For the second chaos, fix the two unpaired quartets. Their union has at most $4+r$ labels and again contains $r$ fixed labels, leaving at most four free labels. The paired quartet must meet their union together with the fixed root support: every nonzero commutator word remains connected to the source. It introduces at most three fresh labels. Its coefficient is therefore $O(N^5M^{-2})=O(N^{-3})$. Wick orthogonality gives squared Hilbert–Schmidt norm $O(N^4N^{-6})=O(N^{-2})$, and the quadratic coefficient inequality gives operator norm $O(N^{-1/2})$. Repeated quartets change only bounded Hermite multiplicities. Fixed-degree hypercontractivity supplies the stated moment bounds.

The mean is an orthogonally equivariant linear map of the two-form $B$, hence is a scalar multiple of $B$. Hilbert–Schmidt self-adjointness of $\mathcal L$ identifies its coefficient:

$$
\mathbb E\tau(B\,\mathcal L^2\mathsf P_6\mathcal L^2B)
=\mathbb E\|\mathsf P_6\mathcal L^2B\|_{2,\tau}^2
=2560+O(N^{-1}).
$$

The last equality is already established in the stationary-corrector note from the fixed-probe fourth moment $3584$ and the degree-two mean square $32^2$. Dividing by $-\beta_N$ gives $-80+O(N^{-1})$. Together with the two centered-chaos bounds this proves (2).

## Two distinct sextic rates

Use the two pure-second-chaos sextic operators from the same note,

$$
\Omega_{ab}=\frac1{4i}\bigl([\gamma_a,W_b]-[\gamma_b,W_a]\bigr),
\qquad
\mathcal Y_{ab}=\mathsf P_6\frac1{2i}[X_a,X_b],
$$

where $W_a=(N/8)\mathsf P_5[G,d_a]$ and $X_a=i\sqrt N d_a/2$. Their exact relation is

$$
Z=-\frac{N-1}{N-4}(\Omega_{ab}+\mathcal Y_{ab}).
\tag{3}
$$

The two connected invariant graphs of two residual quartets and the source two-form have two edges. In one, the source is the middle vertex, giving $\mathcal Y_{ab}$. In the other, the source is an endpoint, giving $\Omega_{ab}$. They are distinct invariants.

To extract their leading regression coefficients, take source support $\{0,1\}$ and residual quartet supports as follows:

| Source placement | Residual quartets | Coefficient of $\mathsf P_6\operatorname{ad}_G^2B$ before $M^{-1}$ | Summed one-pair coefficient of $\operatorname{ad}_G^2\mathsf P_6\operatorname{ad}_G^2B$ before $M^{-2}$ |
| --- | --- | ---: | ---: |
| Middle | $\{0,2,3,4\},\{1,5,6,7\}$ | $8$ | $448$ |
| Endpoint | $\{0,2,3,4\},\{2,5,6,7\}$ | $-4$ | $-240$ |

The common phase $i$ multiplying the source Clifford monomial is omitted from all integer coefficients. Each source-plus-residual union has eight labels. The maximal three-fresh-label paired quartet is $\{x,8,9,10\}$, $0\le x\le7$. The new [exact script](stationary_krylov_regression.py) and [compact data](stationary-krylov-regression.json) enumerate those eight possibilities for each row. They use the twelve distinct orderings of the multiset of four quartets, retain Clifford degree six after the second commutator, and apply the exact Clifford signs. The repeated paired quartet has Wick contraction weight one.

After physical scaling, the regression ratio relative to the corresponding component of $Z$ is

$$
\frac N M\binom{N-8}{3}
\frac{\text{summed coefficient}}{\text{two-quartet coefficient}}
+O(N^{-1}).
$$

Since $(N/M)\binom{N-8}{3}=4+O(N^{-1})$, the two ratios are respectively

$$
\boxed{224+O(N^{-1}),\qquad240+O(N^{-1}).}
\tag{4}
$$

All paired quartets with at most two fresh labels contribute only the indicated $O(N^{-1})$ correction to these connected-invariant coefficients. Cases in which the paired quartet equals a residual quartet have a bounded Wick multiplicity and obey the same bound.

## The other second-chaos invariants

The complete two-edge invariant classification on a source two-form and two identical four-forms has two further nonzero possibilities:

* A double edge between the four-forms, with the source isolated: a fixed multiple of $\mathsf P_6(BR)$, where $R=\mathsf P_4(G^2)$.
* A double edge between the source and one four-form, with the other four-form isolated: a fixed multiple of $\mathsf P_6\{G,iH_{ab}\}/2$, where $H_{ab}=\partial_b\partial_aG$.

Both have two residual components. Their paired quartet must meet both, so it introduces at most two fresh labels. Relative to the normalized two-field tensor their coefficients are $O(N^2N^2/M)=O(1)$. A contraction within one alternating input vanishes, so the four types just listed exhaust the metric invariants. Canonical distinct labels extract each graph coefficient with a fixed integer factor; the invariant tensors themselves retain all coincident numerical labels.

The first extra tensor is globally $O_{L^p}(N^{-1/2})$ by the retained bound on $R$. The second has the same bound after fixed broad-central compression. Indeed,

$$
\|H_{ab}\|_{L^p}=O_p(N^{-1/2})
$$

by its quadratic coefficient inequality and Gaussian coefficient norm. The full Hermitian anticommutator has Clifford degrees six and two. Its degree-two part is $O_{L^p}(N^{-3/2})$: the two quartet supports contain the two fixed root labels, output degree two leaves at most four free labels, and the quadratic coefficient estimate applies as above. Thus for $P_A=\mathbf1_{[-A,A]}(G)$,

$$
\left\|P_A\mathsf P_6\frac{\{G,iH_{ab}\}}2P_A\right\|_{L^p}
\le A\|H_{ab}\|_{L^p}+O_p(N^{-3/2})
=O_{A,p}(N^{-1/2}).
$$

Together with (3)–(4), this proves the controlled regression

$$
\boxed{\quad
P_A\Pi_2\mathsf P_6\mathcal L^2ZP_A
=-240P_A\Omega_{ab}P_A-224P_A\mathcal Y_{ab}P_A
+O_{L^p,A}(N^{-1/2}).
\quad}
\tag{5}
$$

No Hamiltonian factor is replaced by an energy inside a Clifford projection: the full anticommutator lift is estimated first, and its lower Clifford component is explicitly removed.

## A stationary recurrence with its remaining tensor

The second-chaos degree-ten term has a unique invariant. There are two residual four-forms and the source two-form, with ten output indices; thus there are no contraction edges. It is a scalar multiple of $\mathsf P_{10}(BG^2)$. The paired quartet must meet all three residual components and therefore has at most one fresh label. Its normalized multiplier is $O(N^3/M)=O(N^{-1})$.

Use the Hermitian lift

$$
F_2=\Pi_2\frac{\{B,G^2\}}2
=\frac{\{B,G^2\}}2-B.
$$

Its degree-ten part equals $\mathsf P_{10}(BG^2)$, and $\|P_AF_2P_A\|\le A^2+1$. Its degree-six part consists of the top product of $B$ and $R=\mathsf P_4(G^2)$, together with the double contraction of $B$ into $\mathsf P_8G^2$. The latter is a fixed multiple of the top-degree part of $H_{ab}G$ and $d_ad_b$, by twice applying the exterior product rule to $G^2$. These terms have global norms $O(N^{-1/2})$, $O(1)$, and $O(N^{-1})$, respectively. Its degree-two part is also $O(1)$, directly from $(q-1)B$ and the degree-two part of $\{B,R\}/2$, where $q=\tau G^2$. Therefore

$$
\|P_A\Pi_2\mathsf P_{10}\mathcal L^2ZP_A\|_{L^p}
=O_{A,p}(N^{-1}).
\tag{6}
$$

This lift removes the whole second-chaos degree-ten component before applying stationarity. Define the remaining Hermitian tensor

$$
\mathcal R_{4,ab}
=\Pi_4(\mathsf P_6+\mathsf P_{10})\mathcal L^2Z.
\tag{7}
$$

It is pure fourth Gaussian chaos and has bounded fixed operator moments by quadratic commutator stability and bounded Gaussian and Clifford projections. No estimate making its adaptive eigenstate expectations small is asserted.

For every exact eigenspace, $P_E\mathcal L^2ZP_E=0$. Combining (2) and (5), then using (1) and (3), gives

$$
\boxed{\quad
\sup_{|E|\le A}
\left\|P_E\left(B+\frac1{10}\mathcal Y_{ab}
+\frac1{160}\mathcal R_{4,ab}\right)P_E\right\|
=O_{L^p,A}(N^{-1/2}).
\quad}
\tag{8}
$$

The supremum is restricted to the spectrum and includes entire eigenspaces. This is a second controlled stationary representation, with the new tensor retained. Its coefficients do not by themselves make a contraction estimate for adaptive eigenstate expectations.

The two Clifford components of (7) have different trace scales:

$$
\|\Pi_4\mathsf P_6\mathcal L^2Z\|_{L^2(\mathrm{HS},\tau)}=O(N^{-1}),
\qquad
\|\Pi_4\mathsf P_{10}\mathcal L^2Z\|_{L^2(\mathrm{HS},\tau)}\asymp1.
\tag{9}
$$

For the upper bounds, a four-quartet coefficient has size $O(N^2M^{-2})=O(N^{-6})$. At output degree six, the quartet union contains at most ten labels outside the fixed source; at output degree ten it contains at most twelve. Wick orthogonality gives squared norms $O(N^{-2})$ and $O(1)$, respectively.

For the lower bound at degree ten, use source $\{0,1\}$ and the four quartets

$$
\{0,2,3,4\},\quad\{2,5,6,7\},\quad
\{5,8,9,10\},\quad\{8,11,12,13\}.
$$

There is exactly one nonzero nested-commutator order: the displayed path order. Its intermediate grade after two steps is six, and its coefficient has magnitude $16$ before the common factor $N^2/(\beta_NM^2)$. The quartets are distinct, so fourth Gaussian projection leaves this coefficient unchanged. Injective relabelings of the twelve nonroot labels give $\Theta(N^{12})$ distinct Gaussian monomials, up to fixed multiplicities. Their squared coefficients are comparable to $N^{-12}$, proving the lower bound. No new enumeration is needed for this path calculation. The small Hilbert–Schmidt size in the first part of (9) is not asserted to imply small operator norm or adaptive diagonal.

Finally, there is no global scalar regression of the form $\Pi_2\mathsf P_6\mathcal L^2Z=\lambda_NZ+o_{L^2(\mathrm{op})}(1)$. The two canonical families in the table each have six freely relabelled indices, hence $\Theta(N^6)$ distinct two-Gaussian Wick monomials. Their coefficients in $Z$ have magnitude comparable to $N/M\asymp N^{-3}$. Their squared Hilbert–Schmidt mass is consequently bounded below by a positive constant. Orthogonality of distinct Gaussian monomials and (4) imply, for an absolute $c>0$ and all sufficiently large $N$,

$$
\boxed{\quad
\inf_{\lambda\in\mathbb R}
\|\Pi_2\mathsf P_6\mathcal L^2Z-\lambda Z\|_{L^2(\mathrm{op})}
\ge c.
\quad}
\tag{10}
$$

The distance between the two limiting rates is sixteen. The disconnected invariants have zero coefficients on these canonical connected patterns and cannot cancel this lower bound. Statement (10) concerns an uncompressed operator regression; it is not a lower bound on any central eigenstate expectation. The next stationary step therefore needs at least the two sextic components separately and the explicit tensor (7), rather than a one-dimensional recursion on $Z$.
