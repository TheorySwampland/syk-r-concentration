# Growing regularization on an exact moment fiber

Date: 2026-11-15. Status: a growing regularized covariance can be placed inside the existing five-invariant tangent space with the same asymptotic signed-loop cost. Its conditional diffusion and approximate chaos gap are derived below. A quantitative lower bound also shows that polynomial regularization still leaves exponentially large total coherent mobility. All new derivations are pending independent review.

## Result

Let \(Q=Q_4\) be the exact tangent projection for
\[
\mathcal I(J)=(R^2,\tau H^3,Y,F_{22},F),
\]
as in [one-body control](one-body-control.md), with \(R^2=\tau H^2\). Let \(U=(U_1,\ldots,U_r)\) be an \(L^2(\gamma_M;\Lambda^4\mathbb R^N)\)-orthonormal family of equivariant pure-chaos polynomial columns through degree \(L\). Here \(r\) denotes the number of columns.

Choose the fixed-fraction smooth invariant Gram cutoff \(\chi\) described below, and define
\[
V=\chi Q U,\qquad
P_{\varepsilon}=V(V^\top V+\varepsilon I_r)^{-1}V^\top,
\qquad
\widehat Q_\varepsilon=Q-P_\varepsilon.
\tag{1}
\]
The field \(V\), and hence \(P_\varepsilon\), extends smoothly by zero outside its Gram-regular support. On the regular domain of \(\mathcal I\),
\[
0\le P_\varepsilon\le Q,\qquad
0\le\widehat Q_\varepsilon\le Q,\qquad
\widehat Q_\varepsilon\nabla\mathcal I_j=0.
\tag{2}
\]
Thus the five invariants are preserved exactly.

For the physical Gaussian-divergence drift
\[
\mathcal B_\varepsilon
=M^{-1/2}\sum_A
\bigl[(P_\varepsilon J)_A-(\operatorname{div}P_\varepsilon)_A\bigr]Q_A,
\]
every fixed \(q\ge2\) obeys
\[
\|\|\mathcal B_\varepsilon\|\|_{L^q}
\le C_q\left[
\frac r{N^3}
+\frac{(2q-1)^{L/2}\sqrt{r(L+1)}}{N\sqrt\varepsilon}
\right].
\tag{3}
\]
After retaining its real counterterm, the complete signed-loop contribution has the same bound with an additional factor \(C_{p,K}/a_N\) and \(q=p+1\), under the usual assumption that \(D/b_N\) is uniformly bounded.

If \(U\) spans the entire equivariant polynomial module through degree \(L\), the actual cutoff frame has
\[
\boxed{\quad
\|\Pi_{\le L}[\chi\Psi\widehat Q_\varepsilon q(z)]\|_2
\le\frac{\sqrt\varepsilon}{2}\|\Psi q(z)\|_2
\quad}
\tag{4}
\]
for every invariant scalar \(\Psi\) satisfying the displayed integrability condition. As before, \(q_A(z)=\tau(Q_A(H-z)^{-1})\); the same assertion holds with \(q'\).

Consequently, for any fixed \(0<c<1\),
\[
L_N=\left\lfloor\frac{c\log N}{\log\log N}\right\rfloor,\qquad
\varepsilon_N=N^{c-1},\qquad r=r_{L_N}\le N^{2c+o(1)},
\tag{5}
\]
give a centered-loop cost at most
\(a_N^{-1}N^{-(1-c)/2+o(1)}\) and relative leakage at most
\(\tfrac12N^{-(1-c)/2}\). This supplies the exact moment preservation missing from the earlier [unconditioned regularization](regularized-chaos-removal.md).

Nevertheless, for a constant \(c_0>0\) and sufficiently large target sizes,
\[
\boxed{\quad
\mathbb E\operatorname{Tr}\!\left(\chi^2K^{\widehat Q_\varepsilon}\right)
\ge c_0 DN^{-10}\frac{\varepsilon}{\varepsilon+C_0r}.
\quad}
\tag{6}
\]
Here \(K^B_{ij}=\langle\nabla\lambda_i,B\nabla\lambda_j\rangle\) for a positive coefficient covariance \(B\). In (5), the right side of (6) is at least
\[
D\,N^{-11-c-o(1)}.
\tag{7}
\]
It therefore diverges exponentially. This is a global mobility statement; no central-density or local-contact obstruction is inferred from it.

## Cutoff and derivative bound

Let \(U_0\) be the five deterministically normalized raw columns from [Mehler bound](mehler-bound.md), of chaos degrees \(1,2,3,3,3\), and \(G_0=U_0^\top U_0\). Their span is the normal space removed by \(Q\).

Choose \(0\le\chi\le1\), invariant and smooth, equal to one on a fixed smaller good Gram set and supported where
\[
G_0\ge\kappa I_5,\qquad \operatorname{Tr}G_0\le C,
\tag{8}
\]
for fixed constants \(\kappa,C>0\). The established joint Gram bounds permit this with
\[
\mathbb P(\chi\ne1)\le C'e^{-c'N^{4/3}}.
\tag{9}
\]
One can use smooth functions of \(\det G_0\) and \(\operatorname{Tr}G_0\), with thresholds chosen inside the fixed limiting positive Gram matrix.

