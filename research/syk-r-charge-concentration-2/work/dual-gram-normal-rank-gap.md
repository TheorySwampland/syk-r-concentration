# Dual Gram normal rank gap

Date: 2026-10-25. Author: Lacia research team. Status: an actual normal-rank estimate and global dual-rank gap, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank computation was used.

The [minimum dual-rank locus](minimum-dual-rank-locus.md) identifies the minimum-rank source stratum with an isotropic Grassmannian. Its coefficient-slice argument can be strengthened from nonvanishing to a uniform rank estimate on every nonzero normal direction. A formal slice then converts that estimate into a gap in the possible actual dual ranks.

## Statement

Let $q=2p+5\ge31$ be odd and put

$$
k=2p=q-5,\qquad m=k+10=q+5.
\tag{1}
$$

Let $U$ be symplectic of dimension $3k+10$, with symplectic form $L$. As in the preceding notes, use

$$
\mathcal A=\Lambda^kU/\mathbb CL^p,
\qquad
\mathcal C=\Lambda^{k+4}U,
\qquad
\mathcal P=P_U^{k+6},
\tag{2}
$$

$$
L^{p-1}T_a(\delta)=\Pi_{L^{p-1}\mathcal P}(a\delta),
\qquad
Q(z,z')=\int_U L^{p-1}zz',
\qquad
D_a=T_a^*QT_a.
\tag{3}
$$

Choose an isotropic $k$-plane $E$ and set $a_0=\operatorname{vol}_E$. Write $K=\ker D_{a_0}$ and define the normal first variation

$$
\mathscr B_b(\delta,\delta')
=Q(T_{a_0}\delta,T_b\delta')
+Q(T_b\delta,T_{a_0}\delta'),
\qquad \delta,\delta'\in K.
\tag{4}
$$

The tangent theorem makes (4) a well-defined injective linear map from the normal space

$$
\mathcal N=
\frac{\Lambda^kU}
{T_{a_0}\widehat{\operatorname{IG}}(k,U)+\mathbb CL^p}
\longrightarrow\operatorname{Sym}^2K^*.
\tag{5}
$$

**Normal-rank theorem.** Every nonzero $\bar b\in\mathcal N$ satisfies

$$
\boxed{\operatorname{rank}\mathscr B_b\ge G_q,
\qquad G_q=4\binom{q+3}{3}.}
\tag{6}
$$

**Global gap theorem.** Put $r_0=\binom{q+5}{4}$. For every nonzero actual source $a\in\mathcal A$,

$$
\boxed{
\operatorname{rank}D_a=r_0
\quad\text{or}\quad
\operatorname{rank}D_a\ge r_0+G_q.
}
\tag{7}
$$

The first alternative occurs exactly on $\operatorname{IG}(q-5,U)$. Thus the actual rank strata with ranks $r_0+1,\ldots,r_0+G_q-1$ are empty. This does not classify the strata at or above the second threshold.

The equality of the underlying rank loci throughout this interval is set-theoretic. For a rank bound $R>r_0$, the $(R+1)$-minors vanish to order at least $R-r_0+1$ along the minimum orbit, so their scheme can retain a nonreduced thickening and has no first-order equations there. The smooth, reduced scheme statement in the minimum-locus note concerns the bound $R=r_0$ alone.

## Actual cross block

Choose a Darboux splitting

$$
U=E\oplus F\oplus V,
\qquad
E=\langle e_1,\ldots,e_k\rangle,
\qquad
F=\langle f_1,\ldots,f_k\rangle,
\qquad
\dim V=m.
\tag{8}
$$

The form $D_{a_0}$ is supported and nondegenerate on $f_1\cdots f_k\Lambda^4V$. Its complementary coefficient weight spaces constitute $K$.

Suppose that a source variation is a weight vector for the pairwise $E,F$ torus and that its nonzero $F$-free part is

$$
e_{S^c}\beta,
\qquad
|S|=s\ge2,
\qquad
\beta\in\Lambda^sV.
\tag{9}
$$

When $s=k$, assume $\beta\notin\mathbb CL_V^p$. Components containing an $f_i$ are allowed in the source variation; the test below kills them literally.

For each subset $D\subset S$ with

$$
1\le d=|D|\le4,\qquad I=S\setminus D\ne\varnothing,
\tag{10}
$$

use the coefficient spaces

$$
\mathcal U_I=f_{I^c}\Lambda^{s-d+4}V,
\qquad
\mathcal V_D=f_1\cdots f_k\,e_D\Lambda^{4-d}V.
\tag{11}
$$

Both lie in $K$. Every vector in $\mathcal V_D$ contains an $e_i$, so $T_{a_0}(\mathcal V_D)=0$. Its product with the source variation kills every source term containing an $f_i$.

The pairwise torus weights show that the cross block between $\mathcal U_I$ and $\mathcal V_{D'}$ is zero unless $D'=S\setminus I$. Consequently the cross matrix on the direct sums of the spaces in (11) is block diagonal in $D$.

Let $J$ be the compact symplectic antilinear structure. For $u\in\Lambda^{4-d}V$, the same actual product identity as in the tangent proof gives, up to a nonzero real sign,

$$
T_b(f_1\cdots f_k\,e_Du)
=J\,T_{a_0}\bigl(f_{I^c}J(\beta u)\bigr).
\tag{12}
$$

The pairing $Q(z,Jz)$ is definite after one common sign normalization. Therefore the cross-block rank is exactly the rank of projected multiplication

$$
\Lambda^{4-d}V
\longrightarrow\mathcal P,
\qquad
u\longmapsto T_{a_0}\bigl(f_{I^c}\beta u\bigr),
\tag{13}
$$

where conjugating the argument by $J$ does not change its rank.

The missing-$F$ coefficient-slice calculation in the minimum-locus note says that this projection retains precisely the $V$-Lefschetz components of power at most $p-1$. In particular, it is injective on the full target exterior degree whenever

$$
s+4-d\le k-1.
\tag{14}
$$

In that range, (13) has rank at least

$$
\binom{m-s}{4-d}.
\tag{15}
$$

For clarity, (15) is the usual elementary wedge-rank bound and applies to every nonzero $\beta$. Choose a nonzero coefficient of $\beta$ on an $s$-element basis set. Projecting the products of $\beta$ with exterior monomials on the complementary set onto the component containing that entire $s$-element set gives a nonzero scalar times the identity. This supplies $\binom{m-s}{4-d}$ independent images.

The block of $\mathscr B_b$ on $\bigoplus_D\mathcal V_D$ is zero, since $T_{a_0}$ vanishes there. A symmetric block matrix of the form

$$
\begin{pmatrix} A&M\\M^{\mathsf T}&0\end{pmatrix}
$$

has rank at least $2\operatorname{rank}M$: choose an invertible maximal minor of $M$ and the corresponding square block. Thus all the ranks in (15) can be added and then doubled, regardless of the block on the $\mathcal U_I$ side.

## Summing the slice

If $2\le s\le k-4$, condition (14) holds for every choice in (10). Consequently

$$
\operatorname{rank}\mathscr B_b
\ge2R(s),
\qquad
R(s)=\sum_{d=1}^{\min(4,s-1)}
\binom sd\binom{m-s}{4-d}.
\tag{16}
$$

This sum satisfies

$$
R(s)\ge R(2)=2\binom{m-2}{3}.
\tag{17}
$$

For $s=3,4$, comparison with $R(2)$ follows directly by the binomial addition identity. For $s\ge5$, Vandermonde's identity gives $R(s)=\binom m4-\binom{m-s}4$, which increases with $s$; its value at $s=5$ exceeds the preceding $s=4$ value. Therefore (16) gives the desired lower bound $4\binom{m-2}{3}$ throughout this range.

For the four remaining values of $s$, retain only the coefficient degrees on which the projection is known to be injective. This gives the following lower bounds for one half of the normal rank:

$$
\begin{array}{c|l}
s & \tfrac12\operatorname{rank}\mathscr B_b\text{ is at least}\\
\hline
k-3 & \binom{k-3}{4}+13\binom{k-3}{3}+78\binom{k-3}{2}\\
k-2 & \binom{k-2}{4}+12\binom{k-2}{3}\\
k-1 & \binom{k-1}{4}\\
k & \binom{k}{4}.
\end{array}
\tag{18}
$$

The first three rows use respectively $d\ge2$, $d\ge3$, and $d=4$. In the final row take $d=4$. The coefficient projection in degree $k$ has kernel exactly $\mathbb CL_V^p$, so every one of the $\binom k4$ blocks has rank one by the assumption after (9).

Every entry in the right column of (18) is at least $\binom{k-1}{4}$. For the first row use

$$
\binom{k-1}{4}
=\binom{k-3}{4}+2\binom{k-3}{3}+\binom{k-3}{2};
$$

the second and fourth comparisons are immediate. Thus all nonzero weight variations of the form (9) satisfy

$$
\operatorname{rank}\mathscr B_b
\ge
\min\left\{4\binom{k+8}{3},\ 2\binom{k-1}{4}\right\}.
\tag{19}
$$

For $k\ge26$, the second quantity is larger than the first. One fully uniform scalar verification is to put $u=k-26\ge0$ and expand

$$
\begin{aligned}
24\left[\binom{k-1}{4}-2\binom{k+8}{3}\right]
={}&u^4+86u^3+2519u^2\\
&+25666u+16368>0.
\end{aligned}
\tag{20}
$$

This proves (6) for every variation detected by the $F$-free normal projection.

## The ordinary Grassmannian normal

There is one remaining type in the degeneration argument below: the normal of the isotropic Grassmannian inside the ordinary Grassmannian tangent. It is the irreducible Levi module

$$
\det E\otimes\Lambda^2E^*.
\tag{21}
$$

Its highest-weight representative can be taken as

$$
b=(e_1f_1+e_2f_2)e_3\cdots e_k.
\tag{22}
$$

For this source variation, the actual normal matrix has exact rank

$$
\boxed{\operatorname{rank}\mathscr B_b=2\binom m5.}
\tag{23}
$$

Indeed, pairwise weights leave only the cross pairing of

$$
f_1f_3\cdots f_k\Lambda^5V
\quad\text{and}\quad
f_2f_3\cdots f_k\Lambda^5V
\tag{24}
$$

inside $K$. The variants containing an additional $e_if_i$ pair are killed by both actual multiplication maps. On (24), the same $J$-identity used to exclude the alternating tangent direction gives a nonzero scalar times the nondegenerate pairing induced from the injective missing-one-$F$ slice. Each space has dimension $\binom m5$, and its diagonal block is zero by weight. This proves (23).

Since

$$
\frac{\binom m5}{\binom{m-2}{3}}=\frac{m(m-1)}{20},
$$

the rank in (23) is larger than $G_q$ in the stated range. By Levi orbit degeneration, the same lower bound applies to every nonzero vector of (21).

## Degeneration of an arbitrary normal

Let $P$ be the parabolic stabilizing the line $\mathbb Ca_0$. The normal map (4) is $P$-equivariant up to the common nonzero character by which $P$ acts on $a_0$. Its matrix rank is therefore invariant under $P$.

The $F$-free normal projection is a well-defined Levi-equivariant map

$$
\varpi:\mathcal N\longrightarrow
\frac{\Lambda^k(E\oplus V)}
{\Lambda^kE+(\Lambda^{k-1}E\otimes V)+\mathbb CL_V^p}.
\tag{25}
$$

Suppose a nonempty projective locus of nonzero normals had rank below $G_q$. It is closed and $P$-invariant. The elementary weight-and-raising orbit-closure argument supplies a Borel-fixed projective point $[\bar b]$ in that locus. Choose a torus-weight lift $b$ to $\Lambda^kU$.

If $\varpi(\bar b)\ne0$, its $E,F$ torus weight forces its $F$-free part to have precisely the form (9). The estimates (16)–(20) contradict the supposed rank bound.

If $\varpi(\bar b)=0$, the unipotent radical of $P$ fixes the vector $\bar b$: it fixes its projective line and has no nontrivial character on that line. The Levi group preserves the kernel of (25). Consequently every $P$-translate of $\bar b$ also has zero $F$-free normal projection.

The parabolic graph-substitution lemma in the minimum-locus proof now applies to its lift. That lemma states exactly that a source whose every $P$-translate has $F$-free part in

$$
\Lambda^kE+(\Lambda^{k-1}E\otimes V)+\mathbb CL_V^p
$$

must lie in the ordinary Grassmannian tangent plus $\mathbb CL^p$. Therefore $\bar b$ belongs to the module (21). Equation (23), or its Levi degeneration, again contradicts the assumed rank bound.

Both alternatives are impossible. This proves the normal-rank theorem without requiring a classification of the highest-weight vectors of the full normal quotient.

## Higher contact and global gap

Consider any algebraic or formal curve of sources through $[a_0]$ whose generic point is outside the isotropic Grassmannian. A local formal slice to the smooth symplectic orbit, together with scalar normalization, puts it in the form

$$
a(t)=a_0+t^d b+O(t^{d+1}),
\qquad d\ge1,
\qquad \bar b\ne0\text{ in }\mathcal N.
\tag{26}
$$

One can construct this slice successively: eliminate each tangent coefficient by a symplectic infinitesimal action and scalar rescaling until the first nonzero normal coefficient appears. A curve not contained in the smooth closed orbit has such a finite first normal order. These transformations preserve every actual dual rank.

Split the coefficient space into a nondegenerate rank-$r_0$ block of $D_{a_0}$ and its kernel $K$. Over the formal Laurent-series field, eliminate the first block by its Schur complement. The remaining block has expansion

$$
S(t)=t^d\mathscr B_b+O(t^{d+1}).
\tag{27}
$$

The off-diagonal correction starts at order $2d$ and cannot alter the displayed leading term. Every nonzero minor of $\mathscr B_b$ gives a nonzero minor of $S(t)$ with the corresponding leading power of $t$. Hence

$$
\operatorname{rank}_{\mathbb C((t))}D_{a(t)}
\ge r_0+\operatorname{rank}\mathscr B_b
\ge r_0+G_q.
\tag{28}
$$

This is a local gap for curves of any contact order, rather than only for curves with a transverse first derivative.

To obtain the global assertion, take any integer $R<r_0+G_q$. Every highest-weight source other than $a_0$ has rank greater than $2r_0$, by the exact formula and the bound

$$
\operatorname{rank}D_{a_t}
>\frac34\binom{k+14}{6}>2\binom{k+10}{4}
\qquad(t<p)
\tag{29}
$$

from the highest-weight rank note. Moreover

$$
\frac{G_q}{r_0}
=\frac{16(k+6)}{(k+10)(k+9)}<1.
\tag{30}
$$

The closed projective locus $\{\operatorname{rank}D_a\le R\}$ is symplectic-group invariant. As in the minimum-locus proof, every nonempty irreducible component contains a highest-weight point. Equations (29)–(30) force that point to be $[a_0]$. If a component extended beyond the isotropic Grassmannian, a curve through $[a_0]$ with generic point outside it would contradict (28). Thus this entire rank locus is the isotropic Grassmannian whenever $r_0\le R<r_0+G_q$; it is empty below $r_0$.

This proves (7).

## Scope

The estimate uses the actual projected exterior tensor at every step. Its large normal block is assembled from many independent coefficient weight slices, while the parabolic argument handles normal directions whose individual $F$-free projection vanishes. An arbitrary matrix model or a generic-matrix transversality assumption is not involved.

The gap is polynomial in $q$. It rules out a genuine interval of source dual ranks beyond the minimum stratum, but the remaining source-factor argument can require rank-stratum information at exponentially larger ranks. No full source-factor exclusion or RC theorem is inferred here.
