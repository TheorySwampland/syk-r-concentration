# Contraction shadow and actual multiplier rank

Date: 2026-10-25. Author: Lacia research team. Status: uniform exterior shadow inequalities and an improved actual multiplier-rank constant, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The first-contraction range of a generic contraction kernel lies inside the original evaluation image. Combining this with exact exterior Kruskal–Katona bounds the generic kernel dimension at every scale and gives an iterated inequality for several vectors. For the actual balanced multiplier image, the established quadratic factor family lies in this kernel. The resulting inequalities improve the uniform multiplier-rank bound to

\[
\boxed{\qquad \rho(b)\ge(2-o(1))q^{4/3}.\qquad}
\]

The proof requires no classification of minimal LLD spaces, support compression, or rank-drop divisors.

## Generic contraction kernel

Let $H$ be a complex vector space, let $\ell\ge1$, and let

\[
B\subset\Lambda^\ell H^*,\qquad r=\dim B.
\]

For a general vector $v\in H$ put

\[
C_v=\ker(\iota_v|_B),\qquad c=\dim C_v,
\qquad
\partial C_v=\operatorname{span}_{w\in H}\iota_w C_v.
\]

**Derivative-range identity.** One has

\[
\boxed{\qquad \partial C_v\subseteq\iota_vB.\qquad}
\tag{1}
\]

