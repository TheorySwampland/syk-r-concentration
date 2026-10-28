# Cartan rays in the universal coefficient homology

Date: 2026-10-28. Status: the multiplicity monotonicity and mixed-Casimir statements below are proved by the displayed arguments; independent review remains pending. They constrain a possible first-wall defect but do not prove its vanishing.

The unit [entry](../ENTRY.md) and [exact proposition](../input/39-syk-r-charge-concentration.md) were read in full. The inherited coefficient-degree vanishing range already includes $0\le m\le6p-7$ in the strict lower region for odd $q\ge5$, by [the matching Laplacian theorem](../../syk-r-charge-concentration/msg/matching-laplacian-coefficient-vanishing.md). A new low-degree computation would not improve that result. The contribution here is a uniform persistence constraint across all coefficient degrees, and a precise limitation of an extreme coefficient-channel argument. No finite parameter instance or numerical rank is used.

## Universal module and matching label

Let $q\ge3$ be odd, $N\ge2q$, $V=\mathbb C^N$, and

$$
S=\operatorname{Sym}((\Lambda^qV)^*),\qquad
\mathcal C=\sum_{|I|=q}c_Ie_I.
$$

Write $\mathcal H_m^p$ for universal cohomology in coefficient degree $m$ and physical degree $p$. In this note $p=q+1$ and

$$
r=N-q-1.
$$

The [incoming support theorem](universal-determinantal-support.md) proves that

$$
G=\operatorname{coker}\left[S(-1)\otimes V
\xrightarrow{\mathcal C\wedge-}S\otimes\Lambda^{q+1}V\right]
$$

is reflexive. The maximal-minor locus has exact codimension $\binom{N-1}{q}-N+1\ge5$. The actual universal module is a submodule

$$
\mathcal H^{q+1}=\ker\left[G\longrightarrow S(1)\otimes\Lambda^{2q+1}V\right],
$$

and is therefore torsion-free. In particular multiplication by every nonzero polynomial in $S$ is injective on this module. A nonzero polynomial class cannot disappear upon localization at the coefficient fraction field.

One can also retain reflexivity of the kernel: the image in the free target is torsion-free, and the depth lemma gives Serre's $S_2$ condition for the kernel of a map from the reflexive module $G$ to a free module. No high-depth conclusion about its dual is used.

For $m\ge1$, let

$$
H_m^{\rm match}=
\widetilde H_{m-1}\!\left(\mathcal M_q(qm+r);\mathbb C\right),
$$

where $\mathcal M_q(M)$ is the complete q-uniform matching complex on M labeled elements. Write $h_{m,\lambda}$ for the multiplicity of the Specht module $[\lambda]$ in this homology. The exact inherited [matching identification](../../syk-r-charge-concentration-2/work/universal-cycle-matching-complex.md) is

