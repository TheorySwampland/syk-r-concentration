# Global Dyson regularity

Status: the interval-mass bootstrap below closes the global integrability gap left in [the spectral regularity record](dyson-spectral-regularity.md). The limiting covariance satisfies $c\in L^2(\mathbb R)$ and $c^3\in L^1(\mathbb R)$; both spectral densities are continuous and globally bounded. The scalar transfer function has a uniform global bound and a reciprocal-frequency tail. The limiting positive time-average moment is $O(T^{-1})$ for every fixed degree, including degree two. These deductions await independent review and do not resolve the exact-eigenstate supremum.

The subsequent [causal stability argument](causal-dyson-stability.md) uses these inputs to prove $c\in L^1$ and then exponential limiting time decay, without assuming that $c$ is nonnegative. It also records the finite-bath zero-frequency obstruction to global $L^1$ convergence.

## Input and convention

Retain the convention

$$
c(t)=\int e^{itx}\,d\mu(x),
\qquad
m_\sigma(z)=\int\frac{d\sigma(x)}{x-z},
\qquad
m_\mu(z)=-\frac1{z+16m_\nu(z)},
\qquad
\nu=\mu^{*3}.
\tag{1}
$$

The symmetric probability measure $\mu$ has second moment $16$. The preceding record proves the following inputs.

* Both measures have densities: $\mu=f\,dx$ and $\nu=g\,dx$; $f$ is locally bounded and positive almost everywhere, and $\operatorname{supp}\mu=\mathbb R$.
* There is a continuous nonnegative function $h_0$ and constants $a,\delta>0$ such that

    $$
    h_0(x)\ge a\quad(|x|\le\delta),
    \qquad
    g(x)\ge k(x):=(\mu*h_0)(x)
    \quad\text{almost everywhere}.
    \tag{2}
    $$

    In that construction $h_0=f_0*f_0$, where $f_0$ is a bounded compactly supported nonzero symmetric subdensity of $f$.
* Writing $u(x)=\operatorname{pv}\int g(y)/(y-x)\,dy$, the density relation is

    $$
    f(x)=\frac{16g(x)}{(x+16u(x))^2+(16\pi g(x))^2},
    \qquad
    f(x)g(x)\le\frac1{16\pi^2}
    \quad\text{almost everywhere}.
    \tag{3}
    $$

* For every $R<\infty$, there is $d_R>0$ such that

    $$
    \operatorname{Im}m_\nu(E+i\eta)\ge d_R,
    \qquad
    |m_\mu(E+i\eta)|\le(16d_R)^{-1}
    \quad (|E|\le R,\ 0<\eta\le1).
    \tag{4}
    $$

The interval argument below needs only the finite second moment, not exponential moments of any order.

## Interval mass bootstrap

Fix $0<\ell\le\delta$ and partition $\mathbb R$ into half-open intervals

$$
I_j=[j\ell,(j+1)\ell),
\qquad
p_j=\mu(I_j),
\qquad j\in\mathbb Z.
$$

Full support gives $p_j>0$. For $x,y\in I_j$, one has $|x-y|\le\delta$. Equations (2) and (3) therefore imply, for almost every $x\in I_j$,

$$
g(x)\ge\int_{I_j}h_0(x-y)\,d\mu(y)\ge a p_j,
\qquad
f(x)\le\frac{A}{p_j},
\qquad
A:=\frac1{16\pi^2a}.
\tag{5}
$$

Thus for every $1<p<2$,

$$
\int_{I_j}f(x)^p\,dx
\le\left(\frac A{p_j}\right)^{p-1}\int_{I_j}f(x)\,dx
=A^{p-1}p_j^{2-p}.
\tag{6}
$$

This uses the density mass of the same interval in both factors. Merely substituting a tail bound into a global pointwise density estimate would lose this cancellation.

For the needed exponent $p=3/2$, weighted Cauchy–Schwarz gives

$$
\sum_j\sqrt{p_j}
\le
\left(\sum_j(1+j^2)p_j\right)^{1/2}
\left(\sum_j\frac1{1+j^2}\right)^{1/2}
<\infty.
\tag{7}
$$

To keep constants explicit, put

$$
Q=\sum_j(1+j^2)p_j,
\qquad
S=\sum_j\frac1{1+j^2}.
$$

For $x\in I_j$, $|j|\le|x|/\ell+1$, so

$$
Q\le3+\frac2{\ell^2}\int x^2\,d\mu(x)
=3+\frac{32}{\ell^2},
\qquad S\le1+\pi.
\tag{8}
$$

Summing (6) at $p=3/2$ proves

$$
\int f^{3/2}\le\sqrt{AQS},
\qquad
\|f\|_{3/2}^{3}\le AQS.
\tag{9}
$$

More generally, the already available polynomial moments and (6) imply $f\in L^p$ for every $1<p<2$, but the single exponent in (9) suffices for the remaining argument.

## Integrable memory and bounded bath transform

