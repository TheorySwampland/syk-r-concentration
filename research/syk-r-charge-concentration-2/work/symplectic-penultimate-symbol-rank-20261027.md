# Symplectic penultimate symbol rank

Date: 2026-10-27. Author: Lacia research team.

Status: a sharp uniform rank bound for the penultimate multiplication symbol, exact equations for a pure-$z$ socle representative, and a conditional exclusion of such representatives, awaiting independent review. The conditional statement does **not** eliminate a general nonforced socle class: its obstruction can cancel with the obstruction of a forced pure-$W$ component. No generic core-corank bound, generator closure, or RC consequence is asserted.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used. The argument uses the established [linear primitive symbol](20261025-fixed-column-linear-primitive-symbol.md) and [socle-curvature sequence](20261025-fixed-column-socle-curvature.md).

## Sharp symbol rank

Let

\[
q=2s+3\ge5,\qquad \dim W=N=6s+6=3q-3,
\qquad D=L^s,
\]

where $L$ is a symplectic two-form. Put

\[
F=\Lambda W/(D),\qquad
P=F_{2q-5},\qquad T=F_{2q-4}.
\]

For $p\in P$, let

\[
\mu_p:W\longrightarrow T,\qquad x\longmapsto xp.
\]

**Theorem.** Every nonzero $p\in P$ satisfies

\[
\boxed{\qquad
\operatorname{rank}\mu_p\ge q+2,
\qquad
\dim\operatorname{Ann}_W(p)\le2q-5.
\qquad}
\tag{1}
\]

The rank bound is sharp for every odd $q\ge5$.

Write $P_W^j$ for the symplectic primitive representation in exterior degree $j$. The established Lefschetz description is

\[
T=L^{s-1}P_W^{q+1},\qquad
P=L^{s-2}P_W^{q+2}\oplus L^{s-1}P_W^q,
\tag{2}
\]

with the first summand absent when $s=1$. In these coordinates, the two symbol maps are

\[
x\longmapsto\frac1{s-1}\iota_x h
\quad(h\in P_W^{q+2}),
\qquad
x\longmapsto\pi_{q+1}(xg)
\quad(g\in P_W^q),
\tag{3}
\]

after removing the common factor $L^{s-1}$. Here $\iota_x$ is contraction through the symplectic form and $\pi_{q+1}$ is primitive projection.

For each integer $r$, the locus

\[
\{[p]\in\mathbb P(P):\operatorname{rank}\mu_p\le r\}
\]

