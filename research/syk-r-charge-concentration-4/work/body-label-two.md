# Second label two and its exact six dimensional shadow

Date: 2026-11-01. Status: the body classification and pencil calculation below have complete symbolic derivations. They are not an independent review. They concern the full multiplicity module, including its entire target relation image. The companion [actual rank two argument](positive-label-rank-two.md) uses the exceptional plane identified here; this body calculation alone does not prove RC.

The [entry](../ENTRY.md) was read in full. The accepted input is the [higher depth body theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-three-space/work/higher-depth-shadow.md), together with the [full invariant quadratic isomorphism](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/higher-label-shadow.md). No finite physical $(q,N)$ enumeration or numerical rank certificate is used.

## Full module

Put $S=\mathbb C[x,y,z]$, $V_2=\operatorname{Sym}^2\langle e,f\rangle$, and let $M^{(s)}=M_{s,2}$, for $s\ge1$. Its critical source is the full free space

$$
B_s=M^{(s)}_s=S_s\otimes V_2.
$$

The quadratic target is the quotient of $S_{s+2}\otimes V_2$ by the complete relation image $S_1\otimes V_{2s+4}$. Write

$$
(x+2ty+t^2z)^{s+1}(e+tf)^2
=\sum_{j=0}^{2s+4}t^jR_j.
\tag{1}
$$

Thus every target relation is a linear combination of $xR_j,yR_j,zR_j$. The raising operator is

$$
Ey=x,\qquad Ez=2y,\qquad Ef=e,
$$

with weights $2,0,-2$ on $x,y,z$ and $1,-1$ on $e,f$. Set $\Delta=xz-y^2$. The accepted full map $\Delta:B_s\to M^{(s)}_{s+2}$ is an isomorphism.

For a coefficient space $\Pi\subset B_s$, write $T(\Pi)=S_2\Pi$ for its actual image in this quotient, and $\sigma(\Pi)=\dim T(\Pi)$. Borel stability always means stability under this raising operator and weight torus.

Use the following source vectors:

$$
\begin{aligned}
\alpha_s&=x^se^2,\\
\theta_s&=x^{s-1}(ye^2-xef),\\
\kappa_s&=x^{s-1}(ze^2-2yef+xf^2),\\
\delta_s&=\Delta x^{s-2}e^2\quad(s\ge2),\\
\zeta_s&=\kappa_s+2(s+1)(s+3)\delta_s\quad(s\ge2).
\end{aligned}
\tag{2}
$$

The accepted highest line classification says that the only highest coefficient lines of quadratic rank at most five are $\alpha_s,\theta_s,\zeta_s$ for $s\ge2$. Their ranks are $3,5,5$, and their quadratic annihilators are respectively $xS_1,\mathbb Cx^2,\mathbb Cx^2$. At $s=1$ only $\alpha_1,\theta_1$ occur, while the highest line $\kappa_1$ has rank six.

## Classification theorem

For every $s\ge2$, the Borel stable coefficient planes with quadratic shadow at most six are exactly

$$
\boxed{
\Pi_{s,[a:b]}=
\left\langle
\alpha_s,\ a x^{s-1}ye^2+b x^sef
\right\rangle,
\qquad [a:b]\in\mathbb P^1.
}
\tag{3}
$$

Their shadow is five at $[a:b]=[2s:3]$ and six everywhere else.

At $s=1$, the same family occurs, together with precisely one additional Borel stable plane:

$$
\boxed{
\Pi_*=langle\gamma,\beta\rangle,
\qquad
\gamma=ye^2-xef,
\qquad
\beta=\frac{ze^2+6yef-7xf^2}{8}.
}
\tag{4}
$$

It satisfies $E\gamma=0$, $E\beta=\gamma$, and $\sigma(\Pi_*)=6$.

This classifies the fixed points needed for an equivariant incidence argument. It does not claim that all nonfixed planes of shadow six belong to the orbits of (3) or (4).

## A highest line of rank six cannot be the top of a six shadow plane

