# Pair-invariant projection control

Date: 2026-11-15. Status: a new joint Gram limit, lower-tail estimate, and centered microscopic drift bound, pending independent review. This controls the \((2,2,0)\) quartic contraction after the directions \(H,W,C_3\). The remaining one-body contraction is distinct, and the residual unitary contact comparison is still open.

## Result

Let \(\Phi:\Lambda^4\mathbb R^N\to\operatorname{Sym}(\Lambda^2\mathbb R^N)\) be the pair flattening from quartic-contraction.md, normalized by \(\Phi^*\Phi=6I\). Set

\[
h=J/\sqrt M,\qquad A=\Phi(h),\qquad
F_{22}=\operatorname{Tr}_{\Lambda^2}A^4,
\]

\[
\mu_{22}=\mathbb EF_{22}
=\frac{6\left(2\binom{N-2}{2}+1\right)}M,
\qquad
d=\frac{\sqrt M}{4}\nabla F_{22}^{[4]}
=\Phi^*(A^3)-\mu_{22}h.
\tag{1}
\]

Here the trace on \(\Lambda^2\) is unnormalized, and \([4]\) denotes Gaussian fourth chaos. Retain the coefficient vectors \(h,w,c,u\) and the old projector \(Q_0\) from third-direction-control.md; in particular \(c\) represents \(C_3\), \(u=Q_0c\), and \(Z_2=\|u\|^2\). Define

\[
e=\left(Q_0-\frac{uu^\top}{Z_2}\right)d,
\qquad Z_3=\|e\|^2.
\]

Then

\[
\boxed{\quad MZ_3\longrightarrow36\quad\text{in probability},\qquad
\mathbb P\{Z_3<9/(4M)\}\le Ce^{-cN^{4/3}}.
\quad}
\tag{2}
\]

The adaptive projector onto \(e\) has, on smooth fixed-fraction normalization cutoffs, a Gaussian drift matrix of operator norm \(O_{L^q}(N^{-1})\). Its complete signed microscopic loop contribution after real-background subtraction is consequently \(O((a_NN)^{-1})\) in the normalized hierarchy. The cutoff is removable at every fixed loop order by (2).

This is an invariant of the quartic coefficient tensor; it is not being identified with a spectral polynomial in \(H\).

## Pair-matrix calculation

Write \(P_A=\Phi(e_A)\) for a quartic coefficient basis vector. Each \(P_A\) is a signed matching on the six increasing pairs contained in \(A\). Therefore

\[
\operatorname{Tr}P_A^2=6,
\qquad
\sum_AP_A^2=d_2I_{\Lambda^2},
\qquad d_2=\binom{N-2}{2}.
\tag{3}
\]

A four-step matching cycle \(P_AP_BP_AP_B\) can return an input pair only when \(A=B\). Its trace is then six. Wick contraction, and
\(\binom N2d_2=6M\), give

\[
\mathbb E\operatorname{Tr}A^4
=M^{-2}\left[2\binom N2d_2^2+6M\right]
=\frac{6(2d_2+1)}M,
\]

as in (1).

Orthogonal invariance makes the quadratic-chaos part of the homogeneous quartic \(F_{22}\) equal to \(2\mu_{22}(r-1)\), where \(r=\|h\|^2\). Thus

\[
F_{22}^{[4]}=F_{22}-2\mu_{22}r+\mu_{22},
\]

which proves the gradient formula in (1).

Its Jacobian satisfies the deterministic bound

\[
\boxed{\quad
\|Dd\|\le\frac{18}{\sqrt M}\|A\|^2+\frac{\mu_{22}}{\sqrt M}.
\quad}
\tag{4}
\]

Indeed, differentiation of \(\Phi^*(A^3)\) produces three terms with two factors of \(A\), and \(\|\Phi\|=\|\Phi^*\|=\sqrt6\). The matrix Gaussian-series estimate in dimension \(\binom N2\), with variance parameter \(d_2/M\), implies

