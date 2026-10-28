# The full higher-star coefficient system

Date: 2026-10-28. Status: the all-star-degree equations, exact eta-repair degrees, highest-weight normal compatibility, and scalar-line limitation below are proved. They do not establish the balancing identities required to iterate first-layer lowering. The full second-compound problem remains open.

The unit [entry](../ENTRY.md) was reread in full. The completed [first determinant-layer exclusion](pfaffian-full-label-lowering.md), [all-degree auxiliary bound](pfaffian-all-coefficient-type.md), and [carrier graph restriction](pfaffian-all-coefficient-graph.md) are inputs and remain unchanged. This note treats every star degree simultaneously; no isolated next-degree rank calculation is used.

## Exact source shape in arbitrary star degree

Write $q=2h+1\ge7$, $\dim W=2q+3$, $\dim U=q$, $T=\Lambda^2W$, and $M=H_\eta(W)$ for full generic eta. Let a be a polynomial second-compound kernel of coefficient degree m and an auxiliary highest vector with

$$
\lambda_q=\ell\ge1.
$$

Fix the last carrier vertex $v=e_q$, and write $U=\mathbb Cv\oplus E$, with $n=\dim E=q-1$. In block notation the full independent matrix and source are

$$
\Omega=
\begin{pmatrix}0&s^{\mathsf T}\\-s&B\end{pmatrix},
\qquad
a(s)=
\begin{pmatrix}0&b(s)^{\mathsf T}\\-b(s)&D(s)\end{pmatrix}.
\tag{1}
$$

Counting the occurrence of index q, including the source indices, gives the exact degrees

$$
\deg_s b=\ell-1,
\qquad
\deg_s D=\ell,
\qquad
\deg_B b=m-\ell+1,
\qquad
\deg_B D=m-\ell.
\tag{2}
$$

Both b and D have physical W degree $q-1$, and D is alternating. They are actual eta-cycle tuples. These are homogeneous star degrees, not truncations of a larger star expansion.

## Full equations and cubic repair

The actual equation has a unique cubic eta primitive,

$$
\eta a=0,
\qquad
\Omega a\Omega=\eta\Gamma,
\qquad \deg_W\Gamma=3.
$$

Block multiplication gives

$$
\boxed{
BD(s)B-Bb(s)s^{\mathsf T}-s b(s)^{\mathsf T}B
=\eta\Gamma_1(s),}
\tag{3}
$$

$$
\boxed{
s^{\mathsf T}D(s)B-(s^{\mathsf T}b(s))s^{\mathsf T}
=\eta\gamma_2(s)^{\mathsf T}.}
\tag{4}
$$

The repair blocks have star degrees

$$
\deg_s\Gamma_1=\ell,
\qquad
\deg_s\gamma_2=\ell+1,
\tag{5}
$$

while their physical degree remains three for every ell. This follows either directly from (3)--(4) or from uniqueness of eta multiplication on three-forms. No higher-star argument is allowed to replace the right sides by literal zero without additional proof.

For a completely polarized form, write $D_\ell$ and $b_{\ell-1}$ for the normalized symmetric multilinear polarizations, with diagonal values D and b. Equation (3) becomes

$$
\begin{aligned}
BD_\ell(s_1,\ldots,s_\ell)B
={}&\frac1\ell\sum_{a=1}^\ell
\bigl[Bb_{\ell-1}(s_{\widehat a})s_a^{\mathsf T}
+s_ab_{\ell-1}(s_{\widehat a})^{\mathsf T}B\bigr]
+\eta\Gamma_{1,\ell}(s_1,\ldots,s_\ell).
\end{aligned}
\tag{6}
$$

The full mixed-star equation is

$$
\begin{aligned}
\ell\sum_{a=0}^\ell
s_a^{\mathsf T}D_\ell(s_{\widehat a})B
&-\sum_{\substack{0\le a,b\le\ell\\a\ne b}}
\bigl(s_a^{\mathsf T}b_{\ell-1}(s_{\widehat a,\widehat b})\bigr)
s_b^{\mathsf T}\\
&=\eta\widetilde\gamma_{2,\ell+1}(s_0,\ldots,s_\ell)^{\mathsf T}.
\end{aligned}
\tag{7}
$$

