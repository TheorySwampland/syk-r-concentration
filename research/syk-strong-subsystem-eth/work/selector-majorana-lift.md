# A Majorana lift of the common-envelope selector

Status: complete finite-dimensional reduction and exact current identity, awaiting independent review. The common-envelope dual is equivalent to a constrained overlap with one universal Clifford projection. An optimizer needs at most $N^2$ exact eigenstates. The existing iid quartic-square theorem supplies an almost-isometric current row, transverse to the Majorana row on central source states. No iid estimate making the envelope subextensive is obtained.

The [entry](../ENTRY.md) was reread in full before this continuation. This note develops the selector in [common-correlation-envelope.md](common-correlation-envelope.md). It retains exact eigenspaces and does not introduce a spectral gap or coherent quasimode replacement.

## Exact lift

Assume that the selected central band is nonempty and each parity block has simple spectrum. The latter holds almost surely for the specified iid ensemble. Let \(\mathscr H\) be the full spinor space and let

$$
V:\mathbb C^N\otimes\mathscr H\longrightarrow\mathscr H,
\qquad V(e_a\otimes\psi)=\gamma_a\psi.
$$

The Clifford relation gives

$$
VV^*=NI,\qquad V^*V=N\Pi,
\tag{1}
$$

where \(\Pi\) is an orthogonal projection of rank \(\dim\mathscr H\). Its blocks on the Majorana label space are \(\Pi_{ab}=\gamma_a\gamma_b/N\).

Write \(B=\mathbf1_{[-1,1]}(H)\). Define \(\mathscr R_H\) to consist of positive operators \(\rho\) on \(\mathbb C^N\otimes\mathscr H\) satisfying

$$
\operatorname{Tr}_{\mathscr H}\rho=I_N/N,
\qquad
\rho=(I_N\otimes B)\rho(I_N\otimes B),
\qquad
[\rho,I_N\otimes H]=[\rho,I_N\otimes P]=0.
\tag{2}
$$

Every such operator has trace one. Let \(\mathcal C_N(H)\) be the covariance family from all positive-parity central eigenstates. Then

$$
\boxed{
\frac{\mathfrak e(\mathcal C_N(H))}{N}
=1-\min_{\rho\in\mathscr R_H}\operatorname{Tr}(\rho V^*V)
=1-N\min_{\rho\in\mathscr R_H}\operatorname{Tr}(\rho\Pi).
}
\tag{3}
$$

To prove this, choose the positive-parity eigenvectors \(\psi_j\) and their negative-parity particle-hole partners \(C\psi_j\). Here \(C\gamma_a=\gamma_a C\), \(CH=HC\), and \(CP=-PC\). Antiunitarity reverses the sign of each bilinear expectation, so their covariance matrices are \(\Gamma_j\) and \(-\Gamma_j\). Simplicity and the two commutation constraints in (2) give the exact decomposition

$$
\rho=\frac1N\sum_{j,s=\pm1}X_{j,s}\otimes P_{j,s},
\qquad X_{j,s}\succeq0,
\qquad\sum_{j,s}X_{j,s}=I_N,
\tag{4}
$$

where \(P_{j,+}=|\psi_j\rangle\langle\psi_j|\) and \(P_{j,-}=|C\psi_j\rangle\langle C\psi_j|\). The Majorana Gram matrix in these states is

$$
\bigl(\langle\psi_{j,s},\gamma_a\gamma_b\psi_{j,s}\rangle\bigr)_{ab}
=I_N-si\Gamma_j.
$$

Consequently

$$
\operatorname{Tr}(\rho V^*V)
=1-\frac1N\sum_{j,s}s\operatorname{Tr}(X_{j,s}i\Gamma_j),
$$

and the selector dual in the envelope note proves (3). No assumption of independence between the selected states and the coefficients is present.

Thus a sufficient iid input for one-mode strong ETH is the following single inequality:

$$
\inf_{\rho\in\mathscr R_H}\operatorname{Tr}(\rho V^*V)
\xrightarrow{\Pr}1.
\tag{5}
$$

