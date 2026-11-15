# Exact transfer rank and a current-resolvent criterion

Status: complete proposed finite-size reduction and obstruction, not independently reviewed. The zero-frequency transfer matrix of an exact eigenstate has rank at most one on the specified symmetry subsequence. Positivity then converts isotropy of a regularized current-resolvent Gram matrix, together with a small second residual eigenvalue, into local ETH. Neither required estimate is proved for iid quartic SYK. The original strong subsystem ETH proposition remains unresolved.

The successor [quartic realization](transfer-realization.md) implements the collapsing-frequency obstruction with actual CAR probes and an exact central eigenstate of a normalized, simple-spectrum correlated quartic model. It also proves an exact pole cancellation and a weaker target-specific criterion for observables of degree divisible by four. The new [finite-size probe](transfer-rank-probe.md) resolves the criterion's terms in separate iid draws at $N=10,18,26$; it supplies no asymptotic uniform estimate.

The later [positive-polynomial criterion](transfer-christoffel-criterion.md) distinguishes isotropy from identification of the full scalar law. All fixed full probe-matrix even moments converging uniformly to the actual atom-free Dyson laws would suffice for exact-state ETH. Christoffel constants at zero quantify the finite-moment estimate and decrease to zero for those laws. Such probe-matrix convergence is unproved; the collapsing-frequency examples instead retain a limiting zero mass, and the coherent-window criterion remains stronger.

The [entry](../ENTRY.md), [problem](../input/63-syk-strong-subsystem-eth.md), and [input authority statement](../input/README.md) were read before the existing report. This direction uses the rank of the opposite-parity eigenspace at the exact source energy. It differs from scalar transfer moments, channel estimates, and a coherent quasimode argument.

## A positive transfer matrix

Write $K=\sqrt N H_N$, and let $\psi$ be a normalized exact positive-parity eigenvector, $K\psi=e\psi$. Let $Q_1,\ldots,Q_s$ be odd Hermitian unitaries satisfying

$$
\{Q_a,Q_b\}=2\delta_{ab}I.
$$

Individual Majoranas are one choice. Define the real antisymmetric matrix

$$
\Gamma^Q_{ab}=\langle\psi,iQ_aQ_b\psi\rangle\quad(a\ne b),
\qquad \Gamma^Q_{aa}=0.
$$

For a Borel frequency set $B\subset\mathbb R$, define the positive matrix-valued measure

$$
M_\psi(B)_{ab}
=\langle Q_a\psi,\mathbf1_{\{K_--e\in B\}}Q_b\psi\rangle.
\tag{1}
$$

Here $K_-$ is the negative-parity block. Exact CAR gives

$$
M_\psi(\mathbb R)=I_s-i\Gamma^Q,
\qquad 0\le M_\psi(B)\le I_s-i\Gamma^Q\le2I_s.
\tag{2}
$$

The last inequality follows because both $I_s-i\Gamma^Q$ and its complex conjugate are positive. Also

$$
\operatorname{rank}M_\psi(B)
\le\operatorname{rank}\mathbf1_{\{K_--e\in B\}}.
\tag{3}
$$

The [simple-spectrum argument](obstruction-route.md) applies almost surely at every fixed admissible $N$. The particle-hole antiunitary $C$ satisfies $C^2=1$, $C\gamma_a=\gamma_aC$, $CP=-PC$, and $CK=KC$. Thus the opposite-parity eigenspace at $e$ is exactly $\mathbb C C\psi$ almost surely. If

$$
w_a=\langle C\psi,Q_a\psi\rangle,
$$

then

$$
M_\psi(\{0\})_{ab}=\overline{w_a}w_b,
\qquad \operatorname{rank}M_\psi(\{0\})\le1.
\tag{4}
$$

The rank may be zero. This statement concerns exact eigenstates and the exact zero atom, without a spectral-window approximation.

## A rank-to-covariance inequality

Suppose positive Hermitian matrices $F,R$ obey

$$
F+R=I_s-i\Gamma,
$$

