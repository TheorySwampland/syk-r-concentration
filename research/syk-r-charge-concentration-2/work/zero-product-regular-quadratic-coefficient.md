# Regular quadratic coefficient of a zero-product pair

Date: 2026-10-22. Author: Lacia research team. Status: theoretical deduction, not independently reviewed. The unit entry was reread in full. No finite exterior-complex instance, numerical rank computation, or parameter enumeration was performed.

This note gives quantitative exclusions for part of the remaining rank-one incidence in [square-zero-top-input.md](square-zero-top-input.md). A degree-$(q-2)$ input whose coefficient has a nonzero free even quadratic part forces the zero-product pair into a family of dimension strictly smaller than the required bound. In the residual pure-bivector case, the same conclusion holds whenever an evaluated coefficient pencil contains a member of rank at least six. An exact generic-pencil formula also identifies its non-Koszul quotient. The matrix identities here differ from the pairwise square-zero bivector identities used for stars and triangles.

The subsequent [independent quadratic-pencil theorem](zero-product-quadratic-pencil.md) removes the rank hypothesis when the zero-product equation is retained. The rank-six theorem here remains a stronger bound for the linear relation space itself, without imposing that quadratic equation.

The proportional-column alternatives are treated by the later [common quadratic-annihilator theorem](zero-product-common-quadratic-annihilator.md), for odd $q\ge5$, and [one-quadratic-annihilator theorem](zero-product-one-quadratic-annihilator.md), with its full moving-family conclusion for odd $q\ge7$.

## Setup

Let $q\ge5$ be odd, let $V$ have dimension $n=3q+1$, and put

\[
M=\binom nq.
\]

We study independent pairs $(h,d)\in(\Lambda^qV)^2$ with $h\wedge d=0$. The desired bound for the remaining incidence is $M-n$.

Consider a universal pair of weight-$q$ covariants in the free graded-commutative algebra from the [all-point parameterization](square-zero-odd-strength.md). Fix its ordinary coefficient parameter, so all scalar coefficients lie in $\mathbb C$. Every generator of weight $q-2$ is odd. Since $2(q-2)>q$, the two outputs have expansions

\[
h=\sum_i z_i B_i+H,
\qquad
d=\sum_i z_i C_i+D,
\tag{1}
\]

where $H,D$ use none of the $z_i$, and $B_i,C_i$ have weight $2$.

A weight-$2$ coefficient is a linear combination of free even degree-$2$ generators and wedge products of degree-$1$ odd generators. Call it **regular quadratic** when the first part is nonzero. Such a coefficient is a nonzerodivisor in the universal algebra: an invertible linear change among the even degree-$2$ generators, followed by a shift by a pure bivector, makes it one free polynomial variable. This terminology concerns the universal algebra; it is not a claim that multiplication by an evaluated finite-dimensional two-form is injective.

## Reduction

**Lemma.** Suppose at least one coefficient in (1) is regular quadratic. After a finite choice of swapping the outputs and a scalar shear of the pencil, an independent pair with no positive-degree common wedge factor has the form

\[
h=B\wedge G+R,
\qquad
d=c\wedge G,
\qquad
c\wedge R=0,
\tag{2}
\]

where $B,c$ have degree $2$, $G$ has odd degree $q-2$, and $R$ has degree $q$. In the universal algebra, $c$ is a pure bivector in the degree-$1$ generators.

**Proof.** Swap the outputs if necessary and choose one top generator $z$ whose coefficient in $h$ is regular quadratic. Use the algebra automorphism described above to make that coefficient a free even variable $u$. Write the coefficient of $z$ in $d$ as $a u+c$, where $a\in\mathbb C$ and $c$ is independent of $u$. Replace $d$ by $d-a h$. This preserves $hd=0$ because $h^2=0$ for odd $q$.

We now have

\[
h=z u+H,\qquad d=z c+D,
\]

with $H,D$ independent of $z$ and $c$ independent of $u$. The coefficient of $z$ in $hd=0$ is

\[
uD=cH.
\tag{3}
\]

