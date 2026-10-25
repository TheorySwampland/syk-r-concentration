# Universal secondary polynomial kernel

Date: 2026-10-25. Author: Lacia research team.

Status: exact module reduction and a uniform coefficient-degree exclusion, awaiting independent review. Generic minimality of the actual secondary kernel remains open. The unit [entry](../ENTRY.md) was reread in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank certificate is used.

This note studies polynomial syzygies of the [actual symmetric secondary pencil](secondary-kernel-second-variation.md), rather than replacing its entries by independent matrix coefficients. The [universal cycle-division theorem](buffer-universal-cycle-division.md) supplies the coefficient-degree gap used below.

## Universal module

Let $q\ge7$ be odd, put $N=3q-3$, let $E=\Lambda W$ with $\dim W=N$, and write

$$
C=E^{q-4},\qquad D=E^{q+1},\qquad
U=E^q,\qquad P=E^{q-5}.
$$

Let

$$
R=\operatorname{Sym}(U^*\oplus P^*)
$$

be the polynomial ring in the independent actual coefficients of the universal forms $\eta\in R\otimes U$ and $H\in R\otimes P$. Define

$$
\begin{aligned}
S:R\otimes(C\oplus D)&\longrightarrow
R\otimes(E^{2q+1}\oplus E^{2q-4}),\\
S(c,d)&=(-\eta d,Hd-\eta c),\\
T:R\otimes W&\longrightarrow R\otimes(C\oplus D),\\
T(v)&=(Hv,\eta v).
\end{aligned}
\tag{1}
$$

Both matrices have linear coefficient entries, and $ST=0$. In the ordinary total coefficient grading, $T$ raises degree by one. Put

$$
Z=\ker S,\qquad \mathcal Q=Z/\operatorname{im}T.
\tag{2}
$$

This quotient retains the entire forced incoming family. On the open where $H:D\to E^{2q-4}$ is an isomorphism, $Z$ specializes to the graph of the secondary kernel, subject to the usual constant-rank restriction for specialization.

## Saturation

**Proposition.** The image of $T$ is saturated in the free module $R\otimes(C\oplus D)$. Consequently both its cokernel and $\mathcal Q$ are torsion-free over $R$.

First, $T$ has generic rank $N$. Indeed, some $H$ acts injectively on $W$: a symplectic power $H=X^{(q-5)/2}$ does so. Some $\eta$ also acts injectively on $W$: take the sum of two degree-$q$ volume forms on disjoint subspaces, which fit because $N\ge2q$.

If $T$ drops rank at $(H,\eta)$, then there is $v\ne0$ with $Hv=\eta v=0$. Thus its rank-drop locus is contained in

$$
\{H:H:W\to C\text{ is not injective}\}
\times
\{\eta:\eta:W\to D\text{ is not injective}\}.
\tag{3}
$$

The two factors are proper closed subsets of independent affine spaces. Therefore (3), and hence the rank-drop locus of $T$, has codimension at least two.

Now suppose that $f z=T(v)$ for $z\in R\otimes(C\oplus D)$, $v\in R\otimes W$, and $0\ne f\in R$. For every irreducible factor $\pi$ of $f$, the maximal minors of $T$ cannot all vanish modulo $\pi$: otherwise the divisor $\pi=0$ would lie in its rank-drop locus. Over the fraction field of $R/(\pi)$, $T$ is consequently injective. Reduction of $T(v)=fz$ modulo $\pi$ gives $v=0$ there, so every coordinate of $v$ is divisible by $\pi$. Cancel $\pi$ and repeat through the factorization of $f$. One obtains $z=T(v/f)$ with $v/f\in R\otimes W$. This is saturation.

The quotient $\mathcal Q$ is a submodule of the torsion-free cokernel of $T$, so it is torsion-free as well. In particular, with $K=\operatorname{Frac}R$,

$$
\boxed{\quad
\mathcal Q=0
\quad\Longleftrightarrow\quad
\mathcal Q\otimes_R K=0
\quad\Longleftrightarrow\quad
\dim_K\ker S_K=N.
\quad}
\tag{4}
$$

Thus generic minimality is equivalent to literal generation of every universal polynomial syzygy by $T$. Additional polynomial kernel classes cannot occur only as coefficient torsion. Conversely, any nonzero class in (2) would establish generic extra corank of this secondary pencil. Such a conclusion would concern this auxiliary Lefschetz assertion, not automatically refute the original RC proposition.

## Bidegree

