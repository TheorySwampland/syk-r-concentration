# An independent coefficient core forces a small relative spectral edge

Date: 2026-10-06. Contributor: `/root/higher_critical_probe/replay/casimir_form`. The parent supplied the decisive adaptive-charge construction and the simplified quadratic-form tail bound. This contributor independently checked the generic-degree choice, incoming action, scalar counts, tail normalization, and scope. The separate `hamiltonian_moment_check` contributor independently checked the core construction, the sharper binomial bound, the disjoint-volume comparison, and a Gaussian quadratic-form tail proof. These are contributing checks, not a fresh whole-source review.

The accepted [Hamiltonian route source](hamiltonian-gap-route.md), SHA-256 `849bd7834fed5a5dc1e9ec5a401cf560689ee0504674e36ba6c3afe05dd2d112`, remains untouched. No numerical trial, exterior matrix, rank computation, historical replay, or input edit was used.

## Statement and distinction

Fix odd $q\ge3$. Let $k=q+1$, $M=N-k$, and assume $N\ge2q+1$, so $M\ge q$. On $V_N=\mathbb C^N$, let

$$
C=\sum_{|I|=q}c_Ie_I,
\qquad Q=C\wedge-,
\qquad H=QQ^\dagger+Q^\dagger Q,
$$

with independent circular complex Gaussian coefficients of variance $v>0$. The variance may depend on $N$; all relative statements below are independent of its normalization.

There is a deterministic integer $p_N$, defined from generic cohomology on $M$ variables, such that

$$
\left\lfloor\frac{N-k}{q}\right\rfloor
\le p_N\le
\left\lfloor\frac{N-k}{2}\right\rfloor,
\qquad
2p_N-N\le-k<-q.
$$

Thus $p_N$ is strictly outside the closed GCW window. Put

$$
A_N=\binom{p_N}{q}+\binom{N-p_N}{q},
\qquad \mu_N=vA_N,
$$

$$
T_N=\binom{N-p_N}{q}-\binom{N-k-p_N}{q},
\qquad \eta_N=T_N/A_N.
$$

The actual shared-coefficient Hamiltonian satisfies

$$
\boxed{
\frac{\mathbb E\lambda_{\min}(H_{p_N})}{\mu_N}
\le\eta_N\le\frac{qk}{N-p_N}
\le\frac{2qk}{N+k}.}
$$

For every $t\ge0$,

$$
\boxed{
\Pr\!\left(
\frac{\lambda_{\min}(H_{p_N})}{\mu_N}
\ge2\eta_N(1+t)\right)\le e^{-t}.}
$$

In particular, for every fixed $a>0$, a relative upper bound $O_{q,a}(\log N/N)$ holds with probability at least $1-N^{-a}$. For any fixed $\varepsilon>0$, the finite bound

$$
\Pr\!\left(\lambda_{\min}(H_{p_N})\ge\varepsilon\mu_N\right)
\le
\min\left\{1,
\exp\left(1-\frac{\varepsilon}{2\eta_N}\right)\right\}
\le
\min\left\{1,
\exp\left(1-\frac{\varepsilon(N+k)}{4qk}\right)\right\}
$$

shows exponential decay in $N$.

This is an unconditional small-relative-edge theorem at an existential but deterministic charge sequence. It does not locate that sequence at any prescribed fixed filling fraction. In particular, the theorem does not prove vanishing relative edge at every fixed $\alpha\ne1/2$.

## A deterministic generic core degree

For each core dimension $M$, the ranks of the finitely many exterior multiplication maps are simultaneously constant on a nonempty Zariski-open subset of $\Lambda^q\mathbb C^M$. Consequently all generic cohomology dimensions are deterministic, and a full-support complex Gaussian core lies in this open with probability one.

The core complex has nonzero cohomology for every coefficient. Indeed, its residue Euler characteristics are the coefficients of the remainder of $(1+t)^M$ modulo $1+t^q$. They cannot all vanish because $1+t^q$ has a root other than $-1$. Define $h_M$ to be the least degree with nonzero **generic** core cohomology. Exterior Poincaré duality gives

