# Actual cycle support and symplectic model exclusion

Date: 2026-10-27. Author: Lacia research team. Status: exact actual-principal restrictions, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. No finite physical instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

For a balanced coefficient, the common contraction kernel of the actual dual multiplier image is exactly the cohomological linear annihilator of its column. For generic balanced coefficients and every odd $q\ge7$, that annihilator has dimension at most four, and four is attained. Thus the minimum total covector support is exactly $3q-6$. Separately, the generic intermediate symplectic high-syzygy model cannot occur inside the actual cohomological quadratic presentation: its contracted cycles would induce a module map forbidden by the lower cohomology gap. These statements do not improve the covector-ideal invariant $\tau$, prove cubic multiplier growth, or settle RC.

## Actual support identity

Let $q\ge5$ be odd, let $\dim X=n=3q-2$, put $\ell=q-3$, and let $\gamma\in\Lambda^qX$ be balanced. Write

\[
H=\operatorname{Ann}(\gamma)/(\gamma),\qquad A=H^q,
\qquad 0\ne b\in H^{q+1},
\qquad J_b=\ker(\Lambda^\ell X\xrightarrow{\ b\ }H^{2q-2}),
\qquad B_b=J_b^\perp\subset\Lambda^\ell X^*.
\]

Define

\[
L_b=\{x\in X:xb=0\text{ in }H\},
\qquad
\operatorname{rad}_{\mathrm{contr}}(B_b)=\bigcap_{\beta\in B_b}\ker(x\mapsto\iota_x\beta).
\]

**Proposition.** The actual principal product satisfies

\[
\boxed{\qquad
\operatorname{rad}_{\mathrm{contr}}(B_b)=L_b,
\qquad
\operatorname{Supp}(B_b)=L_b^\perp.
\qquad}
\tag{1}
\]

Here $\operatorname{Supp}(B_b)$ is the smallest covector space $U$ with $B_b\subset\Lambda^\ell U$.

Indeed, $\iota_xB_b=0$ is equivalent to $x\Lambda^{\ell-1}X\subset J_b$, hence to

\[
\Lambda^{q-4}X\,(xb)=0\quad\text{in }H^{2q-2}.
\tag{2}
\]

