# Bounded-product time-average endpoint

Status: derived quantitative extension for the actual independent quartic/cubic ensemble, using the finite-size scalar-CAR estimate in [two-root-factorization.md](two-root-factorization.md). Bounded involutions and projector products replace factorial Wick-word estimates. The result gives a central subspace with small realized time-averaged coupling intensity for every sublogarithmic physical time, and gives explicit sufficient conditions for a vanishing intensity threshold with growing time. It does not decide exact strong ETH. The derivation awaits independent review.

## Input and theorem

Let $G_N$ be variance-one quartic SYK on an even number $N$ of bath Majoranas, $K_N=\sqrt N G_N$, and draw $2m$ independent normalized Hermitian Gaussian cubic fields $Q_a$, independently of the bath. Here $m$ is fixed. Put

$$
C_j=\frac{Q_{2j-1}+iQ_{2j}}{\sqrt2},\qquad
V_T^{(m)}=\frac1{2T}\int_{-T}^T
e^{itK_N}\left(\sum_{j=1}^mC_j^\dagger C_j\right)e^{-itK_N}\,dt.
$$

The new scalar-CAR input gives, for $|t|,|u|\leq T$,

$$
\left(\mathbb E\left\|
\frac{\{Q_a(t),Q_b(u)\}}2
-\delta_{ab}h_N(t-u)I
\right\|_2^2\right)^{1/2}
\leq\eta_N(T),
\qquad
\eta_N(T)=\frac{C e^{2BT}}{\sqrt N}+Ce^{-cN},
\tag{1}
$$

where $h_N=c_N^3$ and $c_N$ is the exact deterministic finite-size fundamental covariance. The same-color bound is the linear cubic closure in the cited note. For different independent colors, its conditional Gaussian variance argument gives squared error at most $81\epsilon_N(t-u)^2+9/N$, hence (1) with the same scale. We use the range $T=O(\log N)$, within that input's stated range.

Fix a bounded interval $I$ of nonempty interior, a parity sector $\sigma$, and a fixed integer $p\geq1$. For a threshold parameter $0<\theta<1/4$, define

$$
r_0=\left\lceil C_p\bigl(1+T\theta^{-1/(2p)}\bigr)\right\rceil,
\qquad
\kappa=\frac{\theta}{4r_0},\qquad R_0=mr_0,
$$

and the deliberately nonoptimal polynomial envelope

$$
\mathcal P(R_0,\kappa^{-1})=(1+R_0)^8\kappa^{-4}.
$$

The constants $C_p$ are independent of $N,T,\theta$. If

$$
\boxed{
2^{R_0}\mathcal P(R_0,\kappa^{-1})\eta_N(T)=o(\theta),
}
\tag{2}
$$

then, with probability tending to one, the compression of $V_T^{(m)}$ to $\operatorname{Ran}\mathbf1_I(G_N)$ in sector $\sigma$ has at least

$$
\boxed{c_I\,2^{-R_0}D_N}
\tag{3}
$$

eigenvalues below $C_{I,m}\theta$, where $D_N=2^{N/2-1}$ is the sector dimension. Constants depending on the fixed cutoff, $m$, and $p$ are absorbed into $c_I,C_{I,m}$ and (2).

In particular, for every deterministic $1\leq T_N=o(\log N)$,

$$
\boxed{
\inf_{\substack{u\in\operatorname{Ran}\mathbf1_I(G_N)\\\|u\|=1}}
\langle u,V_{T_N}^{(m)}u\rangle\xrightarrow{\Pr}0.
}
\tag{4}
$$

For (4), first fix an arbitrarily small $\theta$; then $R_0=O_{p,m,\theta}(1+T_N)=o(\log N)$ and (2) follows. No increasing moment order is used.

## Finite-size time-kernel rank

The covariance $h_N$ is positive definite and has a probability spectral measure $\nu_N=\mu_N^{*3}$. The [uniform commutator moment bound](dynamical-limit.md) gives

$$
\sup_N\int |x|^{2p}\,d\nu_N(x)<\infty
$$

for each fixed $p$. For $p=1$ this moment is exactly $48$.

Realize $h_N(t-u)=\langle v_t,v_u\rangle$ by unit vectors in a real Hilbert space, and let

$$
\mathsf K_{N,T}=\frac1{2T}\int_{-T}^T|v_t\rangle\langle v_t|\,dt.
$$

