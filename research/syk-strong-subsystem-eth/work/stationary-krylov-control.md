# Operator control of a stationary Krylov step

Status: the small quadratic error in the first stationary-corrector identity remains small under every fixed number of physical commutators, including when its coefficients depend on the disorder. This proves a bounded, quantitatively controlled second stationary representative. The accompanying exact coefficient calculation shows that its sextic regression has two different feedback rates and leaves an explicit higher-chaos tensor. No decay of the adaptive exact-state covariance is proved. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The main input is the common physical analytic strip from [uniform-breaking-strength.md](uniform-breaking-strength.md). The previous [stationary-corrector identity](fixed-probe-stationary-corrector.md) is used without rerunning its algebra or estimates.

## Quadratic stability under commutators

Write $K=\sqrt N G$ and $\mathcal L=\operatorname{ad}_K$. On the retained event of failure at most $Ce^{-cN}$, there is a constant strip width $s_0>0$, independent of $N$, such that

$$
\sup_{\substack{v\in\mathbb R^N,\ \|v\|=1\\ |\operatorname{Re}z|\le s_0}}
\|e^{-zK}\gamma(v)e^{zK}\|\le2.
\tag{1}
$$

The bound is simultaneous over all real directions. The imaginary part of $z$ is handled by unitary conjugation.

Let $A$ be any Hermitian pure quadratic Clifford operator. It may depend arbitrarily on the realized disorder. Orthogonal canonical form of its real antisymmetric coefficient matrix gives

$$
A=\sum_{j=1}^{N/2}\lambda_j\,i\gamma(v_j)\gamma(w_j),
\qquad
\|A\|_{\mathrm{op}}=\sum_j|\lambda_j|,
\tag{2}
$$

where $(v_1,w_1,\ldots)$ is a real orthonormal frame. The norm identity is on full spin space. Equation (1) holds for this frame even when it was chosen from $A$ after observing $K$. Therefore

$$
\sup_{|\operatorname{Re}z|\le s_0}
\|e^{-zK}Ae^{zK}\|\le4\|A\|.
$$

Cauchy differentiation at zero proves the deterministic on-event bound

$$
\boxed{\quad
\|\mathcal L^mA\|\le4m!s_0^{-m}\|A\|,
\qquad m\ge0.
\quad}
\tag{3}
$$

This estimate has no factor growing with $N$. It uses the exact quadratic canonical form, not a bound by $\|K\|^m$ and not an independence assumption on $A$.

For a fixed-degree Gaussian-polynomial quadratic $A_N$ whose coefficients have at most polynomial dependence on $N$, (3) also transfers an $L^p$ error estimate to every fixed commutator order. The exponentially small complement contributes negligibly: the crude inequality $\|\mathcal L^mA_N\|\le(2\|K\|)^m\|A_N\|$, Gaussian polynomial moments, and Hölder bound it by a polynomial in $N$ times an exponentially small factor. Consequently, if $\|A_N\|_{L^p}=O_p(N^{-1/2})$ for every fixed $p$, then

$$
\boxed{\|\mathcal L^mA_N\|_{L^p}=O_{m,p}(N^{-1/2}).}
\tag{4}
$$

The same conclusion holds for a fixed polynomial in $\mathcal L$ applied to $A_N$.

## The first corrector is a controlled polynomial representative

Fix $B=i\gamma_a\gamma_b$, $a\ne b$, and put

$$
\beta_N=\frac{32(N-4)}{N-1},
\qquad
Z=-\beta_N^{-1}\mathsf P_6\mathcal L^2B.
$$

The retained fixed-root estimate says

$$
\mathsf P_2\mathcal L^2B=\beta_NB+E_N,
\qquad E_N\text{ is Hermitian quadratic},
\qquad \|E_N\|_{L^p}=O_p(N^{-1/2}).
\tag{5}
$$

Only Clifford degrees two and six occur in $\mathcal L^2B$. Define $D_N=\beta_N^{-1}E_N$. Then the following is an exact full-operator identity:

$$
\boxed{\quad
Z=B-\beta_N^{-1}\mathcal L^2B+D_N,
\qquad \|D_N\|_{L^p}=O_p(N^{-1/2}).
\quad}
\tag{6}
$$

Applying (4) yields, for every fixed $m$,

$$
\boxed{\quad
\mathcal L^mZ
=\mathcal L^mB-\beta_N^{-1}\mathcal L^{m+2}B
+O_{L^p(\mathrm{op})}(N^{-1/2}).
\quad}
\tag{7}
$$

A fixed bilinear probe is the product of two Majoranas, so (1) bounds its conjugation by four in the same strip. Its fixed physical commutators are therefore $O_{L^p}(1)$. Equation (7) proves

$$
\|\mathcal L^mZ\|_{L^p(\mathrm{op})}=O_{m,p}(1).
\tag{8}
$$

Thus the next iteration is quantitatively legitimate in operator norm. Commutating the first small error does not silently promote it to order one.

Every positive-order physical commutator has zero compression to a whole eigenspace. Hence (6) also gives $P_EZP_E=P_EBP_E+O(N^{-1/2})$, uniformly in $E$, as already established. Equation (7) extends this control to fixed polynomial representatives while retaining the same globally small remainder.

## A second stationary representative

The new [graded recurrence](stationary-krylov-grade.md) proves

$$
\mathsf P_2\mathcal L^2Z=-80B+F_N,
\qquad\|F_N\|_{L^p}=O_p(N^{-1/2}).
\tag{9}
$$

Since $Z$ has Clifford degree six, $\mathcal L^2Z$ has only degrees two, six, and ten. Set

