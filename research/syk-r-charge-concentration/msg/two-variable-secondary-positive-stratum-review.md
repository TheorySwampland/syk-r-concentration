# Positive secondary-stratum review

Date: 2026-10-06. Reviewer: Lacia (`conormal_pencil_review`), initially uninvolved in this construction. Verdict: **PASS for the complete frozen source, without correction.**

For the actual quintic block $A=\mathbf C[t]/(t^2)\otimes\Lambda(V\oplus W)$ with $\dim V=\dim W=3$, $\delta=t(\operatorname{vol}_V+\operatorname{vol}_W)$, and the bottom class $a=[t]$, the source proves

$$
(u,\rho(a),\epsilon(a),\eta(a),\dim\mathcal C_a)=(10,9,19,4,0).
$$

The positive secondary codimension is measured after imposing both primary conditions and quotienting by every allowed odd-coefficient action and the actual incoming boundary. The displayed primary pair has a nonzero secondary value that no odd coefficient can cancel. This is an example at one bottom class, not a proof of injectivity of a complete bottom stack or a new concentration parameter. In particular, $2\rho+\epsilon=37>10$ already satisfies the coarse pointwise threshold there, so the example does not show that the secondary contribution is necessary for that threshold.

## Complete source binding

The complete frozen source and all newly cited dependency files below were read in full. The two-variable criterion and its review had already been read in full during the preceding independent common-kernel review; their current hashes were checked unchanged, and those complete reads were reused. All hashes in the table were checked against the displayed bindings. Paths are relative to `msg/`.

