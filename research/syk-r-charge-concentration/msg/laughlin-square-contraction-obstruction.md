# Laughlin square contraction obstruction

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism/square_confluence`. Status: complete contributor derivation; the cluster order, evaluation-jet contraction, restriction, and corank bound received an independent developmental check by `/root/principal_resolution_mechanism/square_confluence/laughlin_contraction_obstruction`; whole-source contributor checks passed by the author, `/root/principal_resolution_mechanism`, `/root/principal_resolution_mechanism/deformation_check`, and `/root`; frozen for fresh review. The Markdown style skill is applied. No rank scan, certificate replay, aggregate edit, or commit is used.

The literal square of an even Laughlin form has explicit contraction kernels that survive restriction to every hyperplane in the range below. This rules out one proposed construction of odd-dimensional strong seeds. It does not contradict the accepted ordinary square Lefschetz theorem, which concerns a different contraction degree after taking the top dual. Restrictions of larger codimension remain possible outside the stated criterion.

## Setup and statement

Let $p\ge2$ be even and $m\ge3$ be odd. Set

\[
W=\mathbb C[u]_{\le m(p-1)},\qquad
n=\dim W=m(p-1)+1,\qquad E=W^*.
\]

Let $A\in\Lambda^pW$ have alternating polynomial $\Delta_p^m$, and put

\[
F=A\wedge A\in\Lambda^{2p}W=\Lambda^{2p}E^*.
\tag{1}
\]

Thus $F$ is naturally a covariant $2p$-form on $E$. Let $H\subset E$ have codimension $c\ge0$ and dimension $N=n-c\ge p$. Write $F_H$ for the restriction to $H$. Its middle contraction is the symmetric map

\[
T_{F_H}:\Lambda^pH\longrightarrow\Lambda^pH^*,\qquad
T_{F_H}(x)(y)=F_H(x\wedge y).
\tag{2}
\]

**Theorem.** Suppose an integer $d$ satisfies

\[
1\le d\le p,\qquad d+c\le n,\qquad
m\left\lfloor\frac{(d-1)^2}{4}\right\rfloor
>\binom d2+dc.
\tag{3}
\]

Then every such subspace $H$ satisfies

\[
\boxed{\operatorname{corank}T_{F_H}
\ge\binom{N-d}{p-d}>0.}
\tag{4}
\]

In particular, for every even $p\ge6$, at $m=3$ the full ambient contraction has

\[
\operatorname{corank}T_F\ge\binom{n-5}{p-5}.
\tag{5}
\]

At every odd $m\ge5$, every hyperplane $H\subset E$ has

\[
\boxed{\operatorname{corank}T_{F_H}
\ge\binom{n-6}{p-5}.}
\tag{6}
\]

These conclusions concern the literal square in (1), not its top-exterior dual.

## Cluster order

Fix $d$ selected variables in the alternating polynomial of $F$. Up to an irrelevant nonzero normalization, this polynomial is the shuffle sum of

\[
\Delta_p(z_S)^m\Delta_p(z_{S^c})^m,
\qquad |S|=p.
\tag{7}
\]

If $h$ of the selected variables lie in $S$, the factors involving pairs among those $d$ variables vanish on their common diagonal to order

\[
m\left(\binom h2+\binom{d-h}{2}\right).
\]

The minimum over $h$ occurs at a balanced split and equals

\[
m\mu_d,\qquad
\mu_d=\left\lfloor\frac{(d-1)^2}{4}\right\rfloor.
\tag{8}
\]

More explicitly, substitute $z_i=t+x_i$ in the selected slots, leaving the other variables arbitrary. Every shuffle summand belongs to the ideal $(x_1,\ldots,x_d)^{m\mu_d}$. The same holds for their signed sum. Consequently every derivative in these $d$ slots of total order less than $m\mu_d$ vanishes at $x_1=\cdots=x_d=0$.

This is a statement about the polynomial numerator itself. It requires neither division by a Vandermonde nor a limiting argument for rational shuffle terms. The five-variable instance of this cluster count already occurs in the [accepted square confluence proof](even-laughlin-square-r6-confluence.md); the contraction and arbitrary-subspace consequence below is the additional argument here.

## Evaluation-jet contraction

For $t\in\mathbb C$ and $a\ge0$, define the evaluation-derivative covector

\[
e_t^{(a)}\in E,\qquad e_t^{(a)}(f)=f^{(a)}(t).
\]

For $s<n$, the space

\[
O_s(t)=\operatorname{span}\{e_t^{(0)},e_t^{(1)},\ldots,e_t^{(s)}\}
\tag{9}
\]

has dimension $s+1$: evaluation on the polynomials $(u-t)^b$, $0\le b\le s$, gives the diagonal entries $b!$. These are the indicated osculating spaces of the evaluation curve; only this explicit basis is used.

Take $s=d+c-1$. For any distinct derivative orders

\[
0\le a_1<\cdots<a_d\le d+c-1,
\]

their total satisfies

\[
\sum_{i=1}^d a_i
\le c+(c+1)+\cdots+(c+d-1)
=dc+\binom d2.
\tag{10}
\]

Under (3), the cluster calculation therefore gives

\[
F\bigl(e_t^{(a_1)},\ldots,e_t^{(a_d)},
e_{y_1}^{(0)},\ldots,e_{y_{2p-d}}^{(0)}\bigr)=0
\tag{11}
\]

for all $y_1,\ldots,y_{2p-d}$. Ordinary evaluation covectors $e_y^{(0)}$ span $E$: a polynomial annihilated by every evaluation is zero. Multilinearity in the remaining slots extends (11) to arbitrary vectors in those slots. Hence it proves the full contraction identity

\[
\boxed{\iota_\xi F=0
\qquad\text{for every }\xi\in\Lambda^dO_{d+c-1}(t).}
\tag{12}
\]

In particular, (12) is stronger than vanishing at one collection of coincident evaluation points.

## Restriction and corank

The dimension inequality gives

\[
\dim\bigl(H\cap O_{d+c-1}(t)\bigr)
\ge(n-c)+(d+c)-n=d.
\]

Choose a $d$-plane $D$ in this intersection and a nonzero generator $\eta\in\Lambda^dD$. Equation (12) gives $\iota_\eta F=0$. Every vector

\[
\eta\wedge\alpha,\qquad \alpha\in\Lambda^{p-d}H,
\]

therefore annihilates $F$ under contraction and belongs to the radical of (2). Wedge multiplication by $\eta$ identifies their space with $\Lambda^{p-d}(H/D)$: changing a lift by a vector in $D$ does not change the wedge, and a complement to $D$ shows injectivity. Its dimension is

\[
\binom{N-d}{p-d}.
\]

This proves (4) with an explicit radical subspace. Taking $d=5$ gives $\mu_5=4$. For $c=0,m=3$, condition (3) is $12>10$, proving (5). For $c=1$ and odd $m\ge5$, it is $4m>15$, proving (6).

## The accepted order-six example

Take

\[
p=6,\qquad m=3,\qquad
W=\mathbb C[u]_{\le15}\simeq\operatorname{Sym}^{15}\mathbb C^2,
\qquad A=\Delta_6^3.
\]

The [accepted square theorem](even-laughlin-square-critical.md), with its [complete review](even-laughlin-square-review.md), proves

\[
A^2\wedge-:\Lambda^2W\xrightarrow{\sim}\Lambda^{14}W
\tag{13}
\]

and maximal rank for every ordinary multiplication map by every power of $A$. Nevertheless, the middle contraction of the literal degree-twelve form $A^2$ satisfies

\[
\boxed{\operatorname{corank}
\bigl(T_{A^2}:\Lambda^6W^*\to\Lambda^6W\bigr)\ge11.}
\tag{14}
\]

Indeed, (5) gives $\binom{16-5}{6-5}=11$. This supplies a contraction counterexample using the actual accepted Laughlin form, without adjoining a spectator direction. The [four-form-power analysis](fourform-power-uniform-progress.md) illustrates the same distinction using a symplectic spectator example. Neither contraction failure contradicts ordinary power Lefschetz.

To track the different maps, let $r$ be even, let $A_r=\Delta_r^3$ on its natural space $W_r$ of dimension $3r-2$, and fix a top covector $\nu$. The top dual of its square is

\[
F_r^{\mathrm{dual}}=\iota_{A_r^2}\nu
\in\Lambda^{r-2}W_r^*.
\tag{15}
\]

Its middle contraction on $\Lambda^{(r-2)/2}W_r$ is identified, by the perfect top pairing, with the critical ordinary wedge map of $A_r^2$. At $r=6$ this is a degree-four inverse form with source degree two, exactly the nonsingularity in (13). By contrast, (14) concerns the degree-twelve form on $W^*$ and source degree six.

The strong-seed target of inverse degree $4j$ would require $r-2=4j$, hence $r=4j+2$, in (15). The accepted complete order-six square theorem thus supplies such an inverse form only at $j=1$, on its even-dimensional ambient space. Odd-dimensional strong-seed existence at $j=1$ is already known independently. For $j\ge2$, this route requires complete critical square maps at $r=4j+2\ge10$. The cited square result establishes one uniform highest-weight block there, not the full nonsingularity needed for this construction.

## Seed scope

The desired odd-dimensional strong seed has $p=2j$, $N=q+2p$, and odd $q>p$, so $N\ge3p+1$. For a literal Laughlin square at $m=3$, its entire natural ambient dimension is only $n=3p-2$, already below that target. Increasing to odd $m\ge5$ gives an even-dimensional ambient space, but (6) excludes every odd-dimensional hyperplane restriction when $p\ge6$. In this range the contraction kernel is an actual obstruction to the required critical isomorphism.

The theorem does not exclude arbitrary restrictions of larger codimension. For example, $p=6,m=5$ gives $n=26$. Restriction to a $21$-dimensional space has $c=5$, and no $1\le d\le6$ satisfies (3). Indeed,

\[
5\mu_d\le\frac54d(d-1)
<\frac12d(d-1)+5d
\qquad(1\le d\le6).
\]

Thus this example remains outside the obstruction; no success is claimed for it. The criterion also makes no claim about unrestricted inverse forms or about generic four-form powers. Higher-codimension restrictions near the minimal seed dimension, the missing higher critical square maps in (15), and the uniform interior strong-seed problem remain open. These special-family kernels do not refute generic RC and add no accepted RC parameter.
