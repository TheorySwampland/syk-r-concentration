# Relation socle and the charge window

Date: 2026-10-28. Status: complete algebraic deduction, awaiting independent review. No finite-instance enumeration or rank certificate is used. The universal RC proposition remains unresolved.

The [entry](../ENTRY.md) was read in full. This note uses the established [quadratic relation action](uniform-construction.md). It identifies which relation-kernel statement would prove concentration and why detection in the lower off-window degree alone would not suffice. The [derivation lifting argument](relation-detection.md) supplies a potential way to prove the required relation-kernel statement; its lifting hypothesis remains a separate requirement.

## Generic relation module

Let $K$ be the fraction field of the full coefficient ring, and write $H^p=H_C^p\otimes K$. The finite-dimensional graded space $H=\bigoplus_pH^p$ carries the action

$$
\kappa_r:H^p\longrightarrow H^{p+q},
\qquad
r\in\mathcal R=
\ker\left(\Lambda^2(\Lambda^qV)\longrightarrow\Lambda^{2q}V\right).
$$

All generators anticommute. Top-wedge duality gives a perfect pairing between $H^p$ and $H^{N-p}$, and the relation action satisfies

$$
\langle\kappa_rx,y\rangle
+(-1)^p\langle x,\kappa_ry\rangle=0
\quad
(x\in H^p,\ y\in H^{N-p-q}).
\tag{1}
$$

Define the relation socle and relation image by

$$
\Sigma^p=\bigcap_{r\in\mathcal R}\ker(\kappa_r:H^p\to H^{p+q}),
\qquad
I^p=\sum_{r\in\mathcal R}\kappa_r(H^{p-q}).
\tag{2}
$$

The intersection and sum can be taken over any finite basis of $\mathcal R$.

**Socle duality.** Equation (1) and perfect top-wedge duality induce a perfect pairing

$$
\Sigma^p\ \times\ \bigl(H^{N-p}/I^{N-p}\bigr)\longrightarrow K.
\tag{3}
$$

Indeed, an element of $H^p$ annihilates $I^{N-p}$ precisely when every $\kappa_r$ kills it. Thus the relation socle is dual to the quotient by the positive relation action, with the physical degrees reflected through $N/2$.

## Exact window criterion

Put

$$
L=\frac{N-q}{2},\qquad U=\frac{N+q}{2}.
$$

**Theorem.** The following conditions are equivalent:

1. $H^p=0$ whenever $p<L$ or $p>U$.
2. $\Sigma^p=0$ for every integer $p>U$.

**Proof.** The first condition immediately implies the second. Conversely, if $H$ has any nonzero degree above $U$, let $m$ be its largest nonzero physical degree. Every relation generator increases degree by the positive integer $q$, so every element of $H^m$ is in $\Sigma^m$. This contradicts the second condition. Therefore $H^p=0$ for $p>U$. Perfect top-wedge duality then gives $H^p=0$ for $p<L$. $\square$

No statement about complete reducibility, decomposition into individual strings, or existence of a preferred relation generator is needed. Exterior-algebra modules need not decompose into one-generator strings; the maximal-degree argument avoids that assumption.

For even $N$, this is an exact reformulation of RC. For odd $N$, it gives the closed-window assertion, including the zero-index residue. As specified in the input, the all-$N$ version of RC is equivalent to that all-$N$ closed-window assertion. Thus the stronger odd-dimensional formulation does not change the universal objective.

## Upper lifting target

