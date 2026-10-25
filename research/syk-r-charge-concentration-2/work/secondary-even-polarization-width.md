# Even polarization width for the secondary complex

Date: 2026-10-25. Author: Lacia.

## Status

This note proves a sharp eventual partition-width threshold for the cokernel of an even polarization map. Applied to the secondary weighted complex, it proves surjectivity of the central \(H\) arrow in every coefficient degree after the required width restriction. It also proves that the isolated endpoint \(H\) arrow has a persistent cokernel within that restriction. Neither statement decides the mixed homology: the remaining \(\eta\) maps must still be imposed.

The setting is the exact identification in [secondary-weighted-matching-complex.md](secondary-weighted-matching-complex.md). The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Polarization

Work over \(\mathbb C\). For even \(k\ge2\), \(r\ge0\), and \(a\ge0\), consider the stable polynomial-functor map

\[
\Delta_{a,r}:
\operatorname{Sym}^{a+1}(\operatorname{Sym}^k V)\otimes\operatorname{Sym}^rV
\longrightarrow
\operatorname{Sym}^{a}(\operatorname{Sym}^k V)\otimes\operatorname{Sym}^{r+k}V.
\tag{1}
\]

It removes one symmetric-power factor and multiplies it into the last factor:

\[
\Delta_{a,r}(u_0\cdots u_a\otimes f)
=\sum_{i=0}^{a}u_0\cdots\widehat{u_i}\cdots u_a\otimes u_i f.
\tag{2}
\]

