# Source-factor even-block barrier

Date: 2026-10-25. Author: Lacia research team. Status: a relative image-intersection estimate and a stronger necessary corank condition, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [source-factor corank barrier](source-factor-corank-barrier.md) charges the free coefficient equation and forces a surviving line-factor source onto a large-corank locus of the whole restricted secondary form. The weighted primitive-output rank estimate in that note can also control the low row-rank branch after eliminating the even source block. The missing ingredient is a relative intersection estimate: the projection loss is bounded in terms of the particular odd-source slice rank, rather than by the dimension of the entire even source space.

The resulting theorem forces exponentially large corank in a smaller, intrinsic even-source restriction. It does not yet exclude that high-corank locus.

## Statement

Let $q=2s+3\ge31$ be odd, let $N=3q-3$, and let $X\in\Lambda^2W$ be nondegenerate. Put

$$
H=X^{s-1},\qquad
K_{\eta,H}=\eta H^{-1}\eta,
\qquad
R_s=\binom{2s-3}{s-2}=\binom{q-6}{(q-7)/2}.
\tag{1}
$$

Use the inverse symplectic form to define $x^\perp\subset W$. For $\ell=\mathbb Cx$, define the canonical even-source subspace

$$
A_\ell=
\frac{x\Lambda^{q-5}(x^\perp/\ell)}{\mathbb CHx}
\subset
\frac{x\Lambda^{q-5}(W/\ell)}{\mathbb CHx}.
\tag{2}
$$

The numerator in (2) denotes its natural image in $\Lambda^{q-4}W$. Let

$$
j_\ell(\eta)=
\operatorname{corank}\bigl(B_{\eta,H}|_{A_\ell}\bigr),
\qquad
B_{\eta,H}(c,c')=\int_W(\eta c)H^{-1}(\eta c').
\tag{3}
$$

**Theorem.** There is a nonempty Zariski-open set of actual $\eta\in\Lambda^qW$ such that, simultaneously for every line $\ell$,

$$
\boxed{
c\in\ker K_{\eta,H}\setminus HW,\qquad
c\in x\Lambda^{q-5}(W/\ell)
\quad\Longrightarrow\quad
j_\ell(\eta)>
\left\lfloor\frac{R_s}{128}-2N\right\rfloor.
}
\tag{4}
$$

In particular, the nondegenerate even-source locus contains no such source. The threshold in (4) is positive throughout the stated range and grows exponentially with $q$.

The restriction in (2) is independent of the choice of Darboux partner or symplectic complement. The theorem concerns the symplectic-power specialization of $H$. A full-coefficient statement is not inferred from this condition on its special even-source subbundle.

## Actual block

Choose a local Darboux splitting for the line,

$$
W=U\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad X=L+xy,\qquad M=\dim U=3q-5,
\qquad p=s-1.
\tag{5}
$$

Write

$$
\eta=\beta+x\alpha+y\delta+xy\varepsilon,
\qquad
c=xa+xyb,
\tag{6}
$$

with degrees $(q,q-1,q-1,q-2)$ for $(\beta,\alpha,\delta,\varepsilon)$ and $(q-5,q-6)$ for $(a,b)$. Let

$$
\mathcal A=\Lambda^{q-5}U/\mathbb CL^p,
\qquad
\mathcal B=\Lambda^{q-6}U,
\qquad
\mathcal P=P_U^{q+1}.
\tag{7}
$$

The quotient $\mathcal A$ is identified with its Lefschetz complement. Define actual projected multiplication maps by

$$
L^{p-1}R_\delta(a)=\Pi(\delta a),
\qquad
L^{p-1}S_\beta(b)=\Pi(\beta b),
\tag{8}
$$

where $\Pi$ projects to $L^{p-1}\mathcal P$. The primitive component of $d=H^{-1}\eta c$ is exactly

$$
z=d_0=p^{-1}\bigl(S_\beta(b)-R_\delta(a)\bigr).
\tag{9}
$$

Equip $\mathcal P$ with the nondegenerate symmetric pairing

