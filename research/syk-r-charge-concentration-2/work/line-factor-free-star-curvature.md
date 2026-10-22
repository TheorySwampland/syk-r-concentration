# A line-factor-free middle kernel constrains star curvature

Date: 2026-10-22.

Status: exact local deductions and an exact limitation of the local argument. The global reconstruction step remains open. No improved coefficient-action bound or new RC parameter is claimed.

Continuation: [the line-star radical argument](star-curvature-radical.md) subsequently closes the global step at the full target for every even \(r\ge10\), and gives an effective smaller action threshold for every even \(r\ge4\). It uses a quantitative bound on the span of line-star classes and the curvature triple identity; the stronger spanning statement proposed below is unnecessary and is false in general.

## Setting

This note addresses the first range excluded by the literal injection in [the unified star argument](unified-star-route.md). Put

\[
r\ge4\text{ even},\qquad q=3r-1,\qquad
u=7r+1=q+2s,\qquad s=2r+1.
\]

Let \(U\) have dimension \(u\), and let \(\beta\in\Lambda^qU\) be general. Write

\[
Z=\ker(\beta:\Lambda^sU\longrightarrow\Lambda^{q+s}U).
\]

For a subspace \(K\subset\Lambda^rU\) of codimension \(c\) and a linear map \(F:K\to\Lambda^{r+1}U\), consider

\[
G(\eta,\theta)=\eta F(\theta)-\theta F(\eta)\in Z.
\tag{1}
\]

The desired star contradiction assumes

\[
c<R:=\binom{4r+1}{r}.
\tag{2}
\]

The question is whether the structure of \(Z\) can replace the unknown small-kernel estimate in the final section of the unified argument.

## Source

The accepted smaller seed has more force here than generic injection on one line quotient. Section 6 of the pinned upstream [uniform line-quotient gap note](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/uniform-line-quotient-gap-from-coupled-blocks.md) states that, for \(1\le k\le q-2\), a nonempty open of degree-\(q\) coefficients on dimension \(q+2k+2\) is injective through degree \(k\) on **every** line quotient. Its proof uses the accepted actual multiplication-rank-stratum estimate; this note takes that upstream input with its recorded authority and does not independently establish that estimate.

