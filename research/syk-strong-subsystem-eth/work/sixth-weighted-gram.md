# Weighted derivative Gram estimate for mixed sixth chaos

Status: a centered weighted third-derivative Gram estimate closes the highest Gaussian-chaos, highest Clifford-degree parts of both mixed traces $\operatorname{Tr}_{\rm aux}H^2C^2$ and $\operatorname{Tr}_{\rm aux}HCHC$ at operator $L^2$ scale $N^{-5/2}$. These are terms in the sixth-current Hessian expansion. The remaining double-Hessian-current square is not estimated here, and the full sixth-current limit is not claimed. The derivation awaits independent review.

The completed combination of these component estimates is the [uniform sixth-current concentration theorem](sixth-current-concentration.md). That record is authoritative for the final broad-central limit; statements below about separate components describe this note’s proof scope.

The [entry](../ENTRY.md) was read in full. The input bounds and bounded degree projections are those already proved in [fourth-chaos-operator.md](fourth-chaos-operator.md).

## Setup

Use $N$ Majoranas, $M=\binom N4$, and normalized quartic Gaussian $G$. Let

$$
d_i=\partial_iG,\qquad
H_{ij}=\partial_jd_i,\qquad
C_{ij}=[G,H_{ij}],\qquad
T_{(i,j),a}=\partial_aH_{ij}.
$$

Write $\mathsf P_s$ for Clifford degree projection and $\Pi_j$ for homogeneous Gaussian chaos projection. The established bounds, including every fixed positive moment, are

$$
\|H\|=O(N^{-1/2}),\qquad
\|C\|=O(N^{-1}),\qquad
\|d_{\rm col}\|=O(1).
\tag{1}
$$

The entries of $H,C,T$ have Clifford degree two, four, and one, respectively. The quadratic $H_{ij}$ are anti-Hermitian and alternating in $i,j$; $H$ is self-adjoint as an auxiliary block matrix. Each $T_{(i,j),a}$ is Hermitian.

For products of these entries at their maximal Clifford degree, multiplication is exterior multiplication. In particular even-degree factors commute at that degree. Auxiliary traces are used cyclically below only after projecting to this top degree.

## Weighted Gram theorem

Let $\mathcal H$ act on the first index of the row pair $(i,j)$ by the block matrix $H$. Define

$$
K^{(1)}=T^\dagger\mathcal H^2T.
$$

The second placement has entries

$$
K^{(2)}_{ab}
=\mathsf P_6\sum_{i,j,k,l}
T_{(i,j),a}H_{ik}H_{jl}T_{(k,l),b}.
$$

If necessary take the Hermitian auxiliary block part before $\mathsf P_6$; this does not change the top component. Both placements satisfy

$$
\boxed{\quad
\|\Pi_4\mathsf P_6K^{(1)}\|_{L^p(\Pr;\mathrm{op})}
+\|\Pi_4K^{(2)}\|_{L^p(\Pr;\mathrm{op})}
=O_p(N^{-5/2})
\quad}
\tag{2}
$$

for every fixed $p<\infty$. The first estimate also holds without $\mathsf P_6$. Permuting the two indices of each row pair changes signs only and preserves the bound.

### Scalar comparison array

Replace each signed Clifford coefficient by its positive scalar coefficient. With harmless fixed multiplicities absorbed in constants, the resulting real Gaussian arrays are

$$
\widetilde H_{ij}
=M^{-1/2}\sum_{\{a,b\}\cap\{i,j\}=\varnothing}
g_{\{i,j,a,b\}},
\qquad
\widetilde T_{(i,j),a}
=M^{-1/2}\sum_{b\notin\{i,j,a\}}g_{\{i,j,a,b\}},
$$

with repeated indices excluded. The first sum is over unordered complementary pairs. The array $\widetilde H$ is symmetric.

The coefficient maps obey

$$
\|g\mapsto\operatorname{vec}\widetilde H\|\le CN^{-1},
\qquad
\|g\mapsto\operatorname{vec}\widetilde T\|\le CN^{-3/2}.
\tag{3}
$$

For the first map, a row has $O(N^2)$ nonzero entries and a column has at most twelve, all of magnitude $M^{-1/2}$. For the second, these counts are $O(N)$ and at most twenty-four. The geometric mean of row and column sums proves (3).

