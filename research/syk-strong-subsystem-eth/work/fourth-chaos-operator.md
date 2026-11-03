# Fourth-chaos Hessian decomposition

Status: full physical operator-norm decay of the rescaled fourth Gaussian chaos is proved below, conditional on the supplied Jacobian theorem already used in [channel-fourth-moment.md](channel-fourth-moment.md): $\mathbb E\|NJ^{[4]}\|_{\rm op}^2=O(N^{-1})$. The proof combines an exact Hessian decomposition, Gaussian derivative concentration, and a centered third-derivative Gram comparison. It does not prove a uniform total fourth-transfer-moment limit or strong subsystem ETH. The derivation has not received independent review.

## Setup

Use $N$ Majoranas and put $M=\binom N4$. Let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad
 d_i=\partial_iG=\frac12[\gamma_i,G],\qquad
 x_i=[G,d_i],\qquad J=\sum_i x_i^2.
$$

Here $\partial_i$ is Clifford exterior contraction. Define the selfadjoint $N\times N$ operator block matrix

$$
H_{ij}=\partial_jd_i.
$$

Its entries are anti-Hermitian quadratic operators and satisfy $H_{ji}=-H_{ij}$. Set

$$
C_{ij}=[G,H_{ij}],\qquad
Q=\sum_{i,j}C_{ij}^2=-\operatorname{Tr}_{\rm aux}C^2.
$$

Each $C_{ij}$ is Hermitian and $C_{ji}=-C_{ij}$, so $C$ is anti-Hermitian as a block matrix and $Q\ge0$. Auxiliary partial traces throughout this record are unnormalized. They are not cyclic for general operator-valued blocks.

Write $P_s$ for Clifford degree projection and $\Pi_r$ for homogeneous Gaussian chaos projection. These projections commute. Put $q=\tau G^2$ and $R=P_4(G^2)$.

## Bounded degree projection

For any fixed $k$, the restriction of $P_s$ to Clifford polynomials of degree at most $k$ has completely bounded norm at most a constant $A_k$ independent of $N$.

Indeed, independently change each Majorana sign with mean $\rho\in[0,1]$. Averaging the corresponding Clifford automorphisms gives a unital completely positive map $T_\rho$ satisfying

$$
T_\rho(\Gamma_S)=\rho^{|S|}\Gamma_S.
$$

For even $N$ all sign changes are implemented by unitaries on the full spin representation. Choose $k+1$ distinct fixed values of $\rho$ and invert their Vandermonde matrix. On degree at most $k$, this expresses each $P_s$ as a fixed linear combination of the $T_\rho$. The same bound holds at every auxiliary matrix level.

The analogous fact holds for Gaussian chaos projection on polynomials of bounded Gaussian degree: the Gaussian Ornstein–Uhlenbeck operators are contractions on $L^2$ with values in any Banach space, and the same Vandermonde argument shows

$$
\|\Pi_r Z\|_{L^2(\mathcal B)}\le A_k\|Z\|_{L^2(\mathcal B)}
\quad (\deg_gZ\le k).
$$

We use this with the Banach space of operator columns or rows. It avoids applying scalar hypercontractivity with a moment order proportional to $N$.

## Exact decomposition

The following identities are deterministic for every quartic $G$:

$$
\boxed{\quad
P_8J=4P_8\operatorname{Tr}_{\rm aux}H^4+P_8Q.
\quad}
\tag{1}
$$

Also,

$$
\operatorname{Tr}_{\rm aux}H^2=12qI+2R.
\tag{2}
$$

To prove (1), let

$$
D_{ij}=\partial_jx_i=S_{ij}+C_{ij},\qquad S_{ij}=\{d_i,d_j\}.
$$

The exterior product rule gives this expression. The symmetric matrix $S$ has only degrees zero and four, with exact formula

$$
S=-\frac23P_0(H^2)-2P_4(H^2).
\tag{3}
$$

For the scalar part, the polarized Clifford Euler identity for cubic $d_i$ gives
$\tau\sum_k(\partial_kd_i)(\partial_kd_j)=3\tau(d_id_j)$, while $(H^2)_{ij}=-\sum_k(\partial_kd_i)(\partial_kd_j)$. For the degree-four part, the polarized degree product rule for two cubics gives $P_4\{d_i,d_j\}=-2P_4(H^2)_{ij}$.

