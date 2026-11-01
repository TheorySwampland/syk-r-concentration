# Moment interface for strong subsystem ETH

This note gives exact sufficient estimates for the [specified proposition](../input/63-syk-strong-subsystem-eth.md), including their required dependence on Hilbert-space dimension. It does not establish those estimates for quartic SYK. The deductions have not received independent review.

## Finite observable reduction

Put $d=2^m$, $D=2^{N/2-1}$, and let $\tau_+=D^{-1}\operatorname{Tr}_{P_N=1}$. For $S\subseteq[2m]$, use the Hermitian Clifford basis

$$
A_S=i^{|S|(|S|-1)/2}\prod_{a\in S}\gamma_a.
$$

The phase convention is immaterial to the estimates. These are supported on the first $m$ tensor factors, square to the identity, and are orthogonal under their normalized trace. If $\psi$ has definite global parity, every odd-degree coefficient vanishes. Writing $a_S(\psi)=\langle\psi,A_S\psi\rangle$ gives

$$
\rho_{\psi,m}-I_d/d
=d^{-1}\sum_{\substack{\varnothing\ne S\subseteq[2m]\\|S|\text{ even}}}a_S(\psi)A_S,
$$

and therefore

$$
\max_S|a_S(\psi)|
\le \|\rho_{\psi,m}-I_d/d\|_1
\le \left(\sum_S|a_S(\psi)|^2\right)^{1/2}
\le \sqrt{2^{2m-1}-1}\max_S|a_S(\psi)|.
$$

The first inequality is trace/operator-norm duality and the second is $\|X\|_1\le\sqrt d\|X\|_2$. Thus only finitely many fixed even Clifford observables need strong diagonal control. The empty-band event must still be handled separately, by the supplied parity-sector global law. For $m=1$ the trace distance is exactly $|\langle Z_1\rangle|$.

## A finite-time high-moment criterion

For a Hermitian $A$, define

$$
A_T=\frac1T\int_0^T e^{itH_N}Ae^{-itH_N}\,dt,
\qquad \Pi=\mathbf1_{[-1,1]}(H_N)|_{P_N=1}.
$$

Every exact eigenvector satisfies $\langle\psi,A_T\psi\rangle=\langle\psi,A\psi\rangle$, for every $T>0$. For every integer $p\ge1$, convexity of $x\mapsto x^{2p}$ in the spectral measure of $A_T$ gives

$$
|\langle\psi,A\psi\rangle|^{2p}
\le\langle\psi,A_T^{2p}\psi\rangle.
$$

Extend any relevant eigenvector to an orthonormal basis of the band. Since $A_T^{2p}\ge0$, this proves, including degenerate eigenspaces,

$$
\sup_{\psi\in\mathcal E_N}|\langle\psi,A\psi\rangle|^{2p}
\le \operatorname{Tr}(\Pi A_T^{2p}).
$$

Consequently, for deterministic choices $p_N$ and $T_N$,

$$
\Pr\!\left[\mathcal E_N\ne\varnothing,\
\sup_{\psi\in\mathcal E_N}|\langle\psi,A\psi\rangle|>\varepsilon\right]
\le \varepsilon^{-2p_N}D\,
\mathbb E\tau_+(\Pi A_{T_N}^{2p_N}).
$$

This is a sufficient criterion that avoids selecting or differentiating eigenvectors. It also makes the quantifier cost explicit: a fixed moment bounded by a power of $N^{-1}$ cannot absorb $D=\exp((\log2)N/2+O(1))$.

For example, suppose one could prove, for some fixed $\alpha>0$ and $p_N=\lceil cN/\log N\rceil$,

$$
\mathbb E\tau_+(\Pi A_{T_N}^{2p_N})
\le (C N^{-\alpha})^{2p_N}.
$$

Then the logarithm of the probability bound is at most

$$
\left(\frac{\log2}{2}-2\alpha c\right)N+o(N),
$$

