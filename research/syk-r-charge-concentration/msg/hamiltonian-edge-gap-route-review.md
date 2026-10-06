# Hamiltonian edge-gap review

Date: 2026-10-06. Reviewer: Lacia (`/root/higher_critical_probe/replay`). **PASS for the complete final [source](hamiltonian-edge-gap-route.md)** at SHA-256 `601f7184e4d12625f393aee0dc77254f13e76ab886a32d84c9576d1db5109206`. No further correction is required.

For every fixed odd $q\ge3$, the argument gives a deterministic outside-window sequence $p_N$ with expected relative bottom eigenvalue $O_q(N^{-1})$, convergence to zero in probability, and the stated exponential tail at each fixed positive threshold. The prescribed-charge theorem is valid under its separate generic GCW hypothesis on the core of dimension $2p$. Neither theorem supplies or refutes RC. In particular the unconditional theorem does not locate its chosen sequence at a prescribed bulk filling, and the conditional estimate does not rule out every positive filling-dependent lower bound.

## Binding and independence

This reviewer did not participate in the derivation of the new edge-gap argument. The complete main source was first read after its explicit freeze at hash `908de0e7ef8b2ea638d65f0e5bc4d9de5845803490c44a4064fd692bf939bdc8`. During this audit the author announced two notation refinements, changing the introductory asymptotic remainder to $O_{q,d}(N^{-2})$ and the probability-scale constant to $O_{q,a}(\log N/N)$. Root also identified the location paragraph's imprecise phrase “Assuming RC”; the author changed it to “Assuming core GCW.” This correctly retains the actual local hypothesis, since isolated odd-dimensional RC does not by itself imply GCW. These three changes were checked, and this verdict is bound only to the final hash above.

Prior exposure is disclosed: the contributor `casimir_form` is a child in this reviewer's existing agent tree, and automatic agent summaries exposed its conclusion and that of its probability helper. This is an independent whole-source audit, not a blind-discovery claim. Neither contributor was used as an independent checker, and their separate contributor report was not opened or used as a premise.

One uninvolved checker, `/root/upstream_map/semistable_review/tangent_check`, independently audited the measurable selection, conditional Gaussian law, incoming conjugation, positive Gram matrix, moment-generating function, and tail constants. It confirmed no prior involvement in this derivation and returned PASS at the final source hash. Its earlier task concerned an unrelated exterior-pencil tangent argument. This component check supplements the complete audit below.

All three directly bound archive files were read in full and rehashed:

| Source or completed review | SHA-256 |
| --- | --- |
| [Hamiltonian route](hamiltonian-gap-route.md) | `849bd7834fed5a5dc1e9ec5a401cf560689ee0504674e36ba6c3afe05dd2d112` |
| [Hamiltonian whole-source review](hamiltonian-gap-route-review.md) | `70dfd439765adcab5710c54034fcf2da77b4e7ad9a8f023705863fe71d562598` |
| [BGG structure](bgg-global-structure.md) | `82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021` |

Their stated historical scope is accurate. The earlier independent-core argument forces a constant displacement below the scalar mean, without making the relative bottom eigenvalue vanish. Its dense-sign and disjoint-volume constructions remain separate positive results. The BGG source shows that the universal supersymmetry relations alone permit wide cohomology. None of those observations is substituted for the new edge estimate. The new proof is self-contained and imports no external probability inequality; no fresh audit of the transitive rectangular matrix-tail theorem used in the older dense-sign result is needed or claimed. The reported bounded archive search is not interpreted as an exhaustive novelty theorem.

Verification here was analytic plus source-hash checking. No numerical matrix, coefficient trial, character computation, historical certificate replay, external lookup, source edit, aggregate edit, or commit was performed. Only this new report was written, using the Markdown style skill.

## Actual Hamiltonian and core degree

With $L_I=e_I\wedge-$, the sums $\sum_{|I|=q}L_IL_I^\dagger$ and $\sum_{|I|=q}L_I^\dagger L_I$ on degree $p$ count respectively occupied and empty $q$-sets. They are the scalar operators $\binom pqI$ and $\binom{N-p}{q}I$. Independence and covariance of the actual coefficients therefore give

$$
\mathbb EH_{N,p}=vA_{N,p}I,
\qquad A_{N,p}=\binom pq+\binom{N-p}{q}.
$$

No replacement of the incoming and outgoing maps by independent matrices is made. Oddness gives $Q^2=0$. The Rayleigh identity identifies the zero eigenspace with $\ker Q\cap\ker Q^\dagger$, which represents the actual cohomology quotient orthogonally, including every incoming boundary.

For every core dimension $M$, reduction of $(1+t)^M$ modulo $1+t^q$ gives the alternating Euler sums of the degree-$q$ residue complexes. If all sums vanished, $1+t^q$ would divide $(1+t)^M$. But $\zeta=e^{i\pi/q}$ is a root of the former and satisfies $1+\zeta\ne0$, contradicting that divisibility. Thus every core coefficient has nonzero cohomology somewhere. This includes $M<q$ and the zero-dimensional core.