This positive trace-class operator has trace one. Approximate $v_t$ on each time cell by its Taylor polynomial of degree $p-1$. The norm of its $p$th derivative is bounded uniformly by the square root of the preceding spectral moment, so a cell of radius $\Delta$ has squared approximation error at most $A_p\Delta^{2p}/(p!)^2$. Taking $\Delta\asymp_p\theta^{1/(2p)}$ gives a subspace of dimension at most $r_0$ capturing at least $1-\theta/4$ of the trace of $\mathsf K_{N,T}$.

Keep its largest $r_0$ eigenvalues and discard any of them below $\kappa=\theta/(4r_0)$. The surviving eigenvalues $\lambda_\ell$, $1\leq\ell\leq r\leq r_0$, satisfy

$$
\lambda_\ell\geq\kappa,\qquad
\sum_{\ell=1}^r\lambda_\ell\geq1-\theta/2.
\tag{5}
$$

This argument concerns the deterministic finite-$N$ covariance, so no convergence to a limiting time kernel is required. For $p=1$ it reduces to the rank bound $O(1+T/\sqrt\theta)$.

Let $d\omega_T(t)=dt/(2T)$, and let $f_\ell$ be the corresponding real orthonormal eigenfunctions of the integral kernel $h_N(t-u)$ on $L^2([-T,T],\omega_T)$. Define the normalized temporal fields

$$
q_{a\ell}=\lambda_\ell^{-1/2}
\int f_\ell(t)Q_a(t)\,d\omega_T(t).
\tag{6}
$$

Minkowski's inequality and (1) give

$$
\left\|\frac{\{q_{a\ell},q_{bk}\}}2
-\delta_{ab}\delta_{\ell k}I\right\|_{L^2(\Pr;L^2(\tau))}
\leq\frac{\eta_N(T)}{\sqrt{\lambda_\ell\lambda_k}}
\leq\frac{\eta_N(T)}{\kappa}.
\tag{7}
$$

On the bounded-cubic-norm event, $\|q_{a\ell}\|\leq C\kappa^{-1/2}$ because $\int|f_\ell|d\omega_T\leq1$. This event has exponentially small failure in $N$, uniformly in $T$: time evolution preserves the original cubic norm.

## Bounded flattening and parity-preserving toggle

Introduce one auxiliary independent normalized cubic $Q_0$ at time zero. It is used only in the proof and is not added to the physical Hamiltonian. Its scalar covariance with every temporal field in (6) is zero, and it obeys the same error bounds. An existence event proved with this auxiliary randomness is also an existence event for the original bath and coupling sample after forgetting that randomness.

Every $q_{a\ell}$ and $Q_0$ is odd and Hermitian. Replace each by an odd Hermitian involution $U_i$ using its polar decomposition. On a kernel, extend the off-diagonal partial isometry between the two equal-dimensional parity spaces to a unitary. Then

$$
U_i^2=I,\quad\|U_i\|=1,\qquad
\|U_i-q_i\|_2\leq\|q_i^2-I\|_2.
\tag{8}
$$

The scalar inequality behind (8) is $|1-s|\leq|1-s^2|$ for $s\geq0$. After this replacement, distinct $U_i$ anticommute up to Hilbert–Schmidt error with annealed norm at most $C\kappa^{-3/2}\eta_N(T)$. The extra factor $\kappa^{-1/2}$ comes from the pre-flattening operator norm, not from word length.

For each physical color pair $j$ and temporal mode $\ell$, put

$$
A_{j\ell}=\frac i2[U_{2j-1,\ell},U_{2j,\ell}].
$$

It is an even Hermitian contraction. If $E_{j\ell}$ is the half-anticommutator of that pair, then exactly $A_{j\ell}^2+E_{j\ell}^2=I$. Flatten $A_{j\ell}$ once more to an even Hermitian involution $B_{j\ell}$, with an arbitrary sign on a zero eigenspace. The same bound gives

$$
\|B_{j\ell}-A_{j\ell}\|_2\leq\|E_{j\ell}\|_2.
$$

The desired bounded projectors are

$$
P_{j\ell}=\frac{I-B_{j\ell}}2.
\tag{9}
$$

There are $R=mr\leq R_0$ of them. They commute up to the same polynomially amplified CAR error. The exact even unitary

$$
W_{j\ell}=U_{2j-1,\ell}U_0
$$

approximately conjugates $P_{j\ell}$ to $I-P_{j\ell}$ and approximately fixes every other projector. The auxiliary odd involution makes $W_{j\ell}$ parity preserving. Thus all subsequent trace conjugations are valid inside a fixed parity sector; no cyclic movement of a lone odd field in a sector trace is used.

