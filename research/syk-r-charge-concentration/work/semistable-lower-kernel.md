# A semistable lower-kernel family and its generic exclusion

Date: 2026-10-06. Frozen candidate for independent review. This is a uniform scope result for the proposed regular-kernel route. It disproves the implication “lower noninjectivity implies instability” for odd $q\ge5$, while showing that the displayed semistable family itself is avoided by a generic endpoint kernel. It does not decide generic regularity.

## Actual lower-noninjective form

Let $q\ge5$ be odd, and split
\[
V=X\oplus Y\oplus Z,\qquad \dim X=\dim Y=\dim Z=q.
\]
Choose orthonormal bases $x_1,\ldots,x_q$, $y_1,\ldots,y_q$, $z_1,\ldots,z_q$, and set
\[
a=x_1\cdots x_q,\quad b=y_1\cdots y_q,\quad d=z_1\cdots z_q,
\qquad B=a+b+d.
\]
The nonzero form
\[
\eta=x_1\cdots x_{q-3}y_1z_1\in\Lambda^{q-1}V
\]
meets every block, so $B\eta=0$. Hence multiplication by this actual $B$ on $\Lambda^{q-1}V$ is not injective.

## Semistability by an elementary norm argument

Equip $\Lambda^qV$ with its standard Hermitian inner product, in which exterior basis monomials are orthonormal. Then $\|B\|^2=3$.

For any Hermitian matrix $H$ on $V$, let $d\rho(H)$ be its induced infinitesimal action on $\Lambda^qV$. Acting on a basis monomial replaces at most one basis vector. Distinct monomials among $a,b,d$ have disjoint supports and differ in $q\ge2$ basis positions; consequently the cross inner products between them vanish. The diagonal terms are the sums of the diagonal entries of $H$ in the respective blocks. Therefore
\[
\langle B,d\rho(H)B\rangle=\operatorname{tr}(H).
\]
In particular, this expectation is zero when $\operatorname{tr}H=0$.

Since $d\rho(H)$ is Hermitian, the function
\[
f_H(t)=\|\exp(t\,d\rho(H))B\|^2
\]
is a finite nonnegative linear combination of real exponentials $e^{2\lambda t}$. It is convex, and
\[
f_H'(0)=2\langle B,d\rho(H)B\rangle=0
\]
for trace-zero $H$. Hence $f_H(1)\ge f_H(0)=3$.

Every $g\in\operatorname{SL}(V)$ has a polar decomposition $g=Ue^H$ with $U$ unitary and $H$ Hermitian of trace zero. The exterior representation is unitary on $U$, so
\[
\boxed{\|gB\|^2\ge3\qquad(g\in\operatorname{SL}(V)).}
\]
Thus zero does not lie in the ordinary closure of the orbit. It does not lie in its Zariski closure either: the connected group $\operatorname{SL}(V)$ has a locally closed orbit, which is a Zariski-open dense subset of its irreducible closure and hence is dense there in the ordinary topology. Equivalently, the displayed norm inequality directly rules out every one-parameter degeneration to zero. Thus $B$ is semistable, and in particular is not in the nullcone.

Only semistability is needed or claimed here; no classification of its closed orbit or stabilizer reductivity is used.

## Its degree-$q$ kernel and failure of maximality

For one volume form on a $q$-dimensional block, its wedge complex has cohomology $\Lambda^1$ through $\Lambda^{q-1}$; the degree-zero and degree-$q$ terms form the acyclic pair $1\mapsto\mathrm{vol}$. The three-block complex is their graded tensor product, because $q$ is odd. Splitting off those three acyclic pairs gives
\[
P_B(t)=\bigl((1+t)^q-1-t^q\bigr)^3.
\]
Put $A=\binom{3q}{q}$ and $b_q=\binom{2q}{q}$. Taking the coefficient of $t^q$ gives
\[
h_B^q=A-3b_q+3.
\]
The incoming degree-zero image is $\mathbb CB$, so
\[
\dim\operatorname{Ann}^q(B)=A-3b_q+4,\qquad
\operatorname{rank}(B:\Lambda^qV\to\Lambda^{2q}V)=3b_q-4.
\]

This $B$ is not a globally maximal-rank point of the degree-$q$ wedge pencil. For example, the two degree-$q$ monomials
\[
u=x_1y_1z_1\cdots z_{q-2},
\qquad
v=x_2\cdots x_{q-1}y_2z_{q-1}
\]
are disjoint and each meets all three blocks. Thus $Bu=Bv=0$ but $uv\ne0$. At a globally maximal point, the rank-stratum tangent equation for the alternating degree-$q$ pencil gives $(\operatorname{Ann}^q B)^2=0$, contradicting these two actual cycles.

This failure of maximality does not make the example irrelevant to the regular-kernel question: the latter also examines special $\alpha$ inside the kernel of a generic $C$. It does mean that semistability of this $B$ is not by itself a counterexample to generic regularity.

## The entire orbit is avoided by a generic kernel

In fact the displayed family can be excluded from a generic kernel by a direct incidence count, without any invariant-theory hypothesis.

The stabilizer of $B$ in $\operatorname{GL}(V)$ contains
\[
\operatorname{SL}(X)\times\operatorname{SL}(Y)\times\operatorname{SL}(Z),
\]
whose dimension is $3(q^2-1)$. Hence the affine orbit of $B$ has dimension at most
\[
(3q)^2-3(q^2-1)=6q^2+3.
\]
Scalar matrices supply all nonzero scalar multiples of $B$, so the projective orbit $\mathcal O\subset\mathbb P(\Lambda^qV)$ has dimension at most $6q^2+2$.

For every $[\alpha]\in\mathcal O$, the condition $C\alpha=0$ cuts out the linear space $\operatorname{Ann}^q(\alpha)$ of dimension $A-3b_q+4$. Therefore
\[
\dim\{(C,[\alpha]):[\alpha]\in\mathcal O,\ C\alpha=0\}
\le A-3b_q+6q^2+6.
\]
The closure of its image in $C$-space has codimension at least
\[
\boxed{3\binom{2q}{q}-6q^2-6>0.}
\]
To verify positivity uniformly, use unimodality of the binomial coefficients to obtain $\binom{2q}{q}\ge\binom{2q}{3}$ for $q\ge3$. The displayed codimension is consequently at least
\[
2q(2q-1)(q-1)-6q^2-6
=4q^2(q-3)+2q-6>0
\]
for $q\ge5$.

For example, the exact lower bounds are $600$ at $q=5$ and $9996$ at $q=7$. This count concerns the whole projective orbit of the nondegenerate three-block volume sum. It does not silently include every degeneration in its closure, whose kernel dimension may jump.

Thus the naive nullcone reduction is false, but the specific semistable family that disproves it is generically absent from $\mathbb P\operatorname{Ann}^q(C)$. A successful uniform regularity proof must control all remaining lower-noninjective strata, whether stable, semistable, or unstable.
