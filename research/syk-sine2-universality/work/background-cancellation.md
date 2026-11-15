# Coherent background cancellation

Date: 2026-11-15. Status: a new pointwise subtraction estimate and a cancellation-aware sufficient loop criterion, pending independent review. The real background is not proved small. Instead, its exact opposite contribution in the residual covariance is retained. Verifying the resulting unitary residual target remains open.

The later [quartic-cavity analysis](quartic-cavity.md) shows that the residual frame annihilates the exact first two Gaussian-chaos projections of the quartic resolvent coefficients. It gives explicit shared-cavity expansions for the remaining problem, while leaving their leading contractions and the microscopic criterion below unproved.

## Result

The real background isolated in [resolvent mass](resolvent-mass.md) need not be estimated separately to obtain a sufficient universality criterion. It has an exact opposite sign in the residual projected drift. Moreover, the coherent term after background subtraction is small in the original loop normalization, without adding a moment at an extra spectral anchor.

For the cutoff-aware Hermitian drift insertion \(A_N\), put

\[
R_w=(b_NH-w)^{-1},\qquad s_N(w)=\operatorname{Tr}R_w,
\qquad B_N=\operatorname{Re}\operatorname{Tr}(A_NR_i).
\]

Then, pathwise, for every nonreal \(w\),

\[
\boxed{\quad
|\operatorname{Tr}(A_NR_w)-B_N|
\le\frac{1+|w|^2}{|\operatorname{Im}w|}
\|A_N\|\,|\operatorname{Im}s_N(w)|.
\quad}
\tag{1}
\]

This removes the extra \(s_N(i)\) from the earlier subtraction estimate. It gives a centered coherent-loop error \(O((a_NN^{3/2})^{-1})\) against precisely the moments required by the Bourgade–Huang criterion.

The remaining theorem below allows \(B_N\) to be nonzero, large, and correlated with local resolvents. It inserts the same explicit real counterterm into the residual one-point contraction. No change to the Hamiltonian, point process, or unfolding is made.

## Convention

Use \(M=\binom N4\), \(D=2^{N/2-1}\), \(b_N=\pi Dd_N\), with \(d_N\) bounded above and below by positive constants, and deterministic mobility \(a_N\ge a_*>0\). Write

\[
h_j(w)=(b_N\lambda_j-w)^{-1},\qquad
\Xi=\prod_{r=2}^p s_N(w_r),\qquad
\Xi_r=\prod_{\substack{\ell=2\\\ell\ne r}}^p s_N(w_\ell),
\]

\[
\mathcal R_N=\max_{1\le r\le p}|s_N(w_r)|,
\qquad
\kappa_N=\frac{D^2}{a_Nb_N^2},\qquad
\epsilon_N=\frac{D}{a_Nb_N^2}.
\]

The quartic coherent direction, norm, vector field, and adaptive drift are those in [translation Ward](translation-ward.md):

\[
W=B_4-\frac{\tau H^3}{R^2}H,\quad X=\tau W^2,
\quad VH=W,\quad
Z_W=VW-(S_N+V\log X)W.
\]

Retain the fixed-fraction cutoff \(\chi_N\) from [coherent cutoff](coherent-cutoff.md), and set

\[
A_N=\frac{\chi_NZ_W+(V\chi_N)W}{X}.
\tag{2}
\]

As usual this is extended by zero near \(X=0\). The established estimate is \(\|\|A_N\|\|_{L^q}=O_q(N^{5/2})\), for every fixed \(q\).

## One-source subtraction

For real \(x\), direct algebra gives

\[
\frac1{x-w}-\frac{x}{x^2+1}
=\frac{1+xw}{(x-w)(x^2+1)}.
\]

Two scalar Cauchy–Schwarz inequalities imply

\[
|1+xw|\le\sqrt{1+|w|^2}\sqrt{1+x^2},\qquad
|x-w|\le\sqrt{1+|w|^2}\sqrt{1+x^2}.
\]

Consequently

\[
\left|\frac1{x-w}-\frac{x}{x^2+1}\right|
\le\frac{1+|w|^2}{|x-w|^2}
=\frac{1+|w|^2}{|\operatorname{Im}w|}
\frac{|\operatorname{Im}w|}{|x-w|^2}.
\tag{3}
\]

In the eigenbasis of \(H\), the diagonal entries of the Hermitian matrix \(A_N\) are real and bounded in absolute value by \(\|A_N\|\). Sum (3) with these entries and use

\[
|\operatorname{Im}s_N(w)|
=\sum_j\frac{|\operatorname{Im}w|}{|b_N\lambda_j-w|^2}.
\]

This proves (1) for both half-planes. The estimate depends only on the distinguished source \(w\); it is stronger than a finite-difference estimate that introduces the additional random variable \(s_N(i)\).

