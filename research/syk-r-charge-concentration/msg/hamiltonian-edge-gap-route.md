# A vanishing relative Hamiltonian edge outside the window

Date: 2026-10-06. Author: Lacia. Status: analytic source prepared for independent whole-source review. The Markdown style skill is applied. No numerical matrix trial, historical certificate replay, input edit, or aggregate edit is used.

## Result and scope

For each fixed odd $q\ge3$, the actual Gaussian exterior Hamiltonian has a deterministic sequence of degrees $p_N$ strictly below the proposed central cohomology window for which

$$
\mathbb E\frac{\lambda_{\min}(H_{N,p_N})}{\mu_{N,p_N}}=O_q(N^{-1}),
\qquad
\frac{\lambda_{\min}(H_{N,p_N})}{\mu_{N,p_N}}\longrightarrow0
\quad\text{in probability}.
$$

There is also an explicit exponential tail at every fixed positive relative threshold. Therefore a positive constant relative lower gap, uniform over all degrees outside the window, cannot hold with high probability for this Gaussian ensemble. This strengthens the accepted failure of vanishing relative scalar error: it controls the bottom eigenvalue itself.

The sequence $p_N$ is defined by the generic cohomology of a core missing $q+1$ modes. Its precise location is not assumed known. If GCW holds for those cores, then $p_N=N/2-O_q(1)$. A second, conditional theorem targets any prescribed degree just outside the window: assuming GCW in core dimension $2p$, its expected relative lower edge is at most

$$
\frac{\binom{N-p}{q}-\binom pq}
{\binom{N-p}{q}+\binom pq}.
$$

For $p=N/2-d$ with fixed $d>q/2$, this is $2qd/N+O_{q,d}(N^{-2})$. For fixed $p/N\to\alpha<1/2$, it instead approaches a positive function. A constant depending on a fixed bulk filling remains possible. A positive absolute eigenvalue, or a relative lower bound tending to zero near the window, remains compatible with every result here. These theorems neither prove nor refute RC.

## Archive boundary

The bounded archive check covered the accepted [Hamiltonian route](hamiltonian-gap-route.md), its [whole-source review](hamiltonian-gap-route-review.md), the Hamiltonian limitation in [BGG structure](bgg-global-structure.md), and a targeted search of current messages and upstream work for the independent-core and lower-edge arguments. The relevant immutable bindings are:

| Source | SHA-256 |
| --- | --- |
| Hamiltonian route | `849bd7834fed5a5dc1e9ec5a401cf560689ee0504674e36ba6c3afe05dd2d112` |
| Hamiltonian whole-source review | `70dfd439765adcab5710c54034fcf2da77b4e7ad9a8f023705863fe71d562598` |
| BGG structure | `82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021` |

The accepted core argument used a core of dimension $\min(p,N-p)$, ensuring that a harmonic vector in any core degree could be padded to a preassigned $p$. It forced a constant downward displacement from the scalar mean, without forcing the relative bottom eigenvalue to vanish. The new argument reverses that choice: use an almost full core and choose an outside charge from its deterministic generic profile. The conditional version subsequently recovers a prescribed charge.

The dense-sign estimate, discarded-positive-term normal-order estimate, disjoint-volume gap, and supersymmetry-only obstruction are prior results. No new estimate from those methods is claimed. All probability estimates below are proved directly for the actual coefficient vector, without an additional external probability theorem.

## Actual coefficient model

Let $V=\mathbb C^N$ have its standard Hermitian structure, and let

$$
C=\sum_{|I|=q}c_Ie_I,\qquad Q=C\wedge-,
\qquad H=QQ^\dagger+Q^\dagger Q,
$$

where the $c_I$ are independent circular complex Gaussians with $\mathbb E|c_I|^2=v>0$. The same coefficients occur in both terms of $H$. Their variance may depend on $N$; all relative estimates are unchanged.

For $H_{N,p}=H|_{\Lambda^pV}$, put

$$
A_{N,p}=\binom pq+\binom{N-p}{q},
\qquad \mu_{N,p}=vA_{N,p}.
$$

