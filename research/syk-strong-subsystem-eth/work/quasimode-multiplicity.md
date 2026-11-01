# Multiplicity of polarized central quasimodes

Status: proposed complete consequence of the cubic multi-time law and positive energy filter. The nearly polarized quasimodes occupy large linear subspaces, rather than only isolated coherent directions. The argument is for the independent quartic ensemble, has not received independent review, and does not decide the exact-eigenstate strong ETH proposition.

## Statement

Fix a number $m$ of subsystem modes and a nonempty open interval $J$ whose closure lies in $(-1,1)$. Let $D_N=2^{N/2-1}$ be the positive-parity Hilbert-space dimension. For every fixed $r>0$, there is a constant $c_{m,r,J}>0$ such that, with probability tending to one, there are an energy $e_N\in J$ and a positive-parity subspace $\mathcal U_N$ satisfying

$$
\dim\mathcal U_N\ge c_{m,r,J}\frac{D_N}{\sqrt N},
\qquad
\mathcal U_N\subset |0^m\rangle\otimes\mathcal H_{\mathrm{bath},+},
\qquad
\|(H_N-e_N)|_{\mathcal U_N}\|\le\frac r{\sqrt N}.
\tag{1}
$$

In particular, a deterministic diagonal choice gives $r_N\downarrow0$ and such subspaces with

$$
\boxed{
\|(H_N-e_N)|_{\mathcal U_N}\|\le\frac{r_N}{\sqrt N},
\qquad
\frac1N\log\dim\mathcal U_N\longrightarrow\frac{\log2}{2}
}
\tag{2}
$$

on events of probability tending to one. Every unit vector of $\mathcal U_N$ has an exactly pure first $m$-mode subsystem. The same conclusion permits a sufficiently slowly growing deterministic $m=m_N\to\infty$ with $m_N=o(N)$. No quantitative rate of growth or decay is claimed in (2).

Let $\Pi_N=\mathbf1_{[-1,1]}(H_N)$ in positive parity. Projection gives a subspace $\widetilde{\mathcal U}_N=\Pi_N\mathcal U_N$ of the same dimension and the same residual order. Uniformly over its unit vectors,

$$
\left\|\rho_{[m]}-2^{-m}I\right\|_1
=2(1-2^{-m})-o(N^{-1}).
\tag{3}
$$

The center in these statements is common to the entire selected subspace. Neither (1) nor (2) says that the subspace contains an exact eigenvector. Its dimension is still a vanishing fraction of $D_N$, and its residual has no established microscopic-spacing bound.

The subsequent quantitative improvement below gives, for every fixed $m$ and $0<c<1$, residual $O(N^{-1/2}(\log N)^{-c})$ and dimension at least $D_NN^{-1/2-o(1)}$. It uses the new bounded-product endpoint theorem in place of a nonquantitative diagonal choice. The slowly growing-subsystem statement above remains qualitative.

## Bath model

Use the decomposition from [the subsystem quasimode construction](subsystem-quasimode.md). There are $L=N-2m$ bath Majoranas. Write $G_L$ for the variance-one pure quartic bath and

$$
C_j=\frac{Q_{2j-1}+iQ_{2j}}{\sqrt2},
\qquad
V_m=\sum_{j=1}^m C_j^\dagger C_j,
\qquad 1\le j\le m,
$$

where the $2m$ Hermitian cubic fields have independent normalized Gaussian coefficient families, independent also of $G_L$. Cubic phase signs can be fixed so that these are the vacuum-to-one-excitation maps. Their positive intensity $V_m$ acts on positive bath parity. Put $d_L=2^{L/2-1}$.

For fixed $m$, the cubic norm bound gives a deterministic $M_m<\infty$ with $\Pr(\|V_m\|>M_m)\to0$. At fixed physical time $S$ define

$$
V_{m,S}=\frac1{2S}\int_{-S}^S e^{it\sqrt L G_L}V_m e^{-it\sqrt L G_L}\,dt.
$$

The joint cubic multi-time law gives its limiting trace distribution

$$
Z_{m,S}=m+\sum_{j=1}^m\sum_\ell\lambda_\ell(S)\varepsilon_{j\ell},
\qquad
\lambda_\ell\ge0,\quad\sum_\ell\lambda_\ell=1,
\tag{4}
$$

