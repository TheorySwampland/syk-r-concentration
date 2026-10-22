# Base-gap codimension and the missing annihilator degree

Date: 2026-10-22.

Status: a quantitative exclusion inside the base coefficient space and an exact reduction of the remaining conormal problem. The required codimension bound for the full degree-\(q\) bad locus is not proved. No finite coefficient instance, rank computation, or enumeration was performed.

## Target

Let \(q\ge5\) be odd, \(n=3q+1\), \(U=\mathbb C^n\), and \(E=\Lambda^qU\). The accepted generic lower gap through degree \(q\) makes

\[
\mathcal B_{n,q}
=\{\beta\in E:H_\beta^j\ne0\text{ for some }j\le q\}
\]

a proper closed locus. The stronger target is

\[
\operatorname{codim}_E\mathcal B_{n,q}>2n.
\tag{1}
\]

It would make every two-plane quotient of a generic coefficient on dimension \(n+2=3q+3\) have the lower gap through degree \(q\): for each fixed two-plane, coefficient restriction is surjective, and its Grassmannian has dimension \(2n\). The proper incidence argument therefore has precisely the threshold (1).

The accepted conormal-shadow growth theorem supplies codimension only one at this starting dimension. Its later growth does not strengthen the starting estimate.

## A large-codimension part can be removed

Define the bad all-line lower-gap locus

\[
\mathcal E_q
=\{\beta\in E:\text{some line }x
\text{ has }\ker(\beta\bmod x:\Lambda^{q-1}(U/x)
\to\Lambda^{2q-1}(U/x))\ne0\}.
\]

Then the accepted actual rank-stratum estimate gives the uniform bound

\[
\boxed{
\operatorname{codim}_E\mathcal E_q
\ge
\left\lceil
\frac{q+1}{4q+2}\binom{2q+1}{q}
\right\rceil+1-3q
>2n.
}
\tag{2}
\]

The precise input is Section 2 of the pinned [uniform line-quotient gap note](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/uniform-line-quotient-gap-from-coupled-blocks.md). That section proves, on quotient dimension \(3q\) and injection degree \(q-1\), bad-coefficient codimension at least

\[
\left\lceil(1-\theta)r_{\min}\right\rceil+1,
\qquad
\theta=\frac{3q+1}{4q+2},
\qquad
r_{\min}=\binom{2q+1}{q}.
\]

The source was read in full through the connected GitHub file-fetch tool using repository `chimingchang/syk-r-concentration`, the exact commit `f429890f86e15b07b2a4dec3ac01ee1cbb96920c`, and the repository path in the link. The response returned Git blob SHA `78a3c350715b24811b0d8a429463269c1879e0eb`. A [local copy of the fetched source](source/uniform-line-quotient-gap-f429890.md) is retained for reproducibility; its Git blob hash was verified to match that response exactly. This authenticated retrieval is the content provenance; a public raw URL need not resolve for this private repository. Relative links inside the unchanged copy refer to that original source tree.

For each fixed line the restriction from \(E\) is surjective. Varying the line costs \(\dim\mathbb P(U)=3q\), proving the first inequality in (2). Proper projection makes \(\mathcal E_q\) closed.

For the final strict inequality, \((q+1)/(4q+2)>1/4\), and

\[
\frac14\binom{2q+1}{q}>9q+1
\qquad(q\ge5).
\]

At \(q=5\), the left side is \(462/4>46\). Its ratio at consecutive integers is \(2(2q+3)/(q+2)>3\), whereas the ratio of \(9q+1\) at consecutive integers is less than two. This proves the comparison uniformly, rather than by checking parameter instances.

Thus every irreducible component of \(\mathcal B_{n,q}\) having codimension at most \(2n\) meets the open

\[
\mathcal O_{\mathrm{line}}=E\setminus\mathcal E_q.
\tag{3}
\]

On this open, \(\beta\) itself is injective through degree \(q-1\): a nonzero annihilator remains nonzero on some line quotient. Moreover,

\[
\operatorname{Ann}(\beta)^q\cap x\Lambda^{q-1}U=0
\quad\text{for every }x\ne0.
\tag{4}
\]

Indeed, a cycle \(xh\) would give the degree-\((q-1)\) cycle \(h\) on the quotient by \(x\). In particular, the incoming vector \(\beta\) and every extra degree-\(q\) cycle at a potentially obstructing component are line-factor-free. The estimate removes the whole lower-irregular part from the codimension target, not only a special family of factorized coefficients.

