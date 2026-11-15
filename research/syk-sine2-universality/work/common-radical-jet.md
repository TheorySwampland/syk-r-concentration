# Common-radical curvature and the next eigenvalue jet

Date: 2026-11-15. The entry was reread in full. Status: a same-state high-Hessian-rank witness upgrades the rank-one criterion from a rank-two annihilator compression to any nonzero annihilator compression. The proof handles the remaining nonzero common-radical line by a uniform higher-contact cubic integral. The all-zero compression case remains open in the full quartic model; explicit fourth-jet tests and their limits are recorded below.

The argument uses the actual coefficient chart from [balanced critical averaging](balanced-critical-average.md), the cubic integral from [indefinite curvature averaging](indefinite-curvature-average.md), and the fixed-state rational-minor principle from [annihilator cubic testing](annihilator-cubic-test.md). The supplementary quartic integral was developed with the cubic-integrability subagent. No new finite-size example or numerical certificate is used.

## Main actual criterion

Let \(H_0\in\mathcal V_4\) have a simple critical zero at the normalized quartic-flat state \(\psi\). Write

\[
\mathcal A_\psi=\{K\in\mathcal V_4:K\psi=0\},\qquad
W=\mathcal V_4\psi,\qquad
R=(H_0|_{\psi^\perp})^{-1}.
\tag{1}
\]

If \(\mathcal B\) is the real eigenvalue Hessian at \(H_0\), put

\[
E=R\,T(\ker\mathcal B),\qquad
\overline E=E/E_{\mathrm{spin}},
\qquad
q_K([v],[w])=\operatorname{Re}\langle v,Kw\rangle.
\tag{2}
\]

These quotient forms are well-defined by the exact Spin-radical identity.

Assume:

* The Hessian at \(H_0\) has rank one.
* There is some \(\widetilde H\in\mathcal A_\psi\) with a simple zero at the same state \(\psi\), whose full coefficient Hessian has rank at least three.
* At least one form \(q_K\), \(K\in\mathcal A_\psi\), is nonzero.

Then the original full Gaussian quartic ensemble has bounded local spectral density in a full coefficient neighborhood of \(H_0\). More precisely, for some neighborhood \(U\), some \(E_0>0\), and some \(C_U<\infty\),

\[
\mathbb E\!\left[
\mathbf 1_{\{H\in U\}}
\operatorname{Tr}\mathbf 1_I(H)
\right]\le C_U|I|
\qquad
(I\subset(-E_0,E_0)).
\tag{3}
\]

This is a conditional actual-model theorem. The second assumption requires a witness in the complete annihilator of this particular state, not a witness attached to a different flat state. The known high-rank code families are examples where such witnesses are available, but the proof does not restrict the state to those families.

## The remaining cubic shape

After removing Spin coordinates and applying the analytic Morse lemma with annihilator parameters \(a\), the simple eigenvalue has the form

\[
\lambda=\sigma x^2+h(y,a),
\qquad \sigma\in\{1,-1\},
\tag{4}
\]

where

\[
h(0,a)=0,\qquad d_yh(0,a)=0,\qquad D_y^2h(0,0)=0.
\tag{5}
\]

The \(y\)-space identifies with \(\overline E\).

If one \(q_K\) has rank at least two, the previous [indefinite curvature theorem](indefinite-curvature-average.md) already proves (3). Suppose instead that every \(q_K\) has rank at most one and at least one is nonzero. A linear space of real symmetric matrices of rank at most one has dimension at most one: two rank-one matrices with independent ranges have a rank-two sum. Consequently there are a fixed nonzero linear form \(\ell(y)\) and a nonzero linear form \(L(a)\) such that the homogeneous cubic jet is

\[
h_3(y,a)=P_3(y)+\ell(y)^2L(a).
\tag{6}
\]

The normalization of \(L\) absorbs the factor in the curvature-derivative identity.

If \(P_3\) is not divisible by \(\ell^2\), there is a two-dimensional \(y\)-plane with coordinates \(u,v\), \(\ell=u\), on which

\[
P_3=a u^3+b u^2v+cuv^2+dv^3,
\qquad (c,d)\ne(0,0).
\tag{7}
\]

Indeed, a nonzero restriction of \(P_3\) to \(\ell=0\) gives \(d\ne0\). If that restriction vanishes, divisibility by \(\ell\), but not by \(\ell^2\), gives a choice with \(c\ne0\).

