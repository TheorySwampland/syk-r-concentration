# Cubic dynamics and a near-dark time-average state

Status: proposed complete iid-ensemble theorem. For every fixed physical averaging time, the positive time average of the realized cubic coupling intensity has arbitrarily small Rayleigh quotients inside any fixed central bath-energy interval of nonempty interior, with probability tending to one. The proof uses the previously established fundamental multi-time CAR estimate and retains the independence of the quartic and cubic disorders. These new deductions await independent review. They do not assert that a fixed coarse spectral law already describes a resonant window.

The full entry, current report, and pause handoff were read on resumption. This note supplies the dynamical input for the separate energy-localization argument; it does not duplicate that filtering step.

## Model and theorem

Let $G_L$ be variance-one Gaussian quartic SYK on $L$ Majoranas, and set $K_L=\sqrt L\,G_L$. Independently draw two normalized Hermitian Gaussian cubic operators

$$
Q_a=\binom L3^{-1/2}\sum_{|T|=3}g_{a,T}\Gamma_T,
\qquad a\in\{x,y\},
$$

with independent real standard Gaussian coefficients. Define the normalized complex coupling and its positive intensity by

$$
C_L=\frac{Q_x+iQ_y}{\sqrt2},
\qquad V=C_L^\dagger C_L.
$$

For a fixed $S>0$, use the symmetric time average

$$
V_S=\frac1{2S}\int_{-S}^{S}e^{itK_L}Ve^{-itK_L}\,dt.
$$

Let $I$ be any fixed bounded interval with nonempty interior and $\Pi_I=\mathbf1_I(G_L)$ in either bath parity sector. Then

$$
\boxed{
\inf_{\substack{u\in\operatorname{Ran}\Pi_I\\\|u\|=1}}
\langle u,V_Su\rangle\xrightarrow{\Pr}0.
}
\tag{1}
$$

The infimum is over the realized, jointly disorder-dependent vectors. The empty-projection event has probability tending to zero by the supplied sector Gaussian global law. The assertion is valid for every fixed $S$, however large, with $L\to\infty$ taken afterward. Equivalently, there are central coherent vectors with arbitrarily small averaged $\|C_Le^{-itK_L}u\|^2$ over the entire fixed time interval.

## Cubic multi-time law

Write $X_i(t)=e^{itK_L}\gamma_i e^{-itK_L}$, and let $c(t)$ be the fundamental limiting autocorrelation established in [the dynamical limit](dynamical-limit.md). Set

$$
h(t)=c(t)^3.
$$

The function $h$ is positive definite: it is the characteristic function of $\mu^{*3}$. Let $\delta_L(S)$ be the fundamental CAR error from [the multi-time argument](multitime-route.md), so

$$
\delta_L(S)\le C\exp[-c\log L\,e^{-CS}].
$$

The evolved cubic fields $Q_a(t)=e^{itK_L}Q_ae^{-itK_L}$ satisfy

$$
\boxed{
\mathbb E\left\|
\frac{\{Q_a(t),Q_b(u)\}}2-\delta_{ab}h(t-u)I
\right\|_{2,\tau}^2
\le93645\,\delta_L(S)+6\pi_L,
}
\tag{2}
$$

for $|t|,|u|\le S$, where

$$
\pi_L=1-\frac{\binom{L-3}{3}}{\binom L3}\le\frac9L.
$$

More generally, for a word of $2r$ cubic fields at such times,

$$
\begin{aligned}
&\left|\mathbb E\tau\prod_{j=1}^{2r}Q_{a_j}(t_j)
-\operatorname{Pf}\!\left[\delta_{a_i a_j}h(t_i-t_j)\right]\right|\\
&\quad\le(2r-1)!!
\left[3(6r-1)!!\,\delta_L(S)
+2\min\left\{1,\frac{9\binom r2}{L}\right\}\right].
\end{aligned}
\tag{3}
$$

The Pfaffian uses the ordered fermionic sign convention. For $L>3r$, the same expected-word statement holds in either parity sector. The proof first uses the full trace; it does not cycle odd cubic factors inside a single parity trace.

### Gaussian pairing proof

Integrate the independent cubic coefficients first. Wick pairing respects the two cubic colors and has at most $(2r-1)!!$ compatible pairings. Each pairing assigns $r$ independent uniform triples. The chance that any two intersect is at most $9\binom r2/L$.

On the disjoint event, the resulting word contains $6r$ fundamental Majorana fields, with each of its $3r$ initial flavors appearing exactly twice. Its fundamental CAR contraction is unique. Each triple contributes $c(t_i-t_j)^3$, and crossings of triple pairs give the fermionic crossing sign because degree three is odd. The fundamental word error is at most $3(6r-1)!!\delta_L(S)$. On the overlap event, both the actual monomial trace and the ideal product have modulus at most one. Summing these errors proves (3).