The commutator $x_i$ has degrees one and five. The one-contraction term in the square of an odd degree-five Clifford polynomial satisfies

$$
P_8x_i^2=P_8\sum_j(\partial_jx_i)^2.
$$

The degree-one part contributes nothing to either side at degree eight. The cross terms between the symmetric $S_{ij}$ and antisymmetric $C_{ij}$ cancel upon summation over $(i,j)$. Since only degree-four parts contribute at degree eight, (3) yields

$$
P_8\sum_{i,j}S_{ij}^2=4P_8\operatorname{Tr}_{\rm aux}H^4,
$$

proving (1). Applying $\Pi_4$ gives the same exact decomposition for the fourth Gaussian chaos.

For the leading union-size-twelve overlap graphs, the first term in (1) is the four-cycle contribution. The second is the doubled-edge contribution with one pendant attached to each endpoint. Equation (1) includes every smaller-union configuration as well; it is not merely a leading-graph equivalence.

## Jacobian input

The supplied first and second Jacobian bounds imply

$$
\|H\|=O_{\Pr}(N^{-1/2}),\qquad
\|D\|=O_{\Pr}(N^{-1}).
$$

The bounded degree projection observation and (3) give $\|S\|\le A\|H\|^2$, hence

$$
\boxed{\quad \|C\|=O_{\Pr}(N^{-1}).\quad}
\tag{4}
$$

All these estimates hold with exponentially small exceptional probability, with fixed constants. Their fixed positive moments have the corresponding powers of $N$. To obtain the moment statement directly, combine the exponential exceptional event with a crude fixed-moment polynomial bound in the coefficient Euclidean norm, using Cauchy–Schwarz on the exceptional event. The coefficient Gaussian dimension is only $M=O(N^4)$.

The exact first current identity also gives

$$
\left\|\sum_i d_i^\dagger d_i\right\|=O_{L^p}(1)
\tag{5}
$$

for every fixed $p$. No independence between $H,C,d$ is needed in these estimates.

## Cycle concentration

There is an absolute constant $A$ such that

$$
\boxed{\quad
\mathbb E\left\|\Pi_4\operatorname{Tr}_{\rm aux}H^4\right\|_{\rm op}^2
\le A N^{-3}.
\quad}
\tag{6}
$$

In particular its contribution to $NP_8J^{[4]}$ tends to zero in physical operator norm in $L^2$, on the full spin space and therefore under every compression.

### Matrix derivative inequality

For a centered Hermitian matrix-valued Gaussian polynomial $F$ on a spin space of dimension $d$, Gaussian rotation, conditional Gaussian matrix concentration, and Minkowski's inequality give

$$
\mathbb E\|F\|^2
\le A\log(2d)\,
\mathbb E\left\|\sum_I(\partial_{g_I}F)^2\right\|.
\tag{7}
$$

For completeness, join independent $g,g'$ by $g_\theta=g\cos\theta+g'\sin\theta$, $0\le\theta\le\pi/2$. At each $\theta$, $g_\theta$ and $\dot g_\theta$ are independent standard Gaussian vectors. Condition on $g_\theta$, apply the matrix Gaussian-series second-moment bound to $\sum_I\dot g_{\theta,I}\partial_I F(g_\theta)$, and integrate. Jensen's inequality controls $F(g)-\mathbb EF$ by the independent-copy difference. Here $\log(2d)=O(N)$.

### Sparse cyclic frame

Put $E_I=\partial_{g_I}H$. This block matrix is supported on ordered pairs $(i,j)\subset I$; every nonzero block is, up to sign,

$$
(E_I)_{ij}=M^{-1/2}\Gamma_{I\setminus\{i,j\}}.
$$

There are twelve such blocks. For any Hermitian block matrix $W$, let $V_I=\operatorname{Tr}_{\rm aux}(E_IW)$. Finite-term Cauchy–Schwarz gives