Choose an annihilator direction on which \(L\ne0\), and restrict its coordinate to a multiple \(s v\). The binary cubic becomes

\[
a u^3+(b+s)u^2v+cuv^2+dv^3.
\tag{8}
\]

Its discriminant, as a polynomial in \(s\), has leading term \(-4d s^3\) when \(d\ne0\), and leading term \(c^2s^2\) otherwise. Some finite \(s\) therefore gives a squarefree binary cubic, and the previous theorem again proves (3).

The only new case is

\[
h_3=\ell(y)^2m(y,a),
\qquad
m(y,a)=m_0(y)+L(a),
\tag{9}
\]

where \(\ell,m\) are independent linear forms. In particular, (9) is not a pure cube. This independence is the feature used below.

## A higher-contact cubic integral

We first prove an analytic statement independent of the matrix model.

Suppose a real analytic residual \(h\) has nonzero cubic jet

\[
h_3=\ell^2m,
\tag{10}
\]

with independent real linear forms \(\ell,m\). Suppose also that \(h\), as an analytic germ, has no repeated irreducible factor. Then

\[
f(x,z)=\sigma x^2+h(z)
\tag{11}
\]

has bounded local density, uniformly in nearby levels and in all unused analytic parameter directions.

### Finding a reduced binary slice

Choose a residual coordinate direction \(u\) on which both \(\ell\) and \(m\) are nonzero. Weierstrass preparation, before selecting the second slice direction, writes

\[
h(u,z)=U(u,z)P(u;z),
\tag{12}
\]

where \(U\) is a nonvanishing real analytic unit and \(P\) is monic cubic in \(u\).

Reducedness of \(h\) implies that the analytic discriminant

\[
\Delta(z)=\operatorname{Disc}_uP(u;z)
\tag{13}
\]

is not identically zero. Indeed, if it vanished identically, \(P\) and \(\partial_uP\) would share a factor over the fraction field of the analytic coefficient ring. Gauss's lemma for the monic Weierstrass polynomial transfers that repeated factor to the analytic factorization, contrary to reducedness. Equivalently, in characteristic zero each distinct monic irreducible factor is separable.

Let \(\Delta_d\) be the first nonzero homogeneous jet of \(\Delta\). Choose a real direction \(b\) in the \(z\)-space for which \(\Delta_d(b)\ne0\), and for which the restrictions of \(\ell,m\) to the plane spanned by \(u,b\) remain independent. Both requirements exclude proper real algebraic sets, so they can be imposed simultaneously. Put \(z=v b\), and complete \(u,v\) to residual coordinates \(u,v,p\).

The cubic on this plane has one double linear factor and one distinct simple factor. The discriminant of its full analytic Weierstrass cubic has finite order:

\[
\Delta(v,0)=c_\Delta v^d+O(v^{d+1}),
\qquad c_\Delta\ne0.
\tag{14}
\]

No bound on \(d\) is required.

### Keeping the root diameter separate from the smallest gap

For a real monic cubic \(P\), let \(\delta,D\) be its smallest and largest complex root gaps. The proof in the preceding note gives

\[
I(P):=\int_{\mathbb R}|P(u)|^{-1/2}\,du
\le CD^{-1/2}\bigl(1+\log(D/\delta)\bigr),
\tag{15}
\]

and

\[
|\operatorname{Disc}P|\asymp \delta^2D^4.
\tag{16}
\]

Write \(p\) for the linear coefficient after depressing the cubic:

\[
P(u)=
\left(u+\frac{a_1}{3}\right)^3
+
p\left(u+\frac{a_1}{3}\right)+q,
\qquad
p=a_2-\frac{a_1^2}{3}.
\tag{17}
\]

The centered roots are bounded by a constant times \(D\), so \(|p|\le CD^2\).

For any \(0<\kappa<1/12\), absorb the logarithm in (15) into \((D/\delta)^{2\kappa}\). Using (16) and then \(|p|\le CD^2\) gives

\[
\boxed{
I(P)
\le
C_\kappa
|p|^{-1/4+3\kappa}
|\operatorname{Disc}P|^{-\kappa}.
}
\tag{18}
\]

The bound is interpreted as infinite when either denominator vanishes. It will be integrated over a parameter for which those zero sets have measure zero.

This differs from using a fixed discriminant power alone. It allows an arbitrarily small exponent on a discriminant that may vanish to arbitrarily high finite order.

### Uniform integration with all parameters present

