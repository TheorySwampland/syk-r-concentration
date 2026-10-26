# Global source height and cyclic growth

Date: 2026-10-27. Author: Lacia research team. Status: a global source-family exclusion and a proportional cohomological power bound, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The earlier [dual-Gram height theorem](dual-gram-lefschetz-height-exclusion.md) concerns even sources after selecting a line. Its rank margin also absorbs the larger global odd source family. Combined with the actual first equation, this forces every nonzero radical class at $H=X^p$ to survive a number of multiplications by $X$ proportional to $p$.

## Global height theorem

Let

$$
q=2p+5,\qquad p\ge3,\qquad N=6p+12,\qquad E=\Lambda W,
\qquad H_0=X^p,
\tag{1}
$$

where $X$ is fixed and symplectic. Put

$$
T=\left\lfloor\frac{2p}{5}\right\rfloor,
\qquad
\mathcal S_T
=X^{p-T}E^{2T+1}/H_0W
=\bigoplus_{t=1}^T X^{p-t}P_W^{2t+1}.
\tag{2}
$$

The equality uses the canonical Lefschetz complement. Set

$$
b=\binom{N-2}{2T},\qquad b'=\binom N{2T+1},
\qquad\dim\mathcal S_T=b'-N.
\tag{3}
$$

**Theorem.** Every nonzero class $c\in\mathcal S_T$ has global dual-Gram rank

