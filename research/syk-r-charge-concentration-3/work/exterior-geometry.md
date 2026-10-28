# Sharp exterior rank gap and first wall support exclusion

Date: 2026-10-28. Status: complete general derivation, awaiting independent review. The exact RC proposition remains unresolved. No finite parameter enumeration or numerical rank certificate is used.

Every nondecomposable exterior form has a sharp multiplication-rank gain above the decomposable minimum. The proof uses an explicit orbit degeneration to a common volume factor times a rank-four bivector. At the first RC wall, this excludes every nonzero cycle supported on at most $2q+2$ variables, simultaneously over all supporting subspaces, on one nonempty full-coefficient open. It leaves the larger-support cycle incidence unresolved.

The unit [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) were read in full. The inherited [support restriction](../../syk-r-charge-concentration-2/work/zero-product-support-exclusion.md) proves a weaker rank increment by an initial-ideal argument. The theorem below doubles that increment and proves its sharpness. The inherited [universal sheaf note](../../syk-r-charge-concentration-2/work/geometric-sheaf-note.md) already identifies the outgoing maximal minor as the missing acyclicity input; no generic-perfection conclusion is inferred from the incoming rank-drop codimension.

## Minimal nondecomposable degeneration

Let $V$ be an $N$-dimensional complex vector space and let $2\le p\le N-2$. A nonzero $p$-form is decomposable if it is a product of $p$ vectors.

**Lemma.** For every nondecomposable $\alpha\in\Lambda^pV$, its $\mathrm{GL}(V)$ orbit closure contains a nonzero form equivalent to

$$
\alpha_0=e_1\cdots e_{p-2}
\left(e_{p-1}e_p+e_{p+1}e_{p+2}\right).
\tag{1}
$$

**Proof.** Choose $V=U\oplus W$ with $\dim U=p$ such that the projection of $\alpha$ to $\Lambda^pU$ is nonzero, and normalize it to $u_1\cdots u_p$. Changing each $u_i$ by a vector of $W$ eliminates the entire component with $W$-degree one. This is possible because the linear term of the product of these changed vectors has arbitrary coefficients in $\Lambda^{p-1}U\otimes W$; terms of higher $W$-degree cannot affect that linear component. In the resulting splitting,

$$
\alpha=u_1\cdots u_p+\sum_{a\ge2}\alpha_a,
\qquad \alpha_a\in\Lambda^{p-a}U\otimes\Lambda^aW.
\tag{2}
$$

Since $\alpha$ is not decomposable, at least one $\alpha_a$ is nonzero. Let $k\ge2$ be the least such index. Choose a $k$-dimensional quotient of $W$ on which $\alpha_k$ remains nonzero. Scaling the kernel of this quotient to zero is a limit of invertible transformations. Components of $W$-degree greater than $k$ vanish in this limit, while components of smaller positive degree were already zero. Hence the orbit closure contains

$$
u_1\cdots u_p+\beta\,w_1\cdots w_k,
\qquad 0\ne\beta\in\Lambda^{p-k}U.
\tag{3}
$$

A diagonal one-parameter subgroup on $U$, with determinant one and sufficiently generic integral weights, selects a single nonzero leading monomial of $\beta$. Scaling all $w_i$ by a common compensating power retains that monomial and the first term of (3). Clearing a common denominator makes every exponent integral. Thus a further limit has the form

$$
u_1\cdots u_{p-k}
\left(a_1\cdots a_k+b_1\cdots b_k\right),
\tag{4}
$$

with all displayed vectors independent. If $k=2$, this is (1). If $k>2$, replace $b_i$ by $a_i+t b_i$ for $1\le i\le k-2$, keeping the other displayed vectors fixed. This is invertible for $t\ne0$, and its limit at zero turns (4) into

$$
u_1\cdots u_{p-k}a_1\cdots a_{k-2}
\left(a_{k-1}a_k+b_{k-1}b_k\right).
$$

This is equivalent to (1). Successive orbit degenerations remain in the original orbit closure, proving the lemma. $\square$

## Sharp multiplication rank

Use the convention that a binomial coefficient is zero outside its ordinary range. For a form $\alpha$, write

$$
r_j(\alpha)=\operatorname{rank}
\left(\alpha\wedge-:\Lambda^jV\longrightarrow\Lambda^{p+j}V\right).
$$

**Theorem.** For every nondecomposable $\alpha\in\Lambda^pV$ and every $0\le j\le N-p$,

$$
\boxed{
r_j(\alpha)\ge
\binom{N-p}{j}+2\binom{N-p-2}{j-1}.}
\tag{5}
$$

Equality is attained by (1), simultaneously for all $j$. Thus (5) is the exact minimum over nondecomposable forms.

**Proof.** Matrix rank cannot increase under specialization, and it is constant on each $\mathrm{GL}(V)$ orbit. The lemma therefore reduces the lower bound to the multiplication rank of (1).

Split $V=A\oplus B\oplus Z$, with dimensions $p-2,4,N-p-2$, so that $\alpha_0=\operatorname{vol}_A\,\omega_B$ and $\omega_B$ is a rank-four bivector. Every source monomial containing a vector of $A$ is killed. On the remaining source, the $B$-degree decomposition gives the rank as the convolution of the multiplication ranks of $\omega_B$ with the dimensions of $\Lambda Z$. On $\Lambda B$, these ranks in source degrees zero, one, and two are respectively $1,4,1$, and the other ranks are zero. Hence

