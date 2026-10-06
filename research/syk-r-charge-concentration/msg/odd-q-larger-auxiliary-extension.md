# Stable auxiliary maps extend uniformly to higher odd order

Date: 2026-10-06. Author: `/root/upstream_map`. Status: complete analytic theorem, frozen for fresh whole-source review. The parent proposed reusing the established larger auxiliary constructions uniformly. The author derived the stability lift and finite simultaneous-choice argument; contributor `/root/upstream_map/linear_auxiliary_scope` independently checked the lift, every remaining block, and the exact source/review bindings. Neither is a fresh reviewer. No rank calculation, new numerical probe, certificate replay, immutable input edit, or modification of an earlier frozen source was made.

## Statement

For each $s=2k\in\{12,14,16\}$, there exists one fixed tuple of actual auxiliary forms on $X=\mathbb C^s$,

$$
A_{2j+3}\in\Lambda^{2j+3}X,
\qquad 0\le j\le k-2,
\tag{1}
$$

with the following property. For every odd $q=2h+3\ge7$ and every actual strong full-depth pair $(D,L)$ at order $q$, with old dimension $n=2m+q-2$, the actual form

$$
\boxed{F=D+\sum_{j=0}^{\min(h,k-2)}L^{h-j}A_{2j+3}}
\tag{2}
$$

has

$$
\boxed{\operatorname{supp}H_F
\subseteq[m+k-1,m+q+k-1].}
\tag{3}
$$

This is GCW in dimension $n+s$, and therefore gives the accepted RC conclusion there. The fixed tuple depends on $s$ but is independent of $q,m,D,L$. Explicitly, the support intervals for $s=12,14,16$ are respectively

$$
[m+5,m+q+5],\quad [m+6,m+q+6],\quad [m+7,m+q+7].
$$

The theorem is conditional on an actual strong full-depth pair. It does not produce such pairs in every dimension, prove strongness or depth of the output, or license iteration of (2). No new finite dimension is claimed without a separately available old pair.

## Required source degree

Use the reviewed exact support reduction for one quadratic. Index a primitive block by its deficit

$$
j=h+1-r,\qquad r=h+1-j,\qquad 0\le j\le h.
$$

Its lowest surviving coefficient degree is

$$
v_j=2j+3,
$$

and its maximal excluded total source degree is

$$
a_j=k-2-j.
\tag{4}
$$

The required condition is injectivity in degree $a_j$ whenever $a_j\ge0$. Lower-degree injection follows by right-wedging a hypothetical nonzero kernel to that degree. A suitable monomial exists since every resulting exterior degree is at most $k-2\le6<s$. Distinct powers of $t$ remain independent. Every tested degree is strictly below $q\ge7$, so no incoming model differential occurs.

The literal source is

$$
\bigoplus_{i=0}^{r-1}t^i\Lambda^{a_j-2i}X,
\qquad |t|=2.
\tag{5}
$$

If $a_j<0$, there is no source and no lower condition. Thus only $0\le j\le\min(h,k-2)$ matters. The common coefficient space is the irreducible affine space

$$
\mathcal P_s=\bigoplus_{j=0}^{k-2}\Lambda^{2j+3}X.
\tag{6}
$$

Every maximal injection is a polynomial rank-open condition in (6), with the actual shared exterior coefficients.

## Exact lift of a source-stable block

Take the accepted nonic model at the same auxiliary dimension. Its parameter is $h_0=3$; the block of deficit $j$ has length $r_0=4-j$, with the same source degree $a_j$ as in (4). Suppose

$$
r_0>\left\lfloor\frac{a_j}{2}\right\rfloor.
\tag{7}
$$

Then its source already contains every nonzero $t$-component of total degree $a_j$. For a larger $h\ge3$, put $d=h-3$ and $r=r_0+d$. Specialize all auxiliary coefficients of degree greater than nine to zero. The new differential is exactly

