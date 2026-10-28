# The descended two-level coefficient sheaf

Date: 2026-10-28. Status: the exact raw closure gives the descended reflexive sheaf and its uniform restriction to a good coefficient plane. The linear Euler model is excluded by a separate actual \(\beta\)-support theorem. No classification of the full descended sheaf, splitting assertion, or automatic coefficient-quadratic syzygy is inferred.

The unit entry was reread in full. The completed earlier proofs are used as inputs. This note concerns the geometry of the two-level module, rather than the raw commutator or the Cartan Pfaffian equation.

## Actual input and intrinsic submodule

Fix the actual base and the full coefficient spaces of [global-section-two-level-closure.md](global-section-two-level-closure.md). Let

$$
\mathbb K=\mathbf k(a_i,b_i),\qquad S=\mathbb K[x,y],
\qquad N=xF_a+yF_b,
$$

and let \(K_j\) be the actual homogeneous pencil kernel. In the full \(\beta\) boundary,

$$
K_0=0,\qquad h=\dim K_1=p+1,\qquad
0\ne\mathbb K\bar q\subset Q_2.
$$

The distinguished quadratic line is the common nonzero image of all induced coefficient operators \(D_i:K_1\to Q_2\). Consequently it is intrinsic under changes of the ordered basis of the coefficient line, together with the inverse change of \(x,y\).

Choose any representative \(q\in K_2\), and set

$$
\mathscr M=S K_1+Sq.
$$

The proved raw closure is

$$
\boxed{\mathscr D_i\mathscr M\subseteq\mathscr M,\qquad
\mathscr D_i=y\partial_{a_i}-x\partial_{b_i}.}
\tag{1}
$$

It retains the derivatives of all rational coefficient functions. Equation (1) does not assert that the individual generators are raw-flat.

## Evaluation has constant rank on the whole pencil line

Let \(k_1,\ldots,k_h\) be a basis of \(K_1\). Their evaluations are independent at every point \(c\in\mathbb P^1\). Indeed, a nonzero linear combination vanishing at \(c\) is divisible by the linear form \(\ell_c\) vanishing there. Its quotient is a constant source vector \(u\), and

$$
0=N(\ell_cu)=\ell_cNu
$$

forces \(u\in K_0=0\).

The evaluation of \(q\) is independent of these \(h\) vectors at every point as well. Otherwise choose a binary linear form \(\ell\) with \(\ell(c)=1\) and constants \(d_i\) with

$$
q(c)=\sum_i d_i k_i(c).
$$

