# Pure-subsystem central quasimode

Status: derived extension of the [cubic dynamical theorem](cubic-dynamical-compression.md) and [positive energy-filter argument](resonant-kernel-obstruction.md) to every fixed number of subsystem modes. It concerns the actual independent Gaussian quartic ensemble. A diagonal choice also permits a nonquantitatively slowly increasing subsystem. These results await independent review and do not concern exact eigenvectors.

## Statement

Fix $m\geq1$ and a nonempty bounded open interval $J$ whose closure lies in $(-1,1)$. For the specified sequence $N=8k+2$, there are measurable positive-parity unit vectors and energy centers

$$
\psi_N=|0\rangle^{\otimes m}\otimes u_N,
\qquad e_N\in J,
$$

on an event of probability tending to one, such that

$$
\boxed{
\|(H_N-e_N)\psi_N\|=o_{\Pr}(N^{-1/2}).
}
\tag{1}
$$

The first $m$ modes are exactly pure. Their trace-norm discrepancy from the infinite-temperature state is therefore the maximal value

$$
\left\|\rho_{\{1,\ldots,m\}}(\psi_N)-2^{-m}I\right\|_1
=2(1-2^{-m}).
\tag{2}
$$

The vector can be selected using only the bath quartic coefficients and the quartic coefficients with exactly one subsystem Majorana. This independence is essential for controlling the remaining terms.

Moreover, there is a deterministic integer sequence $m_N\to\infty$, which can be required to grow below any prescribed diverging upper envelope and to satisfy $m_N\leq N^{1/4}$, for which (1) holds with the first $m_N$ modes exactly in their joint vacuum. No explicit admissible growth rate is asserted.

## Exact decomposition and parity

Put $L=N-2m$, $M=\binom N4$, and $M_r=\binom Lr$. Denote the subsystem Jordan–Wigner Majoranas by $\alpha_a$, their parity by $P_A$, and the bath Majoranas by $\beta_b$. In the original tensor convention,

$$
\gamma_a=\alpha_a\otimes I\quad(a\leq2m),
\qquad
\gamma_{2m+b}=P_A\otimes\beta_b.
$$

Separate the Hamiltonian according to its number of subsystem indices:

$$
H_N=H^{(0)}+H^{(1)}+W_m.
$$

The zero-index part is

$$
H^{(0)}=\sqrt{a_0}\,I\otimes G_L,
\qquad a_0=\frac{M_4}{M},
$$

where $G_L$ is variance-one quartic SYK on the bath. For the one-index part define independent normalized Hermitian cubics

$$
Q_a=M_3^{-1/2}\sum_{|T|=3}J_{a,T}\,i\beta_T,
\qquad 1\leq a\leq2m.
$$

They are independent of $G_L$. With $\xi_a=i\alpha_aP_A$, direct Jordan–Wigner multiplication gives

$$
H^{(1)}=\sqrt{\frac{M_3}{M}}\sum_{a=1}^{2m}\xi_a\otimes Q_a.
\tag{3}
$$

Let $|j\rangle$ be the subsystem occupation state with only mode $j$ occupied and put

$$
C_j=\frac{Q_{2j-1}+iQ_{2j}}{\sqrt2},
\qquad
V^{(m)}=\sum_{j=1}^mC_j^\dagger C_j,
\qquad
v_N=\frac{2M_3}{M}.
$$

Since $\xi_{2j-1}|0\rangle^{\otimes m}=i|j\rangle$ and $\xi_{2j}|0\rangle^{\otimes m}=-|j\rangle$, equation (3) yields the exact identity

$$
H^{(1)}(|0\rangle^{\otimes m}\otimes u)
=i\sqrt{v_N}\sum_{j=1}^m|j\rangle\otimes C_ju,
$$

and hence

$$
\|H^{(1)}(|0\rangle^{\otimes m}\otimes u)\|^2
=v_N\langle u,V^{(m)}u\rangle.
\tag{4}
$$

Choose $u$ in positive bath parity. The initial product state then has positive total parity. Each $C_j$ flips bath parity while $|j\rangle$ has odd subsystem parity, so (4) remains in the correct total sector. The other terms also preserve total parity. No special bath congruence class modulo eight is needed: the dynamical and sector-trace inputs apply to either parity sector for every sufficiently large even $L$.

