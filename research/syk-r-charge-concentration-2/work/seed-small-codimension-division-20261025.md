# Division on a subspace of small codimension

Date: 2026-10-25. Author: Lacia. Status: analytical result, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The stutter identity available in the annihilator graph argument is stronger than divisibility on decomposable elements. This stronger identity implies a single vector multiplier for every subspace of codimension at most $\ell-1$ in $\Lambda^\ell H$. The proof uses quotient bundles on $\mathbb P(H)$ and does not require a Grassmannian linear section to be integral, reduced, or of its expected dimension. A symbolic family shows that the codimension bound is sharp for the isolated stutter hypothesis; that family has too much pure curvature to satisfy the seed application's hypotheses.

All vector spaces are over $\mathbb C$, and products denote exterior products.

## Division theorem

Let $H$ have dimension $m$, let $1\le\ell\le m-2$, and let

\[
A_0\subseteq\Lambda^\ell H,
\qquad t=\operatorname{codim}A_0,
\qquad 0\le t\le\ell-1.
\]

Suppose that $f:A_0\to\Lambda^{\ell+1}H$ is linear. Assume that there is a nonempty Zariski open subset $G\subseteq\mathbb P(H)$ such that

\[
\boxed{\quad
[v]\in G,\quad A\in A_0,\quad vA=0
\quad\Longrightarrow\quad vf(A)=0.
\quad}
\tag{1}
\]

The quantifier in (1) ranges over every $A$ in the indicated kernel, including nondecomposable elements.

**Theorem 1.** There exists a unique $w\in H$ such that

\[
\boxed{\qquad f(A)=A\wedge w\quad(A\in A_0).\qquad}
\tag{2}
\]

The proof occupies the next three sections.

## Quotient map

Put $P=\mathbb P(H)$ and let

\[
0\longrightarrow\mathcal O_P(-1)
\longrightarrow H\otimes\mathcal O_P
\longrightarrow\mathcal Q\longrightarrow0
\tag{3}
\]

be the tautological sequence. Set $B=A_0^\perp\subseteq\Lambda^\ell H^*$, so $\dim B=t$. At $[v]\in P$, consider

\[
\rho_v:A_0\longrightarrow\Lambda^\ell(H/\langle v\rangle).
\]

The map fails to be surjective precisely when some $0\ne\lambda\in B$ annihilates $v\Lambda^{\ell-1}H$, equivalently $\iota_v\lambda=0$. Thus its failure locus is

\[
D=\{[v]\in P:\exists[\lambda]\in\mathbb P(B),\ \iota_v\lambda=0\}.
\tag{4}
\]

For a nonzero degree-$\ell$ alternating form $\lambda$, its radical has dimension at most $m-\ell$. Indeed, $\lambda$ descends to a nonzero degree-$\ell$ form on the quotient by its radical. Projecting the closed incidence in $P\times\mathbb P(B)$ therefore gives a closed set satisfying

\[
\dim D\le(t-1)+(m-\ell-1),
\qquad
\operatorname{codim}_P D\ge\ell-t+1\ge2.
\tag{5}
\]

When $t=0$, take $D=\varnothing$. Write $U=P\setminus D$. On $U$ the map

\[
\rho:A_0\otimes\mathcal O_U\longrightarrow\Lambda^\ell\mathcal Q|_U
\]

is surjective and its kernel $\mathcal K$ is a vector bundle. The linear map $f$, followed by quotient projection, defines

\[
\overline f:A_0\otimes\mathcal O_U
\longrightarrow\Lambda^{\ell+1}\mathcal Q|_U.
\]

For every $[v]\in G\cap U$, condition (1) says exactly that $\overline f$ vanishes on the fiber $\mathcal K_v$: the kernel of exterior projection is $v\Lambda^{\ell-1}H$, and $vf(A)=0$ is equivalent to $f(A)\in v\Lambda^\ell H$. Thus the bundle map $\overline f|_{\mathcal K}$ vanishes on a dense open subset of the integral variety $U$. It vanishes everywhere on $U$. Consequently $f$ descends to a regular bundle map

\[
\theta_U:\Lambda^\ell\mathcal Q|_U
\longrightarrow\Lambda^{\ell+1}\mathcal Q|_U.
\tag{6}
\]

