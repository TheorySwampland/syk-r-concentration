# Uniform density and small-gradient bounds near critical families

Date: 2026-11-15. The entry was reread in full. Status: uniform bounds are proved on full coefficient neighborhoods of compact, spectrally isolated high-Hessian-rank families. The bounds include perturbations whose eigenvectors are not stabilizer states. A separate example explains why a generic high-rank witness does not control every degeneration of its annihilator.

## Uniform tube theorem

Fix \(N\), and write the full quartic Hamiltonian as

\[
H(J)=\binom N4^{-1/2}\sum_AJ_AQ_A.
\]

Let \(\mathcal K\) be a compact set of coefficient vectors such that:

* \(H(J)\) has exactly one zero eigenvalue for every \(J\in\mathcal K\), with all other eigenvalues bounded away from zero.
* The zero eigenvalue is critical in the complete coefficient space.
* Its real coefficient Hessian has rank at least \(r\geq3\).

Then there are a bounded open coefficient neighborhood \(\mathcal U\supset\mathcal K\), constants \(C,\epsilon_0,E_0,t_0>0\), and a unique small analytic eigenvalue branch \(\lambda\) on local charts covering \(\mathcal U\), for which

\[
\boxed{
\int_{\mathcal U}
\mathbf1_{\{|\lambda(J)-E|\leq t,\ \|\nabla_J\lambda(J)\|\leq\epsilon\}}
\,d\gamma_M(J)
\leq Ct\epsilon^{r-2}
}
\tag{1}
\]

whenever \(|E|\leq E_0\), \(0<t<t_0\), and \(0<\epsilon<\epsilon_0\). Here \(\gamma_M\) is the actual Gaussian coefficient measure. Also

\[
\int_{\mathcal U}\mathbf1_{\{|\lambda(J)-E|\leq t\}}\,d\gamma_M(J)
\leq Ct.
\tag{2}
\]

All other eigenvalues stay outside the selected energy window after shrinking \(\mathcal U\). Thus the local normalized mean spectral measure has a bounded density there.

The constants may depend on \(N\) and \(\mathcal K\). No uniform-in-\(N\) growth estimate is asserted.

## Proof

Compactness and the spectral isolation hypothesis give a common positive lower bound on the nonzero spectral gap. The coefficient map to \(H\) is Lipschitz, so the small eigenvalue is simple and analytic on sufficiently small full coefficient neighborhoods.

At every point of \(\mathcal K\), choose \(r\) coefficient directions on which the Hessian is nondegenerate. The corresponding \(r\)-th singular value stays positive on a sufficiently small neighborhood. Analytic Morse splitting in these directions, with all other coordinates retained as parameters, gives local analytic coordinates

\[
J=\Phi(z,w),\qquad
\lambda(\Phi(z,w))=q(z)+h(w),
\tag{3}
\]

where \(z\in\mathbb R^r\) and \(q(z)\) is a nondegenerate diagonal quadratic form with coefficients \(+1\) or \(-1\). This only requires a nondegenerate Hessian block of size \(r\); the total Hessian rank can be larger.

Take smaller relatively compact boxes inside these charts. The coordinate Jacobians and their inverses are bounded, and the pulled-back Gaussian density is bounded above. A finite collection of such boxes covers \(\mathcal K\), so all constants can be chosen uniformly.

The chain rule gives

\[
2|z|=\|\nabla_z(q+h)\|
\leq C_\Phi\|\nabla_J\lambda\|.
\tag{4}
\]

Therefore the small-gradient event in (1) restricts \(z\) to a ball of radius \(C\epsilon\).

For any nondegenerate quadratic form \(q\) in \(r\geq3\) variables, its Lebesgue pushforward from a ball of radius \(R\) has density bounded by

\[
C_rR^{r-2}.
\tag{5}
\]

For a definite form this follows from polar coordinates. For an indefinite form, polar coordinates in its positive and negative subspaces give the same bound; the potentially singular radial integral is finite for \(r>2\). Equivalently, one can first use the elementary three-variable bound \(CR\) and integrate the remaining \(r-3\) coordinates over a ball of radius \(R\).

Consequently, uniformly in the shift \(E-h(w)\),

\[
\operatorname{vol}_z\{
|q(z)+h(w)-E|\leq t,\ |z|\leq C\epsilon
\}
\leq Ct\epsilon^{r-2}.
\]

