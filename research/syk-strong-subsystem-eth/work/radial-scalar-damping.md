# Radial averaging of scalar Schur damping

Status: at a fixed nonzero original-energy center, radial Gaussian averaging gives a quantitative upper tail for the minimum damping in a recompressed logarithmic source window. The argument preserves the angular correlations by selecting one source eigenvector before revealing the radius. It improves the exponential-tail obstruction when the damping resolution is below $L^{-3/2}$. It does not prove positive damping, does not treat the zero-energy center, and does not exclude every narrow logarithmic window. The new derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Inputs are [complementary exponential transfer](complementary-exponential-transfer.md), the [radial Gaussian density](radial-channel-spectral-average.md), and the supplied mesoscopic local law.

## Window and damping coefficient

Fix $0<e_*\le |e_0|\le E_*<\infty$, let $a=e_0\sqrt L$, and choose

$$
b=A\log L,\qquad w=4b,
$$

where $A>0$ is fixed. Use either channel $\Phi_r=\Sigma_3^r$, $r=1,2$, and its recompressed source window

$$
Q_{a,w}=\mathbf1_{\{|K_{\rm source}-a|\le w\}},
\qquad K=\sqrt L G.
$$

Let $S_{Q_{a,w}}(a+i\eta)$ be the actual self-energy after restricting the Stinespring root to this window, as defined in [poisson-source-localization.md](poisson-source-localization.md). Define

$$
\Gamma_L(a,\eta,w)
=\lambda_{\min}\!\left(
\operatorname{Im}S_{Q_{a,w}}(a+i\eta)
\big|_{\operatorname{Ran}Q_{a,w}}\right),
$$

and set $\Gamma_L=0$ if the source window is empty. Thus $\operatorname{Im}S_{Q_{a,w}}\ge gQ_{a,w}$ is equivalent to $\Gamma_L\ge g$ on a nonempty window.

There are constants $C,c>0$ and a deterministic $\varepsilon_L\to0$ such that, for every $0<\eta\le1$ and $g>0$,

$$
\boxed{\quad
\Pr\{\Gamma_L(a,\eta,4b)\ge g\}
\le\varepsilon_L+
\frac Cg\left(\frac{\eta}{b^2}
+\frac{\sqrt{\binom L4}}{|a|}e^{-cb}\right).
\quad}
\tag{1}
$$

An exponentially small radial-core failure is absorbed into $\varepsilon_L$. Constants are uniform for $e_*\le|e_0|\le E_*$, and a finite union permits both channels. The assertion is for each fixed deterministic center; no supremum over centers is taken.

Since $\sqrt{\binom L4}/|a|=O(L^{3/2})$, the exponential-tail term in (1) has a polynomial prefactor rather than the $\eta^{-1}$ prefactor in the previous pointwise estimate.

## Damping survives further Schur elimination

The following deterministic fact permits a one-dimensional test without replacing the window self-energy by a compression of a different self-energy.

Suppose a root resolvent is $F=(T-i\mathcal D)^{-1}$ with $T=T^\dagger$ and $\mathcal D\ge(\eta+g)I$. Compress $F$ to any nonzero subspace $P$. The inverse compressed resolvent has imaginary part at most $-(\eta+g)I_P$.

Indeed, write $Z=T-i\mathcal D$ in $P\oplus(I-P)$ blocks. Its lower-right block is invertible by strict dissipativity. For $x\in\operatorname{Ran}P$, choose $y=-Z_{22}^{-1}Z_{21}x$. The Schur complement $Z_{\rm eff}=(PFP)^{-1}$ then obeys

$$
\langle x,Z_{\rm eff}x\rangle
=\left\langle
\begin{pmatrix}x\\y\end{pmatrix},
Z\begin{pmatrix}x\\y\end{pmatrix}
\right\rangle.
$$

Taking imaginary parts gives the claim. In particular, if $\operatorname{Im}S_Q\ge gQ$, then for every unit $v\in\operatorname{Ran}Q$, the scalar-line Schur self-energy satisfies

$$
\boxed{\qquad \operatorname{Im}s_v(a+i\eta)\ge g.\qquad}
\tag{2}
$$

The scalar line is recompressed independently: its resolvent is exactly $\langle v,\Phi_r((K-z)^{-1})v\rangle$. Equation (2) is not an assertion that $s_v=\langle v,S_Qv\rangle$.

## Select the line from angular disorder

Let $M=\binom L4$ and write the Gaussian coefficients as

$$
g=\sqrt M\,s\theta,\qquad
s=|g|/\sqrt M,\qquad G=sG_\theta,\qquad K=sK_\theta.
$$

The angle $\theta$ and positive radius $s$ are independent. On an angular event of probability $1-\varepsilon_L$, choose a unit eigenvector $v=v(\theta)$ of $K_\theta$ with eigenvalue

$$
\epsilon_v\in[a+b,a+2b].
\tag{3}
$$

The event also supplies the uniform complementary exponential bound for the rank-one Stinespring root defined by $v$.

