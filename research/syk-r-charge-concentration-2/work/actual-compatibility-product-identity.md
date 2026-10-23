# Actual compatibility product identity

Date: 2026-10-23. Author: Lacia research team. Status: proved necessary identities for the actual common-column kernel on a generic coefficient open; not independently reviewed. The unit entry and [compatibility continuation](continuation-20261023-compatibility.md) were read in full. No finite exterior instance, numerical rank computation, or enumeration was used. Neither the remaining compatibility rank nor RC is excluded.

## Persistent actual family

Let $q=2s+3\ge5$, $\dim W=m=3q-1$, and $E=\Lambda W$. Fix the quartet $Q_1,\ldots,Q_4$, with $Q_1=\omega$ symplectic, and put

$$
H=\omega^{s-1}\in E^{q-5}.
$$

For a coefficient $\beta\in E^q$, retain the actual equations

$$
\beta a=0,\qquad c=Ha,\qquad
\beta b_i=Q_i c,
\qquad a\in E^{q+1},\quad b_i\in E^{q-2}.
\tag{1}
$$

The degrees of $a,c,H,Q_i$ are even, while those of $\beta,b_i$ are odd. Define

$$
k_{ij}=Q_i b_j-Q_j b_i\in E^q,
\qquad p_{ij}=b_i b_j\in E^{2q-4}.
\tag{2}
$$

In particular $\beta k_{ij}=0$. All equations and products below are literal exterior identities.

For fixed $H,Q_i$, the solutions $(a,b_1,\ldots,b_4)$ of (1) are the kernel of a matrix whose entries are linear or constant in $\beta$. Restrict coefficient space to its nonempty open of maximal matrix rank, intersected with the previously required generic opens. This kernel is a vector bundle: every solution in every fiber extends to a local regular section. Thus arbitrary coefficient differentiation is legitimate for every actual solution on this open. The lower-gap injection of $\beta$ on $E^{q-2}$ additionally makes each $b_i$ unique once $a$ is fixed.

For a constant direction $\eta\in E^q$, write $a_\eta,b_{i,\eta}$ for the derivatives of such a local section. Differentiating (1) gives

$$
\beta a_\eta=-\eta a,
\qquad
\eta b_i+\beta b_{i,\eta}=Q_iH a_\eta.
\tag{3}
$$

We use the elementary detection fact

$$
E^q z=0,\quad z\in E^d,\quad d\le m-q
\quad\Longrightarrow\quad z=0.
\tag{4}
$$

Indeed, a nonzero monomial coefficient of $z$ can be detected by a disjoint $q$-monomial. The degree condition will be checked at each use.

## Mixed product and product lift

**Theorem.** Every actual solution on the coefficient open above satisfies

$$
\boxed{a b_i=0,\qquad \beta p_{ij}=0,\qquad
\eta p_{ij}=H a_\eta k_{ij}\quad(\eta\in E^q).}
\tag{5}
$$

Here the first identity needs both signs in (3). Multiplying the second equation of (3) by $a$ gives

$$
\eta a b_i=Q_iH a a_\eta,
\tag{6}
$$

because $\beta a=0$ kills $\beta b_{i,\eta}a$. On the other hand, multiply the first equation of (3) by $b_i$ and use $\beta b_i=Q_iHa$:

$$
-\eta a b_i=\beta a_\eta b_i
=Q_iH a a_\eta.
\tag{7}
$$

Thus $2\eta a b_i=0$ for every $\eta$. Since $\deg(a b_i)=2q-1=m-q$, (4) proves $a b_i=0$. It immediately follows that

$$
\beta p_{ij}=\beta b_i b_j=Q_iH a b_j=0.
\tag{8}
$$

Differentiate the now established identity $a b_i=0$:

$$
a_\eta b_i+a b_{i,\eta}=0.
\tag{9}
$$

Multiplying the second equation of (3) by $b_j$, the oddness of $b_{i,\eta}$ and $b_j$ gives

$$
\beta b_{i,\eta}b_j
=-\beta b_jb_{i,\eta}
=-Q_jH a b_{i,\eta}
=Q_jH a_\eta b_i.
$$

Consequently

$$
\eta p_{ij}
=Q_iH a_\eta b_j-Q_jH a_\eta b_i
=H a_\eta k_{ij},
$$

as claimed.

If $\sum_{i<j}\lambda_{ij}k_{ij}=0$ at a particular fiber, then (5) implies

$$
\eta\sum_{i<j}\lambda_{ij}p_{ij}=0
\quad\text{for every }\eta\in E^q.
$$

The product sum has degree $2q-4\le m-q$, so (4) yields

$$
\boxed{\quad
\sum_{i<j}\lambda_{ij}k_{ij}=0
\quad\Longrightarrow\quad
\sum_{i<j}\lambda_{ij}p_{ij}=0.
\quad}
\tag{10}
$$

The coefficients $\lambda_{ij}$ are fixed only at the fiber under consideration; no extension or derivative of their relation is needed. Thus there is a well-defined linear map

$$
\operatorname{span}\{k_{ij}\}\longrightarrow
\operatorname{Ann}(\beta)^{2q-4},
\qquad k_{ij}\longmapsto p_{ij}.
\tag{11}
$$

## Closed primitive product and zero compatibility product

Differentiate $\beta b_i=Q_iHa$ and multiply by the literal $\beta$-cycle $k_{j\ell}$. The term $\beta b_{i,\eta}k_{j\ell}$ is zero, so (5) gives

$$
\eta b_i k_{j\ell}
=Q_iH a_\eta k_{j\ell}
=\eta Q_i p_{j\ell}.
$$

