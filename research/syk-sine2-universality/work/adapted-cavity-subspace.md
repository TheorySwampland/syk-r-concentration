# Adapted vectors in an independent cavity subspace

Date: 2026-11-15. Status: uniform restricted-coupling estimates and a deterministic cancellation criterion are derived, pending independent review. The full Schur-response estimate remains open.

Use the notation of [self-energy damping](self-energy-damping.md):
\[
q=N-4,\qquad M=\binom N4,\qquad D=2^{N/2-1},
\qquad d=D/2=2^{q/2},
\]
and write the actual off-diagonal block as \(V=V_3+V_1\), according to overlap three or one with \(S=\{1,2,3,4\}\).

## Uniform restricted-coupling theorem

Let \(\mathcal L\) be a complex subspace of dimension at most \(\ell\), chosen independently of a selected family of \(r\) off-diagonal Gaussian coefficients. Dependence on all unselected coefficients is allowed. Let \(\mathcal E\) be a closed, phase-invariant subset of the unit sphere of \(\mathcal L\), also independent of the selected coefficients.

Suppose every \(\psi\in\mathcal E\) has a selected real error Gram matrix satisfying

\[
\mathcal G_\psi\ge cI_r,\qquad c>0.
\tag{1}
\]

The remainder of \(V^*\psi\), or of \(H_{\mathrm{off}}\psi\), is a fixed shift after conditioning on the unselected coefficients. Put \(a=c/M\), and denote the relevant full coupling operator by \(W\). Define

\[
Z_{\mathcal E}=\inf_{\psi\in\mathcal E}\|W\psi\|,
\]

with \(Z_{\mathcal E}=+\infty\) if \(\mathcal E\) is empty.

For \(0<t<1\), there is a finite constant depending only on \(N,r,c,\ell\) such that

\[
\mathbb P(Z_{\mathcal E}\le t)
\le
C\,t^{\,r-2\ell+2}
\bigl(1+\log(1/t)\bigr)^{\ell-1}.
\tag{2}
\]

In particular,

\[
\boxed{\quad
\mathbb E Z_{\mathcal E}^{-2p}<\infty
\quad\text{whenever}\quad
0<p<\frac r2-\ell+1.
\quad}
\tag{3}
\]

The constants are uniform over the orientation of \(\mathcal L\) and over the eligible subset \(\mathcal E\). If \(\mathcal L,\mathcal E\) depend only on the diagonal blocks, these estimates also hold conditionally on those blocks with the same constants.

Once the uniform event is established, a vector in \(\mathcal E\) may be chosen using all coefficients of \(V\). Thus this controls adapted vectors inside an independent subspace; it is not a union bound over a fixed eigenbasis.

More precisely, condition on every unselected coefficient and write the coupling operator as
\[
W=V_0+M^{-1/2}\sum_{a=1}^r g_aA_a.
\]
The conditional moment has the polynomial offset cost
\[
\boxed{\quad
\mathbb E_{\mathrm{selected}}Z_{\mathcal E}^{-2p}
\le C_{N,r,c,\ell,p}
(1+\|V_0\|_{\mathrm{op}})^{2\ell-2},
\qquad
0<p<r/2-\ell+1.
\quad}
\tag{3a}
\]
The constant is uniform over the conditioned subspace and eligible set. The proof below retains this cost explicitly.

### Fixed-vector small-ball input

The Gaussian estimate in the preceding note gives, uniformly over the conditioned shift,

\[
\mathbb P(\|W\psi\|\le 2t\mid\text{unselected coefficients})
\le
\frac{(2/a)^{r/2}}{\Gamma(r/2+1)}\,t^r.
\tag{4}
\]

### Projective covering

Use the phase-quotient distance

\[
d_{\mathrm{pr}}(\psi,\varphi)
=\min_{\theta\in\mathbb R}
\|\psi-e^{i\theta}\varphi\|.
\]

A maximal \(\varepsilon\)-separated subset of the eligible projective set is an \(\varepsilon\)-net with centers still in \(\mathcal E\). For \(0<\varepsilon\le1\), its cardinality is at most

\[
\left(\frac{16}{3\varepsilon^2}\right)^{\ell-1}.
\tag{5}
\]

For a fixed unit vector, a projective ball of radius \(u\le1\) has Haar measure
\[
\left(u^2-\frac{u^4}{4}\right)^{\ell-1}
\ge\left(\frac{3u^2}{4}\right)^{\ell-1}.
\]
The balls of radius \(\varepsilon/2\) around separated centers are disjoint, proving (5). For \(\ell=1\), there is just one projective point.