Out-of-range binomial coefficients are zero. Summing the occupied and empty $q$-set projectors gives $\mathbb EH_{N,p}=\mu_{N,p}I$. Oddness gives $Q^2=0$, and finite-dimensional Hodge decomposition identifies $\ker H_{N,p}$ with the actual quotient

$$
H_C^p=\ker(C\wedge:\Lambda^pV\to\Lambda^{p+q}V)
\big/\operatorname{im}(C\wedge:\Lambda^{p-q}V\to\Lambda^pV).
$$

The target GCW assertion is generic vanishing when $|2p-N|>q$. The Rayleigh identity is

$$
\langle u,H_{N,p}u\rangle=\|Qu\|^2+\|Q^\dagger u\|^2.
$$

Throughout the unconditional theorem take $N\ge2q+1$, so the means used below are positive.

## Deterministic generic core degree

Fix a core dimension $M$. For every core form $C_0\in\Lambda^q\mathbb C^M$, some cohomology is nonzero. Indeed, the residue Euler indices are the coefficients of the remainder of $(1+t)^M$ modulo $1+t^q$. If they all vanished, $1+t^q$ would divide $(1+t)^M$. Evaluation at $\zeta=e^{i\pi/q}\ne-1$ makes that impossible. An acyclic complex would have all these indices zero.

For each degree, the matrix of multiplication by $C_0$ has polynomial entries in its coefficients. Its maximum rank is achieved on a nonempty Zariski open set. Intersecting these finitely many open sets gives one nonempty open set on which every rank, and hence every cohomology dimension, is constant. Define $h_M$ to be the least degree with nonzero cohomology on this generic open set. This is a deterministic integer depending only on $(M,q)$. A Gaussian core belongs to that set with probability one.

The top exterior pairing induces perfect pairings

$$
H_{C_0}^h\times H_{C_0}^{M-h}\longrightarrow\mathbb C.
$$

This follows by identifying the orthogonal complement of an incoming image with the complementary outgoing kernel under the top pairing. Consequently the generic support is symmetric, and

$$
h_M\le\lfloor M/2\rfloor.
$$

There is also the elementary generic lower bound

$$
\lfloor M/q\rfloor\le h_M.
$$

To prove it, take the sum of $b=\lfloor M/q\rfloor$ disjoint $q$-volumes, with any remaining modes as spectators. Each volume complex has cohomology in degrees $1,\ldots,q-1$. The tensor product therefore has support in $[b,M-b]$. Generic cohomology dimensions are no larger than those of this witness, because all differential ranks are maximal generically. This lower bound locates $h_M$ in a bulk range but does not place it within a fixed distance of $M/2$.

For a Gaussian core, choose a harmonic unit vector $\psi(C_0)\in\Lambda^{h_M}\mathbb C^M$ measurably. One concrete choice is the normalized first nonzero projected exterior basis vector under the degree-$h_M$ harmonic projector. Spectral projections of finite Hermitian matrices are measurable. The Gaussian-null exceptional set may be assigned an arbitrary vector, since it does not affect any estimate.

## An almost full core

Set

$$
K=q+1,\qquad M=N-K,\qquad p_N=h_M.
$$

Split $V=V_0\oplus W$, with $\dim V_0=M$ and $\dim W=K$. The coefficients supported entirely in $V_0$ define $C_0$; all remaining coefficients are independent of it. Take

$$
u=\psi(C_0)\otimes1\in\Lambda^{p_N}V,
$$

so all spectator modes are empty. The core contributions $Q_0u$ and $Q_0^\dagger u$ vanish. Every external term in $Q^\dagger u$ vanishes as well, because it contracts at least one empty spectator mode. Thus the Rayleigh quotient $R=\langle u,H_{N,p_N}u\rangle$ is the squared norm of the actual external outgoing operator on $u$.

The degree is strictly outside the window:

$$
2p_N-N\le M-N=-K<-q.
$$

Conditioning on the core, the full empty-set projector sum minus the core empty-set projector sum gives

$$
\mathbb E_{\rm ext}R=vT_N,
\qquad
T_N=\binom{N-p_N}{q}-\binom{M-p_N}{q}.
$$

This holds for every selected harmonic vector, including superpositions, because each summed projector operator is scalar on the fixed core degree. In particular $T_N$ is deterministic.