$$
\left\|\sum_IV_I^\dagger V_I\right\|,
\quad
\left\|\sum_IV_IV_I^\dagger\right\|
\le A\frac{N^3}{M}\|W\|^2.
\tag{8}
$$

Both inequalities retain the same scale, despite the noncyclic partial trace. For the first, cancel the quadratic involution in each diagonal Cauchy–Schwarz term and sum over the $\binom{N-2}{2}$ possible complements of $(i,j)$, then use $\|\operatorname{Tr}_{\rm aux}W^2\|\le N\|W\|^2$. For the second, group by the complementary pair $(a,b)$ instead: the positive sum over $(i,j)$ lies inside conjugation by $\Gamma_{ab}$ and is bounded by $\operatorname{Tr}_{\rm aux}W^2$. There are $O(N^2)$ complementary pairs. Extending a disjoint-index sum to all indices is legitimate because its terms are positive.

Take $W=H^3$ and define the Hermitian formal cyclic derivative

$$
U_I=2\operatorname{Tr}_{\rm aux}(E_IH^3+H^3E_I).
$$

Equation (8), the inequality $(V+V^\dagger)^2\le2(V^\dagger V+VV^\dagger)$, and the Jacobian moment bound imply

$$
\mathbb E\left\|\sum_IU_I^2\right\|
\le A\frac{N^3}{M}\mathbb E\|H\|^6
=O(N^{-4}).
\tag{9}
$$

The same estimate holds for the column $(\Pi_3U_I)_I$ by the bounded Gaussian chaos projection estimate.

### Noncyclic correction

Let $F=\Pi_4\operatorname{Tr}_{\rm aux}H^4$. Then

$$
\partial_{g_I}F=\Pi_3U_I+Z_I.
$$

At top Clifford degree eight, quadratic factors multiply by the commutative even exterior product. The usual cyclic derivative is therefore exact at that degree. Both the actual derivative and $U_I$ are Hermitian real Clifford polynomials, so their degree-two and degree-six parts vanish. Consequently $Z_I$ has only degrees zero and four.

A uniform support count gives

$$
\mathbb E\sum_I\|P_4Z_I\|_{2,\tau}^2=O(N^{-6}),\qquad
\mathbb E\sum_I\|P_0Z_I\|_{2,\tau}^2=O(N^{-8}).
\tag{10}
$$

Here is the count including the distinguished derivative label. Each coefficient is a product of four quartic supports with size $O(M^{-2})$. One support is the distinguished $I$, and three carry a cubic Wick monomial. For fixed four supports, the auxiliary index sums have only a bounded number of possibilities: every index lies in an intersection of two fixed quartets. If the output Clifford degree is $s$, the union has at most $(16+s)/2$ elements because every union element outside the symmetric difference occurs at least twice. There are therefore $O(N^{10})$ configurations at $s=4$ and $O(N^8)$ at $s=0$. Orthogonality of Gaussian Wick monomials costs at most a fixed factorial. This proves (10), including repeated-support configurations.

The deterministic degree-four coefficient estimate $\|A_4\|\le A N\|A_4\|_{2,\tau}$, recorded in [cubic-frame-concentration.md](cubic-frame-concentration.md), now gives

$$
\mathbb E\left\|\sum_IZ_I^2\right\|
\le\mathbb E\sum_I\|Z_I\|^2=O(N^{-4}).
\tag{11}
$$

Combining (9)–(11) with (7) proves (6). Applying the bounded Clifford projection $P_8$ costs only a fixed constant.

## Commutator-square derivative

For $Q^{[4]}=\Pi_4Q$, the derivative has two parts because

$$
\partial_{g_I}C=[\Gamma_I/\sqrt M,H]+[G,E_I].
\tag{12}
$$

The part containing $[G,E_I]$ does satisfy the required frame bound. For example, the unsymmetrized cubic expression

$$
V_I=\sum_{i,j}C_{ij}[G,(E_I)_{ij}]
$$

obeys

$$
\mathbb E\left\|\sum_IV_I^\dagger V_I\right\|
+
\mathbb E\left\|\sum_IV_IV_I^\dagger\right\|
=O(N^{-4}).
\tag{13}
$$

