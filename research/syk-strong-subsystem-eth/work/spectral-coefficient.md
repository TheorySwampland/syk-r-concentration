# Spectral coefficient of a local Majorana observable

Status: derived here. The fixed-polynomial estimate, its extension to a fixed spectral test function, and the degree-$2\pmod4$ cancellation below have complete arguments in this note, but have not received independent review. They concern normalized traces over spectral windows, not individual eigenstates. The target proposition remains unresolved.

## Setup

Let $N=8k+2$, $D=2^{N/2-1}$, $M=\binom N4$, and $\tau=\tau_+=D^{-1}\operatorname{Tr}_{+}$. For a quartic support $A$ use

$$
\Gamma_A=-\prod_{i\in A}^{\uparrow}\gamma_i,
\qquad H=M^{-1/2}\sum_{|A|=4}J_A\Gamma_A.
$$

Thus the sign convention is exactly that of the target. Fix one quartic support $A$ and define

$$
F_A(f)=\tau\bigl(\Gamma_A f(H)\bigr),
\qquad c_N(f)=\mathbb E_J\tau\bigl(Hf(H)\bigr).
$$

For a complex test function, all $L^2$ statements use absolute squares. Real and imaginary parts can also be treated separately. All fixed-degree claims below apply for sufficiently large $N$ relative to that degree.

## Exact Gaussian linear projection

For every integrable test function for which the expressions exist,

$$
\mathbb EF_A(f)=0,
\qquad
\mathbb E[J_BF_A(f)]
=\mathbf1_{\{A=B\}}\frac{c_N(f)}{\sqrt M}.
\tag{1}
$$

To prove the zero and off-diagonal statements, conjugate by an even Clifford monomial $U_C$. It preserves the positive-parity sector and changes $\Gamma_B$ by the character $(-1)^{|B\cap C|}$. The Gaussian coupling law is invariant under the corresponding sign change. For $A\ne B$, with $N>8$, one can choose even $C$ so that the characters of $A$ and $B$ differ: take one index from $A\mathbin\triangle B$ and one outside it. For the mean, choose one index in $A$ and one outside. This proves the assertions by sign reversal.

Determinant-one signed permutations act transitively on quartic supports and preserve the joint law, so $\mathbb E[J_AF_A(f)]$ has the same value for every $A$. Finally,

$$
\sum_{|A|=4}J_AF_A(f)=\sqrt M\,\tau(Hf(H)).
$$

Taking expectation gives (1). Thus the orthogonal projection of $F_A(f)$ onto the first Gaussian Wiener chaos is exactly

$$
\frac{c_N(f)}{\sqrt M}J_A.
\tag{2}
$$

This is a projection in disorder $L^2$, not a claim about conditional expectation given the eigenvalue or given $J_A$ alone.

## Fixed-polynomial remainder

For every fixed polynomial $f$,

$$
F_A(f)=\frac{c_N(f)}{\sqrt M}J_A+R_A(f),
\qquad \mathbb E|R_A(f)|^2=O_f(N^{-6}).
\tag{3}
$$

If $f$ is odd, the sharper bound $\mathbb E|R_A(f)|^2=O_f(N^{-8})$ holds. If $f$ is even, $c_N(f)=0$ exactly.

### Wick expansion

It suffices to treat $f(x)=x^r$. Expand the $r$ Gaussian variables in $F_A(x^r)$ into Wick products by selecting partial pairings of their positions. If $c$ positions remain unpaired, there are $(r-c)/2$ contracted pairs. For a fixed ordered tuple $B_1,\ldots,B_c$ of the unpaired quartic supports, summation over the contracted labels has at most $M^{(r-c)/2}$ terms. Every normalized Clifford trace has modulus at most one. Therefore the coefficient of the ordered Wick product $:J_{B_1}\cdots J_{B_c}:$ is bounded in absolute value by

$$
C_rM^{-r/2}M^{(r-c)/2}=C_rM^{-c/2}.
\tag{4}
$$

The normalized sector trace of a Clifford monomial is nonzero only for support $\varnothing$ or $[N]$. Contracted labels occur twice and cancel from the symmetric difference. If $N>4(r+1)$, the complement possibility is too large. Thus a nonzero coefficient requires

$$
B_1\mathbin\triangle\cdots\mathbin\triangle B_c=A.
\tag{5}
$$

Every index outside $A$ then occurs an even number of times, while the four indices of $A$ each occur at least once. There are $4c$ total incidences, so at most $2c-2$ distinct indices outside $A$ can occur. The number of ordered tuples satisfying (5) is consequently at most

$$
C_cN^{2c-2}.
\tag{6}
$$

For $c=1$ the only tuple is $B_1=A$; for $c=0$ there is no tuple.

