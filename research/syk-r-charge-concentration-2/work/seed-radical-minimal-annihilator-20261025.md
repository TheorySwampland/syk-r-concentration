# Minimal annihilator and primitive image degree

Date: 2026-10-25. Author: Lacia. Status: direct analytical consequence, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The primitive rank-sum inequality has an exact integral consequence: the degree-$q$ annihilator has dimension at least one more than a full vector-factor subspace. Close to that minimum, the actual primitive-image map in the generic zero-derivative branch has bounded polynomial degree. In the two smallest allowed dimensions, that image is constant. This does not classify the resulting constant-image multiplication space.

## Hilbert shadow

Let $q\ge3$ be odd, $N=3q+1$, $M=\binom Nq$, and let $(\beta,a)$ lie on the established full-coefficient primitive open, with $0\ne a\in\mathcal R_\beta$. Write

\[
K=\operatorname{Ann}(a)^q,
\quad k=\dim K,
\quad r_j=\operatorname{rank}(a:E_j\to E_{q+1+j}).
\]

The [primitive-annihilation theorem](seed-radical-primitive-annihilation-20261025.md) gives

\[
r_{q-1}+r_q\le M-1,
\qquad r_q=M-k.
\tag{1}
\]

Set

\[
S=\binom{3q}{q-1},\qquad T=\binom{3q}{q},
\qquad M=S+T.
\tag{2}
\]

The homogeneous quotient algebra $E/\operatorname{Ann}(a)$ has degree-$j$ dimension $r_j$. Its standard monomials under an exterior monomial degeneration form a downward-closed family. Therefore the Kruskal–Katona lower-shadow theorem applies to its degree-$q$ standard monomials and bounds $r_{q-1}$ below. The exact colex form of that theorem is stated in [Katona, Theorem 8](https://real.mtak.hu/115975/1/P01.pdf); only this shadow statement is used below.

**Theorem.** One has

\[
\boxed{\qquad k\ge S+1.\qquad}
\tag{3}
\]

More precisely, if

\[
k=S+b,\qquad1\le b\le2q,
\]

then

\[
\boxed{\qquad
r_{q-1}\ge S,
\qquad
0\le k-r_{q-1}-1\le b-1.
\qquad}
\tag{4}
\]

**Proof.** If $k\le S$, then $r_q=M-k\ge T$. A family of at least $\binom{3q}{q}$ degree-$q$ standard monomials has at least $\binom{3q}{q-1}=S$ elements in its lower shadow. Thus $r_{q-1}\ge S$, and

\[
r_{q-1}+r_q\ge S+M-k\ge M,
\]

contrary to (1). This proves (3).

For (4), put $m=3q$. The degree-$q$ Hilbert value is

\[
r_q=\binom mq-b.
\]

For $1\le b\le m-q=2q$, its canonical binomial expansion is

\[
\binom mq-b
=\sum_{i=0}^{q-2}\binom{m-1-i}{q-i}
+\binom{m-q+1-b}{1}.
\tag{5}
\]

The last upper index is positive and strictly below the preceding one. Kruskal–Katona therefore bounds its lower shadow by

\[
\sum_{i=0}^{q-2}\binom{m-1-i}{q-1-i}
+\binom{m-q+1-b}{0}
=\binom m{q-1}=S.
\tag{6}
\]

Thus $r_{q-1}\ge S$. The upper bound in (4) follows by substituting $k=S+b$, and nonnegativity follows from (1). $\square$

The argument uses the actual homogeneous annihilator quotient. It does not assume that a common vector factor survives a degeneration, or infer such a factor from the resulting Hilbert function.

## Actual primitive image

Now impose the generic zero-derivative incidence hypothesis of [the primitive-discriminant theorem](seed-radical-primitive-discriminant-20261025.md). Put

\[
W=\{P\in E_q:\beta P\in aE_{q-1}\},
\qquad c=\dim K-\dim W=k-r_{q-1}-1.
\]

The discriminant theorem gives a homogeneous polynomial $\Delta$ and a reduced Plücker image map

\[
[\gamma]\longmapsto\gamma K,
\qquad
r_{q-1}-1\le\deg\Delta\le k-2,
\qquad
\deg(\text{reduced Plücker coordinates})\le c.
\]

Combining this with (4) yields, whenever $1\le b\le2q$,

\[
\boxed{\qquad
S-1\le\deg\Delta\le S+b-2,
\qquad
\deg(\text{reduced Plücker coordinates})\le b-1.
\qquad}
\tag{7}
\]

There is an exact conclusion when $b\le2$. In that case $c\le1$, and the literal product quotient from the discriminant note gives

\[
K^2/(\beta K)
\quad\text{as a quotient of}\quad
\Lambda^2(K/W)=0.
\]

Consequently,

\[
\boxed{\qquad
k\in\{S+1,S+2\}
\ \Longrightarrow\quad
K^2=\beta K=\gamma K
\quad\text{for generic }\gamma\in K.
\qquad}
\tag{8}
\]

The reduced Plücker map is constant and $\deg\Delta=k-2$. This conclusion is about actual exterior multiplication images. It does not imply that $a$ is a boundary, that $K$ has a common vector factor, or that the rank-drop divisor is reduced or linear. The remaining constant-image case still requires an exterior classification or another compatibility condition.
