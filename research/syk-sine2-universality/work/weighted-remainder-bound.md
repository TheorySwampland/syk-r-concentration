# Weighted crossings and actual coupling regularization

Research date: 2026-11-15. Status: quantitative local results and an actual conditional obstruction are derived, pending independent review. The full Gaussian remainder average is not yet bounded.

## What the signed-chi weight accomplishes

Keep the exact common-triple orbit reduction:

\[
H_B(t)=B+tP,\qquad
P=Q_{1234},\qquad
t\sim h_{r,\sigma},\quad r=N-3,\quad \sigma=M^{-1/2}.
\]

Here \(B\) belongs to the actual complement of the quartics containing \(\{1,2,3\}\), and

\[
h_{r,\sigma}(t)=
c_{r,\sigma}|t|^{r-1}e^{-t^2/(2\sigma^2)}.
\]

For an analytic eigenvalue crossing
\(\lambda(t)=a t^k+O(t^{k+1})\),
the local Poisson contribution has order

\[
\eta^{r/k-1}\quad(0<r<2k),
\]

with exact coefficient

\[
\frac{c_{r,\sigma}}{k}|a|^{-r/k}
\csc\!\left(\frac{\pi r}{2k}\right).
\tag{1}
\]

Thus a crossing at the origin is finite exactly when \(k\le r\); equality contributes \(c_{r,\sigma}/(k|a|)\). For \(r=2k\), the contribution is \(O(\eta\log(1/\eta))\), and for \(r>2k\) it is \(O(\eta)\).

At a nonzero crossing, the weight is positive and the exponent is instead \(1/k-1\). Every order \(k>1\) there still diverges conditionally.

The [signed-chi crossing note](chi-weighted-crossing.md) proves these statements branch by branch, including multiple zeros. The contact orders equal the Jordan-block sizes of \(PB\). Consequently the fixed-remainder boundary is finite exactly when every nonzero real eigenvalue of \(PB\) is semisimple and every zero Jordan block has size at most \(r\).

This identifies the precise scope of the radial regularization. Finiteness for a fixed remainder does not imply an integrable domination cost when that remainder is random.

## High-order singularities inside the actual complement

The same note constructs actual allowed remainders with linearly growing Jordan order. Choose disjoint outside triples \((a_i,b_i,d_i)\), a common outside index \(c\), and

\[
Q_{1i}=Q_{\{1,2,a_i,b_i\}},\qquad
Q_{2i}=Q_{\{1,c,a_i,d_i\}},
\qquad
B_\ell=\alpha\sum_{i=1}^{\ell}(Q_{1i}+Q_{2i}),
\]

where \(3\ell+5\le N\). Every term lies in the common-triple complement. With \(S_i=PQ_{1i}\), \(K_i=PQ_{2i}\),

\[
S_i^2=I,\quad K_i^2=-I,\quad
S_iK_i=-K_iS_i,
\]

and the different two-generator algebras commute. Hence

\[
PB_\ell=\alpha\sum_i(S_i+K_i)
\]

has nilpotency index exactly \(\ell+1\).

The inverse moment is explicit:

\[
\mathbb E_t\tau(B_\ell+tP)^{-2}
=\frac1{2\sigma^2}
\sum_{j=0}^{\ell}(j!)^2\binom{\ell}{j}
\left(\frac{\alpha^2}{\sigma^2}\right)^j
\frac{\Gamma((r-2j-2)/2)}{\Gamma(r/2)}<\infty.
\tag{2}
\]

The support condition ensures \(r>2(\ell+1)\). Therefore

\[
C_\eta(B_\ell)
\sim\frac{\eta}{\pi}\,
\mathbb E_t\tau(B_\ell+tP)^{-2}.
\tag{3}
\]

The signed-chi weight suppresses these actual growing-order crossings quantitatively.

## A fixed-remainder theorem is impossible even in the actual space

Reserve fresh outside indices \(e,f\), with \(3\ell+7\le N\), and add