where $\Gamma$ is real antisymmetric. For a real number $c$ and an integer $r\ge0$ with $2r<s$, set

$$
\epsilon_R=\|\operatorname{Re}F-cI_s\|,
\qquad
\epsilon_I=\|\operatorname{Im}F\|,
\qquad
\zeta=\lambda_{r+1}(R),
$$

where eigenvalues of $R$ are decreasing and real/imaginary parts are entrywise. Then

$$
\boxed{\|\Gamma\|\le2\epsilon_R+\epsilon_I+\zeta.}
\tag{5}
$$

**Proof.** Retain the largest $r$ eigenvalues of $R$, writing $R=S+T$ with $S,T\ge0$, $\operatorname{rank}S\le r$, and $\|T\|=\zeta$. The real matrix $\operatorname{Re}S$ has rank at most $2r$: the real part of each positive rank-one complex matrix has real rank at most two. Choose a real unit vector $u$ in its kernel. With $E_R=\operatorname{Re}F-cI_s$,

$$
1-c=u^{\mathsf T}\operatorname{Re}T\,u+u^{\mathsf T}E_Ru
\le\zeta+\epsilon_R.
$$

Since $\operatorname{Re}R=(1-c)I_s-E_R$ is positive on real vectors,

$$
\|\operatorname{Re}R\|\le\zeta+2\epsilon_R.
\tag{6}
$$

For any positive Hermitian matrix $A=S_0+iT_0$ with $S_0$ real symmetric and $T_0$ real antisymmetric,

$$
\|T_0\|\le\|S_0\|.
\tag{7}
$$

Indeed positivity on the complexification of any real two-plane gives

$$
|x^{\mathsf T}T_0y|^2
\le(x^{\mathsf T}S_0x)(y^{\mathsf T}S_0y)
-(x^{\mathsf T}S_0y)^2
\le\|S_0\|^2
$$

for real unit $x,y$. Taking the supremum proves (7). Finally $-\Gamma=\operatorname{Im}F+\operatorname{Im}R$, and (6)–(7) prove (5).

For a literal rank bound $\operatorname{rank}R\le r$, one has $\zeta=0$. In particular, with $s\ge3$, (4) gives

$$
\boxed{
\|M_\psi(\mathbb R\setminus\{0\})-cI_s\|\le\epsilon
\quad\Longrightarrow\quad
\|\Gamma^Q\|\le3\epsilon.
}
\tag{8}
$$

The scalar $c$ need not be known beforehand. Rank and positivity identify its normalization. A low effective rank, measured by $\lambda_{r+1}$, is enough for the quantitative version (5).

## A concrete regularized statistic

For $\eta>0$, put $D_a=[K,Q_a]$ and define

$$
F_{\psi,\eta}^{Q}(a,b)
=\left\langle D_a\psi,
\big((K_--e)^2+\eta^2\big)^{-1}D_b\psi\right\rangle,
\tag{9}
$$

$$
R_{\psi,\eta}^{Q}(a,b)
=\eta^2\left\langle Q_a\psi,
\big((K_--e)^2+\eta^2\big)^{-1}Q_b\psi\right\rangle.
\tag{10}
$$

Both matrices are positive. Exact eigenstate stationarity gives $D_a\psi=(K_--e)Q_a\psi$, hence

$$
F_{\psi,\eta}^{Q}
=\int\frac{\omega^2}{\omega^2+\eta^2}\,dM_\psi(\omega),
\qquad
R_{\psi,\eta}^{Q}
=\int\frac{\eta^2}{\omega^2+\eta^2}\,dM_\psi(\omega),
$$

$$
F_{\psi,\eta}^{Q}+R_{\psi,\eta}^{Q}=I_s-i\Gamma^Q.
\tag{11}
$$

This is a specified matrix statistic involving currents and a positive resolvent; it does not assume eigenvectors are Haar or replace them by bath states. For $Q_a=\gamma_a$, the current is explicitly the cubic field

$$
D_a=\frac{2\sqrt N}{\sqrt{\binom N4}}
\sum_{I\ni a}J_I\,\gamma_a\gamma_I,
\qquad \gamma_I=\gamma_i\gamma_j\gamma_k\gamma_l.
\tag{12}
$$