Give $R$ its two coefficient degrees $(\deg_H,\deg_\eta)$. Every nonzero bihomogeneous part of a syzygy has the form

$$
\deg(c)=(a+1,b-1),\qquad
\deg(d)=(a,b),
\qquad a\ge0,\quad b\ge1.
\tag{5}
$$

The two components have the same total coefficient degree $a+b$. To justify that no unmatched component is lost, note that a component of $c$ with $H$-degree zero would satisfy $\eta c=0$. Generic multiplication by $\eta$ is injective on $E^{q-4}$, so that polynomial component is zero. A component of $d$ with $\eta$-degree zero is killed by every actual $q$-form; exterior duality gives $d=0$. The remaining components of $Hd=\eta c$ match exactly as in (5).

The required generic injections through degree $q-3$ lie strictly below the accepted RC window at $N=3q-3$; they follow from the [accepted range through $3q+2$](upstream-synthesis.md#main-result). Their use here is confined to these lower degrees.

An element $v$ of bidegree $(a,b-1)$ supplies the forced pair $T(v)$ of bidegrees (5). We next exclude two complete boundary strips of possible bidegrees.

## No $H$-independent output

**Proposition.** Every universal polynomial syzygy whose $d$-component is independent of $H$ is forced, with no restriction on its $\eta$-degree.

After the decomposition (5), its source is linear in $H$. Work first over the coefficient fraction field $F=\mathbb C(\eta)$, where $\eta$ injects on $E^{q-3}$. Put $t=q-5$. The source defines a linear map

$$
A:E^t_F\longrightarrow E^{t+1}_F,
\qquad H\longmapsto c(H),
\qquad Hd=\eta A(H).
\tag{6}
$$

For every linear relation $\sum_i x_iH_i=0$ among the degree-$t$ exterior forms, multiply (6) by $x_i$ and sum. Since $\eta$ is odd,

$$
\eta\sum_i x_iA(H_i)=0.
$$

The primitive sum has degree $t+2=q-3$, so the injection gives

$$
\sum_i x_iA(H_i)=0.
\tag{7}
$$

For clarity, (7) already forces $A(H)=Hv$ for one $v\in W_F$, without invoking a general resolution theorem. For a basis monomial $e_I$ of degree $t$, the relations $e_i e_I=0$ for $i\in I$ imply $e_iA(e_I)=0$, so

$$
A(e_I)=e_Iv_I.
$$

If $I,I'$ differ by one index, the corresponding equality between $e_j e_I$ and $\pm e_i e_{I'}$, applied to (7), identifies the coefficients $(v_I)_k$ and $(v_{I'})_k$ for each $k\notin I\cup I'$. For each fixed $k$, the Johnson graph of $t$-sets avoiding $k$ is connected by successive exchanges. Therefore these coefficients come from one vector $v$ and $A(H)=Hv$.

Equation (6) now gives $H(d-\eta v)=0$ for every $H\in E^t$. Since $q+1+t\le N$, exterior multiplication by all such $H$ detects every nonzero degree-$(q+1)$ form. Hence $d=\eta v$.

Finally, $v$ is polynomial in $\eta$, rather than only rational. For each coordinate $v_k$, choose a $t$-set $I$ avoiding $k$. The coefficient of $e_Ie_k$ in $c(e_I,\eta)=e_Iv$ is exactly $v_k$, and the left side is polynomial. Thus the original universal pair is $T(v)$ over $R$.

An equivalent fixed-coefficient consequence is

$$
\boxed{\quad
\bigcap_{H\in E^{q-5}}
\ker\left[H:H_\eta^{q+1}\to H_\eta^{2q-4}\right]=0
\quad}
\tag{8}
$$

on the stated lower-gap open. This is joint separation by the entire actual multiplier space. It does not imply that one member of its symmetric pencil is nonsingular.

## Uniform coefficient-degree gap

The [universal cycle-division theorem](buffer-universal-cycle-division.md) proves the following general assertion. For odd $q$, $0\le r<q$, and $m\ge1$, if

$$
N\ge\max(2q+r+m,\ q+r+2m-2),
\tag{9}
$$

then every polynomial degree-$m$ cycle of the universal $q$-form in exterior degree $q+r$ is its product with a polynomial degree-$(m-1)$ form of exterior degree $r$.

Apply this with $r=1$, $N=3q-3$, and $m=b$. Every $1\le b\le q-4$ satisfies (9). The proof is coefficientwise and remains valid with the polynomial $H$-coefficients carried along as scalars. Thus the first equation $\eta d=0$ in (1) gives

$$
d=\eta v,
\qquad \deg(v)=(a,b-1).
$$

The second equation becomes $\eta(c-Hv)=0$. Generic injection on $E^{q-4}$ then gives $c=Hv$ as a polynomial identity. Therefore

$$
\boxed{\quad
1\le\deg_\eta d\le q-4
\quad\Longrightarrow\quad
(c,d)=T(v),
\quad}
\tag{10}
$$

with arbitrary polynomial $H$-degree.

Combining (10) with the preceding proposition proves the uniform restriction

$$
\boxed{\quad
0\ne[(c,d)]\in\mathcal Q\text{ bihomogeneous}
\quad\Longrightarrow\quad
\deg_H d\ge1,\qquad
\deg_\eta d\ge q-3.
\quad}
\tag{11}
$$

In particular,

$$
\boxed{\qquad \mathcal Q_j=0\quad(j<q-2),\qquad}
\tag{12}
$$

in the total coefficient grading. The first bidegree not excluded here is

$$
\deg(d)=(1,q-3),\qquad
\deg(c)=(2,q-4),\qquad
j=q-2.
\tag{13}
$$

Equation (13) is a lower bound on where an additional generator could occur. No existence or nonexistence assertion at that degree is made. In particular, classification of constant or linear syzygies, even extended through all degrees in (12), does not yet prove (4).

## First $H$-dependent obstruction

There is an exact description of the remaining part that is linear in $H$. Fix $\eta$ over $F$ as above, and set

$$
\mathcal A=H_\eta^{q+1},\qquad
\mathcal B=H_\eta^{2q-4}\cong\mathcal A^*,
\qquad M_H:\mathcal A\to\mathcal B.
$$

The maps $M_H$ are symmetric under exterior duality. An $H$-linear output modulo forced pairs is a linear map

$$
L:P_F\longrightarrow\mathcal A
$$

satisfying

$$
\boxed{\qquad
M_HL(K)+M_KL(H)=0
\quad(H,K\in P_F).
\qquad}
\tag{14}
$$

Indeed, the diagonal identity says that $Hd(H)$ is a boundary. Its primitive $c(H)$ is unique by the lower injection and is quadratic in $H$. Conversely, choose cycle representatives linearly for $L$, solve for those unique primitives, and obtain a polynomial $H$-linear kernel pair over $F$. Two such choices differ by a forced pair. Thus (14) is precisely this part of the localized quotient, not merely a necessary condition. Clearing $\eta$-denominators turns any nonzero solution into a nonzero universal polynomial class, and (11) constrains its resulting $\eta$-degree.

For such an $L$, its entire image has pairwise literal zero products. To see this, choose cycle representatives $d_K$ of $L(K)$ and define

$$
\tau(H,K,J)=\int_W H d_Kd_J.
$$

Equation (14) makes $\tau$ alternating in its first two arguments, while the even degree of $d_K,d_J$ makes it symmetric in its last two. These two symmetries imply $\tau=0$: interchanging the arguments successively gives $\tau=-\tau$. Since $H$ ranges over the full complementary degree $q-5$,

$$
\boxed{\qquad d_Kd_J=0\quad\text{for all }K,J.\qquad}
\tag{15}
$$

Changing a representative by $\eta v$ does not change this literal product, because the other representative is an $\eta$-cycle.

Let $r_L=\dim\operatorname{im}L$, and for $a\in\mathcal A$ define the actual coefficient-action rank

$$
\sigma(a)=\operatorname{rank}\left[P_F\to\mathcal B, H\mapsto M_Ha\right].
$$

For $0\ne a=L(K)$, (14) shows that this map factors through $\operatorname{im}L$, with $a$ in the kernel of the induced map $M_K$. Hence

$$
\sigma(a)\le r_L-1.
\tag{16}
$$

Equation (8) gives $\sigma(a)>0$, so any nonzero $L$ must have image dimension at least two. Stronger actual multiplier-rank bounds would further constrain (14), but no bound sufficient to eliminate it is proved here.

## Remaining question

The universal quotient is torsion-free, and its first $q-2$ total coefficient degrees are controlled as in (12). The unresolved requirement is vanishing of the entire quotient, including higher coefficient degrees. For $H$-linear outputs, this is the actual alternating relation (14) inside a symmetric multiplier pencil; higher $H$-degrees can also occur. Neither eventual linearity of an unrelated resolution nor genericity of an arbitrary matrix space establishes the required vanishing. The coefficient-degree gap is an additional constraint on a possible generic secondary defect, not a new complete RC range.