$$
\boxed{
(\mathcal H_m^{q+1})^*\otimes\det V
\cong\bigoplus_{\lambda_1\le N}
\mathbb S_{\lambda'}V^{\oplus h_{m,\lambda}}.}
\tag{1}
$$

It retains ordinary polynomial coefficient multiplicities through the apolar transpose. The width condition $\lambda_1\le N$ is essential.

## A multiplicity theorem along inserted q rows

For a partition $\lambda$, denote by $\lambda\sqcup(q^k)$ the partition obtained by inserting k additional rows of length q and sorting the rows.

**Theorem.** For every $m\ge1$, every $k\ge0$, and every partition $\lambda\vdash qm+r$ with $\lambda_1\le N$,

$$
\boxed{
h_{m+k,\,\lambda\sqcup(q^k)}\ge h_{m,\lambda}.}
\tag{2}
$$

The matching complex on the left has $q(m+k)+r$ vertices. Its width is $\max(\lambda_1,q)$, which remains at most N.

**Proof.** Put $\nu=\lambda'$ and pad $\nu$ to N parts. By (1), the corresponding isotypic component of $\mathcal H_m^{q+1}$ is

$$
\det V\otimes(\mathbb S_\nu V)^*.
$$

Its highest weight for the usual upper-triangular Borel is

$$
\gamma=(1-\nu_N,1-\nu_{N-1},\ldots,1-\nu_1).
$$

Choose the highest-weight coefficient coordinate

$$
t=c_{\{N-q+1,\ldots,N\}}\in S_1.
$$

It has weight $(0^{N-q},-1^q)$. Multiplication by $t^k$ sends highest-weight vectors of weight $\gamma$ to highest-weight vectors of weight $\gamma+k(0^{N-q},-1^q)$. It is injective on their whole multiplicity space because $\mathcal H^{q+1}$ is torsion-free. The resulting highest weight corresponds under (1) to

$$
\nu+(k^q).
$$

This is a partition, since k is added to its first q parts. Its transpose is exactly $\lambda\sqcup(q^k)$: only the number of columns of height q increases, by k. Thus the target multiplicity is at least the source multiplicity, proving (2). $\square$

The operation in (2) is not the ordinary inclusion of one matching complex into a larger one. It comes from multiplication in the actual coefficient module; after the transpose in (1), the associated chain operation runs in the opposite direction. No simplicial join with a single extra edge is claimed to induce it.

## First wall consequence

At the first uniform wall,

$$
N=3q+3,\qquad p=q+1,\qquad r=2q+2.
$$

Every constituent in (1) has $\lambda_1\ge r$. Indeed it occurs in $\operatorname{Sym}^m(\Lambda^qV)\otimes\Lambda^rV$, and exterior Pieri adds boxes in r distinct rows. Thus its transposed partition has at least r rows. In particular $\lambda_1>q$, so the width is exactly unchanged along (2).

If generic $H_C^{q+1}$ is nonzero, some homogeneous polynomial class survives, and hence some $h_{m,\lambda}>0$ with $\lambda_1\le N$. Equation (2) then forces a whole nondecreasing ray

$$
\lambda,\quad\lambda\sqcup(q),\quad
\lambda\sqcup(q^2),\quad\ldots
$$

of matching-homology constituents with the same bounded width. Conversely, a single nonzero constituent satisfying this width bound gives a nonzero universal class by (1), and torsion-freeness makes it a generic first-wall defect.

Consequently a uniform bound on the number of length-q rows among all width-at-most-N constituents in these matching groups would force first-wall vanishing. More generally, it would suffice to prove eventual disappearance along each of the insertion rays in (2). Such a bounded-row or ray-vanishing theorem is not proved here.

Finite generation of the coefficient module does not supply this bound. If a nonzero generator exists, ordinary multiplication produces exactly the persistent rays above. A stability theorem that keeps the homological degree fixed would also not directly address this direction, since both the matching degree and the number of vertices increase along the ray.

## Exact coefficient Cartan channel

The following computation identifies what the most concentrated coefficient representation does and does not control. Let $m\ge1$, $r\ge1$, and assume $q+r\le N$. Set

$$
\mathcal P_m=\mathbb S_{(m^q)}V\subset\operatorname{Sym}^m(\Lambda^qV).
$$

The exterior Pieri decomposition of $\mathcal P_m\otimes\Lambda^rV$ is multiplicity-free, with partitions

$$
\mu_a=((m+1)^a,m^{q-a},1^{r-a}),
\qquad0\le a\le\min(q,r).
$$

Let $\Omega$ be the mixed quadratic Casimir between the coefficient representation and $\Lambda^rV$, with normalization

$$
\Omega=\sum_{i,j}\rho_{\mathcal P_m}(E_{ij})
\otimes\rho_{\Lambda^r}(E_{ji}).
$$

Then on $\mathbb S_{\mu_a}V$,

$$
\boxed{\Omega=a(m+q+r-a)-qr.}
\tag{3}
$$

To prove (3), the r boxes of the vertical strip occupy the first a old rows and then the first $r-a$ new rows. The standard mixed-Casimir sum is $\sum_{t=1}^r(\lambda_{i_t}-i_t+t)$. The first a terms are m, while each remaining term is $a-q$. Their sum is (3). Since $m\ge1$ and $a\le\min(q,r)$, the minimum occurs at $a=0$ and equals $-qr$.

At the first wall, the inherited coarse global estimate is $\Omega\ge-r(N-r)=-r(q+1)$. Restricting the coefficient factor to $\mathcal P_m$ improves this by r. It does not remove the coefficient-degree term in the inherited affine Laplacian estimate and does not prove an all-degree gap.

## The total extreme type has another coefficient channel

For every $m\ge2$, $q\ge3$ odd, and $r\ge2$ with $q+r\le N$, the total partition

$$
\mu_0=(m^q,1^r)
$$

also occurs from a different coefficient representation. Namely,

$$
\lambda^{\rm alt}=(m^{q-2},(m-1)^2,1^2)
$$

occurs in $\operatorname{Sym}^m(\Lambda^qV)$. For m=2 this is the $\mathbb S_{(2^{q-2},1^4)}V$ summand of $\operatorname{Sym}^2(\Lambda^qV)$; it has the required symmetry because $q-(q-2)$ is even. For larger m, multiply a highest-weight vector of that summand by the $(m-2)$nd power of a highest vector of $\Lambda^qV$. The product is nonzero in the symmetric algebra and has the claimed weight.

Exterior Pieri now adds one box in each of the two rows of length $m-1$, and adds $r-2$ new rows of length one. This yields $\mu_0$ again. Thus the full total-isotypic component has at least two coefficient channels. A calculation confined to $\mathcal P_m$ cannot determine the whole component, and no assertion that the actual Laplacian preserves the coefficient-Cartan channel is made here.

This explains the unresolved step in trying to improve the inherited scalar spectral estimate through its extreme coefficient shape. Formula (3) is an exact compression constraint, but a full harmonic exclusion must retain the other coefficient channels and their actual coupling.

## Remaining obligation

The completed result is the matching multiplicity monotonicity (2), its fixed-width first-wall consequence, and the exact coefficient-channel analysis (3) with the explicit second channel. The preexisting low-degree vanishing range remains unchanged. No generic first-wall vanishing, all-degree matching width theorem, or complete RC parameter range is claimed.
