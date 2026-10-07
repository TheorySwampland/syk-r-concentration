# Pair socle bound from an exterior auxiliary complex

Date: 2026-10-08. Author: Lacia, `/root/jacobian_ideal_witness`, with the unfiltered degree estimate and lower-order coefficient corollary identified by `/root`. Contributor `/root/jacobian_ideal_witness/jacobian_obstruction_check` independently checked the degree estimate and supplied the sharper ideal-filtration argument, which the author then independently checked. Status: a conditional structural theorem for actual cohomology, with no new GCW witness or RC range. The focused checks preceded this source; they are not a whole-source review. No coefficient scan, numerical rank calculation, or external theorem is used. The Markdown style skill was applied.

## Statement

Let

$$
E=\Lambda(x_1,y_1,\ldots,x_K,y_K),\qquad
p_i=x_i y_i,\qquad I=(p_1,\ldots,p_K),
$$

and let $D\in I\cap E^q$ for $q=2h+1\ge5$ and $K\ge h+1$, so $q\le2K$. This allows the full degree-$q$ part of $I$, and in particular the paired family $D\in I^h\cap E^q$. Suppose its actual cohomology

$$
H_D=\ker(\mu_D)/\operatorname{im}(\mu_D)
$$

has GCW support in $[a,b]=[K-h,K+h]$. Define the pair socle in degree $r$ by

$$
\operatorname{Soc}_p(H_D)^r
=\bigcap_{i=1}^K
\ker\bigl(p_i:H_D^r\longrightarrow H_D^{r+2}\bigr).
$$

**Theorem.** If $h\ge3$, then $\operatorname{Soc}_p(H_D)^r=0$ for every $r<K$. If $h=2$, then $\operatorname{Soc}_p(H_D)^{K-2}=0$. Under the stronger paired hypothesis $D\in I^h\cap E^q$, every nonzero bottom class is detected by a product of $h-1$ distinct pair actions. Consequently the allowed lower-order family $I^{h-1}\cap E^{q-2}$ has zero common kernel on bottom cohomology.

More precisely, let

$$
R_m=\operatorname{span}\{p_T=\prod_{i\in T}p_i:|T|=m\}.
$$

For every $h\ge2$ one has

$$
\bigcap_{F\in R_m}
\ker\bigl(F:H_D^{K-h}\longrightarrow H_D^{K-h+2m}\bigr)=0.
\tag{1}
$$

Here $m=\lceil h/2\rceil$ is valid under $D\in I$, and the stronger $m=h-1$ is valid under $D\in I^h$. The latter target degree is $K+h-2$. This is simultaneous separation by the whole coefficient space. It does not assert that one coefficient, or one pair of coefficients, is injective on the whole bottom space. It also does not extend (1) to $R_h$.

## Exact auxiliary complex

Introduce odd exterior generators $\eta_1,\ldots,\eta_K$ of weight $q-2$, with the old generators having weight one, and write

$$
\mathcal B=E\otimes\Lambda(\eta_1,\ldots,\eta_K),
\qquad \delta=\sum_i\eta_i p_i.
$$

Both $D$ and $\delta$ have odd weight $q$, so multiplication by $D+\delta$ is a homogeneous square-zero differential. Since $D\in I$, choose odd $a_i\in E^{q-2}$ with $D=\sum_i p_i a_i$. The substitution

$$
\Phi|_E=\operatorname{id},\qquad \Phi(\eta_i)=\eta_i+a_i
$$

is an invertible weight-preserving exterior-algebra automorphism; its inverse uses the minus sign. Indeed all $a_i$ are odd and fixed by the substitution. Therefore

$$
\Phi\,\mu_\delta\,\Phi^{-1}=\mu_{\delta+D}.
\tag{2}
$$

The unperturbed complex factors into $K$ local complexes on $\Lambda(x_i,y_i,\eta_i)$ with differential multiplication by $\eta_i x_i y_i$. Its local cohomology has basis

$$
x_i,\ y_i,\ x_i y_i,\ \eta_i,\ \eta_i x_i,\ \eta_i y_i,
$$

of weights $1,1,2,q-2,q-1,q-1$. Tensoring the local complexes and using (2) gives the exact weighted Hilbert series

$$
\operatorname{Hilb}H(\mathcal B,\mu_{D+\delta};t)
=\bigl(2t+t^2+t^{q-2}+2t^{q-1}\bigr)^K.
\tag{3}
$$

In particular this cohomology vanishes in every total weight below $K$.

## Transfer to the actual old cohomology

