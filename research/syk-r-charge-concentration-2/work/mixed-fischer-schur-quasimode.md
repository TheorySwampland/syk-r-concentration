# Mixed Fischer Schur complement and quasimode

Date: 2026-10-25. Author: Lacia research team.

Status: exact operator identities, a uniform family of small-Rayleigh-quotient vectors, and a separate obstruction on the actual primary cohomology quotient, awaiting independent review. The full Laplacian and its Schur complement have no positive spectral gap uniform in the even coefficient degree. On the primary quotient, a positive lower bound growing linearly with that degree is also impossible. None of these statements asserts a secondary class, failure of secondary vanishing, or an RC conclusion.

The unit [entry](../ENTRY.md) was reread in full. This note uses the actual dual differential from [the weighted matching complex](secondary-weighted-matching-complex.md), including both coefficient families and their off-diagonal interaction. No finite exterior instance, enumeration, or numerical rank computation is used.

## Space and differential

Let
\[
q\ge7\text{ be odd},\qquad h=q-5,
\qquad N=3q-3=2n,\qquad r=2q-4.
\]
Equip \(W=\mathbb C^N\) with a Hermitian inner product and use the induced inner products on its exterior powers. For orthonormal bases \(H_\alpha\) of \(\Lambda^hW\) and \(Q_I\) of \(\Lambda^qW\), let \(x_\alpha,y_I\) be the corresponding bosonic variables. Use Fischer normalization
\[
\|x^Ay^B\|^2=A!B!,
\qquad (\partial_{x_\alpha})^*=x_\alpha,
\qquad (\partial_{y_I})^*=y_I.
\tag{1}
\]
Write \(\varepsilon_\theta\) for exterior multiplication by \(\theta\), and \(\iota_\theta=\varepsilon_\theta^*\) for its Hermitian adjoint. Define
\[
A=\sum_I\partial_{y_I}\varepsilon_{Q_I},
\qquad
B=\sum_\alpha\partial_{x_\alpha}\varepsilon_{H_\alpha}.
\tag{2}
\]
Thus \(A\) is odd, \(B\) is even, \(A^2=0\), and \(AB=BA\). Their adjoints are
\[
A^*=\sum_I y_I\iota_{Q_I},
\qquad
B^*=\sum_\alpha x_\alpha\iota_{H_\alpha}.
\tag{3}
\]

Introduce an odd exterior generator \(e\) of weight five and norm one. The polarized dual differential of \(\eta+eH\) is
\[
d=A+\varepsilon_e B.
\tag{4}
\]
For compact notation put
\[
\mathscr F_{a,b}^t
=\operatorname{Sym}^a(\Lambda^hW)
\otimes\operatorname{Sym}^b(\Lambda^qW)
\otimes\Lambda^tW,
\]
with a negative degree interpreted as the zero space. The requested middle space, ordered with its \(e\)-component first, is
\[
eU_{a,b}\oplus V_{a,b},
\qquad
U_{a,b}=\mathscr F_{a,b}^{r},
\qquad
V_{a,b}=\mathscr F_{a+1,b-1}^{r+5}.
\tag{5}
\]
On a pair \((u,v)\), formula (4) reads
\[
d(u,v)=(-Au+Bv,Av),
\qquad
d^*(u,v)=(-A^*u,B^*u+A^*v).
\tag{6}
\]
The two entries of the first pair normally belong to
\(e\mathscr F_{a,b-1}^{r+q}\) and
\(\mathscr F_{a+1,b-2}^{r+q+5}\); the latter space is zero here because \(r+q+5=3q+1>N\). The two entries of the second pair belong to
\(e\mathscr F_{a,b+1}^{q-4}\) and
\(\mathscr F_{a+1,b}^{q+1}\).

In particular, \(Av=0\) for every \(v\in V_{a,b}\). It is a degree identity, not an additional restriction on the trial vectors below.

## Exact block Laplacian