with independent symmetric signs. Zero belongs to its support for every fixed $m,S$. The smooth central-energy weighted moment convergence and fixed-moment concentration in [the cubic dynamical argument](cubic-dynamical-compression.md) extend to any fixed number of colors by a finite sum of the same word bounds.

## A central time-average subspace

Fix a closed interval $J_0$ with nonempty interior strictly inside $J$, a time $S$, and $\delta>0$. Then there is a constant $\alpha>0$ such that, with probability tending to one, a subspace $\mathcal Q\subset\operatorname{Ran}\mathbf1_{J_0}(G_L)$ has

$$
\dim\mathcal Q\ge\alpha d_L,
\qquad
\langle u,V_{m,S}u\rangle\le\delta\|u\|^2
\quad(u\in\mathcal Q).
\tag{5}
$$

Here is the multiplicity step beyond the previous minimum-Rayleigh-quotient argument. Choose a smooth cutoff $g$ supported inside $J_0$, equal to one on a smaller interval of positive Gaussian mass, and put

$$
D_g=g(G_L),\qquad
Y=D_g(I-V_{m,S}/\Lambda)D_g,
$$

where $\Lambda>M_m$ is fixed. On the bounded-norm event, $0\le Y\le I$. For every fixed even integer $q$,

$$
\tau_+(Y^q)\xrightarrow{\Pr}
\left(\int g(x)^{2q}\rho_G(x)\,dx\right)
\mathbb E(1-Z_{m,S}/\Lambda)^q.
\tag{6}
$$

Fix a small $\theta>0$. The right side of (6) is at least

$$
b\Pr(Z_{m,S}\le\Lambda\theta/2)(1-\theta/2)^q,
$$

where $b>0$ is the Gaussian mass of an interval on which $g=1$. Choose a sufficiently large but fixed even $q$ so this lower bound exceeds $4(1-\theta)^q$. It is possible because the probability factor is positive by (4). Equation (6), together with

$$
\tau_+(Y^q)\le(1-\theta)^q
+\tau_+\mathbf1_{[1-\theta,1]}(Y),
$$

implies that the top spectral space $\mathcal Q_0$ of $Y$ has dimension at least $\alpha d_L$ for some fixed $\alpha>0$, with high probability.

The map $D_g$ is injective on $\mathcal Q_0$, since $Y\le D_g^2$ gives

$$
\|D_g\psi\|^2\ge(1-\theta)\|\psi\|^2.
$$

Moreover, for every $\psi\in\mathcal Q_0$,

$$
\langle D_g\psi,V_{m,S}D_g\psi\rangle
=\Lambda(\|D_g\psi\|^2-\langle\psi,Y\psi\rangle)
\le\Lambda\theta\|\psi\|^2.
$$

Thus $\mathcal Q=D_g\mathcal Q_0$ has the same dimension and transfer quotient at most $\Lambda\theta/(1-\theta)$. Choosing $\theta$ sufficiently small proves (5). This controls every vector of one subspace, not merely the average of a selected basis.

## Multiplicity in one resonant window

For every fixed $w,\eta>0$, with probability tending to one there is $E\in J$ such that

$$
\boxed{
\#\{\text{eigenvalues of }P_{E,w}V_mP_{E,w}
\text{ on }\operatorname{Ran}P_{E,w}\text{ in }[0,\eta]\}
\ge c_{m,w,\eta,J}\frac{d_L}{\sqrt L},
}
\tag{7}
$$

where $P_{E,w}=\mathbf1_{|G_L-E|\le w/\sqrt L}$ and $c_{m,w,\eta,J}>0$ is independent of $L$.

Use the real smooth filter $h$, normalized by $\int h^2=1$ and supported in $(-1,1)$, from [the resonant-kernel proof](resonant-kernel-obstruction.md). Set

$$
H_a=w^{-1/2}h((\sqrt L G_L-a)/w),
\qquad
\Phi_w(V_m)=\int H_aV_mH_a\,da.
$$

Choose first a sufficiently large fixed $S$ so the Fourier-kernel tail contributes less than $\eta/4$, and then choose the $\delta$ in (5) so that $2c_hwS\delta<\eta/4$. The positive filter inequality gives, on $\mathcal Q$,

$$
Q\Phi_w(V_m)Q\le\frac\eta2 Q,
\tag{8}
$$

