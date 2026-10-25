# Division throughout a growing contraction interval

Date: 2026-10-25. Author: Lacia research team. Status: analytical result, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The complete decomposable-core classification fails in its first new dimension, but the actual constant-primitive classification survives. Quantitative exterior shadows control both the primitive's rank-drop locus and every extra constraint. This gives uniform division through a contraction excess of order $\sqrt\ell$, and improves the seed annihilator interval by order $\sqrt q$. No zero-derivative hypothesis is used.

## Primitive classification input

Let $H$ have dimension $m$, let $\ell\ge5$, and let $B\subset\Lambda^\ell H^*$ satisfy

\[
\forall v\ne0:\qquad
\ker(\iota_v|_B)\ne0.
\tag{1}
\]

The [constant-primitive classification](seed-contraction-primitive-classification-20261025.md), obtained from de Seguins Pazzis' large-essential-range theorem and exact exterior Kruskal–Katona, proves the following. If

\[
\dim B\le\ell+1+h,
\qquad 0\le h\le\ell-1,
\qquad h(h-1)<2\ell-4,
\tag{2}
\]

then $B$ contains a minimal dependent subspace

\[
C=\{\iota_u\phi:u\in H\},
\qquad 0\ne\phi\in\Lambda^{\ell+1}H^*.
\tag{3}
\]

Put $R=\operatorname{rad}\phi$, $T=H/R$, and

\[
n=\dim C=\dim T=\ell+1+s,
\qquad a=\dim(B/C).
\]

Here $0\le s\le h$ and $a\le h-s$. The upgrade from an abstract alternating operator space to (3) uses the actual exterior identity $\iota_v j(v)=0$: polarization makes the corresponding tensor fully alternating. Thus $\phi$ is one actual constant form.

## Rank drop in the primitive

The second contractions define an alternating linear map

\[
\mu:\Lambda^2T\longrightarrow\Lambda^{\ell-1}T^*,
\qquad u\wedge v\longmapsto\iota_v\iota_u\phi.
\]

Its image is the first-contraction shadow $\partial C$. The exact lower-shadow inequality is

\[
\dim\partial C
\ge \binom{\ell+1}{2}+s(\ell-1)-\binom s2
=\binom n2-s(s+1).
\tag{4}
\]

Consequently $D=\ker\mu$ has dimension at most $s(s+1)$. A nonzero vector $v\in T$ has an extra contraction kernel precisely when some $u\notin\mathbb Cv$ satisfies $u\wedge v\in D$. Such points are swept out by the lines represented by

\[
\mathbb P(D)\cap\operatorname{Gr}(2,T).
\]

This swept locus has dimension at most $\dim D$: its parameter space has dimension at most $\dim D-1$ and each represented line has dimension one. If $D=0$, the locus is empty. Therefore its codimension in $\mathbb P(T)$ is at least

\[
n-1-s(s+1)=\ell-s^2.
\tag{5}
\]

The inverse image in $\mathbb P(H)\setminus\mathbb P(R)$ has the same codimension. Outside that inverse image,

\[
\ker(\iota_v|_C)=\mathbb C\,\iota_v\phi.
\tag{6}
\]

## Extra constraint

Write $P=\partial C$. For any $\lambda\in B\setminus C$, the linear map

\[
L_\lambda:H\longrightarrow\Lambda^{\ell-1}H^*/P,
\qquad v\longmapsto\iota_v\lambda\bmod P
\]

has rank

\[
\begin{aligned}
\operatorname{rank}L_\lambda
&=\dim\partial(C+\mathbb C\lambda)-\dim P\\
&\ge
\left[\binom{\ell+1}{2}+(s+1)(\ell-1)-\binom{s+1}{2}\right]
-\binom{\ell+1+s}{2}\\
&=\ell-1-s(s+2).
\end{aligned}
\tag{7}
\]

The lower bound applies when $s+1\le\ell-1$, as will hold below. The upper bound $\dim P\le\binom n2$ follows directly from $\mu$. Moreover $L_\lambda$ depends only on the class of $\lambda$ in $B/C$.

If $a>0$, parameterize these kernels by $[\lambda]\in\mathbb P(B/C)$. The locus of $[v]$ for which some nonzero extra class has zero evaluation modulo $P$ has codimension at least

\[
\bigl[\ell-1-s(s+2)\bigr]-(a-1)
=\ell-s(s+2)-a.
\tag{8}
\]

Outside this locus, every member of $\ker(\iota_v|_B)$ belongs to $C$. Combined with (5)–(6), this proves the actual kernel-line statement

\[
\ker(\iota_v|_B)=\mathbb C\,\iota_v\phi
\tag{9}
\]

away from $\mathbb P(R)$ and sets of the respective codimensions (5) and (8). No assumption that the extra forms have general coefficients is made.

## Uniform division

**Theorem 1.** Let $m\ge\ell+3$, $\ell\ge5$, and choose an integer $h\ge0$ with

\[
\boxed{\qquad h^2\le\ell-2.\qquad}
\tag{10}
\]

Suppose $B\subset\Lambda^\ell H^*$ satisfies (1) and $\dim B\le\ell+1+h$. Put $A_0=B^\perp$. If a linear map $f:A_0\to\Lambda^{\ell+1}H$ satisfies

\[
vA=0\quad\Longrightarrow\quad vf(A)=0
\quad\text{for every general }v\text{ and every }A\in A_0,
\tag{11}
\]

then there is a fixed $w\in H$ such that