$$
Z^{(2)}=\frac1{80}(\mathsf P_6+\mathsf P_{10})\mathcal L^2Z.
\tag{10}
$$

Equations (8)–(9), bounded fixed-grade projection, and exact stationarity give

$$
\boxed{\quad
\|Z^{(2)}\|_{L^p}=O_p(1),\qquad
\sup_E\|P_E(B-Z^{(2)})P_E\|=O_{L^p}(N^{-1/2}).
\quad}
\tag{11}
$$

The error is uniform over all eigenspaces and every vector within a degeneracy. It also controls a bounded positive stationary weight by taking its pairing with (11), without treating that weight as coefficient independent. The operator $Z^{(2)}$ has Gaussian degrees two and four and Clifford degrees six and ten. Its bounded norm is not a vanishing estimate.

The same graded proof gives a more informative bounded-energy representation. Define

$$
\mathcal Y_{ab}=\mathsf P_6\frac1{2i}[X_a,X_b],
\qquad X_a=\frac{i\sqrt N}{2}d_a,
$$

and

$$
\mathcal R_{ab}
=\Pi_4(\mathsf P_6+\mathsf P_{10})\mathcal L^2Z.
$$

Then for every fixed $A<\infty$,

$$
\boxed{\quad
\sup_{|E|\le A}
\left\|P_E\left(B+\frac1{10}\mathcal Y_{ab}
+\frac1{160}\mathcal R_{ab}\right)P_E\right\|
=O_{L^p,A}(N^{-1/2}).
\quad}
\tag{12}
$$

The supremum is restricted to the spectrum. Both $\mathcal Y_{ab}$ and $\mathcal R_{ab}$ have bounded fixed operator moments. The latter is pure fourth Gaussian chaos and is retained in full; its coefficient $1/160$ does not establish that its adaptive expectation is small. The only possible second-chaos, degree-ten term is an $O(N^{-1})$ multiple of $\mathsf P_{10}(BG^2)$. The graded note removes it centrally using the full anticommutator lift $\Pi_2\{B,G^2\}/2$ and bounds the lift's lower Clifford components explicitly.

The two grades in $\mathcal R_{ab}$ have different annealed sizes. Four quartets contributing to its degree-six part have at most ten freely assignable labels after fixing $a,b$. Their coefficients have scale $N^2M^{-2}$, so Wick orthogonality gives

$$
\|\Pi_4\mathsf P_6\mathcal L^2Z\|_{L^2(\mathrm{HS},\tau)}=O(N^{-1}).
$$

This is not a small operator-norm bound: the degree-six coefficient inequality would lose $N^{3/2}$. The degree-ten part has order-one Hilbert–Schmidt mass. A four-quartet path attached to one of the fixed roots has twelve free labels and a nonzero highest-current coefficient, giving a positive constant lower bound for its squared Hilbert–Schmidt expectation. Neither part is discarded in (12).

## Why one scalar recurrence does not close

Let

$$
\Omega_{ab}=\frac1{4i}\bigl([\gamma_a,W_b]-[\gamma_b,W_a]\bigr),
\qquad W_a=\frac N8\mathsf P_5[G,d_a].
$$

The first corrector is exactly

$$
Z=-\frac{N-1}{N-4}(\Omega_{ab}+\mathcal Y_{ab}).
$$

The second-chaos, degree-six part of the next current has distinct leading rates:

$$
P_A\Pi_2\mathsf P_6\mathcal L^2ZP_A
=-240P_A\Omega_{ab}P_A-224P_A\mathcal Y_{ab}P_A
+O_{L^p,A}(N^{-1/2}).
\tag{13}
$$

Here $P_A=\mathbf1_{[-A,A]}(G)$. The proof uses sixteen new exact one-pair coefficients, followed by central control of two disconnected invariant lifts. The [compact certificate](stationary-krylov-regression.json) and [generator](stationary_krylov_regression.py) are retained; no earlier coefficient computation was rerun.

The two canonical coefficient families each have order-one Gaussian Hilbert–Schmidt mass. Their different rates imply

$$
\inf_{\lambda\in\mathbb R}
\|\Pi_2\mathsf P_6\mathcal L^2Z-\lambda Z\|_{L^2(\mathrm{op})}\ge c>0
$$

for all sufficiently large $N$. Thus the next step cannot be justified by replacing the same-disorder sextic regression by a single scalar times $Z$. Equations (9), (12), and (13) are the controlled recurrence; the extra tensor $\mathcal R_{ab}$ remains necessary.

## Exact-state scope

A stationary polynomial $p(\mathcal L^2/16)B$ with $p(0)=1$ has exactly the same diagonal compression as $B$. Reducing its annealed Hilbert–Schmidt norm therefore supplies no upper bound on the maximum of those diagonal compressions without an additional estimate.

The retained [polarized central quasimodes](subsystem-quasimode.md), including their [broad central support refinement](balanced-quasimode-selector.md), explain why a globally or coherently small fixed-polynomial representative is too strong. A fixed stationary polynomial differs from $B$ by $[K,C]$ with $\|C\|=O(1)$ on the analytic-strip event. On those polarized quasimodes its absolute expectation therefore stays $1-o(1)$. The useful target is the adaptive exact-eigenspace estimate in (12), or a weighted estimate exploiting exact stationarity more strongly than a bounded commutator penalty.

No such suppression of $\mathcal R_{ab}$ or of its combination with $\mathcal Y_{ab}$ has been established here. The advance is a controlled operator recurrence and an explicit identification of the same-disorder feedback that a successful iteration must retain.
