# A regular endpoint kernel gives a successful physical cone

Date: 2026-10-06. Frozen candidate source for fresh review. The tensor lemma and its generic-coefficient corollary were derived by the current team's constant-rank investigation, with a separate derivation of the same finite-projection argument. The corollary and polynomial example received a focused independent check. The complete principal-cone application and openness statement below are assembled here for a new whole-source review. No generic higher-degree regular-kernel theorem or new RC range is claimed.

## Statement

Let $K,A,E$ be finite-dimensional complex vector spaces, with $t=\dim A\ge1$. Suppose that the bilinear map
\[
\mu:K\otimes A\longrightarrow E
\]
is **nonsingular**, meaning
\[
\mu(k,a)\ne0\qquad(k\ne0,\ a\ne0).
\]
Fix $0\ne c\in K$, and put
\[
W=\mu(c,A),\qquad H=K/\mathbb Cc.
\]
Then $\dim W=t$, and the formula
\[
f_\alpha(a)=\mu(k,a)\pmod W,
\qquad \alpha=k\pmod{\mathbb Cc},
\]
defines a bilinear map $H\otimes A\to E/W$ independently of the representative $k$.

For $0\le\rho<t$, the closed determinantal locus
\[
D_\rho=\{[\alpha]\in\mathbb P(H):\operatorname{rank}f_\alpha\le\rho\}
\]
satisfies
\[
\boxed{\dim D_\rho\le\rho-1.}
\]
For $\rho=0$, the assertion means $D_0=\varnothing$. No bound on $\dim K$ is needed for this statement.

If $h=\dim H\le t$, the exact rank-$\rho$ stratum satisfies $\dim\{\operatorname{rank}f_\alpha=\rho\}<\rho$ for every nonempty stratum, including $\rho=t$: the last case follows from $\dim\mathbb P(H)=h-1\le t-1$.

## Proof

Nonsingularity makes
\[
\Phi:\mathbb P(K)\times\mathbb P(A)\longrightarrow\mathbb P(E),
\qquad([k],[a])\longmapsto[\mu(k,a)]
\]
a morphism. This morphism is finite.