Put \(\Delta_A=AA^*+A^*A\), with its restriction to each displayed space understood. Direct multiplication of (6) gives
\[
\boxed{
\Delta=d d^*+d^*d
=
\begin{pmatrix}
\Delta_A+BB^*&[B,A^*]\\
[A,B^*]&\Delta_A+B^*B
\end{pmatrix}.
}
\tag{7}
\]
The off-diagonal block is the actual mixed operator
\[
[B,A^*]
=\sum_{\alpha,I}y_I\partial_{x_\alpha}
[\varepsilon_{H_\alpha},\iota_{Q_I}].
\tag{8}
\]
It maps \(V_{a,b}\) to \(U_{a,b}\). Its adjoint is \([A,B^*]\). No independent coefficient matrices have replaced these operators.

The energy identity is
\[
\boxed{
\langle (u,v),\Delta(u,v)\rangle
=\|Au-Bv\|^2+\|A^*u\|^2
+\|B^*u+A^*v\|^2.
}
\tag{9}
\]
Thus a pair is harmonic exactly when
\[
Au=Bv,\qquad A^*u=0,\qquad B^*u=-A^*v.
\tag{10}
\]

For reference, normal ordering only the even coefficients gives the additional exact formulas
\[
\begin{aligned}
BB^*|_{U_{a,b}}
&=\binom rh I+
\sum_{\alpha,\lambda}x_\lambda\partial_{x_\alpha}
\varepsilon_{H_\alpha}\iota_{H_\lambda},\\
B^*B|_{V_{a,b}}
&=\sum_{\alpha,\lambda}x_\lambda\partial_{x_\alpha}
\iota_{H_\lambda}\varepsilon_{H_\alpha}.
\end{aligned}
\tag{11}
\]
The different orders of the exterior operators in (11), together with (8), are essential.

## Positive upper block and exact elimination

The operator
\[
D=\Delta_A|_{U_{a,b}}+BB^*|_{U_{a,b}}
\tag{12}
\]
is positive definite for every \(a,b\ge0\).

Indeed, \(B^*\) on the ordinary exterior factor is the polynomial matrix
\[
\sum_\alpha x_\alpha\iota_{H_\alpha}:
\Lambda^rW\longrightarrow\Lambda^{q+1}W.
\tag{13}
\]
Its source and target have the same dimension, since \(N-r=q+1\). Specializing the even coefficient to a nonzero multiple of \(\omega^{h/2}\), for a symplectic \(\omega\), makes (13) invertible by Hard Lefschetz. Its polynomial determinant is therefore nonzero. Multiplying a polynomial kernel vector by the adjugate shows that the kernel is zero over the polynomial coefficient ring. This remains true in every homogeneous degree and after tensoring with the independent \(y\)-coefficient space. Hence \(\ker B^*|_{U_{a,b}}=0\), proving the assertion.

Write
\[
K=[B,A^*],\qquad
E_0=\Delta_A|_{V_{a,b}}+B^*B|_{V_{a,b}}.
\]
The exact Schur complement is
\[
\boxed{\qquad S=E_0-K^*D^{-1}K.\qquad}
\tag{14}
\]
It is positive semidefinite, and completing the square gives
\[
\langle(u,v),\Delta(u,v)\rangle
=\|D^{1/2}(u+D^{-1}Kv)\|^2+\langle v,Sv\rangle.
\tag{15}
\]
Consequently
\[
\ker\Delta
=\{(-D^{-1}Kv,v):v\in\ker S\},
\qquad
\langle v,Sv\rangle=\min_u\langle(u,v),\Delta(u,v)\rangle.
\tag{16}
\]
Equations (14)–(16) retain the off-diagonal interaction exactly.

## A uniform quasimode family

Fix any \(b\ge1\). There is a finite constant \(\Gamma_{q,b}\), independent of \(a\), and explicit unit vectors in the \(v\)-space for which
\[
\boxed{\qquad
\lambda_{\min}(\Delta_{a,b})\le\frac{\Gamma_{q,b}}{a+1},
\qquad
\lambda_{\min}(S_{a,b})\le\frac{\Gamma_{q,b}}{a+1}
\quad(a\ge0).
\qquad}
\tag{17}
\]
The second inequality concerns the Schur complement after exact elimination, not a diagonal approximation.

