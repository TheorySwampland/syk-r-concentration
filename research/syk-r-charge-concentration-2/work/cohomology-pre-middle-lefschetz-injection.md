# Simultaneous Lefschetz injection before the middle

Date: 2026-10-27. Author: Lacia.

Status: simultaneous injection of all eligible boundary-quotient maps, awaiting independent review. It extends the degree-$(q+1)$ theorem to every starting degree from $q-1$ through the middle, with the same actual coefficient. The result does not establish the central crossing or strong Lefschetz on cohomology.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The argument uses the established uniform rank margin in [cohomology-middle-injection.md](cohomology-middle-injection.md#uniform-dimension-margin), without a further review of that unchanged calculation.

## Statement

Let

$$
q=2p+5,\qquad p\ge2,\qquad
\dim W=N=6p+12=2n,\qquad n=3p+6,
$$

and fix a symplectic form $L\in E^2$, where $E=\Lambda W$. Set $E^j=0$ when $j<0$. The odd coefficient is $\eta\in E^q$.

**Theorem.** There is a nonempty full coefficient open on which, simultaneously for all integers

$$
\boxed{a\ge q-1,\qquad \ell\ge1,\qquad a+2\ell\le n,}
\tag{1}
$$

the map on the entire boundary quotient is injective:

$$
\boxed{
L^\ell:E^a/\eta E^{a-q}
\hookrightarrow
E^{a+2\ell}/\eta E^{a-q+2\ell}.
}
\tag{2}
$$

The simultaneous assertion also holds on a nonempty open inside the primitive coefficient space $P_L^qW$. No cycle assumption is imposed on the source of (2).

In particular, restricting to cycles gives the same injection on $H_\eta$. After intersecting the full coefficient open with the ordinary lower-gap open, multiplication by $L$ is injective in every cohomological degree $a\le n-2$ and surjective in every degree $a\ge n$. The map from degree $n-1$ to degree $n+1$ is not covered.

## Actual quotient row

Put

$$
k=a-q\ge-1,\qquad d=k+2\ell.
$$

Condition (1) becomes

$$
d\le n-q=p+1.
\tag{3}
$$

Consider the row using the same actual coefficient:

$$
\mathscr R_{k,\ell,\eta}:
E^d/L^\ell E^k
\longrightarrow
E^{q+d}/L^\ell E^{q+k},
\qquad [c]\longmapsto[\eta c].
\tag{4}
$$

Every exterior degree in (4) is at or below $n$. Thus its source and target are the explicit Lefschetz quotients

$$
\begin{aligned}
S_{k,\ell}
&=\bigoplus_{i=0}^{\ell-1}L^iP_L^{d-2i}W,\\
Y_{k,\ell}
&=\bigoplus_{i=0}^{\ell-1}L^iP_L^{q+d-2i}W.
\end{aligned}
\tag{5}
$$

For $k=-1$, the lowest source primitive degree is one and the denominator in (4) is zero, so the same formula applies. For $k\ge0$, multiplication by $L^\ell$ identifies its denominator with exactly the source levels $i\ge\ell$ before quotienting.

We prove simultaneous generic injection of (4). This is stronger than merely excluding cycles in its source.

## Every source has a large coefficient slice

Restrict the coefficient in (4) to $P_L^qW$. For a nonzero source $c\in S_{k,\ell}$, define its actual coefficient map

$$
\mathscr M_c:P_L^qW\longrightarrow Y_{k,\ell},
\qquad \eta\longmapsto[\eta c].
$$

It satisfies the uniform bound

$$
\boxed{
\operatorname{rank}\mathscr M_c\ge
R_*:=\dim P^{2p+5}(\mathbb C^{4p+10})
\qquad(c\ne0).
}
\tag{6}
$$

First take a highest source in the $i$th summand of (5):

$$
c_i=L^ix_1\cdots x_h,\qquad h=d-2i\ge1,
$$

where the $x_j$ are independent isotropic basis vectors. Split off their $h$ symplectic pairs. The complementary symplectic space has dimension

$$
N-2h\ge N-2d\ge4p+10=2q.
$$

Choose a symplectic subspace $U$ of this complement of dimension exactly $2q$, and restrict $\eta$ further to its primitive middle space $P_U^q$. The product $\eta x_1\cdots x_h$ is primitive in $W$, has degree $q+h\le q+d\le n$, and depends injectively on $\eta$. Multiplication by $L^i$ stays within its Lefschetz string because its final degree $q+d$ is still at most $n$. Its target height is $i<\ell$, so it survives (5). This proves (6) at every highest source.

For an arbitrary source, the summands in (5) are pairwise inequivalent symplectic irreducibles. Choose its largest nonzero primitive degree. A generic symplectic translate makes the highest coordinate of that component nonzero, and a regular dominant one-parameter subgroup degenerates the source line to that highest line. Its highest weight strictly exceeds every weight of the smaller primitive degrees. The closed rank loci of the equivariant coefficient map are invariant, and rank cannot increase in this degeneration. Thus (6) holds for the original source as well. Mixtures of all quotient levels are included.

## One simultaneous coefficient open

The analytic margin in the preceding [middle injection proof](cohomology-middle-injection.md#uniform-dimension-margin) gives the stronger uniform inequality

$$
\boxed{R_*>\binom N{p+1}\qquad(p\ge2).}
\tag{7}
$$

To identify precisely the reused margin, that calculation bounds the ratio by

$$
\frac{R_*}{\binom N{p+1}}
>\frac{15}{2p+5}\left(\frac{3125}{2916}\right)^p>1.
$$

The last strict inequality follows uniformly from $p^2-31p+300>0$. No assertion about a numerical exterior instance enters this estimate.

By (3), the source dimension in (4) obeys

$$
\dim S_{k,\ell}\le\binom Nd\le\binom N{p+1}<R_*.
\tag{8}
$$

For a fixed projective source $[c]$, row vanishing imposes at least $R_*$ independent linear equations on the primitive coefficient by (6). Therefore the incidence of nonzero kernel sources has dimension at most

$$
\dim P_L^qW-R_*+\dim S_{k,\ell}-1
<\dim P_L^qW.
$$

Projection is proper because the source directions form a projective space. The bad image is closed and proper. This proves a nonempty primitive-coefficient open for each pair $(k,\ell)$ in (1).

There are finitely many such pairs, so their opens intersect in the irreducible primitive coefficient space. Each full-coefficient bad image is likewise closed and misses a primitive witness; their complements therefore also have nonempty intersection in $E^q$. This proves simultaneous injection of all rows (4), retaining one actual $\eta$ throughout.

## From the row to the boundary quotient

Suppose $L^\ell u=\eta c$, with $u\in E^a$ and $c\in E^d$. Row injection in (4) gives

$$
c=L^\ell v\qquad(v\in E^k).
$$

For $k=-1$ this means $c=0$. Since $L$ is even,

$$
L^\ell(u-\eta v)=0.
$$

Exterior Lefschetz injection on $E^a$ holds under (1), so $u=\eta v$. This proves (2), including its endpoint $a=q-1$, whose incoming boundary space is zero.

Multiplication by $L$ preserves both cycles and boundaries for the odd differential $\eta\wedge-$. Hence (2) restricts to cohomology. On the ordinary lower-gap open, $H_\eta^a=0$ for $a\le q-2$. Intersecting this with the full open above gives

$$
\boxed{
L:H_\eta^a\hookrightarrow H_\eta^{a+2}
\quad(a\le n-2).
}
\tag{9}
$$

Exterior top pairing descends to a perfect pairing $H_\eta^a\otimes H_\eta^{N-a}\to\mathbb C$, and the even operator $L$ is self-transpose under it. Duality therefore gives

$$
\boxed{
L:H_\eta^a\twoheadrightarrow H_\eta^{a+2}
\quad(a\ge n).
}
\tag{10}
$$

The same argument gives surjectivity for any positive power whose source degree is at least $n$. For the statement on the full cohomology, the ordinary gap is imposed in the full coefficient space; no intersection of that gap with the primitive coefficient family is inferred without proof.

## Central crossing and string scope

The exceptional map is

$$
L:H_\eta^{n-1}\longrightarrow H_\eta^{n+1}.
\tag{11}
$$

It cannot be supplied by the same boundary-quotient row. Exterior multiplication $L:E^{n-1}\to E^{n+1}$ is an isomorphism, so the target quotient of that row is zero, whereas its source quotient

$$
E^{p+2}/LE^p=P_L^{p+2}W
$$

is nonzero. Only the cycle equation can remove that remaining row kernel.

For clarity, the exact actual reduction of the crossing is

$$
\boxed{
\ker\bigl(L:H_\eta^{n-1}\to H_\eta^{n+1}\bigr)
\cong
\ker\left[
\eta L^{-1}\eta:E^{p+2}/LE^p
\longrightarrow E^{n+q-1}
\right].
}
\tag{12}
$$

Here $L^{-1}:E^{n+1}\to E^{n-1}$ is the actual exterior isomorphism inverse. The map on the right descends because $\eta L^{-1}\eta(Le)=\eta^2e=0$. Given $c$ in its kernel, $d=L^{-1}(\eta c)$ is a cycle with $Ld=\eta c$. Conversely every class in (11) arises this way. If $d=\eta e$ is a boundary, ordinary injection of $\eta$ in degree $p+2\le q-2$ gives $c=Le$; changing representatives has exactly this effect. This proves (12) with its actual boundary quotient.

On the full finite-dimensional graded cohomology, consider any decomposition into homogeneous cyclic strings for the nilpotent degree-two operator $L$. Equations (9)--(10) force every string of the parity of $n$ to begin at or below $n$ and end at or above $n$. In the other parity, a string must begin at or below $n+1$ and end at or above $n-1$; it may still end at $n-1$ or begin at $n+1$ if (11) fails.

Even a proof that (11) is an isomorphism would not by itself center every string around $n$. Perfect duality can pair two distinct strings whose degree intervals are reflections of one another. Consequently (9)--(12) do not imply strong Lefschetz, nondegeneracy of the secondary pairing restricted to the image of an earlier injection, or full RC. They provide simultaneous control of all pre-middle boundary quotients and isolate the exact remaining central map.

The companion [almost Lefschetz theorem](secondary-almost-lefschetz-injection.md), obtained in this batch by a stronger actual rank-stratum estimate, subsumes the injection range here and reaches one power before the mirror degree, for all symplectic forms simultaneously and all odd $q\ge5$. The present argument remains a separate direct proof using only the uniform coefficient-slice rank floor. The companion also proves a primitive-coefficient lower gap, so that its primitive and quotient opens can legitimately be intersected; that stronger input was not needed for (2).
