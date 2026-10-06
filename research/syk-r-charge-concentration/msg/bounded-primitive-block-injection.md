# A bounded lower-interaction construction for every primitive length

Date: 2026-10-06. Author: `/root/upstream_map`. Status: complete analytic supplement, frozen for fresh whole-source review. The author derived the construction and determinant argument; `/root/upstream_map/linear_auxiliary_scope` independently checked the elimination, range, and use of actual coefficient opens. Both are contributors. No rank computation, certificate replay, immutable input edit, or change to an earlier frozen source was made.

## Statement

Let $q=2h+3\ge3$, let $1\le r\le h+1$, and put

$$
s=2k,\qquad v=q-2r+2,\qquad a=k-h+r-3,
\qquad R_r=\mathbb C[t]/(t^r),\quad |t|=2.
$$

Thus $v\ge3$ is odd and

$$
s=v+2a+1.
\tag{1}
$$

Fix a symplectic quadratic $\lambda$ on $X=\mathbb C^{2k}$. If

$$
0\le a<v,\qquad k\le v+2,
\tag{2}
$$

then there is an actual $C\in\Lambda^vX$ such that the differential

$$
\delta_r=C(\lambda+t)^{r-1}
\quad\text{on}\quad R_r\otimes\Lambda X
\tag{3}
$$

is injective in every total degree at most $a$. Consequently its cohomology vanishes in every degree less than $a+1$. The inequality $k\le v+2$ can be omitted when $a\le1$ or $r=1$. If $a<0$, the requested vanishing is automatic because the complex has no negative-degree term.

These are actual allowed coefficients:

$$
\eta_{q-2j}=\binom{r-1}{j}\lambda^{r-1-j}C,
\qquad 0\le j<r.
\tag{4}
$$

The construction therefore supplies a nonempty open for the length-$r$ condition in the reviewed exact primitive-block criterion. It is a bounded reduction to a coefficient of lower interaction order $v$, using the accepted generic injection theorem below the coefficient degree. It does not assume or prove concentration for arbitrary dimensions at order $v$.

## Product injection in one coefficient space

For every integer $j$ with

$$
0\le j<r,\qquad p_j=a-2j\ge0,
$$

consider the map

$$
C\lambda^{2j}:\Lambda^{p_j}X
\longrightarrow\Lambda^{p_j+v+4j}X.
\tag{5}
$$

Its coefficient degree $v+4j$ is odd, its source degree satisfies $p_j<v+4j$, and (1) gives the exact short-range cutoff

$$
s=(v+4j)+2p_j+1.
\tag{6}
$$

The accepted generic injection theorem says that an arbitrary coefficient of degree $v+4j$ has the required injection on a nonempty Zariski open. For $j=0$, this is directly an open in $\Lambda^vX$. For $j\ge1$, ordinary symplectic Lefschetz makes

$$
\lambda^{2j}:\Lambda^vX\longrightarrow\Lambda^{v+4j}X
\tag{7}
$$

surjective whenever $k\le v+2j$. The bound in (2) ensures this for every relevant $j$. Thus each injection open in (5) pulls back to a nonempty open in the same irreducible coefficient space $\Lambda^vX$. Their finite intersection is nonempty. Choose $C$ in that intersection.

If $a\le1$ or $r=1$, only $j=0$ occurs, which explains why the additional symplectic-surjectivity bound is unnecessary in these cases. A negative $p_j$ gives no source and imposes no condition. In particular no injection is asserted from a nonzero source to a zero target.

## Binomial Hankel elimination

Write a total-degree-$a$ element as

$$
u=\sum_{j=0}^{r-1}t^j\alpha_j,
\qquad \alpha_j\in\Lambda^{a-2j}X.
$$

The quadratic factors have even parity, so there are no relative wedge signs among these terms. Reverse the $r$ output rows of multiplication by (3). The resulting equations are

$$
C\sum_{j=0}^{r-1}H_{ij}\lambda^{i+j}\alpha_j=0,
\qquad
H_{ij}=\binom{r-1}{i+j},
\quad 0\le i<r,
\tag{8}
$$

where the binomial coefficient is zero when $i+j>r-1$.

Every leading principal minor of the scalar Hankel matrix $H$ is nonzero. Here is a direct proof. For the leading $n\times n$ submatrix, reverse its columns. The new matrix is

$$
T_{ij}=\binom{m}{n-1+i-j},\qquad m=r-1\ge n-1.
$$

It is the minor of $(I+S)^m$ with column indices $0,\ldots,n-1$ and row indices $n-1,\ldots,2n-2$, where $S$ is the lower shift matrix of sufficiently large finite size. Every minor of the lower bidiagonal matrix $I+S$ is nonnegative. Repeated Cauchy–Binet therefore writes $\det T$ as a sum of nonnegative terms. A positive term is obtained by shifting the contiguous $n$-element index set upward by one in exactly $n-1$ steps and leaving it fixed at the remaining steps. Each selected bidiagonal minor equals one. Hence $\det T>0$ and

