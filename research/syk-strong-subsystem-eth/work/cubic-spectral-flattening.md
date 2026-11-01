# Spectral flattening of the cubic branch observable

Status: this note strengthens the conditional transport covariance and the rank estimate for cubic spectral defects. It does not establish a lower bound for the coupling on a resonant bath-energy window or for the proposed sum-of-squares operator. The derivations have not received independent review.

## Setup

Let $X,Y$ be the independent variance-one Hermitian cubic operators from [cubic-coupling.md](cubic-coupling.md), let $W=(i/2)[X,Y]$, and let $G$ be the independent variance-one quartic bath. Put

$$
R=W^2-I,
\qquad
\Sigma_4(A)=\binom L4^{-1}\sum_{|I|=4}\Gamma_IA\Gamma_I,
\qquad
\mathscr D=I-\Sigma_4.
$$

Use either the full normalized trace or a fixed bath-parity normalized trace. Passing between them costs only an absolute factor in the moment estimates below. Write $\mu_s$ for the exact degree-$s$ eigenvalue of $\Sigma_4$ and $\nu_L=1-\mu_6=48/L+O(L^{-2})$.

The matrix $W$ is invertible almost surely. Its determinant is a polynomial in the two Gaussian coefficient families, and it is nonzero for the explicit choice of two disjoint cubic monomials $X=\Gamma_{123}$ and $Y=\Gamma_{456}$, for which $W=iXY$ is an involution. The same argument applies within either parity sector. Thus

$$
U=\operatorname{sgn}(W),
\qquad
P_\pm=\frac{I\pm U}{2}
$$

are well defined almost surely, with $U^2=I$. These are full sign projections, rather than the separated projections at thresholds $\pm1/2$ used in [cubic-dark-transport.md](cubic-dark-transport.md).

## Growing moment order

There are absolute constants $C,c>0$ such that

$$
\boxed{\quad
\mathbb E\tau|W^2-I|^{2p}\le\left(\frac{Cp}{L}\right)^p,
\qquad 1\le p\le cL.
\quad}
$$

Here $p$ is an integer. The dependence on $p$ can be retained through the earlier proof, as follows.

The cubic operator-norm concentration gives, for every real $r\ge1$,

$$
\bigl(\mathbb E\|Q\|_{\mathrm{op}}^r\bigr)^{1/r}
\le c_0+C_0\sqrt{r/L},
$$

after enlarging the absolute constant to cover finite small $L$. Conditional on $Q$, the independent anticommutator is a Hermitian Gaussian series with variance

$$
V(Q)=\beta_LQ^2+\delta_LaI,
\qquad
0\le\beta_L\le12/L,
\quad
0\le\delta_L\le24/L,
\quad
a\le\|Q\|_{\mathrm{op}}^2.
$$

The Gaussian Schatten moment bound with constant $(2p-1)^p$, followed by cubic symmetrization, yields

$$
\mathbb E\tau|Q^2-I|^{2p},\quad
\mathbb E\tau|\{X,Y\}|^{2p}
\le\left[\frac{C_1p}{L}\left(1+\frac pL\right)\right]^p.
$$

Use the exact expansion from the preceding transport note,

$$
R=(X^2-I)Y^2+(Y^2-I)-XAY
+\frac12(XYA+AXY)-\frac14A^2,
\qquad A=\{X,Y\}.
$$

Schatten Hölder and Cauchy–Schwarz in disorder at doubled moment order control every term. The operator-norm factors have bounded $L^{O(p)}$ norm when $p\le cL$, and the defect factors contribute $(Cp/L)^{1/2}$ in normalized Schatten $2p$ norm. The finite sum only enlarges the absolute constant to its $p$th power. This proves the boxed estimate. No constant depending arbitrarily on $p$ is hidden in this version.

For every fixed $0<\delta\le1$, optimization at $p$ proportional to $L\delta^2$ gives constants $c_\delta,C_\delta>0$ with

