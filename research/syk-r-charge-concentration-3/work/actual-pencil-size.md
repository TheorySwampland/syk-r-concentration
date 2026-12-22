# The size budget of the actual symplectic-line pencil

Date: 2026-10-28. Status: the exact dimension budget, unavoidable polynomial-kernel bounds, and minimal-index restrictions below are proved. No uniform upper bound for the actual linear kernel and no small-kernel witness are obtained. Independent mathematical review remains pending.

The unit [entry](../ENTRY.md) was reread in full. The setup was read in [joint-column-separation.md](joint-column-separation.md) and in the pinned [symplectic-line reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/symplectic-line-pencil.md), read locally by `git show` at that exact commit. No finite parameter instance or numerical rank was computed.

## The fixed actual quotient

Put

$$
q=2s+3,\qquad s\ge2,\qquad m=6s+2,\qquad
E=\Lambda W,\qquad D=L_W^s.
$$

Keep an actual injective base map $C:Z\to T$, with

$$
T=(E/(D))_{4s},\qquad\overline T=T/CZ,
$$

$$
P=(E_{2s}/\mathbb CD)\oplus E_{2s-1}^{\oplus2}\oplus E_{2s-2},
\qquad
Z=E_{2s-1}\oplus E_{2s-2}^{\oplus2}\oplus E_{2s-3}.
\tag{1}
$$

The two pencil layers are the actual multipliers $A=\overline F_f$, $B=-\overline F_e$ through this one quotient. Let

$$
K_j=\ker[xA+yB:P\otimes S_j\to\overline T\otimes S_{j+1}],
\qquad S=\mathbb C[x,y],\qquad h=\dim K_1.
\tag{2}
$$

The new global theorem needs $h\le2s+3$. This is the dimension of a space of linear polynomial kernel sections, not a pointwise kernel dimension.

## Exact source and target dimensions

Write $K_s=\binom{6s+2}{2s}$. Central Lefschetz gives injection of $D:E_{2s}\to E_{4s}$, so

$$
\begin{aligned}
n_s:=\dim P&=\binom{6s+4}{2s}-1,\\
z_s:=\dim Z&=\binom{6s+4}{2s-1},\\
b_s:=\dim T&=\binom{6s+2}{2s+2}-\binom{6s+2}{2s},\\
t_s:=\dim\overline T&=b_s-z_s.
\end{aligned}
\tag{3}
$$

The first two identities are Pascal's rule applied to (1), and the last uses actual C-injectivity. Thus the unreduced three-row map has source dimension $3z_s+2n_s$ and target dimension $3b_s$. After quotienting the same C in each row, its exact dimensions are

$$
\boxed{2n_s\longrightarrow3t_s.}
\tag{4}
$$

For reference, one free first layer has actual coefficient dimension

$$
\dim\mathcal A
=\binom{6s+2}{2s}+2\binom{6s+2}{2s+1}+\binom{6s+2}{2s+2}
=\binom{6s+4}{2s+2}.
\tag{5}
$$

These are exterior coefficients, including their harmless redundancies. They are not independent entries in $\operatorname{Hom}(P,\overline T)$.

Set $\Delta_s=(s+1)(4s+3)(4s+5)$. Exact binomial ratios give

$$
\boxed{t_s=
\frac{3s(10s^2+25s+13)}{\Delta_s}K_s,}
\tag{6}
$$

$$
\boxed{\delta_s:=n_s-t_s
=\frac{3(4s^3+8s^2+17s+10)}{2\Delta_s}K_s-1,}
\tag{7}
$$

and the pinned three-row margin is

$$
\boxed{M_s:=3t_s-2n_s
=2+\frac{3(6s^3+17s^2-4s-10)}{\Delta_s}K_s>0.}
\tag{8}
$$

The signs in (7)--(8) are uniform throughout $s\ge2$.

## What dimensions force for h

Rank-nullity applied to the actual three-row map gives only

$$
\boxed{h\ge\max(0,2n_s-3t_s)=0.}
\tag{9}
$$

Thus the exact dimensions do **not** force h above $2s+3$. They permit even $h=0$. This is a dimension feasibility statement, not a rank assertion for the actual coefficient family.

In contrast every single member of the pencil has kernel dimension at least $\delta_s$, and this is already much larger than the proposed threshold. Indeed

$$
\frac{3(4s^3+8s^2+17s+10)}{2\Delta_s}-\frac14
=\frac{8s^3+55s+45}{4\Delta_s}>0.
$$

Hence

$$
\boxed{\dim\ker(xA+yB)\ge\delta_s>\frac{K_s}{4}-1>2s+3}
\tag{10}
$$

for every projective pencil point. For the last inequality, use
$K_s\ge\binom{6s+2}{2}$ and

$$
\frac{(6s+2)(6s+1)}8-1-(2s+3)
=\frac{18s^2+s-15}{4}>0.
$$

Equation (10) is not a lower bound for $K_1$. A large pointwise kernel need not admit any polynomial generator of degree one. It also shows that bounding h by a single pointwise kernel dimension can never certify $h\le2s+3$, even if that individual pencil member has the largest possible rank.

## Higher polynomial kernels are unavoidable

For every actual pencil, in every degree j,

