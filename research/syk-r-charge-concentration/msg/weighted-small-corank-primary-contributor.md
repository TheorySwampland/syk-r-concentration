# Weighted small-corank primary and strong odd restriction

Date: 2026-10-07. Author: Lacia, `/root/primary_deformation/weighted_pencil`. Contributor `/root/primary_deformation/weighted_pencil/strong_socle` derived the transferred-$t$ socle argument; its child `/root/primary_deformation/weighted_pencil/strong_socle/counterexample` supplied the small-degree monomial-rank argument. The author checked both arguments while integrating them. Status: analytic contributor note, not an independent review or accepted result. The root entry was read in full. The Markdown style skill is applied. No physical rank trial, certificate replay, input or aggregate edit, or commit was performed.

The general small-corank mechanism is valid in the actual weighted algebra. A strong odd restriction makes an entire family of actual primaries independent of the old deformation, and restriction theory supplies a quantitative evaluation bound. Strongness and a sufficiently small one-extension endpoint remain separate existence premises. Strongness can itself be ruled out by a central parity obstruction. A further socle argument proves qualitative coefficient separation in more weighted cases than the quantitative restriction bound covers, but supplies no new endpoint witness.

## Actual strong restriction

Work over an algebraically closed field of characteristic zero. Fix

$$
q=2h+3,\qquad 1\le r\le h+1,\qquad s=2k,
\qquad \ell=k-h+r-2.
$$

Put

$$
\mathcal B=R_r\otimes\Lambda V,\qquad R_r=\mathbf k[t]/(t^r),
\qquad |t|=2,\quad \dim V=N=s-1,
$$

and let $D\in\mathcal B^q$ be an actual weighted coefficient tuple. Its Frobenius top degree is

$$
\nu=N+2r-2=2\ell+q-2.
$$

Assume the strong odd support condition

$$
\operatorname{supp}H_D\subseteq[\ell,\ell+q-2].
\tag{1}
$$

Adjoin $z$ of degree one, write $z$ on the left, and take an arbitrary actual coefficient $A\in\mathcal B^{q-1}$:

$$
\mathcal A=\mathcal B\otimes\Lambda(z),\qquad \delta=D+zA.
\tag{2}
$$

The ordinary incoming-aware cone sequence reads

$$
H_D^{p-q}\xrightarrow{A}H_D^{p-1}
\longrightarrow H_\delta^p\longrightarrow H_D^p
\xrightarrow{A}H_D^{p+q-1}.
\tag{3}
$$

Every displayed $A$-action is zero on $H_D$: its degree $q-1$ exceeds the width $q-2$ in (1). Thus

$$
0\longrightarrow zH_D^{p-1}\longrightarrow H_\delta^p
\longrightarrow H_D^p\longrightarrow0.
\tag{4}
$$

This does not assert a canonical splitting in the middle degrees. It does give canonical endpoint identifications

$$
U:=H_\delta^\ell\simeq H_D^\ell,
\qquad H_\delta^{\ell+q-1}\simeq zH_D^{\ell+q-2},
\tag{5}
$$

and the good even support interval $[\ell,\ell+q-1]$ for every $A$.

For every actual $E\in\mathcal B^{q-2}$, the primary coefficient $C=zE\in\mathcal A^{q-1}$ acts in (5) as

$$
\mu_{zE}:U\longrightarrow zH_D^{\ell+q-2},
\qquad a\longmapsto z(Ea).
\tag{6}
$$

Indeed a cycle lift has the form $a+zb$ with $Da=0$ and $Db=Aa$, and $(zE)(a+zb)=zEa$. This identity is independent of $A$, the chosen primitive, and any choice of a contraction. The family is the full weighted family $E=\sum_{j<r}t^jE_{q-2-2j}$, not just pure exterior forms or unrelated matrices.

## Small endpoint criterion

Fix another actual primary $B\in\mathcal A^{q-1}$, and adjoin $x$:

$$
\Gamma=\delta+xB.
$$

Since $H_\delta^{<\ell}=0$, the bottom cone sequence has no cokernel contribution and gives

$$
H_\Gamma^\ell\simeq K_B:=\ker\bigl(\mu_B:H_\delta^\ell\to H_\delta^{\ell+q-1}\bigr).
\tag{7}
$$

Consequently the one-extension bottom cohomology is exactly the primary corank, with all incoming boundaries retained.

