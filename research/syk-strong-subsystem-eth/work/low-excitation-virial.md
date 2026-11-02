# A uniform low-excitation virial bound

Status: a proposed complete derivation, not independently reviewed. The iid quartic model has a uniform exclusion theorem for exact eigenstates with low mean quasiparticle number, allowing arbitrary tails in high excitation sectors. This improves the earlier vacuum-plus-two-excitation exclusion. It does not prove subextensive bilinear covariance or strong subsystem ETH.

The [joint-contraction extension](joint-virial-contraction.md) improves the cutoff from $N^{1/3}$ to $(N^3/\log N)^{1/4}$, and the subsequent [square-closure application](positive-density-virial.md) reaches a fixed positive density. The localized virial and mass-propagation argument below supplies the common deterministic framework for these improvements.

The [entry](../ENTRY.md) was reread in full, together with the [orientation criterion](orientation-criterion.md), the [earlier Gaussian exclusion](exceptional-state-route.md), and the [polarized-quasimode construction](resonant-kernel-obstruction.md). The last construction rules out a uniform one-mode quasimode exclusion at residual scale $N^{-1/2}$; the result here concerns a global optimized quasiparticle count and is compatible with those quasimodes.

## Result

Put $N=2n$. For every orthogonal Majorana frame $R$, let $\Omega_R$ be its fermionic Gaussian vacuum, let $\mathcal N_R$ be the corresponding quasiparticle number operator, and set

$$
P_{R,r}=\mathbf1_{\{\mathcal N_R\le r\}},
\qquad
F_{\psi,R}(r)=\langle\psi,P_{R,r}\psi\rangle.
$$

Both components of the orthogonal frame space are allowed. There are absolute constants $c,C,\alpha>0$ and $R_*=\lfloor c n^{1/3}\rfloor$ such that, with probability at least $1-C\exp(-cn^2\log n)$, simultaneously for every normalized exact eigenstate of $H$ at every energy and every frame,

$$
\boxed{
F_{\psi,R}(r)\le
C\left(\frac{r+24}{R_*+24}\right)^\alpha,
\qquad0\le r\le R_*.
}
\tag{1}
$$

In particular,

$$
\boxed{
\inf_{\substack{H\psi=E\psi\\\|\psi\|=1}}\ \inf_R
\langle\psi,\mathcal N_R\psi\rangle
\ge c n^{1/3},
}
\tag{2}
$$

and

$$
\boxed{
\sup_{\substack{H\psi=E\psi\\\|\psi\|=1}}\ \sup_R
|\langle\Omega_R,\psi\rangle|^2
\le C n^{-\alpha/3}.
}
\tag{3}
$$

No restriction on energy, eigenvalue spacing, or accidental degeneracy is required. The simultaneous claim includes every vector in an eigenspace.

A related quasimode statement holds on the same event. For every normalized vector supported in $\mathcal N_R\le r\le R_*$,

$$
\boxed{
\inf_{E\in\mathbb R}\|(H-E)\psi\|
\ge\frac c{\sqrt{r+1}}.
}
\tag{4}
$$

Unlike a constant residual lower bound, this permits improving quasimodes as their excitation support grows.

## Uniform coefficient event

Fix a frame temporarily and write the normal-ordered quartic Hamiltonian as

$$
H=hI+\sum_{a+b=2}Q_{a,b}(d_{a,b})
+\sum_{a+b=4}Q_{a,b}(T_{a,b}),
$$

where

$$
Q_{a,b}(T)=\sum_{|I|=a,\ |J|=b}T_{I,J}a_I^\dagger a_J.
$$

Let

$$
C^\dagger=Q_{4,0}(c),\qquad C=(C^\dagger)^*.
$$

As established in [exceptional-state-route.md](exceptional-state-route.md), the $c_I$ are independent circular complex Gaussians with $\mathbb E|c_I|^2=16/M$, $M=\binom{2n}{4}$. Regard $c$ also as the coefficient vector of a four-form. Denote its $\ell$-against-$(4-\ell)$ flattening by $c_{\ell|4-\ell}$, with fixed combinatorial normalization absorbed into absolute constants.

