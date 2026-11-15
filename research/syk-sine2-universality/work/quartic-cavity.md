# Quartic cavity and exact low-chaos removal

Date: 2026-11-15. Status: exact quartic identities and controlled cavity expansions, pending independent review. The expansion remainder is small at polynomial imaginary parts below the existing local-law scale, but its leading cavity contractions are not evaluated there. This is not a new local law or a microscopic universality proof.

The later [third-chaos analysis](third-chaos-structure.md) proves that adding \(\nabla\tau H^4\) leaves a nonzero third-chaos direction. General quartic contraction gradients close that chaos algebraically, but need new quantitative projection and contact estimates.

## New information

There are two concrete facts about the actual quartic resolvent frame.

* The radial and cubic-trace coefficient projection removes the exact first and second Gaussian Wiener-chaos parts of the quartic resolvent coefficient vector at every nonreal spectral parameter. This is an algebraic statement at microscopic parameters as well as mesoscopic ones.
* Deleting one Gaussian coefficient permits an explicit cavity expansion with an absolute remainder controlled down to any fixed polynomial scale \(\eta=N^{-\delta}\), \(\delta<2\), by retaining sufficiently many terms. The leading cavity resolvent remains correlated with its Clifford direction. Its first induced quartic term is precisely the triangle field \(B_4\), which does not depend on the deleted coefficient.

These facts identify what the residual frame still contains. They do not give the unitary value of its higher-chaos contact contraction.

## Convention

Let \(N=8k+2\ge18\), \(M=\binom N4\), \(D=2^{N/2-1}\),

\[
H=M^{-1/2}\sum_AJ_AQ_A,\qquad
\tau=D^{-1}\operatorname{Tr}_{+},\qquad
G(z)=(H-z)^{-1},\qquad m_N(z)=\mathbb E\tau G(z).
\]

Define the coefficient vector

\[
q_A(z)=\tau[Q_AG(z)],\qquad
b_A=\tau(Q_AH^2),\qquad
B_4=\sum_A b_AQ_A,
\]

\[
\ell=6\binom{N-4}{2},\qquad
y_N=\mathbb E\tau B_4^2=\frac{2\ell}{M}.
\]

For fixed nonreal \(z\), each \(q_A(z)\) is bounded and has a well-defined orthogonal Wiener-chaos decomposition in the Gaussian coefficient space. The projections are denoted by superscripts \([r]\).

## Exact first and second chaos

The zeroth-chaos vector vanishes:

\[
q^{[0]}(z)=0.
\tag{1}
\]

Indeed, conjugation by even Clifford monomials preserves the coupling law and makes \(\mathbb EG(z)\) scalar on the parity block; every quartic monomial has zero trace.

The first-chaos vector is exactly

\[
\boxed{\quad
q_A^{[1]}(z)=\bigl(1+zm_N(z)\bigr)\frac{J_A}{\sqrt M}.
\quad}
\tag{2}
\]

For a direct proof, the coefficient of \(J_B\) is \(\mathbb E[J_Bq_A]\). Clifford sign-flip invariance makes this zero unless \(A=B\). The surviving coefficient is the same for every quartic label. Taking expectation in

\[
\tau[HG(z)]=1+z\tau G(z)
=M^{-1/2}\sum_AJ_Aq_A(z)
\]

fixes it as \((1+zm_N)/\sqrt M\).

The second-chaos vector has the equally explicit form

\[
\boxed{\quad
q_A^{[2]}(z)=c_{2,N}(z)b_A,
\qquad
c_{2,N}(z)=\frac{\mathbb E\tau[B_4G(z)]}{y_N}.
\quad}
\tag{3}
\]

This follows from the actual quartic sign geometry, rather than an assumed distribution of eigenvectors. The coefficient of \(J_BJ_C-\delta_{BC}\) is proportional to \(\mathbb E\partial_{J_B}\partial_{J_C}q_A\). Under even Clifford conjugations it carries the character indexed by \(A\triangle B\triangle C\). Such a character is trivial only for empty or full support. Since the combined supports have size at most twelve and \(N\ge18\), the full-support case is absent. Thus a nonzero coefficient requires

