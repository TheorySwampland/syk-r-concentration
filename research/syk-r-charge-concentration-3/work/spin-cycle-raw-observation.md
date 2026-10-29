# Finite observation on the raw cycle-compound kernel

Date: 2026-10-28. Status: finite observation is injective on the full trace-free edge source and on the actual raw ordinary-compound kernel, on the stated cycle open. The signed Green cancellation intersection remains open. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. This is a new consequence of the completed [sharp body observation theorem](spin-cycle-finite-observation.md) and the frozen [incoming quotient](spin-cycle-observation-quotient.md); their proofs are not repeated. Keep \(q=2h+1\), \(h\ge2\), \(r=h+1\), \(n=2r\), and
\[
V=\Lambda^{n-2}Z,\qquad W_0=\Lambda^nZ,\qquad
V'=\Lambda^{n+2}Z.
\]
Assume the cycle forms span the fixed ternary body space, the actual Pfaffian ideal has height three, and the nonedge and ordered-edge matrices are invertible on the common full-cycle open already established.

## The two missed families are literal incoming sources

Write \(\mathscr O=\mathscr O_{h-1}\) for the complete observation consisting of \(B_aU_{i_1}\cdots U_{i_m}\), \(0\le m\le h-1\), on every ordered edge-source field. The sharp theorem says that its whole body kernel consists exactly of
\[
\mathbb C L^h
\quad\text{in body type }0,
\qquad
V_{\operatorname{Sp}(E)}(1,1)\otimes
L^{h-1}\mathbb C e_L
\quad\text{in body type }(1,1).
\tag{1}
\]
Here \(e_L\) is the unique zero-weight bottom vector in the spin-one bottom of \(M_{0,2}\), for the torus fixing the nonsingular reference form \(L\). Under the fixed quadratic identification of the coefficient space with spin one, it is the vector in the direction of \(L\), with an arbitrary fixed nonzero normalization.

Define the actual degree-two incoming subspace
\[
\mathscr B_*=
\mathbb U\otimes
\left(\mathbb C L\ \oplus\
V_{\operatorname{Sp}(E)}(1,1)\otimes\mathbb C e_L\right).
\tag{2}
\]
Then (1), on all q fields, becomes
\[
\boxed{\ker\mathscr O=L^{h-1}\mathscr B_*.}
\tag{3}
\]
This is an equality in the actual body module, not a choice of unrelated coefficient vectors.

Retain \(G,E,J,j=E^{-1}J,\rho\) from the quotient note. The exact clipped identity \(U_a(Lf)=\ell_af\), applied through the \(h-1\) letters in every matching-gradient entry, gives
\[
\boxed{
G(L^{h-1}\beta)=\alpha\beta,\qquad
E(L^{h-1}\beta)=J\beta,\qquad
j\beta=L^{h-1}\beta
\quad(\beta\in\mathscr B_*).}
\tag{4}
\]
Since \(K\alpha=0\), the residual \(R=\widehat KG\) vanishes on (3). Therefore its full nonedge repair also vanishes:
\[
\boxed{\rho(L^{h-1}\beta)=G(L^{h-1}\beta)=\alpha\beta.}
\tag{5}
\]
In particular none of the nonedge terms has been omitted in identifying these sources.

## The actual trace is injective on the missed families

The trace is
\[
\tau(y)=c_EEy,\qquad
\tau(j\beta)=hP^{\mathsf T}\beta.
\tag{6}
\]
On the invariant part \(\beta=Lv\), it is \(hL\sum_i v_iP_i\). The invariant body coefficient degree \(h+1\) is free, below its first relation \(h+2\). Thus independence of the actual \(P_i\) makes this map injective.

For type \((1,1)\), use the actual middle presentation from [the trace note](spin-compound-trace.md):
\[
M_{0,2}[h]=
\frac{S_h\otimes V_1}{\nabla\mathcal H_{h+1}},
\qquad
\mathcal H_{h+1}=\ker(\Delta|S_{h+1}),
\tag{7}
\]
where \(\Delta\) is the Laplacian of the fixed nondegenerate body quadratic form. The following stronger injection holds:
\[
\boxed{S_h\longrightarrow M_{0,2}[h],
\qquad f\longmapsto[e_L f]\quad\text{is injective}.}
\tag{8}
\]
To prove it, choose orthogonal coefficient coordinates and rescale so that \(L=x_3\) and \(e_L=e_3\). This is possible because \(L\) is noncharacteristic for the quadratic form. If \(e_3f=\nabla F\), \(F\in\mathcal H_{h+1}\), then \(\partial_1F=\partial_2F=0\). Homogeneity gives \(F=cx_3^{h+1}\). Harmonicity gives
\(c\,h(h+1)x_3^{h-1}=0\), so \(F=f=0\). Quadratic covariance gives (8) for the original \(L\).

