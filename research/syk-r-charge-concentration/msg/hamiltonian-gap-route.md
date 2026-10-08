# The exterior Hamiltonian and the limit of scalar concentration

Date: 2026-10-06. Author: Lacia. Status: analytic route audit with proved structural and probabilistic statements, prepared for independent review. The parent requested a uniform Hamiltonian investigation after the separately accepted nonic dimension-43 assembly, with no further numerical probe. All earlier sources and certificates remain unchanged. The Markdown style skill is applied.

## Result and scope

The Hamiltonian retains useful positivity, but scalar-mean concentration cannot supply a vanishing relative error, even at filling fractions outside the desired cohomology window. For every fixed odd $q\ge3$ and every $p/N\to\alpha\in(0,1)$, the actual Gaussian exterior Hamiltonian satisfies

$$
\mathbb E\frac{\operatorname{Tr}\!\left[(H_p-\mu_pI)^2\right]}{\binom Np\,\mu_p^2}=O_q(N^{-1}),
$$

while, for an explicit $c_q(\alpha)>0$,

$$
\Pr\!\left(\frac{\|H_p-\mu_pI\|}{\mu_p}\ge\frac{c_q(\alpha)}4\right)\longrightarrow1.
$$

The same failure holds after centering at the sample trace or normalizing the coefficient norm. The proof selects a harmonic state of an independent coefficient core and controls its energy under the remaining actual coefficients. It needs no RC assumption and no statement locating that core cohomology.

A separate deterministic obstruction rules out an exactly charge-scalar Hamiltonian: if $N>q$ and $H_p$ is scalar for every $p$, then $C=0$. Finally, an explicit finite criterion gives quantitative gaps for dense sign forms while preserving all shared coefficients. Its guaranteed sublinear filling regime is weaker, as a generic vanishing theorem, than the elementary disjoint-volume construction. None of these statements proves the full fixed RC conjecture or excludes a constant relative lower-gap estimate outside the window.

## Archive and primary-source boundary

The archive already contains the [universal supersymmetry limitation](bgg-global-structure.md): positivity and the supersymmetry algebra allow special forms with cohomology far outside the central window. The [exact row complex](row-boundary-progress.md) separately identifies a proposed matching contraction with a positive weighted Laplacian whose strict positivity remains the homology problem. Neither source claims a probabilistic operator gap.

The accepted [Cartan calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/algebraic-models.md) controls cubic pure-wedge cohomology through a genuine Casimir identity. The [higher-primitive audit](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-primitive-sources.md) already explains why its extension to higher odd forms is incomplete: an additional Clifford component survives at degree five, and alternating positive normal-ordered terms have not been controlled. The present note does not claim that those identities or the generic positivity interpretation are new.

