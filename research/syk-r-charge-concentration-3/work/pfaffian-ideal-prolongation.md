# Ideal-power prolongation through eta cohomology

Date: 2026-10-28. Status: the general lifting theorem, its polynomial version, and the all-a specialization below are proved. Every application requires a genuine exterior-linear map from the indicated ideal. The result does not assert that higher-star equations produce such a map or eliminate their mixed coefficient components.

The unit [entry](../ENTRY.md) was reread in full. The degree-two case motivating this note is the [full-label lowering argument](pfaffian-full-label-lowering.md). Here the ideal degree is arbitrary. Its linear resolution and the eta repair are treated separately from the equations that would have to supply the exterior-linear input.

## Convention and theorem

Let k be a field of characteristic zero, let R be a commutative k-algebra, and let W have dimension N. Put

$$
E_R=R\otimes_k\Lambda W,\qquad
I_{a,R}=R\otimes_k\Lambda^{\ge a}W,
\qquad 1\le a\le N.
$$

Fix an odd q and an actual form eta in exterior degree q of E_R. Write

$$
M_R=\ker(\eta\wedge-)/\operatorname{im}(\eta\wedge-).
$$

Set exterior components outside degrees zero through N equal to zero.

We use the usual graded-module convention: a map of internal degree p is left E_R-linear with no additional sign in the equation f(xu)=x f(u). In this convention a map from E_R to itself is right multiplication by its value at one. The eta cohomology can equally be computed with right multiplication,

$$
d_R(z)=z\eta,\qquad
\eta z=(-1)^{\deg z}z\eta.
\tag{1}
$$

The two differentials have exactly the same kernel and image in every degree. Right multiplication by eta is left E_R-linear, and its square is zero. This convention makes all repair equations below literal E_R-linear equations. Rewriting a primitive of exterior degree t with eta on the left introduces precisely the sign (-1)^t.

Let a map on the degree-a generators of I_{a,R} take values in M_R of degree r. Its internal shift is

$$
p=r-a.
$$

The natural multiplication map is

$$
\mu:
M_R^p\longrightarrow
\operatorname{Hom}_{E_R}^{p}(I_{a,R},M_R),
\qquad
[g]\longmapsto\bigl(x\longmapsto[xg]\bigr).
\tag{2}
$$

**Theorem.** Suppose multiplication by eta is injective in exterior degrees

$$
r+1-q,\qquad r+2-q,
\tag{3}
$$

and suppose

$$
r\le N-q.
\tag{4}
$$

Then (2) is an isomorphism of R-modules.

The two injectivity hypotheses have distinct roles. Injectivity in degree r+2−q supplies existence of the lift. Injectivity in degree r+1−q supplies uniqueness of its cohomology class. The inequality (4) makes the extended multiplier an actual eta cycle. None of these three conditions depends on a.

The result holds over the stated coefficient ring itself. It includes arbitrary polynomial dependence in additional parameters and, when (3) holds universally, in the eta coefficients. It is not restricted to coefficient-constant maps.

## Why every truncation ideal has a linear resolution

The ideal I_a over E equal to exterior W has an a-linear free resolution

$$
\cdots\longrightarrow F_2
\xrightarrow{d_2}F_1
\xrightarrow{d_1}F_0
\xrightarrow{\epsilon}I_a\longrightarrow0,
\tag{5}
$$

in which F_i has generators only in exterior degree a+i. In particular, the first three generator degrees are a, a+1, and a+2.

Here is a direct proof sufficient for all a. Order the degree-a exterior monomials lexicographically. If

$$
m_A=w_{i_1}\cdots w_{i_a},
\qquad i_1<\cdots<i_a,
$$

and J consists of the preceding generators, then

$$
(J:m_A)=(w_1,\ldots,w_{i_a}).
\tag{6}
$$

Variables already in A annihilate m_A. If j is smaller than i_a and is not in A, replacing a larger member of A by j gives a preceding generator dividing w_j m_A. Conversely, a monomial using only variables with indices greater than i_a cannot produce a preceding degree-a divisor. Since exterior monomials are independent, this proves (6), including all annihilating monomials.

The successive quotient when m_A is added is therefore

$$
E/(w_1,\ldots,w_{i_a})(-a).
$$

A quotient by a space of exterior linear forms has a linear Cartan resolution: tensor the one-variable complexes with differential multiplication by each w_j, and then tensor with the exterior algebra on the remaining variables. Its term in homological degree i is generated in degree i.

Inductively applying the graded horseshoe construction to the monomial filtration gives (5). Every free term is generated in degree a+i; every nonzero matrix entry in a differential has degree one. In particular there are no scalar cancellations that could introduce a different generator degree. Base change from k gives the same resolution of I_{a,R} over E_R.

Only the three displayed generator degrees will be used in the eta lift. The proof does not require a bound on the length of this resolution.

## Relative Frobenius extension over the coefficient ring

The polynomial proof must not treat E_R as an injective module over every coefficient ring. Instead it uses its relative Frobenius property.