The following bounds hold simultaneously for every frame, with the stated high probability:

$$
\begin{aligned}
\big|\|c\|_2^2-1\big|&\le C\frac{\sqrt{\log n}}n,\\
\|c_{1|3}\|_{\mathrm{op}}+\|c_{3|1}\|_{\mathrm{op}}
&\le Cn^{-1/2},\\
\|c_{2|2}\|_{\mathrm{op}}&\le C\frac{\sqrt{\log n}}n,\\
\sum_{a+b=4}\|T_{a,b}\|_{\mathrm{HS}}&\le C,\\
\sum_{a+b=2}\|d_{a,b}\|_{\mathrm{HS}}
&\le C\sqrt{\frac{\log n}n},\\
\|T_{3,1}:\mathbb C^n\to\Lambda^3\mathbb C^n\|_{\mathrm{op}}
&\le Cn^{-1/2}.
\end{aligned}
\tag{5}
$$

Here the scalar $h$ need not be controlled; it commutes with every operator used below.

### Proof of the event

The norm statement for $c$ is the same chi-square estimate used in the earlier Gaussian exclusion. The top-degree normal-order coefficient map has bounded Euclidean norm, so the fourth line follows deterministically on $\|J\|_2\le C\sqrt M$.

For each fixed frame the real covariance of the vectorized top-degree coefficient tensors is bounded by $C/M$ times the identity. The coefficient map to a quadratic normal-order term contains one contraction, so its covariance is bounded by $Cn/M$ times the identity. No independence among different matrix entries is assumed.

A Gaussian matrix with vectorized covariance at most $\sigma^2I$ has expected operator norm at most $C\sigma(\sqrt{d_1}+\sqrt{d_2})$ for dimensions $d_1\times d_2$. A direct proof uses fixed-radius nets of the two unit spheres and scalar Gaussian tails. Its operator norm is $C\sigma$-Lipschitz in the underlying standard Gaussian vector. Applied to the flattenings above, these facts give fixed-frame means of order $n^{-1/2}$ for the $1|3$ and $3|1$ matrices and order $n^{-1}$ for the $2|2$ matrix. The same $n^{-1/2}$ bound applies to the $3|1$ tensor of $H$.

The corresponding Lipschitz constant is $Cn^{-2}$. Therefore a deviation of order $n^{-1/2}$ has tail $\exp(-cn^3)$, and a deviation of order $\sqrt{\log n}/n$ has tail $\exp(-cn^2\log n)$. For the quadratic coefficient vector, its mean norm is $O(n^{-1/2})$ and its Lipschitz constant is $Cn^{-3/2}$, giving the fifth line at the same latter tail scale.

A polynomial-mesh net of the orthogonal frame space has $\exp(O(n^2\log n))$ points. Choose sufficiently large fixed constants in the displayed thresholds and take the union bound. On $\|J\|_2\le C\sqrt M$, the top coefficient tensors are $C$-Lipschitz in the frame, and the contracted quadratic tensors are $C\sqrt n$-Lipschitz. A mesh such as $n^{-6}$ therefore extends the bounds from the net to all frames. The chi-square coefficient event has failure $\exp(-cn^4)$, which is smaller. This proves (5), including both orientation components.

## A positive low-excitation commutator

Define the Hermitian operator

$$
Q=i(C-C^\dagger),\qquad K=i[H,Q].
$$

The pure creation/annihilation contribution is positive near the vacuum:

$$
i[C+C^\dagger,Q]=2[C,C^\dagger].
$$

Normal ordering the full commutator gives

$$
\boxed{
K=2\|c\|_2^2I+
\sum_{a+b\in\{2,4,6\}}Q_{a,b}(B_{a,b}),
\qquad
\sum_{a,b}\|B_{a,b}\|_{\mathrm{HS}}\le Cn^{-1/2}.
}
\tag{6}
$$

