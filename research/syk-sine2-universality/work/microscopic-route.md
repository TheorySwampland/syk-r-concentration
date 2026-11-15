# Microscopic route

Status: exploration on 2026-11-15. The algebraic identities below are proved directly from the model. They do not prove or refute the Sine₂ assertion. The dynamical comparison proposed at the end still needs estimates on matrix elements in the random eigenbasis.

The subsequent [stationary-window note](stationary-window.md) gives a more direct conditional point-process criterion through weighted resolvent contractions. The identities below remain inputs, while entrywise matching and a separate relaxation argument are no longer the only proposed route.

The later [Liouvillian limit](liouvillian-limit.md) extends the annealed transition moments below to a full determinate weak limit at the \(N^{-1/2}\) energy-transfer scale, with macroscopic energy factorization. It does not supply uniform conditioning in shrinking central windows or the microscopic contact estimate.

## Convention

Write

\[
M=\binom N4,\qquad D=2^{N/2-1},\qquad
A_a=-\gamma_{a_1}\gamma_{a_2}\gamma_{a_3}\gamma_{a_4}|_+,
\qquad H=M^{-1/2}\sum_aJ_aA_a,
\]

where \(N=8k+2\ge10\). Put \(\tau=D^{-1}\operatorname{Tr}\). Clifford trace orthogonality gives

\[
A_a^2=I,\qquad \tau(A_a)=0,\qquad
\tau(A_aA_b)=\delta_{ab},\qquad
R^2:=\tau(H^2)=M^{-1}\sum_aJ_a^2.
\]

For the last orthogonality identity, the product of two distinct quartic monomials has degree at most eight, less than \(N\), so neither its ordinary trace nor its parity-weighted trace survives.

## Covariance channel

Define the unital, trace-preserving, self-adjoint completely positive map

\[
\mathcal S(X)=\frac1M\sum_aA_aXA_a.
\]

If \(\Gamma_B\) is a Hermitian even Clifford monomial of degree \(p\), conjugation by \(A_a\) multiplies it by \((-1)^{|a\cap B|}\). Therefore

\[
\mathcal S(\Gamma_B)=\kappa_p\Gamma_B,
\qquad
\kappa_p=
\frac{\sum_{r=0}^4(-1)^r\binom pr\binom{N-p}{4-r}}{\binom N4}.
\tag{1}
\]

Equivalently, with \(x=N-2p\),

\[
\kappa_p=
\frac{x^4-(6N-8)x^2+3N(N-2)}{N(N-1)(N-2)(N-3)}.
\tag{2}
\]

On the positive-parity block, complementary even monomials agree up to phase. Since \(N/2\) is odd, a basis consists of grades \(p=0,2,\ldots,N/2-1\), with multiplicity \(\binom Np\); their total dimension is \(D^2\). In particular,

\[
\kappa_2=1-\frac{16(N-4)}{N(N-1)},
\qquad
\kappa_4=1-2\alpha,
\qquad
\alpha=\frac{4\binom{N-4}{3}+4(N-4)}M
=\frac{16}{N}+O(N^{-2}).
\tag{3}
\]

For each fixed even \(p\), \(\kappa_p=1-8p/N+O(N^{-2})\). Thus low Clifford grades produce slow modes of this channel. The exact spectrum alone does not provide microscopic eigenvalue statistics.

### Rank obstruction

For any unit vector \(v\),

\[
\mathcal S(vv^*)=\frac1M\sum_a(A_av)(A_av)^*,
\qquad \operatorname{rank}\mathcal S(vv^*)\le M.
\]

Consequently the usual positive-cone lower bound \(\mathcal S(X)\ge c\tau(X)I\), with any \(c>0\) and every \(X\ge0\), is impossible when \(M<D\), which already holds at \(N=34\) and along the larger subsequence. This is an exact obstruction to direct use of a one-step flat covariance assumption, not a counterexample to universality.

The obstruction persists after restriction to an arbitrary spectral shell. If \(P\) has rank \(L\), the compressed map sends \(vv^*\), \(v\in\operatorname{ran}P\), to

\[
\frac1M\sum_a(PA_av)(PA_av)^*,
\]

of rank at most \(M\). Thus no scalar rescaling makes a shell of dimension \(L>M\) flat in this operator sense. A central shell of width \(N^{-1/2+\delta}\), whose dimension is exponential by the supplied mesoscopic law, remains in this regime.