Prepare the shifted function \(h(u,v,p)-E\), now with all other coordinates and the energy as parameters. Denote the depressed coefficient by \(b(v,p,E)\), to distinguish it from the parameter vector \(p\), and the discriminant by \(\Delta(v,p,E)\).

At the base parameters, the normalized cubic jet has roots \(a v,a v,b_0v\), where \(a\ne b_0\). Therefore

\[
b(v,0,0)=-\frac{(a-b_0)^2}{3}v^2+O(v^3).
\tag{19}
\]

Together with (14), continuity gives uniform lower bounds on

\[
|\partial_v^2b(v,p,E)|,\qquad
|\partial_v^d\Delta(v,p,E)|
\tag{20}
\]

throughout a sufficiently small full parameter box.

The one-dimensional finite-type sublevel estimate supplies uniformly finite negative moments of \(b\) of every order below \(1/2\), and of \(\Delta\) of every order below \(1/d\). Choose

\[
0<\kappa<\min\left\{\frac1{12},\frac1{2d}\right\}.
\tag{21}
\]

Cauchy–Schwarz and (18) then give

\[
\begin{aligned}
\int I(P(\cdot;v,p,E))\,dv
&\le C_\kappa
\left(\int |b|^{-1/2+6\kappa}\,dv\right)^{1/2}
\left(\int |\Delta|^{-2\kappa}\,dv\right)^{1/2}\\
&\le C.
\end{aligned}
\tag{22}
\]

The Weierstrass unit is bounded away from zero. Hence

\[
\sup_{p,E}
\iint |h(u,v,p)-E|^{-1/2}\,du\,dv<\infty.
\tag{23}
\]

The square-coordinate pushforward bound and Tonelli's theorem now prove bounded local density for (11). This is uniform in all nearby parameters, rather than an estimate restricted to the chosen plane.

## Why the same-state witness makes the residual reduced

Return to (4)–(9). If \(h\) had a repeated irreducible analytic factor, its order would have to be one: twice any order of at least two exceeds the total order three. Its initial linear form must be proportional to \(\ell\), the unique repeated factor of \(h_3\). Thus, after absorbing nonvanishing units,

\[
h(y,a)=r(y,a)^2g(y,a),
\tag{24}
\]

where \(r\) has initial linear form \(\ell(y)\), and \(g\) has nonzero initial linear form \(m(y,a)\). Because the repeated factor is unique in the real cubic jet, a genuinely nonreal repeated factor and its distinct conjugate are impossible at this order; the factorization can be chosen real analytic.

Suppose \(r(0,a)\) is not identically zero. From \(h(0,a)=0\), the integral-domain property of analytic germs gives \(g(0,a)=0\) identically. Differentiating (24) in each \(y\)-direction and using \(d_yh(0,a)=0\) then gives \(d_yg(0,a)=0\) identically. The first identity removes the linear part of \(g\) in \(a\); the second removes its linear part in \(y\). This contradicts the nonzero linear jet \(m\). Therefore

\[
r(0,a)\equiv0.
\tag{25}
\]

At every nearby annihilator parameter,

\[
D_y^2h(0,a)
=
2g(0,a)\,d_yr(0,a)\otimes d_yr(0,a),
\tag{26}
\]

which has rank at most one. Together with the one Morse coordinate in (4), the full eigenvalue Hessian at \(H_0+a\) has rank at most two.

This rank assertion holds on an open set in the complete annihilator. To see its contradiction with the witness, choose a real basis of \(\mathcal A_\psi\). On \(\psi^\perp\), the reduced inverse of any simple-zero member is rational in its annihilator coefficients. Every entry of the full eigenvalue Hessian is

\[
-2\operatorname{Re}\langle Q_A\psi,R_aQ_B\psi\rangle,
\tag{27}
\]

and is consequently rational with a common power of \(\det(H_a|_{\psi^\perp})\) as denominator. If every three-by-three minor vanishes on an open simple-zero set, its polynomial numerator vanishes identically. It therefore vanishes at every other simple-zero member of the same annihilator, including the stated rank-at-least-three witness. This is a contradiction.

Thus \(h\) is reduced. The higher-contact cubic estimate proves (3), completing the main theorem.

The reasoning does not require the witness and \(H_0\) to belong to the same connected component of the simple-zero locus. Polynomial continuation of the minor numerators crosses no matrix inverse singularity.

## The precise remaining first-variation case

Under the same-state witness hypothesis, a rank-one critical point can now escape the criterion only if

