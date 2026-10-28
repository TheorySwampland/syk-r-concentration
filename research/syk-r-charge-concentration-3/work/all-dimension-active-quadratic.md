# The active quadratic obstruction at a first failure

Date: 2026-10-28. Status: the translation and filtered-complex argument below are proved; independent review is pending. They extend the actual active quadratic criterion to any first failure in dimension. They do not prove its vanishing.

The unit [entry](../ENTRY.md) was read in full. The frozen [first-failure Cartan theorem](all-dimension-cartan-obstruction.md), [generator-gap law](generic-generator-gap.md), and [first-wall polynomial lift](third-generator-koszul.md) are used as inputs, without re-review. The purpose is to retain the actual cycle-dependent obstruction in every possible first failure, rather than identify the first uniform wall with the whole all-dimension problem.

## Actual hypotheses

Fix odd $q\ge3$. At a hypothetical first generic failure, the Cartan theorem gives

$$
N=2p+q+1,\qquad
\operatorname{supp}H_C\subseteq[p,p+q+1],
\qquad H_C^p\ne0,
\tag{1}
$$

and the only minimal-generator degrees are p, p+1, p+2, with both outer degrees nonzero. The known concentration range through $3q+2$ implies $p\ge q+1$ for an uncovered first failure.

The preceding dimension has generic closed-window support. Fixing a nonzero u and writing $C=Y+uB$ therefore gives $H_Y^j=0$ for $j<p$. The actual hyperplane module formula then makes

$$
u:H_C^p\longrightarrow H_C^{p+1}
\tag{2}
$$

injective: the source cokernel ends in $H_Y^{p-1}=0$, while the target cokernel at $uH_Y^p$ has incoming group $H_Y^{p-q+1}=0$. For generic C, injectivity at this fixed u implies injectivity for v in a nonempty open subset of V.

The argument below applies to any actual C satisfying (1), generic-vector injectivity (2), and $p\ge q+1$. The active-image conclusion additionally uses the full-generic identity $E^{\ge q}H_C=0$ and the three-degree generator bound.

## The quadratic quotient

Put $S=\operatorname{Sym}(V^*)$, let $\ell=\sum_i t_i e_i$, and write

$$
d=C\wedge-,\qquad D=\ell\wedge-.
$$

Define the explicit quadratic quotient

$$
\mathcal Q_C^{(p)}=
\frac{\ker[D:S_2\otimes H_C^{p+1}\to S_3\otimes H_C^{p+2}]}
{D(S_1\otimes H_C^p)}.
\tag{3}
$$

Then the general critical-socle isomorphism is

$$
\boxed{
\Theta_C:\operatorname{Soc}(H_C)^{p+q-1}
\xrightarrow{\ \sim\ }\mathcal Q_C^{(p)}.
}
\tag{4}
$$

For a socle class represented by x, choose an actual polynomial linear lift

$$
f\in S_1\otimes E^p,
\qquad df=Dx.
\tag{5}
$$

The map is $\Theta_C([x])=[Df]$. Indeed $dDf=DDf=0$, and changing f changes $Df$ by the denominator in (3). Changing x by a boundary permits the corresponding change $f\mapsto f-Da$, leaving $Df$ unchanged. Thus the formula retains the actual incoming quotient and is canonical on cohomology.

## Why no other differential interferes