## Energy cutoff and error bookkeeping

Choose a fixed smooth $0\leq g\leq1$ supported in the interior of $I$, equal to one on a smaller interval of positive Gaussian mass. The sector global law gives a constant $a_I>0$ such that

$$
\tau_\sigma(g(G_N)^2)\geq a_I
\tag{10}
$$

with probability tending to one.

The independent quartic/cubic calculation gives $\mathbb E\|[G_N,Q_a]\|_2^2=O(N^{-1})$. It is unchanged by evolving $Q_a$ with $G_N$. The divided-difference inequality and (6) therefore imply

$$
\|[g(G_N),q_{a\ell}]\|_{L^2(\Pr;L^2(\tau))}
\leq\frac{C_g}{\sqrt{N\kappa}}.
\tag{11}
$$

Replacing $q_i$ by $U_i$ costs at most $2\|g\|\|U_i-q_i\|_2$ in this commutator, so the bounded projectors and even toggles also nearly commute with the cutoff. This avoids estimating a derivative of the sign function.

Here is one explicit polynomial bookkeeping scheme. Sum the Hilbert–Schmidt norms of all raw errors in (7), all cutoff commutators in (11), and the integrated errors

$$
\left(\int\left\|
\frac{\{q_{a\ell},Q_b(t)\}}2
-\delta_{ab}\sqrt{\lambda_\ell}f_\ell(t)I
\right\|_2^2d\omega_T(t)\right)^{1/2},
$$

including their auxiliary-color versions. Also include the scalar fluctuation of the original intensity trace. Call the resulting nonnegative random quantity $\mathcal D_N$. Minkowski's inequality gives

$$
\mathbb E\mathcal D_N
\leq C_{g,m}(1+R)^2\kappa^{-1}\eta_N(T).
\tag{12}
$$

On the bounded-cubic-norm event, flattening, swapping bounded factors, and cutoff conjugation cost at most polynomial factors in $R,\kappa^{-1}$. The estimates below require at most $C_{g,m}(1+R)^3\kappa^{-1/2}\mathcal D_N$ as an additive trace error. The envelope $\mathcal P$ in (2) safely dominates its expectation and the other displayed errors. Only first moments of these errors and Markov's inequality are needed; high-degree trace concentration is unnecessary.

## Positive temporal tail

Define the retained complex temporal fields

$$
\mathsf C_{j\ell}=\frac{q_{2j-1,\ell}+iq_{2j,\ell}}{\sqrt2}.
$$

Temporal Parseval gives an exact positive remainder:

$$
\mathcal R_T
=V_T^{(m)}-\sum_{j=1}^m\sum_{\ell=1}^r
\lambda_\ell\mathsf C_{j\ell}^\dagger\mathsf C_{j\ell}\geq0.
\tag{13}
$$

It is important not to bound its contribution merely by its trace divided by the eventual small subspace dimension. That would introduce an artificial factor $2^R$ on the discarded kernel mass.

To avoid this loss, write the residual temporal fields as

$$
Q_a^\perp(t)=Q_a(t)-\sum_{\ell=1}^r
\sqrt{\lambda_\ell}f_\ell(t)q_{a\ell}.
$$

Their scalar anticommutator with every retained mode is exactly zero after the scalar parts in (7) are subtracted. Orthogonality of the $f_\ell$ bounds the integrated squared error polynomially in $\mathcal D_N$. Also

$$
\left(\int\|Q_a^\perp(t)\|^2d\omega_T(t)\right)^{1/2}
\leq C(1+r)
$$

on the bounded-cubic-norm event. Flattening the retained mode therefore still leaves its integrated anticommutator with $Q_a^\perp(t)$ bounded by $C(1+R)\mathcal D_N$.

Since $\mathcal R_T$ is the integral of the corresponding residual complex fields' squared norms, the identity

$$
[U,C^\dagger C]=\{U,C^\dagger\}C-C^\dagger\{U,C\}
$$

and time Cauchy–Schwarz give

$$
\|[\mathcal R_T,U_i]\|_2
\leq C_m(1+R)^2\mathcal D_N.
\tag{14}
$$

Thus the positive tail approximately commutes with every even toggle. Its operator norm is bounded by that of $V_T^{(m)}$, hence by a fixed constant depending on $m$.

Moreover,

