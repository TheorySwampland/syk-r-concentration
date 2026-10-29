# An actual auxiliary pencil in the rank-two compound source

Date: 2026-10-28. Status: the universal auxiliary-span floor, the necessary joint-response conditions, and the Grassmann-line exclusion outside the Pfaffian surface below are proved. Independent review pending. The complete coefficient-rank-two source is not classified.

The unit [entry](../ENTRY.md) was reread in full. This continues the frozen [rank-one theorem](eta-compound-coefficient-stratum.md), using the same actual net and body. The remaining common-Pfaffian-vector branch is assigned to the geometry lead; it is not silently removed here.

## Actual source and response

Put $q=2h+1\ge9$, $\dim U=q$, and $Z=E_{2h+2}\otimes\mathbb C^2$. Retain the fixed ternary body action $S=\mathbb C[x_1,x_2,x_3]\to\Lambda Z$, whose generators are the actual two-forms $B_+,B_0,B_-$. Let

$$
\Omega(x)=\sum_{i=1}^3x_i\Omega_i
$$

be one actual ternary alternating net on the common established generic open. Its Pfaffian map $\mathsf P:\mathbb P^2\to\mathbb P(U)$ is an embedding, spans $U$, and separates every length-three coefficient scheme by [the higher-separation theorem](spin-net-higher-separation.md).

Consider a coefficient-rank-two raw source

$$
a=A_0\otimes\alpha_0+A_1\otimes\alpha_1,\qquad
K=\operatorname{span}\{A_0,A_1\}\subset\Lambda^2U,\qquad
\mathcal S=\operatorname{span}\{\alpha_0,\alpha_1\}\subset\Lambda^{2h}Z,
\tag{1}
$$

where both displayed pairs are independent, and

$$
(\Lambda^2\Omega)a=0.
\tag{2}
$$

The [adjacent primitive theorem](spin-compound-adjacent-primitive.md) places the complete raw kernel inside the actual summed body ideal. Therefore

$$
\mathcal S\subset
\mathcal L\,\Lambda^{2h-2}Z,\qquad
\mathcal L=\operatorname{span}(B_+,B_0,B_-).
\tag{3}
$$

This is a sum of three images, not divisibility by one body form.

For $A\in K$, write $M_A(x)=\Lambda^2\Omega(x)A$ and let $W_A\subset S_2$ be its scalar coordinate span. Define the literal coefficient maps

$$
C_A:S_2^*\longrightarrow\Lambda^2U^*,\qquad
C_K:K\otimes S_2^*\longrightarrow\Lambda^2U^*,
\tag{4}
$$

and put $w(A)=\operatorname{rank}C_A=\dim W_A$ and $c(K)=\operatorname{rank}C_K$. No compound coefficient is varied independently of the three original matrices.

## Every auxiliary bivector has four responses

On the same generic open,

$$
\boxed{w(A)\ge4\qquad\text{for every }A\ne0.}
\tag{5}
$$

The rank-one note already proves $w(A)\ge3$ for every $A$ and excludes a base-point-free span of three. Thus a hypothetical $w(A)=3$ has $A=u\wedge v$ decomposable. Its base scheme is scheme-theoretically
$\Gamma_A=\mathsf P^{-1}(\mathbb P(\operatorname{span}\{u,v\}))$ and is finite.

The same note reduces this case to zero scalar pairing $\Omega(x)(u,v)=0$. The coefficient output three-space is either a Plücker conic, a common-vector space, or $\Lambda^2H$ for a three-plane $H\subset U^*$.

In the conic case,

$$
W_A=\operatorname{Sym}^2\operatorname{span}\{\ell_1,\ell_2\}
$$

for independent linear forms. Its base is the square of the maximal ideal of their intersection point, a scheme of length three. This contradicts the length-three separation of $\mathsf P$, since that scheme maps into the auxiliary line.

