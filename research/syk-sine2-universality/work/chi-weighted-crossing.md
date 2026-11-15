# Signed-chi weights at spectral crossings

Research date: 2026-11-15. Status: the local crossing theorem, exact conditional boundary formula, and actual quartic constructions below are derived, pending independent review. They do not prove an integrable bound after averaging the full remainder law.

## Conditional pencil and weight

The common-triple orbit reduction in [symmetry density reduction](symmetry-density-reduction.md) gives the exact signed-chi pencil

\[
H_B(t)=B+tP,\qquad
P=Q_{\{1,2,3,4\}},\qquad
t\sim h_{r,\sigma},\qquad r=N-3,\quad \sigma=M^{-1/2},
\]

where \(B\) contains every quartic except those containing the fixed triple \(\{1,2,3\}\). Its coefficient law remains independent of \(t\). The signed-chi density is

\[
h_{r,\sigma}(t)
=c_{r,\sigma}|t|^{r-1}e^{-t^2/(2\sigma^2)},
\qquad
c_{r,\sigma}
=\frac1{2^{r/2}\sigma^r\Gamma(r/2)}.
\tag{1}
\]

For fixed \(B\), put

\[
C_\eta(B)
=\frac1{\pi D}\int_{\mathbb R}
h_{r,\sigma}(t)
\operatorname{Tr}\frac{\eta}{H_B(t)^2+\eta^2I}\,dt.
\tag{2}
\]

The distinction between a zero crossing at \(t=0\) and one at \(t\ne0\) is decisive.

## Precise local crossing theorem

Let an analytic Rellich eigenvalue branch vanish at zero with

\[
\lambda(t)=a t^k+O(t^{k+1}),\qquad a\ne0.
\]

Define its local contribution without the factor \(D^{-1}\) by

\[
I_\eta=\frac1\pi\int_{-\delta}^{\delta}
h_{r,\sigma}(t)
\frac{\eta}{\lambda(t)^2+\eta^2}\,dt.
\]

If \(0<r<2k\), then

\[
I_\eta\sim
\frac{c_{r,\sigma}}{k}
|a|^{-r/k}
\csc\left(\frac{\pi r}{2k}\right)
\eta^{r/k-1}.
\tag{3}
\]

In particular:

* \(k>r\) gives divergence.
* \(k=r\) gives the finite nonzero limit \(c_{r,\sigma}/(k|a|)\).
* \(k<r<2k\) gives a vanishing contribution.

At the remaining exponents,

\[
I_\eta\sim
\frac{2c_{r,\sigma}}{\pi k a^2}
\,\eta\log(1/\eta)
\quad (r=2k),
\tag{4}
\]

whereas for \(r>2k\),

\[
\frac{I_\eta}{\eta}\longrightarrow
\frac1\pi\int_{-\delta}^{\delta}
\frac{h_{r,\sigma}(t)}{\lambda(t)^2}\,dt<\infty.
\tag{5}
\]

To prove (3), substitute \(t=(\eta/|a|)^{1/k}u\). The limiting integral is

\[
\int_0^\infty\frac{u^{r-1}}{1+u^{2k}}\,du
=
\frac{\pi}{2k}\csc\left(\frac{\pi r}{2k}\right).
\]

Analytic units are bounded above and below after shrinking \(\delta\), which supplies domination. At \(r=2k\) the same integral has a logarithmic upper-end divergence, giving (4). For \(r>2k\), ordinary dominated convergence gives (5).

At a nonzero crossing \(t_0\), write
\(\lambda(t)=a(t-t_0)^k+O((t-t_0)^{k+1})\). The weight is now strictly positive, and

\[
I_\eta(t_0)\sim
\frac{h_{r,\sigma}(t_0)}{k}
|a|^{-1/k}
\csc\left(\frac{\pi}{2k}\right)
\eta^{1/k-1}.
\tag{6}
\]

Thus every order \(k>1\) at a nonzero crossing still produces conditional divergence. The high-dimensional chi weight only suppresses crossings at its own zero.

## Multiple eigenvalues and Jordan indices

These statements apply branch by branch at a multiple zero. A one-parameter analytic Hermitian pencil admits local analytic Rellich eigenvalues and eigenvectors. No branch can vanish identically: \(\det(B+tP)\) is a polynomial of degree \(D\) with nonzero leading coefficient \(\det P\).

