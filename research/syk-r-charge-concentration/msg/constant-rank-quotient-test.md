# Quotient rank from a nonsingular bilinear map

Date: 2026-10-06. Status: proved abstract lemma, with an independent counterexample search that instead found the same geometric mechanism. The stronger generic coefficient corollary and polynomial sharpness example also passed independent review. This note does not establish its nonsingularity hypothesis for an actual SYK endpoint kernel and does not enlarge the accepted RC range.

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

## Scope for the first SYK boundary

At $n=3q$, the intended specialization is
\[
K=\operatorname{Ann}^q(B),\qquad c=B,\qquad
A=\Lambda^{q-1}V,\qquad E=\Lambda^{2q-1}V,
\qquad\mu(\alpha,a)=\alpha\wedge a.
\]
Then $H=K/\mathbb CB=H_B^q$, and the quotient coefficient action is exactly $f_\alpha$ with target $E/(B\Lambda^{q-1}V)$.

The needed additional premise is
\[
\boxed{\text{Every nonzero }\alpha\in\operatorname{Ann}^q(B)
\text{ has injective }\alpha\wedge-:
\Lambda^{q-1}V\longrightarrow\Lambda^{2q-1}V.}
\]
If this premise holds for a suitable generic $B$, the generic coefficient consequence gives injectivity of one generic actual coefficient on $H_B^q$, without any separate bound on $\dim H_B^q$. The premise is strictly stronger than knowing that $B$ itself is injective in degree $q-1$, and stronger than generic injectivity among all $q$-forms: the complete projective kernel $\mathbb P\operatorname{Ann}^q(B)$ must avoid the noninjective locus. This note supplies no proof of that avoidance.

At higher degree, simply replacing $K$ by a cycle space introduces incoming boundaries and need not preserve nonsingularity. The abstract lemma therefore does not by itself solve the higher-boundary problem or universal RC.
