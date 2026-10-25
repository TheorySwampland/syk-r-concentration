# Secondary coefficient shift and factorized output

Date: 2026-10-25. Author: Lacia.

Status: a general coefficient-incidence theorem and two explicit uniform secondary exclusions, awaiting independent review. The theorem rules out outputs that are the source multiplied by one odd form. It retains the whole coefficient-shift family and does not assume that a source is generic in its own exterior space. Generic minimality of the secondary kernel and RC remain open.

The [unit entry](../ENTRY.md) governs this exploration. No finite exterior instance, enumeration, or numerical rank computation is used. Endpoint arithmetic below checks only scalar binomial inequalities establishing the whole stated ranges.

## General setup

Let $q,r$ be odd integers with $3\le r\le q-2$, put

$$
N=2q+r+1,\qquad E=\Lambda W,\qquad \dim W=N,
\qquad g=q-r+1,
$$

and let $H\in E^{r-1}$ be any fixed actual even form. The shift parameter $\xi\in E^g$ is odd, and $H\xi$ has degree $q$. Define

$$
M=\binom Nq,\qquad B=\binom Nr,\qquad A=\binom N{q+1},
\qquad R_q=\binom{2q+1}q,
\qquad \lambda_{q,r}=\frac BM+\frac BA.
\tag{1}
$$

**Theorem.** If

$$
\boxed{\qquad
(1-\lambda_{q,r})R_q>\binom Ng,
\qquad}
\tag{2}
$$

then a nonempty full-coefficient open of $\eta\in E^q$ satisfies

$$
\boxed{\qquad
\eta+H\xi:E^r\hookrightarrow E^{q+r}
\quad\text{for every }\xi\in E^g.
\qquad}
\tag{3}
$$

The same conclusion holds on a nonempty joint open of actual pairs $(H,\eta)\in E^{r-1}\times E^q$. It may be intersected with the middle-isomorphism open

$$
H:E^{q+1}\xrightarrow{\sim}E^{q+r},
\tag{4}
$$

which is nonempty by the symplectic-power witness.

For fixed $H$, the complement of a suitable open in (3) has codimension at least

$$
\left\lceil(1-\lambda_{q,r})R_q+1-\binom Ng\right\rceil.
\tag{5}
$$

The dimension subtracted here is that of the entire actual shift space; no independence among its effect on different sources is assumed.

## Lower-gap codimension

Consider the full exterior multiplication tensor

$$
E^q\otimes E^r\longrightarrow E^{q+r}.
\tag{6}
$$

All three slots are irreducible under $GL(W)$. Standard invariant Hermitian metrics, followed by one scalar normalization, make the source Gram operator the identity. Traces then give the coefficient and target Gram operators

$$
\frac BM I_{E^q},\qquad \frac BA I_{E^{q+r}}.
$$