$$
Q(z,z')=\int_U L^{p-1}zz'.
$$

The actual equation $\delta z=0$ is equivalent to $R_\delta^*Qz=0$. The even-source restriction in (3) is, up to the nonzero scalar $p^{-1}$,

$$
G_\delta=R_\delta^*QR_\delta.
\tag{10}
$$

The remaining free coefficient equations are affine equations in $(\alpha,\varepsilon)$ with linear part

$$
(\alpha,\varepsilon)\longmapsto(\alpha z,\varepsilon z).
\tag{11}
$$

Their right sides are the actual terms $\beta d_1$ and $\delta d_1-\beta d_{12}$. They are retained in every dimension count below. The other equation $\beta z=0$ may be dropped when obtaining an upper bound for the bad incidence; it is not asserted to be automatic.

Work on the simultaneous [shifted-row open](shifted-odd-row-factor-exclusion.md). On this open, $(a,b)\mapsto S_\beta(b)-R_\delta(a)$ is injective after removing the forced scalar, for every line. In particular, $R_\delta$ is injective and every nonforced source has $z\ne0$.

## Uniform rank bound

For $a\in\mathcal A$ and $b\in\mathcal B$, let

$$
u(a)=\operatorname{rank}(\delta\mapsto R_\delta(a)),
\qquad
r(b)=\operatorname{rank}(\beta\mapsto S_\beta(b)),
\qquad
I_b=\operatorname{im}(\beta\mapsto S_\beta(b)).
\tag{12}
$$

The coefficient slots in (12) are the full actual exterior spaces. The one-block versions of the shifted-row Gram argument give affine source-rank-stratum bounds

$$
\dim\{a:u(a)=u\}<\frac u8,
\qquad
\dim\{b:r(b)=r\}<\frac r{32},
\tag{13}
$$

for nonzero strata in the present range. Moreover,

$$
r(b)\ge R_s\qquad(b\ne0).
\tag{14}
$$

Here the exact slopes for the restricted primitive coefficient tensors are

$$
\lambda_A=
\frac{\dim\mathcal A}{\dim P_U^{q-1}}
+\frac{\dim\mathcal A}{\dim\mathcal P},
\qquad
\lambda_B=
\frac{\dim\mathcal B}{\dim P_U^q}
+\frac{\dim\mathcal B}{\dim\mathcal P}.
\tag{15}
$$

The first ratio in $\lambda_A$ is less than $1/12$. For $q\ge11$, the second is less than $1/24$: its binomial ratio is bounded by

$$
\frac{(q-4)(q-3)(q-2)(q+1)}
{4(2q-1)(2q-3)(3q-4)(q-5)}
<\frac1{24}.
$$

The first ratio in $\lambda_B$ is less than $1/48$, and the second is less than $1/96$, because

$$
\frac{\dim\mathcal B}{\dim\mathcal P}
=\frac{(q-4)(q-3)(q-2)(q+1)}
{4(2q+1)(2q-1)(2q-3)(3q-4)}
<\frac1{96}.
\tag{16}
$$

For (16), pair $(q+1)(q-4)/[(2q+1)(2q-1)]<1/4$ and use the remaining factors $<1/2$ and $<1/3$. Enlarging a primitive coefficient slot to its full actual slot preserves (13): a full rank-$r$ stratum is a union of restricted strata of rank at most $r$. The lower bound (14) is the highest-weight slice bound in the same shifted-row theorem.

For $0\ne z\in\mathcal P$, write $\rho(z)$ for the full rank of (11). The weighted [primitive-output rank-stratum estimate](source-factor-corank-barrier.md#primitive-output-rank-stratum) gives

$$
\dim\{z\in\mathcal P:\rho(z)=\rho\}
\le\mu_q\rho,
\qquad
\mu_q<\frac{64}{3}<24.
\tag{17}
$$

This estimate applies to the whole actual rank stratum, not just to the severe low-rank cone. To specify the constant, let

$$
t=\dim\mathcal P,\qquad
f=\binom M{q-5}-1+\binom M{q-4}-M.
$$

The weighted estimate is

$$
\mu_q=\frac tf(1+\gamma_q),
\qquad
\gamma_q=\frac{9q-4}{12(3q-4)}<\frac13.
\tag{18}
$$

Its weighting retains the separate two free product ranks. Their annihilator Hilbert function gives $\rho_1\le[2q/(q-4)]\rho_0$, rather than assigning the larger target Gram scalar to both ranks.

For clarity, $t/f<16$ follows without asymptotic notation. Put $f_{\rm raw}=\binom{3q-4}{q-4}$, so $f=f_{\rm raw}-(3q-4)$. Then

$$
\frac t{f_{\rm raw}}
=\frac{4(2q-3)(2q-1)(q-5)}{(q+1)(q-2)(q-3)},
$$

$$
16-\frac t{f_{\rm raw}}
=\frac{12(4q^2-13q+13)}{(q+1)(q-2)(q-3)}
>\frac6{q+1}.
\tag{19}
$$

Since $f_{\rm raw}\ge\binom{3q-4}{3}$ and $(3q-5)(3q-6)>16(q+1)$ for $q\ge7$, the gap in (19) exceeds $16(3q-4)/f_{\rm raw}$. This proves $t/f<16$ and (17).

## Relative image intersection

There is a nonempty coefficient open on which, simultaneously for every line and every nonzero $b\in\mathcal B$ of actual slice rank $r$,

$$
\boxed{
\dim\bigl(R_\delta(\mathcal A)\cap I_b\bigr)
\le\frac{5r}{32}+N.
}
\tag{20}
$$

Here is the dimension estimate that gives (20). For fixed $[a],[b]$ of ranks $u,r$, the condition

$$
R_\delta(a)\in I_b
\tag{21}
$$

imposes at least $\max(0,u-r)$ independent linear conditions on the actual $\delta$ coefficient. The projective rank-stratum costs are at most $u/8-1$ and $r/32-1$. Therefore the incidence of $(\delta,[a],[b])$ satisfying (21), minus the dimension of the $\delta$-space, is bounded above by

$$
\sup_u\left(\frac u8-1-\max(0,u-r)\right)
+\frac r{32}-1
\le\frac{5r}{32}-2.
\tag{22}
$$

Because $R_\delta$ is injective on the chosen open, an intersection of dimension $\kappa$ in (20) supplies a projective $a$-fiber of dimension $\kappa-1$. The locus of such $\delta$ consequently has codimension at least

$$
\kappa+1-\frac{5r}{32}.
\tag{23}
$$

There are finitely many integer ranks. Allowing the line to move costs $N-1$ parameters. Removing the proper closures of the exceptional strata yields (20), with the harmless slack displayed there. Local Darboux splittings are bundle coordinates and carry no further parameter cost.

The estimate in (20) is relative to the particular rank $r$. Replacing its right side by $\dim\mathcal A$ would not suffice for the low-rank branch.

## Elimination of the even source block

Fix a line and a constant-corank stratum $j=\operatorname{corank}G_\delta$. On an algebraic open chart of that stratum, choose a complement to the radical on which $G_\delta$ is nondegenerate. Its image $V'\subset R_\delta(\mathcal A)$ is nondegenerate for $Q$. Write the remaining radical image as $V_{\rm rad}$, of dimension $j$, and let $\pi$ be the $Q$-orthogonal projection away from $V'$.

Solving the $V'$ component of $R_\delta^*Qz=0$ eliminates the corresponding component of $a$. The primitive output then has the necessary form

$$
z=p^{-1}\bigl(\pi S_\beta(b)-R_\delta(a_{\rm rad})\bigr),
\qquad a_{\rm rad}\in\operatorname{rad}G_\delta.
\tag{24}
$$

The remaining radical orthogonality equations may be retained or dropped; dropping them only enlarges the bad incidence. The complement choices are made on charts of the fixed-corank bundle and add no parameters.

For a fixed nonzero $b$ of rank $r$, the affine $\beta$-map in (24) has rank

$$
r'\ge r-\dim(V'\cap I_b)
\ge\frac{27r}{32}-N,
\tag{25}
$$

by (20). Fix a projective representative of $b$ on a chart and allow the $j$ affine parameters $a_{\rm rad}$. On the rank-$\rho$ locus of nonzero $z$, (17) bounds the possible output dimension by

$$
\min(r',\mu_q\rho).
$$

Consequently the condition that (24) have such a $z$ costs at least $r'-\min(r',\mu_q\rho)$ conditions on $\beta$. For each resulting $(\beta,\delta,a,b)$, the actual affine equation in $(\alpha,\varepsilon)$ costs $\rho$ additional conditions, or has no solution. The projective $b$-stratum costs at most $r/32-1$ and $a_{\rm rad}$ costs $j$. The total coefficient codimension for a fixed line is thus at least

$$
r'+\rho-\min(r',\mu_q\rho)-\frac r{32}-j+1
\ge\frac{r'}{\mu_q}-\frac r{32}-j+1.
\tag{26}
$$

The last inequality is elementary: for $\mu\ge1$, the minimum over $\rho\ge0$ of $r'+\rho-\min(r',\mu\rho)$ is $r'/\mu$. If $\mu_q<1$, the stronger lower bound $r'$ can be used instead; the stated range permits the uniform upper constant $64/3$ in either case.