More precisely, put

\[
A=PB.
\]

The multiset of positive contact orders of the Rellich branches at \(t=t_0\) is exactly the multiset of Jordan block sizes of \(A\) at the eigenvalue \(-t_0\).

Indeed, \(H_B(t)=P(tI+A)\). Multiplication by \(P\) preserves the analytic invariant factors. Analytic diagonalization of the Hermitian pencil identifies these factors with the orders of its vanishing eigenvalues. For \(tI+A\), the positive invariant-factor orders are the Jordan block sizes at \(-t_0\).

It follows that the fixed-\(B\) limit in (2) is finite exactly when

\[
\begin{cases}
\text{every nonzero real eigenvalue of }PB\text{ is semisimple},\\
\text{every zero Jordan block of }PB\text{ has size at most }r.
\end{cases}
\tag{7}
\]

This includes multiple semisimple roots and the boundary case of a zero Jordan block of size exactly \(r\).

## Exact finite conditional boundary value

Let \(\Pi_\lambda\) be the algebraic spectral projector of \(A=PB\), including the generalized zero eigenspace when necessary. Under (7),

\[
\begin{aligned}
\lim_{\eta\downarrow0}C_\eta(B)
=\frac1D\Bigg[
&\sum_{\lambda\in\operatorname{spec}(A)\cap(\mathbb R\setminus\{0\})}
h_{r,\sigma}(-\lambda)\|\Pi_\lambda\|_*\\
&+\frac{c_{r,\sigma}}{r}
\left\|A^{r-1}\Pi_0\right\|_*
\Bigg].
\end{aligned}
\tag{8}
\]

The zero term is interpreted as zero when \(A\) is invertible. It also vanishes when every zero Jordan block has size strictly less than \(r\).

For a nonzero semisimple real eigenvalue, choose an orthonormal right eigenbasis \(E\). A corresponding orthonormal left basis is \(PE\), because \(A=PB\) is \(P\)-self-adjoint. The crossing slopes are the eigenvalues of \(E^*PE\), and the sum of their reciprocal absolute values is \(\|\Pi_\lambda\|_*\), exactly as in [scalar-shift density](scalar-shift-density.md).

For the zero term, the coefficient of \(t^{-r}\) in \(H_B(t)^{-1}\) is

\[
(-1)^{r-1}A^{r-1}\Pi_0P.
\]

Analytic diagonalization identifies its nonzero eigenvalues with \(a_j^{-1}\) for the contact-order-\(r\) branches. Its nuclear norm is therefore \(\sum_{k_j=r}|a_j|^{-1}\); right multiplication by \(P\) does not change that norm. Formula (3) at \(k=r\) gives the second line of (8).

## An explicit local domination cost

The contact-order test has a quantitative version. Suppose on \(|t|\le\delta\),

\[
|\lambda(t)|\ge a|t|^k,\qquad
h(t)\le w|t|^{r-1},\qquad r\ge k.
\]

The local pushed-forward mass obeys, for every \(s>0\),

\[
\int_{-\delta}^{\delta}
\mathbf1_{\{|\lambda(t)|\le s\}}h(t)\,dt
\le
\frac{2w}{ra}\delta^{r-k}s.
\]

Integrating the Poisson kernel against this linear mass bound gives

\[
\sup_{\eta>0}
\frac1\pi\int_{-\delta}^{\delta}
h(t)\frac{\eta}{\lambda(t)^2+\eta^2}\,dt
\le
\frac{w}{ra}\delta^{r-k}.
\tag{9}
\]

At a nonzero simple crossing the corresponding estimate is \(w/a\). Away from crossing neighborhoods, a spectral gap \(g_B>0\) bounds the remaining normalized Poisson contribution by \(1/(2\pi g_B)\).

Thus fixed-\(B\) finiteness gives a concrete domination cost built from inverse leading coefficients, chosen crossing radii, local weight bounds, and the remaining gap. Integrability of such a cost under the actual remainder law would justify averaging (8). Finiteness at almost every fixed \(B\) alone does not supply that integrability.

## Actual quartic nilpotency of growing order

There are actual allowed remainders whose zero Jordan indices grow linearly with \(N\). They also provide an exact example of the chi weight regularizing severe multiple crossings.