$$
\boxed{\quad
\mathbb E\tau\mathbf1_{\{|W^2-I|>\delta\}}
\le C_\delta e^{-c_\delta L}.
\quad}
$$

For example, choose an integer $p\le\min(cL,L\delta^2/(eC))$ and apply the moment estimate divided by $\delta^{2p}$. Markov's inequality then also bounds the rank fraction by $e^{-c_\delta L/2}$ with exponentially high probability, after changing the prefactor.

The constants can be chosen uniformly in the stronger form

$$
\mathbb E\tau\mathbf1_{\{|W^2-I|>\delta\}}
\le C_2e^{-c_2L\delta^2},
\qquad 0<\delta\le1,\quad L\delta^2\ge C_3,
$$

because the same moment choice is proportional to $L\delta^2$ throughout this range.

This is an exponentially small *fraction* of the Hilbert space. Its absolute dimension can still be exponential, and the estimate does not prove $\|W^2-I\|_{\mathrm{op}}\to0$.

## The sign inherits a channel eigenrelation

The exact low-degree relation and the small quadratic component give

$$
\mathscr DW=\nu_LW+(\mu_6-\mu_2)W_2,
\qquad
\mathbb E\|W_2\|_{2,\tau}^2=O(L^{-2}).
$$

The nonlinear sign has the stronger approximation

$$
\boxed{\quad
\mathbb E\|\mathscr DU-\nu_LU\|_{2,\tau}^2=O(L^{-3}).
\quad}
$$

The proof uses a fixed polynomial, so it does not require an operator-norm bound on the defect. Define

$$
F(W)=W\left(I-\frac12R+\frac38R^2\right).
$$

There is an absolute scalar constant $C$ such that, for every real $w\ne0$,

$$
\left|\operatorname{sgn}(w)-w\left(1-\tfrac12(w^2-1)+\tfrac38(w^2-1)^2\right)\right|
\le C|w^2-1|^3.
$$

Near $w=\pm1$ this is the Taylor remainder for $(1+r)^{-1/2}$; away from these points the ratio is bounded, including as $|w|\to\infty$. Functional calculus and the sixth defect moment give

$$
\mathbb E\|U-F(W)\|_{2,\tau}^2=O(L^{-3}).
$$

Also $F(W)-W$ has Clifford degree at most $30$ and

$$
\mathbb E\|F(W)-W\|_{2,\tau}^2=O(L^{-1}).
$$

On a fixed bounded set of Clifford degrees, the multiplier $1-\mu_s$ is $O(L^{-1})$. More explicitly, $1-\mu_s=2\Pr(|I\cap S|\text{ odd})\le8s/L$. Hence

$$
\mathbb E\|\mathscr D(F(W)-W)\|_{2,\tau}^2=O(L^{-3}).
$$

Finally, $\|\mathscr D\|_{2\to2}\le2$ and the scalar inequality $|\operatorname{sgn}(w)-w|\le|w^2-1|$ gives $\mathbb E\|U-W\|_2^2=O(L^{-1})$. Apply the decomposition

$$
\mathscr DU-\nu_LU
=\mathscr D(U-F)+\mathscr D(F-W)
+(\mathscr DW-\nu_LW)+\nu_L(W-U)
$$

to obtain the result.

## Conditional covariance on almost all dark directions

Conditional on $X,Y$, define the dark-to-bright mean covariance

$$
K_-=\mathbb E_G(P_-GP_+GP_-)
=P_-\Sigma_4(P_+)P_-.
$$

Since $UP_-=-P_-$, the sign-channel estimate implies

$$
\boxed{\quad
\mathbb E\left\|K_--\frac{\nu_L}{2}P_-\right\|_{2,\tau}^2
=O(L^{-3}).
\quad}
$$

Indeed, if $\mathscr DU=\nu_LU+E_L$, then the exact formula is