Here is why the coefficient estimate remains uniform despite the correlation between $H$ and $c$. In each commutator of an even normal-ordered term with $C$ or $C^\dagger$, the product with no contractions cancels. A term with $\ell\in\{1,2,3\}$ contractions is, up to fixed antisymmetrization constants, a product of a flattening of the original coefficient tensor with $c_{\ell|4-\ell}$. Its Frobenius norm is bounded by the original tensor's Frobenius norm times that flattening's operator norm. Equation (5) bounds every such coefficient by $Cn^{-1/2}$. The lower quadratic terms are smaller: their Frobenius norm is $O(\sqrt{\log n/n})$, which multiplies one of the same flattening bounds. A full fourfold contraction occurs only between $C$ and $C^\dagger$, and gives exactly the scalar in (6). Lower quadratic terms cannot produce a scalar. Independence between these tensors is not used in this step.

The particle-number version of the fermionic reduced-density-matrix estimate in the supplied Benigni–Cipolloni source gives

$$
\|Q_{a,b}(B)\mathbf1_{\{\mathcal N=s\}}\|
\le C_{a,b}(s+a)^{a/4}s^{b/4}\|B\|_{\mathrm{HS}}.
\tag{7}
$$

This follows from its displayed estimate `eq:visconti`, $\|R_{a,\phi}\|_{\mathrm{HS}}\le C_a m^{a/2}\|\phi\|^2$, where $m$ is the particle number, followed by the rectangular transition-matrix argument in `eq:boundQab`. In that argument one retains the actual particle numbers instead of replacing them by the mode count. See [the supplied source](../input/arxiv-2608.03771v3/source/main.tex), proof of Proposition `pro:maincliffpro`, and [the transition-matrix explanation](cubic-frame-concentration.md).

There are only finitely many particle-number shifts in (6). Applying (7) sector by sector and using Cauchy–Schwarz over equal shifts gives

$$
\left\|P_r\big(K-2\|c\|_2^2I\big)P_r\right\|
\le C\frac{(r+6)^{3/2}}{\sqrt n}.
\tag{8}
$$

Choose the fixed constant in $R_*=\lfloor cn^{1/3}\rfloor$ sufficiently small that the same estimate remains at most $1/2$ through $2R_*+12$. Equation (5) then implies

$$
\boxed{P_rKP_r\ge P_r,\qquad0\le r\le2R_*+12.}
\tag{9}
$$

This is a physical operator inequality on an excitation subspace whose dimension grows as $\exp(O(n^{1/3}\log n))$. No net of that state space was taken.

## Creation and number-changing norms

The same normal-order calculation, now applied to $[C,C^\dagger]$, gives

$$
\left\|P_r\big([C,C^\dagger]-\|c\|_2^2I\big)P_r\right\|
\le C\frac{(r+6)^{3/2}}{\sqrt n}.
$$

Thus this commutator has norm bounded by an absolute constant throughout the required low-excitation range. Let $m_s=\|C^\dagger|_{\mathcal F_s}\|^2$. Since $C$ lowers number by four,

$$
m_s\le m_{s-4}+C,
$$

where the initial term vanishes below zero. Iteration proves

$$
\boxed{\|Q P_r\|\le C\sqrt{r+1}.}
\tag{10}
$$

Let $H_{\mathrm{chg}}$ be the part of $H$ changing quasiparticle number. It consists of $C+C^\dagger$ and the shifts by two. For the latter, the annihilation column $\psi\mapsto(a_j\psi)_j$ has norm $\sqrt s$ on $\mathcal F_s$. The exterior-product map from $\Lambda^3\mathbb C^n\otimes\Lambda^{s-1}\mathbb C^n$ to $\Lambda^{s+2}\mathbb C^n$ has norm at most $\sqrt{\binom{s+2}{3}}$. The last line of (5) consequently bounds the top $3|1$ contribution by $C(s+2)^2/\sqrt n$. The quadratic pair-creation contribution is at most $C\sqrt{s+2}\sqrt{\log n/n}$ by (7); the adjoint shifts obey the same estimates. Using $r\le2R_*+8$ therefore gives

