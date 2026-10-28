# Exact shared moment repair along every lowering string

Date: 2026-10-28. Status: the image theorem, string filtration, and intrinsic compatibility statements below are proved; independent review pending. The exact image theorem uses the published rational-normal-curve restriction result already used in [higher moment direction](higher-moment-direction.md).

Primitive square repair extends to every power and every level of the same moment hierarchy. The entire bottom-of-string filtration is determined by kernels of powers of the next moment. This gives an exact, finite description of every field-level preimage obstruction, while preserving the relation between all coefficients and one actual weight vector.

It does not identify the complete kernel of the coupled collision normal. The distinction is substantive: the coupled old-image maps have several string rows, and preserving a field image in one row need not preserve their simultaneous image. The precise additional compatibility needed by that recursion is stated at the end.

## Shared moment space

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
F_a=\sum_{i=1}^Nw_i^a f_i,
$$

where the weights are pairwise distinct and $f_i$ is Boolean deletion. Define

$$
K^{(h)}_d=\bigcap_{a=0}^{h-1}\ker(F_a:(T_N)_d\to(T_N)_{d-1}),
\qquad K^{(0)}_d=(T_N)_d.
\tag{1}
$$

Spaces in negative exterior degrees are zero. Thus $K^{(1)}_d=P_d$ and $K^{(2)}_d=P_d\cap\ker F_1$. Every moment commutes with every other moment and preserves these graded spaces, lowering exterior degree by one. All spaces and operators below retain this single actual w.

For an exponent zero use $\ker F_a^0=0$, the kernel of the identity. A power greater than a nonnegative exterior degree is zero and has the whole source as its kernel.

## Image theorem at every moment level

Fix $1\le h<N$, $d\ge0$, and $k\ge1$. Put

$$
\boxed{e_{h,k,d}
=\max\left\{0,\ 1+\left\lfloor
\frac{N-2d-(h+1)k}{h}\right\rfloor\right\}.}
\tag{2}
$$

Then, for every distinct weight configuration,

$$
\boxed{
F_h^kK^{(h)}_{d+k}\cap K^{(h+1)}_d
=\ker\left(F_{h+1}^{e_{h,k,d}}\big|_{K^{(h+1)}_d}\right).}
\tag{3}
$$

The intersection is necessary: the full image of $F_h^k$ need not be killed by $F_h$. Equation (3) is an exact image condition, not a generic maximal-rank assertion.

The primitive case has a particularly simple form. For $1\le k\le r\le N/2$,

$$
\boxed{
F_1^kP_r\cap K^{(2)}_{r-k}
=\ker\left(F_2^{N-2r+1}\big|_{K^{(2)}_{r-k}}\right).}
\tag{4}
$$

At a fixed primitive source degree r, the obstruction exponent in (4) is independent of k. The previously recorded square-repair theorem is $k=2$, $r=j+1$.

### Coordinate and restriction proof

Write $P_w(t)=\prod_i(t-w_i)$. On the common kernel of the first h directional derivatives, the linear coordinates