With the Fourier convention in (1), Hausdorff–Young has the form

$$
\|\widehat f\|_3\le(2\pi)^{1/3}\|f\|_{3/2}.
$$

Consequently

$$
\boxed{c\in L^3(\mathbb R),\qquad c^3\in L^1(\mathbb R),}
\qquad
\int_{\mathbb R}|c(t)|^3\,dt\le2\pi AQS.
\tag{10}
$$

Set

$$
B=\int_0^\infty|c(t)|^3\,dt\le\pi AQS.
$$

Symmetry and the transform convention give, for $\eta>0$,

$$
m_\nu(E+i\eta)
=i\int_0^\infty e^{iEt-\eta t}c(t)^3\,dt.
\tag{11}
$$

The same integral is absolutely convergent at $\eta=0$. In particular

$$
\boxed{\sup_{E\in\mathbb R,\ \eta\ge0}|m_\nu(E+i\eta)|\le B.}
\tag{12}
$$

The boundary function is continuous, tends to zero as $|E|\to\infty$, and is approached uniformly as $\eta\downarrow0$, by dominated convergence in the $L^1$ integral. This is the step that removes the possibility of a distant Hilbert-transform cancellation against an arbitrarily large $E$.

## Global transfer and density bound

Choose $R\ge\max\{1,32B\}$. For every $\eta>0$ and $|E|\ge R$, equations (1) and (12) imply

$$
|E+i\eta+16m_\nu(E+i\eta)|
\ge|E+i\eta|-16B
\ge\frac{|E|}{2}.
$$

Hence

$$
|m_\mu(E+i\eta)|\le\frac2{|E|}
\qquad (|E|\ge R,\ \eta>0).
\tag{13}
$$

On $|E|\le R$, equation (4) controls $0<\eta\le1$, while the probability-measure bound $|m_\mu(E+i\eta)|\le1/\eta$ controls $\eta\ge1$. Thus with

$$
M=\max\left\{1,\frac1{16d_R},\frac2R\right\}
$$

one has

$$
\boxed{\sup_{E\in\mathbb R,\ \eta>0}|m_\mu(E+i\eta)|\le M.}
\tag{14}
$$

Taking Poisson boundary values gives $f\le M/\pi$ almost everywhere. Since $\int f=1$,

$$
\boxed{f\in L^\infty\cap L^2,\qquad
\|f\|_2^2\le\frac M\pi,\qquad
\int_{\mathbb R}|c(t)|^2\,dt\le2M.}
\tag{15}
$$

The last inequality is Plancherel. The same result follows directly from the transfer function: equations (13)–(14) imply

$$
\sup_{\eta>0}\int_{\mathbb R}|m_\mu(E+i\eta)|^2\,dE
\le2RM^2+\frac8R,
$$

and its causal Fourier representation identifies the left side with the Abel-regularized $L^2$ norm of $c$.

These bounds prove the global integrability statements without any assumption that $c$ stays nonnegative.

## Continuous density and tail

Equation (10) makes the Fourier inverse of $c^3$ continuous and vanishing at infinity. Thus $g$ has a continuous representative. Since $g\ge k$ almost everywhere and both $g$ and the strictly positive lower envelope $k$ are continuous, $g(x)\ge k(x)>0$ for every real $x$.

The boundary value in (11) is continuous and its imaginary part is $\pi g$. Therefore its imaginary part is strictly positive everywhere, and the denominator in (1) never vanishes on the real boundary. The formula

$$
f(x)=\frac{16g(x)}{|x+16m_\nu(x+i0)|^2}
\tag{16}
$$

defines a continuous strictly positive representative of $f$. Equations (12)–(13) show that $f$ vanishes at infinity. Both spectral densities are consequently continuous, globally bounded, and positive at every finite frequency.

There is also a pointwise tail bound if one uses the fixed positive exponential moment already supplied by the moment estimate. Suppose $\int e^{b|x|}f(x)\,dx=L_b<\infty$ for some $b>0$, and write $F_\infty=\|f\|_\infty$. In a triple summing to $x$, at least one summand has absolute value at least $|x|/3$. Split the convolution integral into those three possibilities and use $\|f*f\|_\infty\le F_\infty$. This gives

$$
g(x)\le3F_\infty\mu\{|y|\ge|x|/3\}
\le3F_\infty L_b e^{-b|x|/3}.
\tag{17}
$$

For $|x|\ge R$, equation (16) then gives $f(x)\le64g(x)/x^2$. This only uses one positive exponential moment; no assertion about all exponential parameters is needed.

## Time-average consequence

For every integer $s\ge1$, the convolution $\mu^{*s}$ has a density $h_s$ satisfying

$$
\|h_s\|_\infty\le\|f\|_\infty\le\frac M\pi,
$$

because convolution with a probability measure does not increase the supremum norm. Therefore, for $T>0$,

