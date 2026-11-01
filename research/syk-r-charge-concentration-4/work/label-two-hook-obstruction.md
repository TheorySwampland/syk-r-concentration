# Second label two closes the remaining hook equation

Date: 2026-11-01. Status: the uniform incompatibility theorem below has a complete symbolic derivation. It closes the second-label-two body system supplied by the actual rank-three hook calculation. The passage from a general actual tensor to this system belongs to that calculation; no generic RC conclusion is asserted here.

The [entry](../ENTRY.md) was read in full. The full source and target conventions are those in [the second label two body note](body-label-two.md). Every equation below is imposed in the complete module $M_{s,2}$, with all target Cartan relations retained. The proof is uniform in both $n$ and $s$ and does not enumerate physical $(q,N)$ instances.

## Exact interface

Let $n\ge8$ be even, $s\ge1$, and put

$$
\eta=x^se^2,
\qquad
\theta=x^{s-1}(ye^2-xef),
\qquad
\gamma=-g\theta.
$$

The actual hook branch has a nonzero auxiliary coefficient $\lambda$. Scale its equations so that $\lambda=1$. Its retained scalar parameters are

$$
t=-\frac{2(n-6)}{n-2},
\qquad
a_n=-\frac{n-4}{2(n-1)},
\qquad
b_n=\frac{12}{n(n-1)}.
\tag{1}
$$

The body coefficient $\beta$ has weight $2s-2$ and must satisfy

$$
\begin{aligned}
E\beta&=\gamma,\\
x\gamma&=t\,y\eta,\\
xy\beta&=a_n y^2\gamma+b_n yz\eta,\\
xz\beta+(n-2)y^2\beta
&=yz\gamma+\frac6n z^2\eta.
\end{aligned}
\tag{2}
$$

The larger actual system also imposes an $x^2\beta$ equation. It is not needed for the contradiction: (2) alone is inconsistent.

**Theorem.** For every even $n\ge8$ and every positive depth $s$, there is no $\beta\in(M_{s,2})_s$ satisfying (2).

The initial relation $x\theta=(s+2)y\eta$ and the nonzero null-window vector $y\eta$ give

$$
\boxed{g=\frac{2(n-6)}{(n-2)(s+2)}.}
\tag{3}
$$

## Full source coordinate

For $s\ge2$, the weight $2s-2$ critical source has the free basis

$$
\begin{aligned}
u_1&=x^{s-1}ze^2,&u_2&=x^{s-2}y^2e^2,\\
u_3&=x^{s-1}yef,&u_4&=x^sf^2.
\end{aligned}
\tag{4}
$$

Write $\beta=A u_1+B u_2+C u_3+D u_4$. The first equation of (2) is exactly

$$
2A+2B+C=-g,
\qquad C+2D=g.
\tag{5}
$$

At depth one the actual basis is $u_1=ze^2,u_3=yef,u_4=xf^2$; the bookkeeping coordinate $B$ is constrained to be zero. No vector involving $x^{-1}$ is placed in the source.

Let $\Delta=xz-y^2$. The target weight $2s$ has independent basis $yz\eta,\Delta\theta$. In that basis, direct full-module multiplication gives

$$
\begin{array}{c|cc}
 & yz\eta&\Delta\theta\\ \hline
xyu_1&1&0\\
xyu_2&\frac32&-\frac3{2s+3}\\
xyu_3&-\frac{2s+1}{2}&\frac{2s}{2s+3}\\
xyu_4&(s+1)^2&-\frac{2s(s+1)}{2s+3}.
\end{array}
\tag{6}
$$

For example, the canonical identities

$$
y^2(2s x^{s-1}ye^2+3x^sef)=-\frac32 yz\eta,
\qquad
y^2\theta=(s+2)yz\eta-\Delta\theta
$$

give the middle two rows. The last follows from the complete relation $xR_3$ after using $zR_1$, where the $R_j$ are the coefficients of $(x+2ty+t^2z)^{s+1}(e+tf)^2$. At $s=1$, the three actual rows of (6) remain valid.

Since $y^2\gamma=t\,yz\eta+g\Delta\theta$, equations (5) and the $xy$ row of (2) form the square system

$$
\begin{pmatrix}
2&2&1&0\\
0&0&1&2\\
1&3/2&-(2s+1)/2&(s+1)^2\\
0&-3/(2s+3)&2s/(2s+3)&-2s(s+1)/(2s+3)
\end{pmatrix}
\begin{pmatrix}A\\B\\C\\D\end{pmatrix}
=
\begin{pmatrix}-g\\g\\a_nt+b_n\\a_ng\end{pmatrix}.
\tag{7}
$$

Its determinant is $-2(s+3)$, which never vanishes in the stated range. Thus the remaining body coefficient is uniquely forced before the last equation of (2) is used. This does not invert any possibly resonant actual compound operator.

## The remaining weight equation