$$
\boxed{\|H_{\mathrm{chg}}P_r\|\le C\sqrt{r+1}.}
\tag{11}
$$

The number-preserving part of $H$, including its scalar term, will commute with every number cutoff and does not enter the boundary estimate below.

For a normalized vector supported in $P_r$, (9) and (10) already give

$$
1\le\langle i[H,Q]\rangle_\psi
\le2\|(H-E)\psi\|\|Q\psi\|
\le C\sqrt{r+1}\|(H-E)\psi\|.
$$

This proves the quasimode estimate (4).

## Localized virial identity for an exact eigenstate

The crucial improvement over a support-only exclusion is to use the truncated observable

$$
Q_r=P_rQP_r.
$$

For any exact eigenstate, $\langle i[H,Q_r]\rangle=0$ at every energy. The exact operator identity is

$$
i[H,Q_r]=P_rKP_r+D_r,
\qquad
D_r=i\big([H,P_r]QP_r+P_rQ[H,P_r]\big).
\tag{12}
$$

Both $H$ and $Q$ change particle number by at most four, and $Q$ changes it by exactly four. Hence $D_r$ is supported on both sides in the number interval $[r-7,r+4]$, which is contained in the convenient larger interval $[r-8,r+4]$. The number-preserving part of $H$ drops out of $[H,P_r]$. Equations (10)–(11) give

$$
\|D_r\|\le C(r+1).
$$

Define $F(t)=0$ for $t<0$. Taking the eigenstate expectation of (12) and using (9) proves, uniformly for $0\le r\le R_*$,

$$
\boxed{
F(r)\le C(r+1)\,[F(r+4)-F(r-9)].
}
\tag{13}
$$

Arbitrary amplitudes in higher number sectors are allowed. They enter only through the probability in a fixed-width boundary layer, rather than through the full operator norm of $H$ times a discarded tail.

### Dyadic mass propagation

Sum (13), divided by $u+1$, over integers $u=r+10,\ldots,2r+20$, assuming $2r+24\le R_*$. The sum of $1/(u+1)$ over this interval has an absolute positive lower bound, and $F(u)\ge F(r)$. Every boundary occupation counted on the right lies strictly above $r$ and at most at $2r+24$, and is counted at most thirteen times. Thus

$$
c_0F(r)\le13C[F(2r+24)-F(r)],
$$

or

$$
F(r)\le\theta F(2r+24),\qquad\theta<1.
\tag{14}
$$

The substitution $y=r+24$ turns this affine iteration into doubling. Iterating until the cutoff reaches order $R_*$ gives (1), with $\alpha=-\log\theta/\log2>0$ and a fixed multiplicative constant. Values of $r$ near $R_*$ are covered by $F(r)\le1$ after increasing that constant.

Choose a sufficiently small fixed $\eta>0$ that the right-hand side of (1) is at most $1/2$ at $r=\eta R_*$. Then at least half the mass lies above that cutoff, proving (2). At $r=0$, $P_0$ is the Gaussian-vacuum projector, proving (3).

## Consequence for bilinear covariance

Let $\Gamma_{ab}=\langle i\gamma_a\gamma_b\rangle$ be the real antisymmetric covariance of a normalized pure state. Its canonical singular values are $\lambda_1,\ldots,\lambda_n\in[0,1]$, each appearing twice in the real matrix. Choosing the canonical occupations to favor the vacuum gives

$$
\min_R\langle\mathcal N_R\rangle
=\frac12\sum_{j=1}^n(1-\lambda_j),
\qquad
\sum_{a<b}|\Gamma_{ab}|^2=\sum_{j=1}^n\lambda_j^2.
\tag{15}
$$

Since $1-\lambda\le1-\lambda^2\le2(1-\lambda)$,

