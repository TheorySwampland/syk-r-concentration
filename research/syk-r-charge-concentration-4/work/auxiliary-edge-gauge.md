# Auxiliary edge gauge and a root-aligned cycle obstruction

Date: 2026-11-01. Status: the graph gauge, determinant-weight condition, and uniform family obstruction below have complete derivations, pending independent review. They constrain proposed actual-net realizations of the body word detector. They do not disprove full generic compound injection or exclude a generic relative recombination of the cycle's three body forms.

The [entry](../ENTRY.md) was reread in full. The complete [arrow transfer](arrow-compound-transfer.md) and [cycle transfer](cycle-compound-transfer.md) retain the actual moving-source equations. The [joint label-two detector](label-two-higher-jet.md) and its [all-label extension](body-middle-two-plane.md) do not by themselves make those equations independent. Every statement here is symbolic in the auxiliary dimension and body type; no finite physical parameter rank is examined.

## The coefficient graph and its auxiliary gauge

Let $q=2h+1$, and fix a complete body source $\mathcal B$ and degree-two target $\mathcal B_+$ of the same dimension $b$. Let $\Gamma$ be an auxiliary support graph on $q$ vertices. For each edge $e=\{i,j\}$, fix a body linear form $\ell_e$ and put

$$
\Omega_{ij}=c_e\ell_e,\qquad \Omega_{ji}=-c_e\ell_e.
$$

The parameters $c_e$ are scalar coefficients of the same actual alternating net. Write

$$
K(c)=\Lambda^2\Omega:
\Lambda^2\mathbb C^q\otimes\mathcal B
\longrightarrow\Lambda^2(\mathbb C^q)^*\otimes\mathcal B_+.
$$

For a diagonal auxiliary basis change $G=\operatorname{diag}(g_1,\ldots,g_q)$, the edge parameters change by

$$
c_{\{i,j\}}\longmapsto g_i g_j c_{\{i,j\}}.
\tag{1}
$$

The ordinary compound transforms by the corresponding source and target exterior squares. Hence

$$
\boxed{
\det K(g\cdot c)
=\left(\prod_{i=1}^q g_i\right)^{2(q-1)b}\det K(c).}
\tag{2}
$$

Indeed $\det\Lambda^2G=(\det G)^{q-1}$, and the source and target transformations each occur $b$ times. No independent choice of a compound entry is made in (2).

For a connected graph, the unsigned vertex-edge incidence matrix has rank $q-1$ when the graph is bipartite and rank $q$ otherwise. One elementary proof examines its left kernel: its entries must obey $z_i+z_j=0$ on each edge. Connectivity determines every $z_i$ up to one scalar, and an odd cycle forces that scalar to vanish. Thus the dimension of genuine scalar edge moduli after this auxiliary torus is removed is

$$
|E|-q+1\quad\text{for a connected bipartite graph},
\qquad
|E|-q\quad\text{for a connected nonbipartite graph}.
\tag{3}
$$

In particular, all nonzero edge scalars of a tree or of a single odd cycle are auxiliary gauge. For the odd cycle, recursively solving $g_i g_jc_{ij}=1$ leaves one equation $g_1^2=\eta$ with $\eta\ne0$, which is solvable over $\mathbb C$. The transformation may be chosen after a quadratic parameter extension; the resulting kernel equivalence still preserves all moving or ramified sources.

## The exact odd-cycle determinant

On a single odd cycle, every determinant monomial $\prod_e c_e^{d_e}$ must have the vertex weights dictated by (2):

$$
d_{i-1}+d_i=2(q-1)b
$$

at each cyclic vertex. Since the cycle length is odd, the unique solution is $d_e=(q-1)b$ for every edge. Therefore the determinant is exactly

$$
\boxed{
\det K(c)=\det K(1)\prod_{e\in E}c_e^{(q-1)b}.}
\tag{4}
$$

This is a polynomial identity, including zero edge parameters. It is stronger than invariance of the generic rank: independent scalar tags on the cycle cannot separate competing determinant contributions at all. Every contribution has the same edge monomial. Apparent extra walk terms must cancel or combine inside its single scalar coefficient, with the source repair retained by the exact transfer.

## A bipartite auxiliary support cannot be a full witness

There is also a direct dimension obstruction for every odd-dimensional bipartite auxiliary support. Write the auxiliary space as $X\oplus Y$, with $\dim X=a>\dim Y=d$ and $a+d=q$. An alternating net supported only between the two parts has