Choose a top exterior volume and let tr extract its coefficient. The perfect pairing identifies E_R, up to the top-degree grading shift, with its R-dual:

$$
E_R\simeq\operatorname{Hom}_R(E_R,R),
\qquad
g\longmapsto\bigl(y\longmapsto\operatorname{tr}(yg)\bigr).
\tag{7}
$$

On the dual, the left action is (x lambda)(y)=lambda(yx), so (7) is an actual left-module isomorphism. The adjunction

$$
\operatorname{Hom}_{E_R}
\bigl(F,\operatorname{Hom}_R(E_R,R)\bigr)
\simeq
\operatorname{Hom}_R(F,R)
\tag{8}
$$

is given by evaluation at one.

The module I_{a,R} is R-free. Resolution (5), after base change, is an R-projective resolution of this R-free module. Applying (7)--(8) therefore gives

$$
\boxed{
\operatorname{Ext}^{i}_{E_R}(I_{a,R},E_R)=0
\qquad(i>0).
}
\tag{9}
$$

This statement can also be seen by splitting the underlying R-resolution. All constructions respect the exterior grading.

There is a second extension property. Every E_R-linear map I_{a,R} to E_R extends to E_R. Under (7)--(8), this is just extension of an R-linear functional from the direct summand I_{a,R} of E_R. Consequently every such homogeneous map is restriction of right multiplication by a homogeneous g.

Thus both extension steps used below remain valid over a polynomial eta coefficient ring. Global self-injectivity of that larger ring is not being asserted.

## Existence and the two actual eta primitive degrees

Let

$$
\phi:I_{a,R}\longrightarrow M_R
$$

be a genuine E_R-linear map of shift p. Choose actual cycle representatives for its values on the free generators of F_0. This gives an E_R-linear lift

$$
f_0:F_0\longrightarrow\ker d_R\subset E_R
$$

of shift p, with generator values of exterior degree r.

Because phi kills the relations of I_{a,R}, the map f_0 d_1 takes values in eta boundaries. Choose polynomial primitives on the free generators of F_1, and extend E_R-linearly:

$$
f_0d_1=g_1\,\eta.
\tag{10}
$$

The map g_1 has shift p−q. Its values on the degree-(a+1) generators have exterior degree

$$
(a+1)+(p-q)=r+1-q.
\tag{11}
$$

No inversion of eta is needed to choose these primitives: they exist because the relation is zero in the actual quotient M_R.

On the degree-(a+2) generators of F_2, equation (10) gives

$$
(g_1d_2)\eta=f_0d_1d_2=0.
$$

The input to multiplication by eta now has degree

$$
(a+2)+(p-q)=r+2-q.
\tag{12}
$$

Injectivity in this degree forces g_1 d_2 equal to zero. The Ext vanishing (9), in internal degree p−q, supplies a map g_0 from F_0 to E_R with

$$
g_0d_1=g_1.
$$

Hence

$$
f_0-g_0\eta
\tag{13}
$$

descends to an E_R-linear map from I_{a,R} to E_R. It still lands in eta cycles, since eta squared is zero. Extend this descended map to E_R by the relative Frobenius extension property. The extension is right multiplication by a form g of degree p.

For every x in I_{a,R}, equation (13) gives

$$
\phi(x)=[xg],
\qquad
xg\eta=0.
\tag{14}
$$

At this point g need not yet be an eta cycle. The conclusion obtained without (4) is exactly

$$
g\eta\in\operatorname{Ann}_{E_R}(I_{a,R}).
\tag{15}
$$

The annihilator is

$$
\operatorname{Ann}_{E_R}(I_{a,R})
=R\otimes\Lambda^{\ge N-a+1}W.
\tag{16}
$$

To verify the reverse inclusion in (16), any nonzero coefficient of a form of degree at most N−a can be paired with a complementary a-element set. In the corresponding product, its coefficient survives and cannot cancel with another exterior basis monomial.

Now g eta has degree p+q=r−a+q. Under (4),

$$
r-a+q\le N-a,
$$

which is below the first nonzero degree in (16). Thus g eta is zero. Equivalently eta g is zero, and g defines a class in M_R^p. This proves surjectivity of (2).

## Uniqueness of the cohomology class

Suppose a cycle g of degree p induces the zero map in (2). On the generators of F_0, choose primitives h_0 for multiplication by g:

$$
\epsilon(\,\cdot\,)g=h_0\,\eta.
\tag{17}
$$

The map h_0 has shift p−q. Composing with d_1 yields

$$
(h_0d_1)\eta=0.
$$

Its primitive degree on F_1 is r+1−q. Injectivity in this first degree of (3) forces h_0 d_1 equal to zero. Thus h_0 descends to an E_R-linear map I_{a,R} to E_R. Extend it to right multiplication by a form h of degree p−q. Equation (17) then says

$$
I_{a,R}(g-h\eta)=0.
$$