The harmless normalization of the polarized primitive absorbs the common factor $\ell(\ell+1)$. All $s_a$ in these equations are independent actual star directions in $E^*\otimes T$. Restricting them to a common two-form label loses part of (7).

## Highest-weight compatibility and the normal star

Let $B_i=(B_{ij})_j$ be the formal label-valued row direction. The positive root sending v to $e_i$ gives two separate source equations:

$$
\boxed{
\partial_{B_i}b(s)=0,
\qquad
\partial_{B_i}D(s)=-e_i\wedge b(s).}
\tag{8}
$$

For $\ell\ge2$, the first equality is substantive: b is constant along every row direction, despite having positive star degree. In polarized notation,

$$
b_{\ell-1}(B_i,s_1,\ldots,s_{\ell-2})=0,
\qquad
\ell D_\ell(B_i,s_1,\ldots,s_{\ell-1})
=-e_i\wedge b_{\ell-1}(s_1,\ldots,s_{\ell-1}).
\tag{9}
$$

Differentiating (3)--(4), using (8), and using uniqueness of the cubic primitive gives

$$
\boxed{
\partial_{B_i}\Gamma_1=0,
\qquad
\partial_{B_i}\gamma_2^{\mathsf T}=e_i^{\mathsf T}\Gamma_1.}
\tag{10}
$$

Thus the row directions do not provide independent quadratic compatibility equations. After localizing the B coefficient ring, these directions are linearly independent: one even scalar label slice is invertible on a nonempty open. Put

$$
\mathcal N_B=(E^*\otimes T)/\operatorname{span}\{B_i\}.
\tag{11}
$$

Choose any scalar coefficient-field complement and write $s=z+\sum_i u_iB_i$. Then (8)--(10) integrate exactly to

$$
\begin{aligned}
b(s)&=b(z),&
D(s)&=D(z)-u\wedge b(z),\\
\Gamma_1(s)&=\Gamma_1(z),&
\gamma_2(s)^{\mathsf T}&=\gamma_2(z)^{\mathsf T}+u^{\mathsf T}\Gamma_1(z).
\end{aligned}
\tag{12}
$$

This uses a complement in the scalar coefficient space, not an inverse of the actual two-form matrix B. The remaining normal-normal equations on $\mathcal N_B$ retain the full label dependence.

There is also an all-degree source-lowering identity. Euler's identity in star degree and contraction of (8) give

$$
\begin{aligned}
D(s)&=\frac1\ell\sum_{j,\alpha}s_{j,\alpha}
\frac{\partial D}{\partial s_{j,\alpha}},\\
b(s)&=-\frac1{n-1}
\sum_{i,j,\alpha}B_{ij,\alpha}\,
\iota_i\frac{\partial D}{\partial s_{j,\alpha}}.
\end{aligned}
\tag{13}
$$

The derivatives have coefficient degree $m-1$ and last carrier weight $\ell-1$. They remain eta cycles, but differentiating the full compound equation gives forcing terms. Formula (13) is not a statement that these derivatives are lower-weight kernel sections.

## What the scalar two-form line actually tests

Take $s=u\beta$, with u a scalar carrier vector and beta an arbitrary actual two-form. Define

$$
F_u(\beta)=u^{\mathsf T}D(u\beta)B
-\beta\bigl(u^{\mathsf T}b(u\beta)\bigr)u^{\mathsf T}.
\tag{14}
$$

This is homogeneous of label degree ell and has physical degree $q+1$, independently of ell. Equation (4) says $\beta F_u(\beta)=0$ in cohomology.

The general [moving-multiplier identity](pfaffian-moving-multiplier.md) therefore proves that every coefficient of $F_u$ is annihilated by every $(\ell+1)$-fold product of two-form actions. Equivalently,

$$
\boxed{\Lambda^{2\ell+2}W\cdot\operatorname{Coeff}(F_u)=0.}
\tag{15}
$$

The established socle range removes this annihilator only when

