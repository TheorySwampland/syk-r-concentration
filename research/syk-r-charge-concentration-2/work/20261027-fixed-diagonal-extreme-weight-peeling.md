# Extreme-weight peeling with a fixed diagonal coefficient

Date: 2026-10-27. Author: Lacia research team.

Status: the two extreme rotation weights of the zero-image source are eliminated uniformly for every odd $q\ge5$, using one coefficient in the full primitive rotation-weight family and keeping the diagonal even coefficient fixed. This is a first peeling step. No induction through the remaining mixed-weight source, and no full forced-kernel vanishing, is proved here.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank certificate is used. The only symbolic calculation below is a polynomial identity for a uniform binomial inequality.

## Fixed coefficient statement

Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=X\oplus Y,\qquad \dim X=\dim Y=n,
\qquad L=\sum_{i=1}^n x_iy_i.
$$

These are the $+i$ and $-i$ eigenspaces of the simultaneous Darboux rotation $\mathsf J$. The normalization may be chosen so that $z_i=x_iy_i=e_if_i$. Integer weight means $X$-degree minus $Y$-degree. Put

$$
D=L^s,\qquad P=P_L^{2s+4}W,
\qquad
\mathcal B_+=P_L^{2s+3}W\cap
\bigl(\Lambda^{s+2}X\otimes\Lambda^{s+1}Y\bigr),
\tag{1}
$$

and let $\mathcal B_-$ be its weight-$-1$ counterpart. These spaces include every allowed paired level. For an odd coefficient $\beta$ and a source $\xi$ of degree $2s-1$, define the actual primitive map by

$$
\beta\xi\equiv L^{s-1}C_\beta(\xi)\pmod{L^s}.
$$

Fix any diagonal even coefficient $\Gamma\in(T_n)_{s+1}$. It need not be generic or primitive for the following assertion. Since its weight is zero, put

$$
S_\Gamma^+=C_\Gamma(\Lambda^{2s}X)\subset P_{2s},
\qquad
V=\binom{3s+3}{2s-1},\qquad U=\binom{3s+3}{2s}.
\tag{2}
$$

The subscript on $P$ denotes rotation weight.

**Theorem.** For every fixed diagonal $\Gamma$, a nonempty Zariski-open subset of $\mathcal B_+$ has the property

$$
\boxed{
u\in\Lambda^{2s}X,\quad \xi\in\Lambda^{2s-1}X,\quad
C_\Gamma(u)+C_{\beta_+}(\xi)=0
\quad\Longrightarrow\quad \xi=0.
}
\tag{3}
$$

If $C_\Gamma$ is injective on the nonzero singleton source, then $u=0$ also. The analogous assertion holds on $Y$ for $\beta_-$. Both assertions hold for one generic real coefficient

$$
\beta\in\mathcal B_+\oplus\mathcal B_-
=P_L^{2s+3}W\cap\ker(\mathsf J^2+1).
\tag{4}
$$

Thus the even coefficient remains fixed and diagonal throughout the odd-coefficient incidence argument. In particular, it may be any fixed real primitive paired coefficient in the established nonzero-singleton injection open.

## Coefficient rank at a highest vector

For $0\ne\xi\in\Lambda^{2s-1}X$, consider the full primitive map on the coefficient space,

$$
\mu_\xi:\mathcal B_+\longrightarrow P_{2s},
\qquad \beta_+\longmapsto C_{\beta_+}(\xi).
$$

We prove the uniform estimate

$$
\boxed{
\operatorname{rank}\mu_\xi\ge R_s,
\qquad
R_s=(s+4)(s+3)\binom{3s+1}{s}
-(s+4)\binom{s+3}{2}.
}
\tag{5}
$$

First take $\xi=x_I$ for a set $I$ of size $2s-1$, and put $O=I^c$, so $|O|=s+4$. Fix an integer $0\le h\le s$, and choose

$$
H\subset I,\quad |H|=h,\qquad
\ell\in O,\qquad
A\subset O\setminus\{\ell\},\quad |A|=h+2.
$$

Let

$$
B=O\setminus(A\cup\{\ell\}),\qquad C=I\setminus H,
\qquad |B|=s+1-h,\quad |C|=2s-1-h,\quad d=s-h.
$$

Use the actual coefficient block

$$
\beta_+=y_Hx_Ay_\ell\,\eta,
\qquad \eta\in\mathcal P_d(T_{B\sqcup C}).
\tag{6}
$$

Its singleton part has $h+2$ positive and $h+1$ negative orientations; its total bidegree is $(s+2,s+1)$. Harmonicity of $\eta$ makes (6) symplectically primitive.