Choose an orthonormal Darboux basis \(e_i,f_i\), \(1\le i\le n\), and put
\[
\omega=\sum_{i=1}^n e_if_i,
\qquad k=h/2=(q-5)/2,
\qquad
H_0=\frac{\omega^k}{k!\sqrt{\binom nk}}.
\tag{18}
\]
This \(H_0\) has norm one. Complete it to the orthonormal even-form basis used in (2), with corresponding first coordinate \(x_0\). Define
\[
\tau=(\iota_{H_0}:\Lambda^rW\to\Lambda^{q+1}W)^{-1}.
\tag{19}
\]

Choose a unit decomposable \(v_0\in\Lambda^{r+5}W=\Lambda^{2q+1}W\) whose omitted basis vectors are the isotropic set \(e_1,\ldots,e_{q-4}\). Every summand of \(\omega\) then contains a vector already in \(v_0\), so
\[
\omega v_0=0,\qquad H_0v_0=0.
\tag{20}
\]
Let \(f(y)\) be any unit Fischer polynomial of degree \(b-1\), and set
\[
w=f(y)\otimes v_0,
\qquad u_0=\tau A^*w.
\tag{21}
\]
Here \(\tau\) acts only on the exterior factor, and \(u_0\) has \(y\)-degree \(b\) and exterior degree \(r\). Define normalized coherent monomials and a pair by
\[
X_a=\frac{x_0^a}{\sqrt{a!}},
\qquad
v_a=X_{a+1}w,
\qquad
u_a=-\frac{X_a u_0}{\sqrt{a+1}}.
\tag{22}
\]
These lie in exactly the two spaces (5), and \(\|v_a\|=1\).

Only the \(x_0\)-derivative can act on \(v_a\), so (20) gives \(Bv_a=0\). Also \(Av_a=0\) by the ordinary exterior degree. Since \(x_0X_a=\sqrt{a+1}X_{a+1}\), the \(x_0\)-part of \(B^*u_a\) is
\[
-X_{a+1}\iota_{H_0}u_0=-X_{a+1}A^*w=-A^*v_a.
\]
Thus the leading terms cancel exactly, leaving
\[
B^*u_a+A^*v_a
=-\frac1{\sqrt{a+1}}
\sum_{\alpha>0}x_\alpha X_a\iota_{H_\alpha}u_0.
\tag{23}
\]
The polynomials \(x_\alpha X_a\), \(\alpha>0\), are orthonormal. Substitution into (9) therefore gives the exact energy
\[
\langle(u_a,v_a),\Delta(u_a,v_a)\rangle
=\frac{\Gamma_{q,b}}{a+1},
\tag{24}
\]
where
\[
\Gamma_{q,b}
=\|Au_0\|^2+\|A^*u_0\|^2
+\sum_{\alpha>0}\|\iota_{H_\alpha}u_0\|^2.
\tag{25}
\]
The pair has norm squared \(1+\|u_0\|^2/(a+1)\). Its Rayleigh quotient is consequently
\[
\frac{\Gamma_{q,b}}{a+1+\|u_0\|^2}
\le\frac{\Gamma_{q,b}}{a+1}.
\tag{26}
\]
This proves the first inequality in (17). For the second, hold the unit vector \(v_a\) fixed in (16) and use \(u_a\) as a trial value. It gives
\[
\langle v_a,Sv_a\rangle
\le\frac{\Gamma_{q,b}}{a+1},
\]
as required.

## Explicit norm bound

The constant in (25) can be bounded using only exterior dimensions and the fixed degrees. On a normalized Lefschetz string, multiplication by \(\omega^k\) from degree \(n-k=q+1\) to degree \(n+k=r\) has singular value
\[
\frac{(j+k)!}{j!}
\]
on its level-\(j\) component. The least value is \(k!\), attained at \(j=0\). Normalizing as in (18) yields
\[
\|\tau\|^2=\binom nk.
\tag{27}
\]

