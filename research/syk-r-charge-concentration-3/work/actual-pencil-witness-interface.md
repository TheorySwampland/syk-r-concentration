# Actual pencil witness and the common-derivation obstruction

Date: 2026-10-28. Status: the factorization and uniform lower bound for common-derivation layers below have complete arguments; independent review remains pending. No small-kernel witness or uniform upper bound for unrestricted actual coefficient layers is constructed.

The unit [entry](../ENTRY.md) was read in full. The setup is [joint-column-separation.md](joint-column-separation.md), with the line reduction read from the pinned research-atlas-cache commit `3849a09`, file `problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/symplectic-line-pencil.md`. The cache was read only. No finite exterior rank calculation or parameter enumeration is used.

## Fixed actual base

Let $s\ge2$, $q=2s+3$, $W$ be symplectic of dimension $6s+2$, and put

$$
E=\Lambda W,\qquad D=L_W^s,\qquad
T=(E/(D))_{4s}.
$$

Fix any actual base tuple $(a_0,b_0,c_0,d_0)$ for which the established map $C:Z\to T$ is injective. Its degrees are $2s+1,2s+2,2s+2,2s+3$. The image $CZ$ is the degree-$4s$ span of their products with the prescribed lower-degree source spaces; the signs in the original definition of C do not change that image. Set $\overline T=T/CZ$ and

$$
P=(E_{2s}/\mathbb CD)\oplus E_{2s-1}^{\oplus2}\oplus E_{2s-2}.
\tag{1}
$$

For two actual first coefficient layers, write $A=\overline F_f$, $B=-\overline F_e$, and let

$$
K_0=\ker A\cap\ker B,
\qquad
K_1=\ker[xA+yB:P\otimes\mathbb C[x,y]_1
\to\overline T\otimes\mathbb C[x,y]_2].
\tag{2}
$$

The sufficient small-kernel target supplied by the parent branch is $\dim K_1\le2s+3$. The construction studied here uses actual exterior contractions of the same base tuple.

## Common-derivation layers

For $\xi\in W^*$, define the first layer

$$
\theta_{\xi,g}=\iota_\xi g_0
\qquad(g=a,b,c,d).
\tag{3}
$$

Its four degrees are exactly $2s,2s+1,2s+1,2s+2$, as required. Every degree-minus-one graded derivation of $\Lambda W$ is such a contraction. Thus (3) includes all first layers obtained by applying one common graded derivation to the base tuple.

The central Lefschetz map is an actual isomorphism

$$
D:E_{2s+1}\xrightarrow{\sim}E_{4s+1}.
\tag{4}
$$

Choose a representative of $u_a$ in (1), and define

$$
\sigma(u)=D^{-1}
\bigl(a_0u_a+b_0u_b+c_0u_c+d_0u_d\bigr).
\tag{5}
$$

Changing $u_a$ by a multiple of D changes $\sigma(u)$ by the same multiple of $a_0$. Since C is injective, $a_0\ne0$. Hence (5) defines a linear map

$$
\overline\sigma:P\longrightarrow E_{2s+1}/\mathbb Ca_0.
\tag{6}
$$

**Proposition.** Every layer (3) factors through this one map:

$$
\boxed{
\overline F_{\theta_\xi}(u)
=[(\iota_\xi D)\sigma(u)]\in\overline T.}
\tag{7}
$$

**Proof.** Contract the identity $D\sigma(u)=\sum_g g_0u_g$. Exterior Leibniz gives

$$
\sum_g(\iota_\xi g_0)u_g
=(\iota_\xi D)\sigma(u)+D\iota_\xi\sigma(u)
-\sum_g(-1)^{\deg g_0}g_0\iota_\xi u_g.
\tag{8}
$$

The second term vanishes modulo D. Every summand in the last term belongs to the same actual $CZ$, because contraction lowers the corresponding source degree by one. This proves (7). It is independent of the representative in (5): $(\iota_\xi D)a_0$ lies in $a_0E_{2s-1}\subset CZ$. $\square$

In particular,

$$
\boxed{\ker\overline\sigma
\subseteq\bigcap_{\xi\in W^*}\ker\overline F_{\theta_\xi}.}
\tag{9}
$$

The formula retains the actual symplectic power: $\iota_\xi D=s(\iota_\xi L_W)L_W^{s-1}$. No arbitrary rectangular map replaces either factor in (7).

The conclusion also survives adding coefficient terms that already act as zero in $\overline T$, including the relevant multiples of D and base-ideal terms. Such additions do not change the projected pencil.

## Uniform lower bound for this family

Put $K_s=\binom{6s+2}{2s}$. Then

$$
\dim P=\binom{6s+4}{2s}-1,
\qquad
\dim(E_{2s+1}/\mathbb Ca_0)=2K_s-1.
$$

The second identity uses $\binom{6s+2}{2s+1}=2\binom{6s+2}{2s}$. Consequently

$$
\dim\ker\overline\sigma
\ge\binom{6s+4}{2s}-2K_s.
\tag{10}
$$

For any two contractions $\xi_e,\xi_f$, equation (9) puts this space in $K_0$. Both $xK_0$ and $yK_0$ lie in $K_1$, with zero intersection. Thus

$$
\boxed{
\dim K_1\ge2\dim K_0
\ge2\left[\binom{6s+4}{2s}-2\binom{6s+2}{2s}\right].}
\tag{11}
$$

This bound is uniform in the actual injective base C and in the two chosen contractions.

For every $s\ge5$, consecutive binomial ratios give

$$
\frac{\binom{6s+4}{2s}}{K_s}
=\frac{6s+4}{4s+4}\frac{6s+3}{4s+3}
\ge2+\frac3{92}.
\tag{12}
$$

Indeed the two factors can be written
$3/2-1/(2s+2)$ and $3/2-3/(8s+6)$, so both increase with s; their lower endpoint yields the displayed rational bound. Therefore

$$
\dim K_1\ge\frac3{46}K_s.
\tag{13}
$$

Binomial unimodality gives $K_s\ge\binom{6s+2}{2}\ge18s^2$. Hence

$$
\boxed{\dim K_1\ge\frac{27}{23}s^2>2s+3
\qquad(s\ge5).}
\tag{14}
$$

The stronger lower bound (13) grows exponentially with s. The last elementary inequality follows, for example, from $s\ge5$, which gives $(27/23)s^2\ge(135/23)s>2s+3$.

This is a uniform obstruction to the whole common-derivation construction. It is not an estimate obtained from a finite exterior matrix, and it does not assert the same lower bound for independent actual coefficient layers.

## Remaining witness interface

The actual injective-base open is available by the pinned base-block theorem. The obstruction above applies to every point of that open, so selecting a different such base does not repair the common-derivation family. For $s\ge5$ these pencils also lie outside the inherited common-kernel-free open, by (9)–(12).

A successful explicit witness must therefore use first-layer directions that break the shared map (6), or prove that independent unrestricted layers reduce the kernel to the required size. Choosing contractions independently for different coefficient components does break the displayed common factorization, but no small-kernel theorem for that larger family is established here.

The unrestricted actual pencil still retains the same quotient $\overline T$ for both layers. No generic-pencil comparison, uniform upper bound for $\dim K_1$, or admissible witness with $\dim K_1\le2s+3$ is supplied by this branch. The contribution is the exact exterior factorization (7) and its uniform exclusion of a natural witness family.
