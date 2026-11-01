# Second label two three spaces with at most seven shadows

Date: 2026-11-01. Status: the Borel fixed three-space classification and the two uniform actual restrictions below have complete symbolic derivations. The depth-one pencil family identified in the classification still requires its separate actual-net argument. No full eta injection or RC conclusion follows from this note alone.

The [entry](../ENTRY.md) was read in full. The notation and accepted full-module input are those of [the second label two plane theorem](body-label-two.md). In particular the critical space is $B_s=(M_{s,2})_s=S_s\otimes V_2$, its entire quadratic target is retained, and $\Delta=xz-y^2$ is an isomorphism from the critical source to that target. All calculations are uniform body identities, not an enumeration of finite physical parameters.

## Classification

For $s\ge1$, define

$$
\begin{aligned}
\alpha_s&=x^se^2,\\
\beta_s&=2s x^{s-1}ye^2+3x^sef,\\
\chi_s&=s x^{s-1}ze^2+2s(s-1)x^{s-2}y^2e^2
+6s x^{s-1}yef+3x^sf^2.
\end{aligned}
\tag{1}
$$

The term with coefficient $s(s-1)$ is zero at $s=1$. Put

$$
\mathcal C_s=\langle\alpha_s,\beta_s,\chi_s\rangle,
\qquad
\mathcal W_s=x^{s-1}e^2\langle x,y,z\rangle.
\tag{2}
$$

**Theorem.** For every $s\ge2$, the only Borel stable three-dimensional coefficient spaces in $B_s$ with quadratic shadow at most seven are

$$
\boxed{\mathcal C_s\text{ with shadow six},
\qquad \mathcal W_s\text{ with shadow seven}.}
\tag{3}
$$

At depth one, the complete list consists of $\mathcal W_1$, of shadow seven, and the family

$$
\boxed{
\mathcal S_{[a:c]}=
\left\langle
xe^2,\ 8a\,ye^2+(6a+2c)xef,
\ a\,ze^2+6a\,yef+c\,xf^2
\right\rangle,
\qquad [a:c]\in\mathbb P^1.
}
\tag{4}
$$

Its shadow is five at $[a:c]=[1:3]$, six at $[1:2]$, and seven elsewhere. The first point is the inherited full space $G_x=\mathcal C_1$.

This is a classification of Borel fixed coefficient spaces in one complete multiplicity module. It is not an orbit classification of arbitrary three-spaces, and it does not discard the full symplectic multiplicity factor when the result is subsequently used by projection.

## Positive weight multiplication

Two actual exterior injections will be useful. At critical physical degree $2r-2$, multiplication by $z^2$ is injective on every positive body weight, as in the accepted singular-square theorem. Multiplication by $yz$ is also injective on every positive weight.

For the latter assertion, the body form $y$ is nondegenerate on the full $4r$-dimensional space, so its Lefschetz operator is injective from degree $2r-2$ to degree $2r$. After multiplication by $y$, a vector of positive weight $w$ has second-factor exterior degree $r-w/2\le r-1$. The form $z$ is symplectic on that $2r$-dimensional factor, where its degree-two Lefschetz map is injective through exterior degree $r-1$. Their composite is therefore injective. Restriction to a complete multiplicity channel preserves this injection.

These arguments apply to actual exterior multiplication and thus include every source relation of the multiplicity modules.

## The highest coefficient must be the null line

Let $\mathcal S$ be a Borel stable three-space of shadow at most seven, and choose a maximal weight coefficient $\gamma$, of weight $w$.

If $\gamma$ has quadratic rank six, its target is the direct sum of a five-step Borel chain with highest weight $w+4$ and the line $\mathbb C\Delta\gamma$ of weight $w$. Every weight of $\Delta\mathcal S$ is at most $w$. Hence

$$
\Delta\mathcal S\cap S_2\gamma=\mathbb C\Delta\gamma.
$$

Their sum already has dimension $3+6-1=8$, a contradiction.

Suppose instead that $\gamma$ has rank five. Its target has the four-step chain and invariant line described in the plane theorem, with highest weights $w+2$ and $w$. The same intersection argument now forces the exact equality

$$
S_2\mathcal S=S_2\gamma+\Delta\mathcal S,
\qquad \dim S_2\mathcal S=7.
\tag{5}
$$

