# Mobility-wedge factorial density

Date: 2026-11-15. Status: an exact multi-level Gaussian-sphere Rice identity and a uniform determinant-weighted density bound, pending independent review. The bound applies to the uncut residual projection. It does not control the linear off-diagonal mobility in the mixed-half-plane contact.

## Result

Use \(H(J)=M^{-1/2}\sum_AJ_AQ_A\), \(M=\binom N4\), \(D=2^{N/2-1}\), and a deterministic eigenvalue Lipschitz constant
\[
\|\nabla_J\lambda_i\|\le L_N\le C\frac N{\sqrt M}=O(N^{-1}).
\]
Let \(B(J)\) be any measurable real symmetric coefficient contraction, \(0\le B\le I\); in particular, \(B=Q_4\) is allowed without a normalization cutoff. For a tuple \(I=(i_1,\ldots,i_r)\) of distinct eigenvalue labels, define
\[
K_I=(\langle\nabla\lambda_{i_a},\nabla\lambda_{i_b}\rangle)_{a,b=1}^r,
\qquad
K_I^B=(\langle\nabla\lambda_{i_a},B\nabla\lambda_{i_b}\rangle)_{a,b=1}^r.
\]
Fix \(1\le r\le\min(M,D)\), and write \((D)_r=D(D-1)\cdots(D-r+1)\). The factorial measures
\[
\begin{aligned}
\omega_r(d\boldsymbol E)&=\mathbb E\sum_{I\ \mathrm{distinct}}
\sqrt{\det K_I}\,\delta_{\lambda_I}(d\boldsymbol E),\\
\kappa_r^B(d\boldsymbol E)&=\mathbb E\sum_{I\ \mathrm{distinct}}
\det K_I^B\,\delta_{\lambda_I}(d\boldsymbol E)
\end{aligned}
\]
are absolutely continuous and obey
\[
\boxed{\qquad
\omega_r(\boldsymbol E)\le\frac{(D)_r}{(2\pi)^{r/2}},
\qquad
\kappa_r^B(\boldsymbol E)\le
\frac{L_N^r(D)_r}{(2\pi)^{r/2}}
\quad\text{almost everywhere}.
\qquad}
\tag{1}
\]
For two levels, this is the explicit bound
\[
\mathbb E\sum_{i\ne j}
\bigl(K_{ii}^BK_{jj}^B-(K_{ij}^B)^2\bigr)
\delta_{(\lambda_i,\lambda_j)}(dE\,dF)
\le\frac{L_N^2D(D-1)}{2\pi}\,dE\,dF
\le C\frac{D^2}{N^2}\,dE\,dF.
\tag{2}
\]
No continuity on the collision hyperplanes, or distinguished value of this density there, is asserted.

## Gaussian sphere

Take \(r+1\) independent standard Gaussian coefficient vectors \(J_0,\ldots,J_r\), and set
\[
J(n)=\sum_{a=0}^rn_aJ_a,\qquad n\in S^r.
\tag{3}
\]
For each fixed \(n\), choose an orthonormal basis \(e_1,\ldots,e_r\) of its tangent space. The vectors
\[
J(n),\qquad X_b=\sum_{a=0}^r(e_b)_aJ_a,\quad b=1,\ldots,r,
\]
are independent standard Gaussians. For the level map
\(F_I(n)=(\lambda_{i_1}(J(n)),\ldots,\lambda_{i_r}(J(n)))\), its tangent derivative has entries
\[
(D_{S^r}F_I)_{ab}=\nabla\lambda_{i_a}(J(n))\cdot X_b.
\]
Conditional on \(J(n)\), its columns are independent centered Gaussian vectors with covariance \(K_I\). Hence
\[
\mathbb E\bigl[|\det D_{S^r}F_I|\mid J(n)\bigr]
=c_r\sqrt{\det K_I},
\qquad
c_r=\frac{2^{r/2}\Gamma((r+1)/2)}{\sqrt\pi}.
\tag{4}
\]
The constant follows by Gram–Schmidt on an \(r\)-by-\(r\) standard Gaussian matrix: its absolute determinant is a product of independent chi variables of dimensions \(r,r-1,\ldots,1\), whose mean product telescopes. In particular \(c_1=\sqrt{2/\pi}\) and \(c_2=1\).

## Algebraic encounter count

For distinct real target energies \(E_1,\ldots,E_r\), every regular simple-spectrum solution of \(F_I(n)=\boldsymbol E\) satisfies
\[
p(n,E_a)=0,\quad a=1,\ldots,r,
\qquad n_0^2+\cdots+n_r^2=1,
\]
where
\[
p(n,E)=\det\left(\sum_{a=0}^rn_aH(J_a)-EI\right).
\]
The degrees of the original characteristic-polynomial equations are at most \(D\). A sharper count uses their successive divided differences in the distinct energy arguments:
\[
p(n,E_1),\quad p(n)[E_1,E_2],\quad\ldots,\quad p(n)[E_1,\ldots,E_r].
\]
Their common zero set is unchanged, while their degrees in \(n\) are at most
\[
D,\ D-1,\ \ldots,\ D-r+1.
\]
Indeed the degree-\(k\) homogeneous elementary symmetric function of \(H(n)\) multiplies a power of \(E\) of degree \(D-k\), and a divided difference of order \(a-1\) annihilates the terms with \(D-k<a-1\).

