# The principal extension at the adjacent ideal threshold

Date: 2026-10-28. Status: the actual extension class, the adjacent-ideal Ext calculation, and the active restriction formula below are proved. They identify the obstruction left by ideal prolongation and do not prove that it vanishes. The completed [coefficient-integrability test](first-failure-primitive-integrability.md) retains the remaining alternating relation action.

The [entry](../ENTRY.md) was reread in full. The [first-failure Cartan theorem](all-dimension-cartan-obstruction.md), [active quadratic theorem](all-dimension-active-quadratic.md), and [complete ideal-repair theorem](first-failure-ideal-repair.md) are established inputs. The original [ideal prolongation](pfaffian-ideal-prolongation.md) supplies the actual linear resolutions and the relative Frobenius extension property. No finite parameter computation is used.

## Scope and convention

Work at the generic point of the full coefficient space, with odd $q\ge5$ and a hypothetical first failure

$$
N=2p+q+1,\qquad p\ge q+1,
\qquad E=\Lambda V,\qquad H=\operatorname{Ann}(C)/(C).
\tag{1}
$$

The accepted inputs give $H^{<p}=0$, the three possible generator degrees $p,p+1,p+2$, and $E^{\ge q}H=0$. Write $A=H^p$ and $I_a=E^{\ge a}$. The collective action of $I_{q-1}$ on A is faithful. All module maps use the ordinary left-module convention without an additional degree sign. Thus right multiplication

$$
d(z)=zC
\tag{2}
$$

is E-linear and computes the same cohomology as left multiplication by C. A subscript on Ext denotes its internal map degree: an input of degree t is sent to degree t+s for a map of degree s.

These statements are over the full generic coefficient field. A polynomial cycle has the polynomial primitives displayed below, but no claim is made that generic lower cohomology vanishing automatically implies universal polynomial exactness in every degree.

## The actual principal two-extension

Put $Z=\ker d$ and $B=\operatorname{im}d$. There is a literal exact sequence

$$
0\longrightarrow Z(-q)\longrightarrow E(-q)
\xrightarrow{d}Z\longrightarrow H\longrightarrow0.
\tag{3}
$$

Push out its first term by $Z(-q)\to H(-q)$. This gives the canonical class

$$
\kappa_C\in\operatorname{Ext}^2_E(H,H(-q)).
\tag{4}
$$

It is the first actual extension class of the principal differential module. The class is determined by C and its actual incoming boundaries.

For a module map $\phi:I_a\to H$ of degree s, choose cycle representatives $f_0:F_0\to Z$ on the actual a-linear free resolution of $I_a$. Choose $g_1$ with

$$
f_0d_1=g_1C.
$$

Then the first repair obstruction is precisely

$$
\phi^*\kappa_C=[g_1d_2]
\in\operatorname{Ext}^2_E(I_a,H)_{s-q}.
\tag{5}
$$

This is the usual connecting construction applied to the two short exact sequences in (3), and is also a direct representative calculation. The denominator is the change of $g_1$ by actual cycle-valued maps, not an arbitrary choice of independent matrices. The complete repair note shows why all later repairs disappear below the bottom in the critical range; it does not discard them before strictification.

## A first extension from actual primitives

Let $a=q-1$ or $a=q$, and let $[\alpha]\in A$ satisfy $I_a[\alpha]=0$. For every degree-a generator D, choose an actual primitive

$$
\rho(D)C=D\alpha.
\tag{6}
$$

Its exterior degree is $p+a-q$. Extend these choices to an E-linear map $\rho:F_0(I_a)\to E$ of degree $p-q$. For a first relation $R=\sum_i v_i\otimes D_i$, so that $\sum_i v_iD_i=0$, put

$$
\sigma_\alpha(R)=\sum_i v_i\rho(D_i).
\tag{7}
$$

Equation (6) makes (7) a C-cycle. Its class is a cocycle in $\operatorname{Hom}_E(F_\bullet(I_a),H)$, since $d_1d_2=0$. Changing primitives adds the coboundary of a cycle-valued map on $F_0$. Changing $\alpha$ by a C-boundary permits changing $\rho(D)$ by the corresponding literal product, whose value on $d_1$ is zero. Hence

