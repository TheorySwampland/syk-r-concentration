# Source annihilation and the secondary shadow bound

Date: 2026-10-27. Author: Lacia research team. Status: a collective bound for the actual primitive correction and an unconditional secondary rank bound, awaiting independent review.

The unit entry was reread in full. The Markdown style skill was applied. No finite exterior instance, instance enumeration, or numerical rank calculation is used. The displayed decimal below approximates a single asymptotic scalar root; its defining equation is exact.

The actual source conormal equation makes every first primitive correction annihilate the entire secondary source kernel. This places the correction's full high-degree exterior shadow inside a space whose dimension is exactly the secondary rank. The resulting upper bound combines with the cubic shadow lower bound while retaining the correction. It gives a positive fraction of the full source rank, but does not establish secondary minimality or RC.

## Result

Let $q\ge29$ be odd, $N=3q-3$, and $E=\Lambda W$. For an actual even coefficient with middle isomorphism, write

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4},
\qquad
S_{H,\eta}=\eta H^{-1}\eta:E^{q-4}\longrightarrow E^{2q+1}.
\tag{1}
$$

Put

$$
k=q-4,\qquad m=2q-5,
\qquad B=\binom Nk,\qquad B_1=\binom N{k+1},
$$

$$
\tau=\operatorname{rank}S_{H,\eta},
\qquad
\Gamma_q=3B-B_1+\binom N2-9.
\tag{2}
$$

Let $\operatorname{Sh}_{m,k}(d)$ be the smallest number of $k$-subsets contained in a family of $d$ distinct $m$-subsets, with $\operatorname{Sh}_{m,k}(0)=0$. The Kruskal–Katona theorem computes this function using the initial colex family.

**Theorem.** On a nonempty open of full actual pairs $(H,\eta)$, and also for fixed $H=X^{(q-5)/2}$ and generic actual $\eta$, one has

$$
\boxed{
\operatorname{Sh}_{m,k}\bigl(\max\{0,\Gamma_q-3\tau\}\bigr)
\le\tau.
}
\tag{3}
$$

In particular,

$$
\boxed{
\operatorname{rank}S_{H,\eta}\ge\binom{N-6}{q-4}
\qquad(q\ge29\text{ odd}),
}
\tag{4}
$$

and the larger bound

$$
\boxed{
\operatorname{rank}S_{H,\eta}\ge\binom{N-5}{q-4}
\qquad(q\ge53\text{ odd})
}
\tag{5}
$$

holds in its stated range. The full implicit estimate has the asymptotic consequence

$$
\boxed{
\liminf_{\substack{q\to\infty\\q\text{ odd}}}
\frac{\operatorname{rank}S_{H,\eta}}{\binom{3q-3}{q-4}}
\ge t_*=0.16679079456\ldots,
}
\tag{6}
$$

where $t_*$ is the unique solution in $(0,1/3)$ of

$$
t_*=
\left(\frac{1-3t_*}{64}\right)^\alpha,
\qquad
\alpha=\frac{\log(3/2)}{\log3}.
\tag{7}
$$

The ranks in (6) are the generic ranks in the respective coefficient families. Equation (6) does not assert that the limiting fraction is already a valid bound at every finite $q$; (3)--(5) supply the finite-degree statements.

## Actual source and correction

Use the common generic open of the [cubic output theorem](cubic-cohomology-output-injection.md) and the [exact shadow sequence](secondary-shadow-primitive-correction.md). In particular, multiplication by $\eta$ is injective through degree $q-2$. Write

$$
K=\ker S_{H,\eta},\qquad \kappa=\dim K=B-\tau,
\qquad R=K/HW,
\qquad r=\dim R=\kappa-N.
\tag{8}
$$

For $c\in K$, its actual output is

$$
d=H^{-1}(\eta c),\qquad Hd=\eta c,\qquad \eta d=0.
\tag{9}
$$

The first source and cohomology shadows are

$$
\mathcal S_1=(WK+HE^2)/HE^2,
\qquad
\mathcal M_1=WR\subset H_\eta^{q+2}.
$$

The exact sequence identifies its kernel with a unique literal representative space $\mathcal D_1\subset E^{q+2}$:

$$
0\longrightarrow\mathcal D_1
\longrightarrow\mathcal M_1
\longrightarrow\mathcal S_1
\longrightarrow0.
\tag{10}
$$

Set $\delta_1=\dim\mathcal D_1$. Every $z\in\mathcal D_1$ has an actual presentation

$$
\boxed{
z=\sum_i v_id_i+\eta b,
\qquad
\sum_i v_ic_i=Hb,
\qquad v_i\in W,\quad b\in E^2,
\quad c_i\in K.
}
\tag{11}
$$

