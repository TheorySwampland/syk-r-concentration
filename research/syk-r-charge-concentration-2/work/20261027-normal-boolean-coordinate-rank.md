# Coordinate rank in the actual Boolean normal map

Date: 2026-10-27. Author: Lacia research team. Status: a simultaneous rank bound for every coordinate restriction of the actual Boolean normal operators, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite physical instance, enumeration, or numerical rank calculation is used.

The local Boolean operator loses at most a polynomial factor of rank on any subset of its monomial columns, for one generic positive distinct weight configuration. This controls actual coordinate restrictions. It does not prove injection for one odd coefficient or control the sums of linked moving source components.

## Actual operator

Retain $s\ge2$, $n=3s+3$, $L=\sum_i z_i$, and $A=\sum_i\lambda_i z_i$, with positive pairwise distinct weights. In a fixed output singleton sector, put

\[
-1\le j\le s,\qquad m=s+2j+3,\qquad
T_U=\mathbb C[z_i:i\in U]/(z_i^2),\quad |U|=m.
\]

The number of singleton pairs is $2(s-j)$. Define the actual operators from the [linked Boolean reduction](20261027-one-singleton-normal-reduction.md#actual-boolean-operator):

\[
C_U=\operatorname{pr}_{P_{U,j+2}}(L_U^{s-1})^{-1},
\qquad S_U=C_U\bigl(A_U^{s+1}(T_U)_j\bigr),
\qquad q_U=A_U^s\Pi_U C_U.
\tag{1}
\]

Here $\Pi_U$ is the actual primitive orthogonal projection away from $S_U$, and a negative source degree means the zero space. The central inverse in (1) acts from degree $s+j+1$ to degree $j+2$. Thus $q_U$ has

\[
M_j=\binom m{j+2}
\]

monomial columns. The [exact normal rank](20261027-forced-normal-target-dimension.md) is

\[
e_j=\binom m{j+1}-2\binom mj+\binom m{j-1}
-\mathbf1_{j=s-1}-(m-3)\mathbf1_{j=s},
\tag{2}
\]

where negative binomial indices give zero. Formula (2) also gives $e_{-1}=1$. The next possible singleton sector has zero normal target and is excluded.

## Simultaneous coordinate bound

There is a nonempty Zariski-open subset of positive distinct global weight configurations on which the following holds for every neutral index set $U$ and every subset $\mathcal T$ of the monomial columns of $q_U$:

\[
\boxed{
\operatorname{rank}\bigl(q_U|_{\operatorname{span}\mathcal T}\bigr)
\ge\left\lceil\frac{e_j}{M_j}|\mathcal T|\right\rceil.
}
\tag{3}
\]

Here and below, a Zariski-open subset of positive configurations means the intersection of a nonempty complex rank open with the positive real locus.

To prove (3), first regard the neutral weights as indeterminates. The entries of $q_U$ are rational functions of these weights: the primitive decomposition is fixed, and the orthogonal projection is obtained from a nondegenerate Gram matrix on the image of $C_\alpha$. One may choose a rational basis of that image on a rank chart. The column ranks therefore define a generic represented matroid.

Simultaneously permuting the neutral variables and their weights conjugates the actual operator (1). Hence every permutation of the $m$ variables is an automorphism of its generic column matroid. This action is transitive on the monomial columns, which are indexed by $(j+2)$-subsets through complementation.

Choose a basis $B$ of $e_j$ columns. Every permuted set $gB$, $g\in S_m$, is again a basis. Consequently

\[
\operatorname{rank}(\mathcal T)\ge|\mathcal T\cap gB|
\qquad(g\in S_m).
\]

Averaging over the group makes every column occur with frequency $e_j/M_j$, proving (3). This argument uses the matroid of the constrained operator itself, rather than a generic matrix of the same dimensions.

There are finitely many column subsets and neutral index sets for each symbolic value of $s$. Their generic-rank opens pull back to nonempty opens in the same global weight space, because restriction to the neutral coordinates is surjective. Their finite intersection is nonempty and meets the positive real locus. Thus all the bounds hold for one actual weight configuration. This is an existence argument, not an enumeration of those subsets.

## Uniform density

For $0\le j\le s$, the binomial part of the density in (3) is

\[
\frac{\binom m{j+1}-2\binom mj+\binom m{j-1}}
{\binom m{j+2}}
=\frac{(j+2)(s^2+5s+4-2j)}
{(s+j+2)(s+j+3)(s+j+4)}.
\tag{4}
\]

For $0\le j\le s-1$, its numerator is at least $(j+2)(s^2+3s+6)$ and its denominator is at most $(2s+1)(2s+2)(2s+3)$. Since

\[
8s(s^2+3s+6)-(2s+1)(2s+2)(2s+3)=26s-6>0,
\]

the density in (4) is at least $(j+2)/(8s)$. Away from $j=s-1$, this already gives $e_j/M_j\ge1/(4s)$. At $j=s-1$, the correction is $1/M_j$, with

\[
M_j=\binom{3s+1}{s+1}\ge\binom{3s+1}3\ge35,
\qquad \frac{8s}{s-1}\le16.
\]

Therefore $1/M_j\le(s-1)/(8s)$, and the same lower bound remains valid.

For $j=s$, (4) is

\[
\frac{s^2+3s+4}{4(s+1)(2s+3)}>\frac18.
\]

Its correction is $3s/\binom{3s+3}{s+2}$. Binomial unimodality gives

\[
\frac{3s}{\binom{3s+3}{s+2}}
\le\frac{24}{(3s+3)(3s+2)(3s+1)}\le\frac1{21}.
\]

Thus the paired density is greater than $1/8-1/21=13/168>1/(8s)$. Finally, $e_{-1}/M_{-1}=1/(s+1)\ge1/(4s)$. Combining these estimates yields

\[
\boxed{
\operatorname{rank}\bigl(q_U|_{\operatorname{span}\mathcal T}\bigr)
\ge\frac{|\mathcal T|}{8s}
\quad(-1\le j\le s),
}
\tag{5}
\]

with the stronger denominator $4s$ whenever $j\le s-1$. These are uniform inequalities for the symbolic sector dimensions.

## Scope for one coefficient

The bound applies to spans of selected coordinate monomials in the input of (1). In the actual one-singleton formula, that input is a sum of products $B_i|_U\,w_{J\setminus\{i\}}|_{z_i=0}$ with linked coefficient and source restrictions. Formula (3) does not replace those sums by independent coordinate columns.

Likewise, applying (3) separately to several output sectors does not make their ranks additive: the same actual odd-coefficient column can meet many sectors. A direct column-support estimate still loses an exponential factor for high-singleton sources. Controlling that overlap, or the rank of the linked moving-source sums themselves, remains necessary for a one-coefficient injection theorem. No full forced-kernel or RC conclusion is asserted.
