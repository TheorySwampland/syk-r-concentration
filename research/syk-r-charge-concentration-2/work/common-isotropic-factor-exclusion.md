# Common isotropic factor exclusion

Date: 2026-10-25. Author: Lacia research team. Status: a full actual-coefficient exclusion for a moving source family, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The source modules appearing in the [variable-generator theorem](variable-generator-source-exclusion.md) admit a stronger exclusion using the entire actual free coefficient block. Their source dimension is smaller than the uniform free-equation rank at every Lefschetz height. The generator identity remains useful, but its half-depth restriction is unnecessary for this family.

## Statement

Put

$$
q=2p+5,\qquad N=6p+12,\qquad n=3p+6,
\qquad H_0=X^p,
\tag{1}
$$

where $X$ is a fixed symplectic form on $W$. For $0\le h\le p-1$, set $t=p-h$. Choose an $X$-Lagrangian $\widetilde V\subset W$ and a subspace $F\subset\widetilde V$ of dimension $t+2$. If $\xi_F$ spans $\Lambda^{t+2}F$, consider the source space

$$
\mathscr S_{h,F,\widetilde V}
=X^h\xi_F\Lambda^{t-1}(\widetilde V/F)
\subset\Lambda^{2p+1}W.
\tag{2}
$$

The expression is independent of the lift from the quotient, since wedging by $\xi_F$ kills the ambiguity.

**Theorem.** For every $p\ge8$, equivalently every odd $q\ge21$, generic actual $\eta$ at $H_0=X^p$ satisfies

$$
\boxed{
\mathcal K_{H_0,\eta}\cap\mathscr S_{h,F,\widetilde V}=0
\quad\text{for every }0\le h\le p-1
\text{ and every such isotropic flag }F\subset\widetilde V.
}
\tag{3}
$$

The conclusion promotes to a nonempty open of full actual pairs $(H,\eta)$, with the source family (2) still defined using the fixed auxiliary $X$.

This is an exclusion for arbitrary residual forms in the displayed modules. No decomposability or small border length is imposed on the last factor in (2).

## Actual line equation

Choose a line $\ell=\mathbb Cx\subset F$ and work in the symplectic quotient $U=\ell^\perp/\ell$, of dimension $6p+10$. Put $m=3p+5$, let $L$ be its symplectic form, and write

$$
W=U\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad H_0=(L+xy)^p.
$$

The source in (2) is then $c=xa$, with

$$
a=L^h\xi_A b,
\quad A\subset V\subset U,
\quad \dim A=t+1,
\quad V\text{ Lagrangian},
\quad b\in\Lambda^{t-1}(V/A).
\tag{4}
$$

Decompose the same actual odd coefficient as

$$
\eta=\beta+x\alpha+y\delta+xy\varepsilon.
\tag{5}
$$

The output $d=H_0^{-1}(\eta c)$ is independent of $\alpha$ and $\varepsilon$, because their products with $c=xa$ vanish literally. Its component without $x,y$ is a nonzero scalar multiple of

$$
z=R_\delta(a)\in P_U^{2p+6}.
\tag{6}
$$

The remaining actual cycle equations are affine in the free coefficients, and the $\alpha$ part has linear map

$$
\boxed{
\Lambda^{2p+4}U\longrightarrow\Lambda^{4p+10}U,
\qquad\alpha\longmapsto\alpha z.
}
\tag{7}
$$

