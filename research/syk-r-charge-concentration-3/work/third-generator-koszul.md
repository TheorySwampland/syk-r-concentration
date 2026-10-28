# Complete critical Koszul lift at the third generator

Date: 2026-10-28. Status: the exact critical-obstruction isomorphism, polynomial inverse, and higher-compatibility identities below are proved; independent review is pending. They do not eliminate the first-wall alternative or construct a generic nonzero class.

The [entry](../ENTRY.md) was read in full on resumption. The [generator-gap law](generic-generator-gap.md) is used as an input, without re-review. The task here is to retain the complete actual $C+\sum t_i e_i$ lift at the first critical socle degree. The result identifies exactly why that lift, by itself, cannot remove the third generator.

## Actual setting

Let $q\ge3$ be odd, let $N=3q+3$, and let $C\in\Lambda^qV$ lie on the established generic open where

$$
H_C^r=0\quad(r\le q),
\qquad
v:H_C^{q+1}\longrightarrow H_C^{q+2}
\text{ is injective for generic }v\in V.
\tag{1}
$$

Top-wedge duality also gives $H_C^r=0$ for $r\ge2q+3$. The two hypotheses in (1) are those proved in [the socle note](generic-generator-socle.md#why-the-hypotheses-hold-generically). No vanishing in degree $q+1$ is assumed.

Put

$$
S=\mathbb C[t_1,\ldots,t_N],\qquad
\ell=\sum_i t_i e_i,\qquad
d=C\wedge(-),\qquad D=\ell\wedge(-).
\tag{2}
$$

The operators satisfy $d^2=D^2=dD+Dd=0$. Define the critical quadratic quotient of the actual exterior cohomology by

$$
\mathcal Q_C=
\frac{\ker[D:S_2\otimes H_C^{q+2}
\longrightarrow S_3\otimes H_C^{q+3}]}
{D(S_1\otimes H_C^{q+1})}.
\tag{3}
$$

This is the degree-two piece of forward linear BGG homology in physical degree $q+2$. The notation describes the explicit quotient (3); no pushforward or cohomology-table argument will be used.

**Theorem.** Under (1), for every odd $q\ge3$ there is a canonical isomorphism

$$
\boxed{
\Theta_C:\operatorname{Soc}(H_C)^{2q}
\xrightarrow{\ \sim\ }\mathcal Q_C.
}
\tag{4}
$$

It is represented by actual polynomial lifts. Every class on the right admits a representative simultaneously killed by $d$ and $D$, and an explicit two-division formula recovers its socle preimage. All later lift conditions are then accounted for. The third-generator dual is $\operatorname{Soc}(H_C)^{2q}\simeq G(H_C)^{q+3}{}^*$.

For $q\ge7$, the existence of this pairing is part of the inherited [quadratic principal transfer](../../syk-r-charge-concentration-2/work/principal-quadratic-bgg-transfer.md#exact-pairing-of-linear-homology). The contribution here is its complete polynomial construction and inverse at the critical socle, the all-odd-$q$ treatment including the cubic correction, and the explicit exhaustion of higher lift conditions. No new vanishing is inferred from the pairing.

## The first obstruction

Take $[x]\in\operatorname{Soc}(H_C)^{2q}$ and choose a cycle representative $x\in\Lambda^{2q}V$. Since every vector times $x$ is a boundary, choose

$$
f\in S_1\otimes\Lambda^{q+1}V,
\qquad df=Dx.
\tag{5}
$$

A fixed linear section of the actual map $d$ onto its image makes $f$ polynomial in $t$. Set

$$
\omega=Df\in S_2\otimes\Lambda^{q+2}V.
\tag{6}
$$

Then $d\omega=D\omega=0$, so $\omega$ defines a class in (3). Replacing $f$ by another lift adds a linear $d$-cycle, hence changes $\omega$ by the denominator of (3). Replacing $x$ by $x+da$ permits the replacement $f\mapsto f-Da$, which leaves $Df$ unchanged. Thus

$$
\Theta_C([x])=[Df]
\tag{7}
$$

is well defined.

In polarized form, if $f(v)$ denotes the linear lift in (5), its symmetric quadratic representative is

$$
\omega(v,w)=\frac12\bigl(vf(w)+wf(v)\bigr),
\qquad
\omega(v,v)=vf(v).
\tag{8}
$$

All coefficients in (8) use the same $C$ and the same linear lift $f$.

## Vanishing of the obstruction closes the entire lift

Suppose $\Theta_C([x])=0$. There exist a linear $d$-cycle $z\in S_1\otimes\Lambda^{q+1}V$ and $g\in S_2\otimes\Lambda^2V$ such that

$$
D(f-z)=dg.
\tag{9}
$$

Put $f'=f-z$. The full partial lift satisfies

$$
(D+d)(x-f'+g)=Dg.
\tag{10}
$$

The remaining expression $Dg\in S_3\otimes\Lambda^3V$ is a $d$-cycle.

* If $q\ge5$, the lower gap gives injectivity of $d$ in exterior degree three, so $Dg=0$.
* If $q=3$, the lower gap gives $Dg=\lambda(t)C$ for a cubic scalar polynomial $\lambda$. Applying $D$ gives $\lambda(t)\ell C=0$. Since $C\ne0$ has degree less than $N$, the polynomial form $\ell C$ is nonzero. The polynomial ring is a domain, so $\lambda=0$ and again $Dg=0$.

Thus $x-f'+g$ is a complete $(D+d)$-cycle. With each $t_i$ assigned weight $q-1$, its total weight is $2q$, different from $N=3q+3$. The actual conjugacy in the [weighted Koszul normal form](generic-generator-gap.md#actual-weighted-koszul-normal-form) makes it a boundary. Taking polynomial degree zero yields $x=da_0$. Therefore $\Theta_C$ is injective.

This accounts for every possible later term. A weight-$2q$ lift can have physical degrees only

$$
2q,\quad q+1,\quad2,
\tag{11}
$$

with one potential extra degree-zero term when $q=3$. The preceding argument proves that the cubic term is unnecessary. There is no further positive physical degree available for a new independent obstruction.

## Strictifying an arbitrary quadratic class

Define the ordinary Koszul contraction

$$
\kappa=\sum_i\frac{\partial}{\partial t_i}\iota_i.
$$

On polynomial degree $a$ and exterior degree $b$,

$$
D\kappa+\kappa D=(N+a-b)I.
\tag{12}
$$

This is the elementary identity already recorded in the socle proof. Whenever its scalar is nonzero, a literal $D$-cycle $u$ therefore has the polynomial primitive $\kappa u/(N+a-b)$.

Start with a class in $\mathcal Q_C$ and choose

$$
\omega\in S_2\otimes\ker(d:\Lambda^{q+2}V\to\Lambda^{2q+2}V).
$$

Its $D$-cycle property on cohomology means

$$
D\omega=d\eta,
\qquad \eta\in S_3\otimes\Lambda^3V.
\tag{13}
$$

We will replace $\omega$ by a $d$-equivalent representative satisfying $D\omega=0$ literally.

For $q\ge5$, $D\eta\in S_4\otimes\Lambda^4V$ is a $d$-cycle. The lower gap and $4<q$ imply $D\eta=0$. Equation (12) gives

$$
\eta=D\gamma,\qquad
\gamma=\frac1N\kappa\eta\in S_2\otimes\Lambda^2V.
\tag{14}
$$

Then $\omega+d\gamma$ is killed by both $d$ and $D$.

For $q=3$, $D\eta$ has physical degree four, the bottom possible cohomology degree. Its class is a polynomial $D$-cycle in $S_4\otimes H_C^4$. Hypothesis (1) makes every such polynomial cycle zero: evaluation at a vector where multiplication is injective gives zero, and polynomial vanishing on that nonempty open is identically zero. Hence

$$
D\eta=d\zeta,
\qquad \zeta\in S_4\otimes\Lambda^1V.
\tag{15}
$$

Now $D\zeta$ is a $d$-cycle in exterior degree two, where $d$ is injective. Thus $D\zeta=0$, and (12) gives

$$
\zeta=D\xi,
\qquad \xi\in S_3\otimes\Lambda^0V.
\tag{16}
$$

Replace $\eta$ by $\eta+d\xi$. It still satisfies (13) and is now literally $D$-closed. Equation (14) and the same correction $\omega\mapsto\omega+d\gamma$ apply.

Every representative in (3) has consequently been strictified using actual $d$-primitives and ordinary polynomial Koszul division. No rational dependence on $t$ has been introduced.

## Explicit inverse using both divisions

Let $\omega\in S_2\otimes\Lambda^{q+2}V$ now satisfy

$$
d\omega=D\omega=0.
\tag{17}
$$

The first division gives

$$
f=\frac{\kappa\omega}{N-q}
\in S_1\otimes\Lambda^{q+1}V,
\qquad Df=\omega.
\tag{18}
$$

Since $Ddf=-dDf=0$, the second division gives

$$
\boxed{
x=\frac{\kappa d\kappa\omega}{(N-q)(N-2q)}
\in\Lambda^{2q}V,
\qquad Dx=df.
}
\tag{19}
$$

Here $N-q=2q+3$ and $N-2q=q+3$ are nonzero. Finally $Ddx=-dDx=0$. The form $dx$ is constant in $t$ and has exterior degree $3q<N$, so being annihilated by every vector forces $dx=0$. Thus $[x]$ is an actual socle class and (7) sends it to $[\omega]$.

This proves surjectivity and hence (4). Injectivity ensures that the class obtained from (19) is independent of all strictification choices. In particular, there is no smaller subspace of (3) selected by requiring the complete critical principal lift: every class in that actual quotient has such a socle origin.

## The weighted normal-form identities add no later exclusion

Retain the actual conjugating operator

$$
A=\frac1q\sum_i(\iota_iC)\wedge
\frac{\partial}{\partial t_i}.
\tag{20}
$$

Besides $[A,D]=d$ and $[A,d]=0$, direct contraction gives

$$
\kappa^2=0,\qquad
\kappa d+d\kappa=qA,\qquad
[\kappa,A]=0.
\tag{21}
$$

For the last equality, the extra terms are proportional to
$\sum_{i,j}(\iota_i\iota_jC)\partial_{t_i}\partial_{t_j}$, which vanishes by antisymmetry in $i,j$.

For every strict representative (17), these identities imply

$$
A\omega=\frac1q d\kappa\omega,
\qquad A^2\omega=0,
\tag{22}
$$

and rewrite the inverse as

$$
x=\frac{qA\kappa\omega}{(N-q)(N-2q)}.
\tag{23}
$$

To verify the second identity in (22), $D\omega=d\omega=0$ implies $D(A^2\omega)=0$ by the commutators. But $A^2\omega$ has polynomial degree zero and exterior degree $3q<N$, so it must be zero. All still higher powers vanish already by polynomial degree.

Thus the first weighted normal-form correction is an actual $C$-boundary and the next correction is literally zero for every strict quadratic obstruction. Conditions of the form (22) are genuine identities, but they are automatic on the entire quotient through the strict representatives above. They do not cut out a smaller collection of possible third-generator classes.

## Actual coefficient formula from a bottom class

Let $\alpha(C)$ be a local regular cycle section representing a bottom class in degree $q+1$ on a generic constant-rank coefficient open. Fix an actual even form $B\in\Lambda^{q-1}V$. Generic annihilation by all $q$-forms makes

$$
[x]=[B\alpha]\in\operatorname{Soc}(H_C)^{2q}.
\tag{24}
$$

Differentiate the actual equation $C\alpha(C)=0$ in the coefficient direction $vB$. It gives

$$
vB\alpha=-C\,\partial_{vB}\alpha.
\tag{25}
$$

Accordingly (5)--(7) have the shared-coefficient representative

$$
\boxed{
f(t)=-\partial_{\ell B}\alpha,
\qquad
\Theta_C([B\alpha])
=\bigl[-\ell\,\partial_{\ell B}\alpha\bigr]
\in\mathcal Q_C.
}
\tag{26}
$$

The polarized formula is

$$
-\frac12\bigl(v\,\partial_{wB}\alpha
+w\,\partial_{vB}\alpha\bigr).
\tag{27}
$$

These formulas use one actual family $\alpha(C)$, not independently prescribed derivatives. Changing its lift or representative changes (26) only by the quotient relations in (3), because it represents the intrinsic socle class (24). The commutator compatibility (22) holds for this representative as well. No generic nonzero value of (24) or (26) is asserted here.

The bottom class itself cannot be made a $D+d$-cycle merely from the global weighted exactness: its first obstruction is $[D\alpha]\in S_1\otimes H_C^{q+2}$. By generic-vector injectivity in (1), this obstruction vanishes only if $[\alpha]=0$. The socle product (24) moves the issue to the quadratic obstruction rather than removing it.

## Generic-vector interpretation with the actual even action

Fix a generic nonzero vector $v$ and split

$$
V=\mathbb Cv\oplus W,\qquad C=Y+vB_v,
\qquad T=H_Y,\qquad\beta=B_v\wedge(-)|_T.
\tag{28}
$$

Here $\dim W=3q+2$. The inherited lower gap and duality put $T$ in $[q+1,2q+1]$, so $\beta^2=0$ by degree. The exact $\Lambda(v)$ normal form in [the hyperplane note](exterior-bgg-support.md#actual-hyperplane-reduction) gives, for $q\ge5$,

$$
H_v(H_C)^{2q}
\simeq\operatorname{im}(\beta:T^{q+1}\to T^{2q}),
\tag{29}
$$

$$
H_v(H_C)^{q+2}
\simeq v\bigl(T^{q+1}/\ker\beta\bigr).
\tag{30}
$$

Evaluating (7) gives the second Bockstein operation for $C+sv$. In (29)--(30), it is, up to the conventional sign,

$$
\beta a\longmapsto va.
\tag{31}
$$

It is the inverse of the induced actual $\beta$ onto its image, followed by $v$. For $q=3$, (30) still holds, while the source in (29) has the additional summand $v(T^{q+2}/\ker\beta)$: the two possible length-two string positions meet in physical degree $2q=q+3$. Formula (31) is the map on the displayed image summand, and the differential is zero on the additional summand. Thus no pointwise isomorphism on the entire source is asserted in the cubic case.

This description gives no automatic realization by multiplication by one exterior $(q-2)$-form. Such a realization would be an additional compatibility theorem and is not used here.

Equations (29)--(31) also distinguish the global polynomial class (3) from its evaluation modulo $vH_C$: evaluating a quotient does not identify its full polynomial module with its generic fibers. No argument discarding polynomial classes invisible at a chosen vector is being made.

## The active subspace detects the defect

Combining (4) with top-wedge duality gives

$$
\boxed{
G(H_C)^{q+3}{}^*\simeq\mathcal Q_C.
}
\tag{32}
$$

The whole socle in (32) need not vanish in a concentrated first-wall module: when its bottom is $q+2$, generators in degree $q+3$ are still permitted. The subspace coupled faithfully to a defect is instead

$$
\mathcal S_C^{\mathrm{act}}
=\Lambda^{q-1}V\,H_C^{q+1}
\subseteq\operatorname{Soc}(H_C)^{2q},
\tag{33}
$$

$$
\mathcal Q_C^{\mathrm{act}}
=\Theta_C(\mathcal S_C^{\mathrm{act}})
=\operatorname{span}_{B,\alpha}
\bigl[-\ell\,\partial_{\ell B}\alpha\bigr]
\subseteq\mathcal Q_C.
\tag{34}
$$

For the fixed generic coefficient, this is an intrinsic subspace despite its representative formula. It retains actual even forms $B$ and actual bottom classes, all with the same $C$.

**Faithful active criterion.** The map

$$
H_C^{q+1}\longrightarrow
\operatorname{Hom}\bigl(\Lambda^{q-1}V,\mathcal Q_C\bigr),
\qquad
\alpha\longmapsto\bigl(B\longmapsto\Theta_C(B\alpha)\bigr)
\tag{35}
$$

is injective. To prove it, use the established [three-degree generator bound](generic-generator-socle.md#generic-theorem) and the generic annihilation by all forms of degree at least $q$. They imply

$$
H_C^{2q+2}
=\Lambda^{q-1}V\,G(H_C)^{q+3},
\tag{36}
$$

where the right side means the span of products with any homogeneous lifts of the indicated generators. Contributions from generator degrees $q+1$ and $q+2$ require multipliers of degrees $q+1$ and $q$, respectively, and hence vanish. If every $B\alpha$ is zero, (36) makes $\alpha$ pair to zero with all of $H_C^{2q+2}$. Perfect top-wedge duality gives $\alpha=0$. The isomorphism (4) then proves (35).

Consequently, under the generic first-wall hypotheses,

$$
\boxed{
H_C^{q+1}=0
\quad\Longleftrightarrow\quad
\mathcal S_C^{\mathrm{act}}=0
\quad\Longleftrightarrow\quad
\mathcal Q_C^{\mathrm{act}}=0.
}
\tag{37}
$$

This is the criterion relevant to first-wall concentration. It does not replace the active spaces by the entire socle or the entire quotient in (32).

## Exact remaining obstruction

The full critical weighted lift identifies the total third-generator dual with (3), and the explicit inverse (19) proves that every class of that actual quotient meets the complete principal compatibility. In particular, the active representatives (34) satisfy that compatibility. The first-wall defect is detected faithfully by the active subspace through (37).

Thus a successful continuation must prove the active subspace (34) vanishes, or impose a new constraint beyond this lift system on those shared-coefficient representatives. Higher terms of the same weight-$2q$ lift and the normal-form identities (22) cannot provide an independent exclusion. No vanishing of the active quadratic subspace, or actual generic nonzero class in it, has been established here.
