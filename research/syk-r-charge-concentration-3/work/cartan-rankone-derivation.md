# Exclusion of one decomposable rank-one derivation defect

Date: 2026-10-28. Status: the generic actual-pair theorem below is proved for every \(p=2s\ge4\). It permits one derivation and one decomposable coefficient functional; no positive-dimensional family of derivations is required. The argument is new and has not received a separate independent review.

This strengthens the zero-defect theorem and supplies the annihilating-functional case of the sharp Cartan component. It does not exclude a general projected non-conformally-symplectic derivation.

## Exact actual statement

Put

$$
p=2s\ge4,\quad N=3p+2,\quad D=\omega^s,\quad
V=E_p/\mathbb CD,\quad T=E_{2p}/DE_p,\quad
\bar T=T/CZ.
$$

Keep the same injective actual base \(C\). Work on the simultaneous one-carrier base open of [global-section-derivation-closure.md](global-section-derivation-closure.md).

**Theorem.** There is a nonempty open of the actual base and critical coefficient pair \((\alpha,\beta)\in V^2\) on which no nonzero
\(\delta\in\mathfrak{csp}(W,\omega)\), nonzero decomposable critical functional \(\lambda\in\Lambda^pW^*\) annihilating \(D\), and arbitrary \(t_0,t_1\in\bar T\) satisfy

$$
\boxed{
[\delta(\alpha\theta)]=\lambda(\theta)t_0,\qquad
[\delta(\beta\theta)]=\lambda(\theta)t_1
\quad(\theta\in V).}
\tag{1}
$$

The derivation, functional, and target vectors may depend arbitrarily on the actual coefficients. Both equations use one shared actual quotient. No invariance of \(CZ\) under \(\delta\) is assumed.

The proof overcounts the possible \(\lambda\)'s by the entire projective Grassmannian of decomposable \(p\)-forms. Thus the additional conditions \(\lambda(\alpha)=\lambda(\beta)=0\), when available, are not needed for the incidence estimate.

## A symmetric scalar form from the actual quotient

Let

$$
J=\bar T^*\subset T^*
$$

be the dual of the actual quotient. Under exterior Poincaré duality,

$$
T^*\cong P^{p+2}W^*
$$

up to the harmless symplectic identification of \(W\) with its dual: it consists of degree-\((p+2)\) forms \(\psi\) satisfying \(D\psi=0\).

For a fixed nonzero \(\delta\), the invariant-carrier argument in [global-section-derivation-closure.md](global-section-derivation-closure.md) supplies a decomposable critical carrier \(V_\rho\subset T\) that is preserved by \(\delta\), on which its action has rank at least

$$
R_p=\binom{2p}{p-1}-1.
$$

The simultaneous one-carrier theorem makes \(V_\rho\to\bar T\) injective. Hence this is a lower bound for the rank of the actual linear map from the whole target, not only for a coefficient evaluation:

$$
\boxed{
\operatorname{rank}(T\xrightarrow{\delta}T\to\bar T)
=\dim\delta^*J\ge R_p.}
\tag{2}
$$

For \(p\ge4\), one has \(R_p>2p+1\). For example,
\(\binom{2p}{p-1}\ge\binom{2p}{3}\ge14p>2p+2\).
A linear space consisting entirely of decomposable degree-\((p+2)\) forms has dimension at most
\(\max\{N-(p+2)+1,p+3\}=2p+1\), by the alpha/beta classification. Thus \(\delta^*J\) contains a nondecomposable form

$$
\psi=\delta^*\varphi,\qquad\varphi\in J.
$$

The actual coefficient map is

$$
\mathcal G_\delta:V\longrightarrow\operatorname{Hom}(V,\bar T),
\qquad
\alpha\longmapsto\bigl(\theta\longmapsto[\delta(\alpha\theta)]\bigr)
$$

Here \(\delta^*\) is the adjoint of its action on \(T\). It need not preserve \(J\). The associated scalar bilinear form is

$$
B_\psi(\alpha,\theta)
=\varphi(\delta(\alpha\theta))
=\langle\psi,\alpha\theta\rangle.
\tag{3}
$$

It is symmetric because \(p\) is even. Its rank on \(V\) is the ordinary exterior multiplication rank of \(\psi\) on \(E_p\): the removed line \(\mathbb CD\) already lies in its radical.

The all-parameter raw second-minimum theorem in [raw-exterior-rank-gap.md](raw-exterior-rank-gap.md) applies to this nondecomposable \(\psi\). It gives