On (8), the standard span-projector differential gives
\[
\|\chi\,DQ\|_{\mathrm{HS}}\le C_\kappa\|DU_0\|_{\mathrm{HS}}.
\]
Differentiating the scalar Gram cutoff similarly gives
\[
|D\chi|\le C_{\kappa,C}\|DU_0\|_{\mathrm{HS}}
\]
on its transition support. The bounded degree and deterministic \(L^2\) normalization of \(U_0\) therefore imply, for every fixed \(s\ge2\),
\[
\|D\chi\|_{L^s}
+\|\|\chi DQ\|_{\mathrm{HS}}\|_{L^s}\le C_s.
\tag{10}
\]
No factor \(\sqrt M\) is introduced by differentiating \(\chi I\): we differentiate \(V=\chi Q U\) directly, rather than first bounding the full Hilbert–Schmidt derivative of the matrix \(\chi Q\).

Hypercontractivity for the new columns gives
\[
\|\|U\|_{\mathrm{HS}}\|_{L^s}\le(s-1)^{L/2}\sqrt r,\qquad
\|\|DU\|_{\mathrm{HS}}\|_{L^s}
\le(s-1)^{(L-1)/2}\sqrt{rL}.
\tag{11}
\]
The product rule, (10), (11), and Hölder give
\[
\begin{aligned}
\|DV\|_{\mathrm{HS}}
&\le |D\chi|\,\|U\|_{\mathrm{HS}}
+\|\chi DQ\|_{\mathrm{HS}}\|U\|_{\mathrm{op}}
+\|DU\|_{\mathrm{HS}},\\
\|\|DV\|_{\mathrm{HS}}\|_{L^q}
&\le C_q(2q-1)^{L/2}\sqrt{r(L+1)}.
\end{aligned}
\tag{12}
\]
These estimates allow pointwise dependencies among the columns.

Apply the regularized matrix differential from the preceding note to \(V\):
\[
\|DP_\varepsilon\|_{\mathrm{HS}}
\le\varepsilon^{-1/2}\|DV\|_{\mathrm{HS}}.
\tag{13}
\]
Equivariance and irreducibility of \(\Lambda^4\mathbb R^N\), for \(N>8\), give
\[
\mathbb EP_\varepsilon
=M^{-1}\mathbb E\operatorname{Tr}P_\varepsilon\,I,\qquad
\|\mathbb EP_\varepsilon\|_{\mathrm{HS}}\le r/\sqrt M.
\]
The dimension-free Gaussian-divergence estimate and its matrix lift, already verified and derived in [regularized chaos removal](regularized-chaos-removal.md), now yield (3), using the quartic operator bound \(CN/\sqrt M\). Thus the insertion of \(Q\) costs only a fixed-moment constant and a harmless hypercontractive factor at the degree in (5).