Using (17), (25), and $r'\ge0$, the right side of (26) has the strict lower bound

$$
\frac{3}{64}\left(\frac{27r}{32}-N\right)-\frac r{32}-j+1
=\frac{17r}{2048}-\frac{3N}{64}-j+1
>\frac r{128}-\frac{3N}{64}-j+1.
\tag{27}
$$

The positive lower bound in (25) is automatic in the range used below. Allowing the line to vary now gives bad-coefficient codimension greater than

$$
\boxed{
\frac{R_s}{128}-\frac{67N}{64}-j+2
}
\tag{28}
$$

for the branch $b\ne0$.

## Pure even branch and threshold

If $b=0$, the full equation $R_\delta^*Qz=0$ forces $a$ into $\operatorname{rad}G_\delta$. A nonzero projective source has $j-1$ parameters and $z=-p^{-1}R_\delta(a)\ne0$. The full free block rank is at least

$$
R_q=\binom{2q-5}{q-1}.
$$

The same affine free-equation argument gives codimension at least

$$
R_q-j-N+2.
\tag{29}
$$

No elimination of $\beta$ is needed in this branch. The elementary binomial inclusion $R_q\ge R_s$ is sufficient below.

Put

$$
J=\left\lfloor\frac{R_s}{128}-2N\right\rfloor.
\tag{30}
$$