\[
\|\|A\|\|_{L^q}=O_q(N^{-1}\sqrt{\log N}),
\qquad
\|\|Dd\|\|_{L^q}=O_q(N^{-4}\log N).
\tag{5}
\]

This Hessian scale is smaller than that of the previously controlled \(C_3\) direction.

## Leading joint Gram constants

The leading fourth-chaos covariance can be counted on eight distinct Majorana indices. For an unordered set of four distinct quartic labels with intersection pattern \((2,2,0)\), the coefficient of their Gaussian monomial in \(F_{22}\) is \(8\varepsilon/M^2\), while its coefficient in \(Y=\tau B_4^2\) is \(16\varepsilon/M^2\), with the same Clifford sign \(\varepsilon\).

For the first coefficient, the four disjoint index pairs form a unique undirected cycle in pair space; four choices of starting vertex and two orientations give eight trace terms. The triangle-square expression for \(Y\) has two admissible pairings of the four quartic labels, each contributing eight terms.

There are

\[
\frac{8!}{(2!)^4\,4!}\cdot3=315
\]

such unordered label sets on a specified set of eight indices: partition into four pairs, then choose one of the three undirected cycles. Distinct four-label Gaussian monomials are orthogonal. Hence

\[
\operatorname{Var}(F_{22}^{[4]})
=\frac{20160\binom N8+O(N^7)}{M^4}
=\frac{288+O(N^{-1})}{M^2},
\tag{6}
\]

\[
\operatorname{Cov}(Y^{[4]},F_{22}^{[4]})
=\frac{40320\binom N8+O(N^7)}{M^4}
=\frac{576+O(N^{-1})}{M^2}.
\tag{7}
\]

The remainders in (6)–(7) come from contractions using at most seven distinct Majorana indices. There are \(O(N^7)\) such assignments. A fixed Gaussian monomial has only a bounded number of preimages, because its coefficient labels determine every index used by the contraction; there is no free index absent from those labels. Wick ordering preserves degree four, and the norm of each degree-four Hermite monomial is bounded by \(4!\). These observations bound the remainders as stated.

For scalar fourth chaoses, Gaussian integration by parts gives
\(\mathbb E\nabla F\cdot\nabla G=4\mathbb EFG\). Combining (6)–(7) with the exact norm of \(c=(\sqrt M/2)\nabla Y^{[4]}\) yields

\[
\boxed{\quad
M\begin{pmatrix}
\mathbb E\|c\|^2&\mathbb E(c\cdot d)\\
\mathbb E(c\cdot d)&\mathbb E\|d\|^2
\end{pmatrix}
\longrightarrow
\begin{pmatrix}2304&288\\288&72\end{pmatrix}.
\quad}
\tag{8}
\]

The determinant is positive. In particular, \(d\) is not asymptotically a copy of \(c\).

## Concentration and the old directions

The vector \(d\) lies in pure third Gaussian chaos, so (6) supplies
\(\|\|d\|\|_{L^q}=O_q(N^{-2})\). From (5) and Gaussian Poincaré,

\[
\operatorname{Var}(\|d\|^2)=O(N^{-12}\log^2N).
\tag{9}
\]

Using \(Dc=O_{L^q}(N^{-3})\) from third-direction-control.md gives

\[
\operatorname{Var}(c\cdot d)
\le C\mathbb E[\|Dc\|^2\|d\|^2+\|Dd\|^2\|c\|^2]
=O(N^{-10}).
\tag{10}
\]

The radial overlap is exactly

\[
d\cdot h=F_{22}-\mu_{22}r
=F_{22}^{[4]}+\mu_{22}(r-1)=O_{L^q}(N^{-4}).
\tag{11}
\]

For \(d\cdot b\), sign symmetry gives mean zero. Differentiating this scalar, using \(Db=2\mathsf T(J)/M\), and applying Poincaré and fixed-degree hypercontractivity show

