# Exponential transfer for the correlated complement

Status: the actual Stinespring complementary current has coherent exponential energy-transfer tails, uniformly for every spectral restriction of the original source Hamiltonian. This strengthens the earlier fixed-moment estimate. It also shows that, at polynomial damping resolution, sufficiently large constant multiples of $\log L$ already make the maximal localized damping coefficient asymptotically trivial. Smaller logarithmic widths are not excluded. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The proof uses the established [all-order commutator estimate](channel-exponential-tail.md) and preserves the correlation of the complement with its coupling.

## Uniform analytic intertwiner

Let $\Phi=\Sigma_3^r$, $r=1,2$, with deterministic full Stinespring isometry $V_{\rm f}$ and ambient lift $B=I\otimes K$, where $K=\sqrt L G$. Fix any spectral projection $Q_0$ of the source $K$, including the full space or an energy window. Regard $V=V_{\rm f}|_{\operatorname{Ran}Q_0}$ as an isometry, and define

$$
A=V^\dagger BV=\lambda_4^rK|_{\operatorname{Ran}Q_0},
\quad \Pi=VV^\dagger,\quad Q=I-\Pi,
\quad W=QBV,\quad D_{\rm c}=QBQ|_{\operatorname{Ran}Q}.
$$

On the supplied Jacobian event, there are fixed $s_0,C>0$ such that

