# One quadratic annihilator of a zero-product pair

Date: 2026-10-22. Author: Lacia research team. Status: uniform theoretical deduction, not independently reviewed. The unit entry was reread in full. No finite exterior-complex instance, numerical rank computation, or parameter enumeration was performed.

This note bounds the common-output-direction branch of proportional quadratic coefficient columns. The nonzero annihilated output is retained throughout. A block-matrix rank estimate charges the correction coefficient against the rank left after the leading coefficients are fixed. The resulting deficit absorbs all moving quadratic coefficients and output-pencil directions for every odd $q\ge7$.

## Statement

Let $q\ge5$ be odd, set

\[
n=3q+1,\qquad M=\binom nq,\qquad
R_q=\binom{2q+1}{q},\qquad p=q-1,
\]

and define

\[
\epsilon_p=
\frac{p(p+2)}{2(2p+3)(4p+3)}>
\frac1{18}.
\tag{1}
\]

For a nonzero $B\in\Lambda^2V$, with $\dim V=n$, put

\[
\mathcal I_q(B)
=\{(h,d)\in(\Lambda^qV)^2:h\ne0,\ d\ne0,\ Bd=0,\ hd=0\}.
\tag{2}
\]

**Theorem.** For every nonzero quadratic coefficient,

\[
\dim\mathcal I_q(B)\le M-\epsilon_pR_q.
\tag{3}
\]

For every odd $q\ge7$, the family of independent ordered zero-product pairs whose pencil has a nonzero member annihilated by some nonzero quadratic coefficient has dimension strictly less than $M-n$.

The fixed-coefficient estimate (3) holds also at $q=5$. The moving-family comparison proved here is uniform for $q\ge7$; it does not settle the common-output branch at $q=5$.

## Nonzero degeneration

For fixed $B$, quotient the two nonzero outputs separately by scalar multiplication. The equations $Bd=0$ and $hd=0$ define a closed subvariety of

\[
\mathbb P(\Lambda^2V)\times
\mathbb P(\Lambda^qV)\times
\mathbb P(\Lambda^qV).
\tag{4}
\]

Its projection to the coefficient space is proper. Every nonzero bivector degenerates projectively to $xy$: choose a nonzero coefficient on a coordinate two-plane, fix that plane, and scale its complement to zero. Fiber dimension is upper semicontinuous, and simultaneous changes of coordinates identify fibers before taking the limit. Returning from the two projective output factors adds two dimensions. Hence

\[
\dim\mathcal I_q(B)\le\dim\mathcal I_q(xy).
\tag{5}
\]

The use of two projective output factors matters. Allowing $d=0$ in an affine degeneration would introduce an entire $M$-dimensional component and would invalidate (3).

## Exact expansion

Write $V=\langle x,y\rangle\oplus W$, where $\dim W=m=3p+2$, and set

\[
A=\binom mp,\qquad b=\binom m{p-1},\qquad c=\binom m{p+2}.
\tag{6}
\]

The useful binomial identities are

\[
\binom m{p+1}=2A,\qquad
\frac bA=\frac p{2p+3},\qquad
\frac cA=\frac{2(2p+1)}{p+2},\qquad
M=4A+b.
\tag{7}
\]

The equation $xy\,d=0$ gives the unique normal form

\[
\begin{aligned}
d&=xP+yQ+xyR,\\
h&=h_0+xH+yK+xyL,
\end{aligned}
\tag{8}
\]

where

\[
P,Q,H,K\in\Lambda^pW,\qquad
R,L\in\Lambda^{p-1}W,\qquad
h_0\in\Lambda^{p+1}W.
\]

Here $p$ is even. The zero-product equation is exactly

\[
h_0P=h_0Q=0,
\qquad
h_0R+HQ-KP=0.
\tag{9}
\]

The coefficient $L$ is free. No coefficient in (8) is assumed generic, and no factor or support condition is used in the estimate below.

For $u=(P,Q)$ define

\[
\begin{aligned}
L_u:\Lambda^{p+1}W&\longrightarrow(\Lambda^{2p+1}W)^2,
&h_0&\longmapsto(h_0P,h_0Q),\\
U_u:(\Lambda^pW)^2&\longrightarrow\Lambda^{2p}W,
&(H,K)&\longmapsto HQ-KP.
\end{aligned}
\tag{10}
\]

Let $r=\operatorname{rank}L_u$ and $s=\operatorname{rank}U_u$. For this fixed $u$, let $v$ be the rank of the induced correction map

