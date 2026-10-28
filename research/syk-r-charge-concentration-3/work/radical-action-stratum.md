# A lower-gap constraint on the actual radical action

Date: 2026-10-28. Status: the annihilator identification, support identity, and action-rank consequences below are proved. They strengthen sufficient repair criteria for the actual common-variable column. They do not prove a uniform endpoint bound or injectivity of that column in every dimension. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. This note uses the two-degree generation theorem in [cohomological-column.md](cohomological-column.md), without reconstructing it, and continues the actual radical constraints in [frobenius-radical.md](frobenius-radical.md). The earlier [linear-annihilator note](../../syk-r-charge-concentration-2/work/uniform-wall-linear-annihilator.md) proved a special case at bottom degree $q+1$; the cone argument here removes that degree restriction. No finite-instance rank calculation or arbitrary-matrix replacement is used.

## The lowest-degree factor theorem

Let $q\ge3$ be odd, let $C\in\Lambda^qV$, and suppose

$$
H_C^j=0\qquad(j<p).
\tag{1}
$$

There is no genericity assumption. For a linear subspace $L\subseteq V$, put

$$
\operatorname{Ann}_{H_C^p}(L)
=\{a\in H_C^p:va=0\text{ in cohomology for every }v\in L\}.
$$

**Theorem.** If $\ell=\dim L$ and $\overline C_L$ is the actual image of C in $\Lambda^q(V/L)$, multiplication by $\det L$ induces a canonical isomorphism

$$
\boxed{
\det L\otimes H_{\overline C_L}^{p-\ell}(V/L)
\xrightarrow{\ \sim\ }
\operatorname{Ann}_{H_C^p}(L).}
\tag{2}
$$

Negative-degree cohomology is understood to vanish. In particular every class on the right has a cycle representative divisible literally by every vector in L.

**Proof for one vector.** Choose $0\ne v\in V$, a complement W, and write

$$
C=C_0+vC_1,\qquad
C_0\in\Lambda^qW,\quad C_1\in\Lambda^{q-1}W,
\qquad M=H_{C_0}(\Lambda W).
$$

The cone sequence in homogeneous degree j is

$$
0\longrightarrow
\operatorname{coker}(C_1:M^{j-q}\to M^{j-1})
\longrightarrow H_C^j
\longrightarrow
\ker(C_1:M^j\to M^{j+q-1})
\longrightarrow0.
\tag{3}
$$

For $j<p$, the cokernel in (3) vanishes. Thus, for every $r<p-1$,

$$
M^r=C_1M^{r-(q-1)}.
$$

Iterating this equality to negative degrees proves

$$
M^r=0\qquad(r<p-1).
\tag{4}
$$

Let $\pi:H_C^j\to M^j$ be restriction modulo v and let $\iota:M^s\to H_C^{s+1}$ be the map induced by multiplication by v. The action of v on $H_C^j$ factors as $\iota\pi$. The same cone sequence gives

$$
\ker(\iota:M^s\to H_C^{s+1})
=C_1M^{s-q+1}.
\tag{5}
$$

By (4), the maps $\iota:M^{p-1}\to H_C^p$ and $\iota:M^p\to H_C^{p+1}$ are injective. The latter uses $p-q+1<p-1$, which is why $q\ge3$ is imposed. Consequently $va=0$ for $a\in H_C^p$ is equivalent to $\pi a=0$, and exactness of (3) identifies this kernel with $v\otimes M^{p-1}$. This proves (2) for $L=\mathbb Cv$.

**Iteration.** Write $a=\iota\beta$ with $\beta\in M^{p-1}$. For $w\in W$, the equality $wa=0$ is equivalent, up to the exterior sign, to $\iota(w\beta)=0$. The second injectivity statement above makes this equivalent to $w\beta=0$ in $M^p$. Thus the remaining vector annihilators descend exactly to the quotient by v. Its cohomology has the lower gap (4), so the one-vector argument may be repeated. Induction on $\ell$ proves (2).

The resulting map is the intrinsic map obtained by wedging a lift with $\det L$. Changing a lift changes nothing, and a quotient boundary maps to a C-boundary. Hence the identification does not depend on the chosen complement or ordered basis. $\square$

For $0\ne a\in H_C^p$, set

$$
L(a)=\{v\in V:va=0\text{ in cohomology}\}.
$$

Taking $L=L(a)$ in (2) immediately gives

$$
\boxed{\dim L(a)\le p,\qquad
\operatorname{rank}(V\to H_C^{p+1},\ v\mapsto va)
\ge\dim V-p.}
\tag{6}
$$

This conclusion uses only the lowest-degree gap. It does not assume a generic quotient coefficient or an RC statement in the quotient dimension.

There is also a gap in the possible annihilator dimensions:

$$
\boxed{\dim L(a)\ne p-1\qquad(0\ne a\in H_C^p,\ p\ge1).}
\tag{6a}
$$

Indeed, if $\dim L(a)=p-1$, equation (2) represents a by $\ell\wedge w$, with $\ell\in\det L(a)$ and a nonzero degree-one quotient representative $w\in V/L(a)$. Any lift of w is an additional literal annihilator of this representative, contradicting the definition of $L(a)$. Thus the rank immediately above the minimum in (6) cannot occur.

