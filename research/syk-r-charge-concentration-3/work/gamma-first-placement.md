# The first gamma placement scalar

Date: 2026-10-28. Status: under the hypothetical first-block condition $\gamma_n=0$, the normalized ordinary primitive has a nonzero, primitive-independent first placement defect. Its actual conormal lift for $h=a_0^n$ is computed explicitly. This excludes that candidate from the all-multiplier kernel. It does not infer $\gamma_n\ne0$ from the row equation alone.

The unit [entry](../ENTRY.md) was reread in full. The exact gamma source and elementary-coordinate convention were coordinated with the Gaudin branch. The ordinary boundary theorem is reused from [gaudin-gamma-koszul-boundary.md](gaudin-gamma-koszul-boundary.md); the actual square-image functional is reused from [square-image-first-weight.md](square-image-first-weight.md). No finite parameter enumeration or numerical rank calculation is used.

## The actual conditional source

Fix $n\ge4$ and put $p=n+1$. In the stable symmetric-function ring, use the actual operator and its normalized inverse vector

$$
T_n=\sum_{r=0}^{n}\binom{2n}{r}^{-1}M_{e_r[2X]}h_r^\perp,
\qquad F_n=T_n^{-1}e_p,
\qquad\gamma_n=F_n[1].
\tag{1}
$$

Assume $\gamma_n=0$ for the remainder of the source calculation. The Gaudin construction then gives the actual homogeneous coefficient polynomial

$$
Q(g_0,\ldots,g_p)
=g_0^nF_n\left(e_j=(-1)^j g_j/g_0\right),
\tag{2}
$$

of coefficient degree n and jet weight p. The admissible width under this hypothesis makes (2) a polynomial. It is normalized by $T_nF_n=e_p$, rather than by an unspecified nonzero scalar.

Set $G_j(a,x)=a_j-xa_{j-1}$, with $a_{-1}=a_{n+1}=0$, and define

$$
Q(G(a,x))=\sum_{r=0}^n f_r(a)x^r,
\qquad
c_r=\frac{(-1)^rf_r}{\binom{2n}{r}},
\qquad z_Q=\sum_{r=0}^n c_re_r.
\tag{3}
$$

The literal row condition is $dz_Q=\sum b_rc_r=0$. The ordinary boundary theorem gives a bihomogeneous primitive

$$
p_Q=\sum_{r<s}p_{rs}e_r\wedge e_s,
\qquad dp_Q=z_Q,
\tag{4}
$$

with

$$
\deg p_{rs}=n-2,
\qquad\operatorname{wt}p_{rs}=n+1-r-s.
\tag{5}
$$

The convention throughout is $d(e_r\wedge e_s)=b_re_s-b_se_r$. In the skew-matrix convention $c_r=\sum_s b_sk_{rs}$, one has $p_{rs}=-k_{rs}$ for $r<s$.

## All multiplier weights remain present

Let

$$
A_{n-1}=\alpha_{n-1}\bigl(\mathbb C[B_0,\ldots,B_{2n}]_{n-1}\bigr),
\qquad\alpha(B_r)=b_r,
$$

and let $Z_{2,2n-2}$ denote the full ordinary second-cycle space in coefficient degree $2n-2$. The complete primitive-placement condition is still

$$
hp_Q\in A_{n-1}\otimes\Lambda^2E_0+Z_{2,2n-2}
\qquad\text{for every }h\in R_n.
\tag{6}
$$

Decompose $R_n=\bigoplus_{w=0}^{n^2}R_{n,w}$ by jet weight. For $h\in R_{n,w}$, the primitive has total weight $p+w$, and its $(r,s)$ coefficient has weight

$$
w+n+1-r-s.
\tag{7}
$$

All these weights and all ordinary second-cycle repairs are retained in (6). The calculation below uses one actual member of that family, $h=a_0^n\in R_{n,0}$. A nonzero obstruction for that member is sufficient to refute the all-h condition. No vanishing or completeness statement is made for the other weight components. Because the maps and quotients are jet graded, other multiplier weights cannot cancel this weight-zero contribution.

## The first square-image defect

Put

$$
s_i=\binom{1/2}{i}\quad(0\le i\le n),
\qquad s=(s_0,\ldots,s_n).
$$

The formal identity $(1+z)^{1/2}$ gives

$$
b_0(s)=b_1(s)=1,
\qquad b_r(s)=0\quad(2\le r\le n).
\tag{8}
$$

The square-image theorem in [square-image-first-weight.md](square-image-first-weight.md) proves that $A_{n-1}$ contains every coefficient of degree $2n-2$ and jet weight at most $n-1$. At weight n its quotient is one-dimensional, with normalized functional

$$
\boxed{\lambda_n(f)=2^nf(s),}
\tag{9}
$$

normalized by $\lambda_n(a_0^{n-2}a_1^n)=1$.

For $h=a_0^n$, equation (7) shows that only the pair $(0,1)$ can meet this first defect: its coefficient has weight n. Every other pair has coefficient weight at most $n-1$, and hence already belongs to $A_{n-1}$.

Ordinary second-cycle ambiguity cannot change the scalar at this pair. Let $\kappa$ be any ordinary second cycle of coefficient degree $2n-2$ and total jet weight p. Evaluate the $e_0$ component of $d\kappa=0$ at s. By (8), it is $-\kappa_{01}(s)=0$. Thus

$$
\boxed{\lambda_n(\kappa_{01})=0.}
\tag{10}
$$

