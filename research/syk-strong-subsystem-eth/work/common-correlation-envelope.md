# A common correlation envelope

Status: a new gap-free geometric reduction, with complete deterministic and rotation-averaging derivations awaiting independent review. It extends the earlier covariance covering criterion by allowing a common positive envelope for the covering error. No estimate of that envelope for iid quartic eigenstates is proved. The original strong subsystem ETH assertion remains unresolved.

The entry and authoritative input were read before developing this route. Afterward, [orientation-criterion.md](orientation-criterion.md) was consulted to distinguish the result from the existing operator-norm entropy criterion. No diagnostic calculation was rerun.

## One-mode bound

Let \(\mathcal C\) be any compact family of real antisymmetric \(N\times N\) contractions. For the application these are the covariance matrices of all selected exact eigenstates, including all vectors in a degenerate eigenspace if necessary. Define its common positive envelope cost by

$$
\mathfrak e(\mathcal C)
=\inf\left\{\operatorname{Tr}Q:
Q=Q^{\mathsf T}\succeq0,\quad Q\in\mathbb R^{N\times N},\quad
Q+i\Gamma\succeq0\quad(\Gamma\in\mathcal C)\right\}.
\tag{1}
$$

Complex conjugation also gives \(Q-i\Gamma\succeq0\), hence \(Q\succeq0\). The identity is feasible, so \(0\le\mathfrak e(\mathcal C)\le N\). An optimizer exists: a minimizing sequence has bounded trace and therefore lies in a compact subset of the positive cone.

The same definition applies to any bounded antisymmetric family, including residual matrices of norm at most two below; its cost is finite but need not be bounded by \(N\). The explicit positive constraint gives cost zero for the empty family.

Let \((u,v)\) be a Haar orthonormal two-frame. Every feasible \(Q\) satisfies

$$
|u^{\mathsf T}\Gamma v|^2
\le(u^{\mathsf T}Qu)(v^{\mathsf T}Qv)
\le\left(\frac{u^{\mathsf T}Qu+v^{\mathsf T}Qv}{2}\right)^2.
\tag{2}
$$

The first inequality is the Cauchy–Schwarz inequality for the positive Hermitian form \(Q+i\Gamma\): its diagonal on a real vector is the corresponding \(Q\)-quadratic form, while the squared modulus of its mixed entry is at least \(|u^{\mathsf T}\Gamma v|^2\). The right side of (2) is common to the entire family. Since each frame vector has second moment \(I/N\),

$$
\boxed{
\mathbb E_R\sup_{\Gamma\in\mathcal C}
|(R\Gamma R^{\mathsf T})_{12}|
\le\frac{\mathfrak e(\mathcal C)}N.
}
\tag{3}
$$

There is no eigenstate count in this estimate. In particular, for the iid quartic covariance family \(\mathcal C_N(H)\), the condition

$$
\mathfrak e(\mathcal C_N(H))/N\xrightarrow{\Pr}0
\tag{4}
$$

would prove one-mode strong ETH. Indeed, condition on \(H\), add an independent Haar spin rotation, use (3), and remove the conditioning by orthogonal invariance of the iid quartic law. The cost is rotation invariant and bounded by \(N\). Convergence in probability in (4) therefore also gives convergence of its normalized expectation. Add the vanishing empty-band probability, with discrepancy two as required by the original convention.

No eigenbasis regularity, gap estimate, or replacement of an exact eigenstate by a quasimode enters this implication.

## A finite-dimensional dual

For a finite family \(\mathcal C=\{\Gamma_j\}_{j=1}^L\), (1) is an explicit semidefinite optimization problem. One may equivalently allow complex Hermitian \(Q\) and impose both inequalities \(Q\succeq\pm i\Gamma_j\). Averaging a feasible \(Q\) with its complex conjugate gives a real feasible matrix with the same trace. Strict feasibility holds at \(Q=2I\). Standard finite-dimensional Lagrange duality then gives the exact identity

