# Vandermonde determinant of a projected power

Date: 2026-10-27. Author: Lacia research team.

Status: for every $p\ge2$, the determinant of the primitive square-map differential along the projected-power family is a scalar multiple of an explicitly determined power of the Vandermonde product. The scalar is not proved nonzero. An elementary singular-Dunkl identity is also established for the same family. These results do not give an invertible multiplier or prove dominance.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank computation is used. This concerns the actual map in the [primitive deletion criterion](20261027-primitive-deletion-square-map.md).

## Projected-power family

Let

$$
m=3p-1,\qquad
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
f=\sum_i\partial_{z_i},\qquad
\ell=\sum_i z_i,
$$

and put

$$
V=P_p(T)=\ker(f|_{T_p}),\qquad
W=T_{2p},\qquad
d=\dim V=\dim W=\binom{3p-1}{p-1}.
$$

Use the coefficient inner product on each degree and let $\pi_p:T_p\to V$ be orthogonal projection. For weight parameters $a=(a_1,\ldots,a_m)$, define

$$
A(a)=\sum_i a_i z_i,\qquad
h(a)=\pi_p(A(a)^p),\qquad
M(a):V\to W,\quad k\mapsto h(a)k.
\tag{1}
$$

All products in (1) take place in the Boolean algebra $T$. The map $h$ is homogeneous of degree $p$ in the weights and is equivariant under simultaneous permutation of variables and weights.

If a primitive polynomial $g\in V$ is evaluated as its ordinary multilinear representative, then

$$
\boxed{\langle h(a),g\rangle=p!\,g(a).}
\tag{2}
$$

Indeed, the coefficient of $z_S$ in $A(a)^p$ is $p!\prod_{i\in S}a_i$, and orthogonal projection may be removed when pairing with $g$. In particular, $h(a)$ is the reproducing vector for evaluation on $V$, up to $p!$. It is invariant under simultaneous translation of all weights because $fg=0$ implies $g(a+t\mathbf1)=g(a)$.

For pairwise distinct weights, $h(a)\ne0$: any product of $p$ differences on disjoint pairs is a primitive polynomial with nonzero evaluation there.

## Reflection multiplicity defect

Fix a transposition $\sigma=(i\ j)$. On the hyperplane $a_i=a_j$, the vector $h(a)$ is fixed by $\sigma$, so $M(a)$ intertwines the $\sigma$ actions on $V$ and $W$.

On the permutation module $T_r$, the negative eigenspace of a transposition has dimension

$$
\dim T_r^- =\binom{m-2}{r-1}.
\tag{3}
$$

Each negative eigenvector pairs the two monomials obtained by adjoining exactly one of $i,j$ to an $(r-1)$-subset of the remaining variables. The orthogonal Lefschetz decomposition $T_p=V\oplus\ell T_{p-1}$ gives

$$
\dim V^- =\binom{m-2}{p-1}-\binom{m-2}{p-2}.
$$

Complementation identifies $W$ with $T_{p-1}$ as a permutation representation, so

$$
\dim W^- =\binom{m-2}{p-2}.
$$

Their difference is

$$
\boxed{
\kappa_p=\dim V^- -\dim W^-
=\frac1{p-1}\binom{3p-3}{p-2}
=\frac1{2p-1}\binom{3p-3}{p-1}.
}
\tag{4}
$$

Thus $M(a)$ has kernel dimension at least $\kappa_p$ along each reflection hyperplane $a_i=a_j$. This is a representation-theoretic defect, independent of the other weights.

## Determinant saturation

Fix constant bases of $V$ and $W$ and set $D_p(a)=\det M(a)$. Its degree is $pd$ unless it is identically zero. For each pair $i<j$,

$$
(a_i-a_j)^{\kappa_p}\mid D_p(a).
\tag{5}
$$

For completeness, localize at the prime $(a_i-a_j)$. This gives a discrete valuation ring. The reduction of $M(a)$ has rank at most $d-\kappa_p$ by (4), so at least $\kappa_p$ of its invariant factors have positive valuation. Its determinant is therefore divisible by the indicated power. The assertion is automatic if the determinant is zero.

The distinct linear factors $a_i-a_j$ are relatively prime, and their forced total degree exactly fills the determinant degree:

$$
\binom m2\kappa_p
=p\binom{3p-1}{p-1}=pd.
\tag{6}
$$

Writing $\Delta(a)=\prod_{i<j}(a_i-a_j)$, one obtains the exact polynomial identity

$$
\boxed{D_p(a)=c_p\,\Delta(a)^{\kappa_p}}
\tag{7}
$$

for a scalar $c_p\in\mathbb C$ depending on the fixed bases and normalization. Zero is allowed. Consequently either every pairwise-distinct configuration gives an invertible multiplier in this family, or none does. Determining which alternative holds is precisely the unresolved nonvanishing of $c_p$.

The degree calculation does not prove that the determinant polynomial is nonzero. Nor does the fact that the vectors $h(a)$ span $V$ exclude containment of the whole projected-power family in a nonlinear determinant locus.