Divide the polynomial $H$ by $u$:

\[
H=uT+H_0,
\]

where $H_0$ is independent of $u$. Taking the constant term in $u$ in (3) gives $cH_0=0$. Since multiplication by $u$ is injective in the universal algebra, the remaining part gives $D=cT$. Therefore, with $G=z+T$,

\[
h=uG+H_0,\qquad d=cG,\qquad cH_0=0.
\tag{4}
\]

If $c=0$, the pair is dependent. If $c$ has a nonzero free even quadratic part, it too is a nonzerodivisor, so $H_0=0$ and both outputs share the positive-degree factor $G$. Those possibilities are excluded in the remaining incidence. Otherwise $c$ is a pure bivector, and evaluating (4) gives (2). Other top generators may occur in $T,H_0$; the argument neither omits them nor assumes a classification of the full coefficient matrix. $\square$

The pair in (2) has zero product automatically: $G^2=0$ and $cR=0$. No regular-sequence assertion for two evaluated exterior forms is used.

## Dimension

Let $\mathcal F_q(V)$ be the family of independent ordered pairs which, after a choice of pencil basis, have the form (2). This family includes every pair in the lemma, regardless of the number of generators in its original parameterization.

**Proposition.** For $n=3q+1$ and odd $q\ge5$,

\[
\dim\mathcal F_q(V)
\le M-\binom{n-2}{q}+\binom n{q-2}+2\binom n2
<M-n.
\tag{5}
\]

**Proof.** For every nonzero $c\in\Lambda^2V$,

\[
\operatorname{rank}(c\wedge-:\Lambda^qV\to\Lambda^{q+2}V)
\ge\binom{n-2}{q}.
\tag{6}
\]

Choose a nonzero two-index coefficient of $c$ and split off that coordinate two-plane. On $\Lambda^q$ of its complement, projection of multiplication to two-plane degree $2$ is multiplication by a nonzero volume, hence injective. Thus the allowable $R$ in (2) have dimension at most $M-\binom{n-2}{q}$.

The basis change must be included when counting ordered pairs. Up to swapping the outputs, every change of basis of a pair (2) can be absorbed into parameters in the form

\[
h=BG+R,\qquad d=cG+a h,
\qquad cR=0,
\quad a\in\mathbb C.
\tag{7}
\]

Indeed, choose an output whose coefficient of the old $R$ is nonzero and eliminate the $R$ coefficient from the other output by a shear. Scaling the resulting $R,B,c$ preserves $cR=0$.

The domain of (7) has dimension at most

\[
2\binom n2+\binom n{q-2}
+M-\binom{n-2}{q}+1.
\]

Independence forces $G\ne0$ and $cG\ne0$. Every fiber therefore contains the one-dimensional scaling orbit

\[
(B,c,G,R,a)\longmapsto
(t^{-1}B,t^{-1}c,tG,R,a),\qquad t\in\mathbb C^*.
\]

Subtracting this fiber dimension cancels the shear parameter and gives the first inequality in (5).

It remains to prove

\[
\binom{n-2}{q}-\binom n{q-2}>n^2,
\tag{8}
\]

since $2\binom n2+n=n^2$. At $n=3q+1$,

\[
\frac{\binom n{q-2}}{\binom{n-2}{q}}
=\frac{3q}{2q}\,
\frac{3q+1}{2q+1}\,
\frac q{2q+2}\,
\frac{q-1}{2q+3}
<\frac9{16}.
\]

Put $m=n-2\ge14$. Binomial monotonicity gives $\binom m q\ge\binom m4$, and

\[
\frac{\binom m4}{\binom m2}
=\frac{(m-2)(m-3)}{12}\ge11.
\]

Consequently

\[
\begin{aligned}
\binom{n-2}{q}-\binom n{q-2}
&>\frac7{16}\binom m q\\
&\ge\frac{77}{16}\binom m2
>3\binom m2
>(m+2)^2=n^2.
\end{aligned}
\]

The last inequality follows from $m(m-11)>8$ for $m\ge14$. This proves (8) and (5). $\square$