$$
\boxed{\operatorname{rank}\mathscr D_c>15b>\frac{15}{14}b',}
\tag{4}
$$

where the actual coefficient form is

$$
\mathscr D_c(\theta,\theta')
=\int_W(\theta c)H_0^{-1}(\theta'c).
\tag{5}
$$

Consequently, for generic actual $\eta$ at the fixed $H_0$,

$$
\boxed{
\mathcal K_{H_0,\eta}\cap X^{p-T}E^{2T+1}=H_0W.
}
\tag{6}
$$

No common source line is assumed in this theorem. It excludes the whole global source space in (2), including arbitrary residual forms and mixtures of its primitive heights.

## Rank transfer and dimension comparison

The [global odd-source dual Gram theorem](global-source-dual-gram-exclusion.md) identifies the rank of (5) at

$$
c_t=X^{p-t}x e_1\cdots e_{2t}
$$

with the even-source rank at $L^{p-t}e_1\cdots e_{2t}$ on a symplectic quotient of dimension $N-2$. Explicitly,

$$
\operatorname{rank}\mathscr D_{c_t}
=\binom{6p-4t+10}{2p-2t+4}
-\binom{6p-4t+10}{2p-4t+4}.
\tag{7}
$$

For $t\le T$, the established height comparison gives

$$
\operatorname{rank}\mathscr D_{c_t}
>\frac34\binom{6p-4T+10}{2p-2T+4}
>15\binom{6p+10}{2T}=15b.
\tag{8}
$$

For clarity, the uniform last inequality is the product estimate

$$
\frac{\operatorname{rank}\mathscr D_{c_t}}{b}
>\frac{151875}{9604}
\left(\frac{1215}{1183}\right)^T>15,
$$

valid whenever $1\le T\le2p/5$. The primitive odd summands in (2) have distinct highest weights. Every nonzero projective source orbit closure contains one of the displayed $c_t$ with $t\le T$, so specialization of matrix rank proves the first inequality of (4) for every source in the global family.

The larger odd source dimension is still smaller than this rank. The exact ratio is

$$
\frac{b'}b
=\frac{N(N-1)}{(2T+1)(N-2T-1)}.
\tag{9}
$$

Since $T=\lfloor2p/5\rfloor$, one has $N\le15T+24$. For fixed $2T+1$, the right side of (9) increases with $N$ in this range. Therefore

$$
\frac{b'}b
\le\frac{(15T+24)(15T+23)}{(2T+1)(13T+23)}<14.
\tag{10}
$$

The final inequality follows by clearing denominators: the difference between fourteen times the denominator and the numerator is

$$
139T^2+121T-230>0\qquad(T\ge1).
$$

This proves the second inequality of (4), uniformly from $p=3$ onward.

## Actual coefficient incidence

For a fixed source, the critical equation $\mathscr D_c\eta=0$ is linear in the full actual coefficient. The source family in (2) is projective, of dimension $b'-N-1$. Thus its critical coefficient image is closed and has codimension greater than

$$
15b-(b'-N-1)
>\frac{b'}{14}+N+1.
\tag{11}
$$

On the maximal-rank open for the actual secondary map at $H_0$, every kernel source satisfies $\mathscr D_c\eta=0$, by differentiation of its symmetric form. Intersecting this open with the complement from (11) proves (6). Bound (11) is a critical-incidence bound; no quantitative codimension is assigned to the complement of that maximal-rank open.

The canonical representatives

$$
\mathcal S_T^\circ
=\bigoplus_{t=1}^T X^{p-t}P_W^{2t+1}
\subset E^{q-4}
$$

form a fixed projective source family disjoint from $H_0W$. Therefore absence of a kernel source in this canonical family promotes to a nonempty full-$(H,\eta)$ open by proper incidence. For general $H$, this promotion concerns these fixed canonical representatives and their translates by the current $HW$. It does not identify the discarded $H_0W$ terms with current boundaries.

## Power length of an actual radical class

Now retain the fixed power $H_0=X^p$. Work also on the ordinary coefficient-injection open for $\eta:E^{q-4}\to E^{2q-4}$. Let

$$
d=H_0^{-1}(\eta c),\qquad\eta d=0,
\qquad c\notin H_0W,
\tag{12}
$$

so $[d]$ is a nonzero extra output class in $\mathsf H_\eta^{q+1}$. Its first equation makes $X^p[d]=0$.

**Cyclic-growth consequence.** Every such class satisfies

$$
\boxed{
X^a[d]\ne0\quad\text{for every }0\le a\le\left\lfloor\frac{2p}{5}\right\rfloor.
}
\tag{13}
$$

Indeed, if $X^a d=\eta b$ with $1\le a\le T$, then $b\in E^{2a+1}$. Multiplying this actual boundary relation by $X^{p-a}$ gives

$$
\eta c=X^pd=\eta X^{p-a}b.
$$

The coefficient injection in degree $q-4$ implies

$$
c=X^{p-a}b\in X^{p-T}E^{2T+1}.
\tag{14}
$$

Equation (6) now forces $c\in H_0W$, contrary to (12). This proves (13). Only the implication from a boundary relation to (14) was used; the reverse implication can have a primitive correction and is not asserted.

Equivalently, if

$$
\ell_X([d])=\min\{a\ge1:X^a[d]=0\},
$$

then every nonzero actual radical class obeys

$$
\boxed{\left\lfloor\frac{2p}{5}\right\rfloor+1\le\ell_X([d])\le p.}
\tag{15}
$$

The degree-zero-through-$T$ part of the cyclic $\mathbb C[X]$-module generated by $[d]$ therefore has dimension $T+1$, with its classes in different exterior degrees. The assertion is representative-independent. It concerns powers of the fixed symplectic form, and does not assert injection for all exterior multipliers of these larger degrees.

## Scope

The source theorem removes a global exponential-dimensional height family without a source factor premise, for every odd $q\ge11$. Its actual cohomological consequence forces proportional power length in any remaining radical at the fixed $H=X^p$.

The companion [middle cohomology injection theorem](cohomology-middle-injection.md) gives the stronger power-depth bound $\lfloor p/2\rfloor$ on the entire cohomology space for $p\ge2$, and therefore subsumes the cyclic consequence (13). The global critical-source exclusion (4)--(6) is a distinct assertion: membership of $c$ in the source height family need not make $X^T[d]$ a boundary, because the reverse of the implication used in (14) has a primitive correction.

The canonical source-family exclusion has a full-middle-form promotion, but the cyclic assertion uses the identity $H=X^p$ and is not promoted to an unrelated $H$. Longer strings and higher-height sources remain possible. No full radical bound or R-charge concentration conclusion follows.