To see the scale, expand $[G,\gamma_a\gamma_b]=-2(d_a\gamma_b+\gamma_ad_b)$. Each $I$ has only a fixed number of terms. After finite-term Cauchy–Schwarz, extend the disjoint-index sums to all $(i,j,a,b)$. Sum $(i,j)$ using
$\sum_{i,j}C_{ij}^2\le N\|C\|^2I$, sum one derivative index using (5), and sum the remaining Majorana index at cost $N$. Thus the resulting bound is

$$
A\frac{N^2}{M}\|C\|^2
\left\|\sum_a d_a^\dagger d_a\right\|,
$$

whose expectation is $O(N^{-4})$ by (4)–(5). The reversed product is bounded by first summing $(a,b)$ and then $(i,j)$. Gaussian projection to the cubic chaos again preserves this $L^2$ column/row estimate up to an absolute constant.

The other derivative term in (12) leads, at top degree, to the cubic random degree-five current

$$
\boxed{\quad
W_a=P_5\sum_{i,j}C_{ij}\,\partial_aH_{ij}.
\quad}
\tag{14}
$$

Indeed commutation with a quadratic Clifford polynomial differentiates each factor of $\Gamma_I$, giving a sum over $a\in I$ of $\Gamma_{I\setminus a}W_a/\sqrt M$, up to fixed constants and signs. Moving factors to this order changes only lower Clifford degree. After Hermitian symmetrization those errors have only degrees zero and four and admit the same support count as (10).

The additional estimate needed to finish the same derivative proof is

$$
\mathbb E\left\|\sum_a(\Pi_3W_a)^\dagger(\Pi_3W_a)\right\|
+
\mathbb E\left\|\sum_a(\Pi_3W_a)(\Pi_3W_a)^\dagger\right\|
=O(N^{-3}).
\tag{15}
$$

The outer frame over quartets would then contribute $\binom{N-1}{3}/M=O(N^{-1})$, giving the needed derivative variance $O(N^{-4})$. It would follow that $Q^{[4]}=O_{L^2}(N^{-3/2})$, and (1) together with the separately controlled lower Clifford degrees would imply $NJ^{[4]}\to0$ in full physical operator norm.

Applying the ordinary two-versus-two coefficient flattening directly to (14) gives only $O(N^{-2})$ for the squared norm in (15). The needed improvement comes from centering the third-derivative Gram matrix, as proved next. The argument controls physical operator norm without using central compression.

## Centered third-derivative Gram bound

Let $T$ be the rectangular operator matrix with row index $(i,j)$, column index $a$, and entries

$$
T_{(i,j),a}=\partial_aH_{ij}.
$$

Each entry is a Hermitian linear Clifford polynomial, with a signed expansion

$$
T_{(i,j),a}=M^{-1/2}\sum_{b\notin\{i,j,a\}}\epsilon_{ijab}
 g_{\{i,j,a,b\}}\gamma_b,
\qquad \epsilon_{ijab}\in\{-1,1\},
$$

and it vanishes when $i,j,a$ are not distinct. Define

$$
S=T^\dagger T,\qquad S_{\rm c}=\Pi_2S=S-\mathbb ES.
$$

Here and below $\Pi_2$ denotes Gaussian chaos, not Clifford degree. We prove

$$
\boxed{\quad
\bigl(\mathbb E\|S_{\rm c}\|^4\bigr)^{1/4}
\le A N^{-3/2}.
\quad}
\tag{16}
$$

### Scalar comparison array

Replace every signed Clifford coefficient by the positive scalar coefficient. This gives the real $N^2\times N$ Gaussian array

$$
\widetilde T_{(i,j),a}
=M^{-1/2}\sum_{b\notin\{i,j,a\}}g_{\{i,j,a,b\}},
$$

again zero for repeated indices. Put

$$
\widetilde S=\widetilde T^{\mathsf T}\widetilde T
-\mathbb E(\widetilde T^{\mathsf T}\widetilde T).
$$

The linear incidence map from $g$ to $\operatorname{vec}\widetilde T$ has row sum $(N-3)/\sqrt M$ and column sum $24/\sqrt M$. Its Euclidean operator norm is therefore at most $\sqrt{24(N-3)/M}$. Consequently

