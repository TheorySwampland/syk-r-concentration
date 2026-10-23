# Row action and a common line carrier

Date: 2026-10-23. Author: Lacia research team. Status: uniform coefficient-action bound and an incidence exclusion, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The Markdown style skill was applied to this record.

This note treats the actual degree-$(q-3)$ row multipliers in the [four-variable construction](four-variable-cubic-extension.md). It gives a scalar action bound on dimension $3q-1$ and uses it to exclude common-line tuples over an explicit range of quotient coranks. It does not prove the full four-term row assertion or bound the remaining large quotient coranks.

## Scalar row rank

Let $q\ge7$ be odd, let $\dim W=m=3q-1$, and set

$$
\ell=q-3,\qquad
1\le r\le\left\lfloor\frac{q+1}{3}\right\rfloor,
\qquad
R_r=\binom{q+r+2}{r}.
\tag{1}
$$

There is one nonempty Zariski open of full coefficients $\beta\in\Lambda^qW$ such that every $h\in\Lambda^qW\setminus\mathbb C\beta$ satisfies

$$
\boxed{\quad
\operatorname{rank}\left[
\Lambda^{q-3}W\longrightarrow
\frac{\Lambda^{2q-3}W}{\beta\Lambda^{q-3}W},
\quad D\longmapsto Dh
\right]\ge R_r.
\quad}
\tag{2}
$$

All admissible $r$ can be imposed on the same open. The source form $h$ need not be a cycle. When it is a cycle, (2) is exactly its action rank into $H_\beta^{2q-3}$, with the same actual target boundary.