$$
K_-=\frac{\nu_L}{2}P_--\frac12P_-E_LP_-.
$$

Consequently,

$$
\mathbb E\|LK_--24P_-\|_{2,\tau}^2=O(L^{-1}).
$$

For every fixed $\varepsilon>0$, the expected fraction of dark covariance eigenvalues outside $[(24-\varepsilon)/L,(24+\varepsilon)/L]$ is $O((L\varepsilon^2)^{-1})$. Since $\tau P_-\to1/2$, this is also a vanishing fraction relative to the dark subspace.

This improves the earlier mean trace lower bound: almost all dark directions have the same conditional mean bath leakage. It remains a statement about the Gaussian *mean covariance*. It does not provide a smallest-singular-value estimate for the realized operator $P_+GP_-$.

## Removing spectral defects from independent bath eigenvectors

The exponentially small defect rank has a rigorous consequence using the supplied [He eigenvector theorem](../input/arxiv-2609.35024v1/source/SYK_delocalization.tex), Theorem 1.1. Conditional on the cubic disorder, an orthonormal basis of the defect subspace is deterministic and independent of $G$. The theorem states that for any deterministic unit vector, simultaneously over bath eigenvectors,

$$
|\langle u_j,v\rangle|
\le D^{-1/2}e^{b\sqrt{L\log L}}
$$

except on an event whose exponent is $-(4b^2-(\log2)/2+o(1))L$, where $D=2^{L/2}$ is the full bath dimension. Choose a fixed sufficiently large $b$ and union bound over at most $D$ defect basis vectors. This still has exponentially small failure probability.

If $P_{\mathrm{def}}=\mathbf1_{\{|W^2-I|>\delta\}}$, its exponential rank fraction therefore gives