The established [balanced principal generation](balanced-transverse-lift.md#balanced-principal-generation) gives $H^{2q-4}=\Lambda^{q-4}X\,A$. Equation (2) therefore makes $xb\in H^{q+2}$ pair to zero with all of $H^{2q-4}$. Their degrees sum to $n$, so perfect principal-cohomology duality gives $xb=0$. The converse is immediate. An exterior form is supported on $L^\perp$ exactly when every contraction by $L$ vanishes, proving the support assertion.

The same argument retains every annihilator degree through the multiplier degree:

\[
\boxed{\qquad
\{F\in\Lambda^sX:Fb=0\text{ in }H\}
=\{F\in\Lambda^sX:\iota_F B_b=0\},
\qquad 0\le s\le\ell.
\qquad}
\tag{1a}
\]

Indeed, the contraction condition says $\Lambda^{\ell-s}X\,(Fb)=0$ in the top cohomological degree, and $H^{2q-3-s}=\Lambda^{\ell-s}X\,A$ supplies its full dual pairing. Thus the actual top multiplier image determines the entire graded annihilator of $b$ in this range.

The [actual boundary-alignment formula](20261025-actual-multiplier-high-factor-incidence.md#linear-annihilator-and-boundary) gives a representative

\[
b_0=\operatorname{vol}_{L_b}c
\quad\text{of degree }q+1.
\]

Since $b\ne0$, this representative is nonzero. Consequently, for every balanced coefficient,

\[
\boxed{\qquad
\dim L_b\le q+1,
\qquad
\dim\operatorname{Supp}(B_b)\ge2q-3.
\qquad}
\tag{3}
\]

The identity (1) is stronger than a bound on the dimension of an abstract exterior coefficient space. It retains the actual product $\Lambda^\ell X\,b$ and its principal boundary.

## Five-plane quotient exclusion

**Theorem.** For every odd $q\ge7$, one nonempty full coefficient open in $\Lambda^qX$ has injection

\[
\boxed{\qquad
(\gamma\bmod L):\Lambda^{q-4}(X/L)\hookrightarrow\Lambda^{2q-4}(X/L)
\quad\text{for every }L\in\operatorname{Gr}(5,X).
\qquad}
\tag{4}
\]

This is a direct specialization of the [rectangular quotient deficit](rectangular-quotient-staircase.md#rectangular-rank-deficit). Set $r=q-4$. The quotient dimension is

\[
3q-7=q+2r+1,
\qquad 2\le r\le q-2.
\]

For a fixed quotient, its bad coefficient locus has codimension strictly greater than

\[
\frac14\binom{2q-3}{q}+1.
\]

The parameter cost of the moving five-plane is $5(3q-7)$. For all $q\ge7$, binomial unimodality and the three indicated factor bounds give

\[
\begin{aligned}
\frac14\binom{2q-3}{q}
&\ge\frac14\binom{2q-3}{4}\\
&=\frac{(2q-3)(2q-4)(2q-5)(2q-6)}{96}\\
&\ge\frac{15}{2}(2q-3)
>5(3q-7),
\end{aligned}
\tag{5}
\]

where $2q-4\ge10$, $2q-5\ge9$, and $2q-6\ge8$. The quotient projection of the coefficient space is surjective. Thus the relative bad incidence has dimension below the full coefficient space, and properness of the Grassmannian projection makes its image proper and closed. This proves (4). Its open may be intersected with the balanced open.

If a nonzero actual class had $\dim L_b\ge5$, choose a five-plane $L\subset L_b$. Boundary alignment gives a nonzero representative $b_0=\operatorname{vol}_L c$, where $c\in\Lambda^{q-4}(X/L)$ and $(\gamma\bmod L)c=0$. This contradicts (4). Therefore, on this generic balanced open,

\[
\boxed{\qquad
\dim L_b\le4,
\qquad
\dim\operatorname{Supp}(B_b)\ge3q-6
\quad(0\ne b\in H^{q+1}).
\qquad}
\tag{6}
\]

This improves the total-support restriction uniformly over every actual column class. It concerns total support, not containment in an exterior ideal generated by a small covector space.

## Sharp four-factor class

The bound (6) is sharp. In fact, every balanced coefficient with odd $q\ge5$ has a nonzero class with at least four independent cohomological linear annihilators.

On $G=\operatorname{Gr}(4,X)$, let $\mathcal Q$ be the universal quotient bundle, of rank $m=3q-6$. The coefficient defines the square bundle map

\[
\phi_\gamma:\Lambda^{q-3}\mathcal Q\longrightarrow\Lambda^{2q-3}\mathcal Q.
\tag{7}
\]

Its two exterior degrees are complementary. Its determinant is a section of $(\det\mathcal Q)^D$, where

\[
D=\binom{3q-7}{q-3}-\binom{3q-7}{q-4}>0.
\tag{8}
\]

On a Schubert projective line, $\mathcal Q$ splits as $\mathcal O(1)\oplus\mathcal O^{m-1}$. The determinant restricts to a section of $\mathcal O(D)$, which either vanishes identically or has a zero. Hence some four-plane $L$ has a nonzero $c\in\Lambda^{q-3}(X/L)$ with $(\gamma\bmod L)c=0$.

The literal form $b_0=\operatorname{vol}_L c$ is then a nonzero degree-$(q+1)$ cycle. It cannot be a boundary. If $b_0=\gamma u$ with $u\in X$, multiplication by every $x\in L$ and balanced injection in degree two give $xu=0$. No nonzero vector is annihilated by all four independent vectors of $L$, so $u=0$, a contradiction. Thus $[b_0]\ne0$ and $L\subset L_{[b_0]}$.

Combining this construction with (6) proves the exact generic statement

\[
\boxed{\qquad
\max_{0\ne b\in H^{q+1}}\dim L_b=4,
\qquad
\min_{0\ne b\in H^{q+1}}\dim\operatorname{Supp}(B_b)=3q-6
\quad(q\ge7\text{ odd}).
\qquad}
\tag{9}
\]

The coefficient open in (9) is the same full open used in (4), intersected with balancedness. No assertion about a generic determinant corank is needed.

By the actual-cycle converse, every decomposition of $z_b$ into Koszul cycles whose coefficients remain in $\kappa(H^{2q-2})$ is a decomposition into actual column classes. Consequently, on the open in (9), every nonzero summand in such a decomposition has total exterior-coefficient support at least $3q-6$. In particular, a decomposition entirely into cycles supported on at most $3q-7$ covectors is impossible.

## Actual linear strand

Let $S=\operatorname{Sym}(X^*)$, and let $\mathscr F_{\mathrm{coh}}$ be the polynomial module generated by the actual cohomological quadratic space $\kappa(H^{2q-2})$. The [complete balanced resolution](balanced-kernel-resolution-and-jet-quotient.md#complete-linear-resolution) and the [actual-cycle converse](factor-koszul-cycle-and-shifted-pencil-20261025.md#every-cohomological-cycle-is-an-actual-column) give, in every homological degree $j\ge0$,

\[
\boxed{\qquad
\operatorname{Tor}^S_j(\mathscr F_{\mathrm{coh}},\mathbb C)_{j+2}
\cong H^{2q-2-j}.
\qquad}
\tag{10}
\]

To retain the distinction from the extra scalar generator, the full kernel has this linear-strand term equal to $(\Lambda X/(\gamma))^{2q-2-j}$. Its cycle associated with $c$ has quadratic coefficients $\kappa(e_Ic)$ for $|I|=j$. All those coefficients are cohomological exactly when $\gamma e_Ic=0$ for every such $I$. Since $\deg(\gamma c)=n-j$, perfect top pairing makes this equivalent to $\gamma c=0$, proving (10). There are no boundaries in this component because the polynomial degree-one part of the kernel vanishes. Beyond the full kernel's resolution length, both sides of (10) vanish; the scalar extension contributes only to the next internal degree.

Balancedness implies $H^a=0$ for $a<q$. In particular,

\[
\operatorname{Tor}^S_j(\mathscr F_{\mathrm{coh}},\mathbb C)_{j+2}=0
\qquad(j\ge q-1).
\tag{11}
\]

## A forbidden module map

Choose a covector subspace $U\subset X^*$ of dimension $d$, and put

\[
M_U=\ker\bigl[S(-1)\otimes U\xrightarrow{\mathrm{multiplication}}S\bigr].
\]

Its ordinary Koszul resolution is

\[
0\longrightarrow S(-d)\otimes\Lambda^dU
\longrightarrow\cdots\longrightarrow
S(-3)\otimes\Lambda^3U
\longrightarrow S(-2)\otimes\Lambda^2U
\longrightarrow M_U\longrightarrow0.
\tag{12}
\]

**Proposition.** If $d\ge q+1$, then

\[
\boxed{\qquad
\operatorname{Hom}^0_S(M_U,\mathscr F_{\mathrm{coh}})=0.
\qquad}
\tag{13}
\]

Lift any degree-zero map to a graded map of minimal free resolutions. The source term in homological degree $j$ is generated entirely in internal degree $j+2$. Thus its map can use only the target's first linear strand. At $j=q-1$ that strand is zero by (11), so the lifted map there vanishes. Chain compatibility now makes the preceding map vanish on every coefficient of the Koszul differential from $\Lambda^{q+1}U$ to $\Lambda^qU$. Those coefficients span all of $\Lambda^qU$, so the preceding map vanishes. Descending in the same way reaches the entire quadratic generator space $\Lambda^2U$. The original map is therefore zero.

Any quotient of $M_U$, including the symplectic module obtained by killing the generator $\omega\in\Lambda^2U$, also has no nonzero degree-zero map to $\mathscr F_{\mathrm{coh}}$. This obstruction uses the actual lower gap in (10); it is not a rank bound for arbitrary quadratic modules.

## Exclusion from one high cycle

Let $q\ge7$ be odd, $\ell=q-3$, and let $U\subset X^*$ have dimension $d\ge q+1$. For $\psi\in\Lambda^{\ell+2}U$, define its third exterior contraction span by

\[
C_3(\psi)=\operatorname{span}\{\iota_\xi\psi:\xi\in\Lambda^{\ell-1}U^*\}\subset\Lambda^3U.
\]

Let $\Delta_{2,\ell}:\Lambda^{\ell+2}U\to\Lambda^2U\otimes\Lambda^\ell U$ denote signed exterior comultiplication. Suppose a linear map

\[
\theta:\Lambda^2U\longrightarrow\mathscr F_{\mathrm{coh},2}
\]

makes

\[
z_{\theta,\psi}=(\theta\otimes1)\Delta_{2,\ell}(\psi)
\tag{14}
\]

a Koszul cycle. If $C_3(\psi)=\Lambda^3U$, then

\[
\boxed{\qquad\theta=0,\qquad z_{\theta,\psi}=0.\qquad}
\tag{15}
\]

Indeed, contractions of a Koszul cycle are again cycles, because contractions anticommute with the Koszul differential. Contracting the exterior coefficient of (14) $\ell-1$ times gives, up to a common nonzero normalization, the images under $\theta$ of $\Delta_{2,1}(\iota_\xi\psi)$. When $C_3(\psi)=\Lambda^3U$, these are all the linear Koszul relations on $\Lambda^2U$. Consequently $\theta$ extends to a degree-zero module map $M_U\to\mathscr F_{\mathrm{coh}}$. Proposition (13) forces it to vanish.

The contraction hypothesis is a nonempty open condition whenever $d$ is even and $d\ge\ell+2$. To see this, choose a nondegenerate symplectic form $\omega\in\Lambda^2U$ and take $\psi=\omega^k$, where $k=(\ell+2)/2\ge3$. Surjectivity onto $\Lambda^3U$ is dual to injectivity of contraction by trivectors into $\omega^k$. Under top-volume duality, the latter is multiplication by the complementary symplectic power on exterior degree three. Symplectic Lefschetz injectivity applies because $3\le k\le d/2$. Thus $C_3(\omega^k)=\Lambda^3U$.

Apply this to the [intermediate symplectic model](supported-symplectic-high-syzygy-family-20261025.md#intermediate-strand-with-large-compression-invariant), where $d=3\ell+6=3q-3$. Its high cycle is precisely (14), with the quadratic coefficient factor first projected modulo $\mathbb C\omega$. Therefore, for general $\psi$, no nonzero realization of that cycle inside $\kappa(H^{2q-2})$ exists. The full-third-contraction open may be intersected with the model's large-$\tau$ open. This excludes the generic model even while it retains quadratic coefficient dimension and the numerical compression threshold.

There is a quantitative restriction on the possible exceptional parameters. Failure of $C_3(\psi)=\Lambda^3U$ is equivalent to the existence of $0\ne\xi\in\Lambda^3U^*$ with $\iota_\xi\psi=0$. For fixed $\xi$, contraction from $\Lambda^{q-1}U$ has rank at least $\binom{d-3}{q-4}$: its dual is multiplication by the nonzero cubic form $\xi$, and the usual nonzero-coordinate diagonal minor has that size. Projectivizing $\xi$ and using the proper incidence therefore gives

\[
\boxed{\qquad
\operatorname{codim}_{\Lambda^{q-1}U}
\{\psi:C_3(\psi)\ne\Lambda^3U\}
\ge\binom{d-3}{q-4}-\binom d3+1.
\qquad}
\tag{16}
\]

For $d=3q-3$ and odd $q\ge9$, this lower bound is positive and grows exponentially with $q$. For positivity, put $a=3q-6\ge21$. Unimodality gives $\binom a{q-4}\ge\binom a4$, while

\[
\frac{\binom a4}{\binom{a+3}3}
=\frac a4\frac{a-1}{a+1}\frac{a-2}{a+2}\frac{a-3}{a+3}
\ge\frac{21}{4}\left(\frac34\right)^3>1.
\]

The elementary bound $\binom{3q-6}{q-4}\ge\binom{2q-8}{q-4}\ge4^{q-4}/(2q-7)$ proves the exponential assertion after subtracting the cubic term. Thus every nonzero actual realization of the intermediate model must use this quantitatively exceptional parameter locus; existence of a realization there is not asserted.

The conclusion does not classify cycles with a proper third-contraction span, or arbitrary actual high cycles. In particular, neither (9) nor (15) proves a lower bound of cubic order for $\rho(b)$ or a bound on the dimensions of its surviving rank strata. The actual covector-ideal problem remains open.