On \(\|W\|_{\mathrm{op}}\le L\), a vector with coupling at most \(t\) has a net center with coupling at most \(2t\) if \(\varepsilon=t/L\). Combining (4)–(5) gives the explicit bound

\[
\begin{aligned}
\mathbb P(Z_{\mathcal E}\le t)
\le{}&\mathbb P(\|W\|_{\mathrm{op}}>L)\\
&+\left(\frac{16L^2}{3t^2}\right)^{\ell-1}
\frac{(2/a)^{r/2}}{\Gamma(r/2+1)}t^r,
\qquad L\ge1.
\end{aligned}
\tag{6}
\]

This covering argument does not require every vector of \(\mathcal L\) to be eligible. The net is taken inside the eligible set. If the conclusion is desired for every unit vector of \(\mathcal L\), then (1) must hold for every such vector, or one must use the unconditional Clifford frame described below.

### Actual operator-norm tail

The number of off-diagonal quartics is
\[
m_{\mathrm{off}}=4\binom q3+4q,
\qquad v=\frac{m_{\mathrm{off}}}{M}.
\]
For the actual Gaussian \(H_{\mathrm{off}}\), and hence for \(V\),

\[
\mathbb P(\|W\|_{\mathrm{op}}>L)
\le2D\exp\left(-\frac{L^2}{2v}\right).
\tag{7}
\]

One elementary proof uses Gaussian pairing. Each quartic coefficient matrix is a unitary involution, so the absolute trace of any word is at most \(D\). Therefore
\[
\mathbb E\operatorname{Tr}H_{\mathrm{off}}^{2k}
\le D(2k-1)!!\,v^k.
\]
Summing the even exponential series bounds
\(\mathbb E\operatorname{Tr}\cosh(\theta H_{\mathrm{off}})\)
by \(D e^{v\theta^2/2}\); optimization over \(\theta\) proves (7).

Set
\[
L(t)=1+\sqrt{2v\left(\log(2D)+(r+1)\log(1/t)\right)}.
\]
The first term of (6) is then at most \(t^{r+1}\), and the second has the order in (2). Integration of this tail proves (3).

For a cavity subspace that depends on unselected off-diagonal coefficients, the net argument is first conditional on those coefficients, while (7) is used after averaging them. For a bare-sector subspace independent of all \(V\), both bounds are conditional with the same constants.

### Integrable cost of the conditioned mean

The selected noise alone has the same operator-norm estimate as (7), with variance parameter \(v_{\mathrm{sel}}=r/M\). Therefore, after conditioning on the mean \(V_0\), use the cutoff
\[
L_0(t)=\|V_0\|_{\mathrm{op}}+1+
\sqrt{2v_{\mathrm{sel}}
\left(\log(2D)+(r+1)\log(1/t)\right)}.
\]
The conditional operator-norm failure probability is at most \(t^{r+1}\). The net proof now gives
\[
\begin{aligned}
\mathbb P_{\mathrm{selected}}(Z_{\mathcal E}\le t)
\le{}&t^{r+1}\\
&+C_{N,r,c,\ell}
(1+\|V_0\|_{\mathrm{op}})^{2\ell-2}
t^{r-2\ell+2}
(1+\log(1/t))^{\ell-1}.
\end{aligned}
\tag{6a}
\]

Put \(b=r-2\ell+2-2p>0\). The integral needed for the negative moment is explicit:
\[
\int_0^1t^{b-1}(1+\log(1/t))^{\ell-1}\,dt
=\sum_{j=0}^{\ell-1}
\binom{\ell-1}{j}\frac{j!}{b^{j+1}}.
\]
Together with the contribution from \(Z_{\mathcal E}\ge1\), this proves (3a).

In the actual cavity construction, \(V_0\) is a finite Gaussian matrix pencil and hence has every finite operator-norm moment. Its polynomial cost is integrable even when \(\mathcal L\) and the eligible set depend on all its coefficients. Thus the conditional estimate can be averaged over the actual remaining Gaussian law without assuming independence between \(V_0\) and the cavity subspace.

For a window of random rank, the estimate is uniform on the event that its rank is at most a fixed admissible \(\ell\). It does not control the complementary rank event.

## An explicit high-probability dimension threshold

