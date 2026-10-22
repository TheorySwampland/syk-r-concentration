# Top input of a square-zero exterior covariant

Date: 2026-10-22. Author: Lacia research team. Status: theoretical deduction, not independently reviewed. The unit entry was reread in full. No finite exterior-complex instance, numerical rank computation, or parameter enumeration was performed.

This note makes part of the [uniform square-zero parameterization](square-zero-odd-strength.md) quantitative at ambient dimension $3p$. The coefficient of a degree-$(p-2)$ input is a square-zero bivector. Its coefficient space is a star or a triangle. The triangle family and every star with at least two independent spokes have dimension strictly smaller than the linear-factor locus, independently of the multiplicity of the original parameterization. Rank-one stars whose residual pair has a positive-degree common factor are also excluded. The remaining top-input case is a rank-one star with a factorless zero-product pair; parameterizations using only lower-degree inputs also remain. No RC conclusion is asserted.

## Setup

Let $p\ge6$ be even and put $n=3p$. Let

\[
Z_p(V)=\{\alpha\in\Lambda^pV:\alpha^2=0\},
\qquad
L_p(V)=\{\alpha\in\Lambda^pV:\alpha\text{ has a linear factor}\},
\]

where zero belongs to $L_p(V)$. As established in [square-zero-odd-strength.md](square-zero-odd-strength.md),

\[
\ell_p:=\dim L_p(\mathbb C^{3p})
=\binom{3p-1}{p-1}+3p-1.
\tag{1}
\]

Fix one polynomial covariant in the all-point cover, and then fix its ordinary coefficient parameter. It becomes a weight-$p$ element $F$ of a free graded-commutative algebra over $\mathbb C$, with $F^2=0$. Inputs of degree $p$ vanish; a nonzero coefficient of an input of degree $p-1$ forces a linear factor. We therefore consider the next input degree, $p-2$.

Let $z_i$ be all input generators of that degree. They are even, and $2(p-2)>p$, so

\[
F=\sum_i z_i b_i+G,
\tag{2}
\]

where $G$ uses no $z_i$ and $b_i$ has weight $2$. The coefficients of $z_i^2,z_iz_j,z_i$ and the constant term in $F^2$ give

\[
b_i^2=0,\qquad b_ib_j=0,\qquad b_iG=0,\qquad G^2=0.
\tag{3}
\]

A weight-$2$ element is a linear combination of even degree-$2$ generators and products of degree-$1$ odd generators. Its square-zero identity eliminates the former part by reducing modulo the odd generators. Thus all $b_i$ are ordinary bivectors in the space of degree-$1$ generators.

## Bivector

**Lemma.** A linear space of bivectors with pairwise zero wedge products either has a common linear factor or is contained in $\Lambda^2U$ for a three-dimensional space $U$. If it has no common factor, its dimension is $3$ and it equals $\Lambda^2U$.

**Proof.** Each nonzero bivector is decomposable because its square is zero. If the coefficient space has dimension at most one, it has a common factor. Otherwise choose two independent members with planes $\langle x,y\rangle$ and $\langle x,z\rangle$. These planes intersect because the product is zero. Put $U=\langle x,y,z\rangle$.

If every member's plane contains $x$, there is a common factor. Otherwise a third plane meets the first two in distinct lines and is contained in $U$, while not containing $x$. Any further plane not contained in $U$ would have to meet the first two through the line $x$, and would then fail to meet that third plane. Hence all planes lie in $U$. A subspace of dimension at most two in $\Lambda^2U$ has a common factor, so the nonstar case is all of $\Lambda^2U$. $\square$

This argument compresses the number of top inputs to the dimension of their actual bivector coefficient space. It does not require a bound on the input multiplicities in the structural theorem.

## Triangle

Suppose the coefficient space is $\Lambda^2U$, with $\dim U=3$. In the free algebra, expand $G$ by its degree in these three degree-$1$ generators. An element annihilated by each of $xy,xz,yz$ has $U$-degree at least $2$. Thus

\[
\operatorname{ann}(\Lambda^2U)=(\Lambda^2U),
\qquad
F\in(\Lambda^2U).
\tag{4}
\]

Every such element has square zero automatically, since its square has $U$-degree at least $4$. On an actual $n$-dimensional space, the family for fixed $U$ has dimension

\[
3\binom{n-3}{p-2}+\binom{n-3}{p-3}.
\tag{5}
\]