For a real unit vector $u\in\mathbb R^N$, reshape $\widetilde T u$ as the $N\times N$ matrix $Y_u$. Uniformly for $1\le p\le cN$ with any fixed $c$, Gaussian linear-form estimates and sphere nets give

$$
\begin{aligned}
\|\|\widetilde H\|\|_{L^p}&\le C_cN^{-1/2},\\
\left\|\sup_{\|u\|=1}\|Y_u\|\right\|_{L^p}&\le C_cN^{-1},\\
\left\|\sup_{\|u\|=1}\|Y_u\|_{\rm F}\right\|_{L^p}
&\le C_cN^{-1/2}.
\end{aligned}
\tag{4}
$$

For the middle inequality, each trilinear form $v^\mathsf TY_uw$ has variance at most $CN^{-3}$ by (3). A fixed-radius net on three $N$-dimensional unit spheres has $\exp(CN)$ points and gives the claimed $N^{-1}$ scale. For the last inequality, $\widetilde T u$ is an $N^2$-dimensional Gaussian vector with covariance norm $O(N^{-3})$ and covariance trace $O(N^{-1})$. Its norm has scale $N^{-1/2}$; a net over $u$ costs only $\exp(CN)$ points. These estimates account for all coefficient correlations.

### Scalar weighted Gram fluctuation

For the first placement, put

$$
\widetilde K^{(1)}
=\widetilde T^\mathsf T(\widetilde H^2\otimes I)\widetilde T.
$$

For fixed $u$ its quadratic form is

$$
f_u=u^\mathsf T\widetilde K^{(1)}u
=\|\widetilde H Y_u\|_{\rm F}^2.
$$

Differentiating through both correlated Gaussian arrays and using (3),

$$
|\nabla_g f_u|
\le C N^{-1}\|\widetilde H\|\,\|Y_u\|\,\|Y_u\|_{\rm F}
+C N^{-3/2}\|\widetilde H\|^2\|Y_u\|_{\rm F}.
\tag{5}
$$

Thus (4) and Hölder's inequality give
$\||\nabla_g f_u|\|_{L^p}\le C_cN^{-3}$ for $p\le cN$.

The scalar Gaussian rotation argument gives the dimension-free estimate
$\|f_u-\mathbb Ef_u\|_{L^p}\le C\sqrt p\,\||\nabla_gf_u|\|_{L^p}$.
One may derive it by joining two independent Gaussian vectors along a quarter circle and conditioning on each tangent vector. Taking $p$ a fixed multiple of $N$ and applying a fixed-radius net in the output $u$ sphere therefore gives

$$
\|\widetilde K^{(1)}-\mathbb E\widetilde K^{(1)}
\|_{L^{2N}(\Pr;\mathrm{op})}
\le CN^{-5/2}.
\tag{6}
$$

The second placement has scalar comparison
$\widetilde K^{(2)}
=\widetilde T^\mathsf T(\widetilde H\otimes\widetilde H)\widetilde T$.
Its quadratic form is $\operatorname{Tr}(Y_u^\mathsf T\widetilde H Y_u\widetilde H)$, up to a row-pair transpose. Its differential has the same upper bound (5), so (6) holds for it too. Positivity of this second scalar quadratic form is not required.

Gaussian chaos projection on polynomials of degree at most four is a fixed linear combination of Gaussian Ornstein–Uhlenbeck contractions. Hence (6) also holds for $\Pi_4\widetilde K^{(j)}$, with a fixed constant independent of $N$ and the moment order.

### Wick-positive operator comparison

In the fourth-chaos expansion, each coefficient of the physical weighted Gram matrix is bounded in operator norm by the corresponding nonnegative scalar coefficient of $\widetilde K^{(j)}$. The expectation of a product of Gaussian Wick monomials is a nonnegative integer. Expanding the auxiliary trace of an even power therefore gives

$$
\mathbb E\operatorname{Tr}_{\rm aux}\tau
[(\Pi_4K^{(j)})^{2p}]
\le
\mathbb E\operatorname{Tr}_{\rm aux}
[(\Pi_4\widetilde K^{(j)})^{2p}],
\tag{7}
$$

with a Hermitian block part used for the second placement if needed. The projection to Clifford degree six can instead be applied after this comparison, since it has dimension-independent completely bounded norm on degree at most six.

Taking $p=N$ costs only the bounded factor
$(2^{N/2}N)^{1/(2N)}$ when converting the normalized spin trace to physical operator norm. Equation (6), followed by monotonicity of moments, proves (2).