Let $\gamma$ be a maximal weight vector of a Borel stable plane, of weight $w$. If its quadratic rank is six, the map $S_2\to T(\gamma)$ is injective. As a Borel module its target is a five step chain with highest weight $w+4$, together with the invariant multiplication line $\mathbb C\Delta\gamma$ of weight $w$.

If the joint shadow were at most six, it would equal $T(\gamma)$. But $\Delta\Pi$ is Borel stable, and all its weights are at most $w$. Any nonzero component in that five step chain raises to weight $w+4$. Hence $\Delta\Pi$ would lie in $\mathbb C\Delta\gamma$, contradicting the injectivity of $\Delta$ on a plane.

Consequently the top highest line must be one of the lines in (2) having rank three or five.

## A highest line of rank five

Suppose the maximal weight line is $\mathbb C\gamma$ with $\operatorname{Ann}_2(\gamma)=\mathbb Cx^2$. Its complete target has independent basis

$$
t_1=xy\gamma,\quad t_2=xz\gamma,\quad
t_3=y^2\gamma,\quad t_4=yz\gamma,\quad t_5=z^2\gamma.
\tag{5}
$$

The raising table is

$$
Et_1=0,\quad Et_2=Et_3=2t_1,
\quad Et_4=t_2+2t_3,
\quad Et_5=4t_4.
\tag{6}
$$

Thus its highest lines have weights $w+2$ and $w$, the latter being $\mathbb C\Delta\gamma$.

First consider a second independent highest coefficient $\xi$. If its weight is smaller than $w$, then $\Delta\xi$ is outside $T(\gamma)$ by (6). Its nonzero $z^2$ image has weight below every weight of $T(\gamma)$ and different from the weight of $\Delta\xi$. The image is nonzero because a rank six highest coefficient has no quadratic annihilator, while the only smaller rank five highest coefficient in this situation is $\zeta_s$ at positive weight. The accepted singular square kernel theorem excludes positive weights from $\ker z^2$. These are two new dimensions, giving shadow at least seven. If the two highest coefficients have the same weight, the second has rank six, and its $x^2$ image and $\Delta$ image instead give two new dimensions. The only rank five line of that weight is the chosen line.

Next suppose $E\xi=\gamma$, after rescaling, so $\xi$ has weight $w-2$. The vector $\Delta\xi$ is not in $T(\gamma)$: the only vector there at weight $w-2$ is a multiple of $t_4$, whose raising image $t_2+2t_3$ is independent of $\Delta\gamma=t_2-t_3$. If $z^2\xi\ne0$, it supplies a second new dimension below the target weight range, again giving shadow at least seven.

For $\gamma=\theta_s$ and $s\ge2$, or $\gamma=\zeta_s$ and $s\ge3$, the weight of $\xi$ is positive, so $z^2\xi\ne0$. The accepted higher depth theorem, Section 5.2, also proves that at $s=2$ no nonzero weight zero vector in $\ker z^2$ has raising image proportional to $\zeta_2$. This covers the remaining higher depth case without a new instance calculation.

At $s=1$, the only remaining top line is $\theta_1$. The weight zero $z^2$ kernel is

$$
\left\langle xf^2,\ ze^2+6yef\right\rangle.
\tag{7}
$$

Indeed this is the Weyl transform of the weight zero part of the accepted complete $x^2$ kernel, or follows directly from the coefficients of (1). Its unique line whose raising image is proportional to $\theta_1$ is the line of $\beta$ in (4):

$$
E(xf^2)=2xef,
\qquad
E(ze^2+6yef)=8ye^2+6xef.
$$

Hence (4) is the only additional candidate. Its exact shadow is computed below.

## A highest line of rank three

The only possibility is $\alpha_s$. A second vector in a raising chain has weight $2s$ and is necessarily $a x^{s-1}ye^2+b x^sef$, giving (3). The accepted canonical target calculation gives five independent vectors

$$
y^2\alpha_s,\ yz\alpha_s,\ z^2\alpha_s,
\ yz\xi,\ z^2\xi.
$$

Its sixth possible image $y^2\xi$ lies in their span exactly at $[a:b]=[2s:3]$. All other quadratic outputs already lie in this six dimensional span, since

