# Central profile of the remaining fifth-moment direction

Date: 2026-11-15. Status: an actual projected central profile, a central covariance lower bound, and a controlled signed removal of this mode, pending independent review. The central window has polynomial width \(N^{-\delta}\), \(0<\delta<1/7\). No profile on individual mean-spacing levels, microscopic unitary comparison, or canonical density matching is proved.

## Result

Use the notation and normalization of [fifth-chaos insertion](fifth-chaos-insertion.md). In particular,
\[
T_h=\tau H^5-\beta_N(\tau H^2)(\tau H^3),
\qquad \beta_N=\frac{5(1+\kappa_4)}{1+6/M},
\]
\[
C_h=\frac{\sqrt M}{5}\nabla_JT_h,
\qquad u=Q_4C_h=Q_4(\tau(Q_AH^4))_A,
\qquad U=\sum_Au_AQ_A,
\qquad Z=\|u\|^2.
\]
The coefficient field \(C_h\) is homogeneous harmonic of degree four and belongs to pure Gaussian chaos four. The preceding note proves
\[
\zeta_h:=\mathbb E\|C_h\|^2
\sim8{,}515{,}584\,N^{-6},
\qquad Z/\zeta_h\longrightarrow1\quad\text{in }L^1.
\tag{1}
\]

For any fixed \(0<\delta<1/7\), put \(r_N=N^{-\delta}\). For every fixed real \(\phi\in C_c^\infty(\mathbb R)\),
\[
\boxed{\qquad
\frac{\tau[U\phi(H/r_N)]}{\zeta_h r_N}
\longrightarrow
\frac{\rho_G(0)}8\int_{\mathbb R}\phi(x)\,dx
\quad\text{in }L^1.
\qquad}
\tag{2}
\]

Thus the actual field after all five old projections has the central Hermite-four insertion profile. For nonzero nonnegative \(\phi\) supported in \((-1,1)\), define
\[
p_i=\frac{\phi(\lambda_i/r_N)}{D\tau\phi(H/r_N)}.
\]
The denominator is positive with probability tending to one, and these weights are supported in the central window. Then
\[
\boxed{\qquad
p^\top K^{Q_4}p
\ge\frac{\zeta_h}{64M}(1+o_{\mathbb P}(1))
=\frac{3{,}193{,}344+o_{\mathbb P}(1)}{N^{10}}.
\qquad}
\tag{3}
\]

In particular the additional coherent direction from the five-cycle witness is present near zero, rather than only somewhere in the spectrum. Its central averaged velocity is positive, with
\[
\frac{\tau[U\phi(H/r_N)]}{\tau\phi(H/r_N)}
=\frac{\zeta_h}{8}(1+o_{\mathbb P}(1)).
\tag{4}
\]
This is an averaged statement and does not assert that the velocities of neighboring eigenvalues are equal.

## A quantitative high-chaos resolvent estimate