For a much smaller shell, full Gaussian matrix covariance on its \(L\times L\) Hermitian matrices has rank \(L^2\). Since the compressed SYK noise has rank at most \(M\), full matrix covariance matching in operator norm requires \(L^2\le M\). A window containing at most order \(N^2\) levels is not excluded by this count. This is only a necessary dimensional condition, not evidence that matching occurs.

## Transition kernel in the eigenbasis

Let \(Hu_i=\lambda_i u_i\), with any orthonormal choice in degenerate eigenspaces, and define

\[
T_{ij}=\frac1M\sum_a|\langle u_i,A_au_j\rangle|^2.
\tag{4}
\]

Then \(T\) is real, symmetric, nonnegative and doubly stochastic. Moreover,

\[
T\lambda=\kappa_4\lambda,
\tag{5}
\]

because its \(i\)-th entry is \(\langle u_i,\mathcal S(H)u_i\rangle\), and \(H\) lies in Clifford grade four. It follows that

\[
\frac1D\sum_{i,j}T_{ij}(\lambda_i-\lambda_j)^2
=2(1-\kappa_4)\tau(H^2)=4\alpha R^2.
\tag{6}
\]

Thus

\[
\frac1D\sum_{|\lambda_i-\lambda_j|\ge w}T_{ij}
\le\frac{4\alpha R^2}{w^2}.
\tag{7}
\]

The quartic noise couples eigenstates predominantly at small energy difference in this averaged quadratic sense. It cannot be modeled globally by \(T_{ij}=D^{-1}\): the latter gives zero when applied to the trace-zero vector \(\lambda\), whereas (5) gives almost \(\lambda\). Equivalently, the uniform kernel would give \(2R^2\) in (6), instead of \(4\alpha R^2\to0\).

This prevents a global Haar-eigenvector argument for the matrix elements of the noise. It does not prevent local matrix-element statistics from becoming unitary Gaussian after an energy-dependent rescaling.

### Central-shell second moment

For \(N\ge18\), the Clifford-grade decomposition of the square is

\[
H^2=R^2I+B_4+B_8.
\tag{8}
\]

Only intersections of even size survive in the symmetrized product of two quartic monomials: intersection two gives grade four and intersection zero gives grade eight. Consequently,

\[
\mathcal S(H^2)=\kappa_8H^2+(1-\kappa_8)R^2I
+(\kappa_4-\kappa_8)B_4.
\tag{9}
\]

Define the row second moment \(v_i=\sum_jT_{ij}(\lambda_j-\lambda_i)^2\). Combining (5) and (9) gives the exact identity

\[
v_i=(\kappa_8-2\kappa_4+1)\lambda_i^2
+(1-\kappa_8)R^2
+(\kappa_4-\kappa_8)\langle u_i,B_4u_i\rangle.
\tag{10}
\]

Gaussian Wick contraction and trace orthogonality yield

\[
\mathbb E\tau(B_4^2)
=\frac{2}{M^2}\#\{(a,b):|a|=|b|=4,\ |a\cap b|=2\}
=\frac{12\binom{N-4}{2}}M=O(N^{-2}).
\tag{11}
\]

To see the factor two, for each ordered pair \((a,b)\) the only nonzero contractions against another product \(J_cJ_d\) are \((c,d)=(a,b)\) and \((b,a)\). Products with intersection two commute, so both contribute positively.

For an index set \(I\) of size \(L\), Cauchy–Schwarz gives

\[
\frac1L\sum_{i\in I}|\langle u_i,B_4u_i\rangle|
\le\sqrt{\frac DL}\sqrt{\tau(B_4^2)}.
\tag{12}
\]

Take a fixed \(\delta\in(0,1/2)\), \(w=N^{-1/2+\delta}\), and \(I=\{i:|\lambda_i|\le w\}\). The supplied local law and its counting corollary imply \(L/(2Dw)\to(2\pi)^{-1/2}\) in probability: choose smoothing height between \(N^{-1/2}\) and \(w\), so both the smoothing error and local-law error tend to zero. Equations (11)–(12) then show that the average in (12) is \(O_{\mathbb P}(N^{-3/4-\delta/2})\). Since

\[
1-\kappa_8=64/N+O(N^{-2}),\quad
\kappa_4-\kappa_8=32/N+O(N^{-2}),\quad
\kappa_8-2\kappa_4+1=O(N^{-2}),
\]

and \(R^2\to1\), (10) proves

\[
\frac1L\sum_{i\in I}v_i=\frac{64}{N}+o_{\mathbb P}(N^{-1}).
\tag{13}
\]