\[
\overline\mu_R:\ker L_u\longrightarrow\operatorname{coker}U_u,
\qquad h_0\longmapsto[h_0R].
\tag{11}
\]

The multiplication map by $d$ on the active coefficients $(h_0,H,K)$ has block form

\[
\begin{pmatrix}L_u&0\\ \mu_R&U_u\end{pmatrix}.
\]

Elementary row and column reduction gives the exact rank identity

\[
\boxed{\quad\rho_d=r+s+v.\quad}
\tag{12}
\]

This is also the rank on all of $\Lambda^qV$, since the additional $xyL$ coefficient is in its kernel. Thus for fixed nonzero $d$ the full affine space of allowable $h$ has dimension $M-r-s-v$; restricting to $h\ne0$ cannot increase it.

## Leading rank

We recall the constant-rank tensor estimate used in the [independent quadratic-pencil proof](zero-product-quadratic-pencil.md). For a trilinear tensor with scalar Gram operators and slot dimensions $a_1,a_2,a_3$, a smooth rank-$r$ coefficient stratum satisfies

\[
\dim Y\le a_1\left(\frac1{a_2}+\frac1{a_3}\right)r.
\tag{13}
\]

To see this, differentiating a local kernel section gives vanishing on tangent, kernel, and left-kernel subspaces. Their dimensions are $\dim Y,a_2-r,a_3-r$. The commuting orthogonal projection inequality then bounds the sum of the three normalized dimensions by $2$. Top-wedge tensors have scalar Gram operators because their exterior-basis slices have disjoint supports and equal squared norms.

For $L_u$, the top-wedge tensor has slot dimensions $2A,2A,4A$: the coefficient slot is the pair $(P,Q)$, the source is $\Lambda^{p+1}W$, and the dual target is a pair of copies of the same exterior space. For $U_u$ the slot dimensions are $2A,2A,c$. Both tensors have scalar Gram operators, including their direct-sum indices.

Consequently, every simultaneous rank-$(r,s)$ stratum $Y$ of $u=(P,Q)$ satisfies

\[
\boxed{\quad
\dim Y\le\min\left(\frac32r,\gamma s\right),
\qquad
\gamma=1+\frac{2A}{c}
=\frac{3(p+1)}{2p+1}.
\quad}
\tag{14}
\]

The zero tuple is included: it has $r=s=0$ and dimension zero.

## Correction rank

Fix $u$ on a simultaneous rank stratum. The kernel in (11) has dimension $2A-r$, and its target has dimension $c-s$. For a rank-$v$ stratum of the variable $R\in\Lambda^{p-1}W$, the kernel of (11) therefore has dimension $2A-r-v$. Its left kernel, viewed as a subspace of the full dual target, has dimension $c-s-v$.

Use the full top-wedge tensor with slot degrees

\[
(p-1,p+1,p+2),
\]

whose dimensions are $b,2A,c$. The constant-rank differentiation argument applies to the projected map (11), while its kernel and left kernel are subspaces of those full exterior slots. The normalized projection inequality gives

\[
\frac{\dim Y_R}{b}
+\frac{2A-r-v}{2A}
+\frac{c-s-v}{c}\le2.
\]

Hence

\[
\boxed{\quad
\dim Y_R\le
b\left(\frac{r+v}{2A}+\frac{s+v}{c}\right).
\quad}
\tag{15}
\]

This estimates the complete correction family over fixed leading coefficients. It does not replace $R$ by a fixed translation or discard its coupling to $h_0$.

## Combined deficit

Stratify first by $(r,s)$ and then by $v$. Combining the base dimension, (15), and the kernel dimension in (12) bounds the incidence over each such stratum by

\[
M+\dim Y-\alpha r-\beta s-\lambda v,
\tag{16}
\]

where

\[
\alpha=1-\frac b{2A},\qquad
\beta=1-\frac bc,\qquad
\lambda=1-\frac b{2A}-\frac bc
=\frac{(p+2)(5p+3)}{2(2p+3)(2p+1)}.
\tag{17}
\]

Put $a=3/2$. Exact simplification gives

\[
\frac\alpha a+\frac\beta\gamma-1
=\frac{p(p+2)}{6(p+1)(2p+3)}>0,
\qquad
\frac1a+\frac1\gamma
=\frac{4p+3}{3(p+1)}.
\tag{18}
\]

Their ratio is precisely $\epsilon_p$ in (1). In particular,