## Remaining coefficient

The preceding result removes every remaining universal pair that uses a regular quadratic coefficient in (1). Therefore a dimension-competitive pair using degree-$(q-2)$ inputs must have

\[
B_i,C_i\in\Lambda^2L,
\]

where $L$ is the space of degree-$1$ odd generators. Expanding $hd=0$ gives exactly

\[
\begin{gathered}
B_i\wedge C_j=B_j\wedge C_i\qquad(i<j),\\
B_iD=C_iH\qquad\text{for all }i,\\
HD=0.
\end{gathered}
\tag{9}
\]

There is no relation from $z_i^2$, because $z_i$ is odd. In particular (9) does not assert $B_i^2=C_i^2=0$ or pairwise zero products inside the separate coefficient spaces. The star-or-triangle classification from the even square-zero problem therefore cannot be applied directly.

For a chosen column $(B,C)$, the remaining equations include $BC_i=CB_i$ and $BD=CH$. More strongly, the complete outputs themselves satisfy

\[
B_i d=C_i h\qquad\text{for every }i.
\tag{10}
\]

Indeed, the coefficient of each $z_j$ in $B_i d-C_i h$ vanishes by the first equation of (9), and its constant term vanishes by the second. Thus (10) controls every residual translation, not merely the linear family obtained by varying the top inputs.

## Generic quadratic pencil

Write $E=\Lambda V$. For a pair of actual two-forms $(B,C)$, define

\[
\mathcal R_q(B,C)
=\{(h,d)\in E_q^2:Bd=Ch\}.
\tag{11}
\]