$$
\boxed{\dim K_j\ge
\max\{0,(j+1)n_s-(j+2)t_s\}
=\max\{0,(j+1)\delta_s-t_s\}.}
\tag{11}
$$

In particular degree five has the uniform positive lower bound

$$
\boxed{\dim K_5\ge
\frac{3(2s^3-s^2+38s+30)}{\Delta_s}K_s-6>0.}
\tag{12}
$$

The coefficient of $K_s$ in (12) exceeds $1/4$: after clearing the positive denominator the difference has numerator
$8s^3-60s^2+409s+345$, positive because the quadratic $8s^2-60s+409$ has negative discriminant and positive leading coefficient. Also $K_s>24$ for $s\ge2$.

For $s\ge7$, the degree-four dimension difference is negative:

$$
5n_s-6t_s
=-5-\frac{3(10s^2-59s-50)}{2\Delta_s}K_s<0.
\tag{13}
$$

The numerator becomes $10u^2+81u+27>0$ after $s=7+u$. Since the differences in (11) increase with j by $\delta_s>0$, dimensions permit $K_0,\ldots,K_4$ all to vanish in that range, even though $K_5$ must be nonzero. Consequently high-degree polynomial kernels cannot be used as an obstruction to the required linear-kernel bound.

## The actual minimal-index obligation

Let $\rho$ be the normal rank of the actual pencil over $\mathbb C(x,y)$, after adjoining the fixed generic exterior coefficients if necessary. Work on the inherited $K_0=0$ open. The binary polynomial kernel is a graded free module, with $\kappa=n_s-\rho$ minimal homogeneous generators of degrees $\epsilon_i\ge1$. Equivalently these are the right minimal indices of the actual pencil. Thus

$$
\dim K_j=\sum_{i=1}^{\kappa}\max(j-\epsilon_i+1,0),
\qquad h=\#\{i:\epsilon_i=1\}.
\tag{14}
$$

Freeness follows because the kernel is a second syzygy over the two-variable polynomial ring. Its associated kernel bundle is $\bigoplus_i\mathcal O(-\epsilon_i)$. The image bundle has degree $\sum_i\epsilon_i$ and injects into $\mathcal O(1)^{t_s}$; taking its top exterior power gives

$$
\sum_i\epsilon_i\le\rho.
$$

Therefore the normal rank supplies the necessary lower bound

$$
\boxed{h\ge\max(0,2n_s-3\rho),}
\tag{15}
$$

since $\sum_i\epsilon_i\ge h+2(\kappa-h)$. In particular a proposed actual witness with $h\le2s+3$ must have

$$
\rho\ge\left\lceil\frac{2n_s-(2s+3)}3\right\rceil.
\tag{16}
$$

Replacing $\rho$ by its largest possible value $t_s$ reduces (15) to (9). No rank of an unrelated rectangular pencil is being substituted here.

There is also the elementary upper bound

$$
h\le n_s-\rho.
\tag{17}
$$

For example, evaluation of a linear kernel at one generic pencil point is injective: a section vanishing there would factor by a linear polynomial and leave a common constant kernel. The right side of (17) is at least $\delta_s>2s+3$, so this upper bound is insufficient in every allowed dimension.

If the desired small-h theorem is true, many higher minimal generators are nevertheless forced. Let $f_j$ count generators of degree j. On $K_0=0$,

$$
\dim K_5=5h+4f_2+3f_3+2f_4+f_5.
$$

Combining this with (12) gives

$$
f_2+f_3+f_4+f_5
\ge\max\left\{0,
\left\lceil\frac{6n_s-7t_s-5h}{4}\right\rceil\right\}.
\tag{18}
$$

It does not force a quadratic generator specifically: the required generators could occur in degrees three through five. The quadratic target from the joint-column note must still be treated as its actual separate space.

## A natural actual witness family is excluded

The companion [actual witness-interface theorem](actual-pencil-witness-interface.md) treats layers obtained by contracting the same fixed base coefficients. For
$\theta_{\xi,g}=\iota_\xi g_0$,
the actual exterior Leibniz identity factors every layer through one common map

$$
\overline\sigma:P\longrightarrow E_{2s+1}/\mathbb Ca_0,
\qquad
F_{\theta_\xi}(u)=[(\iota_\xi D)\sigma(u)]\in T/CZ.
$$

The common base quotient and the actual $D=L_W^s$ are retained in that factorization. For every injective actual base and every $s\ge5$, it gives

$$
\boxed{\dim K_1\ge\frac3{46}\binom{6s+2}{2s}>2s+3.}
\tag{19}
$$

Thus contraction-generated first layers cannot supply a small-kernel witness. They also fail the inherited common-constant-kernel open. This is a structural obstruction to that restricted family, not a lower bound for generic unrestricted first layers.

## Research conclusion

The exact source and target dimensions leave the threshold $h\le2s+3$ plausible. They neither force h to be large nor prove it small. Pointwise kernels and degree-five polynomial kernels are necessarily large, so an actual upper bound must control the low minimal indices rather than those larger kernel spaces.

No actual admissible small-h witness or uniform structural upper bound was obtained. The derivative-generated construction is ruled out by the common quotient factorization, so it should not be pursued as such a witness. The remaining task is a different actual exterior construction or a theorem excluding almost all degree-one minimal generators for the free first layers.

No RESULT edit, commit, finite parameter enumeration, or numerical rank certificate was used.