If $E$ has one three-step chain on $\mathcal S$, write $E\xi=\gamma$, $E\zeta=\xi$. The source weights are $w,w-2,w-4$, so the right side of (5) has no weight below $w-4$. In particular $z^2\xi=0$. The accepted rank-five line and singular-square analysis rules this out for every positive depth except $s=1$, $\gamma=\theta_1=ye^2-xef$. In that exception the unique possible middle coefficient, normalized by $E\xi=\gamma$, is

$$
\xi=\frac{ze^2+6yef-7xf^2}{8}
=\frac12F\gamma-\frac38(ze^2-2yef+xf^2).
\tag{6}
$$

Its last summand is the nonzero invariant $V_0$ component. It cannot lie in the image of $E$ from weight $-2$, so no final coefficient $\zeta$ exists.

For the other Jordan types, take a coefficient of smallest weight. If it is highest, its $z^2$ image is nonzero and lies below the entire right side of (5), which is impossible. If it is the lower member of a two-step chain with highest member of rank six, the identity $E^5(z^2\xi)=\text{nonzero constant}\,x^2(E\xi)$ again proves that its $z^2$ image is nonzero. The remaining rank-five two-step chains are excluded by the same accepted singular-square calculation; the sole depth-one exception (6) would require an additional independent highest coefficient, whose nonzero $z^2$ image gives the preceding contradiction. Thus rank five is impossible as well.

The maximal weight line is consequently the unique rank-three highest line

$$
\boxed{\mathbb C\alpha_s.}
\tag{7}
$$

## Reduction to a three-step coefficient flag

The plane theorem gives every Borel plane containing $\alpha_s$ and of shadow at most seven. Besides its first-successor family

$$
\left\langle\alpha_s,
p x^{s-1}ye^2+q x^sef\right\rangle,
\tag{8}
$$

there is, for $s\ge2$, just the next-highest plane $\langle\alpha_s,\eta_s\rangle$ of shadow seven, where $\eta_s$ is defined in that theorem. Its target has weight multiplicities $1,1,3,1,1$ at weights $2s+2,2s,2s-2,2s-4,2s-6$.

This next-highest plane cannot extend to a three-space with the same target. A new coefficient at weight $2s$ would have to be the canonical $\beta_s$, because its $\Delta$ image must lie in $\mathbb C yz\alpha_s$. But $z^2\beta_s$ is not proportional to $yz\eta_s$: the identity $yz\chi_s=-z^2\beta_s$ proved below and positive-weight $yz$ injectivity would otherwise make the nonhighest $\chi_s$ proportional to the highest $\eta_s$. A new highest coefficient at weight $2s-2$ is excluded by positive-weight $z^2$ injectivity. A successor of $\eta_s$ would have $\Delta$ image proportional to $yz\eta_s$, whose raising image $xz\eta_s+2y^2\eta_s$ is independent of $\Delta\eta_s$ because $\eta_s$ has rank six. Lower highest weights cannot enter the target. These exhaust the third coefficient's possible weights.

Nor can a three-space contain $\alpha_s$ and both independent coefficients of weight $2s$. The space

$$
\left\langle x^se^2,x^{s-1}ye^2,x^sef\right\rangle
$$

has target weight dimensions $1,2,3,2$, hence shadow eight. The middle three independent vectors can be taken as $z^2\alpha_s,yz\theta_s,yz\beta_s$; their raising images, together with the canonical-plane independence, prove independence. The last two are independent by positive-weight $z^2$ injectivity.

Thus a remaining three-space has the form

$$
\mathcal S=\langle\alpha_s,\beta,\chi\rangle,
\quad
\beta=p x^{s-1}ye^2+q x^sef,
\quad E\chi=\beta,
\quad\operatorname{wt}(\chi)=2s-2.
\tag{9}
$$

This includes the possibility $E\beta=0$; it has not been silently restricted to one Jordan block.

## Higher depth and the generic plane

Assume $s\ge2$, so $z^2\chi\ne0$ by positive weight. If the plane (8) has shadow six, this is already one new target dimension below that plane's weight range. Shadow at most seven therefore requires

$$
yz\chi=kz^2\beta
\tag{10}
$$

for some scalar $k$. Canceling $z$ using the actual Lefschetz injection in the middle degree reduces (10) to $y\chi=kz\beta$.

Write $\chi=A u_1+B u_2+C u_3+D u_4$ in the four source coordinates of the [hook note](label-two-hook-obstruction.md), equation (4). The sole Cartan relation at the weight of $y\chi$ is $R_3$. Comparing its complete coefficients gives

$$
A=k(p-sq),\quad
B=-\frac23s(s-1)kq,\quad
C=-2skq,\quad D=-kq.
\tag{11}
$$