$$
x\alpha_s=0,
\qquad
x\xi=(a-(s+1)b)y\alpha_s.
$$

This proves the exact shadow assertion in (3).

A second highest coefficient of weight at most $2s-4$ has rank six. Its target has maximum weight at most $2s$, while $T(\alpha_s)$ is a single three step Borel chain with highest weight $2s+2$. Their intersection is zero, since every nonzero Borel stable subspace of that chain contains its top. Thus the joint shadow is nine.

The remaining highest weight $2s-2$ has space $\langle\kappa_s,\delta_s\rangle$ when $s\ge2$. The rank five line $\zeta_s$ has target maximum weight $2s$, so it is likewise disjoint from $T(\alpha_s)$ and gives shadow eight. It remains to treat the rank six lines in this highest weight space.

## Exact overlap at the next highest weight

For $s\ge2$, put

$$
K_s=2(s+1)(s+3),\qquad
\eta_s=\kappa_s+\frac{2s(s+3)}3\delta_s.
\tag{8}
$$

Direct use of the complete relations (1) gives

$$
x^2\delta_s=-y^2\alpha_s,
\qquad
xy\zeta_s=2(s+3)\Delta\theta_s.
\tag{9}
$$

For example, the second identity follows from the polynomial relation

$$
xy\zeta_s-2(s+3)\Delta\theta_s
=\frac{3}{2(s+1)}xR_3-2yR_2+
\left(s+\frac32\right)zR_1.
\tag{10}
$$

Let $\xi=a\kappa_s+b\delta_s$ be a rank six line. Then

$$
x^2\xi=(aK_s-b)y^2\alpha_s.
$$

Its first target chain position therefore meets $T(\alpha_s)$. The next position $xy\xi$ belongs to $\mathbb C yz\alpha_s$ exactly when $\xi$ is proportional to $\eta_s$, by (9) and

$$
\Delta(2s x^{s-1}ye^2+3x^sef)
=-\frac{2s+3}{2}yz\alpha_s.
$$

At this unique line,

$$
x^2\eta_s=L_s y^2\alpha_s,
\qquad xy\eta_s=\frac{L_s}{2}yz\alpha_s,
\qquad L_s=\frac{2(s+3)(2s+3)}3.
\tag{11}
$$

The third position never meets. To see the exact obstruction, set

$$
D_s=(s+3)(2s+1)(2s+3)^2.
$$

The complete target identity is

$$
\boxed{
z^2\alpha_s=
\frac{6(-s^2+s+3)}{D_s}xz\eta_s
+\frac{6s(5s+7)}{D_s}y^2\eta_s
+\frac{6s(s+1)}{D_s}\Delta\zeta_s.
}
\tag{12}
$$

It is obtained from $xR_4,yR_3,zR_2$; their coefficients in the difference of the two sides before quotienting are respectively

$$
-\frac{18}{(s+2)(s+3)(2s+1)(2s+3)},\quad
\frac{6s}{(s+1)(s+2)(s+3)(2s+3)},\quad
\frac{6}{(s+2)(s+3)(2s+3)}.
$$

These are polynomial identities for every $s\ge2$, with the coefficients of nonexistent monomials in (1) equal to zero at the boundary. The source lines $\eta_s,\zeta_s$ are independent. Since $\eta_s$ has rank six, the only highest line in $T(\eta_s)$ at weight $2s-2$ is $\mathbb C\Delta\eta_s$. Hence $\Delta\zeta_s\notin T(\eta_s)$. Its coefficient in (12) is nonzero, proving $z^2\alpha_s\notin T(\eta_s)$.

The resulting exact joint shadows are

$$
\boxed{
\sigma\langle\alpha_s,\eta_s\rangle=7,
\qquad
\sigma\langle\alpha_s,\xi\rangle=8
\quad\text{for every other highest line }
[\xi]\in\mathbb P\langle\kappa_s,\delta_s\rangle.
}
\tag{13}
$$

The latter assertion includes $\zeta_s$. At $s=1$ the sole weight zero highest line is $\kappa_1$ and its joint shadow with $\alpha_1$ is eight: its target is the $V_4\oplus V_0$ summand, which intersects the three step target of $\alpha_1$ only in its top line. In particular none of these planes is missing from the six shadow classification.