The common-vector case is already excluded by the Pfaffian embedding in the rank-one note. In the remaining case, $M_A$ is the list of maximal minors of a $3\times2$ matrix of linear forms, with no common factor. Its ideal has the exact resolution

$$
0\longrightarrow S(-3)^2
\longrightarrow S(-2)^3
\longrightarrow I_{\Gamma_A}\longrightarrow0.
\tag{6}
$$

One can see exactness directly: over the fraction field the two columns generate the syzygies of their minors; at every height-one prime some minor is a unit, so these rational coefficients have no height-one pole and are polynomials. The Hilbert numerator $1-3t^2+2t^3$ gives a projective base scheme of length three. Again its image lies in the auxiliary line, contradicting separation. This proves (5), including all nonreduced cases.

The conclusion is stronger than the absence of rank-one raw cycles: it is a statement about every actual auxiliary bivector before choosing its body coefficient.

## Necessary joint-response condition

The quadratic body multiplication on the coefficient plane is

$$
m_{\mathcal S}:S_2\otimes\mathcal S\longrightarrow\Lambda^{2h+4}Z.
$$

The tensor $a$ identifies $K^*$ with $\mathcal S$. Using its dual to identify $\mathcal S^*$ with $K$, set

$$
D_a=\operatorname{im}m_{\mathcal S}^*
\subset K\otimes S_2^*.
$$

Then (2) is exactly

$$
\boxed{D_a\subset\ker C_K.}
\tag{7}
$$

For every nonzero $\alpha\in\mathcal S$, the [rank-at-most-two body theorem](spin-body-rank-two-exclusion.md) and (3) give

$$
\operatorname{rank}m_\alpha\ge3,\qquad
m_\alpha:S_2\longrightarrow\Lambda^{2h+4}Z.
\tag{8}
$$

Indeed rank at most two would place $\alpha$ entirely in the bare bottom type, which has zero intersection with the summed ideal in (3). Consequently every nonzero pencil contraction of $D_a$ has dimension at least three. In particular

$$
\boxed{\dim D_a\ge3,\qquad c(K)\le9.}
\tag{9}
$$

These are necessary conditions; the kernel of $C_K$ must contain the actual body-response subspace, not an arbitrary three-plane.

There is a useful stronger form. For every choice of basis $A,B$ of $K$, write the source as $A\otimes\alpha+B\otimes\beta$. Its two individual responses are opposite matrices,

$$
T_A(\alpha)=C_A m_\alpha^*
=-C_Bm_\beta^*=-T_B(\beta).
$$

Their common rank is at least

$$
\max\{\operatorname{rank}m_\alpha+w(A)-6,\
       \operatorname{rank}m_\beta+w(B)-6\}
\ge\max\{w(A),w(B)\}-3.
$$

Both their auxiliary and body image spaces therefore intersect in at least this dimension. Since
$\operatorname{im}C_K=\operatorname{im}C_A+\operatorname{im}C_B$, it follows that

$$
\boxed{
c(K)\le3+\min_{0\ne A\in K}w(A).}
\tag{10}
$$

For example, a pencil containing a four-response bivector must have $c(K)\le7$; one containing a five-response bivector must have $c(K)\le8$. If $c(K)=9$, every member has six responses, $\dim D_a=3$, and every nonzero member of the body coefficient plane has quadratic image of dimension exactly three. These restrictions hold for every source-dependent change of pencil basis.

## A Grassmann-line pencil outside the Pfaffian surface

Suppose every member of the auxiliary pencil is decomposable. Then its two supporting planes meet in a line, and

$$
K=u\wedge\operatorname{span}\{v,w\},
\qquad u,v,w\text{ independent}.
\tag{11}
$$

The following whole-family exclusion holds:

$$
\boxed{
[u]\notin\mathsf P(\mathbb P^2)
\quad\Longrightarrow\quad
\text{no nonzero raw source supported on }K.}
\tag{12}
$$

