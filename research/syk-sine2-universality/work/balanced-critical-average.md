# Averaging a degenerate balanced crossing after Spin reduction

Date: 2026-11-15. The entry was reread in full. Status: this note proves a local spectral-mass bound under a definite-compression condition in the actual full quartic space. It also identifies an exact Spin obstruction to imposing that condition before reduction. The condition has not been established at every actual critical zero, so general finiteness of \(c_N\) remains open.

The [normalized Schur reduction](joint-schur-regularization.md) isolates balanced crossings, and the [annihilator cubic test](annihilator-cubic-test.md) treats several indefinite rank-two cases. The present calculation concerns simple critical zeros whose eigenvalue Hessian has rank zero or one. Its estimate averages a full open coefficient neighborhood, including all annihilator parameters; it is not a bound on a lower-dimensional selected-noise model.

## Actual coefficient geometry

Work with the unnormalized real quartic space

\[
\mathcal V_4=\operatorname{span}_{\mathbb R}\{Q_A:|A|=4\}
\]

on the positive-parity Hilbert space. Multiplying the entire pencil by \(M^{-1/2}\) changes constants but not the criterion.

Suppose \(H_0\in\mathcal V_4\) has a simple zero eigenvector \(\psi\), normalized to one, and that this eigenvalue is critical in the full coefficient space. Thus

\[
H_0\psi=0,\qquad
\langle\psi,Q_A\psi\rangle=0
\quad\text{for every }A.
\tag{1}
\]

Put

\[
\begin{aligned}
\mathcal A_\psi&=\{K\in\mathcal V_4:K\psi=0\},\\
T(K)&=K\psi,\qquad W=T(\mathcal V_4),\\
R&=(H_0|_{\psi^\perp})^{-1}.
\end{aligned}
\tag{2}
\]

The spaces \(W\) and all tangent spaces below are real, with inner product \(\operatorname{Re}\langle\cdot,\cdot\rangle\). Flatness in (1) makes \(W\) complex-orthogonal to \(\psi\).

The simple eigenvalue has real Hessian

\[
\mathcal B(K,L)=-2\operatorname{Re}\langle K\psi,RL\psi\rangle.
\tag{3}
\]

If \(\mathcal R=\ker\mathcal B\), define the inverse-tangent radical

\[
E=RT(\mathcal R)=RW\cap W^{\perp_{\mathbb R}}.
\tag{4}
\]

Let \(\mathfrak g\) be the represented real Lie algebra of Spin rotations, written as skew-Hermitian quadratic Clifford operators. Its coefficient-orbit tangent is

\[
\mathcal O=\{[X,H_0]:X\in\mathfrak g\}\subset\mathcal V_4.
\tag{5}
\]

Every commutator in (5) is a genuine quartic direction. Let \(P_\perp\) denote complex-orthogonal projection off \(\psi\), and set

\[
E_{\mathrm{spin}}
=\operatorname{span}_{\mathbb R}\{P_\perp X\psi:X\in\mathfrak g\}.
\tag{6}
\]

## The forced radical is stronger than a trace obstruction

For every \(X\in\mathfrak g\),

\[
T([X,H_0])=-H_0X\psi,
\qquad
RT([X,H_0])=-P_\perp X\psi.
\tag{7}
\]

Moreover, for every quartic \(Q\),

\[
\operatorname{Re}\langle X\psi,Q\psi\rangle
=\frac12\langle\psi,[Q,X]\psi\rangle=0,
\tag{8}
\]

because \([Q,X]\) is quartic. Equations (7)–(8) show

\[
\mathcal O\subset\mathcal R,\qquad E_{\mathrm{spin}}\subset E.
\tag{9}
\]

Now take \(K\in\mathcal A_\psi\). For every \(X\in\mathfrak g\),

\[
K P_\perp X\psi
=KX\psi=-[X,K]\psi\in W.
\tag{10}
\]

Consequently

\[
\boxed{
\operatorname{Re}\langle v,Kw\rangle=0
\quad
(v\in E,\ w\in E_{\mathrm{spin}},\ K\in\mathcal A_\psi).
}
\tag{11}
\]