Let
\[
\beta=\frac12\left(\log2-\frac12\right)>0,
\qquad
L_r^2=2v\left(\log(2D)+\frac{\beta r}{2}\right),
\]
and define
\[
C_r=\max\left\{\frac{16}{3},\,
\frac{128L_r^2}{3ar}\right\}.
\]

The fixed-vector half-chi bound, a projective net of radius
\(\min\{1,\sqrt{ar/2}/(2L_r)\}\),
and (7) imply

\[
\mathbb P\left(
\inf_{\psi\in\mathcal E}\|W\psi\|^2<\frac{ar}{8}
\right)
\le
e^{-\beta r/2}+C_r^{\ell-1}e^{-\beta r}.
\tag{8}
\]

In particular, the sufficient dimension condition

\[
\ell-1\le\frac{\beta r}{2\log C_r}
\tag{9}
\]

gives failure probability at most \(2e^{-\beta r/2}\).

For \(r\) of order \(N\), condition (9) permits \(\ell\) of order \(N/\log N\). For the cubic-size selected family \(r_*\) below, it permits \(\ell\) of order \(N^3/\log N\). These are sufficient high-probability thresholds, not claimed optimal thresholds. The negative-moment condition (3) has no logarithmic dimension loss.

## Three actual applications

### No flatness assumption

Retain only the \(q\) off-diagonal quartics \(Q_{\{1,2,3,u\}}\), \(u\notin S\), as selected noise. They mutually anticommute, so their real error Gram matrix is \(I_q\) for every sector unit vector. Thus \(r=q,c=1\) in (1), with the entire unit sphere of \(\mathcal L\) eligible.

For every independent complex \(\ell\)-dimensional sector subspace,

\[
\mathbb E\left[
\inf_{\substack{\psi\in\mathcal L\\\|\psi\|=1}}
\|V^*\psi\|^2
\right]^{-p}<\infty,
\qquad
0<p<\frac q2-\ell+1.
\tag{10}
\]

In particular, the inverse squared restricted coupling is integrable whenever
\[
\ell<q/2.
\]

This controls every vector in the subspace, including vectors chosen after observing \(V\).

### Sector-near-flat eligible set

Using all \(4q\) overlap-three terms gives \(r=4q\) and \(c=1-\delta\) on
\[
\mathcal E=
\{\psi\in\mathcal L:\|\psi\|=1,\ \sqrt8F_s(\psi)\le\delta\}.
\]
The resulting moment range is
\[
0<p<2q-\ell+1.
\tag{11}
\]
A basiswise flatness statement is not enough to replace this eligible set by the entire unit sphere; the quadratic expectations must be controlled on all vectors if that stronger conclusion is desired.

### Full near-flat cavity set

Use the selected family
\[
\mathcal A_*=\{A:|A|=4,\ 1\in A,\ |A\cap S|\text{ odd}\},
\qquad
r_*=\binom q3+3q.
\]
Take \(\mathcal L\) from a spectral window of the actual cavity Hamiltonian with these coefficients deleted. On the eligible set defined by the weighted Gram error in equation (13) of the preceding note, the same argument gives
\[
0<p<r_*/2-\ell+1
\]
for the inverse moment of the combined coupling
\(\|Vv\|^2+\|V^*u\|^2\), uniformly over eligible adapted vectors \(\psi=(u,v)\) in that cavity subspace.

## Independent spectral windows

For the bare positive block, take
\[
\mathcal L_I=\operatorname{Ran}\mathbf1_I(B_+).
\]
This random subspace is independent of \(V\). Conditional on its rank being at most an admissible \(\ell\), the all-vector theorem (10), or its near-flat refinement, applies with constants independent of the realized \(B_+\).

There is a crude actual-model bound on the rank event. The block has the independent scalar shift
\(B_+=tI+\widetilde B_+\), with \(t\sim N(0,M^{-1})\).
Hence
\[
\mathbb E\dim\mathcal L_I
\le\frac{d\sqrt M}{\sqrt{2\pi}}\,|I|,
\]
and
\[
\mathbb P(\dim\mathcal L_I>\ell)
\le
\frac{d\sqrt M\,|I|}{\sqrt{2\pi}(\ell+1)}.
\tag{12}
\]

Combining (8) and (12) gives an unconditional uniform-in-vector estimate on this random spectral window. At a natural mean-spacing interval, however, (12) is too weak to guarantee the desired dimension cutoff. The theorem therefore supplies the subspace estimate conditional on a concrete rank threshold; it does not establish the missing microscopic rank estimate.