Thus (9) asks for isotropy of an actual Gaussian cubic-current Gram after weighting by the actual interacting resolvent. The current, source eigenvector, and resolvent are correlated; independence between them is not being assumed. For a fixed odd Clifford monomial $Q_a$, its current is likewise an explicit linear combination of the same quartic coefficients.

The residual also has a time-domain expression:

$$
R_{\psi,\eta}^{Q}(a,b)
=\eta\int_0^\infty e^{-\eta t}
\langle Q_a\psi,\cos(t(K_--e))Q_b\psi\rangle\,dt.
\tag{13}
$$

For $s=3$, (5) gives the concrete bound

$$
\boxed{
\|\Gamma^Q\|
\le2\|\operatorname{Re}F_{\psi,\eta}^{Q}-cI_3\|
+\|\operatorname{Im}F_{\psi,\eta}^{Q}\|
+\lambda_2(R_{\psi,\eta}^{Q}).
}
\tag{14}
$$

The real scalar $c$ may depend on $J,\psi,\eta,Q$. One may take $c=\operatorname{Tr}F_{\psi,\eta}^{Q}/3$ when estimating this expression.

At fixed $N$, $R_{\psi,\eta}^{Q}$ tends to (4) as $\eta\downarrow0$. More quantitatively, let

$$
g_\psi=\min\{|e_k-e|:e_k\ne e\}
$$

be the nearest nonzero opposite-sector gap. From (2),

$$
0\le R_{\psi,\eta}^{Q}-M_\psi(\{0\})
\le\frac{\eta^2}{g_\psi^2+\eta^2}M_\psi(\mathbb R\setminus\{0\}),
$$

and therefore

$$
\lambda_2(R_{\psi,\eta}^{Q})
\le\frac{2\eta^2}{g_\psi^2+\eta^2}.
\tag{15}
$$

Equation (15) is not a useful polynomial-scale gap estimate. It only identifies what taking the regularization below every microscopic gap would accomplish. A direct bound on the second eigenvalue in (14) could work without such a gap hypothesis.

## The full fixed-subsystem criterion

Every nonidentity even Hermitian Clifford monomial $A$ supported on the first $2m$ Majoranas can be embedded in a three-probe CAR family. Choose $a$ in its support and $b$ outside the first $2m$ Majoranas, and put

$$
Q^A=(\gamma_a,\ i\gamma_aA,\ \gamma_b).
\tag{16}
$$

These are odd Hermitian unitaries, they anticommute pairwise, and

$$
iQ^A_1Q^A_2=-A.
\tag{17}
$$

For a deterministic sequence $\eta_N>0$, define $\mathfrak e_{N,A}(\psi)$ to be the right-hand side of (14), with $Q=Q^A$ and any specified real scalar $c=c_{N,A}(\psi)$. Then

$$
|\langle\psi,A\psi\rangle|
\le\mathfrak e_{N,A}(\psi).
\tag{18}
$$

There are $K_m=2^{2m-1}-1$ such local even monomials. Odd expectations vanish by parity. Clifford orthogonality and the Schatten norm inequality give

$$
\left\|\rho_{\psi,[m]}-2^{-m}I\right\|_1
\le\left(\sum_A|\langle\psi,A\psi\rangle|^2\right)^{1/2}.
\tag{19}
$$

Consequently the following is a sufficient condition for the original proposition, with its complete eigenstate supremum retained:

$$
\boxed{
\max_A\sup_{\substack{K\psi=e\psi,\ P\psi=\psi,\ \|\psi\|=1\\ |e|\le\sqrt N}}
\mathfrak e_{N,A}(\psi)
\xrightarrow{\Pr}0
\quad\text{for every fixed }m.
}
\tag{20}
$$

On a nonempty band, (18)–(19) bound $\Delta_{N,m}$ by $\sqrt{K_m}$ times the maximum in (20). The supplied sector global law makes the empty-band probability vanish; the original convention $\Delta_{N,m}=2$ on that event is retained. Almost-sure simplicity justifies the rank-one application at every $N$, so no choice of basis inside a positive-probability degenerate eigenspace is hidden here.