Suppose a family $Q\subseteq\mathcal B^{q-2}$ has the uniform evaluation bound

$$
\operatorname{rank}\bigl(Q\to H_D^{\ell+q-2},\ E\mapsto Ea\bigr)\ge e_0>0
\quad(0\ne a\in K_B),
\qquad \dim K_B\le e_0.
\tag{8}
$$

Then a nonempty open of $E\in Q$ makes $(\mu_B,\mu_{zE})$ jointly injective. For a fixed projective class $[a]\in\mathbb P(K_B)$, the coefficients killing $a$ form a linear subspace of codimension at least $e_0$. Their incidence has dimension at most

$$
\dim Q+\dim K_B-1-e_0<\dim Q.
$$

Projectivity makes its coefficient image closed, proving the assertion. For $K_B=0$ no additional coefficient is needed. For $\dim K_B=1$, the required hypothesis is exactly that the actual family $Q$ does not annihilate that line identically.

The existing multivector restriction theorem, applied to the odd base of dimension $N=s-1$, supplies

$$
\operatorname{rank}\bigl(\Lambda^{q-2}V\to H_D^{\ell+q-2},\ E\mapsto Ea\bigr)
\ge e:=N-\ell-q+3=s-\ell-q+2=\ell-2r+3.
\tag{9}
$$

Thus a sufficient quantitative condition is

$$
\boxed{\quad \dim H_\Gamma^\ell\le\ell-2r+3>0.\quad}
\tag{10}
$$

This uses pure exterior coefficients, already contained in the allowed weighted space. It presumes no injectivity of multiplication by $t$.

The resulting two-primary pair closes the exact two-variable extension criterion with any actual odd coefficient, including zero, because its common primary kernel is zero. No secondary operation has been replaced by a freely chosen map or silently omitted from a nonzero kernel.

The same argument works in the full coefficient space. Strongness of the restriction to $\mathcal B$ is open; the inequality $h_\Gamma^\ell\le e$ is open by semicontinuity of the original polynomial complexes. The coordinate projections defining the restriction are surjective. If these two opens are individually nonempty, their pullbacks intersect in the irreducible full space of weighted degree-$q$ forms on $V\oplus\langle z,x\rangle$. Therefore the small endpoint witness need not initially possess the strong displayed restriction. This is an intersection argument conditional on both nonemptiness assertions, not a proof of either one.

## Necessary parity for strongness

Let $a=\ell-1$. The two degrees $a$ and $a+q$ are complementary under the odd-base Frobenius pairing. Define the chain Hilbert function

$$
b_j=\dim\mathcal B^j=\sum_{i=0}^{r-1}\binom N{j-2i},
$$

with the binomial coefficient zero outside its usual range. Under (1), exactness in every degree below $\ell$ forces the central differential rank to be

$$
\operatorname{rank}(\mu_D:\mathcal B^a\to\mathcal B^{a+q})
=R_a:=\sum_{j\ge0}(-1)^j b_{a-jq}.
\tag{11}
$$

The sum is finite. In Frobenius coordinates this square map is represented by the bilinear form $(u,v)\mapsto\operatorname{tr}(Duv)$, which has symmetry $(-1)^a$. Hence

$$
\boxed{\quad \ell\text{ even }\Longrightarrow R_{\ell-1}\text{ even is necessary for (1).}\quad}
\tag{12}
$$

If the parity fails, every actual tuple fails strongness. In particular $\ell=2$ is impossible: $R_1=b_1=N$ is odd. In general this parity depends on $q,r,N$; no assertion is made that it is the only obstruction to strongness.

The even-base primary pairing on $U$ instead has symmetry $(-1)^\ell$. Thus when $\ell$ and $\dim U$ are both odd, every individual primary has positive odd corank, and corank one is the first possible target. The two distinct parity statements must not be conflated.

## Exact common-radical test

Let $Z=\ker(\mu_D:\mathcal B^\ell\to\mathcal B^{\ell+q})$ and $U=Z/D\mathcal B^{\ell-q}$. The entire weighted coefficient family separates $U$ exactly when the following implication holds:

$$
a\in Z,\qquad aZ=0\text{ literally in }\mathcal B^{2\ell}
\quad\Longrightarrow\quad a\in D\mathcal B^{\ell-q}.
\tag{13}
$$

