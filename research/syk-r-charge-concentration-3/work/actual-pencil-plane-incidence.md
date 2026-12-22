# Actual source-plane incidence for the line pencil

Date: 2026-10-28. Status: the generic size inequality, low-complexity critical-plane exclusions, and regular last-projection exclusion below are proved. They do not give an unrestricted bound on $\dim K_1$. Independent mathematical review remains pending.

The unit [entry](../ENTRY.md) was reread in full. The [actual joint-column test](joint-column-separation.md), pinned line reduction, and accepted base/carrier results are retained. No pointwise pencil rank is substituted for a polynomial-kernel calculation. No finite parameter enumeration or numerical rank is used.

## Exact plane evaluation

Put $p=2s\ge4$, $N=3p+2=6s+2$, $D=L^s$, and

$$
T=(\Lambda W/(D))_{2p},\qquad C:Z\hookrightarrow T,
\qquad\overline T=T/CZ.
$$

Retain

$$
P=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2},
\qquad
\mathcal A=E_p\oplus E_{p+1}^{\oplus2}\oplus E_{p+2},
$$

with actual action $F_\theta u=[\sum_g\theta_gu_g]$ in the same quotient. Write $n=\dim P$ and $t=\dim\overline T$.

For a source plane $H\subset P$, let

$$
E_H=\operatorname{im}[\mathcal A\to\operatorname{Hom}(H,\overline T)],
\quad e(H)=\dim E_H,
$$

$$
Z_H=\{z\in\overline T:z\otimes H^*\subset E_H\},
\quad c(H)=\dim Z_H.
\tag{1}
$$

For an ordered independent pair $(u_0,u_1)$ spanning H, the three actual equations

$$
Au_0=0,\qquad Au_1+Bu_0=0,\qquad Bu_1=0
\tag{2}
$$

have coefficient rank exactly

$$
\boxed{r(H)=2e(H)-c(H).}
\tag{3}
$$

Indeed the two independent coefficient layers map onto $E_H\oplus E_H$. The kernel of the three-row assembly consists exactly of the pairs $((0,z),(-z,0))$ with $z\in Z_H$. This retains the common-column correction; replacing (3) by $2e(H)$ would be incorrect.

## A generic bound from the actual rank strata

Let $\Sigma_{e,c}\subset\operatorname{Gr}(2,P)$ be a constructible constant-rank stratum and let $d_{e,c}=\dim\Sigma_{e,c}$. Ordered bases modulo common scalar form a three-dimensional fiber over the source Grassmannian. The coefficient incidence over this stratum therefore has dimension at most

$$
2\dim\mathcal A+d_{e,c}+3-(2e-c).
$$

On the inherited $K_0=0$ open, every nonzero linear kernel has independent coefficient vectors. Generic fiber dimension consequently gives

$$
\boxed{
\dim K_1\le
\max_{e,c}\max\{0,d_{e,c}+4-2e+c\}.}
\tag{4}
$$

In particular, a stratum is absent from generic kernel planes whenever

$$
\boxed{d_{e,c}+3<2e-c.}
\tag{5}
$$

All strata and ranks here are those of the actual fixed-base tensor. Formula (4) supplies the precise weaker requirement for a bound $\dim K_1\le p+3$: it suffices to prove $2e-c\ge d_{e,c}-p+1$ on every stratum. No such full collection of inequalities is claimed.

The plane map from $\mathbb P(K_1)$ into $\operatorname{Gr}(2,P)$ is injective. Two distinct kernel pairs with the same image plane would span a pencil of $2\times2$ coordinate matrices containing a nonzero singular matrix over $\mathbb C$. That would be a proportional nonzero source pair, hence a common constant kernel, contrary to $K_0=0$. The source image therefore has dimension $\dim K_1-1$; it is not an arbitrary independent collection of source planes.

Since $Z_H\otimes H^*\subset E_H$, one has $2c\le e$. Hence (3) is at least $\lceil3e/2\rceil$. Comparing with the dimension $2n-1$ of all ordered independent pairs modulo scalar proves the necessary generic profile

$$
\boxed{e(H)\le\left\lfloor\frac{4n-2}{3}\right\rfloor}
\tag{6}
$$

for every surviving kernel plane. High-evaluation planes outside this band are excluded without replacing the actual target.

