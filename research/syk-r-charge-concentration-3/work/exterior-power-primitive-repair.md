# Primitive repair of full exterior-power product spaces

Date: 2026-10-28. Status: the structured-family incidence and repair theorems below are proved. They retain the actual old coefficient, cohomology quotient, and one shared coefficient D. They do not classify every product space of an unrestricted B radical. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full after the resumption at checkpoint `28623f0`. This continuation concerns general odd $q\ge5$. It extends the full two-form compression mechanism in [radical-large-source.md](radical-large-source.md) to full exterior powers. It does not pursue a sequence of numerical radical thresholds.

## The actual product family

Let $q\ge5$ be odd, put $k=q-1$, and let an even-dimensional coefficient C have RC and two-degree generation. Write

$$
N=2p+k,\qquad t=N-p=p+k,\qquad
A=H_C^p,\quad J=H_C^{p+1},\quad G_1=J/(VA).
$$

Let $R\subseteq A$ be a fixed subspace with $R\cap P_0=0$, where $P_0=\{\alpha:\alpha A=0\text{ literally}\}$. Suppose its actual bottom products have a common functional:

$$
\alpha b=\lambda(b)\omega_\alpha,
\qquad 0\ne\lambda\in A^*,\qquad
\omega:R\hookrightarrow\Lambda^{2p}V.
\tag{1}
$$

The notation in (1) concerns products of the original C-cycle classes, independent of boundary representatives. After fixing the top pairing, suppose the image is the full exterior-power space

$$
W=\{\star\omega_\alpha:\alpha\in R\}
=\det(F)\wedge\Lambda^a(S/F),
\tag{2}
$$

where $F\subseteq S\subseteq V^*$, $\dim F=f$, $\dim(S/F)=m$, and

$$
f+a=k,\qquad 2\le a\le m-1.
$$

The right side of (2) is intrinsic: wedging with $\det F$ makes it independent of lifts from $S/F$. Its dimensions are

$$
r=\dim R=\binom ma,\qquad s=\dim S=f+m.
\tag{3}
$$

Choose a complement T of F in S only to write its elements as $\theta_F\wedge\eta$, with $\eta\in\Lambda^aT$. The argument never substitutes an independently chosen matrix for the actual product map.

## One forced primitive rank

For a nonzero source class, let n be the essential support dimension of its residual form $\eta\in\Lambda^aT$. Its even product is a line with complementary form $\theta_F\wedge\eta$, whose support has dimension $f+n$. Hence the projected coefficient action has rank

$$
\sigma_{\mathrm{pr}}(\alpha)=f+n.
\tag{4}
$$

Here the projection is $\mu^*D$, where $\mu:V\otimes A\to J$ is multiplication. Its dual coefficient image is the first contraction shadow of that single product form.

If

$$
t>f+n,
\tag{5}
$$

then the full actual coefficient action has strictly greater rank:

$$
\boxed{\sigma_D(\alpha)\ge f+n+1.}
\tag{6}
$$

Indeed the product space $W_1(\alpha)=\{\star(\alpha j):j\in J\}$ contains the first shadow of $\theta_F\wedge\eta$. If its dimension were only $f+n$, it would equal that shadow and have support of dimension $f+n$. The saved lower-gap product-support theorem instead requires $\dim\operatorname{Supp}W_1(\alpha)\ge t$. This proves (6).

Equivalently, at least one coefficient direction on this class reaches the primitive part $G_1^*$ beyond the projected action. The conclusion concerns the rank of the same full D family, not a separate freely selectable primitive row.

## The support-stratum calculation

The projective locus of residual a-forms with support dimension n has dimension at most

$$
\delta_n=n(m-n)+\binom na-1,
\qquad a\le n\le m.
\tag{7}
$$

One chooses the supporting n-plane in T and then a projective a-form on it. Empty support strata cause no problem; the upper bound is all that is used. Since (1)--(2) identify $\mathbb P(R)$ linearly with $\mathbb P(\Lambda^aT)$, there is no additional cohomology or representative fiber in (7).

**Theorem.** Assume $t>s$. A generic actual $D\in\Lambda^{q-2}V$ injects the whole R if either

$$
\boxed{r\le s,}
\tag{8}
$$

or

$$
\boxed{3\le a\le m-2\quad\text{and}\quad r\le s+1.}
\tag{9}
$$

The D-open may depend on R; one D is used on every class of that R.

**Proof.** By $t>s$, equation (6) applies on every support stratum. It suffices to prove

$$
\delta_n<f+n+1
\tag{10}
$$

for each possible n: the equation $D\alpha=0$ then has coefficient codimension larger than the dimension of its projective class stratum, so the actual projective kernel incidence has proper image in D-space.

Put $h=m-n$. The binomial difference satisfies

$$
\binom ma-\binom na
=\sum_{j=n}^{m-1}\binom j{a-1}
\ge\sum_{j=n}^{m-1}j
=\frac{h(2m-h-1)}2.
\tag{11}
$$

