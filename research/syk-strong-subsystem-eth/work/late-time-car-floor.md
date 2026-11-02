# A finite-size late-time floor for scalar CAR

Status: proposed complete finite-$N$ argument for the specified symmetry subsequence. The same-flavor scalar-CAR error has a Cesàro mean asymptotic to $1/2$ at late time, so its small-error approximation cannot hold uniformly for all times. The proof does not locate the onset time and does not decide strong subsystem ETH. New deductions await independent review.

The full entry was read before this continuation. The quantity studied here is the intrinsic matrix error from [two-root factorization](two-root-factorization.md), not a fluctuation of a normalized scalar trace.

## Statement

Let $N=8k+2$, $K_N=\sqrt N H_N$, $X(t)=e^{itK_N}\gamma_1e^{-itK_N}$, and use the full normalized trace. Put

$$
c_N(t)=\mathbb E\tau[X(t)\gamma_1],
\qquad
f_N(t)^2=\mathbb E\left\|
\frac{\{X(t),\gamma_1\}}2-c_N(t)I
\right\|_2^2.
$$

Then

$$
\boxed{
\lim_{T\to\infty}\frac1T\int_0^T f_N(t)^2\,dt
=\frac12+O(N^{-1}).
}
\tag{1}
$$

More explicitly, the limit lies between $\frac12-3/N-4/N^2$ and $\frac12+3/N$. The estimates use the actual iid quartic ensemble. The order of limits in (1) is fixed $N$ first, then $T\to\infty$; no polynomial or logarithmic bound on the required time follows.

## Generic nonresonance of sector energy sums

The selected parity block has, almost surely, distinct unordered pair sums $E_i+E_j$, with $i\le j$. This strengthens its previously established almost-sure simple spectrum.

To exhibit a witness, write $n=N/2$, which is odd, and use the commuting quartic Hamiltonian

$$
H_0=\sum_{a<b}5^{\ell(a,b)}Z_aZ_b,
$$

where $\ell$ assigns distinct positive integers to the pairs. In a fixed parity block its basis states are spin strings $z\in\{\pm1\}^n$ of fixed product. Equality of two energy-pair sums forces equality of every pair-product coefficient, because the superincreasing powers cannot cancel coefficients in $\{-4,-2,0,2,4\}$. Thus

$$
zz^\mathsf T+ww^\mathsf T=z'z'^\mathsf T+w'w'^\mathsf T.
\tag{2}
$$

The diagonal entries on both sides are two, so the equality of off-diagonal coefficients suffices for (2). If $z,w$ are linearly independent, equality of these rank-two Gram matrices implies $(z',w')=(z,w)O$ for an orthogonal $2\times2$ matrix $O$. Both row types $(1,1)$ and $(1,-1)$ occur up to sign, because $w\ne\pm z$. Their images must again be corners of the square $\{\pm1\}^2$, forcing $O$ to be a signed column permutation. Since $n$ is odd, negating a spin string changes its parity. The fixed-parity condition therefore excludes column sign changes, leaving only the same unordered pair. The rank-one case $w=z$ is immediate; $w=-z$ is excluded by parity.

Consequently $H_0\otimes I+I\otimes H_0$, restricted to the symmetric square of the selected sector, has simple spectrum. Its discriminant is a nonzero polynomial in the quartic coupling coordinates. Absolute continuity of the Gaussian law proves the asserted pair-sum nonresonance almost surely. Equivalently, all nonzero gaps in that sector are nondegenerate.

## The cross-parity Majorana block

On this subsequence, the exact particle-hole antiunitary exchanges parity sectors and commutes with $H_N$. Hence both sectors have the same ordered eigenvalues $E_1,\ldots,E_D$, $D=2^{N/2-1}$. Choose eigenbases in that common order. The odd Hermitian unitary $\gamma_1$ has the block form

$$
\gamma_1=\begin{pmatrix}0&B\\B^\dagger&0\end{pmatrix},
\qquad B\in U(D).
$$

Set

$$
s(J)=\frac1D\sum_i|B_{ii}|^2.
$$

This small diagonal weight has a uniform disorder expectation bound:

$$
\boxed{\mathbb Es\le\frac2N.}
\tag{3}
$$

For any unit vectors $v,w$ in the full Hilbert space, put $a_i=\langle v,\gamma_iw\rangle$. The Clifford relations give $\{\sum_i\overline a_i\gamma_i,\sum_i a_i\gamma_i\}=2\sum_i|a_i|^2I$, so the operator norm of the first sum is at most $\sqrt{2\sum_i|a_i|^2}$. Testing it between $v,w$ proves $\sum_i|a_i|^2\le2$.

Apply this pointwise to an eigenvector pair with the same energy in opposite parity sectors. Determinant-one Majorana rotations preserve the ensemble and both ordered sector eigenvalue labels, and act transitively on coordinate Majoranas. Thus the disorder expectation of each coordinate contribution is at most $2/N$. Averaging over eigenvalue labels gives (3). No independence between the two eigenvectors is used.

## Exact long-time OTOC contraction

Let

$$
F_J(t)=\tau[X(t)\gamma_1X(t)\gamma_1].
$$

The positive-parity block contributes

$$
\frac1D\sum_{i,j,k,l}
e^{it\sqrt N(E_i-E_j+E_k-E_l)}
B_{ij}\overline B_{kj}B_{kl}\overline B_{il};
$$