where $Q$ is the orthogonal projection onto $\mathcal Q$. Put $d=\dim\mathcal Q$ and $\rho_a=H_aQH_a$. The exact filter resolution yields

$$
\int\operatorname{Tr}\rho_a\,da=d,
\qquad
\int\operatorname{Tr}(V_m\rho_a)\,da\le\frac\eta2d.
\tag{9}
$$

Let $P_a=P_{a/\sqrt L,w}$, and let $R_a$ be the $[0,\eta]$ spectral projection of $P_aV_mP_a$ acting on $\operatorname{Ran}P_a$. Since $\rho_a$ is supported in $P_a$,

$$
\operatorname{Tr}(R_a\rho_a)
\ge\operatorname{Tr}\rho_a-\eta^{-1}\operatorname{Tr}(V_m\rho_a).
$$

Integration and (9) give $\int\operatorname{Tr}(R_a\rho_a)\,da\ge d/2$. On the other hand,

$$
0\le\rho_a\le\frac{\|h\|_\infty^2}{w}P_a.
$$

The support of $\rho_a$ as a function of $a$ lies in an interval $\mathcal A$ of length at most $\sqrt L|J_0|+2w$. Therefore

$$
\int_{\mathcal A}\operatorname{rank}R_a\,da
\ge\frac{wd}{2\|h\|_\infty^2}.
$$

At some center in $\mathcal A$,

$$
\operatorname{rank}R_a
\ge\frac{wd}{2\|h\|_\infty^2(\sqrt L|J_0|+2w)}.
\tag{10}
$$

Such centers lie in $J$ after dividing by $\sqrt L$, for sufficiently large $L$. Equations (5) and (10) prove (7). A measurable center and subspace can be chosen using the finite partition on which $P_a$ is constant, followed by spectral calculus; all choices use only the bath and cubic disorders.

## Removing the remaining interaction on a large subspace

Write the full quartic Hamiltonian as $H_N=H^{(0)}+H^{(1)}+R$, according to zero, one, or at least two subsystem Majorana indices. On the vacuum subsystem,

$$
H^{(0)}=\sqrt{a_0}G_L,
\qquad a_0=\frac{\binom L4}{\binom N4},
$$

and the distinct one-excitation subsystem outputs are orthogonal, so

$$
\|H^{(1)}(|0^m\rangle\otimes u)\|^2
=v_{N,m}\langle u,V_mu\rangle,
\qquad
v_{N,m}=\frac{2\binom L3}{\binom N4}
=\frac{8+o_m(1)}N.
\tag{11}
$$

The coefficients of $R$ are independent of all choices in (7). Each quartic monomial is a unitary involution and the coefficients are centered independent Gaussians. Thus

$$
\mathbb E_RR^2=b_{N,m}I,
\qquad
b_{N,m}=\frac{\sum_{s=2}^4\binom{2m}s\binom L{4-s}}{\binom N4}
\le\frac{6(2m)(2m-1)}{N(N-1)}.
\tag{12}
$$

Let $\mathcal B$ be the small-eigenvalue subspace in (7), with dimension $d'\ge c d_L/\sqrt L$, and let $Q_\mathcal B$ be its projector. Compress $R^2$ to $|0^m\rangle\otimes\mathcal B$, obtaining a positive operator $T$. Conditional on the bath and cubic disorder,

$$
\mathbb E_R\operatorname{Tr}T=b_{N,m}d'.
$$

The number of eigenvalues of $T$ above $N^{-3/2}$ is at most $N^{3/2}\operatorname{Tr}T$. Markov's inequality consequently shows that, except with probability at most $2N^{3/2}b_{N,m}=O_m(N^{-1/2})$, a subspace of dimension at least $d'/2$ satisfies

$$
\|R\psi\|\le N^{-3/4}\|\psi\|.
\tag{13}
$$

The selection in (13) may depend on $R$; independence was used before this selection, only to control the trace. All surviving vectors retain both previous bath-window and cubic-intensity bounds. Their common center $e=\sqrt{a_0}E$ gives

$$
\|(H_N-e)\psi\|
\le\left(\frac{\sqrt{a_0}w}{\sqrt L}
+\sqrt{v_{N,m}\eta}+N^{-3/4}\right)\|\psi\|.
\tag{14}
$$