The target dimension is $A$ because $N-(q+r)=q+1$. Thus the actual tensor has slope $\lambda_{q,r}$ in the [rank-stratum argument](robust-quartic-cycle-exclusion.md#enlarging-a-controlled-tensor-source).

Every nonzero source $c\in E^r$ has full coefficient-slice rank at least $R_q$. Choose a nonzero coordinate coefficient of $c$ on an $r$-set $I$. Coefficient columns indexed by $q$-sets $J\subset I^c$ and output rows indexed by $I\cup J$ give a diagonal submatrix with that nonzero coefficient, up to exterior signs. Its size is $\binom{N-r}q=R_q$.

For completeness, on a smooth affine source stratum of constant slice rank $\rho$, differentiating slice kernels shows that the tensor vanishes after projection to the coefficient kernel, source tangent, and target cokernel. The three Gram estimates therefore bound its tangent dimension by $\lambda_{q,r}\rho$. After projectivizing, the source parameter has dimension at most $\lambda_{q,r}\rho-1$, whereas its vanishing imposes $\rho$ coefficient conditions. It follows that the closed bad coefficient locus

$$
\mathcal Z_{q,r}
=\{\zeta\in E^q:\ker(\zeta:E^r\to E^{q+r})\ne0\}
$$

satisfies

$$
\operatorname{codim}\mathcal Z_{q,r}
\ge\left\lceil(1-\lambda_{q,r})R_q+1\right\rceil.
\tag{7}
$$

Closedness uses the proper incidence with the projective source. This is a full coefficient-space statement.

The slope is indeed less than one throughout the setup. Direct factorial cancellation gives

$$
\frac BM=\frac{q!(q+r+1)!}{r!(2q+1)!},
\qquad \frac AM=1+\frac r{q+1}>1.
$$

For fixed $q$, the first ratio increases with $r$, since its successive ratio is $(q+r+2)/(r+1)>1$. At $r=q-2$ it is $(q-1)/[2(2q+1)]<1/4$. Consequently

$$
\lambda_{q,r}<\frac12
\qquad(3\le r\le q-2).
\tag{8}
$$

## Entire shift family

For fixed $H$, a coefficient failing (3) lies in the image of

$$
\mathcal Z_{q,r}\times E^g\longrightarrow E^q,
\qquad (\zeta,\xi)\longmapsto\zeta-H\xi.
$$

The closure of this image has dimension at most $\dim\mathcal Z_{q,r}+\binom Ng$. Equations (2) and (7) make that closure proper and give (5). Removing it proves (3) simultaneously for all shifts, including exceptional ones.

For varying $H$, use instead the map

$$
E^{r-1}\times\mathcal Z_{q,r}\times E^g
\longrightarrow E^{r-1}\times E^q,
\qquad(H,\zeta,\xi)\longmapsto(H,\zeta-H\xi).
$$

Its source gains exactly the dimension of the additional $H$ coefficient space. The same codimension margin therefore proves the joint assertion. This is not a claim that one fixed $\eta$ works for every $H$.

## Two explicit families

For $r=q-4$, one has $N=3q-3$, $g=5$, and

$$
\frac BM=\frac{(q-2)(q-3)}{4(4q^2-1)}<\frac1{16},
\qquad A>M,
$$

so $\lambda_{q,q-4}<1/8$. The sufficient scalar inequality is

$$
\frac78\binom{2q+1}q>\binom{3q-3}5.
\tag{9}
$$

It holds at $q=9$, since $7\binom{19}9=646646>340032=8\binom{24}5$. The ratio of successive left binomials is

$$
\frac{R_{q+1}}{R_q}=\frac{2(2q+3)}{q+2}>3.
$$

For the right side of (9), the successive ratio is at most

$$
\left(\frac{3q-4}{3q-7}\right)^5
\le\left(\frac{23}{20}\right)^5<3
\qquad(q\ge9).
$$

Thus (9) holds throughout the range. In particular,

$$
\boxed{\quad
q\ge9\text{ odd},\ N=3q-3:
\ \eta+H\xi\text{ injects on }E^{q-4}
\text{ for every }\xi\in E^5.
\quad}
\tag{10}
$$

For $r=q-2$, one has $N=3q-1$, $g=3$, and (8) suffices. The inequality

$$
\frac12\binom{2q+1}q>\binom{3q-1}3
\tag{11}
$$

holds at $q=7$, since $\binom{15}7=6435>2280=2\binom{20}3$. Its left binomial again grows by a ratio greater than three, while the successive ratio on the right is at most $(q/(q-1))^3\le(7/6)^3<3$. Hence

$$
\boxed{\quad
q\ge7\text{ odd},\ N=3q-1:
\ \eta+H\xi\text{ injects on }E^{q-2}
\text{ for every }\xi\in E^3.
\quad}
\tag{12}
$$

More generally, for every fixed positive even gap $q-r$, condition (2) holds for all sufficiently large $q$: the shift dimension is polynomial in $q$, whereas $R_q$ grows exponentially and (8) supplies a uniform positive margin. No uniform assertion over growing gaps is made.

Both explicit ranges also admit one coefficient open working for every symplectic power $H=X^{(r-1)/2}$ simultaneously. Indeed, varying $X$ adds at most $\binom N2$ parameters to the shift incidence. The stronger scalar comparisons at the two starting values are

$$
7\binom{19}9>8\left[\binom{24}5+\binom{24}2\right],
\qquad
\binom{15}7>2\left[\binom{20}3+\binom{20}2\right].
$$

They persist by the same ratio argument: each summand on the right grows by a ratio less than three, while $R_q$ grows by a ratio greater than three. Thus (10) and (12) hold for all symplectic $X$ and all $\xi$ on a single full $\eta$-open. More generally, any algebraic family of $H$ is allowed after subtracting its dimension in (5); no such simultaneous assertion for the entire full even-form coefficient space is inferred.

## Factorized secondary output

Suppose (4) holds, and define the actual secondary operators

$$
T_{\eta,H}=H^{-1}\eta:E^r\longrightarrow E^{q+1},
\qquad K_{\eta,H}=\eta T_{\eta,H}.
$$

On the coefficient open (3),

$$
\boxed{\qquad
Hd=\eta c,\qquad d=c\xi,\qquad \xi\in E^g
\quad\Longrightarrow\quad c=d=0.
\qquad}
\tag{13}
$$

Indeed, $c$ and $\xi$ are both odd. Therefore

$$
(\eta+H\xi)c=\eta c+H\xi c
=Hd-Hc\xi=0,
$$

and (3) forces $c=0$. This argument does not require $\eta d=0$ or the differentiated square-zero equations.

In particular, (10) excludes every nonzero actual pair with $d=c\xi$, $\deg\xi=5$, in the principal secondary family on $3q-3$ variables for every odd $q\ge9$. Statement (12) gives the corresponding degree-three factor exclusion for the secondary family on $3q-1$ variables. These assertions can be intersected with all independently established generic opens, including the output line-factor and three-plane exclusions.

If a secondary class is changed by a boundary, the pair changes to $(c+Hv,d+\eta v)$. Thus a nonzero extra class cannot acquire a factorization

$$
d+\eta v=(c+Hv)\xi
$$

for any $v\in W$ and any $\xi$ of the indicated degree: applying (13) to that representative would make the class zero.

## Why one fixed low-rank pair is insufficient

For $d=c\xi$, the coefficient kernel in the [second-variation theorem](secondary-kernel-second-variation.md) simplifies exactly. The equations

$$
\theta d=0,\qquad\theta c=\Phi d
$$

are equivalent to

$$
\theta=\psi-\Phi\xi,\qquad \psi c=0,
$$

where $\Phi$ is arbitrary in $E^{r-1}$. Hence its rank is simply the multiplication rank of $c$ on $E^q$. This can be small for special $c$, and actual pairs may solve the coupled equations with coefficients in $\operatorname{Ann}(c)^q-H\xi$.

The theorem shows that the union of all such coefficient families is contained in a proper closed subset whenever (2) holds. Neither a large coefficient-syzygy space at a fixed pair, nor the absence of a common annihilator of all coefficients in one affine family, establishes generic occurrence. The whole coefficient-shift incidence has to be counted.

There is also a simpler obstruction to some restricted constructions. If

$$
\eta=-H\xi+a\psi,\qquad d=a\gamma\xi\ne0,
$$

with $a$ odd of degree $k$, then $a\xi\ne0$ and $\eta(a\xi)=0$. When $k+g\le r$, this violates the lower gap already, by multiplying the nonzero cycle to degree $r$ if necessary. The full shift theorem is stronger: it excludes (13) without requiring such a small auxiliary factor or a common low-degree cycle across the coefficient family.

## Remaining target

The coefficient-shift argument removes the entire source-times-odd-form family from the generic secondary problem. It does not show that every square-zero output factors this way, nor does it control arbitrary low-Jacobian-rank pairs. The remaining incidence still retains $Hd=\eta c$, $\eta d=0$, the second-variation rank bound, and the previously proved factor exclusions. No full secondary minimality theorem or unconditional all-dimensional RC propagation follows yet.
