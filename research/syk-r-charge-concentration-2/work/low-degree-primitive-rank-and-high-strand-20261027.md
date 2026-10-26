# Low-degree primitive rank and the actual high strand

Date: 2026-10-27. Author: Lacia research team. Status: a uniform lower-degree multiplication theorem and an improved actual multiplier-rank bound, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The balanced coefficient makes the mixed primitive relation literally zero through roughly half the coefficient degree. Monomial reconstruction then gives exponential lower bounds for these lower-degree cyclic pieces. Their actual Koszul classes all survive in the same saturated quadratic image. Combining this family of classes with the established lex bound improves the multiplier-rank estimate to

\[
\boxed{\qquad \rho(b)\ge 2q^{3/2}-O(q).\qquad}
\]

The statement holds for every balanced coefficient and every nonzero column class. It uses the actual primitive equation in addition to the polynomial-module hypotheses; the intermediate symplectic model does not supply that equation.

## Actual lower-degree multiplication

Let $q\ge5$ be odd, let $X$ have dimension $n=3q-2$, and put $E=\Lambda X$. Let $\gamma\in E_q$ be balanced:

\[
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1}.
\]

In particular, multiplication by $\gamma$ is injective in every degree at most $q-1$. Put $Q=E/(\gamma)$ and $H=H_\gamma$. For $\alpha\in E_{q+1}\setminus\gamma X$, define

\[
D_{\alpha,s}
=\{\eta\in E_s:\eta\alpha\in\gamma E_{s+1}\},
\qquad
r_s(\alpha)=\operatorname{codim}_{E_s}D_{\alpha,s}.
\]

Thus $r_s(\alpha)$ is the rank of multiplication by $[\alpha]$ from $E_s$ to $Q^{q+1+s}$. If $\alpha$ is a cycle representing $0\ne b\in H^{q+1}$, this is exactly the cohomological rank $\dim(E_sb)$, with its incoming boundaries retained.

**Theorem.** For every integer $s$ with $1\le s\le(q-3)/2$,

\[
\boxed{\qquad
r_s(\alpha)\ge\binom{2q-3}{s}.
\qquad}
\tag{1}
\]

No coefficient open beyond balancedness is required, and $\alpha$ need not be a cycle.

Fix $s$ in this range and write $D=D_{\alpha,s}$. Since $s+1\le q-1$, there is a unique linear primitive map

\[
P:D\longrightarrow E_{s+1},
\qquad \gamma P(\eta)=\eta\alpha.
\tag{2}
\]

For $\eta,\theta\in D$, the odd degree of $\gamma$ gives

\[
\begin{aligned}
\gamma\bigl(\eta P(\theta)-(-1)^s\theta P(\eta)\bigr)
&=(-1)^s\eta\gamma P(\theta)-\theta\gamma P(\eta)\\
&=(-1)^s\eta\theta\alpha-\theta\eta\alpha\\
&=0.
\end{aligned}
\]

The bracket has degree $2s+1\le q-2$. Balanced injection therefore gives the literal relation

\[
\boxed{\qquad
\eta P(\theta)=(-1)^s\theta P(\eta)
\quad(\eta,\theta\in D).
\qquad}
\tag{3}
\]

This includes both parities of $s$. When $s$ is odd, setting $\eta=\theta$ in (3) gives $\eta P(\eta)=0$ in characteristic zero. No extra stutter assumption is needed.

