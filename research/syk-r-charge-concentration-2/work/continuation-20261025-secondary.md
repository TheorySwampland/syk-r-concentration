# Secondary descent and shifted transfer

Date: 2026-10-25. Author: Lacia.

Status: new uniform analytical results, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This batch excludes all three-plane square-ideal secondary outputs for odd $q\ge21$, obtains a second-variation constraint and a descent through lower odd degree, and proves almost Lefschetz injections on two further dimension families. It also gives a conditional all-dimensional extension theorem and identifies actual syzygy obstructions on the column side. No new full RC range is claimed.

The subsequent [gauge continuation](continuation-20261025-gauge.md) extends the carrier exclusion to every degree-five gauge shift for odd $q\ge43$, excludes source-product outputs already for odd $q\ge9$, and proves that unrestricted lower-degree Fano maximality and pointwise Jacobian lower bounds cannot close the argument. It also strengthens primitive constraints on the column and middle-radical problems.

The [unit entry](../ENTRY.md) was reread in full. The preceding [chain continuation](continuation-20261025-chain.md), committed at `950b970`, supplies the starting state. No finite exterior instance, enumeration, or numerical rank certificate is used. Elementary polynomial and binomial comparisons establish the uniform inequalities below.

## Three-plane output

Let $q\ge21$ be odd, let $\dim W=3q-3$, and take actual $(H,\eta)\in\Lambda^{q-5}W\times\Lambda^qW$, with

$$
H:\Lambda^{q+1}W\xrightarrow{\sim}\Lambda^{2q-4}W,
\qquad T=H^{-1}\eta.
$$

The [three-plane theorem](three-plane-secondary-output-exclusion.md) proves that one nonempty joint open satisfies

$$
\boxed{\qquad T^{-1}((S)^2)=0
\quad\text{for every three-plane }S\subset W.\qquad}
$$

It first uses the symplectic-power witness $H=X^{(q-5)/2}$. The nonisotropic carrier row has Gram slope below $7/96$. For isotropic carriers the quotient multiplication by $H$ has a genuine primitive kernel; two further rows, of slopes below $43/96$ and $35/96$, and the retained top carrier equation detect it. The explicit slice-rank margins absorb every moving carrier. Proper incidence over the Grassmannian and projective source then promotes the witness to full $H$-variation.

The conclusion does not require $\eta Tc=0$. In particular, every representative $d+\eta v$ of a nonzero extra secondary class avoids all these square-ideal carriers. Forms in $(S)^2$ have square zero but need not have a linear factor, so this extends the earlier line-factor exclusion.

## Second variation and descent

Write $K=\eta H^{-1}\eta$ and let $h$ be its generic corank in the full actual family. For $c\in\ker K$, put $d=Tc$. The known first variation gives

$$
Hd=\eta c,\qquad \eta d=cd=d^2=0.
$$

The [second-variation theorem](secondary-kernel-second-variation.md) linearizes the entire family as an actual symmetric pencil on $\Lambda^{q-4}W\oplus\Lambda^{q+1}W$. Its Schur complement vanishes identically on the maximum-rank open. For each fixed radical pair, the coefficient-direction image is totally isotropic in the nondegenerate quotient. Consequently

$$
\Sigma_{c,d}(\theta,\Phi)=(\theta d,\theta c-\Phi d)
$$

has an actual coefficient kernel of dimension at least

$$
\boxed{\qquad
\left\lceil\frac{25(3q-2)}{8(4q^2-1)}
\binom{3q-3}{q}+\frac h2\right\rceil.
\qquad}
$$

This is also a low-rank condition on the Jacobian of $(c,d)\mapsto(-cd,d^2/2)$. The note retains the alternating mixed-direction tensor and all-order Schur identities. Product vanishing alone does not imply this rank bound.

The [degree-descent note](secondary-degree-descent.md) rewrites the coefficient kernel using multiplication by the actual lower-degree odd form $c$. Define

$$
J_d:\Lambda^{q-5}W\longrightarrow H_c^{2q-4},
\qquad \Phi\longmapsto[\Phi d].
$$

For $\Phi\in\ker J_d$, choose $\theta$ with $\theta c=\Phi d$ and set

$$
\mathcal S_d(\Phi)=[d\theta]
\in\Lambda^{2q+1}W/(d\operatorname{Ann}(c)^q).
$$

There is an exact sequence

$$
0\longrightarrow\operatorname{Ann}(c)^q\cap\operatorname{Ann}(d)^q
\longrightarrow\ker\Sigma_{c,d}
\longrightarrow\ker\mathcal S_d\longrightarrow0.
$$

If $H_c^q=0$, the left term is $c\Lambda^4W$, and the target ambiguity disappears. The second-variation bound then forces a large kernel for $J_d$, asymptotically a proportion at least $75/q$ of its coefficient domain, up to the stated lower-order allowance. In the entire odd interval $7\le q\le83$, a uniform binomial comparison is stronger: every nonzero generic radical source must satisfy $H_c^q\ne0$.

Here $c$ has degree $r=q-4$ on $3r+9$ variables, and degree $q=r+4$ is just below its RC window. Thus the whole source radical, including every translate by $HW$, lies in this lower-degree exceptional locus. Generic RC for $c$ would not by itself exclude a coefficient-dependent linear space inside that locus. Its possible linear spaces containing $HW$ are a concrete next target.

The same exact descent holds for every odd $3\le r\le q$ in dimension $N=2q+r+1$, with $H\in\Lambda^{r-1}W$ and $c\in\Lambda^rW$. The coefficient-nullity margin is

