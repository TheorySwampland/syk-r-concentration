# Rank-two quadratic span and the jet defect

Date: 2026-10-25. Author: Lacia research team.

Status: a uniform polynomial-module theorem and an improved conditional secondary closure, awaiting independent review. A space of quadratic polynomial vectors of generic rank at most two, inside a saturated module with no vectors of degree zero or one, has dimension at most five. Applied to the actual balanced kernel, generic endpoint nullity at most two now suffices to eliminate the quadratic secondary obstruction. The endpoint bound itself remains unproved. The [unit entry](../ENTRY.md) was reread in full; no finite exterior instance, enumeration, or numerical rank computation is used.

## Polynomial statement

Let $S=\mathbb C[y_1,\ldots,y_n]$ with $n\ge2$, let $A$ be a finite-dimensional complex vector space, and let

$$
K\subseteq S\otimes A
$$

be a graded saturated submodule. Here saturated means that $(S\otimes A)/K$ is torsion-free. In particular, a kernel of a polynomial matrix with a torsion-free target has this property. Assume

$$
K_0=K_1=0.
\tag{1}
$$

Let $T\subseteq K_2$ be a complex vector subspace, and write $\rho$ for the dimension of its span over the fraction field of $S$.

**Theorem.** One has

$$
\boxed{
\rho=1\Longrightarrow\dim T\le1,
\qquad
\rho\le2\Longrightarrow\dim T\le5.
}
\tag{2}
$$

The bound is independent of the number of variables and the ambient vector dimension. No general-position assumption on the polynomial matrix or its coefficients is made.

The rank-one assertion is the primitive greatest-common-divisor argument already used in the [orthogonal line theorem](balanced-kernel-orthogonal-line-geometry.md). Divide a nonzero quadratic vector by the greatest common divisor of its entries. Saturation puts the resulting primitive vector in $K$, so (1) forces its degree to remain two. Every other vector in its fraction-field line is a polynomial multiple of that primitive vector, and a quadratic multiple must be constant. The zero-rank case is immediate.

## Saturated rank-two reduction

Assume $\rho=2$ and set

$$
F=(\operatorname{Frac}(S)\,T)\cap(S\otimes A).
\tag{3}
$$

Then $F\subseteq K$, so $F_0=F_1=0$. The module $F$ is reflexive: its quotient in the free module is torsion-free, and the depth lemma gives depth at least two at every prime of height at least two. It is also torsion-free, which proves the reflexive criterion over the regular ring $S$.

Because $S$ is factorial, its determinant has the form

$$
\det F=(\Lambda^2F)^{**}=S(-c)
\tag{4}
$$

for an integer $c$. The rank-two wedge pairing gives $F^*\cong F(c)$: it is an isomorphism wherever $F$ is free in codimension at most two, and reflexivity extends it over the remaining locus.

Some ambient coordinate restricts to a nonzero degree-zero functional on $F$. Therefore $(F^*)_0=F_c\ne0$. Since $F$ has no negative-degree vector and its degrees zero and one vanish, $c\ge2$. Two fraction-field-independent vectors in $T$ wedge to a nonzero element of $(\det F)_4=S_{4-c}$, so $c\le4$. Thus

$$
2\le c\le4.
\tag{5}
$$

Choose any nonzero $t\in T$. Its ambient coordinates have greatest common divisor one: division by a positive-degree common factor would produce a vector in (3) of degree below two. Hence every rational multiple of $t$ having polynomial coordinates is a polynomial multiple.

Wedge multiplication by $t$ consequently gives an exact graded sequence

$$
\boxed{
0\longrightarrow S(-2)
\xrightarrow{\ t\ }F
\longrightarrow I(2-c)
\longrightarrow0
}
\tag{6}
$$

for a nonzero homogeneous ideal $I\subseteq S$. The grading follows from $\deg(t\wedge v)=\deg v+2$ and (4).

