# The pruned full-compound budget

Updated 2026-11-15. Status: the exact pruned sum now uses the unbounded ideal floor from [the quantitative all-body assembly](raw-growing-ideal-layer.md), in addition to the complete depth-zero boundary removal. Channel-specific scalar thresholds may further prune the same sum. Every surviving physical multiplicity is retained. Independent review is pending. No sufficient generic nullity bound, second-compound theorem, or RC conclusion is claimed.

The [entry](../ENTRY.md) was reread in full. This note uses the accepted [weighted compound identity](compound-dimension.md), the complete [ideal-cube containment](raw-third-ideal-layer.md), the [rank-four floor](rank-three-deformation-closure.md), and the [improved eta shadow](eta-rank-four-shadow.md). No finite physical parameter matrix is formed or numerically ranked. The inequalities below compare symbolic dimension formulas and retain every symplectic multiplicity.

## The full remaining sum

Put $q=2h+1\ge9$, $m=\binom q2=hq$, and $r=h+1$. For

$$
a,c\ge0,\qquad a+2c\le h+1,
$$

write

$$
W_{a,c}=V_{\operatorname{Sp}_{2h+2}}(2^a,1^{2c}),
\qquad s=h+1-a-2c,
\qquad d=s+c-1=h-a-c.
\tag{1}
$$

As in the weighted identity, $\kappa_{a,c}$ is the nullity of the actual Cartan multiplication map

$$
\mathcal A_{a,c}:
(Q_2)_c\otimes V_{2s+2c+2}
\longrightarrow
(Q_2)_{s+c+1}\otimes V_{2c},
\tag{2}
$$

where $Q_2$ is the ordinary-compound polynomial cokernel of the same actual ternary alternating net. These are actual coefficient-dependent maps, not independent square matrices.

The complete $d=0,1$ source layer consists of five channels:

| Relative source degree | Body module | Physical symplectic type |
| --- | --- | --- |
| $0$ | $M_{1,0}$ | $(2^h)$ |
| $0$ | $M_{0,2}$ | $(2^{h-1},1^2)$ |
| $1$ | $M_{2,0}$ | $(2^{h-1})$ |
| $1$ | $M_{1,2}$ | $(2^{h-2},1^2)$ |
| $1$ | $M_{0,4}$ | $(2^{h-3},1^4)$ |

All five whole-channel injections hold on one nonempty actual-net open by the [ideal-square theorem](raw-second-ideal-layer.md). The complete [relative-degree-two assembly](raw-third-ideal-layer.md) also removes $M_{3,0},M_{2,2},M_{1,4},M_{0,6}$ whenever physically present. The last channel is absent at $h=4$; every present row is closed for all $h\ge4$. The depth-zero theorem additionally removes the entire $s=0$ boundary $a+2c=h+1$, including arbitrarily large relative degrees.

The [polynomial body threshold](body-polynomial-threshold.md) now removes every complete layer $d$ satisfying $h\ge2^{48}(d+2)^{17}$, uniformly over all its body labels. Its [physical assembly](raw-growing-ideal-layer.md) restores every factor $W_{a,c}$ and intersects the finitely many nonempty full-net opens. Define

$$
\begin{gathered}
k(h)=\max\left\{3,\
\left\lfloor(h/2^{48})^{1/17}\right\rfloor-1\right\},\\
\mathscr I_h=\{(a,c):a,c\ge0,\ a+2c\le h,\
a+c\le h-k(h)\}.
\end{gathered}
$$

Consequently the complete raw kernel satisfies exactly

$$
\boxed{
\dim X_\Omega
=q+\sum_{(a,c)\in\mathscr I_h}
\dim W_{a,c}\,\kappa_{a,c}(\Omega).}
\tag{3}
$$

The term $q$ is the entire incoming canonical Pfaffian image and remains separate. The invariant pair $(a,c)=(0,0)$ is included in the sum. For every other pair, its raw-channel kernel dimension is exactly $\kappa_{a,c}$.