$$
\Xi_a:\operatorname{Ann}_{A}(I_a)
\longrightarrow\operatorname{Ext}^1_E(I_a,H)_{p-q}
\tag{8}
$$

is canonical. Equivalently, $\alpha$ defines $E/I_a\to H$, and (8) is its pullback of (4), followed by the dimension-shifting isomorphism

$$
\operatorname{Ext}^2_E(E/I_a,H)_{p-q}
\simeq\operatorname{Ext}^1_E(I_a,H)_{p-q}.
\tag{9}
$$

Fixing the connecting-map sign so that (7) represents (9) specifies the convention completely.

## The lower gap makes this first-extension map an isomorphism

For both $a=q-1$ and $a=q$,

$$
\boxed{\Xi_a\text{ is an isomorphism}.}
\tag{10}
$$

Here is the repair argument, including the degrees where literal injectivity is unavailable.

For surjectivity, represent an Ext class by a cycle-valued map $\sigma:F_1(I_a)\to Z$ of degree $p-q$. Its generator values have degree $p+a+1-q$. Being an Ext cocycle means that $\sigma d_2$ is a C-boundary. Choose

$$
\sigma d_2=g_2C.
$$

The generator values of $g_2$ have degree $p+a+2-2q$, and the next obstruction $g_2d_3$ has degree

$$
p+a+3-2q\le p+3-q<p.
\tag{11}
$$

Every subsequent obstruction decreases by $q-1$. Thus actual lower cohomology vanishing supplies all further C repairs, and their degrees eventually become negative. Backward strictification using $\operatorname{Ext}^{>0}_E(I_a,E)=0$ changes $\sigma$ only by C-boundaries and makes it literally horizontally closed. The same Ext vanishing then gives $\sigma=\rho d_1$ for a map $\rho:F_0\to E$ of degree $p-q$.

Since $\sigma C=0$, the map $\rho C$ descends to $I_a\to E$ and extends by the Frobenius property to right multiplication by a form $\alpha$ of degree p. Thus $D\alpha=\rho(D)C$ for all $D\in I_a$. Also $I_a\alpha C=0$. The annihilator of $I_a$ starts in degree $N-a+1$, while

$$
\deg(\alpha C)=p+q\le N-a
\quad(a\le q,\ p\ge q+1).
$$

Therefore $\alpha C=0$, and its class is killed by $I_a$. This recovers the given Ext class by (7).

For injectivity, suppose (7) is an Ext coboundary. Subtract an actual cycle-valued map from $\rho$ so that $\rho d_1$ is a C-boundary, say $g_1C$. The first subsequent obstruction now has degree

$$
p+a+2-2q\le p+2-q<p.
\tag{12}
$$

Again retain all lower-gap repairs, terminate at negative degree, and strictify backward. The repaired $\rho$ descends to $I_a\to E$ without changing $\rho C$, hence extends to right multiplication by some $\beta$ of degree $p-q$. It follows that $I_a(\alpha-\beta C)=0$. Its degree p is below $N-a+1$, so $\alpha=\beta C$. This proves injectivity.

The argument uses actual cohomology vanishing in (11)--(12), not literal injectivity of C in those degrees. The cubic case is excluded from the surjectivity argument: when $q=3$ and $a=q$, the first degree in (11) can equal p.

## The sharp adjacent-ideal threshold

At a first failure, the established collective faithfulness and full-generic annihilation give

$$
\operatorname{Ann}_{A}(I_{q-1})=0,
\qquad
\operatorname{Ann}_{A}(I_q)=A.
$$

Thus (10) has the concrete consequence

$$
\boxed{
\operatorname{Ext}^1_E(I_{q-1},H)_{p-q}=0,
\qquad
\operatorname{Ext}^1_E(I_q,H)_{p-q}\simeq A.
}
\tag{13}
$$

This is a threshold between two adjacent actual exterior ideals. It does not assert that the second group vanishes. Its nonvanishing is forced by the hypothetical bottom itself.

