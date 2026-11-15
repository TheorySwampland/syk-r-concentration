# Multiple quartic pivots and sector-local averaging

Date: 2026-11-15. Status: the four-sector Gaussian decomposition, a quantitative regular-region bound, and the maximal scope of complete-orbit pairing are derived, pending independent review. Balanced critical neighborhoods still require a higher-order estimate.

## Four actual joint sectors

Write
\[
Z_a=-i\gamma_{2a-1}\gamma_{2a},\qquad a=1,2,3,
\]
and choose the commuting quartic pivots
\[
P=Z_1Z_2=Q_{1234},\qquad
Q=Z_1Z_3=Q_{1256},\qquad
R=PQ=Z_2Z_3=Q_{3456}.
\]
Their group is \(G=\{I,P,Q,R\}\). Let \(\chi=(s,t)\in\{\pm1\}^2\) label the four joint sectors of \(P,Q\), each of dimension \(D/4\).

The three independent Gaussian pivot coefficients produce sector shifts

\[
t_\chi=M^{-1/2}(sJ_P+tJ_Q+stJ_R),
\qquad M=\binom N4.
\]

These shifts satisfy
\[
\sum_\chi t_\chi=0,\qquad
\mathbb E(t_\chi t_{\chi'})
=M^{-1}(4\delta_{\chi\chi'}-1).
\tag{1}
\]
They are traceless sector shifts, not four independent scalar potentials.

There is nevertheless actual quartic noise supported independently in each sector. For \(u>6\), consider the eight supports consisting of one index from each pair
\(\{1,2\},\{3,4\},\{5,6\}\), together with \(u\).
Multiplication by \(P\) flips the choices in the first two pairs; multiplication by \(Q\) flips the first and third. Thus the eight supports split into two complete orbits of four quartics.

Choose the phases of one orbit as \(A_g=A_0P_g\), \(g\in G\). This only changes signs of independent standard Gaussian coefficients. Its contribution is
\[
M^{-1/2}A_0\sum_{g\in G}J_gP_g.
\]
The normalized Walsh transform
\[
g_\chi=\frac12\sum_{g\in G}\chi(g)J_g
\]
is orthogonal, so the four \(g_\chi\) are independent standard Gaussians. The orbit contribution in sector \(\chi\) is
\[
\frac2{\sqrt M}g_\chi A_0|_\chi.
\]

Different orbits and different outside indices use disjoint original coefficients. Hence there are \(2(N-6)\) independent Gaussian directions in each joint sector, independent across all four sectors and independent of the remaining coefficient families.

## Explicit sector operator

Put \(n=N-6\), which is even. A joint sector is naturally isomorphic to the full spinor space of these \(n\) outside Majoranas, of dimension \(2^{n/2}=D/4\). Indeed, fixing \(Z_1Z_2=s\) and \(Z_1Z_3=t\) leaves the sign of \(Z_1\), while total positive parity ties that sign to the outside parity.

Let \(\Gamma_u\) be the restriction of \(Q_{135u}\) to the joint sector. The \(\Gamma_u\), \(u>6\), are Hermitian Clifford generators. If \(C\) denotes outside chirality, the second orbit representative \(Q_{235u}\) restricts, up to a fixed sector sign, to \(iC\Gamma_u\). Therefore the independent sector noise is

\[
W_\chi=
\frac2{\sqrt M}\sum_{u>6}
\left(
a_{\chi,u}\Gamma_u+
b_{\chi,u}\,iC\Gamma_u
\right),
\tag{2}
\]

with all \(a_{\chi,u},b_{\chi,u}\) independent standard Gaussians.

The two families in (2) each anticommute internally. A generator \(\Gamma_u\) commutes with \(iC\Gamma_v\) when \(u\ne v\), and anticommutes when \(u=v\).

All other quartics remain in the Hamiltonian. Some give shared diagonal-sector matrices and others couple the four sectors. They are independent of the Gaussian variables displayed in (1)–(2); no arbitrary remainder is substituted for their actual law.

## A quantitative averaging bound outside balanced flatness

For a normalized full eigenvector \(\psi\), write
\[
p_\chi=\|\Pi_\chi\psi\|^2,\qquad
\psi_\chi=p_\chi^{-1/2}\Pi_\chi\psi
\]
when \(p_\chi>0\), and set terms involving \(p_\chi^2\) to zero when \(p_\chi=0\). Define the conditional sector expectation norm

\[
F_\chi(\psi_\chi)^2
=\sum_{u>6}
\left(
|\langle\Gamma_u\rangle_{\psi_\chi}|^2+
|\langle iC\Gamma_u\rangle_{\psi_\chi}|^2
\right).
\]

The squared eigenvalue gradient in just the three pivot coordinates and the independent sector coordinates (2) is exactly

\[
\|\nabla_{\mathrm{selected}}\lambda\|^2
=\frac1M\,\mathcal B(\psi),
\]

where

\[
\boxed{\quad
\mathcal B(\psi)=
4\sum_\chi p_\chi^2-1+
4\sum_\chi p_\chi^2F_\chi(\psi_\chi)^2.
\quad}
\tag{3}
\]

The first term is Walsh Parseval:
\[
\langle P\rangle^2+\langle Q\rangle^2+\langle R\rangle^2
=4\sum_\chi p_\chi^2-1.
\]
The second term follows directly from the variance factor \(4/M\) in (2). Formula (3) is pointwise at simple eigenvalues and does not require an eigenvector independent of the selected coefficients.

Let \(I\) be an interval and \(\kappa>0\). Count only eigenvalues whose eigenvector satisfies \(\mathcal B(\psi_j)\ge\kappa\). Then

\[
\boxed{\quad
\frac1D\mathbb E
\sum_j\mathbf1_{\{\lambda_j\in I\}}
\mathbf1_{\{\mathcal B(\psi_j)\ge\kappa\}}
\le
\frac{(3+2n)\sqrt{3+8n}\,\sqrt M}
{\sqrt{2\pi\kappa}}\,|I|,
\qquad n=N-6.
\quad}
\tag{4}
\]

This estimate is uniform in every conditioned remaining coefficient. It is an actual partial Wegner bound, not a claim that the exceptional eigenvalues can be omitted from the full density.

To prove (4), there are \(m=3+8n\) selected independent standard Gaussian coordinates, and the gradient norm is at least \(\sqrt{\kappa/M}\) on the counted set. Select a coordinate derivative of magnitude at least \(\sqrt{\kappa/(Mm)}\) and use one-dimensional coarea on that measurable set.

The pivot coefficient matrices have rank \(D\). Each of the \(8n\) sector-supported matrices has rank \(D/4\). Their rank sum is \((3+2n)D\). Along one coordinate, the characteristic determinant has degree at most that coefficient rank, except at finitely many energies where it may be identically zero; those energies do not affect coarea. The scalar Gaussian density is bounded by \(1/\sqrt{2\pi}\). Summing the root counts yields (4).

The full SYK spectrum is almost surely simple, so the eigenvector choice causes no ambiguity in the unconditional expectation. The conditional statement also permits persistent multiplicity for a special fixed remainder: at almost every differentiability point of the ordered eigenvalues, all selected coefficient compressions on a persistent cluster are scalar, so (3) agrees with the branch gradient for any vector in that cluster. The coarea restriction is applied directly to a measurable subset of eigenvalue branches; it is not inserted as a cutoff in a Gaussian integration-by-parts identity.

### What the exceptional set must satisfy

If \(0<\kappa\le1/16\) and \(\mathcal B(\psi)<\kappa\), then
\[
\sum_\chi(p_\chi-\tfrac14)^2<\kappa/4,
\qquad p_\chi>\frac18,
\]
and
\[
\sum_\chi F_\chi(\psi_\chi)^2<16\kappa.
\tag{5}
\]

Thus the remaining count comes from eigenvectors that are simultaneously close to four-way balance and separately close to flatness in all four actual sector noises. Cancellation between different sectors cannot create small gradients in these independent coordinates.

At an exact critical zero of the full coefficient pencil, (3) vanishes: all four weights are \(1/4\), and all four \(F_\chi\) vanish. These restrictions are not impossible. For example, a state of definite outside chirality has zero expectation of both odd families in (2). The certified full-quartic critical eigenstates also satisfy the selected-coordinate constraints.

## Maximal scope of complete quartic pivot groups

The pairing mechanism has a finite algebraic limit. Suppose an abelian group of commuting Hermitian Clifford monomials has rank \(r\), and every nonidentity group element is represented by an actual quartic on the target positive-parity space.

At \(N\equiv2\pmod8\), parity identification does not enlarge this possibility. Products of mutually commuting weight-four supports form a doubly-even binary code, whereas the complement of a quartic has weight \(N-4\equiv2\pmod4\). Thus a group product represented by a quartic must itself have weight four, not complementary weight \(N-4\).

Let \(C\) be the binary support code. It has dimension \(r\), and all \(2^r-1\) nonzero words have weight four. If \(a\) is the number of active coordinates, counting ones over the code gives
\[
a\,2^{r-1}=4(2^r-1),
\qquad
a=8-2^{3-r}.
\tag{6}
\]
The right side is not an integer for \(r>3\). Therefore
\[
r\le3.
\tag{7}
\]

There is also a precise form for the active coordinates. Write a generator matrix with nonzero column labels \(\alpha\in\mathbb F_2^r\), and let \(n_\alpha\) be their multiplicities. Fourier inversion of the constant-weight condition gives
\[
n_\alpha=2^{3-r}
\quad\text{for every nonzero }\alpha.
\tag{8}
\]

Thus rank one uses four copies of the single column, rank two uses two copies of each of three columns, and rank three uses one copy of each of seven columns.

## Classifying complete quartic noise orbits

A Gaussian multiplication orbit gives noise supported independently in each joint sector only when every member of the orbit remains quartic. Consider an affine support coset \(a+C\). Its words all have weight four exactly when the weight is constant as the codeword varies.

For each nonzero column label \(\alpha\), the corresponding Fourier coefficient of this weight function is proportional to
\[
\sum_{i:\,\mathrm{column}(i)=\alpha}(-1)^{a_i}.
\]
It must vanish. Combining this condition with (8) gives the complete classification:

| Pivot-group rank | Number of joint sectors | Complete quartic coset |
| ---: | ---: | --- |
| 1 | 2 | Choose two of the four active coordinates and two outside coordinates. |
| 2 | 4 | Choose one coordinate from each of the three active pairs and one outside coordinate. |
| 3 | 8 | None: each column label occurs once, so its signed sum cannot vanish. |

The first row recovers the overlap-two pairing in [paired quartic averaging](paired-quartic-averaging.md). It gives \(3\binom{N-4}{2}\) independent sector directions. The second row is exactly the two complete orbits per outside index used in (2), giving \(2(N-6)\) independent directions per sector.

The absence in the third row is stronger than failure of a particular choice of representatives. There is no nonzero quartic operator supported in just one of the eight joint sectors. Such an operator would have to be a simultaneous eigenvector of multiplication by every pivot. In the orthogonal Clifford basis, multiplication permutes its support monomials, so any nonzero coefficient would require a complete quartic orbit. No such orbit exists.

Consequently increasing the number of closed quartic pivots gives the hierarchy
\[
\text{two sectors with }O(N^2)\text{ independent sector noise},
\quad
\text{four sectors with }O(N)\text{ noise},
\quad
\text{eight sectors with no sector-local quartic noise}.
\]

This statement concerns exact single-sector support inside the quartic coefficient space. It does not exclude useful correlated noise across several sectors, or a method based on pivots whose higher products leave the quartic space.

## Remaining balanced-root problem

Equation (4) controls the actual spectral count away from a quantified balanced-flat set, with a polynomial finite-\(N\) constant. Equations (6)–(8) explain why iterating the same independent-sector pairing cannot provide arbitrarily many local scalar or matrix directions.

Taking more pivot groups does not yield a uniform first-order lower bound: the [Golay and Reed–Muller simple critical-zero families](rm32-rank-lift.md) are flat for every quartic, and therefore balanced for every such pivot system. Those actual critical strata require a second- or higher-order argument.

The remaining task is to bound the contribution of the set in (5), including its interaction with the shared remainder and intersector couplings. The present coarea estimate does not establish that contribution, and no global finite-density conclusion follows yet.