$$
\frac{q+1-r}{2(q+1)}
\left[\binom Nq-\binom Nr\right].
$$

It is positive for $r<q$ and zero at $r=q$. At that endpoint the raw source also has the incoming forced line $\mathbb C\eta$; this is explicitly retained.

## Square-zero limitation

The [extension obstruction](square-zero-extension-obstruction.md) proves that for every actual $\eta$, without genericity, there is

$$
\eta W\subset D\subset\operatorname{Ann}(\eta)^{q+1},
\qquad \dim D=\dim(\eta W)+40,
\qquad DD=0,
$$

such that every nonboundary representative has no linear factor. For odd $q\ge7$, the same $D$ can avoid every three-plane ideal square outside its boundary space. The proof successively imposes linear product conditions and the quadratic square-zero equations, while avoiding the full moving factor cone by dimension.

Thus neither square-zero maximality nor the completed factor exclusions can force the secondary radical to be minimal. The construction supplies no common $H$, matching sources, or mixed source-output identities. The actual equation $Hd=\eta c$ and the new second-variation rank constraint remain indispensable.

## Principal column

The [column Koszul note](column-koszul-compatibility-obstruction.md) retains the equations

$$
\gamma a=0,\qquad \delta a=\gamma b,
\qquad \delta=\sum_i F_i\,e_i\wedge-,
\qquad F_i=\Omega_i^{(q-3)/2}.
$$

For ten powers, the necessary compatibility $\gamma\delta b=0$ leaves at least $3\binom{3q-2}{q-2}$ independent nonboundary classes $[\delta b]$ for odd $q\ge9$, even for an arbitrary coefficient $\gamma$. Separately, for any ten even degree-$(q-3)$ multipliers and odd $q\ge7$, the upper Koszul integrability defect has dimension at least $4\binom{3q-2}{q}$. Thus the whole compatibility or integrability defect cannot be absorbed as the polynomial-sized error furnished by the two-quadric theorem.

A genuine principal class must lie in the kernel of the actual map $b\mapsto[\gamma b]$ into this large integrability space, and still satisfy $\gamma a=0$. Its successive primitive degrees are $q+1-3j$. The corresponding higher obstructions are not removed by the lower cohomology gap. These statements constrain a proof strategy; they do not construct a principal counterexample.

The [primitive-presentation note](20261025-multiplier-primitive-presentation.md) supplies a different actual bridge. For a nonzero class $b$ on a balanced odd base, let $J_{q-3}$ be the space of multipliers taking $b$ to a boundary. Their unique primitives respect every linear relation by the lower gap. If the ideal generated by $J_{q-3}$ is linearly presented, those primitives extend to one exterior-module map and hence to multiplication by a single linear form. After changing the representative of $b$, the whole annihilator becomes literal, giving the ambient binomial rank bound. A smaller actual rank therefore forces a nonlinear first syzygy with a nonzero primitive obstruction. The note also separates this actual condition from weaker abstract level-module and first-shadow data.

More precisely, the representative-independent map $\Theta_b$ from the relation module to $\operatorname{Ann}(\gamma)$ vanishes exactly when that alignment is possible. Its first nonzero value may already lie in the boundary line $\mathbb C\gamma$, so passing prematurely to cohomology would lose it. For arbitrary degree-$t$ generator spaces, codimension at most $t$ forces linear presentation, while an explicit codimension-$2t$ family has a nonlinear first syzygy. The sufficient threshold is below the already known actual rank minimum; the obstruction shows that codimension alone cannot supply an exponential improvement.

## Shifted and global transfer

The [shifted symplectic theorem](shifted-symplectic-transfer-20261025.md) proves, for $a=1,2$, $m=3q+2a-1$, and $n=m/2$, that generic full coefficients satisfy

$$
L^{n-1-p}:H_\beta^p\hookrightarrow H_\beta^{m-2-p},
\qquad q+a\le p\le n-2,
$$

for every fixed independent symplectic form. One coefficient open works for every symplectic form when $a=1,q\ge7$, or $a=2,q\ge11$. The proof gives the stronger ambient boundary-alignment implication and uses source degrees still below $q$, so no incoming quotient boundary is discarded.

On the accepted even seed $m=3q+1$, every Lefschetz string therefore has center $n-1,n$, or $n+1$. The only bottom strings contributing to the remaining middle-map kernel are $[q+1,2q-2]$. Its raw secondary model must be quotiented by both $L^{(q-1)/2}V$ and $\mathbb C\beta$.

The [small-defect extension theorem](global-symplectic-small-defect-20261025.md) gives a positive implication in arbitrary even dimension. If $\gcd(N,q)>1$ and an old RC witness admits one actual degree-$(q-1)$ multiplier of cohomological corank at most two, then generic RC holds at $N+2$. The common radical of all such multipliers has dimension divisible by a known integer at least three, so it vanishes. A second actual symplectic power reduces the common kernel to at most a line, and the genuine affine secondary coefficient removes that line.

The small-corank witness remains unproved. The arithmetic hypothesis fails at $N=3q+1$, and the criterion supplies no new unconditional RC range.

## Next target

For the secondary problem, the useful new object is the actual coefficient-syzygy space, or its exact descent through $H_c$; square-zero geometry alone is insufficient. For the column problem, actual nonlinear primitive obstructions or the image in the upper Koszul defect must be controlled. The shifted symplectic maps strengthen available seeds, while a genuine middle small-corank or two-multiplier theorem is still needed for propagation. These remain parts of the full all-$q$, all-$N$ RC objective.