Thus the Spin tangent is in the real radical of every annihilator compression to \(E\). The obstruction is not merely that an average of such quadratic forms vanishes.

Each form therefore descends canonically to

\[
\overline E=E/E_{\mathrm{spin}},
\qquad
\overline q_K([v],[w])
=\operatorname{Re}\langle v,Kw\rangle.
\tag{12}
\]

Strict definiteness on the unreduced space \(E\) is impossible whenever \(E_{\mathrm{spin}}\ne0\). It is the quotient form (12) that is relevant for averaging.

## A coefficient chart that removes the forced radical

Write

\[
r=\dim_{\mathbb R}W,\qquad
p=\dim_{\mathbb R}E_{\mathrm{spin}},\qquad
s=\operatorname{rank}\mathcal B.
\tag{13}
\]

Choose \(X_1,\ldots,X_p\in\mathfrak g\) for which the commutators \([X_j,H_0]\) form a complement of \(\mathcal A_\psi\) in \(\mathcal A_\psi+\mathcal O\). Choose a real coefficient space \(L\) complementary to \(\mathcal A_\psi+\mathcal O\) in \(\mathcal V_4\). Then

\[
\dim L=r-p,\qquad
\mathcal V_4
=\operatorname{span}_{\mathbb R}\{[X_j,H_0]\}_{j=1}^p
\oplus\mathcal A_\psi\oplus L.
\tag{14}
\]

The map

\[
\Phi(\theta,a,e)
=
e^{X(\theta)}(H_0+a+e)e^{-X(\theta)},
\qquad
X(\theta)=\sum_{j=1}^p\theta_jX_j,
\tag{15}
\]

has invertible differential at \((0,0,0)\). The analytic inverse-function theorem makes it an analytic coordinate chart for a full neighborhood of \(H_0\).

Let \(\lambda(a,e)\) be the small simple eigenvalue of \(H_0+a+e\). Conjugation invariance gives

\[
\lambda(\Phi(\theta,a,e))=\lambda(a,e).
\tag{16}
\]

Every sufficiently small \(a\in\mathcal A_\psi\) preserves the exact eigenvector and simple eigenvalue zero. Its first derivative in every quartic direction is still zero, since the eigenvector is still \(\psi\). Therefore

\[
\lambda(a,0)=0,\qquad d_e\lambda(a,0)=0.
\tag{17}
\]

The Hessian on \(L\) has rank \(s\). Its radical is mapped by \(RT\) isomorphically onto a complement of \(E_{\mathrm{spin}}\) in \(E\). In particular

\[
d:=\dim\overline E=r-p-s.
\tag{18}
\]

The Gaussian coefficient density and the Jacobian of (15) are bounded on a sufficiently small chart. To prove a local Gaussian spectral-mass bound, it consequently suffices to bound the Lebesgue sublevel volume of \(\lambda(a,e)\). The \(\theta\) variables contribute only a bounded factor.

## A local averaging criterion

**Criterion.** In the actual quartic setting (1)–(18), suppose there is \(K\in\mathcal A_\psi\) for which \(\overline q_K\) is strictly positive definite or strictly negative definite. Either of the following hypotheses implies bounded local spectral density at zero:

* The eigenvalue Hessian has rank \(s=0\), and \(d\ge3\).
* The eigenvalue Hessian has rank \(s=1\), and \(d\ge2\).

More precisely, there are a coefficient neighborhood \(U\) of \(H_0\), a constant \(C_U<\infty\), and \(s_0>0\) such that

\[
\mathbb E\!\left[
\mathbf 1_{\{H\in U\}}
\operatorname{Tr}\mathbf 1_{[-\varepsilon,\varepsilon]}(H)
\right]
\le C_U\varepsilon
\qquad(0<\varepsilon<s_0).
\tag{19}
\]

Only the eigenvalue continuing the simple zero can enter this interval if \(U\) and \(s_0\) are small enough. The expectation in (19) is under the full, nondegenerate Gaussian law of all actual quartic coefficients.

The same argument applies to any locally bounded coefficient density. Constants can depend on the base point, its nonzero spectral gap, the chart, and the strict-definiteness margin.

### Variation of the weak curvature