Use the actual filtered complex $(S\otimes E,d+D)$ with descending polynomial filtration. Give a t-variable weight q−1 and a vector of V weight one. The explicit conjugacy in [the generator-gap note](generic-generator-gap.md#actual-weighted-koszul-normal-form) identifies its homology with one residue-field class at total weight N. The filtration is finite in each total-weight component, so its spectral sequence converges in each degree.

The first page is $S\otimes H_C$; its first differential is D. Write

$$
\mathcal B_j^r=
\frac{\ker[D:S_j\otimes H_C^r\to S_{j+1}\otimes H_C^{r+1}]}
{D(S_{j-1}\otimes H_C^{r-1})}
\tag{6}
$$

for the second page. A later differential $d_k$ raises polynomial degree by k and changes physical degree by

$$
q-k(q-1).
\tag{7}
$$

The source of (4) is $\mathcal B_0^{p+q-1}$; the target is $\mathcal B_2^{p+1}$. Their $d_2$ is the actual lift formula (5), up to a common sign convention.

No differential can enter the source, since its polynomial degree is zero. For $k\ge3$, an outgoing differential would have physical target degree at most

$$
p+q-1+q-3(q-1)=p-q+2<p,
$$

so it vanishes by (1). Thus the kernel of this $d_2$ survives to the final page. Its total weight is $p+q-1$, which differs from $N=2p+q+1$, so the kernel is zero.

No differential with $k\ge3$ can enter the target, since its polynomial degree is only two. Its outgoing $d_2$ has physical target degree $p+3-q$. For $q\ge5$ this is below p. For $q=3$ it is p, but all groups $\mathcal B_j^p$ vanish: generic-vector injectivity (2) makes D injective over the polynomial domain on every $S_j\otimes H_C^p$, and there is no lower physical cohomology. Every outgoing $d_k$ with $k\ge3$ again lands below p.

Consequently the cokernel of the same $d_2$ also survives to the final page. Its total weight is $p+2q-1$. Equality with N would require $p=q-2$, excluded by the stated $p\ge q+1$ range. Therefore the cokernel is zero. This proves (4) for every odd q, including the cubic case, without assuming the vanishing of unspecified higher transfer maps.

This is a statement about the filtered actual principal complex. It does not replace a cohomology map by a projective BGG pushforward or assume a free flag for a transferred differential module.

## The image that detects a defect

For full generic coefficients define

$$
A=H_C^p,
\qquad T=G(H_C)^{p+2},
\qquad
S_{\mathrm{act}}=E^{q-1}A.
\tag{8}
$$

Since $E^{\ge q}H_C=0$,

$$
S_{\mathrm{act}}\subseteq\operatorname{Soc}(H_C)^{p+q-1}.
$$

The top cohomology degree is $p+q+1=N-p$. The generators in degrees p and p+1 cannot reach it, because doing so would require exterior actions of degree at least q. Hence

$$
H_C^{p+q+1}=E^{q-1}T.
\tag{9}
$$

If every $(q-1)$-form kills $a\in A$, then a pairs trivially with (9), so a=0 by perfect top-wedge duality. The collective action is therefore faithful. Define

$$
Q_{\mathrm{act}}=\Theta_C(S_{\mathrm{act}})\subseteq\mathcal Q_C^{(p)}.
$$

Then

$$
\boxed{
Q_{\mathrm{act}}=0
\quad\Longleftrightarrow\quad
S_{\mathrm{act}}=0
\quad\Longleftrightarrow\quad
H_C^p=0.
}
\tag{10}
$$

The last condition contradicts the hypothesized bottom in (1). Thus a uniform theorem annihilating this actual active subspace for every possible first failure would establish all-dimension RC by the first-failure reduction.

Equation (10) does not claim that one even form acts injectively. It also does not require the entire socle or the entire quotient (3) to vanish. In a concentrated even-dimensional module with bottom p+1, generators in p+2 can remain, so their dual critical socle is not itself an RC defect.

## Full coefficient representatives

Let $\alpha(C)$ be an actual rational or polynomial generic cycle section of physical degree p, and let $B\in E^{q-1}$ be independent of C. Coefficient differentiation gives

$$
C\partial_{vB}\alpha=-(vB)\alpha=-v(B\alpha).
$$

Thus the lift for $x=B\alpha$ in (5) is $f(v)=-\partial_{vB}\alpha$, and the exact active representative is

$$
\boxed{
\Theta_C([B\alpha])
=[-\ell\,\partial_{\ell B}\alpha]
\in\mathcal Q_C^{(p)}.
}
\tag{11}
$$

Every derivative is taken in the full actual q-form coefficient space. The physical B is fixed during differentiation; replacing it by a coefficient-dependent Jacobian direction requires the corresponding product-rule correction. The class in (11) is independent of the section and representative through the canonical construction (4), while the displayed lift itself need not be independent of them.

The open task is a cycle-specific identity forcing (11) to lie in $D(S_1\otimes H_C^p)$ for all actual bottom classes and all B, or a genuine generic class showing that this fails. The [coefficient-integrability note](active-cycle-integrability.md) and [actual product geometry note](active-cycle-product-geometry.md) examine additional restrictions; neither is substituted for the vanishing in (10).
