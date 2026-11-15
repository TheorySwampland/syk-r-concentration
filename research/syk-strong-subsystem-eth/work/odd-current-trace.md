# Exact trace scale of the odd transfer correction

Status: an exact finite-size covariance formula, scalar concentration with its radial regression, and a new exact-diagonalization diagnostic. These sharpen the known trace estimate for the degree-eight odd current. The diagnostic distinguishes diagonal entries, exact-state columns, and full operator norm. None supplies the missing uniform asymptotic column bound. The new analytic derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. Let $G$ be the variance-one quartic Hamiltonian on $N$ Majoranas, $M=\binom N4$, and use the notation of [odd-transfer-current.md](odd-transfer-current.md):

$$
d_i=\tfrac12[\gamma_i,G],\qquad
K_3=\sum_i d_i[G,d_i],\qquad V_8=\mathsf P_8K_3.
$$

## Exact covariance

For every even $N\ge10$, on full spin space and either parity sector,

$$
\boxed{
\mathbb E V_8^2=t_NI,
\qquad
t_N=\frac{(N)_8(N^2-5N+30)}{9\binom N4^3}
=\frac{1536}{N^2}+O(N^{-3}),
}
\tag{1}
$$

where $(N)_r=N(N-1)\cdots(N-r+1)$. In particular the trace-scale correction is $Nt_N=1536/N+O(N^{-2})$.

Here is a finite combinatorial derivation. Expand $V_8$ in the independent standardized quartet coefficients. A repeated quartet in a cubic monomial leaves Clifford output degree four, so only products of three distinct Gaussian variables contribute. For an unordered triple of distinct quartet supports $A,B,C$, its contribution has the form

$$
M^{-3/2}c(A,B,C)\,g_Ag_Bg_C\,\gamma_{A\triangle B\triangle C},
\qquad |A\triangle B\triangle C|=8.
\tag{2}
$$

The original minus sign in $G$ reverses every $c$, without changing its square. The output Clifford monomial is Hermitian and squares to $I$. Distinct unordered triples have orthogonal Gaussian products, including when they share one or two quartets. Therefore

$$
\mathbb EV_8^2=M^{-3}\sum_{\{A,B,C\}}c(A,B,C)^2I.
\tag{3}
$$

For completeness, the coefficient is fixed directly by the commutator definition. Let $s(U,W)\in\{\pm1\}$ satisfy $\gamma_U\gamma_W=s(U,W)\gamma_{U\triangle W}$. Sum over all six ordered assignments $(A,B,C)$ and every root $i\in A\cap C$:

$$
c=\sum_{(A,B,C)}\sum_{i\in A\cap C}
s(\{i\},A)s(\{i\},C)
\bigl[s(B,C\setminus\{i\})-s(C\setminus\{i\},B)\bigr]
s(A\setminus\{i\},B\triangle(C\setminus\{i\})).
\tag{4}
$$

This retains the derivative and commutator signs. It does not replace quartic products by commuting scalars.

Write the seven Venn-cell sizes in the order $(a,b,c,ab,ac,bc,abc)$. Each quartet has size four, and the odd-incidence output has size $a+b+c+abc=8$. These constraints leave ten ordered cell patterns, grouped as follows. The displayed coefficient magnitude is independent of the label realization; relabeling can change only its sign.

| Incidence class | Cell pattern, up to permuting the quartets | Ordered patterns | Union size | $|c|$ | Total contribution to $M^3t_N$ |
| --- | --- | ---: | ---: | ---: | --- |
| Two labels shared by all three quartets | $(2,2,2,0,0,0,2)$ | $1$ | $8$ | $24$ | $6(N)_8$ |
| One triple label and one pair label | $(3,2,2,0,0,1,1)$ | $3$ | $9$ | $8$ | $\frac43(N)_9$ |
| A three-vertex path of pair labels | $(3,3,2,0,1,1,0)$ | $3$ | $10$ | $4$ | $\frac19(N)_{10}$ |
| A double overlap and a disjoint quartet | $(4,2,2,0,0,2,0)$ | $3$ | $10$ | $0$ | $0$ |

