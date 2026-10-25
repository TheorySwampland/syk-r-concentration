# Source-factor secondary Gram obstruction

Date: 2026-10-25. Author: Lacia research team. Status: exact exterior reduction and a uniform determinant-line obstruction, awaiting independent review.

The unit [entry](../ENTRY.md) was reread in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank certificate is used. This note studies sources with a linear factor in the [secondary map](secondary-kernel-incidence.md). It preserves every component of the actual cycle equation.

The main conclusion is a limitation of a natural partial criterion. For every actual coefficient, some moving line has a nonforced radical for the restriction of the secondary symmetric form. In the symplectic-power model, this is exactly degeneracy of an explicit primitive Gram form. Thus the primitive Gram condition cannot exclude all source factors uniformly. The remaining coefficient equations are essential.

## Symplectic block

Let $q=2s+3\ge7$, put $p=s-1$, and let $\dim W=3q-3$. Fix a symplectic two-form $X$, set $H=X^p$, and fix a line $\mathbb Cx\subset W$. Choose a Darboux partner $y$ and a symplectic complement $U$ so that

$$
W=U\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad
\dim U=3q-5,
\qquad
X=L+xy.
\tag{1}
$$

Here $L$ is symplectic on $U$, and

$$
H=L^p+p\,xyL^{p-1}.
\tag{2}
$$

Write the actual coefficient and source as

$$
\begin{aligned}
\eta&=\beta+x\alpha+y\delta+xy\varepsilon,
\\
c&=xa+xyb,
\end{aligned}
\tag{3}
$$

where the degrees on $U$ are

$$
\deg(\beta,\alpha,\delta,\varepsilon)=(q,q-1,q-1,q-2),
\qquad
\deg(a,b)=(q-5,q-6).
\tag{4}
$$

Then

$$
\eta c=-x\beta a+xy(\beta b-\delta a).
\tag{5}
$$

Let $d=H^{-1}\eta c$, using the actual middle isomorphism on $W$. Its decomposition has no $y$ component:

$$
d=d_0+xd_1+xyd_{12}.
\tag{6}
$$

Indeed, comparison in $Hd=\eta c$ gives

$$
\begin{aligned}
L^p d_0&=0,
\\
L^p d_1&=-\beta a,
\\
L^p d_{12}+pL^{p-1}d_0&=\beta b-\delta a.
\end{aligned}
\tag{7}
$$

Lefschetz decomposition on $U$ gives

$$
\ker[L^p:\Lambda^{q+1}U\to\Lambda^{2q-4}U]=P_U^{q+1},
\tag{8}
$$

while $L^p:\Lambda^qU\to\Lambda^{2q-5}U$ is an isomorphism. These statements also force the missing $y$ coefficient in (6) to be zero.

Finally, $L^p:\Lambda^{q-1}U\to\Lambda^{2q-6}U$ is injective, and its complementary Lefschetz summand is

$$
L^{p-1}P_U^{q+1}.
\tag{9}
$$

Thus all three components in (6) are determined by $(\beta,\delta,a,b)$; they are independent of the free coefficient blocks $\alpha$ and $\varepsilon$.

## Exact primitive row

Let $\Pi$ denote projection of $\Lambda^{2q-6}U$ onto (9), and define the actual row map

$$
T_{\beta,\delta}:\Lambda^{q-5}U\oplus\Lambda^{q-6}U
\longrightarrow P_U^{q+1},
\qquad
L^{p-1}T_{\beta,\delta}(a,b)=\Pi(\beta b-\delta a).
\tag{10}
$$

Equations (7) determine

$$
\begin{aligned}
d_0&=p^{-1}T_{\beta,\delta}(a,b),
\\
d_1&=-(L^p)^{-1}(\beta a),
\\
d_{12}&=(L^p)^{-1}\bigl((1-\Pi)(\beta b-\delta a)\bigr).
\end{aligned}
\tag{11}
$$

The last inverse is taken only on the image of the injective map in (9), where it is well defined. The row vanishes on $(L^p,0)$ and hence descends to

$$
\overline T_{\beta,\delta}:
\frac{\Lambda^{q-5}U\oplus\Lambda^{q-6}U}{\mathbb C(L^p,0)}
\longrightarrow P_U^{q+1}.
\tag{12}
$$