## Elementary Dunkl identity

Let $g(a)$ be any multilinear harmonic polynomial of degree $p$. With $s_{ij}$ acting by permutation of the weight variables, multilinearity gives

$$
\frac{g-s_{ij}g}{a_i-a_j}
=\partial_i g-\partial_j g+(a_i-a_j)\partial_i\partial_jg.
\tag{8}
$$

Summing over $j\ne i$, using $\sum_j\partial_jg=0$, and then using Euler's identity on $\partial_i g$, yields

$$
\sum_{j\ne i}\frac{g-s_{ij}g}{a_i-a_j}
=(m-p+1)\partial_i g=2p\,\partial_i g.
$$

Hence

$$
\boxed{
\left(\partial_i-\frac1{2p}\sum_{j\ne i}\frac{1-s_{ij}}{a_i-a_j}\right)g=0.
}
\tag{9}
$$

The apparent quotients in (8)--(9) are polynomials. Applying the reproducing identity (2) gives the vector version

$$
\partial_i h(a)
=\frac1{2p}\sum_{j\ne i}\frac{h(a)-\rho_V(s_{ij})h(a)}{a_i-a_j}.
\tag{10}
$$

Equivariance of multiplication then gives

$$
\partial_iM(a)
=\frac1{2p}\sum_{j\ne i}
\frac{M(a)-\rho_W(s_{ij})M(a)\rho_V(s_{ij})}{a_i-a_j}.
\tag{11}
$$

This is an exact differential identity for the actual matrix. It has a simultaneous left-and-right conjugation term. It has not been converted into separate source and target transport equations proving nonvanishing or constant rank.

## Boolean evaluation correction

A proposed simplification using compressed number operators does not eliminate the unknown scalar. Let $N_i=z_i\partial_{z_i}$ on $T_p$, and $N_i^P=\pi_pN_i|_V$. Since $fN_i g=\partial_i g$ and $\partial_i g$ is primitive of degree $p-1$,

$$
N_i^P g=N_i g-\frac1{p+1}\ell\,\partial_i g.
$$

The multiplication by $\ell$ here is Boolean. Its evaluation is

$$
(\ell\,\partial_i g)(a)
=\left(\sum_j a_j\right)\partial_i g(a)
-\sum_j a_j^2\partial_i\partial_jg(a).
$$

Self-adjointness and (2) therefore give

$$
\boxed{
N_i^P h(a)
=\left(a_i-\frac{\sum_j a_j}{p+1}\right)\partial_i h(a)
+\frac1{p+1}\sum_j a_j^2\partial_i\partial_jh(a).
}
\tag{12}
$$

Omitting the second-derivative term would incorrectly treat Boolean multiplication as ordinary polynomial multiplication. In particular, the resulting reciprocal-weight kernel construction is invalid. Equation (12) is compatible with the translation invariance of $h(a)$.

## Remaining scalar

The family (1) reduces a possible explicit full-rank witness to the single scalar $c_p$ in (7). The reflection argument and the singular-Dunkl identity are complete, but neither evaluates that scalar.

One leading-weight degeneration can be stated explicitly. Delete $z_m$, write $U=T_{3p-2}$, and set $b=\ell_U-pz_m$. The primitive branching is

$$
P_p(T)=P_p(U)\oplus bP_{p-1}(U).
$$

The coefficient of $a_m$ in $h(a)$ is a nonzero fixed scalar times $bg$, where $g$ is the projected $(p-1)$st power in $U$. This follows by differentiating the reproducing identity on the two displayed summands. For $k=x+by$, with $x\in P_p(U)$ and $y\in P_{p-1}(U)$, literal multiplication gives

$$
(bg)(x+by)
=\ell_Ugx+\ell_U^2gy
-pz_m\bigl(gx+2\ell_Ugy\bigr).
$$

Consequently its kernel equations are precisely

$$
gx+2\ell_Ugy=0,\qquad \ell_U^2gy=0.
\tag{13}
$$

These retain coupled primitive degrees. No identification of the ensuing Schur block with a smaller determinant of known nonzero scalar has been established.

The unprojected power does not provide a comparison witness. If every $a_i\ne0$, the weighted Boolean $\mathfrak{sl}_2$ decomposition identifies

$$
\ker(A^p:T_p\to T_{2p})
=\ker\left(\sum_i a_i^{-1}\partial_{z_i}:T_p\to T_{p-1}\right).
$$

The two lowerings $f$ and $\sum_i a_i^{-1}\partial_{z_i}$ commute. Their joint map from $T_p$ to $T_{p-1}^{\oplus2}$ consequently takes values in the kernel of a surjective compatibility map to $T_{p-2}$. Since $\dim T_p=2\dim T_{p-1}$, their common kernel has dimension at least $\dim T_{p-2}>0$. Thus $A^p$ itself always has a nonzero multiplier kernel on $P_p(T)$ when $p\ge2$; this does not imply the same for its primitive projection.

No invertible witness, forced kernel for the projected family, or dominance assertion follows from this note alone.
