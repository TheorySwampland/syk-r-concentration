# Actual residual chaos gap

Date: 2026-11-15. Status: an exact equivariant-module argument and a quantitative limitation of Gaussian smoothing, pending independent review. The fully adaptive five-direction residual frame itself has no Gaussian chaos below degree four, including after multiplication by any square-integrable invariant scalar observable. The signed microscopic contact comparison and canonical density statement remain open.

The later [five-cycle witness](remaining-coherent-mobility.md) proves that this exact degree-three removal still leaves global mobility mass at least \(cDM^{-17}\). [Regularized chaos removal](regularized-chaos-removal.md) handles the entire equivariant module through a growing degree, with an explicit centered-loop cost and low-chaos leakage, without requiring a pointwise invertible Gram matrix. Its generic smoothing estimate still does not reach the microscopic noise layer.

## Result

Use \(N=8k+2\ge18\), \(M=\binom N4\), \(D=2^{N/2-1}\), \(h=J/\sqrt M\), and the five-direction projector \(Q_4\) of [one-body control](one-body-control.md). Write

\[
q_A(z)=\tau[Q_A(H-z)^{-1}],\qquad
\mathcal F_z(J)=Q_4(J)q(z;J).
\]

Let \(\Psi(J)\) be any scalar invariant under the induced \(SO(N)\) action on the Gaussian four-form coefficients, with \(\Psi\in L^2\). Then

\[
\boxed{\qquad
\bigl(\Psi\mathcal F_z\bigr)^{[j]}=0,
\qquad j=0,1,2,3.
\qquad}
\tag{1}
\]