For $q\ge31$, write $n=q-6\ge25$. Binomial unimodality gives

$$
R_s\ge\binom n5>576N,
\qquad N=3(n+5).
\tag{31}
$$

Indeed $\binom n5/(n+5)$ increases with $n$, and at the scalar endpoint $n=25$ it equals $1771>1728$. This verifies a general binomial inequality; no exterior instance is being evaluated.

For every $j\le J$, (28) is greater than $61N/64+2$, while (29) is also positive by $R_q\ge R_s$ and (31). There are finitely many corank and multiplication-rank strata. Their bad coefficient images therefore have proper closures. Intersecting the complementary open with the shifted-row open and the relative-intersection open proves (4).

## Actual conormal target

There is an exact next condition on the remaining high-corank locus. Let $Z$ be a smooth constant-corank stratum of the actual even coefficient $\delta$, put $J=\ker G_\delta$, and write $z_a=R_\delta(a)$ for $a\in J$. Differentiating the restricted Gram form in a tangent direction $\gamma\in T_\delta Z$ gives

$$
0=(\partial_\gamma G_\delta)(a,a')
=\int_U\gamma\bigl(a z_{a'}+a'z_a\bigr)
\qquad(a,a'\in J).
\tag{32}
$$

The actual coefficient $\delta$ ranges over $\Lambda^{q-1}U$, which is perfectly dual to $\Lambda^{2q-4}U$. Therefore

$$
\boxed{
\operatorname{codim}Z\ge
\dim\operatorname{span}\{a z_{a'}+a'z_a:a,a'\in J\}.
}
\tag{33}
$$

A lower bound greater than $N-1$ for this actual product span on the high-corank locus required by (4) would absorb the moving line and complete the source-factor exclusion in this power specialization. Such a bound is not supplied here. The positive real witness below alone cannot give it: for a general real tensor $R_{(u,v)}a=(ua,va)$ with positive product pairing, its complex Gram is $(u^2+v^2)I$ and has full corank on a hypersurface. The exterior products in (33) must supply the missing constraint.

## Scope

The even-source Gram is not an artificial condition. For each fixed line, its nondegenerate locus is nonempty: the even coefficient, source, and target representations have compatible compact-symplectic real structures. Choose a real coefficient $\delta$ where $R_\delta$ is injective, using the one-block row theorem and density of the real form. After one sign normalization, $Q$ is positive on the target real form, so $G_\delta$ is nondegenerate. This argument is only for a fixed line.

Conversely, a moving-line determinant obstruction remains. The symplectic quotient bundle $\ell^\perp/\ell$ has trivial determinant. Thus the bundle in (2), of rank $a_0=\binom{N-2}{q-5}-1$, has determinant $\mathcal O(-a_0)$, and its Gram determinant is a section of $\mathcal O(2a_0)$. Some even-source degeneracy is therefore unavoidable over the complex projective line parameter space. This does not force the exponentially large corank required by (4).

The remaining question is a genuine quantitative one: whether generic actual coefficients keep the even-source Gram corank below the threshold in (4) for every line. Neither generic matrix transversality nor a fixed-line positive-definite witness proves that uniform assertion. No complete line-source exclusion or RC result is claimed here.