The second term is the $U$-degree-$3$ part and must be included. Varying the three-plane adds $3(n-3)$, giving a dimension upper bound for the entire triangle family. If the three evaluated generators become dependent, a nonzero output has a linear factor; hence this parameter count covers every factorless triangle output.

At $n=3p$, subtracting this bound from (1) gives

\[
\begin{aligned}
\ell_p
-\left[3(3p-3)+3\binom{3p-3}{p-2}+\binom{3p-3}{p-3}\right]
&=\frac p{p-1}\binom{3p-3}{p-2}-6p+8\\
&\ge\frac{(3p-4)^2}{2}>0.
\end{aligned}
\tag{6}
\]

The inequality uses $\binom{3p-3}{p-2}\ge\binom{3p-3}{2}$. This arithmetic estimate holds for all $p\ge4$. The same triangle conclusion also applies at $p=4$: potential quadratic terms in the even degree-$2$ inputs vanish after reducing $F$ modulo its odd generators, leaving (2) with bivector coefficients.

## Star

Suppose the coefficient space is a star. Choose independent degree-$1$ generators $x,y_1,\ldots,y_r$ such that it is spanned by $xy_1,\ldots,xy_r$, and put $P=y_1\cdots y_r$. In a free exterior algebra on these generators, tensored with the remaining free graded-commutative algebra,

\[
\bigcap_{j=1}^r\operatorname{ann}(xy_j)=(x)+(P).
\tag{7}
\]

Indeed, modulo $x$, a monomial annihilated by every $y_j$ must contain every $y_j$. Consequently (3) gives

\[
G=xH+PD,
\qquad
F=xA+PD.
\tag{8}
\]

If $r>p$, the second term has excessive weight and vanishes, so the output has a linear factor. We may therefore assume $1\le r\le p$.

For a factorless finite-dimensional output, the evaluated $x,y_1,\ldots,y_r$ must remain independent. If the $y_j$ become dependent, then $P=0$ and $F=xA$. If $x=0$, the surviving product $PD$ has a linear factor or vanishes. If $x$ is nonzero and lies in the span of independent $y_j$, then $P$ is divisible by $x$. These cases all belong to $L_p$.

We can therefore work with an actual flag

\[
\langle x\rangle\subset E=\langle x,Y\rangle\subset V,
\qquad
\dim Y=r,
\qquad
V=\langle x\rangle\oplus Y\oplus T,
\]

and write $m=\dim T=3p-r-1$. Removing components of $D$ containing $Y$, absorbing its $x$-component into $xA$, and removing the irrelevant $x$-component of $A$ gives a unique normal form for each fixed choice of splitting and volume:

\[
\alpha=xA_Y+xh+Pd,
\tag{9}
\]

where

\[
\begin{gathered}
A_Y\in (Y)\cap\Lambda^{p-1}(Y\oplus T),\\
h\in\Lambda^{p-1}T,\qquad
d\in\Lambda^{p-r}T.
\end{gathered}
\]

Only the cross product $xh\cdot Pd$ can survive in $\alpha^2$. Since wedging with the nonzero volume $xP$ is injective on $\Lambda T$,

\[
\boxed{\alpha^2=0\quad\Longleftrightarrow\quad h\wedge d=0.}
\tag{10}
\]

In particular, retaining $G^2=0$ leaves a zero-product equation on $T$. It does not automatically eliminate $h$.

## Incidence

Put $a=p-1$ and $b=p-r$, and define

\[
I^*_{a,b}(T)=\{(h,d)\in\Lambda^aT\times\Lambda^bT:
d\ne0,\ h\wedge d=0\}.
\tag{11}
\]

The condition $d\ne0$ is necessary for a factorless output in (9). Including $d=0$ would reintroduce the whole linear-factor family and invalidate the strict bounds below.

The normal form has already removed the redundant $x$- and $Y$-components of $A,D$. Its free $A_Y$ dimension is

\[
\binom{3p-1}{p-1}-\binom m{p-1}.
\tag{12}
\]

The flag variety of $\langle x\rangle\subset E$ has dimension

\[
(3p-1)+r(3p-r-1)=(3p-1)+rm.
\tag{13}
\]

No choice of basis for $Y$ or of its volume adds a parameter: its scale is absorbed into $d$. Formula (9) is injective for a fixed splitting. Varying complements is merely a change of the local bundle coordinates. Thus, if $\mathcal S_r$ denotes the family of outputs in (9) with $d\ne0$ and $hd=0$ over all such flags,

\[
\dim\mathcal S_r
\le\ell_p+rm+\dim I^*_{a,b}(T)-\binom m{p-1}.
\tag{14}
\]