Each exterior multiplication map attains its maximal rank on a nonempty Zariski open subset of the same affine coefficient space. Their finite intersection is nonempty, because that space is irreducible. All cohomology dimensions are consequently constant there. Defining $h_M$ as the least occupied degree on that intersection gives a deterministic integer, independent of a Gaussian sample. The exceptional set is contained in a proper complex algebraic set, hence has Gaussian probability zero. When the coefficient space has dimension zero, the assertion is immediate instead.

Top-wedge duality descends to a perfect pairing between degrees $h$ and $M-h$: incoming images and complementary outgoing kernels are annihilators of each other. Generic support is therefore symmetric, proving $h_M\le\lfloor M/2\rfloor$. For the lower bound, the sum of $b=\lfloor M/q\rfloor$ disjoint $q$-volumes has tensor-product cohomology supported in $[b,M-b]$. The remaining modes are spectators. Generic differential ranks are at least those of this witness, so generic cohomology vanishes in every degree below $b$. This proves the claimed lower bound without any concentration hypothesis.

The measurable choice is valid. On degree $h_M$, the harmonic projector can be written

$$
P_0(C_0)=\lim_{k\to\infty}(I+kH_0(C_0))^{-1}.
$$

It is Borel measurable as a pointwise limit of continuous matrix functions. Partitioning by the first exterior basis vector whose projection is nonzero, then normalizing that projection, produces a Borel harmonic unit vector. The null exceptional set can be assigned an arbitrary unit vector in the same degree. Conditioning on $C_0$ fixes this vector and leaves all external Gaussian coefficients independent with their original law.

## Almost full core and expectation

Take $K=q+1$, $M=N-K$, and $p_N=h_M$. Since $p_N\le M/2$,

$$
2p_N-N\le-K<-q.
$$

Thus this deterministic degree is strictly outside the closed target window, without assuming where generic core cohomology starts. With all spectators empty, $u=\psi\otimes1$ is killed by both core operators. Every external incoming term also kills it because that term contracts a nonempty spectator set. The actual Rayleigh quotient is therefore exactly the squared norm of the external outgoing action; no core-external cross term remains.

On the fixed core degree, the full empty-projector sum is $\binom{N-p_N}{q}$ and the core empty-projector sum is $\binom{M-p_N}{q}$. Subtracting gives the deterministic conditional mean $vT_N$ stated in the source. This calculation applies equally to a harmonic superposition.

For $n=N-p_N$ one has $n-K=M-p_N\ge0$. Pascal telescoping, with the zero convention for out-of-range binomials, gives

$$
T_N=\sum_{j=0}^{K-1}\binom{n-j-1}{q-1}
\le K\binom{n-1}{q-1}.
$$

The domain $N\ge2q+1$ and the upper bound on $p_N$ imply $n\ge(N+K)/2\ge q$, so $\binom nq>0$. Therefore

$$
0\le\eta_N=\frac{T_N}{A_{N,p_N}}
\le\frac{qK}{n}\le\frac{2qK}{N+K}.
$$

The variational inequality $\lambda_{\min}\le\langle u,Hu\rangle$ and conditioning prove the expected relative-edge estimate. Nonnegativity makes Markov's inequality sufficient for convergence to zero in probability. This step alone does not give a probability tending to one at a fixed multiple of the $N^{-1}$ scale, and the source correctly avoids that assertion.

## Positive Gram law and tail

Conditional on the core, the remaining coefficient map for empty spectators is complex linear. If $B$ is its positive coefficient Gram matrix, then $\operatorname{Tr}B=T_N$ and

$$
R/v\stackrel{\mathrm{law}}=\sum_j\lambda_j|z_j|^2,
\qquad \lambda_j\ge0,
\qquad \sum_j\lambda_j=T_N.
$$

Unitary invariance of the standard circular Gaussian proves this law. No independence between the core and the eigenvalues of $B$ is needed, since the calculation is conditional. For each standard circular $z$, $|z|^2$ is a mean-one exponential, so its moment-generating function is $(1-s)^{-1}$ for $s<1$.

More generally, if $\operatorname{Tr}B\le L$ for a deterministic positive $L$, every eigenvalue is at most $L$, and

$$
\log\mathbb E_{\rm ext}\exp\left(\frac{R}{2vL}\right)
=\sum_j-\log\left(1-\frac{\lambda_j}{2L}\right)
\le\frac{\operatorname{Tr}B}{L}\le1.
$$

Here $-\log(1-x)\le2x$ on $[0,1/2]$ supplies exactly the stated constants. With $L=T_N$, exponential Markov gives $\Pr(R\ge2vT_N(1+t)\mid C_0)\le e^{-t}$ for $t\ge0$. Directly applying the same bound at $\varepsilon vA_{N,p_N}$, and using the trivial bound one when needed, gives the displayed $\min\{1,e^{1-\varepsilon/(2\eta_N)}\}$ for every positive threshold. The estimate on $\eta_N$ gives the denominator $4qK$ in the final exponent, with the inequality in the correct direction.

