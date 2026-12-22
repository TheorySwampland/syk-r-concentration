# Scalar three-step chains at the reducible spin witness

Date: 2026-11-01. Status: a new uniform derivation, pending independent review. Every regular three-step scalar coefficient chain is excluded at the same reducible actual spin witness used in [the scalar projection theorem](pencil-geometry.md). Combined with [the other raising types](scalar-raising-type.md), this proves generic vanishing of the complete scalar projection of every coefficient-rank-at-most-three raw source for odd $q\ge9$, with no quadratic-shadow hypothesis. The same witness already has coefficient-rank-four polynomial raw sources when $h$ is even, so a larger uniform floor needs an additional argument or another witness.

The unit [entry](../ENTRY.md) was read in full. The predecessor scalar body presentation, canonical-plane injection, and exceptional scalar three-space injection are accepted inputs. No finite physical-parameter enumeration or numerical rank calculation is used.

## One actual witness and the complete scalar target

Write $d=s-1\ge2$. The full scalar source and target are

$$
(A_s)_{s-1}=S_d,
\qquad (A_s)_{s+1}=S_{d+2}/\mathcal H_{d+2},
\qquad S=\mathbb C[x,y,z],
$$

with $E_Bx=0$, $E_By=x$, $E_Bz=2y$, and $\Delta=xz-y^2$. The harmonic summand is the complete coefficient orbit of $(x+2ty+t^2z)^{d+2}$.

Use

$$
U=R_j\oplus(T\otimes L),\qquad
R_j=\operatorname{Sym}^{2j}\mathbb C^2,\quad T=\operatorname{Sym}^1\mathbb C^2,
\quad
j=\begin{cases}2,&h\text{ even},\\3,&h\text{ odd},\end{cases}
$$

with the same invariant orthogonal structure and symplectic multiplicity space $L$ as in the cited scalar note. The actual alternating net is $\Omega_*=xF-yH-zE$. The entire auxiliary exterior square decomposes into blocks of types $\Lambda^2R_j$, $R_j\otimes T$, and restrictions of $T\otimes T$, with all multiplicities retained.

On any such block, the six literal compound coefficients are

$$
FF,\ -FH,\ -FE,\ HH,\ HE,\ EE
\tag{1}
$$

in monomial order $x^2,xy,xz,y^2,yz,z^2$. Mixed auxiliary symbols are symmetric sums, for example $FH=F_1H_2+H_1F_2$.

## A polynomial kernel requires coefficient rank at least four

**Lemma 1.** For this witness, a homogeneous polynomial tensor $a(x,y,z)$ of coefficient rank at most three satisfying the literal polynomial equation

$$
(\Lambda^2\Omega_*)a=0
\tag{2}
$$

is zero. The assertion holds in every auxiliary block and does not use a scalar degree bound.

**Proof on $\Lambda^2R_j$.** At every projective coefficient point, the spin-$j$ operator has corank one with Pfaffian kernel line $P_j(x)$. The Pfaffian image spans $R_j$, whose dimension $2j+1$ is at least five. On the dense open where $a(x)\ne0$, equation (2) says that $a(x)$ is a decomposable bivector whose supporting two-plane contains $P_j(x)$.

Let $K$ be the coefficient span of $a$, of dimension at most three, and let $X$ be the irreducible closure of its projective image. The union of the two-plane supports of $X$ has dimension at most four. Here is an elementary proof of that fact. If $X$ is a point or spans a line, its full linear span consists of decomposable bivectors and its support has dimension at most three. If $X$ spans a plane and that plane is contained in the Grassmannian, the standard elementary classification gives either a common-vector space $u\wedge W$ with $\dim(\mathbb Cu+W)\le4$, or a subspace of $\Lambda^2D$ with $\dim D=3$. To see the classification, start with two independent members $u\wedge v,u\wedge w$; a third member either contains $u$ or, by its zero wedge with both, lies in $\Lambda^2\langle u,v,w\rangle$.

In the remaining case, one nonzero restricted Plücker quadric forces the irreducible spanning curve $X$ to be a conic. Parametrize it by $a_0+t a_1+t^2a_2$. If two endpoint support planes are disjoint, let $D$ be their four-dimensional sum. The coefficients of the decomposability identity give $a_0\wedge a_1=a_1\wedge a_2=0$. Decomposing $R_j=D\oplus W$, the first identity confines every $D\wedge W$ component of $a_1$ to the first endpoint support, and the second confines it to the disjoint second support; all such components and all $\Lambda^2W$ components vanish. Thus $a_1\in\Lambda^2D$. If no two supports are disjoint, every pair of image bivectors has zero wedge; their whole span then consists of decomposable bivectors, reducing to the preceding classification. This proves the support bound.