\[
d\cdot b=O_{L^q}(N^{-5}\log N),
\qquad d\cdot w=O_{L^q}(N^{-5}\log N).
\tag{12}
\]

Thus removal of \(h,w\) changes the leading Gram constants in (8) by \(o(M^{-1})\). Removal of \(u=Q_0c\) then has coefficient

\[
\frac{d\cdot u}{Z_2}\longrightarrow\frac18
\quad\text{in probability}.
\]

Consequently,

\[
MZ_3\longrightarrow72-\frac{288^2}{2304}=36,
\]

proving the first part of (2).

## Lower-tail control

Two elementary Lipschitz observations strengthen the convergence in probability to a useful cutoff estimate.

First, the deterministic flattening bound \(\|\Phi(v)\|\le\sqrt2\|v\|_2\) makes the Gaussian function \(J\mapsto\|A\|\) \(\sqrt{2/M}\)-Lipschitz. Its mean is bounded by (5). Hence, for a sufficiently large fixed \(C\),

\[
\mathbb P\{\|A\|>C N^{-1}\sqrt{\log N}\}
\le Ce^{-cN^2\log N}.
\tag{13}
\]

On this convex sublevel set, (4) makes \(d\), and hence \(\|d\|\), \(O(N^{-4}\log N)\)-Lipschitz. Extend the scalar norm with the same Lipschitz constant to all coefficient space. Equations (8)–(9) locate its median at order \(N^{-2}\). Gaussian concentration of the extension, together with (13), proves

\[
\mathbb P\{\|d\|>C_1N^{-2}\}
\le Ce^{-cN^2\log N}
\tag{14}
\]

for a sufficiently large fixed \(C_1\). The extension tail itself is even smaller, of order \(e^{-cN^4/\log^2N}\).

Now intersect the good set in third-direction-control.md with
\(Z_2\ge\zeta_N/16\), the event in (13), and \(\|d\|\le C_1N^{-2}\). Its complement has probability at most \(Ce^{-cN^{4/3}}\). On this set the earlier endpoint estimates give

\[
\operatorname{Lip}(u)=O(N^{-8/3}),\qquad
\operatorname{Lip}(uu^\top/Z_2)=O(N^{-2/3}),
\]

while the old radial and \(W\) projectors have smaller Lipschitz constants. Combining these estimates with (5) and the upper bound (14) in
\(e=(Q_0-uu^\top/Z_2)d\) gives

\[
\|e(J)-e(K)\|_2\le CN^{-8/3}\|J-K\|_2
\tag{15}
\]

for endpoints in that good set. A Lipschitz extension of \(\|e\|\) has median asymptotic to \(6/\sqrt M\), by the first part of (2). A fixed fractional downward deviation therefore has probability at most
\(\exp[-cM^{-1}N^{16/3}]=\exp[-cN^{4/3}]\). Adding the exceptional set proves the second part of (2).

In particular, on the same good set and away from the normalization cutoff, the new projector has endpoint Lipschitz constant \(O(N^{-2/3})\). This is the estimate needed when another contraction direction is subsequently orthogonalized against it.

## Adaptive drift and centered loop contribution

On fixed-fraction cutoffs for the previous normalizations, write

\[
e=d-\alpha_0h-\alpha_1w-\alpha_2u,
\quad
\alpha_0=(d\cdot h)/r,\quad
\alpha_1=(d\cdot w)/X,\quad
\alpha_2=(d\cdot u)/Z_2.
\]

The previous derivative bounds and (5), (11)–(12) imply

\[
\alpha_0,\nabla\alpha_0=O_{L^q}(N^{-4}),\qquad
\alpha_1,\nabla\alpha_1=O_{L^q}(N^{-3}\log N),
\]

\[
\alpha_2=O_{L^q}(1),\qquad
\nabla\alpha_2=O_{L^q}(N^{-1}),\qquad
De=O_{L^q}(N^{-3}).
\tag{16}
\]