$$
u_b=\sum_i\frac{w_i^b}{P_w'(w_i)}z_i,
\qquad 0\le b\le N-h-1,
$$

give the actual rational-normal-curve inverse-system description from [higher moment direction](higher-moment-direction.md). Put $X=u_{N-h-1}$ and $Y=u_{N-h-2}$ when the latter exists. Lagrange interpolation gives

$$
F_h=\partial_X,\qquad
F_{h+1}=\partial_Y+\left(\sum_iw_i\right)\partial_X.
\tag{5}
$$

Consequently $F_{h+1}=\partial_Y$ on $K^{(h+1)}$.

An element of the left side of (3) is $F_h^k\zeta$ with

$$
\zeta\in K^{(h)}_{d+k}\cap\ker F_h^{k+1}.
$$

In these coordinates,

$$
\zeta=X^ka(y)+X^{k-1}a_{k-1}(y)+\cdots+a_0(y),
\qquad F_h^k\zeta=k!a(y).
\tag{6}
$$

The associated linear system in $\mathbb P^{N-h-1}$ has degree $d+k$, multiplicity $d+k-1$ at the N fixed finite curve points, and multiplicity d at infinity. Its curve multiplicity is

$$
\kappa=
\left\lceil\frac{N(d+k-1)+d-(N-h-1)(d+k)}{h}\right\rceil
=\left\lceil\frac{(h+2)d+(h+1)k-N}{h}\right\rceil.
\tag{7}
$$

The external input is the exact image of restriction to the exceptional divisor in [Laface–Postinghel–Santana Sánchez, Section 1.3, equations (1.7)–(1.8)](https://arxiv.org/html/2205.04184v1#S1.SS3). It identifies the leading coefficient in (6) with the projected curve system of degree d, finite multiplicities $d-1$, and tangent-point multiplicity $\kappa_+$. The paper states the equality of restriction images, not merely a necessary multiplicity bound.

When

$$
N\ge2d+(h+1)k,
\tag{8}
$$

one has $\kappa\le d$. The source divisor is effective: a degree-$(d+k)$ Hankel determinant exists because

$$
N-h-1\ge2(d+k)-2,
$$

the difference being $(h-1)(k-1)\ge0$ at the lower bound (8). It vanishes to order at least $d+k-1$ along the curve and hence satisfies the required infinity multiplicity d. Every prescribed multiplicity is at least $\kappa$, so the non-redundancy condition is also retained. These check the same source hypotheses as in the saved square case, now for arbitrary h and k.

The finite projected conditions say precisely $a\in K^{(h+1)}_d$. The tangent condition is

$$
\partial_Y^{d-\kappa+1}a=0,
\qquad
d-\kappa+1
=1+\left\lfloor\frac{N-2d-(h+1)k}{h}\right\rfloor.
\tag{9}
$$

When $\kappa\le0$, the exponent in (9) exceeds d, so the condition is empty. Equations (5)–(9) prove (3) in (8).

When (8) fails, $\kappa>d$. If a source section exists at all, the base-curve multiplicity bound forces its restriction at infinity to vanish to order greater than d. Its degree-d leading coefficient in (6) is therefore zero. If the source system is empty, the same conclusion is immediate. Thus the left side of (3) is zero, agreeing with $e_{h,k,d}=0$.

The low-dimensional coordinate edges are elementary. When $N-h\le2$, the quotient by the first h moment forms has at most two variables; the squares at the distinct curve points span all quadrics, so its positive components of degree at least two vanish. When $d=0,k=1$, ordinary Vandermonde independence gives $F_h:K^{(h)}_1\twoheadrightarrow\mathbb C$. For $d=0,k\ge2$, the previously proved shared-moment power theorem gives a nonzero top power exactly at and above $N=(h+1)k$; below it the adjacent-boundary vanishing persists by adjoining unused distinct sites. These edges agree with (2)–(3) and do not require a projective restriction in dimension zero or one.

## The complete bottom-of-string filtration

Consider $F=F_h$ on the finite graded space $K^{(h)}$. In degree d its bottom space is

$$
B_{0,d}=K^{(h+1)}_d.
$$

For $k\ge1$, set

$$
B_{k,d}=F_h^kK^{(h)}_{d+k}\cap K^{(h+1)}_d.
\tag{10}
$$

It is the space of bottoms of F strings of length at least $k+1$. The theorem gives the entire descending filtration:

$$
\boxed{B_{k,d}=\ker(F_{h+1}^{e_{h,k,d}}|B_{0,d})\qquad(k\ge1).}
\tag{11}
$$

Therefore the exact length-$(k+1)$ bottom quotient is

$$
\boxed{
B_{k,d}/B_{k+1,d}
=\ker F_{h+1}^{e_{h,k,d}}\big/\ker F_{h+1}^{e_{h,k+1,d}},}
\tag{12}
$$

with the separate length-one quotient

$$
\boxed{B_{0,d}/B_{1,d}\simeq
\operatorname{im}(F_{h+1}^{e_{h,1,d}}|B_{0,d}).}
\tag{13}
$$

Here an exponent zero is interpreted as above. Before truncation at zero, the exponents in (11) drop by one or two when k increases by one. The drop is two exactly when $N-2d-k$ is divisible by h. Thus the short-string data are correlated successive next-moment kernels, rather than independent generic subspaces.

For a fixed h and d the filtration is zero once

$$
k>\frac{N-2d}{h+1}.
\tag{14}
$$

This is an exact finite field-level stopping rule. It describes the end of possible primitive preimages; it does not assert that the actual collision kernel vanishes at that point.

## A finite recurrence for every moment rank

The image theorem also determines the complete graded Jordan structure at every moment level. Define

$$
H_h(r)=\dim K^{(h)}_r,\qquad
R_h(r,k)=\operatorname{rank}(F_h^k:K^{(h)}_r\to K^{(h)}_{r-k}),
\qquad R_h(r,0)=H_h(r).
$$

Put

$$
\epsilon_{h,r,\ell}
=\max\left\{0,1+\left\lfloor
\frac{N-2r-(h-1)\ell}{h}\right\rfloor\right\}.
\tag{14a}
$$

For $1\le k\le r$,

$$
\boxed{
R_h(r,k)
=\sum_{\ell=k}^{r}
\left[H_{h+1}(r-\ell)
-R_{h+1}(r-\ell,\epsilon_{h,r,\ell})\right],}
\tag{14b}
$$

and

$$
\boxed{H_h(r)=H_{h+1}(r)+R_h(r,1).}
\tag{14c}
$$

The terminal data are

$$
H_N(0)=1,\quad H_N(r)=0\ (r>0),\qquad
R_N(r,k)=0\ (k\ge1).
\tag{14d}
$$

Vandermonde inversion proves (14d): the first N moments span all site deletions. Equations (14a)–(14d), in descending h, are a finite exact recurrence involving only integer floors, additions, and subtractions. They determine all dimensions and every power rank, without enumerating physical parameter instances or assembling exterior matrices.

For the proof, restriction of $F_h$ to $\operatorname{im}(F_h^\ell|K^{(h)}_r)$ gives

$$
R_h(r,\ell)-R_h(r,\ell+1)
=\dim\left(F_h^\ell K^{(h)}_r\cap K^{(h+1)}_{r-\ell}\right).
$$

By (3), the right side is the bracketed expression in (14b). Summing and using $R_h(r,r+1)=0$ proves (14b). Rank-nullity for $F_h$ proves (14c). This is a rank theorem for every distinct actual w because (3) holds for every such w.

For example, no precomputed formula for a generic Hilbert function is needed as an input to this recurrence. Its only external geometric input is the exact restriction-image theorem used to prove (3). The previously proved confined walks at $h=1$ remain a separate explicit expression for the same ranks.

More precisely, the number of graded $F_h$ strings with bottom degree d and length exactly $k+1$ is

$$
\begin{cases}
R_{h+1}(d,e_{h,1,d}),&k=0,\\[3pt]
R_{h+1}(d,e_{h,k+1,d})-R_{h+1}(d,e_{h,k,d}),&k\ge1.
\end{cases}
\tag{14e}
$$

Thus the entire graded string multiset is constant on the distinct-weight locus and is determined uniformly by (14a)–(14e). A choice of actual Jordan basis still depends on w; constant multiplicities do not identify the matrices of later moments in that basis.

## Canonical obstruction and repair criterion

For $a\in K^{(h+1)}_d$, equation (3) says

$$
\boxed{a\in F_h^kK^{(h)}_{d+k}
\quad\Longleftrightarrow\quad F_{h+1}^{e_{h,k,d}}a=0.}
\tag{15}
$$

When $e=e_{h,k,d}\ge1$, the quotient by repairable fields is canonically

$$
\boxed{
\frac{K^{(h+1)}_d}{F_h^kK^{(h)}_{d+k}\cap K^{(h+1)}_d}
\xrightarrow[\ \ F_{h+1}^e\ \ ]{\ \sim\ }
\operatorname{im}(F_{h+1}^e|K^{(h+1)}_d)
\subset K^{(h+1)}_{d-e}.}
\tag{16}
$$

Thus every nontrivial repair obstruction can be represented by a specified actual moment in a strictly lower exterior degree. When e is zero the repair image is zero and (15) is the direct test $a=0$; when $e>d$ every field is repairable. No unspecified choice of an upward chain is needed for this membership test.

For a next-moment power $a=F_{h+1}^t\eta$, with $\eta\in K^{(h+1)}_{d+t}$, the complete condition is simply

$$
F_{h+1}^{e+t}\eta=0.
\tag{17}
$$

This is stronger than a dimension bound on the preimage space and retains the actual relation among all moments.

## Repair propagation by the next moment

Put $M=F_{h+1}$ and $H_w=\sum_iw_i(1-2z_if_i)$. For $\eta\in K^{(h+1)}$,

$$
\zeta=-H_w\eta/2\in K^{(h)},\qquad
F_h\zeta=M\eta,
$$

because $[F_a,H_w]=-2F_{a+1}$. Hence

$$
M B_{0,d}\subseteq B_{1,d-1}.
$$

The all-power image theorem extends this to every string level:

$$
\boxed{M B_{k,d}\subseteq B_{k+1,d-1}\qquad(k\ge0).}
\tag{18}
$$

For $k\ge1$, write $N-2d-(h+1)k=hm+r$, with $0\le r<h$. Before truncation, the exponent for $B_{k,d}$ is $m+1$, while that for $B_{k+1,d-1}$ is m or $m+1$. Its exponent plus one is therefore at least the first exponent. Applying M to (11) proves (18), including the cases where an exponent is truncated to zero.

Iterating gives

$$
\boxed{M^tK^{(h+1)}_d\subseteq B_{t,d-t}
\subseteq F_h^tK^{(h)}_d.}
\tag{19}
$$

In particular, for every $\eta\in K^{(h)}_r\cap\ker F_h^k$,

$$
\boxed{F_{h+1}F_h^{k-1}\eta\in F_h^kK^{(h)}_r.}
\tag{20}
$$

This is the all-level analogue of the primitive weighted-Euler lift. At $h=1$, the saved explicit $\widehat H$ formula supplies a closed preimage. At higher h, (3) supplies existence of a genuine common-kernel preimage; a rational local section of the image map can be chosen on its constant-rank locus. A closed differential formula for every such section is not asserted.

## What the field filtration cannot detect

For fixed h,k,d with $e_{h,k,d}\ge1$, the repair image in (3) contains the whole next common kernel:

$$
\boxed{K^{(h+2)}_d\subseteq F_h^kK^{(h)}_{d+k}.}
\tag{21}
$$

Every later shared moment commutes with $F_{h+1}$. Hence every expression made from these commuting moments preserves the relevant $\ker F_{h+1}$ condition. Once a field is in $K^{(h+2)}$, merely substituting a higher moment into this same repair quotient cannot detect it. The target degree or repair power must change, or the actual normal must use additional string data.

Conversely, the common kernel of all $F_0,\ldots,F_{N-1}$ is zero in every positive exterior degree, by Vandermonde inversion and the fact that all single-site deletions then vanish. These two facts are compatible. Joint moment faithfulness is a statement before the actual source repairs; equation (21) describes how a fixed repair quotient can erase those detections.

## Compatibility with the true normal recursion

The new theorem solves every scalar-field membership problem of the form (15), allowing independent preimages. It does not justify imposing one common upward chain on different actual source columns. The [coupled-lift obstruction](collision-coupled-lift.md) already excludes that restriction in a uniform range.

For a coupled actual repair map $B$ with several target string rows, a field lift must satisfy all of them. If $\mathcal R=\operatorname{im}B$, the required additional condition for a shared moment D to descend to the residual quotient is

$$
\boxed{D\mathcal R\subseteq\mathcal R,}
\tag{22}
$$

or, with source and target degree shifts made explicit, an actual intertwining identity

$$
D_{\rm target}B=B' D_{\rm source}.
\tag{23}
$$

The independent-row field images in (3) satisfy their own moment stability. This does not imply (22) for the simultaneous image of a capacity-dependent banded matrix. The exact second-normal kernel and the true normal-termination route must establish that compatibility for the actual shared-coefficient operator.

If such an intertwining is proved on a complete residual module, (16) gives a finite decreasing-degree obstruction filtration, and (14) bounds its available upward repairs. If it is not proved, neither the nonzero moment ranks nor the eventual Vandermonde common-kernel vanishing proves termination. The exact reciprocal graph kernels provide a concrete reason to retain this distinction.

No actual collision rank gain, full determinant theorem, or RC resolution is inferred from the field filtration alone. The new result is the all-power, all-moment repair description (3) and its exact short-string and obstruction consequences.

## The additional coupled graph is invisible to both next moments

The exact second-kernel reduction now supplies actual coupled classes outside the earlier joint tensor module. This makes the limitation above concrete, rather than hypothetical.

Use the bottom-degree-zero construction in [full collision kernel reduction](collision-kernel-closure.md). On C take the unique string beginning at degree zero and normalize

$$
F_Cc_2=c_1,\qquad F_Cc_1=c_0=1.
$$

On D, of dimension $2q$, take an exact interval $[q-2,q]$ and write

$$
F_Dd_2=d_1,\qquad F_Dd_1=d_0,\qquad F_Dd_0=0.
$$

Its top vector satisfies $d_2\in P_q\cap\ker F_D^3$. The actual second-normal kernel has a nonzero coupled graph on the source fields

$$
c_0d_2,\qquad c_1d_1,\qquad c_2d_0,
\tag{24}
$$

with one middle copy at the first position and middle/highest copies at the other two. There are $2^{q-1}-1$ independent such classes modulo the joint tensor submodule, for every $q\ge5$.

Let $M_C=f_{v^2}$ and $M_D=f_{w^2}$. The D-bottom field satisfies

$$
\boxed{M_Dd_0=M_DF_D^2d_2=0.}
\tag{25}
$$

One proof uses (4) with $N=2q$, source degree r=q, and k=2: every bottom in $F_D^2P_q$ is killed by the next moment because the exponent is one. There is also an elementary proof using only the saved primitive Euler identity. On top primitives, $H_w=-LF_D$, so $\widehat H_q=0$. Its k=3 commutator applied to $d_2\in\ker F_D^3$ gives (25).

Since the moments commute,

$$
M_Dd_1\in\ker F_D,\qquad
M_Dd_2\in\ker F_D^2.
\tag{26}
$$

Extend the joint tensor module $\mathcal J$ to every C/D bigrade as in [the quadratic-kernel note](quadratic-collision-kernel.md). Equations (25)–(26) imply

$$
\begin{aligned}
M_D(c_0d_2)&\in K_{C,1}\otimes K_{D,2},\\
M_D(c_1d_1)&\in K_{C,2}\otimes K_{D,1},\\
M_D(c_2d_0)&=0.
\end{aligned}
\tag{27}
$$

The same conclusion holds for $M_C$:

$$
M_Cc_0=0,\qquad M_Cc_1\in(T_C)_0,\qquad
M_Cc_2\in(T_C)_1\subseteq\ker F_C^2.
$$

Since $d_1\in\ker F_D^2$ and $d_0\in\ker F_D$, every $M_C$ image of (24) also belongs to $\mathcal J$.

Consequently all these nonzero coupled graph classes are annihilated by **both** next moments in the ambient graded field quotient by $\mathcal J$, copy by copy. Thus next-moment faithfulness does not extend from the original tensor module to the larger actual second kernel, even before asking for a lift that respects the full coupled matrix.

This is deliberately an ambient-quotient statement. A moment lowers the total primitive field degree and is not, by itself, an endomorphism of the fixed-q actual kernel $\ker\Phi_q$. Promoting it to such a map requires the string-coordinate corrections and an intertwining such as (23). The exponential coupled graph therefore supplies both a concrete test for that compatibility and a warning against replacing it by intrinsic moment exhaustion of individual fields.