It follows that the dense Pfaffian image lies in a fixed subspace of dimension at most four, contradicting its span $R_j$. Thus $a=0$.

**Proof on the other blocks.** On $R_j\otimes T$, the spin-half coefficient matrix is invertible at a generic coefficient point. Equation (2) therefore gives $a(x)=P_j(x)\otimes v(x)$ over the coefficient fraction field. Choose a fixed linear functional on $T$ whose contraction is nonzero. Its values lie in the contraction of the coefficient space $K$, which has dimension at most three, and are nonzero scalar multiples of $P_j(x)$ on a dense open. This again contradicts the full Pfaffian span. On $T\otimes T$, the coefficient operator is generically invertible, so a polynomial kernel is zero. This also excludes all its invariant subblocks and proves the lemma. $\square$

The harmonic direct sum $S_{d+2}=\mathcal H_{d+2}\oplus\Delta S_d$ implies that the target quotient is injective on $\Delta S_d$. Hence Lemma 1 applies immediately whenever every coefficient of a scalar source is divisible by $\Delta$.

## Complete regular-chain form

The scalar highest lines are $\gamma_i=\Delta^i x^m$, where $m=d-2i\ge0$. Suppose a coefficient space is one regular three-step Borel chain, normalized by

$$
E_B\gamma=0,\qquad E_B\beta=\gamma,\qquad E_B\theta=\beta.
\tag{3}
$$

For $m\ge2$, its complete form is

$$
\gamma=\Delta^i x^m,\quad
\beta=\Delta^i x^{m-1}y,\quad
\theta=\Delta^i x^{m-2}\left(\lambda xz+\left(\tfrac12-\lambda\right)y^2\right).
\tag{4}
$$

Indeed the scalar decomposition is multiplicity-free, its highest weights differ by four, and the only freedom in a second preimage is the adjacent highest vector $\Delta^{i+1}x^{m-2}$. For $m=1$, the chain is uniquely $\Delta^i x,\Delta^i y,\Delta^i z/2$. There is no such chain for $m=0$.

If $i\ge1$, all coefficients are divisible by $\Delta$ and Lemma 1 excludes the whole source. Thus only $i=0,m=d$ remains, and (4) is used below without its factor $\Delta^i$.

For a highest tensor

$$
a=A\otimes\gamma+B\otimes\beta+C\otimes\theta,
$$

the auxiliary raising operator $R=E_1+E_2$ satisfies

$$
RC=0,\qquad RB=-C,\qquad RA=-B.
\tag{5}
$$

For a genuine three-chain source, $C\ne0$.

## Exact quotient rows used in the proof

Put $b=\tfrac12-\lambda$ and

$$
t_1=x^dz^2,\quad t_2=x^{d-1}y^2z,\quad t_3=x^{d-2}y^4,
\qquad H_3=\tfrac43d(d-1).
$$

The complete harmonic relation at this weight is

$$
t_1+4d\,t_2+H_3t_3=0.
\tag{6}
$$

Consequently the weight-four row of the actual raw equation says that the three auxiliary coefficients

$$
\boxed{
EEA-\lambda FEC,\quad
HEB-bFEC+\lambda HHC,\quad
bHHC}
\tag{7}
$$

are proportional, with their full auxiliary-vector values retained, to $(1,4d,H_3)$.

At weight two, the complete relation is $x^{d+1}z+2(d+1)x^dy^2=0$. The corresponding necessary auxiliary equation is

$$
\boxed{
(HH+2(d+1)FE)A-FHB+\left(\tfrac12-(2d+3)\lambda\right)FFC=0.}
\tag{8}
$$

These equations are literal rows in $S_{d+2}/\mathcal H_{d+2}$, not conditions in a smaller shadow or a relation-free target.

## The exterior-square block

Put $n=2j\in\{4,6\}$. On the chart $u_1=u_2=1$, use $t_1=v_1/u_1,t_2=v_2/u_2$, $\tau=t_1+t_2$, $\delta=t_2-t_1$. The auxiliary highest vectors are $w_k=\delta^k$, $k=1,3,\ldots,n-1$, with

$$
EEw_k=-k(k-1)w_{k-2}.
$$

First suppose $\theta z^2\ne0$ in the target. It is the exclusive lowest body-weight output, so $EEC=0$. Equation (5) then gives the complete normalized form

$$
C=\delta,\qquad B=-\tfrac12\tau\delta,
\qquad A=\left(\tfrac18\tau^2+a\delta^2\right)\delta.
\tag{9}
$$

The parameter $a$ retains the allowed adjacent auxiliary highest vector; it is not set to zero.

Use $FEC=-n\delta$, $HHC=n(n-2)\delta$, $HEB=-n\delta$, and $EEA=(\tfrac14-6a)\delta$. Equation (7) becomes proportionality of