For fixed $m$, choose $w,\eta$ sufficiently small for a prescribed $r$, then take $N$ sufficiently large. The dimension lower bound in (7), $D_N=2^m d_L$, and (14) prove (1). Choose the initial interval strictly inside $J$ if necessary so multiplication by $\sqrt{a_0}\to1$ leaves the final center in $J$.

## Diagonal choice and exact-band projection

For each integer $j$, apply (1) with $r=1/j$ and fixed $m$. Choose a size threshold so the failure probability is at most $1/j$ and so the constant in its dimension lower bound obeys

$$
\frac1N\left|\log c_{m,1/j,J}\right|\le\frac1j.
$$

Increase $j$ stepwise as $N$ increases along the prescribed subsequence. This proves (2). To allow growing $m$, apply the fixed statement with $m=j$ at the $j$th threshold, increase that threshold further so $j/N\le1/j$, and retain the same probability and logarithmic-dimension bounds. This supplies a sufficiently slowly increasing $m_N$ and still gives (2). Any prescribed diverging upper envelope for $m_N$ can be respected by increasing thresholds; no uniform-in-$m$ estimate is being inferred from a fixed-$m$ theorem.

For projection, let $g_J=\operatorname{dist}(J,\mathbb R\setminus[-1,1])>0$ and denote the residual bound by $s_N=r_N/\sqrt N$. The spectral theorem gives, for every unit $\psi\in\mathcal U_N$,

$$
\|(I-\Pi_N)\psi\|\le s_N/g_J.
$$

Thus $\Pi_N$ is injective on $\mathcal U_N$ for large $N$. Every unit vector of its image is $\phi=\Pi_N\psi/\|\Pi_N\psi\|$ for some unit $\psi\in\mathcal U_N$. Its residual is at most $s_N/\sqrt{1-s_N^2/g_J^2}$. If $P_0=|0^m\rangle\langle0^m|\otimes I$, then $P_0\psi=\psi$ and

$$
1-\langle\phi,P_0\phi\rangle
\le\frac{s_N^2}{g_J^2-s_N^2}.
$$

Testing the reduced-state difference with the two-outcome measurement $\{|0^m\rangle\langle0^m|,I-|0^m\rangle\langle0^m|\}$ gives

$$
\|\rho_{[m]}-2^{-m}I\|_1
\ge2(1-2^{-m})-\frac{2s_N^2}{g_J^2-s_N^2}.
$$

The upper bound $2(1-2^{-m})$ holds for every density matrix by convexity and its value on pure states. This proves (3), uniformly over the entire projected subspace, also for the slowly growing choice of $m_N$.

## A quantitative logarithmic improvement

The [bounded-product endpoint theorem](bounded-product-endpoint.md), based on [the impurity recursion](two-root-factorization.md), makes the preceding construction quantitative. For every fixed $m$, fixed $0<c<1$, and fixed central interval $J$ as above, there are deterministic $\zeta_N\downarrow0$ and a constant $C_{m,c,J}$ such that, with probability tending to one, a common-center pure-subsystem space satisfies

$$
\boxed{
\dim\mathcal U_N\ge D_NN^{-1/2-\zeta_N},
\qquad
\|(H_N-e_N)|_{\mathcal U_N}\|
\le\frac{C_{m,c,J}}{\sqrt N(\log N)^c},
\qquad e_N\in J.
}
\tag{15}
$$

Its exact central-band projection has the same dimension and residual order. Uniformly over unit vectors in that image, the subsystem discrepancy differs from $2(1-2^{-m})$ by at most

$$
\frac{C_{m,c,J}}{N(\log N)^{2c}}.
\tag{16}
$$

Here the exponent $c$ is any fixed number strictly below one. No endpoint assertion at $c=1$ or microscopic spectral resolution is made.

### Choice of time and intensity error

Choose constants $a,b$ and a fixed integer $p$ so that

$$
c<a<1,\qquad b>a+c,\qquad d:=a+\frac{b}{2p}<1.
\tag{17}
$$

This is possible for every $c<1$: choose $a$ strictly between $c$ and one, then $b>a+c$, and finally choose $p$ sufficiently large. Put

$$
S_L=(\log L)^a,\qquad
\epsilon_L=(\log L)^{-b},\qquad
w_L=(\log L)^{-c}.
$$