There is now a further proved scalar pruning. Let $h_0(s)$ be the depth-dependent threshold in [the eventual scalar injection theorem](scalar-eventual-injection.md). For every scalar pair with $a\ge1$, put $s=h+1-a$. That theorem gives

$$
\boxed{h\ge h_0(h+1-a)\quad\Longrightarrow\quad
\kappa_{a,0}=0\text{ on a nonempty full-net open}.}
\tag{3a}
$$

At each fixed $h$ only finitely many pairs are present, so all those opens intersect the preceding common open. Thus (3) and every sufficient budget below may use the stronger index set

$$
\mathscr I_h^{\rm ev}
=\mathscr I_h\setminus
\{(a,0):a\ge1,\ h\ge h_0(h+1-a)\}.
\tag{3b}
$$

The removed physical factor is the entire $V_{\operatorname{Sp}_{2h+2}}(2^{h+1-s})$, not only a selected scalar multiplicity vector. The threshold is not uniform in $s$; this does not remove all scalar pairs at a fixed $h$ or turn the remaining weighted sum into a bounded finite list. The invariant pair $(0,0)$ remains untouched.

All surviving critical body components have relative degree at least $k(h)$, and $k(h)$ tends to infinity. In the full exterior body this gives

$$
X_\Omega\subseteq
\Lambda^2U\otimes (x,y,z)^{k(h)}
\Lambda^{q-1-2k(h)}Z,
\tag{4}
$$

with the ideal-power expression interpreted as actual multiplication by the invariant body quadratics. The complete module is generated in relative degree zero, so the filtration includes an entire critical component exactly when its relative degree is at least $k(h)$. This is a containment of the complete kernel, not only a coefficient-rank restriction. The canonical incoming term remains in the invariant type at relative degree $h$.

The source multiplicity dimension of any remaining channel follows from the full body presentation:

$$
\begin{aligned}
b_{s,c}:=\dim(M_{s,2c})_{s+c-1}
&=(2c+1)\binom{s+c+1}{2}
-(2s+2c+3)\binom c2\\
&=\boxed{\frac{(s+1)\bigl[(2c+1)s+2c(c+2)\bigr]}2.}
\end{aligned}
\tag{5}
$$

The source and target have equal dimensions by the actual Frobenius pairing. Formula (5) retains the relation term when $c\ge2$.

The relative-degree-two layer is therefore

| Body module | Physical type | Complete source multiplicity dimension |
| --- | --- | --- |
| $M_{3,0}$ | $(2^{h-2})$ | $6$ |
| $M_{2,2}$ | $(2^{h-3},1^2)$ | $18$ |
| $M_{1,4}$ | $(2^{h-4},1^4)$ | $21$ |
| $M_{0,6}$ | $(2^{h-5},1^6)$ | $15$ |

Only rows with nonnegative displayed exponent occur. A small source multiplicity is not a small physical channel: its entire symplectic factor in (3) remains.

All four rows are fully closed by their actual whole-channel theorems. Formula (3) removes every physically present row. The next relative-degree-three modules have source multiplicity dimensions $10,30,39,37,24$, respectively, for $M_{4,0},M_{3,2},M_{2,4},M_{1,6},M_{0,8}$. The final row is removed throughout its physical range by the depth-zero theorem. The quantitative theorem now removes the entire layer whenever $h\ge2^{48}5^{17}$; the scalar-specific threshold may improve its first row. The complementary range remains unless a separate proved channel theorem applies.

## The improved scalar budget and the invariant channel

The full rank-four floor and the decomposable-pruned eta shadow give the uniform sufficient raw-kernel threshold

$$
\begin{aligned}
E_q:=F_q(4)
&=\binom{q+4}{4}+2\binom{q+3}{4}+\binom{q+2}{4}\\
&=\boxed{\frac{(h+1)(2h+3)(4h^2+10h+7)}3.}
\end{aligned}
\tag{6}
$$