This descent is established on the entire surjectivity open, even though hypothesis (1) was assumed only for general $v$.

## Bundle homomorphism

**Lemma 2.** On $P=\mathbb P(H)$, for $1\le\ell\le m-2$,

\[
\boxed{\quad
H^0\!\left(P,
\mathcal Hom(\Lambda^\ell\mathcal Q,\Lambda^{\ell+1}\mathcal Q)
\right)=H,
\quad}
\tag{7}
\]

where $w\in H$ induces exterior multiplication by its image in $\mathcal Q$.

**Proof.** For $1\le p\le m-1$, sequence (3) gives the exact exterior quotient resolution

\[
0\longrightarrow\mathcal O_P(-p)
\longrightarrow H\otimes\mathcal O_P(1-p)
\longrightarrow\cdots
\longrightarrow\Lambda^{p-1}H\otimes\mathcal O_P(-1)
\longrightarrow\Lambda^pH\otimes\mathcal O_P
\longrightarrow\Lambda^p\mathcal Q\longrightarrow0.
\tag{8}
\]

Every $\mathcal O_P(-j)$ with $1\le j\le m-1$ is acyclic, by [the projective-space cohomology formula, Stacks Project, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS). Resolving (8) therefore gives the natural identification

\[
H^0(P,\Lambda^p\mathcal Q)=\Lambda^pH.
\tag{9}
\]

Given a bundle map $\theta:\Lambda^\ell\mathcal Q\to\Lambda^{\ell+1}\mathcal Q$, compose with the quotient map from $\Lambda^\ell H\otimes\mathcal O_P$. By (9), the composite is induced by a unique linear map

\[
F:\Lambda^\ell H\longrightarrow\Lambda^{\ell+1}H.
\]

If $A$ is decomposable with support $L$ and $0\ne v\in L$, then the image of $A$ in $\Lambda^\ell(H/\langle v\rangle)$ vanishes. Hence $F(A)\in v\Lambda^\ell H$ for every $v\in L$. Equivalently,

\[
F(A)\in A\wedge H.
\tag{10}
\]

The full-space division rule now gives $F(A)=A\wedge w$ for a single vector $w$. Here is an elementary proof of that rule. In a basis $e_1,\ldots,e_m$, write

\[
F(e_I)=e_I\wedge\sum_{j\notin I}c_{I,j}e_j
\]

for each $\ell$-subset $I$. If two such subsets differ by one element, their signed sum is decomposable. Applying (10) to that sum shows that $c_{I,j}=c_{J,j}$ whenever $j\notin I\cup J$. For each fixed $j$, the graph of $\ell$-subsets of $\{1,\ldots,m\}\setminus\{j\}$ connected by one-element replacements is connected. Thus $c_{I,j}=w_j$ is independent of $I$, and $w=\sum_jw_je_j$ works. Exterior multiplication by a nonzero $w$ is nonzero in these degrees, so the representation is unique. Since $\Lambda^\ell H\otimes\mathcal O_P$ surjects onto $\Lambda^\ell\mathcal Q$, the same description holds for $\theta$. $\square$

## Extension and conclusion

The sheaf

\[
\mathcal E=\mathcal Hom(\Lambda^\ell\mathcal Q,\Lambda^{\ell+1}\mathcal Q)
\]

