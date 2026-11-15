# Virtual quartic unfolding of diagonal crossings

Status: for every size in the specified subsequence and every pair of positive-parity occupation states, a generic crossing in the diagonal quartic family has no codimension-one degeneracy germ in the full quartic coefficient space. The associated Ky Fan singular curvature vanishes in a neighborhood of each such crossing. A finite-order virtual coupling proves this even when the first-order two-state compression has rank one. Genuine rank-three degeneracy points occur arbitrarily close to these crossings. The argument does not cover arbitrary nondiagonal degeneracy components and does not prove that the global singular masses $\sigma_r$ vanish. The derivation has not received independent review.

The subsequent [global restriction theorem](global-degeneracy-curvature.md) uses this local result and the multiplicity-two diagonal discriminant to exclude every ambient hypersurface factor. It thereby proves global $\sigma_r=0$ without needing to deform each nondiagonal component into a diagonal crossing. The present local proof is a key input to that extension.

The [entry](../ENTRY.md) was reread in full. This addresses the occupation-pair obstruction in [the ten-Majorana geometry record](ten-majorana-degeneracy.md). The variance normalization is immaterial to the local geometry, so quartic coefficients below are unnormalized.

## A generic diagonal crossing

Let $n=N/2=4k+1$ and work in positive parity. Write occupation labels as $z\in\{\pm1\}^n$ with $\prod_a z_a=1$. Consider the diagonal quartic family

$$
H_{\mathrm d}(K)=\sum_{a<b}K_{ab}Z_aZ_b.
\tag{1}
$$

Fix distinct positive-parity labels $z,w$. Their difference set $S=\{a:z_a\ne w_a\}$ has even size $r\ge2$, and its complement $T$ has positive odd size. Conjugating by an even product of Majoranas reduces to $z=(1,\ldots,1)$ and $w$ obtained by flipping $S$, without changing the quartic coefficient space.

The equality $E_z(K)=E_w(K)$ defines the diagonal crossing hyperplane

$$
\mathcal L_{z,w}=\left\{K:\sum_{a\in S,\,b\in T}K_{ab}=0\right\}.
\tag{2}
$$

For a generic point of this hyperplane, this is the only equal pair of selected-sector eigenvalues. Here is a direct check. The difference of two diagonal energies is a signed cut vector of the complete graph on the modes. Two crossing hyperplanes coincide only if their cut supports coincide, so their difference sets are $S$ or $T$. A positive-parity pair has an even difference set, eliminating the odd set $T$. Constancy of the signs on every edge of the complete bipartite graph $S\times T$ then forces the first state to be one of $z,w,-z,-w$. Since $n$ is odd, the last two have negative parity. Thus no other selected pair gives the same hyperplane. Excluding the finitely many other crossing hyperplanes leaves a relatively open dense subset of (2).

A diagonal direction with nonzero first-order splitting is

$$
D_0=Z_aZ_b,\qquad a\in S,\ b\in T.
$$

Its diagonal values on $z,w$ are $+1,-1$.

## A witness with denominators of one sign

The following point of (2) makes the chosen pair an isolated ground doublet:

$$
H_0=-\sum_{a<b\in S}Z_aZ_b-\sum_{a<b\in T}Z_aZ_b.
\tag{3}
$$

Each group is ferromagnetic. The four full-space ground configurations have uniform signs separately on $S,T$. Flipping $S$ preserves parity because $r$ is even, whereas flipping $T$ changes parity because $|T|$ is odd. Exactly $z,w$ are therefore ground states in positive parity.

If a proper nonempty subset $A\subset S$ is flipped while $T$ is unchanged, its excitation energy above the doublet is exactly

$$
E_A-E_0=2|A|(r-|A|)>0.
\tag{4}
$$

Other energies may be mutually degenerate at this witness, but none equals $E_0$. Hence the two-state Schur complement is well defined near $E_0$.

Partition $S$ into $\ell=\lceil r/4\rceil$ disjoint blocks $B_1,\ldots,B_\ell$, each of size four except possibly one block of size two. For a four-mode block choose a Hermitian quartic monomial $Q_b$ containing one Majorana from each mode. For a two-mode block $\{a,b\}$, choose one spectator $t\in T$ and take

$$
Q_b=i\gamma_{2a-1}\gamma_{2b-1}Z_t.
$$