The fixed-$p$ spectral moments of the finite-$L$ covariance kernel are bounded uniformly in $L$. Piecewise Taylor approximation of its feature curve therefore captures all but $O(\epsilon_L)$ of the time-kernel trace with at most

$$
M_L\le C_{m,p}\left(1+S_L\epsilon_L^{-1/(2p)}\right)
=O_{m,p}((\log L)^d)=o(\log L)
$$

mode pairs. The retained kernel eigenvalues can be chosen at least a fixed multiple of $\epsilon_L/M_L$. The bounded-product argument has only polynomial losses in $M_L$ and this inverse threshold. Its scalar-CAR error is $L^{-1/2+o(1)}$, since $S_L=o(\log L)$. Multiplication by $2^{M_L}=L^{o(1)}$ and by those polynomial losses still gives an error smaller than any prescribed negative power of $\log L$.

Consequently, the endpoint theorem supplies a subspace $\mathcal Q_L$ inside a fixed bath interval $J_0\Subset J$ such that

$$
\dim\mathcal Q_L\ge c_J2^{-M_L}d_L,
\qquad
Q_LV_{m,S_L}Q_L\le C_m\epsilon_L Q_L
\tag{18}
$$

with probability tending to one. The trace of the positive discarded-kernel contribution is handled in that theorem with the same $2^{-M_L}$ factor. It is not bounded by its unconditioned trace divided by the small subspace fraction.

### Energy filtering at shrinking width

The filter inequality used in (8) is deterministic, so it also applies to these varying parameters. On the fixed high-probability bound $\|V_m\|\le M_m$,

$$
Q_L\Phi_{w_L}(V_m)Q_L
\le\left[C_{m,h}w_LS_L\epsilon_L
+M_m r_h(w_LS_L)\right]Q_L.
$$

The first term is $o(w_L^2)$ by $b>a+c$. The Fourier tail $r_h(x)$ of the fixed smooth compactly supported filter decays faster than every inverse power. Since $w_LS_L=(\log L)^{a-c}\to\infty$, choosing a fixed tail power larger than $2c/(a-c)$ makes the second term $o(w_L^2)$ as well. Thus

$$
Q_L\Phi_{w_L}(V_m)Q_L=o(w_L^2)Q_L.
\tag{19}
$$

Apply the trace counting argument (9)–(10) with spectral threshold $\eta_L=w_L^2$. It gives one bath window of half-width $w_L/\sqrt L$ whose small-intensity subspace has dimension at least

$$
c_{m,J,h}\frac{w_L2^{-M_L}d_L}{\sqrt L}
=D_NN^{-1/2-o(1)}.
\tag{20}
$$

All its vectors have summed cubic intensity at most $w_L^2$. The center and subspace still depend only on the bath and one-index cubic coefficient families.

The independent remainder cutoff (12)–(13) discards at most half of this space, with failure $O_m(N^{-1/2})$, and gives remainder norm at most $N^{-3/4}$. Equation (14) then yields

$$
\|(H_N-e_N)|_{\mathcal U_N}\|
\le C_m\frac{w_L}{\sqrt N}+N^{-3/4}
\le\frac{C_{m,c,J}}{\sqrt N(\log N)^c}.
$$

Because $M_L=o(\log L)$ and $m$ is fixed, the logarithm of the additional loss in (20), beyond $N^{-1/2}$, is $o(\log N)$. Absorbing the fixed constants into a deterministic vanishing exponent proves the dimension statement in (15). The exact-band projection estimate already proved above gives (16).

## Consequence for the original target

The obstruction to approximate-subsystem thermalization has the full exponential dimension rate of the Hilbert space; for fixed $m$, (15) gives the sharper fraction $N^{-1/2-o(1)}$ and an explicit logarithmic residual improvement. This remains compatible with exact strong diagonal ETH. A large subspace of a narrow spectral window can contain only coherent superpositions of its exact energy eigenvectors; a small residual and an exponential dimension lower bound do not force any individual eigenvector into that subspace.

Accordingly, a method that attempts to suppress all strongly polarized vectors by an energy-residual lower bound of order $N^{-1/2}$ fails for every fixed subsystem, and even for a sufficiently slowly increasing subsystem. The exact spectral diagonal, or a substantially finer quantitative resolution, remains necessary.
