# A gauge-invariant sign cycle in the actual web matrix

Date: 2026-10-28. Status: the uniform matrix block and sign obstruction below are proved. They rule out a nonnegative path-matrix realization in the literal cup-web source and monomial target coordinates, even after parameter-dependent row and column rescaling. They do not decide the projected-power determinant or RC.

The unit [entry](../ENTRY.md) was read in full. The Markdown style skill is applied. No finite parameter enumeration, numerical rank calculation, or independent review of unchanged input is used.

## Actual matrix

Let

$$
N=3p-1,qquad
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),
\qquad L=\sum_i z_i,qquad f=\sum_i f_i,
$$

where $f_i$ is squarefree deletion. Put $P_p=\ker(f|(T_N)_p)$ and let $\pi_p$ be coefficient-orthogonal primitive projection. For real site weights $w_1<\cdots<w_N$, define

$$
W_w=\sum_iw_iz_i,qquad h=\pi_p(W_w^p),
\qquad M_h:P_p\longrightarrow(T_N)_{2p}.
$$

For a cup matching $\mathcal M$ with $p$ pairs, oriented from the smaller to the larger site, write

$$
g_{\mathcal M}=\prod_{(i,j)\in\mathcal M}(z_i-z_j).
$$

Every such polynomial is primitive. The noncrossing matchings whose unmatched sites are not underneath a cup give the usual two-row cup-web model. In particular the two matchings used below belong to this model. The source basis is not replaced by a matrix with independently variable entries.

Index the monomial target rows by $(p-1)$-subsets $S$ through the complementary monomials $z_{[N]\setminus S}$. The actual entry is

$$
M_{S,\mathcal M}
=[z_{[N]\setminus S}]\,h g_{\mathcal M}
=\left\langle h,g_{\mathcal M}(f)z_{[N]\setminus S}\right\rangle.
\tag{1}
$$

For every squarefree homogeneous polynomial $v$ of degree $p$,

$$
\langle W_w^p,v\rangle=p!v(w).
\tag{2}
$$

Equations (1)--(2), with primitive projection retained, will determine the entire block.

## Two cups and their common residual

Assume $p\ge3$. Arrange the sites in the following order:

* A set $D_0$ of $p-2$ unmatched sites.
* Three consecutive sites $a<b<c$.
* $p-1$ disjoint adjacent pairs, all to the right of $c$.

The total number is $(p-2)+3+2(p-1)=3p-1$. Let $\mathcal M_0$ be the set of common adjacent pairs and put

$$
g_0=\prod_{(i,j)\in\mathcal M_0}(z_i-z_j),
\qquad
G=\prod_{(i,j)\in\mathcal M_0}(w_j-w_i)>0.
$$

Take the two source webs and rows

$$
g_1=g_0(z_a-z_b),\qquad
g_2=g_0(z_b-z_c),
$$

$$
S_1=D_0\cup\{c\},\qquad
S_2=D_0\cup\{a\}.
\tag{3}
$$

Both webs are noncrossing and have no unmatched site under a cup. Write

$$
\alpha=w_a,\qquad\beta=w_b,\qquad\gamma=w_c,
\qquad
\mu=\frac{\sum_{d\in D_0}w_d+\alpha+\beta+\gamma}{p+1}.
\tag{4}
$$

**Theorem.** The displayed rows and columns of the actual multiplier are exactly

$$
\boxed{
\begin{pmatrix}
M_{S_1,1}&M_{S_1,2}\\
M_{S_2,1}&M_{S_2,2}
\end{pmatrix}
=p!G
\begin{pmatrix}
\beta-\alpha&\alpha-\mu\\
\mu-\gamma&\gamma-\beta
\end{pmatrix}.}
\tag{5}
$$

**Proof.** Each common cup deletion gives

$$
(f_i-f_j)(z_iz_j)=-(z_i-z_j).
$$

Thus the four vectors inside the primitive pairing in (1) are, respectively,

$$
(-1)^pg_1,quad
(-1)^{p-1}g_0z_a,quad
(-1)^pg_0z_c,quad
(-1)^pg_2.
\tag{6}
$$

The first and last vectors are already primitive. For the other two, let $R=D_0\cup\{a,b,c\}$, of size $p+1$. The common cup factors are singlets: each is killed by both deletion and multiplication by the sum of its pair variables. The subspace $g_0T_R$ therefore reduces the global raising and lowering operators, and primitive projection on this subspace is primitive projection on $T_R$. In degree one this gives

$$
\pi_p(g_0z_d)=g_0\left(z_d-\frac{L_R}{p+1}\right),
\qquad d\in R.
\tag{7}
$$