For a polynomial of \(y\)-degree \(t\), the row operator formed by multiplication by all \(y_I\) has squared norm \(t+1\) on its output degree. On \(\Lambda^dW\),
\[
\sum_I\varepsilon_{Q_I}\iota_{Q_I}=\binom dq I.
\]
Factoring the row and column operators therefore gives
\[
\begin{aligned}
\|A^*w\|^2&\le b\binom{r+5}{q},\\
\|Au_0\|^2&\le b\binom{r+q}{q}\|u_0\|^2,\\
\|A^*u_0\|^2&\le(b+1)\binom rq\|u_0\|^2,\\
\sum_{\alpha>0}\|\iota_{H_\alpha}u_0\|^2
&\le\binom rh\|u_0\|^2.
\end{aligned}
\tag{28}
\]
Combining (27) and (28) supplies, for example, the completely explicit choice
\[
\boxed{
\Gamma_{q,b}\le
\binom nk\,b\binom{2q+1}{q}
\left[
b\binom{3q-4}{q}
+(b+1)\binom{2q-4}{q}
+\binom{2q-4}{q-5}
\right].
}
\tag{29}
\]
This bound is independent of the growing even coefficient degree \(a\).

## Actual primary quotient

The preceding trial pairs are not primary harmonic representatives. There is a separate obstruction after making precisely that compression.

Return to the original polynomial multiplication differential
\[
\delta_\eta=\sum_I y_I\varepsilon_{Q_I}.
\]
At fixed coefficient degree \(b\), let
\[
M_b=H_\eta^{b,q+1},\qquad N_b=H_\eta^{b,2q-4},
\tag{30}
\]
and realize these finite-dimensional cohomology groups by their Fischer harmonic representatives. The notation \(N_b\) here denotes a cohomology space, not the exterior dimension \(N\). Since \(h\) is even, exterior multiplication by every \(H_\alpha\) commutes with \(\delta_\eta\). Let
\[
T_\alpha=P_{N_b}\varepsilon_{H_\alpha}|_{M_b}:M_b\longrightarrow N_b,
\]
where \(P_{N_b}\) is the orthogonal harmonic projector. The actual induced polynomial pencil is
\[
\mathcal T_a=\sum_\alpha x_\alpha T_\alpha:
\operatorname{Sym}^a(\Lambda^hW)^*\otimes M_b
\longrightarrow
\operatorname{Sym}^{a+1}(\Lambda^hW)^*\otimes N_b.
\tag{31}
\]
Here the displayed dual simply indicates original coefficient coordinates; the Hermitian metric identifies them with the Fischer coordinates already used above. The secondary condition on a primary class is exactly that it lie in \(\ker\mathcal T_a\): \(Hd\) must be an \(\eta\)-boundary. The established lower-degree \(\eta\)-injectivity makes its primitive unique modulo the forced incoming pair. Thus this compression retains the actual secondary obstruction, not an unrelated matrix pencil.

Set
\[
\begin{gathered}
d=\binom Nq,\qquad B_0=\binom N{q+1},\qquad
C_0=\binom N{q-4},\qquad R_0=\binom{2q+2}{q+1},\\
\delta_0=B_0-R_0-C_0-N,
\qquad s_b=\binom{d+b-1}{b}.
\end{gathered}
\tag{32}
\]
One has \(\delta_0>0\) uniformly for odd \(q\ge7\). Indeed,
\[
\frac{R_0}{B_0}
=\prod_{j=0}^{h-1}\frac{N-q-1-j}{N-j}
<\left(\frac23\right)^h\le\frac49.
\]
Binomial monotonicity gives
\[
B_0\ge\binom N{q-3}
=C_0\frac{2q+1}{q-3}>2C_0.
\]
Finally, \(B_0\ge\binom N3\) and \(N\ge18\), whence
\(B_0/N\ge(N-1)(N-2)/6>18\). Therefore
\[
\frac{\delta_0}{B_0}
>1-\frac49-\frac12-\frac1{18}=0.
\tag{33}
\]

