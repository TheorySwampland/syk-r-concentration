# Detection of every lower critical Lefschetz component

Date: 2026-10-28. Status: this is an alternative three-block Gram derivation of the already accepted top-primitive injection theorem. The mathematical conclusion is not new: [pencil-top-primitive.md](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/pencil-top-primitive.md), theorem (3) and equation (30), already establish the same pointwise injection and independent highest-primitive critical pair. No injectivity of the full leading Cartan system or universal RC conclusion is claimed.

The unit [entry](../ENTRY.md) was read in full. This note uses the accepted actual channel metrics and their exact primitive support. It contains no finite parameter enumeration or numerical exterior rank certificate.

## Actual source enlargement

Put $p=2s\ge4$, $N=3p+2=6s+2$, and let $W$ be symplectic with Lefschetz form $\omega$. Set $D=\omega^s$ and

$$
T=(\Lambda W/(D))_{2p},\qquad
P=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2},
$$

$$
Z=E_{p-1}\oplus E_{p-2}^{\oplus2}\oplus E_{p-3},
\qquad E=\Lambda W.
$$

Write $P^j_\omega W$ for the primitive exterior representation. The critical source splits as

$$
E_p/\mathbb CD
=P^p_\omega W\oplus P_{\mathrm{low}},
\qquad
P_{\mathrm{low}}=\omega E_{p-2}/\mathbb CD
=\bigoplus_{i=1}^{s-1}\omega^{s-i}P^{2i}_\omega W.
$$

Let

$$
P_{<\mathrm{top}}
=P_{\mathrm{low}}\oplus E_{p-1}^{\oplus2}\oplus E_{p-2}.
\tag{1}
$$

This strictly enlarges the noncritical source in the inherited [ordered Gram theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/pencil-ordered-gram.md), and is exactly the enlarged source of the subsequently located accepted top-primitive theorem cited above. All four actual coefficient slots and the same actual base remain present. The argument below is retained as an alternative derivation, not an additional research milestone.

**Theorem.** There is a nonempty Zariski-open set of actual base and first-layer triples $(\gamma,a,b)$ on which $C_\gamma$ is injective and, writing $\bar T=T/C_\gamma Z$,

$$
\boxed{
\ker(\lambda\bar F_a+\mu\bar F_b)
\cap P_{<\mathrm{top}}=0
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1.
}
\tag{2}
$$

The proof first gives a closed bad locus of codimension greater than one for the single actual joint map

$$
\Upsilon_{\gamma,a}:Z\oplus P_{<\mathrm{top}}\longrightarrow T,
\qquad (z,u)\longmapsto C_\gamma z+F_a u.
\tag{3}
$$

## Ordered Gram bound with several blocks

The two-block argument in the inherited note extends directly to $m$ independent coefficient-source blocks. Suppose their actual tensors have a common target metric and bounds

$$
G_{B_i}=I,\qquad G_{A_i}\le\alpha_i I,
\qquad G_{T,i}\le\beta_i I.
$$

Then every affine source stratum of evaluation rank $\rho$ has dimension at most $\Theta\rho$, where

$$
\boxed{\Theta=\max_{1\le i\le m}
\left(\alpha_i+\sum_{j=1}^{i}\beta_j\right).}
\tag{4}
$$

For completeness, fix the sources in blocks $2,\ldots,m$, whose joint evaluation rank is $r$. At a full evaluation-rank-$\rho$ source, projection of the full coefficient kernel to block 1 has codimension exactly $\rho-r$. Differentiating local coefficient-kernel sections gives the first-block fiber bound

$$
\alpha_1(\rho-r)+\beta_1\rho.
$$

Inductively the remaining source stratum has dimension at most $\Theta' r$, with

$$
\Theta'=\max_{2\le i\le m}
\left(\alpha_i+\sum_{j=2}^{i}\beta_j\right).
$$

Adding the bounds and using $0\le r\le\rho$ gives