For real \(t\), set
\[
p_A(t)=\tau(Q_Ae^{-itH}),\qquad p_{\ge s}(t)=\sum_{j\ge s}p^{[j]}(t).
\]
The letter \(p(t)\) in this section denotes a coefficient vector, not the spectral probability weights in (3). For every fixed integer \(s\ge1\) and fixed finite \(q\ge2\), there are constants \(c_q,c'_q,C_{q,s}>0\) such that
\[
\boxed{\qquad
\|p_{\ge s}(t)\|_{L^q(\ell^2)}
+\|D_Jp_{\ge s}(t)\|_{L^q(\mathrm{HS})}
\le C_{q,s}N^{1-s}|t|^s+e^{-c'_qN},
\qquad |t|\le c_q\sqrt N.
\qquad}
\tag{5}
\]
Only \(s=4,5\) is needed below.

Here is an all-order counting proof. Put \(a_j(t)=\|p^{[j]}(t)\|_2^2\). The Gaussian coefficient formula is
\[
a_j(t)=\frac1{j!}\sum_{A,B_1,\ldots,B_j}
\left|\mathbb E\partial_{B_1}\cdots\partial_{B_j}p_A(t)\right|^2.
\tag{6}
\]
Clifford sign characters make this tensor zero unless
\(A\triangle B_1\triangle\cdots\triangle B_j\) is empty or the complete Majorana set. If \(4(j+1)<N\), only the empty case occurs. Every index then appears an even number of times among the \(4(j+1)\) slots. Pair those slots and assign a physical index to each pair. Dividing by the \(4!\) orders within each quartic label bounds the number of supported ordered tuples by
\[
\frac{(4j+3)!!}{24^{j+1}}N^{2j+2}.
\]
Duhamel's formula bounds each derivative in (6) by \(|t|^jM^{-j/2}\). Therefore
\[
a_j(t)\le
\frac{|t|^{2j}}{j!M^j}
\frac{(4j+3)!!}{24^{j+1}}N^{2j+2}.
\tag{7}
\]
The ratio of successive right sides is at most \(C(j+1)t^2/N^2\), for large \(N\).

There is also a derivative bound without any stable-range restriction. For each fixed ordered set of input labels, the normalized Hilbert–Schmidt norm of the \(m\)-th Duhamel derivative of \(e^{-itH}\) is at most \(|t|^mM^{-m/2}\). Bessel in the output index and summation over the input labels give
\[
\mathbb E\|D_J^mp(t)\|_{\mathrm{HS}}^2\le |t|^{2m}.
\tag{8}
\]
Take \(m=\lfloor N/8\rfloor\). Gaussian spectral calculus consequently gives
\[
\sum_{j\ge m}a_j(t)\le\frac{t^{2m}}{m!},
\qquad
\sum_{j\ge m}j\,a_j(t)\le\frac{t^{2m}}{(m-1)!}.
\tag{9}
\]
For \(t\le c_q\sqrt N\), these are exponentially small if \(c_q\) is sufficiently small.

For the intermediate orders \(s\le j<m\), apply Hilbert-valued Gaussian hypercontractivity to each chaos. The successive-ratio bound in (7), now with an extra factor depending only on \(q\), makes their \(L^q\) norms and derivative norms summable with leading term \(CN^{1-s}|t|^s\). To pass the high tail in (9) to \(L^q\), interpolate its exponentially small \(L^2\) norm with an \(L^{2q}\) bound. Such a bound is uniform for the field tail: \(\|p(t)\|\le1\), and the finite-chaos sum through \(m-1\) is bounded in \(L^{2q}\) by the same ratio argument, handling the first \(s-1\) orders individually. For its derivative, \(\|Dp(t)\|_{\mathrm{HS}}\le |t|\) pathwise, so the interpolating bound is only polynomial in \(N\). The exponential tail survives. This proves (5).

For \(q_A(z)=\tau(Q_A(H-z)^{-1})\), the Laplace representation and (5) imply, for every fixed \(0<\delta_0<1/2\), \(s=4,5\), and \(k=0,1\),
\[
\boxed{\qquad
\|\partial_z^kq_{\ge s}(z)\|_{L^q}
+\|D_J\partial_z^kq_{\ge s}(z)\|_{L^q(\mathrm{HS})}
\le C_{q,s,k,\delta_0}N^{1-s}\eta^{-s-k-1},
\quad N^{-\delta_0}\le\eta=|\operatorname{Im}z|\le1.
\qquad}
\tag{10}
\]
The bound is uniform in the real part. Integrate up to \(c_q\sqrt N\) using (5). Beyond that time, the field tail has a fixed \(L^q\) bound and its derivative is bounded by \(C_q(1+|t|)\); the remaining integral is a polynomial regulator factor times \(e^{-c_q\eta\sqrt N}\). It is smaller than every fixed power of \(N\) in the stated range.

This is an actual estimate for the high-chaos frame, not merely an estimate of a cavity remainder. The upper time cutoff explains why it gives no conclusion at \(\eta\asymp D^{-1}\).

## The leading fourth-chaos vector

Let \(C_G=(\tau(Q_AH^4))_A^{[4]}\), as in fifth-chaos-insertion.md, and put \(\varphi_N(t)=\mathbb E\tau e^{-itH}\). The four-derivative Duhamel formula and transport of the inserted Clifford monomials give
\[
\boxed{\qquad
\left\|p^{[4]}(t)-\frac{t^4}{24}\varphi_N(t)C_G\right\|_{L^q}
\le C_qN^{-3}\alpha |t|^6,
\qquad t\in\mathbb R.
\qquad}
\tag{11}
\]

For completeness, the argument parallels the resolvent tensor estimate in that note. The fourth-chaos kernel is supported on five quartic labels with empty symmetric difference. Move the four inserted quartics through the unitary factors in each ordered Duhamel word. The main Clifford product is scalar; symmetrization is exactly the trace tensor defining \(C_G\), and the time simplex has volume \(t^4/24\). Every error uses one commutator with a transported quartic. Duhamel expansion of that commutator adds one time integral and one linear Gaussian Hamiltonian insertion. Gaussian integration by parts removes that insertion and adds at most one further time factor. There are \(\alpha M\) anticommuting labels, so the per-index error, after its factor \(M^{-2}\), is \(O(\alpha |t|^6M^{-2})\). At most \(O(N^{10})\) ordered tuples are supported. Wick isometry gives the factor \(N^{-3}\), and fixed-chaos hypercontractivity gives (11). No commutativity of the intermediate inserted matrices is assumed.

Integrating (11) gives the resolvent version
\[
\|q^{[4]}(z)-(\mathbb E\tau G_z^5)C_G\|_{L^q}
\le C_qN^{-3}\alpha\eta^{-7}.
\]
Since \(Q_4C_G=Q_4C_h=u\), equations (10)–(11) identify the actual projected resolvent vector at polynomial heights:
\[
Q_4q(z)=(\mathbb E\tau G_z^5)u+R_z,
\qquad
\|R_z\|_{L^q}
\le C_q\left(N^{-3}\alpha\eta^{-7}+N^{-4}\eta^{-6}\right).
\tag{12}
\]
Here \(Q_4q^{[j]}=0\) for \(j\le3\) is used pointwise; \(Q_4\) need not commute with chaos projection. Equation (12) is a vector approximation with a deterministic scalar coefficient and an adaptive vector \(u\).

## Compact spectral test and central profile

Set \(f_r(x)=\phi(x/r)\), with \(\phi\) fixed and smooth compactly supported. Fourier functional calculus applies (11) directly, and applies (5) with \(s=5\) to the remaining tail. For \(r=N^{-\delta}\), \(0<\delta<1/2\), the Schwartz decay of \(\widehat\phi(rt)\) handles \(t>c_q\sqrt N\). It yields
\[
Q_4(\tau(Q_Af_r(H)))_A=c_{N,r}u+R_{N,r},
\qquad c_{N,r}=\frac1{24}\mathbb E\tau f_r^{(4)}(H),
\]
\[
\boxed{\qquad
\|R_{N,r}\|_{L^q}
\le C_{q,\phi}\left(N^{-3}\alpha r^{-6}+N^{-4}r^{-5}\right)
+O_A(N^{-A})
\qquad}
\tag{13}
\]
for any desired fixed \(A\), by taking sufficiently many Schwartz bounds. The factors \(r^{-6}\) and \(r^{-5}\) are the Fourier moments of orders six and five respectively.

The supplied averaged local law implies
\[
\left|\mathbb E\tau f_r^{(4)}(H)-\int f_r^{(4)}(x)\rho_G(x)\,dx\right|
\le C_\phi\alpha r^{-5}+O_A(N^{-A}).
\tag{14}
\]
One direct deduction uses an almost-analytic extension of \(f_r^{(4)}\). Above a height \(N^{-\delta_1}\), with \(\delta<\delta_1<1/2\), use the mean-resolvent error \(C\alpha\eta^{-2}\). Its integral scales as \(\alpha r^{-5}\). Below that height, use the elementary bound \(2/\eta\) and choose a sufficiently high fixed extension order; the factor \((N^{-\delta_1}/r)^m\) makes the omitted strip smaller than any requested power. Thus no mean law below its established scale is used.

Four integrations by parts in the Gaussian integral in (14) give
\[
\frac{c_{N,r}}r\longrightarrow
\frac{\rho_G^{(4)}(0)}{24}\int\phi
=\frac{\rho_G(0)}8\int\phi,
\tag{15}
\]
provided \(\delta<1/6\). The stronger restriction \(\delta<1/7\) below comes from the actual vector error, not from the scalar mean profile.

Take the coefficient inner product of (13) with \(u\). Since \(u=Q_4u\),
\[
\tau[Uf_r(H)]=c_{N,r}Z+u^\top R_{N,r}.
\]
Using \(\|u\|_{L^2}\le C N^{-3}\), (1), and (13),
\[
\frac{\mathbb E|u^\top R_{N,r}|}{\zeta_h r}
\le C_\phi\left(\alpha r^{-7}+N^{-1}r^{-6}\right)+o(1).
\tag{16}
\]
Both terms vanish for \(r=N^{-\delta}\), \(\delta<1/7\). Equations (1), (15), and (16) prove the \(L^1\) profile (2).

The ordinary central denominator satisfies
\[
\frac{\tau\phi(H/r)}r\longrightarrow\rho_G(0)\int\phi
\quad\text{in probability}.
\]
Its mean follows from the same local law; Gaussian Poincaré gives variance at most \(C_\phi/(Mr^2)\), which is negligible after division by \(r^2\). This proves (4).

## Central covariance and global Rayleigh coefficient

The direction \(u\) lies in the range of \(Q_4\), so the eigenvalue covariance obeys the pathwise positive-matrix inequality
\[
K^{Q_4}\succeq\frac{\operatorname{diag}(U)\operatorname{diag}(U)^\top}{MZ}.
\tag{17}
\]
Insert the spectral probability weights from (3), and use (1) and (4). This gives \(p^\top K^{Q_4}p\ge\zeta_h/(64M)(1+o_{\mathbb P}(1))\), proving (3).

There is also a sharp global Rayleigh consequence. Project the eigenvalue vector \(\lambda^4\) off \(\operatorname{span}(1,\lambda,\lambda^2,\lambda^3)\), and call the result \(f_4\). Then
\[
\frac{f_4^\top K^{Q_4}f_4}{\|f_4\|^2}
=\frac{DZ}{M V_4},\qquad V_4=D^{-1}\|f_4\|^2.
\]
Fixed spectral moments through order eight converge to their Gaussian values and concentrate by the elementary Gaussian Poincaré/Wick estimate. Hence \(V_4\to\mathbb E\operatorname{He}_4(G)^2=24\) in probability. Therefore
\[
\boxed{\qquad
\frac{f_4^\top K^{Q_4}f_4}{\|f_4\|^2}
=\left(8{,}515{,}584+o_{\mathbb P}(1)\right)\frac D{N^{10}}.
\qquad}
\tag{18}
\]
This replaces the deliberately coarse fixed-minor lower bound with the actual leading scale of this direction.

## Signed removal and a residual central floor

The large averaged covariance in (3) does not imply a large complete signed-loop error. Apply [fiber-compatible removal](fiber-compatible-removal.md) with the single normalized pure-chaos column \(C_h/\sqrt{\zeta_h}\), of degree four. For the established old Gram cutoff \(\chi\), define
\[
P_\varepsilon=
\frac{\chi^2uu^\top}{\chi^2Z+\varepsilon\zeta_h},
\qquad Q_{\mathrm{new}}=Q_4-P_\varepsilon.
\tag{19}
\]
The new covariance preserves the old five statistics. The general divergence estimate gives a physical drift bound \(O_{L^q}(N^{-1}\varepsilon^{-1/2})\). After retaining its explicit real counterterm, its complete fixed-order signed-loop contribution is
\[
O_{p,K}\!\left(\frac1{a_NN\sqrt\varepsilon}\right).
\tag{20}
\]
For example, \(\varepsilon=N^{-1}\) makes this vanish at rate \(O((a_N\sqrt N)^{-1})\), without a new inverse norm estimate. Its real counterterm remains in the complementary drift.

On the old good event \(\chi=1\), the remaining covariance along \(u\) has factor \(\varepsilon\zeta_h/(Z+\varepsilon\zeta_h)\). The same central weights therefore give, for \(0<\varepsilon\le1\),
\[
\boxed{\qquad
p^\top K^{Q_{\mathrm{new}}}p
\ge\frac{\varepsilon}{1+\varepsilon}
\frac{\zeta_h}{64M}(1+o_{\mathbb P}(1)).
\qquad}
\tag{21}
\]
This remains polynomial, even for the example \(\varepsilon=N^{-1}\), while (20) is small. The comparison illustrates why centered complete-loop removal is compatible with substantial coherent covariance; separate covariance magnitudes are not the signed criterion.

## Energy-local noise stability and the unresolved scale

Equation (10) also improves the available noise estimate at polynomial heights. For \(F_z=\chi Q_4q(z)\), the product rule uses the bounded fixed-moment norms of \(D\chi\) and \(\chi DQ_4\) from the old normalized Gram construction. Together with \(Q_4q=Q_4q_{\ge4}\), it gives
\[
\|F_z\|_{L^q}+\|D_JF_z\|_{L^q(\mathrm{HS})}
\le C_{q,\delta_0}N^{-3}\eta^{-5},
\qquad \eta\ge N^{-\delta_0},\quad\delta_0<1/2.
\tag{22}
\]
The derivative-source frame has the analogous bound \(CN^{-3}\eta^{-6}\). The main Dirichlet bound has no extra factor \(\eta^{-1}\) relative to its own high-chaos envelope. Gaussian spectral calculus therefore yields
\[
\|(I-T_\rho)F_z\|_2
\le C\sqrt{1-\rho}\,N^{-3}\eta^{-5}.
\]
For the bilinear contact, a direct chaos Cauchy–Schwarz estimate using \(1-\rho^j\le j(1-\rho)\) gives
\[
\left|\mathbb E[F_z(J)^\top F'_{\zeta}(J)]
-\mathbb E[F_z(J)^\top F'_{\zeta}(J_\rho)]\right|
\le C(1-\rho)N^{-6}\eta^{-11},
\tag{23}
\]
when both physical heights are at least \(\eta\ge N^{-\delta_0}\). This is a signed linear-noise estimate for the actual cutoff frame, including opposite-half-plane sources, at those polynomial heights.

Its proof controls unitary times only up to \(c\sqrt N\). The integral for \(\eta\asymp D^{-1}\) samples much longer times, so (22)–(23) cannot be used in the microscopic \(D^{-2}\) noise layer. Likewise (2)–(4) do not locate the profile on a single microscopic window. The new central coherent mode can be removed from the centered signed loop by (19)–(20), but the remaining fixed-center mixed-half contact, its unitary target, and canonical density matching are still unproved.

## Source

* [Fifth-chaos insertion](fifth-chaos-insertion.md): exact harmonic subtraction, norm constant, tensor commutation estimate, and concentration of \(Z\).
* [Residual chaos gap](residual-chaos-gap.md): the exact low-chaos module removed by \(Q_4\).
* [Mehler bound](mehler-bound.md): normalized Gram derivative estimates and Gaussian semigroup convention.
* [Fiber-compatible removal](fiber-compatible-removal.md): the global regularized projection and its signed drift bound.
* [Supplied local-law source](../input/arxiv-2608.03771v3/source/main.tex): the averaged Gaussian-profile estimate used in (14).

The new tail bounds, projected profile, and covariance consequences are analytic derivations. The only finite enumeration used for their normalization is recorded separately in fifth-chaos-insertion.md.