For any ordered cell pattern with union size $u$, the number of assignments is $(N)_u/(a!b!c!ab!ac!bc!abc!)$. Division by $3!$ removes the order of the distinct quartets. Applying (4) gives the table. The retained [exact code](odd_current_trace.py) exhausts these ten patterns using integer Clifford signs and rational counting; its [certificate](odd-current-trace.json) records every coefficient.

Finally,

$$
6(N)_8+\frac43(N)_9+\frac19(N)_{10}
=\frac{(N)_8}{9}(N^2-5N+30),
$$

which proves (1). Equation (3) also proves that the expectation is scalar without needing a parity irreducibility argument.

## Scalar concentration and the radial component

The same support structure gives a quantitative scalar concentration statement. For the full normalized trace, put $F_N=\tau V_8^2$ and $q_N=M^{-1}\sum_Ig_I^2$. For every fixed finite $p$,

$$
\boxed{
\|F_N-t_N\|_{L^p}=O_p(N^{-4}),
\qquad
\|F_N-t_Nq_N^3\|_{L^p}=O_p(N^{-5}).
}
\tag{5}
$$

The same assertions hold for either selected parity trace on the target subsequence $N=8k+2$. Indeed $V_8^2$ has real Clifford grades divisible by four; it has no component at degree $N$ on this subsequence, so the two normalized parity traces equal the full trace.

Here is a coefficient proof. The scalar $F_N$ is a homogeneous polynomial of degree six and has only Gaussian chaoses $0,2,4,6$. In its highest chaos, a nonzero trace word has the symmetric difference of its six quartet supports empty. Every physical label therefore occurs at least twice, and the support union has at most twelve labels. There are $O(N^{12})$ such ordered sextuples, each with coefficient at most $C M^{-3}$. Wick orthogonality, including the bounded Hermite factorials for repeated supports, gives

$$
\|\Pi_6F_N\|_2^2=O(N^{12}M^{-6})=O(N^{-12}).
\tag{6}
$$

For the fourth chaos, one pair of equal Gaussian quartet variables is contracted. The four remaining quartet supports still have empty symmetric difference and union size at most eight, so there are $O(N^8)$ remaining coefficient tuples. The contracted quartet must intersect the union of the other two quartets in either original cubic factor: all nonzero classes in the table are connected, and the disconnected class cancels exactly. Once those remaining supports are fixed, there are therefore only $O(N^3)$ possible contracted quartets. The contraction coefficient is bounded by $C N^3M^{-3}$, giving

$$
\|\Pi_4F_N\|_2^2=O(N^{14}M^{-6})=O(N^{-10}).
\tag{7}
$$

For the second chaos, the two uncontracted quartets must be identical, again by the empty symmetric difference. Permutation covariance makes the coefficients of their centered squares equal. Thus $\Pi_2F_N$ is a scalar multiple of $q_N-1$. Gaussian integration by parts and degree-six homogeneity give

$$
\mathbb E[F_N(q_N-1)]
=M^{-1}\mathbb E\sum_Ig_I\partial_IF_N
=6t_N/M.
$$

Since $\mathbb E(q_N-1)^2=2/M$, this proves the exact regression

$$
\boxed{\Pi_2F_N=3t_N(q_N-1).}
\tag{8}
$$

Equations (6)–(8), $t_N=O(N^{-2})$, and fixed-degree Gaussian hypercontractivity show

$$
F_N=t_N+3t_N(q_N-1)+O_{L^p}(N^{-5}).
$$

The chi-square moments give $q_N-1=O_{L^p}(N^{-2})$. Expanding $q_N^3$ now proves (5). In particular $N^2F_N\to1536$ in every fixed disorder moment. This improves the scalar trace information but says nothing about the largest exact-state column: replacing a normalized trace by such a maximum would still cost the exponential Hilbert-space dimension.

## Exact-state numerical distinction

The [new probe](odd_current_probe.py) uses fresh $8,8,1$ draws at $N=10,18,26$, respectively. Its [main data](odd-current-probe.json) and [larger-size supplement](odd-current-supplement.json) retain all eigenstate values and seeds. The selected central-state counts are $78,1244,2592$ across the three sample groups.