Define the real random counterterm

\[
\gamma_N=\frac{D}{a_NMb_N}B_N.
\tag{4}
\]

The exact coherent Ward identity says

\[
\mathcal C_{N,p}^{W,\chi}(\boldsymbol w)
=\frac{D}{a_NMb_N}
\mathbb E[\operatorname{Tr}(A_NR_{w_1})\Xi].
\]

Applying (1) and Hölder therefore gives, uniformly on every fixed nonreal compact set \(K\),

\[
\boxed{\quad
\frac{|\mathcal C_{N,p}^{W,\chi}(\boldsymbol w)-\mathbb E[\gamma_N\Xi]|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,K}}{a_NN^{3/2}}.
\quad}
\tag{5}
\]

There is no hypothesis on absolute resolvent mass, no extra anchor in \(\mathcal R_N\), and no assumption of independence between \(\gamma_N\) and \(\Xi\). Every fixed-N moment in (5) is finite because the cutoff bounds inverse powers of \(X\), the resolvent norm is finite, and the remaining quantities have Gaussian moments.

Replacing \(i\) by another fixed nonreal anchor changes (4) only by a term satisfying a bound of the form (5). This follows either from (3) after a translation and rescaling, or from the resolvent identity and comparison of the two scalar Poisson kernels. Thus the leading counterterm is independent of that arbitrary fixed anchor at the accuracy relevant to the loop criterion.

## Symmetry does not make the background zero

Under \(J\mapsto-J\), the fields have parities

\[
H\mapsto-H,\quad W\mapsto W,\quad X\mapsto X,
\quad Z_W\mapsto-Z_W,\quad A_N\mapsto-A_N.
\]

Since \(R_i(-H)=-R_i(H)^*\), this sends
\(\operatorname{Tr}(A_NR_i)\) to its complex conjugate. Therefore \(B_N\), and hence \(\gamma_N\), are even, not odd, under the sign symmetry. Their expectations are not forced to vanish. Spin conjugation likewise leaves the trace defining \(B_N\) invariant.

This does not establish that the background is large. It only rules out two proposed symmetry shortcuts. For mixed moments the issue is stronger: even an estimate of \(\mathbb E B_N\) alone would not control \(\mathbb E[B_N\Xi]\).

## Exact opposite residual drift

Let

\[
P_0=\frac{JJ^\top}{MR^2},\qquad
P_1=\frac{VV^\top}{MX},\qquad
Q_\chi=I-P_0-\chi_NP_1.
\]

These are the radial projector, the coherent projector, and the retained residual coefficient covariance; \(0\le Q_\chi\le I\). For a symmetric coefficient field \(P\), define its drift matrix

\[
\mathcal B_P=M^{-1/2}\sum_A[(PJ)_A-(\operatorname{div}P)_A]Q_A.
\]

The exact formulas in [projected loop](projected-loop.md) read

\[
\mathcal B_{\chi_NP_1}=-\frac{A_N}{M},\qquad
\mathcal B_{Q_\chi}=\frac{M-1}{MR^2}H+\frac{A_N}{M},
\tag{6}
\]

\[
\mathcal B_{P_0}=\left(1-\frac{M-1}{MR^2}\right)H.
\]

The two adaptive \(A_N/M\) terms cancel pointwise in the sum of the coherent and residual drifts, before any trace or expectation is taken. The remaining radial addition makes the total drift exactly \(H\), as required by the original Gaussian integration-by-parts identity.

In particular, the background \(\mathbb E[\gamma_N\Xi]\) appearing in (5) has the exact opposite sign in the residual insertion. Omitting it from a comparison of the residual covariance changes the target. This is why separate negligibility of the coherent piece is a stronger requirement than necessary.

## Cancellation-aware residual criterion

Let \(T^{Q_\chi}\) and \(K^{Q_\chi}\) be the eigenbasis transition and diagonal covariances associated with \(Q_\chi\), as defined in projected-loop.md. Introduce

\[
\mathcal T_N^Q(w)=\frac D{a_N}\sum_{i,j}T^{Q_\chi}_{ij}h_i(w)h_j(w),
\]

\[
\mathcal K_N^Q(w,v)=\frac D{a_N}\sum_{i,j}K^{Q_\chi}_{ij}h_i(w)h_j(v)^2,
\qquad
\mathcal J_N(w,v)=\partial_v\frac{s_N(w)-s_N(v)}{w-v}.
\]

Define the residual defects with the explicit background included:

\[
\mathfrak D_N^Q(w)
=\mathcal T_N^Q(w)+\gamma_N-s_N(w)^2-1+\kappa_N,
\tag{7}
\]