For a proof, perfect cohomology duality identifies $[Ea]=0$ in the top cohomology group with $\operatorname{tr}(Eab)=0$ for every $b\in Z$. As $E$ ranges over all of $\mathcal B^{q-2}$, perfect chain duality then makes this equivalent to $ab=0$ for every $b$. Products of cycles do not change when a representative is altered by a $D$-boundary: $(Dc)b=\pm c(Db)=0$ literally. Hence (13) is well-defined.

This is a direct Frobenius reformulation. The archived adjacent-primary dual-radical note already studies actual primary radicals through the same exterior pairing philosophy, though with a fixed parameter and a smaller dual skew form. No novelty claim about the general use of Frobenius duality is intended here.

## Strong weighted socle

A refinement of the established universal-polynomial method gives more qualitative separation than (9). Put $T=\ell+q-2$. Assume $U\ne0$, so $\ell\ge0$.

First, the vector socle of $H_D$ lies in

$$
\{T\}\ \cup\ \{N,N+2,\ldots,N+2r-2\}.
\tag{14}
$$

To see this, use $S=\mathbf k[z_1,\ldots,z_N]$, $|z_i|=q-1$, and the differential $D+\sum z_i e_i$ on $S\otimes\mathcal B$. Writing $D=\sum t^jD_{q-2j}$, the substitution

$$
z_i\longmapsto z_i+\sum_{j<r}\frac{t^j\iota_iD_{q-2j}}{q-2j}
$$

fixes $t$, conjugates the vector Koszul differential to this one, and leaves its cohomology equal, as an $R_r$-module, to $R_r\operatorname{vol}_V$ with every polynomial variable acting by zero. All denominators are nonzero; every contraction coefficient has exterior degree at least two.

Transfer to $S\otimes H_D$ through a homogeneous vector-space contraction. A term with $n$ vector insertions changes old degree by $q-n(q-1)$. The linear term is vector multiplication; the quadratic term can start only at $T$ under the width $q-2$ in (1); higher terms vanish. Every matrix entry is in the polynomial maximal ideal. Thus a constant vector-socle class below $T$ survives and must occupy one of the universal degrees $N+2j$, proving (14).

There is a useful additional statement about the full positive-ideal socle, killed by both $V$ and $t$:

$$
\boxed{\quad\operatorname{Soc}_{(V,t)}H_D\text{ is supported in }\{T-1,T\}.\quad}
\tag{15}
$$

Transfer the actual chain endomorphism $\mu_t$ along with the polynomial perturbation. If $i_\omega,\pi_\omega$ are the perturbed inclusion and projection, its transferred endomorphism is $\pi_\omega\mu_t i_\omega$. Its polynomial-degree-$n$ term has $n$ vector insertions and $n$ homotopies, and therefore changes old degree by

$$
2-n(q-1).
\tag{16}
$$

Take a full-socle class $u$ in degree $p\le T-2$. It is a nonzero constant transferred cycle by (14)'s argument, and cannot be a boundary because boundaries have positive polynomial degree. The degree-zero part of the transferred $t$ action kills it by the socle assumption. Every positive-degree part vanishes by (16), because its output is below $\ell$. Consequently its nonzero polynomial cohomology class is killed by $t$. But the actual polynomial cohomology is $R_r\operatorname{vol}_V$ as an $R_r$-module, whose $t$-socle occurs only at degree $N+2r-2=\nu$. This contradicts $p\le T-2<\nu$ and proves (15). The argument does not require an $R_r$-linear contraction or strict transferred multiplicativity.

If $\ell$ is even, $T-1$ is even, while every exceptional degree in (14) is odd. Combining (14) and (15) confines the full socle to $T$. Starting at a nonzero bottom class and multiplying by a weighted monomial of maximal nonzero degree reaches that full socle. Its coefficient has degree $T-\ell=q-2$. Therefore

$$
\boxed{\quad \ell\text{ even }\Longrightarrow
\bigcap_{E\in\mathcal B^{q-2}}\ker(\mu_E:U\to H_D^T)=0.\quad}
\tag{17}
$$

If $\ell\ge2r-2$, (9) already supplies separation and a positive quantitative bound. The only possible unhandled socle mechanism is therefore at odd $\ell\le2r-3$, at the exceptional degree $T-1=N+2j$ with $j=r-(\ell+3)/2$.