The divergence must again be computed structurally, rather than bounded by \(M\|De\|\). The exact identity

\[
\operatorname{div}d=\sqrt M\,\mu_{22}(r-1)
\tag{17}
\]

follows from \(\Delta_JF_{22}^{[4]}=4\mu_{22}(r-1)\). Together with the known divergences of \(h,w,u\), and the product rule applied to (16), it gives

\[
\operatorname{div}e=O_{L^q}(N^{-2}).
\tag{18}
\]

Let \(P_3^\chi=\chi_3ee^\top/Z_3\), where \(\chi_3\) is a smooth cutoff at fixed fractions of the radius, \(X\), \(Z_2\), and \(Z_3\). Its matrix drift is

\[
\mathcal B_3=-M^{-1/2}\sum_A(\operatorname{div}P_3^\chi)_AQ_A,
\]

because \(e\perp J\). The rank-one divergence bound, \(\sqrt{Z_3}\asymp N^{-2}\) on the cutoff, and (16)–(18) yield \(\operatorname{div}P_3^\chi=O_{L^q}(1)\) in coefficient norm. Derivatives of the new cutoff are \(O_{L^q}(N^{-1})\), since \(\nabla Z_3=2(De)^\top e\). Hence the quartic operator bound gives

\[
\boxed{\quad\|\|\mathcal B_3\|\|_{L^q}=O_q(N^{-1}).\quad}
\tag{19}
\]

For the normalized microscopic loop, define

\[
\gamma_{3,N}=-\frac{D}{a_Nb_N}
\operatorname{Re}\operatorname{Tr}[\mathcal B_3(b_NH-i)^{-1}].
\]

The exact projected-loop identity and the scalar-kernel estimate in background-cancellation.md prove

\[
\boxed{\quad
\frac{|\mathcal C_{N,p}^{3,\chi}-\mathbb E[\gamma_{3,N}\Xi]|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,K}}{a_NN}.
\quad}
\tag{20}
\]

By (2), (13)–(14), and the older lower-tail bounds, removing the cutoff changes this estimate by at most

\[
\frac1{a_N}\exp[-cN^{4/3}+O_{p,K}(N)].
\tag{21}
\]

Here cutoff removal replaces the projected covariance contraction by its full-projector version while retaining the cutoff-defined real counterterm. It does not assert a uniform integrability estimate for an uncut inverse-normalization drift. The real counterterm cancels with the corresponding residual drift and is not assumed to vanish independently.

## Relation to the remaining invariant

The allowed quartic scalar invariant space has dimension at most four by third-chaos-structure.md. The radius, the one-body \((3,1,0)\) contraction, \(F_{22}\), and \(Y\) are independent: on eight distinct Majorana indices their Gaussian monomial supports form a triangular pattern.

| Intersection type | One-body contraction | \(F_{22}\) | \(Y\) |
| --- | --- | --- | --- |
| \((3,1,0)\) | nonzero | zero | zero |
| \((2,2,0)\) | zero | \(8\varepsilon/M^2\) | \(16\varepsilon/M^2\) |
| \((2,1,1)\) | zero | zero | \(8\varepsilon/M^2\) |

The radial invariant is detected by the generic repeated-pair monomial with two disjoint quartic labels. Thus these four invariants span the complete allowed space. After the present removal, the one-body contraction is the remaining third-chaos invariant direction.

Its connected eight-index supports are disjoint from those of \(F_{22}\) and \(Y\), so the corresponding scalar fourth-chaos cross covariances are lower order, \(O(N^7/M^4)\), under fixed tensor normalizations. Turning this support observation into a joint drift and cutoff theorem requires the separate quantitative bounds for that one-body field; no such theorem is assumed here.

The present projection is a general coefficient contraction, not a new polynomial eigenvalue constraint. The finite polynomial-contact correction theorem is therefore not used to declare its actual contact matrix universal. All removed real backgrounds must be retained in the remaining signed loop criterion, and the residual unitary contact comparison remains substantive. The full Sine₂ and canonical-density statements are unresolved.