Thus the coarse route requires precisely

$$
\sum_{(a,c)\in\mathscr I_h}
\dim W_{a,c}\,\kappa_{a,c}\le E_q-q.
\tag{7}
$$

This remains only a sufficient incidence target. The actual eta span-image inequality may hold without such a coarse raw-kernel bound.

The invariant channel has $s=h+1,c=0$, with free source $S_h$. Its entire source dimension is

$$
I_h=m\binom{h+2}{2}
=\frac{h(h+1)(h+2)(2h+1)}2.
\tag{8}
$$

In particular $q+\kappa_{0,0}\le I_h$, and it is legitimate to allow this entire source when budgeting the other types. The exact residual is

$$
\boxed{
E_q-I_h
=\frac{(h+1)(10h^3+49h^2+82h+42)}6>0.}
\tag{9}
$$

Thus a full invariant-channel calculation is not necessary for this sufficient strategy. The obstruction is the weighted sum of the nontrivial types.

More generally, every individual surviving type obeys the necessary condition

$$
\boxed{
\dim W_{a,c}>E_q-q
\quad\Longrightarrow\quad
\kappa_{a,c}=0
\quad\text{if the coarse target (7) holds}.}
\tag{10}
$$

This implication is an integer dimension constraint, not an assertion that the channel is in fact injective.

The coefficient-rank-four floor alone gives a different and much weaker bound. A nontrivial channel kernel is a linear subspace of $\mathbb C^m\otimes\mathbb C^{b_{s,c}}$ containing no nonzero tensor of rank at most three. The determinantal variety of rank at most three has projective dimension $3(m+b_{s,c}-3)-1$. Projective intersection therefore gives

$$
\boxed{
\kappa_{a,c}\le(m-3)(b_{s,c}-3)
\qquad\text{when }b_{s,c}\ge3.}
\tag{11}
$$

For $M_{3,0}$ this would give only $\kappa\le3m-9$ before its full closure. Multiplying such a polynomial bound by a large symplectic dimension does not yield (7). Full multiplicity tensoring creates no further minimum-rank restriction: any nonzero tensor in $W\otimes\ker\mathcal A$ has a nonzero $W$-slice in $\ker\mathcal A$, while every such slice is attained by a simple $W$ tensor.

For an exact comparison, the scalar depth-three symplectic weight $v_h=\dim V_{\operatorname{Sp}_{2h+2}}(2^{h-2})$ is

$$
v_h=\binom{2h+2}{h-2}^{\!2}
\frac{1440(h+2)(2h+3)^2(2h+5)}
{(h-1)(h+5)^2(h+6)^2(h+7)^2(h+8)}.
\tag{11a}
$$

This is the Weyl dimension product for the displayed partition, simplified in factorials. One explicit form before simplification, with $k=h-2$ and $e_j=\binom{2h+2}{j}$, is

$$
v_h=(e_k-e_{k-2})(e_k-e_{k-4})
-(e_{k+1}-e_{k-3})(e_{k-1}-e_{k-3}).
$$

It gives $v_5=13650>E_{11}=4082$, and its exact successive ratio is

$$
\frac{v_{h+1}}{v_h}
=\frac{4(h+2)(h+3)(2h+5)(2h+7)}
{h(h-1)(h+8)(h+9)}>4\qquad(h\ge5).
$$

For the last inequality, $(h+2)(h+3)>h(h-1)$ and $(2h+5)(2h+7)>(h+8)(h+9)$, the latter difference being $3h^2+7h-37>0$. Since $E_{2h+1}$ is a quartic polynomial in $h$ with positive coefficients,

$$
\frac{E_{2h+3}}{E_{2h+1}}
\le\left(\frac{h+1}{h}\right)^4
\le\left(\frac65\right)^4<4\qquad(h\ge5).
$$