$$
\left(n\lambda+\tfrac14-6a,\quad
n\left(-\tfrac12+(n-3)\lambda\right),\quad
n(n-2)\left(\tfrac12-\lambda\right)\right)
$$

to $(1,4d,H_3)$. In particular, setting

$$
L=(n-3)d+2n-3,
$$

it forces

$$
\lambda=\frac{d+3n-7}{2L},\qquad
r=\frac{-1/2+(n-3)\lambda}{4d},\qquad
a=\frac{1/4-n(r-\lambda)}6.
\tag{10}
$$

Here $L>0$ in the stated range. Substituting (10) into the $t_2^3$ coefficient of (8) gives

$$
\boxed{
-\frac{n(n-2)(2d-n+4)
\bigl(4d^2+8dn-8d-n^2+12n-12\bigr)}{16dL}.}
\tag{11}
$$

It is nonzero for $n=4,6$ and $d\ge2$. For $n=4$ the last factor is $4(d+1)(d+5)$; for $n=6$ it is $4(d^2+10d+6)$, and $2d-n+4$ is respectively $2d$ and $2d-2$. Thus (8) is impossible.

It remains to identify exactly when the initial bottom output can vanish. For $d\ge3$, the harmonic relation at the weight of $\theta z^2$ contains a nonzero monomial outside the span of $x^{d-1}z^3,x^{d-2}y^2z^2$: for $d=3$ it contains $y^4z$, and for $d\ge4$ it contains $x^{d-4}y^6$. Therefore that two-dimensional span injects into the harmonic quotient and $\theta z^2\ne0$ for every $\lambda$.

For $d=2$, the relation is $xz^3+6y^2z^2=0$, so $\theta z^2=0$ exactly at $\lambda=1/14$. The resulting full coefficient space is

$$
\langle x^2,xy,xz+6y^2\rangle=G_x^{\rm sc}.
$$

The accepted [scalar witness theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/scalar-spin.md) already excludes the entire restriction to this exceptional three-space for the same reducible witness, retaining all auxiliary coefficients. Thus the exceptional bottom-zero case is also closed.

## The mixed block

On $R_j\otimes T$, put $n=2j\in\{4,6\}$ and use chart variables $t,u$ of first-factor degree $n$ and second-factor degree one. Its only auxiliary highest lines are $C=1$ and $C=\delta=u-t$.

For $C=1$, every solution of (5) has the form

$$
B=-(1+q)t+qu,\qquad
A=(\tfrac12+q)t^2-qtu.
\tag{12}
$$

The three coefficients (7) are now the scalar triple

$$
\left(-q,\quad n\lambda+(n-1)q-1,\quad n(\tfrac12-\lambda)\right).
$$

Their required proportionality gives, with $D=4d^2+8d+3n-3$,

$$
q=-\frac{3(n-2)}{2D}.
\tag{13}
$$

The $t^2$ coefficient of (8), before this substitution, is $3(n-2)/2-q(3+2d(n-1))$. Using (13), it becomes

$$
\boxed{\frac{3(n-2)(2d+n)(2d+3)}{2D}\ne0.}
\tag{14}
$$

For $C=\delta$, equation (5) gives uniquely

$$
B=-t\delta,\qquad A=\tfrac12t^2\delta.
\tag{15}
$$

The $u$ components of the three vectors (7) are

$$
\left(\lambda,\quad \tfrac32-(n+1)\lambda,\quad
-n(\tfrac12-\lambda)\right).
$$

Their proportionality requires

$$
\tfrac32=(n+1+4d)\lambda,
\qquad -\tfrac n2+(n-H_3)\lambda=0.
$$

Eliminating $\lambda$ gives the impossible condition

$$
\boxed{(n+2d)(n+2d-2)=0.}
\tag{16}
$$

Thus both mixed highest-chain types are excluded for every $d\ge2$. These calculations do not require a nonzero bottom body output and therefore also cover the depth-three exceptional value directly.

## The two half-spin block

In $T\otimes T$, the invariant highest vector has no raising preimage, so it cannot be $C$ in (5). The other highest vector gives uniquely

$$
C=1,\qquad B=-\tfrac12(t+u),\qquad A=\tfrac12tu.
$$

Equation (7) becomes proportionality of

$$
\left(\tfrac12,\quad\lambda-1,\quad\tfrac12-\lambda\right)
$$

to $(1,4d,H_3)$. The middle equation gives $\lambda=2d+1$, while the last has residual

$$
\boxed{-\frac{(2d+1)(2d+3)}6\ne0.}
\tag{17}
$$

This excludes the entire block and hence both of its invariant symmetry types with every multiplicity.

