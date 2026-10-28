# Total coefficient descent and its normal-depth obstruction

Date: 2026-10-28. Status: complete symbolic derivation; independent review pending. This note retains every normal layer of the actual rectangle operator. It identifies the full normal system with an exact filtered coefficient map, and gives full-width highest sources requiring an unbounded number of normal layers along the deeper coefficient boundary. It does not prove a nonzero kernel or full rectangle injectivity.

The source and target are the homogeneous coefficient spaces of [rectangle-coefficient-descent.md](rectangle-coefficient-descent.md). Put $p=n+1$, $0\le d\le n$, $e_{-1}=e_p=0$, and

$$
\mathcal T_{n,d}Q
=\sum_{r=0}^{d}\frac{E_r(e)}{\binom{2n}{r}}
[x^r]Q(e_j+x e_{j-1}),
\qquad E_r(e)=\sum_{a+b=r}e_ae_b.
\tag{1}
$$

Here $Q(g_0,\ldots,g_p)$ has coefficient degree $d$. Root weight is $\operatorname{wt}(g_j)=\operatorname{wt}(e_j)=j$. The map has coefficient degree shift $2$ and preserves root weight. Its restriction at $e_0=1$ is the actual fixed map $\Psi_p$, including the boundary $e_p=0$.

## The complete normal system as a Rees map

Fix root weight $w$. Let $S_w$ be the span of positive-index coefficient monomials

$$
g_\lambda=g_{\lambda_1}\cdots g_{\lambda_{L(\lambda)}},
\qquad
1\le\lambda_i\le p,\quad |\lambda|=w,\quad L(\lambda)\le n.
$$

Let $F_dS_w$ be the span with $L(\lambda)\le d$. Define $V_w$ and its length filtration in the same way using $e_1,\ldots,e_n$, with length at most $n+2$. These are symbolic coefficient spaces for arbitrary $n,w$; no particular matrix is evaluated.

For each source monomial, dehomogenize its actual image:

$$
A_w(g_\lambda)
=\left.\mathcal T_{n,L(\lambda)}g_\lambda\right|_{e_0=1}
=\sum_\mu A_{\mu\lambda}e_\mu.
\tag{2}
$$

Coefficient homogeneity implies

$$
A_w(F_dS_w)\subseteq F_{d+2}V_w,
\qquad
A_{\mu\lambda}=0\quad\text{if }L(\mu)>L(\lambda)+2.
\tag{3}
$$

There is no dependence on a larger source width in (2). The exact identity $\mathcal T(g_0R)=e_0\mathcal T(R)$ ensures that increasing the width only homogenizes the same map.

For $q=\sum_\lambda q_\lambda g_\lambda\in F_dS_w$, write its coefficient homogenization as

$$
\operatorname{hom}_d q
=\sum_\lambda q_\lambda g_0^{d-L(\lambda)}g_\lambda.
$$

Set $e_0=t$. The exact formula is

$$
\boxed{
\mathcal T_{n,d}(\operatorname{hom}_d q)
=\sum_\mu t^{d+2-L(\mu)}
\left(\sum_\lambda A_{\mu\lambda}q_\lambda\right)e_\mu.
}
\tag{4}
$$

Only nonnegative powers occur, by (3). To prove (4), apply (1) to a single monomial. Its image has coefficient degree $L(\lambda)+2$, so the coefficient of $e_\mu$ must have $e_0$ exponent $L(\lambda)+2-L(\mu)$. Multiplication by the homogenizing $g_0^{d-L(\lambda)}$ supplies the remaining power of $t$.

Consequently,

$$
\boxed{
\ker\mathcal T_{n,d}\big|_w
=\operatorname{hom}_d\bigl(\ker A_w\cap F_dS_w\bigr).
}
\tag{5}
$$