Possible additional fibers from different flags can only lower this bound. For $r=1$, the family is unchanged by choosing another line inside the two-plane $E$; one may save one further flag parameter. For $r=2$ and $h=0$, the carrier depends only on the three-plane $E$, saving two flag parameters and recovering the triangle count (5).

**Wedge-rank lemma.** For every nonzero $d\in\Lambda^bT$,

\[
\operatorname{rank}(d\wedge-:\Lambda^aT\to\Lambda^{a+b}T)
\ge\binom{m-b}{a}
=\binom{2p-1}{p-1}=:R_p.
\tag{15}
\]

Choose a nonzero $b$-coefficient of $d$ and split off its $b$-dimensional coordinate space $U_0$. On $\Lambda^a(T/U_0)$, projection of multiplication onto the component of $U_0$-degree $b$ is multiplication by that nonzero volume, hence injective. This also covers $b=0$, where $d$ is a nonzero scalar.

Applying (15) to the fibers of (11) gives

\[
\boxed{
\dim\mathcal S_r
\le\ell_p+rm+\binom m{p-r}-R_p.
}
\tag{16}
\]

More generally, if the allowed nonzero residual forms $d$ belong to a constructible family of dimension at most $D$, the same proof gives

\[
\dim\mathcal S_r(D)\le\ell_p+rm+D-R_p.
\tag{17}
\]

These bounds depend on the dimensions of actual exterior forms and flags, not on a polynomial parameterization's number of inputs.

## Rank stratum

The full incidence in (11) admits a stronger bound than counting its base and each kernel separately. Write

\[
A=\binom m{p-1},\qquad
B=\binom m{p-r},\qquad
C=\binom m p,
\qquad
\lambda_r=1-\frac BA-\frac BC.
\tag{18}
\]

**Lemma.** If $\lambda_r>0$, then

\[
\dim I^*_{p-1,p-r}(T)\le A-\lambda_rR_p.
\tag{19}
\]

**Proof.** Consider the trilinear exterior tensor

\[
\tau:\Lambda^{p-r}T\times\Lambda^{p-1}T\times\Lambda^pT
\longrightarrow\det T,
\qquad
\tau(d,h,k)=d\wedge h\wedge k.
\tag{20}
\]

The degrees sum to $m$. Choose an orthonormal basis of $T$ and normalize its volume to have norm one. Let $\|\tau\|^2=S$. Its Gram operator in each of the three slots is scalar: in the exterior basis, different basis vectors in one slot have disjoint coefficient supports, and each basis vector participates in the same number of ordered disjoint partitions of the index set. Thus the three slot Gram operators are respectively

\[
\frac SB I_B,\qquad \frac SA I_A,\qquad \frac SC I_C.
\tag{21}
\]

Consequently, if subspaces $U,K,J$ of these slots satisfy $\tau(U,K,J)=0$, then

\[
\frac{\dim U}{B}+\frac{\dim K}{A}+\frac{\dim J}{C}\le2.
\tag{22}
\]

To prove this, let $Q_1,Q_2,Q_3$ be the orthogonal projections on the corresponding dual tensor slots. They commute, their product kills $\tau$, and

\[
Q_1+Q_2+Q_3\le2I+Q_1Q_2Q_3.
\]

Taking the inner product with $\tau$ and applying (21) gives (22). This argument uses the restriction projections on the dual slots, so no identification of a complex representation with its dual as a complex-linear representation is required.

Now let $Y$ be an irreducible locally closed stratum of nonzero $d$ on which the matrix

\[
M_d:\Lambda^{p-1}T\longrightarrow(\Lambda^pT)^*,
\qquad M_d(h)(k)=\tau(d,h,k),
\]

has constant rank $\rho$. At a general smooth point $d\in Y$, set $K=\ker M_d$ and $J=\ker M_d^{\mathsf t}$. Differentiating a local kernel section along $Y$, then pairing with a left-kernel vector, gives

\[
\tau(T_dY,K,J)=0.
\tag{23}
\]

More explicitly, $M_dh(d)=0$ implies $M_{\dot d}h+M_d\dot h=0$; a left-kernel vector kills the second term. Constant rank ensures these local kernel sections exist and span the kernel at $d$.

The dimensions in (22) are therefore $\dim Y$, $A-\rho$, and $C-\rho$. It follows that

\[
\dim Y\le B\rho\left(\frac1A+\frac1C\right).
\]