The one imported probability theorem is the rectangular Gaussian/Rademacher series inequality in [Tropp, *User-Friendly Tail Bounds for Sums of Random Matrices*, Theorem 1.5](https://arxiv.org/pdf/1004.4389). It bounds a matrix series with independent scalar coefficients and fixed rectangular matrix coefficients by its two variance sums. Its hypotheses permit the repeated entries of an exterior flattening. A bounded primary-source search did not identify a theorem giving the needed fixed-$q$, all-$N$ gap for this actual Hamiltonian; that search is not a literature nonexistence claim.

The independently checked [moment contributor source](hamiltonian-moment-contributor.md), SHA-256 `c25e7c20bcbda81abbe5f9a7928afc52ff36a774f213321b38b38c76a70e521b`, supplies the exact moments, the initial core-state argument, normal-ordering convention, dense-sign criterion, and scalar obstruction. The high-probability strengthening of the core argument is proved below in full. Those contributors are separate from a fresh reviewer of this assembled source.

## Actual Hamiltonian

Give $V=\mathbb C^N$ its standard Hermitian inner product and exterior orthonormal basis. Fix odd $q\ge3$ and let

$$
C=\sum_{|I|=q}c_Ie_I,
\qquad Q=C\wedge-,
\qquad H=QQ^\dagger+Q^\dagger Q,
\qquad H_p=H|_{\Lambda^pV}.
$$

The same coefficient vector occurs in $Q$ and $Q^\dagger$. Oddness gives $Q^2=0$. The identity

$$
\langle u,H_pu\rangle=\|Qu\|^2+\|Q^\dagger u\|^2
$$

identifies $\ker H_p$ with actual degree-$p$ cohomology. A positive lower bound on $H_p$ would therefore establish exactness there, including its incoming image when $p\ge q$.

Until the sign-form construction below, take independent circular complex Gaussian coefficients with $\mathbb E|c_I|^2=v>0$. Define

$$
X=\binom pq,\qquad Y=\binom{N-p}{q},\qquad A=X+Y,
\qquad K=\binom Nq,\qquad \mu_p=vA.
$$

Out-of-range binomial coefficients are zero. Statements divided by $\mu_p$ are made only when it is positive, as it is throughout the fixed-filling asymptotic regime.

## Exact mean, variance, and sample trace

Write $L_I=e_I\wedge-$. On $\Lambda^pV$, the sums of the fully occupied and fully empty projectors are

$$
\sum_{|I|=q}L_IL_I^\dagger=XI,
\qquad
\sum_{|I|=q}L_I^\dagger L_I=YI.
$$

Hence

$$
\boxed{\mathbb EH_p=\mu_pI.}
$$

Nilpotence also gives $(QQ^\dagger)(Q^\dagger Q)=(Q^\dagger Q)(QQ^\dagger)=0$. The two Gaussian Wick pairings therefore yield

$$
\begin{aligned}
\mathbb E(QQ^\dagger)^2
&=v^2\left[X^2+X\binom{N-p+q}{q}\right]I,\\
\mathbb E(Q^\dagger Q)^2
&=v^2\left[Y^2+Y\binom{p+q}{q}\right]I.
\end{aligned}
$$

For example, the exchange pairing in the first line is $\sum_{I,J}L_IL_J^\dagger L_JL_I^\dagger$. Its middle sum acts on degree $p-q$ by $\binom{N-p+q}{q}$; the remaining sum is $XI$. This explicitly retains the repeated coefficients in the two maps.

It follows that

$$
\boxed{\mathbb E(H_p-\mu_pI)^2=v^2S_{N,p}I,}
\qquad
S_{N,p}=X\binom{N-p+q}{q}+Y\binom{p+q}{q}-2XY.
$$

For fixed $q$ and $\alpha_N=p/N$ bounded away from zero and one,

$$
\frac{S_{N,p}}{A^2}
=\frac{q^2}{N}
\frac{[\alpha_N(1-\alpha_N)]^{q-1}}
{[\alpha_N^q+(1-\alpha_N)^q]^2}
+O_q(N^{-2}).
$$

At half filling the leading term is $q^2/N$. Thus, for any fixed $\varepsilon>0$, the expected fraction of eigenvalues outside $[(1-\varepsilon)\mu_p,(1+\varepsilon)\mu_p]$ is at most $S_{N,p}/(\varepsilon^2A^2)$. A small fraction does not imply that the fraction is zero.

The trace is especially simple for each actual sample. Off-diagonal coefficient terms have zero trace in the exterior basis, and all diagonal terms have the same trace. With $\tau_p=\binom{N}{p}^{-1}\operatorname{Tr}$,

$$
\boxed{\tau_p(H_p)=\frac AK\|C\|^2.}
$$

Since $\|C\|^2/v$ is a sum of $K$ independent mean-one exponentials, $\tau_p(H_p)/\mu_p\to1$ in probability and its variance is $1/K$. In particular,

$$
\mathbb E\,\tau_p\!\left[\bigl(H_p-\tau_p(H_p)I\bigr)^2\right]
=v^2\left(S_{N,p}-\frac{A^2}{K}\right).
$$

The operator obstruction below therefore cannot be attributed only to fluctuations of the total coefficient norm.

## A coefficient core gives a low-energy trial state

Put $M=\min(p,N-p)$ and split $V=V_0\oplus W$ with $\dim V_0=M$. Let $C_0\in\Lambda^qV_0$ contain exactly the coefficients supported in the core. All remaining coefficients are independent of $C_0$.

Every core form has nonzero cohomology somewhere. Its residue Euler characteristics are the coefficients of the remainder of $(1+t)^M$ modulo $1+t^q$. They cannot all vanish because $1+t^q$ has a root other than $-1$, whereas $(1+t)^M$ does not. Equivalently, evaluation at $e^{i\pi/q}$ gives a nonzero linear combination of these indices. This argument includes $M<q$, when the core differential is zero.

Choose a core harmonic unit vector $\psi(C_0)\in\Lambda^hV_0$ for some $0\le h\le M$. Such a choice can be made measurably, using the first degree with a nonzero harmonic projector and then its first nonzero projected basis vector. The spectator degree $t=p-h$ satisfies $0\le t\le N-M$. Choose a spectator occupation set $J\subset W$ of size $t$ and set

$$
u=\psi\wedge e_J\in\Lambda^pV.
$$

It is a unit vector, and both $Q_0u$ and $Q_0^\dagger u$ vanish. The actual Rayleigh quotient $R=\langle u,H_pu\rangle$ therefore contains only the remaining coefficients. Conditioning on $C_0$, the occupied/empty projector count gives

$$
\boxed{\mathbb E_{\mathrm{ext}}R
=v\left[A-\binom hq-\binom{M-h}{q}\right].}
$$

This formula remains valid for a superposition $\psi$: the sum of core projectors is scalar on its fixed degree.

By discrete convexity,

$$
\binom hq+\binom{M-h}{q}\ge b_M,
\qquad
b_M=\binom{\lfloor M/2\rfloor}{q}+\binom{\lceil M/2\rceil}{q}.
$$

Consequently $\mathbb E\lambda_{\min}(H_p)\le\mu_p-vb_M$ and $\mathbb E\|H_p-\mu_pI\|\ge vb_M$. Already Markov's inequality gives

$$
\Pr\!\left(\|H_p-\mu_pI\|\ge\frac{vb_M}{2}\right)
\ge\frac{b_M}{2A-b_M}.
$$

The next step strengthens this constant-probability conclusion to probability tending to one.

## Conditional variance and a high-probability obstruction

Condition on the core and its chosen $\psi$. For each nonempty spectator subset $S$, collect coefficients of $C$ whose spectator support is exactly $S$. Their core degree is $r=q-|S|\le q-1$, and different $S$ give independent Gaussian coefficient vectors.

In $Qu$, only $S\subset W\setminus J$ can contribute, and its spectator output is $e_{J\cup S}$. Different $S$ give orthogonal outputs. In $Q^\dagger u$, only $S\subset J$ can contribute, and its spectator output is $e_{J\setminus S}$; these are also orthogonal. Because $S$ is nonempty, the coefficient groups active in the outgoing and incoming terms are disjoint. Thus $R$ is a sum of independent positive Gaussian quadratic forms, one for each active $S$.

For an outgoing block of core degree $r$, the coefficient map is exterior multiplication by an arbitrary $r$-form on the fixed unit vector $\psi$. Its squared Hilbert--Schmidt norm is

$$
\sum_{|I|=r}\|e_I\psi\|^2=\binom{M-h}{r}.
$$

For an incoming block, the corresponding sum is $\sum_{|I|=r}\|L_I^\dagger\psi\|^2=\binom hr$. Both coefficient Gram matrices therefore have norm at most

$$
L_M=\sum_{r=0}^{q-1}\binom Mr.
$$

A circular Gaussian quadratic form with coefficient Gram matrix $B\ge0$ has mean $v\operatorname{Tr}B$ and variance $v^2\operatorname{Tr}B^2$. Summing the independent blocks gives

$$
\operatorname{Var}_{\mathrm{ext}}(R\mid C_0)
\le vL_M\,\mathbb E_{\mathrm{ext}}R
\le v^2L_MA.
$$

Whenever $b_M>0$, Chebyshev's inequality yields the finite bound

$$
\boxed{
\Pr\!\left(\lambda_{\min}(H_p)\le\mu_p-\frac{vb_M}{2}\right)
\ge1-\frac{4L_MA}{b_M^2}.}
$$

The same probability lower bound applies to $\|H_p-\mu_pI\|\ge vb_M/2$. A negative right-hand side is harmless. The estimate is uniform in the selected core form and harmonic vector, so integrating over the core preserves it.

For fixed odd $q$ and $p/N\to\alpha\in(0,1)$,

$$
\frac{b_M}{A}\longrightarrow
c_q(\alpha)=
\frac{2^{1-q}\min(\alpha,1-\alpha)^q}
{\alpha^q+(1-\alpha)^q}>0,
\qquad
\frac{L_MA}{b_M^2}=O_{q,\alpha}(N^{-1}).
$$

Therefore the relative operator deviation is bounded below by a positive constant with probability tending to one at every fixed bulk filling. In particular this applies whenever $\alpha\ne1/2$, strictly outside the fixed-width RC window for large $N$.

Replacing the deterministic mean by the sample trace does not remove the conclusion: the triangle inequality and $\tau_p(H_p)/\mu_p\to1$ transfer the lower bound. Dividing $C$ by its norm gives the equivalent conclusion for a uniformly random coefficient direction with fixed norm.

This is a limitation on an approximation method, not a failure of RC. A bound $\|H_p-\mu_pI\|\le\delta\mu_p$ with a sufficiently large constant $\delta<1$ outside the window remains logically possible. The theorem excludes errors tending to zero and requires any proposed constant bound to respect the displayed lower deviation.

## Normal ordering with the actual coefficient tensor

Let $a_A^\dagger=e_A\wedge-$ and $a_A=(a_A^\dagger)^\dagger$. For $0\le r\le q$, define the exterior flattening by

$$
(F_r)_{A,B}=\operatorname{sgn}(A,B)c_{A\cup B},
\qquad |A|=r,\quad |B|=q-r,
$$

with zero entry for intersecting supports. Put $G_r=F_rF_r^\dagger$ and

$$
\mathcal L_r(G)=\sum_{|A|=|B|=r}G_{A,B}a_A^\dagger a_B.
$$

Normal ordering via the canonical anticommutation relations gives

$$
Q^\dagger Q=\sum_{r=0}^q(-1)^r\mathcal L_r(G_r).
$$

The coefficient of $a_A^\dagger a_B$ is the signed sum over the common contracted $(q-r)$-subset, precisely $(-1)^r(G_r)_{A,B}$. There is no factorial with the increasing-subset convention. Since the last term is $-QQ^\dagger$ for odd $q$,

$$
\boxed{H=\sum_{r=0}^{q-1}(-1)^r\mathcal L_r(G_r),\qquad G_0=\|C\|^2.}
$$

For a decomposable unit cubic this becomes $I-\sum_i n_i+\sum_{i<j}n_in_j$ on its three modes, correctly giving the empty-or-full projector.

The exterior coproduct $\Delta_{p,r}:\Lambda^pV\to\Lambda^rV\otimes\Lambda^{p-r}V$ satisfies

$$
\Delta_{p,r}^\dagger\Delta_{p,r}=\binom prI,
\qquad
\mathcal L_r(G)|_{\Lambda^pV}=\Delta_{p,r}^\dagger(G\otimes I)\Delta_{p,r}.
$$

Thus each lifted $G_r$ is positive, with norm at most $\binom pr\|G_r\|$. Discarding positive even terms supplies the rigorous sufficient estimate

$$
\boxed{H_p\ge\left[\|C\|^2-
\sum_{\substack{1\le r\le q-2\\r\text{ odd}}}\binom pr\|G_r\|\right]I.}
$$

All these flattenings come from one tensor $C$. Replacing them by independent Wishart matrices would alter the Hamiltonian and lose the identities used above.

## A dense sign-form gap criterion

Write $F_r=\sum_I c_IP_I^{(r)}$. Each $P_I^{(r)}$ is a signed partial permutation: an $r$-subset of $I$ is paired with its complement in $I$. Consequently

$$
\sum_IP_I^{(r)}(P_I^{(r)})^\dagger=\binom{N-r}{q-r}I,
\qquad
\sum_I(P_I^{(r)})^\dagger P_I^{(r)}=\binom{N-q+r}{r}I.
$$

Set

$$
s_r=\max\left\{\binom{N-r}{q-r},\binom{N-q+r}{r}\right\},
\qquad d_r=\binom Nr+\binom N{q-r}.
$$

Choose independent actual coefficients $c_I\in\{-1,1\}$. Now $\|C\|^2=K$ exactly. Applying the cited rectangular series inequality to each odd $r\le q-2$ and using a union bound gives, with probability at least $1/2$,

$$
\|G_r\|\le2s_r\log((q-1)d_r)
\qquad\text{for every such }r.
$$

Indeed there are $(q-1)/2$ indices and the failure allowance for each is $1/(q-1)$. Hence some dense sign form satisfies, simultaneously for every $p$,

$$
\boxed{H_p\ge\left[
\binom Nq-2\sum_{\substack{1\le r\le q-2\\r\text{ odd}}}
\binom pr s_r\log((q-1)d_r)\right]I.}
$$

A positive bracket is a quantitative spectral gap for that actual form. For fixed odd $q\ge5$, it is positive for all sufficiently large $N$ whenever

$$
p=o\!\left((N^2/\log N)^{1/(q-2)}\right).
$$

The highest negative term $r=q-2$ controls this scale; all lower indices have strictly smaller asymptotic order. For $q=3$ the sufficient scale is $p=o(N/\log N)$. The same flattening estimate for circular Gaussians, combined with a scalar norm tail, gives a quantitative Gaussian version in the contributor source. Neither version required evaluating a new matrix.

This is not improved generic coverage. With $b=\lfloor N/q\rfloor$ disjoint unit $q$-volumes, the Hamiltonian is the sum of their commuting empty-or-full projectors. At total degree $p<b$, at least $b-p$ blocks are empty, so $H_p\ge(b-p)I$. Tensor-product cohomology is supported in $[b,N-b]$. This elementary linear range already exceeds the sublinear sign-form estimate for $q\ge5$, and accepted larger block witnesses can improve its slope further. The value of the estimate here is a quantitative dense-coefficient construction and an explicit account of where its norm bound loses strength.

## No nonzero exactly charge-scalar design

Suppose $q\ge3$ is odd, $N\ge q+1$, and $H_p$ is scalar on every $\Lambda^pV$. Then $C=0$.

The number-preserving normal-ordered monomials $a_A^\dagger a_B$, $|A|=|B|$, are linearly independent. Restrict successively to exterior degrees $0,1,\ldots$: once lower-order matrices vanish, restriction to degree $r$ identifies the order-$r$ coefficient matrix itself. Each fixed-order coefficient space is preserved by $U(N)$ because creators and annihilators transform separately.

A charge-scalar $H$ commutes with $U(N)$. Uniqueness of the normal-ordered expansion therefore makes $G_{q-1}$ an invariant endomorphism of the irreducible representation $\Lambda^{q-1}V$. It must be $\lambda I$. But

$$
\operatorname{rank}G_{q-1}\le N<\binom N{q-1}
\qquad(q\ge3,\ N\ge q+1).
$$

Thus $\lambda=0$, $F_{q-1}=0$, and every coefficient of $C$ vanishes. The boundary $N=q$ is genuinely different: a volume form gives an empty-or-full projector, scalar on each exterior degree.

The statement excludes exact functions of the charge operator as nontrivial Hamiltonians in the stated range. It does not exclude a representation-theoretic diagonalization with additional quantum numbers, such as the accepted cubic Casimir construction.

## Remaining uniform step

The exact variance calculation establishes bulk spectral clustering in normalized trace, and the core construction simultaneously establishes low outliers with high probability. A proof that upgrades the former to a lower spectral edge near its mean would therefore use a false intermediate assertion. The target needs control of the extreme correlated directions, not only the empirical spectral distribution.

The dense-sign estimate avoids that false assertion but discards all positive even contraction terms, giving only a weak low-filling gap. To approach the exact window, a successful Hamiltonian method must retain the correlations between the positive and negative lifts of the same coefficient tensor, or identify a new structured family with an independently controlled extreme spectrum. The source provides no estimate of that strength. Full all-dimensional RC remains unresolved.
