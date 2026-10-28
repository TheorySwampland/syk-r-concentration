# Integrability of simultaneous bottom cycle sections

Date: 2026-10-28. Status: the secondary operation, literal contraction compatibility, and next obstruction space below are proved; independent review is pending. No vanishing of the active quadratic subspace is proved, and no generic active class is constructed.

The [entry](../ENTRY.md) was read in full. The saved [critical lift theorem](third-generator-koszul.md) is an input. This pass keeps simultaneous actual cycle sections and their principal-boundary changes. It does not repeat the exhausted higher weighted lift or infer an obstruction from unrestricted coefficient jets.

## Generic setting and the product input

Let $q\ge3$ be odd, let $N=3q+3$, and put $E=\Lambda V$, $\dim V=N$. Work on the common full-coefficient generic open where the known cohomology ranks, lower gap, and exterior-module statements hold. Write

$$
p=q+1,\qquad H=H_C,\qquad
A_C=H^{q+1},\qquad G_C^r=H^r/(VH^{r-1}).
\tag{1}
$$

The inherited generic identity $E^{\ge q}H=0$ has the following literal consequence. For any actual $C$-cycles $a,b$,

$$
\deg a+\deg b\le N-q
\quad\Longrightarrow\quad ab=0\text{ in }E.
\tag{2}
$$

Indeed every $q$-form times $a$ is a $C$-boundary, so every $q$-form annihilates $ab$ literally because $Cb=0$. But $\operatorname{Ann}_E(E^{\ge q})=E^{\ge N-q+1}$, by perfect top-wedge pairing. This proves (2). In particular, products of two bottom cycles vanish, as do products of a degree-$(q+2)$ cycle and a bottom cycle.

Let $\alpha(C),\beta(C)$ be local regular sections of the actual cycle bundle in degree $p$. Use constant coefficient directions $D,F\in\Lambda^qV$ and notation $\alpha_D=\partial_D\alpha$. The genuine cycle equations give

$$
C\alpha_D=-D\alpha,
\qquad
C\alpha_{DF}=-D\alpha_F-F\alpha_D.
\tag{3}
$$

These derivative equations alone are consequences of local constant rank. The question is what remains after their products with other simultaneous actual cycles are retained.

## A coefficient-direction division lemma

The following application of the saved universal pair spectrum is needed once.

**Lemma.** A linear map

$$
T:\Lambda^qV\longrightarrow\Lambda^{2q+2}V
$$

satisfying

$$
D\,T(F)+F\,T(D)=0
\qquad(D,F\in\Lambda^qV)
\tag{4}
$$

has a unique expression

$$
T(D)=D\zeta,\qquad \zeta\in\Lambda^{q+2}V.
\tag{5}
$$