$$
\max_j\|P_{\mathrm{def}}u_j\|^2
\le\frac{\operatorname{rank}P_{\mathrm{def}}}{D}
e^{2b\sqrt{L\log L}}
\le e^{-c_\delta' L}
$$

with probability tending to one, for a smaller positive constant $c_\delta'$. Restriction to a bath parity sector only changes a fixed factor. The precise theorem's simultaneous eigenvector statement, rather than an assumed Haar distribution, is being used here.

This also controls coherent superpositions of at most $e^{\kappa L}$ bath eigenvectors when $\kappa<c_\delta'$, by the deterministic Hilbert–Schmidt bound on the compressed defect projection. A resonant bath window has roughly $D/\sqrt L$ eigenvectors, however. Multiplying the individual bound by that rank does not tend to zero at the available constants. Moreover, the main dark branch itself has rank close to $D/2$ and is not a spectral defect. Thus removing these outlier directions does not resolve the main coherent dark subspace.

The same defect-removal conclusion applies to both actual diagonal cavity blocks

$$
A=(H_0+K)_+,\qquad D_{\mathrm{cav}}=(H_0-K)_-,
$$

with $H_0,K$ as in [cavity-route.md](cavity-route.md). This is an adaptation of He's proof, not a claim that the quoted theorem is stated for mixed interaction orders. The proof's random-spin overlap moment bound is independent of the Hamiltonian law; its application uses spin-conjugation invariance and a bounded spectral multiplicity. Each quartic and quadratic coefficient space is preserved orthogonally by the relevant spin conjugations. Their independent isotropic Gaussian laws, with their separate cavity variance factors, are therefore jointly invariant.

The full mixed Hamiltonian $H_0\pm K$ has simple spectrum almost surely. A discriminant witness is $H_0=0$ and

$$
K=\sum_{j=1}^{L/2}\kappa_j\,i\eta_{2j-1}\eta_{2j},
$$

where the real coefficients $\kappa_j$ are rationally independent. All occupation energies $\sum_j\varepsilon_j\kappa_j$, $\varepsilon_j\in\{-1,1\}$, are then distinct. The discriminant polynomial is consequently nonzero, and the mixed Gaussian coefficient law has a density on the full coefficient space. This verifies the multiplicity input for the adapted random-spin argument. Its same leading delocalization exponent follows, and restricting to either parity block preserves the conclusion.

Both diagonal baths are independent of the cubic disorder. Conditional defect-basis estimates can therefore be applied to each and combined by a two-event union bound; the dependence between the two bath blocks does not matter. Thus the displayed uniform defect-weight bound holds simultaneously in the eigenbases of $A$ and $D_{\mathrm{cav}}$ as well as in an independent pure quartic bath eigenbasis.

## Uniform sign-branch mass of bath eigenvectors

The preceding estimates imply a more specific diagonal statement:

$$
\boxed{\quad
\max_j\left|\langle u_j,P_\pm u_j\rangle-\frac12\right|
=O_{\Pr}\left(\left(\frac{\log L}{L}\right)^{1/4}\right).
\quad}
$$

The maximum is over every eigenvector in an independent quartic bath eigenbasis, in either parity sector. It can also be taken simultaneously over the two actual diagonal cavity eigenbases of $A=(H_0+K)_+$ and $D_{\mathrm{cav}}=(H_0-K)_-$, by the adapted random-spin argument above. The projections are the exact sign projections of $W$, restricted to the eigenvector's bath parity sector.

Put $C=(X+iY)/\sqrt2$. The exact identities are

$$
C^\dagger C=\frac{X^2+Y^2}{2}+W,
\qquad
CC^\dagger=\frac{X^2+Y^2}{2}-W.
$$

Apply [cubic frame concentration](cubic-frame-concentration.md) to both $C$ and $C^\dagger$. Their dependence on each other is irrelevant to the finite union bound. It follows that

$$
\max_j|\langle u_j,Wu_j\rangle|
=\frac12\max_j\bigl|\|Cu_j\|^2-\|C^\dagger u_j\|^2\bigr|
=O_{\Pr}(L^{-1/4}).
$$

To replace $W$ by $U$, choose

$$
\delta_L=A\left(\frac{\log L}{L}\right)^{1/4}
$$

with a sufficiently large fixed constant $A$. The uniform growing-moment tail gives a defect rank fraction at most $\exp(-cA^2\sqrt{L\log L})$, with a similar high-probability bound. Choosing $A$ large enough makes this exponent dominate the factor $\exp(2b\sqrt{L\log L})$ in the He basis estimate. Thus the maximum bath-eigenvector weight in $\{|W^2-I|>\delta_L\}$ tends to zero faster than any inverse power.

On its complement, $|U-W|\le\delta_L$ by scalar functional calculus. On the defect subspace, $\|U-W\|_{\mathrm{op}}\le1+\|W\|_{\mathrm{op}}$, which is bounded with exponentially high probability by the cubic norm theorem. Therefore

$$
\max_j|\langle u_j,(U-W)u_j\rangle|
=O_{\Pr}(\delta_L).
$$

Combine this with the frame estimate and $P_\pm=(I\pm U)/2$ to obtain the claim. For the two actual diagonal baths, the frame estimate applies because both bases are independent of the cubic coupling, and the adapted random-spin estimate supplies exactly the same defect-removal step. The conclusion is uniform over individual independent bath eigenvectors, including both actual diagonal cavity bases. It is not an operator-norm estimate on a coherent bath-energy window.

## Remaining operator question

No lower bound of order $L^{-1}$ has been proved here for

$$
(G-E)^2+\frac{\alpha}{L}C^\dagger C,
\qquad C=\frac{X+iY}{\sqrt2},
$$

uniformly in central $E$, nor for $C^\dagger C$ compressed to a bath window of width $c/\sqrt L$. The new covariance statement permits a vanishing fraction of exceptional directions, still exponentially many in absolute dimension. Controlling the joint position of those directions, the half-dimensional cubic dark branch, and the resonant bath spectral subspace is the unresolved quantitative step.
