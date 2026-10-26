# Vertex defect through Koszul cohomology

Date: 2026-10-27. Author: Lacia research team.

Status: exact homological criterion for degree-one vertex torsion of an arbitrary Grassmannian linear section, awaiting independent review. No general vanishing or polynomial upper bound is proved. Applied to the actual primitive, the criterion forces an exponentially large, explicitly graded deficiency in a positive Koszul homology module.

The [unit entry](../ENTRY.md) was reread in full. This note uses no finite exterior instance, enumeration, or numerical rank calculation. Its actual input is [scheme primitive alignment and the vertex defect](20261027-scheme-primitive-alignment-and-vertex-defect.md). The argument below concerns the ordinary Plücker ring; it does not replace the separate problem of coupling its homology to the actual principal coefficient.

## General setup

Work over a field of characteristic zero. Let

$$
G=\operatorname{Gr}(t,n),\qquad
N=t(n-t),\qquad D=N+1,
$$

and let $\mathcal A$ be its standard graded Plücker coordinate ring. Thus $\mathcal A$ is Cohen–Macaulay of dimension $D$, with canonical module $\omega_{\mathcal A}=\mathcal A(-n)$. Let $L\subset\mathcal A_1$ be an $r$-dimensional space, put

$$
I=(L),\qquad \mathcal B=\mathcal A/I,\qquad
X=\operatorname{Proj}\mathcal B,\qquad
T_1=H^0_{\mathfrak m}(\mathcal B)_1,
\tag{1}
$$

and assume $r<N$. The irrelevant ideal $\mathfrak m$ can be taken in $\mathcal A$ or $\mathcal B$ when acting on a $\mathcal B$-module.

Let $K_\bullet=K_\bullet(L;\mathcal A)$ be the Koszul complex, with

$$
K_j=\bigwedge^jL\otimes\mathcal A(-j),\qquad
H_j=H_j(K_\bullet),\qquad
g=\operatorname{ht}_{\mathcal A}I,\qquad s=r-g.
\tag{2}
$$

Since $\mathcal A$ is Cohen–Macaulay, $g$ is also the grade of $I$, and the grade sensitivity of Koszul homology gives $H_j=0$ for $j>s$. Here $s$ is exactly the difference between the actual projective dimension $N-g$ and the expected dimension $N-r$.

## Exact relation sheaf

Let $\mathcal I_X\subset\mathcal O_G$ be the scheme ideal and define the sheaf of linear relations by

$$
0\longrightarrow\mathcal R_L
\longrightarrow L\otimes\mathcal O_G
\longrightarrow\mathcal I_X(1)
\longrightarrow0.
\tag{3}
$$

The Grassmannian has $H^0(\mathcal O_G)=\mathbf k$ and $H^1(\mathcal O_G)=0$. The map on constant sections in (3) is injective because $L$ is a space of independent linear forms. Consequently

$$
\boxed{
T_1
=H^0(G,\mathcal I_X(1))/L
\cong H^1(G,\mathcal R_L).
}
\tag{4}
$$

The first equality follows from the standard localization description of irrelevant torsion: $T_1$ is the kernel of $\mathcal B_1\to H^0(X,\mathcal O_X(1))$. Thus (4) retains the full scheme structure, including projective nilpotents.

## Finite Koszul criterion

**Proposition.** For $r<N$, the vector space $T_1$ has a finite filtration whose $j$th graded term is a subquotient of

$$
H^j\bigl(G,\widetilde H_j(1)\bigr)
\cong H^{j+1}_{\mathfrak m}(H_j)_1,
\qquad 1\le j\le s.
\tag{5}
$$

In particular,

$$
\boxed{
\dim T_1\le
\sum_{j=1}^{s}\dim H^{j+1}_{\mathfrak m}(H_j)_1.
}
\tag{6}
$$

Only the indicated finite list of internal-degree-one pieces is required. Their vanishing implies $T_1=0$; no vanishing in another internal degree is needed.

To prove the proposition, view the sheaf Koszul complex $\mathcal K^\bullet=\widetilde K_\bullet$ as a cochain complex with $\mathcal K^{-j}=\bigwedge^jL\otimes\mathcal O_G(-j)$. The line-bundle cohomology of the Grassmannian is

$$
H^i(G,\mathcal O_G(a))=0\quad(0<i<N),
\qquad H^0(G,\mathcal O_G(a))=0\quad(a<0).
\tag{7}
$$

These are the standard line-bundle Borel–Weil–Bott vanishings; Serre duality and $\omega_G=\mathcal O_G(-n)$ also identify $H^N(\mathcal O_G(a))$ with $H^0(\mathcal O_G(-a-n))^*$. In the hypercohomology sequence for $\mathcal K^\bullet(1)$, its row of ordinary global sections is just

$$
L\longrightarrow\mathcal A_1
$$

in cochain degrees $-1,0$. The possible top-cohomology row has total degree at least $N-r>0$. It cannot alter total degree zero. Therefore

$$
\mathbb H^0(G,\mathcal K^\bullet(1))=\mathcal B_1.
\tag{8}
$$

Put $\mathcal C^\bullet=\tau_{\le-1}\mathcal K^\bullet$. The truncation triangle