All right sides involving the fixed coefficient blocks and the other output components are retained. This is the actual free equation from the [joint critical analysis](joint-critical-normal-quadric.md#combination-with-the-actual-free-equation); only its $\alpha$ part is used here.

Work on the established simultaneous row-injective open from the [line-output exclusion](shifted-odd-row-factor-exclusion.md). On this open, $z=0$ for $c=xa$ would make $d$ divisible by $x$, forcing $c\in\mathbb C H_0x$. This forced source cannot belong to a nonzero space in (4): its even factor $L^p$ has Lagrangian weight zero, whereas $L^h\xi_A b$ has weight $2t>0$. Consequently every nonzero source considered here has $z\ne0$.

Restricting to this open does not reduce the validity of the free-coefficient dimension estimate. For each fixed source and the other coefficient blocks, it only removes points from the affine solution set of (7).

## Uniform free rank

For every nonzero $z\in\Lambda^{2p+6}U$, the multiplication map (7) has rank at least

$$
\boxed{R_p=\binom{4p+4}{2p+4}.}
\tag{8}
$$

Choose a nonzero coordinate of $z$. Restrict $\alpha$ to monomials on its coordinate complement, which has dimension $(6p+10)-(2p+6)=4p+4$. Projecting the products onto monomials containing the chosen coordinate gives an injective restricted map of dimension (8). This argument applies to the actual output, without replacing either occurrence of $\eta$.

For a fixed line and flag in (4), the source-space dimension is

$$
f_h=\binom{d_h}{t-1},
\qquad d_h=m-(t+1)=2p+4+h.
\tag{9}
$$

The source parameter is projective, so it costs $f_h-1$. Equation (7) therefore bounds the bad full-coefficient image, within the row-injective open, by codimension at least

$$
R_p-f_h+1.
\tag{10}
$$

There is no source-kernel dimension to add separately: the projective source in (10) already parametrizes every possible nonzero $a$ in the module.

Allowing the line, the Lagrangian in its quotient, and the subspace $A$ to move costs at most

$$
G_h=(N-1)+\frac{m(m+1)}2+(t+1)d_h.
\tag{11}
$$

This parametrization includes the auxiliary choice $\ell\subset F$ and therefore safely overcounts the intrinsic flags in (2). We obtain the coefficient-codimension bound

$$
\boxed{R_p-f_h+1-G_h}
\tag{12}
$$

for the bad image inside the established row-injective open.

## All-height inequality

For every $0\le h\le p-1$,

$$
f_h\le2^{d_h}\le2^{3p+3},
\tag{13}
$$

and

$$
G_h\le\frac{13}{2}p^2+\frac{57}{2}p+30.
\tag{14}
$$

For (14), the factor $(t+1)d_h=(p-h+1)(2p+4+h)$ decreases with $h$, so its maximum is attained at $h=0$.

The central-binomial estimate gives, for $p\ge2$,

$$
\begin{aligned}
R_p
&=\binom{4p+4}{2p+2}
\frac{(2p+2)(2p+1)}{(2p+3)(2p+4)}\\
&>\frac{2^{4p+3}}{4p+5}.
\end{aligned}
\tag{15}
$$

For $p\ge8$, one has $2^p>6(4p+5)$: it holds at the scalar endpoint $p=8$ and propagates immediately by doubling. Hence

$$
R_p>6\,2^{3p+3}.
\tag{16}
$$

The quadratic in (14) is less than $2^{3p+3}$ for $p\ge8$. The scalar endpoint is immediate, and its successive ratio is less than two, whereas the exponential increases by eight. Combining (13)--(16) yields

$$
\boxed{
R_p-f_h+1-G_h>4\,2^{3p+3}>0
\quad(p\ge8,\ 0\le h\le p-1).
}
\tag{17}
$$

These are uniform scalar inequalities, not calculations of individual exterior instances. The finitely many heights can be united without changing the dimension bound. Intersecting the resulting good set with the row-injective open proves (3).

## Full even-form promotion

Keep $X$ fixed. The isotropic flags in (2) form a projective parameter space. Multiplication by $X^h$ is injective in the residual degree $2t+1$: the Lefschetz condition is

$$
(2t+1)+h=2p-h+1\le n.
$$

Thus the source spaces form a vector bundle of the stated constant rank, and their projectivization is proper. On the middle-isomorphism open for the full $H$, the equation

$$
\eta H^{-1}(\eta c)=0
$$

defines a closed incidence with this source family. Its coefficient projection is closed and misses the witness at $H_0=X^p$ proved above. This gives the nonempty full-$(H,\eta)$ open asserted in the theorem.

The quantitative bound (17) was established inside the specialized row-injective open. No claim is made that this same codimension survives the full-$H$ promotion.

## Scope

The theorem covers the complete common-isotropic-factor family at every height, including modules whose remaining factor has unrestricted strength. It subsumes the half-depth source exclusion in the variable-generator note for this family; that note additionally supplies an exact ordinary-wedge model for the primitive row.

The hypothesis of a common isotropic factor of dimension $t+2$ is substantial. A near-maximal-thickness source from the severe dual-rank cone need not have such a factor, and no implication from small dual rank to this source geometry is asserted. The full secondary kernel and R-charge concentration remain open.