## Exact relation to the fourth spectral moment

The remaining one-body direction has a direct spectral interpretation after the preceding removals. With the normalization of [one-body contraction](one-body-contraction.md), let

\[
L_{ij}=\langle\iota_{e_i}h,\iota_{e_j}h\rangle,
\qquad F=\operatorname{Tr}(L-4rI/N)^2.
\]

Then, for every coefficient vector and every target size \(N\ge18\),

\[
\boxed{\quad
\tau H^4=3r^2+Y+F_{22}-2\operatorname{Tr}L^2
=\left(3-\frac{32}{N}\right)r^2+Y+F_{22}-2F.
\quad}
\tag{22}
\]

To prove (22), use the four-dimensional invariant space and independent coefficient functionals established above. On a generic eight-index monomial of type \((2,1,1)\), the quartic part of \(H^2\) is its only contribution to \(\tau H^4\), so the coefficient is exactly that of \(Y\). On type \((2,2,0)\), the quartic part contributes \(16\varepsilon\) and the octic part contributes \(8\varepsilon\), giving the coefficients of \(Y+F_{22}\). All coefficients here omit the common normalization \(M^{-2}\).

For type \((3,1,0)\), choose quartic labels \(1237,1238,4567,4568\). Their contribution to \(\operatorname{Tr}L^2\) has coefficient \(4\). The disjoint products satisfy

\[
Q_{1237}Q_{4568}=-\gamma_1\cdots\gamma_8,
\qquad
Q_{1238}Q_{4567}=+\gamma_1\cdots\gamma_8.
\]

Consequently the octic square in \(\tau H^4\) contributes \(-8\), fixing the factor \(-2\). Orthogonal coordinate permutations give the same relative sign for every generic monomial of this type. The difference after these three comparisons is a multiple of \(r^2\). Evaluating at a single unit quartic coefficient gives \(\tau H^4=1\), \(Y=0\), \(F_{22}=6\), and \(\operatorname{Tr}L^2=4\), fixing its coefficient to be \(3\). This proves (22) without a large-\(N\) remainder.

Let

\[
g_A=\tau(Q_AH^3),\qquad
v=\frac{\sqrt M}{2}\nabla_JF^{[4]},\qquad f_N=\mathbb EF.
\]

Differentiating (22), using the exact second-chaos decompositions of the three quartic invariants, gives

\[
\boxed{\quad
g=\frac12c+d-v+\beta(J)h,
\qquad
\beta(J)=\left(3-\frac{32}{N}\right)r+y_N+\mu_{22}-2f_N.
\quad}
\tag{23}
\]

Thus, if \(Q_3\) removes \(h,w,c,d\), then

\[
Q_3g=-Q_3v.
\tag{24}
\]

The fifth direction in the separate [one-body projection theorem](one-body-control.md) is therefore exactly the remaining component of \(\nabla_J\tau H^4\), up to sign and a deterministic normalization. Its removal both completes the invariant third-chaos span and annihilates the fourth spectral-moment gradient. That theorem supplies the remaining norm, cutoff, and drift estimates. Equations (22)–(24) themselves do not supply those estimates or convert the already removed \(Y,F_{22}\) directions into spectral polynomial constraints. They identify the remaining direction exactly and avoid an additional independent projection onto \(\nabla_J\tau H^4\).

## Source

* [Quartic contraction](quartic-contraction.md): pair flattening, its adjoint, and the deterministic norm bounds.
* [Third-chaos structure](third-chaos-structure.md): the four allowed contraction graphs.
* [Third-direction control](third-direction-control.md): the previous Gram, cutoff, endpoint, and drift estimates used in the orthogonalization.
* [Background cancellation](background-cancellation.md): the centered microscopic-loop estimate applied in (20).

All new pair-matrix moments, support counts, and derivative estimates are analytic calculations; no numerical run is used.