Choose one outside index \(c\), and \(\ell\) pairwise disjoint outside triples
\((a_i,b_i,d_i)\), all disjoint from \(c\). This is possible when

\[
3\ell+5\le N.
\]

Define

\[
Q_{1i}=Q_{\{1,2,a_i,b_i\}},
\qquad
Q_{2i}=Q_{\{1,c,a_i,d_i\}},
\]

and

\[
B_\ell=\alpha\sum_{i=1}^{\ell}(Q_{1i}+Q_{2i}),
\qquad \alpha>0.
\tag{10}
\]

Every term omits the fixed triple \(\{1,2,3\}\), so (10) belongs to the actual remainder space of the orbit reduction.

Set

\[
S_i=PQ_{1i},\qquad K_i=PQ_{2i},\qquad N_i=S_i+K_i.
\]

Support intersections give:

\[
S_i^2=I,\quad K_i^2=-I,\quad S_iK_i=-K_iS_i,
\]

and, for distinct \(i,j\), all of \(S_i,K_i\) commute with all of \(S_j,K_j\). Therefore

\[
N_i^2=0,\qquad [N_i,N_j]=0,
\qquad PB_\ell=\alpha\sum_iN_i.
\]

The nilpotency index is exactly \(\ell+1\). To see that the \(\ell\)-th power is nonzero, put \(L_i=S_iK_i\). These are independent commuting Hermitian involutions, with supports
\(\{2,b_i,c,d_i\}\). No nonempty product is identity or total parity. Hence their simultaneous \(+1\) eigenspace is nonzero, and

\[
\prod_iN_i
=\left(\prod_iS_i\right)\prod_i(I+L_i)\ne0.
\]

Thus \((\sum_iN_i)^\ell=\ell!\prod_iN_i\ne0\), whereas the next power vanishes.

In the algebra of these \(\ell\) independent two-level factors, each \(N_i\) is a raising or lowering matrix of norm two. Exact normalized Hilbert–Schmidt orthogonality gives

\[
\tau\bigl[(PB_\ell)^{j*}(PB_\ell)^k\bigr]=0
\quad (j\ne k),
\]

and

\[
\tau\bigl|(PB_\ell)^j\bigr|^2
=(j!)^2\binom\ell j(2\alpha^2)^j.
\]

Consequently the finite inverse series yields the exact identity

\[
\tau(B_\ell+tP)^{-2}
=
\sum_{j=0}^{\ell}
(j!)^2\binom\ell j(2\alpha^2)^j
|t|^{-2j-2},
\qquad t\ne0.
\tag{11}
\]

For the actual chi exponent \(r=N-3\), the support condition gives
\(r\ge3\ell+2>2\ell+2\) when \(\ell\ge1\). Every negative moment in (11) is integrable. Explicitly,

\[
\mathbb E_t\tau(B_\ell+tP)^{-2}
=
\frac1{2\sigma^2}
\sum_{j=0}^{\ell}
(j!)^2\binom\ell j
\left(\frac{\alpha^2}{\sigma^2}\right)^j
\frac{\Gamma((r-2j-2)/2)}{\Gamma(r/2)}.
\tag{12}
\]

Dominated convergence now proves the quantitative asymptotic

\[
C_\eta(B_\ell)
\sim
\frac{\eta}{\pi}
\mathbb E_t\tau(B_\ell+tP)^{-2}.
\tag{13}
\]

In particular the conditional central boundary value is zero, despite Jordan indices as large as \(\lfloor(N-5)/3\rfloor+1\). Taking \(\alpha=\sigma=M^{-1/2}\) makes every nonzero original remainder coupling in (10) equal to one before normalization.

## An actual nonzero-crossing obstruction

The same construction also shows why the chi reduction cannot be followed by a bound valid for every fixed allowed remainder.

Reserve two more outside indices \(e,f\), so \(3\ell+7\le N\), and put

\[
Q_0=Q_{\{1,2,e,f\}},
\qquad
T=PQ_0,
\qquad
B_{\ell,\beta}=B_\ell+\beta Q_0,
\qquad \beta\ne0.
\tag{14}
\]

The Hermitian involution \(T\) commutes with every \(S_i,K_i\). Its two eigenspaces both contain the full \(\ell\)-factor nilpotent algebra, since its fresh indices make it independent of the \(L_i\). Hence

\[
PB_{\ell,\beta}
=
\beta T+\alpha\sum_iN_i
\]

