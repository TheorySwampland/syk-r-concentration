# Rank-two third-body obstruction at the alternating endpoint

Date: 2026-10-25. Author: Lacia research team.

Status: a uniform obstruction to a genuinely three-form body family, awaiting independent review. Adding a decomposable third body quadric to two arbitrary body quadrics still cannot attain endpoint nullity at most two when the odd carrier has dimension \(q\) or \(q+2\). A more general parity criterion is proved below. The unrestricted generic endpoint problem remains open.

The unit entry was read in full, and the Markdown style skill was applied. This argument uses no finite exterior instance, enumeration, or numerical multiplication-rank calculation.

## Statement

Let \(q\ge5\) be odd and write

\[
R=H\oplus U,\qquad
\dim R=3q-4,\qquad
d:=\dim U\ \text{odd},\qquad 1\le d\le q+2,
\]

\[
\dim H=2h=3q-4-d,\qquad k=q-2,\qquad m=q-3.
\]

For arbitrary actual bivectors \(x,y\in\Lambda^2H\) and vectors \(a,b\in H\), set \(z=ab\). Allow every actual coefficient

\[
\eta\in\bigl(\mathbb C[x,y,z]\otimes\Lambda U\bigr)^q.
\tag{1}
\]

In particular, the third body quadric may have components across every common pair plane of a generic \(x,y\); it need not belong to their paired body algebra.

**Theorem.** If

\[
\binom{h}{q-3}\equiv1\pmod2,
\tag{2}
\]

then every coefficient in (1) satisfies

\[
\boxed{
\dim\ker\!\left[
\eta:\Lambda^{q-2}R\longrightarrow\Lambda^{2q-2}R
\right]\ge q-2\ge3.
}
\tag{3}
\]

Consequently (3) holds uniformly in both endpoint carrier cases:

\[
d=q:\quad h=q-2,\quad \binom{h}{q-3}=q-2\ \text{odd};
\]

\[
d=q+2:\quad h=q-3,\quad \binom{h}{q-3}=1.
\]

The assertion includes degenerate or nonsemisimple pairs \(x,y\), dependent \(a,b\), and arbitrary carrier coefficients. When (2) fails, this theorem makes no assertion about the endpoint nullity.

## The surviving diagonal symmetry

First work on the dense parameter set where \(x,y\) have a common paired decomposition

\[
H=\bigoplus_{i=1}^h P_i,
\qquad \dim P_i=2,
\]

and the projections \(a_i,b_i\) of \(a,b\) to every \(P_i\) are independent. The existence and density of the common decomposition were proved in the [two-body obstruction](alternating-endpoint-two-body-obstruction.md): the Pfaffian pencil of a generic pair has distinct roots, and its symplectically self-adjoint endomorphism has two-dimensional symplectic eigenspaces.

Use the local bases

\[
e_i=a_i,\qquad f_i=b_i.
\]

Then

\[
x=\sum_i c_i e_if_i,\qquad
y=\sum_i d_i e_if_i,\qquad
a=\sum_i e_i,\qquad b=\sum_i f_i.
\tag{4}
\]

Let \(V=\mathbb C^2\). Acting by the same element of \(\operatorname{SL}_2\) on every ordered pair \((e_i,f_i)\) makes

\[
H\cong V\otimes\mathbb C^h.
\]

Each paired volume \(e_if_i\) is fixed. The span of \(a,b\) is another copy of \(V\), so \(ab\) is fixed too. Hence all three body quadrics, every coefficient in (1), and a volume form on \(R\) are fixed by this diagonal \(\operatorname{SL}_2\), acting trivially on \(U\).

The third quadric breaks the independent pair-plane torus in general, but a diagonal \(\operatorname{SL}_2\) survives. This is the symmetry responsible for (3).

## The odd multiplicity

Fix a volume on \(R\). The endpoint multiplication is equivalent under exterior duality to the pairing

\[
B_\eta(\alpha,\beta)=\int_R\eta\alpha\beta,
\qquad \alpha,\beta\in E:=\Lambda^kR.
\tag{5}
\]

Since \(k=q-2\) is odd, (5) is alternating. It is also invariant under the diagonal \(\operatorname{SL}_2\).

We compute the multiplicity of \(\operatorname{Sym}^{m}V\), where \(m=q-3=k-1\) is even. Give \(e_i\) weight \(+1\), \(f_i\) weight \(-1\), and \(U\) weight zero. A source monomial of body degree \(s\) has weight congruent to \(s\) modulo two and absolute weight at most \(s\).

A weight-\(m\) vector in \(E\) must therefore have body degree exactly \(m\): the only larger possible body degree is \(k=m+1\), whose weights are odd. Its carrier degree is one, and every body factor must be an \(e_i\). Thus the entire weight-\(m\) space has dimension

\[
M=d\binom{h}{m},
\tag{6}
\]

with basis consisting of

\[
e_{i_1}\cdots e_{i_m}u,
\qquad i_1<\cdots<i_m,
\qquad u\ \text{in a basis of }U.
\]