Integration over the bounded \(w\)-box, followed by the finite chart sum, proves (1). Applying (5) at a fixed chart radius proves (2). The argument uses full ambient coefficient boxes; it does not condition the perturbations to remain inside a stabilizer annihilator.

## Energy-local inverse-gradient moments

For every

\[
0<p<r-2,
\]

the same neighborhood satisfies

\[
\boxed{
\int_{\mathcal U}
\mathbf1_{\{|\lambda(J)-E|\leq t\}}
\|\nabla_J\lambda(J)\|^{-p}\,d\gamma_M(J)
\leq C_p t.
}
\tag{6}
\]

To see this, split at \(\epsilon_0\), use (2) for the part with larger gradient, and apply layer cake with (1):

\[
\int_0^{\epsilon_0}
\epsilon^{-p-1}
\gamma_M\{|\lambda-E|\leq t,\ \|\nabla\lambda\|<\epsilon\}
\,d\epsilon
\leq Ct\int_0^{\epsilon_0}\epsilon^{r-p-3}\,d\epsilon<\infty.
\]

This is a quantitative bound on the small-gradient contribution to the spectral coarea integral. It is not merely an assertion that the critical set has coefficient measure zero.

## Application to the actual annihilator families

Fix one of the quartic-flat states for which the preceding work constructs a simple-zero witness with full Hessian rank at least \(r\). On its linear real annihilator, every Hessian minor is rational in the coefficients, with denominator a power of the determinant on \(\psi^\perp\).

A witness makes some \(r\times r\) numerator polynomial nonzero. Therefore a nonempty Zariski-open subset of the annihilator consists of simple-zero points with Hessian rank at least \(r\). Every compact subset of that good set satisfies (1)–(6), including in a full coefficient neighborhood outside the annihilator.

For the certified block-code families, the octad construction supplies \(r=6(N-8)\). Thus, on every such compact good subset, (6) holds for every \(p<6(N-8)-2\). This is a fixed-\(N\), gap-controlled assertion; the chart constants need not remain bounded as the compact set approaches a multiple zero or a lower-rank Hessian.

At the two \(N=26\) states, the stronger fixed tangent-rank estimates apply at every simple-zero member: \(r=4000\) for Golay plus pair and \(r=5096\) for the nonproduct code. Hence any compact, gapped part of either complete simple-zero annihilator family has the corresponding tube estimates. Those finite-size statements do not require deleting a further Hessian-minor zero set.

## Compact simple-zero families with rank two

The high-rank witness also excludes persistent indefinite rank-two product nodes throughout its fixed-state annihilator, by [annihilator cubic test](annihilator-cubic-test.md).

It follows that any compact, gapped subset of that annihilator on which every Hessian has rank at least two has a full coefficient neighborhood satisfying the bounded-density estimate (2). At rank at least three use the preceding theorem. A definite rank-two block has bounded quadratic pushforward density. An indefinite rank-two block has normal form

\[
xy+h(w),
\qquad h\not\equiv0,
\]

and the logarithmic convolution argument in [full quartic critical geometry](full-quartic-critical.md) gives a bounded local density. A finite cover of the compact family makes the constant uniform.

No positive power of \(\epsilon\) in (1) is claimed for this rank-two extension. The unresolved simple-zero boundary is now the Hessian-rank-zero or rank-one locus; multiple zeros remain separate.

## A compact family containing double collisions

The companion [double-zero criterion](multiple-zero-regularization.md) allows part of the gap-closing boundary to be included. Fix a quartic-flat \(\psi\) whose annihilator has a high-rank simple-zero witness, and let \(\mathcal K\subset\mathcal A_\psi\) be compact. Suppose every point in \(\mathcal K\) has one of the following forms:

* Its zero is simple, and its full coefficient Hessian has rank at least two.
* Its zero space is exactly \(\operatorname{span}_{\mathbb C}\{\psi,\phi\}\), and the actual quartic transition map \(A\mapsto\langle\psi,A\phi\rangle\) has real rank two in \(\mathbb C\).

Then a full coefficient neighborhood of \(\mathcal K\) has a uniformly bounded local mean spectral density near zero. A uniform gap between the first and second eigenvalues is not required.