Here is an elementary verification of that point. Embed $\mathbb P(K)\times\mathbb P(A)$ as its Segre variety in $\mathbb P(K\otimes A)$, and regard $\mu$ as a linear map on $K\otimes A$. Its projective kernel is disjoint from the Segre variety. For a nonempty fiber above $[e]\in\mathbb P(E)$, consider the projective linear space
\[
L_e=\mathbb P\bigl(\mu^{-1}(\mathbb Ce)\bigr).
\]
The projective kernel $\mathbb P(\ker\mu)$ is a hyperplane in $L_e$, except for the harmless case $\ker\mu=0$, when $L_e$ is a point. The fiber is a closed projective subvariety of $L_e$ disjoint from this hyperplane. Every positive-dimensional projective variety meets every hyperplane, so the fiber is zero-dimensional. The relevant projective intersection inequality is [Stacks Project, Lemma 33.34.3](https://stacks.math.columbia.edu/tag/0B2N). Since $\Phi$ is projective with finite fibers, it is finite by [Stacks Project, Lemma 37.44.1](https://stacks.math.columbia.edu/tag/02LS).

Consequently the closed incidence
\[
X=\Phi^{-1}\bigl(\mathbb P(W)\bigr)
=\{([k],[a]):\mu(k,a)\in W\}
\]
has dimension at most $\dim\mathbb P(W)=t-1$. In fact its dimension equals $t-1$, since it contains $\{[c]\}\times\mathbb P(A)$.

Now suppose an irreducible component $Z\subset D_\rho$ has dimension $d$, where $\rho<t$. Projection away from $[c]$ gives
\[
p:\mathbb P(K)\setminus\{[c]\}\longrightarrow\mathbb P(H).
\]
Every fiber of $p$ is a projective line minus its vertex, hence an affine line. Thus $\widetilde Z=p^{-1}(Z)$ has dimension $d+1$. For each $[k]\in\widetilde Z$, the fiber of $X\to\mathbb P(K)$ is
\[
\mathbb P\ker\bigl(A\xrightarrow{\mu(k,-)}E/W\bigr),
\]
which is nonempty and has dimension at least $t-\rho-1$. Therefore
\[
t-1\ge\dim X
\ge\dim\bigl(X|_{\widetilde Z}\bigr)
\ge(d+1)+(t-\rho-1)=d+t-\rho.
\]
This gives $d\le\rho-1$, as claimed. The argument uses the dimensions of reduced underlying varieties; no smoothness, reducedness of a determinantal scheme, or constant-rank extension across a boundary is assumed.

## Stronger generic coefficient consequence

For a generic $a\in A$, the induced linear map
\[
\overline\mu_a:H\longrightarrow E/W,
\qquad k\pmod{\mathbb Cc}\longmapsto\mu(k,a)\pmod W
\]
is injective. This conclusion does **not** require $h\le t$.

Indeed, stratify $\mathbb P(H)$ by the ranks $\rho$ of $f_\alpha$. Over a stratum with $\rho<t$, the incidence
\[
I=\{([\alpha],[a])\in\mathbb P(H)\times\mathbb P(A):f_\alpha(a)=0\}
\]
has dimension at most
\[
(\rho-1)+(t-\rho-1)=t-2.
\]
The rank-$t$ stratum contributes no point to $I$. Hence $\dim I\le t-2$, and its projection is a proper closed subset of $\mathbb P(A)$, since both projective factors are proper. Outside that subset, $\overline\mu_a$ is injective.

Equivalently, for a generic $a\ne0$,
\[
\mu(K,a)\cap\mu(c,A)=\mathbb C\mu(c,a).
\]
This follows because $\mu(-,a)$ is injective and $\mu(c,a)\ne0$.

When $t=1$, every nonzero $f_\alpha$ has rank $1$ and the incidence is empty; the same conclusion holds. When $H=0$, all assertions are vacuous or immediate.

## Sharp example

Let $K=\mathbb C[x]_{\le h}$, $A=\mathbb C[x]_{<t}$, $E=\mathbb C[x]_{\le h+t-1}$, let $\mu$ be polynomial multiplication, and take $c=1$. The integral-domain property gives nonsingularity.

Represent a nonzero $\alpha\in H=K/\mathbb C$ by a polynomial of degree $d\ge1$. Since $W=A$, the kernel of $f_\alpha$ consists exactly of the polynomials $a$ for which $\deg(\alpha a)<t$. Thus
\[
\operatorname{rank}f_\alpha=\min(d,t).
\]
For $1\le\rho<\min(t,h+1)$,
\[
D_\rho=\mathbb P\langle x,x^2,\ldots,x^\rho\rangle,
\qquad\dim D_\rho=\rho-1.
\]
Thus the low-rank bound is sharp. If $h>t$, the rank-$t$ stratum has dimension $h-1\ge t$, so the hypothesis $h\le t$ really is necessary for the question's requested bound on that full-rank stratum. It is unnecessary for generic coefficient injectivity because a full-rank $f_\alpha$ has no nonzero coefficient in its kernel.

## Exact conditional principal theorem

At $n=3q$, the intended specialization is
\[
K=\operatorname{Ann}^q(B),\qquad c=B,\qquad
A=\Lambda^{q-1}V,\qquad E=\Lambda^{2q-1}V,
\qquad\mu(\alpha,a)=\alpha\wedge a.
\]
Here $q\ge3$ is odd and $B\ne0$. Suppose every nonzero $\alpha\in K$ has injective multiplication on $\Lambda^{q-1}V$. This is precisely nonsingularity of the displayed bilinear tensor. In particular, $B$ itself is injective in degree $q-1$.

That last fact implies $H_B^j=0$ for every $0\le j<q$. Indeed, if a nonzero $\gamma\in\Lambda^jV$ with $j<q-1$ were a $B$-cycle, multiplication by a suitable $(q-1-j)$-form would give a nonzero cycle in degree $q-1$. To see that such a multiplier exists, take a nonzero coefficient of $\gamma$ on a $j$-subset and choose a disjoint $(q-1-j)$-subset; the coefficient of their union in the product is nonzero. There are no incoming degree-$j$ boundaries when $j<q$.

Now $H=K/\mathbb CB$ is exactly $H_B^q$. For every $\alpha\in K$ and $a\in\Lambda^{q-1}V$, the product $a\alpha$ is a $B$-cycle. Its class in the vector-space quotient
\[
\Lambda^{2q-1}V/(B\Lambda^{q-1}V)
\]
vanishes exactly when its cohomology class in $H_B^{2q-1}$ vanishes. Thus the tensor corollary gives an actual coefficient $a\in\Lambda^{q-1}V$ such that
\[
a:H_B^q\longrightarrow H_B^{2q-1}
\]
is injective. The successful coefficients contain a nonempty Zariski-open subset of their full coefficient space.

Adjoin one new physical variable $z$, and set
\[
F=B+za\in\Lambda^q(V\oplus\mathbb Cz).
\]
The degree-$q$ cone sequence has the exact form
\[
0\longrightarrow
\operatorname{coker}\!\left(a:H_B^0\to H_B^{q-1}\right)
\longrightarrow H_F^q
\longrightarrow
\ker\!\left(a:H_B^q\to H_B^{2q-1}\right)
\longrightarrow0.
\]
The cokernel is zero by the lower gap, and the kernel is zero by the chosen coefficient. Hence $H_F^q=0$. The same cone sequence gives $H_F^j=0$ for every $j<q$, since all old groups below $q$ vanish. Exterior duality on dimension $3q+1$ gives $H_F^j=0$ for all $j\ge2q+1$. Therefore the actual physical form satisfies
\[
\operatorname{supp}H_F\subseteq[q+1,2q],
\]
exactly the closed GCW window at dimension $3q+1$.

Finite rank openness in the full space $\Lambda^q\mathbb C^{3q+1}$ turns this witness into generic GCW and therefore RC there. Adding arbitrary spectators preserves cohomological vanishing in every degree at most $q$, so it also proves generic $H^j=0$ for $j\le q$ in every larger dimension. It does not control all the higher degrees needed for universal RC.

No global maximal-rank hypothesis on $B$ was used in this conditional construction: complete regularity of its kernel is the stronger premise that supplies all required facts.

## The regular-kernel premise is open

For emphasis, the needed additional premise is
\[
\boxed{\text{Every nonzero }\alpha\in\operatorname{Ann}^q(B)
\text{ has injective }\alpha\wedge-:
\Lambda^{q-1}V\longrightarrow\Lambda^{2q-1}V.}
\]
This property is Zariski-open in the full affine coefficient space, without first restricting to any constant-rank stratum. Its complement is the projection of the closed incidence
\[
\left\{(B,[\alpha],[a]):
B\alpha=0,\quad \alpha a=0\right\}
\subseteq
\Lambda^qV\times\mathbb P(\Lambda^qV)\times
\mathbb P(\Lambda^{q-1}V).
\]
The two projective factors make projection to $B$ proper, hence closed. Consequently one regular-kernel witness would supply generic regularity and could be intersected with every independently known generic rank or lower-gap open.

The premise is strictly stronger than knowing that $B$ itself is injective in degree $q-1$, and stronger than generic injectivity among all $q$-forms: the complete projective kernel $\mathbb P\operatorname{Ann}^q(B)$ must avoid the noninjective locus. A separately recorded actual cubic example lies in the global maximum-rank and lower-gap locus but fails complete kernel regularity; see the [kernel regularity report](../msg/kernel-leaf-regularity-test.md). Thus those two hypotheses alone cannot substitute for this premise. That special example does not refute regularity on a smaller generic open; generic cubic regularity is independently known by the explicit Cartan-family argument recorded in that report.

At $q=5$, the already accepted strong fifteen-variable witness has $H_B^5=0$, hence $K=\mathbb CB$, and it is injective in degree four. It therefore satisfies complete kernel regularity trivially. Its generic consequence is already inside the accepted quintic range. For odd $q\ge7$, this note supplies neither one regular-kernel witness nor a proof that the closed incidence above fails to dominate coefficient space.

At a higher critical degree $p>q$, the literal cycle space contains nonzero incoming boundaries $B\Lambda^{p-q}V$; they need not be nonsingular under multiplication by degree-$q-1$ coefficients. Simply replacing $K$ by that space therefore does not establish the tensor premise. A cohomological quotient also requires its own well-defined tensor and boundary analysis. The abstract lemma and first-boundary application do not by themselves solve that higher-boundary problem or universal RC.