$$
U(s)=e^{sB}Ve^{-sA},\qquad
\sup_{|s|\le s_0}\bigl(\|U(s)\|+\|U'(s)\|\bigr)\le C.
\tag{1}
$$

The constants are uniform in $L$ and in the choice of $Q_0$, even when that projection depends on the disorder.

To see this, the all-order cubic commutator column estimate sums to a fixed-radius analytic bound for $e^{sB}V_{\rm f}e^{-sK}$. For $r=2$, use the exact convex decomposition into degree $0,2,4,6$ channels and the corresponding bounds. Differentiating the absolutely convergent series preserves a uniform bound on a smaller radius. Replacing the right generator $K$ by $\lambda_4^rK$ multiplies by the commuting exponential $e^{s(1-\lambda_4^r)K}$. Its exponent has uniformly bounded norm because $\|K\|=O(L)$ and $1-\lambda_4^r=O(L^{-1})$. Restriction by $Q_0$ does not increase these norms. Finally $U'(s)=e^{sB}We^{-sA}$ since $BV-VA=W$.

## Removing the off-diagonal coupling

Define the ambient block-diagonal operator

$$
B_0=\Pi B\Pi+QBQ,\qquad
Z=B-B_0=VW^\dagger+WV^\dagger.
$$

The analytic interaction has the exact expression

$$
e^{sB}Ze^{-sB}
=U(s)U'(-s)^\dagger+U'(s)U(-s)^\dagger.
\tag{2}
$$

It is uniformly bounded for $|s|\le s_0$ by (1). The comparison operator $R(s)=e^{sB_0}e^{-sB}$ satisfies

$$
R'(s)=-R(s)e^{sB}Ze^{-sB},\qquad R(0)=I.
$$

Its integral equation and Gronwall's inequality therefore give $\|R(s)\|\le e^{C|s|}$ on this fixed interval. Since $B_0$ restricts to $D_{\rm c}$ on $\operatorname{Ran}Q$,

$$
\boxed{\quad
\sup_{|s|\le s_0}
\|e^{sD_{\rm c}}We^{-sA}\|
=\sup_{|s|\le s_0}\|Q R(s)U'(s)\|
\le C.
\quad}
\tag{3}
$$

This is a bound for the correlated complementary operator itself. No independent-bath replacement appears.

## Coherent complementary tail

Let $P_{b,h}=\mathbf1_{[b-h,b+h]}(A)$. Taking $s$ of either sign in (3), multiplying by $e^{s(A-b)}P_{b,h}$, and squaring yields, for fixed $0<t\le2s_0$,

$$
P_{b,h}W^\dagger e^{t|D_{\rm c}-b|}WP_{b,h}
\le C e^{th}P_{b,h}.
\tag{4}
$$

Consequently

$$
\boxed{\quad
P_{b,h}W^\dagger\mathbf1_{\{|D_{\rm c}-b|\ge R\}}WP_{b,h}
\le C e^{-t(R-h)}P_{b,h}.
\quad}
\tag{5}
$$

The bounds include coherent source vectors. They apply equally to the full complement and to the newly recompressed source-window complement in [poisson-source-localization.md](poisson-source-localization.md).

For a unit source eigenvector $Av=(a+b)v$, $b\ge1$, the same near/far split used in the earlier fixed-moment proof gives

$$
\begin{aligned}
\|(D_{\rm c}-a-i\eta)^{-1}Wv\|^2
&\le Cb^{-2}+C\eta^{-2}e^{-cb},\\
\|S(a+i\eta)v\|+\|S(a+i\eta)^\dagger v\|
&\le Cb^{-1}+C\eta^{-1}e^{-cb/2},\\
\langle v,(\eta I+\operatorname{Im}S)v\rangle
&\le\eta\bigl(1+Cb^{-2}+C\eta^{-2}e^{-cb}\bigr).
\end{aligned}
\tag{6}
$$

The constants are fixed. Once $b\ge C_0\log(2/\eta)$ for a sufficiently large $C_0$, the exponential terms are bounded by the displayed inverse powers of $b$.

## Logarithmic width restriction

Consider the actual real pencil $T=A-a-\operatorname{Re}S(a+i\eta)$ and damping $\mathcal D=\eta I+\operatorname{Im}S(a+i\eta)$. Let $P_w=\mathbf1_{[-w,w]}(T)$ and $g_*=\|P_w\mathcal D^{-1}P_w\|^{-1}$.

Fix $\beta>0$ and take $\eta=L^{-\beta}$. For the full construction, or any fixed broad central source restriction, there is a constant $C_\beta$ such that, with probability tending to one, uniformly for bounded original-energy centers $|a|\le E_*\sqrt L$ and all

$$
w\ge C_\beta\log L,
$$

one has

$$
\boxed{\quad
1\le\frac{g_*(a,L^{-\beta},w)}{L^{-\beta}}
\le1+\frac{C_\beta}{(\log L)^2}.
\quad}
\tag{7}
$$

Choose a source eigenvalue with $A$-energy $a+b$ and
$b\in[\tfrac14C_\beta\log L,\tfrac12C_\beta\log L]$.
Take $C_\beta$ sufficiently large that (6) gives
$\|(T-b)v\|=O((\log L)^{-1})$ and
$\langle v,\mathcal Dv\rangle\le\eta[1+O((\log L)^{-2})]$.
Since $w-b\ge C_\beta\log L/2$, the spectral projection estimate gives
$\langle v,P_wv\rangle\ge1-O((\log L)^{-4})$.
Testing $\mathcal D\ge gP_w$ on $v$ proves the upper bound in (7); the lower bound is always $\mathcal D\ge\eta I$.

### Locating the logarithmically detuned eigenvalue

The supplied [Benigni–Cipolloni local law](../input/arxiv-2608.03771v3/source/main.tex), theorem labeled theo:locallaw, is sufficient to locate that eigenvalue without the logarithmic loss of a sharp-counting formula. Uniformly on a fixed compact center range and at all imaginary resolutions above $(\log L)^\epsilon/\sqrt L$, it bounds the normalized Stieltjes imaginary part above by a fixed constant and below by a positive constant when the resolution tends to zero.

For completeness, let $\ell\asymp(\log L)/\sqrt L$ be the desired original-energy interval radius and use smoothing $h=\ell/B$ for a sufficiently large fixed $B$. The local law is applicable, for example with $\epsilon=1/2$. Its upper bound gives $\mu_G([E-u,E+u])\le Cu$ for every $u\ge h$ up to a fixed scale, and the trivial total-mass bound handles larger $u$. A dyadic decomposition outside $[E-\ell,E+\ell]$ therefore bounds that region's contribution to $\operatorname{Im}m_G(E+ih)$ by

$$
C\sum_{j\ge0}\frac{h}{(2^j\ell)^2}(2^{j+1}\ell)
\le C h/\ell.
$$

Choosing $B$ sufficiently large makes this less than half the local law's positive lower bound. The inside contribution is at most $\mu_G([E-\ell,E+\ell])/h$, forcing positive mass in the interval. This argument is uniform in the center and both parity sectors. The interval lies inside every fixed broad source band with a positive central margin.

## Consequence for a refined localization argument

The improved [positive source-localization estimate](poisson-source-localization.md) permits polynomial error with a logarithmic original-energy source window. Formula (7) does not invalidate every such choice: its threshold constant depends on the damping exponent $\beta$, and narrower logarithmic windows remain open.

There is also a direct restriction on the recompressed uniform hypothesis. For the new complement built from $Q_{a,w}=\mathbf1_{|K-a|\le w}$, if $w\ge C_\beta\log L$ and $\eta=L^{-\beta}$, the same detuned source vector belongs to $Q_{a,w}$. The bound (6), now uniform in that choice of source restriction, gives

$$
\boxed{\quad
\operatorname{Im}S_{Q_{a,w}}(a+i\eta)\ge gQ_{a,w}
\quad\Longrightarrow\quad
g\le\frac{C_\beta\eta}{(\log L)^2}.
\quad}
\tag{8}
$$

The $O(L^{-1/2})$ central shift between $K$ and $A=\lambda_4^rK$ does not affect the inclusion or separation. Thus an excessively wide original-energy window also defeats the uniform recompressed damping hypothesis. This is not an automatic transfer of the real-pencil obstruction: it uses the new complementary tail bound for the actual recompressed system.

It does show that expanding the real-pencil window arbitrarily far within the logarithmic regime again includes almost undamped detuned directions. A quantitative damping argument must coordinate the source window, real-pencil window, and resolution. The complementary exponential estimate (5) supplies that constraint while retaining the actual shared quartic disorder.