Indeed, on the open where $\iota_v|_B$ has constant rank, its kernels form a vector bundle. Given $\lambda\in C_v$, choose a local regular section $\lambda(v')$ through it. Differentiating $\iota_{v'}\lambda(v')=0$ in the constant direction $w$ gives

\[
\iota_w\lambda=-\iota_v(\partial_w\lambda)\in\iota_vB.
\]

This is the actual contraction instance of [de Seguins Pazzis, *Local linear dependence seen through duality I*, Lemma 3.1](https://arxiv.org/pdf/1306.1845): the ranges of operators in a rank-optimal evaluation kernel lie inside that evaluation image. The displayed differentiation proof retains the exterior structure directly.

Let $\operatorname{sh}_\ell(a)$ be the exact minimum lower-shadow size of an $\ell$-uniform family with $a$ members, and set $\operatorname{sh}_\ell(0)=0$. Explicitly, if

\[
a=\binom{a_\ell}{\ell}+\binom{a_{\ell-1}}{\ell-1}+\cdots+\binom{a_j}{j},
\qquad a_\ell>a_{\ell-1}>\cdots>a_j\ge j,
\]

then

\[
\operatorname{sh}_\ell(a)
=\binom{a_\ell}{\ell-1}+\binom{a_{\ell-1}}{\ell-2}+\cdots+\binom{a_j}{j-1}.
\]

The [exact Kruskal–Katona theorem](https://real.mtak.hu/115975/1/P01.pdf), Theorem 8, applies to actual exterior subspaces by simultaneous diagonal degeneration of the subspace and its contraction span, as explained in the [primitive-classification note](seed-contraction-primitive-classification-20261025.md#the-essential-contraction-range). Thus (1) proves

\[
\boxed{\qquad r\ge c+\operatorname{sh}_\ell(c).\qquad}
\tag{2}
\]

No assumption that $B$ is minimal, contraction-dependent, or supported on a prescribed number of covectors is required.

## Explicit defect bound

For $0\le c\le\ell+1$ the colex shadow is

\[
\operatorname{sh}_\ell(c)=c\ell-\binom c2.
\]

Hence (2) becomes

\[
\boxed{\qquad
r\ge G_\ell(c):=c(\ell+1)-\binom c2.
\qquad}
\tag{3}
\]

In particular,

\[
c\ge2\Longrightarrow r\ge2\ell+1,
\qquad
c\ge3\Longrightarrow r\ge3\ell
\quad(\ell\ge2).
\tag{4}
\]

For larger $c$, these implications follow by choosing a two- or three-dimensional subspace of $C_v$ and using $\dim\iota_vB=r-c$.

If $c\ge\ell+1$, the same argument with an $(\ell+1)$-dimensional subspace gives

\[
r\ge\binom{\ell+2}{2}.
\tag{5}
\]

Consequently, whenever $r<\binom{\ell+2}{2}$,

\[
\boxed{\qquad
c\le
\left\lfloor
\frac{2\ell+3-\sqrt{(2\ell+3)^2-8r}}2
\right\rfloor.
\qquad}
\tag{6}
\]

In particular $c\le(1+o(1))r/\ell$ uniformly when $r=o(\ell^2)$ and $\ell\to\infty$.

## Several contraction vectors

For a general ordered $k$-tuple $(v_1,\ldots,v_k)$, define

\[
C_k=B\cap\bigcap_{i=1}^k\ker\iota_{v_i},
\qquad c_k=\dim C_k,
\qquad c_0=r.
\]

Differentiating only $v_k$, while keeping the other vectors fixed, gives

\[
\partial C_k\subseteq\iota_{v_k}C_{k-1}.
\]

The derivative of a local kernel section remains in the kernels of the first $k-1$ contractions. Thus the same argument proves the recursion

\[
\boxed{\qquad
c_{k-1}\ge c_k+\operatorname{sh}_\ell(c_k).
\qquad}
\tag{7}
\]

This is stronger than separately applying (2) to the original space. Write $G(a)=a+\operatorname{sh}_\ell(a)$. For the canonical expansion of $a$ above, Pascal's identity gives

\[
G(a)=\sum_{i=j}^{\ell}\binom{a_i+1}{i}.
\]

The upper indices still decrease strictly, so this is again a canonical expansion. Iterating (7) yields

\[
\boxed{\qquad
c_k=\sum_{i=j}^{\ell}\binom{a_i}{i}
\quad\Longrightarrow\quad
r\ge\sum_{i=j}^{\ell}\binom{a_i+k}{i}.
\qquad}
\tag{8}
\]

In particular,

\[
\boxed{\qquad
c_k>0\quad\Longrightarrow\quad r\ge\binom{\ell+k}{k}.
\qquad}
\tag{9}
\]

The threshold is sharp: if $F\subset H^*$ has dimension $\ell+k$ and $B=\Lambda^\ell F$, then the common kernel of $k$ general contractions is the one-dimensional top exterior power of an $\ell$-plane. For example, $r<\binom{\ell+2}{2}$ implies that two general contractions jointly inject on $B$.

## Actual quadratic factor space

Now let $q\ge5$ be odd, let $\dim H=m=3q-2$, and let $\gamma\in\Lambda^qH$ be balanced. Let $0\ne b\in H_\gamma^{q+1}$ and put

\[
\ell=q-3,
\qquad J_b=\ker(\Lambda^\ell H\xrightarrow{b}H_\gamma^{2q-2}),
\qquad B=J_b^\perp,
\qquad r=\rho(b).
\]

Retain the actual spaces from [factor interpolation](20261025-factor-interpolation-multiplier-rank.md#actual-paired-space):

\[
A=H_\gamma^q,
\qquad W=\Lambda^\ell H\,b\subset A^*,
\qquad \widehat W=bA\subset\Lambda^{m-\ell}H,
\qquad \dim W=\dim\widehat W=r.
\]

After fixing a volume form, top wedge pairing identifies $B$ with the literal product space $\widehat W$. Under this identification, contraction by $v$ corresponds, up to sign, to multiplication by $v$. Therefore

\[
C_v\cong\widehat W\cap v\Lambda^{m-\ell-1}H.
\tag{10}
\]

Let $K_v=\ker(v:A\to H_\gamma^{q+1})$, and let

\[
\kappa_v:A^*\longrightarrow K_v
\]

be the established symmetric quadratic factor map. Every class in $K_v$ has an actual cycle representative divisible by $v$. Hence its product with $b$ is a literal $v$-factored member of $\widehat W$, giving

\[
bK_v\subseteq\widehat W\cap v\Lambda^{m-\ell-1}H.
\tag{11}
\]

The symmetry and surjectivity of $\kappa_v$ give

\[
\operatorname{rank}(\kappa_v|_W)=\dim bK_v.
\]

Indeed, $\ker\kappa_v=K_v^\perp$, so both sides equal the rank of the pairing between $W$ and $K_v$. If $h$ denotes the generic polynomial rank of the actual quadratic space

\[
\mathcal T_b=\{v\mapsto\kappa_v(w):w\in W\},
\]

then (10)–(11) imply

\[
\boxed{\qquad 1\le h\le c.\qquad}
\tag{12}
\]

Here $\dim\mathcal T_b=r>0$ by the established injectivity of its quadratic presentation, so $h$ is positive. In particular the actual dual multiplier image is always contraction-dependent. This conclusion uses the actual factor family, and need not hold for an arbitrary exterior subspace of dimension $r$.

The [quartic quadratic-span theorem](balanced-kernel-explicit-quadratic-span.md#polynomial-statement) applies to this same saturated balanced kernel and gives

\[
r\le Q(h),
\qquad
Q(u)=\frac{u(u+1)(u+2)(3u+5)}{24}.
\]

Since $Q$ is increasing for nonnegative $u$, the exact joint inequalities are

\[
\boxed{\qquad
c+\operatorname{sh}_\ell(c)\le r\le Q(c),
\qquad c\ge1.
\qquad}
\tag{13}
\]

The lower inequality is purely exterior; the upper inequality uses the actual quadratic factor space. No claim that $h=c$ is needed.

## Exact rank bound and asymptotic constant

For $\ell\ge2$, define $a_\ell$ to be the least positive integer $a\le\ell+1$ satisfying

\[
Q(a)\ge G_\ell(a).
\tag{14}
\]

Such an integer exists: $Q(\ell+1)\ge G_\ell(\ell+1)=\binom{\ell+2}{2}$. Equivalently, after dividing (14) by $a$,

\[
\ell\le
\frac{a^3}{8}+\frac{7a^2}{12}+\frac{11a}{8}-\frac{13}{12}.
\tag{15}
\]

Then every balanced coefficient and every nonzero class as above satisfy the exact bound

\[
\boxed{\qquad
\rho(b)\ge G_{q-3}(a_{q-3}).
\qquad}
\tag{16}
\]

If $c\le\ell+1$, equations (13)–(14) force $c\ge a_\ell$, and $G_\ell$ is increasing on the integers from $0$ to $\ell+1$. If $c>\ell+1$, equation (5) already gives $r\ge\binom{\ell+2}{2}\ge G_\ell(a_\ell)$. This proves (16), including the large-kernel alternative.

The increasing cubic on the right of (15) gives

\[
a_\ell=2\ell^{1/3}+O(1).
\]

Substitution into (16) yields the uniform asymptotic consequence

\[
\boxed{\qquad
\rho(b)\ge2\ell^{4/3}-O(\ell)
=(2-o(1))q^{4/3}.
\qquad}
\tag{17}
\]

One may also see the constant directly in the only relevant regime $r=O(\ell^{4/3})$. Equation (5) then first forces $c<\ell+1$, and (3) gives $c=O(\ell^{1/3})$. Thus $r\ge(1-o(1))\ell c$, while $r\le Q(c)=c^4/8+O(c^3)$. These imply $c\ge(2-o(1))\ell^{1/3}$ and then (17). The split at (5) is necessary before using the small-$c$ formula.

The bound (17) improves the leading constant supplied by evaluation interpolation, using the same quartic theorem and additional exterior shadow information. Exact bounds such as $\rho(b)\ge\max\{q+1,3q-10\}$ from that note remain available and may be combined with (16).

## Scope

Equations (2), (7), and (8) apply to every exterior subspace, at arbitrary dimension, and constrain generic contraction kernels without requiring them to be linear or one-dimensional. Equations (12)–(17) retain the same balanced coefficient, actual cycle class, literal product space, and quadratic factor family.

These bounds do not control the dimension of the surviving multiplier-rank strata or the restricted $9\rho$ conormal map. They do not classify divisorial rank drop or nonalternating minimal LLD spaces. Their independent contribution is an exact derivative-shadow restriction and a stronger uniform lower bound on the actual multiplier rank.
