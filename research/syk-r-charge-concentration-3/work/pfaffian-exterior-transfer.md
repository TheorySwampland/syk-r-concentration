# Pfaffian exterior transfer

Date: 2026-10-28. Status: completed checkpoint; independent review remains pending. The graph-Koszul comparison, finite transfer formula, and first-wall Tor support below are exact. The resulting $d_2$ and $d_3$ operations are not evaluated, and first-wall vanishing is not proved.

The unit [entry](../ENTRY.md) was reread in full. The accepted [scalar Pfaffian theorem](pfaffian-normal-family.md) is used only as input. This continuation retains the actual independent two-forms, the full incoming quotient, and the higher extension data. No finite $(q,N)$ rank calculation or independent audit is used.

## Actual family

Let $q\ge3$ be odd, $\dim U=q$, $\dim W=2q+3$, and set

$$
R=\mathbb C[b_{ij}:1\le i<j\le q].
$$

Let $\Psi(b)=\exp(\sum b_{ij}\iota_j\iota_i)\omega_U$ be the full odd Pfaffian form. Choose actual independent two-forms $\beta_{ij}\in\Lambda^2W$ and a full generic odd form $\eta\in\Lambda^qW$. Scalar coefficients of these forms may remain algebraically independent throughout. The physical differential is

$$
d_C=C\wedge-,\qquad
C=\eta+\Psi(\beta)\in\Lambda^q(U\oplus W).
\tag{1}
$$

No independent higher-normal coefficient is introduced: all of them remain the specified Pfaffians in the same $\beta_{ij}$.

The scalar module

$$
H_\Psi=H(R\otimes\Lambda U,\Psi(b)\wedge-)
$$

is Cohen–Macaulay of codimension three and has projective dimension three over $R$, by the frozen scalar theorem. This module alone is not a model for the specialized differential.

## Graph-Koszul free comparison

Index the $M=\binom q2$ pairs by $e$. Introduce odd variables $s_e$. Assign physical weights

$$
\deg b_e=2,\qquad
\deg s_e=2-q,\qquad
\deg U=\deg W=1.
$$

On

$$
\mathcal G=
R\otimes\Lambda U\otimes\Lambda W\otimes\Lambda(s_1,\ldots,s_M)
$$

use the actual differential

$$
\boxed{
D=\Psi(b)\wedge-+\eta\wedge-
+\sum_e(b_e-\beta_e)\iota_{s_e}.}
\tag{2}
$$

All operators have physical degree $q$ and odd parity. The three summands anticommute under the graded tensor convention, so $D^2=0$.

The augmentation

$$
\epsilon:\mathcal G\longrightarrow\Lambda(U\oplus W),
\qquad
b_e\mapsto\beta_e,\quad s_e\mapsto0
\tag{3}
$$

intertwines (2) with (1) and is a quasi-isomorphism.

To justify this without flatness, first view $R\otimes\Lambda W$ as a polynomial module in the independent $b_e$. The sequence $b_e-\beta_e$ is regular on it: each successive polynomial is monic in a new variable, and quotienting eliminates that variable. Its Koszul complex therefore resolves the actual $R$-module $\Lambda W$ with action $b_e\mapsto\beta_e$. Adding $\eta\wedge-$ preserves that comparison; it is a commuting differential on a bounded exterior module. Finally the original scalar multiplication complex has a finite free flag by increasing $U$ degree, since every component of $\Psi$ has positive $U$ degree. Tensoring this free-flag complex preserves the quasi-isomorphism. No minimal cancellation or assumed free flag on a transferred module is used.

Thus (2) is a free comparison for the actual exterior specialization, not tensoring a resolution of $H_\Psi$ in place of the original differential.

## Hyper-Tor spectral sequence

Filter (2) by the number of $s$ variables. The differential preserving that number is $\Psi(b)\wedge-+\eta\wedge-$. Over the coefficient field, the tensor-product homology is

$$
E_1=
H_\Psi\otimes H_\eta(W)\otimes\Lambda(s_1,\ldots,s_M).
$$

The first induced differential is