is closed and $\operatorname{Sp}(W)$-stable. If nonempty, it contains a point fixed by a Borel subgroup, by the [Borel fixed-point theorem, Milne, Section 21](https://www.jmilne.org/math/CourseNotes/aag.pdf). The summands in (2) are irreducible and have distinct highest weights. A Borel-fixed line is therefore the highest-weight line of one of those summands. Thus the minimum symbol rank is the minimum of the ranks at their two highest-weight vectors.

Choose a Darboux basis $e_1,f_1,\ldots,e_m,f_m$, with $m=3s+3$. In the first summand, take

\[
h=e_1\cdots e_{q+2}.
\]

This exists for $s\ge2$. Its contractions span the $q+2$ independent forms obtained by deleting one factor, so its symbol rank is $q+2$.

In the second summand, take $g=e_1\cdots e_q$. Its symbol kernel is exactly

\[
\langle e_1,\ldots,e_q\rangle.
\tag{4}
\]

Indeed, those vectors kill $g$. For each remaining Darboux basis vector $x$, the primitive projection of $xg$ is nonzero. If the pair index of $x$ is greater than $q$, then $xg$ is already primitive. For $x=f_i$, $i\le q$, the primitive projection is

\[
f_i g-\frac{L}{s+1}\iota_{f_i}g,
\]

up to the fixed contraction-sign convention. The coefficient of its monomial containing the full $i$th pair is a nonzero multiple of $1-1/(s+1)$. The displayed nonzero images have distinct weights under the diagonal symplectic torus, so they are independent. This proves (4), and the rank is $N-q=2q-3$.

For $s\ge2$, the smaller of the two ranks is $q+2$. For $s=1$, only the second summand occurs and $2q-3=q+2=7$. This proves (1) and sharpness. The annihilator bound follows by subtracting the rank from $N$.

## Exact pure-$z$ equation

Retain the actual setting of the [symplectic quotient-socle note](20261025-symplectic-quotient-socle.md):

\[
R=W\oplus\mathbb Cz,\qquad
\gamma=\beta+z\alpha,
\qquad
\deg\beta=q,\quad \deg\alpha=q-1,
\]

and assume balancedness together with the established injectivity

\[
\Phi:U\oplus V\longrightarrow T,
\qquad
(u,w)\longmapsto\alpha u-\beta w,
\]

where

\[
U=F_{q-3},\qquad V=\Lambda^{q-4}W,\qquad
\mathcal L=\alpha U+\beta V.
\]

Let $p\in P_{\mathcal L}=\{p\in P:Wp\subset\mathcal L\}$. Choose an ambient representative of $p$ and linear families $u(v),w(v),r(v)$ satisfying

\[
\boxed{\qquad
vp=\alpha u(v)-\beta w(v)+D r(v),
\qquad v\in W,
\qquad}
\tag{5}
\]

with respective exterior degrees $q-3,q-4,q-1$. The classes of $u(v)$ and $w(v)$ are uniquely determined by $p$ and $v$; choose any fixed linear lift of $U$ to $\Lambda^{q-3}W$. Once that lift is chosen, $r(v)$ is unique because $D$ is injective in exterior degree $q-1$.

Put

\[
M=(D:\Lambda^qW\xrightarrow{\sim}\Lambda^{2q-3}W)^{-1},
\qquad h(v)=M(\beta u(v)).
\]

For $X=v+\tau z$, the pure-$z$ socle representative $zp$ has the actual lift

\[
X(zp)=D\bigl(h(v)-zr(v)\bigr)
-\gamma\bigl(u(v)+zw(v)\bigr).
\tag{6}
\]

Consequently its socle-curvature obstruction is

\[
\sigma_{D,\gamma}([zp])
=X\gamma\bigl(h(v)-zr(v)\bigr).
\]

Taking the $\tau$ coefficient and the remaining $z$ coefficient gives the exact equivalence

\[
\boxed{\qquad
\sigma_{D,\gamma}([zp])=0
\quad\Longleftrightarrow\quad
\begin{cases}
\beta h(v)=0,\\
v\bigl(\alpha h(v)+\beta r(v)\bigr)=0
\end{cases}
\text{ for every }v\in W.
\qquad}
\tag{7}
\]

The associated quadratic infinity data are explicitly

\[
\xi(\tau,v)=vw(v)-\tau u(v),\qquad
h_\xi(\tau,v)=\tau h(v)+vr(v).
\tag{8}
\]

Equation (5) gives

\[
(\tau\beta-v\alpha)\xi=-\tau D h_\xi.
\]

Both infinity conditions $v\xi(0,v)=0$ and $v h_\xi(0,v)=0$ follow directly from (8). They therefore do not eliminate this prolongation. The remaining full-pencil equation is

\[
T_h\xi
=-\tau^2\left[\tau\beta h(v)
-v\bigl(\alpha h(v)+\beta r(v)\bigr)\right],
\tag{9}
\]

which retains exactly the conditions in (7).

## Conditional representative exclusion

Define the actual core kernel

\[
K=\ker\left[M_\beta:\Lambda^{q-3}W\longrightarrow\Lambda^{2q}W\right],
\qquad
M_\beta(u)=\beta M(\beta u),\qquad c=\dim K.
\]

The scalar direction $D$ belongs to $K$ and is included in $c$.

**Proposition.** Under the preceding hypotheses, suppose additionally that $c\le q$. If a socle class has a pure-$z$ representative $zp$ with $p\in P_{\mathcal L}$ and satisfies $\sigma_{D,\gamma}([zp])=0$, then

\[
\boxed{\qquad p\in\beta\Lambda^{q-5}W\text{ in }F,
\qquad [zp]=0\text{ in }\Lambda R/(D,\gamma).
\qquad}
\tag{10}
\]

This is a conditional exclusion of **pure-$z$ representatives**. It does not apply to a general representative $w_0+zp$ with $w_0\in\mathcal L$, because $\sigma([w_0])$ and $\sigma([zp])$ may cancel. The hypothesis $c\le q$ is not established generically here.

By (7), the linear family $u(v)$ takes values in $K$. Set

\[
S=\ker(u:W\to K),\qquad \dim S\ge N-c.
\tag{11}
\]

For $v\in S$, one has $u(v)=h(v)=0$. Equations (5) and (7) then give

\[
vp=-\beta w(v)+Dr(v),\qquad v\beta r(v)=0.
\]

Multiplying the first equality by $v$ gives

\[
D\,vr(v)=-\beta\,vw(v).
\]

Since $vr(v)$ has exterior degree $q$, ambient Lefschetz inversion gives

\[
M(\beta\,vw(v))=-vr(v).
\]

Multiplication by $\beta$, followed by the second equality above, proves

\[
\boxed{\qquad vw(v)\in K\quad(v\in S).
\qquad}
\tag{12}
\]

We next show that this quadratic family is zero. A nonzero exterior form of degree $q-3$ has a linear annihilator of dimension at most $q-3$: if independent vectors annihilate it, their exterior product divides it. Hence the projective incidence

\[
\{([k],[v])\in\mathbb P(K)\times\mathbb P(S):vk=0\}
\]

has dimension at most $c+q-5$. If the polynomial family $vw(v)$ in (12) were nonzero, it would be nonzero on a dense open subset of $\mathbb P(S)$ and would place that open subset in the image of this incidence. This would require

\[
\dim S\le c+q-4.
\tag{13}
\]

But (11) and $c\le q$ give

\[
\dim S\ge3q-3-c>c+q-4.
\]

Thus $vw(v)=0$ identically on $S$.

Polynomial vector-Koszul exactness on $S$, with $\Lambda W$ free over $\Lambda S$, now gives a constant $k\in\Lambda^{q-5}W$ such that

\[
w(v)=vk\qquad(v\in S).
\]

Substituting in (5), and using oddness of $\beta$, gives

\[
v(p-\beta k)=Dr(v)\qquad(v\in S).
\]

Therefore $S$ annihilates $[p-\beta k]\in P$. If this class were nonzero, the sharp symbol bound (1) would give $\dim S\le2q-5$. This contradicts

\[
\dim S\ge3q-3-c\ge2q-3.
\]

Hence $p=\beta k$ in $F$. Finally $z\beta k=-\gamma(zk)$ modulo $D$, proving (10).

## Remaining gap

The sharp symbol estimate is unconditional and applies to every nonzero penultimate class in the symplectic quotient. The representative exclusion additionally needs the unproved small-core-kernel hypothesis and a representative whose pure-$z$ obstruction vanishes by itself. Neither condition follows from the new generic constant-kernel theorem for the full pencil. In particular, the projection of a general $\sigma$-compatible socle class to $P_{\mathcal L}/(\alpha V+\beta Z)$ is not eliminated by (10); cancellation with its forced pure-$W$ component remains a separate problem.
