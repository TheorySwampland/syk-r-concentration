# Diagonal singleton primitive injection

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform injection theorem for every nonzero singleton sector of the diagonal coefficient family, and a reduction of its constant infinity radical to the paired sector. The proof is complete below and awaits independent review. It does not assert injection on the remaining paired sector or nondegeneracy of the entire secondary pencil.

The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement

Use the notation of the [primitive moment-map theorem](20261025-fixed-column-primitive-moment-map.md). Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,\quad L=\sum_i z_i,\quad D=L^s.
\tag{1}
$$

Allow the coefficient to range over the entire diagonal space

$$
\alpha\in (T_n)_{s+1},\qquad
T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2).
\tag{2}
$$

The actual primitive multiplication factor is

$$
C_\alpha:\Lambda^{2s}W/\mathbb CL^s\longrightarrow P_W^{2s+4},
\qquad
\alpha u=L^s b+L^{s-1}C_\alpha(u).
\tag{3}
$$

There is a nonempty Zariski-open subset of (2) on which (3) is injective on every nonzero singleton sector simultaneously. Consequently

$$
\boxed{
\ker C_\alpha\subset (T_n)_s/\mathbb CL^s,
\qquad
\dim\ker C_\alpha\le\binom{3s+3}{s}-1.
}
\tag{4}
$$

Here a singleton sector specifies the pair indices occupied by exactly one of $e_i,f_i$, together with those choices. Exterior degree $2s$ makes their number even. The claim includes every positive number $2a$, $1\le a\le s$.

For a real diagonal coefficient in the same open, every constant vector in the common radical of the infinity pencil is itself paired modulo the scalar:

$$
\boxed{
(v\alpha)M(v\alpha)u=0\ \text{for every }v\in W
\quad\Longrightarrow\quad
[u]\in (T_n)_s/\mathbb CL^s,
}
\tag{5}
$$

where $M=(L^s:\Lambda^{2s+3}W\to\Lambda^{4s+3}W)^{-1}$. Thus the whole infinity radical, including a possible nonzero primitive image, has the same smaller source space. The power specialization $\alpha=A^{s+1}$ need not belong to the open in (4).

## Boolean sector

Fix $2a$ singleton indices, with $a\ge1$. Put

$$
j=s-a,\qquad m=n-2a=s+2j+3,\qquad k=j+2.
\tag{6}
$$

The remaining paired source is $(T_m)_j$. Restriction of (2) to the neutral indices is surjective onto $(T_m)_{s+1}$; terms using a singleton index vanish on this source. The kernel condition in (3) becomes

$$
\alpha u\in L_m^s(T_m)_{j+1},
\qquad L_m=\sum_{i=1}^m z_i.
\tag{7}
$$

For $d\le m/2$, let $\mathcal P_d\subset(T_m)_d$ be the kernel of the squarefree lowering operator $\sum_i\partial_i$. Boolean Lefschetz decomposition gives

$$
(T_m)_j=\bigoplus_{e=0}^j L_m^{j-e}\mathcal P_e,
\qquad
\dim\mathcal P_d=\binom md-\binom m{d-1}.
\tag{8}
$$