The inherited [lower-gap theorem](../../syk-r-charge-concentration-2/output/RESULT.md#inherited-boundary) gives generic $H^j=0$ for $j\le q$ whenever $N>3q$. Duality gives

$$
H^j=0\qquad(j\ge N-q).
\tag{4}
$$

Consequently the exact window criterion only requires

$$
\boxed{\quad
\Sigma^p=0\qquad
\left(\frac{N+q}{2}<p\le N-q-1\right).
\quad}
\tag{5}
$$

Every degree in (5) satisfies the dimension inequality $N\ge p+q+1$. This is precisely the range of the first-order operator argument in [relation detection](relation-detection.md): a homogeneous polynomial representative $\alpha$ of coefficient degree $d$ in the common relation kernel defines a quotient derivation

$$
\phi_\alpha(D)=[\partial_D\alpha],
\qquad
F=\bigoplus_{k\ge0}\Lambda^{kq}V,
\qquad
\phi_\alpha:F\longrightarrow E/(C),
\tag{6}
$$

of physical degree $p-q$. If this particular derivation extends to a derivation of $E$, the argument gives

$$
(qd+N-p)[\alpha]=0.
\tag{7}
$$

The scalar is nonzero in the range (5), so the generic class vanishes.

It follows that proving this lifting statement for the derivative-origin derivations (6), in every degree in (5), would prove full closed-window concentration and hence the universal RC proposition. It is sufficient to lift the derivations arising from common-kernel classes. Surjectivity of the restriction map for every abstract quotient derivation is a stronger assertion and can encounter forced obstructions.

The generic-to-polynomial passage here is legitimate: the common kernel is the kernel of one map of finite graded coefficient modules, obtained by choosing a basis of $\mathcal R$. Localization commutes with that kernel. If it has nonzero generic rank, some homogeneous polynomial class in it remains nonzero after localization. Thus a theorem treating every such homogeneous class proves the required generic socle vanishing.

## First missing wall

At the first uniform wall,

$$
N=3q+3,
\qquad
L=q+\frac32,
\qquad
U=2q+\frac32.
$$

Equation (4) leaves exactly one upper degree in (5):

$$
p=2q+2=N-q-1.
\tag{8}
$$

Every relation action from that degree lands in $H^{3q+2}$, which is zero by (4). Therefore

$$
\Sigma^{2q+2}=H^{2q+2}\cong(H^{q+1})^*.
\tag{9}
$$

Thus the first wall is closed if the particular derivations (6) arising from $H^{2q+2}$ lift. Their physical degree is

$$
p-q=q+2.
\tag{10}
$$

The physical-degree $+1$ derivations arising from the lower defect $H^{q+1}$ address a different statement. Lifting those derivations eliminates its common relation kernel, but permits a nonzero lower class with a nonzero image in $H^{2q+1}$. That is detection of a defect, not vanishing of the defect. The upper target (8) is the one for which the common kernel is already the entire unknown cohomology group.

The [quotient derivation reduction](quotient-derivation.md) makes the cost of this upper lifting statement explicit. Its actual dual contraction kernel has a canonical residual copy of $H^{q+1}$. If $h$ is a degree-$(q+1)$ cycle and $\alpha$ is an upper cycle of coefficient degree $d$, the canonical residual tensor pairs with (6) as

$$
\left(d+\frac{q+1}{q}\right)\operatorname{top}(\alpha h).
\tag{11}
$$

Perfect duality makes this nonzero for some $h$ whenever $[\alpha]\ne0$. Thus the upper lifting obstruction already contains the complete unknown defect. A claim that the contraction kernel consists only of its elementary forced part would be equivalent to first-wall RC, rather than an independently weaker rank statement. The window criterion identifies the correct implication but does not remove this obstruction.

## Limitation of lower detection

There is an explicit symbolic family of finite graded relation modules demonstrating why lower detection, nilpotence, Euler characteristics, and duality alone cannot prove RC.

Fix any odd $q\ge3$ and $N=3q+3$. Take a four-dimensional space with basis in degrees

$$
\deg a=q+1,\qquad
\deg b=q+2,\qquad
\deg c=2q+1,\qquad
\deg d=2q+2.
\tag{12}
$$

Choose a nonzero linear functional $\ell:\mathcal R\to K$, and let

$$
\kappa_ra=\ell(r)c,
\qquad
\kappa_rb=\ell(r)d,
\qquad
\kappa_rc=\kappa_rd=0.
\tag{13}
$$

Every product of two relation actions is zero, so the required exterior-algebra relations hold. Give this space the degree-$N$ pairing

$$
\langle a,d\rangle=\langle d,a\rangle=1,
\qquad
\langle b,c\rangle=1,
\qquad
\langle c,b\rangle=-1,
\tag{14}
$$

with all other basis pairings zero. Since $a,d$ have even degree and $b,c$ have odd degree, this has exactly the top-wedge symmetry. A direct substitution verifies (1): for example,

$$
\langle\kappa_ra,b\rangle
+\langle a,\kappa_rb\rangle
=-\ell(r)+\ell(r)=0.
$$

The two pairs $(a,c)$ and $(b,d)$ lie in single residues, with their degrees separated by $q$. Each pair contributes zero to its residue Euler characteristic. This block can therefore be added to the concentrated profile without changing any index. It obeys the lower gap through $q$ and its dual upper gap from $2q+3$.

The lower off-window degree is nevertheless nonzero, and its common relation kernel is zero: some $\kappa_r$ sends $a$ to a nonzero multiple of $c$. The upper off-window vector $d$ is a socle element. Thus all the stated formal module conditions, together with perfect lower detection, still permit a cancelling defect pair and its dual.

The positive-degree ordinary exterior action may be taken to be zero on this added block, so the construction is also compatible with the known annihilation by exterior forms of degree at least $q$ and the anticommutation with vector multiplication. It is an abstract module construction, not cohomology of an actual generic exterior coefficient, and gives no counterexample to RC. Its role is to identify the implication that is missing from a lower-detection-only argument.

Finite coefficient-degree vanishing does not eliminate this formal example either. Over a polynomial coefficient ring, make the block free and place $a,b$ in coefficient degree $D+1$ and $c,d$ in coefficient degree $D$, for any chosen $D\ge0$. The relation maps then have the required coefficient degree $-1$. Multiplying the pairings (14) by one nonzero homogeneous polynomial of degree $2D+1$ makes the pairing homogeneous and perfect after localization. Choosing $D$ beyond any fixed cutoff retains every formal property just used. This construction does not impose the actual universal-cycle equations or full change-of-basis equivariance, which are precisely additional sources of information needed to rule it out.

## Remaining requirement

The exact all-parameter sufficient statement is upper relation-socle vanishing (5). The derivation method reduces it to lifting the specific derivative-origin quotient derivations in those degrees. At the first wall, only physical degree $q+2$ is needed, and the unknown group is already wholly in the socle.

The needed lifting is not proved here. The lower physical-degree extension theorem remains useful for understanding the relation action, but cannot substitute for the upper target. No new complete RC range follows from the formal string argument alone.