For (2), use the two-cubic covariance error $45\delta_L(S)$ and the four-cubic error $3[3(11)!!\delta_L(S)+2\pi_L]$. If $B=\{X,Y\}/2$ for Hermitian $X,Y$, cyclicity gives

$$
\tau(B^2)=\frac12\tau(XYXY)+\frac12\tau(X^2Y^2).
$$

Combining the four-point limit with the covariance term in $\|B-\delta_{ab}hI\|_2^2$ gives the stated constant. This shows explicitly why the cubic process becomes CAR; a two-point covariance alone would not suffice.

An unused initial flavor exists for each expanded word when $L>3r$. Reflection of that flavor by the odd Pin implementer swaps parity sectors, fixes all inserted initial fields, and preserves the quartic disorder law. It transfers the annealed even-word expectation to either sector after cubic Wick integration.

Equation (3) also retains an increasing-order range: at $S=a\log\log L$ with $a$ sufficiently small, its error tends to zero for $r$ a sufficiently small multiple of $\sqrt{\log L}/\log\log L$. The fixed-$S$ theorem (1) needs only fixed $r$.

## Macroscopic energy weight

For bounded Lipschitz $f$, the weighted fundamental CAR estimate applies after each cubic Wick contraction. The same argument gives

$$
\begin{aligned}
&\left|\mathbb E\tau_\sigma\left[f(G_L)\prod_{j=1}^{2r}Q_{a_j}(t_j)\right]
-\mathbb E\tau_\sigma f(G_L)\,
\operatorname{Pf}[\delta_{a_i a_j}h(t_i-t_j)]\right|\\
&\quad\le(2r-1)!!\left[
3(6r-1)!!\left(\|f\|_\infty\delta_L(S)
+\frac{2\operatorname{Lip}(f)}{\sqrt L}\right)
+2\|f\|_\infty\min\left\{1,\frac{9\binom r2}{L}\right\}
\right].
\end{aligned}
\tag{4}
$$

This proves the needed fixed-word independence from a smooth macroscopic energy weight. It is a statement about the actual joint ensemble, not an assumption that the coupling and bath eigenvectors are independent.

## Positive limiting intensity

Realize the kernel $h(t-u)$ by unit vectors $v_t$ in a real Hilbert space, and use two orthogonal tracial CAR copies $q_x(v),q_y(v)$. In this limiting algebra,

$$
\frac12(q_x(v_t)-iq_y(v_t))(q_x(v_t)+iq_y(v_t))
=I+iq_x(v_t)q_y(v_t).
$$

Define

$$
K_S=\frac1{2S}\int_{-S}^{S}|v_t\rangle\langle v_t|\,dt.
$$

It is positive trace class with trace one. If its eigenvalues are $\lambda_j\ge0$, then the limiting spectral law of $V_S$ is

$$
\boxed{
Z_S=1+\sum_j\lambda_j\varepsilon_j,
\qquad \sum_j\lambda_j=1,
}
\tag{5}
$$

with independent uniform signs $\varepsilon_j$. This follows by diagonalizing $K_S$: the bilinears $iq_x(e_j)q_y(e_j)$ commute, square to one, and have the product Rademacher trace. Integrating (3) proves convergence of every fixed moment of the actual $V_S$ to (5).

The law is supported in $[0,2]$, and zero belongs to its support for every finite $S$. For any $\epsilon>0$, choose finitely many eigenvalues with total mass at least $1-\epsilon/2$ and set their signs negative. The remaining signs can change the sum by at most $\epsilon/2$, so $\Pr(Z_S\le\epsilon)>0$.

This is more than the coarse zero-time half-dark law: it gives a near-dark spectral endpoint for the positive average over an arbitrarily long but fixed physical time interval.

## Cutoff construction avoiding the trivial kernel

Choose $g\in C_c^\infty(\operatorname{int}I)$ with $0\le g\le1$ and $g=1$ on a subinterval $I_0$ of positive Gaussian mass. Let $D_g=g(G_L)$.

The existing cubic norm estimate gives a constant $R_0$ such that

$$
\Pr\left(\max\{\|Q_x\|,\|Q_y\|\}>R_0\right)\le Ce^{-cL}.
$$

Fix $\Lambda>2R_0^2$, and define

$$
Y_S=D_g\left(I-\frac{V_S}{\Lambda}\right)D_g.
\tag{6}
$$

On the preceding high-probability event, $0\le Y_S\le I$ and it is supported inside $\Pi_I$. The useful assertion is $\|Y_S\|\to1$, rather than a small minimum of $D_gV_SD_g$, whose kernel outside the cutoff would be irrelevant.

### Fixed-moment limit of the cutoff

The operator $V$ has Clifford degrees only $0,2,4,6$. Conditional on the cubic disorder, Gaussian averaging of the independent quartic bath gives