## Simultaneously small cubic coupling

The cubic multi-time argument extends from two colors to any fixed $2m$ colors without a new contraction mechanism. Gaussian Wick pairing still matches equal colors only; after each pairing the same fundamental Majorana estimate applies. Every fixed word therefore converges to $2m$ tracial CAR fields with covariance

$$
\frac{\{q_a(v_t),q_b(v_u)\}}2
=\delta_{ab}h(t-u)I,
\qquad h(t)=c(t)^3.
$$

Fixed-word energy weighting, parity transfer, and Gaussian concentration extend in the same way. Constants can depend on fixed $m$; no estimate uniform in growing $m$ is being assumed.

Let $K_L=\sqrt L\,G_L$ and average the summed intensity over fixed physical time:

$$
V^{(m)}_S=\frac1{2S}\int_{-S}^S
e^{itK_L}V^{(m)}e^{-itK_L}\,dt.
$$

If $\lambda_\ell\geq0$, $\sum_\ell\lambda_\ell=1$, are the eigenvalues of the time-kernel operator from the cubic dynamical theorem, the limiting spectral variable is

$$
\boxed{
Z_{S,m}=m+\sum_{j=1}^m\sum_\ell\lambda_\ell\varepsilon_{j\ell},
}
\tag{5}
$$

where all signs are independent uniform Rademachers. Indeed the even bilinears associated with different color pairs commute, and diagonalizing the same time-kernel operator within each pair gives the product sign trace.

The law is supported in $[0,2m]$, and zero belongs to its support for every fixed finite $S$ and $m$. Given $\epsilon>0$, choose a finite set of $\ell$ with omitted weight at most $\epsilon/(2m)$ and make all signs on that set negative for all $j$. The remaining contribution is at most $\epsilon$. This event has positive probability, even though its probability can be extremely small.

The cutoff proof in the cubic dynamical theorem now uses a constant $\Lambda$ above the high-probability bound for $\|V^{(m)}\|$. Such a constant exists for fixed $m$ by the cubic norm estimate and a finite union bound. Equation (5), the weighted fixed-moment law, and its concentration then give, for every fixed $S$ and every fixed bath interval $J_0$ of nonempty interior,

$$
\inf_{\substack{u\in\operatorname{Ran}\mathbf1_{J_0}(G_L)\\\|u\|=1}}
\langle u,V^{(m)}_Su\rangle\xrightarrow{\Pr}0.
\tag{6}
$$

Apply the positive time-frequency filter from the resonant-kernel note to $V^{(m)}$. Its positivity and norm bound are precisely the hypotheses needed there. For every fixed $w>0$ and fixed open $J_0$, equation (6) implies

$$
\inf_{\substack{E\in J_0\\u\in\operatorname{Ran}\mathbf1_{[E-w/\sqrt L,E+w/\sqrt L]}(G_L)\\\|u\|=1}}
\sum_{j=1}^m\|C_ju\|^2
\xrightarrow{\Pr}0.
\tag{7}
$$

The infimum omits empty windows. This is an existence statement for some center, not for every center. All selected vectors may depend on the realized cubic fields.

For fixed $m$, diagonalizing (7) in its width and target error supplies deterministic $w_L,\epsilon_L\downarrow0$ and a measurable positive-parity bath vector with center $E_L$ in a fixed interval compactly contained in $J$ such that, with probability tending to one,

$$
\|(G_L-E_L)u_L\|\leq\frac{w_L}{\sqrt L},
\qquad
\sum_{j=1}^m\|C_ju_L\|^2\leq\epsilon_L^2.
\tag{8}
$$

Only $G_L$ and the one-index cubic coefficient families enter this choice.

## Independent remainder

The coefficients in $W_m$ have at least two subsystem indices and are independent of the information used in (8). Their conditional operator second moment is exactly scalar:

$$
\mathbb E_{W_m}W_m^2=b_{N,m}I,
\qquad
b_{N,m}=\frac1{\binom N4}
\sum_{r=2}^{\min(4,2m)}\binom{2m}{r}\binom L{4-r}.
\tag{9}
$$

Each normalized quartic monomial squares to the identity, and independence kills the cross terms. If $R$ is the number of subsystem indices in a uniform four-element subset, then $b_{N,m}=\Pr(R\geq2)\leq\mathbb E\binom R2$, giving the useful uniform bound