Choose a homogeneous contraction $(\iota,\pi,s)$ of $(E,\mu_D)$ onto $H_D$, with $s$ of old exterior degree $-q$, and extend it over the auxiliary exterior algebra with the usual graded tensor signs. Regard $\mu_\delta$ as a perturbation. Each insertion of $\delta$ raises auxiliary degree by one, so the perturbation series is finite without any formality premise. Its transferred differential has terms

$$
\Delta_j=(-1)^{j-1}\pi\mu_\delta(s\mu_\delta)^{j-1}\iota,
\qquad j\ge1.
\tag{4}
$$

The overall signs depend on the contraction convention and do not affect the argument. The old exterior degree shift of $\Delta_j$ is

$$
d_j=2j-(j-1)q=2+(j-1)(2-q),
\tag{5}
$$

and its auxiliary degree shift is $j$. The first term is exactly the induced pair action $\sum_i\eta_i p_i$ on actual $H_D$.

Take $u\in\operatorname{Soc}_p(H_D)^r$ in auxiliary degree zero. Then $\Delta_1u=0$. For $j\ge2$, (5) is decreasing in $j$, so

$$
r+d_j\le r+4-q=r+3-2h.
\tag{6}
$$

If $h\ge3$ and $r\le K-1$, the right side is at most $K+2-2h<K-h=a$. Thus every higher term lands below the old cohomology support and vanishes. For $h=2$ and $r=K-2$, the same bound gives $r+4-q=K-3<a$.

In either case $u$ is a cycle for the entire transferred differential. Every term of (4) raises auxiliary degree, so no boundary has a nonzero auxiliary-degree-zero component. A nonzero $u$ would therefore define nonzero cohomology of total weight $r<K$. This contradicts (3), proving the theorem. The quintic degree $K-1$ is not covered: its second transfer term may land in the permitted old degree $K-2$.

For (1) with $m=\lceil h/2\rceil$, start with a nonzero bottom class and repeatedly apply some $p_i$ that does not annihilate the current class. For $h\ge3$, all intermediate degrees before the $m$th multiplication are

$$
K-h+2j<K,\qquad 0\le j<m,
$$

so the theorem permits every step. When $h=2$ there is only one step, and the quintic assertion applies. A nonzero product cannot repeat an index because $p_i^2=0$. The resulting product is an actual squarefree $p_T$ of degree $m$, as required.

## Ideal filtration refinement

Now assume $D\in I^h$. Choose the decomposition in (2) with every $a_i\in I^{h-1}\cap E^{q-2}$. We claim that a nonzero pair-socle class of degree $r$ cannot have a representative in $I^j$ when

$$
0\le j\le h-1,
\qquad r<\min(K+h-3,K+j).
\tag{7}
$$

Suppose such a class exists and choose a cycle representative $v\in I^j\cap E^r$. A homogeneous contraction can be chosen whose inclusion takes this class to $v$. The first inequality in (7) involving $r$ gives

$$
r+4-q<K-h,
$$

so the argument following (6) again shows that this class in auxiliary degree zero is closed for the full transferred differential and is not a boundary. Its image under the finite perturbation inclusion is a nonzero cohomology class of $(\mathcal B,\mu_{D+\delta})$, represented by

$$
z=v+\text{terms of positive auxiliary degree}.
$$

Conjugate this cycle by $\Phi^{-1}$ from (2), and let $w_0$ be the auxiliary-degree-zero component of $w=\Phi^{-1}(z)$. Every correction to $v$ in $w_0$ contains at least one $a_i$, because it arises by replacing all the auxiliary generators in a positive-degree term of $z$ by $-a_i$. Since $a_i\in I^{h-1}\subseteq I^j$, one has $w_0\in I^j\cap E^r$.

The differential $\mu_\delta$ raises auxiliary degree by exactly one. Hence its cycle condition in auxiliary degree one gives $p_iw_0=0$ for all $i$. The raw common annihilator $\operatorname{Ann}_E(I)$ is spanned by monomials with no empty pair. In exterior degree $r$ every such monomial has exactly $r-K$ full pairs. Therefore

$$
I^j\cap\operatorname{Ann}_E(I)\cap E^r=0
\qquad\text{when }r<K+j.
$$

This proves $w_0=0$.

There is also no surviving positive-auxiliary-degree class of this weight. The local basis used in (3) is homogeneous in auxiliary degree, and the smallest weight of a positive-auxiliary-degree class in its tensor product is

$$
(K-1)+(q-2)=K+2h-2.
$$

But (7) gives $r<K+h-3<K+2h-2$. Since $w$ has zero auxiliary-degree-zero component, its entire cohomology class is zero. This contradicts the nonzero class transported through the perturbation equivalence and (2), proving the claim.

Finally start with any nonzero bottom class and suppose a nonzero product of $j$ pair actions has been obtained. It has a representative in $I^j$ and degree

$$
r_j=K-h+2j.
$$