## Exact tangent identity and actual chaos leakage

Since \(QV=V\), the eigenvalues of \(P_\varepsilon\) on a singular vector of \(V\) are \(s^2/(s^2+\varepsilon)\), while \(Q\) is the identity there. This proves (2). On the orthogonal complement of the column space inside the tangent space, \(\widehat Q_\varepsilon\) is the identity.

More precisely,
\[
\chi\widehat Q_\varepsilon U
=\widehat Q_\varepsilon V
=\varepsilon V(V^\top V+\varepsilon I)^{-1}.
\tag{14}
\]
For every deterministic \(a\in\mathbb C^r\),
\[
\|\chi\widehat Q_\varepsilon Ua\|
\le\frac{\sqrt\varepsilon}{2}\|a\|.
\tag{15}
\]
At points where \(\chi=0\), both sides in (14) are understood through their smooth zero extensions.

The field \(\chi\Psi\widehat Q_\varepsilon q\) is equivariant. Its deterministic chaos projection through degree \(L\) therefore belongs to the complex span of the \(U_\alpha\). Testing against \(Ua\), with \(\|a\|=1\), gives
\[
\begin{aligned}
\left|\mathbb E\langle\chi\Psi\widehat Q_\varepsilon q,Ua\rangle\right|
&\le\mathbb E\!\left[|\Psi|\,\|q\|\,
\|\chi\widehat Q_\varepsilon Ua\|\right]\\
&\le\frac{\sqrt\varepsilon}{2}\|\Psi q\|_2.
\end{aligned}
\]
This proves (4) without commuting an adaptive matrix with a chaos projection.

The degree-zero through degree-three part still vanishes exactly, by the original equivariant-module theorem: the field remains pointwise orthogonal to all five old columns. Regularization introduces leakage only in the further degrees.

Removing the outer cutoff gives the explicit additional error
\[
\|\Pi_{\le L}[\Psi\widehat Q_\varepsilon q]\|_2
\le\frac{\sqrt\varepsilon}{2}\|\Psi q\|_2
+\|\mathbf1_{\{\chi\ne1\}}\Psi q\|_2.
\tag{16}
\]
For bounded products of fixed unfolded resolvents and physical heights comparable to \(D^{-1}\), the second term is bounded by
\(\exp[-cN^{4/3}+O_p(N)]\), using (9) and the deterministic resolvent norm. For an arbitrary \(L^2\) invariant multiplier, (16) is the statement available; no uniform exceptional-set control is inferred merely from its integrability.

## Loop accounting

The field \(P_\varepsilon\) is globally smooth and has all fixed Gaussian Sobolev moments. Thus its full signed covariance contribution is exactly
\[
\mathcal C_{N,p}^{\varepsilon}
=-\frac{D}{a_Nb_N}
\mathbb E\!\left[
\operatorname{Tr}\bigl(\mathcal B_\varepsilon(b_NH-w_1)^{-1}\bigr)\Xi
\right],
\tag{17}
\]
where \(\Xi=\prod_{j=2}^p\operatorname{Tr}(b_NH-w_j)^{-1}\).
Define
\[
\gamma_{\varepsilon,N}
=-\frac{D}{a_Nb_N}\operatorname{Re}
\operatorname{Tr}\bigl(\mathcal B_\varepsilon(b_NH-i)^{-1}\bigr).
\tag{18}
\]
The one-source background-cancellation bound gives
\[
\frac{\left|\mathcal C_{N,p}^{\varepsilon}
-\mathbb E[\gamma_{\varepsilon,N}\Xi]\right|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,K}}{a_N}\|\|\mathcal B_\varepsilon\|\|_{L^{p+1}}.
\tag{19}
\]
Here \(D/b_N\) is uniformly bounded and all sources lie in a fixed nonreal compact set. The extra real term (18) is added to the already retained five-direction counterterms in the complementary signed comparison.