\[
B_{\ell,\beta}=B_\ell+\beta Q_{\{1,2,e,f\}},
\qquad\beta\ne0.
\]

The additional involution \(T=PQ_{\{1,2,e,f\}}\) commutes with all \(S_i,K_i\). Thus

\[
PB_{\ell,\beta}=\beta T+\alpha\sum_i(S_i+K_i)
\]

has real Jordan blocks of order \(\ell+1\) at both \(\beta\) and \(-\beta\). The scalar crossings occur away from the zero of the chi density, and their conditional Poisson average diverges at least as

\[
\eta^{1/(\ell+1)-1}.
\tag{4}
\]

Already \(\ell=1\) fits \(N=10\). This is an obstruction inside the exact allowed remainder space, not an arbitrary-matrix replacement. It disproves a bound valid for every fixed actual remainder.

The tuned coefficient set has Gaussian probability zero, so (4) is not a counterexample to the full SYK density claim.

## Independent reverse coefficients repair the constructed stratum

Release the actual independent coefficients on the same supports:

\[
B(a,b,\beta)=\beta Q_{\{1,2,e,f\}}
+\sum_i(a_iQ_{1i}+b_iQ_{2i}),
\qquad a_i,b_i\sim N(0,\sigma^2).
\]

The independent variables \(u_i=a_i+b_i\), \(v_i=a_i-b_i\) give tensor-factor diagonalization bounds

\[
\kappa_*(PB)
\le\prod_i
\sqrt{\frac{\max(|u_i|,|v_i|)}
{\min(|u_i|,|v_i|)}}.
\]

Consequently

\[
\mathbb E\kappa_*(PB)^p
\le[2\sec(\pi p/4)]^\ell,\qquad 0<p<2,
\]

and the bounded signed-chi density gives

\[
\sup_{\eta>0}\mathbb E_{a,b}C_\eta(B(a,b,\beta))
\le\|h_{r,\sigma}\|_\infty(2\sqrt2)^\ell,
\tag{5}
\]

uniformly in \(\beta\). The estimate remains valid after Gaussian averaging of \(\beta\).

Thus the same actual nonzero Jordan singularity has a quantitative joint repair when its independent reverse directions are retained. All other remainder coefficients are held at zero in this calculation; (5) is not stable under an arbitrary additional remainder by any argument proved here.

## Many actual off-diagonal directions oppose sector flatness

There is separate quantitative progress for the paired-sector route. Write

\[
H=\begin{pmatrix}B_+&V\\V^*&B_-\end{pmatrix},
\qquad q=N-4,\quad d=D/2=2^{q/2}.
\]

For a sector unit vector \(\psi\), let

\[
F_s(\psi)^2
=\sum_{a=1}^3\sum_{u<v}
|\langle\psi,\sigma_a^{(s)}\otimes(i\gamma_u\gamma_v)\psi\rangle|^2.
\]

The \(4q\) overlap-three off-diagonal quartics have real Gram matrix \(\mathcal G\) satisfying the exact identity

\[
\|\mathcal G-I\|_{\rm F}^2=8F_s(\psi)^2.
\tag{6}
\]

Hence \(\sqrt8F_s(\psi)\le\delta<1\) gives at least \(4q\) real coupling directions with covariance bounded below by \((1-\delta)/M\).

If \(\psi\) is independent of these selected coefficients, the other off-diagonal coefficients may be conditioned upon as an arbitrary mean. Gaussian integration gives

\[
\mathbb E\|V^*\psi\|^{-2p}
\le
\left(\frac{M}{2(1-\delta)}\right)^p
\frac{\Gamma(2q-p)}{\Gamma(2q)},
\qquad 0<p<2q.
\tag{7}
\]

The proof, including noncentral Gaussian shifts, is in [self-energy damping](self-energy-damping.md).

### An entire bare-sector eigenbasis