$$
\boxed{
\int\operatorname{sinc}^2(T\omega/2)\,d\mu^{*s}(\omega)
\le\frac{2\pi\|f\|_\infty}{T}
\le\frac{2M}{T}.}
\tag{18}
$$

Here $\operatorname{sinc}(x)=\sin(x)/x$ and $\int\operatorname{sinc}^2(T\omega/2)\,d\omega=2\pi/T$. In particular, the previous restriction of an $O(T^{-1})$ limiting rate to degree at least four is removed; the bilinear observable is covered. Combining (18) with the established small-constant logarithmic-time covariance comparison in [two-root factorization](two-root-factorization.md) improves the corresponding positive normalized trace estimate at physical time $a\log N$ to $O((\log N)^{-1})$, with the existing finite-$N$ comparison error retained.

The global transfer bound and integrable scalar memory are limiting statements. They do not supply finite-$N$ approximation errors beyond the interval already proved, and the trace estimate remains compatible with the coherent vectors whose time-average compression has norm near one.

## Global finite-bath scalar gain

There is also a finite-$N$ consequence of the already proved logarithmic-time comparison. Retain the notation of [the frequency impurity record](frequency-impurity-route.md):

$$
\phi_N(t)=c_{N-1}(a_Nt)^3,
\qquad
\Phi_N(z)=\int_0^\infty e^{-zt}\phi_N(t)\,dt,
\qquad
G_N(z)=\frac1{z+16\Phi_N(z)},
\qquad a_N^2=\frac{N-4}{N-1}.
$$

For a sufficiently small fixed $\alpha>0$, the existing covariance comparison, including the harmless $a_N$ rescaling, gives

$$
\sup_{0\le t\le T_N}|\phi_N(t)-c(t)^3|\le C N^{-1/4},
\qquad T_N=\alpha\log N.
$$

Since both functions have modulus at most one, splitting the Laplace integral at $T_N$ gives, for every real $\omega$ and every $\eta>0$,

$$
|\Phi_N(\eta-i\omega)-\Phi(\eta-i\omega)|
\le C T_NN^{-1/4}+\frac{2e^{-\eta T_N}}{\eta},
\qquad
\Phi(z)=\int_0^\infty e^{-zt}c(t)^3\,dt.
\tag{19}
$$

Fix $A_0$ with $A_0\alpha>2$, put

$$
\eta_N=A_0\frac{\log\log N}{\log N},
$$

and let $\varepsilon_N$ be the right side of (19) at $\eta=\eta_N$. Then $\varepsilon_N\to0$, uniformly over all frequencies and $\eta_N\le\eta\le1$. Equation (12) therefore yields

$$
|\Phi_N(\eta-i\omega)|\le B+\varepsilon_N
\quad (\omega\in\mathbb R,\ \eta_N\le\eta\le1).
\tag{20}
$$

Choose a fixed $R_1\ge\max\{1,32(B+1)\}$. For all sufficiently large $N$ and $|\omega|\ge R_1$,

$$
|\eta-i\omega+16\Phi_N(\eta-i\omega)|
\ge |\omega|-16(B+1)\ge\frac{|\omega|}{2}.
$$

For $|\omega|\le R_1$, compact limiting damping and (19) give $\operatorname{Re}\Phi_N\ge d_{R_1}/2$, once $\varepsilon_N\le d_{R_1}/2$. Combining the two regions proves a deterministic constant $C_0<\infty$, independent of $N$, such that

$$
\boxed{
|G_N(\eta-i\omega)|\le\frac{C_0}{1+|\omega|}
\quad (\omega\in\mathbb R,\ \eta_N\le\eta\le1).
}
\tag{21}
$$

The transforms here use disorder-averaged bath covariances. Equation (21) is consequently a scalar transfer estimate, not a statement about a realized bath operator resolvent.

For any causal Hilbert-space-valued forcing $F$ with $e^{-\eta t}F(t)\in L^2(0,\infty)$, let $x=g_N*F$, where $g_N$ is the finite-bath scalar Green function. Multiplication of Laplace transforms and Plancherel now give the global gain

$$
\int_{\mathbb R}(1+\omega^2)
\|\widehat x(\eta-i\omega)\|^2\,d\omega
\le C_0^2
\int_{\mathbb R}\|\widehat F(\eta-i\omega)\|^2\,d\omega,
\tag{22}
$$

and in particular

$$
\|e^{-\eta t}x(t)\|_{L^2_t}
\le C_0\|e^{-\eta t}F(t)\|_{L^2_t}
\qquad (\eta_N\le\eta\le1).
\tag{23}
$$

This extends the preceding compact-frequency gain to the whole frequency axis at the same damping scale. In the exact impurity error identity, the remaining correlated full Liouvillian resolvent still contributes its possible $\eta^{-1}$ amplification. Thus (21)–(23) do not extend the finite-$N$ CAR comparison to longer times, establish the positive full/bath spectral-overlap bound, or control the exact eigenstate maximum. Those require additional operator information.