$$
\Omega(X)\subseteq Y^*,\qquad \Omega(Y)\subseteq X^*.
$$

Its complete ordinary compound therefore maps

$$
\Lambda^2X\otimes\mathcal B
\longrightarrow\Lambda^2Y^*\otimes\mathcal B_+.
$$

The source and target dimensions differ by $b\bigl(\binom a2-\binom d2\bigr)$, so

$$
\boxed{
\dim\ker K\ge
\frac{(a-d)(q-1)b}{2}>0.}
\tag{5}
$$

This holds for every value of every edge coefficient and for arbitrary body linear forms on those edges. It requires only the actual equal dimensions of the critical body source and target. Thus an auxiliary tree, or any other bipartite odd auxiliary graph, cannot supply a full-channel injection witness.

## The body torus imposes a second weight condition

Now use the body root coordinates $(u,t,v)=(x,y,z)$, of weights $+1,0,-1$ for a body $\operatorname{SL}_2$ torus. Rescaling these weights by two gives the usual binary convention and changes none of the conclusions. The complete body modules are equivariant, so

$$
u\longmapsto\lambda u,\qquad
t\longmapsto t,\qquad
v\longmapsto\lambda^{-1}v
\tag{6}
$$

transports $K$ by its source and target body representations. Both representations have determinant one: an algebraic representation of $\operatorname{SL}_2$ has no nontrivial determinant character. Consequently $\det K$ is invariant under (6).

Suppose each edge form is one of these three root coordinates, and let $w_e\in\{1,0,-1\}$ denote its weight. Combining (2) and (6), every nonzero determinant monomial must satisfy

$$
\boxed{
d_e\ge0,
\qquad\sum_{e\ni i}d_e=2(q-1)b\quad(1\le i\le q),
\qquad\sum_e w_ed_e=0.}
\tag{7}
$$

If this system has no nonnegative integer solution, the entire actual family has identically zero determinant. Even the absence of a nonnegative rational solution suffices. These are necessary support conditions; their satisfaction does not prove that the determinant coefficient is nonzero.

For a single odd cycle, (4) fixes all $d_e$ equally. Thus a necessary condition for a root-aligned cycle witness is

$$
\boxed{\#\{u\text{ edges}\}=\#\{v\text{ edges}\}.}
\tag{8}
$$

## The triangular cycle in the transfer note is singular in root position

The proposed actual cycle has vertices $e_0,x_i,y_i$ for $1\le i\le h$ and coefficient

$$
\Omega=
t\sum_{i=1}^h x_i^*\wedge y_i^*
u\sum_{i=1}^{h-1}x_i^*\wedge y_{i+1}^*
u\,e_0^*\wedge x_h^*
v\,e_0^*\wedge y_1^*.
\tag{9}
$$

Its color counts are $(\#u,\#t,\#v)=(h,h,1)$. By (4), the transformation (6) would multiply its determinant by $\lambda^{(h-1)(q-1)b}$. Body equivariance requires the same determinant to remain unchanged. For every $h\ge2$, the exponent is positive, and hence

$$
\boxed{\det K=0\qquad(h\ge2)}
\tag{10}
$$

for the whole root-aligned cycle family, including every choice of nonzero scalar edge tags. Thus its finite transfer recurrence must have a nonzero kernel in this position; the body joint-detector theorem cannot remove it by treating the edge tags as new observations.

The root-position qualification matters. A general relative $\operatorname{GL}_3$ recombination of $(t,u,v)$ is an allowed change of the actual net, but is not generally an equivariance of the fixed body module. In particular, (6) need not scale the three recombined edge forms separately. Formula (10) therefore does not prove singularity of the entire relative cycle family in a generic body position. The exact finite transfer in [cycle-compound-transfer.md](cycle-compound-transfer.md) remains available there, with its moving-source condition unaltered.

## The remaining realization problem

The full actual-net arrow reduction permits arbitrary internal alternating matrices. Its residual shear gauge and the graph torus above identify coefficient directions that cannot create independent observations, even though they alter individual formal walk expansions. A successful internal realization must use genuine coefficient moduli, or prove injection for a fixed family in a suitable relative body position, while retaining the complete source repair.

No theorem here turns the joint observation family $[A,B]A^k,[A,B]BA^k$ into independent equations on an actual moving compound kernel. The contribution is the exact family obstruction (5), the determinant constraints (4), (7), and the failure (10) of the simplest root-aligned odd-cycle realization.