Equivalently, write $a_H=2t-e(H)$ and $b_H=t-c(H)$, and let $\gamma_{e,c}$ be the codimension of the plane stratum in the full Grassmannian. With the actual dimension margin $M=3t-2n>0$, the bound in (4) becomes

$$
\dim K_1\le
\max_{e,c}\max\{0,2a_H-b_H-\gamma_{e,c}-M\}.
\tag{7}
$$

Here $\lceil a_H/2\rceil\le b_H\le\min(t,2a_H)$, as follows by taking the two projections of $E_H^\perp$. These inequalities retain the common-column loss but do not determine the actual stratum codimension.

## Critical decomposable anchors

Let $P_a=E_p/\mathbb CD$, and let $\mathcal G\subset\mathbb P(P_a)$ be the image of the decomposable p-form Grassmannian. Put

$$
H_p=\binom{2p+2}{p},\qquad g_p=p(2p+2).
$$

Use the accepted [uniform one-carrier base theorem](carrier-source-incidence.md#full-injection-after-one-decomposable-carrier) and [actual carrier quotient calculation](global-section-carrier-gauge.md). On one nonempty base open, every $u\in\mathcal G$ has exact residual coefficient-evaluation rank

$$
\boxed{r(u)=H_p-1.}
\tag{8}
$$

These are critical p-form sources and can serve as critical coefficient carriers. The separate odd-source normal-gap theorem is not transferred to a different source degree.

For any H containing such a point u, projection of $E_H$ to u has rank $H_p-1$, and the full-column subspace lies in that image. Therefore

$$
\boxed{r(H)=2e(H)-c(H)\ge H_p-1.}
\tag{9}
$$

Let $\mathcal S_2$ be the closure in $\operatorname{Gr}(2,P_a)$ of the planes spanned by two points of $\mathcal G$. It has dimension at most $2g_p$, and every plane in its closure still contains a point of the projective variety $\mathcal G$. Thus (9) holds on the full closed family, including tangent limits. Since

$$
H_p\ge\binom{2p+2}{3}\ge6p(p+1)
\quad(p\ge4),
$$

one has $H_p-1>2g_p+3$. Incidence proves

$$
\boxed{\text{Generic actual layers have no kernel plane in }\mathcal S_2.}
\tag{10}
$$

No uniform two-carrier base transversality was assumed. The uniform one-carrier theorem suffices because the plane family is small and retains a decomposable anchor.

More generally, choose m critical decomposable points and a source plane containing the first point inside their span. The closure of this anchored family has dimension at most
$mg_p+m-2$.
Its planes still have an anchor, so it is excluded whenever

$$
\boxed{H_p>m(g_p+1)+2.}
\tag{11}
$$

This gives a growing carrier-width exclusion. It does not assert that low evaluation rank implies small carrier width, or that an arbitrary plane in a higher secant span has a decomposable point.

For two actual decomposable generators u,v with support intersection of dimension c, the unprojected joint multiplication rank is explicitly

$$
2H_p-\binom{p+2+c}{p}.
$$

Each D quotient removes at most one output dimension, and the uniform one-carrier base open preserves both output coordinates. Thus the actual e is at least this expression minus two, while $c(H)\le H_p-1$. This sharper calculation is consistent with (10), but is not needed to pass to tangent limits.

## A regular last-slot projection

Split the full source as

$$
P=Q\oplus V,\qquad
Q=P_a\oplus E_{p-1}^{\oplus2},\qquad V=E_{p-2}.
$$

The actual last-slot evaluation is surjective for a nonempty open of $u\in V$. The witness $u=L^{s-1}$ multiplies the primitive part of its coefficient space isomorphically onto T, hence onto $\overline T$ after the fixed base quotient. Call this open $V^{\rm reg}$.

Consider every source plane whose projection to V is one-dimensional and represented by $u\in V^{\rm reg}$. It has a basis

$$
u_0=u+w,\qquad u_1=v,
\quad w\in Q,\quad0\ne v\in Q.
\tag{12}
$$

Let $r(v)$ be the actual Q-coefficient evaluation rank of v in $\overline T$. Independence of the last coefficient group gives the exact image

$$
\boxed{E_H=\overline T\oplus R_v,\qquad
e(H)=t+r(v),\quad c(H)=r(v),\quad r(H)=2t+r(v).}
\tag{13}
$$

The mixed term w has not been omitted: its first-column value can be absorbed by the independently surjective last coefficient, proving (13) for the full family (12).

## Actual Q-rank strata after the common base quotient

Write

$$
K_s=\binom{6s+2}{2s},\quad
o_s=\binom{6s+2}{2s-1},\quad
b=\dim T,\quad z=\dim Z,
$$

$$
\beta_0=(K_s-1)/b,\qquad
\beta_1=2o_s/b,\qquad\beta=\beta_0+\beta_1=\dim Q/b.
$$

The accepted [critical symmetric balancing](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/critical-even-detection.md) has source and coefficient Gram operators equal to the identity and target operator $\beta_0I$. The two odd channels have coefficient Gram norm at most $\alpha_1<1/4$ and total target operator $\beta_1I$, by the actual channel metrics used in [carrier-source-incidence.md](carrier-source-incidence.md). In particular

$$
\alpha_1+\beta_1<1,
\qquad
\beta_1=\frac{4(s+1)}{3(4s+3)}<\frac49.
$$

Keep the same target metric before projection by the actual $CZ$. The ordered source-stratum trace argument gives the following bound for any affine constant-rank Q stratum of residual rank r:

$$
\boxed{\dim Y_r\le(1+\beta_0)r+\beta z.}
\tag{14}
$$

For clarity, first fix the two odd-source components and let their residual coefficient rank be $r_1$. The projection of the full coefficient kernel to the critical coefficient space has codimension $r-r_1$. Its derivative pairs into the full evaluation image plus $CZ$, of dimension $r+z$. The critical fiber dimension is at most
$(r-r_1)+\beta_0(r+z)$.
The odd-source projection has dimension at most
$(\alpha_1+\beta_1)r_1+\beta_1z$.
Adding and using $\alpha_1+\beta_1<1$ proves (14). This applies the unchanged actual Gram operators to the same projected tensor; it does not rebalance the quotient or replace its image by a general subspace.

The corresponding projective rank stratum therefore has dimension at most
$(1+\beta_0)r+\beta z-1$.

## Uniform exclusion of the complete regular-projection family

For (12), choose the last projected line, the intersection line $[v]\in\mathbb P(Q)$, and the extension map from the last line to $Q/\mathbb Cv$. If the projective rank-r locus for v has dimension $d_r$, the plane family has dimension

$$
\dim V-1+d_r+\dim Q-1=n-2+d_r.
$$

Including the ordered-frame fiber and using (14), its parameter dimension is at most
$n+(1+\beta_0)r+\beta z$.
Subtracting from the exact coefficient codimension (13) leaves at least

$$
2t-n-\beta z-\beta_0r
\ge (2-\beta_0)t-n-\beta z.
\tag{15}
$$

The exact dimensions in [actual-pencil-size.md](actual-pencil-size.md) give

$$
\boxed{
(2-\beta_0)t-n-\beta z
=2+
\frac{16s^4+64s^3-250s^2-457s-180}
{2(s+1)(4s+3)^2(4s+5)}K_s.}
\tag{16}
$$

For $s\ge4$, its numerator is positive: at $s=4+u$ it becomes
$16u^4+320u^3+2054u^2+4711u+2184$.
Thus (15) is uniformly positive. The actual coefficient incidence proves

$$
\boxed{
s\ge4\ \Longrightarrow\
\text{generic actual layers have no kernel plane whose last-slot projection}
\text{ is a regular line}.}
\tag{17}
$$

This theorem holds for every fixed injective base C. No independent target matrices, decomposability of w or v, or common-derivation layers enter the proof.

## Remaining plane geometry

The companion [low-plane theorem](actual-pencil-low-plane.md) excludes mixed-slot planes spanned by a critical decomposable source and a decomposable source in another slot. Its nested formulas retain the compulsory intersection with $CZ$ in the lower-degree slots.

The unresolved families include planes with two-dimensional last-slot projection, planes contained in Q, and one-dimensional last-slot projections lying entirely in the last-slot evaluation defect locus. Within those families, (4)--(7) still require actual rank-stratum dimensions. The carrier exclusions and the odd-source normal gap do not classify them automatically.

No unrestricted upper bound on $\dim K_1$, small-kernel witness, global-section closure, or RC conclusion is asserted. No RESULT edit, commit, finite parameter enumeration, or numerical rank certificate was used.
