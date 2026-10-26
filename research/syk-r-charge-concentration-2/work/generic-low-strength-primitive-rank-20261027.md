# Generic low-strength primitive compatibility

Date: 2026-10-27. Author: Lacia research team. Status: a generic-coefficient multiplier-rank improvement, awaiting independent review. The unit entry was reread in full. No finite exterior instance, instance enumeration, or numerical rank certificate is used.

For a generic balanced coefficient, a dimension estimate excludes every nonzero primitive compatibility bracket of product strength at most two in a degree slightly above the balanced injection range. Combining this exclusion with actual primitive reconstruction and the full family of Koszul strand classes gives

\[
\boxed{\qquad
\rho(b)\ge\left(\sqrt{\frac{41}{10}}-o(1)\right)q^{3/2}
\qquad(0\ne b\in H_\gamma^{q+1}).
\qquad}
\tag{1}
\]

The constant is approximately $2.02484567$. The coefficient open is independent of $b$. This improves the generic-coefficient constant slightly beyond the [uniform balanced-coefficient bound with constant two](low-degree-primitive-rank-and-high-strand-20261027.md). It supplies neither a multiplier-rank stratum dimension estimate nor the projected $9\rho$ conormal bound.

## Uniform exclusion of a product carrier

Let $V$ have dimension $n$, and fix positive integers $q,s$ with $q+2s+1\le n$. Put

\[
A_s=\binom ns,\qquad A_{s+1}=\binom n{s+1},\qquad
R_{q,s}=\binom{n-2s-1}{q}.
\]

Let $X_s\subset\mathbb P(\Lambda^{2s+1}V)$ be the closure of the forms expressible as a sum of two products

\[
z=\eta_1p_1+\eta_2p_2,
\qquad
\eta_i\in\Lambda^sV,\quad p_i\in\Lambda^{s+1}V.
\tag{2}
\]

The projective product image has dimension at most $A_s+A_{s+1}-2$, and its secant join has dimension at most

\[
\dim X_s\le 2A_s+2A_{s+1}-3.
\tag{3}
\]

Taking the closure also includes border product strength at most two. No classification of the forms in this closure is required.

Every nonzero $z\in\Lambda^{2s+1}V$ has multiplication rank at least $R_{q,s}$ on $\Lambda^qV$. To see this, choose a nonzero coordinate coefficient of $z$ on a $(2s+1)$-subset $T$. Restrict the input to degree-$q$ forms on the coordinate complement of $T$, and project the output onto monomials containing $T$. The resulting map is the nonzero selected scalar times wedge multiplication by the monomial on $T$, and has rank $R_{q,s}$.

Consequently, if

\[
\boxed{\qquad
\binom{n-2s-1}{q}
>2\binom ns+2\binom n{s+1}-3,
\qquad}
\tag{4}
\]

there is a nonempty Zariski open $\mathcal U_s\subset\Lambda^qV$ such that

\[
\gamma\in\mathcal U_s,\quad [z]\in X_s
\quad\Longrightarrow\quad \gamma z\ne0.
\tag{5}
\]

Indeed, in the closed incidence of pairs $(\gamma,[z])$ satisfying $\gamma z=0$, each fiber over $[z]$ has codimension at least $R_{q,s}$ in coefficient space. Equations (3)--(4) make the incidence dimension strictly smaller than $\dim\Lambda^qV$. The coefficient projection is closed because $X_s$ is projective. Its complement is the required open. This argument excludes all the carrier forms simultaneously.

## Actual primitive reconstruction

Now let $q\ge5$ be odd, let $n=3q-2$, and let $\gamma$ be balanced. Fix an integer $1\le s\le q-3$ satisfying (4), and restrict $\gamma$ to the intersection of the balanced open with $\mathcal U_s$. This intersection is nonempty.

For any form $\alpha\in\Lambda^{q+1}V$ whose class in $\Lambda V/(\gamma)$ is nonzero, define

\[
J_s(\alpha)=\{\eta\in\Lambda^sV:\eta\alpha\in\gamma\Lambda^{s+1}V\},
\qquad
r_s(\alpha)=\operatorname{codim}J_s(\alpha).
\]

Balancedness makes multiplication by $\gamma$ injective in degree $s+1\le q-2$. Hence every $\eta\in J_s(\alpha)$ has a unique primitive