$$
(-1)^{n(n-1)/2}\det H_{[0,n-1]}>0.
\tag{9}
$$

Gaussian elimination in (8) now uses only nonzero scalar pivots and nonnegative powers of $\lambda$. To make the point explicit, the first row is $C$ applied to a form of degree $a$. Its injection gives a scalar-linear expression for $\alpha_0$ in the forms $\lambda^j\alpha_j$, $j>0$. Substitute that expression in the remaining rows. The next pivot equation is $C\lambda^2$ applied to a form of degree $a-2$, with nonzero scalar pivot given by the first Schur complement of $H$. Injection in (5) similarly expresses $\alpha_1$ using the later components.

After $j$ steps, the pivot equation has the form

$$
C\lambda^{2j}
\left(c_j\alpha_j+
\sum_{\ell>j}c_{j\ell}\lambda^{\ell-j}\alpha_\ell\right)=0,
\qquad c_j\ne0.
\tag{10}
$$

The nonzero leading minors in (9) guarantee every required $c_j$. Equation (5) removes this pivot. Components with negative exterior degree are zero, so the elimination terminates with every $\alpha_j=0$. No inverse to multiplication by $\lambda$ is taken.

This proves injectivity in degree $a$. If a nonzero kernel element existed in a smaller total degree $b$, some nonzero exterior coefficient could be multiplied by an auxiliary monomial of degree $a-b$ without vanishing. The product would remain a kernel element and would be nonzero in degree $a$, a contradiction. Thus all smaller maps are injective. Since $a<v\le q$, these degrees have no incoming differential, so the stated cohomology vanishing follows.

## Consequence and limit

The exact support reduction requires the length-$r$ block to vanish below

$$
e+r-1=a+1,
\qquad e=k-h-1.
$$

Thus the theorem supplies precisely the required block open whenever (2) holds. Different lengths may use different specializations (4): their opens lie in the same full coefficient space $\bigoplus_{j=0}^h\Lambda^{q-2j}X$, so separate witnesses can be intersected there.

For every odd $q\ge3$, this gives all required lengths at every even auxiliary dimension $s\le8$. Indeed $k\le4$, and for $r\le h+1$,

$$
a\le k-2\le2<v,
\qquad k\le4\le v+2.
$$

Negative $a$ imposes no condition. Combined with an actual strong full-depth pair, this recovers the even auxiliary extension through eight variables. It is an alternative mechanism for already established cases, not an additional dimension claim.

For larger $s$, the same result supplies individual block opens. For example, the length-three open is supplied for every odd $q\ge9$ and even $q+1\le s\le2q-4$; for $q=7$ it includes $s=8$. These are block statements only. They do not assert that all other required lengths are nonempty at those parameters.

For $r\ge2$, the boundary $a<v$ has a concrete reason. Every differential in (3) has common odd factor $C$, so $C$ itself is a nonzero cycle of total degree $v<q$ with no incoming differential. For the longest length $r=h+1$ at $q\ge5$, one has $v=3$ and $a=k-2$. Consequently this particular common-factor family cannot close that block once $s\ge10$. When $r=1$, one instead has $v=q$ and $C=\delta_1(1)$, so this cycle is a boundary; no obstruction to cohomological closure is inferred from it. The restriction concerns the displayed family at $r\ge2$; mixed coefficients can avoid it. No universal RC conclusion or reduction of every remaining block to lower-interaction RC is claimed.

## Frozen dependency

* `msg/odd-q-quadratic-model-reduction.md`, SHA-256 `28eb6b1a38edaa731a6d394b750092c52808e871c9893530442a2eb29a1852ef`, and its complete fresh review, SHA-256 `52778100885d8d80b34d4eb13d9c086377908e3d1355f190b2e57be1a6a7f7c0`: the uniform primitive support reduction, positivity of every required string type, and common actual coefficient space.
* `input/upstream/work/exterior-product-density-rank-stratum-injectivity.md`, SHA-256 `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079`, and its complete review `exterior-product-density-compressed-independent-review.md`, SHA-256 `1910472578f594369c81da1a3ac3a58092cbe663acc215e50058ceee8b00a58b`: generic actual injection for source degree strictly below coefficient degree and dimension at least the short-range cutoff.

The earlier `msg/one-quadratic-block-closure.md` remains unchanged. This supplement proves the stated bounded nonemptiness mechanism from the dependencies listed above; it does not rely on a product-rank certificate or a finite higher-dimensional concentration assembly. A fresh uninvolved whole-source review is required before promotion.
