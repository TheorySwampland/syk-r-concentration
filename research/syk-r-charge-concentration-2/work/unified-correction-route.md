# Every-parity star rank with exterior correction

Date: 2026-10-20. Author: Lacia research team.

Status: new deduction from the [monomial reconstruction lemma](monomial-star-reconstruction.md), with the actual physical division and extension proved below. No independent review is claimed. This removes the matching and auxiliary-tuple conditions from the [higher-layer theorem](higher-layer-route.md) and permits even star degree. The general primary theorem retains an explicit lower-gap premise; a stated lower-coefficient range needs no such premise. No new RC parameter or wall witness is asserted.

## Result

Let $q\ge3$ be odd, let $r\ge2$ have either parity, and let $t\ge1$. Put $p=q+t$, and assume

\[
q\ge3r,\qquad 2r+t\le q-1,\qquad n\ge2p+q.
\tag{1}
\]

Suppose a generic $q$-form on $n-1$ variables has $H^j=0$ for every $j<p$. There is then one nonempty open in the full space $\Lambda^qW$, $\dim W=n$, such that, simultaneously for every $r\le\ell\le q-1$ and every

\[
\alpha\in\Lambda^pW\setminus\beta\Lambda^tW,
\]

one has

\[
\begin{aligned}
D_{\alpha,\ell}
 &=\{\gamma\in\Lambda^\ell W:
             \alpha\gamma\in\beta\Lambda^{\ell+t}W\},\\
\operatorname{codim}D_{\alpha,\ell}
 &\ge R_{\ell,r,t}(n,q)
 :=\binom{n-q-t-\ell+r}{r}.
\end{aligned}
\tag{2}
\]

The open is chosen before $\alpha$, and no cycle hypothesis on $\alpha$ is needed. For the primary coefficient degree $\ell=q-1$, this is

\[
\operatorname{codim}D_{\alpha,q-1}
 \ge\binom{n-2q-t+r+1}{r}.
\tag{3}
\]

At $n=2p+q$, the primary bound is $\binom{q+t+r+1}{r}$.

For the lower-coefficient subrange

\[
r\le\ell\le q-t-1,
\tag{4}
\]

the lower-gap premise can be dropped completely. Thus (2) is an unconditional full-coefficient action theorem in this subrange under (1), even when the degree-$p$ cohomology is not known. The finitely many applicable $\ell,r$ can be imposed on a common coefficient open.

The earlier higher-layer result required odd $r$, $u\ge r(r+t+1)$, a packing inequality, and a final auxiliary incidence inequality. None of these remains in (1)–(4). The reconstruction now uses the actual compatibility alone, for arbitrary correction degree $t$.

## Source and the reconstruction input

The [monomial lemma](monomial-star-reconstruction.md) proves the following statement directly. If $U$ has dimension $u\ge3r+t$, $K\subset\Lambda^rU$ has codimension

\[
c<\binom{u-2r-t}{r},
\]

and $F:K\to\Lambda^{r+t}U$ satisfies

\[
\eta F(\theta)=(-1)^r\theta F(\eta),
\tag{5}
\]

then one unique $w\in\Lambda^tU$ satisfies $F(\eta)=\eta w$. Its proof first handles monomial subspaces by coefficient comparison and connected disjoint-support graphs, then uses the upper semicontinuity of the full compatibility kernel to pass to every $K$ of that codimension. It assumes no chosen exact auxiliary coefficient and introduces no auxiliary incoming quotient.

The coefficient inputs remain the accepted pinned upstream [every-line injection seed](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/uniform-line-quotient-gap-from-coupled-blocks.md) and [full RC through $3q+2$](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/degree-q-vanishing-full-rc-through-3q-plus-two.md). The former gives degree-$s$ injection on every line quotient once $n\ge q+2s+3$, for $1\le s\le q-1$; degree zero follows from degree one. The latter gives a fixed-space injection in every degree $j<q$ on the even dimension $q+2j+1$. Indeed the degree lies strictly below the concentration window, since $2j-(q+2j+1)=-q-1$, and there is no incoming map in degree $j$. Spectators preserve these injections and their lower-degree consequences.

The incoming division and extension follow the same actual-quotient mechanism as the [earlier higher-layer proof](higher-layer-route.md) and its pinned [upstream quotient-Koszul source](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/all-layer-quotient-koszul-and-fourth-band-star-rank.md). The argument below spells out the coefficient-degree and parity changes.

## Actual division

Fix $\ell$, write $d_0=\ell+t$, and put

