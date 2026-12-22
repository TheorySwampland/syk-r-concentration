# The joint quadratic contraction kernel and its moment action

Date: 2026-10-28. Status: the joint-kernel classification, actual second-normal vanishing, and primitive lifting identities below are proved; independent review pending.

For every interior middle or highest primitive pair, the tensors jointly killed by the three quadratic contractions form an explicit sum of two tensor families. This includes arbitrary non-factor tensors. Their dimensions are given by the inherited confined-walk formula for every parameter, and this entire subspace lies in the actual second-normal kernel. It need not exhaust that kernel: cancellations between different primitive pairs or string coordinates may give additional classes.

The module carries four natural next-moment contractions. Their images, overlaps, and several uniform ranks can be determined without assigning them unproved coefficients in the third collision normal. A primitive lifting identity retains the same weight vector in all moments and supplies canonical source repairs.

No finite model instance, enumeration of $(q,N)$, or numerical exterior rank is used. The full collision square and RC remain unresolved.

## Primitive pair and contraction

Use the actual three-cluster base and augmented map from [mixed collision](mixed-collision.md). The C and D blocks have sizes q and $2q$. Fix

$$
i+j=q,\qquad A=q-2i\ge2,\qquad B=2q-2j=2i.
\tag{1}
$$

Let

$$
U=P_i(T_C),\qquad V=P_j(T_D),\qquad
F_C=f_v,\quad F_D=f_w,
$$

with centered actual directions v and w. Set

$$
K_{C,r}=\ker(F_C^r|_U),\qquad
K_{D,r}=\ker(F_D^r|_V),\qquad r=1,2.
\tag{2}
$$

Negative target degrees mean zero, so a power larger than the source degree has the whole source as its kernel. Write $k_{C,r}=\dim K_{C,r}$ and similarly for D.

The joint quadratic contraction kernel is

$$
\mathcal J_{i,j}
=\ker(F_C^2\otimes1)\cap\ker(F_C\otimes F_D)
\cap\ker(1\otimes F_D^2)
\subset U\otimes V.
\tag{3}
$$

The middle old-kernel embedding is $x\mapsto(Lx,q^2x/4)$. When $i\ge1$, the highest embedding is $x\mapsto(K_1(A,B)x,0)$, with $K_1=Y-(B/A)X$. For $i=0$, $B=0$ and the highest relative lift is absent.

## Exact tensor-sum classification

For every pair of directions, without genericity assumptions,

$$
\boxed{
\mathcal J_{i,j}
=(K_{C,1}\otimes K_{D,2})
+(K_{C,2}\otimes K_{D,1}),}
\tag{4}
$$

and the intersection of its two summands is exactly $K_{C,1}\otimes K_{D,1}$. Consequently

$$
\boxed{
\dim\mathcal J_{i,j}
=k_{C,1}k_{D,2}+k_{C,2}k_{D,1}-k_{C,1}k_{D,1}.}
\tag{5}
$$

The proof does not assume a decomposable tensor. The first and third conditions in (3) place x in $K_{C,2}\otimes K_{D,2}$. The restrictions of $F_C$ and $F_D$ to these spaces have kernels $K_{C,1}$ and $K_{D,1}$ and ranks $k_{C,2}-k_{C,1}$ and $k_{D,2}-k_{D,1}$. Their induced quotient maps are injective, so their tensor product is injective. Its kernel before taking those quotients is precisely the sum (4).

Equivalently there is the exact sequence

$$
0\longrightarrow K_{C,1}\otimes K_{D,1}
\xrightarrow{a\mapsto(a,-a)}
(K_{C,1}\otimes K_{D,2})\oplus(K_{C,2}\otimes K_{D,1})
\xrightarrow{(a,b)\mapsto a+b}\mathcal J_{i,j}\longrightarrow0.
\tag{6}
$$

## Actual second-normal vanishing

Each copy of $\mathcal J_{i,j}$ in the middle or highest source lies in the actual second-normal kernel, with all first source corrections retained.

Here is the support argument. The inherited base calculation has no old cokernel at total pair index q. At total index $q-1$, its only old-cokernel pair has C index $s=\lfloor q/2\rfloor$ and D index $q-1-s$. Starting from the interior pair $(i,q-i)$ in (1), its two-cluster index distance to that pair is

$$
|s-i|+|q-1-s-(q-i)|=2(s-i)+1\ge3.
\tag{7}
$$