Each $\mathcal P_d$ is the irreducible symmetric-group module with partition $(m-d,d)$, and the summands in (8) are pairwise inequivalent. This standard harmonic realization is described in [Filmus–Mossel, §9.1](https://yuvalfilmus.cs.technion.ac.il/Papers/2slice.pdf#page=40).

Since $m-(j+s+1)=j+2=k$, the target quotient in (7) has only the last primitive summand:

$$
\frac{(T_m)_{j+s+1}}{L_m^s(T_m)_{j+1}}
\simeq L_m^{s-1}\mathcal P_k.
\tag{9}
$$

Equivalently, perfect top-degree pairing identifies its dual with $\mathcal P_k\subset(T_m)_k$. Indeed, $L_m^s\mathcal P_k=0$, because the corresponding string has length $m-2k=s-1$.

Restrict the neutral coefficient further to the irreducible space

$$
\mathcal A=L_m^{a-1}\mathcal P_k\subset(T_m)_{s+1}.
\tag{10}
$$

This is an injective Lefschetz image: $a-1\le s-1=m-2k$. Its dimension equals that of the target in (9). The resulting trilinear tensor is

$$
(h,u,p)\longmapsto
\operatorname{top}_{T_m}(L_m^{a-1}hup),
\qquad h,p\in\mathcal P_k,\quad u\in(T_m)_j.
\tag{11}
$$

## Nonzero coupling

Every source summand in (8) couples nontrivially in (11). Here is a direct construction that also treats odd $e$.

Fix $0\le e\le j$ and write $e=2v+\varepsilon$, $\varepsilon\in\{0,1\}$. Construct harmonic forms $h,p$ of degree $k$ and $g$ of degree $e$ on disjoint variable blocks as follows.

* Use $k-v-\varepsilon$ two-variable blocks shared by $h,p$.
* Use $v$ two-variable blocks shared by $h,g$ and $v$ shared by $p,g$.
* When $\varepsilon=1$, use one three-variable block shared by all three forms.

On a two-variable block with coordinates $x,y$, put $x-y$ in each of its two indicated slots. Its contribution to their product is $-2xy$. On the three-variable block with coordinates $x,y,z$, put $x-y$ in the $h$ and $g$ slots and $x-z$ in the $p$ slot. Its contribution is

$$
(x-y)^2(x-z)=2xyz
\quad\text{in }\mathbb C[x,y,z]/(x^2,y^2,z^2).
\tag{12}
$$

All factors within a slot have disjoint support and are harmonic, so their product is harmonic. The construction uses exactly $2k+e$ variables, with

$$
m-(2k+e)=s-1-e\ge0.
$$

Its product $hgp$ is a nonzero scalar multiple of the product of all used variables. Therefore

$$
\operatorname{top}_{T_m}
\bigl(L_m^{a-1}h\,L_m^{j-e}g\,p\bigr)
=\operatorname{top}_{T_m}(L_m^{s-1-e}hgp)\ne0.
\tag{13}
$$

The number of blocks is nonnegative because $k=j+2>e$. This proves the claimed activity of every source summand without any coefficient enumeration.

## Rank-stratum estimate

Set

$$
b=\binom mj,\qquad
c=\binom m{j+2}-\binom m{j+1}.
\tag{14}
$$

Give (11) invariant Hermitian metrics for the finite group $S_m$. By (13), every irreducible source Gram block is positive. Rescale the metric on those pairwise inequivalent blocks to make the source Gram the identity. The coefficient and target are irreducible of the same dimension $c$, so Schur's lemma and the total trace give

$$
G_{\rm source}=I,
\qquad G_{\rm coefficient}=\frac bc I,
\qquad G_{\rm target}=\frac bc I.
\tag{15}
$$

For a smooth conic stratum $Y\subset(T_m)_j\setminus\{0\}$ whose coefficient-to-target maps have rank $r$, differentiation of a local kernel section makes the tensor vanish on the product of the tangent space, coefficient kernel, and target left kernel. The three commuting slot projections then give the same trace estimate as in [primitive row injection](primitive-row-compatibility-injection.md#row-gram-estimate):

$$
\dim Y\le\frac{2b}{c}\,r.
\tag{16}
$$

The exact dimension ratio is

$$
\frac cb
=\frac{s(s+j+3)}{(j+1)(j+2)}\ge2,
\tag{17}
$$

because $s\ge j+1$ and the numerator increases with $s$. Equality occurs at $s=j+1$, that is, $a=1$.

The equality case is sufficient. Projectivizing the conic stratum reduces its dimension by one. For a fixed nonzero source, vanishing imposes $r$ independent coefficient conditions, while its projective rank stratum has dimension at most $r-1$ by (16). Thus the bad-coefficient incidence has dimension at most $c-1$. A finite smooth rank stratification and projection over the projective source space prove generic injection for (10). This proves generic injection for the entire neutral coefficient space as well.

Each singleton sector therefore has a nonempty good open in the original diagonal space (2). There are finitely many sectors for each $s$, and their restriction maps are surjective. Their good opens intersect in that same irreducible coefficient space. The maps preserve the sectors, so this proves (4) simultaneously, including all singleton orientations.

## Infinity radical

Take a real diagonal coefficient in this open. Let $S_\alpha=C_\alpha(\Lambda^{2s}W/\mathbb CL^s)\subset P_W^{2s+4}$, and let $J$ be the invariant symmetric primitive pairing. The exact [moment-map identity](20261025-fixed-column-primitive-moment-map.md#common-radical) says that an infinity-radical vector has image $p=C_\alpha(u)$ satisfying

$$
\rho(\mathfrak{sp}(W))p\subset S_\alpha^{\perp_J}.
\tag{18}
$$

The product group $G=\prod_i\operatorname{SL}(\langle e_i,f_i\rangle)$ fixes both $L$ and $\alpha$, hence preserves $S_\alpha$. For a real diagonal coefficient, the compact real structure fixes the map $C_\alpha$, and the even primitive pairing is definite up to its fixed overall sign on the corresponding real locus. Consequently $J|_{S_\alpha}$ is nondegenerate, as established in the [diagonal reduction](20261025-fixed-column-primitive-moment-map.md#diagonal-coefficient).

For $g\in\operatorname{Lie}(G)$, equation (18) puts $\rho(g)p$ in both $S_\alpha$ and its orthogonal complement. Thus $G$ fixes $p$. The fixed forms are exactly the paired forms, since a singleton in any pair transforms in its nontrivial two-dimensional representation. Hence $p$ is paired. The injection already proved on every other sector forces every nonzero-singleton component of $u$ to vanish. This proves (5).

All rank conditions used in (4) are defined over the reals. Their nonempty complex open has real points and meets every real Euclidean open. This permits simultaneous use of (4), (5), and any further nonempty rank-open condition in the same diagonal coefficient space.

## Remaining condition

The all-paired component is intentionally retained. On it the coefficient and target dimensions no longer give the same favorable bound, and the single-power family has a known nonzero kernel. The significance of (5) is that actual constant-kernel tests in the odd coefficient need only eliminate a space of dimension at most $\binom{3s+3}{s}-1$, while its independent singleton orientations remain available as coefficient directions. No claim about polynomial kernel sections of positive degree follows from this note.