$$
h_M\le\lfloor M/2\rfloor.
$$

There is also an elementary generic lower bound. A sum of $b=\lfloor M/q\rfloor$ disjoint unit $q$-volumes has tensor-product cohomology beginning in degree $b$: each full $q$-block contributes cohomology in degrees $1,\ldots,q-1$, and the remaining coordinates are spectators. Thus an actual coefficient is exact below $b$. Openness of these finitely many vanishings gives

$$
h_M\ge\lfloor M/q\rfloor.
$$

Set $p_N=h_M$. This number is deterministic even though neither its exact formula nor its asymptotic filling is being asserted. It is not selected separately from each full random Hamiltonian sample.

## A harmonic state with empty spectators

Split $V_N=V_0\oplus W$ with $\dim V_0=M$ and $\dim W=k$. Write $C=C_0+C_{\mathrm{ext}}$, separating the coefficients supported entirely in the core. Conditional on $C_0$, all external coefficients remain independent circular complex Gaussians with variance $v$.

Almost surely the core has a harmonic unit vector $\psi(C_0)\in\Lambda^{p_N}V_0$. A measurable choice can be obtained by taking the first nonzero column of the orthogonal harmonic projector and normalizing it. Regard

$$
u=\psi\wedge1_W\in\Lambda^{p_N}V_N
$$

as a full-system trial state with every spectator mode empty.

Both core actions annihilate $u$. Every external annihilation term also annihilates $u$, because its support contains at least one empty spectator mode. Therefore the **full** incoming action vanishes on this trial state:

$$
Q^\dagger u=0,
\qquad
Qu=Q_{\mathrm{ext}}u.
$$

This is a literal identity for the actual operator, not a replacement of the incoming map by an independent random map or by zero in the full complex. The Rayleigh energy is

$$
R=\langle u,Hu\rangle=\|Q_{\mathrm{ext}}u\|^2.
$$

The sum of empty-mode projectors on degree $p_N$ equals $\binom{N-p_N}{q}I$. The subset supported entirely in the core equals $\binom{M-p_N}{q}I$. Hence, conditionally on the core,

$$
\boxed{\mathbb E_{\mathrm{ext}}R=vT_N.}
$$

The count is independent of the chosen harmonic vector. In particular it remains valid for an arbitrary superposition of core Slater states. Since $\lambda_{\min}(H_{p_N})\le R$ and $\mathbb EH_{p_N}=vA_NI$, this proves the expectation inequality.

For the scalar bound, set $n=N-p_N$. Binomial telescoping gives

$$
T_N=\binom nq-\binom{n-k}{q}
=\sum_{j=0}^{k-1}\binom{n-j-1}{q-1}
\le k\binom{n-1}{q-1}.
$$

Since $A_N\ge\binom nq$ and $n\ge(N+k)/2$,

$$
\eta_N\le\frac{qk}{n}\le\frac{2qk}{N+k}.
$$

The assumptions ensure $n\ge q$ and $T_N>0$. No asymptotic expansion or restriction to a particular filling is needed for this finite inequality.

## Conditional quadratic-form tail

Conditional on the core, the outgoing map is complex linear in the external coefficient vector. Thus

$$
R=vz^\dagger Bz,
$$

where the coordinates of $z$ are independent standard circular complex Gaussians and $B\ge0$ is a coefficient Gram matrix depending on the chosen core vector. Its trace is exactly $T_N$, by the preceding conditional expectation identity.

This formulation keeps every repeated coefficient in the actual map. Equivalently, one can group external coefficients by their nonempty spectator support: distinct supports produce orthogonal spectator outputs. That gives a block-diagonal Gram description, although the tail proof needs only positivity and the total trace.

Let $\lambda_j\ge0$ be the eigenvalues of $B$. Their sum is $T_N$ and each is at most $T_N$. Unitary invariance of the circular Gaussian vector makes $R/v$ a sum of independent exponential random variables with weights $\lambda_j$. Therefore

