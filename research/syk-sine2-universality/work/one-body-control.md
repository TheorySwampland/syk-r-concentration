# Complete third-chaos projection

Date: 2026-11-15. Status: a quantitative fifth coefficient projection and complete degree-three chaos subtraction, pending independent review. The residual microscopic contact estimate, eventual density finiteness, and Sine₂ convergence remain open.

## Result

Use the notation of [one-body contraction](one-body-contraction.md), and distinguish its field \(d_F\) from the pair field \(d_{22}\) of [pair-invariant control](pair-invariant-control.md):

\[
h=J/\sqrt M,\quad r=\|h\|^2,\quad
C_{ij}=\langle\iota_i h,\iota_jh\rangle-\frac{4r}{N}\delta_{ij},
\quad F=\operatorname{Tr}C^2,
\]

\[
d_F=\frac{\sqrt M}{2}\nabla_JF^{[4]}
=2\rho(C)h-2f_Nh,\qquad
f_N=\frac{2s}{M},\qquad
\zeta_F=\mathbb E\|d_F\|^2=\frac{8s(k+2t)}{M^2}.
\tag{1}
\]

Here \(k=\binom{N-2}{3}\), \(s=2(N-4)(N+2)/N\), and \(t=s-N/2\). In particular \(\zeta_F\sim64/M\sim1536/N^4\).

Let \(h,w,u,e\) be the successive mutually orthogonal fields already constructed, where \(u\) is the residual \(Y\) gradient and \(e\) is the residual \(F_{22}\) gradient. Their squared norms are \(r,X,Z_2,Z_3\). Define

\[
Q_3=I-\frac{hh^\top}{r}-\frac{ww^\top}{X}
-\frac{uu^\top}{Z_2}-\frac{ee^\top}{Z_3},
\qquad v=Q_3d_F,\qquad Z_4=\|v\|^2.
\]

Then, for all sufficiently large permitted \(N\),

\[
\boxed{\quad
\frac{Z_4}{\zeta_F}\longrightarrow1
\quad\text{in probability},\qquad
\mathbb P\{Z_4<\zeta_F/16\}\le Ce^{-cN^{4/3}}.
\quad}
\tag{2}
\]

The smooth cutoff version of the rank-one projector \(vv^\top/Z_4\) has Gaussian integration-by-parts drift of physical operator norm \(O_{L^q}(N^{-1})\). Its centered microscopic loop contribution is \(O((a_NN)^{-1})\), with a removable error \(a_N^{-1}\exp[-cN^{4/3}+O_p(N)]\).

Consequently the five coefficient directions \(h,w,u,e,v\) can all be removed with controlled centered signed loop errors. Their span contains every coefficient-vector chaos of degree at most three in

\[
q_A(z)=\tau\!\left(Q_A(H-z)^{-1}\right),\qquad z\notin\mathbb R.
\tag{3}
\]

This is an exact algebraic subtraction, together with estimates for the removed part. It is not an estimate for the remaining chaos of degree at least four.

## A rectangular Gaussian-series estimate

Let \(\mathcal S_0\) be the real symmetric traceless \(N\)-by-\(N\) matrices with Frobenius norm, and define

\[
\mathcal R_h:\mathcal S_0\longrightarrow\Lambda^4\mathbb R^N,
\qquad \mathcal R_h(S)=\rho(S)h.
\]

For an orthonormal basis \(S_a\) of \(\mathcal S_0\), put \(B_a=\rho(S_a)\). The exact identities in one-body-contraction.md give

\[
\operatorname{Tr}(B_aB_b)=k\delta_{ab},\qquad
\sum_aB_a^2=sI_M.
\]

Therefore

\[
\mathbb E\mathcal R_h^*\mathcal R_h=\frac{k}{M}I_{\mathcal S_0},
\qquad
\mathbb E\mathcal R_h\mathcal R_h^*=\frac{s}{M}I_M.
\tag{4}
\]

Apply the Gaussian-series bound to the self-adjoint dilation of this rectangular matrix. Its variance parameter is \(\max(k,s)/M=O(N^{-1})\), and its dimension is \(M+\dim\mathcal S_0=O(N^4)\). Thus

\[
\|\|\mathcal R_h\|\|_{L^q}=O_q\!\left(\sqrt{\frac{\log N}{N}}\right).
\tag{5}
\]

The deterministic representation bound \(\|\rho(S)\|\le4\|S\|_{\mathrm{op}}\le4\|S\|_{\mathrm F}\) also gives

