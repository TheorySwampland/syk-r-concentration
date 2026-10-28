# The preceding first-homology pencil

Date: 2026-10-28. Status: the ordinary mapping-cone reduction and its grading below are exact. They replace the higher-homology source of the secondary formulation by a pencil on the preceding ordinary first homology. The required kernel compatibility is not proved. No finite-length enumeration, numerical rank calculation, or independent audit is used.

The unit [entry](../ENTRY.md) was reread in full. The [full current presentation](koszul-current-presentation.md) is available for every ordinary first-homology module appearing here. This note keeps ordinary boundaries throughout; it does not identify the rectangle's restricted quotient with ordinary homology.

## The preceding module

Fix $n\ge2$ and put

$$
R^- = \mathbb C[a_0,\ldots,a_{n-1}],\qquad
x=a_0,\qquad t=a_n,\qquad
c=\sum_{i=1}^{n-1}a_i a_{n-i}.
\tag{1}
$$

Let $K^-$ be the ordinary Koszul complex on $b_0,\ldots,b_{n-1}$ over $R^-$, and write

$$
A^-=H_0(K^-),\qquad U=H_1(K^-),\qquad
f=b_n=c+2xt.
\tag{2}
$$

The full complex is the mapping cone of multiplication by f on $K^-[t]$. Its homology sequence gives

$$
0\longrightarrow
Q_n:=\frac{U[t]}{(c+2xt)U[t]}
\longrightarrow H_1(K_n)
\longrightarrow
(0:_{A^-[t]}f)(-2)
\longrightarrow0.
\tag{3}
$$

The final module is a submodule of the polynomial extension $A^-[t]$, so multiplication by t is injective on it. This statement uses no depth assertion about $A^-$ and no assertion about its other variables. Consequently

$$
\boxed{(0:_{H_1(K_n)}t^\infty)
=(0:_{Q_n}t^\infty).}
\tag{4}
$$

The equality uses the inclusion in (3) and preserves internal degree. Thus the inherited associated-prime theorem turns the requested source-origin statement into a saturation problem for the single actual endomorphism pencil

$$
\boxed{c+2xt:U[t](-2)\longrightarrow U[t].}
\tag{5}
$$

Unlike the [secondary contraction pencil](koszul-higher-boundary.md), (5) involves only ordinary first homology. By the full current theorem, U has the explicit presentation with generators $u_1,\ldots,u_{n-1}$, coefficient ring $A^-$, and its own current relations $P_w$ for $w\le n-1$ and $Q_w$ for $w\le n$. The coefficients in (5) are actual multiplication operators on that presented module.

## Exact torsion extraction

Comparing the constant coefficient of t proves

$$
\boxed{(0:_{Q_n}t)
=\{[2xu]:u\in U,\ cu=0\}.}
\tag{6}
$$

Indeed, if $tg(t)=(c+2xt)v(t)$, write $v(t)=v_0+tv_+(t)$. Then $cv_0=0$ and
$g(t)=2xv_0+(c+2xt)v_+(t)$. Conversely $t(2xv_0)=(c+2xt)v_0$ whenever $cv_0=0$.

For $u\in\ker c$, the class $[2xu]$ is zero exactly when a finite sequence $h_0,\ldots,h_s\in U$ satisfies

$$
\boxed{
ch_0=2xu,\qquad
ch_i=-2xh_{i-1}\quad(1\le i\le s),\qquad
xh_s=0.}
\tag{7}
$$

These are precisely the coefficients of $(c+2xt)\sum t^ih_i=2xu$. If $u$ has internal degree d, then $h_i$ has degree $d-1-i$. The grading therefore bounds the length of a possible correction in each degree, but does not prove that one exists.

For a homogeneous $g(t)=\sum t^i g_i\in U[t]_D$, its class is killed by $t^k$ exactly when a finite sequence
$v_i\in U_{D+k-2-i}$ satisfies

$$
\boxed{cv_i+2xv_{i-1}=g_{i-k},\qquad i\ge0,}
\tag{8}
$$

