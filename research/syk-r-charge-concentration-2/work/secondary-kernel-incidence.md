# Secondary kernel structure and factor incidence

Date: 2026-10-25. Author: Lacia research team. Status: uniform analytical deductions, awaiting independent review. Generic minimality of the secondary kernel remains open.

The unit [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank certificate is used. This note continues the common-line residual in [the odd-base continuation](continuation-20261023-odd-base.md). The separate [linear-primitive theorem](linear-primitive-two-quadric-injection.md) has now removed the subsequent linear-boundary gap.

## Setup

Let $q=2s+3\ge5$ be odd, put $N=3q-3$, and let $W$ have dimension $N$. Write $E=\Lambda W$. More generally than the original symplectic-power specialization, take an actual even form

$$
H\in E^{q-5}
$$

for which multiplication is an isomorphism

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{1}
$$

This is a nonempty open condition on $H$: if $X$ is symplectic, then $H=X^{s-1}$ satisfies (1). For $\eta\in E^q$, define

$$
T_{\eta,H}=H^{-1}\eta:E^{q-4}\longrightarrow E^{q+1},
\qquad
K_{\eta,H}=\eta T_{\eta,H}:E^{q-4}\longrightarrow E^{2q+1}.
\tag{2}
$$

All inverses in this note mean the actual inverse in (1). No exterior factor is cancelled outside that isomorphism.

There are four results below.

* The secondary form is symmetric, has the forced radical $HW$, and is unchanged by $\eta\mapsto\eta+H\xi$ for every $\xi\in E^5$.
* A kernel that persists generically satisfies additional literal product equations. If $c,c'$ are in it and $d=T_{\eta,H}c$, $d'=T_{\eta,H}c'$, then $cd'+c'd=0$. With $H$ allowed to vary in its full actual coefficient space, also $dd'=0$.
* For every fixed $H$ satisfying (1), generic $\eta$ has no nonzero decomposable $c$ in $\ker K_{\eta,H}$ when $q\ge7$. A uniform lower bound on the bad coefficient codimension is

$$
\binom{2q-5}{q-1}-(q-4)(2q+1)>0.
\tag{3}
$$

* A more general incidence estimate excludes sources with many common linear factors. In particular, when $q\ge11$, generic $\eta$ has no nonzero kernel source with $q-6$ independent linear factors.

These statements do not prove $\ker K_{\eta,H}=HW$.

## Symmetric form and forced radical

Fix a nonzero volume functional $\int:E^N\to\mathbb C$. Since $q+1$ and $2q-4$ are even, the middle isomorphism (1) is self-adjoint for exterior duality. Consequently

$$
b_{\eta,H}(c,c')
=\int (\eta c)H^{-1}(\eta c')
=\int H d d'
\tag{4}
$$

is a symmetric bilinear form on $E^{q-4}$. Its radical is precisely $\ker K_{\eta,H}$: indeed

$$
\int cK_{\eta,H}c'=-b_{\eta,H}(c,c'),
\tag{5}
$$

and the pairing between $E^{q-4}$ and $E^{2q+1}$ is perfect. Thus an alternating-matrix parity argument does not apply to this secondary map.

For $v\in W$,

$$
T_{\eta,H}(Hv)=\eta v,
\qquad
K_{\eta,H}(Hv)=\eta^2v=0.
\tag{6}
$$

Here $H:W\to E^{q-4}$ is injective. If $Hv=0$, then $H(va)=0$ for every $a\in E^q$; (1) gives $va=0$ for every such $a$, forcing $v=0$.

On the accepted lower-gap open where $\eta:E^{q-4}\to E^{2q-4}$ is injective, the actual correspondence $c\mapsto d=T_{\eta,H}c$ induces

$$
\boxed{
\ker K_{\eta,H}/HW
\ \cong\
\ker\left[
H:H_\eta^{q+1}\longrightarrow H_\eta^{2q-4}
\right].
}
\tag{7}
$$

For the forward direction, $Kc=0$ says $\eta d=0$, while $Hd=\eta c$. Conversely a cycle $d$ whose image is a boundary has a unique such $c$. Boundaries $d=\eta v$ correspond exactly to $c=Hv$. The two cohomology degrees in (7) are complementary in $W$, so exterior duality gives equal dimensions. Therefore minimality of the secondary kernel is exactly this one middle Lefschetz isomorphism, under the stated lower-gap assumption.

## Coefficient invariance

For every actual $\xi\in E^5$,

$$
\boxed{K_{\eta+H\xi,H}=K_{\eta,H}.}
\tag{8}
$$

To verify this, let $d=H^{-1}\eta c$. Then

$$
H^{-1}(\eta+H\xi)c=d+\xi c,
$$

and expansion gives

$$
(\eta+H\xi)(d+\xi c)
=\eta d+\eta\xi c+H\xi d+H\xi^2c
=\eta d.
\tag{9}
$$

The two middle terms cancel because $Hd=\eta c$, $\xi\eta=-\eta\xi$, and $\xi^2=0$.

For the original power $H=X^{s-1}$, the secondary map therefore depends only on

$$
E^q/(X^{s-1}E^5)
\cong
\bigoplus_{j=0}^{s-2}X^jP_X^{q-2j}.
\tag{10}
$$

In particular, an $H$-divisible coefficient makes the entire secondary map zero. For $q=5$, $H$ is a nonzero scalar, $E^{q-4}=W$, and the forced kernel already is the whole source. The nontrivial question starts at $q\ge7$.

## Generic radical product identity

Consider a nonempty open parameter set on which $K_{\eta,H}$ has its maximum rank in the family under consideration. Its kernels form a vector bundle there. At any point of this open, extend arbitrary radical vectors $c,c'$ to local sections of that bundle, and put $d=T_{\eta,H}c$, $d'=T_{\eta,H}c'$.

Differentiate the identity $b_{\eta,H}(c,c')=0$ in an arbitrary coefficient direction $\theta\in E^q$. Terms differentiating the sections vanish because $c,c'$ are radical vectors. The remaining identity is

$$
0=\int\theta(cd'+c'd).
\tag{11}
$$

The exterior pairing with $E^q$ is perfect in the required degree. Hence

$$
\boxed{cd'+c'd=0.}
\tag{12}
$$

In particular $cd=0$, in characteristic zero. This is stronger than the identity $Hcd=0$ that follows at every point from $Hd=\eta c$ and $c^2=0$.

Now let $H$ range over the full nonempty open (1). A variation $\Phi\in E^{q-5}$ changes its inverse by $-H^{-1}\Phi H^{-1}$. Differentiating (4), again with the radical-section terms zero, gives

$$
0=-\int\Phi dd'.
\tag{13}
$$

Exterior duality therefore yields

$$
\boxed{dd'=0.}
\tag{14}
$$

Thus a generic extra radical in this enlarged actual family supplies

$$
Hd=\eta c,\qquad \eta d=0,\qquad cd=0,\qquad d^2=0.
\tag{15}
$$

For the smaller family $H=X^{s-1}$, variation of $X$ alone instead gives

$$
X^{s-2}dd'=0\qquad(s\ge2).
\tag{16}
$$

Equations (12), (14), and (16) are generic constant-rank conclusions, not assertions about every exceptional coefficient. The boundary vectors in (6) satisfy them literally. Neither (15) nor the vanishing of a square alone implies that $d$ has a linear factor.

## Multiplication rank lemma

For any nonzero $f\in\Lambda^rV$ and integer $a\ge0$,

$$
\operatorname{rank}\bigl[f:\Lambda^aV\to\Lambda^{a+r}V\bigr]
\ge\binom{\dim V-r}{a}.
\tag{17}
$$

Choose a nonzero leading coordinate monomial of $f$, with support $S$ of size $r$. Products with the degree-$a$ coordinate monomials on the complement of $S$ have distinct nonzero leading monomials. They are linearly independent. This is a uniform exterior statement, not an instance calculation.

## Decomposable source exclusion

Fix any $H$ satisfying (1), and assume $q\ge7$. Put

$$
k=q-4,\qquad m=N-k=2q+1,
\qquad
R_q=\binom{2q-5}{q-1},
\qquad
L_q=\binom{2q+1}{q}.
\tag{18}
$$

Fix a $k$-plane $F\subset W$ and a nonzero $c\in\det F$. Choose $W=F\oplus U$ and split the actual coefficient into

$$
\eta=\eta_0+\eta_F,
\qquad
\eta_0\in\Lambda^qU,
\quad
\eta_F\in(F)^q.
\tag{19}
$$

Since $\eta_Fc=0$, the form

$$
d=H^{-1}(\eta c)=H^{-1}(\eta_0c)
\tag{20}
$$

is independent of $\eta_F$. Consequently $Kc=0$ becomes an affine linear equation in the remaining coefficient block:

$$
\eta_Fd=-\eta_0d.
\tag{21}
$$

Suppose first that $d$ is not divisible by $c$. The intersection of the ideals generated by a basis of $F$ is the ideal generated by their product. Therefore some $f\in F$ satisfies $fd\ne0$. Restricting the left side of (21) to coefficient directions $f\Lambda^{q-1}W\subset(F)^q$ and applying (17) to the nonzero degree-$(q+2)$ form $fd$ shows that its rank is at least

$$
\binom{N-(q+2)}{q-1}=R_q.
\tag{22}
$$

This estimate holds in every nonempty fiber over $\eta_0$, even though $d$ varies with that base parameter. Hence this part of the bad coefficient locus has codimension at least $R_q$ for the fixed $F$.

Suppose instead that $d$ is divisible by $c$. Write $d=\xi c$ with $\xi\in\Lambda^5U$. The equation $Hd=\eta_0c$ then implies

$$
\eta_0=(H\bmod F)\xi
\quad\text{in }\Lambda^qU.
\tag{23}
$$

This part of the bad locus has codimension at least

$$
L_q-\binom m5.
\tag{24}
$$

No rank assertion about multiplication by the restricted $H$ is needed: its image has dimension at most $\binom m5$.

The second bound is larger than $R_q$. Indeed, unimodality gives

$$
\frac{L_q}{\binom m5}
\ge\frac{\binom m7}{\binom m5}
=\frac{(2q-4)(2q-5)}{42}>2,
\tag{25}
$$

while the term selecting one of six extra coordinates in Vandermonde's identity gives $L_q\ge6R_q$. Thus (24) is greater than $3R_q$.

Allowing $F$ to vary costs its Grassmannian dimension $k(N-k)=(q-4)(2q+1)$. Projection of the projective incidence in $\mathbb P(E^{q-4})$ is closed, and the preceding estimates give

$$
\boxed{
\operatorname{codim}_{E^q}
\{\eta:\ker K_{\eta,H}\text{ contains a nonzero decomposable form}\}
\ge R_q-(q-4)(2q+1)>0.
}
\tag{26}
$$

For a direct uniform verification of the strict inequality, $R_q\ge\binom{2q-5}{3}$ when $q\ge7$. With $t=q-7\ge0$,

$$
6\left[\binom{2q-5}{3}-(q-4)(2q+1)\right]
=8t^3+84t^2+256t+234>0.
\tag{27}
$$

This proves (3). The proof also works over the full middle-isomorphism open in $H$, with the same relative codimension. It uses neither the lower-gap hypothesis on $\eta$ nor the differentiated identities (12) and (14).

## Source with many linear factors

The same argument gives a useful quantitative extension. Choose $0\le a\le q-4$, and put

$$
t=q-4-a,\qquad m=2q+1+a.
$$

Parameterize a nonzero source having $t$ independent linear factors by

$$
c=\omega_F u,
\qquad
F\in\operatorname{Gr}(t,W),\quad
0\ne\omega_F\in\det F,\quad
[u]\in\mathbb P(\Lambda^a(W/F)).
\tag{28}
$$

The parameter dimension is at most

$$
S_{q,a}=tm+\binom ma-1.
\tag{29}
$$

For fixed $F,u$, split $\eta$ as in (19). Again $d=H^{-1}\eta c$ is independent of $\eta_F$. If $d$ is not divisible by $\omega_F$, the argument using $fd\ne0$ gives codimension at least $R_q$.

If $d=\omega_F v$, with $v$ of degree $a+5$, the equation $Hd=\eta c$ requires, up to the harmless exterior sign,

$$
\eta_0u\in(H\bmod F)\Lambda^{a+5}(W/F).
\tag{30}
$$

By (17), multiplication by the nonzero $u$ on $\Lambda^q(W/F)$ has rank at least $L_q$. Quotienting its target by the space on the right of (30) loses at most $\binom m{a+5}$ dimensions. Therefore this second locus has codimension at least $L_q-\binom m{a+5}$ whenever that number is positive.

It follows that

$$
\boxed{
\min\left\{R_q,\ L_q-\binom{2q+1+a}{a+5}\right\}>S_{q,a}
\quad\Longrightarrow\quad
\ker K_{\eta,H}\text{ generically contains no source as in (28)}.
}
\tag{31}
$$

This is a sufficient criterion, not a claim that every source admits a useful factorization.

For example, (31) holds uniformly for $a=2$ and odd $q\ge11$. Here $m=2q+3$ and $S_{q,2}<m^2$. The first entry satisfies $R_q\ge\binom{2q-5}{3}>(2q+3)^2$ throughout this range: the numerator of the last difference, after setting $z=q-11\ge0$, is $8z^3+168z^2+934z+330$. For the second entry, unimodality and an increasing factorial ratio give

$$
L_q\ge\binom{2q+1}{11}>2\binom{2q+3}{7}.
\tag{32}
$$

To see the last strict inequality without an asymptotic estimate, put $M=2q+1\ge23$ and write its ratio as

$$
\frac{\binom M{11}}{\binom{M+2}{7}}
=\frac{(M-10)(M-9)(M-8)(M-7)(M-6)(M-5)}
{(M+1)(M+2)\,8\cdot9\cdot10\cdot11}.
\tag{33}
$$

Pair the first two numerator factors with the two variable denominator factors. Each resulting factor is increasing in $M$, and at $M=23$ the ratio is greater than two. Finally $\binom m7\ge\binom m3>m^2$ for $m\ge25$. Thus both entries in (31) exceed $S_{q,2}$. This excludes all sources with $q-6$ independent linear factors in that range.

## Obstruction to the simple linear-injection witness

The explicit witness used for the linear-primitive theorem has the form

$$
W=E_0\oplus F_0,
\qquad \dim E_0=\dim F_0=n=3s+3,
\qquad
\eta=\alpha+\beta,
\quad
\alpha\in\Lambda^qE_0,\quad\beta\in\Lambda^qF_0.
\tag{34}
$$

Although that witness makes $\eta:W\to E^{q+1}/(X,Y)$ injective, it cannot also witness minimality of $K$ for $q\ge7$.

For $s\ge3$, define

$$
A=\ker[\alpha:\Lambda^{s-1}E_0\to\Lambda^{3s+2}E_0],
\qquad
B=\ker[\beta:\Lambda^sF_0\to\Lambda^{3s+3}F_0].
$$

Then

$$
A\otimes B\subseteq\operatorname{Ann}(\eta)^{q-4}\subseteq\ker K_{\eta,H},
\tag{35}
$$

and

$$
\dim(A\otimes B)
\ge\left[\binom n{s-1}-n\right]\left[\binom ns-1\right]>0.
\tag{36}
$$

At the remaining endpoint $s=2$, $q=n-2$ and $n$ is odd. The map $\alpha:E_0\to\Lambda^{n-1}E_0$ is alternating under exterior duality and therefore has a nonzero kernel. Tensor that kernel with $\ker[\beta:\Lambda^2F_0\to\Lambda^nF_0]$ to obtain the same nonzero annihilator conclusion in degree $q-4$.

Whenever $\eta:W\to E^{q+1}$ is injective, this extra annihilator is disjoint from $HW$: the equality $\eta Hv=0$ implies $H\eta v=0$, then $\eta v=0$ by (1), then $v=0$. Thus (35) gives actual excess secondary kernel for (34). This is an obstruction to that coefficient witness, not to the nonempty linear-injection open or to a future generic secondary theorem.

## Remaining issue

The new linear-primitive theorem removes $v_0,v_1$ after the common-line equations have been reduced to $Xu_0+Yu_1=\eta v_0$ and $Xu_1+Yu_2=\eta v_1$. The present note clarifies the preceding reduction but does not complete it.

The remaining secondary target is generic nondegeneracy of (4) on $E^{q-4}/HW$, with $H$ either an actual symplectic power or a generic actual even form satisfying (1). A persistent failure in the larger family must obey all equations (15), and its source cannot lie in the factor loci excluded by (26) and (31). An unrestricted source can have no linear factor at all, so the new incidence estimate leaves a substantial locus to control. The relations $Hd=\eta c$ and $\eta d=0$ must remain in any further argument.