Restriction from the harmonic space in (6) onto $(T_B)_d$ is surjective. Indeed, $|C|\ge d$, and every $f\in(T_B)_d$ has the harmonic extension

$$
\boxed{
\widetilde f=
\sum_{r=0}^d
\frac{(-1)^r}{r!\,|C|^{\underline r}}
L_C^r\Lambda_B^r f,
\qquad \widetilde f|_{z_C=0}=f.
}
\tag{7}
$$

The falling factorial at $r=0$ is one. If $d=0$, the sum consists only of that term. The recursion follows from

$$
\Lambda_C L_C^r=r(|C|-r+1)L_C^{r-1}
$$

on the scalar Lefschetz string and cancels consecutive terms after applying $\Lambda_B+\Lambda_C$.

Multiplication by $x_I$ kills all terms of $\eta$ using a variable from $C$. The surviving product has the fixed singleton orientation

$$
x_{I\setminus H}x_Ay_\ell,
$$

whose support has $2s+2$ indices, and has paired factor $z_Hf$ on the neutral set $H\sqcup B$ of size $s+1$. The primitive projection in this singleton sector is the quotient

$$
(T_{H\sqcup B})_s/\mathbb CL_{H\sqcup B}^s
\simeq\mathcal P_1(T_{H\sqcup B}).
$$

Its rank on $z_H(T_B)_{s-h}$ is

$$
r_h=\begin{cases}
s,&h=0,\\
s+1-h,&1\le h\le s.
\end{cases}
\tag{8}
$$

For $h\ge1$, the line of $L^s$ is absent from $z_H(T_B)_{s-h}$, since $L^s$ has monomials omitting elements of $H$. For $h=0$, the full $(s+1)$-dimensional space loses precisely that scalar line.

Different triples $(H,A,\ell)$ have different output singleton orientations: the missing positive indices in $I$ recover $H$, the added positive indices recover $A$, and the unique negative singleton recovers $\ell$. Their coefficient blocks are independent, and each block has only this output after multiplication by $x_I$. Consequently these ranks add, giving

$$
\begin{aligned}
\operatorname{rank}\mu_{x_I}
&\ge(s+4)\sum_{h=0}^s
\binom{2s-1}{h}\binom{s+3}{h+2}r_h\\
&=(s+4)\left[
(s+3)\binom{3s+1}{s}-\binom{s+3}{2}
\right]=R_s.
\end{aligned}
\tag{9}
$$

The last equality uses

$$
(s+1-h)\binom{s+3}{h+2}
=(s+3)\binom{s+2}{h+2}
$$

and Vandermonde's identity. This counts symbolic coefficient and output spaces for general $s$; it is not an exterior instance calculation.

## Transfer to every extreme source

The group $\operatorname{GL}(X)$ acts symplectically on $X\oplus X^*$, identified here with $X\oplus Y$. It preserves $L$, both coefficient and target spaces in (5), and the full map $\mu_\xi$. Therefore $\operatorname{rank}\mu_\xi$ is constant on each $\operatorname{GL}(X)$ orbit of $\xi$.

Every nonzero projective orbit in the irreducible module $\Lambda^{2s-1}X$ has a decomposable highest line in its closure. Concretely, first make a highest Plücker coordinate nonzero by a change of basis, and then use a diagonal one-parameter subgroup whose unique largest exterior weight is that coordinate. Rank semicontinuity and (9) prove (5) for every $\xi\ne0$.

Only the full primitive coefficient map is used in this orbit argument. The selected singleton projection used to prove (9) is not $\operatorname{GL}(X)$-equivariant, and no such equivariance is assumed. The fixed diagonal coefficient $\Gamma$ is not moved by this argument: it has not yet entered the rank estimate.

## Uniform incidence inequality

We have

$$
\boxed{R_s>V+U\qquad(s\ge1).}
\tag{10}
$$

Here is a direct uniform verification. The first term in $R_s/V$ is

$$
F_s=
\frac{(s+1)(s+2)(s+3)^2(s+4)^2}
{2s(2s+1)(3s+2)(3s+3)}.
$$

The subtracted term $\delta_s$ satisfies

$$
\delta_s=
\frac{(s+4)(s+3)(s+2)}{2V}
\le\frac{s+4}{s}.
\tag{11}
$$

Indeed, $V\ge s(s+2)(s+3)/2$. For $s\ge2$ this follows from binomial unimodality, $V\ge\binom{3s+3}{3}$, and

$$
(3s+3)(3s+2)(3s+1)-3s(s+2)(s+3)
=24s^3+39s^2+15s+6>0.
$$

At the remaining endpoint $s=1$, the same elementary binomial inequality is equality.

Writing $\Delta_s=2s(2s+1)(3s+2)(3s+3)$, the exact polynomial identity is