\[
q_K\equiv0
\qquad
\text{for every }K\in\mathcal A_\psi.
\tag{28}
\]

This is stronger than the nonzero common-radical line left by the previous batch.

Then the residual cubic is independent of annihilator parameters:

\[
h_3(y,a)=P_3(y).
\tag{29}
\]

Several possibilities are already covered.

* A squarefree binary slice of \(P_3\) invokes the earlier cubic theorem.
* If \(P_3=\ell^2m\) with independent \(\ell,m\), the same-state witness and the argument (24)–(27) again imply reducedness, so the higher-contact theorem applies.
* A pure cube \(P_3=\ell^3\), or \(P_3=0\), is not settled by the higher-contact density theorem.

The pure-cube qualification matters at the integration step. The argument (24)–(27) still excludes a repeated analytic factor when the cubic is a pure cube: the remaining factor \(g\) still has a nonzero linear jet. But reducedness alone no longer gives the nonzero quadratic coefficient in (19). For example, \(h=u^3+v^7\) is reduced, while its inverse-half integral diverges because \(1/3+1/7<1/2\). On disjoint positive dyadic rectangles with \(u\asymp r^{1/3}\), \(v\asymp r^{1/7}\), the integral is comparable to \(r^{1/3+1/7-1/2}=r^{-1/42}\), which already diverges along the shrinking rectangles. Thus a high-rank witness does not by itself provide the needed higher-jet integrability in this case. The earlier [annihilator averaging counterexample](balanced-annihilator-average.md) likewise shows why generic high-rank information cannot cover a zero cubic indiscriminately.

## The actual fourth coefficient and its Morse correction

A fourth-order condition must use the residual after eliminating the Morse direction. The fourth coefficient along a straight coefficient line is not, by itself, that residual coefficient.

Extend \(R\) by zero on \(\psi\). Let \(A\) be an actual coefficient direction in the Hessian radical, and set

\[
w=A\psi,\qquad v=Rw.
\tag{30}
\]

For the simple eigenvalue of \(H_0+\varepsilon A\), the Schur complement gives

\[
\lambda(\varepsilon)
=
-\varepsilon^2
\left\langle
w,
\bigl(H_0|_{\psi^\perp}
+\varepsilon P_\perp A P_\perp
-\lambda(\varepsilon)\bigr)^{-1}
w
\right\rangle.
\tag{31}
\]

Since \(\langle w,Rw\rangle=0\), expansion yields

\[
\lambda_2(A)=0,\qquad
\lambda_3(A)=\langle v,Av\rangle,\qquad
\lambda_4(A)=-\langle Av,RAv\rangle.
\tag{32}
\]

The vector \(Av\) is complex-orthogonal to \(\psi\), because

\[
\langle\psi,Av\rangle
=
\langle A\psi,RA\psi\rangle=0.
\tag{33}
\]

Thus the projected inverses in (31) cause no ambiguity in the last formula of (32).

Choose an actual transverse coefficient direction \(B_0\) normalized so that the quadratic eigenvalue coefficient in that direction is \(\sigma\), and put

\[
\mu=RB_0\psi.
\tag{34}
\]

The derivative of the cubic polynomial in the Morse direction is

\[
b(A)
=
2\operatorname{Re}\langle\mu,Av\rangle
+\langle v,B_0v\rangle.
\tag{35}
\]

Solving the stationary equation for the old Morse coordinate gives

\[
x_*(A)=-\frac{b(A)}{2\sigma}+O(\|A\|^3).
\tag{36}
\]

Substitution into the eigenvalue expansion therefore gives the homogeneous fourth residual coefficient

\[
\boxed{
h_4(A)
=
-\langle Av,RAv\rangle
-\frac{b(A)^2}{4\sigma}.
}
\tag{37}
\]

Any proposed fourth-jet certificate must include the second term. It can cancel or change the contribution suggested by the straight-line expression alone.

For example, keep a weak direction \(A\) fixed and vary \(A+tK\) with \(K\in\mathcal A_\psi\). The vector \(v\) remains fixed. The coefficient of \(t^2\) in (37) is

\[
-\langle Kv,RKv\rangle
-\frac{\bigl(\operatorname{Re}\langle\mu,Kv\rangle\bigr)^2}{\sigma}.
\tag{38}
\]

Thus a nonzero value in (38) is a direct actual-annihilator test that the fourth residual does not vanish identically along this affine family. If all such values vanish, polarization says that the image \(\mathcal A_\psi v\) is totally isotropic for the real quadratic form