Then \(q-\ell\sum_i d_i k_i\) vanishes at \(c\), so it is \(\ell_c k'\) for a degree-one vector polynomial \(k'\). The pencil equation gives \(k'\in K_1\). This would put \(q\in S_1K_1\), contradicting \(\bar q\ne0\).

Thus the matrix with columns \(k_1,\ldots,k_h,q\) has rank \(h+1\) at every projective point. In particular the generators are \(S\)-independent and

$$
\boxed{
\mathscr M\simeq S(-1)^h\oplus S(-2),}
\tag{2}
$$

with an evaluation subbundle of the trivial source bundle on the entire generic pencil line.

This elementary argument uses only \(K_0=0\) and the fact that \(\bar q\) is a new quadratic generator. It does not assume a splitting of the complete kernel module.

## Endpoint descent

Evaluate the generators at \(x=1,y=0\). Equation (1) says that all \(b_i\)-derivatives of their endpoint matrix belong to its column space. Normalize an invertible maximal minor on a Grassmannian chart. The derivatives of the remaining chart coordinates vanish, so in characteristic zero that Grassmannian point depends only on \(a\). The other endpoint similarly depends only on \(b\).

The intrinsic basis-change invariance identifies these two endpoint maps and makes the result homogeneous. Hence there is a rational map

$$
\boxed{
\mathcal E:\mathbb P(\mathcal A)\dashrightarrow
\operatorname{Gr}(h+1,P),\qquad
\mathcal E([\theta])\subseteq\ker F_\theta,}
\tag{3}
$$

whose restriction to a generic coefficient line is the evaluation of \(\mathscr M\).

Let \(\mathscr E\subset P\otimes\mathcal O_{\mathbb P(\mathcal A)}\) be the saturated coherent subsheaf defined by (3). Its quotient is torsion-free. The depth lemma gives Serre's \(S_2\) condition for \(\mathscr E\), so it is reflexive. Its singular locus has codimension at least three, and the failure of its inclusion to be a subbundle has codimension at least two.

The universal map kills \(\mathscr E\), since it kills its generic fiber. On a generic coefficient line avoiding these exceptional loci, (2) gives

$$
\boxed{
\mathscr E|_\ell\simeq
\mathcal O_\ell(-1)^h\oplus\mathcal O_\ell(-2),\qquad
c_1(\mathscr E)=-(h+2).}
\tag{4}
$$

The completed universal coefficient-linear theorem implies

$$
\boxed{H^0(\mathbb P(\mathcal A),\mathscr E(1))=0.}
\tag{5}
$$

Indeed any such section composes with the source inclusion to give a coefficient-linear universal syzygy.

## What the actual common-column bound adds

The actual common-column bad-pair locus has codimension greater than two, by [global-section-pencil-bundle.md](global-section-pencil-bundle.md). Choose a generic coefficient plane \(\Pi\simeq\mathbb P^2\) such that:

* every line of \(\Pi\) has common-column injection;
* \(\Pi\) avoids the singular locus of \(\mathscr E\);
* \(\Pi\) meets the non-subbundle locus of the source inclusion in at most finitely many points.

Then \(\mathscr E|_\Pi\) is a vector bundle. For every line \(\ell\subset\Pi\), its inclusion into the trivial source bundle is generically injective and hence injective as a sheaf map. Therefore

$$
H^0(\ell,\mathscr E|_\ell)\subseteq
\ker(F_a,F_b)=0.
$$

Every line-splitting summand has degree at most \(-1\). The rank is \(h+1\) and total degree is \(-(h+2)\), so there is exactly one extra negative degree:

$$
\boxed{
\mathscr E(1)|_\ell
\simeq\mathcal O_\ell^{h}\oplus\mathcal O_\ell(-1)
\quad\text{for every line }\ell\subset\Pi.}
\tag{6}
$$

Thus actual bad-pair geometry upgrades the generic-line statement to uniformity on every line of a selected coefficient plane.

Equation (6) does not make the bundle trivial or split. For example,

$$
\Omega^1_{\mathbb P^2}(1)\oplus\mathcal O_{\mathbb P^2}^{h-1}
$$

has exactly that splitting on every line. This is a real vector-bundle model, rather than an arbitrary matrix counterexample.

## The actual exclusion of the linear Euler model

The separate theorem in [beta-euler-exclusion.md](beta-euler-exclusion.md) uses the full exterior coefficient support. If the descended sheaf is identified over the coefficient space with the untwisted pullback of

$$
\Omega^1_{\mathbb P(U)},\qquad\dim U=p+3,
$$

by one fixed linear projection \(\mathcal A\to U\), then its intrinsic first coefficient-response support is

$$
U^*\cap\operatorname{Ann}(a,b).
$$

The actual full \(\beta\) condition would make every generic such section equal to a \((p+1)\)-dimensional decomposable space \(\Lambda^pH\) in the critical coefficient dual. Varying \(a,b\) makes their union dense in the fixed \((p+3)\)-dimensional \(U^*\). Thus all of \(U^*\) would be decomposable and critical. The classification of linear decomposable spaces forces \(U^*\) to have common \((p-1)\)-factor type, because its dimension exceeds the maximum \(\beta\)-space dimension \(p+1\). Its sections cannot then be full \(\beta\) spaces. This excludes that precise Euler model.

The same note excludes untwisted nonlinear pullbacks by their lack of the necessary degree-one line sections. It keeps the limitation for twists explicit. An identification of the actual \(\mathscr E\) with an Euler pullback has not been proved by (1)--(6), and unrelated model identifications on different lines would not suffice.

## Why no coefficient-quadratic section has been produced

Raw closure (1) preserves a submodule; it does not make its generators simultaneously raw-flat. In particular it does not produce a nonzero coefficient-polynomial syzygy \(L_2(\theta)\).

The exact correspondence in [coefficient-polynomial-module.md](coefficient-polynomial-module.md) requires the literal equations

$$
\mathscr D_i k_2=0\quad\text{for every }i,
$$

not merely \(\mathscr D_i k_2\in\mathscr M\). A quadratic class may undergo nontrivial transport within this rank-\((p+2)\) module. Equivalently, (4) gives local quadratic sections on generic coefficient lines, while a full coefficient-quadratic syzygy would be a global section of the actual source kernel at twist two.

The saved results are the exact evaluation argument, endpoint descent, reflexive sheaf construction, and uniform plane type (6). The linear Euler countermodel is genuinely excluded by the actual \(\beta\) support, but the geometry recorded here does not classify every possible descended sheaf or replace the separate actual derivation-defect exclusion.
