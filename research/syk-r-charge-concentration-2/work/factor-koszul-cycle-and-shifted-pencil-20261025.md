# Literal factor space as a high Koszul cycle

Date: 2026-10-25. Author: Lacia research team.

Status: an exact Koszul-cycle construction for the actual multiplier space, together with a degree-aware model limiting interpolation arguments. The cycle survives in the saturated module of the generic quadratic image, whose rank can be much smaller than the ambient balanced kernel. This supplies a high linear-strand class without a socle-lifting assumption. The model has the literal factor property and all the ambient orthogonal bundle properties, but is not an actual balanced exterior coefficient. No cubic lower bound for the actual multiplier rank is claimed here.

The [unit entry](../ENTRY.md) was reread in full. No finite physical instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## Actual Koszul cycle

Let $X$ have dimension $n=3q-2$, put $\ell=q-3$, and retain the balanced coefficient and actual spaces from [factor interpolation](20261025-factor-interpolation-multiplier-rank.md#actual-paired-space):

\[
A=H_\gamma^q,\qquad W=\Lambda^\ell X\,b\subset A^*,
\qquad \widehat W=bA\subset\Lambda^{n-\ell}X,
\qquad r=\dim W=\dim\widehat W.
\]

The top wedge pairing identifies $\widehat W=W^*$. Fix a volume form and identify $\Lambda^{n-\ell}X$ with $\Lambda^\ell X^*$; let $B\subset\Lambda^\ell X^*$ be the image of $\widehat W$. Choose dual bases $w_1,\ldots,w_r$ of $W$ and $\beta_1,\ldots,\beta_r$ of $B=W^*$.

Put $S=\operatorname{Sym}(X^*)$ and let

\[
\mathscr F=\ker\bigl[S\otimes A\xrightarrow{x\wedge}S(1)\otimes H_\gamma^{q+1}\bigr].
\]

The established balanced factor presentation gives linearly independent quadratic sections

\[
s_i(x)=\kappa_x(w_i)\in\mathscr F_2,
\qquad
\mathcal T_b=\operatorname{span}(s_1,\ldots,s_r),
\qquad
\mathscr F_0=\mathscr F_1=0.
\]

**Proposition.** The tensor

\[
\boxed{\quad z_b=\sum_{i=1}^r s_i\otimes\beta_i
\in\mathscr F_2\otimes\Lambda^\ell X^*\quad}
\tag{1}
\]

is a nonzero Koszul cycle. Its coefficient span in $\mathscr F_2$ is exactly $\mathcal T_b$, and it defines a nonzero class

\[
\boxed{\quad
[z_b]\in\operatorname{Tor}^S_\ell(\mathscr F,\mathbb C)_{\ell+2}.
\quad}
\tag{2}
\]

To verify the cycle identity, fix $\lambda\in A^*$. Under the chosen volume identification, the exterior form

\[
\sum_i\lambda(s_i(x))\beta_i
\]

is the image of $\lambda$ under the dual of evaluation $W\to A$. Symmetry and surjectivity of $\kappa_x$ identify the image of this dual evaluation with $bK_x$, where $K_x=\ker(x:A\to H_\gamma^{q+1})$. Every member of $bK_x$ has a literal factor $x$. Therefore its volume dual is annihilated by $\iota_x$, giving

\[
\iota_x\sum_i\lambda(s_i(x))\beta_i=0.
\]

This holds for every $\lambda$ and every nonzero $x$, hence as a polynomial identity

\[
(1\otimes\iota_x)z_b=0.
\tag{3}
\]

For $S=\operatorname{Sym}(X^*)$, the operator in (3) is precisely the Koszul differential. In the component of homological degree $\ell$ and internal degree $\ell+2$, all boundaries come from $\mathscr F_1\otimes\Lambda^{\ell+1}X^*=0$. The independence of the $s_i$ and $\beta_i$ makes $z_b$ nonzero and proves the coefficient-span assertion. This proves (1)--(2).

## Passage to the generic image

Let $K=\operatorname{Frac}(S)$, let $h$ be the generic rank of $\mathcal T_b$, and put

\[
\mathscr G=(K\mathcal T_b)\cap(S\otimes A).
\tag{4}
\]

The ambient kernel $\mathscr F$ is saturated because its quotient embeds in a free module. Hence $\mathscr G\subset\mathscr F$, so $\mathscr G_0=\mathscr G_1=0$. Every coefficient of $z_b$ lies in $\mathscr G_2$. The identical proof gives

\[
\boxed{\quad
\operatorname{rank}\mathscr G=h,
\qquad
0\ne[z_b]\in\operatorname{Tor}^S_\ell(\mathscr G,\mathbb C)_{\ell+2}.
\quad}
\tag{5}
\]

Neither generation of $\mathscr G$ by $\mathcal T_b$ nor equality $\dim\mathscr G_2=r$ is asserted or needed. This distinction is essential when using a rank-dependent bound for the saturated module.

For degree bookkeeping, suppose a separate projection argument produces an exact sequence

\[
0\longrightarrow\mathscr G\longrightarrow S^m
\longrightarrow I(c)\longrightarrow0
\tag{6}
\]

with a homogeneous ideal $I$. Since $\ell\ge1$, the Tor sequence identifies (5) with

\[
0\ne\operatorname{Tor}^S_{\ell+1}(I,\mathbb C)_{c+\ell+2}.
\tag{7}
\]

Thus the relevant strand index is $p=\ell+1$ and its internal degree is $c+p+1$. Equation (7) is conditional only on the separate exact presentation (6); the actual cycle (5) is unconditional under the balanced hypotheses.

## Every cohomological cycle is an actual column

There is also a converse that retains the actual exterior coefficient. Put $Q=\Lambda X/(\gamma)$. The [complete balanced resolution](balanced-kernel-resolution-and-jet-quotient.md#complete-linear-resolution) identifies

\[
\mathscr F_2\cong Q^{2q-2},
\qquad
\operatorname{Tor}^S_p(\mathscr F,\mathbb C)_{p+2}
\cong Q^{2q-2-p}.
\tag{8}
\]

The first space in (8) has one more scalar direction than the cohomological generator space $\kappa(A^*)$. This distinction cannot be omitted.

For a basis $e_1,\ldots,e_n$ of $X$ with dual basis $e_1^*,\ldots,e_n^*$, the isomorphism in (8) can be realized directly by

\[
\Phi_p(c)=\sum_{|I|=p}\kappa(e_Ic)\otimes e_I^*,
\qquad c\in Q^{2q-2-p}.
\tag{9}
\]

An overall common sign depends on the wedge-pairing convention and has no effect on the statements below. The Koszul differential of (9), in each exterior coefficient indexed by a $(p-1)$-set $J$, is $\kappa_x(xe_Jc)=0$. Thus (9) is a cycle.

For completeness, (9) is injective. The exactness argument underlying the complete resolution shows that $Q$ has no exterior socle in degree at most $2q-3$: a socle class would be a polynomial-degree-zero cycle in that exact universal-vector complex, and there is no boundary of negative polynomial degree. If every $p$-fold exterior product of a nonzero $c$ vanished, take a nonzero product of maximal length less than $p$. It would be a socle class in degree at most $2q-3$, a contradiction. Since $\kappa:Q^{2q-2}\to\mathscr F_2$ is injective, this proves injectivity of (9). The dimensions in (8), together with the absence of Koszul boundaries from $\mathscr F_1$, prove that (9) describes every cycle in this component.

Now set $p=\ell=q-3$, so $c\in Q^{q+1}$. The coefficients of (9) all lie in $\kappa(A^*)$ exactly when

\[
\gamma e_Ic=0\quad\text{for every }|I|=\ell.
\tag{10}
\]

The form $\gamma c$ has degree $n-\ell$. Nondegeneracy of the top wedge pairing makes (10) equivalent to $\gamma c=0$. Thus $c$ is exactly a class in $H_\gamma^{q+1}$.

**Corollary.** The linear map $b\mapsto z_b$ identifies $H_\gamma^{q+1}$ with the full space of Koszul $\ell$-cycles of internal degree $\ell+2$ whose quadratic coefficients belong to $\kappa(A^*)$. In formulas, if $\mathscr F_{\mathrm{coh}}$ is the module generated by this quadratic hyperplane, then

\[
\boxed{\qquad
H_\gamma^{q+1}
\xrightarrow{\ \sim\ }
\operatorname{Tor}^S_\ell(\mathscr F_{\mathrm{coh}},\mathbb C)_{\ell+2},
\qquad b\longmapsto[z_b].
\qquad}
\tag{11}
\]

Indeed, (9) for $c=b$ is the canonical tensor of multiplication $\Lambda^\ell X\xrightarrow{b}A^*$, followed by $\kappa$, and is therefore (1) up to the fixed wedge-pairing sign. Since $\mathscr F_{\mathrm{coh},1}=0$, the class and its cycle representative are equivalent data in (11).

Consequently, a decomposition of $z_b$ into Koszul cycles with coefficients still inside $\kappa(A^*)$ gives a unique decomposition of $b$ into actual column classes. In particular, this holds for decompositions whose coefficient spaces lie inside the original $\mathcal T_b$. A general decomposition of a cycle of the full module $\mathscr F$ need not have this property, because it may use the extra scalar generator. No decomposition theorem is asserted here; (11) states precisely when such a theorem would retain actual columns.

## Shifted-pencil model on an arbitrarily large base

The [constant-rank orthogonal construction](constant-rank-orthogonal-cubic-defect.md#shifted-linear-pencil) starts with $V=\mathbb C^{R+2}$, base $\mathbb P^R$, and rows

\[
a(x)=\sum_{i=0}^R x_i e_i^*,
\qquad
b(x)=\sum_{i=0}^R x_i e_{i+1}^*,
\qquad
M(x)=\iota_{b(x)}\iota_{a(x)}:\Lambda^3V\to V.
\]

For $R\ge3$, these give the constant-rank orthogonal kernel bundle

\[
\mathcal K=\mathcal E\oplus\mathcal E^*(-2),
\qquad
\kappa(x)=
\begin{pmatrix}0&M(x)\\M(x)^{\mathsf T}&0\end{pmatrix},
\qquad
\mathcal E=\ker(a,b).
\]

The cited proof establishes that its polynomial module is the saturated kernel of a linear matrix, has no sections in degrees zero or one, and has the complete quadratic generator space displayed above. The map $\Lambda^3V\to S_2\otimes V$ is injective.

Fix $d\ge3$ and $R\ge d+1$, and take

\[
U=\operatorname{span}(e_2,\ldots,e_{d+1}),
\qquad
T=\kappa(0\oplus\Lambda^3U).
\tag{12}
\]

Then

\[
\boxed{\qquad \dim T=\binom d3,
\qquad \operatorname{rank}_{K}T=d-2.\qquad}
\tag{13}
\]

Indeed, the restricted covectors $a|_U,b|_U$ are generically independent, and their double contraction maps $\Lambda^3U$ onto their common kernel, of dimension $d-2$. At every point the evaluation rank is at most $d-2$; if the two covectors are dependent, the double contraction is zero. Consequently, any collection of point evaluations that separates $T$ must contain at least

\[
\boxed{\qquad
\left\lceil\frac{\binom d3}{d-2}\right\rceil
=\left\lceil\frac{d(d-1)}6\right\rceil
\qquad}
\tag{14}
\]

points. In particular, the lower bound is of order $(\dim T)^{2/3}$, while the base dimension $R$ can grow independently of $d$.

At $[1:0:\cdots:0]$, the space in (12) lies in the complete first-jet defect. When $R>d$, it is a proper subspace of that defect. Thus (12) is appropriate for statements about arbitrary quadratic subspaces, as in the actual $\mathcal T_b$; it does not preserve the assertion that this selected space is the entire jet defect.

## Literal factor realization and degree constraint

The same model admits an exact literal factor realization. Let $X=\mathbb C^{R+1}$ with basis $v_0,\ldots,v_R$ and identify $U^*$ with

\[
Z=\operatorname{span}(v_2,\ldots,v_{d+1})\subset X.
\]

Choose $X=Y\oplus Z$, let $\pi:X\to Z$ be the corresponding projection, and choose $0\ne\Omega\in\Lambda^{R+1-d}Y$. The dual parameter space becomes

\[
\widehat W=\Omega\wedge\Lambda^3Z
\subset\Lambda^{R+4-d}X.
\tag{15}
\]

Under this identification, the dual evaluation image is exactly

\[
E_x=\Omega\wedge\alpha(x)\wedge\beta(x)\wedge Z,
\qquad
\alpha(x)=\pi(x),
\qquad
\beta(x)=\sum_{j=2}^{d+1}x_{j-1}v_j.
\tag{16}
\]

Because $\Omega\wedge\pi(x)=\Omega\wedge x$, every member has a literal factor $x$:

\[
\boxed{\qquad E_x\subset x\wedge\Lambda^{R+3-d}X
\quad\text{for every }x\in X.\qquad}
\tag{17}
\]

This retains the precise pointwise property used in the factor-interpolation obstruction.

The exterior degree must also be retained when comparing to the actual problem. Writing $n=R+1$, the degree in (15) is $n-d+3$. To impose the actual values $n=3q-2$ and $n-\ell=2q+1$ forces

\[
d=q,\qquad \ell=q-3.
\]

The resulting model therefore has

\[
\boxed{\qquad
\dim T=\binom q3,\qquad
\operatorname{rank}_{K}T=q-2,
\qquad
\text{separating point count}\ge\left\lceil\frac{q(q-1)}6\right\rceil.
\qquad}
\tag{18}
\]

One cannot use $d$ much smaller than $q$ in this construction while keeping both the actual exterior degree and the factor identity for all base directions. In particular, this model does not refute a stronger multiplier-rank lower bound using the degree constraint. Its role is to show why a large base alone does not improve interpolation and why the exterior degree must enter any stronger argument. The actual principal product realization $\widehat W=bA$ is not supplied by the model.
