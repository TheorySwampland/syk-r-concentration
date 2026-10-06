# Weighted socle and separation by the odd coefficient family

Date: 2026-10-06. Author: Lacia, `/root/generic_obstruction`. Contributor `/root/generic_obstruction/conormal_factor` checked the weighted polynomial deformation, transfer degree, threshold, dual generation, and maximal-vector-product argument. The author and contributor are not uninvolved reviewers. Status: complete analytic source, awaiting fresh whole-source review. No differential matrix, rank trial, or certificate replay was performed. The Markdown style skill is applied.

This note proves that, above an explicit dimension threshold, the actual odd coefficient family has zero common kernel on the old bottom cohomology. It does not prove that one coefficient is injective, nor that a successful mixed two-variable extension exists. The proof extends the accepted universal-polynomial argument for strong ordinary principal blocks to the wider weighted support interval needed by auxiliary induction.

## Statement

Work over a field of characteristic zero. Let

$$
q=2h+3,\qquad 1\le r\le h+1,\qquad \dim X=s=2k,
$$

$$
A=\mathbb C[t]/(t^r)\otimes\Lambda X,\quad |t|=2,
\qquad \delta=\sum_{j=0}^{r-1}t^j A_{q-2j},
\quad A_{q-2j}\in\Lambda^{q-2j}X.
$$

Let $H=H(A,\mu_\delta)$ and suppose the actual cohomology, with incoming boundaries retained, satisfies

$$
\operatorname{supp}H\subseteq[\ell,\ell+q-1],
\qquad \ell=k-h+r-2.
\tag{1}
$$

The vector socle is the simultaneous kernel of all $x\in X$ acting on $H$. Under (1), its degrees lie in

$$
\{\ell+q-2,\ell+q-1\}\ \cup\ \{s,s+2,\ldots,s+2r-2\}.
\tag{2}
$$

In particular, if

$$
s\ge2(h+r-1),
\tag{3}
$$

the vector socle is confined to the top two degrees. Then $H$ is generated as a $\Lambda X$-module by $H^\ell\oplus H^{\ell+1}$, and

$$
\boxed{\ \bigcap_{E\in\Lambda^{q-2}X}
\ker\bigl(\mu_E:H^\ell\longrightarrow H^{\ell+q-2}\bigr)=0.\ }
\tag{4}
$$

Consequently (4) also holds when $E$ ranges over the full allowed weighted space $A^{q-2}$. Condition (3) is automatic for every required $r$ if $s\ge4h$. For $r=1$ it holds whenever $s\ge2h$; in the cubic case it imposes no positive-dimension restriction.

## Universal polynomial complex

Choose a basis $e_1,\ldots,e_s$ of $X$ and let $S=\mathbb C[z_1,\ldots,z_s]$ with $|z_i|=q-1$. On $S\otimes A$ use multiplication by

$$
\mathcal D=\delta+\sum_i z_i e_i.
$$

All terms are odd of total degree $q$, so this differential squares to zero. Define the even elements

$$
\eta_i=\sum_{j=0}^{r-1}\frac{t^j\iota_i A_{q-2j}}{q-2j}.
$$

The substitution fixing $A$ and taking $z_i$ to $z_i+\eta_i$ is a homogeneous algebra automorphism, with inverse $z_i\mapsto z_i-\eta_i$. Euler contraction gives $\sum_i e_i\eta_i=\delta$, so it conjugates the ordinary exterior Koszul differential $\sum_i z_i e_i$ to $\mathcal D$.

The ordinary Koszul complex has homology $R_r\otimes\operatorname{vol}_X$ in top exterior degree, with every $z_i$ acting by zero. Each $\eta_i$ has exterior degree at least two, because $q-2j\ge3$. It therefore kills $\operatorname{vol}_X$. The conjugated homology still has every $z_i$ acting by zero and is supported exactly in the internal degrees

$$
s,s+2,\ldots,s+2r-2.
\tag{5}
$$

This is an assertion about the actual polynomial complex over $A$. It neither assumes formality over $R_r$ nor replaces the exterior actions by freely chosen matrices.

## Transfer and vector socle

Choose any normalized homogeneous contraction of the finite-dimensional $\mathbb C$-complex $(A,\mu_\delta)$ onto $H$. Its homotopy has degree $-q$. It need not be $R_r$-linear. Transfer the perturbation $\sum_i z_i e_i$ through this contraction.

