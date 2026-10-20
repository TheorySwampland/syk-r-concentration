# Scaled odd-star action beyond the wall

Date: 2026-10-20. Author: Lacia.

Status: new complete deduction within this exploration, awaiting independent review. This extends the linear range $q\ge3r$ of the [two-block theorem](star-construction-route.md) to arbitrary ambient dimensions. It gives an explicit conditional propagation formula. No new unconditional vanishing range is claimed: the inherited degree-$q$ theorem already implies $H^{q+1}=0$ for $N\ge4q+1$ by a short block construction.

The later [monomial reconstruction theorem](unified-star-route.md) supplies the stronger full binomial action bound in every ambient dimension and permits either star parity. The cumulative propagation mechanism and inherited vanishing observation below remain valid.

## Result

Let $q,r$ be odd, $r\ge3$, and $q\ge3r$. Define

\[
u_0=2q+r+3,
\qquad S=\binom{q+r+2}{r},
\qquad \delta=\frac{S}{\binom{u_0}{r}},
\qquad T(u)=\delta\binom ur\quad(u\ge u_0).
\tag{1}
\]

For $n\ge3q+2$, there is a nonempty open in the full coefficient space $\Lambda^q\mathbb C^n$, chosen before $\alpha$, on which every $\alpha\in\Lambda^{q+1}\mathbb C^n\setminus\beta\mathbb C^n$ satisfies

\[
\operatorname{codim}
\{\gamma\in\Lambda^{q-1}\mathbb C^n:
  \alpha\gamma\in\beta\Lambda^q\mathbb C^n\}
\ge\left\lceil T(n-q+1+r)\right\rceil.
\tag{2}
\]

For $n\ge3q+1$ and $r\le\ell\le q-2$, the corresponding lower-coefficient statement is

\[
\operatorname{codim}
\{\gamma\in\Lambda^\ell\mathbb C^n:
  \gamma\alpha\in\beta\Lambda^{\ell+1}\mathbb C^n\}
\ge\left\lceil T(n-\ell+r)\right\rceil.
\tag{3}
\]

Again the coefficient open is chosen before $\alpha$, and $\alpha$ need not be a cycle. The secondary action is the case $\ell=q-2$. At the primary and secondary walls, the argument of $T$ is $u_0$, so both bounds equal $S$ and recover the two-block theorem.

Unlike the older arbitrary-dimensional odd-star statement, (2)–(3) do not require $q\ge r(r+1)-1$. Their scaled bound can be weaker than the older full binomial bound when that stronger numerical range applies; both may be used on an intersection of their coefficient opens.

## A local exact coefficient scales to larger dimensions

The proof of the two-block theorem supplies more than the displayed vanishing in degree $r+1$: its two coefficient complexes have their first possible homology in degrees $s$ and $s+1$, with $s=(r+1)/2$. Consequently their sum has

\[
H_\omega^j=0\quad\text{for every }0\le j\le r+1.
\tag{4}
\]

The degeneration lift can preserve all the vanishings in (4) simultaneously, since this is a finite intersection of rank opens. Thus every codimension-less-than-$S$ subspace of $\Lambda^r\mathbb C^{u_0}$ contains a coefficient satisfying (4). Keeping the full low-degree gap is necessary before adding spectator variables.

Now let $U$ have arbitrary dimension $u\ge u_0$, and let $K\subset\Lambda^rU$ have codimension

\[
c<T(u).
\tag{5}
\]

Degenerate $K$ diagonally to a monomial subspace $K_0$, with the same codimension $c$. Choose uniformly a set of $u_0$ coordinate vectors and let $A$ be its span. The restricted coefficient space $L_A=K_0\cap\Lambda^rA$ has expected codimension

\[
\mathbb E\operatorname{codim}L_A
=c\frac{\binom{u_0}{r}}{\binom ur}<S.
\tag{6}
\]

Hence some such $A$ has $\operatorname{codim}L_A<S$. Apply the two-block theorem in $A$ and take its coefficient $\omega_0\in L_A$ satisfying (4). On $U$, this coefficient has only spectator variables outside $A$, so its cohomology is

\[
H_{\omega_0}(U)
=H_{\omega_0}(A)\otimes\Lambda^\bullet(U/A).
\tag{7}
\]

The gap (4) is preserved. Lifting $\omega_0$ through the diagonal family and using the simultaneous finite rank open again gives a coefficient in the original $K$ with (4).

Thus every subspace satisfying (5) contains a genuine coefficient with the full low-degree gap. No general-position hypothesis on $K$ is imposed, and its codimension is preserved throughout the degeneration.

## Reconstruction in the larger quotient

Write

\[
R(u)=\binom{u-q-1}{r},
\qquad B(u)=\binom{u-r-1}{r}.
\tag{8}
\]

The ratio

\[
\frac{R(u)}{\binom ur}
=\prod_{i=0}^{r-1}
\left(1-\frac{q+1}{u-i}\right)
\tag{9}
\]

increases with $u$. At $u=u_0$ it equals $\delta$, so

\[
T(u)\le R(u)\quad(u\ge u_0).
\tag{10}
\]

The second-product incidence used in the odd-star reconstruction requires $c<B(u)-(u-1)$. This follows from $c<T(u)$, because

