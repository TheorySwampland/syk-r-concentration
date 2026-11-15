# Local state stability does not bound selector motion

Status: the actual iid ensemble exhibits a quantitative separation between local reduced-state motion and full eigenprojector motion at the proved vanishing coefficient-noise scale. For the hard bad-state selector, its noise budget splits into threshold switching and rotation while both endpoints remain bad. Local or threshold stability controls only the former. This rules out a specific proposed route to an upper selector budget; it does not exclude a genuinely badness-dependent drift comparison or settle strong ETH. The derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. The inputs are the [fixed-index subsystem bound](literature-route.md) and the actual [two-time spectral-selector theorem](two-time-spectral-selector.md). No new diagonalization or repeated diagnostic is used.

## A uniform upper bound on fixed-index local motion

Fix a deterministic ordered eigenvalue index $j=j_N$ in positive parity and a fixed subsystem of $m$ modes. Let

$$
P_j(J)=|\psi_j(J)\rangle\langle\psi_j(J)|,
\qquad
\rho_j(J)=\operatorname{Tr}_{m+1,\ldots,n}P_j(J),
\qquad d=2^m.
$$

The established weak estimate is

$$
\mathbb E\|\rho_j(J)-I_d/d\|_1^2\le K_m(N),
\qquad
K_m(N)=\sum_{r=1}^m\frac{\binom{2m}{2r}}{N-2r+1}=O_m(N^{-1}).
$$

For the stationary coefficient OU pair $(J,J_s)$, the triangle inequality and stationarity give the genuine upper estimate

$$
\boxed{
\mathbb E\|\rho_j(J_s)-\rho_j(J)\|_1^2
\le4K_m(N)=O_m(N^{-1}),
\qquad s\ge0.
}
\tag{1}
$$

Its constant is independent of the noise time, including noise times depending on $N$. This does not require matching the two eigenvectors by overlap; the same deterministic ordered index is used at both endpoints.

The exponential fixed-index tail gives a corresponding probability bound. If $K_m^*=2^{2m-1}-1$ and $d_{N,m}=N-2m+1$, then

$$
\Pr[\|\rho_j(J_s)-\rho_j(J)\|_1>u]
\le4K_m^*\exp\left[-\frac{d_{N,m}u^2}{8K_m^*}\right].
\tag{2}
$$

Each endpoint is within $u/2$ of the thermal state except with the displayed union-bound probability. Equations (1)–(2) concern deterministic indices, not an index selected because its local defect is large.

## Simultaneous global decorrelation in the actual central band

The two-time theorem gives a deterministic rate

$$
a_N=\left(\frac{\log2}{6}+o(1)\right)\frac N{\log N}
$$

such that, throughout its stated coefficient-time interval,

$$
\mathbb E\operatorname{Tr}(P_j(J)P_j(J_s))
\le e^{-a_Ns}+2e^{-c\binom N4}.
$$

For rank-one projectors, the exact identities are

$$
D\|P-Q\|_{2,\tau}^2=2(1-\operatorname{Tr}PQ),
\qquad
\|P-Q\|_1^2=4(1-\operatorname{Tr}PQ).
$$

Choose any $s_N\to0$ with $s_N\gg\log N/N$, for example $s_N=(\log N)^2/N$. Combining these identities with (1) proves

$$
\boxed{
\begin{aligned}
\mathbb E\|\rho_j(J_{s_N})-\rho_j(J)\|_1^2&=O_m(N^{-1}),\\
D\,\mathbb E\|P_j(J_{s_N})-P_j(J)\|_{2,\tau}^2&\longrightarrow2,\\
\mathbb E\|P_j(J_{s_N})-P_j(J)\|_1^2&\longrightarrow4.
\end{aligned}
}
\tag{3}
$$