The inequality uses $2\le a\le n$, so $1\le a-1\le j-1$ and $\binom j{a-1}\ge j$.

Under (8), $f\ge r-m$. Equations (7) and (11) give

$$
\begin{aligned}
\delta_n-(f+n+1)
&\le h(m-h+1)-\left(\binom ma-\binom na\right)-2\\
&\le\frac{h(3-h)}2-2<0.
\end{aligned}
\tag{12}
$$

This proves (10) for (8), including the two-form case and the case $a=m-1$.

For (9), $f\ge r-m-1$, so the final bound in (12) increases by one. It is still negative for $h=0$ and $h\ge3$. For $h=1,2$, the sum in (11) has a strictly better term:

$$
\binom{m-1}{a-1}>m-1
\qquad(3\le a\le m-2).
$$

Thus the potential equality is strict there as well. Equation (10) follows on every stratum, proving the theorem. $\square$

This proof explicitly uses the extra primitive action where the projected rank is insufficient. It does not prove injectivity of the projected map or preservation of $P_0=0$ after extension without a separate argument.

## The actual coefficient incidence on the whole flag family

Every actual product in (2) satisfies $\iota_\Omega C=0$, as proved in [product-jacobian-incidence.md](product-jacobian-incidence.md). For a fixed flag $F\subseteq S$, the precise number of independent linear conditions on C is

$$
\boxed{r(N-s)+\binom m{a+1}.}
\tag{13}
$$

The outside-S component of $W\wedge V^*$ has dimension $r(N-s)$, while

$$
W\wedge S=\det(F)\wedge\Lambda^{a+1}(S/F)
$$

has dimension $\binom m{a+1}$. These are conditions on the same full q-form C.

The flag parameter space has dimension

$$
s(N-s)+fm.
$$

Therefore a generic full coefficient cannot realize the family (2) whenever

$$
\boxed{(r-s)(N-s)+\binom m{a+1}-fm>0.}
\tag{14}
$$

This exclusion holds before imposing (1) or the requirement that the forms come from cohomology classes, so it also excludes the actual product realization. Failure of (14) is not a claim of dominance or realizability.

## A uniform exclusion-or-repair theorem

The preceding statements give a coarse dimension-independent mechanism for the entire family, rather than a fixed bound on the B radical.

**Corollary.** Fix odd $q\ge5$ and set $k=q-1$. Suppose

$$
\boxed{N>2k^2+3k.}
\tag{15}
$$

On a nonempty full-coefficient open, every realized common-functional product family of the form (1)--(2), for any $f+a=k$ and $2\le a\le m-1$, admits one generic actual D injective on its whole source R, provided C has RC and two-degree generation.

**Proof.** If $m\ge2k+3$, then $2\le a\le k<m-1$ gives

$$
r=\binom ma\ge\binom m2>m+f=s,
$$

and

$$
\binom m{a+1}\ge\binom m3>fm.
$$

Thus (14) is positive for every $N\ge s$, and no such family is realized generically.

It remains to consider $m\le2k+2$. Then

$$
s\le3k,\qquad fm<2k^2.
$$

If $r>s$, equation (15) gives

$$
(r-s)(N-s)+\binom m{a+1}-fm
\ge N-s-fm>0.
$$

Those families are again excluded by (14). Every remaining family has $r\le s$. Moreover

$$
t=\frac{N+k}{2}>s,
$$

since (15) and $k\ge4$ imply $t>3k$. The repair theorem (8) applies. There are finitely many allowed flag dimensions for fixed q,N, so the coefficient exclusion opens may be intersected. $\square$

The bound (15) is deliberately coarse. The exact inequalities (8)--(10) and (14) apply more widely. No finite parameter instance is used to derive it.

## The retained primitive obligation

At any chosen D the entire source has the exact sequence

$$
0\longrightarrow\ker(D|_R)
\longrightarrow\ker(\mu^*D|_R)
\xrightarrow{\ D\ }D(R)\cap G_1^*
\longrightarrow0.
\tag{16}
$$

Thus a projected deficiency is repaired through the actual primitive image in (16). The support-stratum argument proves that this happens for the stated family and hypotheses using one shared D. It does not replace that image by an arbitrary space of the same dimension.

The assumption $R\cap P_0=0$ is essential to the present parameterization: otherwise the support strata in (7) acquire additional fibers and the primitive common kernel needs separate control. The exact colon-ideal sequence in [radical-primitive-defect.md](radical-primitive-defect.md), and its quadratic obstruction realization in [radical-primitive-continuation.md](radical-primitive-continuation.md), retain that obligation.

General product subspaces, proper subspaces of the full exterior powers in (2), sums of such families, and high-rank product tensors with no common functional are not classified here. The theorem therefore supplies a uniform actual repair mechanism for one nontrivial class of residual geometry, not unrestricted radical repair or all-dimensional RC.