$$
2\min_R\langle\mathcal N_R\rangle
\le n-\sum_j\lambda_j^2
\le4\min_R\langle\mathcal N_R\rangle.
$$

The iid exclusion therefore implies, uniformly over every exact eigenstate,

$$
\boxed{
\sum_{a<b}|\Gamma_{ab}|^2\le n-cn^{1/3}.
}
\tag{16}
$$

The deficit from the maximal Gaussian covariance grows without bound. The leading upper bound is still of order $n$; (16) is not the desired subextensive covariance statement.

## Limit of the covariance route

### Contraction limiting the cutoff

The pure creation commutator has the more informative exact form

$$
[C,C^\dagger]
=\|c\|^2I-Q_{1,1}(\mathcal R_1)
+Q_{2,2}(\mathcal R_2)-Q_{3,3}(\mathcal R_3),
\tag{17}
$$

where $\mathcal R_s$ is the unnormalized $s$-particle reduced matrix of the four-form $c$, with the usual exterior ordering. These matrices are positive. The one- and three-particle reduced matrices have the same nonzero singular spectrum; in particular $\operatorname{rank}\mathcal R_3\le n$ and (5) gives

$$
\|\mathcal R_1\|=\|\mathcal R_3\|\le C/n,
\qquad\|\mathcal R_3\|_{\mathrm{HS}}\le C/\sqrt n.
$$

The elementary lift bound $\|Q_{3,3}(\mathcal R_3)|_{\mathcal F_r}\|\le(C/n)\binom r3$ and the fermionic Hilbert–Schmidt bound $Cr^{3/2}/\sqrt n$ both reach order one at $r\asymp n^{1/3}$. Thus the negative three-body contraction is an explicit limitation even for $C+C^\dagger$ alone. A sharper bound for this particular random three-annihilator frame could move that limitation substantially; its ordinary reduced-matrix operator norm does not express the entire random structure.

For the full $H$, (6) also contains degree-six single-contraction cross terms, including a pure six-creation term from $[Q_{3,1}(T_{3,1}),C^\dagger]$ and mixed creation/annihilation terms from the other quartic components. They currently obey the same $Cr^{3/2}/\sqrt n$ bound and need not have a sign. Improving only the positive matrix $\mathcal R_3$ would therefore not by itself extend the full virial theorem to a positive excitation density.

### Covariance does not force low density

Extensive covariance does not imply low quasiparticle density. For an explicit parity-compatible example with $n=4k+1$, take

$$
\psi_q=\sqrt{1-q}\,|0^n\rangle+\sqrt q\,|1^{n-1}0\rangle,
\qquad0<q<1/2.
$$

Both configurations have even parity. For sufficiently large $n$, all cross bilinear matrix elements vanish. Its canonical covariance singular values are $1-2q$ on the first $n-1$ modes and $1$ on the last. Hence its total squared bilinear covariance is extensive, while its minimum mean excitation is $q(n-1)$, also extensive. Positivity and pure-state constraints alone cannot turn a fixed positive covariance density into the range covered by (2).

Only covariance *near the maximal value*, $n-\sum_j\lambda_j^2=o(n)$, forces mean excitation $o(n)$ through (15). The present virial theorem reaches a polynomial part of that low-density range, excluding mean excitation $o(n^{1/3})$ even when a state has high-sector tails. Extending the positive commutator to a small fixed positive density would require better control than the $(r+6)^{3/2}/\sqrt n$ remainder in (8). That remainder, rather than a state-space covering number, is the present quantitative limit.

Finally, the [orientation criterion](orientation-criterion.md) already shows that even a uniform subextensive covariance Frobenius bound would not by itself establish the all-eigenstate fixed-mode statement: rank-two covariance families can defeat the exponential union bound. Thus (16) is a separate iid-specific restriction on exact eigenstates. It neither implies the original ETH target nor conflicts with the one-pure-mode quasimodes, whose arbitrary bath can retain extensive global excitation complexity.
