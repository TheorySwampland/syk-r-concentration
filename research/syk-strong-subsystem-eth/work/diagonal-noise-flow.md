# Exact diagonal flow under quartic disorder noise

Status: the local stochastic generator, the uniform central-eigenstate diffusion bound, and the localized stationary identity below have complete derivations, not yet independently reviewed. They give an additional constraint on exact eigenstates of the iid quartic ensemble. No bound on the largest local diagonal amplitude follows yet.

The later [Gaussian cutoff theorem](ou-degeneracy-cutoff.md) proves OU noncollision and removes the degeneracy/norm cutoff boundary for bounded smooth moments using the global codimension-two result. It does not imply squared-gap integrability or remove boundaries introduced by separate typical-event restrictions or discontinuous selectors.

The [entry](../ENTRY.md), current [report](../output/report.md), and [handoff](../output/handoff.md) were reread. This continuation uses the [high Hermite-rank selection rule](hyperpfaffian-dephasing.md) and the established [quartic-square operator estimate](quartic-square-channel.md), without repeating the polynomial-normalization audit.

## Setup

Let $V_I=\Gamma_I/\sqrt M$, $M=\binom N4$, and

$$
H(J)=\sum_{|I|=4}J_IV_I,
\qquad
dJ_I=-J_I\,dt+\sqrt2\,dB_I.
$$

The coefficient process is stationary standard Gaussian Ornstein–Uhlenbeck noise, with generator

$$
\mathcal L=\sum_I\partial_I^2-\sum_IJ_I\partial_I.
$$

All matrix objects are restricted to the positive-parity sector. Write $P_j=|\psi_j\rangle\langle\psi_j|$ for an ordered simple eigenprojector and

$$
R_j=\sum_{k\ne j}\frac{P_k}{E_j-E_k},
\qquad
\Sigma_4(X)=\sum_I V_IXV_I.
$$

The reduced resolvent has the sign convention $R_j=(E_j-H)^{-1}$ on $\operatorname{Ran}(I-P_j)$.

Define the symmetric nonnegative transition weights

$$
c_{jk}=\sum_I|\langle\psi_k,V_I\psi_j\rangle|^2
=\operatorname{Tr}(P_k\Sigma_4(P_j)).
\tag{1}
$$

Because $\sum_IV_I^2=I$,

$$
c_{jk}=c_{kj},\qquad\sum_kc_{jk}=1.
$$

These weights are the conditional matrix-element covariance of the new independent Gaussian noise at the realized Hamiltonian. No independent-entry matrix-noise approximation is made.

## Uniform motion of every central eigenprojector

Fix $E_*<\infty$. With probability at least $1-Ce^{-cN}$, simultaneously for every eigenstate with $|E_j|\le E_*$,

$$
\boxed{
\mathscr R_j:=\sum_{k\ne j}\frac{c_{jk}}{(E_j-E_k)^2}
\ge\frac N{64}\left(1-\frac C{\sqrt N}\right).
}
\tag{2}
$$

This is a statement about exact eigenstates, with no averaging over their index. No inverse-gap moment or level-repulsion estimate is needed: the inequality is pointwise on the almost-sure simple-spectrum event.

Its stochastic meaning is

$$
\sum_I\|\partial_IP_j\|_{\mathrm{HS}}^2=2\mathscr R_j,
\qquad
\frac{d}{dt}\langle M_{P_j}\rangle_{\mathrm{HS}}=4\mathscr R_j,
\tag{3}
$$

where $M_{P_j}$ is the matrix martingale part of the stopped eigenprojector process. The Hilbert–Schmidt norm here is the ordinary trace norm of the rank-one matrix expression, not normalized by the Hilbert-space dimension. Thus the instantaneous martingale quadratic-variation rate is at least $(1-o(1))N/16$ for every central eigenprojector.

In contrast, the eigenvalue carré-du-champ is

$$
\Gamma(E_j)=\sum_I(\partial_IE_j)^2=c_{jj}\le\frac C{N^2}.
\tag{4}
$$

Equations (2)–(4) describe rapid instantaneous orientation motion with small eigenvalue martingale noise. They are not a finite-time stability theorem: the drift, the central-band stopping condition, and the evolution of the coefficients still matter over a time interval.

### Transition-frame bound

The deterministic quartic coefficient estimate established through the supplied fermionic reduced-density-matrix bound is

$$
\sum_{|I|=4}|\langle v,\Gamma_Iu\rangle|^2
\le C N^2\|v\|^2\|u\|^2.
$$

See the even-degree input and dual form in [cubic-frame-concentration.md](cubic-frame-concentration.md). Dividing by $M$ gives, for every unit vector $u$,

$$
\|\Sigma_4(|u\rangle\langle u|)\|\le\frac C{N^2}.
\tag{5}
$$

In particular $c_{jk}\le C/N^2$ for all pairs of eigenstates, and

$$
\sum_{k\ne j}c_{jk}=1-c_{jj}=1-O(N^{-2})
\tag{6}
$$