$$
\|\operatorname{Cov}(\operatorname{vec}\widetilde T)\|
\le \frac{24(N-3)}M=O(N^{-3}).
\tag{17}
$$

For a fixed real unit vector $u\in\mathbb R^N$, the Gaussian vector $\widetilde T u$ has covariance $K_u$ with

$$
\|K_u\|\le A N^{-3},\qquad
\operatorname{Tr}K_u\le A N^{-1},\qquad
\operatorname{Tr}K_u^2\le A N^{-4}.
$$

The first bound follows because contraction against $u$ has Euclidean norm one; the second also follows from the $N^2$ row dimension. The Gaussian quadratic-form tail then gives

$$
\Pr\left(\left|u^{\mathsf T}\widetilde S u\right|
>A[N^{-2}\sqrt t+N^{-3}t]\right)\le2e^{-t}.
$$

Use a $1/4$-net of the real unit sphere with at most $9^N$ points and the standard net bound for a real symmetric matrix. Integrating the resulting tail gives, for $1\le p\le N$,

$$
\bigl(\mathbb E\|\widetilde S\|^{2p}\bigr)^{1/(2p)}
\le A N^{-3/2}.
\tag{18}
$$

Independence between the entries of $\widetilde T$ is not assumed. The covariance estimate (17) accounts for every shared quartic coupling.

### Wick-positive trace comparison

Expand both $S_{\rm c}$ and $\widetilde S$ in quadratic Gaussian Wick monomials. For each pair of auxiliary indices and each Wick monomial, the operator norm of its coefficient in $S_{\rm c}$ is bounded by the corresponding nonnegative scalar coefficient in $\widetilde S$. This follows term by term from $\|\gamma_b\gamma_c\|=1$ and the definition of $\widetilde T$.

The Gaussian expectation of a product of Wick monomials is a nonnegative integer: Wick's rule sums pairings joining different Wick factors, and every surviving pairing has weight one. Thus, after expanding the auxiliary trace of an even power, bounding each normalized Clifford trace in absolute value, and summing, one obtains

$$
\mathbb E\operatorname{Tr}_{\rm aux}\tau(S_{\rm c}^{2p})
\le\mathbb E\operatorname{Tr}_{\rm aux}(\widetilde S^{2p}).
\tag{19}
$$

Centering causes no loss of this comparison, precisely because the expansion uses Wick monomials. It would not follow from treating the negative constant in an ordinary monomial expansion coefficientwise.

Let $d=2^{N/2}$ be the full spin dimension. Since $S_{\rm c}$ is a Hermitian block matrix,

$$
\mathbb E\|S_{\rm c}\|^{2p}
\le d\,\mathbb E\operatorname{Tr}_{\rm aux}\tau(S_{\rm c}^{2p})
\le dN\,\mathbb E\|\widetilde S\|^{2p}.
$$

Take $p=N$. The factor $(dN)^{1/(2N)}$ is bounded uniformly in $N$. Equation (18), followed by monotonicity of moments, proves (16). The same argument gives every fixed moment needed below.

## Cubic current closure

Because $H_{ij}$ is quadratic, commutation with it differentiates one Clifford factor of $G$. Hence

$$
C_{ij}=-2P_4\sum_k d_kT_{(i,j),k}.
$$

In (14), only the degree-four part of $d_kT_{(i,j),k}$ can contribute to degree five after multiplication by another linear $T$ entry. Therefore

$$
W_a=-2P_5\sum_kd_kS_{ka}.
$$

The degree-two part of $S$ is antisymmetric in its auxiliary indices:
$(P_2S)_{ka}=-(P_2S)_{ak}$. At top degree five, an even degree-two factor commutes with a degree-three factor. Consequently the following column identity is exact:

$$
\boxed{\quad W_{\rm col}=2P_5[(P_2S)d_{\rm col}].\quad}
\tag{20}
$$

The degree-zero part of $S$ cannot contribute to $P_5$. Moreover $(\mathbb ES)d_{\rm col}$ has Gaussian degree one and is removed by $\Pi_3$. Thus

