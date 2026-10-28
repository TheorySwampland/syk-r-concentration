# The first gamma candidate is an ordinary Koszul boundary

Date: 2026-10-28. Status: the low-weight vanishing theorem and its application to the actual first-block candidate are proved; independent review pending. The restricted coefficient placement and gamma nonvanishing remain unresolved.

The new ordinary Bessel termination theorem does not act directly on the stable operator \(T_n\). For the first missing block there is, however, an exact low-weight route to an ordinary boundary before imposing all conormal lifts. This note records that implication and the remaining restriction.

## Finite jet weight and the ordinary module

Let \(n\ge2\), and put

\[
R_n=\mathbb C[a_0,\ldots,a_n],\qquad
b_r=\sum_{i+j=r}a_i a_j,\qquad
A_n=R_n/(b_0,\ldots,b_n).
\]

Give \(a_i\) polynomial degree one and jet weight \(i\). In the ordinary Koszul complex \(K_n\), give \(e_r\) internal degree two and jet weight \(r\). Thus the differential \(d e_r=b_r\) preserves both internal degree and jet weight.

The accepted [ordinary current presentation](koszul-current-presentation.md) gives

\[
H_1(K_n)=\sum_{j=1}^{n}A_n[\mu_j],
\qquad
\mu_j=\sum_{r=0}^{j}(3r-2j)a_{j-r}e_r.
\tag{1}
\]

Each \(\mu_j\) has internal degree three and jet weight \(j\). Its full relation module is retained by the cited presentation; only its generation statement is needed here.

Consider the infinite coefficient quotient

\[
A_\infty=
\mathbb C[a_0,a_1,\ldots]\big/
\left(\sum_{i+j=r}a_i a_j:r\ge0\right).
\]

For every jet weight \(w\le n\), its corresponding coefficient-degree pieces agree with those of \(A_n\). All variables and generators occurring at that weight have indices at most \(n\), and a generator of greater weight cannot contribute to that homogeneous component.

The precise primary input is [Bai–Gorsky–Kivinen, Proposition 7.1](https://arxiv.org/pdf/1805.01593), with their grading \(\deg a_i=(i,1)\):

\[
\operatorname{Hilb}A_\infty(q,t)
=
\sum_{m\ge0}
\frac{q^{m(m-1)}t^m}{(1-q)(1-q^2)\cdots(1-q^m)}.
\tag{2}
\]

Consequently its coefficient-degree-\(m\) part has no jet weight below \(m(m-1)\). The equality with the finite quotient is used only in the justified range \(w\le n\); no infinite homology theorem is specialized to a finite complex.

## Low-weight vanishing

Let \(D\ge3\), put \(m=D-3\), and suppose

\[
0\le W\le n+1,\qquad
W<1+m(m-1).
\tag{3}
\]

Then

\[
\boxed{H_1(K_n)_{D,W}=0.}
\tag{4}
\]

Indeed, (1) expresses this bidegree as a quotient of the sum of coefficient spaces

\[
(A_n)_{m,W-j}\,[\mu_j],\qquad 1\le j\le n.
\]

If \(W-j<0\), the space is zero by grading. Otherwise \(W-j\le W-1\le n\), so it is the corresponding piece of \(A_\infty\). Condition (3) gives \(W-j<m(m-1)\), and (2) makes that space zero as well. Every summand is therefore zero before the remaining module relations are imposed. This proves (4).

In particular, for every \(n\ge4\),

\[
\boxed{
H_1(K_n)_{\,n+2,\ n+1}=0,
}
\tag{5}
\]

because the coefficient degree in (1) is \(m=n-1\) and
\((n-1)(n-2)>n\).

## Application to the actual gamma candidate

Set \(p=n+1\). A hypothetical zero of the actual gamma scalar produces a nonzero symmetric \(p\)-root polynomial of total root degree \(p\), separate degree at most \(n\), and killed by the literal rectangle operator \(\Psi_p\). Let its homogeneous coefficient lift be

\[
Q(g_0,\ldots,g_{n+1}),
\qquad \deg_{\rm coeff}Q=n,\qquad
\operatorname{wt}(Q)=n+1.
\]

Use the actual incidence and row coefficients from [rectangle-conormal-closure.md](rectangle-conormal-closure.md):

\[
Q((t-x)F(t))=\sum_{r=0}^{n}f_r(F)x^r,
\qquad
c_r=\frac{(-1)^rf_r}{\binom{2n}{r}},
\qquad
z_Q=\sum_{r=0}^{n}c_r e_r.
\tag{6}
\]

The row equation is exactly \(\sum_{r=0}^{n}b_rc_r=0\). Under
\(\operatorname{wt}a_i=i\) and \(\operatorname{wt}x=1\), one has
\(\operatorname{wt}f_r=n+1-r\). Therefore

\[
\deg_{\rm int}z_Q=n+2,\qquad
\operatorname{wt}z_Q=n+1.
\]

Applying (5) proves the actual conditional consequence

\[
\boxed{
n\ge4,\ \Psi_pQ=0
\quad\Longrightarrow\quad
z_Q\in\operatorname{im}(d:K_{n,2}\to K_{n,1}).
}
\tag{7}
\]

This requires neither all-\(\Theta\) vanishing nor a prior origin-support assertion. It is a statement about the original row candidate, with its coefficients and gradings fixed.

A primitive can be chosen bihomogeneous. Equivalently, there are skew coefficients \(k_{rs}=-k_{sr}\) satisfying

\[
\boxed{
c_r=\sum_{s=0}^{n}b_s k_{rs},\qquad
\deg k_{rs}=n-2,\qquad
\operatorname{wt}k_{rs}=n+1-r-s.
}
\tag{8}
\]

In particular \(k_{rs}=0\) if \(r+s>n+1\). The same grading gives the elementary divisibility constraint

\[
\boxed{a_0^{\max(0,r+s-3)}\mid k_{rs}.}
\tag{9}
\]

For a monomial of coefficient degree \(n-2\) and weight \(n+1-r-s\), at most \(n+1-r-s\) factors can have positive index; all other factors are \(a_0\). This proves (9) without a choice of numerical configuration.

## Why this does not yet close gamma

The ordinary boundary in (8) is not the restricted primitive required by the conormal problem. That requirement is, for every \(h\in(R_n)_n\),

\[
hc_r=\sum_s b_s k_{h,rs},
\qquad
k_{h,rs}\in A_{n-1}^{\rm sq}
=\alpha_{n-1}(S_{n-1})\subset (R_n)_{2n-2}.
\tag{10}
\]

Multiplying (8) by \(h\) gives an ordinary primitive \(hk_{rs}\), but does not put it in the square-image subspace in (10). Other primitives may differ by ordinary two-cycle repairs; their simultaneous normalization remains an extra condition.

Likewise, the row equation only places each \(\Theta_h\) in the first square-equation space. Minimal square equations already occur at the relevant first root weight, so degree counting does not imply \(\Theta_h=0\). The rectangle branch retains that implication as open even at this weight.

Thus (7) advances the exact first candidate to ordinary boundaries, but it does not remove the restricted normalization or all-normal-response obligation. The new [Bessel termination theorem](koszul-bessel-termination.md) concerns ordinary homology and its torsion; it is not being asserted to preserve the smaller square-image coefficient space or to act on \(T_n\).

No value or sign of \(\gamma_n\), first-uncovered-block isomorphism, full multiplier rank, or RC statement follows here. No finite physical instance, numerical rank, result-record edit, or repository commit is used.