Together with $E\chi=\beta$, these equations imply either

$$
q\ne0,\quad k=-\frac1{2(s+1)},\quad p=\frac{2s}{3}q,
$$

or

$$
q=0,\quad k=\frac12,\quad
\chi=\frac p2x^{s-1}ze^2.
\tag{12}
$$

The first option is the canonical plane of shadow five, which is outside the present generic-plane case. The second gives precisely $\mathcal W_s$.

## Higher depth and the canonical plane

Now let $\beta=\beta_s$, allowing a rescaling of $\chi$. If $yz\chi$ already lies in the canonical target, equations (10)–(11) force $\chi$ to be proportional to $\chi_s$. If it does not, then $yz\chi$ and $z^2\chi$ account for both permitted new target dimensions. All the other quadratic outputs must lie in the canonical target. In particular

$$
y^2\chi\in\langle z^2\alpha_s,yz\beta_s\rangle.
\tag{13}
$$

The following full-module linear calculation shows that this again forces the same coefficient. With $T_s=\Delta^{-1}y^2$ and $v_\eta=\Delta^{-1}z^2\alpha_s$ as in the hook note, put

$$
v_\beta=\Delta^{-1}yz\beta_s
=\frac1{(2s+1)(2s+3)}
\begin{pmatrix}
-3s(2s-1)\\
-2s(s-1)(2s-9)\\
-6s(2s-7)\\
-3(2s-3)
\end{pmatrix}.
\tag{14}
$$

The equations $T_s\chi=A v_\eta+B v_\beta$ and $E\chi=\beta_s$ form a six-variable square linear system. Its determinant is

$$
\frac{48s(s+1)(s+3)}{(2s+1)(2s+3)^2}\ne0.
$$

Its unique solution is

$$
\chi=\frac{\chi_s}{2(s+1)},\qquad
A=0,\qquad B=-\frac1{2(s+1)}.
\tag{15}
$$

This calculation uses the entire source and the full columns $xR_4,yR_3,zR_2$ through the explicit matrix $T_s$; it introduces no target truncation. In particular the case in which $yz\chi$ was new cannot occur. The only canonical-plane extension is $\mathcal C_s$.

## Exact table and shadow

The raising action and complete multiplication identities for (1) are

$$
E\alpha_s=0,\qquad
E\beta_s=(2s+3)\alpha_s,\qquad
E\chi_s=2(s+1)\beta_s,
\tag{16}
$$

$$
\begin{aligned}
x\alpha_s&=0,&
x\beta_s&=-(s+3)y\alpha_s,&
y^2\beta_s&=-\frac32yz\alpha_s,\\
x\chi_s&=-(2s+3)z\alpha_s-2(s+2)y\beta_s,&
y^2\chi_s&=-yz\beta_s,&
yz\chi_s&=-z^2\beta_s.
\end{aligned}
\tag{17}
$$

For instance $x\chi_s$ follows by subtracting $3R_2$, and the final identity follows by subtracting $3zR_3/[2(s+1)]$. The $y^2$ identity follows from the complete weight relation or directly from (14)–(15).

Hence $\mathcal C_s$ has the canonical five target vectors together with $z^2\chi_s$. The latter is nonzero at positive weight when $s\ge2$, so the shadow is six. At $s=1$ it vanishes, recovering the known shadow-five space $G_x$.

For $\mathcal W_s$, use the source basis $x^{s-1}e^2(x,y,z)$. Its first two coefficients have shadow six, and the final coefficient adds only $x^{s-1}z^3e^2$. This is nonzero for $s\ge2$ by positive-weight $z^2$ injectivity and is nonzero at $s=1$ directly from the full relation table. Thus its shadow is seven in every positive depth.

## The complete depth one family

The reduction to (9) still applies at $s=1$, but its final coefficient can have $z^2\chi=0$. Write

$$
\chi=a ze^2+b yef+c xf^2,
\qquad
\beta=E\chi=(2a+b)ye^2+(b+2c)xef.
\tag{18}
$$

The case $\beta=0$ is the invariant line $\kappa_1$ and is already excluded by the shadow-eight plane containing $\alpha_1$. Otherwise the full target has weight dimensions at $4,2,0,-2,-4$. The weight-four contribution is one. The weight-two contribution is one exactly at $[a:b:c]=[1:6:3]$ and is two elsewhere. The weight-zero contribution is at least two, and the weight-minus-two contribution is at least one.