$$
(\alpha_1+\beta_1)\rho+(\Theta'-\alpha_1)r
\le\max\{\alpha_1+\beta_1,\beta_1+\Theta'\}\rho,
$$

which is (4). Smooth algebraic refinement handles every rank stratum. A fixed projective source of rank $\rho$ imposes $\rho$ coefficient conditions, so the bad-coefficient incidence has codimension at least

$$
(1-\Theta)\rho+1.
\tag{5}
$$

In particular $\Theta<1$ implies that the closed bad-coefficient locus has codimension strictly greater than one. Projectivizing the entire source makes the projection proper.

## Restricted critical coefficient block

Set

$$
K=\binom Np,\qquad
u=\binom N{p-1},\qquad
v=\binom N{p-2},\qquad
w=\binom N{p-3},
$$

$$
b_T=\dim T=\frac{3s}{s+1}K,
\qquad c=\dim Z=u+2v+w,
\qquad p_1=2u+v.
$$

In the first coefficient slot of (3), use only

$$
A_{\mathrm{top}}=P^p_\omega W,
\qquad \dim A_{\mathrm{top}}=K-v.
$$

Its source is $P_{\mathrm{low}}$, of dimension $v-1$. The accepted critical tensor support is

$$
\omega^{s-i}P^{2i}_\omega W\ \cdot\
\omega^{s-j}P^{2j}_\omega W\longrightarrow T
\quad\text{nonzero exactly when }i+j\ge s+1.
\tag{6}
$$

This support is proved in [critical-even-detection.md](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/critical-even-detection.md). Taking $j=s$ shows nonzero coupling to every source summand $1\le i\le s-1$ retained in $P_{\mathrm{low}}$.

Choose invariant Hermitian metrics. Since the coefficient and target representations are irreducible, and the source summands are pairwise nonisomorphic irreducibles, Schur's lemma makes each source Gram a positive scalar. Rescale the source summands independently so each source Gram is the identity. Trace then fixes the coefficient and target Grams exactly:

$$
G_{P_{\mathrm{low}}}=I,
\qquad
G_{A_{\mathrm{top}}}=\frac{v-1}{K-v}I,
\qquad
G_{T,\mathrm{low}}=\frac{v-1}{b_T}I.
\tag{7}
$$

The same coefficient representation is shared by all source summands in this block. Formula (7) follows by summing their Gram contributions; it does not introduce independent artificial coefficients for those summands.

The consecutive-binomial ratios give

$$
\frac vK
=\frac{2s(2s-1)}{(4s+3)(4s+4)}<\frac14,
\qquad
\frac v{b_T}=\frac{2s-1}{6(4s+3)}<\frac1{12}.
$$

Thus this first block has

$$
\alpha_1=\frac{v-1}{K-v}<\frac13,
\qquad
\beta_1=\frac{v-1}{b_T}<\frac1{12}.
\tag{8}
$$

## Actual three-block injection

The second block of (3) consists of the three independent odd-source channels: the first base channel and the two noncritical first-layer channels with source degree $p-1$. The accepted actual metrics give

$$
\alpha_2<\frac14,
\qquad
\beta_2=\frac{3u}{b_T}
=\frac{2(s+1)}{4s+3}\le\frac6{11}.
\tag{9}
$$

The third block contains the remaining three source-degree-$p-2$ channels and the final base channel of source degree $p-3$. Its accepted bound is

$$
\alpha_3\le\frac{11}{144}.
\tag{10}
$$

The complete target Gram is the total source dimension divided by $b_T$:

$$
\beta_1+\beta_2+\beta_3
=\frac{c+p_1+v-1}{b_T}
<\frac38+\frac5{12}+\frac1{12}
=\frac78.
\tag{11}
$$

The estimates $c/b_T<3/8$, $p_1/b_T<5/12$, and (9)--(10) are the same actual channel estimates used in the inherited noncritical injection theorem. All metrics use the same irreducible target metric, so these bounds may be combined.

The three ordered thresholds are therefore

$$
\begin{aligned}
\alpha_1+\beta_1&<\frac5{12},\\
\alpha_2+\beta_1+\beta_2&<\frac14+\frac1{12}+\frac6{11}
=\frac{29}{33},\\
\alpha_3+\beta_1+\beta_2+\beta_3&<\frac{11}{144}+\frac78
=\frac{137}{144}<1.
\end{aligned}
$$

Consequently

$$
\boxed{\Theta<\frac{137}{144}<1.}
\tag{12}
$$

Equations (4)--(5) prove injection of (3) for a nonempty open when the critical coefficient is restricted to $A_{\mathrm{top}}$. The unused critical coefficient components can now be restored. For every fixed value of those components, their contribution is a translation of the same active linear tensor. At a fixed source, the zero equation is either inconsistent or imposes the same active evaluation rank $\rho$. The same source-stratum argument therefore bounds the bad incidence in the full actual coefficient family by (5). In particular, its closed bad locus still has codimension greater than one. No specialization of the actual final coefficient family remains.

## Every member of the same pencil

For fixed $[\lambda:\mu]$, the coefficient map

$$
(\gamma,a,b)\longmapsto(\gamma,\lambda a+\mu b)
$$

is surjective onto the actual family (3). Hence the inverse image of its bad locus has codimension greater than one. Allowing the direction $[\lambda:\mu]$ to vary costs only one parameter. Projection from the resulting closed incidence over $\mathbb P^1$ is proper and remains a proper closed subset of the full triple space. Its complement proves (2). The same statement includes base injection, or one can intersect with the accepted base-injection open.

Intersect further with the accepted common-column injection open for the full source. These are nonempty opens of the same irreducible actual triple space. For a fixed generic base, the good pairs form a nonempty open by generic fiber dimension; the base used throughout remains the same.

## Consequence for every possible line kernel

Let

$$
k=xu_0+yu_1\ne0,
\qquad (xA+yB)k=0,
$$

for a pair in the preceding common open. The source values $xu_0+yu_1$ never vanish: a vanishing value would make $k$ a linear scalar factor times a common constant kernel, already excluded. By (2), no such value belongs to $P_{<\mathrm{top}}$.

Projecting the critical source to $P^p_\omega W$ therefore gives

$$
\boxed{
\operatorname{rank}\left(
\operatorname{span}\{u_0,u_1\}\longrightarrow P^p_\omega W
\right)=2.
}
\tag{13}
$$

More generally, projection of the full polynomial pencil-kernel module onto its highest-primitive critical component is injective, since a polynomial kernel supported in (1) would vanish at every pencil point by (2).

This result strengthens the independent critical-pair condition to an independent highest-primitive pair. It does not remove the actual noncritical first correction in the Cartan equation: that correction may still use all source slots. For example, an omitted critical form of the shape $\omega^{s-1}t$ probes only the highest-primitive critical component, by the support rule (6). The theorem proves that a surviving pencil kernel has a nonzero component there, but does not by itself show that its probe survives the correlated first and second source corrections.