$$
\delta_h=t^d\delta_3,
\qquad
\delta_3=A_9+tA_7+t^2A_5+t^3A_3.
\tag{8}
$$

The source spaces in (5) are identical by (7). Multiplication by $t^d$ embeds every old target component into $R_r\otimes\Lambda X$, since an old power $i<r_0$ becomes $i+d<r$. Hence the new degree-$a_j$ map at this actual specialization is precisely the old map followed by an injective target inclusion. The accepted old injection gives an actual new witness.

This proves nonemptiness of the new rank open. It does not assert that arbitrary new higher-degree coefficients leave the old rows unchanged. Those coefficients are zero only for this separate witness; afterward the rank-open condition is imposed in the full space (6).

The accepted nonic sources provide the required source-stable blocks as follows:

| $s$ | Stable deficits $j$ | Old lengths $r_0$ | Maximal source degrees $a_j$ |
| --- | --- | --- | --- |
| $12$ | $0,1,2,3$ | $4,3,2,1$ | $4,3,2,1$ |
| $14$ | $0,1,2$ | $4,3,2$ | $5,4,3$ |
| $16$ | $0,1$ | $4,3$ | $6,5$ |

Each entry satisfies (7). In particular the scalar $t^2$ input at $(s,r_0,a)=(12,4,4)$, the scalar at $(14,3,4)$, and the scalar $t^3$ input at $(16,4,6)$ are already present in the bound accepted maps. No new source component is silently discarded.

The sixteen-variable input uses the already accepted exact rank-558 cubic-septic product through the completed nonic block proof. No new finite rank premise is introduced here, and that certificate is not replayed.

## The remaining block has a bounded lower-form witness

For every remaining nonnegative $a_j$, use the reviewed bounded primitive-block theorem with

$$
v=v_j=2j+3,\qquad a=a_j=k-2-j.
$$

It applies because

$$
s=v+2a+1,
\qquad a<v,
\qquad k\le v+2.
\tag{9}
$$

The complete remaining list is:

| $s$ | Deficit $j$ | $(v,a)$ |
| --- | --- | --- |
| $12$ | $4$ | $(11,0)$ |
| $14$ | $3,4,5$ | $(9,2),(11,1),(13,0)$ |
| $16$ | $2,3,4,5,6$ | $(7,4),(9,3),(11,2),(13,1),(15,0)$ |

Only deficits $j\le h$ exist at a given order. For each existing block of actual length $r=h+1-j$, the theorem supplies an actual $C_v$ and a fixed symplectic quadratic $\lambda$ on $X$ for which

$$
\delta_r=C_v(\lambda+t)^{r-1}
\tag{10}
$$

is injective through degree $a$. Its total differential degree is $v+2r-2=q$. Expansion gives precisely allowed auxiliary coefficient degrees $v,v+2,\ldots,q$. Terms of exterior degree greater than $s$ vanish, so the witness lies in (6).

The bounded theorem applies to the actual length, including a length shorter than the eventual source-stable length. For example, at $q=11,s=16,j=4$, the length is one and only $\Lambda^2X$ occurs; the theorem correctly gives the eleven-form injection rather than adding a nonexistent scalar component.

For reference, its proof chooses one lower form for which all relevant products $C_v\lambda^{2i}$ are injective on $\Lambda^{a-2i}X$. Their short-range cutoffs are all the equality in (9), and symplectic surjectivity pulls their opens back to one coefficient space. Nonzero scalar pivots of a binomial Hankel matrix then eliminate the block without dividing by $\lambda$. The complete proof and its corrected fresh review are bound below.

Together, the stable-block table and remaining-block table cover every deficit. Thus for every $h\ge3$ all required block opens are nonempty in (6).

## The septic case and one tuple for all orders

At $h=2$, the separately accepted septic auxiliary sources supply all three required maps directly at $s=12,14,16$. Their degree lists are respectively $(2,3,4)$, $(3,4,5)$, and $(4,5,6)$ at lengths $(1,2,3)$. Their proofs establish nonempty opens in the actual cubic-quintic-septic tuple space, independently of a particular old seed's multiplicities. Pulling these opens back to (6) therefore gives all required conditions at $q=7$. No unproved specialization of a nonic open is used for this case.