The accepted invariant-quadratic isomorphism identifies the quadratic target with the full source. Put $d_s=(2s+1)(2s+3)$. In the basis (4), the exact operator $T_s=\Delta^{-1}y^2$ is

$$
T_s=
\begin{pmatrix}
-\frac{3(4s+1)}{d_s}&-\frac{3(4s+1)}{d_s}&\frac{3s}{2s+3}&-\frac{2s(s+1)}{2s+3}\\
-\frac{20s(s-1)}{d_s}&-\frac{3(8s^2-4s+1)}{d_s}&\frac{6s(s-1)}{2s+3}&-\frac{4s(s-1)(s+1)}{2s+3}\\
-\frac{48s}{d_s}&-\frac{48s}{d_s}&\frac{3(4s-1)}{2s+3}&-\frac{8s(s+1)}{2s+3}\\
-\frac{12}{d_s}&-\frac{12}{d_s}&\frac3{2s+3}&-1
\end{pmatrix}.
\tag{8}
$$

The required two target vectors have coordinates

$$
v_\eta=\Delta^{-1}z^2\eta
=\frac1{d_s}
\begin{pmatrix}4s(s-1)\\-20s(s-1)\\-48s\\-12\end{pmatrix},
\tag{9}
$$

$$
v_\theta=\Delta^{-1}yz\theta
=\frac1{d_s}
\begin{pmatrix}
-3(2s^2+5s+1)\\
-2s(s-1)(6s+13)\\
-2s(14s+31)\\
-3(2s+5)
\end{pmatrix}.
\tag{10}
$$

All entries in (8)–(10) are obtained by equating coefficients modulo the full three relation columns $xR_4,yR_3,zR_2$ at this weight. Equivalently, multiplying (8) by $\Delta$ and its source basis recovers the literal $y^2$ products modulo precisely those columns. No target relation is omitted.

The last equation in (2) is therefore

$$
[I+(n-1)T_s]
\begin{pmatrix}A\\B\\C\\D\end{pmatrix}
=-g v_\theta+\frac6n v_\eta.
\tag{11}
$$

Let

$$
\begin{aligned}
Q(n,s)={}&-(s+1)n^2+(4s^2+16s+10)n-12(s+1)(s+2),\\
P(n,s)={}&-(2s+3)n^3+(8s^2+36s+30)n^2\\
&\quad-(48s^2+168s+120)n+48(s+1)(s+2).
\end{aligned}
\tag{12}
$$

Substitute the unique solution of (7) into the left side minus the right side of (11). Its second and fourth coordinates are exactly

$$
\boxed{
\begin{aligned}
\mathcal R_2&=
\frac{3(n+2s)Q(n,s)}
{n(n-1)(s+2)(2s+1)(2s+3)},\\
\mathcal R_4&=
\frac{3P(n,s)}
{2n(n-1)(s+2)(s+3)(2s+1)(2s+3)}.
\end{aligned}}
\tag{13}
$$

Equations (7)–(10) supply a direct symbolic derivation of both expressions. Since all prefactors in (13) are nonzero for $n\ge8,s\ge2$, an actual solution requires $P=Q=0$.

## A uniform contradiction

The two required polynomials satisfy the exact identity

$$
\boxed{
\begin{aligned}
&(s+1)^2P(n,s)
-\bigl((2s^2+5s+3)n+2s\bigr)Q(n,s)\\
&\qquad=-4(s+2)(2s+1)
\bigl[n(3s^2+10s+6)-6(s+1)(s+2)\bigr].
\end{aligned}}
\tag{14}
$$

For $n\ge3$ and $s\ge1$, the last bracket is strictly positive, since it is at least

$$
3(3s^2+10s+6)-6(s+1)(s+2)
=3s^2+12s+6>0.
$$

Thus $P$ and $Q$ cannot both vanish. This proves the theorem at every $s\ge2$.

## The depth one boundary

At $s=1$, restrict all actual matrices to the coordinates $A,C,D$ and impose $B=0$. The second coordinate of (8)–(10) then vanishes, and the remaining three coordinates are exactly the actual depth-one target. Thus no artificial fourth source or target dimension is used.

Any actual solution still solves (7) with $B=0$. The unique formal solution of (7) has

$$
B=-\frac{(n+2)Q(n,1)}{15n(n-2)(n-1)}.
\tag{15}
$$

Consequently $B=0$ forces $Q(n,1)=0$. The fourth coordinate in (13) is an actual $xf^2$ coordinate at depth one and forces $P(n,1)=0$. Identity (14) again gives a contradiction. This treats the boundary uniformly, without selecting a physical parameter instance.

The proof excludes the precise remaining second-label-two hook system for every positive depth. Full primitive reduction, other rank-three Jordan types, mixed labels and multiplicities, eta boundaries and the higher corrected differential remain the obligations of the surrounding RC exploration.