$$
\boxed{
\mathfrak e(\mathcal C)
=\max_{\substack{X_{j,s}\succeq0\\
\sum_{j,s}X_{j,s}=I}}
\sum_{j=1}^L\sum_{s\in\{-1,1\}}
s\operatorname{Tr}(X_{j,s}i\Gamma_j).
}
\tag{5}
$$

The dual variables form a positive operator-valued partition of the identity on the \(N\)-dimensional Majorana label space. Thus the missing iid input can also be stated as suppression of every such weighted selector. This is a covariance-family question on an \(N\)-dimensional space, although the family itself can have exponentially many members.

For a single matrix,

$$
\mathfrak e(\{\Gamma\})=\operatorname{Tr}|i\Gamma|.
\tag{6}
$$

The matrix \(|i\Gamma|\) is feasible. Conversely, trace the two inequalities against the positive and negative spectral projections of \(i\Gamma\) and add them. This proves the lower bound in (6).

## Combining a cover with a common remainder

The envelope criterion alone is complementary to the earlier entropy criterion. A useful stronger formulation combines them.

Choose \(K\) center matrices \(C_1,\ldots,C_K\), each an antisymmetric contraction, and assign to every \(\Gamma\in\mathcal C\) a center \(C_{\ell(\Gamma)}\). Let

$$
\mathcal R=\{\Gamma-C_{\ell(\Gamma)}:\Gamma\in\mathcal C\}.
$$

For each center the conditional sphere-coordinate argument from the earlier orientation note gives the moment-generating-function bound

$$
\mathbb E_R e^{s u^{\mathsf T}C_\ell v}
\le\exp\left(\frac{s^2}{2(N-1)}\right).
$$

Applying this to both signs and optimizing the exponential bound for their maximum gives

$$
\mathbb E_R\max_{\ell\le K}|u^{\mathsf T}C_\ell v|
\le\sqrt{\frac{2\log(2K)}{N-1}}.
$$

Apply (2) to a common envelope for the residual family. The result is

$$
\boxed{
\mathbb E_R\sup_{\Gamma\in\mathcal C}|u^{\mathsf T}\Gamma v|
\le
\sqrt{\frac{2\log(2K)}{N-1}}
+\frac{\mathfrak e(\mathcal R)}N.
}
\tag{7}
$$

Consequently it suffices to cover the exact covariance family by \(\exp(o(N))\) centers with a common residual envelope of trace \(o(N)\), in probability. A conventional operator-norm cover of radius \(\delta\) is the special case \(Q=\delta I\). The earlier criterion for every fixed \(\delta>0\) follows by first using (7) at that radius and then sending \(\delta\) to zero. Formula (7) permits much larger residual operator-norm diameter when all residuals share an inexpensive envelope.

For example, if all residual matrices are contractions supported on one common subspace \(V_N\) of dimension \(r_N=o(N)\), then \(Q=P_{V_N}\) is feasible and the residual contribution is at most \(r_N/N\). This remains true for an exponentially large family. As an abstract geometric comparison, the operator-norm unit ball of antisymmetric matrices on \(r\) dimensions has real dimension \(r(r-1)/2\). Volume comparison implies fixed-radius covering entropy of order at least \(r^2\). Taking \(r\asymp\sqrt N\) therefore gives families with order-\(N\) covering entropy but an envelope contribution \(O(N^{-1/2})\). Finite exponentially large separated subfamilies have the same contrast. This example concerns covariance-matrix geometry; no claim is made that such a family is the iid SYK eigenstate family.

Conversely, the family of all coordinate-plane matrices \(e_ae_b^{\mathsf T}-e_be_a^{\mathsf T}\) has only polynomial size, but its envelope cost is \(N\). Average a feasible matrix over signed coordinate permutations: the result is \(qI\), and each plane constraint requires \(q\ge1\). Thus (3) alone would miss this easy entropy case, while the combined bound (7) handles it by using the family itself as centers.

## Extension to a fixed subsystem

The same construction gives an explicit criterion for every even local correlation, not only bilinears.

For a state \(\psi\), let \(T_\psi^{(2p)}\) be its real alternating \(2p\)-point Majorana correlation form, with the usual phase making the Clifford monomial Hermitian. It has absolute value at most one on every orthonormal \(2p\)-frame. Put \(d_p=\binom Np\), and define the real flattening on \(\bigwedge^p\mathbb R^N\) by