All estimates are uniform in the core, so integration preserves them. Taking $t=a\log N$ yields the stated probability at least $1-N^{-a}$ at relative threshold $2\eta_N(1+a\log N)$, hence scale $O_{q,a}(\log N/N)$. If $T_N=0$, the nonnegative Rayleigh quotient has conditional mean zero and is zero almost surely; expressions dividing by it are appropriately omitted.

The event of a positive constant relative lower bound simultaneously at all outside degrees is contained in its event at the deterministic degree $p_N$. Its probability is therefore bounded by the stated exponentially decaying expression. This conclusion concerns the Gaussian ensemble and does not exclude exceptional deterministic coefficients with stronger gaps.

## Degree location

The bounds on $h_M$ give the unconditional filling interval in the source, with subsequential limits in $[1/q,1/2]$. They do not determine a limit or a prescribed filling. If a limit strictly below one half occurred, the vanishing-edge theorem would apply along that bulk sequence; the source does not assert that such a sequence has been established.

Under generic GCW for the core of dimension $M$, its generic nonzero degree must additionally satisfy $(M-q)/2\le h_M\le M/2$. Substituting $M=N-q-1$ gives precisely the fixed-width band below the full window. This is a conditional location statement; neither existence of $p_N$ nor its relative-edge bound needs that hypothesis. The final wording correctly says core GCW, without substituting isolated odd-dimensional RC.

## Prescribed charge and shared coefficient

Under the second theorem's assumptions, $M=2p$ and core GCW give $p-q/2\le h_M\le p$. Thus the integer $j=p-h_M$ lies in $[0,\lfloor q/2\rfloor]$, which fits among the $N-2p>q$ spectator modes. A fixed occupation set $J$ of that size pads the measurable harmonic vector to degree $p$ and leaves both core actions zero.

Occupied and empty projector counting now gives the exact conditional mean

$$
v\left[A_{N,p}-\binom{h_M}{q}-\binom{2p-h_M}{q}\right].
$$

Discrete convexity of the binomial sequence, whose second forward difference is $\binom r{q-2}\ge0$, makes the two core terms sum to at least $2\binom pq$. Hence the mean is at most $vD_{N,p}$. The assumptions $p\ge q$ and $N-2p>q$ ensure $D_{N,p}>0$ and $A_{N,p}>0$.

The stronger Gaussian conclusion also holds for the actual shared coefficients. Group an external coefficient by its nonempty spectator support $S$. In the outgoing action it can be active only if $S\subset W\setminus J$, with spectator output $J\cup S$. In the incoming action it can be active only if $S\subset J$, with output $J\setminus S$. Different $S$ give orthogonal outputs within each action. No nonempty $S$ is active in both actions, so the active coefficient groups are disjoint.

Incoming terms are linear in the conjugated coefficients. Conjugating the entire incoming active set preserves the joint independent circular Gaussian law, including independence from the outgoing active set and from the conditioned core. Thus the Rayleigh quotient is one positive Gaussian quadratic-form law with Gram trace at most $D_{N,p}$, rather than an unsupported independent-matrix surrogate. Applying the preceding moment bound with $L=D_{N,p}$ proves both displayed prescribed-charge inequalities with exactly the claimed constants.

For fixed $d>q/2$, write $x=N/2$ and $p=x-d$. The binomial polynomial expansion is

$$
\binom{x\pm d}{q}
=\frac1{q!}\left[x^q+\left(\pm qd-\frac{q(q-1)}2\right)x^{q-1}+O_{q,d}(x^{q-2})\right].
$$

Taking the difference over the sum gives $d_{N,p}=qd/x+O_{q,d}(x^{-2})=2qd/N+O_{q,d}(N^{-2})$, along the stated integer-compatible sequence. For $p/N\to\alpha\in(0,1/2)$, the leading degree-$q$ terms instead give exactly $g_q(\alpha)>0$. Expanding its odd numerator and even denominator about one half yields $g_q(1/2-\delta)=2q\delta+O_q(\delta^3)$.

Finally, if a nonnegative relative eigenvalue is at least $c$ with probability tending to one, its expectation is at least $c(1-o(1))$. Combining with the expected upper bound proves $c\le g_q(\alpha)$ without requiring uniform integrability. This condition leaves smaller positive constants possible at a fixed bulk filling. All prescribed-charge statements retain the independent core GCW premise.

## Final scope

**Complete final source: PASS at SHA-256 `601f7184e4d12625f393aee0dc77254f13e76ab886a32d84c9576d1db5109206`.** The deterministic generic degree, measurable selection, actual shared-coefficient model, expectation estimate, positive-Gram tail, conditional location, prescribed-charge bound, asymptotic constants, and probability quantifiers are valid.

The obstruction is to a positive relative constant uniform over the entire outside region in the Gaussian ensemble. It leaves open a strictly positive degree-sensitive gap whose relative size vanishes near the window, and it provides no cohomology-vanishing or nonvanishing certificate for the full $N$-mode form. The earlier explicit block gaps remain unaffected. No new RC range, generic RC counterexample, or all-dimensional resolution is established.