\[
\|\mathcal R_{h(J)}-\mathcal R_{h(K)}\|
\le\frac4{\sqrt M}\|J-K\|.
\]

Gaussian concentration around the mean in (5) implies, for a sufficiently large fixed \(C_0\),

\[
\mathbb P\left\{\|\mathcal R_h\|>
C_0\sqrt{\frac{\log N}{N}}\right\}
\le Ce^{-cN^3\log N}.
\tag{6}
\]

This strong tail uses the Lipschitz constant of the realized matrix norm; applying the Gaussian-series tail alone at the same threshold would give a weaker estimate.

The exact differential identities are

\[
D_J C[\xi]=\frac2{\sqrt M}\mathcal R_h^*\xi,\qquad
D_Jd_F=\frac2{\sqrt M}
\left[\rho(C)+2\mathcal R_h\mathcal R_h^*-f_NI_M\right].
\tag{7}
\]

Since \(\|\|C\|_{\mathrm F}\|_{L^q}=O_q(N^{-3/2})\), (5) gives

\[
\boxed{\quad \|D_Jd_F\|=O_{L^q}(N^{-3}\log N).\quad}
\tag{8}
\]

The norm in (8) is the coefficient-space operator norm.

## Joint Gram concentration

The exact one-body Wick calculation gives

\[
\|d_F\|=O_{L^q}(N^{-2}),\quad
F-f_N=O_{L^q}(N^{-4}),\quad
d_F\cdot h=2(F-f_Nr)=O_{L^q}(N^{-4}).
\tag{9}
\]

Gaussian Poincaré and (8) imply

\[
\operatorname{Var}(\|d_F\|^2)
\le4\mathbb E\|Dd_F\|^2\|d_F\|^2
=O(N^{-10}\log^2N)=o(\zeta_F^2).
\tag{10}
\]

For the old quadratic field \(b\), the scalar \(d_F\cdot b\) is odd and has mean zero. Use \(Db=O_{L^q}(N^{-3}\sqrt{\log N})\), \(\|b\|=O_{L^q}(N^{-1})\), and
\(\nabla(d_F\cdot b)=(Dd_F)b+(Db)d_F\). Poincaré, then fixed-degree hypercontractivity, yield

\[
d_F\cdot b=O_{L^q}(N^{-4}\log N),\qquad
d_F\cdot w=O_{L^q}(N^{-4}\log N).
\tag{11}
\]

The passage from \(b\) to \(w=b-ah\) uses the previously established \(a=O_{L^q}(N^{-3})\) and the radius cutoff, or the finite fixed-order inverse radius moments.

The exact mixed expectation with the old cubic field \(c\) is

\[
\mathbb E(d_F\cdot c)
=\frac{16\ell(N-6-16/N)}{M^2}=O(N^{-5}).
\tag{12}
\]

For the pair field, the connected eight-index supports have distinct intersection types, \((3,1,0)\) and \((2,2,0)\). Their fourth-chaos scalar covariance is \(O(N^7/M^4)\), by the bounded-multiplicity contraction count in pair-invariant-control.md. The radial subtraction in \(F\) contributes no new leading connected support. The Gaussian Dirichlet identity therefore gives

\[
\mathbb E(d_F\cdot d_{22})=O(N^{-5}).
\tag{13}
\]

For either scalar product, differentiate and apply Poincaré, using \(Dc=O_{L^q}(N^{-3})\) and \(Dd_{22}=O_{L^q}(N^{-4}\log N)\). Both variances are \(O(N^{-10}\log^2N)\). Since these are fixed-degree polynomials, the same rates extend to every fixed moment:

\[
d_F\cdot c,\ d_F\cdot d_{22}
=O_{L^q}(N^{-5}\log N).
\tag{14}
\]

The raw \(c,d_{22}\) Gram matrix has the nondegenerate limit

\[
M\,\operatorname{Gram}(c,d_{22})
\longrightarrow
\begin{pmatrix}2304&288\\288&72\end{pmatrix}.
\]

Equations (9), (11), and (14) show that all normalized cross terms of \(d_F\) with the old four-dimensional span vanish in probability. Hence orthogonalizing removes \(o_{\mathbb P}(\zeta_F)\) from its squared norm. This proves the first assertion of (2), without using inverse Gram moments.

## Endpoint estimate and lower tail