uniformly. The eigenvectors may depend on every original quartic coefficient; this deterministic estimate needs no independence from the realized Hamiltonian.

### Uniform quartic-noise energy-transfer variance

Let

$$
Q=M^{-1}\sum_IJ_I^2,
\qquad R_4=\mathsf P_4(H^2),
\qquad H^2=QI+R_4+\mathsf P_8(H^2).
$$

The quartic conjugation channel has scalar multiplier on degree $s$,

$$
\lambda_s=\frac1M\sum_{r=0}^4(-1)^r
\binom sr\binom{N-s}{4-r}.
$$

For fixed $s$, $\lambda_s=1-8s/N+O_s(N^{-2})$, so

$$
\lambda_4=1-32/N+O(N^{-2}),
\qquad
\lambda_8=1-64/N+O(N^{-2}).
$$

Consequently the exact channel identity is

$$
\begin{aligned}
\Sigma_4((H-E)^2)
={}&\lambda_8H^2-2E\lambda_4H+E^2I\\
&+(\lambda_4-\lambda_8)R_4+(1-\lambda_8)QI.
\end{aligned}
\tag{7}
$$

For an eigenstate at $E_j$, its expectation equals

$$
\begin{aligned}
\sum_kc_{jk}(E_k-E_j)^2
={}&(1-\lambda_8)Q
+(\lambda_4-\lambda_8)\langle R_4\rangle_j\\
&+(1-2\lambda_4+\lambda_8)E_j^2.
\end{aligned}
\tag{8}
$$

The prior quartic-square theorem gives $\|R_4\|\le C/\sqrt N$ with failure $Ce^{-cN}$, for any sufficiently large even number of Majoranas, hence on the specified subsequence as well. Intersect this with the chi-square event $|Q-1|\le CN^{-3/2}$. Equation (8) then proves

$$
\boxed{
N\sum_kc_{jk}(E_k-E_j)^2
=64+O_{E_*}(N^{-1/2})
}
\tag{9}
$$

uniformly over all central eigenstates. Cauchy–Schwarz applied to the two nonnegative sums gives

$$
\left(\sum_{k\ne j}c_{jk}\right)^2
\le
\left(\sum_{k\ne j}\frac{c_{jk}}{(E_j-E_k)^2}\right)
\left(\sum_{k\ne j}c_{jk}(E_j-E_k)^2\right).
$$

Together with (6) and (9), this proves (2).

The same calculation gives a useful participation statement. For any fixed $w>8$,

$$
\sum_{\substack{k\ne j\\|E_k-E_j|\le w/\sqrt N}}c_{jk}
\ge1-\frac{64}{w^2}-o(1).
\tag{10}
$$

Since each summand is at most $C/N^2$, this positive transition weight is spread over at least $c_wN^2$ target eigenstates in the indicated window. This concerns the actual noise matrix elements between exact eigenstates; it is not merely an eigenvalue-count estimate.

## Exact correlated-noise projector generator

The following identities are local on the simple-spectrum locus. They are valid for a process stopped while its coefficient norm remains bounded and the relevant spectral gaps stay positive. Write $P=P_j$, $R=R_j$, and $\Sigma=\Sigma_4$.

For a deterministic matrix direction $V$, standard differentiation of the normalized eigenvector equation gives

$$
P'[V]=RVP+PVR,
$$

and

$$
\begin{aligned}
\frac12P''[V,V]
={}&RVRVP+PVRVR+RVPVR\\
&-\langle V\rangle_j(R^2VP+PVR^2)
-\langle VR^2V\rangle_jP.
\end{aligned}
\tag{11}
$$

One derivation uses $\psi'=RV\psi$ and

$$
\psi''=2RVRV\psi-2\langle V\rangle_jR^2V\psi
-\langle VR^2V\rangle_j\psi.
$$

The radial derivative of an eigenprojector is zero: locally $P_j(tJ)=P_j(J)$ for positive $t$. Thus the $-J\cdot\nabla$ part of the OU generator contributes no projector drift. Summing (11) over $V=V_I$ yields

$$
\boxed{
\begin{aligned}
\mathcal LP=2\big[{}
&R\Sigma(R)P+P\Sigma(R)R+R\Sigma(P)R\\
&-R^2\Sigma(P)P-P\Sigma(P)R^2
-\operatorname{Tr}(R^2\Sigma(P))P\big].
\end{aligned}
}
\tag{12}
$$

The corresponding local eigenvalue generator is

$$
\mathcal LE_j=-E_j+2\sum_{k\ne j}\frac{c_{jk}}{E_j-E_k}.
$$

No unconditioned expectation of these inverse-gap terms is asserted.

### Positive pair drift and the coherent remainder

Let $a_j=\operatorname{Tr}(AP_j)$, with $A$ any fixed Hermitian observable. The diagonal part of (12) produces

$$
\mathcal La_j
=2\sum_{k\ne j}\frac{c_{jk}(a_k-a_j)}{(E_j-E_k)^2}
+\operatorname{Tr}(A\mathcal K_j),
\tag{13}
$$

where the exact Hermitian off-diagonal remainder is