For a globally smooth version of that comparison, start with the established cut version of \(I-Q\). Its range remains in the old five-dimensional normal space, while \(P_\varepsilon\) has tangent range. Their sum is still a contraction. The old cutoff-removal estimate transfers to the resulting bounded residual covariance. This does not require an unproved uniform moment for the uncut divergence of \(Q\).

The ensemble and the unfolding are unchanged. Exact preservation of \(\mathcal I\) is a property of the conditional residual process below, not a new assumption about the Gaussian ensemble.

## Conditional diffusion

Almost every Gaussian point lies on a compact regular fiber of \(\mathcal I\), as established for the five-invariant map in [one-body control](one-body-control.md). Fix a connected component \(\Sigma\) of such a fiber.

On its tangent space, Woodbury's identity gives
\[
\widehat Q_\varepsilon
=Q(I+\varepsilon^{-1}VV^\top)^{-1}Q.
\tag{20}
\]
It is smooth and positive definite there. In particular
\[
\widehat Q_\varepsilon
\ge\frac{\varepsilon}{\varepsilon+\|V\|_{\mathrm{op}}^2}\,Q.
\tag{21}
\]
Compactness supplies a positive minimum
\[
d_\Sigma=
\frac{\varepsilon}{\varepsilon+\sup_\Sigma\|V\|_{\mathrm{op}}^2}>0.
\]
A smooth tangent square root is
\(Q(I+\varepsilon^{-1}VV^\top)^{-1/2}\).

The ambient divergence-form generator
\[
\mathscr L_{\widehat Q}f
=\frac12e^{|J|^2/2}
\operatorname{div}\!\left(e^{-|J|^2/2}\widehat Q_\varepsilon\nabla f\right)
\tag{22}
\]
annihilates every \(\mathcal I_j\), and its quadratic variation on each such function vanishes. The compact-fiber extension argument in [regular fiber](regular-fiber.md) gives a unique global diffusion on \(\Sigma\). Gaussian coarea disintegration gives the same conditional invariant measure as before, with density proportional to
\[
\frac1{R\sqrt{XZ_2Z_3Z_4}}
\]
relative to induced fiber volume. The covariance changes the Dirichlet form, not this measure.

For every smooth \(f\) on \(\Sigma\),
\[
d_\Sigma\,\mathcal E_Q(f,f)
\le\mathcal E_{\widehat Q}(f,f)
\le\mathcal E_Q(f,f).
\tag{23}
\]
Thus each fixed connected component retains a positive spectral gap, at least \(d_\Sigma\) times its old gap. No bound uniform in \(N\) or in the realized fiber is asserted. The previous curvature theorem for the metric associated with \(Q\) is not automatically a curvature theorem for the changed covariance (20).

## The remaining global mobility floor

Equation (21) is a pathwise obstruction to making all spectral mobility exponentially small by polynomial regularization. Since \(\|V\|_{\mathrm{op}}\le\|U\|_{\mathrm{HS}}\),
\[
K^{\widehat Q_\varepsilon}
\succeq
\frac{\varepsilon}{\varepsilon+\|U\|_{\mathrm{HS}}^2}K^Q.
\tag{24}
\]
The [harmonic fifth-chaos calculation](fifth-chaos-insertion.md) proves
\[
\|Q C_h\|^2/\zeta_h\longrightarrow1
\quad\text{in }L^1,\qquad
\zeta_h\sim8{,}515{,}584\,N^{-6},
\qquad
Q\nabla_J\tau H^5=\frac5{\sqrt M}Q C_h.
\]
The exact Rayleigh identity from the [five-cycle witness](remaining-coherent-mobility.md) is
\[
\frac{(\lambda^4)^\top K^Q\lambda^4}{\|\lambda^4\|^2}
=\frac{D}{25\tau H^8}\|Q\nabla_J\tau H^5\|^2
=\frac{D}{M\tau H^8}\|Q C_h\|^2.
\]
Since \(\mathbb E\tau H^8\le105\), concentration of the numerator and Markov's inequality for the denominator supply constants \(p_0,c_0>0\) such that
\[
\mathbb P\{\lambda_{\max}(K^Q)\ge c_0DN^{-10}\}\ge p_0
\]
for all sufficiently large target sizes. Its event may also require \(\chi=1\), at a cost tending to zero by (9).