Write \(a=tK+z\), with \(z\) in a fixed complement of \(K\) in \(\mathcal A_\psi\). On \(\psi^\perp\),

\[
\left.\frac{d}{dt}(H_0+tK)^{-1}\right|_{t=0}
=-RKR.
\tag{20}
\]

Thus the derivative of the transverse Hessian is

\[
\left.\partial_t\mathcal B_{H_0+tK}(u,v)\right|_{t=0}
=
2\operatorname{Re}\langle RTu,KRTv\rangle.
\tag{21}
\]

On its radical, (21) is definite precisely under the quotient hypothesis. Replacing \(K\) by \(-K\) if necessary makes it positive.

### Rank zero

Here \(e=y\in\mathbb R^d\). Set \(h(y,t,z)=\lambda(tK+z,y)\). Equation (17) gives \(h(0,t,z)=0\) and \(d_yh(0,t,z)=0\) for every small \(t,z\). Equations (20)–(21), continuity, and Taylor's formula with integral remainder imply, after shrinking the coordinate box,

\[
\partial_t h(y,t,z)\ge c|y|^2.
\tag{22}
\]

For fixed \(y\ne0,z\), the admissible \(t\)-set in \(\{|h|\le\varepsilon\}\) has length at most

\[
C\min\{1,\varepsilon/|y|^2\}.
\tag{23}
\]

Its joint volume is therefore bounded by

\[
C\int_0^\delta
\rho^{d-1}\min\{1,\varepsilon/\rho^2\}\,d\rho.
\tag{24}
\]

For \(d>2\), the part below \(\sqrt\varepsilon\) is \(O(\varepsilon^{d/2})\), and the part above is

\[
O\!\left(
\varepsilon\int_{\sqrt\varepsilon}^{\delta}\rho^{d-3}\,d\rho
\right)
=O(\varepsilon).
\tag{25}
\]

All remaining \(z\) and orbit coordinates range over bounded sets. This proves (19) in the rank-zero case.

### Rank one

Split \(e=(x,y)\), where \(x\) is the one nondegenerate Hessian coordinate and \(y\in\mathbb R^d\) is its radical. The analytic Morse lemma with parameters \((t,z)\) gives a locally invertible change of the \(x\) coordinate such that

\[
\lambda=\epsilon x^2+h(y,t,z),
\qquad \epsilon\in\{1,-1\}.
\tag{26}
\]

This change preserves the identities

\[
h(0,t,z)=0,\qquad d_yh(0,t,z)=0.
\tag{27}
\]

At the base point, the mixed \(x,y\) Hessian vanishes. The Hessian of the residual is the Schur complement of the \(x,x\) Hessian. Its first \(t\)-derivative at the base point is consequently just the \(t\)-derivative of the original \(y,y\) Hessian: the derivative of the mixed-block correction is zero. Equation (21) therefore yields, uniformly in a smaller box,

\[
\partial_t h(y,t,z)\ge c|y|^2,\qquad
|h(y,t,z)|\le C|y|^2.
\tag{28}
\]

The first inequality bounds the \(t\)-length as in (23). The second shows that

\[
|\epsilon x^2+h|\le\varepsilon
\quad\Longrightarrow\quad
|x|\le C'|y|+\sqrt\varepsilon.
\tag{29}
\]

Fubini's theorem gives the joint sublevel-volume bound

\[
C\int_0^\delta
\rho^{d-1}(\rho+\sqrt\varepsilon)
\min\{1,\varepsilon/\rho^2\}\,d\rho.
\tag{30}
\]

Below \(\sqrt\varepsilon\), this is \(O(\varepsilon^{(d+1)/2})\). Above it, the two terms are

\[
O\!\left(
\varepsilon\int_{\sqrt\varepsilon}^{\delta}\rho^{d-2}\,d\rho
\right)
+
O\!\left(
\varepsilon^{3/2}
\int_{\sqrt\varepsilon}^{\delta}\rho^{d-3}\,d\rho
\right).
\tag{31}
\]

Both are \(O(\varepsilon)\) for \(d\ge2\). At the endpoint \(d=2\), the second term is \(O(\varepsilon^{3/2}|\log\varepsilon|)\), still \(O(\varepsilon)\). This proves (19).