\[
\begin{aligned}
B(u)-R(u)
&=\sum_{j=u-q-1}^{u-r-2}\binom{j}{r-1}\\
&\ge(q-r)\binom{u-q-1}{r-1}\\
&\ge(q-r)(u-q-1)>u-1.
\end{aligned}
\tag{11}
\]

The last strict inequality holds at $u_0$ for $q\ge3r$, $r\ge3$, and its left side minus right side increases with $u$. The preceding binomial comparison uses $1\le r-1\le u-q-2$.

The fixed-quotient injection in degree $2r+1$ is available already in dimension

\[
q+4r+3\le u_0.
\tag{12}
\]

Indeed the [inherited full RC theorem through $3q+2$](upstream-synthesis.md) applies to the even dimension $q+4r+3\le3q+2$, where degree $2r+1<q$ lies strictly below the allowed window. Spectators preserve this injection and all smaller-degree injections. Surjective coefficient projection therefore supplies the required nonempty full coefficient open for a fixed support quotient of dimension $u$; a general support quotient is then good.

These facts verify every changed numerical input to the [literal odd-star reconstruction](higher-star-route.md). For the primary action, its support dimension is $q-1-r\ge5$ and quotient dimension is $u=n-q+1+r$. For the lower action, its support dimension is $\ell-r$ and quotient dimension is $u=n-\ell+r\ge u_0$; the inherited all-line injection at $n\ge3q+1$ supplies actual primitive division. At support dimension zero there is no Grassmannian extension step.

Suppose an actual division domain has codimension $\rho<T(u)$. The scaled subspace lemma gives the exact odd pivot on every required generic star, and (11) removes its remaining incoming ambiguity. The same divisor-extension argument gives one global vector correction. The corrected nonzero quotient form then has elementary multiplication rank at least $R(u)\ge T(u)>\rho$, a contradiction. As $\rho$ is an integer, this proves the ceilings in (2)–(3).

All statements use actual coefficient multiplication and its incoming image. The argument does not substitute freely chosen matrices for shared exterior coefficients.

## Conditional propagation

For fixed $q$, let $h(n)$ denote the generic value of $\dim H_\beta^{q+1}$ on $n$ variables. The inherited theorem gives $H_\beta^q=0$ for $n\ge3q+1$.

At $n\ge3q+2$, each nonzero class in $H_\beta^{q+1}$ has coefficient-action rank at least

\[
a(n)=\left\lceil\delta\binom{n-q+1+r}{r}\right\rceil.
\tag{13}
\]

The incidence over its projective class space implies that a general actual coefficient $\gamma\in\Lambda^{q-1}\mathbb C^n$ has common action kernel of dimension at most $\max(0,h(n)-a(n))$. The one-variable cone $\beta+x\gamma$ identifies this kernel with its degree-$(q+1)$ cohomology, because $H_\beta^q=0$. Upper semicontinuity on the full coefficient space gives

\[
h(n+1)\le\max\{0,h(n)-a(n)\}.
\tag{14}
\]

Therefore, if $L$ is any established upper bound on $h(3q+2)$, then for $N\ge3q+2$,

\[
\begin{aligned}
h(N)
&\le\max\left\{0,
 L-\sum_{n=3q+2}^{N-1}a(n)\right\}\\
&\le\max\left\{0,
 L-\left\lceil\delta\left[
 \binom{N-q+1+r}{r+1}
 -\binom{u_0}{r+1}
 \right]\right\rceil\right\}.
\end{aligned}
\tag{15}
\]

The second line is the hockey-stick identity and $\sum\lceil x_i\rceil\ge\lceil\sum x_i\rceil$. The sum is empty at $N=3q+2$.

Formula (15) can turn a concrete wall-cohomology upper bound into later low-degree vanishing even when it is too large for the immediate next wall. Its initial upper bound remains essential. Substituting only the full exterior source dimension does not presently yield an improvement over the inherited construction below.

## Inherited low-degree gap

There is already a simple unconditional bound

\[
H_C^{q+1}=0\quad\text{generically whenever }N\ge4q+1.
\tag{16}
\]

Take an actual degree-$q$ coefficient $\beta$ on $3q+1$ variables supplied by the inherited theorem, with $H_\beta^j=0$ for $j\le q$. On a disjoint $q$-dimensional block take its volume form $m$. The $m$-complex has cohomology only in degrees $1,\ldots,q-1$, since its sole nonzero differential is the isomorphism from degree zero to degree $q$.

Multiplication by $\beta+m$ is the signed tensor-product differential. Its cohomology starts in degree at least

\[
(q+1)+1=q+2.
\tag{17}
\]

This coefficient is supported on $4q+1$ variables. Spectators preserve the gap, and upper semicontinuity makes it generic in every full coefficient space with $N\ge4q+1$. This proves (16), with the actual incoming image retained.

Consequently an eventual bound of order $128q$, or any other bound larger than $4q+1$, is not a new low-degree result. The uniformly unresolved degree-$(q+1)$ strip is contained in $3q+3\le N\le4q$; particular small orders have stronger inherited coverage. The scaled action theorem is a new restriction within that strip and a conditional tool for a future wall witness. Neither (15) nor (16) proves full RC at those larger dimensions, where higher low-degree cohomology groups must also be controlled.