$$
\boxed{
\operatorname{rank}B_\psi\ge
R_*:=\binom{2p}{p}+2\binom{2p-2}{p-1}
=\frac{3p-1}{2p-1}\binom{2p}{p}.}
\tag{4}
$$

No quotient-rank estimate is being transferred through \(D\): the scalar form in (3) is already the actual dual pairing, and its exterior representative is known to be nondecomposable by (2).

## One scalar form bounds the full rank-one condition

For fixed nonzero \(\delta\) and decomposable \(\lambda\), put

$$
U_{\delta,\lambda}
=
\{\alpha\in V:
\mathcal G_\delta(\alpha)\in\lambda\otimes\bar T\}.
$$

This is a linear subspace. Pairing with the single \(\varphi\) chosen above gives

$$
U_{\delta,\lambda}
\subseteq
\{\alpha:B_\psi(\alpha,-)\in\mathbb C\lambda\}.
$$

For a linear map of rank \(r\), the inverse image of a line has codimension at least \(r-1\). Hence

$$
\boxed{\operatorname{codim}_V U_{\delta,\lambda}\ge R_*-1.}
\tag{5}
$$

No parameter cost for \(\psi\) or \(\varphi\) is charged: their existence for every \(\delta\) proves the uniform bound (5). There is no assertion that the same scalar form works for different derivations.

The free target vectors \(t_0,t_1\) in (1) have disappeared from the estimate. Their existence is exactly the requirement that \(\alpha,\beta\in U_{\delta,\lambda}\).

## Uniform incidence for every \(p\ge4\)

The projective derivation parameter space has dimension

$$
d_\delta=\dim\mathbb P\mathfrak{csp}(W)
=\frac{(3p+2)(3p+3)}2.
$$

The full decomposable-functional Grassmannian has dimension

$$
d_\lambda=p(N-p)=p(2p+2).
$$

By (5), the incidence of (1) has dimension at most

$$
2\dim V-2(R_*-1)+d_\delta+d_\lambda.
\tag{6}
$$

For every \(p\ge4\),

$$
\boxed{2(R_*-1)>d_\delta+d_\lambda.}
\tag{7}
$$

A uniform scalar proof uses \(\binom{2p}{p}\ge\binom{2p}{4}\). The resulting lower bound for the difference in (7) is

$$
\frac{12p^4-34p^3-11p^2-63p-30}{6}.
$$

Writing \(p=t+4\), its numerator becomes

$$
12t^4+158t^3+733t^2+1289t+438>0.
$$

Thus (6) is strictly smaller than \(2\dim V\), uniformly including the smallest interaction order. No separate endpoint rank calculation or scalar limiting case is needed.

## One shared actual open

The condition
\(\mathcal G_\delta(\alpha)\in\lambda\otimes\bar T\)
is closed in the corresponding projective \(([\delta],[\lambda])\)-parameter family. Projection from those projective parameters is proper. The strict incidence estimates therefore give a proper closed exceptional subset of \(V^2\), for every base on the stated simultaneous carrier open.

The same construction in the joint actual base-pair family gives a nonempty coefficient open. Intersecting with the previously established opens retains the identical base and first-layer coefficients. This proves the theorem simultaneously for every allowed coefficient-dependent \(\delta,\lambda,t_0,t_1\).

## Application to a sharp Cartan fiber

Suppose an actual invisible transport has been classified as

$$
T_k=\delta_{\rm crit}+\lambda\otimes w,
$$

with \(\lambda\) decomposable and

$$
\lambda(D)=\lambda(a)=\lambda(b)=0.
$$

Its input descent makes \(\delta\) conformally symplectic. Its actual transport equations become

$$
[\delta(\alpha\theta)]
=-\lambda(\theta)F_aw,\qquad
[\delta(\beta\theta)]
=-\lambda(\theta)F_bw.
$$

The theorem forces \(\delta=0\). Endpoint normalization then gives

$$
u_0=-T_k(a)=0,\qquad u_1=-T_k(b)=0,
$$

so \(k=0\). Therefore a nonzero invisible source cannot have that sharp-fiber transport on the generic actual open.

This application retains the annihilation hypotheses. If \(\lambda(D)\ne0\), the corrected derivation need not be conformally symplectic; if \(\lambda(a)\) or \(\lambda(b)\) is nonzero, extra coefficient-action terms remain. Those projected-derivation cases are not silently covered by the present theorem.