\[
\mathfrak K_N^Q(w,v)=\mathcal K_N^Q(w,v)-\mathcal J_N(w,v).
\tag{8}
\]

For every fixed \(p\) and nonreal compact set \(K\), suppose the combined signed estimate

\[
\boxed{\quad
\left|\mathbb E[\mathfrak D_N^Q(w_1)\Xi]
+\sum_{r=2}^p\mathbb E[\mathfrak K_N^Q(w_1,w_r)\Xi_r]\right|
=o_N(1)\bigl(1+\mathbb E\mathcal R_N^{p+1}\bigr)
\quad}
\tag{9}
\]

holds uniformly for all sources in \(K\). Then

\[
\sum_j\delta_{Dd_N\lambda_j}\Longrightarrow\mathrm{Sine}_2
\]

in the unit-intensity convention of the original question.

### Proof of sufficiency

Write the original exact Gaussian loop equation using the decomposition
\(I=P_0+\chi_NP_1+Q_\chi\):

\[
0=\kappa_N\mathbb E\Xi
+\epsilon_Nw_1\mathbb E[s_N(w_1)\Xi]
+\mathcal C_{N,p}^{\rm rad}
+\mathcal C_{N,p}^{W,\chi}
+\mathcal C_{N,p}^{Q}.
\tag{10}
\]

Substituting (7)–(8) into the residual contribution makes the unitary bulk loop residual

\[
\mathcal E_{N,p}
=\mathbb E[(s_N(w_1)^2+1)\Xi]
+\sum_{r=2}^p\mathbb E[\mathcal J_N(w_1,w_r)\Xi_r]
\]

equal to minus the left expression inside the absolute value in (9), minus

\[
\epsilon_Nw_1\mathbb E[s_N(w_1)\Xi]
+\mathcal C_{N,p}^{\rm rad}
+\bigl(\mathcal C_{N,p}^{W,\chi}-\mathbb E[\gamma_N\Xi]\bigr).
\]

The three latter terms have normalized sizes respectively

\[
O((a_ND)^{-1}),\qquad O((a_NM)^{-1}),\qquad
O((a_NN^{3/2})^{-1}).
\]

The radial estimate is already proved in projected-loop.md; the last estimate is (5). Thus (9) gives the complete approximate \(\beta=2\) loop hierarchy, including its constant \(+1\). The particle-generated Nevanlinna functions \(s_N\) satisfy the hypotheses of [Bourgade–Huang, Theorem 1.9, arXiv:2607.07617v1](https://arxiv.org/abs/2607.07617v1). Their convention has intensity \(1/\pi\) for the poles at \(b_N\lambda_j\); dividing those locations by \(\pi\) gives the displayed unit-intensity conclusion.

The criterion retains the full signed sum in (9). Separate absolute bounds on (7) and (8) would suffice but are not required. It does not assume that the background is deterministic, negligible, or independent of the resolvents.

The [coherent-cutoff theorem](coherent-cutoff.md) makes replacing \(Q_\chi\) by \(I-P_0-P_1\) equivalent in (9), with a normalized error \(a_N^{-1}e^{-cN^2+O_p(N)}\). The same cutoff-defined \(\gamma_N\) may be kept. This uses bounds on the omitted covariance, not unproved uniform inverse moments.

## What is and is not closed

This reduction closes the algebraic accounting of the real background: it specifies where the term occurs, proves a small remainder in the exact loop normalization, and cancels the term with the corresponding residual drift. It removes a standalone demand that \(B_N\) vanish.

It does not verify (9). In particular, rewriting the total Gaussian loop identity as (10) cannot establish the unitary values in (7)–(8); those are additional spectral information. The residual covariance is constrained by its moment fiber and need not be globally isotropic. Its real-background-renormalized one-point contraction and its unitary contact contraction remain the substantive microscopic target.

Nor does the candidate-scale conclusion settle canonical unfolding. The original proposition additionally needs eventual \(0<c_N<\infty\) and \(c_N/d_N\to1\), or a direct application with the canonical scale. No claim about those density requirements is made here.

## Source

* [Resolvent mass](resolvent-mass.md): the real background and the previously established source-derivative estimate.
* [Coherent drift](coherent-drift.md): the fixed-moment operator bound for \(A_N\).
* [Projected loop](projected-loop.md): exact adaptive drift formula, radial estimate, and residual covariance.
* [Coherent cutoff](coherent-cutoff.md): removal of the omitted fixed-fraction event at microscopic loop resolution.
* [Bourgade–Huang, *Loop Equations Characterize Random Matrix Statistics*, arXiv:2607.07617v1](https://arxiv.org/abs/2607.07617v1), Theorem 1.9: the full-loop convergence criterion used in the sufficient theorem.