For an ordered Wick sum $\sum_{\boldsymbol B}d_{\boldsymbol B}:J_{B_1}\cdots J_{B_c}:$, Wick's inner-product formula and Cauchy–Schwarz bound its squared $L^2$ norm by $c!\sum_{\boldsymbol B}|d_{\boldsymbol B}|^2$. Combining this fact with (4)–(6), the $c$th chaos projection obeys

$$
\|\mathsf P_cF_A(f)\|_{L^2}^2
\le C_fN^{2c-2}M^{-c}
=O_f(N^{-2c-2}).
\tag{7}
$$

Different chaoses are orthogonal. Subtracting the first chaos (2), the lowest possible remaining degree is $c=2$, proving (3). For odd $f$ only odd chaoses occur, so the lowest remaining degree is $c=3$ and the improved $N^{-8}$ variance follows.

### Limiting coefficient

Let $\rho_G(x)=(2\pi)^{-1/2}e^{-x^2/2}$. Fixed spectral moments satisfy

$$
\mathbb E\tau(H^{2r})=(2r-1)!!+O_r(N^{-1}),
\qquad \mathbb E\tau(H^{2r+1})=0.
\tag{8}
$$

For completeness, Wick pairing expresses the even moment as a sum of $(2r-1)!!$ averages over $r$ independent uniform quartic supports. Except on an event of probability $O_r(N^{-1})$, those supports are pairwise disjoint. The Clifford factors then commute and their paired product is the identity. On the exceptional event their normalized trace has modulus at most one. This proves (8), without requiring a local law.

Hence for fixed polynomial $f$,

$$
c_N(f)=c(f)+O_f(N^{-1}),
\qquad c(f)=\int_{\mathbb R}x f(x)\rho_G(x)\,dx.
\tag{9}
$$

When Gaussian integration by parts is valid, $c(f)=\int f'(x)\rho_G(x)\,dx$. Keeping $c_N$ rather than replacing it by $c$ retains the sharper odd-polynomial remainder in (3).

## Fixed spectral test function

The following extension includes fixed sharp intervals, but makes no claim about intervals that shrink with $N$.

Let $f:\mathbb R\to\mathbb C$ have polynomial growth and be continuous except on a set of Gaussian measure zero. Then

$$
\boxed{\sqrt M\,F_A(f)-c(f)J_A\longrightarrow0
\quad\text{in disorder }L^2.}
\tag{10}
$$

### Approximation argument

Let $\nu_N$ be the disorder-averaged positive-parity empirical spectral measure. Its moments converge to Gaussian moments by (8), and its moments of every fixed order are uniformly bounded. Gaussian moment determinacy therefore implies $\nu_N\Rightarrow\rho_G(x)\,dx$.

For any test function $g$, Bessel's inequality for the quartic Clifford family and signed-permutation invariance give

$$
M\,\mathbb E|F_A(g)|^2
=\mathbb E\sum_{|B|=4}|\tau(\Gamma_Bg(H))|^2
\le\int|g(x)|^2\,d\nu_N(x).
\tag{11}
$$

For a fixed polynomial $p$, polynomial growth, the Gaussian-null discontinuity assumption, and uniform higher moments imply

$$
\int|f-p|^2\,d\nu_N\longrightarrow\int|f-p|^2\rho_G(x)\,dx.
\tag{12}
$$

This follows by truncating outside a compact interval, using weak convergence on the compact part, and controlling the tails with a higher moment. Polynomials are dense in Gaussian $L^2$. Choose $p$ to make the right side of (12) arbitrarily small. The triangle inequality, (11), $|c(f)-c(p)|\le\|f-p\|_{L^2(\rho_G)}$, and the polynomial result (3), (9) then prove (10).

For the resolvent test $f_z(x)=(x-z)^{-1}$ with fixed $\operatorname{Im}z>0$, the exact first-chaos coefficient is

$$
c_N(f_z)=1+z\,\mathbb E\tau G(z),
$$

and its limit is $1+zm_G(z)=-m_G'(z)$. The supplied local law can quantify this scalar coefficient. Statement (10) by itself is for fixed $z$; it does not justify sending its imaginary part to zero with $N$.

## Fixed-window local energy signal

Fix an interval $I=[a,b]$ with $p_I=\int_I\rho_G(x)\,dx>0$, and define $P_I=\mathbf1_I(H_+)$. Equation (10) applies to the sharp indicator because its two discontinuities have Gaussian measure zero. The supplied Gaussian global/counting law gives $\tau(P_I)\to p_I$ in probability. Consequently

$$
\sqrt M\,\frac{\tau(\Gamma_AP_I)}{\tau(P_I)}
-\mu_IJ_A\longrightarrow0
\quad\text{in probability},
\qquad
\mu_I=\frac{\int_Ix\rho_G(x)\,dx}{p_I}.
\tag{13}
$$