$$
\tau_\sigma(\mathcal R_T)
\leq m\theta+C_m\kappa^{-1/2}\mathcal D_N.
\tag{15}
$$

To see this, each retained intensity differs from $I+B_{j\ell}$ in Hilbert–Schmidt norm by at most $C\kappa^{-1/2}\mathcal D_N$. The even toggle makes $\tau_\sigma(B_{j\ell})$ equally small. The original intensity trace equals the sum of the normalized squared cubic coefficient norms, independently of time, and has mean $m$ and fluctuation $O_{L^2}(N^{-3/2})$. For $N>6$ this is true in either sector directly from Clifford orthogonality. Equation (5) now proves (15).

## Bounded trace-halving argument

Enumerate the projectors (9) as $P_1,\ldots,P_R$, let $F=P_R\cdots P_1$, and define the positive central contraction

$$
\mathcal A=g(G_N)F^\dagger Fg(G_N).
\tag{16}
$$

At most $O(R^2)$ swaps of nearly commuting bounded projectors turn $F^\dagger F$ into the ordered product $P_1\cdots P_R$, with the stated polynomial Hilbert–Schmidt error.

For any bounded test operator $Y$ approximately fixed by the even toggles, conjugate $Y P_1\cdots P_s$ by $W_s$. It fixes the first $s-1$ projectors and replaces the last by its complement. Sector trace cyclicity then gives

$$
\tau_\sigma(YP_1\cdots P_s)
=\frac12\tau_\sigma(YP_1\cdots P_{s-1})
+\text{controlled swap/conjugation error}.
\tag{17}
$$

Iterating (17) has only polynomial error: all untouched factors have operator norm at most one. Applying it first to $Y=g(G_N)^2$ gives

$$
\tau_\sigma(\mathcal A)
=2^{-R}\tau_\sigma(g(G_N)^2)+\mathcal E_N,
\tag{18}
$$

where the absolute error has expectation bounded by $C\mathcal P\eta_N(T)$ on the bounded-norm event.

Apply the same recursion to $Y=g(G_N)\mathcal R_Tg(G_N)$. Its toggle defect is controlled by (11) and (14), and its norm is bounded. This yields

$$
\tau_\sigma(\mathcal A\mathcal R_T)
=2^{-R}\tau_\sigma(g(G_N)\mathcal R_Tg(G_N))
+\mathcal E_N',
\tag{19}
$$

with the same error envelope. Positivity gives $\tau_\sigma(g\mathcal R_Tg)\leq\tau_\sigma(\mathcal R_T)$. Thus the discarded scalar mass in (15) retains the factor $2^{-R}$ in (19).

For the retained intensities, $\mathsf C_{j\ell}^\dagger\mathsf C_{j\ell}$ is close to $I+B_{j\ell}=2(I-P_{j\ell})$. Moving the relevant projector through $F$ and the cutoff shows

$$
\sum_{j,\ell}\lambda_\ell
\tau_\sigma\!\left(\mathcal A
\mathsf C_{j\ell}^\dagger\mathsf C_{j\ell}\right)
\leq|\mathcal E_N''|,
\tag{20}
$$

again with the polynomial expectation envelope. The exact identity $P_{j\ell}(I-P_{j\ell})=0$ is the only annihilation step; it incurs no word-pairing factorial.

## Subspace conclusion

Condition (2), Markov's inequality, and (10), (15), (18)–(20) imply, with probability tending to one,

$$
\tau_\sigma(\mathcal A)\geq\frac{a_I}{2}2^{-R},
\qquad
\frac{\tau_\sigma(\mathcal A V_T^{(m)})}
{\tau_\sigma(\mathcal A)}\leq C_{I,m}\theta.
\tag{21}
$$

The operator $\mathcal A$ is supported in the chosen central interval and satisfies $0\leq\mathcal A\leq I$. For the compression of $V_T^{(m)}$ to that interval, positivity and spectral Markov imply that at least half of the $\mathcal A$-weighted trace lies below twice the second threshold in (21). Since $\mathcal A\leq I$, the rank of that low-intensity spectral subspace is at least $(a_I/4)2^{-R}D_N$. Enlarging constants and using $R\leq R_0$ proves (3).

The proof holds jointly with the auxiliary cubic. Because the existence and rank statement in (3) concerns only the original bath and coupling fields, its probability without the auxiliary field is at least as large. The auxiliary construction therefore imposes no new disorder assumption on the theorem.

## Quantitative range

