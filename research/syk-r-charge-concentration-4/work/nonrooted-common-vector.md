# A common auxiliary vector outside the Pfaffian image

Date: 2026-11-01. Status: a new uniform consequence of the accepted full body resolution and first-factor theorem, pending independent review. Every raw second-compound source with a common auxiliary vector outside the Pfaffian image has zero positive-label projection, at arbitrary coefficient rank. Combining this with the new scalar rank-three theorem excludes the entire nonrooted common-vector rank-three branch for every odd $q\ge9$.

The unit [entry](../ENTRY.md) was read in full. No finite physical-parameter calculation, auxiliary-only response estimate, or independent review is used. The positive-label mechanism in [the predecessor auxiliary-pencil argument](../../syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md) is retained with arbitrary many coefficients; its proof never requires there to be exactly two.

## Actual net and source

Put $q=2h+1\ge9$, $r=h+1$, $\dim U=q$, and $Z=E_{2r}\otimes H_2$. Let $S=\mathbb C[x_1,x_2,x_3]$ act by the actual invariant body two-forms. Fix one actual net

$$
\Omega=\sum_{i=1}^3x_i\Omega_i
$$

on the common established open where every projective coefficient matrix has corank one and the critical first-factor kernel is

$$
\boxed{
\ker\left[\Omega:U\otimes\Lambda^{2r-2}Z
\longrightarrow U^*\otimes\Lambda^{2r}Z\right]
=\mathbb CP.}
\tag{1}
$$

The column $P$ is the actual Pfaffian kernel vector, has body degree $2r-2$, and is $\operatorname{Sp}(E)$-trivial. Formula (1) is the restriction to $Z$ of the accepted [canonical-source theorem](../../syk-r-charge-concentration-3/work/spin-net-canonical-source.md), equation (1), which retains the larger spectator body as well.

Choose $0\ne u\in U$ with $[u]\notin P(\mathbb P^2)$. A source supported on $u\wedge U$ can be written

$$
a=\sum_{j=1}^t u\wedge v_j\otimes\alpha_j,
\qquad \alpha_j\in\Lambda^{2r-2}Z,
\tag{2}
$$

where $u,v_1,\ldots,v_t$ are linearly independent. Both $u$ and the $v_j$ may depend on the actual net. No upper bound on $t$ is assumed in the positive-label statement.

Set

$$
F=\Omega u=\sum_{i=1}^3 f_i x_i,
\qquad f_i=\Omega_i u,
\qquad V=\sum_{j=1}^t\Omega v_j\,\alpha_j.
$$

The vectors $f_1,f_2,f_3$ are independent. A nonzero relation among them would give a coefficient point $x$ with $\Omega(x)u=0$, contradicting $[u]\notin P(\mathbb P^2)$. The actual second-compound equation is exactly

$$
F\wedge V=0,
\qquad V\in U^*\otimes\Lambda^{2r}Z.
\tag{3}
$$

All exterior products in the auxiliary factor use the same original three alternating matrices.

## Full positive-label exactness

Fix a present body channel $(2^a,1^b)$ with $b>0$, and retain its complete symplectic multiplicity factor. Write $s=r-a-b$. The source relative degree is $s+b/2-1$, so presence implies $2s+b\ge2$.

The accepted [complete body resolution](../../syk-r-charge-concentration-3/work/spin-body-tor.md), equation (3), gives two facts about its actual multiplicity module $M_{a,b}$:

$$
\begin{aligned}
\operatorname{soc}(M_{a,b})&\text{ is concentrated in physical degree }
4r-2a-b=2r+2s+b,\\
\operatorname{Tor}_2^S(M_{a,b},\mathbb C)&\text{ is concentrated in physical degree }
2r+b+4.
\end{aligned}
\tag{4}
$$

These are statements about the full module, including its Cartan relations and higher relation dependencies.

Put $H_F=\langle f_1,f_2,f_3\rangle$ and project (3) to $H_F\wedge(U^*/H_F)$. Independence of the $f_i$ says that every body coefficient of the projected $V$ is killed by all three $x_i$. Its physical degree is $2r$, while (4) places the sole socle degree at least $2r+2$. Hence the projected coefficient is zero and

$$
V\in H_F\otimes M_{a,b}[2r]
\tag{5}
$$

with the complete symplectic factor still present.

In the basis $f_i$, equation (3) is now the degree-one cochain equation for the full three-generator Koszul complex. Its possible homology is

$$
\operatorname{Tor}_2^S(M_{a,b},\mathbb C)_{2r+4}.
$$

The second line of (4) makes this group zero because $b>0$. Consequently there is a coefficient $\beta$ in the same full channel, of physical degree $2r-2$, such that

$$
V=F\beta.
\tag{6}
$$

This is exactness for the actual three body actions. It is not an assertion that a two-generator Koszul complex is exact.

Substituting the definitions of $V,F$ into (6) gives

$$
\Omega\left(\sum_{j=1}^t v_j\alpha_j-u\beta\right)=0.
\tag{7}
$$

The vector in parentheses lies in the chosen positive-label channel. Equation (1) has only the $\operatorname{Sp}(E)$-trivial Pfaffian line, so this vector is literally zero. The auxiliary vectors $u,v_1,\ldots,v_t$ are independent; hence every $\alpha_j$ in this channel and $\beta$ vanish.

We have proved the following statement uniformly in the actual net and in $u$.

**Proposition.** On the common net open above, every raw source (2) satisfying $\Lambda^2\Omega\,a=0$ and $[u]\notin P(\mathbb P^2)$ has

$$
\boxed{\operatorname{pr}_{b>0}a=0.}
\tag{8}
$$

There is no coefficient-rank, body-shadow, or auxiliary-response hypothesis in (8). Arbitrary positive-label mixtures and multiplicities are removed by applying the argument to each complete body channel. The scalar label $b=0$ is correctly left aside: its second Tor degree in (4) is exactly $2r+4$, so the same cochain argument would not be exact there.

## Entire rank-three branch

Intersect the inherited net open with the nonempty actual-net open of [the scalar rank-three theorem](scalar-three-chain.md), equation (19). That theorem gives

$$
\Lambda^2\Omega\,a=0,\quad \operatorname{rank}_{\rm coefficient}a\le3
\quad\Longrightarrow\quad \operatorname{pr}_{b=0}a=0.
$$

All these are nonempty opens in the same irreducible framed-net space, so their finite intersection is nonempty. On it, equation (8) and the scalar theorem give:

**Theorem.** For every odd $q\ge9$, one nonempty actual-net open has no nonzero raw source of coefficient rank at most three supported on $u\wedge U$ for any $[u]\notin P(\mathbb P^2)$.

In particular, every all-decomposable auxiliary three-space

$$
K=u\wedge V_3,\qquad [u]\notin P(\mathbb P^2),
$$

is excluded from the rank-three raw source, including every net-dependent choice of $u,V_3$. There is no need to prove an auxiliary-only estimate $c(K)\ge11$; no such estimate is claimed. The actual raw equation and the complete body relations provide the exclusion directly, independently of the current necessary bound $c(K)\le10$.

## Scope

When $u=P(t)$, the span of the coefficients of $\Omega u$ has dimension two and the three-generator argument above does not apply. This rooted branch remains separate. The other type of all-decomposable auxiliary three-space, $K=\Lambda^2D_3$, and genuinely nondecomposable auxiliary three-spaces are also outside this theorem.

The statement is about the non-spectator raw body. No projection through eta cohomology, incoming boundary, spectator repair, primitive correction, or higher corrected differential is discarded. It does not by itself prove the first wall or generic RC.