The ratio may be defined arbitrarily on the event $P_I=0$, whose probability tends to zero. This is an averaged spectral-window statement. It identifies the leading local quartic signal as the conditional Gaussian energy mean times $J_A/\sqrt M$. In the symmetric interval $[-1,1]$, $\mu_I=0$ and the leading term cancels.

For an asymmetric interval $I\subset[1/2,1]$, $\mu_I>0$. Every state in its spectral mixture belongs to the target central band. If $m\ge2$ and $A=\{1,2,3,4\}$, the definition of the supremum and trace-norm duality imply

$$
\sqrt M\,\Delta_{N,m}
\ge\left|\mu_IJ_A+o_{\Pr}(1)\right|.
\tag{14}
$$

In particular, for every $t>0$,

$$
\liminf_{N\to\infty}\Pr(\sqrt M\,\Delta_{N,m}>t)
\ge\Pr(|\mu_IZ|>t),\qquad Z\sim\mathcal N(0,1).
\tag{15}
$$

Thus $\Delta_{N,m}$ is not $o_{\Pr}(N^{-2})$ for $m\ge2$. This strengthens the second-moment-only rate obstruction in [the earlier note](literature-route.md). It remains compatible with $\Delta_{N,m}\to0$ in probability and provides no upper bound on the worst eigenstate.

## Cancellation for degree $2\pmod4$

Fix an even support $S$ with $s=|S|\equiv2\pmod4$, and use a Hermitian unitary monomial $\Gamma_S$. For every nonnegative integer $r$ with $4r<N-s$,

$$
\boxed{\tau_+(\Gamma_SH^r)=0.}
\tag{16}
$$

Here is a direct Clifford-algebra proof. In the unphased ordered basis $\gamma_T$, the quartic Hamiltonian has real coefficients; every power $H^r$ therefore has real coefficients. For even $t$, $\gamma_T^*=(-1)^{t(t-1)/2}\gamma_T$. Since $H^r$ is Hermitian, its grade-$t$ coefficient must vanish for $t\equiv2\pmod4$. Thus the full normalized trace $\tau_{\mathrm{full}}(\Gamma_SH^r)$ is zero for every $r$.

The sector trace is

$$
\tau_+(X)=\tau_{\mathrm{full}}((I+P_N)X).
$$

The remaining term pairs $H^r$ with $P_N\Gamma_S$, whose support is $S^c$ of size $N-s$. But a product of $r$ quartic monomials has support size at most $4r$. This gives (16). No assumption about random couplings is used.

The same polynomial-approximation argument as above, now with the degree-$s$ Clifford family, shows for fixed test functions in the class of (10) that

$$
\binom Ns\,\mathbb E|\tau_+(\Gamma_Sf(H))|^2\longrightarrow0.
\tag{17}
$$

The more useful quantitative version for analytic spectral smoothing follows next.

### Resolvent bound from moment cancellation

Let $p=(N-s)/4$, an integer on the specified subsequence, and let $R\ge\|H\|$ with $R>0$. The first $p$ Taylor coefficients of $\tau_+(\Gamma_Se^{-itH})$ vanish by (16). The unitary Taylor remainder gives

$$
|\tau_+(\Gamma_Se^{-itH})|
\le\min\left\{1,\frac{(|t|R)^p}{p!}\right\}.
$$

Using $p!\ge(p/e)^p$, set $T=p/(2eR)$. The expression is at most $2^{-p}$ for $0\le t\le T$. The Laplace representation of the resolvent therefore yields, uniformly in real $E$ and $\eta>0$,

$$
\boxed{
|\tau_+(\Gamma_SG(E+i\eta))|
\le\frac1\eta\left(2^{-p}+e^{-\eta p/(2eR)}\right).
}
\tag{18}
$$

An elementary Wick moment estimate gives a convenient norm event. For every positive integer $r$, $\mathbb E\operatorname{Tr}_{+}H^{2r}\le D(2r-1)!!$. Taking $r=N$ and Markov's inequality gives

$$
\Pr(\|H_+\|>4\sqrt N)
\le D\frac{(2N)^N}{(16N)^N}
\le2^{-5N/2}.
\tag{19}
$$

This is the same elementary method used in the supplied fast-mixing source, lines 1131–1137, with the variance-one normalization used here. On the complementary event, (18) with $R=4\sqrt N$ gives, for fixed $s$,

$$
\sup_{E\in\mathbb R}|\tau_+(\Gamma_SG(E+i\eta))|
\le\eta^{-1}\left(e^{-cN}+e^{-c\eta\sqrt N}\right).
\tag{20}
$$

At $\eta=N^{-1/2+\delta}$ this is a polynomial prefactor times $e^{-cN^\delta}$, simultaneously for all real $E$. It is much stronger than the generic Gaussian concentration estimate for the same signed observable. It still controls a spectral average with cancellations; it does not bound the absolute value of each eigenstate diagonal coefficient.