This too is a real linear quartic Clifford monomial, up to an irrelevant overall sign, because $Z_t=-i\gamma_{2t-1}\gamma_{2t}$. Each $Q_b$ flips exactly its block. The $Q_b$ commute pairwise: their flipped mode sets are disjoint, and the only possible spectator lies in $T$. Their product maps $z$ to $w$ with a fixed unit-modulus phase $u$ independent of the order of application.

## A nonzero virtual matrix element

Perturb (1) by $\sum_{b=1}^\ell t_bQ_b$. The coefficient of $t_1\cdots t_\ell$ in the leading effective off-diagonal entry between $z,w$ is

$$
\boxed{
\alpha(K)=u\sum_{\pi\in\mathfrak S_\ell}
\prod_{q=1}^{\ell-1}
\frac1{E_z(K)-E_{z\triangle(B_{\pi(1)}\cup\cdots\cup B_{\pi(q)})}(K)}.
}
\tag{5}
$$

For $\ell=1$ the empty product gives the direct matrix element. For larger $\ell$, this is the Schur-complement expansion: each permutation supplies one path through proper intermediate block unions, and no intermediate state belongs to the chosen doublet. A path using fewer than $\ell$ block flips cannot reach $w$.

At the witness (3), every denominator is strictly negative by (4). All summands in (5) therefore have the same phase $u(-1)^{\ell-1}$ and positive magnitude. In particular

$$
\alpha(H_0)\ne0.
\tag{6}
$$

For general diagonal couplings on (2), (5) is a rational function. Its denominator is nonzero wherever the chosen doublet is isolated. Equation (6) shows that its numerator does not vanish identically on (2). Thus, after excluding one further proper algebraic subset, a generic diagonal crossing has $\alpha(K)\ne0$.

There are two independent complex quadratures. Replace one Majorana in $Q_1$ by its companion in the same mode and call the resulting Hermitian quartic $Q_1'$, choosing its overall real sign freely. It flips the same block and commutes with every $Q_b$, $b\ge2$. Its path matrix element differs by a fixed phase $\pm i$. Therefore, after a fixed phase choice for $w$, perturbations $xQ_1+yQ_1'+\sum_{b\ge2}t_bQ_b$ have leading off-diagonal entry

$$
\boxed{
\alpha_0(K)(x+i\varepsilon y)\prod_{b=2}^\ell t_b,
\qquad \alpha_0(K)\in\mathbb R\setminus\{0\},\quad\varepsilon\in\{\pm1\}.
}
\tag{7}
$$

The coupling order $\ell=\lceil r/4\rceil$ is the minimum possible number of quartic perturbations for an occupation difference of size $r$. This explicitly resolves the first-order zero off-diagonal compression when $r\ge6$.

## No hypersurface degeneracy near a generic diagonal crossing

Fix one of the generic diagonal crossings just described, with only the chosen twofold eigenvalue repeated. Let $P$ project onto the two occupation states and $Q=I-P$. Use $\delta D_0$ as one coefficient coordinate and denote all remaining coefficient variations by $v\in\mathbb R^{M-1}$. For real $e$ near $E_0$, define the analytic Hermitian Schur effective matrix

$$
K(e,\delta,v)
=PHP+PHQ(e-QHQ)^{-1}QHP.
\tag{8}
$$

The bath inverse exists in a neighborhood of the crossing. A repeated eigenvalue in this isolated cluster is equivalent to $K(e,\delta,v)=eI_2$.

The two scalar equations

$$
\tfrac12\operatorname{Tr}K-e=0,
\qquad
\tfrac12(K_{zz}-K_{ww})=0
$$

have an invertible Jacobian in $(e,\delta)$ at the crossing: the first derivative in $e$ is $-1$, and the second derivative in $\delta$ is $1$. The implicit function theorem gives analytic functions $e(v),\delta(v)$. The remaining degeneracy condition is the single complex equation

$$
h(v):=K_{zw}(e(v),\delta(v),v)=0.
\tag{9}
$$

The virtual coefficient (7) survives this substitution. Along the selected block-flip directions, the energy and diagonal retunings begin at second order, while reaching the other occupation state still requires every block flip. Such retunings cannot alter the first degree-$\ell$ coefficient. Hence $h$ is not identically zero.

At least one real component of $h$ is therefore a nonzero real-analytic function on the $(M-1)$-dimensional implicit surface. Its zero set has dimension at most $M-2$. Other eigenvalues remain simple after shrinking the neighborhood. Consequently

