# A three-term recurrence does not describe the crossed polynomial

Date: 2026-11-01. Status: the uniform coefficient identities below have complete derivations. They rule out a tempting three-term simplification of the exact crossed polynomial, rather than any RC statement. The [Racah formula](depth-zero-crossed-racah.md) remains valid without that simplification.

Let $H=h(h+1)$ and write the monic crossed polynomial as

$$
\mathcal P_c^{(h)}(t)
=t^c+u_c t^{c-1}+v_c t^{c-2}+w_c t^{c-3}+\cdots.
$$

The parameters remain symbolic throughout; these are not coefficients inferred from physical instances.

## A useful monic Racah connection

Let $\widehat{\mathcal R}_L^{(h)}$ be the monic normalization of the Racah polynomial in equation (21) of the exact crossed-scalar note. Its explicit weights simplify the connection formula to

$$
\boxed{
\mathcal P_c^{(h)}(t)
=\sum_{L=0}^{c}(-1)^{c-L}
\binom{c+L+1}{c-L}\,
\mu_{c-L}(h,L)^2\,
\widehat{\mathcal R}_L^{(h)}(t).
}
\tag{1}
$$

No square root or auxiliary factorial remains in (1). The finite moments $\mu_d$ are exactly those of the complete embedding, not independently selected connection weights.

For the first three offsets, their closed values are

$$
\begin{aligned}
\mu_1(h,L)&=\frac{L+2}{2},\\
\mu_2(h,L)&=\frac{2H+(L+2)^2(L+3)}{2(2L+3)},\\
\mu_3(h,L)&=\frac{(L+4)[6H+(L+2)(L+3)^2]}{4(2L+3)}.
\end{aligned}
\tag{2}
$$

These follow from the symmetry, mean, and variance of the same beta-binomial distribution; its centered odd moments vanish. They hold uniformly in $h,L$.

## The first two coefficients

Substitution into (1) gives

$$
\boxed{u_c=-2cH-\frac{c(c+1)(c+2)}3,}
\tag{3}
$$

and

$$
\boxed{
\begin{aligned}
v_c=\frac{c-1}{90}\bigl[&180H^2c-90H^2
+60Hc^3+240Hc^2+180Hc\\
&+5c^5+26c^4+46c^3+31c^2+6c\bigr].
\end{aligned}}
\tag{4}
$$

If this monic sequence obeyed a three-term recurrence

$$
\mathcal P_c=(t-a_{c-1})\mathcal P_{c-1}
-b_{c-1}\mathcal P_{c-2},
\tag{5}
$$

then (3)–(4) would force

$$
\boxed{
a_{c-1}=2H+c(c+1),\qquad
b_{c-1}=H[H-2c(c-1)].}
\tag{6}
$$

These values reproduce the already known first two polynomials. That agreement does not establish the recurrence.

## The next coefficient gives a uniform nonzero defect

Here is a finite coefficient derivation which does not assume a formula for $w_c$. Define

$$
S_m=\sum_{j=0}^{m-1}j(j+1),\qquad
E_{r,m}=e_r\bigl(0\cdot1,1\cdot2,\ldots,(m-1)m\bigr),
$$

and $A_m=4H+1-m^2$. In the terminating hypergeometric series for the monic Racah polynomial, the ratios of the three preceding Newton coefficients to the leading one are

$$
\begin{aligned}
q_{1,m}&=-\frac{mA_m}{2},\\
q_{2,m}&=\frac{m(m-1)^2 A_mA_{m-1}}{4(2m-1)},\\
q_{3,m}&=-\frac{m(m-1)(m-2)^2 A_mA_{m-1}A_{m-2}}{24(2m-1)}.
\end{aligned}
\tag{7}
$$

Thus its top three lower monomial coefficients are exactly

$$
\begin{aligned}
u_m^R&=-S_m+q_{1,m},\\
v_m^R&=E_{2,m}-q_{1,m}S_{m-1}+q_{2,m},\\
w_m^R&=-E_{3,m}+q_{1,m}E_{2,m-1}
-q_{2,m}S_{m-2}+q_{3,m}.
\end{aligned}
\tag{8}
$$

The first three nonleading connection coefficients in (1) are

$$
\begin{aligned}
K_{1,c}&=-\frac{c(c+1)^2}{2},\\
K_{2,c}&=\frac{(c-1)[2H+c^2(c+1)]^2}{4(2c-1)},\\
K_{3,c}&=-\frac{(c-1)(c-2)(c+1)^2[6H+c^2(c-1)]^2}{24(2c-3)}.
\end{aligned}
\tag{9}
$$

Consequently

$$
w_c=w_c^R+K_{1,c}v_{c-1}^R
+K_{2,c}u_{c-2}^R+K_{3,c}.
\tag{10}
$$

Equations (7)–(10), together with elementary power sums for $S_m,E_{2,m},E_{3,m}$, give the exact recurrence defect

$$
\boxed{
w_c-w_{c-1}+a_{c-1}v_{c-1}+b_{c-1}u_{c-2}
=-2H(c-2)\bigl[H+c(c-1)^2\bigr].}
\tag{11}
$$

At $c=3$, coefficients of negative degree in the preceding polynomial are interpreted as zero; the same identity holds. The right side is strictly nonzero for every $c\ge3$ and every physical $H>0$.

Therefore no monic three-term recurrence of the form (5), at fixed $h$, produces this crossed-polynomial sequence. In particular its real-root simplicity or spacing cannot be inferred from the positive candidate coefficient $b_{c-1}$ in (6). A longer recurrence, a different scalar simplification, or a direct actual-normal argument remains possible; none is supplied by the first two coefficient matches alone.