For $0\le j\le h-2$, one has $r_j<K+h-3$ and $r_j<K+j$. Thus (7) excludes a common pair annihilator and allows one more nonzero pair multiplication. After $h-1$ steps the resulting squarefree product is nonzero. This proves the stronger instance of (1).

## Allowed lower-order coefficient

Under $D\in I^h$, define the full paired lower-order coefficient space

$$
\mathcal A=I^{h-1}\cap E^{q-2}
=\operatorname{span}\{v p_T:v\in E^1,\ |T|=h-1\}.
$$

Then the actual induced maps satisfy

$$
\boxed{
\bigcap_{A\in\mathcal A}
\ker\bigl(A:H_D^{K-h}\longrightarrow H_D^{K+h-1}\bigr)=0.
}
\tag{8}
$$

To prove this, use the ordinary-vector case of the reviewed [weighted socle theorem](two-variable-weighted-socle.md), with its auxiliary truncation length $r=1$, its parameter $h$ replaced by the present $h-1$, and its $k=K$. Its support hypothesis is exactly the present GCW window. Its dimension threshold $K\ge h-1$ follows from the present assumption $K\ge h+1$. The theorem says that no nonzero class in degree $K+h-2$ is annihilated by all ordinary vectors.

Given nonzero $u\in H_D^{K-h}$, the sharp paired instance of (1) supplies $p_T$ with $|T|=h-1$ and

$$
0\ne p_Tu\in H_D^{K+h-2}.
$$

Some $v\in E^1$ therefore satisfies $v p_Tu\ne0$. The actual coefficient $A=v p_T$ lies in $\mathcal A$ and detects $u$, proving (8). The archived [complete weighted-socle review](two-variable-weighted-socle-review.md) was read in full; no new proof of its ordinary-vector statement is claimed here.

This detects each bottom class by some allowed $A$ that may depend on the class. It does not produce a single injective $A$, a successful mixed two-variable extension, or the additional compatibility with two chosen pair-polynomial primary coefficients.

## Sharp threshold and limitation

The center threshold in the $h\ge3$ socle theorem cannot be raised for this family. Every all-singleton vector in

$$
S=\bigotimes_{i=1}^K\langle x_i,y_i\rangle\subset E^K
$$

is annihilated by every $p_i$, and hence by $D\in I$. Every $D$-boundary lies in $I$, whereas $S\cap I=0$. Thus $S$ injects into $\operatorname{Soc}_p(H_D)^K$, giving at least $2^K$ central pair-socle classes.

GCW by itself does not force $R_h$ separation even at the bottom. Set $K=h+1$ and

$$
D=x_1p_2\cdots p_K\in I^h\cap E^{2K-1}.
$$

This $D$ is GCW: the required window is $[1,2K-1]$, multiplication sends $1$ to the nonzero $D$, and $Dy_1$ spans $E^{2K}$. The nonzero bottom class $[x_1]$ is killed by every $p_T$ with $|T|=h$. If $1\in T$, the product is literally zero; otherwise $p_Tx_1=D$ is a boundary. On the other hand, multiplying $[x_1]$ by any $h-1$ distinct pairs avoiding index one gives a nonzero class in degree $2h-1<q$, where no incoming boundary exists. Thus the paired $R_{h-1}$ conclusion is pointwise sharp. The generic short-range separation established in [pair-order recursion](pair-order-recursion.md) remains compatible with this example, and generic $R_h$ separation for arbitrary $K$ remains unresolved.

## Archive relation

The independent auxiliary construction preceded the archive comparison. The [cubic Jacobian ideal test](jacobian-ideal-witness.md), read in full, starts with a fixed cubic differential and demonstrates nonzero higher transfer for an inhomogeneous perturbation. Here the auxiliary complex is exactly homogeneous in the stated weights, the full cohomology of that complex is known by (2), and GCW of the old degree-$q$ differential is an explicit hypothesis. Higher transfer is retained and vanishes only on the degrees used in (6).

The [weighted socle theorem](two-variable-weighted-socle.md) and its [complete review](two-variable-weighted-socle-review.md) use polynomial auxiliaries for unrestricted vector actions. Their unrestricted coefficient separation does not imply the pair-restricted assertion (1); their ordinary-vector socle bound is the explicit accepted input used after (1) to prove (8). The [commuting-pair obstruction](novel-bridge.md), also read in full, concerns a different coefficient family with separate linear variables and fixed pair occupancy. None of these statements supplies the missing generic $R_h$ separation or the choice of two mixed coefficients needed by pair-order recursion. This note establishes the pair-socle theorem, sharp pointwise $R_{h-1}$ separation under $D\in I^h$, and allowed lower-order coefficient separation, with no concentration extension.