\[
\boxed{\qquad f(A)=A\wedge w\quad(A\in A_0).\qquad}
\tag{12}
\]

In addition, $HA_0$ has codimension one in $\Lambda^{\ell+1}H$.

**Proof.** Condition (10) implies (2), so choose (3). The primitive exceptional locus in (5) has codimension at least two. If $a=0$, this already proves (9) away from a codimension-two set and $\mathbb P(R)$.

If $a>0$, then $s\le h-1$ and $a\le h-s$. Hence

\[
s(s+2)+a\le s^2+s+h\le(h-1)^2+(h-1)+h=h^2\le\ell-2.
\tag{13}
\]

Thus (8) also has codimension at least two. The [kernel-line division theorem](seed-kernel-line-division-20261025.md) now gives (12), including $\operatorname{codim}(HA_0)=1$. Its hypotheses allow an arbitrary constant $\phi$ and require exactly the codimension control just proved. $\square$

In particular, no classification by a decomposable core is needed. The [core-free family](seed-core-free-dependent-contraction-20261025.md) is one example covered by this stronger conclusion.

## Seed interval

Let $q\ge25$ be odd, put

\[
S=\binom{3q}{q-1},
\qquad h_q=\left\lfloor\sqrt{q-4}\right\rfloor,
\]

and assume the established eventual shadow threshold

\[
\boxed{\qquad
4q^2-8\le10^{-9}\min\left\{
\frac{S}{192q},\frac{2\binom{2q+5}{4}}{q-1}
\right\}.
\qquad}
\tag{14}
\]

Let $\dim V=3q+1$, let $\beta$ lie on the full primitive open, and let $0\ne a\in\mathcal R_\beta$ be a raw common-radical representative. Suppose

\[
\dim\operatorname{Ann}(a)^q=S+b,
\qquad 1\le b\le q+h_q.
\tag{15}
\]

The exact Hilbert bound supplies $0\le t\le b-1$. Since $q+h_q\le2q-2$, the [extended actual shadow chart](seed-dual-shadow-range-20261025.md) gives

\[
V=\mathbb Cx\oplus H,
\qquad U=\operatorname{Ann}(a)^{q-1}
=\{xA+f(A):A\in A_0\},
\]

\[
\dim H=3q,
\qquad A_0\subset\Lambda^{q-2}H,
\qquad \operatorname{codim}A_0=t,
\qquad \dim(VU)\le S+b.
\tag{16}
\]

Set $\ell=q-2$ and $B=A_0^\perp$. If some quotient projection $A_0\to\Lambda^\ell(H/\langle v\rangle)$ is surjective, full-curvature duality gives a fixed vector factor for $U$, since its pure shadow has dimension at most $b\le2q-2$.

Otherwise $B$ satisfies (1), and

\[
\dim B=t\le q+h_q-1=\ell+1+h_q,
\qquad h_q^2\le\ell-2.
\]

The preceding kernel argument gives $\operatorname{codim}(HA_0)=1$ independently of $f$. Hence

\[
\Xi=VU\cap\Lambda^qH,
\qquad e:=\dim\Xi\le b+1\le2q-1.
\tag{17}
\]

For a general vector $v$, $\Xi\cap v\Lambda^{q-1}H=0$: the projective incidence of members of $\Xi$ and their vector factors has dimension at most $e+q-2<3q-1$. If $vA=0$, the product $v(xA+f(A))$ lies in this intersection, and therefore $vf(A)=0$. Theorem 1 applies. Thus $U=zA_0$ for a fixed $z\ne0$ in either case.

Write $a=zb_0+c$ with $c\in\Lambda^{q+1}H$ after identifying a complement to $z$. The identity $aU=0$ forces multiplication by $c$ to vanish on $A_0$, so its rank on $\Lambda^{q-2}H$ is at most $t\le2q-3$. A nonzero such $c$ has rank at least $\binom{2q-1}{q-2}>2q-3$, by the exterior lower-shadow bound. Consequently $c=0$.

This proves

\[
\boxed{\qquad
\dim\operatorname{Ann}(a)^q\le S+q+h_q
\quad\Longrightarrow\quad a\text{ has a nonzero linear factor}.
\qquad}
\tag{18}
\]

## Common radical and critical quotient

The affine factor-locus theorem says that a general raw representative is factorless whenever $R_\beta\ne0$. Upper semicontinuity of annihilator dimension therefore upgrades (18) to the pointwise necessary condition

\[
\boxed{\qquad
R_\beta\ne0\quad\Longrightarrow\quad
\dim\operatorname{Ann}(a)^q\ge S+q+h_q+1
\quad(0\ne a\in\mathcal R_\beta).
\qquad}
\tag{19}
\]

For every nonzero vector $z$, the incoming boundary $a=z\beta$ is nonzero and satisfies

\[
\dim\operatorname{Ann}(z\beta)^q
=S+1+\dim H^q_{\beta\bmod z}.
\]

Thus

\[
\boxed{\qquad
R_\beta\ne0\quad\Longrightarrow\quad
\dim H^q_{\beta\bmod z}\ge q+h_q
\quad(z\ne0).
\qquad}
\tag{20}
\]

Equivalently, one critical line quotient with

\[
\dim H^q_{\beta\bmod z}\le q+h_q-1
\]

forces $R_\beta=0$ under (14). No such quotient is constructed here. The theorem strengthens the uniform annihilator and critical-quotient obstruction; it does not provide a jointly injective actual multiplier pair, a new RC case, or an all-$N$ propagation step.