has real eigenvalues \(+\beta\) and \(-\beta\), with Jordan blocks of size \(\ell+1\) at each. Both corresponding scalar crossings \(t=\mp\beta\) have strictly positive chi weight.

For \(\ell\ge1\), equation (6) therefore gives a divergent conditional Poisson average, with a contribution of order

\[
\eta^{1/(\ell+1)-1}.
\tag{15}
\]

This obstruction already fits the target \(N=10\) with \(\ell=1\). Every term in (14) is still an actual quartic in the common-triple complement. The example is not an arbitrary deterministic matrix outside the allowed coefficient space.

It does not refute full SYK or the exact orbit reduction. These specially tuned remainders have Gaussian probability zero. It does rule out a chi-weighted estimate uniform over all fixed allowed remainders.

## Releasing the actual independent coefficients repairs this family

For the same supports, replace the tuned equal coefficients by their actual independent Gaussian coordinates:

\[
B(a,b,\beta)=\beta Q_0+
\sum_{i=1}^{\ell}(a_iQ_{1i}+b_iQ_{2i}),
\qquad
a_i,b_i\sim N(0,\sigma^2)\ \text{independently}.
\tag{16}
\]

Then

\[
PB=\beta T+\sum_i(a_iS_i+b_iK_i).
\]

The different two-generator algebras commute, and \(T\) commutes with all of them. On each factor, put \(u_i=a_i+b_i\), \(v_i=a_i-b_i\). A fixed unitary identification turns the factor into

\[
\begin{pmatrix}0&u_i\\v_i&0\end{pmatrix},
\]

whose diagonalizing condition number is at most

\[
k_i=
\left(
\frac{\max(|u_i|,|v_i|)}
{\min(|u_i|,|v_i|)}
\right)^{1/2}.
\]

Tensoring the diagonalizers and diagonalizing the commuting \(T\) gives

\[
\kappa_*(PB)\le\prod_i k_i,
\]

independently of the real value of \(\beta\). This remains valid at coincidences between sums of distinct local eigenvalues.

The variables \(u_i,v_i\) are independent equal-variance Gaussians. The calculation in [angular condition number](condition-number-angular.md) gives

\[
\mathbb E\kappa_*(PB)^p
\le
\left[2\sec\left(\frac{\pi p}{4}\right)\right]^\ell,
\qquad 0<p<2.
\tag{17}
\]

Because \(P\) is unitary, the singular values of \(H_B(t)\) equal those of \(tI+PB\). The all-regulator scalar-shift proof applies to any bounded scalar density, including \(h_{r,\sigma}\). Consequently

\[
\sup_{\eta>0}
\mathbb E_{a,b} C_\eta(B(a,b,\beta))
\le
\|h_{r,\sigma}\|_\infty(2\sqrt2)^\ell,
\tag{18}
\]

uniformly in \(\beta\). It therefore also holds after averaging an independent Gaussian coefficient \(\beta\). Moreover, (17) with \(1<p<2\) supplies uniform integrability of the conditional averages. For \(r>1\), the density constant is explicit:

\[
\|h_{r,\sigma}\|_\infty
=
\frac{(r-1)^{(r-1)/2}e^{-(r-1)/2}}
{2^{r/2}\sigma\Gamma(r/2)}.
\]

This is a quantitative joint repair of the nonzero Jordan singularity in (14), using the independent coefficients that the actual quartic model assigns to those exact supports. It does not merely postulate an extra scalar randomization.

All other remainder coefficients are held at zero in (16). Thus (18) controls this actual coefficient subfamily but supplies no arbitrary-remainder stability theorem. Its exponentially growing displayed constant also does not provide a uniform microscopic estimate for full SYK.

## Remaining issue

The chi weight genuinely controls high-order crossings at its origin, including the explicit growing-order family (10). It does not control nonzero defective crossings, and the actual complement contains such crossings. Releasing the independent reverse coefficients repairs the constructed family, with the explicit uniform bound (18).

The next required estimate is therefore joint: it must quantify how inverse leading coefficients and crossing neighborhoods behave under the full Gaussian remainder law. Neither the threshold \(k\le r\) at zero nor almost-sure generic diagonalizability closes that averaging problem. No all-\(N\) upper bound on zero Jordan index, no integrable remainder cost, and no full central-density theorem is claimed here.