\[
z\longmapsto
\langle z,Rz\rangle
+
\frac{\bigl(\operatorname{Re}\langle\mu,z\rangle\bigr)^2}{\sigma}.
\tag{39}
\]

No full-quartic identity excluding this secondary isotropy condition has been proved.

## A fourth-jet test for a nonzero repeated cubic

Suppose the residual cubic is \(\ell^2m\ne0\), allowing \(m\) to be proportional to \(\ell\). If

\[
h_4|_{\{\ell=0\}}\not\equiv0,
\tag{40}
\]

then \(\sigma x^2+h\) has bounded local density under all analytic parameter deformations.

When \(\ell,m\) are independent, choose a binary plane on which the cubic is \(u^2v\) and the quartic restriction to \(u=0\) is \(c v^4\), \(c\ne0\). This simultaneous choice is possible because (40) and \(m\ne0\) on \(\ell=0\) exclude proper polynomial zero sets. Change the cubic coordinate to make its \(u^3\) coefficient nonzero. For instance \(u^2v\) becomes \(u^3+t u^2\). The prepared monic cubic then has

\[
a_1=t+O(t^2),\qquad
a_2=O(t^3),\qquad
a_3=c' t^4+O(t^5),
\quad c'\ne0.
\tag{41}
\]

Its discriminant has leading term \(-4c't^7\), hence finite order seven. The higher-contact theorem applies.

For a pure cube, choose a plane on which

\[
h_3=c_0u^3,\qquad h_4(0,v)=c_1v^4,\qquad c_0c_1\ne0.
\tag{42}
\]

The prepared cubic has \(a_1=O(v^2)\), \(a_2=O(v^3)\), and \(a_3=c'v^4+O(v^5)\). Its discriminant is

\[
\Delta(v)=-27(c')^2v^8+O(v^9).
\tag{43}
\]

The universal cubic estimate \(I(P)\le C|\Delta|^{-1/12}\), combined with the eighth-order finite-type sublevel estimate, is integrable because \(1/12<1/8\). It is uniform in all parameters and energy shifts. Convolution with the Morse square again proves the claim.

Thus a single nonzero corrected fourth coefficient transverse to the repeated cubic factor is a sufficient actual finite-jet certificate. Neither its nonvanishing nor the secondary nonisotropy in (38) has been established at every unresolved full-quartic point.

## A ternary fourth-jet criterion when the cubic vanishes

There is a separate robust test for \(h_3=0\). Suppose a three-dimensional residual subspace has quartic restriction \(H_4(u,v,w)\), with nonzero \(u^4\) coefficient. Normalize this coefficient to one. Assume the binary degree-twelve form

\[
D_{12}(v,w)=\operatorname{Disc}_u H_4(u,v,w)
\tag{44}
\]

is squarefree. Then \(\sigma x^2+h\) has bounded local density, uniformly under all analytic deformations in the remaining parameters.

This is a finite algebraic test on the corrected residual quartic. It does not require a positive quartic. For example,

\[
H_4=u^4+uv^3+w^4
\tag{45}
\]

is indefinite and has

\[
D_{12}=256w^{12}-27v^{12},
\tag{46}
\]

which is squarefree. These scalar forms illustrate the analytic hypothesis; they are not claimed to be realized by a particular actual quartic critical point.

### Quartic inverse-half estimate

Every real monic quartic with nonzero discriminant satisfies

\[
\int_{\mathbb R}|P(u)|^{-1/2}\,du
\le C|\operatorname{Disc}P|^{-1/12}.
\tag{47}
\]

To prove this, partition the real line according to a nearest complex root \(r\). Let \(a\le b\le c\) be its distances to the other three roots. On its nearest-root region, with \(s=|u-r|\), every other factor is bounded below by a constant times \(\max(s,a)\), \(\max(s,b)\), or \(\max(s,c)\). Integrating over the ranges separated by \(a,b,c\) bounds this region's contribution by

\[
C(bc)^{-1/2}\bigl(1+\log(b/a)\bigr).
\tag{48}
\]

The same bound applies to nonreal \(r\): replacing \(\sqrt{(u-\operatorname{Re}r)^2+(\operatorname{Im}r)^2}\) by \(|u-\operatorname{Re}r|\) enlarges the relevant decreasing upper bound.

The product of all six root gaps is at most \(8ab^2c^3\), by the triangle inequality. Absorbing the logarithm in (48) into \((b/a)^{1/6}\) gives a bound by a constant times \(|\operatorname{Disc}P|^{-1/12}\). Summing over the four nearest-root regions proves (47).

### A second discriminant integration

For a monic degree-\(d\) polynomial \(Q\) with bounded coefficients, the critical-exponent estimate on a fixed finite interval is

\[
\int_{-R}^{R}|Q(v)|^{-1/d}\,dv
\le
C\left(1+\log_+\frac1{|\operatorname{Disc}Q|}\right).
\tag{49}
\]

If \(\delta\) is the smallest root gap, nearest-root integration gives a bounded contribution below distance \(\delta\), and a logarithm above it. Bounded coefficients bound every root gap above, so \(|\operatorname{Disc}Q|\le C\delta^2\). This proves (49), including nonreal roots by the same distance comparison.

Prepare \(h-E\) as a monic quartic in \(u\). Its discriminant \(\Delta(v,w,p,E)\) has leading binary form (44). Choose \(v\) so that \(D_{12}(v,0)\ne0\), and prepare \(\Delta\) as a monic degree-twelve polynomial in \(v\), up to a nonvanishing unit. The discriminant \(\Lambda\) of that second polynomial satisfies

\[
\Lambda(w,0,0)=c w^{132}+O(w^{133}),\qquad c\ne0.
\tag{50}
\]

Here \(132=12\cdot11\), and the nonzero coefficient follows from squarefreeness of the binary leading form. The derivative \(\partial_w^{132}\Lambda\) is uniformly bounded away from zero nearby. Its finite-type sublevel estimate implies a uniformly bounded logarithmic inverse moment:

\[
\sup_{p,E}\int
\log_+\frac1{|\Lambda(w,p,E)|}\,dw<\infty.
\tag{51}
\]

Combining (47), (49) with \(d=12\), and (51), while bounding both Weierstrass units away from zero, gives

\[
\sup_{p,E}
\iiint |h(u,v,w,p)-E|^{-1/2}\,du\,dv\,dw<\infty.
\tag{52}
\]

The Morse-coordinate integration proves the criterion. The large derivative order in (50) is a finite analytic constant at a fixed germ; this argument supplies no useful uniform size dependence.

## Why a binary fourth-jet test cannot ignore sign

There is a genuine endpoint obstruction with only two quartic directions. Suppose

\[
f(x,u,v)=x^2+q_4(u,v)+O\bigl((|u|+|v|)^5\bigr),
\tag{53}
\]

where the remainder is independent of \(x\) after Morse splitting. If \(q_4\) is negative on an open angular sector, then

\[
\operatorname{Leb}\{|f|\le\varepsilon\}
\ge c\varepsilon\log(1/\varepsilon)
\tag{54}
\]

in every sufficiently small neighborhood.

Indeed, on a smaller angular sector, \(h(u,v)\) lies between two negative multiples of \(r^4\). For \(r\) between \(C\varepsilon^{1/4}\) and a fixed small radius, the two \(x\)-roots lie near \(\pm\sqrt{-h}\), and their total admissible width is at least \(c\varepsilon/r^2\). Polar area contributes \(r\,dr\), yielding (54). Fifth-order corrections cannot change the sign or the comparison on that sector.

Thus a squarefree binary quartic alone is not sufficient: any indefinite one has the divergence in (54). A strictly positive binary quartic with the same sign as the Morse square has bounded density for the fixed germ, by radial substitution and the beta integral for two inverse-square-root densities. That fixed-germ observation does not establish stability under arbitrary lower-order parameter deformations. The ternary condition (44) avoids this endpoint.

## Remaining actual gap

The main theorem genuinely removes the nonzero common-radical line when a same-state high-rank witness exists. Its proof uses all actual annihilator parameters and a uniform analytic neighborhood, so it is stronger than checking a selected scalar model.

What remains includes:

* Rank-one critical points with no known same-state high-rank witness.
* Under such a witness, the all-zero compression case with zero or pure-cube residual cubic, unless a fourth-jet test above can be verified.
* Further degeneracies where the corrected quartic also fails the stated tests.
* Rank-zero branches and multiple-zero strata.

The new fourth-jet conditions are explicit and have complete analytic consequences, but their universal applicability in the full quartic space is unproved. Neither these local results nor the witness criterion establishes fixed-\(N\) finiteness everywhere, a useful size-dependent local counting estimate, or the Sine₂ limit.