$$
\begin{aligned}
\log\mathbb E_{\mathrm{ext}}
\exp\left(\frac{R}{2vT_N}\right)
&=\sum_j-\log\left(1-\frac{\lambda_j}{2T_N}\right)\\
&\le\sum_j\frac{\lambda_j}{T_N}=1.
\end{aligned}
$$

The inequality uses $-\log(1-x)\le2x$ for $0\le x\le1/2$. Exponential Markov then gives

$$
\Pr_{\mathrm{ext}}(R\ge2vT_N(1+t)\mid C_0)\le e^{-t}.
$$

The bound is uniform in the core vector. Integrating over the core and using $\lambda_{\min}\le R$ proves the stated probability estimate. There is no missing real-Gaussian factor: the circular complex eigenweights are mean-one exponentials. No external concentration theorem is required for this step.

## What this excludes

The charge sequence is strictly outside the desired window because

$$
2p_N-N\le M-N=-k=-q-1.
$$

It follows that a constant $c_q>0$ cannot, with probability tending to one, lower-bound $H_p/\mathbb EH_p$ **simultaneously at all outside-window degrees**. The deterministic degree $p_N$ violates such a relative lower bound with probability tending to one, in fact exponentially fast for a fixed threshold.

This does not contradict generic cohomological exactness at $p_N$. A positive least eigenvalue may still be $o(\mathbb EH_{p_N})$. It also does not exclude a filling-dependent relative lower bound that tends to zero as the filling approaches one half.

Since $p_N/N$ lies asymptotically in $[1/q,1/2]$, every subsequence has a further convergent subsequence. If one such limiting filling is $\alpha<1/2$, the small-relative-edge conclusion applies along that bulk filling sequence. If instead every limit is one half, then $p_N/N\to1/2$, but its distance from the window need not be $O(q)$ without further information about generic core cohomology.

The theorem does not replace this distinction with an assertion about a prescribed degree $p=\lfloor\alpha N\rfloor$.

## Conditional localization near the window

Suppose, separately, that generic GCW holds for the $q$-form core in dimension $M=N-k$. Then

$$
\left\lceil\frac{M-q}{2}\right\rceil
\le h_M\le\left\lfloor\frac M2\right\rfloor.
$$

The deterministic outside charge is consequently localized to

$$
\boxed{
\left\lceil\frac{N-2q-1}{2}\right\rceil
\le p_N\le
\left\lfloor\frac{N-q-1}{2}\right\rfloor.}
$$

Thus under this additional core premise, the theorem gives $\lambda_{\min}/\mu_N\to0$ at a degree $N/2-O(q)$ strictly outside the exact closed window. It does not prove the core premise; for interaction orders where generic GCW is unresolved, treating that localization as unconditional would be circular.

For the cubic interaction, the archive's [accepted all-dimensional result](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md) explicitly supplies the closed window in every dimension, so it supplies the core premise. For higher interactions, any use of the same corollary must state the corresponding independently established core dimensions or retain the premise explicitly.

## Conditional control at a prescribed charge

There is a separate conditional construction for a given integer $p<N/2$, rather than the adaptive degree $p_N$. Suppose

$$
k=N-2p>q,
\qquad M=2p,
$$

and assume generic GCW for the $q$-form core in this particular dimension $M$. Write $h=h_M$ for the deterministic least generic core cohomology degree. Then

$$
p-\frac{q-1}{2}\le h\le p.
$$

The integer $j=p-h$ lies in $[0,(q-1)/2]$, hence is smaller than $k$. Choose a spectator Slater vector with exactly $j$ occupied modes, so that its product with a core harmonic vector has the prescribed total degree $p$.

Put

$$
A=\binom pq+\binom{N-p}{q},
\qquad \mu=vA,
\qquad D=\binom{N-p}{q}-\binom pq,
\qquad g_{N,p}=D/A.
$$

The conditional Rayleigh mean is