The matrix computation avoids constructing every derivative current separately. With $\Sigma_1(X)=N^{-1}\sum_a\gamma_aX\gamma_a$, direct expansion gives the exact identity

$$
K_3=\frac N4\left[
2\Sigma_1(G^2)G+G\Sigma_1(G^2)-\Sigma_1(G^3)
-\left(2-\frac{24}{N}\right)G^3
\right].
\tag{9}
$$

Its Hermitian part has only Clifford degrees four and eight and zero scalar part. Consequently

$$
V_8=\frac N8\left[
\left(1-\frac8N\right)\operatorname{Herm}K_3
-\Sigma_1(\operatorname{Herm}K_3)
\right].
\tag{10}
$$

The opposite-parity block is reconstructed by the exact particle-hole antiunitary. Each Majorana conjugation is a signed permutation followed by complex conjugation in the selected sector. At $N=10$, the program independently forms every full-spin commutator and checks (9) against its direct sum. At all sizes it checks the quartic channel eigenvalue, the anti-Hermitian current identity, the degree-eight channel eigenvalue, and every energy eigenvector residual.

The following entries are medians over the draws; the $N=26$ row is one draw. Every square is multiplied by $N$.

| $N$ | Exact disorder mean $Nt_N$ | Sample normalized trace $N\tau V_8^2$ | Largest central column $N\max_j\|V_8\psi_j\|^2$ | Largest central diagonal $N\max_j|\langle\psi_j,V_8\psi_j\rangle|^2$ | Full operator norm $N\|V_8\|^2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $10$ | $17.41497$ | $16.05751$ | $26.94227$ | $9.27187$ | $55.86436$ |
| $18$ | $32.51230$ | $32.99246$ | $38.37097$ | $1.46345$ | $170.11841$ |
| $26$ | $31.36951$ | $30.00264$ | $31.79257$ | $1.74867$ | $161.86268$ |

The full operator norm at $N=26$ is obtained from converged Hermitian extremal Ritz pairs; their largest residual is $1.34\times10^{-9}$. All algebraic residuals are below $1.47\times10^{-13}$, and all energy eigenvector residuals are below $3.51\times10^{-14}$. The minimum energy gap in that draw is $4.75\times10^{-5}$, so the exact-state columns do not involve an unresolved numerical degeneracy.

The finite-size mean itself is nonmonotone across these sizes. Thus the first two rows' increase is compatible with the exact asymptotic trace decay, and fitting a power to these three sizes would be misleading. The diagonal can also be much smaller than the column norm, precisely because the latter retains transitions to other energies. The data identify those distinctions; they neither prove nor disprove the uniform bound

$$
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\|\sqrt N\,V_8P_E\|\longrightarrow0.
\tag{11}
$$

## Scope

The trace formula controls any coefficient-independent test state in expectation. It cannot be averaged against a disorder-selected exact eigenstate as if that state were independent of $V_8$. For each realization, the elementary fraction bound still reads

$$
\frac1D\#\{j:N\|V_8\psi_j\|^2>\epsilon\}
\le\frac{N\tau V_8^2}{\epsilon}.
$$

Its disorder expectation is now exactly bounded by $Nt_N/\epsilon$, but the maximum over exponentially many states remains separate. All computations in this note are terminal. The original strong subsystem ETH statement and the uniform scalar cubic sixth-transfer limit remain unresolved.

The subsequent [growing Gaussian moment theorem](odd-current-gaussian-moment.md) gives $\mathbb E\tau V_8^{2r}\le[CrN^{-2}(1+r/N^2)^2]^r$ with constants uniform in $r$. Positive exact-energy pinching improves the exceptional fraction to $Ce^{-c\epsilon N}$, while the [central moment barrier](odd-current-central-moment-barrier.md) retains the exponential cost of a maximum. This does not change the exact covariance or scalar concentration proved here.

The later [joint trace law](odd-current-joint-trace-law.md) identifies the fixed-order joint limit of $G$ and $NV_8$ as two independent Gaussian trace variables, giving the natural $1536/N^2$ average on each fixed positive-mass source interval. The [weighted IBP estimate](odd-current-weighted-energy.md) supplies an explicit annealed smooth-filter error. These are stronger central averages, not bounds on the exceptional maximum.