There is no weight \(m+2=k+1\) in the source, so every weight-\(m\) vector is a highest-weight vector. No irreducible representation of larger highest weight and the same parity can occur. Consequently the complete \(\operatorname{Sym}^{m}V\) isotypic component is

\[
W\cong\operatorname{Sym}^{m}V\otimes\mathbb C^M.
\tag{7}
\]

The irreducible representation \(\operatorname{Sym}^{m}V\) has a nondegenerate invariant bilinear form \(Q_m\), symmetric because \(m\) is even. By invariance and irreducibility,

\[
B_\eta|_W=Q_m\otimes C_\eta,
\tag{8}
\]

where \(C_\eta\) is an alternating form on the multiplicity space \(\mathbb C^M\). If (2) holds, then \(M\) is odd because \(d\) is odd. Therefore \(C_\eta\) has a nonzero radical, and

\[
\dim\operatorname{rad}(B_\eta|_W)
\ge\dim\operatorname{Sym}^{m}V
=m+1=q-2.
\tag{9}
\]

The component \(W\) in (7) is the complete isotypic component. An invariant pairing has no cross term between nonisomorphic irreducible representations, so \(W\) is orthogonal to the sum of all other isotypic components. Its radical in (9) is therefore contained in the radical of the full pairing (5). Exterior duality identifies that full radical with the literal kernel of multiplication by \(\eta\), proving (3) on the dense parameter set.

This uses the whole isotypic component of the source. It does not infer a full kernel vector from degeneracy of an arbitrary restricted matrix.

## Extension to every actual parameter

Because \(z^2=0\), parameterize (1) by

\[
\eta=
\sum_{r,s\ge0}x^ry^s\theta_{r,s}
+ab\sum_{r,s\ge0}x^ry^s\phi_{r,s},
\tag{10}
\]

where

\[
\theta_{r,s}\in\Lambda^{q-2r-2s}U,
\qquad
\phi_{r,s}\in\Lambda^{q-2-2r-2s}U,
\]

and only valid carrier degrees are included. This gives a finite affine parameter space for \(x,y,a,b\) and the actual carrier coefficients.

The endpoint multiplication matrix is polynomial in these parameters. Its rank being at most \(\dim E-(q-2)\) is a closed condition. The common paired decomposition holds for a dense open of \(x,y\), and independence of every projected pair \(a_i,b_i\) holds densely over each such body pair. Thus the condition has already been proved on a dense parameter set and extends to every parameter value. This proves the theorem without genericity assumptions on the individual body forms.

## The requested forced-sector calculation

Specialize to \(d=q\), so \(h=q-2\) is odd and \(m=h-1\). For a two-body coefficient \(\eta_0\), the previous obstruction supplies carrier lines \(\ell_i\subset U\) and the literal kernel sector

\[
K=\bigoplus_{i=1}^{h}
\left(\bigotimes_{j\ne i}P_j\right)\otimes\ell_i.
\tag{11}
\]

Choose nonzero generators of the \(\ell_i\), denoted by the same symbols. For an arbitrary perturbation

\[
\delta=ab\eta_1,
\qquad
\eta_1\in\bigl(\mathbb C[x,y]\otimes\Lambda U\bigr)^{q-2},
\]

only its body-degree-zero coefficient \(\theta\in\Lambda^{q-2}U\) contributes to \(B_\delta|_K\). Indeed, both source factors already have body degree \(h-1\), leaving exactly the two body degrees occupied by \(ab\). If

\[
R_{ij}=\int_U\theta\ell_i\ell_j,
\]

then, with compatible volume conventions,

\[
B_\delta(p_i\ell_i,p_j'\ell_j)
=R_{ij}\int_H ab\,p_i p_j'.
\tag{12}
\]

The diagonal block vanishes because \(R_{ii}=0\). For \(i\ne j\), the relevant cross-plane piece of \(ab\) in the bases (4) is

\[
e_if_j-f_ie_j.
\]

The space \(K\) and its restricted alternating pairing are invariant under the same diagonal \(\operatorname{SL}_2\). Each tensor product in (11) contains \(\operatorname{Sym}^{h-1}V\) once. Thus its complete highest isotypic component has multiplicity \(h\), which is odd. Repeating (8) inside \(K\) gives

\[
\boxed{\operatorname{corank}(B_\delta|_K)\ge h=q-2.}
\tag{13}
\]

So the forced-sector first-order matrix cannot have corank at most two. This conclusion uses no assumption that \(K\) is the entire kernel of \(\eta_0\).

The radical of this restricted perturbation matrix need not itself be a kernel of the full perturbed endpoint matrix. The full-family theorem (3) establishes the stronger literal endpoint obstruction separately through the complete source isotypic component (7).

## Scope

The result excludes a rank-two third body quadric for carrier dimension \(q\) or \(q+2\), even when that quadric couples every common pair plane of the first two. It also gives the parity criterion (2) at every odd carrier dimension in the stated range.

A third body quadric of higher rank need not preserve this diagonal \(\operatorname{SL}_2\). Three arbitrary body quadrics, multiple independent decomposable perturbations, and coefficients containing odd body factors remain outside the present obstruction.