## Exact conclusion and lower-rank boundary

**Proposition 2.** For every $s\ge3$, the same reducible actual net has no nonzero highest raw tensor whose scalar coefficient space is a regular three-step Borel chain. The statement includes every chain parameter, both irreducible auxiliary exterior-square blocks $j=2,3$, all mixed and half-spin blocks, and every multiplicity.

The lower-rank chain cases at this fixed witness are also fully controlled without imposing the earlier shadow-eight bound. A highest scalar line or regular two-step chain with top factor $\Delta^i$, $i\ge1$, is removed by Lemma 1. At $i=0$, the line and two-step chain lie in the complete canonical plane $\langle x^d,x^{d-1}y\rangle$, whose actual injection at this same witness is an accepted predecessor theorem. Thus no chain of coefficient rank one or two is omitted from the rank-at-most-three incidence below.

## Complete generic scalar projection

The companion [raising-type theorem](scalar-raising-type.md) excludes every highest scalar tensor with trivial raising action and the full three-dimensional Jordan type $2+1$ at the same witness. Together with Proposition 2 and the lower-rank chain argument above, this exhausts every Borel Jordan type of dimensions one, two, and three.

For fixed $s\ge3$, consider the closed projective incidence

$$
\mathcal X_{\Omega,s}
=\{[a]\in\mathbb P(\Lambda^2U\otimes S_{s-1}):
\Lambda^2\Omega\,a=0,\ \operatorname{rank}_{\rm coefficient}a\le3\}.
\tag{18}
$$

There is no shadow condition. At the fixed witness this locus is diagonal-Borel-stable. If nonempty, it has a Borel-fixed line. Its full body coefficient space is Borel-stable and has dimension at most three. The completed list of raising types excludes that line, including every coefficient-rank degeneration. Hence $\mathcal X_{\Omega_*,s}$ is empty.

Varying the original three alternating matrices, (18) is closed in actual-net space times the projective source. Proper projection gives a closed bad-net image. Its complement is nonempty because it contains the actual witness. For a fixed physical $q$, only finitely many scalar depths occur, so these nonempty opens have nonempty intersection. At depths $s=1,2$, intersect the accepted complete bare and first-interior injection opens, which are available for odd $q\ge9$; their precise source references are retained in the predecessor scalar-spin note and [pencil-geometry.md](pencil-geometry.md).

**Theorem.** For every odd $q\ge9$, one nonempty open of actual ternary alternating nets satisfies

$$
\boxed{
\Lambda^2\Omega\,a=0,\quad
\operatorname{rank}_{\rm coefficient}a\le3
\quad\Longrightarrow\quad
\operatorname{pr}_{b=0}a=0.}
\tag{19}
$$

Here $a$ is the full raw exterior-body source, with arbitrary mixtures of body labels, scalar depths, and symplectic multiplicities. To prove (19), project to each scalar depth and contract its full symplectic multiplicity factor by an arbitrary linear functional. This produces an actual raw tensor for the same net whose coefficient rank remains at most three. The simultaneous scalar opens make every such contraction zero, so every scalar projection vanishes. No independent compound entries or projection through eta cohomology is used.

## Exact limitation of the fixed witness

Let $P_j(x,y,z)$ be the degree-$j$ Pfaffian kernel vector of the $R_j$ summand and choose any nonzero constant $v\in R_j$. Then

$$
a_v=\Delta\,P_j\wedge v
\tag{20}
$$

is a nonzero literal polynomial second-compound kernel. Its polynomial degree is $j+2$, so it belongs to the critical scalar source of depth $s=j+3$. The Pfaffian coefficient vectors span all of $R_j$, and the map $u\mapsto u\wedge v$ has one-dimensional kernel. Multiplication by the nonzero polynomial $\Delta$ preserves linear dependence among the scalar coefficient polynomials. Therefore

$$
\boxed{\operatorname{rank}_{\rm coefficient}a_v=2j.}
\tag{21}
$$

This depth is physically present when $j+3\le h+1$. In particular, for every even $h\ge4$, the witness uses $j=2$ and (20) is a coefficient-rank-four raw source in scalar depth five. Within the scalar depths $s\ge3$ treated at this fixed witness, its coefficient-rank floor of four is therefore sharp on this infinite physical family. The separate depth-one and depth-two generic opens are not asserted to contain this witness. For odd $h\ge5$, the same construction with $j=3$ gives rank six in depth six.

These are special-net sources. They do not imply generic raw nonvanishing, eta-cohomology nonvanishing, or a generic RC defect. Theorem (19) remains a scalar raw-projection result; positive body labels of coefficient rank three, eta-cycle incidence, incoming and primitive corrections, and the first-wall and larger-dimension problems remain separate obligations.