## Remaining target

For a smooth general point of a remaining bad component, write \(K=\operatorname{Ann}(\beta)^q\) and \(A=\operatorname{Ann}(\beta)^{q+1}\). The established tangent calculation gives \(\operatorname{codim}X\ge\dim(KA)\). Estimate (2) permits that calculation to assume (3) and (4) at the general point of any component that could violate (1).

No lower bound \(\dim(KA)>2n\) is proved here. Existing lower-degree scalar-star estimates control \(a\operatorname{Ann}(\beta)^{q+2}\), whereas the normal space needs \(aA\). The following conditional bridge identifies exactly one possible way to transfer such estimates.

## Conditional generator-space bridge

For \(a\in K\), top-wedge duality gives

\[
r_a:=\dim(aA)
=\operatorname{rank}\left[
\Lambda^qU\xrightarrow{\ a\ }
\Lambda^{2q}U/\beta\Lambda^qU
\right].
\tag{5}
\]

Indeed, the annihilator of \(A\) inside \(\Lambda^{2q}U\) is \(\beta\Lambda^qU\), and pairing this quotient map with \(A\) gives multiplication by \(a\) on \(A\). The corresponding action with source degree \(q-1\) instead has rank

\[
R_a:=\dim\bigl(a\operatorname{Ann}(\beta)^{q+2}\bigr).
\tag{6}
\]

Define the missing-generator space

\[
\mathcal G_\beta
=\frac{\operatorname{Ann}(\beta)^{q+2}}
{U\operatorname{Ann}(\beta)^{q+1}},
\qquad g_\beta=\dim\mathcal G_\beta.
\tag{7}
\]

Choose representatives of a basis of (7). Their products with \(a\), together with \(U(aA)\), span \(a\operatorname{Ann}(\beta)^{q+2}\). The former contribute at most \(g_\beta\) dimensions and the latter at most \(nr_a\). Therefore

\[
\boxed{
R_a\le nr_a+g_\beta,
\qquad
r_a\ge\left\lceil\frac{R_a-g_\beta}{n}\right\rceil.
}
\tag{8}
\]

In particular, an actual lower action bound \(R_a\ge R\), combined with

\[
R>2n^2+g_\beta,
\tag{9}
\]

would prove \(r_a>2n\) and exclude the component via the conormal inequality. This implication is conditional: no sufficiently strong bound for \(g_\beta\) is proved here.

There are useful exact interpretations of (7). With all incoming boundaries retained,

\[
\mathcal G_\beta
\cong\frac{H_\beta^{q+2}}{U H_\beta^{q+1}}.
\tag{10}
\]

Indeed, the incoming space \(\beta\Lambda^2U\) is already generated by \(U(\beta U)\), and \(\beta U\subset A\). Adding \(U^2K\) to the denominator of (7) would change nothing, because \(U^2K\subset UA\).

Put \(Q=\Lambda U/(\beta)\). The Frobenius pairing of the exterior algebra identifies the dual of \(Q_d\), up to the determinant line, with \(\operatorname{Ann}(\beta)^{n-d}\). Dualizing the simultaneous multiplication maps by all vectors of \(U\) therefore identifies

\[
\boxed{
\mathcal G_\beta^*
\cong\operatorname{soc}(Q)_{2q-1},
}
\tag{11}
\]

again up to the fixed determinant line. Here the socle is the subspace killed by every vector of \(U\). Equivalently, (7) is the internal degree-\((2q+2)\) minimal second-syzygy space \(\operatorname{Tor}^{\Lambda U}_2(Q,\mathbb C)_{2q+2}\): an annihilator of degree \(q+2\) is a relation on the degree-\(q\) generator \(\beta\).

The all-line lower gap in (3) does not itself supply the missing generation theorem. A socle representative \(z\in Q_{2q-1}\) has equations \(xz=\beta P_x\) with primitives \(P_x\) of degree \(q\). Compatibility between two such equations lies in \(\operatorname{Ann}(\beta)^{q+1}\), beyond the established quotient injection degree. Thus a direct primitive argument encounters the same higher-degree obstruction.

The unconditional conclusion is the large-codimension exclusion (2). Equations (7)–(11) supply a concrete conditional bridge for the remaining regular components; they do not prove the full base-gap codimension target or a new RC case.