$$
(q+1)+(2\ell+2)-1=q+2\ell+2\le3h,
\quad\text{equivalently}\quad h\ge2\ell+3.
\tag{16}
$$

Under (16), $F_u=0$. Beyond that range, (15) is only an annihilator condition. In particular it cannot be converted to zero by applying the degree-one argument with the coefficient degree silently held fixed. The physical degree in (14) does not decrease as ell grows.

## The mixed-Cauchy information missed by scalar lines

The coordinate ring of the star has the Cauchy decomposition

$$
\operatorname{Sym}^{\ell}(E\otimes T^*)
=\bigoplus_{\nu\vdash\ell}\mathbf S_\nu E\otimes\mathbf S_\nu T^*.
\tag{17}
$$

Evaluation on $s=u\beta$ retains only the one-row summand $\nu=(\ell)$. Every summand with at least two rows vanishes on these rank-one stars. Thus even a proof of $F_u=0$ for every u and beta does not by itself determine the mixed components in D. For ell at least three, the positive-degree b data can contain such components as well.

This is not removed merely by passing to the normal star (11). If $d=\dim T$, the projectivized rank-one star variety has dimension $n+d-2$. Its image in the projective normal space has closure of dimension at most that, whereas

$$
\dim\mathbb P(\mathcal N_B)=nd-n-1>n+d-2
$$

in the present range. Hence the projected rank-one locus is still proper. Nonzero homogeneous normal polynomials vanish on it. This dimension observation does not construct a kernel; it shows exactly why the scalar-line tests cannot determine arbitrary normal-star data in all degrees.

At ell one the source has no mixed-Cauchy polynomial component. Polarizing the carrier and comparing with the full mixed-star equation produced the balanced prolongation used in [first-layer lowering](pfaffian-full-label-lowering.md). For higher ell, performing those operations must retain all the non-one-row terms in (6)--(7). No identity eliminating those terms or turning them into balanced lower-star kernels is proved here.

## Where an actual exterior-ideal prolongation would help

Suppose the mixed-star system were shown to produce a genuine symmetric balanced map

$$
\Phi:\operatorname{Sym}^{\ell}T\longrightarrow M^{q+1},
\qquad
\beta\Phi(\gamma u)=\gamma\Phi(\beta u).
\tag{18}
$$

In the range $q\ge9$ of the proved eta-specific division lemma, it can then be applied one label at a time. Fixing u first gives $\Phi(\beta u)=\beta G(u)$ with $G(u)\in M^{q-1}$. Uniqueness preserves symmetry in u, and evaluating $\Phi(\beta\gamma u')$ in the two orders gives the same balanced identity for G. Subsequent output degrees are $q-1,q-3,\ldots$, so the eta primitive degree pairs decrease from $(2,3)$ to $(0,1)$ and then become negative. The required joint-separation degrees also decrease.

Thus genuine balancedness would yield actual multiplication by a class of physical degree $q+1-2\ell$. From the ideal-lifting viewpoint, an actual exterior-ideal map from $\Lambda^{\ge2\ell}W$ with generators mapping to $M^{q+1}$ has the same initial eta primitive degrees two and three, independent of ell. The general ideal-lifting statement is a separate companion task; the existence of such an exterior-linear map is not inferred here from a scalar-line restriction.

The difficulty at higher ell is therefore before that lift: one must extract balancedness and the requisite actual exterior relations from the full normal-star equations, including the mixed-Cauchy components and the cubic repairs. Neither the annihilator (15) nor the row covariance (8)--(12) supplies that extraction.

## Remaining all-degree obligation

Equations (3)--(13) give the exact arbitrary-star system, and (15)--(16) give its precise moving-multiplier consequence and threshold. The formulas retain every coefficient degree, every actual label, and the full eta quotient.

The completed first-layer theorem cannot yet be iterated. A successful continuation must control the genuinely mixed normal-star equations or prove that they generate lower-weight actual kernels with their forcing terms corrected. No such mechanism is established here, and no full-label higher-layer kernel is constructed. Full generic second-compound injection remains unresolved.