One can also verify (7) directly: its deletion is zero, and the difference from $g_0z_d$ lies in $L(T_N)_{p-1}$, the orthogonal complement of $P_p$. Indeed $Lg_0=L_Rg_0$ because every common pair-sum kills its cup factor.

Now $g_0(w)=(-1)^{p-1}G$. Substituting (6)--(7) in (1), moving the orthogonal projector from $h$ to the second factor, and applying (2) yields (5). $\square$

## No diagonal nonnegative gauge

Suppose $\mu<\alpha$. Since $\alpha<\beta<\gamma$, the four signs in (5) are

$$
\begin{pmatrix}+&+\\-&+\end{pmatrix}.
\tag{8}
$$

In particular all four entries are nonzero and

$$
\boxed{
\frac{M_{S_1,1}M_{S_2,2}}
{M_{S_1,2}M_{S_2,1}}<0.}
\tag{9}
$$

The ratio (9) is invariant under arbitrary nonzero rescalings of individual rows and columns. It is also an invariant obstruction after any row and column permutations: the same four entries remain a four-cycle, with the ratio either unchanged or inverted. If all entries of the rescaled matrix were real and nonnegative, these four nonzero entries would be positive and the ratio would be positive. This contradicts (9).

The open condition $\mu<\alpha$ is realized uniformly for every $p\ge3$. Give the sites in $D_0$ the distinct weights

$$
\{-4,-5,\ldots,-(p+1)\},
$$

assigned in increasing order, and take $\alpha=0$, $\beta=1$, $\gamma=2$. Give the remaining sites any distinct increasing weights larger than $2$. Then

$$
(p+1)\mu
=3-4(p-2)-\frac{(p-2)(p-3)}2<0.
\tag{10}
$$

This is a symbolic family valid for every $p\ge3$, not a rank probe at finitely many parameters. The inequality persists on a nonempty open part of the ordered real chamber.

It follows that the literal web/monomial matrix cannot, throughout the ordered chamber, be a nonnegative path matrix after diagonal gauge. More strongly, at every configuration satisfying (10), no such gauge exists even if its scalars are allowed to depend on that configuration. A model assigning every entry a nonnegative planar-network path sum or a nonnegative sum of Temperley--Lieb immanants in these coordinates is therefore impossible.

The exact ordinary minor is also informative:

$$
\frac{\det M_{\{S_1,S_2\},\{1,2\}}}{(p!G)^2}
=(\mu-\beta)(\mu-(\alpha+\gamma-\beta)).
\tag{11}
$$

For example, keep $D_0=\{-1,-2,\ldots,-(p-2)\}$, take $\alpha=0$, $\beta=1$, and $\gamma=p^2$, and put all common pair weights above $p^2$. Then $1<\mu<p^2-1$, so (11) is negative. This additional minor statement uses the displayed row and column order; the gauge-invariant four-cycle (9), not an ordering-dependent minor sign alone, proves the stronger obstruction above.

## Exact literature boundary

[Rhoades--Skandera, *Temperley--Lieb immanants*, Theorem 3.1](https://mathweb.ucsd.edu/~bprhoades/tlfns.ps.pdf) proves nonnegativity of their immanants on totally nonnegative matrices, with a positive wiring-diagram expansion for a planar path matrix. The required input is the actual path matrix and its immanant identity. Positivity of selected cup overlaps is not that input. Equations (5)--(10) show that the literal matrix here does not admit an entrywise nonnegative path interpretation after diagonal changes of basis.

[Heard--Kujawa, *Positivity and Web Bases for Specht Modules of Hecke Algebras*, Theorems 5.1.1, 5.1.3, and 5.2.1](https://arxiv.org/html/2207.00654v2#S5) concerns the transition between standard and web bases of two-row Specht modules. That positive transition is a different matrix from multiplication by the parameter-dependent projected power. It does not impose a sign on (5), and it does not supply a target-basis transformation making the actual multiplier totally nonnegative.

The existing [balanced Frobenius analysis](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-balanced-frobenius.md) excludes definite first-power primitive forms by a trace argument. The present obstruction is different: it concerns four literal web/monomial entries and survives arbitrary row and column gauge, without identifying the map with a symmetric bilinear form.

## Remaining full determinant

The obstruction permits a non-diagonal reorganization of the source or target, a signed network with a proved cancellation law, or a positive formula for the full determinant that does not make its entries nonnegative. None is constructed here. It also permits nonvanishing of the whole matrix despite negative or vanishing selected minors.

In particular no conclusion is drawn about the unknown scalar $c_p$ in the inherited identity $\det M_h=c_p\Delta(w)^\kappa$. The full determinant and the generic RC proposition remain unresolved.