Each first derivative in a cluster changes its primitive index by at most one. An equivariant inverse or source splitting for the old image preserves both indices. In particular the first normal vanishes on these interior source copies. Neither the direct second coefficient nor its first-source correction can reach the exceptional old-cokernel pair in two steps. Target pairs of total index at most $q-3$ likewise require at least three net lowerings.

Thus the second normal from (1) can only survive at total index $q-2$. Both of its two steps must then be lowerings. The three possible cluster distributions are exactly

$$
F_C^2\otimes1,\qquad F_C\otimes F_D,\qquad1\otimes F_D^2.
\tag{8}
$$

The lowest-component multiplication identity from [collision-family.md](collision-family.md) identifies these literal contraction operators. For example, a repeated-site second weight moment lowers only one primitive index and cannot reach total index $q-2$ in this coefficient. A degree-preserving component of the first source lift has the same limitation after one additional derivative. It is therefore not being silently discarded: it has no contribution in any surviving second-normal target here.

All three operators (8) vanish on (3). This proves the claimed actual normal vanishing. Changing a first lift adds a first-normal image, already removed in the intrinsic second-normal target. The argument is therefore independent of that choice.

The result is a containment. In particular, it does not identify kernels created by cancellations between a C² column from one pair, a CD column from its neighbor, and a D² column from the next pair. The actual two-copy scalar matrices in [highest-mixed-second.md](highest-mixed-second.md) and the mixed quotients in the subsequent notes retain those distinct questions.

## Exact all-parameter dimension

Let $\mathsf b(N,r,\ell)$ count walks of length N from zero to $N-2r$, using steps $\pm1$ and staying in

$$
[0,N-2r+\ell-1].
$$

The inherited [generic weighted-lowering theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/weighted-lowering-generic.md) gives

$$
\dim\ker(f_u^\ell:P_r(T_N)\to P_{r-\ell}(T_N))
=\mathsf b(N,r,\ell)
\tag{9}
$$

for generic u. The formula extends to $\ell>r$ by the zero-target convention: the walk count is then the full primitive dimension. Its explicit finite reflection sum is

$$
\boxed{
\mathsf b(N,r,\ell)=\sum_{m\in\mathbb Z}
\left[\binom N{r+mD}-\binom N{r-1+mD}\right],
\qquad D=N-2r+\ell+1.}
\tag{10}
$$

Out-of-range binomial coefficients vanish. Hence, on one common nonempty direction open,

$$
k_{C,r}=\mathsf b(q,i,r),\qquad
k_{D,r}=\mathsf b(2q,q-i,r),\qquad r=1,2,
\tag{11}
$$

and (5) is an exact all-parameter formula. Only finitely many maps occur for fixed q, so their nonempty opens may be intersected while retaining the same v and w.

Across all interior source pairs the jointly killed subspace has exact generic dimension

$$
\boxed{
1+2\sum_{i=1}^{\lfloor(q-2)/2\rfloor}
\left(k_{C,1}k_{D,2}+k_{C,2}k_{D,1}-k_{C,1}k_{D,1}\right).}
\tag{12}
$$

The initial one is the middle-only pair $i=0,j=q$: there $k_{C,1}=k_{C,2}=1$, $k_{D,1}=0$, and $k_{D,2}=1$. The other pairs have two independent old source copies. Equation (12) counts this subspace, not the whole actual second-normal kernel.

There is a useful closed family at $i=1$, valid for every $q\ge4$. With Fibonacci numbers $\mathrm F_0=0$, $\mathrm F_1=1$,

$$
k_{C,1}=q-2,\quad k_{C,2}=q-1,\quad
k_{D,1}=2^{q-1},\quad k_{D,2}=\mathrm F_{2q}.
$$

The D first-power walk has ceiling two and independently chooses zero or two at its first $q-1$ even times. For the second power, the two-step transition matrix on heights zero and two is $\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$, whose qth power has off-diagonal entry $\mathrm F_{2q}$. Therefore

$$
\boxed{\dim\mathcal J_{1,q-1}=(q-2)\mathrm F_{2q}+2^{q-1}.}
\tag{13}
$$

This is a uniform family formula, not a list of tested instances.

## A primitive lift for the next moment

The following identity works on one Boolean block of arbitrary size N. On $P_r(T_N)$ put

$$
b=N-2r,\qquad F=f_u,\qquad M=f_{u^2},\qquad
H=\sum_a u_a(1-2z_af_a),
$$

$$
\boxed{\widehat H_r=H+\frac{2}{b+2}LF.}
\tag{14}
$$

The operator $\widehat H_r$ preserves primitives. Indeed $[f,H]=-2F$ and $fLF\eta=(b+2)F\eta$ for primitive $\eta$.