To prove it, put

$$
F=\Omega u,\qquad
V=\Omega v\,\alpha_0+\Omega w\,\alpha_1.
$$

The source equation becomes

$$
F\wedge V=0,\qquad
V\in U^*\otimes\Lambda^{2h+2}Z.
\tag{13}
$$

Because $[u]$ is outside the Pfaffian image, the three vectors $\Omega_i u$ are independent. Otherwise $\Omega(x)u=0$ at a coefficient point, which would give $[u]=[P(x)]$. Set $H_F=\operatorname{span}\{\Omega_i u\}$.

Project (13) to $H_F\wedge(U^*/H_F)$. Independence of the three vectors says that every component of the projected $V$ is killed by all three body forms. Every body channel present in source degree $2h$ has its sole socle at degree at least $2h+4$. The projected $V$ has degree $2h+2$, so levelness forces it to vanish. Thus

$$
V\in H_F\otimes\Lambda^{2h+2}Z.
\tag{14}
$$

## The nonzero second-label channel

Use the actual Sp(E) channel label $(2^a,1^b)$ and its multiplicity module $M_{a,b}$. The compound and the operations above preserve these channels.

After identifying $H_F$ with the body three-space, the remaining equation (13) is the degree-one cochain equation in the three-generator Koszul complex. Its incoming coefficient has physical degree $2h$; its present coefficient has degree $2h+2$. Thus this cochain homology equals

$$
\operatorname{Tor}_2^S(M_{a,b},\mathbb C)_{2h+6}.
$$

The exact [body resolution](spin-body-tor.md) places that Tor module only in physical degree

$$
d_2=2(h+1)+b+4=2h+b+6.
$$

Therefore the cochain is exact whenever $b>0$. There is $\beta$ of body degree $2h$ in the same channel with $V=F\beta$, and hence

$$
\Omega(v\alpha_0+w\alpha_1-u\beta)=0.
\tag{15}
$$

The established critical first-factor kernel is the single Pfaffian line $\mathbb CP$ on the same generic open, as retained in the [canonical-source note](spin-net-canonical-source.md). That line is Sp(E)-trivial. In a channel with $b>0$, equation (15) is therefore zero literally. Independence of $u,v,w$ gives $\alpha_0=\alpha_1=\beta=0$. All channels with $b>0$ are removed.

## The zero second-label channel forces compression

It remains to consider $b=0$. Write $s=h+1-a$. The source and one-step target multiplicities have relative S degrees $s-1$ and $s$, whereas their first relation is in degree $s+1$. They are consequently the free polynomial pieces

$$
(M_{a,0})_{2h}=S_{s-1},\qquad
(M_{a,0})_{2h+2}=S_s
\tag{16}
$$

up to their fixed one-dimensional determinant twists.

Project a nonzero Sp(E) coefficient onto a scalar functional. The resulting polynomial pair $f_0,f_1\in S_{s-1}$ must be independent: otherwise it would give a nonzero rank-one raw source after embedding back along a fixed Sp(E) vector, contradicting the frozen rank-one theorem. Some scalar projection is nonzero, so such an independent pair exists.

Project (14) to $N=U^*/H_F$. Equation (16) gives the literal polynomial identity

$$
(\pi\Omega v)f_0+(\pi\Omega w)f_1=0
\quad\text{in }N\otimes S_s.
\tag{17}
$$

Two independent homogeneous polynomials of the same degree have at most one independent linear syzygy. Indeed, remove their common divisor and write $f_i=d g_i$ with coprime $g_i$. A linear relation is a polynomial multiple of $(g_1,-g_0)$. It is zero if $\deg g_i>1$, and has constant multiplier if $\deg g_i=1$.

Applying this to every coordinate of (17) shows that the coefficients of both $\pi\Omega v$ and $\pi\Omega w$ lie in one fixed line of $N$, or vanish. Hence