\[
k=\ell-r,\qquad u=n-k,\qquad
v=d_0-q=\ell+t-q.
\]

When $d_0<q$, impose injection of $\beta\bmod L$ in degree $d_0$ for every line $L$. The dimension requirement is available:

\[
q+2d_0+3\le3q+1<n,
\]

because $d_0\le q-1$ and $n\ge3q+2t$. This also gives literal injection on $W$, so principal division is unique and has no incoming ambiguity. This is the reason the range (4) needs no lower-gap premise.

When $d_0\ge q$, the lower-gap premise supplies actual exactness at degree $d_0\le p-1$ on $W$, and a nonempty open of good lines

\[
\mathcal G=\{L:H_{\beta\bmod L}^{d_0}(W/L)=0\}.
\tag{6}
\]

It also follows by spectators that the relevant lower gap holds on $W$. Independently impose injection of $\beta\bmod L$ in degree $v$ on every line. Here $0\le v\le t-1<q$, so the accepted every-line seed fits well inside the ambient dimension in (1). In particular, this incoming multiplier is unique.

In either case, let $D=D_{\alpha,\ell}$ and $\rho=\operatorname{codim}D$. Actual division defines the intrinsic linear map

\[
P:D\longrightarrow
\Lambda^{d_0}W/(\beta\Lambda^vW),
\qquad \beta P(\gamma)=\alpha\gamma,
\tag{7}
\]

where a negative exterior power is zero. The quotient in (7) is precisely the full incoming space in this degree. No arbitrary section replaces it.

Let $A\in\operatorname{Gr}(k,W)$, choose $a_A\in\det A\setminus0$, and define

\[
K_A=\{\eta\in\Lambda^r(W/A):a_A\eta\in D\}.
\tag{8}
\]

Its codimension is at most $\rho$. When $k=0$, the Grassmannian is a point and the argument below simply uses $A=0$.

If $d_0<q$, reduction of (7) modulo any line in $A$ and the every-line injection show that the primitive is divisible by every such line, hence by $a_A$. Consequently there is a literal linear map

\[
F_A:K_A\longrightarrow\Lambda^{r+t}(W/A),\qquad
P(a_A\eta)=a_AF_A(\eta).
\tag{9}
\]

It is defined on every support.

If $d_0\ge q$, restrict first to supports meeting $\mathcal G$. For every good line $L\subset A$, a representative of $P(a_A\eta)$ reduces to $(\beta\bmod L)v_L$, with $\deg v_L=v$. Every-line injection makes $v_L$ unique. Its image is a constant-rank subbundle over $\mathbb P(A)$, so the image-membership condition extends from the good-line open to every line and its inverse is regular. The projective exterior Euler sequence gives a surjection

\[
\Lambda^vW\longrightarrow
H^0(\mathbb P(A),\Lambda^v Q_W).
\]

Lift the multipliers to one $v_*\in\Lambda^vW$. The primitive minus $\beta v_*$ is divisible by every line of $A$, hence by $a_A$. This gives (9) modulo the actual incoming space in (7).

The resulting $F_A$ is literal and unique. Indeed if $\beta z$ is divisible by $a_A$, every-line injection in degree $v$ makes $z$ divisible by $a_A$. But

\[
v-k=r+t-q<0,
\]

so $z=0$. The star image therefore intersects the incoming space trivially and defines a subbundle of the constant quotient in (7). This supplies regularity of $F_A$ wherever the star kernel is locally free.

## Literal compatibility for either parity

For a general support $A$, impose injection of $\beta_A$ in degree $j=2r+t$. The bound $j\le q-1$ permits the even RC seed of dimension $q+2j+1$. Its dimension fits because

\[
u=n-\ell+r\ge2q+2t+r+1
\ge q+4r+2t+1,
\]

where the last inequality is exactly $q\ge3r$. Coefficient restriction to a fixed quotient is surjective. Hence this defines a nonempty open in the unrestricted coefficient space, on which injection holds for general $A$. Intersecting the finitely many such opens for the allowed $\ell$ is legitimate before choosing $\alpha$.

Taking the quotient of (7) after extracting $a_A$ gives

\[
\alpha_A\eta=(-1)^{kt}\beta_AF_A(\eta).
\tag{10}
\]

Multiplying the equations for $\eta,\theta$ in the two orders and using the degree-$j$ injection yields exactly (5). The sign is $(-1)^r$, because degree-$r$ coefficients satisfy $\eta\theta=(-1)^r\theta\eta$; no assumption that $r$ is odd is used.