The eigenbasis of \(B_+\) is independent of the selected off-diagonal coefficients. Applying a chi-square tail bound to all eligible basis vectors gives

\[
\mathbb P\left(
\exists j:\sqrt8F_+(\psi_j)\le\delta,\
\|V^*\psi_j\|^2<
\frac{2(1-\delta)q}{M}
\ \middle|\ B_+,B_-,\text{other coefficients}
\right)
\le e^{-q((3/2)\log2-1)}.
\tag{8}
\]

The positive exponent already absorbs the entire \(d=2^{q/2}\)-dimensional basis. Moreover,

\[
\mathbb E
\max_{\{j:\sqrt8F_+(\psi_j)\le\delta\}}
\|V^*\psi_j\|^{-2}
\le
\frac{M}{\sqrt2(1-\delta)q}.
\tag{9}
\]

The empty maximum is interpreted as zero. No independence between different basis vectors' coupling events is required.

## A stronger actual cavity estimate

Select all off-diagonal quartics containing the fixed inside index \(1\):

\[
\mathcal A_*=
\{A:|A|=4,\ 1\in A,\ |A\cap\{1,2,3,4\}|\text{ odd}\}.
\]

There are

\[
r_*=\binom q3+3q
\]

such coefficients. For a full quartic-flat vector their error vectors are real-orthonormal. The self-energy note gives the exact near-flat Gram error as a weighted sum of quartic expectations.

Delete \(\mathcal A_*\) and diagonalize the resulting cavity Hamiltonian. Its basis is independent of the deleted Gaussian coefficients. For every cavity vector whose Gram error is at most \(\delta<1\), the full off-diagonal action satisfies

\[
\|H_{\rm off}\psi\|^2
=\|Vv\|^2+\|V^*u\|^2,
\qquad \psi=(u,v).
\]

Simultaneously over all eligible cavity eigenvectors, the probability that this quantity is below \((1-\delta)r_*/(2M)\) is at most

\[
D\exp\left[-\frac{r_*}{2}
\left(\log2-\frac12\right)\right]
=\exp[-cN^3+O(N^2)].
\tag{10}
\]

The worst eligible inverse coupling also has scale \(O(N)\). To see this directly, choose an integer \(p=\lfloor r_*/4\rfloor\). The negative-moment lemma and the bound
\(\Gamma(r_*/2-p)/\Gamma(r_*/2)\le(r_*/4)^{-p}\)
give

\[
\mathbb E\max_{\rm eligible}\|H_{\rm off}\psi\|^{-2}
\le
\frac{2M}{(1-\delta)r_*}\,D^{1/p}
=O(N).
\tag{11}
\]

The basis and eligibility conditions are fixed before the selected Gaussian average. This is an actual conditional estimate on the full model, not a statement uniform over all unit vectors.

## Why this is not yet a density bound

The coupling estimates control total off-diagonal norm. For a fixed independent vector, they also give negative moments of the self-energy damping by

\[
\langle\psi,\operatorname{Im}\Sigma_+(E+i\eta)\psi\rangle
\ge
\frac{\eta}{\|B_--E\|_{\rm op}^2+\eta^2}
\|V^*\psi\|^2.
\tag{12}
\]

The resulting inverse bound retains a factor \(\eta^{-p}\). It does not show that the coupling has a sufficiently large projection onto the opposite block's resonant spectral subspace.

The full Schur-complement eigenvectors depend on precisely the off-diagonal coefficients used in (7)–(11). Replacing the bare or cavity basis by those adapted vectors would invalidate the conditional Gaussian calculation. Neither that dependence nor the resonant projected Gram matrix has been controlled.

The maximal established scope is therefore explicit: signed-chi weights regularize zero-centered contacts up to their contact-order threshold; independent reverse coefficients repair a constructed actual nonzero Jordan family; and actual cavity vectors with small quartic gradients have quantitatively nonvanishing coupling. The joint full-remainder estimate needed for finite \(c_N\) remains open.