Equation (4) identifies the full normal equations (12) of [rectangle-coefficient-descent.md](rectangle-coefficient-descent.md#an-exact-normal-layer-system): the coefficient of $t^m$ is precisely the group of rows of $A_w$ with target length $d+2-m$. The lower-layer correction terms in that equation are required to obtain these rows. They cannot be discarded or replaced by a separate smaller symmetric source.

For the unhomogenized monomial columns, the same statement is the Laurent diagonal factorization

$$
T_w(t)
=\operatorname{diag}_{\mu}(t^{-L(\mu)})
A_w
\operatorname{diag}_{\lambda}(t^{L(\lambda)+2}).
\tag{6}
$$

Its entries are polynomials by (3), although the displayed factors use Laurent powers. For every $t\ne0$, the family is therefore only row and column rescaling of the fixed map. A generic-rank argument in this one boundary parameter provides no additional injectivity statement.

There is also an exact minimal-degree formulation. Put $K_w=\ker A_w$ and choose a basis $v_i$ adapted to the filtration $K_w\cap F_dS_w$. If $\delta_i$ is the first filtration degree of $v_i$, then the homogenized kernel over $\mathbb C[g_0]$ is free with generators

$$
\operatorname{hom}_{\delta_i}v_i.
\tag{7}
$$

Indeed, every homogeneous kernel vector of width $d$ dehomogenizes to a linear combination of those $v_i$ with $\delta_i\le d$, and its homogenization is the corresponding combination of $g_0^{d-\delta_i}\operatorname{hom}_{\delta_i}v_i$. In particular, full rectangle injectivity is equivalent to the absence of a nonzero coefficient relation of filtration degree at most $n$. This is a precise reformulation of the remaining bound, not a proof of it.

## A full-width source invisible to linearly many boundary layers

The deeper coefficient boundary used in the exact recurrence is

$$
J_k=(e_0,\ldots,e_{k-1}).
$$

The following examples concern the entire $J_k$-adic normal filtration. They do not claim equally large vanishing order along the single hyperplane $e_0=0$.

Let $n=d=2k\ge6$, $p=n+1$, and define

$$
H=g_1^2-\frac{2p}{p-1}g_0g_2,
\qquad Q=H^k.
\tag{8}
$$

Then $Q$ is a full-width source of coefficient degree $n$ and root weight $n$. It is not divisible by $g_0$, since $Q|_{g_0=0}=g_1^n$. Moreover, it is translation-highest. For

$$
\mathcal D_p=\sum_{j=1}^{p}(p-j+1)g_{j-1}\partial_{g_j},
$$

one has $\mathcal D_p(g_1^2)=2p g_0g_1$ and $\mathcal D_p(g_0g_2)=(p-1)g_0g_1$, proving $\mathcal D_pQ=0$.

After the actual substitution,

$$
H(e_j+xe_{j-1})
=e_1^2-\frac{2p}{p-1}e_0e_2
-\frac{2}{p-1}x e_0e_1+x^2e_0^2.
\tag{9}
$$

Since $k\ge3$, every coefficient on the right belongs to $J_k^2$. Hence every coefficient of $Q(e_j+xe_{j-1})$ belongs to $J_k^n$, and its top coefficient is

$$
[x^n]Q(e_j+xe_{j-1})=e_0^n.
$$

Modulo $J_k$, the moment numerators satisfy $E_r=0$ for $r<n=2k$ and $E_n=e_k^2$. Therefore the exact leading normal symbol is

$$
\boxed{
\operatorname{in}_{J_k}^{n}(\mathcal T_{n,n}Q)
=\frac{e_k^2e_0^n}{\binom{2n}{n}}\ne0.
}
\tag{10}
$$

In (10), $e_0$ denotes its degree-one class in the associated graded ring of $J_k$. Thus the output has exactly normal order $n$. Every layer of order below $n$ vanishes even though the source is highest, has the full width $n$, and has no common $g_0$ factor. Its actual image is nonzero, as the displayed symbol proves directly.

## The odd full-width version

The same phenomenon occurs for every odd $n=2k+1\ge9$. Set $p=n+1$ and retain $H$ from (8). Define the highest cubic

$$
C=g_1^3-\frac{3p}{p-1}g_0g_1g_2
+\frac{3p^2}{(p-1)(p-2)}g_0^2g_3,
\qquad Q=H^{k-1}C.
\tag{11}
$$

Applying $\mathcal D_p$ to the three terms of $C$ cancels the $g_0g_1^2$ and $g_0^2g_2$ coefficients, so $\mathcal D_pC=0$. Again $Q$ has coefficient degree and root weight $n$, and $Q|_{g_0=0}=g_1^n$.

Now $k\ge4$, so all coefficients of the substituted $H$ and $C$ belong to $J_k^2$ and $J_k^3$, respectively. All coefficients of the substituted $Q$ therefore belong to $J_k^n$. Its two highest appended-root coefficients are

$$
[x^n]Q=e_0^n,
\qquad
[x^{n-1}]Q=-\frac{n}{p-1}e_0^{n-1}e_1
=-e_0^{n-1}e_1.
\tag{12}
$$

For the second identity, the next-to-top coefficient of $H$ is $-2e_0e_1/(p-1)$, and that of $C$ is $-3e_0^2e_1/(p-1)$. In the product the numerator is $2(k-1)+3=n$.

Modulo $J_k$, the only relevant moments are $E_{n-1}=e_k^2$ and $E_n=2e_ke_{k+1}$. Consequently,

$$
\boxed{
\operatorname{in}_{J_k}^{n}(\mathcal T_{n,n}Q)
=-\frac{e_k^2e_0^{n-1}e_1}{\binom{2n}{n-1}}
+\frac{2e_ke_{k+1}e_0^n}{\binom{2n}{n}}
\ne0.
}
\tag{13}
$$

The two distinct monomials cannot cancel. This again gives exact normal order $n$ for a $g_0$-free highest source of full width.

## Consequence for a total descent proof

Equations (4)--(7) keep all single-hyperplane normal layers and the actual coefficient relation between them. They show that the desired induction needs a bound on the least coefficient degree of a relation of the fixed filtered map; deforming $e_0$ does not create an independent map with easier generic rank.

Equations (10) and (13) rule out a width-independent truncation of the deeper coefficient-boundary recurrence as a means of forcing $g_0$-divisibility. The required normal depth can grow at least linearly with the full width, even on highest sources. These examples are detected sources, not counterexamples to rectangle injectivity. They do not obstruct an argument using every normal layer or an additional invariant controlling those layers.

No complete induction, invariant kernel ideal, or nonzero actual kernel has been obtained. The precise unresolved statement is still that the actual filtered coefficient map has no relation in source width $d\le n$, especially $d=n$. All derivations above are uniform in symbolic $n$ and use no finite physical matrix, numerical rank, or parameter enumeration.