$$
d_1=\sum_e(b_e-\beta_e)\iota_{s_e},
\tag{4}
$$

where each $\beta_e$ acts on the actual $\eta$-cohomology. This action is well-defined because the two-form has even degree and commutes with multiplication by $\eta$.

The standard graph resolution identifies its homology as

$$
\boxed{
E_2^{s,j}=
\operatorname{Tor}_s^R(H_\Psi,H_\eta(W))_j
\ \Longrightarrow\
H_C^{\,j-qs}(U\oplus W).}
\tag{5}
$$

Here the $R$-action on $H_\eta(W)$ is precisely $b_e\mapsto\beta_e\wedge-$, and $j$ is the usual internal Tor grading with $b_e$ of degree two. Scalar parameters of $\eta$ and the $\beta_e$ can be retained, or localized to their common fraction field. The graph argument works before such localization.

The filtration is finite, with $0\le s\le M$, so convergence does not require an asymptotic or completeness hypothesis. The higher differential has bidegree

$$
d_r:(s,j)\longmapsto(s-r,j+q(1-r)),
\tag{6}
$$

which raises the physical degree $j-qs$ by $q$.

Since $\operatorname{pd}_R H_\Psi=3$,

$$
\boxed{E_2^{s,j}=0\quad(s>3).}
\tag{7}
$$

Consequently only $d_2$ and $d_3$ can remain after the Tor page. They are genuine extension operations. The scalar Cohen–Macaulay theorem does not set either of them to zero.

## Finite transferred operation

There is an explicit version that keeps $\eta$ as an actual differential throughout. Choose a homogeneous contraction of complexes of vector spaces

$$
(H_\Psi,0)
\ \underset{\pi}{\stackrel{i}{\rightleftarrows}}\
(R\otimes\Lambda U,d_\Psi),
\qquad
d_\Psi h+hd_\Psi=1-i\pi,
\qquad h^2=hi=\pi h=0.
$$

The maps are linear over the ground field, and need not be $R$-linear. This failure of $R$-linearity is exactly where the higher operations reside. Extend them over $\Lambda W\otimes\Lambda s$ with the graded tensor convention. Put

$$
K_b=\sum_e b_e\iota_{s_e},
\qquad
K_\beta=\sum_e\beta_e\iota_{s_e},
\qquad K=K_b-K_\beta.
$$

Because $hK$ lowers the number of $s$ variables, the perturbation series is finite. The exact transferred differential is

$$
\boxed{
D_H=\eta\wedge-
+\sum_{r=1}^{M}(-1)^{r-1}\pi K(hK)^{r-1}i.}
\tag{8}
$$

It is a differential on
$H_\Psi\otimes\Lambda W\otimes\Lambda s$
and is connected to the actual complex (1) by the transferred quasi-isomorphisms and (3).

The first term of the sum is

$$
\pi Ki=
\sum_e(\mu_1(b_e)-\beta_e)\iota_{s_e},
$$

where $\mu_1$ is the ordinary $R$-module action on $H_\Psi$. For every $r\ge2$, all terms containing $K_\beta$ vanish: at an end they contain $\pi h$ or $hi$, and in the middle they contain $h^2$, since the even exterior multiplier $\beta_e$ acts on the separate $W$ factor. The same argument leaves $\eta\wedge-$ unchanged. Therefore

$$
\boxed{
D_H=\eta\wedge-
+\sum_e(\mu_1(b_e)-\beta_e)\iota_{s_e}
+\sum_{r=2}^{M}(-1)^{r-1}
\pi K_b(hK_b)^{r-1}i.}
\tag{9}
$$

All higher operations in this model are determined by the original scalar differential module; they are not determined by its ordinary homology module alone. The actual two-forms occur in the specified linear graph term, and $\eta$ remains the actual exterior differential. Formula (9), including every higher term, is compatible with nonflat specialization.

If one transfers the $\eta$ complex to $H_\eta$ as well, its own higher coefficient operations must also be retained. Accordingly the $d_2,d_3$ in (5) include the induced interactions from both differential modules. They are not asserted to be merely the isolated scalar terms of lengths two and three in an arbitrarily chosen contraction.