The sign and the same boundary repair in both equations are essential below.

## Literal annihilation of the source kernel

On the maximal-rank open for variation of the actual odd coefficient, the [source conormal identity](secondary-kernel-incidence.md#generic-radical-product-identity) is

$$
c_id_j+c_jd_i=0
\qquad(c_i,c_j\in K).
\tag{12}
$$

For clarity, this identity requires only $\eta$ variation at fixed $H$. The symmetric secondary form is

$$
b_\eta(c,c')=\int_W(\eta c)H^{-1}(\eta c').
$$

Extend kernel vectors to local sections on its maximal-rank open. Differentiating in an arbitrary actual direction $\theta\in E^q$ gives

$$
0=\int_W\theta(cd'+c'd).
$$

Perfect exterior duality proves (12). Thus (12) is valid for generic coefficients at the fixed power as well as on a generic full-pair open. No full-$H$ specialization is used to obtain it.

**Proposition.** The entire actual source kernel annihilates the first primitive correction:

$$
\boxed{K\mathcal D_1=0\quad\text{literally in }E.}
\tag{13}
$$

Take $c\in K$, let $d$ be its output, and use (11). Since $c$ and $v_i$ are odd, (12) gives

$$
c\sum_i v_id_i
=-\sum_i v_i cd_i
=\sum_i v_ic_i d
=Hb\,d
=\eta b c.
$$

On the other hand, $c\eta b=-\eta b c$, because $c$ and $\eta$ are odd while $b$ is even. The two terms cancel, proving (13).

This is stronger than the previously recorded product identities $\mathcal D_1R=0$ and $\mathcal D_1^2=0$. It couples the correction to the actual source space whose codimension is the rank being estimated.

Under the perfect pairing between $E^k$ and $E^{N-k}=E^{2q+1}$, let $K^\perp$ denote the annihilator of $K$. Equation (13) gives

$$
\boxed{
E^{q-1}\mathcal D_1\subseteq K^\perp,
\qquad
\dim K^\perp=B-\kappa=\tau.
}
\tag{14}
$$

The dimension in (14) is exact. No moving-radical cost or boundary quotient is added to it.

## Collective shadow inequality

For any exterior subspace $D\subset E^{q+2}$ of dimension $d$, one has

$$
\dim(E^{q-1}D)\ge\operatorname{Sh}_{m,k}(d),
\qquad m=2q-5,\quad k=q-4.
\tag{15}
$$

Indeed, choose a multiplicative exterior monomial order and a row-reduced basis of $D$. Its $d$ leading supports are $(q+2)$-sets. Multiplication by a monomial disjoint from a leading support preserves that leading term with the extra support appended. Thus the leading supports of $E^{q-1}D$ contain the corresponding upper shadow. Taking complements converts it to the $k$-shadow of $d$ distinct $m$-sets. Kruskal–Katona proves (15).

The exact colex theorem and the continuous form used below are stated in the introduction of Peter Keevash's [*Shadows and intersections: stability and new proofs*](https://arxiv.org/pdf/0806.2023). In particular, if $d=\binom xm$ for real $x\ge m$, then iterated shadow growth gives $\operatorname{Sh}_{m,k}(d)\ge\binom xk$.

Applying (15) to (14) gives the collective upper constraint

$$
\boxed{\operatorname{Sh}_{m,k}(\delta_1)\le\tau.}
\tag{16}
$$

The other side of the argument is the established cubic shadow growth. For $r\ge3$,

$$
\dim\mathcal M_1\ge3(N+r-3)=3\kappa-9,
\qquad
\dim\mathcal S_1\le B_1-\binom N2.
$$

Therefore

$$
\delta_1\ge3\kappa-9-B_1+\binom N2
=\Gamma_q-3\tau.
\tag{17}
$$

The same inequality holds for $r\le2$ because its right side is then nonpositive. Indeed, $\kappa\le N+2$, while

$$
B_1\ge\binom N3\ge\binom N2+3N-3
\qquad(N\ge84).
$$

Combining (16)--(17), nonnegativity of $\delta_1$, and monotonicity of the shadow function proves (3).

Even the weaker normalized shadow inequality would already give

$$
\delta_1\le\frac{\binom N{q+2}}B\,\tau,
\qquad
\tau\ge
\frac{B\Gamma_q}{\binom N{q+2}+3B},
\tag{18}
$$

whose asymptotic rank fraction is $1/67$. The complete shadow function in (3) is substantially stronger, as the next two sections show.

## Uniform explicit bound

There is a useful general consequence of (3). For an integer $s$ with $N-s\ge m$, put

$$
T_s=\binom{N-s}k,
\qquad D_s=\binom{N-s}m.
$$

Since $\operatorname{Sh}_{m,k}(D_s)=T_s$, one has

$$
\boxed{
\Gamma_q\ge3T_s+D_s
\quad\Longrightarrow\quad\tau\ge T_s.
}
\tag{19}
$$

If $\tau<T_s$, the hypothesis would imply $\delta_1\ge\Gamma_q-3\tau>D_s$. Equation (16) would then force $\tau\ge T_s$, a contradiction.

Take first $s=6$. Here $D_6=T_6$, since $N-6-m=k$. Also

$$
\frac{T_6}{B}
=\prod_{i=0}^{5}\frac{2q+1-i}{3q-3-i}
\le\left(\frac{2q+1}{3q-3}\right)^6
<\left(\frac57\right)^6
\qquad(q\ge29).
$$

Meanwhile,

$$
\frac{\Gamma_q}{B}
\ge3-\frac{B_1}{B}
=\frac{q-10}{q-3}
\ge\frac{19}{26}
>4\left(\frac57\right)^6.
$$

Thus $\Gamma_q>4T_6$, and (19) proves (4). Every factor in the product for $T_6/B$ is greater than $2/3$, so (4) in particular gives a uniform rank fraction greater than $64/729$.

For $s=5$,

$$
\frac{D_5}{T_5}=\frac{2q-4}{q-3}.
$$

If $q\ge53$, then

$$
\frac{T_5}{B}<\left(\frac7{10}\right)^5,
\qquad
3+\frac{D_5}{T_5}\le\frac{126}{25},
\qquad
\frac{\Gamma_q}{B}\ge\frac{43}{50}.
$$

The exact rational comparison

$$
\frac{126}{25}\left(\frac7{10}\right)^5
<\frac{43}{50}
$$

therefore gives $\Gamma_q>3T_5+D_5$. Equation (19) proves (5).

## Asymptotic fraction

Consider a subsequence along which $\tau/B$ tends to $t$. If $t\ge1/3$, (6) is immediate. Suppose $t<1/3$. Then

$$
\frac{\Gamma_q-3\tau}{B}\longrightarrow1-3t>0,
\qquad
\frac{\binom Nm}{B}
=\frac{\binom N{q+2}}{\binom N{q-4}}
\longrightarrow64.
\tag{20}
$$

Let $x_q$ be the real number defined by

$$
\binom{x_q}m=\Gamma_q-3\tau.
$$

The ratio in (20), binomial monotonicity, and fixed-shift binomial asymptotics imply

$$
x_q=N-a+o(1),\qquad
3^{-a}=\frac{1-3t}{64}.
\tag{21}
$$

One can obtain the fixed-shift limits directly by integrating the logarithmic derivative of $\binom{x}{m}$: uniformly for bounded $a$, the sum $\sum_{j=0}^{m-1}(N-a-j)^{-1}$ tends to $\log3$. The analogous sum with $k$ tends to $\log(3/2)$. The positive ratio in (20) first bounds $N-x_q$, after which these uniform limits give (21).

The continuous shadow bound applied to (3) now gives

$$
t\ge\lim\frac{\binom{x_q}k}{B}
=\left(\frac23\right)^a
=\left(\frac{1-3t}{64}\right)^\alpha.
\tag{22}
$$

The right side is strictly decreasing on $[0,1/3]$, while the left side is strictly increasing. Their unique intersection is (7), so (22) implies $t\ge t_*$. This proves (6).

## Comparison and scope

The earlier [primitive-correction bound](secondary-shadow-primitive-correction.md#corrected-radical-bound) retained an uncontrolled $\delta_1$ and made its one-third rank estimate conditional on $\delta_1=0$. The present theorem does not remove that term by assumption. It bounds its collective shadow using the new literal source identity (13), and then eliminates its dimension between two proved inequalities.

The [source-height exclusion](global-source-height-cyclic-growth.md) and [primitive-tail nondegeneracy](secondary-decomposable-pencil-rank.md) control specified source families; their proved proportional-height ranges give rank fractions tending to zero in the full source dimension $B$. The older [two-volume rank witness](symplectic-middle-rank-witness.md) concerns the different middle operator on $3q-1$ variables. These do not already give the bound (3) for the present $3q-3$ secondary family.

All arguments retain the same actual coefficients and the literal repair in (11). The theorem supplies a collective upper constraint on the correction and a positive secondary rank fraction. It does not prove $K=HW$, does not construct an injective stationary pencil member, and does not add a complete RC range.