This can be placed inside the actual target band. Take a deterministic median index, for example $j_N=D/2$. The supplied Gaussian global law gives $E_{j_N}(J)\to0$ in probability. Stationarity gives the same conclusion at $J_{s_N}$, so both exact states lie in $[-1,1]$ with probability tending to one. Conditioning (3) on that event preserves its two global limits and the $O_m(N^{-1})$ local upper bound.

Thus this is not an unrelated matrix example or an integrable control model: it is a simultaneous local/global separation for central eigenstates of the original iid quartic ensemble.

One concrete consequence is that no estimate of the form

$$
D\,\mathbb E\|P_j(J_{s_N})-P_j(J)\|_{2,\tau}^2
\le C_{N,m}\,
\mathbb E\|\rho_j(J_{s_N})-\rho_j(J)\|_1^2+o(1)
\tag{4}
$$

can hold uniformly for exact spectral projectors if $C_{N,m}=o(N)$. Its left side tends to two, while the right side tends to zero by (1). This rules out an amplitude-independent reverse control by reduced-state motion. It does not rule out an estimate which uses badness in an essential additional way.

## The hard selector has two separate costs

Now let $W(J)=b(J)P(J)$ be the original bad-state selector from the two-time record. Here $b\in\{0,1\}$ includes the nonempty-band, defect-threshold, and coefficient-norm conditions. On $b=1$, $P$ is the selected rank-one bad eigenprojector; extend it arbitrarily and measurably when $b=0$. Put

$$
\overline b=\mathbb E b,
\qquad
o_s=\operatorname{Tr}(P(J)P(J_s))\in[0,1].
$$

There is the exact positive decomposition

$$
\boxed{
D\,\mathbb E\|W(J_s)-W(J)\|_{2,\tau}^2
=\Pr[b(J_s)\ne b(J)]
+2\mathbb E[b(J)b(J_s)(1-o_s)].
}
\tag{5}
$$

The first term counts threshold/band/norm switching. The second is eigenprojector rotation while the bad event holds at both endpoints. Neither term can cancel the other.

The two-time selector theorem bounds only the overlap part of that second term:

$$
\mathbb E[b(J)b(J_s)o_s]\le e^{-a_Ns}\overline b.
$$

If the threshold indicator is noise stable in the precise sense

$$
\Pr[b(J_s)\ne b(J)]\le\delta\overline b,
$$

then stationarity implies $\mathbb E[b(J)b(J_s)]\ge(1-\delta/2)\overline b$. Hence

$$
\boxed{
2\mathbb E[b(J)b(J_s)(1-o_s)]
\ge2\bigl(1-\delta/2-e^{-a_Ns}\bigr)\overline b.
}
\tag{6}
$$

At the decorrelation scale, making the threshold switch rarely does not make the selector budget small: it leaves a rotation contribution of order the bad-event probability. This remains true even if the threshold-switching term is zero.

Reduced-state motion controls the switching term in one direction, but does not address the other term. Indeed

$$
\Pr[b(J_s)\ne b(J)]
\le\mathbb E\left\|
\operatorname{Tr}_{m+1,\ldots,n}(W(J_s)-W(J))
\right\|_1^2,
\tag{7}
$$

because the trace of the reduced selector is $b$. The actual iid example (3), where $b\equiv1$, shows quantitatively how large global rotation can coexist with a small right side in (7).

## Implication for an upper-bound strategy

The positive smoothed-Dirichlet budget of the bad selector remains an exact criterion for strong subsystem ETH. However, a proof cannot upper-bound it merely by local reduced-state motion or by the probability that the defect threshold changes. Equations (3) and (5)–(6) isolate the missing contribution: the environment can carry large exact-eigenstate rotation while the relevant local data remain almost unchanged.

An actual upper estimate still needs a badness-dependent bound on the persistent-bad rotation term, or a direct quantitative drift bound on the scalar diagonal moments. The first route must use more than locality or selector stability alone; the second does not need to control the physically irrelevant global motion of every thermal eigenstate. No such amplitude estimate is established here.
