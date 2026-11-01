# Operator growth source and moment scale

Status: focused source analysis, with explicit normalization comparisons. No cited theorem below supplies decay of high Schatten moments of the quenched time average. The deductions marked as such are new calculations for this unit and have not received independent review.

The current entry and [progress report](../output/report.md) were read in full before this second batch. The question is whether a proven result can control

$$
A_T=\frac1T\int_0^T e^{itH_N}Ae^{-itH_N}\,dt,
\qquad p\asymp\frac N{\log N},\qquad T\gg\sqrt N,
$$

for a fixed even local Clifford observable $A$, with $H_N$ in the target's variance-one normalization. The factor $p\asymp N/\log N$ is motivated by the [moment interface](moment-interface.md), not by an operator-growth theorem.

## Time-independent concentration bound

Chi-Fang Chen, [*Concentration of OTOC and Lieb–Robinson velocity in random Hamiltonians*, arXiv:2103.09186](https://arxiv.org/html/2103.09186), Corollary 4.3 and Appendix A.3, equations (65), (215), and (216), treat independent centered **bounded** $k$-local interaction terms. Write $D_P$ for a deterministic input projector's rank and $\mathfrak C(t)=[B,A(t)]/2$. Their moment estimate is

$$
\left(\mathbb E\|\mathfrak C(t)P\|_p^p\right)^{2/p}
\le D_P^{2/p}\frac{k-1}{N}
\exp\!\left(4Jt\sqrt{p-1}\right),\qquad p\ge2.
$$

Here the Schatten norm is unnormalized, and the interaction coefficient is $\sqrt{J^2(k-1)!/(kN^{k-1})}$. Proposition 8.1 gives the underlying uniform-smoothness constant $p-1$. The projector is fixed before averaging over disorder; the result is not a bound for a sample-dependent energy projector.

### Normalization deduction

For $k=4$, comparison with coefficients $\binom N4^{-1/2}$ gives

$$
J_{\mathrm{eff}}^2
=\frac{2N^3}{3\binom N4}
=\frac{16}{N}\bigl(1+O(N^{-1})\bigr).
$$

Taking $P=I$ and dividing by the dimension factor converts the preceding estimate to normalized Schatten moments. Even granting the same support-counting bound for fixed even Majorana observables, its right side is of order

$$
\frac1N\exp\!\left(C T\sqrt{p/N}\right).
$$

The direct corollary uses bounded interactions, so it cannot be quoted verbatim for Gaussian coefficients. A simple valid reduction is to replace each Gaussian $g_S$ by $g_S\mathbf1_{|g_S|\le L_N}$, where $L_N=\sqrt{a\log N}$ and $a>8$. These independent truncated variables remain centered, and all of them agree with the original variables except on an event of probability at most

$$
2\binom N4e^{-L_N^2/2}=O(N^{4-a/2}).
$$

Applying a bounded-interaction estimate to this replacement costs an extra factor $L_N$ in $J_{\mathrm{eff}}$. For fixed even Majorana observables, disjoint support commutes and the same interaction-overlap argument is available, with support-size constants; this observation concerns transfer of the framework, not a separately quoted Gaussian theorem.

Now set $p\asymp N/\log N$. For the bounded model, the displayed bound can remain smaller than a constant only on scales

$$
T=O((\log N)^{3/2}).
$$

With the elementary Gaussian truncation it gives only $T=O(\log N)$. Both are $o(\sqrt N)$. Keeping the factor $D_P$ in the tail bound does not remove this problem: the moment order needed to compensate an exponential dimension is exactly what introduces the $\sqrt p$ growth loss.

This is a limitation of this particular upper bound, not a lower bound on actual relaxation time. Its controlled quantity is also the wrong direction for the target: it says distant commutators have not yet grown too much, whereas the target needs cancellation in $A_T$ after evolution.

## Size-transition theorem

Andrew Lucas, [*Non-perturbative dynamics of the operator size distribution in the Sachdev–Ye–Kitaev model*, arXiv:1910.09539v2](https://arxiv.org/html/1910.09539v2), explicitly uses **Rademacher** couplings, equations (2.26)–(2.28). Theorem 4.1 proves, with probability at least $1-2(q-2)/(N^{\kappa\theta}-1)$, linear upper bounds on size-transition norms through block size

$$
M=\left\lfloor\frac{\theta}{5\kappa}
\frac{\sqrt N}{q^3\log N}\right\rfloor-1.
$$

Together with Theorem 3.2, this controls growth for a logarithmic time interval and gives the scrambling-time **lower** bound in Corollary 4.7. The source's Gaussian extension is an expectation, not a proved assertion. Its transition-matrix trace moments use order $O(s\log N)$ for degree $s$, rather than the Schatten moments of $A_T$.

### Normalization deduction

The source uses coupling variance

$$
\sigma^2=\frac1{2q\binom{N-1}{q-1}},
\qquad \tau(H_{\mathrm L}^2)=\frac N{2q^2}.
$$

For $q=4$, variance-one rescaling is $H_N=\sqrt{32/N}\,H_{\mathrm L}$. Thus a source time $t$ is a target time $T=\sqrt{N/32}\,t$. Its logarithmic scrambling lower bound becomes $T_{\mathrm{scr}}\ge c\sqrt N\log N$ for that Rademacher model. It supplies no upper bound on the time needed to relax, and it need not constrain decay of the local autocorrelation in the same way as extensive operator scrambling.

The preceding Chen–Lucas paper, [*Operator growth bounds from graph theory*, arXiv:1905.03682v2](https://arxiv.org/html/1905.03682v2), Section 4.7, applies causal-graph bounds to Gaussian SYK. Its nonperturbative commutator estimates are again upper growth bounds; the earlier scrambling lower bound was only of square-root-logarithmic order in the extensive normalization. It does not add a decay estimate missing from the later results.

## Hypercontractivity

Carlen and Lieb, [*Optimal Hypercontractivity for Fermi Fields and Related Non-Commutative Integration Inequalities*, arXiv:hep-th/9209053](https://arxiv.org/html/hep-th/9209053), Theorem 4 and equation (1.6), prove the optimal Clifford Ornstein–Uhlenbeck estimate. If $\mathcal N$ counts Clifford degree, then

$$
\|e^{-t\mathcal N}B\|_p\le\|B\|_2
\quad\text{for}\quad e^{-2t}\le\frac1{p-1}.
$$

Norms here use normalized trace. This is a dissipative semigroup, different from Hamiltonian conjugation.

### Consequence for a degree expansion

Let $Q_s$ be the orthogonal projection onto Clifford degree $s$. Applying the theorem to $Q_sB$ gives

$$
\|Q_sB\|_p\le(p-1)^{s/2}\|Q_sB\|_2,
\qquad
\|B\|_p\le\sum_s(p-1)^{s/2}\|Q_sB\|_2.
$$

If $B$ has degree at most $d$, one can also write $B=e^{-t\mathcal N}C$, with $C=e^{t\mathcal N}B$, to obtain directly

$$
\|B\|_p\le(p-1)^{d/2}\|B\|_2.
$$

These inequalities preserve the exact dependence on the moment order. At $p\asymp N/\log N$, a component of degree $s$ costs approximately $(N/\log N)^{s/2}$. Operator growth toward degrees of order $N$ therefore makes this generic conversion worse. To use it for $A_T$, one would already need strong, degree-sensitive decay of the time-integrated coefficients, sufficient to compensate this weight. A bound on the degree distribution of $A(t)$ alone does not provide that decay.

## Missing estimate

For a Hermitian local Clifford unitary, unitary conjugation gives $\|A(t)\|_p=1$ at every time and every normalized Schatten exponent. Small $\|A_T\|_p$ arises from correlations and cancellation between different times, not from large operator size by itself. None of the sources above controls the required time-integrated $p$-point function at $p\asymp N/\log N$ in a fixed Gaussian disorder realization.

At second order the exact identity is

$$
\|A_T\|_2^2
=\frac{2}{T^2}\int_0^T(T-u)\,
\operatorname{Re}\tau\!\left(A(u)A\right)\,du.
$$

Thus even the Hilbert–Schmidt bridge requires decay of a time-ordered autocorrelation, rather than an upper bound on an OTOC. Higher moments require corresponding multi-time information. The useful technical ingredient to retain is the matrix-martingale method with its explicit $p-1$ cost; a successful new argument must avoid its current growing exponential or supply independent decay before taking high moments.