$$
\begin{aligned}
\mathcal K_j={}&2\big[R\Sigma(R)P+P\Sigma(R)R
-R^2\Sigma(P)P-P\Sigma(P)R^2\big]\\
&+2\left[R\Sigma(P)R
-\sum_{k\ne j}\frac{c_{jk}}{(E_j-E_k)^2}P_k\right].
\end{aligned}
\tag{14}
$$

The first term of (13) has the sign of a Markov averaging drift: it is nonpositive at a maximum of the diagonal values. The remainder has no established sign or smaller scale for the quartic ensemble. Replacing the noise covariance by isotropic matrix-entry covariance would remove terms that are present in (12) and (14). Consequently the uniform rate (2) cannot be inserted into a closed eigenvector moment-flow equation for $a_j$ without controlling this coherent contribution.

## Local diagonal noise and the gap denominator

For $a=\operatorname{Tr}(AP)$, put $u=RA\psi_j$. Its derivative is

$$
\partial_Ia=2\operatorname{Re}\langle u,V_I\psi_j\rangle.
$$

The exact carré-du-champ is

$$
\boxed{
\Gamma(a)
=2\langle u,\Sigma(P)u\rangle
+2\operatorname{Re}\operatorname{Tr}\big[(PAR)\Sigma(PAR)\big].
}
\tag{15}
$$

The second term retains the complex cross covariance of the matrix elements. In particular

$$
\Gamma(a)\le4\langle u,\Sigma(P)u\rangle
\le\frac C{N^2}
\sum_{k\ne j}\frac{|A_{kj}|^2}{(E_j-E_k)^2}.
\tag{16}
$$

When $A^2=I$, this implies

$$
\Gamma(a)\le\frac{C(1-a^2)}{N^2\,\mathrm{gap}_j^2},
\qquad
\mathrm{gap}_j=\min_{k\ne j}|E_j-E_k|.
\tag{17}
$$

Equations (2) and (16) are deliberately different. A projector can rotate rapidly in directions invisible to one local observable. A lower bound on its total rotation rate therefore gives no lower or upper bound on that observable's value.

## Stationarity with its boundary term retained

Almost-sure simplicity makes the local formulas meaningful, but it does not establish integrability of their inverse-gap denominators. For a smooth cutoff $\chi$ compactly supported inside the simple-spectrum locus, Gaussian integration by parts gives the safe identity

$$
\boxed{
\mathbb E\big[\chi(a\mathcal La+\Gamma(a))\big]
=-\mathbb E\big[a\,\nabla\chi\cdot\nabla a\big].
}
\tag{18}
$$

The right-hand side is the boundary contribution from removing the cutoff. It cannot be set to zero merely because the degeneracy set has probability zero. The subsequent Gaussian cutoff theorem supplies the required vanishing boundary for bounded observables smooth on the simple locus; its stronger codimension input is essential. Separate inverse-gap terms need not become integrable.

The high-rank character survives every odd power: for odd $q$, $a_j^q$ has no Gaussian chaos below $p=(N-2)/4$. **If additionally** $a_j^q$ belongs to Gaussian Sobolev space, the chaos Dirichlet inequality and (16) imply the necessary susceptibility bound

$$
\boxed{
p\,\mathbb E a_j^{2q}
\le\frac{Cq^2}{N^2}
\mathbb E\left[
a_j^{2q-2}\sum_{k\ne j}\frac{|A_{kj}|^2}{(E_j-E_k)^2}
\right],\qquad q\text{ odd}.
}
\tag{19}
$$

This is explicitly conditional on regularity; it is not used in the unconditional theorem (2). The right-hand side retains the susceptibility to nearby levels. Without a useful upper bound on that susceptibility, (19) cannot suppress the diagonal tails. Microscopic gaps make the crude gap-only version (17) ineffective.

The unconditional finite-noise inequality from [hyperpfaffian-dephasing.md](hyperpfaffian-dephasing.md) remains valid without any gradient assumption. In particular, it applies to every bounded odd function of $a_j$, including the signed exceptional-state label $\operatorname{sgn}(a_j)\mathbf1_{\{|a_j|>\varepsilon\}}$. Thus such a label must decorrelate under Gaussian noise on time scale $N^{-1}$ relative to its own probability mass, but this does not bound that probability mass.

## Consequence for the target

The full iid quartic law forces every exact central eigenprojector to have large instantaneous disorder susceptibility, with an explicit rate $N/64$ in (2). Its noise transition weight cannot sit on a small number of states: a positive fraction occupies at least order $N^2$ targets within an energy window of width order $N^{-1/2}$. These are uniform microscopic constraints, consistent with and complementary to the exact high-Hermite-rank decorrelation.

The local amplitude problem remains open because the correlated quartic covariance produces the coherent drift (14), so the positive pair drift is not a closed evolution for diagonal moments. The retained susceptibility in (19) still has no useful established upper bound. The degeneracy cutoff is now handled for bounded smooth moments, but the quantitative drift comparison and any typical-event or selector boundary remain. Fast disorder motion alone does not imply thermal amplitudes.