## Mixed sixth-chaos trace

Define the Hermitian top-degree operators

$$
F_1=\Pi_6\mathsf P_{12}\operatorname{Tr}_{\rm aux}(H^2C^2),
\qquad
F_2=\Pi_6\mathsf P_{12}\operatorname{Tr}_{\rm aux}(HCHC).
$$

Then

$$
\boxed{\qquad
\mathbb E\|F_1\|^2+\mathbb E\|F_2\|^2=O(N^{-5}).
\qquad}
\tag{8}
$$

Use the matrix Gaussian derivative inequality from the fourth-chaos proof. It is enough to show that each Gaussian derivative column and row has squared norm $O(N^{-6})$ in expectation. The factor $\log(2^{N/2})=O(N)$ then gives (8).

Write $E_I=\partial_{g_I}H$ and $V_I=\Gamma_I/\sqrt M$. The covariance derivative is

$$
\partial_{g_I}C=[V_I,H]+[G,E_I].
$$

At top Clifford degree twelve, the formal cyclic derivative of each mixed trace is exact. The differentiated $H$ terms have weights made from one $H$ and two $C$ factors, of block norm $O(N^{-5/2})$. The sparse Hessian frame estimate therefore gives variance

$$
C\frac{N^3}{M}\,O(N^{-5})=O(N^{-6}).
\tag{9}
$$

The differentiated $C$ terms have weights $H^2C$, $CH^2$, or $HCH$, each of block norm $O(N^{-2})$. The part $[G,E_I]$ is bounded by the same positive sparse sum as in the fourth-chaos proof, with that weight in place of $C$:

$$
C\frac{N^2}{M}\|{\rm weight}\|^2\|d_{\rm col}\|^2.
$$

Its expected size is $O(N^{-6})$.

### The previously costly derivative part

For $[V_I,H]$, commuting a quartic with a quadratic removes one label from each. At top degree, after collecting the coefficient quartet, the derivative is a fixed linear combination of

$$
M^{-1/2}\sum_{a\in I}
\pm\Gamma_{I\setminus a}\,(\Pi_5Z_a),
\qquad
Z_a=\mathsf P_9\sum_{i,j}({\rm weight})_{ij}T_{(i,j),a}.
\tag{10}
$$

Transposing an alternating pair changes only signs. Use the exact relation
$C_{ij}=-2\mathsf P_4\sum_b d_bT_{(i,j),b}$.
At top degree nine, each column in (10) becomes a fixed signed weighted-Gram contraction

$$
Z_{\rm col}=\pm2\mathsf P_9 K^{(j)}d_{\rm col},
\tag{11}
$$

with the first placement for $H^2C$ or $CH^2$ and the second placement for $HCH$. Terms related by pair-index reversal have the same bounds. The exact overall sign is immaterial for the estimate; no noncommuting lower-degree term survives the displayed top projection.

Only $\Pi_4K^{(j)}$ can contribute to the fifth Gaussian chaos of (11). The weighted Gram theorem and bounded Gaussian and Clifford projections give

$$
\|\Pi_5Z_{\rm col}\|_{L^2(\Pr;\mathrm{op})}
\le C\|\Pi_4K^{(j)}\|_{L^4}\|d_{\rm col}\|_{L^4}
=O(N^{-5/2}).
\tag{12}
$$

The degree-nine entries are real Hermitian Clifford polynomials, so their row and column norms agree. Summing the sparse outer quartet in (10) contributes
$\binom{N-1}{3}/M=O(N^{-1})$
to the square of either frame norm. This proves the required $O(N^{-6})$ bound for the last derivative part.

All projections are onto bounded degree, so their constants are independent of $N$. Equations (9)–(12) close the full gradient variance and prove (8).

## Scope

The estimate removes the two mixed $H,C$ trace terms at the scale needed for the highest-chaos sixth-current limit. Its mechanism is the smaller fluctuation of a weighted derivative Gram matrix, rather than the operator norm of the weight times the uncentered Gram norm. The companion [mixed-current estimate](sixth-mixed-current-bound.md) closes the degree-twelve $E=[G,[G,H]]$ square, and [sixth-chaos-hessian.md](sixth-chaos-hessian.md) combines the complete top-degree bound using a shorter decoupling proof for the mixed traces. The weighted Gram theorem remains a standalone estimate. Lower Clifford degrees and Gaussian chaoses are still needed for the full $Q_3$ limit.
