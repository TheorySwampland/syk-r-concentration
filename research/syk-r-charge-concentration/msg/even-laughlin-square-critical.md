# Even Laughlin critical square

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism`. Status: complete bounded contributor result; whole-source review of this note, the order-six companion, and its coefficient checker passed by `/root/principal_resolution_mechanism/deformation_check`. The full uniform critical map remains unresolved. No multiplication-matrix scan or genericity assertion about the invariant family is used. The Markdown style skill is applied.

Put

\[
a=\frac{r-2}{2},\qquad s=a+1,\qquad
N=6a+4,\qquad M=4a+4=2r,
\]

and let

\[
W=\operatorname{Sym}^{N-1}\mathbb C^2,
\qquad A=\Delta_r^3\in\Lambda^rW.
\]

The missing second-power Lefschetz map is

\[
L_{A^2}:\Lambda^aW\longrightarrow\Lambda^{N-a}W.
\tag{1}
\]

The [accepted first-power extension](even-laughlin-first-lefschetz.md) proves first-power maximal rank for this family and $A^2\ne0$. These facts alone do not settle (1).

## Read–Rezayi expression

The square is an antisymmetrized product of two cubic Laughlin polynomials. Up to a nonzero scalar, its alternating polynomial is

\[
A^2(z_1,\ldots,z_M)=c\,\Delta_M(z)Q(z),\qquad c\ne0,
\tag{2}
\]

where

\[
Q(z)=\sum_{S_1\sqcup S_2\sqcup S_3\sqcup S_4=[M]\atop |S_j|=s}
\prod_{j=1}^4\Delta(z_{S_j})^2.
\tag{3}
\]

The sum may use ordered blocks; changing that convention changes only $c$. This is the fermionic four-cluster Read–Rezayi expression. Its identification with the antisymmetrized Halperin $(330)$ polynomial is also stated in [Jeong et al., arXiv:1601.00403](https://arxiv.org/abs/1601.00403). The [companion confluence derivation](even-laughlin-square-r6-confluence.md) supplies an elementary proof by the densest clustering condition, so the result below does not require assuming a physical wave-function identification.

## Highest-weight block

**Proposition.** For every $a\ge1$, map (1) is nonzero, hence an isomorphism, on the unique irreducible $SL_2$ summand of highest weight $a(N-a)=a(5a+4)$ in $\Lambda^aW$.

Normalize $Q$ as in (3). Its coefficient in the Schur basis at the rectangle $(a^M)$ is strictly positive:

\[
[s_{(a^M)}]Q>0.
\tag{4}
\]

To prove this, restrict all variables to the unit circle. For any block $S$ of size $s=a+1$,

\[
\Delta(z_S)^2\left(\prod_{i\in S}z_i\right)^{-a}
=(-1)^{s(s-1)/2}|\Delta(z_S)|^2.
\]

Four blocks give total sign $(-1)^{2s(s-1)}=1$. Consequently

\[
Q(z)\left(\prod_{i=1}^M z_i\right)^{-a}
=\sum_{S_1\sqcup\cdots\sqcup S_4=[M]\atop |S_j|=s}
\prod_{j=1}^4|\Delta(z_{S_j})|^2>0
\tag{5}
\]

whenever the variables are pairwise distinct.

The alternant formula for Schur polynomials and orthogonality of distinct monomials on the unit torus give

\[
[s_{(a^M)}]Q
=\frac1{M!}\int_{\mathbb T^M}
Q(z)\left(\prod_i z_i\right)^{-a}
|\Delta_M(z)|^2\,d\mu(z),
\tag{6}
\]

where $d\mu$ is product normalized circle measure. Equations (5) and (6) prove strict positivity.

In the basis $e_j=z^j$ of $W$, the alternant $\Delta_Ms_{(a^M)}$ has Slater indices

\[
\{a,a+1,\ldots,a+M-1\}.
\]

Thus (4) says that $A^2$ has a nonzero coefficient on precisely this middle interval. Its complement consists of the two extremal source sets

\[
I_- =\{0,\ldots,a-1\},\qquad
I_+ =\{N-a,\ldots,N-1\}.
\]

Their critical pairing

\[
[e_{I_-}\wedge A^2\wedge e_{I_+}]_{e_0\wedge\cdots\wedge e_{N-1}}
\tag{7}
\]

is therefore nonzero. These wedges are the lowest and highest vectors of the unique highest-weight summand in $\Lambda^aW$. Since (1) is $SL_2$-equivariant, (7) proves the proposition.

This identifies an entire uniform representation block, not just the scalar nonvanishing of $A^2$.

It also rules out a simple possible obstruction on the hole side. Let $B=*A^2\in\Lambda^{2a}W^*$ denote the top-exterior dual. For $a\ge2$, its alternating polynomial cannot be divisible by $\Delta_{2a}^3$. Indeed, its coefficient on $I_-\cup I_+$ is nonzero by (7). Assigning the first $a$ variables the exponents $0,\ldots,a-1$ gives total degree $a(a-1)/2$, whereas a factor $\Delta_{2a}^3$ would force degree at least $3a(a-1)/2$ in those variables. The invariant identification $W^*\simeq W$ reverses and rescales basis indices and preserves this extreme union. Thus this exclusion is unchanged by the choice of the dual convention. It excludes Laughlin pair clustering of the hole form, but not other possible kernel channels of (1).

## Complete order-six case

The [companion proof](even-laughlin-square-r6-confluence.md) establishes the entire critical isomorphism at $r=6$:

\[
(\Delta_6^3)^2\wedge-:
\Lambda^2\operatorname{Sym}^{15}\mathbb C^2
\xrightarrow{\ \sim\ }
\Lambda^{14}\operatorname{Sym}^{15}\mathbb C^2.
\tag{8}
\]

Here the symmetric source coordinates identify the source with $\operatorname{Sym}^2(\operatorname{Sym}^{14}\mathbb C^2)$. Its eight irreducible summands, of highest weights $28,24,20,16,12,8,4,0$, all have multiplicity one. Two fivefold confluences and extraction of the highest power in four free coordinates give one explicit linear functional $\mathcal L$ on the source. It is a necessary condition on the actual shuffle kernel, not an independently imposed scalar equation.

On the lowest-degree vectors $(v-u)^{2j}$, the functional is given by

\[
\mathcal L((v-u)^e)
=\frac1{24}e(e-2)(e-4)(e-6)
(e-11)(e-13)(e-15)(e-17).
\tag{9}
\]

This detects the four summands with $j=4,5,6,7$. For $j=0,1,2,3$, suitable descendants under the source raising operator give the nonzero values $3027024,1330560,476280,120960$. Hence no irreducible summand can lie in the invariant kernel. The companion source derives the residue, its complete finite coefficient formula, and each descendant; its [exact checker](../work/square-r6-confluence/check_coefficient.py) verifies these coefficient identities without constructing an exterior rank matrix.

Combining (8) with the already-established first-power ranks gives maximal rank for every multiplication map by every power of $\Delta_6^3$ on $\Lambda^*\operatorname{Sym}^{15}\mathbb C^2$. This uses that $A^3$ already has degree $18>16$.

## Remaining block

The critical pairing has symmetry $(-1)^a$. Every irreducible summand of $\Lambda^aW$ has highest-weight parity $a$, so its invariant pairing has the same symmetry. The induced form on every multiplicity space is therefore symmetric. There is no forced odd-dimensional skew block, and the source and target characters agree exactly.

Equivalently, the pairing is the restriction of the middle exterior pairing along the already-injective map

\[
A\wedge-:\Lambda^aW\longrightarrow\Lambda^{3a+2}W.
\]

Nondegeneracy of the ambient middle pairing and injectivity of this map do not imply nondegeneracy of its restriction. Its natural Hermitian version has different signs on different symplectic primitive components. The positivity in (6) proves the specified highest-weight coefficient; it has not been promoted to a positive form on every multiplicity space.

For even $r\ge8$, the highest-weight proposition still leaves the other critical blocks unresolved. The two-variable irreducible detection in (8) does not settle the growing multiplicity spaces at larger $r$. Neither result establishes the full odd Laughlin jet quotient or universal RC.