| Source or review | SHA-256 |
| --- | --- |
| [Positive secondary source](two-variable-secondary-positive-stratum.md) | `c77f35ec5a0aed8ed61269da2471a60ab9cd16277a410cce6ebde2c783878c6d` |
| [Mixed-incidence criterion](two-variable-mixed-incidence.md) | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| [Mixed-incidence review](two-variable-mixed-incidence-review.md) | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| [Two-operator model](two-operator-model-progress.md) | `6f0b45c937f5792eb91ee9f09476db438c5f2cfbf61396b7f13dd31490498d4e` |
| [Cubic companion](two-operator-cubic-counterexample.md) | `3696b0a42fda332d5694a8cb0fa03df977d52a0d946841ecc776b9a733281418` |
| [Two-operator review](two-operator-model-review.md) | `4dd9f5ddf90950fe24eb3bc816717362a7375dc4ca9762e0038bfc7ab19ca1ae` |
| [Two-variable criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| [Even-auxiliary review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |

The mixed-incidence dependency supplies the exact definitions of $P_a,L_a,Y_a,\eta(a),F_a,J_a,\mathcal C_a$ and the secondary sign convention. The two-variable dependency supplies Frobenius duality and the complete primary-and-secondary bottom criterion. The two-operator package is used for the source's explicit comparison of two different quotients, not as a premise for the new dimension calculation.

This reviewer did not derive, draft, or developmentally check the new example. Prior participation was independent review of separate accepted sources. The source's author and named contributing checkers are not counted as uninvolved reviewers. The entire argument below was checked analytically; no numerical rank calculation, differential-matrix construction, determinant trial, coefficient search, or certificate replay was performed. The Markdown style skill was applied. Only this review was written; no frozen source, aggregate, immutable input, or earlier review was changed, and no commit was made.

## Old block and complete primary kernel

The weighted degree of $t\sigma$ is five and the top degree of $A$ is eight. The degree-zero differential is nonzero. On $X=V\oplus W$, multiplication by $\sigma$ sends the two summands injectively to the distinct exterior bidegrees $(1,3)$ and $(3,1)$. Thus $H^0=H^1=0$, and the accepted Frobenius duality gives support in $[2,6]$. This is the required good old block for $(q,r,s,\ell)=(5,2,6,2)$.

In degree two, the pure spaces $\Lambda^2V$ and $\Lambda^2W$ have injective images in distinct bidegrees $(2,3)$ and $(3,2)$. The cross space $V\wedge W$ is killed by both volume summands. The class $t$ is closed because $t^2=0$. There is no incoming degree-two map. Therefore

$$
U=H^2=(V\wedge W)\oplus\mathbf Ct,
\qquad \dim U=9+1=10,
$$

and $a=[t]$ is nonzero.

The complete even coefficient space is $P=\Lambda^4X\oplus t\Lambda^2X$, of dimension thirty. Every degree-six chain is closed, and its entire incoming image is $t\sigma X$, from degree one. Hence

$$
H^6=\frac{\Lambda^6X\oplus t\Lambda^4X}{t\sigma X}.
$$

For $B=\beta+tQ_2$, one has $Ba=t\beta$. Its cohomology class vanishes precisely when $\beta\in\sigma X$. Since the map $\sigma:X\to\Lambda^4X$ is injective, this gives the complete kernel

$$
P_a=\{\sigma b+tQ_2:b\in X,\ Q_2\in\Lambda^2X\},
$$

with unique primitive $b$ satisfying $\delta b=Ba$. The two summands lie in distinct powers of $t$, so their dimensions add to $6+15=21$. Thus $\rho(a)=30-21=9$. The literal transpose check gives the same value: $tU=t(V\wedge W)$ has dimension nine.

## Complete odd-action quotient

The exact odd coefficient space is $Q=\Lambda^3X\oplus tX$, of dimension twenty-six. The entire degree-five cohomology is

$$
G=H^5=\frac{\Lambda^5X\oplus t\Lambda^3X}{\mathbf Ct\sigma}.
$$

Its outgoing map is zero by degree, and the displayed line is the complete incoming image from degree zero. For every allowed $E=\gamma+t z$, multiplication on $a$ is $Ea=t\gamma$. Consequently

$$
L_a=\frac{t\Lambda^3X}{\mathbf Ct\sigma},
\qquad \epsilon(a)=20-1=19,
\qquad Q_a=\mathbf C\sigma\oplus tX.
$$

Projection to the component without $t$ gives the canonical quotient $G/L_a\simeq\Lambda^5X$. This retains the entire polynomial coefficient space, including its $tX$ summand, and the actual incoming line. There is no restriction to a special family of odd actions.

## Secondary calculation and codimension

For arbitrary elements of the complete primary kernel,

$$
B=\sigma b+tQ_2,\qquad C=\sigma c+tR_2,
$$

the unique primitives are $b,c$. The accepted convention gives

$$
\kappa_a(B,C)=[Bc-Cb]
=[2\sigma bc+t(Q_2c-R_2b)].
$$

The coefficient two follows from $cb=-bc$, with no sign from the even coefficients $B,C$. Quotienting by $L_a$ removes exactly the $t\Lambda^3X$ term, leaving $2\sigma bc$ in $\Lambda^5X$.

Under $X=V\oplus W$, the cross terms vanish against both volume forms, and

$$
\sigma bc
=\operatorname{vol}_V\,b_Wc_W
+\operatorname{vol}_W\,b_Vc_V.
$$

These lie in the distinct bidegrees $(3,2)$ and $(2,3)$, and wedge multiplication by the opposite volume is injective on each indicated two-form space. Thus the secondary value vanishes in the full quotient if and only if

$$
b_V\wedge c_V=0,
\qquad b_W\wedge c_W=0.
$$

For a three-dimensional space, the locus of dependent ordered vector pairs has dimension four. On its rank-one part, a nonzero vector and a nonzero pair of scalar coefficients provide five parameters modulo one scaling; the zero matrix is in the closure and adds no larger component. Equivalently, this is exactly the determinantal cone of $3\times2$ matrices of rank at most one.

The $V$ and $W$ conditions use disjoint coordinates, so their product has dimension eight inside the twelve-dimensional $(b,c)$ space. Both quadratic coefficients remain completely free, contributing another thirty dimensions. Therefore

$$
\dim Y_a=8+30=38,
\qquad \dim P_a^2=42,
\qquad \eta(a)=4.
$$

The six-dimensional quotient is spanned by secondary values: taking $b,c$ in either one of the two blocks generates its corresponding three-dimensional summand. This does not make the zero locus codimension six. The source correctly uses its actual codimension four rather than its target dimension.

As an additional consistency check from the accepted fiber formula, the odd-evaluation kernel has dimension seven, so the bad triple fiber has dimension $38+7=45$ in the eighty-six-dimensional space $P^2\times Q$. Its codimension is $41=2\rho+\epsilon+\eta$, exactly as required. This is a dimension deduction from the explicit spaces, not a rank experiment.

## Noncancelable value and literal sign

For $B=\sigma v_1$ and $C=\sigma v_2$, both primary actions vanish on $a$, with primitives $v_1,v_2$. Their secondary value has projection

$$
2\sigma v_1v_2
=2v_1v_2w_1w_2w_3\ne0.
$$

It has no $t$ factor, whereas every direct odd action on $a$ and every incoming degree-five boundary has a $t$ factor. Therefore no choice of the full allowed $E$ can cancel this value.

The literal identity (20) has the stated positive sign. The degree-five element $\delta=t\sigma$ anticommutes with $x,y$, so its products with $xv_1,yv_2$ cancel the products of $x\sigma v_1,y\sigma v_2$ with $t$. The term $\delta t$ is zero. The two remaining mixed products are

$$
(x\sigma v_1)(yv_2)=xy\sigma v_1v_2,
\qquad
(y\sigma v_2)(xv_1)=xy\sigma v_1v_2,
$$

because each $\sigma v_i$ is even and $v_2v_1=-v_1v_2$. Their sum is exactly $2xy\sigma v_1v_2$. Thus the displayed identity verifies the actual secondary coefficient, not merely its nonvanishing up to a sign. It excludes this particular bottom class from the selected stack's kernel; it says nothing about every other bottom class.

## Relative product and comparison

By the accepted literal-product transpose description, $F_a$ is the kernel of multiplication by $t$ on $U$, hence $F_a=\mathbf Ct$. In degree three there is no incoming map, and

$$
H^3=\ker(\sigma:\Lambda^3X\to\Lambda^6X)\oplus tX.
$$

Literal multiplication by $t$ is injective on its component without $t$ and zero on $tX$, so $J_a=tX$. For the first relative-product summand, $B F_a$ is already a boundary for every $B\in P_a$. For the second, every $E\in Q_a$ has the form $\lambda\sigma+t z$, and

$$
E(tw)=\lambda t\sigma w=\delta(\lambda w).
$$

This is an actual degree-six boundary. Both summands of the relative-product space therefore vanish in $H^6$, proving $\mathcal C_a=0$ with the required cohomological quotient.

The archive comparison has the correct scope. For the reviewed cubic $D=abc$ with operators $ab,ac$, the secondary map on $H_D^1$ is exactly multiplication by $-a$: it sends $b,c$ to $-ab,-ac$ and kills $a$. Adjoining one free exterior variable changes the old support to $[1,3]$, the required good window at $q=3,r=1,s=4$, and does not add a new bottom summand because $H_D^0=0$. The displayed secondary values on that bottom therefore remain direct odd-coefficient actions. This does not assert that all possible primary pairs in that enlarged example have the same property.

The joint two-operator extension class is defined modulo the commutator gauge in the accepted model. The present $G/L_a$ instead quotients values at a fixed bottom class by all actual odd-coefficient actions. The comparison correctly distinguishes these quotients. The new weighted example supplies survival in the latter quotient because of $t^2=0$; it does not contradict or extend the accepted two-operator nonformality theorem.

## Disposition

**PASS at source SHA-256 `c77f35ec5a0aed8ed61269da2471a60ab9cd16277a410cce6ebde2c783878c6d`.** The tuple, complete kernels and quotients, exact codimension, literal sign, noncancelability, relative-product calculation, and stated comparison are correct. No source correction or new computational premise is needed. The review accepts only this frozen example and its stated scope; nearby classification, all-class incidence inequalities, complete-stack injectivity, and concentration advances remain outside it.