The marginal condition is essential: replacing it by trace normalization reduces the problem to the smallest eigenvalue among the individual Majorana Gram matrices, which is a stronger covariance-operator-norm requirement. The scalar value one in (5) is attained by any product state \(I_N/N\otimes\sigma\) with \(\sigma\) supported in the band and commuting with both \(H\) and \(P\).

## Polynomial rank of an optimizer

The minimum in (3) has an optimizer satisfying

$$
\boxed{
\sum_{j,s}\bigl(\operatorname{rank}X_{j,s}\bigr)^2\le N^2,
\qquad
\operatorname{rank}\rho\le N^2.
}
\tag{6}
$$

Indeed choose an extreme minimizing point of the compact feasible selector set. Put \(r_{j,s}=\operatorname{rank}X_{j,s}\). The real vector space of Hermitian perturbations supported on \(\operatorname{Ran}X_{j,s}\) has dimension \(r_{j,s}^2\). If their total dimension exceeded \(N^2\), the map sending a tuple of these perturbations to their sum would have a nonzero kernel. For sufficiently small positive and negative perturbation size, positivity is preserved on each support and the sum remains \(I_N\). This would contradict extremality. Equation (4) gives \(\operatorname{rank}\rho=\sum r_{j,s}\le\sum r_{j,s}^2\).

In particular at most \(N^2\) exact eigenstates are needed by an optimal selector. This does not permit a union bound over a predetermined polynomial family: the selected eigenstates and all label directions remain adaptive to the complete disorder realization. It does identify a polynomial-rank object on which the missing inequality (5) must be proved.

## Current identity and the role of exact energy dephasing

Define the current row operator

$$
W=HV-V(I_N\otimes H),
\qquad W(e_a\otimes\psi)=[H,\gamma_a]\psi.
\tag{7}
$$

In the normalization of the authoritative problem, its unconditional Gaussian second moment is exactly

$$
\boxed{
\mathbb E_J W^*W
=\frac{16(N-4)}{N(N-1)}I
+\frac{48}{N(N-1)}V^*V.
}
\tag{8}
$$

For the diagonal label blocks, every quartic containing \(a\) contributes four times the identity, and their fraction is \(4/N\), giving \(16I/N\). For distinct \(a,b\), each quartic containing both contributes \(4\gamma_a\gamma_b\); its fraction is \(12/[N(N-1)]\). Combining the diagonal and off-diagonal blocks yields (8).

Ordinary operator-norm concentration around this mean cannot supply the required estimate. Since \(W\) maps an \(N\dim\mathscr H\)-dimensional space into \(\mathscr H\), its kernel has dimension at least \((N-1)\dim\mathscr H\). For \(N>4\), the mean in (8) is bounded below by \(16(N-4)/[N(N-1)]\) times the identity. Therefore every realization obeys

$$
\left\|W^*W-\mathbb EW^*W\right\|
\ge\frac{16(N-4)}{N(N-1)}.
\tag{9}
$$

The same rank observation applies after restricting the source to either parity. Relative error \(o(1/N)\) for the full current Gram is thus impossible. Any useful current statement must exploit the exact energy-diagonal constraint on \(\rho\) in (2), rather than uniformly controlling every vector in the tensor product.

There is also a deterministic orthogonality identity:

$$
WV^*=VW^*=8H,
\qquad
W_\perp:=W-\frac8N HV,
\qquad W_\perp V^*=0.
\tag{10}
$$

This follows from \(\sum_a\gamma_aH\gamma_a=(N-8)H\), which is exact for quartic Clifford degree. It separates a forced component of the current from a component orthogonal to the universal Majorana row space. Neither (8) nor (10) may be averaged against an adaptive \(\rho\) as if it were coefficient-independent.

## An actual iid almost-isometry

The [quartic-square theorem](quartic-square-channel.md) gives a quantitative input for the same current row. Write

$$
q=\tau(H^2),\qquad R=[H^2]_4.
$$

Since \(H^2\) has only Clifford grades zero, four, and eight, the single-Majorana conjugation identity yields exactly

$$
\boxed{WW^*=16qI+8R.}
\tag{11}
$$