Using $[F,H]=-2M$ and $[F,L]=H$ gives the exact degree-dependent commutation formula

$$
\boxed{F\widehat H_r
=\frac{b+4}{b+2}\widehat H_{r-1}F-2M.}
\tag{15}
$$

Iteration telescopes to

$$
\boxed{
F^k\widehat H_r
=\frac{b+2k+2}{b+2}\widehat H_{r-k}F^k
-\frac{2k(b+k+1)}{b+2}MF^{k-1},
\qquad1\le k\le r.}
\tag{16}
$$

For example, the coefficient of $MF^{k-1}$ is twice the sum of the k telescoping factors $(b+2t+2)/(b+2)$ for $0\le t<k$.

If $K_k=\ker F^k|_{P_r}$, equation (16) proves

$$
\widehat H_rK_k\subseteq K_{k+1},
$$

and supplies the explicit primitive lift

$$
\boxed{
F^k\left(-\frac{b+2}{2k(b+k+1)}\widehat H_r\eta\right)
=MF^{k-1}\eta\qquad(\eta\in K_k).}
\tag{17}
$$

In particular $MK_1\subseteq FK_2$ always, and $MFK_2\subseteq F^2K_3$. This uses the actual relation between $u$ and $u^2$. It supplies an F-preimage of $M\eta$ for $\eta\in K_1$; it does not supply an $F^2$-preimage of $M\eta$. The latter remains a separate range condition.

## The intrinsic next-moment module

Now put $M_C=f_{v^2}$ and $M_D=f_{w^2}$. For this operator discussion, extend definition (3) to every admissible bigrade, without requiring its two degrees to sum to q. All deletion operators commute. Thus $F_C,F_D,M_C,M_D$ preserve this graded family, with the appropriate degree shifts. On $\mathcal J$ the ideal generated by $F_C,F_D$ has square zero, and its common kernel is the overlap $K_{C,1}\otimes K_{D,1}$.

Define, in their indicated lower degrees,

$$
E_C=F_CK_{C,2},\qquad A_C=M_CK_{C,1},
\qquad E_D=F_DK_{D,2},\qquad A_D=M_DK_{D,1}.
$$

The primitive lift (17) proves

$$
\boxed{A_C\subseteq E_C,\qquad A_D\subseteq E_D.}
\tag{18}
$$

Write $e_C=k_{C,2}-k_{C,1}$, $e_D=k_{D,2}-k_{D,1}$ and $a_C=\dim A_C$, $a_D=\dim A_D$. The four natural contractions of total weight degree three have the following exact images on $\mathcal J$.

| Parameter degree | Operator | Image | Family on which it can act |
| --- | --- | --- | --- |
| C³ | $M_CF_C$ | $(M_CE_C)\otimes K_{D,1}$ | $K_{C,2}\otimes K_{D,1}$ |
| C²D | $M_CF_D$ | $A_C\otimes E_D$ | $K_{C,1}\otimes K_{D,2}$ |
| CD² | $F_CM_D$ | $E_C\otimes A_D$ | $K_{C,2}\otimes K_{D,1}$ |
| D³ | $M_DF_D$ | $K_{C,1}\otimes(M_DE_D)$ | $K_{C,1}\otimes K_{D,2}$ |

The other family is killed in each row. These formulas are valid on arbitrary tensors by (4), not only on products.

Consequently the two mixed contractions have ranks $a_Ce_D$ and $e_Ca_D$. Their image intersection is exactly $A_C\otimes A_D$ by (18). Any scalar combination into the same target with both coefficients nonzero therefore has rank

$$
\boxed{a_Ce_D+e_Ca_D-a_Ca_D.}
\tag{19}
$$

If they occur in independent string coordinates, their paired map has rank $a_Ce_D+e_Ca_D$. An actual collision normal must establish which coordinates and coefficients survive its lower quotients; neither independence nor either scalar coefficient is inferred from the module alone.

The four contractions are intrinsic under centering. Replacing v by $v+c\mathbf1$ leaves $F_C$ unchanged on primitives and replaces $M_C$ by $M_C+2cF_C$. Every resulting correction to the four displayed contractions is one of the three quadratic products already zero on $\mathcal J$. The D translation is identical. Their scaling degrees are respectively C³, C²D, CD², and D³, as required for third-order symbols.

## Uniform moment rank in the available range

The [shared-moment theorem](moment-direction-rank.md) proves

$$
M:K_1(P_r(T_N))\twoheadrightarrow K_1(P_{r-1}(T_N))
\quad\text{for }N\ge4r-1,
\tag{20}
$$