$$
\boxed{
b_{N,m}\leq
\frac{6(2m)(2m-1)}{N(N-1)}.
}
\tag{10}
$$

Conditionally on the selected normalized product state,

$$
\mathbb E_{W_m}\|W_m(|0\rangle^{\otimes m}\otimes u_L)\|^2
=b_{N,m}.
$$

For fixed $m$, and more generally for $m=o(\sqrt N)$, the remainder therefore has norm $o_{\Pr}(N^{-1/2})$ on this selected vector. This is a vector bound obtained from independence; it does not assert an operator-norm bound on $W_m$.

## Residual and physical normalization

Set $\psi_N=|0\rangle^{\otimes m}\otimes u_L$ and $e_N=\sqrt{a_0}E_L$. The bath residual and one-index image have orthogonal subsystem occupation supports. Equations (4) and (8) give

$$
\begin{aligned}
\|(H_N-e_N)\psi_N\|^2
&\leq2\left[
\frac{a_0w_L^2}{L}
+v_N\epsilon_L^2
\right]+2\|W_m\psi_N\|^2.
\end{aligned}
\tag{11}
$$

For fixed $m$, $a_0\to1$, $L/N\to1$, and $Nv_N\to8$. Equation (10) and Markov's inequality therefore prove (1). Since the bath centers were kept in a compact subinterval of $J$ and $\sqrt{a_0}\to1$, the full centers eventually lie in $J$.

In the physical normalization $\mathcal H_N=\sqrt N H_N$, equation (1) is

$$
\|\bigl(\mathcal H_N-\sqrt N e_N\bigr)\psi_N\|=o_{\Pr}(1).
$$

The use of $\sqrt L G_L$ in the dynamical input is consistent with this scale because $L/N\to1$. There is no estimate here relative to exponentially small many-body level spacings.

## A slowly increasing subsystem

For each integer $j$, apply (7) with $m=j$, width $w=1/j$, and summed intensity threshold $j^{-2}$. Choose a sufficiently large size threshold $N_j$ so that the required event has probability at least $1-1/j$ for every subsequent admissible $N$. Enlarge the thresholds so they increase, $N_j\geq j^4$, $N_j>4j$, and any prescribed diverging upper envelope is at least $j$ thereafter.

Set $m_N=j$ between successive thresholds. The chosen vector then obeys (8) with $w=\epsilon=1/j$. The first two terms of $N$ times (11) tend to zero. From (10),

$$
\mathbb E\left[N\|W_{m_N}\psi_N\|^2\right]
\leq C\frac{m_N^2}{N}\leq C N^{-1/2},
$$

so the remaining term tends to zero in probability as well. This proves the growing-subsystem assertion.

The diagonal choice absorbs all dependence on $m$, the moment order, the time cutoff, and the small endpoint mass in (5). It provides an existence sequence, not a uniform theorem for a specified power or logarithmic growth of $m_N$.

## Projection to the exact central subspace

Let $\Pi=\mathbf1_{[-1,1]}(H_N)$ in positive parity. The centers are separated from the band boundary by a fixed positive distance. The spectral theorem and (1) imply

$$
q_N=\|(I-\Pi)\psi_N\|^2=o_{\Pr}(N^{-1}).
$$

Normalize $\chi_N=\Pi\psi_N/\sqrt{1-q_N}$. It remains a quasimode of the same residual order. Let $P_0=|0\rangle\langle0|^{\otimes m}\otimes I$. Since $P_0\psi_N=\psi_N$,

$$
\langle\chi_N,P_0\chi_N\rangle
\geq1-\frac{q_N}{1-q_N}.
$$

Measuring the subsystem vacuum projector therefore gives

$$
\boxed{
\left\|\rho_{\{1,\ldots,m\}}(\chi_N)-2^{-m}I\right\|_1
\geq2(1-2^{-m})-\frac{2q_N}{1-q_N}.
}
$$

The deficit from the maximal discrepancy is $o_{\Pr}(N^{-1})$, also for the selected growing sequence $m_N$. These are coherent vectors in the exact central spectral subspace, not exact energy eigenvectors. Thus approximate-subsystem thermalization fails at this residual scale while the original strong diagonal ETH proposition remains unresolved.