\[
\frac{\alpha-\epsilon_p}{a}
+\frac{\beta-\epsilon_p}{\gamma}=1.
\tag{19}
\]

Both summands are positive: $\alpha,\beta>\lambda>\epsilon_p>0$. Thus (19) supplies convex weights for the two bounds in (14), and yields

\[
\dim Y\le
(\alpha-\epsilon_p)r+(\beta-\epsilon_p)s.
\tag{20}
\]

Substitution into (16), followed by (12), gives

\[
\dim\text{ incidence over the stratum}
\le M-\epsilon_p(r+s)-\lambda v
\le M-\epsilon_p\rho_d.
\tag{21}
\]

Every nonzero $d\in\Lambda^qV$ satisfies

\[
\rho_d=\operatorname{rank}(d\wedge-:\Lambda^qV\to\Lambda^{2q}V)
\ge\binom{n-q}{q}=R_q.
\tag{22}
\]

Indeed, split off a coordinate $q$-plane on which $d$ has a nonzero volume coefficient. Multiplication on degree-$q$ forms in the complementary space is injective after projection to that plane's top-degree component. Equations (21) and (22), over the finitely many rank strata, prove (3) for $B=xy$. Equation (5) proves it for every nonzero $B$.

Finally,

\[
\epsilon_p>\frac1{18}
\quad\Longleftrightarrow\quad
p^2>9,
\]

which holds throughout $p\ge4$.

## Moving coefficient

Scaling $B$ does not change its annihilator, so its parameter space has dimension $\binom n2-1$. Allowing any nonzero member of the output pencil to be the annihilated member adds at most one further parameter. On two affine charts of that projective line, use $d+t h$ or swap the outputs first; odd degree preserves the zero-product equation. For independent outputs every selected nonzero pencil member remains nonzero.

Thus the full family in the theorem has dimension at most

\[
M-\epsilon_pR_q+\binom n2.
\tag{23}
\]

For all $q\ge7$, binomial monotonicity gives $R_q\ge\binom{2q+1}{7}$, and

\[
\begin{aligned}
\frac{\binom{2q+1}{7}}{(3q+1)(3q+2)}
&=
\frac{2q+1}{3q+1}\,
\frac{2q}{3q+2}\,
\frac{(2q-1)(2q-2)(2q-3)(2q-4)(2q-5)}{7!}\\
&>
\frac23\,\frac{14}{23}\,
\frac{13\cdot12\cdot11\cdot10\cdot9}{7!}
=\frac{286}{23}>9.
\end{aligned}
\tag{24}
\]

These are uniform inequalities on the whole interval $q\ge7$, without any exterior-instance calculation. Equations (1) and (24) imply

\[
\epsilon_pR_q>\frac{R_q}{18}>
\frac{n(n+1)}2=\binom n2+n.
\tag{25}
\]

Combining (23) and (25) proves the strict $M-n$ bound for every odd $q\ge7$.

## Proportional column

After the [independent quadratic-column exclusion](zero-product-quadratic-pencil.md), suppose the linear space of coefficient columns contains only tensors of rank at most one in $\Lambda^2L\otimes\mathbb C^2$. Such a linear space has either a common bivector factor or a common output direction. To verify this, choose a nonzero tensor $B\otimes u$. Every other rank-one tensor $C\otimes v$ must have $C\parallel B$ or $v\parallel u$, since their sum has rank at most one. If tensors of both different kinds occurred, their mutual sum would have rank two. Thus one common factor works for the whole space.

The common-bivector case is covered by the [two-output quadratic-annihilator theorem](zero-product-common-quadratic-annihilator.md), uniformly for odd $q\ge5$. In the common-output-direction case, a change of output basis makes all columns $(B_i,0)$. The exact coefficient identities then give $B_i d=0$ for every $i$. Whenever at least one evaluated $B_i$ is nonzero, the moving-family theorem above applies for odd $q\ge7$. It includes all residual translations and all spectator terms.

If every evaluated coefficient in that presentation vanishes, its top-input terms disappear. That evaluation belongs to the remaining lower-input problem; the present argument does not bound its ordinary parameter base. Likewise, the $q=5$ common-output branch is not removed by the moving-family comparison above.

Together, these results exclude every nonvanishing quadratic-column branch of the zero-product presentation for odd $q\ge7$. They do not classify presentations with only lower-degree inputs, prove the full residual incidence estimate, or establish a new RC range.