The only combinatorial theorem used below is the ordinary Erdős–Ko–Rado bound: an intersecting family of \(p\)-subsets of an \(M\)-element set, with \(M\ge2p\), has size at most \(\binom{M-1}{p-1}\). A primary source for the short cyclic-order proof is G. O. H. Katona, [A simple proof of the Erdős–Chao Ko–Rado theorem](https://www.sciencedirect.com/science/article/pii/0095895672900548), *Journal of Combinatorial Theory, Series B* **13** (1972), 183–184.

## No middle cycle has a linear factor

Apply the all-line seed with \(k=2r\). Its hypotheses hold because \(2r\le3r-3=q-2\), and its ambient dimension is exactly

\[
q+2k+2=(3r-1)+4r+2=7r+1=u.
\]

Consequently a nonempty full coefficient open, chosen independently of \(K,F\), satisfies

\[
Z\cap x\Lambda^{s-1}U=0
\qquad\text{for every }0\ne x\in U.
\tag{3}
\]

Indeed, write a cycle divisible by \(x\) as \(z=xh\), with \(h\in\Lambda^{s-1}(U/\mathbb Cx)\). The equation \(\beta z=0\) says that \((\beta\bmod x)h=0\), and the degree-\(2r\) line-quotient injection gives \(h=0\).

This property does not bound \(\dim Z\). It instead excludes the entire union of linear-factor loci from \(\mathbb PZ\).

For comparison, on the maximal-rank coefficient open the middle kernel also satisfies

\[
ZZ=0.
\tag{4}
\]

To see this, extend two vectors \(z,z'\in Z\) locally as sections of the kernel bundle and differentiate \(\beta z=0\) in an arbitrary coefficient direction \(\delta\in\Lambda^qU\). This gives \(\beta\dot z=-\delta z\). Multiplying by \(z'\) yields \(\delta zz'=0\), since \(\beta z'=0\). The equality \(q+2s=u\) and the perfect exterior pairing imply \(zz'=0\). Property (3), rather than (4), drives the following argument.

## Curvature vanishes on each line star

For a line \(\mathbb Cx\), put

\[
K_x=K\cap x\Lambda^{r-1}U.
\]

If \(\eta,\theta\in K_x\), their curvature in (1) is divisible by \(x\), so (3) forces

\[
G(K_x,K_x)=0.
\tag{5}
\]

Identify \(K_x=xL_x\), where \(L_x\subset\Lambda^{r-1}(U/\mathbb Cx)\) has codimension at most \(c\). Set

\[
H_x(a)=F(xa)\bmod x
\in\Lambda^{r+1}(U/\mathbb Cx).
\]

Cancelling the factor \(x\) in (5) gives

\[
aH_x(b)=bH_x(a),\qquad a,b\in L_x.
\tag{6}
\]

Both \(a\) and \(b\) have odd degree \(r-1\). Thus (6) has the opposite sign from multiplication by a fixed even form. This sign has a useful consequence independent of \(\beta\).

## Odd-source rigidity

Let \(p\) be odd, let \(V\) have dimension \(v\), and let \(L\subset\Lambda^pV\) have codimension \(d\). Suppose

\[
H:L\longrightarrow\Lambda^{p+2}V,
\qquad aH(b)=bH(a).
\]

If \(v-p-2\ge2p\) and

\[
d<\binom{v-p-3}{p},
\tag{7}
\]

then \(H=0\).

First, the displayed compatibility and oddness of \(p\) give

\[
abH(c)=acH(b)=-caH(b)=-cbH(a)
=bcH(a)=baH(c)=-abH(c).
\]

Thus \(abH(c)=0\) for all \(a,b,c\in L\). If \(H\ne0\), choose \(y=H(c)\ne0\), of degree \(p+2\), so

\[
yL^2=0.
\tag{8}
\]

Simultaneously degenerate the pair \((L,[y])\) by a diagonal one-parameter subgroup whose subset weights are distinct. The Grassmannian limit \(L_0\) is a coordinate monomial subspace of the same dimension, and the projective limit \([y_0]\) is a single nonzero degree-\((p+2)\) monomial. Equation (8) is a closed incidence condition, so \(y_0L_0^2=0\). This degeneration uses only (8); no injection or line-quotient property is asserted for a degenerated coefficient.

Let \(J\) be the support of \(y_0\), and put \(M=v-p-2\). Among the \(p\)-subsets of the complement of \(J\), at least \(\binom Mp-d\) occur as monomials in \(L_0\). These present subsets are pairwise intersecting, since two disjoint ones would have a nonzero product with \(y_0\). Erdős–Ko–Rado gives

\[
\binom Mp-d\le\binom{M-1}{p-1},
\qquad d\ge\binom{M-1}p,
\]

contradicting (7).

In the curvature setting, \(v=7r\) and \(p=r-1\), so the sufficient condition becomes

\[
c<\binom{6r-2}{r-1}.
\tag{9}
\]

For every even \(r\ge6\), (2) implies (9). One elementary uniform comparison is

\[
\frac{\binom{6r-2}{r-1}}{\binom{4r+1}r}
\ge\frac{r}{3r+2}
\left(\frac{6r-2}{4r+1}\right)^{r-1}>1.
\]

The right side increases for \(r\ge6\), and at \(r=6\) it is \(\frac3{10}(\frac{34}{25})^5>1\). Therefore the actual division map satisfies

\[
F(K\cap x\Lambda^{r-1}U)
\subset x\Lambda^rU
\qquad\text{for every line }\mathbb Cx,
\quad r\ge6\text{ even}.
\tag{10}
\]

This conclusion has no small-\(\dim Z\) premise.

## A genuine limitation at the first value

The isolated odd-source lemma cannot be strengthened to the full target codimension at \(r=4\). More generally, choose a decomposable nonzero \(y\in\Lambda^{p+2}V\) and a degree-\(p\) monomial \(a\) disjoint from its support. Let

\[
L=\operatorname{ann}(y)^p\oplus\mathbb Ca,
\qquad H(a)=y,
\qquad H|_{\operatorname{ann}(y)^p}=0.
\]

Then \(H\ne0\), while \(bH(c)=cH(b)\) for every \(b,c\in L\): both sides equal the product of their \(a\)-coefficients times \(ay\). Its codimension is exactly

\[
\operatorname{codim}L=\binom{v-p-2}p-1.
\tag{11}
\]

At the first even value \(r=4\), this is \(\binom{23}3-1=1770\), strictly below the target \(\binom{17}4=2380\). This is a symbolic exterior-algebra construction, not a finite multiplication-rank certificate. It disproves the needed stronger local lemma, but is not a counterexample to a global \(F\), to a generic \(\beta\), or to the desired coefficient-action bound. Consistency across all lines could still eliminate it.

## The unresolved global step

If \(K=\Lambda^rU\), (5) already implies \(G=0\). Here is an elementary proof that also explains the missing restricted-domain issue. For any alternating bilinear map \(B\) on \(\Lambda^rU\) vanishing on every line star, overlapping coordinate monomial pairs have zero image. For two disjoint monomials, polarizing the common-line identity with \(x=i+j\) gives

\[
B(ia,jb)=-B(ja,ib).
\]

Swapping the \(r\) paired factors successively changes the sign by \((-1)^r=1\) and exchanges the two monomials. Alternation changes the sign by \(-1\), so the image is zero.

For a proper \(K\), the intermediate polarized forms need not lie in \(K\). Neither (5) nor (10) has yet been shown to force \(G=0\) under (2). A precise sufficient statement is

\[
\operatorname{span}_{x\ne0}
\Lambda^2(K\cap x\Lambda^{r-1}U)=\Lambda^2K.
\tag{12}
\]

It would remove the curvature directly for even \(r\), including \(r=4\). A weaker theorem tailored to curvature maps of the form (1) could also suffice. Alternatively, proving that every map satisfying (10) is multiplication by one vector would finish the \(r\ge6\) case. None of these restricted-domain statements is established here.

A direct degeneration of \(K\) does not automatically prove them: intersections \(K\cap x\Lambda^{r-1}U\) can jump in dimension, and newly appearing vectors in a special fiber need not be limits of vectors in the original intersections. Thus the local constraint on the whole special-fiber intersection cannot be assumed without a separate extension argument.

Finally, square-zero alone is insufficient even on the full domain: for \(F(\eta)=\lambda(\eta)\phi\), with fixed odd \(\phi\in\Lambda^{r+1}U\), all curvature values lie in \(\phi\Lambda^rU\), whose pairwise products vanish. Suitable choices give nonzero curvature. This example does not satisfy the generic coefficient constraints; it only isolates why the extra line-quotient information matters.

## A conditional global extension

There is a clean global bridge under an additional hypothesis on \(K\), not established for the actual division domain. Write \(K=\ker P\) for a surjection

\[
P:\Lambda^rU\longrightarrow\mathbb C^c,
\]

and suppose that

\[
P|_{x\Lambda^{r-1}U}\text{ is surjective for every }x\ne0.
\tag{13}
\]

Then every \(F\) satisfying (10) is multiplication by one vector.

Extend \(F\) arbitrarily to \(F_0:\Lambda^rU\to\Lambda^{r+1}U\), and consider the polynomial matrices

\[
A(x)(a)=P(xa),\qquad B(x)(a)=xF_0(xa).
\]

Their degrees in \(x\) are one and two. Star preservation gives \(\ker A(x)\subset\ker B(x)\). Under (13), factorization through the everywhere-surjective bundle map

\[
A:\mathcal O(-1)\otimes\Lambda^{r-1}U
\longrightarrow\mathcal O\otimes\mathbb C^c
\]

on \(\mathbb P(U)\) produces a global factor

\[
B(x)=D(x)A(x),
\qquad
D:\mathcal O\otimes\mathbb C^c
\longrightarrow\mathcal O(1)\otimes\Lambda^{r+2}U.
\]

Thus \(D(x)\) is linear in \(x\). Since \(xB(x)=0\) and \(A(x)\) is surjective, \(xD(x)=0\). Exactness of the elementary Koszul complex gives fixed \(b_j\in\Lambda^{r+1}U\) such that its columns are \(D_j(x)=xb_j\). Therefore

\[
F_1(\eta)=F_0(\eta)-\sum_jP_j(\eta)b_j
\]

still restricts to \(F\) on \(K\), and satisfies \(xF_1(xa)=0\) on the full domain. A full-domain map preserving each line star is multiplication by a vector: on coordinate monomials, preservation of every factor gives \(F_1(e_I)=e_Iw_I\); applying preservation to \((e_i+e_j)e_A\) identifies every coefficient outside the supports along the connected graph of \(r\)-subsets differing in one coordinate. The resulting coefficients give one \(w\in U\).

Condition (13) is genuinely additional. If \(K^\perp=\Lambda^rS\) for an \((r+1)\)-dimensional subspace \(S\subset U^*\), then \(c=r+1\), but contraction by any \(x\) on \(\Lambda^rS\) has a nonzero kernel. Thus (13) fails even at very small codimension. A general reconstruction theorem must accommodate this rank variation, or use extra structure of the actual division domain.