The degree of g−h eta is p=r−a. Already r at most N suffices to put this below the threshold N−a+1 in (16). In particular (4) suffices. Therefore g=h eta, so its class in M_R vanishes. This proves injectivity of (2).

This proof also isolates the weaker uniqueness hypothesis: injectivity in degree r+1−q and the bound r at most N suffice for uniqueness of an existing cycle multiplier. The stronger bound (4) was needed to obtain a cycle from the extended form.

## The first-wall specialization is uniform in the ideal degree

Now take

$$
q=2h+1\ge5,\qquad N=2q+3,
$$

and let eta be full generic. The [inherited closed window](../../syk-r-charge-concentration-2/work/upstream-synthesis.md) on W has no cohomology below degree h+2. In degrees at most h+1, which are below q, there are no incoming eta boundaries. Hence multiplication by eta is literally injective on those exterior degrees.

In particular it is injective in degrees two and three. For generator image degree

$$
r=q+1,
$$

the two degrees in (3) are always

$$
r+1-q=2,\qquad r+2-q=3,
\tag{18}
$$

independently of a. The closure bound also holds, since q+1 is at most N−q=q+3. Therefore the theorem gives, for every a from one through N,

$$
\boxed{
\operatorname{Hom}_{E}^{\,q+1-a}(I_a,M)
\cong M^{q+1-a}.
}
\tag{19}
$$

If

$$
a\ge h+1=\frac{q+1}{2},
$$

then q+1−a is at most h+1, so the right side vanishes. Consequently

$$
\boxed{
\operatorname{Hom}_{E}^{\,q+1-a}(I_a,M)=0
\qquad
\left(a\ge\frac{q+1}{2}\right).
}
\tag{20}
$$

This is an all-width ideal theorem. It does not require separate finite values of a, a new eta compatibility argument at each a, or a polynomial coefficient-degree bound.

More generally, the inherited literal injectivity through degree h+1 gives the isomorphism whenever

$$
r\le \min\{3h,\;2h+4\}.
\tag{21}
$$

The first term is the compatibility bound r+2−q at most h+1. The second is precisely the cycle bound r at most N−q. Stating these separately matters when the generator image degree changes.

## Polynomial scope and the necessary input qualification

The proof works over the polynomial ring R in the actual eta coefficients and any additional independent coefficients, provided the map phi is defined into universal eta cohomology over that ring. The generic low-degree injectivity used in (18) implies universal injectivity: its source is free over the eta polynomial domain, so a polynomial kernel would remain a kernel over the fraction field. Polynomial extension of the coefficient ring preserves it.

All representative and primitive choices in (10) and (17) are choices of elements over R, made on free generators. Equation (9) and the extension from I_{a,R} are relative arguments over the same ring. Thus no denominator in eta or in an additional coefficient parameter is introduced by the theorem. Homogeneous parameter gradings can be retained throughout, with the eta primitive shifted by eta's coefficient degree.

In particular, the universal polynomial version of (19) holds. The right side of (20) also vanishes universally because it is a kernel in literal exterior degree below q and generic injectivity already forces that polynomial kernel to vanish.

There is an essential distinction. A coefficient formula that is exterior-linear only after passing to a generic fraction field has not automatically supplied an E_R-linear map into universal cohomology: its relation classes could be coefficient torsion. The theorem applies over that fraction field, but a polynomial factorization then needs a separate descent argument. Likewise a balanced two-form expression or a mixed higher-star tensor has not yet supplied a map from I_a until its actual exterior relations have been proved.

For the [actual higher-star system](pfaffian-higher-star-system.md), the remaining obligation is precisely that genuine exterior-linearity. Once the generator image degree stays q+1 and such a map exists, increasing a creates no new eta primitive degree, and (20) eventually forces the map to vanish.

## Why the closure bound cannot simply be removed

The bound r at most N−q has an actual failure immediately above it. Let q be odd and at least eleven, set N=2q+3, and take generic eta. Put

$$
r=a=q+4=N-q+1,\qquad p=0.
$$

The two primitive degrees are now five and six; both lie in the inherited literal injectivity range because h+1 is at least six. Thus both compatibility hypotheses still hold.

Every form in I_a is an eta cycle for degree reasons: q+a=N+1. Projection to cohomology gives a genuine E-linear map

$$
I_{q+4}\longrightarrow M
$$

of shift zero. It is nonzero, since

$$
\dim M^{q+4}
\ge
\binom{2q+3}{q-1}-\binom{2q+3}{4}
>0.
\tag{22}
$$

The strict inequality follows from the monotonicity of binomial coefficients below their middle: q−1 is greater than four and below (2q+3)/2. On the other hand M^0 is zero whenever eta is nonzero. Hence this map cannot be multiplication by a true degree-zero eta cohomology class.

Its extension is multiplication by one, whose product with eta lies exactly in the annihilator degree allowed by (16). This example retains the actual eta quotient and shows why the compatibility equations alone do not establish cycle closure after the generator image degree crosses the stated threshold.