Applying (8) to \(f=\sum_i v_iP_i\) and using the independence of the actual Pfaffians proves trace injectivity on each fixed \(\operatorname{Sp}(E)\) factor of the second family in (2). The two families have different \(\operatorname{Sp}(E)\) types, so they cannot cancel one another. Hence
\[
\boxed{\tau|_{\ker\mathscr O}\text{ is injective},\qquad
\ker\mathscr O\cap\ker\tau=0.}
\tag{9}
\]
Thus \(h-1\) words observe the entire actual trace-free edge source, even though the unconstrained body observation has the two nonzero families (1). No restriction to a single \(L\)-image or to the full body ideal is needed for (9).

## Scalar multiplication has no annihilator on the trace image

There is a uniform body statement that makes the raw ordinary equation sufficient. For
\[
f_E:W_0\to(V')^{\oplus q},\qquad
f_E(\chi)=(\ell_j\chi)_j,
\]
the edge-span hypothesis identifies its kernel with the socle of the ternary body module in physical degree \(n=2r\).

The completed [body resolution](spin-body-tor.md) gives the only socle degree of \(M_{a,b}\) as
\[
4r-2a-b.
\tag{10}
\]
Indeed its third Koszul homology has physical degree \(4r-2a-b+6\), and the three exterior Koszul generators shift physical degree by six. Equality of (10) with \(2r\), together with \(a+b\le r\), forces \(a=r,b=0\). Therefore
\[
\boxed{\ker f_E=
V_{\operatorname{Sp}(E)}(2^r)\otimes\mathbb C
\subseteq W_0.}
\tag{11}
\]
That representation first occurs in physical degree \(2r\), so it is absent from \(V=\Lambda^{2r-2}Z\). The trace map \(c_E:V^{\oplus q}\to W_0\) is \(\operatorname{Sp}(E)\)-equivariant. Consequently
\[
\boxed{\ker f_E\cap\operatorname{im}c_E=0.}
\tag{12}
\]
This proves the required absence of a common scalar annihilator on every actual trace image, including the two low body types in (1). It does not assert that \(f_E\) is injective on all of \(W_0\).

## Finite observation detects every actual raw cycle

Let \(X=\rho(y)\) satisfy the ordinary compound equation \(TX=0\), and suppose \(\mathscr O y=0\). The actual residual factorization gives \(Ry=0\), so \(\rho(y)=Gy\) and \(KX=0\). Since
\[
T=K+\frac1h\Omega c_\Omega,
\]
the two equations imply \(f_E\tau(y)=0\). Equation (12) gives \(\tau(y)=0\), and (9) then gives \(y=0\) and \(X=0\). Thus
\[
\boxed{
X\longmapsto\mathscr O\!\left(E^{-1}P_EX\right)
\text{ is injective on }\ker T.}
\tag{13}
\]
Equivalently, using the literal incoming family (5),
\(T\alpha\beta=\Omega(P^{\mathsf T}\beta)\);
the scalar annihilator argument forces \(P^{\mathsf T}\beta=0\), after which (8) and its invariant counterpart force \(\beta=0\).

Equation (13) is an observation theorem for actual raw sources. It does not state that a raw source has zero observation.

## The remaining quotient is still the signed Green intersection

Retain the exact factorization \(R=\mathscr C\mathscr O\), and set
\[
\mathscr D=\mathcal G\mathscr C,\qquad
Z_P=\ker(P^{\mathsf T}:\mathbb U\otimes\Lambda^2Z\to W_0).
\]
For \(\mathscr Y=\ker\tau\), or its full-ideal restriction when that source inclusion is used, (9) removes the first term of the quotient note's exact sequence. It leaves the exact identification
\[
\boxed{
\frac{\{y\in\mathscr Y:\mathscr D\mathscr O y=0\}}{jZ_P}
\cong
\frac{\mathscr O(\mathscr Y)\cap\ker(\mathcal G\mathscr C)}
{\mathscr O(jZ_P)}.}
\tag{14}
\]
The map \(\mathscr O\) is now injective on \(\mathscr Y\), including on its actual incoming subspace. The canonical classes are still \(-j\Omega u\), and canonical-only removal still leaves
\[
Z_P/\Omega\mathbb U
\cong\operatorname{Tor}_1^S(A_\ell,\Lambda Z)_n.
\tag{15}
\]
Neither subspace is replaced by zero detector data.

The open obligation is exactly whether the numerator of (14) equals its denominator. The Green inverse, signed curvature coefficients, and incoming image remain present. The traceful raw equation also keeps its original right side. Finite observability, now established on the actual raw kernel, supplies an injective representation of its possible nonzero vectors; it does not rule out cancellation of their nonzero observations.

No finite physical instance, numerical rank calculation, independent review, RESULT edit, or commit was used.