Thus $v_h>E_q$ for every $h\ge5$. Full injection of this scalar channel was already necessary for (7) throughout that range; its [proved closure](scalar-depth-three-injection.md) removes a necessary exponentially weighted obstruction rather than merely improving a constant in the budget.

## The remaining primitive family retains large weights

The proposal to prove injection in every type with $a\ge1$ would still leave the remaining family $a=0$. This is distinct from the now closed $s=0$ boundary. Its symplectic dimensions are the primitive exterior dimensions

$$
\boxed{
w_c:=\dim W_{0,c}
=\binom{2h+2}{2c}-\binom{2h+2}{2c-2},
\qquad0\le c\le\left\lfloor\frac h2\right\rfloor.}
\tag{12}
$$

Here $w_0=1$, and binomial coefficients with a negative lower index are zero. Primitive symplectic contraction gives (12) directly. In particular

$$
w_1=h(2h+3),
\qquad
w_2=\frac{(h+1)(2h+1)(2h+3)(h-2)}6.
\tag{13}
$$

At fixed $c$ this is a polynomial of degree $2c$; it is not uniformly polynomial when $c$ grows with $h$. The middle primitive exterior dimension already has exponential growth. Consequently eliminating every $a\ge1$ type alone does not make the remaining ambient dimension fit the quartic budget.

There is a uniform first-factor bound on this entire family. For $c>0$, let $s=h+1-2c$ and $d=s+c-1$. The critical first-factor map

$$
\Omega_-:U\otimes(M_{s,2c})_d
\longrightarrow U^*\otimes(M_{s,2c})_{d+1}
$$

is injective on the accepted common open: its only full-body kernel is the canonical Pfaffian vector in the trivial symplectic type. The next map is its negative Frobenius transpose and is therefore onto. The complete middle difference is exactly

$$
\begin{aligned}
\dim(M_{s,2c})_{d+1}-\dim(M_{s,2c})_d
&=(2c+1)(s+c+1)-(2s+2c+3)c\\
&=s+1.
\end{aligned}
\tag{14}
$$

Hence the full next kernel has dimension $q(s+1)$. The accepted [injective first-factor reduction](../../syk-r-charge-concentration-3/work/spin-compound-product-kernel.md) gives the complete bound

$$
\boxed{
\kappa_{0,c}\le q^2(h+2-2c),\qquad c>0.}
\tag{15}
$$

This retains every next-kernel class, including the scalar second-Tor quotient. It is too large for the quartic budget even at $c=1$, where it is of order $h^3$ before multiplication by $w_1$. For $c$ proportional to $h$, the weight in (12) remains exponential. The original first-image and antisymmetry conditions must make a much stronger reduction.

For the label-four primitive type, (6) and (13) give the exact ratio

$$
\frac{E_q}{w_2}
=4+\frac{32h+22}{2h^2-3h-2}.
\tag{16}
$$

In particular (7) forces $\kappa_{0,2}\le4$ for every $h\ge19$, because

$$
2h^2-35h-24>0\quad(h\ge19)
$$

makes the ratio in (16) smaller than five. This does not prove such a bound. The primitive label-two allowance is only of order $h^2$, while the canonical-next subkernel has the much stronger proved allowance $3q$ described next.

There is also a uniform forced-injection range for every larger primitive label:

$$
\boxed{
h\ge9,\quad3\le c\le\left\lfloor\frac h2\right\rfloor
\quad\Longrightarrow\quad w_c>E_q.}
\tag{16a}
$$

Here is a proof uniform in both parameters. Write $r=h+1$ and

$$
f_k=\binom{2r}{k}-\binom{2r}{k-2}
=\frac{r-k+1}{r+1}\binom{2r+2}{k},\qquad0\le k\le r.
$$

Both positive factors in the last expression are log-concave in $k$, so $f_k$ is log-concave. Its minimum on $6\le k\le r$ occurs at an endpoint. For $r\ge9$, the endpoint $f_r$ is at least $f_6$. At $r=9$ their ratio is $4199/3876>1$; the ratio of their respective growth factors from $r$ to $r+1$ is