For fixed $\theta>0$, condition (2) holds up to $T=c_{\theta,p,m}\log N$ with a sufficiently small constant depending on the desired threshold. This gives a fixed small endpoint value at a small multiple of logarithmic time. It does not prove a vanishing endpoint at one universal positive multiple of $\log N$ for all thresholds.

For parameters

$$
T=(\log N)^a,\qquad\theta=(\log N)^{-b},
\qquad a+\frac{b}{2p}<1,
$$

one has $R_0=O((\log N)^{a+b/(2p)})=o(\log N)$, $\kappa^{-1}$ is polynomial in $\log N$, and $\eta_N(T)=N^{-1/2+o(1)}$. Thus (2) holds with a polynomial margin, the intensity threshold is $O((\log N)^{-b})$, and the subspace dimension is at least

$$
D_N\exp[-O((\log N)^{a+b/(2p)})]
=D_NN^{-o(1)}.
$$

These are the quantitative inputs for the separate positive energy-filter and full-Hamiltonian quasimode construction. The present argument stops at the time-averaged realized coupling and its central low-intensity subspace.

## Fundamental bilinear and the original central band

The same bounded-product argument applies directly to the original bilinear observable, without an independent cubic coupling. Set

$$
A=i\gamma_1\gamma_2,\qquad
X_a(t)=e^{it\sqrt N H_N}\gamma_ae^{-it\sqrt N H_N},
\qquad
\mathsf C_\pm(t)=\frac{X_1(t)\pm iX_2(t)}{\sqrt2}.
$$

At equal times the Majorana relations are exact, so

$$
\mathsf C_\pm(t)^\dagger\mathsf C_\pm(t)
=I\pm A(t).
\tag{22}
$$

Use the two fundamental colors $X_1,X_2$ and the auxiliary involution $\gamma_3$. The finite-size CAR estimate is now equation (16) of [two-root-factorization.md](two-root-factorization.md), and the time-kernel covariance is $c_N$, with spectral variance $16$, instead of $c_N^3$. All other required inputs hold directly: the fields have operator norm one, their energy commutators have annealed Hilbert–Schmidt norm $4/\sqrt N$, their fixed spectral moments are uniformly bounded, and the initial sector trace of either intensity in (22) is exactly one. Independence of the colors is not an additional hypothesis of the bounded-product argument once these interfaces hold.

Therefore, for every deterministic $t_N=o(\log N)$, both positive averages of (22) have a Rayleigh quotient tending to zero on a fixed interior central-energy interval, with probability tending to one. A forward time interval $[0,t_N]$ is unitarily conjugate to the symmetric interval $[-t_N/2,t_N/2]$ used above; this conjugation commutes with every spectral projection of $H_N$.

Writing

$$
\overline A_{T_N}=\frac1{T_N}\int_0^{T_N}
e^{isH_N}Ae^{-isH_N}\,ds,
\qquad T_N=\sqrt N\,t_N,
\qquad \Pi=\mathbf1_{[-1,1]}(H_N)\big|_{P_N=+1},
$$

we obtain

$$
\boxed{
\lambda_{\max}(\Pi\overline A_{T_N}\Pi)\xrightarrow{\Pr}1,
\qquad
\lambda_{\min}(\Pi\overline A_{T_N}\Pi)\xrightarrow{\Pr}-1.
}
\tag{23}
$$

The deterministic upper and lower bounds are $\pm1$, because every time-evolved $A$ is a Hermitian involution. In particular the central-band compression norm tends to one.

The same source now also proves the scalar-to-limit comparison and fixed-degree correlation estimate in its equations (18)–(19). Combining that fixed-degree estimate with the limiting Liouvillian measure's anti-concentration gives, for every prescribed $t_N\to\infty$ with $t_N=o(\log N)$,

$$
\boxed{
\mathbb E\tau_+(\overline A_{T_N}^{2})
=O(t_N^{-1/2}),
\qquad
\|\Pi\overline A_{T_N}\Pi\|\xrightarrow{\Pr}1.
}
\tag{24}
$$

Indeed the integrated finite-size correlation error is $N^{-1/2+o(1)}$, negligible compared with $t_N^{-1/2}$. Thus a vanishing positive normalized trace moment coexists with a maximal coherent norm endpoint throughout every prescribed sublogarithmic physical-time sequence. Equation (24) concerns the actual original bilinear time average and its exact central spectral projection, while (1)–(21) concern the independently sampled cubic intensity used in the cavity/quasimode construction. Neither assertion is an exact-eigenstate thermalization statement.