\[
A\triangle B\triangle C=\varnothing.
\]

For three quartic labels this means that they are distinct, have pairwise intersection size two, and form one admissible triangle. Its tensor is

\[
\varepsilon_{ABC}=\tau(Q_AQ_BQ_C)\in\{-1,1\}.
\]

Signed permutations implemented within the parity block act transitively on these triangles, so the scalar coefficient multiplying \(\varepsilon_{ABC}\) is common to all of them. Even permutations suffice: unused indices allow parity correction without changing a triangle. Hence \(q^{[2]}\) is a scalar multiple of

\[
b_A=M^{-1}\sum_{B,C}\varepsilon_{ABC}J_BJ_C.
\]

Taking its Gaussian inner product with \(b\) determines the scalar as (3), since \(b\) lies in pure second chaos and \(\mathbb E\|b\|_2^2=y_N\).

The coefficient in (3) has a known mesoscopic asymptotic from [quartic insertion](quartic-insertion.md), but (3) itself is exact for every nonreal \(z\); no boundary or microscopic approximation is used.

## Consequence for the actual residual frame

Let \(Q=I-P_0-P_1\) be the coefficient projection from [projected loop](projected-loop.md), on its almost-sure regular locus. Its removed span is exactly

\[
\operatorname{span}\{J,b\}
=\operatorname{span}\{J,V\}.
\]

Define the higher-chaos remainder

\[
q_{\ge3}(z)
=q(z)-\bigl(1+zm_N(z)\bigr)J/\sqrt M-c_{2,N}(z)b.
\]

Then, pointwise in the coefficients,

\[
\boxed{\quad Qq(z)=Qq_{\ge3}(z),\qquad
Qq'(z)=Qq_{\ge3}'(z).
\quad}
\tag{4}
\]

For the unfolded scale \(b_N=\pi Dd_N\), with \(z=w/b_N\), \(\zeta=v/b_N\), the actual residual contact contraction is therefore exactly

\[
\boxed{\quad
\mathcal K_N^Q(w,v)
=\frac{D^3}{a_NMb_N^3}
q_{\ge3}(z)^\top Qq_{\ge3}'(\zeta).
\quad}
\tag{5}
\]