$$
\mathcal C^\bullet(1)\longrightarrow
\mathcal K^\bullet(1)\longrightarrow
\mathcal O_X(1)\longrightarrow
\mathcal C^\bullet(1)[1]
$$

and (8) identify

$$
T_1\cong\mathbb H^0(G,\mathcal C^\bullet(1)).
\tag{9}
$$

Indeed, $H^{-1}(G,\mathcal O_X(1))=0$ makes the map from the left side of the triangle injective in total degree zero, and its image is the kernel defining $T_1$. The remaining hypercohomology spectral sequence is

$$
E_2^{a,-j}
=H^a\bigl(G,\widetilde H_j(1)\bigr)
\Longrightarrow
\mathbb H^{a-j}(G,\mathcal C^\bullet(1)),
\qquad 1\le j\le s.
\tag{10}
$$

Its total-degree-zero terms have $a=j$. Each limiting term is a subquotient of its $E_2$ term, proving the filtration and (6). The second identification in (5) is the usual sheaf/local-cohomology comparison in positive sheaf-cohomological degree.

One sufficient depth condition, stronger than the precise degree condition, is

$$
\operatorname{depth}_{\mathfrak m}H_j\ge j+2
\quad\text{for every nonzero }H_j,\ 1\le j\le s.
\tag{11}
$$

For example, (11) follows if all positive Koszul homology modules are Cohen–Macaulay of dimension $D-g$: the assumption $r<N$ gives $j+1\le s+1<D-g$. Cohen–Macaulayness of the ambient ring $\mathcal A$ alone supplies neither (11) nor the degree-specific vanishings in (5).

## Excess one

When $s=1$, the negative truncation has only one cohomology sheaf. There is then an exact identification, rather than merely the bound (6):

$$
\boxed{
T_1\cong H^1(G,\widetilde H_1(1))
\cong H^2_{\mathfrak m}(H_1)_1.
}
\tag{12}
$$

It can also be expressed using the canonical module of $\mathcal B$. After choosing an orientation of the constant vector space $L$, Koszul self-duality and grade sensitivity give

$$
H_s\cong\operatorname{Ext}^{g}_{\mathcal A}(\mathcal B,\mathcal A)(-r)
=\omega_{\mathcal B}(n-r).
\tag{13}
$$

Here $\omega_{\mathcal B}:=\operatorname{Ext}^{g}_{\mathcal A}(\mathcal B,\omega_{\mathcal A})$ is the canonical module; (13) does not assume that $\mathcal B$ is Cohen–Macaulay. One way to see (13) is to apply $\operatorname{Hom}_{\mathcal A}(-,\mathcal A)$ to the Koszul complex. Every $H_j$ is annihilated by $I$, so its Ext groups below degree $g$ vanish. The total-degree-$g$ term is therefore $\operatorname{Ext}^{g}_{\mathcal A}(\mathcal B,\mathcal A)$, while self-duality identifies it with $H_{r-g}(r)$, up to the constant orientation line.

For excess one, (12) becomes

$$
\boxed{
T_1\cong
H^2_{\mathfrak m}(\omega_{\mathcal B})_{n-r+1}.
}
\tag{14}
$$

Thus even excess one leaves a definite deficiency group to control. An $S_2$ statement for the canonical module, if available, would only remove local cohomology in degrees zero and one; it does not remove the degree-two group in (14).

## Actual primitive consequence

Return to $n=3q-2$, $t=q-3$, and $L=J^\perp$ from the actual principal coefficient. Then

$$
N=(q-3)(2q+1),\qquad
r\le q^2-9\quad\Longrightarrow\quad
N-r\ge q^2-5q+6>0
\tag{15}
$$

for odd $q\ge5$. The hypotheses of the proposition therefore hold throughout the scheme-alignment range.

The existing actual argument gives

$$
\dim T_1\ge\operatorname{rank}P
\ge R_q-r,\qquad
R_q=\binom{2q-3}{q-3}.
$$

Combining it with (6) gives the new necessary condition

$$
\boxed{
\sum_{j=1}^{r-g}
\dim H^{j+1}_{\mathfrak m}
\bigl(H_j(J^\perp;\mathcal A)\bigr)_1
\ge R_q-r.
}
\tag{16}
$$

In this range $R_q-r>0$, so an actual survivor necessarily has $g<r$: its Grassmannian linear section has positive excess. Moreover, some index $1\le j\le r-g$ satisfies

$$
\dim H^{j+1}_{\mathfrak m}
\bigl(H_j(J^\perp;\mathcal A)\bigr)_1
\ge\frac{R_q-r}{r-g}.
\tag{17}
$$

Since $r-g\le r=O(q^2)$, the right side remains exponential in $q$. If the excess is one, this entire burden lies in the single group in (14).

The missing step is an upper bound or vanishing for these particular diagonal deficiency groups, either for all relevant linear systems or from the actual principal-coefficient constraints. The ambient Cohen–Macaulay property, the nonemptiness and positive dimension of $X$, and a description of its reduced span do not establish that step. No general positive-depth conclusion for $\mathcal A/(J^\perp)$ is asserted here.