$$
\mathbb E_{\mathrm{ext}}R
=vT,
\qquad
T=A-\binom hq-\binom{2p-h}{q}.
$$

Discrete convexity gives $\binom hq+\binom{2p-h}{q}\ge2\binom pq$, so $0\le T\le D$.

Both outgoing and incoming external terms may now act, but their active coefficient groups are disjoint. If $J$ is the occupied spectator set, outgoing support $S\ne\varnothing$ must satisfy $S\subset W\setminus J$, while incoming support must satisfy $S\subset J$. Different $S$ have orthogonal spectator outputs within each norm. Conjugating the incoming coefficient groups preserves their circular Gaussian laws and their independence from the outgoing groups. Hence the combined Rayleigh energy still has the conditional form $R=vz^\dagger Bz$ for $B\ge0$, now with $\operatorname{Tr}B=T\le D$.

Using $D$ in place of $T_N$ in the preceding exponential argument gives

$$
\boxed{
\frac{\mathbb E\lambda_{\min}(H_p)}{\mu}\le g_{N,p},
\qquad
\Pr\!\left(\lambda_{\min}(H_p)\ge\varepsilon\mu\right)
\le\min\left\{1,\exp\left(1-\frac{\varepsilon}{2g_{N,p}}\right)\right\}.}
$$

These relative statements assume $A>0$ and $D>0$, as holds in the asymptotic regimes under discussion. If $T=0$, the chosen trial energy is zero almost surely, which is stronger than the bound.

For $p=N/2-\Delta$ with a fixed $\Delta>q/2$ compatible with the integer charge,

$$
g_{N,p}=\frac{2q\Delta}{N}+O_{q,\Delta}(N^{-2}).
$$

Thus, under the stated generic-GCW premise in dimension $2p$, the relative least eigenvalue tends to zero at every prescribed outside-window charge at bounded distance from half filling. More generally it tends to zero whenever $N-2p=o(N)$ while $N-2p>q$, provided the corresponding core GCW premise is independently available along that sequence.

For a fixed filling $p/N\to\alpha<1/2$, the same bound instead has the positive limit

$$
g_q(\alpha)=
\frac{(1-\alpha)^q-\alpha^q}
{(1-\alpha)^q+\alpha^q}.
$$

Therefore this conditional prescribed-charge construction does not prove a vanishing relative edge at a fixed bulk filling separated from one half. Its difference from the unconditional adaptive-charge theorem is both the extra core premise and the fact that the target charge is specified in advance.

## Normalizing the total coefficient norm

The accepted route source proves the exact sample trace identity

$$
\tau_pH(C)=\frac{A_p}{\binom Nq}\|C\|^2.
$$

The ratio $\|C\|^2/(v\binom Nq)$ tends to one in probability, and its lower half-mean tail is at most $\exp[-\binom Nq(\log2-1/2)]$. For $U=C/\|C\|$, which is uniform on the complex coefficient unit sphere,

$$
\frac{\lambda_{\min}(H_p(U))}{A_p/\binom Nq}
=\frac{\lambda_{\min}(H_p(C))}{\mu_p}
\frac{v\binom Nq}{\|C\|^2}.
$$

Consequently the small-relative-edge conclusion persists under fixed coefficient norm, and equivalently after dividing by the actual sample trace. The high-probability estimate loses at most a factor two on the half-mean norm event. This conclusion is a transfer of the already proved Gaussian statement; it does not reapply the independent-core conditioning argument after normalization.

## Scope of the result

The unconditional result is a deterministic outside-window charge sequence with an $O_q(N^{-1})$ mean relative edge and an $O_{q,a}(\log N/N)$ high-probability upper edge. It strengthens the earlier constant-fraction deviation obstruction. It does not establish a positive spectral gap, locate generic cohomology, prove RC, or rule out every fixed-bulk-filling lower-gap theorem. The only additional premise used to place the selected degree within $O(q)$ of half filling is the separately stated generic core GCW assertion.
