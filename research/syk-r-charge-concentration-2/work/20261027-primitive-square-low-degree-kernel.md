# Low-degree polynomial kernel of the primitive square map

Date: 2026-10-27. Author: Lacia research team.

Status: the primitive square map has no nonzero polynomial kernel field of degree at most two for every $p\ge5$. For $p\ge3$, every kernel field of degree at most $\lfloor(p-1)/2\rfloor$ is tangent to all coefficient hyperplanes. This strengthens the absence of linear infinitesimal fiber symmetry, but does not prove dominance: a hypothetical kernel field can have higher degree.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank computation is used. The exact radical and matching-span statements from the accepted [linear-stabilizer theorem](20261027-primitive-square-linear-stabilizer.md) are used as inputs.

## Polynomial kernel field

Put

$$
m=3p-1,\qquad
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
V=P_p(T),\qquad q(h)=h^2\in T_{2p}.
$$

A polynomial kernel field is a polynomial map $\delta:V\to V$ satisfying

$$
h\,\delta(h)=0\qquad\text{for every }h\in V.
\tag{1}
$$

Thus $\delta$ is tangent to the fibers of $q$. Its homogeneous components separately satisfy (1). If $q$ is not dominant, its square differential matrix is singular over $\mathbb C(V)$; clearing denominators in a nonzero rational kernel vector and taking a nonzero homogeneous component gives such a field. Consequently, a proof excluding polynomial kernel fields of every degree would establish dominance. The degree bounds below do not supply that exclusion.

For each $2p$-subset $I$, let

$$
B_I(h,k)=\operatorname{top}_I\bigl((\operatorname{res}_Ih)(\operatorname{res}_Ik)\bigr),
\qquad K_I=\ker(\operatorname{res}_I|_V).
$$

The accepted radical calculation is $\operatorname{rad}B_I=K_I$. Equation (1) says $B_I(h,\delta(h))=0$ for every $I$. Differentiating this identity at $a\in K_I$ in an arbitrary direction $x$ gives

$$
B_I(x,\delta(a))+B_I(a,(d\delta)_a x)=B_I(x,\delta(a))=0.
$$

Hence every polynomial kernel field preserves every coordinate radical:

$$
\boxed{\delta(K_I)\subseteq K_I.}
\tag{2}
$$

This statement holds in every degree.

## Low-degree recovery of a coefficient hyperplane

For a $p$-subset $S$, let $e_S\in V^*$ extract the coefficient of $z_S$, and write $H_S=\ker e_S$. For a positive integer $d$ with $2d\le p-1$, one has

$$
\boxed{
\bigcap_{\substack{I\supset S\\|I|=2p}}
\mathcal I(K_I)_d
=e_S\operatorname{Sym}^{d-1}V^*.
}
\tag{3}
$$

Here $\mathcal I(K_I)_d$ denotes the homogeneous degree-$d$ polynomials vanishing on $K_I$. The right side is contained in the left because $K_I\subset H_S$ whenever $I\supset S$.

For the reverse inclusion, the matching argument in the linear-stabilizer theorem shows that $H_S$ is spanned by harmonic matching products

$$
M=\prod_{a=1}^p(z_{i_a}-z_{j_a})
$$

whose $z_S$ coefficient vanishes. Each such matching has a pair wholly outside $S$; otherwise its $p$ disjoint pairs would meet $S$ exactly once each.

Let $F$ belong to the left side of (3), and polarize it to a symmetric $d$-linear form $\widetilde F$. Choose any $d$ of these spanning matching products $M_1,\ldots,M_d$. From each matching select a pair wholly outside $S$. Their union has size at most $2d\le p-1$, so it lies in some $(p-1)$-subset $J\subset S^c$. Set $I=[m]\setminus J$. Every $M_a$ vanishes under $\operatorname{res}_I$, because its selected difference has both variables in $J$. Thus all $M_a$ lie in this single $K_I$, and

$$
\widetilde F(M_1,\ldots,M_d)=0.
$$

Multilinearity and the spanning statement imply that $\widetilde F$ vanishes on $H_S^d$. Therefore $F$ vanishes on $H_S$ and is divisible by $e_S$, proving (3).

Apply (3) to $F=e_S\circ\delta$, using (2). Every homogeneous polynomial kernel field of degree $d$ with $2d\le p-1$ satisfies

