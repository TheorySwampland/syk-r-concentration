# Curvature span from the factor fiber

Date: 2026-10-27. Author: Lacia research team. Status: a quantitative lower bound for the cohomological full-curvature image from the actual factor incidence, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The full degree-$q$ curvature has a larger cohomological image than a single nonzero class. Its dimension is bounded below by the generic rank of the actual raw factor module plus the number of coefficient-vector directions that cannot fit into one cohomological linear annihilator. The argument uses the fibers of one actual rational map and keeps the principal factor family throughout.

## Actual factor space

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $t=q-3$, and let $\gamma\in E_q=\Lambda^qR$ be balanced. Write

$$
H=H_\gamma,\qquad
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1},
\qquad
\kappa_x(z)=x\Gamma^{-1}(xz).
\tag{1}
$$

Fix $0\ne[b]\in H^{q+1}$ and an actual cycle representative $b$. Define

$$
Z_b=\frac{bE_t+\gamma E_{q-2}}{\gamma E_{q-2}}
\subseteq E_{2q-2}/\gamma E_{q-2},
\qquad \dim Z_b=r=\rho(b).
\tag{2}
$$

The map $\kappa_x$ kills $\gamma E_{q-2}$, so it is defined on (2). The [full-annihilator curvature identity](20261027-full-annihilator-and-raw-curvature.md) gives

$$
V_b=\operatorname{span}\{\kappa_x(z):x\in R,\ z\in Z_b\}
\cong(\mathcal P_b)_2^*,
\qquad \mathcal P_b=b\mathscr K_\gamma.
\tag{3}
$$

Here $V_b\subseteq\operatorname{Ann}(\gamma)^q$ consists of literal cycles. Put

$$
\overline V_b=\operatorname{im}(V_b\longrightarrow H^q),
\qquad k=\dim\overline V_b,
\qquad e=\operatorname{rank}_{S}\mathcal P_b,
\qquad S=\operatorname{Sym}(R^*).
\tag{4}
$$

For every nonzero $x$, projection to cohomology is injective on the space of cycles divisible by $x$: its only possible degree-$q$ boundary is a scalar multiple of $\gamma$, and $x\gamma\ne0$ by balanced injectivity in degree one.

The generic rank of the evaluation

$$
Z_b\longrightarrow H^q,
\qquad z\longmapsto[\kappa_x(z)]
\tag{5}
$$

is exactly $e$. Indeed, the actual transpose pairing identifies this rank with $b:K_x\to bH^q$, where $K_x$ is the factor kernel in $H^q$. The quadratic generators of $\mathscr K_\gamma$ evaluate onto $K_x$, so the latter rank is the generic fiber rank of $\mathcal P_b$. This is the fiberwise version of the [raw coefficient-span identity](actual-projection-coefficient-syzygy-burden-20261027.md#actual-coefficient-span). In particular, $e\ge1$.

## General annihilator bound

For a nonzero class $a\in H^q$, write

$$
\operatorname{Ann}_R(a)=\{x\in R:xa=0\text{ in }H^{q+1}\}.
$$

**Theorem.** Suppose every nonzero class in $\overline V_b$ has linear annihilator of dimension at most $d$. Then

$$
\boxed{\dim\overline V_b\ge n+e-d.}
\tag{6}
$$

Consider the rational map

$$
\Phi:\mathbb P(R)\times\mathbb P(Z_b)
\dashrightarrow\mathbb P(\overline V_b),
\qquad
([x],[z])\longmapsto[\kappa_x(z)].
\tag{7}
$$

It has bidegree $(2,1)$ before projectivizing its target. Restrict to the nonempty open set of $[x]$ where (5) has its generic rank $e$, and then to the locus where its value is nonzero. The resulting source has dimension $n+r-2$.

Fix a nonzero projective image class $[a]$. Every point of its fiber satisfies $xa=0$, because the literal value $\kappa_x(z)$ is divisible by $x$. Thus the possible $[x]$ lie in

$$
\mathbb P(\operatorname{Ann}_R(a)),
$$

of dimension at most $d-1$. For a fixed such $x$, the inverse image of a projective value under the rank-$e$ linear map (5) has dimension $r-e$, when nonempty. Hence every fiber of the restricted map (7) has dimension at most

$$
(d-1)+(r-e).
$$

The image consequently has dimension at least

$$
(n+r-2)-(d-1+r-e)=n+e-d-1.
$$

Since it lies in $\mathbb P(\overline V_b)$, inequality (6) follows.

This argument neither treats $V_b$ as an arbitrary subspace of cycles nor replaces the actual evaluation rank by $r$. It uses $e=\operatorname{rank}_S\mathcal P_b$, which can be smaller than $r$.

## Unconditional balanced specialization

Balancedness alone gives

$$
\dim\operatorname{Ann}_R(a)\le q
\qquad(0\ne a\in H^q).
\tag{8}
$$

To see this, choose a cycle representative $u$ of $a$. If $0\ne x\in\operatorname{Ann}_R(a)$, then $xu=\gamma v_x$ for some $v_x\in R$. Multiplying by $x$ and using balanced injectivity on $E_2$ makes $xv_x=0$, hence $v_x$ is a scalar multiple of $x$. Thus $u$ can be changed by a scalar multiple of $\gamma$ to become literally divisible by $x$.

For two independent annihilator vectors $x,y$, the two scalar corrections agree: wedging both equations with the other vector gives their difference times $xy\gamma$, which is nonzero by the same degree-two injectivity. Therefore one representative of $a$ is annihilated literally by the whole space $\operatorname{Ann}_R(a)$. A nonzero $q$-form has at most $q$ independent linear factors, proving (8).

Equations (6) and (8) give

$$
\boxed{\dim\overline V_b\ge e+2q-2.}
\tag{9}
$$

If the coefficient lies on the established open with no nonzero decomposable degree-$q$ cycle, the same argument improves (8) to $d\le q-2$. Indeed a $q$-form with at least $q-1$ independent linear factors is decomposable. In that case

$$
\boxed{\dim\overline V_b\ge e+2q.}
\tag{10}
$$

## Scope

For every odd $q\ge7$, the [degree-$q$ two-factor theorem](20261027-degree-q-two-factor-bound.md) gives a nonempty coefficient open on which every nonzero class of $H_\gamma^q$ has linear annihilator dimension at most two. Applying (6) with $d=2$ yields the stronger generic conclusion

$$
\boxed{
\dim\overline V_b\ge n+e-2=3q+e-4
\qquad(0\ne[b]\in H_\gamma^{q+1}).
}
\tag{11}
$$

The coefficient open is uniform in $[b]$. Since $e\ge1$, the cohomological full-curvature image has dimension at least $3q-3$ there. The two-factor theorem proves that its annihilator bound is sharp; no assertion that equality is attained in (11) is needed here.

The theorem controls the cohomological image of the full-annihilator curvature. In particular,

$$
\dim(\mathcal P_b)_2
=\dim V_b
\ge e+n-d+\dim(V_b\cap\mathbb C\gamma).
\tag{12}
$$

It does not show that these classes survive in the curvature of $EJ$ or on the mixed relation kernel controlling simultaneous coefficient and kernel motion. The known polynomial gap between full and truncated curvature can still exceed the bounds above. The result supplies a quantitative image requirement for the actual raw factor module, not an exponential rank estimate or a new R-charge concentration range.