which tends to $-\infty$ when $c>(\log2)/(4\alpha)$. This estimate is an explicit research target, not a claimed SYK theorem. Bounds with rapidly growing moment constants must be inserted before choosing $p_N$; suppressing that dependence would invalidate the argument.

## A positive two-resolvent criterion

Let $G(z)=(H_N-z)^{-1}$ in the selected parity sector and set

$$
K_A(E,\eta)=\eta^2\operatorname{Tr}\bigl[(\operatorname{Im}G(E+i\eta))A(\operatorname{Im}G(E+i\eta))A\bigr].
$$

Although the factors do not commute, the expression is nonnegative: it is the squared Hilbert–Schmidt norm of $(\operatorname{Im}G)^{1/2}A(\operatorname{Im}G)^{1/2}$, multiplied by $\eta^2$. In any eigenbasis,

$$
K_A(E,\eta)
=\sum_{i,j}
\frac{\eta^4|A_{ij}|^2}
{((E_i-E)^2+\eta^2)((E_j-E)^2+\eta^2)}.
$$

At $E=E_i$, its $i,i$ summand equals $|A_{ii}|^2$. For an eigenvalue of multiplicity greater than one, its entire diagonal block has weight one and its squared Hilbert–Schmidt norm dominates the squared operator norm of the block. Therefore

$$
\sup_{\psi\in\mathcal E_N}|\langle\psi,A\psi\rangle|^2
\le \sup_{E\in[-1,1]}K_A(E,\eta)
$$

for every $\eta>0$, with no simplicity assumption. A uniform $o_{\Pr}(1)$ bound on the right would prove the required observable estimate. The trace here is **unnormalized**; replacing it by $\tau_+$ loses a factor $D$ and destroys the implication.

Even an $O(1)$ estimate on the normalized two-resolvent trace would give only $K_A=O(D\eta^2)$. That heuristic threshold is exponentially small, $\eta\ll D^{-1/2}$, far below the supplied mesoscopic local law. Moreover, an $O(1)$ normalized estimate is itself generally too optimistic without subtracting the energy-dependent diagonal part: local quartic observables have a polynomial disorder second-moment floor, as shown in [the literature route](literature-route.md). This criterion identifies the missing positive control; it is not a proposal to transfer a one-resolvent law by cancellation.

## The time scale cannot remain fixed

For fixed even $s=|S|$ and $A=A_S$, define

$$
u_{N,s}=\frac{s\binom{N-s}{3}+\binom{s}{3}(N-s)}{\binom N4}
=\frac{4s}{N}+O_s(N^{-2}).
$$

The numerator counts quartic monomials anticommuting with $A$. Gaussian independence and the Clifford relations give

$$
\mathbb E\|[H_N,A]\|_{2,+}^2=4u_{N,s}.
$$

Unitary invariance of the normalized Hilbert–Schmidt norm and Duhamel's formula then imply

$$
\|A_T-A\|_{2,+}
\le\frac T2\|[H_N,A]\|_{2,+},
\qquad
\mathbb E\|A_T-A\|_{2,+}^2\le T^2u_{N,s}.
$$

For $T_N=o(\sqrt N)$, $A_{T_N}$ remains close to $A$ in this norm. Thus short-time averaging of local operators cannot by itself generate small unrestricted normalized moments. The exact-band moment above could only improve through additional spectral information; the estimate does not supply it. The corresponding nearly polarized band vectors and slow autocorrelation are derived in [the obstruction route](obstruction-route.md).

## Next mathematical target

The weak subsystem estimate controls a typical diagonal coefficient, while the high-moment criterion needs orders comparable to $N/\log N$ or a stronger tail estimate. The positive two-resolvent criterion needs spectral resolution far beyond the existing one-resolvent law. Either route must exploit an interaction-dependent mechanism absent for $q=2$, where the exact central-band one-mode maximum tends to $1/2$. These requirements should guide further work rather than be treated as established bounds.