For the stronger tail, first obtain a good set for the raw field. On the ball \(r\le2\), the first identity in (7) and \(\|\mathcal R_h\|\le4\|h\|\) make the function \(\|C\|_{\mathrm F}\) \(O(M^{-1/2})\)-Lipschitz. Extend it from that ball with the same constant. Its median is \(O(N^{-3/2})\), since \(\mathbb EF=f_N=O(N^{-3})\), and the ball complement has exponentially small Gaussian probability. Concentration gives

\[
\mathbb P\{\|C\|_{\mathrm F}>N^{-5/4},\ r\le2\}
\le Ce^{-cN^{3/2}}.
\tag{15}
\]

Intersect \(r\le2\), the bound in (15), and the event in (6). For any two endpoints in this set, polarization of the quadratic contraction gives

\[
\|C(J)-C(K)\|_{\mathrm F}
\le\frac{\|\mathcal R_{h(J)}\|+\|\mathcal R_{h(K)}\|}{\sqrt M}
\|J-K\|
\le CN^{-5/2}\sqrt{\log N}\|J-K\|.
\tag{16}
\]

Expand \(d_F(J)-d_F(K)\) using (1). The term with \(C(J)\) multiplying \(h(J)-h(K)\) has constant \(O(N^{-13/4})\). The term with \(C(J)-C(K)\) multiplying \(h(K)\) is bounded using \(\mathcal R_{h(K)}\) and (16), and has constant \(O(N^{-3}\log N)\). The radial linear term is smaller. Thus

\[
\|d_F(J)-d_F(K)\|\le CN^{-3}\log N\,\|J-K\|.
\tag{17}
\]

No convexity of this intersection is assumed. Extend the scalar norm with the endpoint Lipschitz constant. Its median is \(O(N^{-2})\), by (9)–(10), so (17), Gaussian concentration, and the exceptional probability in (15) give

\[
\mathbb P\{\|d_F\|>C_1N^{-2}\}\le Ce^{-cN^{3/2}}
\tag{18}
\]

for a sufficiently large fixed \(C_1\). The concentration tail of the extension itself is \(e^{-cN^2/\log^2N}\), which is smaller for large \(N\).

Intersect this new set with the previously constructed good sets for \(h,w,u,e\), including their fixed-fraction norm lower bounds. Their combined complement is at most \(Ce^{-cN^{4/3}}\). On this set, the endpoint Lipschitz constants of their normalized projectors are respectively

\[
O(N^{-2}),\qquad O(N^{-4/3}),\qquad
O(N^{-2/3}),\qquad O(N^{-2/3}).
\]

Combining these with (17)–(18) in \(v=Q_3d_F\) gives

\[
\|v(J)-v(K)\|\le CN^{-8/3}\|J-K\|.
\tag{19}
\]

The scalar extension of \(\|v\|\) has median asymptotic to \(\sqrt{\zeta_F}\asymp N^{-2}\), by the already proved Gram limit. Concentration for a fixed fractional downward deviation has exponent \(c\zeta_FN^{16/3}\asymp N^{4/3}\). Adding the exceptional set proves the second assertion of (2).

## Divergence and microscopic loop

On fixed-fraction cutoffs for \(r,X,Z_2,Z_3\), write

\[
v=d_F-\alpha_0h-\alpha_1w-\alpha_2u-\alpha_3e.
\]

Orthogonality gives the coefficients by the corresponding inner product divided by squared norm. Quotient differentiation of (9), (11), and (14), together with the old derivative bounds, yields

\[
\begin{array}{c|c}
\text{quantity}&\text{fixed-}L^q\text{ bound}\\ \hline
\alpha_0,\nabla\alpha_0&O_q(N^{-4})\\
\alpha_1,\nabla\alpha_1&O_q(N^{-2}\log N)\\
\alpha_2,\nabla\alpha_2,\alpha_3,\nabla\alpha_3&O_q(N^{-1}\log N)\\
Dv&O_q(N^{-3}\log N).
\end{array}
\tag{20}
\]

For the improved first line, use the exact derivative
\(\nabla(d_F\cdot h)=4(d_F+f_Nh)/\sqrt M\). For the last two coefficients, removal of the radial and \(w\) parts in \(u,e\) preserves the \(O_{L^q}(N^{-5}\log N)\) numerator bound on the cutoffs.

Divergence has more cancellation than the operator-norm derivative alone would imply. From (7), \(\operatorname{Tr}\rho(C)=0\) and \(\operatorname{Tr}\mathcal R_h\mathcal R_h^*=sr\), so

\[
\operatorname{div}d_F=2\sqrt M f_N(r-1)=O_{L^q}(N^{-3}).
\tag{21}
\]