$$
\mathbb E_G\|[G_L,V]\|_2^2
=2\sum_{s\in\{2,4,6\}}(1-\mu_s)\|\mathsf P_sV\|_2^2
\le\frac{C}{L}\|V\|_2^2,
$$

where $\mu_s$ is the quartic conjugation-channel eigenvalue. The same estimate holds with an additional fixed power of the cubic operator norms, whose moments are uniformly bounded. Time averaging does not increase the commutator Hilbert–Schmidt norm because $G_L$ commutes with its evolution. The spectral divided-difference bound then gives

$$
\mathbb E\|[g(G_L),V_S]\|_2=O_g(L^{-1/2}).
$$

For each fixed integer $p$, reorder the finitely many cutoff factors in $Y_S^{2p}$, using these commutator estimates and the bounded cubic norm moments. The expected trace error tends to zero. Expand the remaining power of $I-V_S/\Lambda$, apply (4), and integrate its time variables. The sector Gaussian global law yields

$$
\boxed{
\mathbb E\tau_\sigma(Y_S^{2p})
\longrightarrow
\left(\int g(x)^{4p}\rho_G(x)\,dx\right)
\mathbb E\left(1-\frac{Z_S}{\Lambda}\right)^{2p}.
}
\tag{7}
$$

The first factor is bounded below by the Gaussian mass of $I_0$, independently of $p$. Since zero is in the support of $Z_S$, the $2p$th root of the right side tends to one as $p\to\infty$.

### Concentration for fixed moment order

For completeness, the trace limit is in probability, not only in expectation. Write $M_4=\binom L4$, $M_3=\binom L3$, and $R=\max(1,\|Q_x\|,\|Q_y\|)$. Every fixed moment of $R$ is uniformly bounded.

For a quartic coupling variation $\delta J$, orthogonality gives $\|\delta K_L\|_2=\sqrt{L/M_4}\|\delta J\|_2$. Duhamel gives

$$
\|\delta V_S\|_2\le2S R^2\sqrt{L/M_4}\|\delta J\|_2.
$$

For a combined cubic variation $\delta g$, one has

$$
\|\delta V_S\|_2\le\frac{2\sqrt2 R}{\sqrt{M_3}}\|\delta g\|_2.
$$

The cutoff derivative satisfies $\|Dg(G_L)[\delta G_L]\|_2\le\operatorname{Lip}(g)\|\delta G_L\|_2$. Apply these inequalities to (6) and to the trace derivative of $Y_S^{2p}$. Its gradient is bounded by a fixed polynomial in $R$, times constants of order $M_4^{-1/2}$, $S\sqrt{L/M_4}$ and $M_3^{-1/2}$. Gaussian Poincaré, with the uniform moments of $R$, proves

$$
\operatorname{Var}\bigl(\tau_\sigma(Y_S^{2p})\bigr)
\le C_{p,S,g,\Lambda}L^{-3}.
\tag{8}
$$

The derivative calculation takes place in a fixed parity block only for even operators, so ordinary trace cyclicity is legitimate there.

## Proof of the near-dark theorem

Fix $\epsilon>0$. By the endpoint property of (5), choose a finite $p$ such that the $2p$th root of the limit in (7) exceeds $1-\epsilon$. Equations (7)–(8) imply that $\|Y_S\|\ge1-2\epsilon$ with probability tending to one. On the bounded-cubic-norm event, $0\le Y_S\le I$, so

$$
\|Y_S\|\xrightarrow{\Pr}1.
$$

Choose a unit top eigenvector $\psi$ with eigenvalue $\lambda=\|Y_S\|$, and put $u=D_g\psi/\|D_g\psi\|$. When $\lambda>0$, this is a well-defined vector in $\operatorname{Ran}\Pi_I$. Positivity gives

$$
\lambda
=\|D_g\psi\|^2-\Lambda^{-1}\langle D_g\psi,V_SD_g\psi\rangle
\le\|D_g\psi\|^2\le1.
$$

Therefore

$$
\langle u,V_Su\rangle
\le\Lambda\frac{1-\lambda}{\lambda}\xrightarrow{\Pr}0.
$$

This proves (1), including the fixed central support and the full joint disorder dependence of the selected vector.

## Resolution boundary

The theorem proves a near-dark vector for the realized positive **time average** over every fixed physical interval. It does not, by itself, put that vector in a bath-energy window of width $w/\sqrt L$. Obtaining such a vector requires an explicit positive time/frequency localization argument. The separate [resonant-kernel obstruction](resonant-kernel-obstruction.md) performs that step; it must not be replaced by the old fixed-window spectral law.

The new channel anti-concentration theorem is compatible with (1): the channel averages over independent cubic coefficients before selecting a vector, whereas the vector above depends on the realized cubic matrices. No implication for strong diagonal ETH is asserted by this note.