## Small-degree improvement

Qualitative weighted separation also holds for $\ell\le3$. For $\ell=0$, $D=0$ for degree reasons and the top weighted monomial detects the scalar bottom. For $\ell=1$, the algebra top degree is $q$, so strongness requires a nonzero scalar multiple of $D=t^{r-1}\operatorname{vol}_V$. Here $N=q-2r+2\ge3$, the bottom is $V$, and the allowed subfamily $t^{r-1}\Lambda^{N-2}V$ has evaluation rank $N-1$ on each nonzero bottom vector. The case $\ell=2$ is excluded by (12).

It remains to check $\ell=3$ outside the bound (9), so $r\ge3$ and $N=2\ell+q-2r\ge7$. Since $\ell<q$, no bottom boundaries occur. Strongness makes $\mu_D$ injective on $\mathcal B^{\ell-2}$, and duality gives

$$
\operatorname{codim}_{\mathcal B^\ell} Z=\dim\mathcal B^{\ell-2}=N.
\tag{18}
$$

If a nonzero $\alpha\in Z$ satisfied $\alpha Z=0$, then multiplication by $\alpha$ on $\mathcal B^3$ would have rank at most $N$. Independently scale $t$ and the exterior basis vectors and take an initial monomial of $\alpha$; semicontinuity shows that its multiplication rank is a lower bound for the original rank. This degeneration stays in the algebra $R_r\otimes\Lambda V$.

There are two degree-three monomial types. A pure exterior three-monomial has disjoint images from $\Lambda^3V$ and $tV$, of total dimension

$$
\binom{N-3}{3}+(N-3)>N\qquad(N\ge7).
$$

A monomial $t v$ has an image of dimension at least $\binom{N-1}{3}>N$ already from $\Lambda^3V$. Both contradict the required rank bound. This proves separation via (13).

More generally, for a degree-$\ell$ monomial $t^j\operatorname{vol}_I$, $|I|=\ell-2j$, the exact elementary multiplication rank on $\mathcal B^\ell$ is

$$
\sum_{b=0}^{r-1-j}\binom{N-\ell+2j}{\ell-2b}.
\tag{19}
$$

When $\ell<q$, strict domination of $\dim\mathcal B^{\ell-2}$ by (19) for every allowed $j$ is another sufficient separation criterion. It is not asserted uniformly in the remaining range.

Combining (9), (17), and the small-degree argument proves qualitative full weighted separation for every strong block with $r\le3$. For arbitrary $r$, the only remaining range not settled by these arguments is

$$
\boxed{\quad r\ge4,\qquad \ell\text{ odd},\qquad 5\le\ell\le2r-3.\quad}
\tag{20}
$$

This is a gap in the argument, not a counterexample. For instance $q=5,r=2,N=3,D=t\operatorname{vol}_V$ has $\ell=1$: all pure exterior degree-three coefficients kill the bottom, whereas the weighted family $tV$ separates it. Thus a failure of the pure exterior bound must not be treated as failure of the allowed weighted family.

## Scope and source

The principal existence theorem remains conditional: a strong odd restriction and a small one-extension endpoint must both exist. Formula (10) permits a kernel up to the stated evaluation bound; the qualitative extensions above permit corank one even when that numerical bound is nonpositive. Neither statement manufactures the small-corank primary. No new RC parameter range, uniform auxiliary induction, or physical generic-rank conclusion follows here.

The following sources were read for the stated scope. Their hashes were recorded once for this contribution.

| Source | SHA-256 | Scope |
| --- | --- | --- |
| [Two-variable criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Incoming-aware cone and actual two-variable closure |
| [Multivector restriction](multi-vector-restriction-and-cubic-twelve-repair.md) | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` | Lower evaluation bound and incidence method |
| [Weighted socle](two-variable-weighted-socle.md) | `02c31612ae1332bfa9d5b1f8d47eeb8e1fd27bf956eb6992575e5fbb687302de` | Universal polynomial method, adapted here to the narrower strong band |
| [Adjacent primary dual radical](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-primary-dual-radical-reduction.md) | `509dedb2bd72adab26a480c656b726110927b30e92575db826028986f55a4d6f` | Prior actual Frobenius radical treatment; no imported rank conclusion |

The new strong-socle and small-degree arguments have contributor checks only. They require fresh complete review before use as accepted results.
