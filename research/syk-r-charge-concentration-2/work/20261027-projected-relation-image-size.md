# Size of the actual projected relation image

Date: 2026-10-27. Author: Lacia. Status: an exact quotient formula and a quantitative obstruction to an ambient-rank argument, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

The projected relation image that compensates coefficient motion is necessarily large in the current small-rank interval. Its codimension has an exact exterior-product interpretation. In particular, its dimension already exceeds the whole coefficient space, so an upper bound on its ambient size cannot transfer the stationary exponential codimension bound to the moving incidence. The specific curvature map and restrictions on admissible kernel motion remain essential.

## Exact quotient

Use the notation of the [compatible tangent theorem](20261027-compatible-curvature-and-moving-column-tangent.md). Thus $q\ge5$ is odd, $n=3q-2$, $t=q-3$, $p=2q-3$, $\gamma$ is balanced, and $0\ne b\in H_\gamma^{q+1}$ has multiplier kernel $J\subset E_t$ of codimension $r$.

Put

$$
A=\operatorname{Ann}(\gamma)^q,
\qquad C=A\cap\operatorname{Ann}(b)^q,
\qquad\widehat B=bA=J^\perp.
$$

The literal product map identifies $A/C$ with $\widehat B$, of dimension $r$. Let

$$
\mathcal W=\ker[J\otimes A\xrightarrow{\ m\ }E_p],
\qquad
\nu_b:\mathcal W\longrightarrow J\otimes\widehat B
$$

be the restriction of $\mathrm{id}_J\otimes b$. This is the same space $\mathcal W=\ker(\gamma:K_{2q-3}\to K_{3q-3})$ and the same map as in that theorem, with tensor factors reordered.

There is an exact sequence

$$
\boxed{
\mathcal W\xrightarrow{\ \nu_b\ }J\otimes\widehat B
\longrightarrow JA/JC\longrightarrow0.
}
\tag{1}
$$

Indeed, quotient $J\otimes A$ by $J\otimes C$. Its further quotient by the image of the multiplication kernel is exactly the product quotient $JA/JC$. Consequently,

$$
\boxed{
\operatorname{rank}\nu_b
=r\dim J-\dim(JA/JC).
}
\tag{2}
$$

This uses the actual coefficient-cycle space and the actual literal annihilator of $b$. Neither factor is replaced by an abstract space of the same dimension.

## The boundary correction

Let

$$
\overline A=H_\gamma^q,
\qquad\overline C=\ker[b:\overline A\to\widehat B],
$$

and let products with $J$ now be taken in $H_\gamma$. Write

$$
V_J=\{v\in H_\gamma^{q+1}:Jv=0\},
\qquad
T_b=(J\overline C)^\perp\subset H_\gamma^{q+1}.
$$

The annihilator of $J\overline A$ is $V_J$. Thus Poincaré duality gives

$$
\dim(J\overline A/J\overline C)=\dim T_b-\dim V_J.
\tag{3}
$$

Passing from the literal quotient in (1) to this cohomological quotient is surjective. Its kernel is

$$
\frac{JA\cap\gamma E_t}{JC\cap\gamma E_t}.
$$

Since $\gamma\in C$, the denominator contains $\gamma J$. Balancedness makes $\gamma:E_t\to E_p$ injective, so the kernel has dimension at most $r$. Hence for some $0\le\varepsilon_b\le r$,

$$
\boxed{
\dim(JA/JC)
=\dim T_b-\dim V_J+\varepsilon_b.
}
\tag{4}
$$

This identifies exactly how the cokernel of the literal projected relation map differs from the actual fixed-coefficient kernel-motion dimension. Dropping the principal boundary part would lose the term $\varepsilon_b$.

## A quantitative lower bound

Set

$$
m=\binom{3q-2}{q-3},
\qquad d=\dim E_q=\binom{3q-2}{q}.
$$

From (2),

$$
\boxed{
\operatorname{rank}\nu_b
\ge r(m-r)-\binom{3q-2}{q+1}.
}
\tag{5}
$$

A slightly sharper bound retains the principal boundary. If $\beta=\dim H_\gamma^{q+1}$, then $JA\subset\operatorname{Ann}(\gamma)^p$ and $JC\supset\gamma J$, giving

$$
\dim(JA/JC)\le\beta+r.
\tag{6}
$$

Here $\operatorname{Ann}(\gamma)^p$ has dimension $\binom{n}{q+1}-n$, while $\dim\gamma J=m-r$.

Suppose now that an actual class lies in the current interval

$$
q(q-3)+1\le r\le q^2-9,
\qquad q\ge9\text{ odd}.
\tag{7}
$$

Then

$$
\boxed{\operatorname{rank}\nu_b>\dim E_q.}
\tag{8}
$$

Here is a uniform elementary estimate. Since $4\le t\le n/2$,

$$
m\ge\binom{3q-2}{4}>q^4>r^2.
$$

For the strict middle inequality, each of the four numerator factors is at least $3q-5\ge22q/9$, and $(22/9)^4>24$. The exact ratios are

$$
\frac{d}{m}
=\frac{(2q+1)(2q)(2q-1)}{(q-2)(q-1)q}<12,
$$

and

$$
\frac{\binom{3q-2}{q+1}}m
=\frac{(2q+1)(2q)(2q-1)(2q-2)}{(q-2)(q-1)q(q+1)}<20
$$

for $q\ge9$. For example, the first ratio is bounded by $2(19/7)(17/8)<12$, and the second by $4(17/8)(16/7)<20$. Therefore (5) gives

$$
\operatorname{rank}\nu_b>(r-21)m>12m>d,
$$

where the second inequality follows from the lower bound on $r$ in (7). These are symbolic cutoff estimates, not finite exterior instances.

More generally, as $q\to\infty$ with $r$ in (7), equations (2) and (5) imply

$$
\operatorname{rank}\nu_b\sim rm,
\qquad\dim E_q\sim8m.
\tag{9}
$$

Thus the projected relation image has the larger exterior scale $m=\binom{3q-2}{q-3}$, even though the direct corrections on a chosen set of low-degree relation generators have a polynomial parameter bound.

## What remains to control

At a coefficient-dominating actual stratum, the compatible curvature $\Theta|_{\mathcal W}$ factors through $\nu_b(\mathcal W)$. Equations (5)--(9) show that the ambient size of this image does not obstruct compensation of all coefficient directions. In particular, a polynomial upper bound for $\operatorname{rank}\nu_b$ is impossible under the conditional actual range (7).

This does not assert that every ambient kernel direction is allowed by the actual incidence or its ideal stratum. Nor does a large image prove that the particular curvature factor can be compensated. A useful continuation must constrain that factor, its restriction to admissible kernel motion, or the small cokernel in (4). The exact tangent equation and the at-most-$r$ cycle correction remain in force. No projected $9\rho$ estimate or new RC range follows from the size calculation alone.

The companion [full-annihilator calculation](20261027-full-annihilator-and-raw-curvature.md) identifies all primitive curvature generators with the actual raw quadratic generator dual $V_b\cong(\mathcal P_b)_2^*$ and proves that this space has a nonzero cohomological component. It does not show that this component survives on $\ker\nu_b$. That survival, rather than a small ambient image for $\nu_b$, remains the relevant propagation question.