The old identities give \(\operatorname{div}h=\sqrt M\), \(\operatorname{div}w=O_{L^q}(N^{-1})\), and \(\operatorname{div}u,\operatorname{div}e=O_{L^q}(N^{-2})\). The product rule and (20) then imply

\[
\operatorname{div}v=O_{L^q}(N^{-2}).
\tag{22}
\]

The largest displayed bound comes from \(\sqrt M\alpha_0\); the other product-rule terms are smaller.

Choose a smooth cutoff \(\chi_4\) at fixed fractions of all five squared norms and put \(P_4^\chi=\chi_4vv^\top/Z_4\). Since \(v\perp J\), its drift is

\[
\mathcal B_4=-\frac1{\sqrt M}
\sum_A(\operatorname{div}P_4^\chi)_AQ_A.
\]

The general rank-one bound

\[
\left\|\operatorname{div}\frac{vv^\top}{Z_4}\right\|
\le\frac{|\operatorname{div}v|+3\|Dv\|}{\sqrt{Z_4}}
\]

is \(O_{L^q}(1)\) on this cutoff. Derivatives of the new norm cutoff are \(O_{L^q}(N^{-1}\log N)\), because \(\nabla Z_4=2(Dv)^\top v\); derivatives of the older cutoffs are also controlled. The deterministic quartic operator bound therefore gives

\[
\boxed{\qquad
\|\|\mathcal B_4\|\|_{L^q}
\le C\frac N{\sqrt M}
\|\operatorname{div}P_4^\chi\|_{L^q(\ell^2)}
=O_q(N^{-1}).
\qquad}
\tag{23}
\]

For the notation of [projected loop](projected-loop.md), let

\[
\gamma_{4,N}=-\frac{D}{a_Nb_N}
\operatorname{Re}\operatorname{Tr}[\mathcal B_4(b_NH-i)^{-1}].
\]

The exact adaptive projection identity and [background cancellation](background-cancellation.md) imply

\[
\frac{|\mathcal C_{N,p}^{4,\chi}-\mathbb E[\gamma_{4,N}\Xi]|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,K}}{a_NN}.
\tag{24}
\]

The omitted projected covariance is bounded between zero and the identity. Its pathwise fixed-order loop contraction is at most \(C_{p,K}D^{p+1}/a_N\). Equation (2) and the previous cutoffs bound the removal error by

\[
\frac1{a_N}\exp[-cN^{4/3}+O_{p,K}(N)].
\tag{25}
\]

The real counterterm is retained in the residual drift; it is not asserted to be small by itself. It remains defined using the smooth cutoff drift. Equation (25) removes the cutoff from the bounded covariance contraction, and does not assert integrability of the uncut inverse-normalization drift.

## Exact closure and spectral interpretation

The [third-chaos structure](third-chaos-structure.md) identifies four possible scalar quartic invariants for \(N\ge18\), with graph types \((4,0,0),(3,1,0),(2,2,0),(2,1,1)\). The triangular monomial support in pair-invariant-control.md shows that \(r^2,F,F_{22},Y\) span this invariant space.

The degree-zero coefficient frame vanishes. Its degree-one and degree-two parts lie pointwise in \(\operatorname{span}(h,b)\), by [quartic cavity](quartic-cavity.md). Its degree-three part is the coefficient gradient of the fourth Gaussian chaos of the invariant scalar trace-log. Since that scalar fourth chaos is a linear combination of the Wick versions of \(r^2,F,F_{22},Y\), its gradient lies in \(\operatorname{span}(h,d_F,d_{22},c)\). Thus, with

\[
Q_4=Q_3-\frac{vv^\top}{Z_4},
\]

one has, almost surely and for every \(z\notin\mathbb R\),

\[
\boxed{\qquad Q_4q^{[j]}(z)=0,\qquad j=0,1,2,3.\qquad}
\tag{26}
\]

The countable-\(z\) almost-sure identity extends to all nonreal \(z\) by analyticity. The closure concerns the projected chaos components; the adaptive \(Q_4\) itself is not a deterministic Gaussian-chaos projection.

There is an additional exact spectral identity:

\[
\tau H^4=(3-32/N)r^2+Y+F_{22}-2F.
\tag{27}
\]

It follows from the eight-index contraction coefficients and the repeated-label radial coefficient, as derived in pair-invariant-control.md. If \(g_A=\tau(Q_AH^3)\), differentiating (27) shows