$$
\boxed{
\dim\{J:\ H(J)\text{ has a repeated selected eigenvalue}\}\le M-2
\quad\text{locally near every such generic diagonal crossing.}
}
\tag{10}
$$

This is a local statement in the full quartic coefficient space, not merely in the diagonal subfamily or a chosen small perturbation slice.

The convex Lipschitz Hessian measure estimate from [the ten-Majorana record](ten-majorana-degeneracy.md) gives mass at most $CL a^{M-1}$ to a ball of radius $a$. The degeneracy set is semialgebraic, and (10) makes its $(M-1)$-dimensional Hausdorff measure zero locally. Thus every singular Ky Fan Hessian measure vanishes in this neighborhood. In particular, a rank-one first-order compression at an occupation crossing does not itself produce singular curvature.

## Nearby rank three points

The two quadratures in (7) provide a stronger nearby witness. Fix small nonzero $t_2,\ldots,t_\ell$ and set $x=y=0$. The resulting Hamiltonian preserves every occupation in $B_1$, so the two continued states lie in distinct invariant subspaces. Their off-diagonal entry is exactly zero. Retuning $\delta$ makes their energies equal.

At these actual degeneracy points, derivatives in $x,y$ have independent real and imaginary off-diagonal components, with leading magnitude $|\alpha_0\prod_{b\ge2}t_b|$. The diagonal derivative remains nonzero. For a generic sufficiently small common size of the $t_b$, the full traceless two-state derivative therefore has rank three. Such points approach the original crossing as the block couplings tend to zero. This does not upgrade the whole germ in (10) to codimension three; the theorem only needs codimension at least two to eliminate local singular Hessian mass.

## An exact six occupation example

For $S=\{1,\ldots,6\}$, choose spectator mode $7\in T$ and take

$$
D_0=Z_1Z_7,\qquad
Q_x=-\gamma_1\gamma_3\gamma_5\gamma_7,\qquad
Q_y=-\gamma_2\gamma_3\gamma_5\gamma_7,\qquad
R=-\gamma_{10}\gamma_{11}\gamma_{13}\gamma_{14}.
$$

Let $u$ be the vacuum, $v$ the state with the first six occupations flipped, and let $F,G$ flip respectively $\{1,2,3,4\}$ and $\{5,6\}$. On the invariant four-state space $(u,F,G,v)$, after compatible phase choices,

$$
Q_x=-X_A,\quad Q_y=-Y_A,\quad R=X_B,\quad D_0=Z_A,
\quad H_0=E_0+8(I-Z_AZ_B),
\quad E_0=-15-\binom{|T|}{2}.
$$

Both intermediate denominators are $-16$. Thus $H_0+hD_0+xQ_x+yQ_y+zR$ has the second-order effective low block

$$
\left[E_0-\frac{x^2+y^2+z^2}{16}\right]I
+h\sigma_z+\frac{xz}{8}\sigma_x+\frac{yz}{8}\sigma_y.
$$

There is an exact version. For $0<|z|<1$, $H_0+zR$ retains an isolated ground doublet at $E_0+8-s$, where $s=\sqrt{64+z^2}$. In a suitable orthonormal basis of that doublet,

$$
\boxed{
P_zD_0P_z=\sigma_z,
\qquad
P_zQ_xP_z=\frac zs\sigma_x,
\qquad
P_zQ_yP_z=\frac zs\sigma_y.
}
\tag{11}
$$

The derivative determinant is $(z/s)^2>0$. This supplies explicit genuine rank-three degeneracy points next to the rank-one crossing used in the earlier obstruction. The ground doublet stays isolated because the unperturbed positive-sector gap is at least four and $\|zR\|<1$.

## Remaining global issue

The argument covers a relatively open dense set on every diagonal pair-crossing hyperplane and proves that their nearby degeneracy germs carry no singular curvature. It also gives the exact virtual order and both off-diagonal quadratures for arbitrarily large occupation differences.

It does not prove that every codimension-one component of the full quartic degeneracy set intersects one of these neighborhoods. General nondiagonal degenerate eigenvectors need not admit the block-flip path organization or the one-sign denominator witness used here. Therefore the global masses $\sigma_r$ for $N\ge18$ remain unresolved, and no estimate on exact eigenstate local amplitudes follows from this local geometric result alone.