The difference $b_i k_{j\ell}-Q_i p_{j\ell}$ has degree $2q-2\le m-q$. Applying (4) gives

$$
b_i k_{j\ell}=Q_i p_{j\ell}.
\tag{12}
$$

Expanding the left side proves the literal Koszul identity

$$
\boxed{\quad
Q_i p_{j\ell}-Q_j p_{i\ell}+Q_\ell p_{ij}=0.
\quad}
\tag{13}
$$

Equivalently, $\delta_Qp=0$. The formula includes repeated indices, with the usual skew conventions. It also gives

$$
\boxed{k_{ij}b_\ell=-Q_\ell p_{ij}.}
\tag{14}
$$

Therefore every pair of compatibility forms has zero product:

$$
\begin{aligned}
k_{ij}k_{r\ell}
&=Q_r k_{ij}b_\ell-Q_\ell k_{ij}b_r\\
&=-Q_rQ_\ell p_{ij}+Q_\ell Q_r p_{ij}=0.
\end{aligned}
$$

Hence

$$
\boxed{\operatorname{span}\{k_{ij}\}\,
\operatorname{span}\{k_{ij}\}=0\quad\text{in }E.}
\tag{15}
$$

This last product has degree $2q>m-q$. It was proved from (14), rather than by an invalid use of (4). Ordinary generic-cycle product vanishing alone does not give (15) in dimension $3q-1$.

Since $\beta^2=0$ and $\beta k_{ij}=0$, the larger space $\mathbb C\beta+\operatorname{span}\{k_{ij}\}$ also has pairwise zero products. On the [four-quadric ideal-avoidance open](four-quadric-ideal-avoidance.md), this sum is direct. Thus compatibility rank five supplies a six-dimensional zero-product space containing $\beta$, while rank six supplies a seven-dimensional one.

## Rank-five consequence

In the surviving rank-five normal form, the unique relation is

$$
k_{12}+k_{34}=0.
$$

Its new literal consequence from (10) is

$$
\boxed{b_1b_2+b_3b_4=0.}
\tag{16}
$$

Multiplying (16) successively by each of the four odd forms $b_i$, whose squares are zero, proves

$$
\boxed{b_i b_j b_\ell=0\qquad\text{for all }i,j,\ell.}
\tag{17}
$$

These restrictions use the actual coefficient-dependent source cycle; they do not follow merely from the four-term relation among the $Q_i b_j$.

## Exact ambient deformation

Fix a pair $i,j$ and define

$$
\beta_t=\beta+t k_{ij},\qquad
c_t=c-t p_{ij}.
\tag{18}
$$

The same four primitives $b_\ell$ then satisfy, exactly for every scalar $t$,

$$
\beta_t b_\ell
=Q_\ell c+t k_{ij}b_\ell
=Q_\ell(c-tp_{ij})
=Q_\ell c_t.
\tag{19}
$$

Moreover $\beta_t c_t=0$. Indeed, $\beta c=0$, $\beta p_{ij}=0$, and $k_{ij}c=Ha k_{ij}=0$ by (5). Finally $k_{ij}p_{ij}=0$, either directly from odd squares or from (14). These are all coefficients of the quadratic expression $\beta_t c_t$.

At rank five this extends simultaneously to the entire compatibility space. Write $\mathcal K=\operatorname{span}\{k_{ij}\}$ and let $P:\mathcal K\to E^{2q-4}$ be the map (11). Triple-product vanishing gives $\mathcal K\,P(\mathcal K)=0$. Hence, for every $z\in\mathcal K$, the same primitives satisfy

$$
(\beta+z)b_\ell=Q_\ell\bigl(c-P(z)\bigr),
\qquad (\beta+z)\bigl(c-P(z)\bigr)=0.
$$

Thus the rank-five tuple has an exact five-parameter affine family of ambient division equations with fixed primitives and compatibility forms.

At $q=5$, $H=1$, so $a_t=c_t=a-tp_{ij}$ does give an exact actual source family. In higher degree, the deformation preserves the actual ambient division equations and cycle equation for $c_t$, but it has not been lifted to an actual source family: one must still find $a_t$ satisfying **both**

$$
c_t=Ha_t,
\qquad \beta_t a_t=0.
\tag{20}
$$

Membership of $c_t$ in the ambient image of $H$ alone does not establish the second condition, because multiplication by $H$ cannot be cancelled in the relevant degree. For example, if $p_{ij}=H\alpha$, the proposed linear lift $a_t=a-t\alpha$ still needs $\beta\alpha=0$ and $k_{ij}\alpha=0$. These two source conditions remain unresolved for $q\ge7$. Even at $q=5$, the exact family itself supplies no contradiction for rank five or six. No new RC range follows here.

## Boundary-invariant quotient

Let $\Pi:E^{2q-4}\to E^{2q-4}/H E^{q+1}$. Under a source boundary change $a'=a+\beta v$, $v\in W$, uniqueness of the division primitives gives $b_i'=b_i+Q_iHv$, and oddness gives $p_{ij}'=p_{ij}-Hk_{ij}v$. Thus $\Pi p_{ij}$ depends only on the source cohomology class. For $q\ge7$, put $n=\dim W/2=3s+4$. The Lefschetz decomposition shows that the quotient algebra $E/(\omega^{s-1})$ has top nonzero degree $n+(s-1)-1=2q-4$. Consequently $Q\Pi p_{ij}=0$ for every quadric $Q$ automatically: this annihilation cannot establish $\Pi p_{ij}=0$ or remove the source-lift obstruction.