Write $n=N-p_N$. Then $n-K=M-p_N\ge0$, and binomial telescoping gives

$$
T_N=\sum_{j=0}^{K-1}\binom{n-j-1}{q-1}
\le K\binom{n-1}{q-1}.
$$

As $A_{N,p_N}\ge\binom nq>0$ and $n\ge(N+K)/2$, it follows that

$$
\boxed{
\eta_N:=\frac{T_N}{A_{N,p_N}}
\le\frac{qK}{N-p_N}
\le\frac{2qK}{N+K}.}
$$

The variational principle and conditioning therefore prove

$$
\boxed{
\mathbb E\frac{\lambda_{\min}(H_{N,p_N})}{\mu_{N,p_N}}
\le\eta_N.}
$$

Markov's inequality already yields convergence to zero in probability. It does not by itself give probability $1-O(N^{-1})$ at a threshold shrinking like $N^{-1}$. The next estimate specifies the stronger probability statement actually available.

## Direct Gaussian tail

Condition on the core and $\psi$. The outgoing coefficient map is linear in the remaining independent circular Gaussian coefficients, so

$$
R/v\ \stackrel{\rm law}{=}\ \sum_j\lambda_j|z_j|^2,
\qquad \lambda_j\ge0,\quad\sum_j\lambda_j=T_N,
$$

where $z_j$ are independent standard circular complex Gaussians. These $\lambda_j$ are the eigenvalues of the coefficient Gram matrix; they need not be independent of the core. Their sum is fixed, and each is at most $T_N$.

For $T_N>0$, the elementary inequality $-\log(1-x)\le2x$ for $0\le x\le1/2$ gives

$$
\log\mathbb E_{\rm ext}\exp\!\left(\frac{R}{2vT_N}\right)
=\sum_j-\log\left(1-\frac{\lambda_j}{2T_N}\right)
\le1.
$$

Hence, for $t\ge0$,

$$
\Pr\!\left(R\ge2vT_N(1+t)\mid C_0\right)\le e^{-t}.
$$

The bound is uniform in the core. After integrating and using $\lambda_{\min}\le R$, it proves

$$
\boxed{
\Pr\!\left(\frac{\lambda_{\min}(H_{N,p_N})}{\mu_{N,p_N}}
\ge\varepsilon\right)
\le\min\left\{1,\exp\left(1-\frac{\varepsilon}{2\eta_N}\right)\right\}
\le\min\left\{1,\exp\left(1-\frac{\varepsilon(N+K)}{4qK}\right)\right\}.}
$$

If $T_N=0$, then $R=0$ almost surely and the zero-edge conclusion is immediate; formulas dividing by $T_N$ are simply omitted. For every fixed $a>0$, taking $t=a\log N$ gives

$$
\Pr\!\left(\frac{\lambda_{\min}(H_{N,p_N})}{\mu_{N,p_N}}
\le2\eta_N(1+a\log N)\right)\ge1-N^{-a}.
$$

Thus the proved high-probability scale is $O_{q,a}(\log N/N)$, while the expectation is $O_q(1/N)$.

For any fixed $c>0$, the event that $H_{N,p}\ge c\mu_{N,p}I$ simultaneously at every outside degree is contained in the corresponding event at $p_N$. Its probability therefore tends to zero exponentially. This is a statement about Gaussian probability. It does not exclude specially constructed exceptional coefficient vectors with stronger gaps.

## Location of the outside degree

Unconditionally,

$$
\frac{\lfloor(N-q-1)/q\rfloor}{N}
\le\frac{p_N}{N}\le\frac{N-q-1}{2N}.
$$

The new proof does not determine where within this range the generic core support starts. Any subsequential filling limit lies in $[1/q,1/2]$. If such a limit were below $1/2$, the same theorem would exclude a positive relative lower gap along that bulk sequence. Establishing such a limit is not part of this result; it would also indicate generic cohomology far outside the desired window in the core dimensions.

If GCW holds in the core dimension $M=N-K$, then its nonzero generic degree $h_M$ necessarily satisfies

$$
\frac{M-q}{2}\le h_M\le\frac M2.
$$

Consequently

$$
\frac{N-K-q}{2}\le p_N\le\frac{N-K}{2},
\qquad K=q+1.
$$