$$
\frac{2(r-5)(r-1)(2r-3)}{(r+3)(r-4)(r+1)}>1,
$$

because the numerator minus denominator is $3(r-3)(r^2-7r+2)>0$. Therefore $w_c=f_{2c}\ge f_6$ throughout (16a). Finally,

$$
f_6-E_q
=\frac{(h+1)(2h+3)}{90}
\bigl(4h^4-16h^3-121h^2-296h-210\bigr)>0
\qquad(h\ge9).
$$

Indeed, writing $x=h-9$ makes the last factor $4x^4+128x^3+1391x^2+5302x+1905$. This proves (16a), including labels proportional to $h$. Thus any realization of the coarse budget at $h\ge9$ must be completely injective on all primitive $c\ge3$ channels. Small fixed label and primitive multiplicity alone cannot justify retaining a nonzero nullity there.

## A concrete uniform sufficient package

The accepted product-kernel theorem bounds the entire canonical-next raw subkernel by

$$
\dim X_{\rm can}\le q+3q\,w_1.
\tag{17}
$$

It proves that this subkernel is supported only in the invariant and primitive label-two types. It does not identify the full raw kernel with that subkernel. Nevertheless the numerical comparison is completely favorable:

$$
\boxed{
E_q-q-3q\,w_1
=\frac{2(4h^4+2h^3+2h^2+16h+9)}3>0.}
\tag{18}
$$

Thus a uniform elimination of the actual noncanonical-next antisymmetry intersection would already fit the new eta budget. This is one precise global target beyond successively closing fixed body layers.

A weaker, directly stated package also suffices while allowing the whole invariant source. Suppose, on one common generic actual-net open, that

* Every nontrivial type with $a\ge1$ is injective.
* Every primitive type with $c\ge3$ is injective.
* The complete primitive multiplicity nullities satisfy $\kappa_{0,1}\le3q$ and $\kappa_{0,2}\le1$.

Then (3), (8), and (12) imply

$$
\dim X_\Omega\le I_h+3q\,w_1+w_2<E_q
\qquad(h\ge4).
\tag{19}
$$

The exact slack is

$$
E_q-I_h-3q\,w_1-w_2
=\frac{6h^4-17h^3+89h+48}{6}.
\tag{20}
$$

Writing $x=h-4$ turns (20) into

$$
x^4+\frac{79}{6}x^3+62x^2+\frac{809}{6}x+142>0.
$$

All three bullets are unproved as a uniform package. In particular, the number $3q$ in the last bullet is presently established only for the canonical-next part of the primitive label-two channel, not for its full mixed next-kernel intersection. Equation (19) is a concrete sufficient target, not a conclusion from the currently known channel injections.

## Remaining global obligation

The complete low-degree removal and the all-label depth-zero closure change the actual index set in (3). They do not eliminate the remaining positive-depth channels at larger relative degree or large primitive label. The exact next-kernel dimension (14) gives a uniform finite interface, but its coarse bound (15) is insufficient. A useful continuation should control the actual first-image and antisymmetry intersection uniformly at positive depth, or establish correspondingly strong eta span-image bounds that avoid the raw-kernel budget.

The next uniform target is the actual noncanonical-next antisymmetry image from the product-kernel theorem. Its vanishing would immediately give (18); a weaker alternative is the explicit package (19). The completed primitive next-kernel embedding and crossed pairing remain available in [primitive-next-embedding.md](primitive-next-embedding.md), with their mixed radical still unevaluated. The [actual kernel equation](primitive-kernel-equation.md) now gives a uniform label-two target operator and an exact polynomial antisymmetry test for the whole primitive parameter space. Further fixed-layer calculations do not by themselves control the two-parameter index set in (3).

Even proving (7) would concern the stated eta-incidence route at the second-compound wall. Incoming boundaries, higher corrected compounds, and the all-dimension RC induction remain separate obligations.