An arbitrary, possibly nonhomogeneous second-cycle correction has a homogeneous weight-p component, and only that component can affect this scalar. Equation (10) therefore retains every ordinary second-cycle correction, not a selected primitive gauge.

It follows that the complete placement obstruction for this one multiplier is the well-defined scalar

$$
\sigma_n(Q)=\lambda_n(a_0^n p_{01})=2^np_{01}(s).
\tag{11}
$$

Since $dp_Q=z_Q$, the same evaluation gives

$$
p_{01}(s)=-c_0(s),\qquad c_1(s)=-c_0(s).
$$

The constant incidence coefficient is $c_0(a)=Q(a_0,\ldots,a_n,0)$. Consequently

$$
\boxed{\sigma_n(Q)=-2^nQ(s_0,\ldots,s_n,0).}
\tag{12}
$$

This formula is independent of every choice of the ordinary primitive in (4).

## Evaluation of the normalized gamma source

Write

$$
\eta_n=1-\frac{n+1}{n(2n+1)}
=\frac{2n^2-1}{n(2n+1)}.
\tag{13}
$$

This scalar is the Gaudin half-alphabet coefficient; it is not the square substitution map $\alpha$.

First, the coefficient of the lone elementary generator $e_p$ in $F_n$ is exactly one. The $r=0$ summand of $T_n$ is the identity. For each $1\le r\le n<p$, its contribution $e_r[2X]h_r^\perp F_n$ is a product of two polynomials of positive weighted degree. Its elementary expansion therefore has no monomial equal to the single generator $e_p$. Comparing the $e_p$ coefficient in $T_nF_n=e_p$ proves

$$
[e_p]F_n=1.
\tag{14}
$$

At the point in (12), the elementary coordinates in (2) are $(-1)^js_j$ for $j\le n$, while the last coordinate $e_p$ is zero. Homogeneity and (14) therefore give

$$
Q(s_0,\ldots,s_n,0)
=(-1)^p\left(F_n[1/2]-\binom{1/2}{p}\right).
\tag{15}
$$

Under $\gamma_n=0$, the exact reflection and half-alphabet identities in [gaudin-gamma-functional.md](gaudin-gamma-functional.md) are

$$
F_n[p-u]=(-1)^pF_n[u],
\qquad
\eta_nF_n[p-1/2]=\binom{p-3/2}{p}.
$$

The binomial identity $\binom{p-3/2}{p}=(-1)^p\binom{1/2}{p}$ yields

$$
F_n[1/2]=\eta_n^{-1}\binom{1/2}{p}.
$$

Substituting into (15) proves the exact nonzero value

$$
\boxed{
Q(s_0,\ldots,s_n,0)
=(-1)^{n+1}\frac{n+1}{2n^2-1}\binom{1/2}{n+1}<0.}
\tag{16}
$$

Thus the primitive placement scalar is

$$
\boxed{
\sigma_n(Q)
=(-1)^n2^n\frac{n+1}{2n^2-1}\binom{1/2}{n+1}
=\frac{(2n-1)!!}{2(2n^2-1)n!}>0.}
\tag{17}
$$

All normalizations in (17) are fixed by (1), (3), (4), and (9). In particular the skew coefficient $k_{01}$ from the alternate convention has the opposite sign.

## The full actual conormal polynomial

The same test identifies the entire lift, not just a functional on primitive coefficients. Define

$$
\mathcal R_p(B)
=B_0^p[z^p]
\left(1+\sum_{r=1}^{p}\frac{B_r}{B_0}z^r\right)^{1/2}.
\tag{18}
$$

This is a polynomial of S degree p and jet weight p. Its square substitution is zero because the original binary form has no coefficient $a_p$. The explicit triangular square-root inverse on $B_0,\ldots,B_n$ proves that the full square-equation kernel in this bidegree is exactly $\mathbb C\mathcal R_p$; see [square-image-first-weight.md](square-image-first-weight.md). Concretely, subtracting the unique multiple of (18) removes the only possible $B_p$ term, and the triangular inverse makes the remaining relation in $B_0,\ldots,B_n$ zero. No dimension-only identification is used.

For $h=a_0^n$, let

$$
H_r=\alpha_n^{-1}(a_0^nc_r),\qquad
\Theta_{a_0^n}(Q)=\sum_{r=0}^n B_rH_r.
$$

This belongs to the line just described. On $B_0=0$, its degree and weight permit only $B_1^p$, whose coefficient is $c_1(s)=-Q(s,0)$. Meanwhile

$$
\mathcal R_p\bmod B_0=\binom{1/2}{p}B_1^p.
$$

Equation (16) therefore yields

$$
\boxed{
\Theta_{a_0^n}(Q)
=(-1)^n\frac{n+1}{2n^2-1}\,\mathcal R_{n+1}(B)\ne0.}
\tag{19}
$$

This is the actual conormal lift in the independent full-square coordinates. It retains the binomial row normalization and the original incidence source.

## Scope of the consequence

For every $n\ge4$, the hypothetical normalized first-gamma row candidate has an ordinary primitive, but that primitive fails normalized placement for the specific degree-n multiplier $a_0^n$, even after every ordinary second-cycle repair. Equation (19) gives its full nonzero conormal polynomial. Therefore this candidate cannot satisfy the all-multiplier vanishing condition.

The implication from a row kernel, or from $\gamma_n=0$ alone, to vanishing of all normal responses has not been proved. This note does not supply that missing implication and does not conclude $\gamma_n\ne0$, the first-block isomorphism, or RC. The other multiplier weights remain part of the original condition (6); the nonzero weight-zero member already suffices to show that this particular conditional source is outside its kernel.