## Product support under two-degree generation

Now assume $N=\dim V$ is even and C is an RC witness. Put

$$
p=\frac{N-q+1}{2},\qquad t=N-p=p+q-1,
\qquad A=H_C^p,\quad J=H_C^{p+1}.
$$

Assume $H_C$ is generated over $\Lambda V$ by $A\oplus J$, the property preserved by every successful common-variable step. Fix a volume pairing. For $0\ne a\in A$, use the actual product spaces

$$
W_0(a)=\{\star(ab):b\in A\}\subseteq\Lambda^{q-1}V^*,
\qquad
W_1(a)=\{\star(aj):j\in J\}\subseteq\Lambda^{q-2}V^*.
\tag{7}
$$

Here $\star(ab)$ means the complementary alternating form $u\mapsto\operatorname{top}(uab)$. Products of cycle representatives are literal forms independent of their representatives. The saved product-space identities give

$$
\partial W_0(a):=\sum_{v\in V}\iota_vW_0(a)\subseteq W_1(a),
\qquad
\dim W_1(a)=\sigma_{q-2}(a),
\tag{8}
$$

where $\sigma_{q-2}(a)$ is the rank of the actual coefficient map $D\mapsto Da$ into $H_C^{t-1}=J^*$.

**Proposition.** The intrinsic linear annihilator is exactly the common contraction annihilator of $W_1(a)$:

$$
\boxed{
L(a)=\{v\in V:\iota_v\theta=0\text{ for every }\theta\in W_1(a)\}.}
\tag{9}
$$

Consequently the support of this exterior-form space has dimension at least t:

$$
\boxed{\dim\operatorname{Supp}W_1(a)=N-\dim L(a)\ge t.}
\tag{10}
$$

The support of a subspace of forms means the smallest covector subspace whose exterior power contains it, equivalently the annihilator of its common contraction kernel.

**Proof.** If $va=0$ in cohomology, multiplying a boundary representative of va by any cycle j gives $vaj=0$ literally. Thus $\iota_v\star(aj)=0$, proving one inclusion in (9).

Conversely, suppose v contracts every element of $W_1(a)$ to zero. By (8), for every $\Omega\in W_0(a)$ and $w\in V$ one has $\iota_v\iota_w\Omega=0$. Therefore all contractions of $\iota_v\Omega$ vanish, so $\iota_v\Omega=0$; its degree $q-2$ is positive.

Two-degree generation gives

$$
H_C^{t-1}=\Lambda^{q-2}V\,A+\Lambda^{q-3}V\,J.
$$

The contraction statements for $W_0(a)$ and $W_1(a)$ say exactly that va pairs to zero with these two summands. Perfect cohomological top duality gives $va=0$. This proves (9), and (6) gives (10). $\square$

## An improved actual coefficient-rank floor

Let

$$
P_0=\bigcap_{B\in\Lambda^{q-1}V}\ker(B:A\to A^*)
$$

be the common radical of the even coefficient family. Equivalently $a\in P_0$ if and only if $W_0(a)=0$.

**Theorem.** For an even-dimensional RC witness with two-degree generation,

$$
\boxed{a\notin P_0\quad\Longrightarrow\quad
\sigma_{q-2}(a)\ge q.}
\tag{11}
$$

For $0\ne a\in P_0$, the previously proved lower bound $\sigma_{q-2}(a)\ge1$ remains available.

**Proof.** Put $k=q-1$ and choose $0\ne\Omega\in W_0(a)$. The first-contraction space of a nonzero k-form has dimension equal to its support dimension, which is at least k. By (8), $\sigma_{q-2}(a)\ge k$.

If equality held, $\Omega$ would have support of dimension exactly k. Thus $\Omega$ would be a volume form on a k-dimensional covector subspace U, and

$$
W_1(a)=\partial\Omega=\Lambda^{k-1}U.
$$

Its support has dimension k. Equation (10) requires support dimension at least $t=p+q-1>q-1=k$, since the even RC induction starts at $N\ge q+1$, hence $p\ge1$. This contradiction proves (11). $\square$

For cubic coefficients there is a stronger conclusion with no generation assumption. Since $D\in V$, equation (6) itself gives

$$
\boxed{q=3:\qquad
\sigma_1(a)\ge N-p=p+2
\quad\text{for every }0\ne a\in A.}
\tag{12}
$$

Thus in the cubic case this floor also applies on $P_0$. It follows directly from the lower gap and does not use any endpoint multiplicity selector.

## The minimum linear-action stratum

The equality case of (6) admits an actual coefficient-incidence description. Continue with $N=2p+q-1$ and $t=N-p$, and set

$$
Z_C=\{L\in\operatorname{Gr}(p,V):\overline C_L=0\}.
$$

Under the lower gap (1), the map

$$
L\longmapsto[\det L]\in\mathbb P(A)
\tag{12a}
$$