## First-wall weight support

Write $q=2h+1$. The pure-module filtrations in Sam–Weyman, Proposition 2.1 and Theorem 2.2, also determine a rigorous free-generator shift bound for $H_\Psi$. After converting the Koszul homological degree to the $U$-cochain convention, every factor is one of $M_i\otimes\det U$, with $0\le i\le h-1$, with multiplicities. Its physical free-generator weights in resolution columns $0,1,2,3$ are

$$
\boxed{
(q+i,\quad 2q-1-i,\quad 2q+1+i,\quad 3q-i).}
\tag{10}
$$

For the grading conversion, a factor $M_i$ occurring in Koszul degree $j$ has ordinary coefficient-generator degree $(i+j)/2$ after undoing the Koszul shift. Its $U$ degree is $q-j$, giving physical weight $2(i+j)/2+q-j=q+i$. The three successive resolution shifts in ordinary coefficient degree are $h-i$, $h+1$, and $2h-i+1=q-i$, which gives (10) when coefficient variables have weight two.

Applying the graded horseshoe construction to the finite filtrations gives a length-three free resolution of $H_\Psi$ whose generator weights are contained in the union of (10). This assertion does not require a direct-sum decomposition of its homology or a formal identification of the differential module.

After the graph shift $-qs$, the effective physical offsets in the four Tor columns are

$$
(q+i,\quad q-1-i,\quad 1+i,\quad -i).
\tag{11}
$$

The accepted [upstream closed-window theorem](../../syk-r-charge-concentration-2/work/upstream-synthesis.md) applies to full generic $\eta$ on $W$, because $\dim W=2q+3\le3q+2$. Its bottom nonzero possible degree is $h+2$. At total physical degree $q+1$, columns zero and one of this free resolution tensored with $H_\eta$ would therefore require, respectively,

$$
H_\eta^{1-i}=0,\qquad H_\eta^{i+2}=0
\qquad(0\le i\le h-1).
$$

Both vanish. Consequently

$$
\boxed{
E_2^{0,q+1}=E_2^{1,2q+1}=0.}
\tag{12}
$$

Thus first-wall cohomology can only arise from Tor columns two and three. Their candidate base $W$ degrees, before taking homology of the resolution maps, are

$$
\begin{array}{c|c}
\text{Tor column}&\text{base }W\text{ degree}\\
\hline
2&q-i\\
3&q+1+i
\end{array}
\qquad0\le i\le h-1.
\tag{13}
$$

These degrees are in the allowed window and are not declared zero.

There is no incoming higher differential to either surviving first-wall column. Tor two can only be killed by its outgoing $d_2$ to Tor zero at physical degree $2q+1$. Tor three first maps by $d_2$ to Tor one at physical degree $2q+1$, and its remaining kernel can map by $d_3$ to the corresponding Tor-zero quotient. Those target pieces can be nonzero. Therefore (12) narrows the actual obstruction but does not force vanishing: the two unresolved operations are precisely what must remove the remaining first-wall pieces.


## Scope and remaining first-wall condition

At physical degree $q+1$, the exact target is the vanishing of the surviving filtration pieces

$$
E_\infty^{s,q+1+qs},\qquad 0\le s\le3.
\tag{14}
$$

The Tor page and its $d_2,d_3$ provide a finite, legitimate obstruction problem. An ordinary Tor class need not survive these operations, and a scalar homology identification cannot decide (14).

The genericity used for $\eta$ is in the full coefficient space on $W$. The form $C$ in (1) belongs to a restricted Pfaffian family. No theorem asserting that this family meets the full coefficient maximal-rank open set has been supplied. In particular, full-generic identities for $H_C$ or for products with arbitrary $q$-forms are not imported into (5). Only identities proved for actual $\eta$, actual two-form actions, or tangent directions of this restricted family may be used.

This comparison preserves all incoming boundaries and all nonflat Tor terms. No first-wall vanishing or uniform surviving class has yet been derived from it; $d_2$ and $d_3$ remain the concrete unresolved operations.