The [monomial reconstruction theorem](monomial-star-reconstruction.md#result), with its correction degree equal to one, applies to a subspace $D\subset\Lambda^sX$ whenever

\[
n\ge3s+1,
\qquad
\operatorname{codim}D<\binom{n-2s-1}{s},
\tag{4}
\]

and its hypothesis is precisely (3). Its conclusion is $P(\eta)=\eta u$ for one fixed $u\in X$. The theorem is proved there by monomial degeneration of the entire compatibility kernel; it does not require a special element of $D$.

Suppose, contrary to (1), that $r_s(\alpha)<\binom{2q-3}{s}$. The range of $s$ gives $n\ge3s+1$ and

\[
n-2s-1=3q-3-2s\ge2q>2q-3.
\]

Hence both inequalities in (4) hold, and reconstruction gives $P(\eta)=\eta u$. Using (2), with the parity sign retained, gives

\[
\eta\bigl(\alpha-(-1)^s\gamma u\bigr)=0
\quad(\eta\in D).
\]

The corrected form $\zeta=\alpha-(-1)^s\gamma u$ is nonzero because $\alpha\notin\gamma X$. Every nonzero degree-$(q+1)$ form has literal multiplication rank at least

\[
\operatorname{rank}(E_s\xrightarrow{\zeta}E_{q+1+s})
\ge\binom{n-q-1}{s}=\binom{2q-3}{s}.
\tag{5}
\]

For example, choose a nonzero degree-$(q+1)$ coefficient of $\zeta$, restrict inputs to its coordinate complement, and project outputs onto monomials containing that coefficient support. The resulting map is an injective scalar multiple of the coordinate inclusion. Since $D$ lies in this literal kernel, (5) contradicts the assumed codimension. This proves (1).

## Every cyclic piece supplies a strand class

Put $\ell=q-3$, fix $0\ne b\in H^{q+1}$, and retain

\[
A=H^q,
\qquad W=E_\ell b\subset A^*,
\qquad r=\dim W=\rho(b).
\]

Let $\mathcal T_b=\kappa(W)$ be the actual quadratic factor space, and let

\[
F=(\operatorname{Frac}(S)\mathcal T_b)\cap(S\otimes A),
\qquad S=\operatorname{Sym}(X^*),
\qquad h=\operatorname{rank}F.
\]

This is the same saturated generic image used in the [high-linear-strand bound](high-linear-strand-bound-20261025.md#saturated-quadratic-image). It has $F_0=F_1=0$.

Write $r_s=\dim(E_sb)$ for $0\le s\le\ell$. The [explicit actual-cycle isomorphism](factor-koszul-cycle-and-shifted-pencil-20261025.md#every-cohomological-cycle-is-an-actual-column) gives, in every homological degree $j$, the injective map

\[
\Phi_j(c)=\sum_{|I|=j}\kappa(e_Ic)\otimes e_I^*.
\]

Take $j=\ell-s$ and $c\in E_sb$. Every coefficient $e_Ic$ lies in $E_\ell b=W$, so this cycle has all its coefficients in $\mathcal T_b\subset F_2$. It cannot become a boundary in $F$, since all boundaries in internal degree $j+2$ would come from $F_1=0$. The injectivity of $\Phi_j$ therefore gives

\[
\boxed{\qquad
r_s\le\beta_{\ell-s,\ell-s+2}(F)
\quad(0\le s\le\ell).
\qquad}
\tag{6}
\]

Thus the argument uses all the lower actual cyclic pieces, not just the single nonzero class in homological degree $\ell$.

There is an equivalent exterior interpretation. Let $B\subset\Lambda^\ell X^*$ be the volume dual of the literal product space $bA$. The balanced principal-generation identity $H=EA$, together with top wedge duality, gives

\[
r_s=\dim\bigl(\partial^{\ell-s}B\bigr).
\]

Indeed, the transpose of $E_s\to H^{q+1+s}$ is multiplication by $b$ on $H^{2q-3-s}=E_{\ell-s}A$; its literal image is $E_{\ell-s}(bA)$. Volume duality turns these vector products into the displayed iterated contraction span. Consequently (6) also bounds every contraction shadow of the actual coefficient space.

## Exact joint inequality

Set $M=\binom{h+2}{2}$. The [graded lex comparison](high-linear-strand-bound-20261025.md#saturated-quadratic-image) gives

\[
\beta_{j,j+2}(F)
\le\binom M{j+2}-\binom{h+1}{j+2}.
\]

Combining this with (1) and (6), and including $s=0$ where $r_0=1$, yields the exact necessary conditions

\[
\boxed{\qquad
\binom M{\ell-s+2}-\binom{h+1}{\ell-s+2}
\ge\binom{2q-3}{s},
\quad 0\le s\le\ell/2.
\qquad}
\tag{7}
\]

Here $\ell$ is even because $q$ is odd. These conditions keep the actual coefficient, actual cohomology class, and the same saturated image $F$ throughout. They may be used directly for sharper exact thresholds.

For a simple uniform consequence, put $s=\ell/2$, so $2q-3=4s+3$ and $\ell-s+2=s+2$. Dropping the nonnegative second term on the left of (7) gives

\[
\binom M{s+2}\ge\binom{4s+3}{s}.
\tag{8}
\]

This forces

\[
M\ge4s-4=2q-10.
\tag{9}
\]

To see it, set $a=4s+3$. If $a-8<s+2$, then $\binom{a-8}{s+2}=0$, whenever the upper index is nonnegative, and the claimed exclusion is immediate. Otherwise

\[
\begin{aligned}
\frac{\binom{a-8}{s+2}}{\binom a s}
&=\frac{(3s+3)(3s+2)}{(s+1)(s+2)}
\prod_{i=0}^{7}\frac{3s+1-i}{4s+3-i}\\
&<9\left(\frac34\right)^8
=\frac{59049}{65536}<1.
\end{aligned}
\]

Each factor in the product is less than $3/4$, and the prefactor equals $9-12/(s+2)$. Thus $M\le a-8$ contradicts (8), proving (9). At $s=1$, (9) is vacuous and already follows from $M\ge0$.

The $s=0$ case of (7) also gives $M\ge\ell+2=q-1$. We have therefore proved

\[
\boxed{\qquad
M\ge L_q:=\max\{q-1,2q-10\},
\qquad
h\ge H_q:=
\left\lceil\frac{\sqrt{8L_q+1}-3}{2}\right\rceil.
\qquad}
\tag{10}
\]

In particular, $H_q=2\sqrt q+O(1)$ as $q\to\infty$ through odd integers.

## Multiplier-rank consequence

For a general vector $x$, let $c$ be the dimension of the kernel of contraction $\iota_x:B\to\Lambda^{\ell-1}X^*$. The [actual contraction-shadow theorem](fixed-column-contraction-shadow-amplification-20261025.md#actual-quadratic-factor-space) gives

\[
h\le c,
\qquad r\ge c+\operatorname{sh}_\ell(c).
\tag{11}
\]

For $0\le c\le\ell+1$, this lower bound is

\[
G_\ell(c)=c(\ell+1)-\binom c2,
\]

which increases on that integer interval. For $c\ge\ell+1$, the same shadow argument gives $r\ge\binom{\ell+2}{2}=G_\ell(\ell+1)$. The number $H_q$ in (10) is at most $\ell+1$, because $L_q\le\binom{\ell+2}{2}$. Hence both ranges give

\[
\boxed{\qquad
\rho(b)\ge H_q(q-2)-\binom{H_q}{2},
\qquad
H_q=\left\lceil\frac{\sqrt{8\max\{q-1,2q-10\}+1}-3}{2}\right\rceil.
\qquad}
\tag{12}
\]

Substituting $H_q=2\sqrt q+O(1)$ gives the uniform asymptotic bound

\[
\boxed{\qquad
\rho(b)\ge2q^{3/2}-O(q)
=(2-o(1))q^{3/2}.
\qquad}
\tag{13}
\]

The constant in the error term is independent of the balanced coefficient and the nonzero class. The exact conditions (7), the explicit bound (12), and previous exact bounds can be retained simultaneously.

## Scope

The new input is the literal mixed primitive relation (3), obtained from the actual balanced coefficient before any polynomial rank comparison. It forces the lower-degree ranks (1), which are stronger than the nonvanishing or abstract shadow bounds used previously. The full family (7) then strengthens the generic rank of the actual quadratic image.

This does not estimate the dimension of the remaining multiplier-rank strata, prove the projected $9\rho$ conormal bound, or settle the global RC statement. A generic coefficient may permit compatibility beyond the range $2s+1\le q-2$, but such an extension requires an additional actual-coefficient argument and is not part of this all-balanced theorem.