Fix a unit decomposable \(H_0=e_J\in\Lambda^hW\). Its multiplication rank on \(\Lambda^{q+1}W\) is exactly \(R_0\): the surviving monomials are those avoiding its \(h\) support vectors. The subspace
\[
\operatorname{Sym}^b(\Lambda^qW)^*\otimes\ker\varepsilon_{H_0}
\]
has dimension \((B_0-R_0)s_b\). Imposing both harmonic equations \(\delta_\eta d_0=0\) and \(\delta_\eta^*d_0=0\) removes at most \(C_0s_{b+1}\) and \(Ns_{b-1}\) dimensions, respectively. Its harmonic intersection therefore has dimension at least
\[
\begin{aligned}
(B_0-R_0)s_b-C_0s_{b+1}-Ns_{b-1}
&>s_b\left[\delta_0-\frac{C_0(d-1)}{b+1}\right].
\end{aligned}
\tag{34}
\]
Here \(s_{b+1}/s_b=1+(d-1)/(b+1)\) and \(s_{b-1}/s_b<1\). Hence for every fixed integer \(b\) satisfying
\[
b+1>\frac{C_0(d-1)}{\delta_0}
\tag{35}
\]
there exists a unit \(d_0\in M_b\) with \(H_0d_0=0\) literally. This is a genuine nonzero primary cohomology class.

Choose \(x_0\) as the coefficient coordinate of this decomposable \(H_0\), and form
\[
z_a=\frac{x_0^a}{\sqrt{a!}}d_0.
\]
Since \(T_0d_0=0\), the summands of \(\mathcal T_az_a\) use mutually orthogonal coefficient monomials \(x_\alpha x_0^a/\sqrt{a!}\), \(\alpha\ne0\). Consequently
\[
\boxed{\quad
\|\mathcal T_az_a\|^2
=\sum_{\alpha\ne0}\|T_\alpha d_0\|^2
\le\sum_\alpha\|\varepsilon_{H_\alpha}d_0\|^2
=\binom{2q-4}{q-5},
\qquad\|z_a\|=1.
\quad}
\tag{36}
\]
The last identity is the exterior number-operator identity on degree \(q+1\). Thus even on the actual primary quotient, no estimate
\[
\mathcal T_a^*\mathcal T_a\ge(c_q a-C_qb-F_q)I,
\qquad c_q>0,
\tag{37}
\]
can hold for all \(a,b\). Fixing any \(b\) in (35) contradicts it as \(a\) grows. Equivalently, at those primary coefficient degrees the pointwise pencil \(T_H:M_b\to N_b\) is singular along every decomposable \(H\), so its characteristic locus contains the corresponding Grassmannian. This says nothing about its rank at generic \(H\). In particular, (36) does not assert \(\mathcal T_az_a=0\).

## Consequence and limit

For each fixed positive \(b\), neither the full Laplacian nor its exact Schur complement admits a positive spectral gap uniform in \(a\). In particular, an argument assigning an uncancelled positive cost proportional to \(a\) cannot be correct for these operators. The off-diagonal terms (8) cancel the leading contribution on the actual family (22).

The trial pair is not asserted to satisfy the harmonic equations (10). Its positive energy may tend to zero while the Laplacian remains invertible in every finite bidegree. Thus (17) is compatible with full secondary vanishing and with a positive lower bound that itself decays with \(a\).

After primary compression, (36) separately excludes a lower bound growing linearly with \(a\). A positive-slope *vanishing range* still remains possible without such eigenvalue growth. The unresolved question is generic injectivity of the actual pencil (31), or a strictly positive estimate on its whole source that can depend on \(a\). Neither the full quasimode nor the decomposable characteristic locus produces a polynomial kernel of that pencil. The coefficient-persistence criterion therefore remains available, and no secondary class or RC conclusion is obtained here.