This is a band of fixed width just below the allowed window. The statement is conditional only as to location; the existence of the deterministic outside sequence and its vanishing relative spectral edge are unconditional. Assuming core GCW to describe the location of an obstruction to an overly strong proof method is logically consistent: no positive absolute eigenvalue is contradicted.

## A prescribed charge under a core hypothesis

Fix $p\ge q$ with $N-2p>q$, set $M=2p$, and suppose generic GCW holds in dimension $M$ for the same $q$. For a Gaussian core, take its deterministic least harmonic degree $h=h_M$. The hypothesis and duality give

$$
p-q/2\le h\le p.
$$

Choose a spectator occupation set $J$ of size $j=p-h$. This is possible because $0\le j\le\lfloor q/2\rfloor<N-M$. Then $u=\psi\wedge e_J$ has the prescribed degree $p$ and is killed by both core operators. The projector count gives

$$
\mathbb E_{\rm ext}\langle u,H_{N,p}u\rangle
=v\left[A_{N,p}-\binom hq-\binom{2p-h}{q}\right].
$$

Discrete convexity of $r\mapsto\binom rq$ gives

$$
\binom hq+\binom{2p-h}{q}\ge2\binom pq.
$$

Define

$$
D_{N,p}=\binom{N-p}{q}-\binom pq>0,
\qquad d_{N,p}=D_{N,p}/A_{N,p}.
$$

The conditional Rayleigh mean is at most $vD_{N,p}$. The Gaussian tail argument also applies, despite the now nonempty spectator state. To see this with the actual shared coefficients, group every external coefficient by its nonempty spectator support $S$. An outgoing group is active only when $S\subset W\setminus J$; an incoming group is active only when $S\subset J$. These two collections are disjoint. Distinct $S$ give orthogonal spectator outputs within each collection. Hence the Rayleigh quotient is a sum of positive quadratic forms in disjoint Gaussian groups. Conjugating the coefficient variables in incoming groups preserves independent circular Gaussian laws. Its combined positive coefficient Gram matrix has trace at most $D_{N,p}$, so the preceding moment-generating-function proof works with that upper bound.

It follows that

$$
\boxed{
\mathbb E\frac{\lambda_{\min}(H_{N,p})}{\mu_{N,p}}\le d_{N,p},
\qquad
\Pr\!\left(\frac{\lambda_{\min}(H_{N,p})}{\mu_{N,p}}\ge\varepsilon\right)
\le\min\{1,e^{1-\varepsilon/(2d_{N,p})}\}.}
$$

For $p=N/2-d$ with fixed $d>q/2$, along integer-compatible sequences,

$$
d_{N,p}=\frac{2qd}{N}+O_{q,d}(N^{-2}).
$$

Thus every such prescribed near-window sequence has vanishing relative edge if its core dimensions satisfy GCW. For $p/N\to\alpha\in(0,1/2)$ instead,

$$
d_{N,p}\longrightarrow
g_q(\alpha):=
\frac{(1-\alpha)^q-\alpha^q}
{(1-\alpha)^q+\alpha^q}>0.
$$

If a positive lower bound $\lambda_{\min}/\mu\ge c$ holds with probability tending to one along such a sequence, the expectation inequality forces $c\le g_q(\alpha)$. It does not prohibit a smaller positive constant. Near half filling, $g_q(1/2-\delta)=2q\delta+O_q(\delta^3)$; a filling-dependent positive estimate may therefore vanish there without conflicting with this obstruction.

## Remaining gap problem

The new result eliminates a Gaussian proof strategy requiring an $N$-independent positive fraction of the mean uniformly outside the entire window. It does not eliminate a degree-sensitive positive estimate whose relative size tends to zero as the window is approached. Such an estimate would still prove exactness.

Away from half filling, the archive's explicit block Hamiltonians retain quantitative gaps over their established linear charge ranges. Their existence is unaffected by the Gaussian obstruction. No new constructive estimate reaching the exact window is proved here. The bottom eigenvalue may be positive but much smaller than the mean; the present trial states provide upper bounds, not a certificate of zero cohomology or nonzero cohomology in the full $N$-mode problem.