The scalar reconstruction mechanism is the one proved in [the exceptional-quotient note](exceptional-quotient-scalar-rank.md#scalar-reconstruction). The lower coefficient degree here removes its good-line hypothesis and permits the full range in (1).

### Coefficient condition

Put

$$
k=\ell-r=q-3-r,\qquad
u=m-k=2q+r+2.
$$

Require $\beta$ to inject in degree $q-2$, and require its projection $\beta_A$ on $W/A$ to inject in degree $2r$ for a general $k$-plane $A$. These conditions define a nonempty full coefficient open. Indeed, the accepted small-injection seed in dimension $q+4r+1$ and source degree $2r$ applies because

$$
2r\le q-2,\qquad
u-(q+4r+1)=q-3r+1\ge0.
$$

The first inequality holds throughout odd $q\ge7$ and the range (1). Spectators preserve that injection, and restriction to one fixed $k$-plane quotient is surjective on coefficient spaces. Injection at that fixed quotient therefore gives a nonempty coefficient open and then injection at a general quotient. The degree-$(q-2)$ injection on $W$ is another accepted lower-gap open. Intersect the finitely many opens over $r$ and, if desired, with the degree-$(q-1)$ lower-gap open.

### Actual primitive

Suppose the rank in (2) is $\rho<R_r$, and let $\mathcal D\subset\Lambda^\ell W$ be its kernel. Since $\beta$ injects in degree $\ell$, there is a unique linear primitive

$$
P:\mathcal D\longrightarrow\Lambda^\ell W,
\qquad \beta P(\gamma)=h\gamma.
\tag{3}
$$

For a $k$-plane $A$ and a nonzero volume $a_A\in\det A$, set

$$
K_A=\{\eta\in\Lambda^r(W/A):a_A\eta\in\mathcal D\}.
$$

Its codimension is at most $\rho$. If $v\in A$, multiplying (3) by $v$ shows that $\beta\,vP(a_A\eta)=0$. The coefficient following $\beta$ has degree $\ell+1=q-2$, so it vanishes. Thus $P(a_A\eta)$ is divisible by every vector of $A$, and hence by $a_A$. This uses injection of $\beta$ itself and holds for every support $A$; no separate quotient-line condition is needed.

There is consequently a unique map

$$
F_A:K_A\longrightarrow\Lambda^r(W/A),
\qquad P(a_A\eta)=a_AF_A(\eta),
$$

with the quotient equation

$$
\beta_AF_A(\eta)=h_A\eta.
\tag{4}
$$

Comparing (4) for two inputs gives

$$
\beta_A\bigl(\eta F_A(\theta)-(-1)^r\theta F_A(\eta)\bigr)=0.
$$

At a general support the bracket has degree $2r$ and the coefficient injection makes it zero. The scalar reconstruction lemma then applies, since

$$
\operatorname{codim}K_A\le\rho<R_r
=\binom{u-q}{r}\le\binom{u-2r}{r},
\qquad u\ge3r.
$$

It gives $F_A=\lambda_A\operatorname{id}$. A nonzero $q$-form on a $u$-space has multiplication rank at least $\binom{u-q}{r}$ on degree $r$: retain a nonzero coefficient and restrict the inputs to its coordinate complement. Applying this to $h_A-\lambda_A\beta_A$, which annihilates $K_A$, forces

$$
h_A=\lambda_A\beta_A.
\tag{5}
$$

The projected section $\beta_A$ is nowhere zero on $\operatorname{Gr}(k,W)$. Otherwise $a_A\beta=0$, contrary to the lower gap in degree $k\le q-2$. Proportionality (5) extends from the dense open to the whole Grassmannian, and its scalar becomes a global regular function. Projectivity and connectedness make it one constant $\lambda$. Every coefficient of $h-\lambda\beta$ survives some $k$-plane quotient, so (5) forces $h=\lambda\beta$, a contradiction. This proves (2).

## Exact line restriction

Fix $\beta$ in this open and its lower-gap intersection. For a line $L=\mathbb Cx\subset W$, put $Q=W/L$, choose a splitting, and write

$$
\beta=b+xc,\qquad b\in\Lambda^qQ.
$$

Let

$$
Z_L=\ker\bigl[b:\Lambda^{q-1}Q\longrightarrow\Lambda^{2q-1}Q\bigr],
\qquad k_L=\dim Z_L.
\tag{6}
$$

Multiplication by $x$ identifies $Z_L$ with the actual degree-$q$ cycles divisible by $L$. The coefficient $\beta$ has no linear factor, since it injects in degree one, so these cycles remain independent when mapped to $H_\beta^q$. Every tuple $h_i=xz_i$, $z_i\in Z_L$, is pairwise zero-product.

The lower gap of $\beta$ makes $b$ injective in degree $q-3$: a nonzero element of its kernel would give a degree-$(q-2)$ annihilator after multiplication by $x$. The row boundary condition therefore has the exact quotient form

$$
\boxed{\quad
\sum_{i=1}^4 D_i h_i\in\beta\Lambda^{q-3}W
\quad\Longleftrightarrow\quad
\sum_{i=1}^4(D_i\bmod L)z_i
\in b\Lambda^{q-4}Q.
\quad}
\tag{7}
$$

To see this, expand a boundary primitive as $a=a_0+xa_1$. Its component without $x$ is $ba_0$. If the boundary equals a form divisible by $x$, injection forces $a_0=0$, and the remaining boundary is $\pm xba_1$. The sign has no effect on the boundary subspace. This retains the same restricted coefficient $b$, multipliers, and primitives. The exclusion below uses (2) directly.

## Common-line incidence exclusion

The four multipliers in this section vary independently in the full space $(\Lambda^{q-3}W)^4$. No assertion that they are symplectic powers is needed or inferred.

Stratify the line space by $k_L=k$ and, if necessary, by additional constant ranks. Write $X_k$ for such a locally closed carrier stratum and $t_k=\dim X_k\le m-1$. The projective space of nonzero tuples $(h_1,\ldots,h_4)$ in its cycle fiber has dimension $4k-1$. For every such tuple, at least one component is nonzero and hence nonzero modulo $\mathbb C\beta$. Equation (2) says that the row boundary condition imposes at least $R_r$ independent linear conditions on the four multipliers.

Therefore the multiplier locus admitting a nonzero row tuple carried by $X_k$ has codimension at least

$$
\boxed{\qquad R_r-t_k-4k+1.\qquad}
\tag{8}
$$

In particular, one generic four-tuple of actual multipliers excludes every common-line row tuple whose carrier satisfies

$$
\boxed{\qquad
k_L\le
\left\lfloor\frac{R_r-3q+2}{4}\right\rfloor.
\qquad}
\tag{9}
$$

Indeed, (9) makes $R_r-(m-1)-4k_L+1>0$. The finitely many corank strata and projective incidence varieties allow removal of the closures of all their images on one nonempty multiplier open. The same argument over the coefficient open gives one nonempty open in the joint coefficient-and-multiplier parameter space.

One can retain the rank $j$ of the four-tuple in the $k$-dimensional cycle fiber. The projective rank-$j$ matrix stratum has dimension $j(k+4-j)-1$. Thus (8) sharpens to

$$
\boxed{\qquad
R_r-t_k-j(k+4-j)+1,
\qquad 1\le j\le\min\{k,4\}.
\qquad}
\tag{10}
$$

For example, using only $t_k\le m-1$, the rank-one common-line branch is excluded whenever $k\le R_r-m-2$. There is no subtraction of unspecified frame fibers: the displayed matrix stratum already parametrizes the four actual components up to their common scalar.

## Remaining issue

Taking $r=\lfloor(q+1)/3\rfloor$ makes the threshold in (9) exponential in $q$. This proves an exclusion for every carrier with corank below that threshold, even when a high-dimensional pairwise zero-product family is forced to exist. It supplies no upper bound on $k_L$, and does not exclude tuples with no common line factor. It also does not prove that a four-tuple restricted to a particular symplectic-power family lies in the good multiplier open.

The [forced-corank theorem](line-quotient-forced-corank.md) shows that the common-line stratum itself cannot be discarded: for sufficiently large $q$, every coefficient has line-quotient kernels of arbitrarily prescribed fixed dimension. Its lower bound on the maximum corank is compatible with the exclusion above and gives no upper bound on the remaining carriers.

For a general pairwise zero-product space $P$ containing $\beta$, the collective evaluation image remains

$$
\frac{P\Lambda^{q-3}W}{\beta\Lambda^{q-3}W}.
$$

The proof gives its scalar lower bound $R_r$ whenever $P\ne\mathbb C\beta$. It does not justify adding this bound over independent generators. The common-line calculation shows explicitly why a blanket low-degree collective-injectivity assertion would be false: the coefficients divisible by that line annihilate every nonboundary generator in its fiber.