This criterion is stronger than local ETH: it also asks for suitable control of particle-hole partner transfer and resolvent-weighted real Gram entries. Its possible value is the explicit cubic-current structure in (9)–(12), not an assertion that this extra control follows from ETH or from existing scalar estimates.

## Why fixed moment isotropy is insufficient

The exact rank-one statement cannot be passed through an $N\to\infty$ weak limit of frequency measures. Nonzero transition frequencies may collapse onto zero and create a higher-rank limiting atom. This remains a problem even if every fixed positive matrix moment is asymptotically scalar.

Here is an explicit positive-measure example. Work with $s=3$, choose $0<g<3/4$, and set

$$
\Gamma=\begin{pmatrix}0&g&0\\-g&0&0\\0&0&0\end{pmatrix},
\qquad R=\frac34I_3-i\Gamma,
\qquad Q=\frac38e_3e_3^{\mathsf T}.
$$

Both $R$ and $R-Q$ are positive. For $\delta_N\downarrow0$, define

$$
M_N=Q\,\delta_0+(R-Q)\,\delta_{\delta_N}
+\frac18I_3\,\delta_{-8}+\frac18I_3\,\delta_8.
\tag{21}
$$

Then $M_N(\mathbb R)=I_3-i\Gamma$, and its exact zero atom has rank one. Nevertheless, for every fixed integer $p\ge1$,

$$
\int\omega^p\,dM_N(\omega)
=\delta_N^p(R-Q)+\frac{8^p+(-8)^p}{8}I_3
$$

converges to a scalar matrix, while $\|\Gamma\|=g$ stays fixed. In particular the second and fourth limiting matrices are $16I_3$ and $1024I_3$, the numerical constants in the established single-Majorana transfer moments. Thus even matrix versions of those two moment limits would not remove this obstruction.

If $\delta_N\ll\eta_N\ll1$, the residual (10) converges to the positive definite matrix $R$, whose second eigenvalue is $3/4$. If instead $\eta_N\ll\delta_N$, the current Gram detects the nonzero imaginary part $-i\Gamma$. The two missing estimates in (14) cannot both be suppressed in this example.

Equation (21) is an abstract positive matrix measure. It is not asserted to be the transition measure of an iid quartic Hamiltonian and gives no counterexample to the target. It disproves the proposed inference from positive moment isotropy plus finite-size exact-atom rank alone.

The zero atom is small on average in a separate sense. For individual Majoranas the deterministic transition-frame inequality gives

$$
\sum_{a=1}^N|\langle C\psi,\gamma_a\psi\rangle|^2\le2.
\tag{22}
$$

For each rotation-invariant ordered eigenvalue selector, ensemble invariance therefore yields $\mathbb E|\langle C\psi,\gamma_a\psi\rangle|^2\le2/N$, as used in [the late-time CAR record](late-time-car-floor.md). This is a fixed-index bound, not a uniform bound after maximizing over exponentially many eigenstates. It also does not control nonzero frequencies approaching zero.

## The remaining interaction-specific estimate

The new exact statement is (5), with its current-resolvent implementation (14) and finite local-probe reduction (20). A promising next question is whether the iid coefficient structure can make the $3\times3$ Gram (9) nearly scalar at a resolution for which (10) has small second eigenvalue, uniformly over every central exact eigenstate. No bath replacement, scalar channel moment, or source-averaged trace estimate currently supplies these two correlated bounds.

Particle-hole symmetry does not by itself make the required rowwise matrix moments real. For individual Majoranas, the matrices $T_a(k,j)=\langle C\psi_k,\gamma_a\psi_j\rangle$ are complex symmetric. Reversing $j,k$ therefore reverses the frequency of the same edge, canceling odd-frequency contributions after averaging over source states; it does not identify the positive- and negative-frequency matrices of one fixed source state. The imaginary rowwise component in (14) must still be estimated.