The incidence over $Y$ is a kernel vector bundle of dimension $\dim Y+A-\rho$, hence at most $A-\lambda_r\rho$. The rank lower bound (15) gives $\rho\ge R_p$. Taking the maximum over the finitely many rank strata and their irreducible components proves (19). $\square$

## Star dimension

**Proposition.** For every even $p\ge6$ and every $2\le r\le p$,

\[
\boxed{
\dim\mathcal S_r
\le\ell_p+rm-\lambda_rR_p
\le\ell_p-\frac{p(p+2)}2
<\ell_p.
}
\tag{24}
\]

**Proof.** For fixed $p$, both ratios $B/A$ and $B/C$ decrease as $r$ increases: their consecutive ratios are respectively

\[
\frac{p-r}{2p-r},\qquad
\frac{p-r}{2p-r-1}.
\]

At $r=2$ one has

\[
\frac BA=\frac{p-1}{2p-1},\qquad
\frac BC=\frac{p}{2(2p-1)},
\qquad
\lambda_2=\frac p{4p-2}.
\]

Thus $\lambda_r\ge p/(4p-2)>0$ for all $r\ge2$. Combining (14) with (19) proves the first inequality in (24).

For the explicit gap, $r(3p-r-1)$ is increasing on $[2,p]$, so $rm\le p(2p-1)$. Also, for $p\ge6$,

\[
\begin{aligned}
R_p
&\ge\binom{2p-1}{4}\\
&=\frac{(2p-1)(2p-2)(2p-3)(2p-4)}{24}\\
&\ge(2p-1)\frac{5p^3}{36}
\ge5p(2p-1).
\end{aligned}
\]

The product inequality uses $2p-2\ge5p/3$, $2p-3\ge3p/2$, and $2p-4\ge4p/3$. Therefore

\[
\lambda_rR_p-rm
\ge\frac52p^2-p(2p-1)
=\frac{p(p+2)}2,
\]

which proves (24). $\square$

This excludes the entire multiple-spoke star family, including its high-support residual zero-product strata. No classification of those strata is needed.

## Common factor

For a rank-one star, the two residual degrees coincide, so $B=A$ in (18) and $\lambda_1<0$. The rank-stratum estimate therefore supplies no analogous positive gap. There is nevertheless a direct bound for all residual pairs sharing a positive-degree wedge factor.

Put $m=n-2=3p-2$, and write the rank-one normal form as

\[
\alpha=xyE+xh+yd,\qquad h,d\in\Lambda^{p-1}T.
\tag{25}
\]

If $h=AB$ and $d=AD$ with $\deg A=a$, then

\[
\alpha=A(xB+yD)+xyE
\tag{26}
\]

after harmless sign changes. For $a=1$, (26) is in the triangle carrier. For $a=p-1$, $h,d$ are proportional and (25) has a linear factor. Suppose $2\le a\le p-2$.

Choosing the two-plane $\langle x,y\rangle$ contributes $2m$ parameters. The family in (26), even without imposing $hd=0$, has dimension at most

\[
2m+\binom m{p-2}+\binom ma+2\binom m{p-1-a}.
\tag{27}
\]

Let $E_m=\binom m{p-2}$. On the integer interval $2\le a\le p-2$, the function

\[
f(a)=\binom ma+2\binom m{p-1-a}
\]

is discretely convex. Indeed, in the relevant range the successive ratios of the binomial sequence exceed $2$, so its first differences increase; reversing the index preserves discrete convexity. Its maximum is therefore at an endpoint. The endpoint bounds are

\[
f(2)<\binom m2+E_m,
\qquad
f(p-2)=E_m+2m\le E_m+\binom m2.
\]

Thus (27) is at most $2m+2E_m+\binom m2$. Write $A_L=\binom{m+1}{p-1}$, so $\ell_p=A_L+m+1$. Since

\[
\frac{E_m}{A_L}=\frac{p-1}{3p-1}<\frac13,
\]

the gap from $\ell_p$ is greater than

\[
\frac{A_L}{3}-\binom m2-m+1>0.
\tag{28}
\]

For the last inequality, $p\ge6$ gives $m\ge16$ and $A_L\ge\binom{m+1}{4}$; after canceling $m-1$, the sufficient inequality is $(m+1)m(m-2)>36(m+2)$, which holds throughout $m\ge16$.

Hence every rank-one star family whose residual pair has a positive-degree common wedge factor has dimension below $\ell_p$, irrespective of that factor's parity.

## Pencil restriction

Two further exclusions apply to the entire residual pencil of a rank-one star.