$$
\Delta_s\left(F_s-\frac52-\frac6s\right)
=(s+1)\left(s^5+16s^4+11s^3-7s^2+198s+216\right)>0.
\tag{12}
$$

Positivity holds for every $s\ge1$, since $11s^3-7s^2\ge4s^2$. Combining (11)--(12) gives

$$
\frac{R_s}{V}
>\frac52+\frac6s-\frac{s+4}{s}
=\frac32+\frac2s
=1+\frac UV,
$$

which proves (10).

Now quotient $\mu_\xi$ by the fixed space $S_\Gamma^+$, of dimension at most $U$. Its rank is at least $R_s-U>V$. For each projective $[\xi]\in\mathbb P(\Lambda^{2s-1}X)$, the coefficients satisfying $\mu_\xi(\beta_+)\in S_\Gamma^+$ therefore have codimension greater than $V$, whereas the projective source has dimension $V-1$. The incidence projection cannot dominate $\mathcal B_+$. This proves (3).

The negative-weight argument uses $\mathcal B_-$ in exactly the same way. The complex coefficient space in (4) is the direct sum of the two weight spaces, and its ordinary real locus is a Zariski-dense real form. Hence the two nonempty rank opens have a simultaneous real point. For a real fixed $\Gamma$, the two endpoint statements are also exchanged directly by ordinary conjugation.

## Actual first peeling step

Suppose now that $\Gamma$ is real primitive paired and belongs to the [nonzero-singleton injection open](20261027-primitive-paired-constant-witness.md#harmonic-extension). Take one real coefficient (4) in the open just proved. For an actual zero-image relation

$$
C_\Gamma(u_0)+C_\beta(\xi)=0,
\qquad u_0\in\Lambda^{2s}W/\mathbb CL^s,
\qquad \xi\in\Lambda^{2s-1}W,
\tag{13}
$$

the weight-$2s$ equation is precisely

$$
C_\Gamma(u_{0,2s})+C_{\beta_+}(\xi_{2s-1})=0.
$$

There is no $\beta_-$ contribution, since $\xi_{2s+1}=0$ by degree. The theorem and the actual injection of $C_\Gamma$ give

$$
\boxed{
\xi_{2s-1}=\xi_{-(2s-1)}=0,
\qquad
u_{0,2s}=u_{0,-2s}=0.
}
\tag{14}
$$

The same coefficient $\beta$ continues to appear in every adjacent weight equation. Nothing in (14) chooses separate coefficient blocks for different moving source vectors.

For a full forced solution on this real primitive family, [compact actual-image positivity](compact-orbit-forced-image-positivity-20261027.md#actual-image-theorem) first gives (13), so (14) applies. The constant-kernel open from the [same-family witness](20261027-primitive-paired-constant-witness.md) also intersects the present odd-coefficient open: its all-singleton witness lies in the full coefficient space (4). Thus this first peeling step is compatible with the existing same-family constant-kernel elimination.

## Endpoint row and remaining source

Weight ordering by itself would not have supplied (14). Before applying the new incidence argument, the highest block of the full zero-image system is

$$
\begin{aligned}
\Gamma u_{0,2s}+\beta_+\xi_{2s-1}&=Dc_{2s},\\
\beta_+u_{0,2s}&=Db_{2s+1},\\
\Gamma b_{2s+1}&=\beta_+c_{2s}.
\end{aligned}
\tag{15}
$$

The apparent extreme constant-row equation $\beta_+b_{2s+1}=0$ is automatic: the product has $X$-degree $3s+4>\dim X=3s+3$. The new proof eliminates the source already through the primitive projection of the first equation of (15).

After (14), the next positive weight equation becomes

$$
C_\Gamma(u_{0,2s-2})+C_{\beta_+}(\xi_{2s-3})=0,
$$

because its former $\beta_-\xi_{2s-1}$ term has vanished. However, the source of $\xi_{2s-3}$ is now the mixed bidegree $(2s-2,1)$, with more than one $\operatorname{GL}(X)$ primitive component. The highest-line calculation (9) was proved only for the irreducible pure-$X$ source. It is not a bound on every highest line of this larger source, or on lower weights with further Lefschetz components. No repeated peeling is asserted without those additional rank estimates.

The remaining full row still uses the same $\beta$:

$$
\Gamma u_0+\beta\xi=Dc,\qquad
\beta u_0=Db,\qquad
\beta b=0,\qquad \Gamma b=\beta c.
$$

The result is uniform first-step elimination with fixed diagonal $\Gamma$. It neither enlarges the even coefficient family nor substitutes independently generic maps for the adjacent odd-coefficient blocks.