This is, up to a sign, the actual shifted odd row in [the output factor theorem](shifted-odd-row-factor-exclusion.md#shifted-odd-quotient), on $W/\mathbb Cx=U\oplus\mathbb Cy$. That theorem proves generic injectivity of (12) for every fixed line, and simultaneous injectivity for every line on a nonempty coefficient open when $q\ge15$.

## Full cycle equation

Expanding $\eta d=0$ using (3) and (6) gives exactly

$$
\boxed{
\begin{aligned}
\beta d_0&=0,
\\
\delta d_0&=0,
\\
\alpha d_0-\beta d_1&=0,
\\
\varepsilon d_0-\delta d_1+\beta d_{12}&=0.
\end{aligned}
}
\tag{13}
$$

The four rows are respectively the components without $x,y$, with $y$, with $x$, and with $xy$. In particular, the last two equations are not consequences of the first two established here.

If $d_0=0$, then $d$ has the factor $x$. On the simultaneous row open just cited, (12) and (11) give $(a,b)\in\mathbb C(L^p,0)$, hence $c\in\mathbb CHx$. Thus a nonforced source on that open has $d_0\ne0$.

## Primitive Gram form

Fix a volume functional on $U$ and define the nondegenerate symmetric primitive pairing

$$
Q(z,z')=\int_U L^{p-1}zz',
\qquad z,z'\in P_U^{q+1}.
\tag{14}
$$

The exponent is the Lefschetz exponent for this primitive degree, because half the dimension of $U$ minus $(q+1)$ is $p-1$.

For every source pair $(a',b')$,

$$
\int_U(\beta b'-\delta a')d_0
=Q\bigl(T_{\beta,\delta}(a',b'),d_0\bigr).
\tag{15}
$$

The other Lefschetz summands vanish when paired with $d_0$, since they contain $L^p$ and $L^pd_0=0$. Exterior duality in the $a'$ and $b'$ slots shows that the first two equations of (13) are equivalent to

$$
T_{\beta,\delta}^{*}Qd_0=0.
\tag{16}
$$

Together with $pd_0=T_{\beta,\delta}(a,b)$, this says precisely that $(a,b)$ lies in the radical of

$$
G_{\beta,\delta}=T_{\beta,\delta}^{*}QT_{\beta,\delta}.
\tag{17}
$$

Thus nondegeneracy of $G$ after quotienting by $\mathbb C(L^p,0)$ would be a sufficient fixed-line criterion for source-factor exclusion. Injectivity of $T$ alone does not imply this: the image may have a nonzero radical for $Q$.

There is also an intrinsic identification. Let

$$
B_{\eta,H}(c,c')=\int_W(\eta c)H^{-1}(\eta c')
\tag{18}
$$

be the global symmetric secondary form. Restrict it to sources divisible by $x$. Equations (5), (6), and (11) show

$$
\boxed{
B_{\eta,H}(xa+xyb,xa'+xyb')
=p^{-1}G_{\beta,\delta}((a,b),(a',b')).
}
\tag{19}
$$

Only the $xy(\beta b-\delta a)d_0'$ term contributes to the volume integral. In particular, the restricted form depends only on $\beta$ and $\delta$, although the full kernel condition (13) also uses $\alpha$ and $\varepsilon$.

## Moving-line determinant obstruction

The next statement holds for every actual $H\in\Lambda^{q-5}W$ satisfying the middle isomorphism, not just for a symplectic power, and for every actual $\eta$.

**Theorem.** For $q\ge7$, there is a line $\mathbb Cx\subset W$ for which the restriction of (18) to

$$
C_x=x\Lambda^{q-5}(W/\mathbb Cx)
$$

has a radical strictly larger than its forced line $\mathbb CHx$.

First, the middle isomorphism implies that multiplication by $H$ is injective in every degree at most $q+1$. If $Hu=0$ in such a degree, multiply a nonzero $u$ by a suitable exterior form to obtain a nonzero form of degree $q+1$, contradicting the middle injection. In particular, $H$ is injective on $W$ and on $\Lambda^2W$. If $Hv\in C_x$, then $xHv=H(xv)=0$, so $xv=0$ and $v\in\mathbb Cx$. Therefore

$$
C_x\cap HW=\mathbb CHx.
\tag{20}
$$

On $\mathbb P(W)$ let $\mathcal L=\mathcal O(-1)$ be the tautological line and let $\mathcal Q=W/\mathcal L$ be the quotient bundle. Put $k=q-5$ and

$$
\mathcal C=\mathcal L\otimes\Lambda^k\mathcal Q,
\qquad
\mathcal S=\mathcal C/(H\mathcal L).
\tag{21}
$$

Here $H\mathcal L\cong\mathcal O(-1)$ is a nowhere-zero line subbundle by the preceding injection. The fiber of $\mathcal S$ is $C_x/\mathbb CHx$. The whole space $HW$ is radical for the global form (18), so its restriction induces an honest symmetric bundle map

$$
\mathcal S\longrightarrow\mathcal S^*.
\tag{22}
$$

Write $m=\binom{N-1}{k}=\operatorname{rank}\mathcal C$. Since $\det\mathcal Q=\mathcal O(1)$,

$$
\begin{aligned}
\det\mathcal C
&=\mathcal O\left(-m+\binom{N-2}{k-1}\right)
=\mathcal O\left(-\binom{N-2}{k}\right),
\\
\det\mathcal S
&=\mathcal O\left(1-\binom{N-2}{k}\right).
\end{aligned}
\tag{23}
$$

The determinant of (22) is therefore a section of

$$
\boxed{
\mathcal O\left(2\left[\binom{N-2}{q-5}-1\right]\right).
}
\tag{24}
$$

Its degree is strictly positive when $q\ge7$. If the section vanishes identically, every line gives the required degeneracy. Otherwise restrict to a projective line on which it is nonzero: a nonzero homogeneous polynomial of positive degree has a zero over $\mathbb C$. Hence (22) is singular somewhere. This proves the theorem.

This is a restricted radical, not necessarily an element of the global radical of (18). The determinant obstruction does not produce an extra vector in $\ker K_{\eta,H}$.

## Consequence for the proposed partial exclusion

Return to $H=X^{s-1}$ and take $q\ge15$ on the established simultaneous shifted-row open. The determinant theorem supplies a moving line and a source not proportional to $Hx$ in the radical of the restricted form. By (19) this source is in the radical of the primitive Gram form. By injectivity of (12), its primitive output is nonzero. Thus, for that line, there are actual forms satisfying

$$
\boxed{
d_0\ne0,\qquad
d_0\in P_U^{q+1},\qquad
\beta d_0=\delta d_0=0,
\qquad
pd_0=T_{\beta,\delta}(a,b).
}
\tag{25}
$$

Consequently a uniform attempt to exclude all such primitive $\beta,\delta$-cycle outputs must fail. The last two equations of (13), which depend on the remaining actual coefficient blocks, are indispensable. They have not been proved either automatic or impossible for the vectors in (25).

The source-factor secondary problem, generic minimality of $K$, and RC all remain open. The result identifies exactly which partial cancellation or Gram argument cannot settle them.