Either $I=S$, or $I$ is unmixed of height two. Indeed, at a height-one prime $F$ is free and $t$ is unimodular in it, since at least one ambient coordinate of $t$ is a unit. Thus $I$ has no height-one support. At a prime $P$ of height at least three, (6) and reflexivity give

$$
\operatorname{depth}I_P
\ge\min\{\operatorname{ht}P-1,\operatorname{depth}F_P\}\ge2.
$$

It follows that $\operatorname{depth}(S/I)_P\ge1$. Thus there is no associated prime of height at least three either. A nonzero proper quotient must have associated primes, so all of them have height two.

Taking degrees one and two in (6) gives

$$
I_{3-c}=0,
\qquad
\dim F_2=1+\dim I_{4-c}.
\tag{7}
$$

If $c=4$, the latter dimension is at most two. If $c=3$, the ideal is proper by $I_0=0$, and its linear part has dimension at most its height, namely two; hence $\dim F_2\le3$. The remaining case is $c=2$, where $I_1=0$ and the following lemma applies.

## Height-two quadratic bound

**Lemma.** Let $I\subset S$ be a homogeneous unmixed ideal of height two, with $I_1=0$. Then

$$
\boxed{\dim I_2\le4.}
\tag{8}
$$

The only classification input is the height-two, multiplicity-two classification in [Engheta, *On the projective dimension and the unmixed part of three cubics*, Proposition 11](https://arxiv.org/html/math/0611552#S3). Without a linear form, its possible ideals are an intersection of two independent linear height-two primes, or $(x,y)^2+(ax+by)$ with $a,b$ of positive degree. Each has at most four independent quadrics. The linkage and equal-multiplicity facts used below are Proposition 4 and Lemma 8 of the same paper; the remaining degree-two calculation is given explicitly.

First suppose the quadratic subspace does not contain a regular pair. If its dimension is at most one, there is nothing to prove. Otherwise its quadrics have a common linear factor $\ell$, so $I_2=\ell L$ for a vector space $L$ of linear forms. Since $I_1=0$, $\ell\notin I$. The colon $I:\ell$ is therefore proper and unmixed of height two: taking the colon of each primary component either removes that component or preserves its height-two radical. As $L\subseteq I:\ell$, one has $\dim L\le2$.

Now choose a regular pair $f,g\in I_2$. The complete intersection $(f,g)$ has multiplicity four, so

$$
1\le e(S/I)\le4.
$$

Multiplicity one would make $I$ a linear height-two prime, contrary to $I_1=0$. For completeness, unmixedness and the associativity formula first make $I$ a multiplicity-one prime; a linear Noether normalization has fraction-field degree one, and its normal polynomial subring then equals the finite integral extension. Hence that prime is generated by linear forms. At multiplicity four, equality with $(f,g)$ follows from unmixedness and equal multiplicity, giving just two quadrics. At multiplicity two, the cited classification gives (8).

At multiplicity three, the residual ideal

$$
L=(f,g):I
$$

is unmixed of height two and multiplicity one. Thus $L=(x,y)$ for independent linear forms, and linkage gives $I=(f,g):(x,y)$. Write

$$
f=ax+by,\qquad g=cx+dy
\tag{9}
$$

with $a,b,c,d$ linear. If $h\in I_2$, there are linear $u,v,u',v'$ with

$$
hx=uf+vg,\qquad hy=u'f+v'g.
$$

The sole first relation of the regular pair $f,g$ is its Koszul relation. Therefore

$$
(uy-u'x,\ vy-v'x)=\tau(g,-f)
$$

for a scalar $\tau$. Comparing with (9) and using the relative primality of $x,y$ gives scalars $s,r$ such that

$$
u=\tau d+sx,\qquad v=-\tau b+rx.
$$

Substitution in $hx=uf+vg$ and cancellation of $x$ yield

$$
h=\tau(ad-bc)+sf+rg.
$$

Thus $\dim I_2\le3$ in this final case. This proves (8), and (7) proves (2).

## Sharpness of the polynomial bound

The bound five is sharp even for kernels of linear polynomial matrices. This is an abstract module construction, not an exterior instance of the physical $(q,N)$ problem.

Let $U$ be a four-dimensional symplectic vector space, let $A=P^2U$ be the five-dimensional kernel of symplectic contraction on $\Lambda^2U$, and let $y$ be the universal vector. Consider

$$
K=\ker\bigl[y\wedge:S\otimes A\longrightarrow S(1)\otimes\Lambda^3U\bigr].
\tag{9a}
$$

At a nonzero $y$, its fiber consists of $y\wedge z$ with $\omega(y,z)=0$, so it has dimension two. Constant cycles vanish. Vector-Koszul exactness writes every linear polynomial cycle as $y\wedge z$ for a constant $z$; primitiveness would give $\omega(y,z)=0$ for every $y$, forcing $z=0$. Thus $K_0=K_1=0$.

Every quadratic cycle has the form $y\wedge By$ for a constant endomorphism $B$. It is primitive precisely when the bilinear matrix $\omega B$ is alternating, a six-dimensional condition on $B$. The kernel of $B\mapsto y\wedge By$ is the scalar identity line. Consequently $\dim K_2=5$. These sections span the two-dimensional generic fiber: for a fixed nonzero $y$, any $z\in y^\perp$ is $By$ for an endomorphism with $\omega B$ alternating. Thus (9a) attains (2).

## Actual jet consequence

Return to a balanced odd coefficient $\gamma$ on $V$ of dimension $3q-2$, with odd $q\ge7$. Put $A=H_\gamma^q$, $B=H_\gamma^{q+1}$, and use the actual universal-vector kernel

$$
K=\ker\bigl[S\otimes A\xrightarrow{\ y\ }S(1)\otimes B\bigr],
\qquad S=\operatorname{Sym}(V^*).
$$

The [balanced quadratic kernel theorem](20261025-balanced-quadratic-kernel.md) gives $K_0=K_1=0$. It is saturated since its quotient embeds into the free target.

Fix $[x]\in\mathbb P(V)$, let $\eta=\gamma\bmod x$, and write

$$
M=H_\eta,\qquad
F_\eta=M/(\Lambda(V/\mathbb Cx)\,M^{q-1}),
\qquad G_\eta=F_\eta^q.
$$

The [orthogonal line theorem](balanced-kernel-orthogonal-line-geometry.md#first-generator-defect) injects $G_\eta^*$ into $K_2$ by its actual self-adjoint quadratic generators. Their span has generic polynomial rank at most $d_x$, where $d_x$ is the generic nullity of

$$
(\gamma\bmod S):\Lambda^{q-2}(V/S)\longrightarrow\Lambda^{2q-2}(V/S)
$$

over two-planes $S$ containing $x$. Applying (2) gives the new bound

$$
\boxed{\qquad d_x\le2\quad\Longrightarrow\quad\dim G_\eta\le5.\qquad}
\tag{10}
$$

Since $5\le q$, the [actual small-defect closure](secondary-small-defect-closure.md) now implies

$$
\boxed{
d_x\le2
\quad\Longrightarrow\quad
F_\eta^{j}=0\ (j>q)
\quad\Longrightarrow\quad
R^{q+3}=0.
}
\tag{11}
$$

The final identification uses $(R^{q+3})^*\cong F_\eta^{2q-6}$. Through the established injective curvature map, this eliminates the quadratic secondary prolongation. It strengthens the former sufficient endpoint condition $d_x\le1$.

Consequently, a surviving quadratic secondary obstruction requires $d_x\ge3$. When the endpoint alternating matrix has even size, its nullity is even, so survival requires $d_x\ge4$. The actual bound $d_x\le2$ has not been established for generic coefficients, and parity-minimal endpoint rank is a separate stronger problem. No claim about all higher secondary prolongations or the full RC proposition follows from (11).