Suppose $\rho<R_{\ell,r,t}$. In the present notation,

\[
R_{\ell,r,t}=\binom{u-q-t}{r}
\le\binom{u-2r-t}{r},
\]

since $q\ge3r\ge2r$. Also $u\ge3r+t$. The monomial reconstruction lemma therefore applies to $K_A$ and gives a unique rational section

\[
w_A\in\Lambda^t(W/A),\qquad F_A(\eta)=\eta w_A.
\tag{11}
\]

These are genuine reconstructed primitives, obtained from (7), rather than freely chosen quotient-valued maps.

## Global correction

When $d_0<q$, the primitive construction is regular on every support, including $k=1$ and $k=2$. When $d_0\ge q$, one has

\[
k=\ell-r\ge q-t-r\ge r+1\ge3.
\]

The supports with no good line have codimension at least $k$: their ordered independent frames lie in a product of $k$ copies of the proper bad-line cone, and quotienting by the frame group subtracts the same dimension on both sides. Thus every divisor has a generic point in the regular domain of (9).

At such a divisor, use the saturated kernel of the regular star map. Over its local DVR, that kernel and its quotient are free, and the special-fiber subspace $K_0\subset\Lambda^rQ_0$ has codimension at most $\rho$. If $w_A$ had a pole, its nonzero leading coefficient $w_0\in\Lambda^tQ_0$ would satisfy $\eta w_0=0$ for every $\eta\in K_0$. But every nonzero $t$-form has multiplication rank at least $\binom{u-t}{r}$ on $\Lambda^rQ_0$, and

\[
\binom{u-t}{r}>R_{\ell,r,t}>\rho.
\]

This excludes the pole. Smoothness then extends $w_A$ across codimension two. The standard quotient-bundle identity

\[
H^0(\operatorname{Gr}(k,W),\Lambda^tQ)=\Lambda^tW
\]

gives one $w\in\Lambda^tW$ with $w_A=w\bmod A$. For $k=0$, (11) already gives this vector-space element and no extension is needed.

Using (10) and (11), and commuting a degree-$t$ form past a degree-$r$ form, gives

\[
\bigl(\alpha-(-1)^{\ell t}\beta w\bigr)_A\eta=0
\quad(\eta\in K_A).
\tag{12}
\]

Indeed $k+r=\ell$, so the total sign is $(-1)^{kt+rt}=(-1)^{\ell t}$. In the primary case $\ell=q-1$ is even, and (12) is simply the correction $\alpha-\beta w$.

The corrected form $\zeta=\alpha-(-1)^{\ell t}\beta w$ is nonzero. Equation (12) bounds its degree-$r$ multiplication rank by $\rho$ on a general support quotient. Closedness of that determinantal condition extends the bound to every quotient. Choose a quotient that preserves a nonzero degree-$p$ monomial coefficient of $\zeta$. The elementary multiplication bound on that quotient is

\[
\operatorname{rank}(\zeta_A:\Lambda^r(W/A)\to\Lambda^{p+r}(W/A))
\ge\binom{u-p}{r}=R_{\ell,r,t}.
\]

This contradicts $\rho<R_{\ell,r,t}$ and proves (2), including its unconditional subrange (4).

## Consequence and remaining scope

At fixed $q,t$, any integer

\[
2\le r\le
\min\!\left\{\left\lfloor\frac q3\right\rfloor,
              \left\lfloor\frac{q-t-1}{2}\right\rfloor\right\}
\]

is available, with either parity. For example, $q=13,t=2,r=4$ gives the conditional primary wall bound $\binom{20}{4}=4845$. The former odd-degree and packing conditions did not provide this even-star case. For $q=9,t=2,r=3$, the accepted lower gap on $30$ variables makes the primary bound $\binom{15}{3}=455$ unconditional on $31$ variables, as detailed in the [nonic corollary](higher-layer-route.md#an-unconditional-nonic-action-bound). The corresponding sufficient raw-kernel target remains $465+455=920$, with the incoming space retained exactly once.

The result does not supply an upper bound on the number of wall classes or a coefficient meeting that raw-kernel target. At fixed $q$, its primary correction range is at most $t=q-5$, because $r\ge2$ and $2r+t\le q-1$. Extending past this range requires controlling compatibility in a nontrivial physical incoming quotient; the monomial lemma concerns literal exterior-valued primitives and does not establish that quotient statement. Universal RC remains unresolved.