The Hilbert-series theorem of Boij–Lundqvist, [*On the Hilbert series of ideals generated by powers of general linear forms*, arXiv:2608.22823v1, Corollary 5.6](https://arxiv.org/html/2608.22823v1#S5), gives the following formula for two generic quadratic forms in an exterior algebra on even $n$ generators:

\[
\dim(E/(B,C))_s
=\sum_{k\ge0}\left[
\binom n{s-k\delta}
-2\binom n{s-2-k\delta}
+\binom n{s-4-k\delta}
\right],
\qquad \delta=n-2s+4,
\tag{12}
\]

in the relevant range $s\le n/2$, with out-of-range binomial coefficients zero. The source deduces the exterior result from its Theorem 5.5 and the earlier equivalence for generic exterior quadratics. Here $n=3q+1$ is even and $s=q+2\le n/2$. Then $\delta=q+1$, so only $k=0,1$ contribute, and the $k=1$ contribution is $n$. Consequently,

\[
\dim(E/(B,C))_{q+2}
=\binom n{q+2}-2M+\binom n{q-2}+n.
\tag{13}
\]

The image of $(h,d)\mapsto Bd-Ch$ is $(B,C)_{q+2}$. Subtracting its dimension from $2M$ gives

\[
\boxed{\dim\mathcal R_q(B,C)=\binom n{q-2}+n.}
\tag{14}
\]

Let $\mathcal U_q\subset(E_2)^2$ be the nonempty open stratum on which (14) holds. The incidence of $(B,C)\in\mathcal U_q$ and $(h,d)\in\mathcal R_q(B,C)$ has dimension at most

\[
2\binom n2+\binom n{q-2}+n<M-n.
\tag{15}
\]

This bounds its image in $E_q^2$ and hence, by (10), the entire family of outputs admitting a coefficient column in $\mathcal U_q$. Imposing $hd=0$, independence, or the factor restrictions can only reduce this dimension. No bound on the number of top inputs or residual parameters is needed.

For the strict inequality, observe that

\[
\frac{\binom n{q-2}}{M}
=\frac{q(q-1)}{(2q+2)(2q+3)}<\frac14.
\]

Since $n\ge16$ and $4\le q<n/2$,

\[
\begin{aligned}
M-\binom n{q-2}
&>\frac34M
\ge\frac34\binom n4\\
&=\frac{(n-2)(n-3)}{16}\binom n2
>3\binom n2
>n(n+1).
\end{aligned}
\]

The final inequality holds for $n>5$. This is exactly the rearrangement of (15).

For a generic column, $B$ is symplectic, so multiplication by $B$ is injective on $E_{q-2}$. The Koszul subspace

\[
\{(BG,CG):G\in E_{q-2}\}\subset\mathcal R_q(B,C)
\]

therefore has dimension $\binom n{q-2}$. Formula (14) shows that the quotient by this subspace has dimension $n$, not zero. Thus even this favorable pencil is not Koszul-exact in the degree at issue; pencil injectivity cannot be substituted for a syzygy theorem.

## High-rank quadratic pencil

The generic open condition can be replaced by a uniform rank hypothesis.

**Proposition.** Let $B,C\in\Lambda^2V$ be independent, and suppose some member of their pencil has rank at least $2q+2$. Then

\[
\dim\mathcal R_q(B,C)<M-n^2.
\tag{16}
\]

Consequently, the union of these relation spaces over all such ordered coefficient pairs has dimension strictly less than $M-n$.

**Proof.** First suppose $\operatorname{rank}B=2r\ge2q+2$. Split

\[
V=U\oplus Z,\qquad \dim U=2r,\quad \dim Z=z=n-2r,
\]

with $B$ symplectic on $U$. Symplectic Lefschetz injectivity, degree by degree in $Z$, shows that $B:E_q\to E_{q+2}$ is injective. Thus

\[
\dim\mathcal R_q(B,C)=M-\operatorname{rank}\overline C,
\qquad
\overline C:E_q\longrightarrow E_{q+2}/BE_q.
\tag{17}
\]

We keep $B$ fixed throughout the following degeneration. The class of $C$ modulo $\mathbb CB$ belongs to

\[
\bigl(\Lambda^2U/\mathbb CB\bigr)
\oplus(U\otimes Z)\oplus\Lambda^2Z.
\]

Scaling $Z$ and rescaling the whole class isolates its highest nonzero $Z$-degree component. Each displayed summand is an irreducible representation of $\operatorname{Sp}(U)\times\operatorname{GL}(Z)$ when nonzero. A projective orbit closure contains its highest-weight line, by the Borel fixed-point theorem. Hence further transformations preserving $B$ degenerate the nonzero class to one of

\[
z_1z_2,\qquad u_1z_1,\qquad u_1u_2,
\tag{18}
\]

where $u_1,u_2$ are independent isotropic vectors in $U$. Adding a multiple of $B$ to $C$ and rescaling $C$ do not change $\operatorname{rank}\overline C$. Rank can only fall at these limits, so it suffices to lower-bound the three displayed cases. This argument concerns ordinary finite-dimensional coefficient forms, with no genericity assumption on their base parameters.

For $C=z_1z_2$, remove these two radical variables. The rank is the degree-$q$ dimension of the remaining exterior algebra modulo $B$, namely

\[
R_0=\binom{n-2}{q}-\binom{n-2}{q-2}.
\tag{19}
\]

For $C=u_1z_1$, write $B=u_1v_1+B'$ with $B'$ symplectic on the other $2r-2$ variables of $U$. On symplectic source degree $a\le q$, multiplication by $u_1$ into $\Lambda U/(B)$ has rank

\[
\binom{2r-1}{a}-\binom{2r-1}{a-2}.
\]

Indeed, in $By=u_1x$ the $u_1$-free coefficient gives $B'y_0=0$ with $\deg y_0=a-1\le r-2$, hence $y_0=0$. The remaining equation says exactly that $x$ is a multiple of $B'$ after removing $u_1$. Convolution with the remaining $z-1$ radical variables gives (19) again.

For $C=u_1u_2$, write

\[
B=u_1v_1+u_2v_2+B',
\]

where $B'$ is symplectic on the remaining $2r-4$ variables. In symplectic source degree $a\le r-3$, compare the coefficients of $u_1,u_2$ in $By=u_1u_2x$. Lefschetz injectivity of $B'$ forces the $u$-degree-zero and $u$-degree-one coefficients of $y$ to vanish. The last coefficient says exactly that $x$ is a multiple of $B'$ in the exterior algebra on the other $2r-2$ variables. Thus the rank on this degree is

\[
\binom{2r-2}{a}-\binom{2r-2}{a-2}.
\tag{20}
\]

If $r\ge q+3$, every relevant $a\le q$ satisfies that condition, and convolution with $\Lambda Z$ gives (19). The two boundary values require only one radical degree each. For $r=q+1$, take radical degree $q-3=z-2$, so $a=3$. For $r=q+2$, take radical degree $q-4=z-1$, so $a=4$. Formula (20) gives

\[
\begin{aligned}
r=q+1:\quad
\operatorname{rank}\overline C
&\ge \binom{q-1}{2}\left[\binom{2q}{3}-\binom{2q}{1}\right]
=\frac{q(q-1)(q-2)^2(2q+1)}3,\\
r=q+2:\quad
\operatorname{rank}\overline C
&\ge(q-3)\left[\binom{2q+2}{4}-\binom{2q+2}{2}\right]
=\frac{(q-3)(q+1)(2q+1)(2q+3)(q-2)}6.
\end{aligned}
\tag{21}
\]

Both quantities exceed $24q^2$ uniformly for $q\ge5$. For the first, use $(q-1)/q\ge4/5$, $q-2\ge3$, and $2q+1\ge11$; for the second, use $q-3\ge2$, $q+1>q$, $2q+1>2q$, $2q+3\ge13$, and $q-2\ge3$. Also $n^2=(3q+1)^2\le(16q/5)^2<24q^2$.

Finally, $R_0>n^2$ as well. Put $m=n-2\ge14$. Since

\[
\frac{\binom m{q-2}}{\binom m q}
=\frac{q-1}{2(2q+1)}<\frac14,
\]

binomial monotonicity gives

\[
R_0>\frac34\binom m q
\ge\frac34\binom m4
=\frac{(m-2)(m-3)}{16}\binom m2
>3\binom m2>(m+2)^2=n^2.
\]

The final inequality is equivalent to $m(m-11)>8$, valid for $m\ge14$. Equations (17)–(21) prove (16) whenever $B$ has the stated rank.

For a pencil containing a member of that rank, apply the same $g\in\operatorname{GL}_2$ to $(B,C)$ and $(h,d)$. The relation $Bd-Ch=0$ is multiplied by $\det g$, so this identifies the relation spaces before and after the change. Thus (16) holds for the original coefficient pair. The union is parameterized by the original ordered $(B,C)\in(E_2)^2$ itself: no extra pencil-basis parameters are needed. Its dimension is therefore at most

\[
2\binom n2+\sup\dim\mathcal R_q(B,C)<M-n.
\]

This includes all moving high-rank pencils and every residual translation. If a coefficient column has proportional entries and their span contains a form of rank at least $2q+2$, the same injectivity makes its outputs proportional, so it cannot occur among the independent pairs being studied. $\square$

## Rank-six threshold

A further degeneration lowers the preceding rank threshold to a constant.

**Proposition.** Let $B,C\in\Lambda^2V$ be independent, and suppose their pencil contains a member of rank at least six. Then

\[
\dim\mathcal R_q(B,C)<M-n^2.
\tag{22}
\]

The entire moving family of such relation spaces, including every residual translation, therefore has dimension strictly less than $M-n$.

**Proof.** As before, a simultaneous change of basis of $(B,C)$ and $(h,d)$ permits us to assume $\operatorname{rank}B=2r\ge6$. Write $V=U\oplus Z$ with $B$ symplectic on $U$. The reductive stabilizer degeneration in (18) reduces $C$ modulo $B$ to a radical, mixed, or isotropic decomposable bivector. The full stabilizer of $B$ also contains every shear fixing $U$ and sending $z\in Z$ to $z+f(z)$ for a linear map $f:Z\to U$.

For the mixed representative $u_1z_1$, choose an isotropic $u_2$ independent of $u_1$ and send $z_1$ to $z_1+t u_2$. Dividing the resulting coefficient by $t$ and taking $t\to\infty$ gives $u_1u_2$, while $B$ stays fixed. For $z_1z_2$, send $z_i$ to $z_i+t u_i$ for independent isotropic $u_1,u_2$ and divide by $t^2$. This has the same limit. Thus every independent pair with $\operatorname{rank}B\ge6$ degenerates, without decreasing the rank of the relevant map away from the limit, to a pair with $C=u_1u_2$.

Choose a symplectic basis beginning with $u_1,v_1,u_2,v_2,u_3,v_3$. Scale both vectors in every symplectic pair beyond the first three by a parameter tending to zero. This keeps $C$ fixed and degenerates $B$ to

\[
B_0=u_1v_1+u_2v_2+u_3v_3,
\qquad C_0=u_1u_2.
\tag{23}
\]

All transformations used preserve the dimension of the image of $(h,d)\mapsto Bd-Ch$ before taking a limit; adding a multiple of $B$ to $C$ and rescaling $C$ preserve that image as well. Rank semicontinuity therefore reduces a lower bound for the original image to the ideal $(B_0,C_0)$.

Let $S=\langle u_1,v_1,u_2,v_2,u_3,v_3\rangle$. The ideal in $\Lambda S$ has Hilbert polynomial

\[
I(t)=2t^2+10t^3+15t^4+6t^5+t^6.
\tag{24}
\]

Here its degree-two part is the independent span of $B_0,C_0$. In degree three, $B_0S$ has dimension six and $C_0S$ has dimension four, with zero intersection. To verify the intersection, suppose $B_0a=C_0b$. Comparing the coefficients involving $u_3v_3$ first forces the components of $a$ along $u_1,v_1,u_2,v_2$ to vanish. The remaining coefficients force its $u_3,v_3$ components to vanish as well. In degree four, multiplication by the symplectic $B_0$ is an isomorphism $\Lambda^2S\to\Lambda^4S$; the ideal therefore contains every degree-four form and every higher-degree form. These structural identities prove (24) without any finite exterior-complex rank calculation.

The spectator space has dimension $w=n-6=3q-5$. Tensoring with its full exterior algebra shows that the dimension of $(B_0,C_0)_{q+2}$ exceeds $M$ by

\[
\begin{aligned}
\Delta_q
={}&\binom wq+4\binom w{q-1}
-14\binom w{q-3}-14\binom w{q-4}\\
&-6\binom w{q-5}-\binom w{q-6}.
\end{aligned}
\tag{25}
\]

Indeed, this is the degree-$q$ coefficient of

\[
(1+t)^w\left(t^{-2}I(t)-(1+t)^6\right)
=(1+t)^w(1+4t-14t^3-14t^4-6t^5-t^6).
\]

We now prove uniformly that $\Delta_q>n^2$. Put $T_q=\binom w{q-3}$. Exact binomial-ratio simplification gives

\[
\frac{\Delta_q}{T_q}-\frac{11}{8}-\frac{22}{q}
=\frac{88q^3+7q^2+818q-448}
{8q(q-2)(4q^2-1)}>0
\qquad(q\ge5).
\tag{26}
\]

Between indices $2$ and $q-3$, consecutive coefficients of $(1+t)^w$ grow by factors at least two, since $w=3q-5$. Also $2^{q-5}\ge q-4\ge(q-2)/3$. Thus

\[
T_q\ge2^{q-5}\binom w2
\ge\frac{q-2}{3}\binom w2,
\]

and (26) yields

\[
\Delta_q>
\frac{(11q+176)(q-2)^2(3q-5)}{16q}
>(3q+1)^2=n^2.
\tag{27}
\]

For the final inequality, multiply the difference by $16q$ and substitute $s=q-5\ge0$. The resulting polynomial is

\[
33s^4+857s^3+5169s^2+9311s+310>0.
\]

Hence the original map $(h,d)\mapsto Bd-Ch$ has rank at least $M+\Delta_q>M+n^2$. Its kernel has dimension less than $M-n^2$, proving (22). Adding the $2\binom n2$ ordered coefficient parameters gives a total strictly less than $M-n$, exactly as in the preceding proposition. In particular all spectator terms and all Koszul or non-Koszul translations are retained. $\square$

## Remaining scope

The exact generic-pencil formula applies to the actual evaluated coefficient pair lying in $\mathcal U_q$. Genericity of an unrelated coefficient or of the original physical form does not imply that condition. The uniform rank-six proposition additionally excludes every independent coefficient pencil with any member of rank at least six. These linear-relation estimates leave independent evaluated pencils whose members have rank at most four. Their complete zero-product output fibers are now bounded, together with every other independent coefficient pencil, by the [independent quadratic-pencil theorem](zero-product-quadratic-pencil.md).

**Coefficient-support lemma.** A bivector pencil of maximum rank $2r$ has joint support of dimension at most $3r$.

**Proof.** The case $r=0$ is immediate. Otherwise choose a maximum-rank member $B$ and write the alternating matrices on $V^*=S\oplus T$ as

\[
B=\begin{pmatrix}J&0\\0&0\end{pmatrix},
\qquad
C=\begin{pmatrix}A&D\\-D^{\mathsf T}&E\end{pmatrix},
\qquad \dim S=2r,
\]

where $J$ is invertible. Since every $B+tC$ has rank at most $2r$, its Schur complement vanishes over $\mathbb C(t)$:

\[
tE+t^2D^{\mathsf T}(J+tA)^{-1}D=0.
\]

The first two coefficients at $t=0$ give $E=0$ and $D^{\mathsf T}J^{-1}D=0$. Therefore $\operatorname{im}D$ is isotropic for the nondegenerate alternating form $J^{-1}$, so $\operatorname{rank}D\le r$. The common radical is $\ker B\cap\ker C=\ker D\subset T$, of dimension at least $n-3r$. Its annihilator is the joint support of the pencil, proving the claim. $\square$

Thus each independent coefficient pencil left by the linear estimate has joint support of dimension at most six, since $r\le2$. This concerns the two-form coefficients only. The outputs $h,d$ can still use all spectator directions through the top inputs and residual terms; it does not place their joint support in a proper subspace. The subsequent zero-product theorem retains those spectator components and their cross equations. The separate annihilator theorems cited above supply the proportional-column output-fiber estimates in their stated ranges.

For clarity, if $P$ is the span of the pure-bivector columns, the top-input family and the residual linear constraint are

\[
\begin{aligned}
W_P&=\left\{\left(\sum_i t_iB_i,\sum_i t_iC_i\right):t_i\in E_{q-2}\right\},\\
V_P&=\{(H,D)\in E_q^2:B_iD=C_iH\text{ for every }i\}.
\end{aligned}
\]

The matrix identities imply $W_P\subset V_P$, every element of $W_P$ has zero product, and its polarization with every element of $V_P$ vanishes. Hence $HD$ descends to a quadratic map on $V_P/W_P$. Bounding an individual translate of $W_P$ does not bound the union over the zero locus of this descended map. Equations (15), (16), and (22) avoid this issue on their respective strata by bounding all of $V_P$ through a single relation.

Finally, a hierarchy of universal covariants cannot by itself bound the remaining base parameters. For any affine finite-dimensional variety

\[
X\subset\{(h,d)\in(\Lambda^q\mathbb C^r)^2:hd=0\},
\]

take $r$ degree-$1$ odd symbols $x_1,\ldots,x_r$ and use the coordinate functions $h_I,d_I$ on $X$ as coefficients:

\[
h_X=\sum_{|I|=q}h_Ix_I,
\qquad d_X=\sum_{|I|=q}d_Ix_I.
\]

Then $h_Xd_X=0$ over the coordinate ring of $X$, and evaluation on the standard basis recovers every pair in $X$. Thus an all-degree-$1$ presentation with an arbitrary ordinary base can already encode the full finite-dimensional pair variety one is trying to bound. The hierarchy needs additional control of that base or of the exceptional exterior syzygies. The $q=5$ common-output proportional-column branch, the full $M-n$ incidence bound, and any new RC range remain unproved here.