## The exceptional plane and its singular pencil

Use the normalization (4), and set

$$
t_1=xy\gamma,\quad t_2=xz\gamma,\quad
t_3=y^2\gamma,\quad t_4=yz\gamma,\quad
t_5=z^2\gamma,\quad u_0=\Delta\beta.
\tag{14}
$$

The first five vectors are independent because $\operatorname{Ann}_2(\gamma)=\mathbb Cx^2$. The sixth is independent by (6) and $E\beta=\gamma$. Direct substitution in the full relations (1), now with $s=1$, gives the complete table

$$
\begin{aligned}
x^2\beta&=-4t_1,&
xy\beta&=-\tfrac12t_2-t_3,\\
xz\beta&=-\tfrac23t_4+\tfrac23u_0,&
y^2\beta&=-\tfrac23t_4-\tfrac13u_0,\\
yz\beta&=-\tfrac14t_5,&
z^2\beta&=0.
\end{aligned}
\tag{15}
$$

One can also recover every coefficient in this table from (6), $E\beta=\gamma$, $z^2\beta=0$, and $xz\beta-y^2\beta=u_0$, once the direct relation calculation establishes that these six target vectors span. This proves $\sigma(\Pi_*)=6$.

For parameters $(u,v)\ne(0,0)$, the actual multiplication pencil $m_{u\gamma+v\beta}:S_2\to T(\Pi_*)$, in the source order $(x^2,xy,xz,y^2,yz,z^2)$ and target order (14), is

$$
M(u,v)=
\begin{pmatrix}
-4v&u&0&0&0&0\\
0&-v/2&u&0&0&0\\
0&-v&0&u&0&0\\
0&0&-2v/3&-2v/3&u&0\\
0&0&0&0&-v/4&u\\
0&0&2v/3&-v/3&0&0
\end{pmatrix}.
\tag{16}
$$

Solving the displayed linear equations, including $u=0$ and $v=0$, proves that its kernel is always one dimensional and is spanned by

$$
(u^4,4u^3v,2u^2v^2,4u^2v^2,4uv^3,v^4)^{\mathsf T}.
$$

Thus every nonzero coefficient in the plane has quadratic rank five, with exact annihilator

$$
\boxed{
\operatorname{Ann}_2(u\gamma+v\beta)
=\mathbb C\,(u^2x+2uvy+v^2z)^2.
}
\tag{17}
$$

In particular a body plane of shadow six need not contain any coefficient of rank three or four. This is a concrete obstruction to a body only argument that tries to raise the shadow floor to seven from an individual rank floor of four.

The left kernel of (16) is spanned by

$$
(0,-2v,v,0,0,3u).
\tag{18}
$$

The right and left polynomial kernels have degrees four and one, respectively, and their coordinates have no common factor. Thus the pencil has constant rank five and Kronecker minimal indices $(4,1)$; equivalently its singular block type is $L_4\oplus L_1^{\mathsf T}$. Equations (16)–(18) retain the full singular pencil, without choosing an invertible member.

## Interface to one actual net

For the actual equivariant net $\Omega=xF-yH-zE$, write its second compound coefficient operators as

$$
(FF,-FH,-FE,HH,HE,EE)
$$

in the same quadratic order as (16). A tensor $A\otimes\gamma+B\otimes\beta$ in the exceptional plane satisfies the actual raw equation exactly when

$$
\begin{aligned}
-FH A-4FF B&=0,\\
-FE A+\tfrac12FH B&=0,\\
HH A+FH B&=0,\\
HE A+\tfrac23(FE-HH)B&=0,\\
EE A-\tfrac14HE B&=0,\\
(2FE+HH)B&=0.
\end{aligned}
\tag{19}
$$

All six equations use the same actual matrix. The companion actual argument excludes this plane through the third row, including parameters where the last row has a Casimir resonance. The exact six shadow classification does not assume that exclusion, and full eta cohomology still requires the inherited primitive reduction, incoming image, spectator terms and all higher corrected differentials.