\[
\eta\alpha=\gamma P(\eta),
\qquad
P:J_s(\alpha)\longrightarrow\Lambda^{s+1}V.
\tag{6}
\]

The actual products satisfy

\[
\gamma\bigl(\eta P(\theta)-(-1)^s\theta P(\eta)\bigr)=0
\qquad(\eta,\theta\in J_s(\alpha)).
\tag{7}
\]

The bracket in (7) belongs to the carrier (2) whenever it is nonzero. Thus (5) forces the literal compatibility

\[
\boxed{\qquad
\eta P(\theta)=(-1)^s\theta P(\eta)
\qquad(\eta,\theta\in J_s(\alpha)).
\qquad}
\tag{8}
\]

This step uses the low product strength of the whole bracket; neither individual primitive nor multiplier is assumed decomposable.

The [monomial reconstruction theorem](monomial-star-reconstruction.md#result), with correction degree one, applies whenever

\[
r_s(\alpha)<B_s,
\qquad
B_s=\binom{n-2s-1}{s},
\qquad n\ge3s+1.
\tag{9}
\]

It yields one $u\in V$ with $P(\eta)=\eta u$ on $J_s(\alpha)$. The parity-correct normalization is

\[
\alpha_0=\alpha-(-1)^s\gamma u.
\]

Equation (6) then gives $J_s(\alpha)\subseteq\operatorname{Ann}(\alpha_0)^s$. The normalization is nonzero because $\alpha$ was nonzero modulo $(\gamma)$. The same coordinate-minor argument used above gives

\[
\operatorname{rank}(\alpha_0:\Lambda^sV\longrightarrow\Lambda^{q+s+1}V)
\ge L_s,
\qquad
L_s=\binom{n-q-1}{s}=\binom{2q-3}{s}.
\]

Since that rank is at most $r_s(\alpha)$, the simultaneous strict inequalities $r_s(\alpha)<B_s$ and $r_s(\alpha)<L_s$ are impossible. We have proved the exact conditional statement

\[
\boxed{\qquad
r_s(\alpha)\ge
\min\left\{\binom{2q-3}{s},\binom{3q-3-2s}{s}\right\}
\quad\text{if (4) and }n\ge3s+1.
\qquad}
\tag{10}
\]

The open in this result is independent of $\alpha$. In particular (10) holds for every nonzero actual cohomology class $b\in H_\gamma^{q+1}$, with $r_s(b)=\dim(\Lambda^sV\,b)$.

## Actual strand inequality

Put $\ell=q-3$. For a nonzero class $b\in H_\gamma^{q+1}$, retain its actual quadratic factor family

\[
\mathcal T_b=\{x\mapsto\kappa_x(w):w\in\Lambda^\ell V\,b\},
\qquad
h=\operatorname{rank}_{\operatorname{Frac}(S)}\mathcal T_b,
\quad S=\operatorname{Sym}(V^*),
\]

and its saturated generic image $F\subset S\otimes H_\gamma^q$. The balanced kernel gives $F_0=F_1=0$.

For each $0\le s\le\ell$, put $j=\ell-s$. The [actual Koszul-cycle isomorphism](factor-koszul-cycle-and-shifted-pencil-20261025.md#every-cohomological-cycle-is-an-actual-column) sends every class $\eta b\in\Lambda^sV\,b$ to the cycle

\[
\Phi_j(\eta b)=\sum_{|I|=j}\kappa(e_I\eta b)\otimes e_I^*.
\]

All its quadratic coefficients belong to $\mathcal T_b\subset F_2$. The isomorphism into the full balanced kernel is injective, and there are no boundaries in $F$ in this degree because $F_1=0$. Therefore

\[
r_s(b)\le\beta_{j,j+2}(F).
\tag{11}
\]

The [lex linear-strand bound](high-linear-strand-bound-20261025.md#saturated-quadratic-image) gives, with $M=\binom{h+2}{2}$,

\[
\boxed{\qquad
r_s(b)\le
\binom M{q-1-s}-\binom{h+1}{q-1-s}.
\qquad}
\tag{12}
\]

Equations (10) and (12) are exact inequalities for the same actual class, coefficient, and saturated quadratic image. No decomposition of an abstract Koszul cycle is used.

## A rational asymptotic choice

Take

\[
\alpha=\frac{51}{100},\qquad s=\lfloor\alpha q\rfloor,
\qquad a=\frac{41}{20},
\]

and let $q$ tend to infinity through odd integers. For sufficiently large $q$, all the degree conditions above hold, and $2s\ge q$. Thus the second binomial in (10) is the smaller one.

Write $H(t)=-t\log t-(1-t)\log(1-t)$. The standard factorial estimate gives

\[
\log\binom{cq+O(1)}{dq+O(1)}
=cq\,H(d/c)+O(\log q)
\qquad(0<d<c),
\tag{13}
\]

where $c,d$ are fixed. The exponential gap in (4) is

\[
g_1=(3-2\alpha)H\left(\frac1{3-2\alpha}\right)
-3H\left(\frac\alpha3\right),
\]

and it is strictly positive:

\[
0.0046717<g_1<0.0046718.
\tag{14}
\]

Hence (4) holds for all sufficiently large $q$, not merely along a subsequence.

If $M\le aq$, then (12), after dropping its nonnegative second binomial, would give

\[
\binom{3q-3-2s}{s}
\le\binom{\lfloor aq\rfloor}{q-1-s}.
\tag{15}
\]

The logarithm of the left side minus that of the right side, divided by $q$, tends to

\[
g_2=(3-2\alpha)H\left(\frac\alpha{3-2\alpha}\right)
-aH\left(\frac{1-\alpha}{a}\right),
\]

which is again strictly positive:

\[
0.0021986<g_2<0.0021987.
\tag{16}
\]

Thus (15) is impossible for all sufficiently large $q$, and

\[
\boxed{\qquad
\binom{h+2}{2}>\frac{41}{20}q,
\qquad
h\ge\sqrt{\frac{41}{10}q}-O(1).
\qquad}
\tag{17}
\]

The signs in (14) and (16) can be checked with rational arithmetic rather than a numerical entropy assumption. Expand each logarithm by

\[
\log x=2\sum_{k=0}^{19}\frac{t^{2k+1}}{2k+1}+\varepsilon,
\qquad t=\frac{x-1}{x+1},
\qquad
|\varepsilon|\le\frac{2|t|^{41}}{41(1-t^2)}.
\tag{18}
\]

For $g_1$, the logarithm arguments are $99/50,49/50,3,51/100,249/100$, with respective coefficients $99/50,-49/50,-3,51/100,249/100$. For $g_2$, they are $99/50,51/100,147/100,41/20,49/100,39/25$, with respective coefficients $99/50,-51/100,-147/100,-41/20,49/100,39/25$. All these arguments have $|t|\le1/2$. Substitution in (18) proves the rational intervals (14) and (16). These are scalar estimates in a uniform asymptotic proof, not exterior instance calculations.

## Multiplier-rank consequence

Let $B=(\ker[\Lambda^\ell V\xrightarrow{b}H_\gamma^{2q-2}])^\perp$, let $r=\dim B=\rho(b)$, and let $c$ be the generic dimension of $\ker(\iota_x|_B)$. The [actual factor and contraction-shadow theorem](fixed-column-contraction-shadow-amplification-20261025.md#actual-quadratic-factor-space) gives

\[
h\le c,
\qquad
r\ge c+\operatorname{sh}_\ell(c).
\]

For $c\le\ell+1$, the latter bound is $r\ge c(\ell+1)-\binom c2$; for $c>\ell+1$, it gives $r\ge\binom{\ell+2}{2}$. Both alternatives, together with (17), imply (1).

For an exact eventual form, define

\[
H_q=\left\lfloor\frac{\sqrt{\frac{82}{5}q+1}-3}{2}\right\rfloor+1.
\]

Equation (17) gives $h\ge H_q$. For all sufficiently large odd $q$, $H_q\le q-2$, and monotonicity of the small-kernel shadow bound gives

\[
\boxed{\qquad
\rho(b)\ge H_q(q-2)-\binom{H_q}{2}.
\qquad}
\tag{19}
\]

The improvement comes from a coefficient-wide exclusion of the actual primitive brackets. The uniform balanced-coefficient estimate with constant two does not require this additional generic open. Neither estimate settles the original RC proposition or gives the conormal dimension bound for the surviving multiplier-rank strata.