is locally free on the smooth variety $P$. Since $P\setminus U$ has codimension at least two, a section of $\mathcal E$ on $U$ extends uniquely to $P$. This is the usual extension property for reflexive sheaves; a precise form is [Stacks Project, Lemma 31.13.12, Tag 0EBJ](https://stacks.math.columbia.edu/tag/0EBJ). Apply it to (6), and then apply Lemma 2. The resulting map is multiplication by a fixed $w\in H$.

For every $A\in A_0$ and every $[v]\in U$, it follows that

\[
f(A)-A\wedge w\in v\Lambda^\ell H.
\]

The left side is fixed, and $U$ is dense in $P$. Thus $v(f(A)-A\wedge w)=0$ for every $v\in H$. A form of degree $\ell+1<m$ annihilated by every vector is zero. This proves (2).

For uniqueness on $A_0$, if $A\wedge w=0$ for all $A\in A_0$ and $w\ne0$, then $A_0$ lies in the kernel of multiplication by $w$. That kernel has codimension $\binom{m-1}{\ell}>t$, a contradiction. $\square$

## Sharp boundary of the isolated hypothesis

The conclusion of Theorem 1 can fail when $t=\ell$, even though (1) holds. The following is a symbolic family for every $\ell\ge1$ and $m\ge\ell+2$.

Choose linearly independent vectors $e_0,e_1,\ldots,e_\ell\in H$, extend them to a basis, and put

\[
T=\langle e_0,\ldots,e_\ell\rangle,
\qquad A_*=e_1\cdots e_\ell,
\qquad \omega=e_0e_1\cdots e_\ell.
\]

Let $A_0\subset\Lambda^\ell H$ consist of the forms whose projection to $\Lambda^\ell T$ is a scalar multiple of $A_*$. This imposes exactly $\ell$ linear constraints. Define

\[
f(A)=c(A)\omega,
\qquad
\operatorname{pr}_{\Lambda^\ell T}(A)=c(A)A_*.
\tag{11}
\]

For any $v$ with nonzero $e_0$-coordinate, the equality $vA=0$ gives, after projection to $\Lambda^{\ell+1}T$,

\[
0=\operatorname{pr}_T(v)\,c(A)A_*
=v_0c(A)\omega.
\]

Thus $c(A)=0$ and $vf(A)=0$. Hypothesis (1) holds on the dense open $v_0\ne0$.

Nevertheless $f$ is not exterior multiplication by a fixed vector. The equation $f(A_*)=\omega$ would force the $e_0$-coordinate of such a multiplier to be nonzero. If $z\notin T$ is a basis vector, then $A'=ze_1\cdots e_{\ell-1}$ belongs to $A_0$ and satisfies $f(A')=0$, contradicting that forced coordinate.

This family also explains why the isolated exception does not satisfy the seed's small-curvature hypothesis. Introduce a vector $x\notin H$ and the graph

\[
\mathcal U=\{xA+f(A):A\in A_0\}
\subseteq\Lambda^{\ell+1}(\mathbb Cx\oplus H),
\]

and let $\Xi=(\mathbb Cx\oplus H)\mathcal U\cap\Lambda^{\ell+2}H$ be its pure shadow. For every $z\in H/T$, take

\[
v=e_1+z,
\qquad A=(e_1+z)e_2\cdots e_\ell.
\]

Then $A\in A_0$, $vA=0$, and $vf(A)=z\omega\in\Xi$. These products span a subspace of dimension $m-\ell-1$, so

\[
\boxed{\qquad\dim\Xi\ge m-\ell-1.\qquad}
\tag{12}
\]

For the seed parameters $m=3q$ and $\ell=q-2$, this is $2q+1$, whereas the application has $\dim\Xi\le b\le q$. Therefore (11) is a sharpness example for (1), not a counterexample to a possible stronger seed theorem at the endpoint.

## Application and limitation

In the annihilator graph argument, write $\ell=q-2$ and suppose $A_0\subset\Lambda^\ell H$ has codimension $t\le b-1$. If $\dim\Xi$ is small enough that

\[
\Xi\cap v\Lambda^{\ell+1}H=0
\]

for general $v$, then multiplying a graph element by $v$ immediately supplies (1). Consequently Theorem 1 applies throughout

\[
\boxed{\qquad b\le q-2,\qquad t\le b-1\le q-3=\ell-1.\qquad}
\tag{13}
\]

Combined with the separate shadow bridge, this supplies the geometric division step without any assumption on the corresponding Grassmannian section. The assertion based only on decomposable elements for arbitrary higher-codimension $A_0$ is not established here; the proved theorem uses the stronger condition actually available in the graph argument.

In particular, arbitrary codimension-two Grassmannian sections must not be assumed integral merely because $2<\min(\ell,m-\ell)$. For $\ell\ge2$ and $m\ge\ell+2$, the two equations

\[
p_{1\cdots\ell}=p_{1\cdots\ell-1,\ell+1}=0
\]

split set-theoretically into the locus where the first $\ell-1$ columns of an $\ell\times m$ representing matrix have rank at most $\ell-2$, and the locus where the first $\ell+1$ columns have rank at most $\ell-1$. These are distinct codimension-two determinantal loci. The proof above avoids this obstruction entirely.