where omitted coefficients and $v_{-1}$ are zero. It is already zero exactly when (8) has a solution with $k=0$.

In particular, one-step torsion in the required new degree $D=n+2$ comes from

$$
\boxed{u\in U_{n+1},\qquad cu=0.}
\tag{9}
$$

The degree $n+1$ is exactly the preceding complex's critical internal degree. This coincidence does not itself give an induction: $u$ is annihilated by c, rather than being known to have source-origin support. Moreover a class in degree $n+2$ killed by a higher power of t can yield its first one-step annihilator in a larger degree. Proving only the degree in (9) would not settle the full power-torsion assertion.

## A sufficient uniform compatibility

The concrete inclusion

$$
\boxed{\ker(c:U\to U)\subseteq\ker(x:U\to U)}
\tag{10}
$$

would prove that t is regular on $Q_n$, and hence on $H_1(K_n)$, by (6). Equivalently, it would make $2xu$ depend only on $cu$.

There is also a direct graded gauge proof. Under (10), define a degree-$-1$ linear operator on $\operatorname{im}c$ by $N(cu)=2xu$ and extend it to U using a graded vector-space complement. Since U is bounded below in internal degree, N is locally nilpotent. Then

$$
c+2xt=(1+tN)c,
\tag{11}
$$

and the finite-on-each-element inverse of $1+tN$ identifies $Q_n$, as a $\mathbb C[t]$-module, with $(U/cU)[t]$. No $R^-$-linearity of N is required for this conclusion.

The coefficient identities $x^2=0$ and $xc=0$ hold on U. The first follows from $b_0$, and the second follows from the finite BGK last-coordinate syzygy, which gives $xc\in(b_0,\ldots,b_{n-1})$. These identities do not imply (10): they control images of the two multiplication maps, whereas (10) concerns the full kernel of c on ordinary first homology.

## What the conormal map detects

Let

$$
\rho:U\longrightarrow (A^-)^n
\tag{12}
$$

be induced by reducing the coefficients of a first Koszul cycle modulo the old ideal. Its kernel is the old syzygetic defect. The same finite BGK last-coordinate argument gives

$$
(0:_{A^-}c)=xA^-.
\tag{13}
$$

Here specialization requires the accepted regularity of t on the **new zeroth homology**, as proved by the BGK filtration in [rectangle-jet-contraction.md](rectangle-jet-contraction.md). It implies that the first-syzygy presentation specializes exactly at $t=0$: if Z is the full first-syzygy module, the sequences $0\to Z\to R^{n+1}\to I\to0$ and $0\to I\to R\to R/I\to0$ remain exact in the required positions after reduction modulo t. Consequently the specialized finite BGK syzygies generate every relation among $b_0,\ldots,b_{n-1},c$ over $R^-$. Their final coordinates generate $(x,b_2,\ldots,b_{n-1})$, proving (13) after quotienting by the old ideal. This is an exact syzygy base-change argument, not an unrestricted specialization of a colon. The same last-coordinate syzygy proves $xc=0$ in $A^-$.

If $cu=0$, equation (13) implies $\rho(u)\in x(A^-)^n$. Multiplication by x and $x^2=0$ therefore give

$$
\boxed{x\ker(c:U\to U)\subseteq\ker\rho.}
\tag{14}
$$

Thus every numerator in (6) is already in the preceding ordinary syzygetic defect. If that preceding ideal were syzygetic, (10) would follow. The present notes do not establish syzygeticness or source-origin support for the right side of (14). Replacing that defect by the preceding origin-torsion module would be an additional, unproved assertion.

## Remaining obligation

The exact critical target is still

$$
H^0_{(a_0,\ldots,a_n)}(H_1(K_n))_{n+2}=0,
\tag{15}
$$

equivalently the source coefficient degree $n-2$, target degree two saturation piece of the actual symmetric-algebra presentation. Equations (3)--(8) give an ordinary first-homology recursion for that target, and (10) is a sufficient structural theorem covering every degree. Neither the inclusion (10), a terminating correction for all actual zigzags (8), nor a nonzero class after the ordinary boundary quotient is proved here.