$$
\boxed{
\Omega_iR\subset H\quad(i=1,2,3),\qquad
R=\operatorname{span}\{u,v,w\},\quad
\dim R=3,\quad \dim H\le4.}
\tag{18}
$$

This is an actual compression of all three matrices.

## Generic exclusion of the three-to-four compression

Pad $H$ to dimension four and put $B=H^\perp$, so $\dim B=q-4$. Stratify the flag parameter by $t=\dim(R\cap B)$, with $0\le t\le3$. Its dimension is

$$
3(q-3)+4(q-4)-t(t+1)
=7q-25-t(t+1).
\tag{19}
$$

For a fixed flag, one alternating form satisfies $\Omega_iR\subset H$ exactly when it vanishes on $R\wedge B$. The independent linear-condition count is

$$
\dim(R\wedge B)
=3(q-4)-\frac{t(t+1)}2.
\tag{20}
$$

The kernel of $R\otimes B\to\Lambda^2U$ is $\operatorname{Sym}^2(R\cap B)$, which proves (20). Three forms impose three times this number. Subtracting (19), the bad-net codimension on that stratum is at least

$$
2q-11-\frac{t(t+1)}2
\ge2q-17.
\tag{21}
$$

This is positive for every odd $q\ge9$. The full compression incidence is projective over the net space, so its complement is a nonempty actual open. Intersecting it with the preceding nonempty opens excludes (18), completing the proof of (12).

No generic independent compound matrix or independently positioned response subspace was used.

## Precise remaining Grassmann-line branch

The only all-decomposable auxiliary pencils not removed by (12) have

$$
K=P(t)\wedge V_2,\qquad
t\in\mathbb P^2,\qquad
V_2\subset U/\mathbb CP(t),\quad \dim V_2=2.
\tag{22}
$$

Their auxiliary parameter space has dimension at most

$$
2+\dim\operatorname{Gr}(2,q-1)=2q-4.
\tag{23}
$$

This is only an auxiliary-pencil bound. It does not bound the body fibers or the image in the Grassmannian of exterior coefficient planes.

For (22), $F=\Omega P(t)$ spans a two-dimensional body-form plane, namely the linear forms vanishing at $t$. The three-generator Koszul argument above no longer applies. The exact residual equation remains

$$
F\wedge
\bigl(\Omega v\,\alpha_0+\Omega w\,\alpha_1\bigr)=0
$$

in physical body degree $2h+4$, with every body channel and the actual summed ideal (3) retained. The geometry lead treats this branch separately.

## A genuine body obstruction to a stronger shortcut

The absence of rank-two quadratic body images does not extend to rank three, even within the summed ideal. This explicit family was supplied by the body branch.

In the scalar multiplicity module apolar to $Q^s$, with $Q=xz-y^2$ and $s\ge2$, take $\alpha=z^{s-1}$ in source degree $s-1$. Its inverse derivative is a nonzero multiple of

$$
x^{s-1}Q.
$$

Its exact quadratic annihilator is

$$
\operatorname{Ann}(\alpha)_2
=\operatorname{span}\{z^2,\ yz,\ 2xz+s y^2\}.
\tag{24}
$$

The three independent second derivatives of $x^{s-1}Q$ give quadratic image rank exactly three. On the chart $x=1$, the annihilator ideal gives $z=-s y^2/2$ and $y^3=0$, so its projective base is a curvilinear length-three scheme. The source lies in the positive-degree body ideal.

Thus no uniform length-three analogue of the two-point body-annihilator theorem is available. Equation (24) is a body example only; it does not construct an actual rank-two raw compound source.

The remaining complete task is to control actual auxiliary pencils not wholly contained in the decomposable locus, together with the body fibers over (22), subject to (7)–(10). The necessary joint-response conditions alone do not give that classification.

No finite physical instance, numerical rank certificate, independent re-review, RESULT edit, or commit was used.
