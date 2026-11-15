# A two-resolvent comparison that retains the phase atom

Status: complete proposed conditional Gaussian loop identity, positive finite-resolution formulation, and concentration estimate, not independently reviewed. The comparison retains both endpoint energies and the exact phase-rigidity atom. A row-specific identity keeps an explicit projector-derivative correction that cancels only after summing over eigenstates. A smooth central-band operator norm controls the worst exact rigidity and concentrates conditionally without a Hilbert-space-dimension factor. Its conditional mean, or an equivalent positive operator lower bound, remains unproved.

The [entry](../ENTRY.md) was reread in full. This continues [convex phase transport](convex-phase-transport.md) beyond its gap-squared weighting, using the actual independent breaking covariance throughout. No microscopic gap estimate or squared-gap integrability is assumed.

## The conditional matrix loop

Work in the selected positive-parity sector at physical normalization $K=\sqrt N H_N$. For a fixed coordinate Majorana, the real structure $\mathsf T=\gamma_aC$ gives

$$
K=A+V,\qquad K'=A-V=K^{\mathsf T},
\qquad V=\sum_\alpha g_\alpha X_\alpha,
\qquad \Phi(B)=\sum_\alpha X_\alpha B X_\alpha,
\tag{1}
$$

in a fixed $\mathsf T$-real basis. Here $A$ is real symmetric, $X_\alpha$ are imaginary antisymmetric Hermitian incident-quartic matrices, $g_\alpha$ are independent standard Gaussians independent of $A$, and $\Phi(I)=4I$.

For nonreal $z,w$, put

$$
G=(K-z)^{-1},\qquad F=(K'-w)^{-1}.
$$

The resolvent identity and Gaussian differentiation are

$$
(z-w)GF=G-F+2GVF,
$$

$$
\partial_\alpha G=-GX_\alpha G,
\qquad \partial_\alpha F=FX_\alpha F.
$$

Thus, conditionally on the entire real cavity $A$,

$$
\boxed{
(z-w)\mathbb E_g(GF)
=\mathbb E_g(G-F)
+2\mathbb E_g\bigl[G\Phi(F-G)F\bigr].
}
\tag{2}
$$

This is a matrix identity. All resolvents in the nonlinear term use the same realized coefficients. The covariance is the actual $4\Sigma_{\rm odd}$ channel, not a scalar or independent-entry replacement.

## Positive finite-resolution row mass

Let $K\psi_j=\lambda_j\psi_j$ and set

$$
p_{jk}=|\langle\psi_j,\mathsf T\psi_k\rangle|^2,
\qquad f_j=p_{jj}.
$$

The symmetric matrix $p$ is doubly stochastic. Define

$$
\mathcal R_j(\kappa)
=\sum_kp_{jk}\frac{\kappa^2}{(\lambda_j-\lambda_k)^2+\kappa^2},
\qquad\kappa>0.
\tag{3}
$$

Then $f_j\le\mathcal R_j(\kappa)\le1$ and, at fixed size on the simple-spectrum event, $\mathcal R_j(\kappa)\to f_j$ as $\kappa\downarrow0$. Unlike the convex transport measure, this statistic does not multiply the diagonal atom by a vanishing gap.

There is a positive operator formulation containing every row simultaneously. For $z=x+i\eta$, write

$$
Y_x=\operatorname{Im}(K-x-i\eta)^{-1},
\qquad Y'_x=\operatorname{Im}(K'-x-i\eta)^{-1}=Y_x^{\mathsf T},
$$

and put