with the separate degree-one case valid for $N\ge3$. Combining it with the inherited primary surjectivity $F:P_r\twoheadrightarrow P_{r-1}$ gives

$$
\boxed{
N\ge\max(3r-1,4r-5),\ r\ge2
\quad\Longrightarrow\quad
MF:K_2(P_r)\twoheadrightarrow K_1(P_{r-2}).}
\tag{21}
$$

Indeed primary surjectivity identifies $FK_2(P_r)$ with $K_1(P_{r-1})$, and (20), applied one degree lower, maps this onto $K_1(P_{r-2})$. All conditions hold on one common nonempty actual weight open. Its rank is $\mu_N(r-2)-\mu_N(r-3)$.

For the C²D contraction, when $q\ge4i-1$ and $i\ge1$, the same argument gives $A_C=E_C=K_1(P_{i-1}(T_q))$. Hence

$$
\boxed{
\operatorname{rank}(M_CF_D|_{\mathcal J_{i,j}})
=\bigl(\mu_q(i-1)-\mu_q(i-2)\bigr)
\bigl(k_{D,2}-k_{D,1}\bigr).}
\tag{22}
$$

At $i=1$ this becomes the exact uniform candidate rank

$$
\boxed{\mathrm F_{2q}-2^{q-1}>0\qquad(q\ge4).}
\tag{23}
$$

For a different whole family, take even $q=2s\ge4$, $i=s-1$, $j=s+1$. The D operator in (21) is onto, while $k_{C,1}=2^{s-1}$ by its ceiling-two walk count. Thus the pure-D next-moment contraction on $\mathcal J$ has exact rank

$$
\boxed{
2^{s-1}\bigl(\mu_{4s}(s-1)-\mu_{4s}(s-2)\bigr).}
\tag{24}
$$

Equations (22)–(24) are intrinsic operator ranks. They become actual collision gains only after the corresponding corrected third-normal coefficient and its quotient are proved nonzero.

## Nonvanishing of a pure third contraction

There is also a uniform nonvanishing construction beyond the surjectivity range. For every $r\ge2$ and $N\ge2r+2$, $MF$ is nonzero on $K_2(P_r(T_N))$ for generic distinct actual weights.

Use five sites and put

$$
A_0=z_1-z_2,\qquad
B_0=\frac{z_3-z_4}{u_3-u_4}-\frac{z_3-z_5}{u_3-u_5}.
$$

Then $fA_0=fB_0=FB_0=0$, $F^2(A_0B_0)=0$, and

$$
FM(A_0B_0)=(u_1-u_2)(u_4-u_5)\ne0.
\tag{25}
$$

On the remaining $N-5\ge2(r-2)+1$ sites choose a nonzero degree-$(r-2)$ vector $\psi$ jointly killed by f and F. Such a vector exists uniformly: the barycentric coefficient formula from [conformal kernel](conformal-kernel.md) is jointly annihilated in this range by Lagrange interpolation. Set $\xi=A_0B_0\psi$. It satisfies $f\xi=F^2\xi=0$. Only disjoint-support product rules are used here. In $FM\xi$, the component of degree zero on the first five sites is the nonzero right side of (25) times $\psi$; other terms have positive degree on those sites and cannot cancel it. Tensoring with a nonzero first-kernel vector on the other block places this nonvanishing in the appropriate family of (4).

This construction, developed together with the mixed-residual route, shows that the quadratic kernel conditions do not force every pure-C or pure-D third contraction to vanish. It is a fixed-factor construction valid for all stated parameters, not a finite-instance rank test.

At the opposite extreme, the middle-only pair $i=0,j=q$ has the single central D kernel line from [conformal kernel](conformal-kernel.md). On that line $F_DM_D$ vanishes, while $M_D^2$ is nonzero. Thus even the intrinsic next-moment behavior varies across the module, and a uniform argument must retain the degree and kernel-order structure.

## Continuation boundary

The exact jointly killed module (4), its all-parameter dimension (5), and its actual second-normal vanishing are complete. The primitive lift (16) standardizes repairs involving the same weight moments. The four intrinsic third contractions and their image relations identify which quotient coefficients would be sufficient next.

The detailed CD² field in [the mixed third residual](mixed-third-residual.md) treats one special family with all companion source repairs. Extending that calculation to the whole module must retain the pure-C and pure-D possibilities above, the overlap in (6), and any common string image in (19). The module does not by itself prove a complete third-normal rank, the critical determinant scalar, or RC.