This is the first-derivative current identity in the cited note. Its proved iid estimate is \(\|R\|=O_{\Pr}(N^{-1/2})\), with exponentially high probability after choosing a fixed large constant. The coefficient chi-square law gives \(q=1+O_{\Pr}(N^{-2})\). Therefore

$$
\boxed{\|WW^*-16I\|=O_{\Pr}(N^{-1/2}).}
\tag{12}
$$

In particular \(T=W^*/4\) is an approximate isometry from the spinor space into the label-spinor space:

$$
T^*T=I+O_{\Pr}(N^{-1/2})
\quad\hbox{in operator norm}.
\tag{13}
$$

For the exact isometry \(U=V^*/\sqrt N\), (10) gives

$$
U^*T=\frac{2H}{\sqrt N},
\qquad
\|U^*TB\|\le\frac2{\sqrt N}.
\tag{14}
$$

Thus the two row spaces are quantitatively transverse when the current is applied to central source states. More explicitly, with \(T_\perp=W_\perp^*/4\),

$$
U^*T_\perp=0,
\qquad
B T_\perp^*T_\perp B
=B+O_{\Pr}(N^{-1/2}),
\tag{15}
$$

because

$$
T_\perp^*T_\perp=\frac1{16}WW^*-\frac4N H^2.
$$

Equations (12)–(15) use an existing operator-norm theorem for the actual iid model; no new diagnostic or independent proof of that theorem was needed here.

They still do not bound the selector overlap in (5). They constrain the row Gram \(WW^*\) and its range in the joint space. The selector is constrained by dephasing in the *right spinor factor*, whereas \(T\) is applied to a source spinor before lifting. No bound has been established that forces every balanced \(\rho\in\mathscr R_H\) to place almost \(1/N\) of its mass on \(\Pi\). This is the precise missing connection between the iid almost-isometry and a subextensive common envelope.

## Remaining estimate

A separate coefficient-fiber idea has a finite-dimensional limitation. For a prescribed normalized selected-sector vector $\psi$, the equation $(I-P_\psi)H(J)\psi=0$ gives at most $2(D_N-1)$ real linear constraints on the $M=\binom N4$ real coefficients. Thus the coefficient space admitting that vector as an eigenstate has dimension at least $M-2(D_N-1)$. This lower bound is $180,2550,6760$ at $N=10,18,26$, respectively, so reconstruction of all quartic coefficients up to a scalar from one eigenstate is impossible there. Along the specified subsequence, $N=34$ is the first size at which this dimension argument no longer rules out such uniqueness. A large-size uniqueness theorem would still need a quartic witness or another rank argument; none was obtained in this route. This count neither supplies fresh conditional Gaussian noise at a disorder-selected eigenvector nor proves that such noise disappears asymptotically.

The new simplification is (3) together with (6): the common-envelope question is exactly a lower bound on one universal projection against positive, balanced, energy-diagonal joint states, and a worst state can be chosen with polynomial rank. Equations (12)–(15) place the known iid current estimate inside this lifted formulation. To advance the iid problem, one must show that the actual quartic eigenstate equation forbids an order-one deficit in (5), including for adaptive selectors of this polynomial rank. The known fractional covariance deficit gives no convergence to one here. The current mean and its deterministic rank obstruction specify why a direct Gaussian covariance replacement is insufficient.

The subsequent [balanced quasimode construction](balanced-quasimode-selector.md) satisfies every constraint except exact stationarity at rank $N$, with vanishing overlap and commutator trace norm $O(N^{-1/2}(\log N)^{-c})$. Its exact dephasing has thermal overlap $1+o_{\Pr}(1)$ instead. Thus any commutator-penalty certificate needs a growing multiplier; the exact stationary problem is unchanged.

The later [prescribed-frame theorem](prescribed-frame-polarization.md) proves thermal overlap for diffuse label effects fixed on each spin orbit, uniformly over adaptive eigenstate assignments. The [conditional covariance theorem](conditional-covariance-chaos.md) also controls the conditional signed payoff of arbitrary original-disorder effects transplanted to fresh ordered states after fixed quartic OU time. Adaptive rank-one effects reoptimized in their own Hamiltonian remain outside both conclusions.