$$
r_j(\alpha_0)
=\binom{N-p-2}{j}
4\binom{N-p-2}{j-1}
\binom{N-p-2}{j-2}.
$$

Pascal's identity gives (5), including the equality assertion. $\square$

The decomposable minimum is $\binom{N-p}{j}$. In the interior range $1\le j\le N-p-1$, the new increment in (5) is positive. In particular, a nonzero form with multiplication rank strictly below the right side of (5) must be decomposable. At the two endpoint degrees the increment is zero, as it must be.

The inherited initial-ideal argument supplies only one copy of $\binom{N-p-2}{j-1}$. Its proof remains valid; (5) strengthens its numerical conclusion through the orbit geometry rather than through an unproved shadow-independence assertion.

## General support incidence

For $p\le m\le N$, let

$$
\operatorname{Sub}_m(\Lambda^pV)
=\{[\alpha]\in\mathbb P(\Lambda^pV):
\alpha\in\Lambda^pU\text{ for some }U\in\operatorname{Gr}(m,V)\}.
$$

This is a closed projective variety, as the image of the projective bundle over the Grassmannian. Its dimension is at most

$$
d_m=m(N-m)+\binom mp-1.
\tag{6}
$$

Fix a multiplier degree $q$ with $0\le q\le N-p$, and put

$$
R=\binom{N-p}{q},\qquad
R^+=R+2\binom{N-p-2}{q-1}.
$$

The set of coefficients $C\in\Lambda^qV$ admitting a nonzero cycle $\alpha$ with essential support at most $m$ is closed. Its codimension is at least

$$
\boxed{
\min\{R-p(N-p),\ R^+-d_m\},}
\tag{7}
$$

whenever the displayed bound is positive. A negative bound is merely vacuous.

Indeed, decompose the projective cycle parameter into its decomposable and nondecomposable strata. The former has dimension $p(N-p)$ and wedge rank exactly $R$. The latter has dimension at most $d_m$ and wedge rank at least $R^+$ by (5). For fixed $[\alpha]$, the equation $C\alpha=0$ is linear in the full coefficient space and has codimension $r_q(\alpha)$. The incidence dimension bound on each stratum gives (7). The whole incidence is projective over coefficient space, so its projection is closed; taking its closure does not increase the dimension bound obtained from the two strata.

Thus positivity in (7) gives one nonempty full-coefficient open on which *every* nonzero degree-$p$ cycle has support greater than $m$. This includes all moving supporting spaces, not only cycles in a fixed orbit or a fixed coordinate subspace.

## First wall consequence

Let $q\ge5$ be odd, put $p=q+1\ge6$, and take $N=3p=3q+3$. Set $m=2p$ and

$$
R_p=\binom{2p}{p-1}.
$$

The nondecomposable part of (7) simplifies exactly to

$$
\begin{aligned}
\varepsilon_p
&=R_p+2\binom{2p-2}{p-2}
-\binom{2p}{p}-2p^2+1\\
&=\boxed{\frac{p-2}{2p-1}\binom{2p}{p-1}-2p^2+1.}
\end{aligned}
\tag{8}
$$

It is positive for every $p\ge6$. A uniform elementary proof uses

$$
\binom{2p}{p-1}\ge\binom{2p}{3},
$$

which gives

$$
\varepsilon_p
\ge\frac{2p}{3}(p^2-6p+2)+1>0.
\tag{9}
$$

The decomposable codimension $R_p-2p^2$ is larger than $\varepsilon_p$, so the same positive bound applies to the whole incidence. Consequently:

**Corollary.** For every odd $q\ge5$, there is a nonempty Zariski-open dense subset of $\Lambda^q\mathbb C^{3q+3}$ such that

$$
\boxed{
0\ne\alpha\in\ker(C:\Lambda^{q+1}V\to\Lambda^{2q+1}V)
\quad\Longrightarrow\quad
\dim\operatorname{supp}(\alpha)\ge2q+3.}
\tag{10}
$$

The exceptional coefficient locus has codimension at least $\varepsilon_{q+1}$ from (8). This is a statement about every literal cycle, including the forced boundaries $CV$. It therefore also applies to every nonzero representative of a hypothetical extra first-wall class. It is stronger than a statement about the existence of one large-support representative.

No square-zero or cohomological specialization assumption enters the incidence proof. The already known generic pairwise zero-product condition on the cycle space can be imposed in addition, but it is not used to inflate the codimension in (8).

## Geometric limit and next obligation

The degeneration theorem controls the smallest nondecomposable multiplication rank uniformly, and the support incidence excludes a whole parameter family. It does not bound the dimension of the larger-support rank strata strongly enough to prove RC.

For example, at the next support value $m=2p+1$, the parameter count in (6) is asymptotically twice $R_p$, whereas the universal bound in (5) is asymptotically $3R_p/2$. Therefore the same incidence estimate has a negative leading margin there. This is a limitation of the presently proved rank bound and parameter count, not proof that such generic cycles exist.

A substantive next step would stratify the nondecomposable cone beyond its minimal orbit, coupling essential support or linear-annihilator dimension to stronger wedge-rank bounds. Alternatively, one could obtain a dimension bound on the pairwise zero-product cycle spaces containing $CV$. Standard coefficient-space acyclicity still requires the actual outgoing minor and does not replace either task.

The completed results are the sharp bound (5), its explicit degeneration proof, the general incidence criterion (7), and the uniform first-wall support exclusion (10). They establish no new complete RC range and supply no generic counterexample.