Orthonormality gives \(\mathbb E\|U\|_{\mathrm{HS}}^2=r\). Markov's inequality with \(C_0\ge4/p_0\) removes an event of probability at most \(p_0/4\) when imposing
\(\|U\|_{\mathrm{HS}}^2\le C_0r\).
Intersecting these events and applying (24) proves a constant-probability eigenvalue bound, and hence (6) by taking the trace and expectation.

For (5), the multiplier in (6) is bounded below by
\[
\frac{\varepsilon_N}{\varepsilon_N+C_0r_{L_N}}
\ge N^{-1-c-o(1)}.
\]
Together with the \(N^{-10}\) Rayleigh scale, this proves (7). The harmonic norm computation sharpens the earlier fixed-minor exponent; no central localization is needed for this deduction.

The earlier unconditioned regularization has an even simpler floor. If
\[
Q_\varepsilon^{\rm un}
=I-U(U^\top U+\varepsilon I)^{-1}U^\top,
\]
then \(Q_\varepsilon^{\rm un}\ge
\varepsilon(\varepsilon+\|U\|_{\mathrm{HS}}^2)^{-1}I\).
The original covariance \(K\) has the exact radial Rayleigh quotient
\[
\frac{\lambda^\top K\lambda}{\|\lambda\|^2}=\frac DM.
\tag{25}
\]
Indeed \(G\lambda=(D/M)J\) for the matrix \(G\) of eigenvalue gradients, by differentiating \(\tau H^2=|J|^2/M\). Consequently, with fixed positive probability,
\[
\lambda_{\max}(K^{Q_\varepsilon^{\rm un}})
\ge\frac DM\frac{\varepsilon}{\varepsilon+C_0r}.
\tag{26}
\]
Thus the soft remover alone does not eliminate even the radial coherent covariance exactly. The tangent construction (1) removes this particular defect, while (6) detects the further coherent direction that remains.

If one demanded an order-one bound for the total covariance mass in (6), its necessary parameter condition would be
\[
\frac{\varepsilon}{\varepsilon+C_0r}\lesssim\frac{N^{10}}D.
\tag{27}
\]
For a polynomial number of columns this requires exponentially small regularization. The established drift upper bound (3), which contains \(\varepsilon^{-1/2}\), then ceases to give a small error. This is a conflict between the present estimates for that stronger global target; it is not a lower bound on the actual drift.

## Remaining scope

The construction combines exact five-moment preservation with a growing approximate equivariant chaos gap and a controlled signed drift. It yields a legitimate compact-fiber process with the same conditional measure. It does not establish horizontal spectral mixing, a uniform conditional gap, or a unitary covariance on microscopic resolvent tests.

The floor (6) is integrated over all energies. A coherent spectral profile can vanish or cancel at the center, and the complete signed hierarchy retains all real counterterms. Therefore neither (6) nor (26) refutes the fixed-center Sine₂ proposition. A central profile and a signed microscopic stability estimate are still needed. General canonical-density finiteness remains a separate unresolved requirement.

This note adds no computation or prior certificate replay. Its harmonic norm input uses the new finite exact graph enumeration recorded in [fifth-chaos insertion](fifth-chaos-insertion.md).