This fixes a central-shell quadratic spread of the noise. It does not give a lower bound for each nearby pair \(T_{ij}\), nor a shape for the transition kernel.

### Annealed fourth moment

The following calculation shows that the global quadratic spread is not produced entirely by a vanishing tail at order-one energy difference. Sample \(H\), then choose \(i\) uniformly and \(j\) with probability \(T_{ij}\). Write \(\Delta=\lambda_i-\lambda_j\).

For a fixed quartic \(a\), set \(H'=A_aHA_a\). Then

\[
\mathbb E\Delta^4
=2\mathbb E\tau(H^4)-8\mathbb E\tau(H^3H')
+6\mathbb E\tau(H^2H'^2).
\tag{14}
\]

For general even \(s\), put

\[
k_s(p)=\frac{\sum_r(-1)^r\binom pr\binom{N-p}{s-r}}{\binom Ns},
\qquad
w_r=\frac{\binom4r\binom{N-4}{4-r}}M.
\]

Thus \(k_4(4)=\kappa_4\) and \(\alpha=w_1+w_3\). Wick contraction gives

\[
\mathbb E\tau(H^4)=2+\kappa_4,
\qquad
\mathbb E\tau(H^3H')=\kappa_4(2+\kappa_4),
\]

\[
\mathbb E\tau(H^2H'^2)=1+\kappa_4^2+\zeta,
\qquad
\zeta=\kappa_4^2-2\bigl[w_1k_6(4)+w_3k_2(4)\bigr].
\tag{15}
\]

For the last expression, take independent uniform quartic sets \(b,c\). The crossing Wick contraction has sign \((-1)^{|b\cap c|+|a\cap(b\triangle c)|}\). Conditional on \(|b\cap c|=r\), the symmetric difference is a uniform \((8-2r)\)-set. Its expectation without the first sign is \(\kappa_4^2\); subtract twice the odd-intersection contribution to obtain (15).

Combining (14)–(15), or expanding the elementary binomial expressions, gives

\[
\mathbb E\Delta^2=4\alpha=\frac{64}{N}+O(N^{-2}),
\qquad
\mathbb E\Delta^4=\frac{13312}{N^2}+O(N^{-3}).
\tag{16}
\]

One convenient expansion check is to put \(a_s(p)=(1-k_s(p))/2\). The expression for the fourth moment simplifies to

\[
48\alpha^2-32\alpha^2
+24\bigl[w_1a_6(4)+w_3a_2(4)\bigr].
\]

Here \(\alpha\sim16/N\), \(w_1\sim16/N\), \(a_6(4)\sim24/N\), and \(w_3=O(N^{-3})\). The coefficient is \(16\cdot16^2+24\cdot16\cdot24=13312\). The two separate \(\alpha^2\) terms above retain their Wick origins; they combine to \(16\alpha^2\).

For each fixed \(\theta\in(0,1)\), Paley–Zygmund applied to \(\Delta^2\) yields

\[
\liminf_{N\to\infty}
\mathbb P\{\Delta^2\ge\theta\,\mathbb E\Delta^2\}
\ge\frac4{13}(1-\theta)^2.
\tag{17}
\]

Equations (7) and (17) locate a nontrivial part of the annealed transition weight at energy differences of order \(N^{-1/2}\). This statement averages over all starting energies. It must not be silently upgraded to the same lower bound conditional on the central shell.

## Coupling diffusion

Run independent stationary Ornstein–Uhlenbeck motion

\[
dJ_a=dB_a-\tfrac12J_a\,dt.
\]

Before any eigenvalue collision, first- and second-order Hermitian perturbation theory give

\[
d\lambda_i=\frac1{\sqrt M}\sum_aV^a_{ii}\,dB_a
+\left[-\frac{\lambda_i}{2}
+\sum_{j\ne i}\frac{T_{ij}}{\lambda_i-\lambda_j}\right]dt,
\quad V^a_{ij}=\langle u_i,A_au_j\rangle,
\tag{18}
\]

with bracket

\[
d[\lambda_i,\lambda_j]=K_{ij}\,dt,
\qquad K_{ij}=\frac1M\sum_aV^a_{ii}V^a_{jj}.
\tag{19}
\]

This is an exact SDE with coefficients depending on the evolving eigenvectors. It is not a closed Dyson Brownian motion for eigenvalues alone.

Besides \(K\mathbf1=0\), trace orthogonality gives the exact radial identity

\[
K\lambda=\frac DM\lambda.
\tag{20}
\]

Indeed, \(\sum_jV^a_{jj}\lambda_j=\operatorname{Tr}(A_aH)=DJ_a/\sqrt M\). If \(\theta=J/|J|\), the projection of the noise vector \((M^{-1/2}V^a_{ii})_a\) on \(\theta\) is \(\lambda_i/(\sqrt M R)\). Thus

\[
K^{\mathrm{rad}}=\frac{\lambda\lambda^\top}{MR^2},
\qquad K-K^{\mathrm{rad}}\succeq0.
\tag{21}
\]

The large radial mode excludes global operator-norm comparison with the trace-zero GUE eigenvalue covariance. It has negligible entries in a fixed central microscopic window if a finite positive unfolding scale of order one is available. The separate [finite-N foundation](finite-n-foundation.md) treats the radius and transfer of point-process limits; no radial fluctuation is being used here as a counterexample.

The rank bound \(\operatorname{rank}K\le M\) prohibits isotropic covariance matching in operator norm on more than \(M\) levels; after removing the radius the bound is \(M-1\). It leaves every fixed finite window dimensionally possible.

When \(M<D-1\), the complete ordered eigenvalue vector is a Lipschitz image of an \(M\)-dimensional Gaussian vector, hence is supported on a set of Hausdorff dimension at most \(M\). It is singular relative to the trace-zero GUE eigenvalue law. The matrix laws are likewise mutually singular whenever a full GUE perturbation is added with positive variance. Full-spectrum total-variation comparison or a direct entropy comparison against full GUE therefore cannot establish the target. Local weak convergence is compatible with all these singularity facts.

## Conditional local route

One possible route is to show, for neighboring central levels in a growing microscopic window, that

\[
T_{ij}\simeq a_N/D\quad(i\ne j),\qquad
K_{ij}\simeq(a_N/D)\delta_{ij}
\tag{22}
\]

after accounting for coherent modes. The common mobility \(a_N\) need not equal one. A regular kernel spread over energy width \(N^{-1/2}\) would heuristically suggest \(a_N\) of order \(\sqrt N\); the moment identities do not prove regularity or this estimate.

With \(x_i=Dc_N\lambda_i\) and \(s=a_NDc_N^2t\), the diffusion and repulsion coefficients in (18) become \(DK_{ij}/a_N\) and \(DT_{ij}/a_N\). Matching both to the same mobility gives the unitary Dyson coefficients. To turn this into a theorem still requires:

* Quantitative estimates on the quartic matrix elements in the random eigenbasis, uniformly or in an integrated sense on a growing microscopic window.
* Control of far-level drift, local counting and small gaps sufficient for the singular interaction in (18).
* A local relaxation or stationary-generator identification theorem accommodating the remaining coefficient errors and coherent modes.
* Identification of the intensity with the exact deterministic boundary density \(c_N\), plus tightness of the point processes.

Stationarity of the Gaussian coupling OU process would then return the conclusion to the original ensemble. Merely writing its SDE or observing stationarity does not supply relaxation.

The provided fixed-direction eigenvector delocalization theorem does not imply (22): both eigenvectors in \(V^a_{ij}\) depend on \(H\), and the required covariance is resolved on an exponentially small spectral window. The rank and energy-locality identities explain why global isotropy is false while leaving the correct local statement open.

## Source

* [Authoritative proposition](../input/05-syk-sine2-universality.md).
* [Benigni–Cipolloni supplied source](../input/arxiv-2608.03771v3/source/main.tex), Theorem `theo:locallaw`, Corollary `cor:counting`, and definition `eq:alphanqasymp`: the local law reaches \(\eta\gtrsim(\log N)^\varepsilon N^{-1/2}\), with deterministic error \(\alpha^{R+1}\eta^{-2R-2}\) and fluctuation error \(\sqrt{\log M}/(\sqrt M\eta^{3/2})\). No finite order in that expansion reaches the exponentially small spacing scale.
* [Dyson, 1962](https://doi.org/10.1063/1.1703862) is the original matrix Brownian-motion mechanism. Equations (18)–(21) above are direct SYK-specific perturbation calculations, not applications of a universality theorem from that source.
* [Altland–Bagrets, 2018](https://arxiv.org/abs/1712.05073) connects Clifford modes to long-time spectral correlations. The channel calculation here is elementary algebra; no uncontrolled sigma-model approximation is used to infer the point-process limit.

Research division: the covariance and shell calculation was developed by the microscopic-route agent; the coupling-SDE derivation and radial covariance identity were developed jointly with its `dbm_coefficients` subagent. These are exploratory results pending any separately commissioned review.