$$
\mathsf B_p(T)_{I,J}=T(e_{i_1},\ldots,e_{i_p},e_{j_1},\ldots,e_{j_p}),
\qquad |I|=|J|=p.
\tag{8}
$$

Entries with overlapping supports are zero. If \(x=u_1\wedge\cdots\wedge u_p\) and \(y=u_{p+1}\wedge\cdots\wedge u_{2p}\), then \(T(u_1,\ldots,u_{2p})=x^{\mathsf T}\mathsf B_p(T)y\).

Choose \(K_p\) center forms that themselves have absolute value at most one on orthonormal frames. Assign each exact eigenstate form to a center. Suppose one real positive matrix \(Q_p\) satisfies, for every residual form \(S\),

$$
\begin{pmatrix}
Q_p&\mathsf B_p(S)\\
\mathsf B_p(S)^{\mathsf T}&Q_p
\end{pmatrix}\succeq0.
\tag{9}
$$

The positive-block Cauchy–Schwarz inequality bounds every residual evaluation by \((x^{\mathsf T}Q_px+y^{\mathsf T}Q_py)/2\). Under a common Haar rotation,

$$
\mathbb E_Rxx^{\mathsf T}=\mathbb E_Ryy^{\mathsf T}=I/d_p.
$$

This identity follows directly from signed-coordinate symmetry, which kills distinct wedge-coordinate cross terms, and permutation symmetry, which makes the diagonal entries equal; the wedge vector has norm one. Here \(p\) is fixed and \(N>2p\).

For a center, condition on the first \(2p-1\) frame vectors. The remaining evaluation is a linear functional of the last sphere coordinate, with coefficient norm at most one, because the center is bounded by one on every completion to an orthonormal frame. Its moment-generating-function bound therefore has variance parameter \(1/(N-2p+1)\). The analogue of (7) is

$$
\boxed{
\mathbb E_R\sup_\psi
|T_\psi^{(2p)}(u_1,\ldots,u_{2p})|
\le
\sqrt{\frac{2\log(2K_p)}{N-2p+1}}
+\frac{\operatorname{Tr}Q_p}{\binom Np}.
}
\tag{10}
$$

Thus a sufficient condition for the original fixed-\(m\) target is that, for each \(1\le p\le m\), the actual central exact-eigenstate family admits such a cover and envelope with

$$
\log K_p=o(N),\qquad
\operatorname{Tr}Q_p=o\!\left(\binom Np\right)
\tag{11}
$$

in probability. To see the trace-norm implication explicitly, expand the reduced state in the even local Clifford basis. Its discrepancy is at most the sum of the absolute values of its nonidentity coefficients. There are only \(\sum_{p=1}^m\binom{2m}{2p}\) such coefficients. Apply (10) to each, cap each expectation bound by one, and use iid spin invariance. The empty-band convention is handled separately as above.

## Exact remaining step

The reduction exposes a different geometric input from a microscopic gap estimate: prove a small common envelope, possibly after a subexponential cover, for the actual family of iid quartic eigenstate correlation tensors. No such iid estimate has been obtained here. Small individual Frobenius norm, scalar spectral laws, and fixed-index tails do not supply it. In particular, the reduction does not turn the existing fractional covariance deficit into vanishing discrepancy.

The one-mode semidefinite dual (5) is a concrete alternative formulation of this missing input. It asks whether a positive operator-valued selector on Majorana label space can combine the covariances of many different exact eigenstates to retain an order-\(N\) total polarization. Controlling that selector, or finding a quartic mechanism that forces its value to be \(o(N)\), would advance this route.

The subsequent [Majorana lift](selector-majorana-lift.md) represents this dual by a positive, energy-diagonal state with label marginal $I_N/N$ and a universal Clifford projection. An optimizer has rank at most $N^2$, and the actual quartic current row is asymptotically isometric. Neither fact yet bounds its adaptive projection overlap; the small-envelope problem remains open.