Let $U=I_{q-1}/I_q\simeq\Lambda^{q-1}V\otimes\mathbb C$, with its generators in degree $q-1$. The exact sequence

$$
0\longrightarrow I_q\longrightarrow I_{q-1}\longrightarrow U\longrightarrow0
\tag{14}
$$

and (13) show that its connecting map is injective in the indicated degree:

$$
\boxed{
\operatorname{Ext}^1_E(I_q,H)_{p-q}
\hookrightarrow\operatorname{Ext}^2_E(U,H)_{p-q}.
}
\tag{15}
$$

For $\alpha\in A$, the map $E\to H$ given by multiplication by $\alpha$ factors through $E/I_q$. Restricting it to U gives the socle map $j_\alpha:B\mapsto B\alpha$. Naturality of the two connecting sequences gives

$$
\partial\Xi_q(\alpha)=j_\alpha^*\kappa_C.
\tag{16}
$$

Thus the nonzero extension in (13) survives exactly as a class on the socle quotient in (14).

## Actual coefficient dependence and the active formula

Let $\alpha(C)$ be a polynomial or rational section satisfying the literal equation $C\alpha(C)=0$. For a fixed q-form D, differentiation supplies the canonical right-multiplication primitive

$$
\boxed{\rho(D)=(-1)^{p+1}\partial_D\alpha,\qquad \rho(D)C=D\alpha.}
\tag{17}
$$

It follows that (7) is the actual coefficient formula

$$
\sigma_\alpha\left(\sum_i v_i\otimes D_i\right)
=(-1)^{p+1}\sum_i v_i\partial_{D_i}\alpha.
\tag{18}
$$

The intrinsic map (8) is linear over the generic coefficient field. Formula (18) respects this: replacing $\alpha$ by $f\alpha$ adds the coboundary of the cycle-valued map $D\mapsto(-1)^{p+1}(\partial_Df)\alpha$.

For $B\in E_{q-1}$ and $v\in V$, the right primitive of $v(B\alpha)$ is $\rho(vB)$. Under the Cartan resolution of the residue field, its connecting class is represented by $D\rho(\ell B)$, where $D=\ell\wedge-$. With the left-multiplication convention of the active quadratic note, this is

$$
\boxed{
(j_\alpha^*\kappa_C)(B)
=(-1)^p\Theta_C([B\alpha])
=(-1)^p[-\ell\partial_{\ell B}\alpha].
}
\tag{19}
$$

The factor $(-1)^p$ only converts the right primitive in (17) to that note's left primitive. Formula (19) is an actual connecting-chain identification. Ordinary coefficient derivatives in (17) commute; arbitrary Ext representatives need not have this integrable origin. No claim is made here that every abstract representative is supplied by independent derivative values.

## The exact failed prolongation implication

The multiplier map $\phi_\alpha:I_{q-1}\to H$, $B\mapsto B\alpha$, extends to $E\to H$. Therefore

$$
\phi_\alpha^*\kappa_C=0
\quad\text{in}\quad
\operatorname{Ext}^2_E(I_{q-1},H)_{p-q}.
\tag{20}
$$

It also factors through the socle quotient U. Its factored map $j_\alpha:U\to H$ can nevertheless have the nonzero obstruction (19): the restriction map from Ext of U to Ext of $I_{q-1}$ kills precisely the connecting image in (15). Evaluation at a particular $(q-1)$-form B does not define an E-linear map from the residue field into $I_{q-1}$, since $vB$ need not be zero. Consequently (20) cannot be pulled back along that nonexistent module map to annihilate (19).

This identifies the exact extension interface left by ideal prolongation. The [actual integrability calculation](first-failure-primitive-integrability.md) imposes commuting coefficient derivatives on (17), including moving-direction corrections. It kills the symmetric degree-$2q$ relation component and identifies the remaining alternating component with the saved quadratic relation action; it does not force that component to vanish. Neither the Ext calculation nor that coefficient test supplies vanishing of the active image or a generic counterexample.