Bézout's bound, including the sphere equation of degree two, therefore gives
\[
\#\{\text{regular simple-spectrum encounters at }\boldsymbol E\}
\le2(D)_r.
\tag{5}
\]
A regular tangent level encounter is a nonsingular isolated solution of this polynomial system: the derivatives of each characteristic equation at its simple eigenvalue are nonzero multiples of the corresponding eigenvalue derivatives. The bound for such solutions is valid even if other components of the algebraic zero set have positive dimension. One may perturb the polynomial system generically and preserve any finite collection of its nonsingular isolated solutions before applying the usual projective Bézout count.

At every fixed \(n\), the parity-block spectrum is simple with probability one, by the diagonal quartic discriminant witness in [spectral Dirichlet energy](spectral-dirichlet-energy.md). Fubini shows that the exceptional parameter set has sphere measure zero almost surely. The level maps are Lipschitz, so that exceptional set has zero \(r\)-dimensional image measure. Area/coarea therefore permits (5) for almost every target \(\boldsymbol E\), which is all that the density bound requires. Coincident target energies form another Lebesgue-null set.

## Rice and projected determinant

Apply the area formula to each level map on \(S^r\), sum over distinct labels, and use (4). This gives the measure identity
\[
|S^r|c_r\,\omega_r(\boldsymbol E)
=\mathbb E\,n_{\boldsymbol E},
\tag{6}
\]
where \(n_{\boldsymbol E}\) counts regular encounters, summed over the ordered label tuples. At a simple spectrum and distinct target energies there is exactly one such tuple for a given parameter point. Since
\[
|S^r|c_r=2(2\pi)^{r/2},
\]
equation (5) proves the first bound in (1).

Because \(0\le K_I^B\le K_I\), determinant monotonicity and the Lipschitz bound imply
\[
\det K_I^B\le\det K_I
\le L_N^r\sqrt{\det K_I}.
\tag{7}
\]
The last step is Hadamard's inequality \(\sqrt{\det K_I}\le\prod_a\|\nabla\lambda_{i_a}\|\le L_N^r\). Equations (6)–(7) prove the second assertion of (1), including absolute continuity. The argument differentiates no entry of \(B\), so measurability and the contraction property suffice.

There is also an exact weighted-root version. Set \(\beta_I=\det K_I^B/\det K_I\) where the denominator is positive, and zero otherwise. The conditional second determinant moment is
\[
\mathbb E\bigl[(\det D_{S^r}F_I)^2\mid J(n)\bigr]=r!\det K_I.
\]
Applying area once more gives, almost everywhere,
\[
\boxed{\qquad
\kappa_r^B(\boldsymbol E)=\frac1{|S^r|r!}
\mathbb E\sum_{F_I(n)=\boldsymbol E}
\beta_I(J(n))\,|\det D_{S^r}F_I(n)|.
\qquad}
\tag{8}
\]
For \(r=1\), this recovers the weighted Gaussian-circle identity. For \(r\ge2\), continuity of the weighted root sum would require an additional treatment of multiparameter eigenvalue degeneracy and critical-value behavior. No such continuity assertion is used here.

## Microscopic consequence and limitation

For intervals \(I,J\), equation (2) implies
\[
\mathbb E\sum_{i\ne j}\mathbf1_I(\lambda_i)\mathbf1_J(\lambda_j)
\bigl(K_{ii}^BK_{jj}^B-(K_{ij}^B)^2\bigr)
\le\frac{L_N^2D(D-1)}{2\pi}|I|\,|J|.
\tag{9}
\]
When both intervals have length of order \(D^{-1}\), the right side is \(O(N^{-2})\). This bounds a weighted two-level coincidence statistic for the actual uncut residual covariance.

The weight in (9) measures the squared area spanned by two projected eigenvalue gradients. It vanishes when those gradients are collinear, even if \(|K_{ij}^B|=\sqrt{K_{ii}^BK_{jj}^B}\) is maximal. The mixed-half-plane contact instead contains \(K_{ij}^B\) linearly. Thus a determinant upper bound supplies no estimate for that term. A rank-one pair of mobility vectors is an exact algebraic example of this obstruction; such compressed residual frames already occur in [residual contact](residual-contact.md).

Even an additional local lower bound \(\det K_I^B\gtrsim a_N^2/D^2\) would turn (9), on microscopic intervals, only into an unweighted factorial-count bound of order \(D^2/(a_N^2N^2)\). That still loses an exponential factor. The Gaussian-sphere count is therefore a rigorous multi-level mobility estimate, but neither a microscopic level-repulsion theorem nor the required unitary contact comparison.

## Source

* [Weighted density circle](weighted-density-circle.md): the one-level angular method and the deterministic eigenvalue Lipschitz bound.
* [Spectral Dirichlet energy](spectral-dirichlet-energy.md): generic simplicity and the mobility interpretation of eigenvalue gradients.
* [Residual contact](residual-contact.md): actual examples showing that compressed residual covariance need not be isotropic on a selected pair.

The sphere identity, divided-difference degree reduction, and determinant comparison above are analytic derivations. No numerical calculation was used.