**Proof.** Regard $T$ as a coefficient-degree-one cycle for multiplication by an independent universal $q$-form, in physical degree $2q+2$. In [the universal Capelli pair identity](universal-capelli-threshold.md#pair-capelli-polynomial), this means $r=N-(2q+2)=q+1$, $t=r-q=1$, and coefficient degree one. The Laplacian eigenvalues on the pair constituents are

$$
q+1+(-1)^j(j+1)\quad(0\le j<q),
\qquad
\binom{2q+1}{q}\quad(j=q).
\tag{6}
$$

They are strictly positive; the smallest possible negative-sign contribution leaves at least two. Thus this coefficient-degree-one cohomology vanishes and $T$ is a principal boundary, giving (5). Uniqueness follows because a degree-$(q+2)$ form annihilated by every $q$-form is zero: $q+2<N-q+1$.

More explicitly, if $e_I$ runs through the exterior basis of $\Lambda^qV$ with dual contractions $\iota_I$, then

$$
\zeta=
\frac1{\binom{2q+1}{q}}
\sum_{|I|=q}\iota_I T(e_I).
\tag{7}
$$

This is the incoming adjoint divided by the scalar $d^*d$ on coefficient degree zero. The application is uniform in odd $q$, with no finite rank calculation. $\square$

## An intrinsic alternating secondary operation

For the simultaneous bottom sections define, at a fixed generic coefficient,

$$
T_{\alpha,\beta}(D)=\alpha_D\beta.
\tag{8}
$$

Multiplying the second equation of (3) by the cycle $\beta$ gives (4). The term containing $C\alpha_{DF}\beta$ is zero because $C\beta=0$. The lemma therefore produces a unique form

$$
\boxed{
\alpha_D\beta=D\zeta_{\alpha,\beta}
\quad\text{for every actual coefficient direction }D,
\qquad \deg\zeta_{\alpha,\beta}=q+2.
}
\tag{9}
$$

This form is a cycle. In fact $\alpha_C$ is a bottom cycle by (3), so (2) gives $\alpha_C\beta=0$; evaluating (9) at $D=C$ yields

$$
C\zeta_{\alpha,\beta}=0.
\tag{10}
$$

It depends only on the actual values $\alpha(C),\beta(C)$, not on their freely chosen higher jets. If a cycle section is changed while preserving its value, the change in each first derivative is a bottom cycle. Its product with $\beta(C)$ is zero by (2), so (8) and then its unique primitive remain unchanged. Linearity and uniqueness consequently make $\zeta$ bilinear in the two actual cycle values.

Since $p$ is even, differentiating the identity $\alpha\beta=0$ gives

$$
\alpha_D\beta=-\beta_D\alpha.
$$

Uniqueness in (9) thus gives $\zeta_{\beta,\alpha}=-\zeta_{\alpha,\beta}$.

The principal-boundary correction is essential. If the cycle representatives change as

$$
\alpha'=\alpha+Cv,\qquad \beta'=\beta+Cw,
\qquad v,w\in V,
$$

with $v,w$ allowed to be local coefficient-dependent sections, direct differentiation gives the exact value identity

$$
\boxed{
\zeta_{\alpha',\beta'}
=\zeta_{\alpha,\beta}+v\beta-\alpha w+vCw.
}
\tag{11}
$$

Terms involving derivatives of $v,w$ disappear only because they contain $C$ times a cycle. The last term is $-Cvw$, an actual boundary. Therefore $\zeta$ need not define a class in $H^{q+2}$ independent of representatives, but it does define the canonical alternating operation

$$
\boxed{
\mu_C:\Lambda^2 A_C\longrightarrow G_C^{q+2},
\qquad
\alpha\wedge\beta\longmapsto[\zeta_{\alpha,\beta}].
}
\tag{12}
$$

This is additional cycle-specific structure on the actual generic module. It is not a choice of unrelated first-order correction vectors. Its existence alone is not a proof that either its source or target vanishes.

## A literal mixed contraction identity

The operation has a restriction involving only actual cycle values and $C$, with no remaining free coefficient derivatives. For $v\in V$ and $\xi\in V^*$, use the actual infinitesimal linear-change-of-basis direction

$$
D=v\wedge\iota_\xi C.
$$

The element $\alpha_D-v\iota_\xi\alpha$ is a bottom $C$-cycle. Its product with $\beta$ vanishes by (2). Substituting (9) gives

$$
v\bigl((\iota_\xi\alpha)\beta
-(\iota_\xi C)\zeta_{\alpha,\beta}\bigr)=0
\quad\text{for every }v.
$$

The parenthesized form has degree $2q+1<N$, so

$$
\boxed{
(\iota_\xi\alpha)\beta
=(\iota_\xi C)\zeta_{\alpha,\beta}
=C\,\iota_\xi\zeta_{\alpha,\beta}
\qquad(\xi\in V^*).
}
\tag{13}
$$

The second equality is the contraction of (10). Unlike unrestricted jet existence, (13) is a simultaneous algebraic factorization condition on the three actual cycles $\alpha,\beta,\zeta$ and the common coefficient $C$.

Its coefficient derivative retains a moving-Jacobian term. For a constant direction $F$,

$$
\boxed{
(\iota_\xi C)\zeta_F
=(\iota_\xi\alpha_F)\beta
+(\iota_\xi\alpha)\beta_F
-(\iota_\xi F)\zeta,
\qquad C\zeta_F=-F\zeta.
}
\tag{14}
$$

The term involving $\iota_\xi F$ cannot be discarded by quotienting coefficient directions by the Jacobian space at the fixed point. Equation (14) is recorded as a compatibility, not as an independent vanishing statement after arbitrary derivative variables are eliminated.

## The next division has a genuine obstruction space

The same process cannot be iterated using the lemma without a new input. Let $z$ be an actual cycle section of degree $q+2$ and $\gamma$ a bottom cycle section. Their product vanishes by (2), and

$$
T_{z,\gamma}(D)=z_D\gamma
\in\Lambda^{2q+3}V=\Lambda^{N-q}V
\tag{15}
$$

again obeys (4). At this physical degree, however, the entire coefficient-degree-one cycle space has a simple different description.

Put $A=\Lambda^qV$ and

$$
\mathcal W=\ker\left[
\Lambda^2A\xrightarrow{\wedge}\Lambda^{2q}V
\right].
\tag{16}
$$

The wedge map is onto. Under top-wedge pairing, a map $T:A\to\Lambda^{N-q}V$ corresponds to the bilinear form

$$
(D,F)\longmapsto\operatorname{top}(D\,T(F)).
$$

Condition (4) says exactly that this form is alternating. A principal map $T(F)=F\rho$, $\rho\in\Lambda^{q+3}V$, corresponds exactly to an alternating form factoring through the wedge map in (16). Consequently the obstruction to such a division is

$$
\boxed{
\mathcal U_q\simeq\operatorname{Hom}(\mathcal W,\det V).
}
\tag{17}
$$

This vector space is not zero. Two independent decomposable $q$-forms sharing a physical factor have a nonzero wedge in $\Lambda^2A$ but zero physical exterior product, giving a nonzero element of $\mathcal W$. This is a uniform structural observation, not a finite exterior-rank example.

The class of (15) in (17) is independent of choices of coefficient section with fixed value, since the difference of its derivatives is a cycle whose product with $\gamma$ vanishes. Its principal-boundary changes are also removed exactly. If $z'=z+Ca$ and $\gamma'=\gamma+Cb$, with $a$ of degree two and $b$ of degree one, then (15) changes by the principal map

$$
D\longmapsto D\bigl(a\gamma+zb+aCb\bigr).
\tag{18}
$$

Finally, if $z=w\alpha$ with $w\in V$ and $\alpha$ a bottom cycle, (9) gives

$$
z_D\gamma=w\alpha_D\gamma
=wD\zeta_{\alpha,\gamma}
=-D(w\zeta_{\alpha,\gamma}),
$$

which is principal. Thus (15) defines the intrinsic operation

$$
\boxed{
\kappa_C:G_C^{q+2}\otimes A_C\longrightarrow\mathcal U_q.
}
\tag{19}
$$

This mixed operation is also an exact pairing form of the inherited [quadratic relation action](uniform-construction.md). To distinguish the notation, write

$$
K_{D\wedge F}[\gamma]
=[D\,\partial_F\gamma-F\,\partial_D\gamma]
\qquad(D\wedge F\in\mathcal W),
$$

and extend linearly over all relations. Then

$$
\boxed{
\kappa_C([z],[\gamma])(r)
=\frac12\operatorname{top}\bigl(z\,K_r[\gamma]\bigr)
\qquad(r\in\mathcal W).
}
\tag{19a}
$$

Indeed $z$ has odd degree, and differentiating the literal identity $z\gamma=0$ gives $z_F\gamma=-z\gamma_F$. Consequently

$$
\operatorname{top}\bigl(z(D\gamma_F-F\gamma_D)\bigr)
=\operatorname{top}(D z_F\gamma-F z_D\gamma)
=2\operatorname{top}(D z_F\gamma),
$$

where the last equality uses the alternating form defining (17). Summing proves (19a) for an arbitrary relation. Thus the mixed obstruction is not an additional independent relation action; the new simultaneous-cycle information is its coupling to the binary primitive (12) and to the literal contraction identity (13).

Since the left side of (19a) vanishes when $z\in V H_C^{q+1}$, perfect pairing gives the additional actual image restriction

$$
\boxed{
K_r(H_C^{q+1})\subseteq\operatorname{Soc}(H_C)^{2q+1}
\simeq\bigl(G_C^{q+2}\bigr)^*.
}
\tag{19b}
$$

The ternary tensor below therefore pairs the binary primitive with a socle-valued relation action. This is scoped to the original first wall, where the complementary physical degrees sum to N.

Composing with (12) gives a ternary tensor. Its alternating-form representative is

$$
\begin{aligned}
\tau_C(\alpha,\beta,\gamma)(D,F)
&=\operatorname{top}\bigl(D\,\partial_F\zeta_{\alpha,\beta}\,\gamma\bigr)\\
&=\operatorname{top}(\alpha_D\beta_F\gamma).
\end{aligned}
\tag{20}
$$

To prove the equality, differentiate $\alpha_D\beta=D\zeta_{\alpha,\beta}$ in $F$ and multiply by $\gamma$; the term $\alpha_{DF}\beta\gamma$ vanishes. The expression is alternating in $D,F$ by (4), alternating in $\alpha,\beta$ by (12), and alternating in $\beta,\gamma$ by differentiating $\beta\gamma=0$. Therefore

$$
\boxed{\tau_C:\Lambda^3 A_C\longrightarrow\mathcal U_q}
\tag{21}
$$

is well defined. No identity proving $\tau_C=0$ has been obtained. Commutativity of mixed parameter derivatives supplies the displayed symmetry; it does not supply factorization through (16).

If a particular value in (19) does vanish, its unique next primitive has degree $q+3$. Evaluating its defining division at $D=C$ shows that primitive is a $C$-cycle. Thus even a successful second division can produce a late-generator candidate rather than automatically eliminate the late generator. No assertion that these operations generate all of $G_C^{q+2}$ or $G_C^{q+3}$ is made.

## Active representatives and their exact boundary correction

Return to the active class for an actual even $B\in\Lambda^{q-1}V$. With independent physical variables $t_i$ and $\ell=\sum_i t_i e_i$, its representative is

$$
\Omega_B(\alpha)=-\ell\,\partial_{\ell B}\alpha.
\tag{22}
$$

This is the actual representative from the critical lift theorem. If $\alpha'=\alpha+Cv(C)$, then

$$
\boxed{
\Omega_B(\alpha')-\Omega_B(\alpha)
=C\ell\,\partial_{\ell B}v.
}
\tag{23}
$$

For constant $B$ and constant coefficient directions $D_1,\ldots,D_k$, the full differentiated boundary is

$$
\begin{aligned}
\partial_{D_1\cdots D_k}
\bigl(\Omega_B(\alpha')-\Omega_B(\alpha)\bigr)
={}&C\ell\,\partial_{D_1\cdots D_k}\partial_{\ell B}v\\
&+\sum_jD_j\ell\,
\partial_{D_1\cdots\widehat D_j\cdots D_k}
\partial_{\ell B}v.
\end{aligned}
\tag{24}
$$

The terms on the second line are not individually $C$-boundaries. They must remain present in any derivative-level quotient.

The moving Jacobian direction gives a second explicit correction. Set $B_\xi(C)=\iota_\xi C$ and

$$
\Gamma_\xi=
\partial_{\ell\iota_\xi C}\alpha-\ell\iota_\xi\alpha.
\tag{25}
$$

Then $C\Gamma_\xi=0$ and

$$
\Omega_{B_\xi(C)}(\alpha)=-\ell\Gamma_\xi.
\tag{26}
$$

This is an actual linear BGG boundary. Differentiating it in a constant coefficient direction $F$ gives the raw identity

$$
\boxed{
\Omega_{B_\xi(C)}(\alpha_F)
+\Omega_{\iota_\xi F}(\alpha)
=-\ell\,\partial_F\Gamma_\xi,
\qquad
C\partial_F\Gamma_\xi=-F\Gamma_\xi.
}
\tag{27}
$$

The derivative $\partial_F\Gamma_\xi$ is not generally a cycle. Thus neither the extra term $\Omega_{\iota_\xi F}$ nor the right-hand side may be discarded by treating the secondary tensors as if they descended unchanged through the fixed Jacobian quotient. Formula (27) retains the same moving-Jacobian issue as the actual mixed-Jacobian correction communicated by the cohomological-column branch.

## What is new and what remains automatic

Unrestricted jets satisfying (3), even at every order, remain locally realizable for every actual cycle value. That limitation is already proved in [derivative-origin compatibility](derivative-origin-compatibility.md) and [the full coefficient transfer analysis](../../syk-r-charge-concentration/msg/principal-resolution-mechanism.md). Nothing here contradicts it.

The additional retained data are simultaneous cycle products. They give the uniquely determined operation (12), the literal contraction factorization (13), and the next intrinsic obstruction (19)--(21), with all principal-boundary corrections accounted for. These are actual structures on the generic cohomology and its generator quotient, rather than unconstrained correction vectors.

No argument here shows that these structures force $A_C=0$, or that the active subspace spanned by (22) vanishes. In particular, the second coefficient division is blocked by the genuine space (17), and its vanishing would require a new property of the actual simultaneous cycles. The operations provide a more restrictive cycle-specific target for further work, while leaving the first-wall active-quadratic problem unresolved.

## General first-failure scope of the binary operation

This section changes the dimensional setup only for the binary operation and its contraction identity. Let a hypothetical generic first failure have

$$
N=2p+q+1,\qquad p\ge q+1,
\qquad p=\min\{r:H_C^r\ne0\}.
\tag{28}
$$

Use the first-failure hypotheses supplying generic-vector injection at the bottom, so the [refined generator-gap law](generic-generator-gap.md#a-two-value-law-at-full-generic-coefficients) gives generator gap two. In particular the only generator degrees are among $p,p+1,p+2$. This is a conditional first-failure setup, not a generator-width assertion for arbitrary coefficients or arbitrary dimensions.

For simultaneous bottom cycle sections $\alpha,\beta$ of degree $p$, the literal product vanishes since $2p=N-q-1$. The linear cycle $D\mapsto\alpha_D\beta$ has physical degree $2p$, and its complementary degree is still $N-2p=q+1$. Thus exactly the same coefficient-degree-one gap (6) gives a unique cycle

$$
\boxed{
\zeta_{\alpha,\beta}\in Z_C^{2p-q},
\qquad
\alpha_D\beta=D\zeta_{\alpha,\beta}.
}
\tag{29}
$$

Its proof uses only $r=q+1$ in the universal pair spectrum. Evaluation at $D=C$ and the actual infinitesimal linear-change-of-basis directions work without a parity restriction on $p$, giving

$$
C\zeta_{\alpha,\beta}=0,
\qquad
(\iota_\xi\alpha)\beta
=(\iota_\xi C)\zeta_{\alpha,\beta}
=C\iota_\xi\zeta_{\alpha,\beta}.
\tag{30}
$$

The symmetry now depends on $p$:

$$
\boxed{
\zeta_{\beta,\alpha}=(-1)^{p+1}\zeta_{\alpha,\beta}.
}
\tag{31}
$$

Indeed differentiating $\alpha\beta=0$ and commuting the two degree-$p$ factors produces exactly that sign.

For representative changes $\alpha'=\alpha+Cu$, $\beta'=\beta+Cv$, with $\deg u=\deg v=p-q$, the complete boundary formula is

$$
\boxed{
\zeta_{\alpha',\beta'}
=\zeta_{\alpha,\beta}
+u\beta+(-1)^{p+1}\alpha v+uCv.
}
\tag{32}
$$

The last term is an actual $C$-boundary. Since $p-q\ge1$, the primitive has an intrinsic projection to the generator quotient $G_C^{2p-q}$, alternating when $p$ is even and symmetric when $p$ is odd.

The three possible generator degrees give the exact simplification

$$
\boxed{
\begin{array}{ll}
p=q+1:&\Lambda^2H_C^p\longrightarrow G_C^{p+1},\\
p=q+2:&\operatorname{Sym}^2H_C^p\longrightarrow G_C^{p+2},\\
p\ge q+3:&\text{the primitive projection to }G_C^{2p-q}\text{ is zero}.
\end{array}}
\tag{33}
$$

The first line is (12). The second is a symmetric binary operation into the late generator degree. The last line follows because $2p-q\ge p+3$, beyond the allowed generator degrees.

This last vanishing must not be enlarged into a stronger representative statement. For fixed cohomology values $a=[\alpha]$ and $b=[\beta]$, formula (32) preserves the finer intrinsic coset

$$
\boxed{
[\zeta_{\alpha,\beta}]
\in
\frac{H_C^{2p-q}}
{E^{p-q}a+E^{p-q}b}.
}
\tag{34}
$$

The denominator in (34) uses only the two specified bottom classes. It can be smaller than the full decomposable subspace $V H_C^{2p-q-1}$ removed in the generator quotient. Therefore the third line of (33) does not say that the coset (34) is zero, does not provide a boundary correction using only $\alpha,\beta$, and does not eliminate either bottom class.

The next mixed operation (19) and the trilinear obstruction (21) remain scoped to the original first wall $p=q+1$, $N=3q+3$. Their degree calculation is not transported to the other lines of (33).

## The symmetric primitive at the next candidate

There is a further actual restriction at the next possible bottom

$$
p=q+2,\qquad N=3q+5,
\qquad k=2p-q=p+2=q+4.
\tag{35}
$$

Continue to assume the generic first-failure setup of (28). For any three simultaneous bottom cycle values $\alpha,\beta,\gamma$, let $\zeta_{\alpha,\beta}$ be the unique cycle (29). Since $p$ is odd, this binary primitive is symmetric.

**Theorem.** Its literal product with every bottom cycle vanishes:

$$
\boxed{\zeta_{\alpha,\beta}\,\gamma=0.}
\tag{36}
$$

Thus the symmetric operation in the second line of (33) takes values in the radical of the actual bottom-to-late product pairing.

**Proof.** Write $\eta=\zeta_{\alpha,\beta}\gamma$. Contract the identity $\alpha_D\beta=D\zeta_{\alpha,\beta}$ by $\iota_\xi$ and multiply by $\gamma$. The term containing $\beta\gamma$ vanishes. Using (30) on $\beta,\gamma$, and then $C\alpha_D=-D\alpha$, gives

$$
(\iota_\xi D)\eta
=D\bigl((\iota_\xi\zeta_{\alpha,\beta})\gamma
-\alpha\,\iota_\xi\zeta_{\beta,\gamma}\bigr).
\tag{37}
$$

On the other hand, $D\eta$ has degree $3p=N+1$ and is zero. Its ordinary contraction gives $(\iota_\xi D)\eta=D\iota_\xi\eta$. The degree $k$ is odd, so comparison with (37) yields

$$
D\bigl(\alpha\,\iota_\xi\zeta_{\beta,\gamma}
-\zeta_{\alpha,\beta}\,\iota_\xi\gamma\bigr)=0
\quad\text{for every }D\in\Lambda^qV.
$$

The parenthesized form has degree $2p+1=N-q$. Perfect top-wedge pairing therefore forces

$$
\alpha\,\iota_\xi\zeta_{\beta,\gamma}
=\zeta_{\alpha,\beta}\,\iota_\xi\gamma
\qquad(\xi\in V^*).
\tag{38}
$$

Multiply by the dual basis vectors and sum. Moving a basis vector past $\alpha$, then reordering $\alpha$ with the odd-degree $\zeta$, cancels the two signs. Moving a basis vector past $\zeta_{\alpha,\beta}$ contributes a minus sign. The exterior Euler identities consequently give

$$
k\,\zeta_{\beta,\gamma}\alpha
=-p\,\zeta_{\alpha,\beta}\gamma.
\tag{39}
$$

Apply (39) cyclically to the three bottom cycles. It follows that

$$
(k^3+p^3)\,\zeta_{\alpha,\beta}\gamma=0.
$$

The scalar is nonzero in characteristic zero, proving (36). $\square$

The product in (36) descends to the late generator quotient: a decomposable change in a degree-$k$ cycle is a sum of $v h$ with $\deg h=k-1$, and $h\gamma=0$ by (2), since $(k-1)+p=N-q$. Thus the conclusion is the intrinsic inclusion

$$
\boxed{
\operatorname{im}\bigl[\operatorname{Sym}^2H_C^p
\longrightarrow G_C^{p+2}\bigr]
\subseteq
\ker\left[
G_C^{p+2}\longrightarrow
\operatorname{Hom}\bigl(H_C^p,E^{N-q+1}\bigr)
\right].
}
\tag{40}
$$

This is a restriction on the actual symmetric primitive and the same common coefficient $C$. It neither identifies that primitive image with the entire late head nor makes the bottom-to-late pairing zero on every late generator. No surjectivity or bottom-cohomology elimination follows from (40) alone.