### Resolvent consequence

The interval bound (19) implies

\[
\sup_{0<\eta<\eta_0}
\mathbb E\!\left[
\mathbf 1_{\{H\in U\}}
\operatorname{Tr}\frac{\eta}{H^2+\eta^2}
\right]<\infty.
\tag{32}
\]

For example, apply the interval estimate to dyadic annuli around zero, and use the fixed local spectral gap for the other eigenvalues. Thus this criterion controls the Poisson response at a balanced critical crossing without requiring a nonzero first derivative of any scalar pivot.

The dimension assumptions in the proof are explicit. The same estimates yield only \(O(\varepsilon|\log\varepsilon|)\) for rank zero with \(d=2\), and for rank one with \(d=1\). They do not establish a finite central density in those endpoint cases.

## A finite-dimensional alternative for the hypothesis

Choose any real basis of \(\overline E\), and let

\[
\mathscr L_\psi(H_0)
=\{\operatorname{Mat}(\overline q_K):K\in\mathcal A_\psi\}
\subset\operatorname{Sym}_d(\mathbb R).
\tag{33}
\]

The definiteness hypothesis is exactly

\[
\mathscr L_\psi(H_0)\cap\operatorname{Sym}^{++}_d\ne\varnothing.
\tag{34}
\]

Since \(\mathscr L_\psi(H_0)\) is a linear space, its failure is equivalent by finite-dimensional separation to the existence of

\[
0\ne Z\succeq0,\qquad
\operatorname{Tr}\!\left(
Z\,\operatorname{Mat}(\overline q_K)
\right)=0
\quad\text{for every }K\in\mathcal A_\psi.
\tag{35}
\]

Writing \(Z\) as a sum of real rank-one matrices gives representatives \(v_1,\ldots,v_m\in E\), not all zero in the quotient, such that

\[
\sum_{j=1}^m\langle v_j,Kv_j\rangle=0
\quad\text{for every }K\in\mathcal A_\psi.
\tag{36}
\]

If \(\mu(v)=(\langle v,Q_Av\rangle)_A\), this is the actual coefficient condition

\[
\boxed{
\sum_{j=1}^m\mu(v_j)\in
(\ker T)^\perp=\operatorname{im}T^*.
}
\tag{37}
\]

Thus the proposed local mechanism either succeeds through one annihilating quartic, or has a positive-semidefinite moment certificate of failure. The symmetry directions alone cannot supply (35), because they were removed before forming the quotient.

## Scope and remaining gap

This is a sufficient actual-model criterion with a full-neighborhood estimate. It does not assume independent full-matrix offdiagonal noise, a uniform bilinear-gradient lower bound, or a separately bounded inverse Schur absorption. The recently certified quartic-flat simple critical zeros are compatible with the calculation: their first derivatives vanish, while the criterion concerns how their weak Hessian changes inside their complete actual annihilator.

No proof is currently available that every rank-zero or rank-one actual quartic critical point satisfies (34), or that every failure certificate (35) can be regularized by a different set of actual Gaussian directions. In particular, the nonzero derivative required by (21) does not follow from the existence of a remote high-Hessian-rank member of the same annihilator. The explicit [annihilator averaging obstruction](balanced-annihilator-average.md) shows why generic rank information alone is insufficient for a general Hermitian pencil; that comparison example is not a quartic SYK counterexample.

The later [actual quotient obstruction](quotient-positivity-scope.md) proves that strict quotient definiteness is false at some full-quartic simple critical points, with an exact certificate and an all-large-size extension. Those points belong to product-code families whose complete simple-zero annihilators have the uniform high-rank bound in [real-form rank](quotient-moment-identity.md). They are locally integrable and do not refute the criterion specifically in ranks zero and one. The restricted applicability question above remains open.

Multiple-zero strata are also outside the simple-branch argument. A covering of all angular zero strata by bounded local density charts would combine with compactness and the already established Gaussian radial decomposition to give fixed-\(N\) finiteness. The present criterion does not provide that covering, and it supplies no uniform counting moments for the separate microscopic drift bridge.