Here is why this is an angular event of probability tending to one. The Gaussian local law, using the dyadic no-hole argument recorded in [complementary-exponential-transfer.md](complementary-exponential-transfer.md), locates an eigenvalue in the smaller physical interval $[a+5b/4,a+7b/4]$. On $|s-1|\le L^{-3/2}$, whose complement has probability $Ce^{-cL}$, division by $s$ shifts this central physical energy by $O(L^{-1})$, so (3) follows for $K_\theta$. The Gaussian analytic-intertwiner event similarly transfers to $K_\theta$ after enlarging constants and decreasing its fixed analytic radius: $s$ stays between $1/2$ and $2$. Since the defining properties concern only $\theta$, the resulting angular failure probability tends to zero. A deterministic measurable eigenvector-selection rule may be used within degeneracies.

Condition on this angular event. For the rank-one root, let $D_\theta$ and $W_\theta$ be its complementary operator and coupling. Its root energy is $a_0=\lambda_4^r\epsilon_v$. Define the positive scalar measure

$$
\nu_\theta(dx)=
\langle W_\theta v,E_{D_\theta}(dx)W_\theta v\rangle.
$$

The established complementary theorem gives, with constants independent of the selected vector,

$$
\nu_\theta(\mathbb R)\le C,\qquad
\nu_\theta\{|x-a_0|>u\}\le Ce^{-cu}.
\tag{4}
$$

The line and its Stinespring range are fixed once $\theta$ is fixed. Thus revealing $s$ scales its entire block decomposition exactly:

$$
D_s=sD_\theta,\qquad W_s=sW_\theta,\qquad
s_v(z)=\int_{\mathbb R}\frac{s^2}{sx-z}\,\nu_\theta(dx).
\tag{5}
$$

No independent angular coupling is introduced.

## Radius core and spectral averaging

Put

$$
h_L=\frac{b}{32(1+|a|+b)},\qquad
\mathcal C_L=\{|s-1|\le h_L\}.
$$

On this core, the source vector from (3) remains inside the actual window $Q_{a,4b}$, because $|s\epsilon_v-a|<3b$. A chi-square Chernoff estimate gives

$$
\Pr_s(\mathcal C_L^c)\le2e^{-cMh_L^2}
\le2e^{-cL^3b^2}.
\tag{6}
$$

Also $|a_0-\epsilon_v|=O(L^{-1/2})$. For large $L$, if $|x-a_0|\le b/4$ and $s\in\mathcal C_L$, then $|sx-a|\ge b/2$. The contribution of this inner spectral region to $\operatorname{Im}s_v$ is therefore at most $C\eta/b^2$.

For the remaining spectral region, average the scalar Poisson kernel over the independent radius. The density $p_M(s)$ satisfies $\sup_{1/2\le s\le2}p_M(s)\le C\sqrt M$, from the log-radius density in [radial-channel-spectral-average.md](radial-channel-spectral-average.md). Uniformly for every real $x$,

$$
\int_{\mathcal C_L}
\frac{s^2\eta}{(sx-a)^2+\eta^2}\,p_M(s)\,ds
\le C\frac{\sqrt M}{|a|}.
\tag{7}
$$

If $|x|\ge|a|/4$, substitute $y=sx-a$ and integrate the Poisson kernel, whose integral is $\pi$. If $|x|<|a|/4$, then $|sx-a|\ge|a|/2$ throughout the core, giving the stronger bound $C\eta/a^2$. This proves (7) for both signs of $a$.

Using (4) on the outer spectral region now gives the actual conditional expectation estimate

$$
\boxed{\quad
\mathbb E_s\!\left[
\mathbf1_{\mathcal C_L}\operatorname{Im}s_v(a+i\eta)
\mid\theta\right]
\le C\frac{\eta}{b^2}
+C\frac{\sqrt M}{|a|}e^{-cb}.
\quad}
\tag{8}
$$

On the core, the event $\Gamma_L\ge g$ implies $\operatorname{Im}s_v\ge g$ by (2). Conditional Markov inequality, (6), and the angular good event therefore prove (1). The adaptive source supremum is not interchanged with a radial expectation: one angularly selected line supplies a necessary test for the uniform damping event.

## Quantitative consequence and limit

At $\eta=L^{-\beta}$ and $b=A\log L$, (1) implies for every fixed $\epsilon>0$,

$$
\Pr\{\Gamma_L\ge\epsilon\eta\}
\le\varepsilon_L+
\frac C{\epsilon(\log L)^2}
+\frac C\epsilon L^{\beta+3/2-cA}.
\tag{9}
$$

Thus if $cA>\beta+3/2$, then $\Gamma_L/\eta\to0$ in probability at this fixed nonzero original-energy center. In terms of the retained exponential tail itself, the required condition is

$$
e^{-cb}=o(\eta L^{-3/2}).
$$

The preceding deterministic bound required $e^{-cb}=o(\eta^2)$ to reach the same conclusion. Radial averaging improves that threshold when $\eta=L^{-\beta}$ with $\beta>3/2$, at the cost of a probability statement and exclusion of the zero-energy center.

Equation (1) also gives upper bounds for other proposed polynomial damping strengths $g$. It does not rule out every gain $g\gg\eta$ in every logarithmic window: narrower windows can remain outside the displayed regime. The separate [channel-atom bound](channel-atom-damping-obstruction.md) applies at adaptive target spectral centers, including zero when it is an eigenvalue, and imposes the atom-scale ceiling $g\le C\eta L^3$ without a width threshold proportional to $\log L$. The radius does not decorrelate the angular bath and coupling, and no positive lower damping estimate has been obtained.