First, suppose some nonzero member of $\langle h,d\rangle$ has a linear factor. Changing the basis of $\langle x,y\rangle$, make that member $d=zD$, with $z\in T$. Then

\[
\alpha=xyE+xh+yzD.
\]

With distinguished line $\langle x\rangle$ and $Y=\langle y,z\rangle$, this is a rank-two star: the $z$-components of $h$ are absorbed into $A_Y$ in (9). Its whole image is therefore excluded by (24). A surviving pencil has no nonzero member with a linear factor, even when $h,d$ have no common factor.

Second, suppose some nonzero pencil member has essential support dimension at most $s\le2p-2$. Choose it as $d$. The family of such $d$ on $T$, with $m=3p-2$, has dimension at most

\[
s(m-s)+\binom s{p-1}.
\]

The flagged parameter count (17) already includes the choice of the pencil member. Consequently the gap below $\ell_p$ is at least

\[
R_p-\binom{2p-2}{p-1}-\bigl[m+s(m-s)\bigr]
\ge \operatorname{Cat}_p-3p^2>0,
\qquad
\operatorname{Cat}_p=\frac1{p+1}\binom{2p}p.
\]

Here $R_p-\binom{2p-2}{p-1}=\binom{2p-2}{p-2}\ge\operatorname{Cat}_p$ for $p\ge4$. Also, writing $1+s+(m-s)=3p-1$, the sum of pairwise products gives $m+s(m-s)\le(3p-1)^2/3<3p^2$. Finally, for $p\ge6$,

\[
\operatorname{Cat}_p
\ge\frac{\binom{2p}{5}}{p+1}
\ge\frac{11p^4}{126}
\ge\frac{22p^2}{7}>3p^2.
\]

The middle bound follows from $2p-1\ge11p/6$, $2p-2\ge5p/3$, $2p-3\ge3p/2$, $2p-4\ge4p/3$, and $p+1\le7p/6$. Thus every nonzero member of a surviving residual pencil has support dimension at least $2p-1$.

## Residual problem

When $h=0$, (9) lies in the automatic square-zero carrier

\[
x(Y)\Lambda^{p-2}V+P\Lambda^{p-r}V.
\tag{29}
\]

For $r=2$ this is the triangle carrier. The multiple-spoke theorem (24) covers both these automatic carriers and every residual $hd=0$ deformation of them. Thus containment in an automatic carrier is unnecessary for that exclusion.

In the rank-one case, proportional residual pairs $h=\lambda d$ give the literal factorization

\[
xyB+x\lambda d+yd=(y+\lambda x)(d-xB),
\]

so a factorless output requires $h,d$ to be linearly independent. After the common-factor bound, the remaining residual family is

\[
J_p(T)=\{(h,d)\in(\Lambda^{p-1}T)^2:
hd=0,\ h,d\text{ independent and satisfying the restrictions below}\},
\qquad \dim T=3p-2.
\tag{30}
\]

The restrictions are that $h,d$ have no positive-degree common wedge factor, and that every nonzero member of their pencil has no linear factor and has essential support dimension at least $2p-1$.

Changing the basis of $\langle x,y\rangle$ preserves this condition because $p-1$ is odd. Using the two-plane rather than the flagged line saves one parameter. Consequently the image dimension is at most

\[
2(3p-2)+\binom{3p-2}{p-2}+\dim J_p(T).
\tag{31}
\]

For example, a bound

\[
\dim J_p(T)\le\binom{3p-2}{p-1}-(3p-2)
\tag{32}
\]

would put this remaining image strictly below $\ell_p$. No such bound is proved here. The equation $hd=0$ is retained exactly by the normal form; it is not automatic for this remaining pair family.

This residual incidence is not merely an artifact of enlarging the family for an upper bound. Given any fixed finite pair $h,d$ with $hd=0$, express it in independent formal degree-$1$ generators of $T$. Its product is then identically zero in the free exterior algebra on those generators. Adding independent even degree-$(p-2)$ inputs with coefficients $xy_j$ produces a universal star covariant satisfying (3), whose specialization realizes (9). Thus the class of all such universal star maps contains these residual pairs.

The excluded factorless families and their closures have dimension below $\ell_p$ and cannot be a component containing the general point of $L_p$. The separate [moving-quotient theorem](moving-quotient-star-exclusion.md) supplies actual generic-cycle exclusions for several of these carriers; its conclusion is distinct from the component dimension estimates here. What remains includes the rank-one branch (30) and universal parameterizations whose highest used input degree is at most $p-3$. No component bound for that remaining union, and no new RC range, is proved here.