$$
\Pi_3W_{\rm col}=2\Pi_3P_5[(P_2S_{\rm c})d_{\rm col}].
\tag{21}
$$

Apply the bounded Clifford and Gaussian projection estimates, followed by Hölder's inequality, (16), and the current bound (5):

$$
\begin{aligned}
\mathbb E\|\Pi_3W_{\rm col}\|^2
&\le A\mathbb E\bigl[\|P_2S_{\rm c}\|^2\|d_{\rm col}\|^2\bigr]\\
&\le A\bigl(\mathbb E\|S_{\rm c}\|^4\bigr)^{1/2}
\bigl(\mathbb E\|d_{\rm col}\|^4\bigr)^{1/2}
=O(N^{-3}).
\end{aligned}
\tag{22}
$$

Each $W_a$ is a real Clifford polynomial of degree five and therefore Hermitian; Gaussian projection preserves this property. The squared row and column norms coincide. This proves (15).

To make the final sparse-frame step explicit, the relevant quartet derivative is a fixed linear combination of

$$
M^{-1/2}\sum_{a\in I}\pm\Gamma_{I\setminus a}(\Pi_3W_a).
$$

Finite-term Cauchy–Schwarz and summation over $I\ni a$ give a factor $\binom{N-1}{3}/M=O(N^{-1})$ for the column square. For the row square, group instead by the complementary triple $I\setminus a$, extend the positive sum over $a$ to all indices, and use the row bound from (22). Thus both derivative-frame variances are $O(N^{-4})$. The lower-degree reordering corrections obey (10)–(11).

Combining this estimate with (13) and the matrix derivative inequality (7) proves

$$
\boxed{\quad \mathbb E\|Q^{[4]}\|_{\rm op}^2=O(N^{-3}).\quad}
\tag{23}
$$

## Fourth-chaos operator conclusion

The exact decomposition (1), the cycle estimate (6), the commutator-square estimate (23), and the bounded degree projection give

$$
\mathbb E\|P_8J^{[4]}\|_{\rm op}^2=O(N^{-3}).
$$

The lower Clifford degrees can be handled directly. A coefficient of $J^{[4]}$ associated with four fixed quartic supports is $O(M^{-2})$: its commutator-root sum has at most sixteen possible indices. The same symmetric-difference union count as (10) gives

$$
\mathbb E\|P_4J^{[4]}\|_{2,\tau}^2=O(N^{-6}),\qquad
\mathbb E\|P_0J^{[4]}\|_{2,\tau}^2=O(N^{-8}).
$$

The deterministic degree-four coefficient estimate then gives physical operator-norm squares $O(N^{-4})$ and $O(N^{-8})$, respectively. There are no other Clifford degrees in $J$. Therefore

$$
\boxed{\quad
\mathbb E\|J^{[4]}\|_{\rm op}^2=O(N^{-3}),\qquad
\mathbb E\|NJ^{[4]}\|_{\rm op}^2=O(N^{-1}).
\quad}
\tag{24}
$$

This holds on the full spin space. In particular it holds after compression by any disorder-dependent projection, including $\mathbf1_{[-R_0,R_0]}(G)$ for any fixed $R_0$.

Combining (24) with the exact Wick decomposition in [channel-fourth-algebra.md](channel-fourth-algebra.md) and the quartic-square estimate in [quartic-square-channel.md](quartic-square-channel.md) yields, for $P=\mathbf1_{[-R_0,R_0]}(G)$,

$$
\|P(NJ-256I)P\|\longrightarrow0
\quad\text{in probability}.
$$

This controls the first degree-operator contribution to the fourth energy-transfer moment uniformly in the central band. The other degree-operator contributions to the total fourth-transfer moment remain separate tasks, and strong subsystem ETH is not established by this result.

The exploratory [hessian_identity.py](../temp/hessian_identity.py) is a small exact integer Clifford-algebra polarization diagnostic for selected overlap graphs. It records why $\operatorname{ad}_G^2R$ does not isolate the pendant contribution by itself; the proof above uses the exact Hessian identity instead. The script is not required for the analytic argument and was left in place without running a background computation.
