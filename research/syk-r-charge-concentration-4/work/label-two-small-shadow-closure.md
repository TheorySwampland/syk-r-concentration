# Complete second label two closure at rank three and shadow seven

Date: 2026-11-01. Status: the uniform actual-net projection theorem below has a complete derivation, pending independent review. It closes every second-label-two projection of a raw source of coefficient rank at most three and quadratic shadow at most seven, including all depths and full multiplicities. It does not prove the full second-compound eta injection or RC.

The [entry](../ENTRY.md) was read in full. This note integrates the [complete body three-space classification](body-label-two-three-space.md), its two actual higher-depth restrictions, the [actual vanishing-square row](higher-label-actual-chain.md), the [same-net rank-two theorem](positive-label-rank-two.md), and the [raising-type theorem](spin-raising-type.md). No finite physical parameter enumeration is used.

## Positive depth theorem

Let $q=2h+1\ge9$, $n=2h$, and use the single actual alternating net

$$
\Omega_*=xF-yH-zE
\quad\text{on}\quad U=\operatorname{Sym}^n\mathbb C^2.
\tag{1}
$$

For every positive depth $s$, let $B_s=(M_{s,2})_s$ be the full critical body module. The literal compound map is

$$
K_{\Omega_*}:\Lambda^2U\otimes B_s
\longrightarrow\Lambda^2U^*\otimes(M_{s,2})_{s+2}.
$$

For a tensor $v$, let $t(v)$ be its coefficient-flattening rank and let $\sigma(v)$ be the dimension of the full quadratic shadow of its coefficient span.

**Theorem.** For every $s\ge1$,

$$
\boxed{
K_{\Omega_*}v=0,\qquad t(v)\le3,\qquad\sigma(v)\le7
\quad\Longrightarrow\quad v=0.
}
\tag{2}
$$

The projective locus defined by these three conditions is closed and Borel stable. If nonempty, it contains a highest tensor line. The rank-two theorem makes that tensor's coefficient rank exactly three. Its full body coefficient space is then one of the Borel fixed three-spaces classified in the body note.

At every $s\ge2$, that list consists only of $\mathcal C_s$ and $\mathcal W_s$. Their full actual injections are equations (22) and (23) of the body note. At $s=1$, $\mathcal W_1$ is excluded by the same argument. It remains to remove the complete depth-one pencil family, which is done next.

## The full depth one pencil family

The remaining coefficient space is

$$
\mathcal S_{[a:c]}=
\left\langle
\alpha=xe^2,\quad
\beta=8a\,ye^2+(6a+2c)xef,\quad
\theta=a\,ze^2+6a\,yef+c\,xf^2
\right\rangle,
\quad [a:c]\in\mathbb P^1.
\tag{3}
$$

It satisfies

$$
E_B\theta=\beta,\qquad
E_B\beta=2(7a+c)\alpha,\qquad z^2\theta=0.
\tag{4}
$$

At $[a:c]=[1:3]$, this is exactly the inherited $G_x$ space, whose entire same-net injection was already proved. At $[1:-7]$, its raising type is $2+1$, excluded by the raising-type theorem and its full second-label-two hook calculation. These conclusions concern the full three-space, not individual coefficients.

At every other parameter point, put

$$
\gamma=2(7a+c)\alpha.
$$

Then $E_B\beta=\gamma$, $E_B\theta=\beta$, $x\gamma=0$, and

$$
x\beta=a_{\rm body}\,y\gamma,
\qquad
a_{\rm body}=-\frac{2(a+c)}{7a+c}.
\tag{5}
$$

The first coefficient plane $\langle\gamma,\beta\rangle$ has shadow exactly six: the sole shadow-five parameter was $[1:3]$, already removed. Its six target vectors are

$$
y^2\gamma,\ yz\gamma,\ z^2\gamma,
\ y^2\beta,\ yz\beta,\ z^2\beta.
\tag{6}
$$

In particular $y^2\beta$ and $yz\gamma$ are independent.

The scalar $a_{\rm body}$ may be zero at $[1:-1]$. The following actual row remains valid there: it uses (6), not nonvanishing of $a_{\rm body}$.

## One actual row excludes every remaining parameter

Repeated raising of $z^2\theta=0$, using the full chain (4)–(5), gives

$$
xy\theta=-y^2\beta-\frac{a_{\rm body}+1}{2}yz\gamma.
\tag{7}
$$

Write a highest actual tensor as

$$
v=P\otimes\gamma+Q\otimes\beta+R\otimes\theta.
$$

The $y^2\beta$ target coefficient of its raw image is exactly

$$
HH Q+FH R.
\tag{8}
$$

A possible additional target direction at the weight of $\Delta\theta$ cannot alter this row, whose weight is two higher. Thus (8) is retained whether the three-space has shadow six or seven.

The highest-tensor equations give $\mathsf E R=0$ and $\mathsf E Q=-R$. A nonzero $R$ is an auxiliary highest vector $d^k$, where $d=t_2-t_1$, $k$ is odd, and $J=n-k\ge1$. The intervening even highest spin is absent, so

$$
Q=-\frac1{2J}F_{\rm tot}R=-\frac12\tau d^k,
\qquad \tau=t_1+t_2.
$$

The exact affine operator calculation in the actual-chain note yields

$$
\boxed{
HH Q+FH R=\frac{n(n+2)}2\tau d^k\ne0.
}
\tag{9}
$$

This contradicts the raw equation at every remaining point of (3), including $a_{\rm body}=0$. If $R=0$, the rank-two theorem already excludes the tensor. This completes the depth-one family and proves (2).

## Every depth and full multiplicity

For each positive depth, the closed projective bad-source incidence defined by $Kv=0$, $t(v)\le3$, and $\sigma(v)\le7$ projects properly to the actual-net parameter space. Equation (2) supplies the same witness outside its bad image. Consequently every physical positive depth is removed on one common nonempty actual-net open.

The depth-zero adjacent primitive is a separate source module. Its complete generic actual-net injection is an accepted predecessor result: [spin-compound-adjacent-primitive.md](../../syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md), equation (16), valid for $h\ge2$. Intersect its nonempty open with the positive-depth open. The actual-net parameter space is irreducible, so this intersection is nonempty. The fixed spin net is not required to witness the separate depth-zero theorem.

Now project any full raw source to one second-label-two depth and apply any linear functional on its entire symplectic multiplicity space. The resulting actual tensor retains the same net, has coefficient rank at most three, and has quadratic shadow at most seven; these bounds cannot increase under a linear body projection. The single-module result makes each such projection zero. Taking all multiplicity functionals therefore removes the entire second-label-two part.

**Projection theorem.** For every odd $q\ge9$, one nonempty actual-net open satisfies

$$
\boxed{
K_\Omega v=0,\qquad t(v)\le3,\qquad\sigma(v)\le7
\quad\Longrightarrow\quad\operatorname{pr}_{b=2}v=0.
}
\tag{10}
$$

Every depth, full multiplicity space, and possible coefficient-rank drop is included. This is a literal raw-source projection theorem. Full eta need not preserve this body projection, so the inherited primitive reduction, incoming image, eta boundaries, spectator contribution and higher corrected differential remain necessary for an RC application.