A term with $n$ vector insertions and $n-1$ homotopies changes the old $A$-degree by

$$
n-q(n-1)=q-n(q-1).
\tag{6}
$$

The transfer is polynomial: each insertion-homotopy pair lowers old degree by $q-1>0$, so its series terminates on the finite graded space. Its linear term is $\sum_i z_i\mu_{e_i}$ on cohomology. Its quadratic term lowers old degree by $q-2$, hence can start only in $H^{\ell+q-2}$ or $H^{\ell+q-1}$. Terms with $n\ge3$ do not fit the band (1) and vanish. Every entry of the transferred differential belongs to the ideal $(z_1,\ldots,z_s)$.

Let $0\ne u\in H^p$ be vector socle with $p\le\ell+q-3$. As a constant polynomial element, $u$ is killed by the linear term, and no quadratic or higher term can start in its degree. Thus it is a transferred cycle. It is not a transferred boundary, because all boundaries have coefficients in $(z_1,\ldots,z_s)$. The transfer preserves the internal grading, so (5) forces $p\in\{s,s+2,\ldots,s+2r-2\}$. This proves (2).

Under (3),

$$
p\le\ell+q-3=k+h+r-2\le2k-1=s-1.
$$

This excludes every degree in (5). Hence the vector socle occurs only in the top two degrees, as claimed.

## Generation and odd-coefficient separation

The coefficient of $t^{r-1}\operatorname{vol}_X$ gives $H$ a perfect pairing of top degree

$$
\nu=s+2r-2=2\ell+q-1.
$$

It is compatible with all vector actions, up to their usual graded sign. The annihilator of $XH$ is therefore the vector socle. Consequently the degreewise dual of $H/XH$ is vector socle in complementary degrees. Confinement of the socle to the top two degrees puts $H/XH$ in degrees $\ell,\ell+1$. Graded Nakayama over the finite exterior algebra proves generation by those two degrees.

For (4), there is also a direct argument that needs no use of this generation statement. Fix $0\ne u\in H^\ell$ and choose a nonzero product of basis vectors acting on $u$ of maximal possible length. Its image is annihilated by every basis vector, hence belongs to vector socle. Its length must be at least $q-2$. The first $q-2$ factors in that nonzero product already act nontrivially on $u$. Their exterior product is an actual element $E\in\Lambda^{q-2}X$ with $Eu\ne0$. This proves (4).

The quantified conclusion is that each nonzero $u$ is detected by some actual $E$, which may depend on $u$. It does not exchange these quantifiers to produce one $E$ detecting all nonzero $u$.

## Threshold and induction scope

The socle threshold cannot uniformly be reduced by two under hypothesis (1). Take $r=2$, $h\ge1$, $k=h$, and $\delta=0$. Then $s=2h$, $\ell=0$, and the top degree of $A$ is $2h+2=q-1<q$, so the actual differential is necessarily zero. Its cohomology is supported in the required band $[0,q-1]$, but $\operatorname{vol}_X$ is vector socle in degree $2h=\ell+q-3$. This tests the socle assertion only; it does not claim failure of (4) for that example.

For the exact two-variable extension $\delta+xB+yC+xyE$, (4) rules out a class killed by every possible odd coefficient. It supplies neither a dimension bound for the loci of classes with small evaluation rank nor control of the actual secondary operation $\pi(BHC-CHB)i$. Those are still needed to establish nonemptiness of the injective bottom-stack open. In particular, no new concentration dimension and no uniform induction theorem follows from this source alone.

## Source binding

The following complete sources and reviews were read. The ordinary level theorem supplies the earlier polynomial-complex method; the weighted normal form and the wider-band analysis were proved explicitly above. The exact induction source and review supply the application context and the cohomology pairing convention.

| Source or review | SHA-256 |
| --- | --- |
| `input/upstream/work/all-q-level-primary-critical.md` | `ad549f7f107770d1662d14f1ea5c55e03a79cf76f795dc1e02fc5b909e5b74cf` |
| `input/upstream/work/all-q-level-primary-critical-independent-review.md` | `5dc96f4c1e9ab8a5147b97d5c010244a1b05cc86d2aebc17b454add082288fa0` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |

An uninvolved whole-source review remains required before promoting the new statements.