Indeed, each simple point has a bounded-density neighborhood by the preceding rank-two extension. Each double point has such a neighborhood by the exact two-dimensional cluster-block argument. A finite subcover of \(\mathcal K\), followed by a common smaller energy interval, gives one uniform constant for their union. Each estimate counts all eigenvalues in that energy interval, so overlapping simple and double charts do not omit a branch.

The spectral gap to a possible third zero cannot close within this compact family: its closure would have a zero space of dimension at least three, contrary to the hypotheses. No estimate is inferred for families whose closure reaches such a higher-multiplicity stratum.

This gives a concrete cover of part of the actual multiple-zero boundary, including full ambient perturbations that mix the prescribed state with its partner. The remaining configurations are simple zeros with Hessian rank at most one, double zeros with real transition rank at most one, and higher zero multiplicities.

## Why a witness alone does not control that boundary

There is a useful analytic limitation. Arbitrarily high generic Hessian rank along a fixed-state annihilator does not, by itself, make an entire neighborhood of a degenerate member integrable.

For any integer \(r\geq3\), define

\[
A(y,z)=
\begin{pmatrix}
0&0&z\\
0&z&y\\
z&y&0
\end{pmatrix},
\qquad
\mathcal H(x,y,z)=
\begin{pmatrix}
0&(x_1e_1)^*&\cdots&(x_re_1)^*\\
x_1e_1&A(y,z)&&0\\
\vdots&&\ddots&\\
x_re_1&0&&A(y,z)
\end{pmatrix}.
\tag{7}
\]

This is a homogeneous real symmetric linear pencil in \(x_1,\ldots,x_r,y,z\). Its distinguished first vector \(\psi\) has zero expectation in every coefficient direction. When \(x=0\) and \(z\neq0\), it is a simple zero eigenvector, because

\[
\det A(y,z)=-z^3,\qquad
e_1^*A(y,z)^{-1}e_1=\frac{y^2}{z^3}.
\]

The eigenvalue Hessian in the \(x\)-directions is

\[
-\frac{2y^2}{z^3}I_r.
\tag{8}
\]

Thus the fixed-state annihilator \(x=0\) has generic Hessian rank \(r\), and high-rank simple-zero witnesses occur arbitrarily near \(x=y=0,z=1\).

Nevertheless, the small eigenvalue near that point has the exact analytic factorization

\[
\lambda(x,y,z)
=-|x|^2y^2\,u(|x|^2,y^2,z),
\qquad u(0,0,1)=1,
\tag{9}
\]

where \(u\) is positive and bounded away from zero nearby.

For completeness, put \(s=|x|^2\). The Schur equation is

\[
\lambda=-s\,e_1^*(A(y,z)-\lambda I)^{-1}e_1.
\]

The implicit equation is analytic in \((\lambda,s,y^2,z)\), with a nonzero \(\lambda\)-derivative at \((0,0,0,1)\). Its unique small solution vanishes identically when either \(s=0\) or \(y^2=0\). Dividing by these two analytic coordinate factors gives (9); differentiating at the base point gives the stated unit value.

On any fixed small \(x\)-annulus and a \(z\)-interval around one, (9) is comparable to \(-y^2\). Every coefficient neighborhood of the degenerate member therefore has small spectral mass at least \(c\sqrt t\), and its central Poisson density diverges at least as \(t^{-1/2}\).

If a trace-zero example is desired, append the scalar block \(-rz\), which is nonzero near \(z=1\) and changes none of these conclusions.

This is not a quartic SYK or independent-Pauli counterexample: its coefficient directions are not the complete quartic involution family. It shows exactly why polynomial nonvanishing at a witness and generic high rank cannot replace a separate estimate at the low-rank boundary. The example remains a linear Hermitian pencil, so linearity alone does not remove that issue.

## Remaining geometric task

The estimates above give uniform local integrability on full neighborhoods of controlled compact portions of the actual critical families, and explicitly include nonstabilizer perturbations. They do not yet cover a whole normalized annihilator sphere because the spectral gap can close and the Hessian rank can fall.

To obtain the full finite-density theorem, the remaining lower-rank and multiple-zero strata must be covered by equally integrable local models, with constants that can be summed on a finite resolved cover. The companion [multiple-zero regularization](multiple-zero-regularization.md) supplies one genuine double-collision criterion. Neither criterion is established for every critical configuration.