The same holds with \(q'(z)\) in place of \(q(z)\). The derivatives and products of a fixed number of normalized or unnormalized resolvent traces are admissible scalar multipliers at fixed nonreal sources. Invariant smooth Gram cutoffs are also admissible.

This strengthens the earlier pointwise identities \(Q_4q^{[j]}=0\). Equation (1) concerns the Gaussian chaos decomposition of the actual projected field, including multiplication by its random projector. Its proof uses the complete low-degree equivariant module; no commutation between that projector and a Gaussian chaos projection is asserted.

## Equivariant tensor calculation

Let \(V=\Lambda^4\mathbb R^N\) with its increasing-index orthonormal basis. Under \(g\in SO(N)\), the coefficient law is invariant, the positive-parity Hamiltonian transforms by the corresponding Spin conjugation, and

\[
q(z;gJ)=gq(z;J),\qquad
Q_4(gJ)=gQ_4(J)g^{-1}.
\tag{2}
\]

Each column defining the removed span is a coefficient gradient of an invariant scalar, so the second identity follows directly. The regular locus is invariant; the projector can be assigned an invariant value on its null set. The invariant scalar multiplier \(\Psi\) preserves equivariance. Gaussian chaos projection commutes with this orthogonal group action, because both the Gaussian measure and each degree are invariant.

We need the module of equivariant vector polynomials of degrees at most three, rather than only the gradients arising from the particular trace-log. Polarizing a homogeneous equivariant polynomial of degree \(j\) gives an invariant tensor on \(j+1\) copies of \(V\), symmetric in its \(j\) input slots. There are at most sixteen Majorana-index slots. Since \(N\ge18\), no orientation tensor can occur. The orthogonal invariant-tensor theorem therefore expresses the tensor as a linear combination of Kronecker pair contractions. A contraction joining two indices in the same alternating four-form vanishes. Every surviving contraction is consequently a loop-free multigraph whose vertices have degree four.

For degree zero there is no invariant vector in \(V\). For degree one there is one pairing graph, giving a scalar multiple of \(h\). For degree two there are three vertices, and all pairwise edge multiplicities must equal two. This tensor is fully symmetric: exchanging two blocks of length two has positive sign. Its covariant vector is the triangle field \(b\), up to scale.

For degree three there are four vertices. Denote the edge multiplicities from vertex zero by \(a,b,c\), where \(a+b+c=4\). The remaining degree equations force the opposite edges to have those same multiplicities. A canonical contraction tensor has the form

\[
\begin{aligned}
T_{a,b,c}(x_0,x_1,x_2,x_3)
=\sum_{A,B,C,D,E,F}
&(x_0)_{ABC}(x_1)_{ADE}\\
&\times(x_2)_{BDF}(x_3)_{CEF},
\end{aligned}
\tag{3}
\]

with block lengths

\[
|A|=|F|=a,\quad |B|=|E|=b,\quad |C|=|D|=c.
\]

All indices are summed; no orientation is attached to an edge. Internal repeated indices vanish by antisymmetry.

The Klein four subgroup of vertex permutations acts trivially on every tensor (3). Under \((01)(23)\), relabeling the contracted index blocks requires one interchange of a length-\(b\) block and a length-\(c\) block at each of the four vertices. Its total sign is

\[
(-1)^{4bc}=1.
\]

Under \((02)(13)\), the analogous reordering at each vertex moves a block of length \(a\) across blocks of total length \(b+c\). The total sign is

\[
(-1)^{4a(b+c)}=1.
\]

These two elements generate the Klein four subgroup. Every permutation in \(S_4\) is a product of an element of this subgroup and a permutation fixing vertex zero. Thus an invariant tensor that is symmetric in the three input slots is automatically symmetric in all four slots. It follows that every homogeneous cubic equivariant vector polynomial is the gradient of a scalar quartic invariant.

After symmetry in the input slots, the possible unordered multiplicity triples are

\[
(4,0,0),\quad(3,1,0),\quad(2,2,0),\quad(2,1,1).
\]

The four independent scalar invariants \(r^2,F,F_{22},Y\) identified in [pair-invariant control](pair-invariant-control.md) span this space. Wick ordering changes only lower-degree terms. Consequently every equivariant vector polynomial in the Gaussian chaoses of degrees zero through three lies pointwise in

\[
\operatorname{span}\{h,b,c,d_{22},d_F\},
\tag{4}
\]

where \(c,d_{22},d_F\) are the pure cubic fields of the previous notes. The radial cubic gradient is a scalar multiple of \(h\), so it adds no pointwise direction to (4).

## Proof of the adaptive gap

Set \(X_z=\Psi Q_4q(z)\). Equation (2) implies that its chaos projection \(X_z^{[j]}\) is an equivariant vector polynomial. For \(j\le3\), the module calculation puts that polynomial in the span (4), pointwise in \(J\). But \(Q_4q(z)\), and therefore \(X_z\), is pointwise perpendicular to that entire span. Hence

\[
\|X_z^{[j]}\|_{L^2}^2
=\mathbb E\langle X_z,X_z^{[j]}\rangle=0.
\]

This proves (1). Complex coefficients cause no change: take the Hermitian inner product and complexify the same real module. The resolvent derivative is equivariant and pointwise projected into the same orthogonal complement, so its proof is identical.

The scalar multiplier need not be independent of the spectrum, the projector, or the source. In particular, multiplication by a product of spectral traces does not regenerate any of these low chaoses. A noninvariant multiplier need not have this property.

## Actual-frame Mehler identity

Let \(J'\) be an independent standard Gaussian coefficient vector, and put

\[
J_\rho=\rho J+\sqrt{1-\rho^2}J',\qquad 0\le\rho\le1,
\quad \mathsf T_\rho f(J)=\mathbb E_{J'}f(J_\rho).
\]

For two weighted adaptive frames

\[
X=\Psi Q_4q(z),\qquad Z=\Theta Q_4q'(\zeta),
\]

where both scalar weights are invariant, the bilinear noise contact is

\[
\begin{aligned}
C(\rho)&=\mathbb E[X(J)^\top Z(J_\rho)]\\
&=\sum_{j\ge4}\rho^j\mathbb E[(X^{[j]})^\top Z^{[j]}].
\end{aligned}
\tag{5}
\]

Thus

\[
|C(\rho)|\le\rho^4\|X\|_{L^2}\|Z\|_{L^2},
\qquad
\|\mathsf T_\rho X\|_{L^2}\le\rho^4\|X\|_{L^2}.
\tag{6}
\]

In (5), \(\rho=1\) is the actual same-Hamiltonian contraction. Equation (6) concerns two correlated Hamiltonians when \(\rho<1\). It is not a comparison between the contact and its unitary target.

For smooth invariant Gram cutoffs, all Gaussian derivatives have finite fixed-order moments. The Gaussian covariance interpolation formula and the first four zero Taylor coefficients give the exact signed identity

\[
\boxed{\quad
C(1)=\frac1{3!}\int_0^1(1-\rho)^3
\mathbb E\langle D^4X(J),D^4Z(J_\rho)\rangle_{\mathrm{bil}}\,d\rho.
\quad}
\tag{7}
\]

The contraction includes the coefficient output index and four Gaussian derivative indices. One can first integrate to \(\rho<1\) and pass to one in \(L^2\), or use the smooth-cutoff derivative bounds directly. The cutoff is a scalar invariant, so it preserves (1) exactly.

Equation (7) is a fourth-derivative representation for the actual weighted residual contact. Its value still requires a signed estimate; replacing the integrand by its absolute derivative norm does not supply the unitary target.

## Regulator dependence and the remaining loss

The independent calculation in [Mehler bound](mehler-bound.md) controls the derivative of the adaptive projection itself. Normalize the five raw polynomial columns by their deterministic Gaussian \(L^2\) norms. Their chaos degrees are \(1,2,3,3,3\), so the total expected squared Hilbert–Schmidt derivative norm is exactly twelve. On a fixed well-conditioned Gram cutoff this yields an \(O(1)\) derivative energy for \(Q_4\), without a dimension factor.

For a suitable invariant cutoff \(\chi\), let \(X_z=\chi Q_4q(z)\) and \(\mu_N(z)=\mathbb E\operatorname{Im}\tau(H-z)^{-1}\), with \(\eta=\operatorname{Im}z>0\). The resulting estimates are

\[
\|X_z\|_{L^2}^2\le\frac{\mu_N(z)}\eta,
\qquad
\mathbb E\|DX_z\|_{\mathrm{HS}}^2
\le C\left(\frac{\mu_N(z)}{\eta^3}+\eta^{-2}\right).
\tag{8}
\]

At \(z=i\eta\), Jensen's inequality gives \(\mu_N(i\eta)\ge\eta/(1+\eta^2)\), so the second term in (8) is absorbed into the first when \(\eta\le1\). If \(B_\eta^2=\mu_N(i\eta)/\eta\), Gaussian spectral calculus gives

\[
\|(I-\mathsf T_\rho)X_{i\eta}\|_{L^2}
\le C B_\eta\frac{\sqrt{1-\rho}}\eta.
\tag{9}
\]

To certify a small error relative to this available envelope requires \(1-\rho=o(\eta^2)\). But the exact damping factor in (6) is then \(\rho^4=1-o(\eta^2)\). At microscopic height \(\eta\asymp D^{-1}\), the certified stability window is \(1-\rho=o(D^{-2})\), while fixed-degree damping needs a correlation change of order one. Increasing the chaos gap to \(r_N\) within this same argument would require \(r_N\eta^2\to\infty\), hence \(r_N\gg D^2\), for both useful damping and a small stability error.

This incompatibility is a statement about the available estimates, not a lower bound on actual sensitivity to Gaussian noise. Their insufficiency can also be seen directly in the chaos spectrum: a unit vector in chaos degree \(k_\eta\asymp\eta^{-2}\), with squared norm \(B_\eta^2\), satisfies the same gap and Dirichlet bounds. Its correlation is proportional to \(\rho^{k_\eta}\), concentrated in the layer \(1-\rho\asymp\eta^2\). In the unrefined bounds \(B_\eta=\eta^{-1}\), pairing amplitudes \(\eta^{-1}\) and \(\eta^{-2}\) gives contact size \(\eta^{-3}\), compatible with all those bounds. This auxiliary example is not an SYK resolvent; it shows that gap and energy bounds alone cannot improve the contact envelope or determine its value.

There is a direct microscopic measurement of the missing gain. Write \(b_N=\pi Dd_N\), with \(d_N\) bounded above and below, \(z=w/b_N\), and \(s_N(w)=\operatorname{Tr}(b_NH-w)^{-1}\). The actual residual contact is

\[
\mathcal K_N^{Q_4}(w,v)
=\frac{D^3}{a_NMb_N^3}
q(w/b_N)^\top Q_4q'(v/b_N).
\tag{10}
\]

For sources in a fixed nonreal compact set, Clifford Bessel and the scalar Ward identity imply

\[
\|q(w/b_N)\|^2\le C_K\frac{b_N^2}{D}|s_N(w)|,
\qquad
\|q'(v/b_N)\|^2\le C_K\frac{b_N^4}{D}|s_N(v)|.
\]

Consequently, for \(p\ge2\), \(\mathcal R_N=\max_r|s_N(w_r)|\), and any remaining product \(\Xi\) of \(p-2\) source traces,

\[
\boxed{\quad
\frac{\mathbb E|\mathcal K_N^{Q_4}(w_1,w_2)\Xi|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le C_{p,K}\frac{D^2}{a_NM}.
\quad}
\tag{11}
\]

The factor \(D^2/M\) is exponentially large. The actual low-chaos gap and its Mehler decay do not reduce (11) at \(\rho=1\) using only the stability estimate (9). A useful next estimate must control the signed high-chaos correlation in the near-diagonal noise layer, or otherwise show isotropy of the adaptive resolvent frame on its few spectral test vectors. Neither the complete cubic subtraction nor a fixed-\(N\) mixing statement for the invariant fiber supplies that estimate.

## Scope

The positive conclusion is the exact actual-frame and invariant-weighted chaos gap (1), together with the legitimate signed interpolation (7) and the dimension-independent adaptive derivative energy used in (8). This corrects the earlier limitation that adaptive multiplication could in principle regenerate low chaoses: the complete equivariant module rules that out here.

The negative conclusion is narrower: generic Gaussian smoothing with those estimates does not yield a microscopic residual contact gain. The noise layer of width \(D^{-2}\), the value of its signed contraction, and its comparison with the unitary contact remain uncontrolled. No new density law, canonical unfolding identity, or Sine₂ limit is proved.

The later [same-half-plane estimate](same-half-contact.md) controls the signed contact throughout this noise layer after common physical-energy averaging. The complementary [time representation](noise-resolvent-contact.md) shows why opposite-half-plane contacts retain an unknown positive long-time correlation. Neither result identifies the full fixed-center hierarchy.

## Source

* [One-body control](one-body-control.md): the complete five-direction span, its quantitative cutoffs, and the earlier projected-component closure.
* [Pair-invariant control](pair-invariant-control.md): independence of the four scalar quartic invariants.
* [Third-chaos structure](third-chaos-structure.md): the contraction-graph parametrization for scalar quartic invariants.
* [Mehler bound](mehler-bound.md): the adaptive projector Dirichlet bound and regulator estimates used in (8)–(9).
* [Quartic cavity](quartic-cavity.md): the physical-to-microscopic normalization in (10).

The new module and interpolation arguments are analytic; no numerical run was performed.