The complete Cartan quotient gives the following exact controlling expressions:

$$
\det\left(z^2\beta,\ yz\chi\right)_{\mathrm{wt}=-2}
=-\frac45(6a-b)(b+2c),
\qquad
\Delta^{-1}z^2\chi=-2(6a-b)zf^2.
\tag{19}
$$

If $b=6a$, the weight-minus-two dimension is one and the lowest contribution vanishes. The weight-zero dimension drops from three to two exactly when

$$
(2a-c)(3a-c)=0.
\tag{20}
$$

These rank statements follow from the full three-by-four weight-zero matrix; its three-column determinants, after substituting $b=6a$, are nonzero scalar multiples of $(2a-c)(3a-c)$, with a possible additional factor $7a+c$ in the last determinant. The first determinant has no additional factor. They give exactly the family (4) and its stated shadows.

If $b\ne6a$, the lowest contribution has dimension one. Shadow at most seven then requires $b+2c=0$ in (19) and weight-zero dimension two. After $b=-2c$, the weight-zero determinants include nonzero multiples of $c(a-c)$ and $c(a+3c)$, so this is possible only for $c=0$, hence $b=0$. This is $\chi=ze^2$, namely $\mathcal W_1$. This completes the depth-one list and the classification theorem.

## Uniform actual injection on the shadow six chain

Let $n=2h\ge4$, $U=\operatorname{Sym}^n\mathbb C^2$, and use the actual equivariant net $\Omega=xF-yH-zE$. Abbreviate its compound coefficients by $(FF,-FH,-FE,HH,HE,EE)$. For a tensor

$$
A\otimes\alpha_s+B\otimes\beta_s+D\otimes\chi_s,
$$

the independent six target rows for $s\ge2$ are exactly

$$
\begin{aligned}
HH A+(s+3)FH B+2(s+2)(s+3)FF D&=0,\\
HE A+\bigl((s+3)FE-\tfrac32HH\bigr)B-(s+3)FH D&=0,\\
EE A+(2s+3)FE D&=0,\\
HE B+\bigl(2(s+2)FE-HH\bigr)D&=0,\\
EE B-HE D&=0,\\
EE D&=0.
\end{aligned}
\tag{21}
$$

A nonzero restricted kernel would have a highest tensor. If its last coefficient is nonzero, the accepted auxiliary highest-vector formula and the last row force $D=w_1$, the highest vector of spin $J=n-1$. The raising equation for the preceding coefficient is

$$
R B=-2(s+1)D,
\qquad
B=-\frac{s+1}{n-1}F_{\mathrm{tot}}D,
$$

where uniqueness uses the absence of the intervening even auxiliary highest spin. On $w_1$,

$$
HE D=0,\quad HH D=n(n-2)D,\quad FE D=-nD,
\quad HE F_{\mathrm{tot}}D=2n(n-1)D.
$$

The fourth row of (21) is therefore

$$
\boxed{-n(n+4s+4)D\ne0,}
\tag{22}
$$

a contradiction. If the last coefficient is zero, the tensor lies in the already excluded canonical plane. Thus the actual net injects on the entire $\Lambda^2U\otimes\mathcal C_s$, for every $s\ge2$ and $h\ge2$. At depth one the inherited complete $G_x$ theorem supplies the corresponding injection.

## Uniform actual injection on the shadow seven chain

For $\mathcal W_s$ take coefficients of $x^{s-1}e^2x$, $x^{s-1}e^2y$, $x^{s-1}e^2z$. The independent raw target rows include

$$
HH B=0,\qquad EE D=0.
$$

For a highest tensor with $D\ne0$, the second row forces $D=w_1$ and the raising equation gives

$$
B=-\frac1{n-1}F_{\mathrm{tot}}D=-\tau d
$$

on the standard affine chart $d=t_2-t_1$, $\tau=t_1+t_2$. The first row becomes

$$
\boxed{HH B=-n(n-4)\tau d\ne0\qquad(n\ge6).}
\tag{23}
$$

If $D=0$, the remaining independent rows include $EE B=HH B=0$. A nonzero highest $B$ would again be $w_1$, where $HH w_1=n(n-2)w_1\ne0$. Hence $B=0$, and the same $EE A=HH A=0$ argument removes $A$. Thus this same actual net injects on every $\mathcal W_s$ for $q=n+1\ge7$.

Equations (22)–(23) close every higher-depth fixed three-space in (3). The additional depth-one family (4), and the transfer of any resulting projection theorem to full eta cohomology, remain separate steps.