It remains to justify that one tuple works for all orders. Put $H=k-2$. For each of the finitely many $h=2,3,\ldots,H$, the preceding arguments give a nonempty intersection of the finitely many block opens in (6). Intersect these finitely many nonempty opens and choose one tuple.

For $h\ge H$, every required deficit $0\le j\le k-2$ is already present at $h=H$. At that value its length is

$$
r_H=H+1-j=k-1-j=a_j+1,
$$

so its source contains every component of (5). There are no auxiliary forms of degree above $2k-1$ in the tuple. Consequently

$$
\delta_h=t^{h-H}\delta_H,
$$

and the same target-inclusion argument as in (8) carries every injection at $H$ to every $h\ge H$. This proves the fixed-tuple assertion by a finite open intersection. It does not use an infinite intersection over $q$.

For this tuple, the exact model gives all required lower vanishings. Actual exterior duality gives the upper vanishings, producing (3). Semicontinuity in the full $q$-form coefficient space gives generic GCW, and the accepted index implication gives RC at each parameter where the old pair exists.

## Frozen dependency and scope

The uniform foundation is `msg/odd-q-quadratic-model-reduction.md`, SHA-256 `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef`, with complete review SHA-256 `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0`. The bounded witness is `msg/bounded-primitive-block-injection.md`, SHA-256 `34a1901f58435e17dec06c052c5ab2f9ac1d789686c83ae33232bf1c68831226`, with complete review SHA-256 `7f66e977fd2683a1a4b4af768a811987a9862e3dc9d6bcab9f2a1547c2e9ece2`.

The imported conclusions from the following accepted source/review pairs are their literal auxiliary-map injection opens. Their old physical seed dimensions are not assumptions of the new abstract lift.

| Main source in `msg/` | Main SHA-256 | Complete review SHA-256 |
| --- | --- | --- |
| `nonic-auxiliary-twelve.md` | `01a60cfe5c254e27b66028edb3a353e825dbd5db00573ae7ca91dba05bb0a6ef` | `9c4717c9add59026eb545d7507a8c79af69576783346d8075c1a9582e144d2f8` |
| `nonic-auxiliary-fourteen.md` | `c9d5e87d1d17d791f63a976f98045163b917abe4f4da2b1d27ce65d3d4d48c09` | `14348d5939971f89713715beea7bd3becf6bbfa6bd006569d746b82c7f298696` |
| `nonic-auxiliary-sixteen-progress.md` | `eb84d30838df1223a8ec1e510d28169315fc2e2f6fc697309c3f49a7ef5cd12e` | `35c47d6dc31552b78b4d0486d29cd8fa618869585b9e9f5a834fd6516cc6964a` |
| `septic-larger-auxiliary-extension.md` | `fa8207fb2507bb7454248130e443086ab2e60c1e2750bf3e26e60eddfdb51f1b` | `474641905f31d0b459996a33fd0428faaa4086be392073c2a8bd0b9409e23f5a` |
| `septic-sixteen-auxiliary-extension.md` | `ca1bbe51ca81d774ea70cb90ef31e9e3e02f7be71071c1fc3938ae079018946d` | `210066019cbf1291e773481982a39825b4da444e4bfbf1e7079f9f7d58e00351` |

Review filenames agree with the source stems followed by `-review.md`, except that the sixteen-variable nonic review omits `-progress`. All complete direct source and review texts were read; the transitive certificate behind the sixteen-variable product remains an accepted imported premise. Fresh uninvolved whole-source review is required before promoting this uniform theorem.

The result upgrades finitely established auxiliary maps to a theorem uniform in all $q\ge7$. It does not increase the largest proved auxiliary count beyond sixteen, remove the need for strong full-depth seeds, settle the omitted quintic specialization, or prove universal concentration.