the other block is its complex conjugate. Pair-sum nonresonance leaves only $i=j,k=l$ and $i=l,k=j$, with their common diagonal intersection counted once. Writing $d_i=B_{ii}$,

$$
\overline F_J:=\lim_{T\to\infty}\frac1T\int_0^T F_J(t)\,dt
=\frac{2\operatorname{Re}\sum_{i,k}d_id_k\overline B_{ki}\overline B_{ik}
-\sum_i|d_i|^4}{D}.
\tag{4}
$$

The nonnegative symmetric matrix $M_{ik}=|B_{ki}||B_{ik}|$ has every row sum at most one by Cauchy–Schwarz and unitarity. Thus $\|M\|\le1$, and

$$
\left|\sum_{i,k}d_id_k\overline B_{ki}\overline B_{ik}\right|
\le\sum_i|d_i|^2.
$$

Since $\sum_i|d_i|^4\le\sum_i|d_i|^2$, (4) gives

$$
|\overline F_J|\le3s(J),
\qquad |\mathbb E\overline F_J|\le\frac6N.
\tag{5}
$$

All traces are bounded by one, so disorder expectation commutes with this Cesàro limit by dominated convergence.

## Scalar covariance at late time

The annealed scalar covariance tends to the disorder-averaged diagonal weight:

$$
c_N(t)\longrightarrow m_{0,N}:=\mathbb Es(J),
\qquad0\le m_{0,N}\le2/N.
\tag{6}
$$

One elementary proof conditions on the Gaussian direction $\Theta=J/\|J\|$. Eigenvectors depend only on $\Theta$, while every energy difference scales by the independent positive Gaussian radius. For distinct ordered eigenvalues the gap is nonzero almost surely. The radius has an integrable density, so its Fourier transform tends to zero at every nonzero gap. Dominated convergence over the direction and the finite eigenvalue sum leaves exactly the diagonal terms. This proof supplies no useful uniform rate in $N$ or in the smallest gap.

## Intrinsic variance floor

For Hermitian involutions $X(t)$ and $\gamma_1$, exact algebra gives

$$
\tau\left(\frac{\{X(t),\gamma_1\}}2\right)^2
=\frac{1+F_J(t)}2.
$$

Therefore

$$
f_N(t)^2=\frac12+\frac12\mathbb EF_J(t)-c_N(t)^2.
$$

Using (5)–(6) proves (1) and its displayed explicit bounds. The surviving $1/2$ comes from the unitarity terms in the anticommutator square, while the nontrivial four-point phase average is small. This is a concrete finite-size contribution that any putative uniform-in-time scalar-CAR estimate must eventually encounter.

The same conclusion has an Abelian form:

$$
\lim_{\eta\downarrow0}2\eta\int_0^\infty e^{-2\eta t}f_N(t)^2\,dt
=\frac12+O(N^{-1}).
\tag{7}
$$

Thus an unweighted global $L^2$ error estimate, or a normalized exponentially weighted error bound that is uniformly $o(1)$ for all $\eta>0$, is impossible. A bound restricted to $\eta\ge N^{-a}$ or to polynomial times is not excluded by this result.

## A compact transition-frequency contribution

The floor cannot be assigned entirely to arbitrarily high transition frequencies. Let $\mathcal L_J=\operatorname{ad}_{K_N(J)}$ on the full operator Hilbert space and define

$$
X_R(t)=e^{it\mathcal L_J}\mathbf1_{[-R,R]}(\mathcal L_J)\gamma_1.
$$

This cutoff is on energy differences, not on the central energy band. The averaged local Liouvillian measure has second moment exactly $16$, so

$$
\sup_t\mathbb E\|X(t)-X_R(t)\|_2^2\le\frac{16}{R^2}.
$$

Let $\mathcal F_R(t)=\{X_R(t),\gamma_1\}/2-\mathbb E\tau\{X_R(t),\gamma_1\}I/2$. Anticommutation with $\gamma_1$ is a Hilbert–Schmidt contraction, and subtracting the annealed scalar is an orthogonal projection in the joint disorder/operator Hilbert space. Hence the $L^2$ distance between $\mathcal F_R$ and the full scalar-CAR error is at most $4/R$, uniformly in time.

Minkowski's inequality in the Cesàro time norm and (1) imply

$$
\liminf_{T\to\infty}\frac1T\int_0^T
\mathbb E\|\mathcal F_R(t)\|_2^2\,dt
\ge\left(\sqrt{\tfrac12-O(N^{-1})}-\frac4R\right)_+^2.
\tag{8}
$$

For a sufficiently large fixed $R$, this is a positive constant at large $N$. Thus even compact transition frequencies carry a genuine late-time matrix-variance contribution. Uniform damping of the deterministic scalar Volterra resolvent on such frequencies does not, by itself, control the full noncommutative error.

## Scope of the obstruction

The logarithmic-time estimate and the late-time floor concern different orders of limits. Together they show that the scalar-CAR approximation has a genuine finite-size breakdown, rather than merely an artifact of an exponential upper envelope. They do not show that the breakdown occurs at logarithmic time, nor that its onset produces a useful collision gap or strong ETH.

The floor concerns $f_N(t)^2$, not $b_N(t)-c_N(t)^2$. Their earlier comparison has an off-flavor error, which need not remain small at late times; the floor cannot be transferred to two-root factorization by discarding that term. The exact energy-diagonal assertion remains a separate target.