The transpose is bilinear, as in the loop equation; it is not a Hermitian inner product. Formula (5) follows from
\(\operatorname{Tr}(Q_AR_w)=Dq_A(z)/b_N\) and
\(\operatorname{Tr}(Q_AR_v^2)=Dq_A'(\zeta)/b_N^2\).

This is stronger than saying that two empirical polynomial vectors are null directions: it identifies exactly which Gaussian chaos components of the adaptive resolvent frame have been removed. But \(Q\) is itself random. Multiplication by \(Q\) can mix chaos orders, and \(q_{\ge3}\) is neither independent of \(Q\) nor known to be isotropic. The finite polynomial-contact theorem controls the change of the target caused by null directions; it does not estimate the right side of (5).

## One deleted Gaussian direction

For a quartic label \(A\), put

\[
H^{(A)}=H-\frac{J_A}{\sqrt M}Q_A,\qquad
G^{(A)}(z)=(H^{(A)}-z)^{-1}.
\]

The cavity matrix is independent of \(J_A\). For real \(t\), define

\[
X_A(t,z)=Q_A(H^{(A)}+tQ_A-z)^{-1}.
\]

It obeys the exact matrix differential identity

\[
\partial_tX_A=-X_A^2,
\qquad
\partial_t^k\tau X_A^2
=(-1)^k(k+1)!\,\tau X_A^{k+2}.
\tag{6}
\]

Although \(X_A\) need not be Hermitian, its operator norm is at most \(\eta^{-1}\), \(\eta=|\operatorname{Im}z|\), for every real \(t\). Taylor's theorem along the real coupling line is therefore uniform over that line.

Condition on all coefficients except \(J_A\), substitute \(t=J_A/\sqrt M\), and expand through degree \(2R+1\). Odd Gaussian moments vanish. For every integer \(R\ge0\),

\[
\boxed{\quad
\mathbb E_A\tau[(Q_AG(z))^2]
=\sum_{r=0}^{R}\frac{(2r+1)!!}{M^r}
\tau\bigl[(Q_AG^{(A)}(z))^{2r+2}\bigr]
+\mathcal E_{A,R}(z),
\quad}
\tag{7}
\]

\[
\boxed{\quad
|\mathcal E_{A,R}(z)|
\le\frac{(2R+3)!!}{M^{R+1}\eta^{2R+4}}.
\quad}
\tag{8}
\]

For example, the leading two terms are

\[
\tau[(Q_AG^{(A)})^2]+\frac3M\tau[(Q_AG^{(A)})^4],
\]

with error at most \(15M^{-2}\eta^{-6}\). This is an absolute conditional error bound; no rare event or norm expansion in \(t\) has been assumed.

Combining (7) with the exact Gaussian self-energy identity gives

\[
\begin{aligned}
1+zm_N(z)
&+\frac1M\sum_A\sum_{r=0}^{R}\frac{(2r+1)!!}{M^r}
\mathbb E\tau[(Q_AG^{(A)}(z))^{2r+2}]\\
&=O\!\left(M^{-R-1}\eta^{-2R-4}\right).
\end{aligned}
\tag{9}
\]

At \(\eta=N^{-\delta}\), the displayed error tends to zero when

\[
\delta<\frac{2(R+1)}{R+2}.
\]

Thus every fixed \(\delta<2\) is accessible to an absolutely accurate finite-order cavity identity by choosing \(R\) sufficiently large. This is finer than the current \(N^{-1/2}\) local-law resolution, but it is only control of the cavity-expansion remainder. The leading expectation in (9) has not been replaced by a scalar function of \(m_N\), so no density or local-law conclusion at \(N^{-\delta}\) follows.

## A contact expansion with an explicit leading term

Let

\[
r_{A,k}(z)=\tau[(Q_AG^{(A)}(z))^k],
\qquad q_A^{(A)}(z)=r_{A,1}(z).
\]

Applying the same conditional Taylor expansion to \(q_A(z)q_A'(\zeta)\) yields

\[
\begin{aligned}
\mathbb E_A[q_A(z)q_A'(\zeta)]
={}&q_A^{(A)}(z)(q_A^{(A)})'(\zeta)\\
&+\frac1M\partial_\zeta\Bigl[
r_{A,3}(z)q_A^{(A)}(\zeta)
+q_A^{(A)}(z)r_{A,3}(\zeta)
+r_{A,2}(z)r_{A,2}(\zeta)
\Bigr]
+\mathcal E_A(z,\zeta),
\end{aligned}
\tag{10}
\]

where, for \(\eta=\min\{|\operatorname{Im}z|,|\operatorname{Im}\zeta|\}\),

\[
|\mathcal E_A(z,\zeta)|\le45M^{-2}\eta^{-7}.
\tag{11}
\]

One direct remainder proof treats the product as containing three resolvent factors. Its fourth real-coupling derivative has absolute value at most \((3\cdot4\cdot5\cdot6)\eta^{-7}\). Multiplication by \(\mathbb Et^4/4!=1/(8M^2)\) gives (11). The displayed correction is obtained by first expanding the product of two single-resolvent traces and then differentiating in \(\zeta\).

More generally, multiplying a self-energy or contact contraction by a fixed number of normalized resolvent traces leaves a conditional Taylor formula. If the total number of resolvent factors is \(n\), the remainder after degree \(2R+1\) is bounded by

\[
\frac{(n)_{2R+2}(2R+1)!!}{(2R+2)!\,M^{R+1}\eta^{n+2R+2}},
\tag{12}
\]

where \((n)_k=n(n+1)\cdots(n+k-1)\). For each fixed number of traces, choosing a sufficiently large fixed expansion order again makes this an absolute \(o(1)\) error at any fixed \(\eta=N^{-\delta}\), \(\delta<2\).

Formula (10) is a controlled leading contraction, not the unitary contact formula. Its leading product of cavity traces cannot be discarded by independence: both cavity traces depend on the same remaining coefficients and on the same fixed Clifford direction.

## The quartic triangle survives deletion

The geometry of the leading cavity trace is explicit. Orthogonality gives

\[
\tau Q_A=0,\qquad \tau(Q_AH^{(A)})=0,
\]

but

\[
\boxed{\quad
\tau[Q_A(H^{(A)})^2]=b_A.
\quad}
\tag{13}
\]

Indeed every nonzero term in \(b_A\) is an admissible triangle \((A,B,C)\) with distinct labels; neither \(B\) nor \(C\) equals \(A\). In particular \(b_A\) is exactly independent of \(J_A\). Its variance is

\[
\mathbb Eb_A^2=\frac{2\ell}{M^2}=\frac{y_N}{M}.
\tag{14}
\]

Along the large-imaginary spectral axis, the fixed-N resolvent expansion consequently starts with

\[
q_A^{(A)}(z)=-\frac{b_A}{z^3}+O_{L^2,N}(|z|^{-4}).
\tag{15}
\]

This is enough to show that the cavity coefficient is not identically zero. In the leading contact in (10), these terms contribute the nonzero polynomial-chaos scale \(y_N/M\asymp N^{-6}\) after averaging over labels. This is the same triangle mode removed by (3)–(4). Higher induced modes are not removed by the deletion of a single Gaussian variable.

There is also a quantitative distinction between coefficient deletion and Clifford conjugation. The deleted perturbation has coefficient standard deviation \(M^{-1/2}\asymp N^{-2}\). In contrast,

\[
\mathbb E\tau\bigl(H^{(A)}-Q_AH^{(A)}Q_A\bigr)^2=4\alpha_{N,4}\asymp N^{-1}.
\tag{16}
\]

The deleted label commutes with itself, so its removal does not change this anticommuting-sector variance. Thus the cavity matrix can be independent of \(J_A\) while its correlation with \(Q_A\) remains nonperturbative well above the coefficient-deletion scale. Replacing a cavity contraction by an isotropic scalar trace would require control of this second mechanism, not merely a small Taylor remainder in the deleted variable.

## Remaining estimate

The exact chaos removal (4) supplies actual quartic information about the adaptive frame in the cancellation-aware criterion. The cavity expansion (7)–(12) supplies controlled remainders at finer polynomial regulator scales and identifies the leading terms that would have to be analyzed next.

What is missing is a quantitative estimate for the shared-cavity contractions, or directly for the projected higher-chaos frame in (5), at the exponentially small regulator \(\eta\asymp D^{-1}\). The expansion parameter \((M\eta^2)^{-1}\) is exponentially large there. Even at the polynomial scales where the remainder is small, the leading cavity traces are not yet shown to have universal values.

An adaptive coefficient projection cannot simply be frozen inside the conditional Taylor calculation: it depends on the deleted Gaussian variable, and its derivatives would contribute additional terms. The formulas above are applied before that projection; (4) is the separate exact statement that identifies which parts the projection removes. No independence between the remaining frame and the projection is asserted.

The Sine₂ limit, eventual finite canonical central density, and canonical unfolding remain unproved.

## Source

* [Background cancellation](background-cancellation.md): the remaining combined residual loop target.
* [Projected loop](projected-loop.md) and [residual contact](residual-contact.md): the actual coefficient projection and adaptive frame.
* [Quartic insertion](quartic-insertion.md): the already established mesoscopic value of the coefficient in (3).
* [Quartic norm concentration](quartic-norm-concentration.md): the triangle tensor and coefficient variance (14).
* [Polynomial contact](polynomial-contact.md): negligible correction to the unitary target from any fixed number of polynomial null directions; it does not estimate (5).

The chaos identities and conditional Taylor remainders in this note are direct derivations from the model; no new external universality theorem is invoked.