identifies $Z_C$ with the stratum $\sigma_1(a)=t$. To see this, equation (2) at $\ell=p$ gives a one-dimensional annihilator exactly when $\overline C_L=0$, and gives zero otherwise. Its generator is the nonzero cohomology class of $\det L$. Its intrinsic linear annihilator is exactly L by (6). Conversely any class with $\sigma_1(a)=t$ has an intrinsic annihilator of dimension p and arises this way. Both the Plücker class map and its inverse, the kernel of the constant-rank vector-action map, are regular on the indicated loci.

For fixed L, the condition $\overline C_L=0$ imposes exactly $\binom tq$ independent linear conditions on C. The universal incidence is the kernel bundle of the surjection onto $\Lambda^q(V/L)$ over $\operatorname{Gr}(p,V)$. Consequently, on a nonempty full-coefficient open,

$$
\boxed{\dim Z_C\le pt-\binom tq,}
\tag{12b}
$$

where a negative right side means $Z_C$ is empty. This open can be intersected with any nonempty RC open. This is a uniform coefficient-incidence bound, not a calculation at selected dimensions.

In the cubic family, $t=p+2$ and

$$
pt-\binom t3=\frac{p(p+2)(5-p)}6.
\tag{12c}
$$

This is less than t for every $p\ge4$. Combined with the absence of the next rank $t+1$ from (6a), it gives a stronger cubic repair criterion than the rank floor alone: on the stated generic C open,

$$
\boxed{q=3,\ p\ge4,\ \dim R\le p+4
\quad\Longrightarrow\quad
D|_R\text{ is injective for generic }D\in V.}
\tag{12d}
$$

Indeed the possible minimum-rank stratum in $\mathbb P(R)$ has dimension less than t by (12b). Every other nonzero class has vector-action rank at least $t+2$, strictly larger than $\dim\mathbb P(R)\le t+1$. The same projective incidence criterion therefore applies. For $p\ge6$, (12c) is negative, so even the minimum-rank stratum is absent. None of these statements bounds the B radical or proves full-column injectivity for every p.

## Consequence for the full actual radical

Fix an actual B and put $R=\ker(B:A\to A^*)$. The column is injective precisely when one actual D injects R. The projective incidence criterion in [cohomological-column.md](cohomological-column.md#repair-on-the-full-even-radical), combined with (11), strengthens its numerical sufficient condition to

$$
\boxed{\dim R\le q\text{ and }\dim P_0\le1
\quad\Longrightarrow\quad
D|_R\text{ is injective for generic actual D}.}
\tag{13}
$$

Indeed, outside $\mathbb P(P_0)$ each equation $Da=0$ has coefficient codimension at least q, while $\dim\mathbb P(R)\le q-1$. On the possible single projective point $\mathbb P(P_0)$ the equation has codimension at least one. The stratified incidence therefore has proper image in the D coefficient space.

For $q=3$, equation (12) gives the stronger sufficient condition, requiring only the lower gap,

$$
\boxed{\dim R\le N-p\quad\Longrightarrow\quad
D|_R\text{ is injective for generic }D\in V.}
\tag{14}
$$

Neither (13) nor (14) asserts that the actual B radical has the required dimension for every q,N. The exact identification of its generic dimension with the next odd endpoint remains in force.

## The residual tangent restriction

Choose B of maximal rank in its actual family, so the [literal radical-product theorem](frobenius-radical.md#product-constraint-at-maximal-coefficient-rank) gives $R^2=0$. Choose D with maximal rank on this fixed R, and set

$$
K=\ker(D|_R),\qquad I=D(R)\subseteq J^*,\qquad
J_0=I^\perp\subseteq J,
\qquad r=\dim R,\quad k_0=\dim K.
$$

The first normal equation for the actual linear family $D'|_R$ is

$$
\boxed{\Lambda^{q-2}V\,K\subseteq I,
\qquad KJ_0=0\text{ literally}.}
\tag{15}
$$

To obtain the first inclusion, split the source into K and a complement and the target into I and a complement. The zero-to-zero block of $D+tD'$ has first coefficient equal to the map induced by $D'|_K$ into $J^*/I$. A nonzero such block would increase rank over the function field of t, contradicting maximality. Hence it is zero for every actual coefficient direction $D'$. Pairing this conclusion with $J_0$ and using the perfect ambient pairing of degrees $2p+1$ and $q-2$ proves the literal product assertion.

In particular, every $0\ne a\in K$ satisfies

$$
\sigma_{q-2}(a)\le\dim I=r-k_0.
$$

The new rank floor therefore implies

$$
\boxed{K\not\subseteq P_0\quad\Longrightarrow\quad r-k_0\ge q,}
\tag{16}
$$

and, for cubic coefficients,

$$
\boxed{K\ne0\quad\Longrightarrow\quad r-k_0\ge N-p.}
\tag{17}
$$

These are restrictions on the full common image I of the residual, in addition to $R^2=0$ and $KJ_0=0$. They exclude low-rank residual configurations using the actual C cohomology. They do not exclude all larger configurations: a uniform bound on their rank strata, or another argument separating the whole radical, is still needed for all-dimensional propagation.