\[
g=\tfrac12c+d_{22}-d_F+\beta(J)h
\]

for a radial scalar \(\beta\). Hence

\[
\boxed{\qquad Q_3g=-v.\qquad}
\tag{28}
\]

The fifth direction is exactly the part of the fourth spectral-moment gradient not already removed. The full span is equivalently the gradient span of
\((r,\tau H^3,Y,F_{22},\tau H^4)\).

## Global residual diffusion on almost every fiber

The [regular-fiber argument](regular-fiber.md) extends to the present five statistics. Define the polynomial map
\[
\mathcal I(J)=(r,\tau H^3,Y,F_{22},F).
\]
Its gradient columns, modulo earlier columns, are respectively
\[
\frac2{\sqrt M}h,\quad
\frac3{\sqrt M}w,\quad
\frac2{\sqrt M}u,\quad
\frac4{\sqrt M}e,\quad
\frac2{\sqrt M}v.
\]
Hence its exact Gram determinant is
\[
\det(D\mathcal I\,D\mathcal I^\top)
=\frac{96^2}{M^5}\,rXZ_2Z_3Z_4.
\tag{29}
\]
The joint lower-tail estimates make this positive with positive probability for every sufficiently large target \(N\). At least one polynomial Jacobian minor is therefore nonzero, so \(\mathcal I\) has rank five almost everywhere in coefficient space. Coarea makes the Gaussian pushforward under \(\mathcal I\) absolutely continuous. Sard's theorem then implies that the value of \(\mathcal I\) at a Gaussian initial point is almost surely a regular value. Thus the entire fiber, not only that initial point, is regular.

The radius statistic makes each such fiber compact. On it \(Q_4\) is smooth and is the orthogonal tangent projection, with all normalization denominators bounded away from zero on that fixed fiber. The residual projected Gaussian diffusion consequently exists globally. It preserves the initial connected component and has conditional invariant measure, with respect to induced surface volume, proportional to
\[
\frac1{R\sqrt X\sqrt{Z_2Z_3Z_4}}.
\tag{30}
\]
The Gaussian density is constant on a fixed radius fiber, and (30) is precisely the reciprocal coarea Jacobian from (29), up to a fiber-constant factor. The tangential diffusion is elliptic with smooth positive weight on each compact connected component; its component spectral gap is positive at fixed \(N\). None of these compactness statements yields a bound uniform in \(N\) or in the fiber value. In particular they do not establish relaxation at the spectral spacing scale.

## Remaining criterion

The centered errors of the five removed directions sum to
\(O((a_NN)^{-1})\), plus (25): the radial term is \(O((a_NM)^{-1})\), the \(W\) term is \(O((a_NN^{3/2})^{-1})\), and each of the three cubic fields contributes \(O((a_NN)^{-1})\). All their real counterterms must be carried into the complementary drift by the linear projection identity.

The residual resolvent frame is now exactly \(Q_4(q-q^{[0]}-q^{[1]}-q^{[2]}-q^{[3]})\). A microscopic unitary comparison for this adaptive higher-chaos frame is still missing. In particular, (26) supplies no small bound on its high-chaos norm at exponentially small imaginary part. General coefficient-invariant constraints \(Y,F_{22}\) still cannot be treated as eigenvalue-polynomial contact corrections merely because (28) identifies the last direction spectrally.

The later [equivariant-module argument](residual-chaos-gap.md) proves that the actual adaptive frame itself, including invariant scalar weights, has no Gaussian chaos below degree four. Its quantitative Mehler estimate still leaves the microscopic contact unresolved. The [fiber geometry estimate](fiber-geometry.md) supplies a stationary path cutoff and typical weighted curvature, without a uniform mixing conclusion.

These results remove the previously identified complete degree-three obstruction from the centered loop hierarchy. They do not establish the residual contact criterion or the separate canonical-density matching requirement. The target proposition remains unresolved.

## Source

* [One-body contraction](one-body-contraction.md): exact Wick and representation identities used in (1), (4), and (9)–(13).
* [Third-direction control](third-direction-control.md) and [pair-invariant control](pair-invariant-control.md): previous Gram, derivative, cutoff, and endpoint bounds.
* [Coherent drift](coherent-drift.md): the Gaussian-series inequality and deterministic physical quartic operator bound.
* [Third-chaos structure](third-chaos-structure.md), [quartic cavity](quartic-cavity.md), and [background cancellation](background-cancellation.md): algebraic closure and the centered loop framework.

All new estimates here are analytic; no new numerical run was used.