$$
\boxed{e_S(\delta(h))=e_S(h)\,a_S(h)\quad\text{for every }S,}
\tag{4}
$$

where $a_S$ is homogeneous of degree $d-1$. In the language of hyperplane arrangements, $\delta$ is a logarithmic derivation for the coefficient arrangement $\{H_S\}$.

This is the actual harmonic coefficient arrangement. Its defining linear relations are

$$
\sum_{i\notin R}e_{R\cup\{i\}}=0
\qquad(|R|=p-1).
\tag{4a}
$$

They come directly from the lowering equation $fh=0$ and generate all linear relations among the coefficient functionals. Lowering is surjective in this degree, and there are $\binom{3p-1}{p}=2\dim V$ coefficient coordinates and $\binom{3p-1}{p-1}=\dim V$ independent relations. No generic-arrangement hypothesis is imposed.

## A positive-definite arrangement lemma

Let $E$ be a finite-dimensional real vector space, let $\mathcal A$ be an essential central real hyperplane arrangement, and let $G$ be a positive-definite real inner product. Suppose a polynomial vector field $D$ on $E_{\mathbb C}$ has degree at most two and satisfies

$$
D(H_{\mathbb C})\subseteq H_{\mathbb C}\quad(H\in\mathcal A),
\qquad G(x,D(x))=0.
\tag{5}
$$

Then $D=0$. Complex coefficients of $D$ are permitted.

To prove this, use induction on the dimension of an arrangement flat $F$, where a flat is an intersection of arrangement hyperplanes and includes $E$. Tangency in (5) gives $D(F_{\mathbb C})\subseteq F_{\mathbb C}$. The restriction of $G$ to a real flat is positive definite, so its complexification is nondegenerate.

On a one-dimensional flat, the second condition in (5) forces the restricted vector field to be zero. The zero-dimensional case follows as well, since the arrangement is essential and $D(0)$ belongs to every hyperplane.

Now let $\dim F=k\ge2$, and assume the result for proper flats. The distinct hyperplanes $F\cap H$ with $H\in\mathcal A$ and $F\not\subseteq H$ form an essential arrangement in $F$. If their number is $r$, then $r\ge k$. Each is a proper arrangement flat, so $D|_F$ vanishes on all of them. Every coordinate polynomial of $D|_F$ is consequently divisible by the product $Q_F$ of their $r$ distinct defining linear forms.

If $r>2$, the degree bound gives $D|_F=0$. The only remaining possibility has $k=r=2$, in which case $D|_F=Q_F c$ for a constant vector $c\in F_{\mathbb C}$. Then

$$
0=G(x,D(x))=Q_F(x)G(x,c)
$$

forces $c=0$ by nondegeneracy. This completes the induction, including $F=E$.

The positive-definite hypothesis ensures nondegeneracy on every real flat. No assertion about arbitrary complex arrangements or arbitrary indefinite forms is needed.

## Consequence for the square map

The coefficient arrangement on the real harmonic space is essential: its coordinate functionals $e_S$ span $V^*$. Moreover, the accepted Boolean Lefschetz identity gives

$$
\langle h,k\rangle=(-1)^p\sum_{|I|=2p}B_I(h,k),
\tag{6}
$$

where $\langle\cdot,\cdot\rangle$ is the standard coefficient inner product, positive definite on the real harmonic space. Every kernel field therefore satisfies

$$
\langle h,\delta(h)\rangle=0.
\tag{7}
$$

For $p\ge5$, a homogeneous quadratic field satisfies the hypothesis $2d\le p-1$ of (3). Equations (4) and (7), followed by the arrangement lemma, prove

$$
\boxed{
p\ge5\quad\Longrightarrow\quad
\text{no nonzero polynomial kernel field has degree at most two}.
}
\tag{8}
$$

Constant fields are already excluded by (7). For $p\ge3$, the same argument at degree one recovers the accepted absence of nonzero linear kernel fields. Hence non-dominance would require a homogeneous polynomial kernel field of degree at least three when $p\ge5$, and of degree at least two when $p\ge3$.

The low-degree recovery lemma applies beyond degree two whenever $2d\le p-1$, but logarithmicity alone does not exclude those higher-degree fields. The argument proves neither generic finiteness nor dominance of $q$.