Let \(\Omega\) denote the transpose functor on polynomial representations, taking \(\mathbb S_\lambda\) to \(\mathbb S_{\lambda'}\). Since \(k\) is even, it preserves the outer symmetric power in (1). Evaluation on an \(n\)-dimensional space \(W\) gives

\[
\overline\Delta_{a,r}(W):
\operatorname{Sym}^{a+1}(\Lambda^kW)\otimes\Lambda^rW
\longrightarrow
\operatorname{Sym}^{a}(\Lambda^kW)\otimes\Lambda^{r+k}W.
\tag{3}
\]

Thus evaluating \(\Omega\) at dimension \(n\) imposes exactly the original partition-width restriction \(\lambda_1\le n\).

Put \(U=\Lambda^kW\), \(R=\operatorname{Sym}(U^*)\), and let

\[
H=\sum_I h_I e_I\in R_1\otimes\Lambda^kW
\]

be the universal even form. Apolar duality in the symmetric coefficient factors and exterior duality with \(\det W\) identify the dual of (3) with

\[
\mu_{a,r}:
R_a\otimes\Lambda^{n-r-k}W
\xrightarrow{\ H\wedge-\ }
R_{a+1}\otimes\Lambda^{n-r}W.
\tag{4}
\]

Negative exterior degrees are zero. In particular, \(\overline\Delta_{a,r}(W)\) is surjective exactly when \(\mu_{a,r}\) is injective.

## Width threshold

**Theorem.** The cokernel of \(\Delta_{a,r}\) contains no Schur constituent with

\[
\lambda_1\le 2r+k.
\tag{5}
\]

This holds for every \(a\ge0\). The threshold is sharp in the following uniform eventual sense. Set

\[
n_0=2r+k+1,\qquad D_0=\binom{n_0}{k}.
\]

For every integer

\[
a>\frac{D_0(r+1)-(r+k+1)}{k},
\tag{6}
\]

the cokernel contains a constituent with width exactly \(n_0\).

**Proof of exclusion.** Evaluate at an arbitrary \(n\le2r+k\). If \(n<r+k\), the target of (3) is zero. Otherwise put \(u=n-r-k\). The inequality becomes \(2u+k\le n\).

When \(n=2\ell\), take a symplectic form \(\omega\) and specialize \(H=\omega^{k/2}\). The exterior Lefschetz decomposition shows that

\[
\omega^{k/2}:\Lambda^uW\longrightarrow\Lambda^{u+k}W
\]

is injective whenever \(2u+k\le2\ell\). Indeed, each primitive string runs through degrees \(j,j+2,\ldots,2\ell-j\), and raising by \(k\) is injective on its degree-\(u\) part under this inequality. A primary reference for this linear-algebra Lefschetz statement is Theorem 3.2 of [Kim–Rhoades, *Lefschetz theory for exterior algebras and fermionic diagonal coinvariants*](https://par.nsf.gov/servlets/purl/10251736).

When \(n=2\ell+1\), write \(W=W_0\oplus\mathbb C z\), with \(W_0\) symplectic of dimension \(2\ell\), and use the same form on \(W_0\). Since \(2u+k\) is even, \(2u+k\le n\) implies \(2u+k\le2\ell\). Multiplication is injective separately on

\[
\Lambda^uW_0
\quad\text{and}\quad
z\Lambda^{u-1}W_0,
\]

by the even-dimensional case.

In either parity, the universal matrix in (4) therefore has full column rank over the fraction field of \(R\). A map between free modules over the domain \(R\) with full column rank is injective. Hence every homogeneous map (4) is injective, and (3) is surjective. Exactness of \(\Omega\) and evaluation proves (5).

**Proof of eventual sharpness.** At dimension \(n_0\), (4) has exterior source and target dimensions

\[
B_1=\binom{n_0}{r+1},
\qquad
B_2=\binom{n_0}{r},
\qquad
\frac{B_1}{B_2}=\frac{r+k+1}{r+1}>1.
\]

Consequently its source dimension exceeds its target dimension whenever

\[
B_1\binom{a+D_0-1}{D_0-1}
>
B_2\binom{a+D_0}{D_0-1}.
\]

Cancelling positive factors gives exactly (6). Thus the cokernel of (3) is nonzero in every such degree. All widths below \(n_0\) have already been excluded, so some constituent has width exactly \(n_0\). \(\square\)

This sharpness argument uses symbolic dimensions for the entire parameter family. It does not enumerate representations or compute any finite-instance rank.

## Central arrow

For the secondary problem take

\[
k=q-5,\qquad r=q+1,\qquad N=3q-3=2r+k.
\tag{7}
\]

The theorem gives

\[
\boxed{\overline\Delta_{a,q+1}(W)\text{ is surjective for every }a\ge0.}
\tag{8}
\]

The central arrow in the mixed complex also has an \(\eta\)-coefficient factor. Tensoring (3) with that factor preserves surjectivity. Equivalently, in the stable formulation no width exceeding \(N\) can become at most \(N\) under tensoring with a polynomial representation, by the Littlewood–Richardson containment rule.

The kernel in (8) is substantial and must be retained. Put

\[
D=\binom Nk,\qquad e=\binom N{q+1}.
\]

The universal multiplication matrix

\[
L_H:R\otimes\Lambda^{q+1}W\longrightarrow R\otimes\Lambda^{2q-4}W
\]

is square of size \(e\), with entries of degree one. Its determinant is nonzero: the specialization \(H=\omega^{(q-5)/2}\) is an isomorphism by Lefschetz. With the conventional graded presentation, its cokernel \(M\) has exact resolution

\[
0\longrightarrow R(-1)^e\xrightarrow{L_H}R^e
\longrightarrow M\longrightarrow0.
\tag{9}
\]

The adjugate identity gives

\[
\det(L_H)\,M=0,
\qquad
\operatorname{Hilb}(M;z)=\frac{e}{(1-z)^{D-1}}.
\tag{10}
\]

The kernel of the polarization map at index \(a\), after transpose and evaluation on \(W\), is dual to \(M_{a+1}\), up to the determinant line. Therefore

\[
\boxed{
\dim\ker\overline\Delta_{a,q+1}(W)
=e\binom{a+D-1}{D-2}.
}
\tag{11}
\]

This is a dimension statement for the evaluated transposed representation, not for the underlying symmetric-group Specht representation. The determinant-annihilated module in (10) is the cokernel of multiplication by \(H\); it is not a cokernel of the surjective polarization map.

## Endpoint

The upper endpoint \(H\) arrow has \(r=1\). The theorem gives its exact eventual minimal width

\[
2r+k+1=k+3=q-2.
\tag{12}
\]

More explicitly, write

\[
D_{\mathrm{end}}=\binom{q-2}{q-5}.
\]

For every integer

\[
a>\frac{2D_{\mathrm{end}}-(q-3)}{q-5}
=\frac{(q-1)(q-3)}{3},
\tag{13}
\]

the isolated endpoint polarization cokernel has a constituent of width exactly \(q-2\). Since \(q-2\le N\), it remains nonzero under the required width restriction. After evaluation on \(W\), tensoring by any nonzero fixed \(\eta\)-coefficient factor also preserves this nonzero cokernel.

Thus increasing \(a\) does not make the \(H\)-only portion of the complex exact. A reduction using the central surjection must retain its kernel and the endpoint cokernel, together with the induced \(\eta\) maps. The persistent endpoint constituent is not a class in the full mixed homology and does not give a counterexample to secondary minimality.

## Distinguished deletion and fixed link

The distinguished-vertex filtration gives an exact complementary description of the maps that remain. Use the weighted matching notation

\[
k=q-5,\qquad s=a+1,\qquad
M_0=qb+ka+2q-4,
\qquad
L_b=qb+2q-4,\quad L'_b=qb+q+1=L_b-k.
\tag{14}
\]

For \(h=a,a+1\), define the ordinary matching-chain complex

\[
\mathsf F_h=
\operatorname{Ind}_{(\mathfrak S_k\wr\mathfrak S_h)\times\mathfrak S_{M_0-kh}}^{\mathfrak S_{M_0}}
\left(\mathbf1\otimes\widetilde C_\bullet
\bigl(\mathcal M_q(M_0-kh);\mathbb C\bigr)\right).
\tag{15}
\]

The trivial factor parametrizes \(h\) unordered disjoint \(k\)-blocks. After projection to the distinguished \(\mathfrak S_s\)-sign component, only \(h=a\) and \(h=a+1\) survive: two unused distinguished vertices would give a sign-reversing stabilizer. Permuting the used distinguished edges contributes the face-orientation sign, which is canceled by this sign projection. Thus no additional sign character occurs on the block-permutation factor in (15).

Let \(f:\mathsf F_{a+1}\to\mathsf F_a\) delete one \(k\)-block and include the ordinary matching into its enlarged complement, summed over all deleted blocks. Ordering distinguished edges first gives ordinary boundary \((-1)^h\partial_{\rm ord}\) in layer \(h\); the usual stage signs therefore give the exact chain description

\[
\boxed{
\widetilde C_\bullet(\mathcal X_q(M_0,s))^{\operatorname{sgn}_s}
\cong\operatorname{Cone}(f:\mathsf F_{a+1}\to\mathsf F_a)[a].
}
\tag{16}
\]

The two residual ordinary vertex counts are \(L'_b\) and \(L_b\), both independent of \(a\). In the homological degree relevant to \(\mathcal Q_{a,b}\), the resulting exact sequence is

\[
H_{b-1}(\mathsf F_{a+1})\longrightarrow
H_{b-1}(\mathsf F_a)\longrightarrow T_{a,b}
\longrightarrow H_{b-2}(\mathsf F_{a+1}),
\tag{17}
\]

where \(T_{a,b}\) is the distinguished-sign mixed homology from the weighted matching identification.

After the ordinary sign twist and Schur evaluation at dimension \(N\), the last term in (17) vanishes. Its residual clone count is
\(L'_b=q(b-1)+(2q+1)\), so it is dual to universal \(\eta\)-cohomology of coefficient degree \(b-1\) and exterior degree \(N-(2q+1)=q-4\). The established [low-exterior-degree universal injection](buffer-universal-cycle-division.md) makes that cycle kernel zero. Negative coefficient degrees are interpreted as zero as well.

For a precise retained cokernel, write

\[
\mathsf A_b=H_{\eta}^{b,q+1},\qquad
\mathsf B_b=H_{\eta}^{b,2q-4},\qquad
U=\Lambda^kW,
\]

where the first superscript denotes \(\eta\)-coefficient degree in the ordinary universal complex. Put
\(Y_b=\mathsf A_b^*\otimes\det W\) and
\(X_b=\mathsf B_b^*\otimes\det W\). Exactness of the representation functors now gives

\[
\boxed{
\mathcal Q_{a,b}^*\otimes\det W
\cong\operatorname{coker}\left[
\operatorname{Sym}^{a+1}U\otimes X_b
\xrightarrow{\ d_H\ }
\operatorname{Sym}^{a}U\otimes Y_b
\right].
}
\tag{18}
\]

The map is the actual polarization
\(d_H=\sum_{|I|=k}\partial_{H_I}\otimes(e_I\wedge-)\)
on ordinary \(\eta\)-homology. Because \(k\) is even, moving the restored block past any other block produces no additional sign. Repeated colored blocks give their ordinary derivative multiplicities; apolar normalization agrees with the polynomial coefficient convention. Thus (18) retains the shared \(H\)- and \(\eta\)-actions rather than replacing their induced maps by independent matrices.

Fixed residual link size does not force eventual escape from the allowed widths. If a nonzero \(Y_b\) contains \(\mathbb S_\mu W\), then \(\operatorname{Sym}^a(\Lambda^kW)\otimes Y_b\) contains its Cartan product \(\mathbb S_{\mu+(a^k)}W\) for every \(a\ge1\). Its height is \(\max(k,\operatorname{length}\mu)\le N\), independent of \(a\); after transposition this is a bounded matching first-row length. These are constituents of a filtration term, not asserted mixed-homology classes. The actual map in (18) must still eliminate them. The central chain-level surjectivity in (8) does not itself imply surjectivity of this map on ordinary homology.

## Coefficient sheaf and growth criterion

Fix \(b\), retain the universal \(\eta\)-homology spaces \(\mathsf A_b,\mathsf B_b\) above, and put

\[
S_H=\operatorname{Sym}(U^*),\qquad D=\dim U=\binom Nk.
\]

Both homology spaces have \(\eta\)-coefficient degree \(b\). The \(H\)-action raises only the \(H\)-coefficient degree. Dualizing (18), or projecting a secondary pair to its \(d\)-class directly, gives the graded-module identification

\[
\boxed{
\mathcal Q_{\bullet,b}
\cong\mathcal K_b
:=\ker\left[
S_H\otimes\mathsf A_b
\xrightarrow{\ H\wedge-\ }
S_H(1)\otimes\mathsf B_b
\right].
}
\tag{19}
\]

Here \(S_H(1)_a=(S_H)_{a+1}\), so degree \(a\) of (19) is exactly the kernel of
\((S_H)_a\otimes\mathsf A_b\to(S_H)_{a+1}\otimes\mathsf B_b\).

For completeness, the direct proof preserves the forced module. A pair \((c,d)\) maps to \([d]\). If \(H[d]=0\), then \(Hd\) is an \(\eta\)-boundary, so one can lift it to \(Hd=\eta c\) with \(c\) of bidegree \((a+1,b-1)\). The universal injection of \(\eta\) on exterior degree \(q-4\) makes this lift unique for the chosen representative \(d\). If \(d=\eta v\), the same injection forces \(c=Hv\); hence the kernel of the projection consists precisely of the forced pairs. This proves (19) over the polynomial coefficient ring, without localizing either coefficient family.

On the projective \(H\)-coefficient space
\(\mathbb P(U)=\operatorname{Proj}(S_H)\), define

\[
\mathscr K_b
=\ker\left[
\mathcal O\otimes\mathsf A_b
\longrightarrow
\mathcal O(1)\otimes\mathsf B_b
\right].
\tag{20}
\]

This is a reflexive kernel sheaf. More directly, left exactness of global sections gives the equality needed here for every \(a\ge0\):

\[
H^0\bigl(\mathbb P(U),\mathscr K_b(a)\bigr)
=\mathcal K_{b,a}
=\mathcal Q_{a,b}.
\tag{21}
\]

Thus no saturation correction separates the actual coefficient component from the sheaf sections.

Let \(\rho_b\) be the rank of the kernel in (19) over \(\operatorname{Frac}(S_H)\). Since \(\mathcal K_b\) is a submodule of a free module,
\(\rho_b=0\) is equivalent to \(\mathcal K_b=0\). Its Hilbert polynomial gives

\[
\boxed{
\dim_{\mathbb C}\mathcal Q_{a,b}
=\frac{\rho_b}{(D-1)!}\,a^{D-1}
+O(a^{D-2})
\qquad(a\longrightarrow\infty).
}
\tag{22}
\]

Consequently, for a fixed \(b\), any upper bound
\(\dim\mathcal Q_{a,b}=O(a^{D-2})\) along an unbounded sequence of \(a\)'s would force \(\rho_b=0\), and hence \(\mathcal Q_{a,b}=0\) for every \(a\). Establishing such a bound for each \(b\) would prove \(\mathcal Q=0\). Formula (11) shows that the central polarization kernel has precisely this lower growth order when the other coefficient degree is fixed; the endpoint terms and their induced \(\eta\)-maps remain the unresolved contribution.

Finite generation or regularity alone does not supply this bound: it ensures an eventual Hilbert polynomial but does not force its leading coefficient \(\rho_b\) to vanish. On the open set where \(L_H\) is invertible, the remaining rational symmetric form is the actual Schur-complement form already described in [secondary-kernel-incidence.md](secondary-kernel-incidence.md). The generic rank of that compatible form is still the substantive issue.