$$
\boxed{
\mathcal D_\eta=\frac\eta\pi\int_{\mathbb R}(Y_x-Y'_x)^2\,dx\ge0.
}
\tag{4}
$$

The elementary Lorentzian convolution gives

$$
\boxed{
\langle\psi_j,\mathcal D_\eta\psi_j\rangle
=1-\mathcal R_j(2\eta).
}
\tag{5}
$$

For clarity, $\frac\eta\pi\int Y_x^2dx=I/2$, and

$$
\int_{\mathbb R}
\frac{\eta}{(x-u)^2+\eta^2}
\frac{\eta}{(x-v)^2+\eta^2}\,dx
=\frac{2\pi\eta}{(u-v)^2+4\eta^2}.
$$

These formulas prove (5) directly, including the nonzero-frequency part of the row.

An equivalent echo average is

$$
\mathcal A_\kappa
=\frac\kappa2\int_{\mathbb R}e^{-\kappa|t|}
e^{itK}e^{-itK'}\,dt
=\sum_{j,k}\frac{\kappa^2}{(\lambda_j-\lambda_k)^2+\kappa^2}P_jP'_k,
\tag{6}
$$

where $P'_k=\mathsf TP_k\mathsf T^{-1}$. It has operator norm at most one, and

$$
\mathcal D_\eta
=I-\frac12(\mathcal A_{2\eta}+\mathcal A_{2\eta}^\dagger),
\qquad0\le\mathcal D_\eta\le2I.
\tag{7}
$$

In particular, a lower bound $\Pi\mathcal D_\eta\Pi\ge(1-\epsilon)\Pi$ on the exact central spectral projection would imply $f_j\le\epsilon$ for every central exact eigenstate. No limit below microscopic gaps is required for that implication. This operator lower bound is not established here.

## A conditional concentration bound for the worst-state criterion

Choose a fixed $b\in C_c^\infty(\mathbb R)$, $0\le b\le1$, equal to one on $[-1,1]$, and define

$$
B_N=b(K/\sqrt N),
\qquad
Z_{\eta,b}
=\left\|B_N(I-\mathcal D_\eta)B_N\right\|.
\tag{8}
$$

For every sample with a simple selected spectrum,

$$
\boxed{
\max_{|\lambda_j|\le\sqrt N}f_j
\le\max_{|\lambda_j|\le\sqrt N}\mathcal R_j(2\eta)
\le Z_{\eta,b}\le1.
}
\tag{9}
$$

An empty maximum may be omitted. This criterion uses a smooth band cutoff, so it has no spectral-projector differentiation or selector-boundary cost.

The sharp cubic coefficient bound gives, for two incident coefficient vectors with the same cavity,

$$
\|V(g)-V(\widetilde g)\|\le\frac C N|g-\widetilde g|.
$$

Duhamel's formula in (6) gives

$$
\|\mathcal A_\kappa(g)-\mathcal A_\kappa(\widetilde g)\|
\le\frac2\kappa\|V(g)-V(\widetilde g)\|.
$$

Also $b$ is operator Lipschitz by its integrable Fourier first moment, so

$$
\|B_N(g)-B_N(\widetilde g)\|
\le\frac{C_b}{N^{3/2}}|g-\widetilde g|.
$$

Consequently, for $0<\eta\le1$,

$$
\operatorname{Lip}_g Z_{\eta,b}\le\frac{C_b}{N\eta}.
$$

Gaussian concentration therefore proves the dimension-free conditional tail

$$
\boxed{
\Pr_g\left[
|Z_{\eta,b}-\mathbb E_g(Z_{\eta,b}\mid A)|>u\mid A
\right]
\le2e^{-c_bN^2\eta^2u^2}.
}
\tag{10}
$$

Combining (9)–(10) gives the explicit worst-state reduction

$$
\boxed{
\Pr\left[\max_{|\lambda_j|\le\sqrt N}f_j>\epsilon\right]
\le\Pr_A\left[\mathbb E_g(Z_{\eta,b}\mid A)>\epsilon/2\right]
+2e^{-c_bN^2\eta^2\epsilon^2}.
}
\tag{11}
$$

There is no factor $D$ from an eigenstate union. The unresolved object is the conditional mean of an operator norm in (11), not the norm of a mean operator. The positive trace identities below do not interchange those two quantities. No estimate forcing that conditional mean to zero is claimed.

## An averaged loop that resolves the exact atom

In (2), take $z=x+i\eta$ and $w=\overline z$. Then $F=\overline G$ in the fixed real basis. The samplewise quantity

$$
\mathcal T_\eta
=\frac\eta{\pi D}\int_{\mathbb R}\operatorname{Tr}(G\overline G)\,dx
=\frac1D\sum_{j,k}p_{jk}
\frac{4\eta^2}{(\lambda_j-\lambda_k)^2+4\eta^2}
\tag{12}
$$

is real and lies in $[0,1]$. The imaginary parts of the pairwise integrated kernel cancel because $p_{jk}=p_{kj}$. Moreover

$$
\tau\mathcal D_\eta=1-\mathcal T_\eta,
\qquad
\lim_{\eta\downarrow0}\mathcal T_\eta=\frac1D\sum_jf_j.
$$

Integrating the trace of (2) gives the exact conditional balance

$$
\boxed{
\mathbb E_g\tau\mathcal D_\eta
=-\frac1{\pi D}\operatorname{Im}\mathbb E_g
\int_{\mathbb R}
\operatorname{Tr}\bigl[G\Phi(\overline G-G)\overline G\bigr]\,dx.
}
\tag{13}
$$

The left side is manifestly positive by (4). The covariance expression on the right retains a correlated signed resolvent; positivity is not a license to replace it by a scalar channel. At every fixed $\eta>0$, the resolvents and the energy integral are integrable by their standard bounds. No unregularized squared-gap expectation is involved.

## The additional term for an exact eigenstate row

Let $P_j=|\psi_j\rangle\langle\psi_j|$ and

$$
R_j=\sum_{k\ne j}\frac{P_k}{\lambda_j-\lambda_k},
\qquad g_j(z)=(\lambda_j-z)^{-1}.
$$

On the simple locus,

$$
\partial_\alpha P_j=R_jX_\alpha P_j+P_jX_\alpha R_j.
$$

Applying Gaussian integration by parts to $\operatorname{Tr}(P_jGVF)$ therefore creates the exact correction

$$
\boxed{
\mathcal C_j(z,w)
=g_j(z)\operatorname{Tr}[R_j\Phi(P_j)F]
+\operatorname{Tr}[P_j\Phi(R_jG)F].
}
\tag{14}
$$

The row counterpart of (2) is

$$
\begin{aligned}
(z-w)\mathbb E_g\operatorname{Tr}(P_jGF)
={}&\mathbb E_g\operatorname{Tr}(P_j(G-F))\\
&+2\mathbb E_g\operatorname{Tr}[P_jG\Phi(F-G)F]
+2\mathbb E_g^{\circ}\mathcal C_j(z,w).
\end{aligned}
\tag{15}
$$

The circle denotes the cutoff interpretation specified next; it is not an assumption of separate absolute inverse-gap integrability. Crucially,

$$
\boxed{\sum_j\mathcal C_j(z,w)=0}
\tag{16}
$$

samplewise. This follows immediately by summing $\partial_\alpha P_j=0$ in the original differentiated expression. It also follows by interchanging the two spectral labels in the displayed formula. Thus taking a full trace removes precisely a correction that remains for each individual phase atom.

### Removing only a justified boundary

For almost every cavity, the degeneracy set in the incident coefficient variables has codimension at least two by slicing [the global degeneracy result](global-degeneracy-curvature.md). Apply the [Gaussian degeneracy cutoff construction](ou-degeneracy-cutoff.md) on that slice. It supplies smooth $0\le\chi_\ell\le1$, supported away from degeneracy, tending to one with $\|\nabla\chi_\ell\|_{L^2(\gamma_m)}\to0$.

With this cutoff, Gaussian integration by parts is classical and adds the boundary

$$
2\mathbb E_g\sum_\alpha
(\partial_\alpha\chi_\ell)
\operatorname{Tr}(P_jGX_\alpha F).
$$

The deterministic cubic transition bound gives

$$
\sum_\alpha|\operatorname{Tr}(P_jGX_\alpha F)|^2
\le\frac{C}{N^2|\operatorname{Im}z|^2|\operatorname{Im}w|^2}.
$$

Hence this boundary vanishes. All terms in (15) except $\mathcal C_j$ are bounded resolvent expressions. Define $\mathbb E_g^{\circ}\mathcal C_j$ as the resulting limit of $\mathbb E_g[\chi_\ell\mathcal C_j]$; the identity makes the limit independent of the cutoff sequence. No separate bound for the two inverse-gap pieces in (14) is inferred.

The same procedure permits energy integration at $w=\overline z$. The boundary is bounded by $C/(N\eta)$ times $\|\nabla\chi_\ell\|_2$, using Cauchy–Schwarz in $x$ and $\int|g_j(x+i\eta)|^2dx=\pi/\eta$. Taking the real part of the integrated row loop gives

$$
\boxed{
1-\mathbb E_g\mathcal R_j(2\eta)
=-\frac1\pi\operatorname{Im}\lim_{\ell\to\infty}
\mathbb E_g\int_{\mathbb R}\chi_\ell
\left(
\operatorname{Tr}[P_jG\Phi(\overline G-G)\overline G]
+\mathcal C_j(z,\overline z)
\right)dx.
}
\tag{17}
$$

The real-part operation matters: the integrated resolvent kernel in a single row generally has an imaginary part. Only the full trace cancels that part by pair symmetry. The left side of (17) is nonnegative and retains $f_j$; the right side retains the correlated selector response. Its uniform control is open.

## An exact coefficient coercivity, with its kernel retained

There is a useful positive coefficient identity for a possible operator-level continuation. On Hilbert–Schmidt matrix space define

$$
\mathscr L(X)=KX-XK^{\mathsf T}
=[A,X]+\{V,X\},
\qquad \mathcal A_\alpha(X)=\{X_\alpha,X\}.
$$

Then $\mathcal A_\kappa$ in (6) is exactly

$$
\mathcal A_\kappa
=\frac{\kappa^2}{\mathscr L^2+\kappa^2}I,
$$

and the coefficient covariance obeys

$$
\sum_\alpha\mathcal A_\alpha^2
=8I_{m HS}+2\Phi
=8(I_{m HS}+\Sigma_{\rm odd}).
$$

For $L=N-1\ge9$, the even bath Clifford grades diagonalize this channel. Its multiplier at even grade $s$ is

$$
\lambda_s=
\frac{(L-2s)^3-(3L-2)(L-2s)}{L(L-1)(L-2)}.
$$

Its minimum is $-1+6/L$, attained at $s=L-1$. One direct verification sets $t=L-s$, an odd positive integer, and writes

$$
\frac{1+\lambda_s}{2}\binom L3
=t\binom{L-t}{2}+\binom t3.
$$

Subtracting $\binom{L-1}{2}$ factors as

$$
\frac{t-1}{6}
\left[4t^2+(4-6L)t+3L^2-9L+6\right]\ge0
$$

for $L\ge9$. Therefore

$$
\boxed{
\frac{48}{N-1}I_{m HS}
\le\sum_\alpha\mathcal A_\alpha^2
\le16I_{m HS}.
}
\tag{18}
$$

This is a bound on the Gaussian coefficient covariance, not on $\mathscr L^2$. In fact transposition anticommutes with $\mathscr L$, mapping symmetric matrices to antisymmetric ones. Their dimensions differ by $D$, and the simple-spectrum $\mathscr L$ has exactly $D$ zero modes, spanned by $\psi_j\psi_j^{\mathsf T}$. The phase rigidity measures the source $I$ overlap with these protected modes. Thus (18) cannot be substituted for a realized spectral gap or used to discard the atom that (3) retains.

## Remaining comparison

The new finite-resolution statistics retain the phase atom, and (9)–(11) supply an explicit worst-state target with conditional concentration. The two-resolvent loop gives its exact actual-covariance structure. Equation (16) explains why the simpler averaged identity closes while an individual exact eigenstate keeps the selector correction.

The unproved step is a lower bound for the positive operator (4), or control of the conditional operator-norm mean in (11), or a rowwise estimate in (17) with the full correction retained. The coefficient coercivity and the already small averaged phase mass do not provide these. No vanishing maximum rigidity or strong subsystem ETH conclusion is claimed.