Likewise, a small probability of exceeding the rank threshold cannot simply be ignored when proving an untruncated inverse moment. Equation (3) applies to the eligible low-rank event, and the complementary event needs its own control.

## A deterministic gain for fully adapted vectors

There is a second way to reduce the dependence problem. For a sector vector \(\psi\), denote the overlap-three and overlap-one coefficient vectors by \(g_3,g_1\), respectively. Let \(T_3(\psi),T_1(\psi)\) be their real error-vector maps, and let \(C_{31}(\psi)=T_3(\psi)^*T_1(\psi)\), with real inner products.

Put
\[
F_{\mathrm{out}}(\psi)^2
=\sum_{\substack{|C|=4\\C\subset S^c}}
|\langle\psi,Q_C\psi\rangle|^2.
\]
There is an exact cross-Gram identity

\[
\boxed{\quad
\|C_{31}(\psi)\|_{\mathrm F}^2
=4(q-2)F_s(\psi)^2+16F_{\mathrm{out}}(\psi)^2.
\quad}
\tag{13}
\]

For an overlap-three support \((S\setminus\{a\})\cup\{u\}\) and an overlap-one support \(\{b\}\cup T\):

* If \(b\ne a\) and \(u\in T\), their intersection has size two, and their product is a sector Pauli–bilinear. A fixed inside pair and outside pair has \(2(q-2)\) such cross entries; the two copies of each sector Pauli give the first coefficient in (13).
* If \(b=a\) and \(u\notin T\), the supports are disjoint. Their product is a sign times \(P Q_{T\cup\{u\}}\). There are four choices of \(a\) and four choices of \(u\) for each outside four-set, giving the coefficient \(16\).
* The remaining cases anticommute and have zero real inner product.

Using the sector Gram identity and retaining the nonnegative overlap-one square gives the pointwise inequality

\[
\begin{aligned}
\|V^*\psi\|^2\ge \frac1M\bigg[
&(1-\sqrt8F_s(\psi))\|g_3\|^2\\
&-2\sqrt{4(q-2)F_s(\psi)^2+16F_{\mathrm{out}}(\psi)^2}
\ \|g_3\|\|g_1\|
\bigg].
\end{aligned}
\tag{14}
\]

No independence of \(\psi\) is used in (13)–(14). They remain valid for a vector selected by the full resolvent. In particular, if both flatness quantities vanish, then
\[
\|V^*\psi\|^2\ge\|g_3\|^2/M
\]
for every realization.

For a quantitative high-probability version, define
\[
R_q=2\sqrt{\frac{(q-1)(q-2)}6}.
\]
The coefficient event
\[
\|g_3\|^2\ge2q,\qquad
\|g_1\|^2\le8\binom q3
\]
implies \(\|g_1\|/\|g_3\|\le R_q\). Its complement has probability at most

\[
e^{-2q(\log2-1/2)}
+e^{-2\binom q3(1-\log2)}.
\tag{15}
\]

On that single coefficient event, every sector unit vector, even fully adapted, satisfying

\[
F_s(\psi)\le\frac1{32R_q\sqrt q},
\qquad
F_{\mathrm{out}}(\psi)\le\frac1{64R_q}
\tag{16}
\]

obeys
\[
\|V^*\psi\|^2\ge q/M.
\tag{17}
\]

For an exactly sector-flat vector \(F_s(\psi)=0\), the weaker outside condition
\(F_{\mathrm{out}}(\psi)\le(16R_q)^{-1}\)
already suffices. Thus weak coupling of an exactly sector-flat adapted vector forces an outside-quartic expectation norm of order at least \(1/q\), on the event in (15).

## Remaining limitation

The subspace theorem controls adapted vectors after confinement to an independent low-dimensional spectral window, with explicit sufficient rank and moment thresholds. The deterministic estimate instead controls arbitrary adapted vectors satisfying the additional outside-quartic coherence bound.

Neither confinement at microscopic scale nor that outside-coherence condition has been proved for every vector selected by the actual Schur response. The lower self-energy estimate also retains the regulator factor unless resonant opposite-sector projections are controlled. Finally, the rare complement of (15) cannot be discarded in a regulator limit without an integrable estimate there.

These results remove the independence requirement in two precise restricted settings; they do not yet prove finite central density for the complete ensemble.
